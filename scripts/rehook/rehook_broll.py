"""REHOOK: pega 1-2 b-rolls del banco AL INICIO de un winner ya editado (hN.mp4) y repone el subtitulo que tapan.

Uso:  python scripts/rehook/rehook_broll.py <plan.json> [--solo h1 h2] [--dry] [--sin-verificar]
      (se relanza solo con "C:/Program Files/Python312/python.exe": ahi estan cv2 + rapidocr)
Plan: Downloads/R72/_REHOOK-PLAN.json -> piezas[{T,h,video,broll:[{desde,hasta,dice,clip}]}], banco, salida.
      Opcional por pieza: "subs_fix": {"jingo": "Ginkgo"}  (palabras que la transcripcion oyo mal).

Por pieza:
 a) CORTES afinados contra el AUDIO (energia a 10 ms): cada corte (<= +-0,12 s del plan) cae en una pausa de la voz,
    en el cuadro anterior al ataque de la palabra que sigue; si no hay pausa, en el valle mas hondo. Informa los ms
    al ataque. Los dos b-rolls van seguidos; ninguno > 3 s (2,5 en rehook).
 b) El b-roll va a PANTALLA COMPLETA (cover-crop al tamano del hN, mismo fps), MUDO, en la `mejor_ventana` del indice
    local del banco; el audio del hN se COPIA (-c:a copy) sin tocar.
 c) SUBTITULO repuesto: se lee el quemado en local (subs_quemados.py: OCR + pixeles + transcripcion) y se vuelve a
    quemar sobre el b-roll con libass: mismo texto, mismas cartelas/tiempos, fuente ajustada por anchos medidos,
    tamano/posicion calibrados contra el original (se renderiza una prueba y se corrige), color por palabra.
    Se verifica con OCR sobre el entregable y con Haar (cabeza/cuello) contra la caja del subtitulo.
 d) Exporta a FINAL CLAUDE/<T>-<h>-REHOOK.mp4 (misma resolucion, duracion del hN) + <T>/_rehook_work/<h>/reporte.json.
"""
import os
import sys

PY312 = "C:/Program Files/Python312/python.exe"
try:
    import cv2  # noqa
    import numpy as np  # noqa
    from rapidocr_onnxruntime import RapidOCR  # noqa
except ImportError:
    os.environ["PYTHONUTF8"] = "1"
    import subprocess as _sp
    sys.exit(_sp.call([PY312] + sys.argv))  # (os.execv en Windows rompe la ruta con espacios)

import argparse
import difflib
import glob
import hashlib
import json
import math
import re
import shutil
import subprocess

from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import subs_quemados as SQ  # noqa: E402

DL = os.path.join(os.path.expanduser("~"), "Downloads")
FONTS = os.path.join(HERE, "..", "..", "fonts")
CAND = ["Montserrat/static/Montserrat-SemiBold.ttf", "Montserrat/static/Montserrat-Bold.ttf",
        "Montserrat/static/Montserrat-ExtraBold.ttf", "Montserrat/static/Montserrat-Black.ttf",
        "Poppins/Poppins-SemiBold.ttf", "Poppins/Poppins-Bold.ttf", "Poppins/Poppins-ExtraBold.ttf",
        "Poppins/Poppins-Black.ttf", "Inter/static/Inter_24pt-Bold.ttf", "Inter/static/Inter_24pt-ExtraBold.ttf"]
# Leandro 06-10: el b-roll termina JUSTO DESPUES de una palabra (fin de voz + 40 ms); `--corte antes` = la version vieja
CORTE_TRAS_PALABRA = True


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, **kw)


def probe(video):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
             "stream=width,height,r_frame_rate,nb_frames,duration", "-show_entries", "format=duration", "-of", "json",
             video])
    j = json.loads(r.stdout)
    s = j["streams"][0]
    n, d = s["r_frame_rate"].split("/")
    return {"w": int(s["width"]), "h": int(s["height"]), "fps": float(n) / float(d), "fps_txt": s["r_frame_rate"],
            "dur": float(j["format"]["duration"]), "nb": int(s.get("nb_frames") or 0)}


def dur_clip(p):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p])
    return float(r.stdout.decode().strip())


