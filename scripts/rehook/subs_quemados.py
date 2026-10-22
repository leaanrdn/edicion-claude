"""Lee el SUBTITULO QUEMADO de un video (cartelas, tiempos, texto y estilo) en LOCAL, sin Claude ni Gemini.

Uso (depuracion):  "C:/Program Files/Python312/python.exe" scripts/rehook/subs_quemados.py <video> <transcript.json> <tmax> [--fps 12]
Lo usa rehook_broll.py.  OCR = RapidOCR (onnx, CPU) + medicion de pixeles; el TEXTO sale de la transcripcion
(con tildes y mayusculas) alineada contra el OCR, no del OCR (que pierde tildes y espacios).

Pasos: OCR a `fps` -> filas por cuadro -> pistas (mismo texto en cuadros seguidos) -> se descartan las ESTATICAS
(>2,2 s: tarjetas, laminas, graficos) y lo que no parece subtitulo (relleno amarillo/blanco puro) -> se queda la
banda donde cambia el texto y esta centrada -> cartelas con t0/t1 -> alineadas a las palabras de la transcripcion
(dos listas: digitos tal cual / digitos escritos, gana la que calza mejor en TODA la pieza) -> estilo medido.
"""
import difflib
import json
import re
import subprocess
import sys
import unicodedata

import cv2
import numpy as np

FFMPEG = "ffmpeg"


def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s.lower())


def frames(video, t0, t1, fps):
    p = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{t0}", "-t", f"{t1 - t0}", "-i", video, "-vf", f"fps={fps}",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    d = p.stdout
    sig = b"\x89PNG\r\n\x1a\n"
    idx = []
    i = d.find(sig)
    while i != -1:
        idx.append(i)
        i = d.find(sig, i + 8)
    idx.append(len(d))
    for k in range(len(idx) - 1):
        yield t0 + k / fps, cv2.imdecode(np.frombuffer(d[idx[k]:idx[k + 1]], np.uint8), cv2.IMREAD_COLOR)


def hexa(c):
    return "#%02X%02X%02X" % (int(c[2]), int(c[1]), int(c[0]))


def clasifica(bgr):
    """'Y' (acento: saturado) | 'W' (blanco) | 'O' otro."""
    b, g, r = [float(v) for v in bgr]
    if min(b, g, r) >= 225:
        return "W"
    if max(b, g, r) - min(b, g, r) >= 110 and max(r, g) >= 170:
        return "Y"
    return "O"


