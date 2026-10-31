# -*- coding: utf-8 -*-
"""inserts_detras.py — N inserts de VIDEO (o imagen) DETRÁS de la persona, sobre el A-ROLL FULL (30-10, Leandro: «que 1 video
de la próx renovada use en algún momento 2 inserts video detrás de la cabeza (a-roll fullscreen) (claramente se debe tapar apenas
para percibir que está detrás pero sin bloquear visibilidad)» · respuestas: A LA VEZ, uno a cada lado · reglas/FOUNDER-GRABACION-REAL.md).

    python scripts/componer/inserts_detras.py <edit/> --sugerir --t0 4.0 --t1 6.0 [--fuentes IZQ.mp4 DER.mp4] [--in 0 0]
                                              [--aspecto 4:5] [--solape 0.12] [--lados izq,der] [--escribir]
    python scripts/componer/inserts_detras.py <edit/> [<spec.json>] [--dry]        compone (spec default: <edit>/inserts_detras.json)

SPEC `edit/inserts_detras.json` = {"inserts": [{"fuente": "C:/…/clip.mp4", "in": 0.0, "t0": 4.0, "t1": 6.0,
    "x": 40, "y": 560, "ancho": 320, "aspecto": "4:5" (o "alto": 400), "radio": 22, "borde": 0, "sombra": false, "lado": "izq"}, …]}
  · x, y = esquina sup. izq. del recuadro en px 1080x1920 SIN zoom (si la pieza tiene zoom, el zoom se aplica DESPUÉS, encima).
  · fuente .mp4 → cover-crop al recuadro desde `in` s, MUDO, en loop si es más corto que el tramo · .png/.jpg/.webp → fija.
  · entra y sale EN SECO (21-10: sin fundido, pop, escala ni deslizamiento). El SFX de entrada (25-10, `pop!.WAV`) NO lo pone esta
    herramienta: si la ficha lo pide va por `edit/sfx_retoques.json agregar[]` con t = t0 (H68-R2 29-10: Leandro aceptó el pop MUDO).
  · radio 22 = el de insert_recuadro · borde 0 y sombra false por defecto (19-10: «inserts JAMÁS con borde: sin marco ni sombra»).
--sugerir: mide la persona (el MISMO recorte con que se compone) en el tramo y propone UN ancho y UN y comunes y la x de cada
  lado para que la cabeza/pelo/oreja pise ~`--solape` (12 %, rango 8-15 %) del ANCHO del recuadro por su borde interno; exige
  cobertura de área máx <= 15 % y mediana >= 3 % (margen contra el gate `detras_visible`: 20 % / 2 %), margen >= 24 px al
  borde del cuadro, recuadro sobre los hombros, fuera de la banda del SUB (master.ass) y de los CARTELES del tramo (final_txt*.json).
  Imprime el spec; con --escribir lo guarda en edit/inserts_detras.json (el anterior queda en inserts_detras.prev.json).
COMPONER (lo llama `reaplicar_tras_build.py` tras cada build, después de cards_detras y ANTES de zoom_tramos --aplicar):
  · objetivo = edit/av_nosubs_sin_zoom.mp4 si existe (la pieza ya tiene zoom: se compone sobre el cuadro SIN zoom y se re-corre
    `zoom_tramos --aplicar` con edit/zooms.json) · si no, edit/av_nosubs.mp4.
  · copia previa edit/av_nosubs_preinsdetras.mp4 + sello edit/_inserts_detras_sello.json [tamaño, mtime_ns del objetivo que dejó]:
    re-correr parte SIEMPRE de la copia (no apila); si el objetivo cambió (rebuild, cards re-corridas) es base NUEVA y se re-copia.
  · recorte = edit/_compose/video_concat_alfa.mp4 + _frente.mp4 (los de cards_detras/texto_detras); si faltan o el video_concat
    cambió desde que se hicieron → matte_matanyone.py (RVM + SAM, el estándar; toma el candado de GPU solo).
  · el tramo tiene que ser A-ROLL puro: si el objetivo difiere del video_concat en el recuadro (b-roll, split, card) → ERROR.
  · por cuadro: O = base·(1−m) + m·(clip·(1−a) + P·a) · m = recuadro redondeado (anti-alias) · a = alfa con blur 0,8 (como
    texto_detras) · P = frente en el borde de la persona y la BASE en su interior (sin costura de color entre el frente y la base).
  · salida con los cuadros EXACTOS de la base (`-frames:v`, verificado); si no da: ERROR y el objetivo NO se toca. Audio copiado.
  · color: el mismo espacio que la base (bt709 tv si viene etiquetada; si no, el default) → los cuadros fuera del tramo no cambian.
Después: `python editar.py <T> <adN> --desde subs` (subs, cartel y fx se rehacen sobre el av nuevo). Gate: `detras_visible.py`.
Exit: 0 ok · 2 spec/entrada inválida · 1 falló el render (objetivo intacto).
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass
RAIZ = Path(__file__).resolve().parents[2]
W, H = 1080, 1920
RADIO = 22                    # = insert_recuadro.RADIO
ASPECTO = "4:5"               # ancho:alto — el hueco al costado de la cabeza es más alto que ancho
SOLAPE = 0.12                 # fracción del ANCHO del recuadro que la cabeza pisa por el borde interno (pedido 30-10: 8-15 %)
ANCHO_MAX, ANCHO_MIN, PASO_ANCHO = 380, 220, 10
MARGEN = 24                   # al borde del cuadro (= GAP_ARRIBA de espacio_insert; sin zona segura: bordes 0 y 1080/1920)
GAP_TEXTO = 24                # aire entre el recuadro y la banda del sub / un cartel
GAP_HOMBRO = 10               # el recuadro termina por encima de la línea de hombros
COB_MAX_SUG, COB_MIN_SUG = 0.15, 0.03     # lo que pide --sugerir (más estricto que el gate: 0,20 / 0,02)
AROLL_MAX_DIF = 10.0          # media |objetivo − video_concat| (0-255) en el recuadro: más = no es a-roll puro (b-roll/split/card)
INTERIOR = 0.99               # alfa >= esto = interior de la persona → se usa la BASE (no el frente)
IMG = {".png", ".jpg", ".jpeg", ".webp"}
PRE, SELLO, SPEC = "av_nosubs_preinsdetras.mp4", "_inserts_detras_sello.json", "inserts_detras.json"


# ───────────────────────── utilidades (sólo numpy: las importa el gate `detras_visible.py`) ─────────────────────────
def cuadros(video):
    """cuadros EXACTOS (ffprobe -count_packets, como cards_detras/split_aroll)."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                        "stream=nb_read_packets", "-of", "csv=p=0", str(video)], capture_output=True, text=True)
    try:
        return int(r.stdout.strip().rstrip(",") or 0)
    except ValueError:
        return 0