# ------------------------------------------------------------------ audio / cortes
def envolvente(video, dur=14.0):
    r = run(["ffmpeg", "-v", "error", "-t", str(dur), "-i", video, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"])
    x = np.frombuffer(r.stdout, np.int16).astype(np.float32) / 32768.0
    win, hop = 320, 160
    n = max(0, (len(x) - win) // hop)
    db = np.empty(n, np.float32)
    for i in range(n):
        seg = x[i * hop:i * hop + win]
        db[i] = 20 * math.log10(float(np.sqrt(np.mean(seg * seg))) + 1e-5)
    return db, hop / 16000.0


def afinar_corte(T, db, hop, fps, radio=0.12):
    """Devuelve el corte (s, multiplo de cuadro) en la pausa de voz mas cercana a T (+-radio), justo antes del ataque."""
    nf, top = np.percentile(db, 5), np.percentile(db, 95)
    thr = nf + 0.38 * (top - nf)
    sil = db < thr
    # tramos de silencio >= 30 ms
    runs, i = [], 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]:
                j += 1
            if j - i >= 3:
                runs.append((i * hop, j * hop))
            i = j
        else:
            i += 1
    cand = []
    for a, b in runs:
        if b >= T - radio and a <= T + radio:
            d = 0 if a <= T <= b else min(abs(a - T), abs(b - T))
            cand.append((d, a, b))
    h = 1.0 / fps
    if cand:
        cand.sort()
        _, a, b = cand[0]
        onset = b
        if CORTE_TRAS_PALABRA:
            # Leandro 06-10: «el b-roll debe terminar justo despues de una palabra» -> fin de voz + 40 ms
            corte = min(a + 0.04, onset - 0.03)
            tipo = "pausa (tras fin de palabra)"
            cf = math.floor(corte / (1.0 / fps) + 1e-6) * (1.0 / fps)
            return {"plan": round(T, 3), "corte": round(cf, 4), "ataque": round(onset, 3),
                    "ms_al_ataque": round((onset - cf) * 1000), "ms_tras_fin_anterior": round((cf - a) * 1000),
                    "tipo": tipo, "mueve_ms": round((cf - T) * 1000),
                    "en_voz": bool(db[min(len(db) - 1, int(cf / hop))] >= thr)}
        corte = onset - 0.03
        corte = min(corte, T + radio)
        corte = max(corte, a + 0.01, T - radio - 0.02)
        tipo = "pausa"
        if onset - corte > 0.15 and abs((a + 0.04) - T) <= radio + 0.02 and a + 0.04 < onset - 0.05:
            # pausa larga: mejor justo DESPUES del fin de la palabra anterior que lejos del ataque
            corte = a + 0.04
            tipo = "pausa larga (tras fin de palabra)"
    else:
        # sin pausa: valle mas hondo (energia suavizada 50 ms) y el siguiente ataque
        k0, k1 = int((T - radio) / hop), int((T + radio) / hop)
        sm = np.convolve(db, np.ones(5) / 5, mode="same")
        kv = k0 + int(np.argmin(sm[k0:k1 + 1]))
        kk = kv
        while kk < len(sm) - 1 and sm[kk] < sm[kv] + 6:
            kk += 1
        onset = kk * hop
        corte = min(max(onset - 0.03, T - radio), T + radio)
        tipo = "valle (sin pausa)"
    cf = math.floor(corte / h + 1e-6) * h
    if cf < 0:
        cf = 0.0
    en_voz = bool(db[min(len(db) - 1, int(cf / hop))] >= thr)
    pa = cand[0][1] if cand else None
    return {"plan": round(T, 3), "corte": round(cf, 4), "ataque": round(onset, 3), "ms_al_ataque": round((onset - cf) * 1000),
            "ms_tras_fin_anterior": round((cf - pa) * 1000) if pa is not None else None,
            "tipo": tipo, "mueve_ms": round((cf - T) * 1000), "en_voz": en_voz}


# ------------------------------------------------------------------ banco
_INDICE = {}


def ventana_clip(banco, clip, d):
    ruta = os.path.join(banco, clip)
    if not os.path.exists(ruta):
        raise SystemExit(f"!! no existe el clip del plan: {ruta}")
    if not _INDICE:
        try:
            _INDICE.update(json.load(open(os.path.join(banco, "_INDICE_LOCAL.json"), encoding="utf8")))
        except Exception:
            pass
    dur = dur_clip(ruta)
    desde = 0.0
    mv = (((_INDICE.get(clip) or {}).get("retencion") or {}).get("mejor_ventana") or {})
    if mv:
        centro = (mv["desde"] + mv["hasta"]) / 2
        desde = max(0.0, centro - d / 2)
    if desde + d > dur:
        desde = max(0.0, dur - d)
    aviso = None
    if dur < d - 0.02:
        aviso = f"el clip dura {dur:.2f}s < cobertura {d:.2f}s: se congela el ultimo cuadro"
    return ruta, round(desde, 3), dur, aviso


# ------------------------------------------------------------------ subtitulo
def pal_disp(c, caps):
    """[(palabra a mostrar, t_inicio)] de una cartela: sin ¿ ¡ ni , . ; : finales (se deja ? !), MAYUSCULAS si el sub
    original lo es; en minusculas se copia la 1.a letra (mayuscula/minuscula) y las tildes que lee el OCR."""
    out = []
    toks = c.get("ocr_texto", "").split()
    ts = c.get("tiempos") or [c["t0"]] * len(c["palabras"])
    for w, t in zip(c["palabras"], ts):
        w = re.sub(r"^[¿¡]+", "", w)
        w = re.sub(r"[,.;:]+$", "", w)
        if not w:
            continue
        if caps:
            out.append((w.upper(), t))
            continue
        for tk in toks:
            if SQ.norm(tk) == SQ.norm(w) and tk[:1].isalpha() and w[:1].isalpha():
                if re.search(r"[áéíóúüñ]", tk.lower()) and not re.search(r"[áéíóúüñ]", w.lower()):
                    w = tk.strip("¿¡,.;:")
                w = (w[:1].upper() if tk[:1].isupper() else w[:1].lower()) + w[1:]
                break
        out.append((w, t))
    return out


def texto_cartela(c, caps):
    return [w for w, _ in pal_disp(c, caps)]


def fit_fuente(pares, cap_t):
    """pares: [(texto, ancho_relleno_px)]. Elige la fuente cuyos anchos son mas parejos con un unico tamano."""
    res = []
    for rel in CAND:
        f = os.path.join(FONTS, rel)
        if not os.path.exists(f):
            continue
        font = ImageFont.truetype(f, 400)
        hb = font.getbbox("H")
        capr = (hb[3] - hb[1]) / 400.0
        sizes = []
        for t, anc in pares:
            wpx = font.getlength(t) / 400.0
            if wpx > 0 and anc > 0:
                sizes.append(anc / wpx)
        if len(sizes) < 3:
            continue
        sizes = np.array(sizes)
        med = float(np.median(sizes))
        mad = float(np.median(np.abs(sizes - med))) / med
        err_cap = abs(capr * med - cap_t) / cap_t
        res.append((mad + err_cap, rel, med, capr))
    res.sort()
    return res


def ass_color(hexa):
    h = hexa.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}&"


def t_ass(t):
    t = max(0.0, t)
    cs = int(round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def escribir_ass(path, W, H, fam, bold, size, outline, col_out, y, x, evs, white, accent):
    L = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "ScaledBorderAndShadow: yes",
         "", "[V4+ Styles]",
         "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,"
         "StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding",
         f"Style: S,{fam},{size:.1f},{ass_color(white)},{ass_color(white)},{ass_color(col_out)},&H00000000&,"
         f"{-1 if bold else 0},0,0,0,100,100,0,0,1,{outline:.1f},0,5,10,10,10,1",
         "", "[Events]", "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text"]
    for e in evs:
        txt = ""
        cur = None
        for w, cls in e["pal"]:
            c = "Y" if (cls == "Y" and accent) else "W"
            if c != cur:
                txt += "{\\c" + ass_color(accent if c == "Y" else white) + "}"
                cur = c
            txt += w + " "
        L.append(f"Dialogue: 0,{t_ass(e['t0'])},{t_ass(e['t1'])},S,,0,0,0,,{{\\an5\\pos({x:.0f},{e.get('y', y):.0f})}}{txt.strip()}")
    open(path, "w", encoding="utf8").write("\n".join(L) + "\n")


def medir_render(png, W, H):
    img = cv2.imread(png)
    m = (img.min(2) >= 200).astype(np.uint8)
    filas = m.sum(1)
    if filas.max() <= 0:
        return None
    sel = np.where(filas >= 0.35 * filas.max())[0]
    cols = np.where(m.sum(0) > 0)[0]
    return {"cap": int(sel.max() - sel.min() + 1), "yc": (sel.max() + sel.min()) / 2.0, "ancho": int(cols.max() - cols.min() + 1),
            "xc": (cols.max() + cols.min()) / 2.0}


def render_prueba(work, W, H, fam, bold, size, outline, y, x, texto, tag):
    ass = os.path.join(work, f"cal_{tag}.ass")
    escribir_ass(ass, W, H, fam, bold, size, outline, "#000000", y, x,
                 [{"t0": 0, "t1": 1, "pal": [(w, "W") for w in texto.split()]}], "#FFFFFF", None)
    png = os.path.join(work, f"cal_{tag}.png")
    r = run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=black:s={W}x{H}:d=1", "-vf",
             f"subtitles=cal_{tag}.ass:fontsdir=fonts", "-frames:v", "1", f"cal_{tag}.png"], cwd=work)
    if r.returncode != 0:
        raise SystemExit("!! calibracion libass: " + r.stderr.decode()[-300:])
    return medir_render(png, W, H)