def estilo_fila(img, box, dy=0):
    """Relleno (k-means 3), contorno (anillo 2-4 px), alto de mayuscula (filas con >=35 % del max), y0/y1 de caps, ancho.
    `dy` = desplazamiento vertical de la franja `img` respecto del cuadro entero (devuelve y absolutas)."""
    h, w = img.shape[:2]
    x0, y0, x1, y1 = [int(v) for v in box]
    x0, y0, x1, y1 = max(0, x0 - 2), max(0, y0 - 2), min(w, x1 + 2), min(h, y1 + 2)
    sub = img[y0:y1, x0:x1].astype(np.float32)
    roi = sub.reshape(-1, 3)
    if len(roi) < 60:
        return None
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 12, 1.0)
    _, lab, cen = cv2.kmeans(roi, 3, None, crit, 2, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(lab.ravel(), minlength=3)
    luma = cen @ np.array([0.114, 0.587, 0.299])
    sat = cen.max(1) - cen.min(1)
    cand = [i for i in range(3) if cnt[i] >= 0.05 * len(roi)] or [0, 1, 2]
    fill = max(cand, key=lambda i: luma[i] + 0.6 * sat[i])
    m = (np.linalg.norm(sub - cen[fill], axis=2) < 55).astype(np.uint8)
    ring = cv2.dilate(m, np.ones((9, 9), np.uint8)) & (1 - cv2.dilate(m, np.ones((5, 5), np.uint8)))
    an = sub[ring.astype(bool)]
    if len(an) > 20:
        # contorno = media del 40 % mas OSCURO del anillo (la parte clara del anillo es el fondo del video)
        lu = an @ np.array([0.114, 0.587, 0.299])
        cont = an[np.argsort(lu)[:max(10, int(0.4 * len(an)))]].mean(axis=0)
    else:
        cont = cen[min(range(3), key=lambda i: luma[i])]
    # mascara UNION (amarillo/acento saturado o blanco puro): el relleno puede ir en dos colores (karaoke) y la
    # mascara de un solo color mide media palabra; el ancho y el alto salen de la union
    um = (((sub.min(2) >= 238) | (((sub.max(2) - sub.min(2)) >= 110) & (np.maximum(sub[..., 2], sub[..., 1]) >= 170)))
          ).astype(np.uint8)
    yfr = float(((sub.max(2) - sub.min(2) >= 110) & (np.maximum(sub[..., 2], sub[..., 1]) >= 170)).mean())
    wfr = float((sub.min(2) >= 238).mean())
    clase = ("Y" if yfr >= wfr else "W") if yfr + wfr >= 0.10 else "O"
    if um.sum() > m.sum():
        m = um
    filas = m.sum(1)
    if filas.max() <= 0:
        return None
    sel = np.where(filas >= 0.35 * filas.max())[0]
    cols = np.where(m.sum(0) > 0)[0]
    return {"relleno": cen[fill], "contorno": cont, "clase": clase, "cap": int(sel.max() - sel.min() + 1),
            "cap_y0": int(dy + y0 + sel.min()), "cap_y1": int(dy + y0 + sel.max()), "x0f": int(x0 + cols.min()),
            "x1f": int(x0 + cols.max()), "ancho": int(cols.max() - cols.min() + 1)}


def filas_del_cuadro(out):
    """Une las cajas del OCR que comparten renglon -> filas [{texto, b}]."""
    ls = []
    for box, txt, conf in (out or []):
        if float(conf) < 0.55 or not txt.strip():
            continue
        xs = [p[0] for p in box]
        ys = [p[1] for p in box]
        ls.append({"t": txt.strip(), "b": [min(xs), min(ys), max(xs), max(ys)]})
    ls.sort(key=lambda l: (l["b"][1] + l["b"][3]) / 2)
    rows = []
    for l in ls:
        for r in rows:
            a0, a1 = r["b"][1], r["b"][3]
            o = min(a1, l["b"][3]) - max(a0, l["b"][1])
            hr = (l["b"][3] - l["b"][1]) / max(1.0, a1 - a0)
            if o > 0.5 * min(a1 - a0, l["b"][3] - l["b"][1]) and 0.5 <= hr <= 2.0:  # alturas parecidas: no pegar un grafico grande
                r["ls"].append(l)
                r["b"] = [min(r["b"][0], l["b"][0]), min(a0, l["b"][1]), max(r["b"][2], l["b"][2]), max(a1, l["b"][3])]
                break
        else:
            rows.append({"ls": [l], "b": list(l["b"])})
    res = []
    for r in rows:
        r["ls"].sort(key=lambda l: l["b"][0])
        res.append({"texto": " ".join(l["t"] for l in r["ls"]), "b": r["b"]})
    return res


def ocr_seguro(ocr, img):
    """RapidOCR con reintento: con otros agentes en la maquina el onnx falla con 'bad allocation'."""
    import gc
    import time
    for i in range(6):
        try:
            return ocr(img)[0]
        except Exception:  # noqa
            if i == 5:
                raise
            gc.collect()
            time.sleep(4 * (i + 1))


def ocr_pistas(video, t0, t1, fps):
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    W = H = None
    pistas = []
    n = 0
    for t, img in frames(video, t0, t1, fps):
        H, W = img.shape[:2]
        out = ocr_seguro(ocr, img)
        for r in filas_del_cuadro(out):
            cx = (r["b"][0] + r["b"][2]) / 2
            if abs(cx - W / 2) > 0.2 * W:
                continue
            nt = norm(r["texto"])
            if not nt:
                continue
            # solo se guarda la FRANJA del renglon (la memoria manda: no cuadros enteros)
            cy0 = max(0, int(r["b"][1]) - 8)
            crop = img[cy0:int(r["b"][3]) + 8].copy()
            it = (t, r["texto"], r["b"], n, crop, cy0)
            for p in pistas:
                if p["abierta"] and n - p["ult"] <= 2 and abs(p["yc"] - (r["b"][1] + r["b"][3]) / 2) < 30 and \
                        difflib.SequenceMatcher(None, p["nt"], nt).ratio() >= 0.7:
                    p["items"].append(it)
                    p["ult"] = n
                    if len(nt) >= len(p["nt"]):
                        p["nt"] = nt
                    break
            else:
                pistas.append({"abierta": True, "ult": n, "nt": nt, "yc": (r["b"][1] + r["b"][3]) / 2, "items": [it]})
        n += 1
    return W, H, pistas


def estilo_it(it):
    t, tx, b, n, crop, cy0 = it
    return estilo_fila(crop, [b[0], b[1] - cy0, b[2], b[3] - cy0], dy=cy0)


UNI = ["cero", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce",
       "trece", "catorce", "quince", "dieciseis", "diecisiete", "dieciocho", "diecinueve", "veinte"]
DEC = {30: "treinta", 40: "cuarenta", 50: "cincuenta", 60: "sesenta", 70: "setenta", 80: "ochenta", 90: "noventa"}


def num_es(tok):
    m = re.fullmatch(r"(\W*)(\d{1,3})(\W*)", tok)
    if not m:
        return tok
    n = int(m.group(2))
    if n <= 20:
        w = UNI[n]
    elif n < 30:
        w = "veinti" + UNI[n - 20]
    elif n < 100:
        w = DEC[n // 10 * 10] + ("" if n % 10 == 0 else " y " + UNI[n % 10])
    elif n == 100:
        w = "cien"
    else:
        return tok
    return m.group(1) + w + m.group(3)


def lista_palabras(words, escribir_numeros):
    """Palabras de la transcripcion; con `escribir_numeros` los digitos pasan a palabras sueltas (tiempo repartido)."""
    out = []
    for w in words:
        t = w["text"]
        if escribir_numeros and num_es(t) != t:
            partes = num_es(t).split()
            n = len(partes)
            for i, ptxt in enumerate(partes):
                out.append({"text": ptxt, "start": w["start"] + (w["end"] - w["start"]) * i / n,
                            "end": w["start"] + (w["end"] - w["start"]) * (i + 1) / n})
        else:
            out.append({"text": t, "start": w["start"], "end": w["end"]})
    return out


def alinear(cartelas, words):
    j = 0
    tot = 0.0
    for c in cartelas:
        mejor = None
        for d in range(0, 4):
            for k in range(1, 7):
                if j + d + k > len(words):
                    break
                ws = words[j + d:j + d + k]
                if abs(ws[0]["start"] - c["t0"]) > 1.3:
                    continue
                s = difflib.SequenceMatcher(None, c["ocr"], norm(" ".join(w["text"] for w in ws))).ratio() \
                    - 0.04 * d - 0.01 * (k - 1)
                if mejor is None or s > mejor[0]:
                    mejor = (s, d, k, ws)
        if mejor and mejor[0] >= 0.8:
            s, d, k, ws = mejor
            c["palabras"] = [w["text"] for w in ws]
            c["tiempos"] = [w["start"] for w in ws]
            c["score"] = round(s, 2)
            c["wi"] = (j + d, j + d + k)
            j += d + k
            tot += s
        else:
            # sin buen calce por texto (OCR sucio por la animacion de entrada): las palabras que la transcripcion
            # pone en su tramo (por tiempo), incluidas las que el calce habria saltado
            ws = []
            q = j
            nxt = cartelas[cartelas.index(c) + 1]["ocr"] if cartelas.index(c) + 1 < len(cartelas) else ""
            while q < len(words) and words[q]["start"] < c["t1"] + 0.12:
                # (los subs quemados van ~0,15 s antes que la transcripcion: una palabra que arranca hasta 0,12 s
                # despues del fin de la cartela entra, salvo que la cartela SIGUIENTE ya la lleve en su OCR)
                if words[q]["start"] >= c["t1"] - 0.03 and norm(words[q]["text"]) and norm(words[q]["text"]) in nxt:
                    break  # ya es de la cartela siguiente: no se consume
                if words[q]["start"] >= c["t0"] - 0.3:
                    ws.append(words[q])
                q += 1
            if ws:
                c["palabras"] = [w["text"] for w in ws]
                c["tiempos"] = [w["start"] for w in ws]
                c["wi"] = (j, q)
                j = q
                c["score"] = "tiempo"
            elif mejor and mejor[0] >= 0.5:
                s, d, k, ws = mejor
                c["palabras"] = [w["text"] for w in ws]
                c["tiempos"] = [w["start"] for w in ws]
                c["score"] = round(s, 2)
                c["wi"] = (j + d, j + d + k)
                j += d + k
                tot += s
            else:
                c["palabras"] = c["ocr_texto"].split()
                n = max(1, len(c["palabras"]))
                c["tiempos"] = [c["t0"] + (c["t1"] - c["t0"]) * i / n for i in range(n)]
                c["wi"] = None
                c["score"] = round(mejor[0], 2) if mejor else 0
    return tot


def corregir(w, lexico):
    """Lexico = palabras bien escritas que da el plan: corrige lo que la transcripcion oyo mal («jingo» -> «Ginkgo»)."""
    core = re.sub(r"[^\wÀ-ÿ]", "", w)
    if not core or norm(core) in {norm(l) for l in lexico}:
        return w
    for l in lexico:
        if len(norm(l)) >= 4 and difflib.SequenceMatcher(None, norm(core), norm(l)).ratio() >= 0.72:
            return w.replace(core, l)
    return w


def leer_subs(video, words, tmax, fps=12, lexico=None):
    W, H, pistas = ocr_pistas(video, 0, tmax, fps)
    dt = 1.0 / fps
    din = []
    for p in pistas:
        ts = [it[0] for it in p["items"]]
        if ts[-1] - ts[0] + dt > 2.2 or len(ts) < 2:
            continue  # estatica (tarjeta, lamina) o parpadeo
        din.append(p)
    sub = []
    for p in din:
        its = p["items"][1:-1] or p["items"]
        e = estilo_it(its[len(its) // 2])
        if e and e["clase"] in ("Y", "W") and e["cap"] >= 0.018 * H:
            sub.append(p)
    if not sub:
        return {"W": W, "H": H, "cartelas": []}
    ycs = np.array([p["yc"] for p in sub])
    best = max(ycs, key=lambda y: np.sum(np.abs(ycs - y) < 55))
    band = sorted([p for p in sub if abs(p["yc"] - best) < 70], key=lambda p: p["items"][0][0])
    cartelas = []
    for p in band:
        its = p["items"]
        mid = its[1:-1] or its
        sts = [(estilo_it(it), it) for it in mid]
        sts = [(e, it) for e, it in sts if e]
        if not sts:
            continue
        cartelas.append({"t0": its[0][0] - 0.5 * dt, "t1": its[-1][0] + 0.5 * dt, "ocr": p["nt"],
                         "ocr_texto": mid[len(mid) // 2][1], "est": [s[0] for s in sts], "its": [s[1] for s in sts]})
    cartelas.sort(key=lambda c: c["t0"])
    # pistas contiguas con el mismo texto = una sola cartela (la OCR la corto por la animacion de entrada)
    fus = []
    for c in cartelas:
        if fus and c["t0"] - fus[-1]["t1"] < 2.5 * dt and \
                difflib.SequenceMatcher(None, fus[-1]["ocr"], c["ocr"]).ratio() >= 0.9:
            fus[-1]["t1"] = c["t1"]
            fus[-1]["est"] += c["est"]
            fus[-1]["its"] += c["its"]
        else:
            fus.append(c)
    cartelas = fus
    for a, b in zip(cartelas, cartelas[1:]):
        if 0 < b["t0"] - a["t1"] < 2.5 * dt:
            m = (a["t1"] + b["t0"]) / 2
            a["t1"], b["t0"] = m, m
    base = [w for w in words if w.get("type", "word") == "word"]
    best_run = None
    for esc in (False, True):
        import copy
        cs = copy.copy(cartelas)
        cs = [dict(c) for c in cs]
        tot = alinear(cs, lista_palabras(base, esc))
        if best_run is None or tot > best_run[0]:
            best_run = (tot, cs, esc)
    _, cs, esc = best_run
    if lexico:
        for c in cs:
            c["palabras"] = [corregir(w, lexico) for w in c["palabras"]]
    return {"W": W, "H": H, "cartelas": cs, "digitos_escritos": esc}


if __name__ == "__main__":
    v, tr, tmax = sys.argv[1], sys.argv[2], float(sys.argv[3])
    fps = float(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 12
    words = json.load(open(tr, encoding="utf8"))["words"]
    r = leer_subs(v, words, tmax, fps)
    print(r["W"], r["H"], "digitos_escritos=", r.get("digitos_escritos"))
    for c in r["cartelas"]:
        e = c["est"][len(c["est"]) // 2]
        print(f"{c['t0']:.2f}-{c['t1']:.2f} ocr={c['ocr_texto']!r} -> {' '.join(c['palabras'])!r} score={c['score']} "
              f"fill={hexa(e['relleno'])} out={hexa(e['contorno'])} cap={e['cap']} y={e['cap_y0']}-{e['cap_y1']}")