def probe(video):
    """(r_frame_rate «30/1», fps float, color_space, color_range)."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=r_frame_rate,color_space,color_range", "-of", "json", str(video)], capture_output=True, text=True)
    s = (json.loads(r.stdout or "{}").get("streams") or [{}])[0]
    rr = s.get("r_frame_rate", "30/1")
    a, b = rr.split("/")
    return rr, float(a) / float(b), s.get("color_space"), s.get("color_range")


def leer(path, gray=False, desde=0, n=None, fps=30.0, w=W, h=H):
    """Cuadros crudos (H,W[,3]) uint8 desde el cuadro `desde` (seek exacto a (desde−½)/fps), `n` cuadros o hasta el final."""
    cmd = ["ffmpeg", "-v", "error"]
    if desde > 0:
        cmd += ["-ss", f"{(desde - 0.5) / fps:.6f}"]
    cmd += ["-i", str(path), "-map", "0:v:0", "-vsync", "0"]
    if n is not None:
        cmd += ["-frames:v", str(int(n))]
    cmd += ["-f", "rawvideo", "-pix_fmt", "gray" if gray else "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    k = w * h * (1 if gray else 3)
    try:
        while True:
            b = p.stdout.read(k)
            if len(b) < k:
                break
            yield np.frombuffer(b, np.uint8).reshape((h, w) if gray else (h, w, 3))
    finally:
        p.stdout.close()
        p.wait()


def alto_de(ins):
    if ins.get("alto"):
        return int(ins["alto"])
    aw, ah = (float(v) for v in str(ins.get("aspecto", ASPECTO)).split(":"))
    return int(round(int(ins["ancho"]) * ah / aw))


def caja(ins):
    """(x, y, w, h) enteros del recuadro."""
    return int(ins["x"]), int(ins["y"]), int(ins["ancho"]), alto_de(ins)


def mascara(w, h, r):
    """Recuadro redondeado con anti-alias: 1 adentro, 0 afuera (float32 h×w)."""
    if r <= 0:
        return np.ones((h, w), np.float32)
    r = min(r, w // 2, h // 2)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32) + 0.5
    cx, cy = np.clip(xx, r, w - r), np.clip(yy, r, h - r)
    return np.clip(r - np.hypot(xx - cx, yy - cy) + 0.5, 0, 1).astype(np.float32)


def cobertura(alfa, x, y, w, h, m):
    """Fracción del recuadro (pesada por la máscara) que tapa la persona (alfa > 127)."""
    return float(((alfa[y:y + h, x:x + w] > 127) * m).sum() / max(m.sum(), 1.0))


def tramo_cuadros(ins, fps, n_total=None):
    f0, f1 = int(round(float(ins["t0"]) * fps)), int(round(float(ins["t1"]) * fps))
    if n_total is not None:
        f1 = min(f1, n_total)
    return max(0, f0), f1


def cargar_spec(path):
    S = json.loads(Path(path).read_text(encoding="utf-8"))
    L = S.get("inserts", []) if isinstance(S, dict) else S
    return [i for i in L if isinstance(i, dict) and not i.get("_off")]


def validar(L):
    errs = []
    for k, i in enumerate(L, 1):
        falta = [c for c in ("fuente", "t0", "t1", "x", "y", "ancho") if c not in i]
        if falta:
            errs.append(f"insert {k}: faltan {falta}")
            continue
        x, y, w, h = caja(i)
        if not float(i["t0"]) < float(i["t1"]):
            errs.append(f"insert {k}: t0 {i['t0']} >= t1 {i['t1']}")
        if w < 40 or h < 40 or x < 0 or y < 0 or x + w > W or y + h > H:
            errs.append(f"insert {k}: recuadro ({x},{y}) {w}x{h} fuera del cuadro 1080x1920")
        if not Path(i["fuente"]).exists():
            errs.append(f"insert {k}: no existe la fuente {i['fuente']}")
        if i.get("borde") or i.get("sombra"):
            print(f"   ⚠ insert {k}: borde/sombra pedidos — la regla 19-10 dice inserts SIN marco ni sombra (sólo si la ficha lo pide)")
    return errs


# ───────────────────────── recorte (matte) ─────────────────────────
def _sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def asegurar_recorte(edit, forzar=False):
    """`_compose/video_concat_alfa.mp4` + `_frente.mp4` del video_concat ACTUAL. Registro `_compose/_alfa_de.json` = sha1 del
    video_concat con que se hizo: si cambió (rebuild con otros cortes) se rehace; si no hay registro y el alfa es más nuevo que el
    video_concat, se adopta. Rehacer = matte_matanyone.py (RVM + SAM; toma el candado de GPU solo; ~1,5 min un hook de 6 s)."""
    c = edit / "_compose"
    vc = edit / "video_concat.mp4"
    alfa, fr, reg = c / "video_concat_alfa.mp4", c / "video_concat_frente.mp4", c / "_alfa_de.json"
    if not vc.exists():
        sys.exit(f"ERROR: falta {vc} (el recorte se hace del video_concat del build)")
    sha = _sha1(vc)
    if alfa.exists() and fr.exists() and not forzar:
        try:
            prev = json.loads(reg.read_text(encoding="utf-8")).get("sha1")
        except Exception:  # noqa: BLE001
            prev = None
        if prev == sha:
            return alfa, fr
        if prev is None and alfa.stat().st_mtime >= vc.stat().st_mtime:
            reg.write_text(json.dumps({"sha1": sha, "adoptado": True}, indent=1), encoding="utf-8")
            return alfa, fr
        print(f"   recorte VIEJO (el video_concat cambió desde que se hizo) → se rehace")
    py = RAIZ / ".venv-matanyone" / "env" / "Scripts" / "python.exe"
    print(f"   recorte estándar (RVM + SAM) → {c}")
    c.mkdir(exist_ok=True)
    t = time.time()
    r = subprocess.run([str(py), str(RAIZ / "scripts" / "componer" / "matte_matanyone.py"), str(vc), "--out", str(c), "--sin-verde"],
                       env={**os.environ, "PYTHONUTF8": "1"}, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0 or not (alfa.exists() and fr.exists()):
        print((r.stdout or "")[-1500:] + (r.stderr or "")[-1500:])
        sys.exit("ERROR: matte_matanyone falló")
    reg.write_text(json.dumps({"sha1": sha, "hecho": time.strftime("%Y-%m-%d %H:%M")}, indent=1), encoding="utf-8")
    print(f"   recorte listo en {time.time() - t:.0f} s")
    return alfa, fr


# ───────────────────────── geometría de la persona (para --sugerir) ─────────────────────────
def cabeza(mask):
    """(top_pelo, hombros, x0, x1) de una máscara bool, con la lógica de sub_vs_cabeza_pip.cabeza_cuello; None si no hay persona."""
    filas = np.where(mask.any(1))[0]
    if len(filas) < 10:
        return None
    top = int(filas[0])
    anchos = mask.sum(1)
    alto = int(filas[-1]) - top
    cab = anchos[top + int(alto * 0.05): top + int(alto * 0.15) + 1]
    ac = float(np.median(cab[cab > 0])) if (cab > 0).any() else float(anchos[top:top + 20].max())
    hombros = top + int(alto * 0.45)
    for y in range(top + int(alto * 0.12), top + int(alto * 0.6)):
        if anchos[y] > 1.7 * ac:
            hombros = y
            break
    cols = np.where(mask[top:hombros + 1].any(0))[0]
    return top, hombros, int(cols[0]), int(cols[-1])


def bandas_prohibidas(edit, t0, t1):
    """[(y0, y1, qué)] del sub (master.ass, tramo) y de los carteles de final_txt*.json que conviven con [t0, t1]."""
    out = []
    try:
        sys.path.insert(0, str(RAIZ))
        from texto_pantalla import subs_reales
        r = subs_reales(str(edit / "av_nosubs.mp4"), None, t0, t1)
        if r:
            out.append((int(r[0]), int(r[1]), "sub (master.ass)"))
    except Exception as e:  # noqa: BLE001
        print(f"   ⚠ no pude leer la banda del sub ({e})")
    for p in sorted(edit.glob("final_txt*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        for c in (d if isinstance(d, list) else [d]):
            if not isinstance(c, dict) or "y" not in c or "alto" not in c:
                continue
            a, b = float(c.get("desde", 0)), float(c.get("hasta", 1e9))
            if a < t1 and b > t0:
                out.append((int(c["y"]), int(c["y"]) + int(c["alto"]), f"cartel «{c.get('texto', '?')}» ({p.name})"))
    return out


def sugerir(edit, t0, t1, fuentes=None, ins=None, aspecto=ASPECTO, solape=SOLAPE, lados=("izq", "der"), escribir=False):
    import detras_visible as G  # noqa: E402  (umbrales del gate: la sugerencia tiene que pasarlo con margen)
    alfa_p, _ = asegurar_recorte(edit)
    _, fps, _, _ = probe(alfa_p)
    f0, f1 = int(round(t0 * fps)), int(round(t1 * fps))
    P = [a > 127 for a in leer(alfa_p, gray=True, desde=f0, n=f1 - f0, fps=fps)]
    if not P:
        sys.exit(f"ERROR: no leí cuadros del recorte en {t0}-{t1} s")
    geo = [g for g in (cabeza(m) for m in P[::3]) if g]
    if not geo:
        sys.exit("ERROR: no encuentro a la persona en el recorte del tramo")
    pelo = min(g[0] for g in geo)
    hombros = int(np.median([g[1] for g in geo]))
    # por fila: borde izquierdo / derecho de la persona en cada cuadro (W / −1 si la fila está vacía)
    Lr = np.stack([np.where(m.any(1), m.argmax(1), W) for m in P])                    # (n, H)
    Rr = np.stack([np.where(m.any(1), W - 1 - m[:, ::-1].argmax(1), -1) for m in P])
    # altura de la oreja = la fila más ancha de la CABEZA, por encima del cuello (el mínimo de ancho entre cabeza y hombros);
    # sin esto el máximo cae en el arranque de los hombros (medido 30-10 en H68-R2 ad4: y 1180 en vez de ~800)
    anchos_med = np.median(np.stack([m.sum(1) for m in P]), axis=0)
    banda = anchos_med[pelo:max(pelo + 2, hombros)]
    i_cuello = int(len(banda) * 0.4) + int(np.argmin(banda[int(len(banda) * 0.4):]))
    y_oreja = pelo + int(np.argmax(banda[:max(1, i_cuello)]))
    prohib = bandas_prohibidas(edit, t0, t1)
    Pm = [m.astype(np.uint8) * 255 for m in P[::2]]                                   # para la cobertura (1 de cada 2 cuadros)
    aw, ah = (float(v) for v in aspecto.split(":"))
    print(f"   persona en {t0:.2f}-{t1:.2f} s ({len(P)} cuadros): pelo y={pelo} · hombros y≈{hombros} · cabeza más ancha y≈{y_oreja}")
    for y0b, y1b, que in prohib:
        print(f"   banda prohibida y {y0b}-{y1b}: {que}")
    elegido = None
    for w in range(ANCHO_MAX, ANCHO_MIN - 1, -PASO_ANCHO):
        h = int(round(w * ah / aw))
        m = mascara(w, h, RADIO)
        y_lo, y_hi = max(MARGEN, pelo - h // 4), min(hombros - GAP_HOMBRO - h, H - MARGEN - h)
        cands = []
        for y in range(y_lo, y_hi + 1, 6):
            if any(y < y1b + GAP_TEXTO and y + h > y0b - GAP_TEXTO for y0b, y1b, _ in prohib):
                continue
            res = {}
            for lado in lados:
                if lado == "izq":
                    borde = np.median(Lr[:, y:y + h].min(1))          # lo más a la izquierda de la persona en esas filas
                    x = int(round(borde + solape * w - w))
                else:
                    borde = np.median(Rr[:, y:y + h].max(1))
                    x = int(round(borde - solape * w))
                if x < MARGEN or x + w > W - MARGEN:
                    break
                cs = np.array([cobertura(a, x, y, w, h, m) for a in Pm])
                if cs.max() > COB_MAX_SUG or np.median(cs) < COB_MIN_SUG:
                    break
                res[lado] = dict(x=x, cmax=float(cs.max()), cmed=float(np.median(cs)))
            if len(res) == len(lados):
                cands.append((abs(y + h / 2 - y_oreja), y, h, res))
        if cands:
            _, y, h, res = min(cands, key=lambda c: c[0])
            elegido = (w, h, y, res)
            break
    if not elegido:
        sys.exit(f"ERROR: no entra un recuadro {aspecto} de {ANCHO_MIN}-{ANCHO_MAX} px a {', '.join(lados)} de la cabeza con "
                 f"solape {solape:.0%} y cobertura <= {COB_MAX_SUG:.0%} (probá --solape 0.09, --aspecto 1:1, otro tramo, o un lado)")
    w, h, y, res = elegido
    fuentes = list(fuentes or [])
    ins = list(ins or [])
    L = []
    for k, lado in enumerate(lados):
        r = res[lado]
        L.append({"fuente": fuentes[k] if k < len(fuentes) else f"<RUTA-CLIP-{lado.upper()}.mp4>",
                  "in": float(ins[k]) if k < len(ins) else 0.0, "t0": round(t0, 3), "t1": round(t1, 3),
                  "x": r["x"], "y": y, "ancho": w, "aspecto": aspecto, "radio": RADIO, "lado": lado,
                  "_sugerido": f"solape {solape:.0%} · cobertura mediana {r['cmed']:.1%} máx {r['cmax']:.1%} "
                               f"(gate: {G.COB_MIN:.0%}-{G.COB_MAX:.0%})"})
        print(f"   {lado}: x={r['x']} y={y} {w}x{h} · cobertura mediana {r['cmed']:.1%} · máx {r['cmax']:.1%}")
    spec = {"inserts": L}
    txt = json.dumps(spec, ensure_ascii=False, indent=1)
    print(txt)
    if escribir:
        dst = edit / SPEC
        if dst.exists():
            shutil.copy2(dst, edit / "inserts_detras.prev.json")
        dst.write_text(txt, encoding="utf-8")
        print(f"   escrito {dst}")
    return spec


# ───────────────────────── componer ─────────────────────────
def _sello(p):
    st = p.stat()
    return [st.st_size, st.st_mtime_ns]


def leer_clip(ins, n, w, h, fps):
    """`n` cuadros RGB (h,w,3) del clip: cover-crop, desde `in`, mudo, en loop; imagen → fija."""
    import cv2
    src = Path(ins["fuente"])
    if src.suffix.lower() in IMG:
        im = cv2.imdecode(np.fromfile(str(src), np.uint8), cv2.IMREAD_COLOR)[:, :, ::-1]
        ih, iw = im.shape[:2]
        s = max(w / iw, h / ih)
        im = cv2.resize(im, (int(np.ceil(iw * s)), int(np.ceil(ih * s))), interpolation=cv2.INTER_AREA)
        oy, ox = (im.shape[0] - h) // 2, (im.shape[1] - w) // 2
        return [np.ascontiguousarray(im[oy:oy + h, ox:ox + w])] * n
    vf = f"fps={fps},scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},setsar=1"
    cmd = ["ffmpeg", "-v", "error", "-stream_loop", "-1", "-ss", f"{float(ins.get('in', 0)):.3f}", "-i", str(src), "-an",
           "-vf", vf, "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    data = subprocess.run(cmd, capture_output=True).stdout
    k = w * h * 3
    fr = [np.frombuffer(data[i * k:(i + 1) * k], np.uint8).reshape(h, w, 3) for i in range(len(data) // k)]
    if len(fr) < n:
        sys.exit(f"ERROR: el clip {src.name} dio {len(fr)} cuadros de {n}")
    return fr


def objetivo_de(edit):
    sz = edit / "av_nosubs_sin_zoom.mp4"
    return (sz, True) if sz.exists() else (edit / "av_nosubs.mp4", False)


def componer(edit, spec_p, dry=False):
    import cv2
    L = cargar_spec(spec_p)
    if not L:
        print(f"   {spec_p.name}: sin inserts (nada que hacer)")
        return 0
    errs = validar(L)
    if errs:
        print("\n".join(f"ERROR: {e}" for e in errs))
        return 2
    obj, con_zoom = objetivo_de(edit)
    if not obj.exists():
        print(f"ERROR: falta {obj}")
        return 2
    if con_zoom and not (edit / "zooms.json").exists():
        print("ERROR: hay av_nosubs_sin_zoom.mp4 pero no edit/zooms.json: no puedo re-aplicar el zoom después")
        return 2
    pre, sello_p = edit / PRE, edit / SELLO
    sello = None
    try:
        sello = json.loads(sello_p.read_text(encoding="utf-8")).get("sello")
    except Exception:  # noqa: BLE001
        pass
    if pre.exists() and sello and sello != _sello(obj):
        print(f"   base NUEVA ({obj.name} cambió desde la última composición: rebuild/cards) → se re-copia")
        base_nueva = True
    elif pre.exists():
        if not sello:
            print(f"   ⚠ sin {SELLO}: parto de la copia previa {PRE} (como cards_detras)")
        base_nueva = False
    else:
        base_nueva = True
    print(f"   objetivo {obj.name}{' (la pieza tiene ZOOM: después se re-aplica)' if con_zoom else ''} · "
          f"base {'= ' + obj.name + ' (nueva)' if base_nueva else '= ' + PRE}")
    if dry:
        for k, i in enumerate(L, 1):
            print(f"   [DRY] insert {k}: {Path(i['fuente']).name} {i['t0']}-{i['t1']} s caja {caja(i)}")
        return 0
    if base_nueva:
        shutil.copy2(obj, pre)
        print(f"   copia previa: {pre}")
    alfa_p, fr_p = asegurar_recorte(edit)
    rr, fps, cs, crange = probe(pre)
    n = cuadros(pre)
    na, nf, nv = cuadros(alfa_p), cuadros(fr_p), cuadros(edit / "video_concat.mp4")
    if not n or len({n, na, nf, nv}) != 1:
        print(f"ERROR: cuadros distintos: base {n} · alfa {na} · frente {nf} · video_concat {nv} (¿el recorte es de otro build?)")
        return 1
    # tramos, cajas, máscaras, clips
    P = []
    for k, i in enumerate(L, 1):
        f0, f1 = tramo_cuadros(i, fps, n)
        x, y, w, h = caja(i)
        r = int(i.get("radio", RADIO))
        b = int(i.get("borde", 0) or 0)
        mo = mascara(w, h, r)
        mi = mo if b <= 0 else np.pad(mascara(w - 2 * b, h - 2 * b, max(r - b, 0)), ((b, b), (b, b)))
        P.append(dict(k=k, i=i, f0=f0, f1=f1, x=x, y=y, w=w, h=h, mo=mo, ring=(mo - mi)[..., None], mi=mi[..., None],
                      clip=leer_clip(i, f1 - f0, w - 2 * b if b > 0 else w, h - 2 * b if b > 0 else h, fps), b=b,
                      sombra=bool(i.get("sombra")), cob=[]))
    F0, F1 = min(p["f0"] for p in P), max(p["f1"] for p in P)
    # A-ROLL puro: el objetivo (base) vs video_concat en cada recuadro (3 cuadros del tramo)
    for p in P:
        idx = sorted({p["f0"], (p["f0"] + p["f1"]) // 2, p["f1"] - 1})
        difs = []
        for j in idx:
            a = next(leer(pre, desde=j, n=1, fps=fps), None)
            v = next(leer(edit / "video_concat.mp4", desde=j, n=1, fps=fps), None)
            if a is None or v is None:
                continue
            sl = (slice(p["y"], p["y"] + p["h"]), slice(p["x"], p["x"] + p["w"]))
            difs.append(float(np.abs(a[sl].astype(np.int16) - v[sl].astype(np.int16)).mean()))
        if difs and max(difs) > AROLL_MAX_DIF:
            print(f"ERROR: insert {p['k']}: el tramo {p['i']['t0']}-{p['i']['t1']} s no es A-ROLL puro en el recuadro "
                  f"(|base − video_concat| = {max(difs):.1f} > {AROLL_MAX_DIF}): b-roll, split o card debajo → elegí otro tramo")
            return 2
    # ffmpeg de salida en el MISMO espacio de color que la base
    vf_out, tags, vf_in = [], [], None
    if cs == "bt709":
        rng = "pc" if crange == "pc" else "tv"
        vf_in = f"scale=in_color_matrix=bt709:in_range={rng}"
        vf_out = ["-vf", f"scale=out_color_matrix=bt709:out_range={rng},format=yuv420p"]
        tags = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", rng]
    tmp = obj.with_name(obj.stem + ".tmp_insdetras.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", rr, "-i", "-",
           "-i", str(pre), "-map", "0:v", "-map", "1:a?", *vf_out, "-c:v", "libx264", "-crf", "14", "-preset", "medium",
           "-pix_fmt", "yuv420p", *tags, "-c:a", "copy", "-frames:v", str(n), str(tmp)]
    t_ini = time.time()
    wr = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    def leer_base():
        if vf_in is None:
            yield from leer(pre, fps=fps)
            return
        c2 = ["ffmpeg", "-v", "error", "-i", str(pre), "-map", "0:v:0", "-vsync", "0", "-vf", f"{vf_in},format=rgb24",
              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        pp = subprocess.Popen(c2, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        kk = W * H * 3
        while True:
            bb = pp.stdout.read(kk)
            if len(bb) < kk:
                break
            yield np.frombuffer(bb, np.uint8).reshape(H, W, 3)
        pp.wait()

    fr_it = leer(fr_p, desde=F0, n=F1 - F0, fps=fps)
    al_it = leer(alfa_p, gray=True, desde=F0, n=F1 - F0, fps=fps)
    escritos = 0
    try:
        for j, x in enumerate(leer_base()):
            if j < F0 or j >= F1:
                wr.stdin.write(x.tobytes())
                escritos += 1
                continue
            fr_j, al_j = next(fr_it), next(al_it)
            act = [p for p in P if p["f0"] <= j < p["f1"]]
            if not act:
                wr.stdin.write(x.tobytes())
                escritos += 1
                continue
            a_full = cv2.GaussianBlur(al_j.astype(np.float32) / 255.0, (0, 0), 0.8)
            out = x.copy()
            for p in act:
                p["cob"].append(cobertura(al_j, p["x"], p["y"], p["w"], p["h"], p["mo"]))
                pad = 24 if p["sombra"] else 0
                y0, y1 = max(0, p["y"] - pad), min(H, p["y"] + p["h"] + pad)
                x0, x1 = max(0, p["x"] - pad), min(W, p["x"] + p["w"] + pad)
                base = out[y0:y1, x0:x1].astype(np.float32)
                a = a_full[y0:y1, x0:x1][..., None]
                fr = fr_j[y0:y1, x0:x1].astype(np.float32)
                per = np.where(a >= INTERIOR, base, fr)                 # interior = base (sin costura de color), borde = frente
                m = np.zeros(base.shape[:2], np.float32)
                lay = np.zeros(base.shape, np.float32)
                oy, ox = p["y"] - y0, p["x"] - x0
                m[oy:oy + p["h"], ox:ox + p["w"]] = p["mo"]
                cl = p["clip"][j - p["f0"]].astype(np.float32)
                b = p["b"]
                sl = (slice(oy, oy + p["h"]), slice(ox, ox + p["w"]))
                if b > 0:
                    inner = np.zeros((p["h"], p["w"], 3), np.float32)
                    inner[b:p["h"] - b, b:p["w"] - b] = cl
                    lay[sl] = 255.0 * p["ring"] + inner * p["mi"]
                else:
                    lay[sl] = cl * p["mi"]
                o0 = base
                if p["sombra"]:
                    s = np.zeros(base.shape[:2], np.float32)
                    s[oy + 8:oy + 8 + p["h"], ox:ox + p["w"]] = p["mo"][:max(0, min(p["h"], base.shape[0] - oy - 8))]
                    s = cv2.GaussianBlur(s, (0, 0), 10) * 0.35
                    o0 = base * (1 - s[..., None] * (1 - a))
                mm = m[..., None]
                res = o0 * (1 - mm) + lay * (1 - a) + per * a * mm
                out[y0:y1, x0:x1] = np.clip(res + 0.5, 0, 255).astype(np.uint8)
            wr.stdin.write(out.tobytes())
            escritos += 1
    except BrokenPipeError:
        pass
    wr.stdin.close()
    wr.wait()
    if wr.returncode or not tmp.exists():
        tmp.unlink(missing_ok=True)
        print(f"ERROR: ffmpeg falló (rc {wr.returncode}); {obj.name} intacto")
        return 1
    n_out = cuadros(tmp)
    if n_out != n:
        tmp.unlink(missing_ok=True)
        print(f"ERROR: la salida tiene {n_out} cuadros y la base {n} (escritos {escritos}); {obj.name} intacto")
        return 1
    os.replace(tmp, obj)
    sello_p.write_text(json.dumps({"objetivo": obj.name, "sello": _sello(obj), "spec": str(spec_p),
                                   "hecho": time.strftime("%Y-%m-%d %H:%M:%S")}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"   render {time.time() - t_ini:.1f} s · {n} cuadros = base")
    for p in P:
        c = np.array(p["cob"]) if p["cob"] else np.zeros(1)
        print(f"   insert {p['k']} {Path(p['i']['fuente']).name}: {p['i']['t0']}-{p['i']['t1']} s · caja ({p['x']},{p['y']}) "
              f"{p['w']}x{p['h']} · la persona tapa mediana {np.median(c):.1%} · máx {c.max():.1%}")
    if con_zoom:
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "componer" / "zoom_tramos.py"), str(edit),
                            str(edit / "zooms.json"), "--aplicar"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode:
            print((r.stdout or "")[-800:] + (r.stderr or "")[-800:])
            print("ERROR: zoom_tramos --aplicar falló tras componer (av_nosubs_sin_zoom ya tiene los inserts: re-correr el zoom)")
            return 1
        print("   zoom re-aplicado (zoom_tramos --aplicar)")
    print(f"OK inserts_detras → {obj}  · después: editar.py <T> <adN> --desde subs")
    return 0


def main():
    ap = argparse.ArgumentParser(description="inserts de video DETRÁS de la persona (a-roll full)")
    ap.add_argument("edit")
    ap.add_argument("spec", nargs="?")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--sugerir", action="store_true")
    ap.add_argument("--t0", type=float)
    ap.add_argument("--t1", type=float)
    ap.add_argument("--fuentes", nargs="*")
    ap.add_argument("--in", dest="ins", nargs="*", type=float)
    ap.add_argument("--aspecto", default=ASPECTO)
    ap.add_argument("--solape", type=float, default=SOLAPE)
    ap.add_argument("--lados", default="izq,der")
    ap.add_argument("--escribir", action="store_true")
    a = ap.parse_args()
    edit = Path(a.edit).resolve()
    if edit.name != "edit" and (edit / "edit").is_dir():
        edit = edit / "edit"
    sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
    if a.sugerir:
        if a.t0 is None or a.t1 is None or a.t1 <= a.t0:
            sys.exit("ERROR: --sugerir necesita --t0 y --t1 (t0 < t1)")
        if not 0.05 <= a.solape <= 0.25:
            sys.exit("ERROR: --solape fuera de 0,05-0,25 (pedido 30-10: 8-15 %)")
        sugerir(edit, a.t0, a.t1, a.fuentes, a.ins, a.aspecto, a.solape, tuple(s.strip() for s in a.lados.split(",") if s.strip()),
                a.escribir)
        return 0
    spec = Path(a.spec).resolve() if a.spec else edit / SPEC
    if not spec.exists():
        sys.exit(f"ERROR: falta {spec} (armalo con --sugerir … --escribir)")
    return componer(edit, spec, a.dry)


if __name__ == "__main__":
    sys.exit(main())