def preparar_estilo(work, W, H, cartelas, caps, lexico_fix):
    """Estilo global medido + fuente + calibracion. Devuelve dict."""
    nums = [c for c in cartelas if isinstance(c.get("score"), float) and c["score"] >= 0.9 and len(c["palabras"]) >= 1]
    ref = nums or cartelas
    cap_t = float(np.median([np.median([e["cap"] for e in c["est"]]) for c in ref]))
    # el alto de mayuscula puede salir inflado por cuadros de animacion: mediana de TODAS las cartelas
    yc_t = float(np.median([np.median([(e["cap_y0"] + e["cap_y1"]) / 2 for e in c["est"]]) for c in ref]))
    clases = {"Y": [], "W": []}
    conts = []
    for c in cartelas:
        for e in c["est"]:
            k = SQ.clasifica(e["relleno"])
            if k in clases:
                clases[k].append(e["relleno"])
            conts.append(e["contorno"])
    accent = SQ.hexa(np.median(np.array(clases["Y"]), axis=0)) if len(clases["Y"]) >= 3 else None
    white = SQ.hexa(np.median(np.array(clases["W"]), axis=0)) if len(clases["W"]) >= 3 else "#FFFFFF"
    co = np.median(np.array(conts), axis=0) if conts else np.zeros(3)
    lu = float(co @ np.array([0.114, 0.587, 0.299]))
    if lu > 55:  # el anillo medido se mezcla con el fondo del video: el contorno real es oscuro
        co = co * (55.0 / lu)
    col_out = SQ.hexa(co)
    pares = []
    for c in ref:
        t = " ".join(texto_cartela(c, caps))
        anc = float(np.median([e["ancho"] for e in c["est"]]))
        if len(t) >= 5:
            pares.append((t, anc))
    fits = fit_fuente(pares, cap_t)
    if not fits:
        raise SystemExit("!! sin cartelas medibles para elegir fuente")
    _, rel, size_em, capr = fits[0]
    # fuentes en una carpeta ASCII propia
    fdir = os.path.join(work, "fonts")
    os.makedirs(fdir, exist_ok=True)
    dst = os.path.join(fdir, os.path.basename(rel))
    shutil.copyfile(os.path.join(FONTS, rel), dst)
    font = ImageFont.truetype(dst, 100)
    fam, sty = font.getname()
    # libass elige por NOMBRE: con solo «Montserrat» cae en otro peso (mas fino y angosto); el nombre completo
    # («Montserrat ExtraBold») identifica el archivo de fonts/ que copiamos a la carpeta del trabajo
    if sty.lower() != "regular":
        fam = f"{fam} {sty}"
    bold = False
    # cartela representativa para calibrar libass
    rep = max(ref, key=lambda c: (isinstance(c["score"], float) and c["score"] >= 0.9, len(" ".join(c["palabras"])) >= 8, c["score"] if isinstance(c["score"], float) else 0))
    rep_t = " ".join(texto_cartela(rep, caps))
    tcap = float(np.median([e["cap"] for e in rep["est"]]))
    tanc = float(np.median([e["ancho"] for e in rep["est"]]))
    tyc = float(np.median([(e["cap_y0"] + e["cap_y1"]) / 2 for e in rep["est"]]))
    size = size_em * 1.0
    outline = max(2.0, 0.10 * cap_t)
    x = W / 2.0
    y = yc_t
    m = None
    for it in range(3):
        m = render_prueba(work, W, H, fam, bold, size, outline, y, x, rep_t, f"{it}")
        k_cap, k_anc = tcap / m["cap"], tanc / m["ancho"]
        k = math.sqrt(k_cap * k_anc)
        y += (tyc - m["yc"])
        if abs(k - 1) < 0.015 and abs(tyc - m["yc"]) < 1.5:
            break
        size *= k
    m = render_prueba(work, W, H, fam, bold, size, outline, y, x, rep_t, "fin")
    return {"fuente": rel, "familia": fam, "bold": bold, "size": round(size, 1), "outline": round(outline, 1), "x": x, "y": y,
            "cap_objetivo": round(tcap, 1), "cap_render": m["cap"], "ancho_objetivo": round(tanc), "ancho_render": m["ancho"],
            "yc_objetivo": round(tyc, 1), "yc_render": round(m["yc"], 1), "acento": accent, "blanco": white,
            "contorno": col_out, "mayusculas": caps, "texto_calibracion": rep_t, "ranking_fuentes": [(round(a, 3), b) for a, b, _, _ in fits[:3]]}


def rellenar_huecos(cs, tr, c2, lexico=None):
    """Tramos de [0, c2] sin cartela detectada por OCR (animacion de entrada, graficos grandes encima): se arman
    cartelas de hasta 3 palabras con la transcripcion (mismo estilo karaoke) para que el b-roll no deje huecos de texto."""
    base = [w for w in tr if w.get("type", "word") == "word"]
    cs = sorted(cs, key=lambda c: c["t0"])
    huecos, cur = [], 0.0
    for c in cs:
        if c["t0"] - cur >= 0.25 and cur < c2 - 0.1:
            huecos.append((cur, min(c["t0"], c2)))
        cur = max(cur, c["t1"])
    if cur < c2 - 0.25:
        huecos.append((cur, c2))
    nuevas = []
    for g0, g1 in huecos:
        ws = [w for w in base if g0 - 0.15 <= w["start"] < g1 - 0.05]
        if not ws:
            continue
        # no repetir lo que una cartela vecina ya muestra
        vec = {SQ.norm(p) for c in cs if c["t1"] >= g0 - 0.8 and c["t0"] <= g1 + 0.8 for p in c["palabras"]}
        ws = [w for w in ws if SQ.norm(w["text"]) not in vec or len(SQ.norm(w["text"])) <= 2] or []
        for i in range(0, len(ws), 3):
            grp = ws[i:i + 3]
            t0 = g0 if i == 0 else grp[0]["start"] - 0.05
            nxt = ws[i + 3]["start"] - 0.05 if i + 3 < len(ws) else g1
            nuevas.append({"t0": t0, "t1": nxt, "palabras": [SQ.corregir(w["text"], lexico or []) for w in grp],
                           "tiempos": [w["start"] for w in grp], "ocr_texto": "", "score": "hueco", "est": [], "its": []})
    return sorted(cs + nuevas, key=lambda c: c["t0"])


def eventos_karaoke(c, st, caps, c2):
    """Eventos ASS de una cartela. Medido en el original (color_palabras.py, h1): el subtitulo es un KARAOKE por
    palabra: la palabra que se dice va en el color de acento y las demas en blanco, y pasa de una a otra en el
    inicio de cada palabra (cartela de 1 palabra = toda en acento). Sin color de acento medido: todo blanco."""
    pal = pal_disp(c, caps)
    if not pal:
        return []
    t0, t1 = max(0.0, c["t0"]), min(c["t1"], c2)
    if t1 - t0 < 0.04:
        return []
    ws = [w for w, _ in pal]
    if not st["acento"]:
        return [{"t0": t0, "t1": t1, "pal": [(w, "W") for w in ws], "ocr": c["ocr_texto"], "score": c["score"]}]
    if len(ws) == 1:
        return [{"t0": t0, "t1": t1, "pal": [(ws[0], "Y")], "ocr": c["ocr_texto"], "score": c["score"]}]
    marcas = [t0] + [min(max(t, t0), t1) for _, t in pal[1:]] + [t1]
    for i in range(1, len(marcas)):
        marcas[i] = max(marcas[i], marcas[i - 1])
    evs = []
    for i in range(len(ws)):
        a, b = marcas[i], marcas[i + 1]
        if b - a < 0.03:
            if evs:
                evs[-1]["t1"] = b  # sin huecos de texto
            continue
        evs.append({"t0": a, "t1": b, "pal": [(w, "Y" if k == i else "W") for k, w in enumerate(ws)],
                    "ocr": c["ocr_texto"], "score": c["score"]})
    if evs:
        evs[0]["t0"] = t0
        evs[-1]["t1"] = t1
    return evs


def haar_caras(img):
    f = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    fs = f.detectMultiScale(g, 1.1, 5, minSize=(int(img.shape[1] * 0.08),) * 2)
    return sorted([tuple(map(int, r)) for r in fs], key=lambda r: -r[2] * r[3])


# ------------------------------------------------------------------ pieza
def procesar(pz, plan, args):
    T, h = pz["T"], pz["h"]
    video = os.path.join(DL, pz["video"])
    banco = plan["banco"]
    work = os.path.join(DL, T, "_rehook_work", h)
    os.makedirs(work, exist_ok=True)
    pr = probe(video)
    W, H, F = pr["w"], pr["h"], pr["fps"]
    rep = {"T": T, "h": h, "resolucion": f"{W}x{H}", "fps": F, "dur_original": pr["dur"], "broll": []}
    br = pz["broll"]
    # a) cortes
    db, hop = envolvente(video)
    cortes = [0.0]
    for b in br[:-1]:
        cortes.append(None)
    cortes_det = []
    for i, b in enumerate(br):
        T_hasta = b["hasta"]
        c = afinar_corte(T_hasta, db, hop, F)
        cortes_det.append(c)
    t_edges = [0.0] + [c["corte"] for c in cortes_det]
    for i, b in enumerate(br):
        d = t_edges[i + 1] - t_edges[i]
        ruta, desde, durc, aviso = ventana_clip(banco, b["clip"], d)
        if b.get("clip_desde") is not None:
            # 06-10: el plan fija el tramo del clip (p. ej. que entre el golpe del frasco gigante); tope = fin del clip
            desde = round(max(0.0, min(float(b["clip_desde"]), durc - d)), 3)
        rep["broll"].append({"clip": b["clip"], "desde_hN": round(t_edges[i], 4), "hasta_hN": round(t_edges[i + 1], 4),
                             "dur": round(d, 3), "clip_desde": desde, "clip_dur": round(durc, 2), "aviso": aviso,
                             "corte": cortes_det[i], "ruta": ruta})
        if d > 3.0:   # 07-10: tope global 3,0 s (en rehook la regla es 2,5; ver validar_plan)
            raise SystemExit(f"!! {h}: b-roll {i + 1} dura {d:.2f}s > 3 s")
    c2 = t_edges[-1]
    print(f"[{h}] cortes: " + " | ".join(f"{c['plan']}->{c['corte']} ({c['tipo']}, {c['ms_al_ataque']} ms al ataque, mueve {c['mueve_ms']} ms)" for c in cortes_det))
    if args.dry:
        return rep
    # c) subtitulo quemado
    tr = json.load(open(os.path.join(DL, T, "_referencias", "edit", "transcripts", h + ".json"), encoding="utf8"))["words"]
    lexico = []
    for b in br:
        lexico += re.findall(r"[\wÀ-ÿ]+", b.get("dice", ""))
    lexico += list((pz.get("subs_fix") or {}).values())
    lec = SQ.leer_subs(video, tr, c2 + 3.0, fps=12, lexico=lexico)
    cs = lec["cartelas"]
    for c in cs:
        for k, v in (pz.get("subs_fix") or {}).items():
            c["palabras"] = [v if SQ.norm(w) == SQ.norm(k) else w for w in c["palabras"]]
    if not cs:
        raise SystemExit(f"!! {h}: no se detecto subtitulo quemado")
    letras = [c["ocr_texto"] for c in cs if re.search(r"[A-Za-z]", c["ocr_texto"])]
    caps = sum(1 for t in letras if t.upper() == t) >= 0.6 * len(letras)
    st = preparar_estilo(work, W, H, cs, caps, None)
    cs = rellenar_huecos(cs, tr, c2, lexico)
    # cartelas a reponer (las que empiezan antes del segundo corte) y, por cartela, su caja ORIGINAL medida por OCR
    cart = []
    for c in cs:
        if c["t0"] >= c2 - 0.02:
            continue
        bx = [it[2] for it in (c.get("its", [])[1:-1] or c.get("its", []))]
        cart.append({"c": c, "t0": max(0.0, c["t0"]), "t1": min(c["t1"], c2),
                     "texto": " ".join(texto_cartela(c, caps)),
                     "orig_w": float(np.median([b[2] - b[0] for b in bx])) if bx else None,
                     "orig_yc": float(np.median([(b[1] + b[3]) / 2 for b in bx])) if bx else None})
    if cart and cart[0]["t0"] < 0.2:
        cart[0]["t0"] = 0.0  # la primera cartela cubre desde 0 (la OCR arranco tarde)
    rep["subs"] = {"digitos_escritos": lec.get("digitos_escritos")}
    ajustes = []
    for intento in range(2):
        evs = []
        for k in cart:
            cc = dict(k["c"])
            cc["t0"], cc["t1"] = k["t0"], k["t1"]
            for e in eventos_karaoke(cc, st, caps, c2):
                e["cartela"] = k["texto"]
                evs.append(e)
        ass = os.path.join(work, "sub.ass")
        escribir_ass(ass, W, H, st["familia"], st["bold"], st["size"], st["outline"], st["contorno"], st["y"], st["x"], evs,
                     st["blanco"], st["acento"])
        rep["subs"]["estilo"] = dict(st)
        rep["subs"]["cartelas"] = [{"t0": round(k["t0"], 2), "t1": round(k["t1"], 2), "texto": k["texto"],
                                    "score": k["c"]["score"]} for k in cart]
        rep["subs"]["eventos_karaoke"] = [{"t0": round(e["t0"], 2), "t1": round(e["t1"], 2),
                                           "texto": " ".join(w if cl == "W" else w.upper() + "*" for w, cl in e["pal"])} for e in evs]
        rep["subs"]["ajustes_post_render"] = ajustes
        rep = componer(rep, pz, video, pr, work, T, h, evs)
        if args.sin_verificar:
            break
        verificar(rep, video, rep["salida"], pr, st, cart, c2, W, H)
        v = rep["verificacion"]
        rw, dy = v.get("ancho_caja_ratio"), v.get("dy_caja_px")
        if intento == 0 and rw and (abs(rw - 1) > 0.03 or abs(dy) > 4):
            # el OCR del entregable mide otra caja que el original: se corrige tamano/posicion y se vuelve a quemar
            ajustes.append({"ancho_caja_ratio": rw, "dy_caja_px": dy, "size_antes": st["size"], "y_antes": st["y"]})
            st["size"] = round(st["size"] / rw, 1)
            st["outline"] = round(st["outline"] / rw, 1)
            st["y"] = st["y"] - dy
            continue
        break
    json.dump(rep, open(os.path.join(work, "reporte.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1,
              default=lambda o: float(o) if isinstance(o, (np.floating,)) else str(o))
    return rep


def componer(rep, pz, video, pr, work, T, h, evs):
    W, H, F = pr["w"], pr["h"], pr["fps"]
    hh = 0.5 / F
    inputs = ["-i", video]
    fc = []
    for i, b in enumerate(rep["broll"]):
        inputs += ["-ss", f"{b['clip_desde']}", "-t", f"{b['dur'] + 0.2:.3f}", "-i", b["ruta"]]
        pad = ",tpad=stop_mode=clone:stop_duration=3" if b["aviso"] else ""
        fc.append(f"[{i + 1}:v]fps={pr['fps_txt']},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,"
                  f"format=yuv420p{pad},setpts=PTS-STARTPTS+{b['desde_hN']}/TB[b{i + 1}]")
    prev = "0:v"
    for i, b in enumerate(rep["broll"]):
        a0 = b["desde_hN"] - hh if i > 0 else -1
        fc.append(f"[{prev}][b{i + 1}]overlay=enable='gte(t,{a0:.4f})*lt(t,{b['hasta_hN'] - hh:.4f})':eof_action=pass[v{i + 1}]")
        prev = f"v{i + 1}"
    fc.append(f"[{prev}]subtitles=sub.ass:fontsdir=fonts[vo]")
    out_dir = os.path.join(DL, "FINAL CLAUDE")
    os.makedirs(out_dir, exist_ok=True)
    out_final = os.path.join(out_dir, f"{T}-{h}-REHOOK.mp4")
    tmp = os.path.join(work, "salida.mp4")
    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(fc), "-map", "[vo]", "-map", "0:a?",
                                                       "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
                                                       "-r", pr["fps_txt"], "-c:a", "copy", "-movflags", "+faststart", tmp]
    # rutas del video/clip con unicode/espacios: se pasan tal cual (subprocess sin shell); el .ass va relativo (cwd=work)
    r = subprocess.run(cmd, cwd=work, capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"!! ffmpeg fallo: {r.stderr.decode(errors='replace')[-600:]}")
    shutil.copyfile(tmp, out_final)
    rep["salida"] = out_final
    return rep


def pcm_md5(p):
    r = run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-f", "s16le", "-"])
    return hashlib.md5(r.stdout).hexdigest(), len(r.stdout)


def verificar(rep, video, out, pr, st, evs, c2, W, H):
    po = probe(out)
    # el audio copiado pierde el relleno de inicio en el contenedor (duracion de stream -0,1 s) pero el PCM es identico:
    # la duracion se compara en CUADROS de video
    v = {"cuadros_original": pr["nb"], "cuadros_salida": po["nb"], "dif_cuadros": po["nb"] - pr["nb"],
         "dur_original": round(pr["dur"], 3), "dur_salida_contenedor": round(po["dur"], 3),
         "res_igual": (po["w"], po["h"]) == (W, H)}
    a1, a2 = pcm_md5(video), pcm_md5(out)
    v["audio_identico"] = a1 == a2
    v["audio_bytes"] = (a1[1], a2[1])
    # sub repuesto: OCR sobre el entregable en el medio de cada cartela
    ocr = RapidOCR()
    ok = []
    for e in evs:
        tm = (e["t0"] + e["t1"]) / 2
        r = run(["ffmpeg", "-v", "error", "-ss", f"{tm:.3f}", "-i", out, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"])
        img = cv2.imdecode(np.frombuffer(r.stdout, np.uint8), cv2.IMREAD_COLOR)
        o = SQ.ocr_seguro(ocr, img)
        filas = SQ.filas_del_cuadro(o)
        # fila mas cercana a la banda del sub
        cand = [f for f in filas if abs((f["b"][1] + f["b"][3]) / 2 - st["y"]) < 0.06 * H]
        txt = " ".join(f["texto"] for f in cand)
        s = difflib.SequenceMatcher(None, SQ.norm(txt), SQ.norm(e["texto"])).ratio()
        ok.append({"t": round(tm, 2), "esperado": e["texto"], "ocr_salida": txt, "ratio": round(s, 2)})
        if cand and s >= 0.8 and e.get("orig_w"):
            wout = max(f["b"][2] for f in cand) - min(f["b"][0] for f in cand)
            ycout = float(np.mean([(f["b"][1] + f["b"][3]) / 2 for f in cand]))
            e["_wr"] = wout / e["orig_w"]
            e["_dy"] = ycout - e["orig_yc"]
        # cabeza/cuello
        fcs = haar_caras(img)
        e["_cara"] = fcs[0] if fcs else None
        e["_ocr_box"] = [f["b"] for f in cand]
    wr = [e["_wr"] for e in evs if "_wr" in e]
    dys = [e["_dy"] for e in evs if "_dy" in e]
    v["ancho_caja_ratio"] = round(float(np.median(wr)), 3) if len(wr) >= 3 else None  # salida / original (OCR)
    v["dy_caja_px"] = round(float(np.median(dys)), 1) if len(dys) >= 3 else None
    v["sub_ocr"] = ok
    v["sub_ocr_ratio_medio"] = round(float(np.mean([o["ratio"] for o in ok])), 2) if ok else None
    # sub vs cara (Haar)
    tapa, con_cara = [], 0
    for e, o in zip(evs, ok):
        c = e.get("_cara")
        if not c:
            continue
        con_cara += 1
        fx, fy, fw, fh = c
        top, bot = fy, fy + fh * 1.6  # cabeza + cuello
        cap = st["cap_objetivo"]
        s0, s1 = st["y"] - cap, st["y"] + cap
        boxes = e.get("_ocr_box") or []
        x0 = min([b[0] for b in boxes], default=W * 0.2)
        x1 = max([b[2] for b in boxes], default=W * 0.8)
        if s1 > top and s0 < bot and x1 > fx and x0 < fx + fw:
            tapa.append(o["t"])
    v["cara_detectada_en"] = f"{con_cara}/{len(evs)} cartelas"
    v["sub_tapa_cabeza_cuello_en"] = tapa
    for e in evs:
        for k in ("_cara", "_ocr_box", "_wr", "_dy"):
            e.pop(k, None)
    rep["verificacion"] = v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--solo", nargs="*")
    ap.add_argument("--dry", action="store_true", help="solo calcula/imprime los cortes")
    ap.add_argument("--sin-verificar", action="store_true")
    ap.add_argument("--sin-gate", action="store_true", help="no correr validar_plan.py (sólo si Leandro pidió otra regla)")
    ap.add_argument("--corte", choices=["despues", "antes"], default="despues",
                    help="despues = el b-roll termina justo tras el fin de la palabra (Leandro 06-10); antes = justo antes del ataque de la siguiente")
    args = ap.parse_args()
    global CORTE_TRAS_PALABRA
    CORTE_TRAS_PALABRA = args.corte == "despues"
    if not args.sin_gate:
        # GATE de la regla vigente (05-10): 1-2 b-rolls desde 0 s, <=2,5 s c/u, sin repetir clips entre piezas
        import subprocess
        gate = os.path.join(os.path.dirname(os.path.abspath(__file__)), "validar_plan.py")
        if subprocess.call([sys.executable, gate, args.plan]) != 0:
            sys.exit("rehook_broll: el plan no pasa validar_plan.py (ver ✗ arriba); corregir el plan, no forzar")
    plan = json.load(open(args.plan, encoding="utf8"))
    plan["banco"] = os.path.normpath(plan["banco"])
    res = []
    for pz in plan["piezas"]:
        if args.solo and pz["h"] not in args.solo:
            continue
        res.append(procesar(pz, plan, args))
    if not args.dry:
        print(json.dumps([{"h": r["h"], "salida": r.get("salida"), "verificacion": r.get("verificacion")} for r in res],
                         ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
