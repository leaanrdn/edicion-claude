# -*- coding: utf-8 -*-
"""tipografia_referencia.py — qué FUENTE, color, contorno y sombra tiene el texto de una referencia, MEDIDO (sin Claude ni
Gemini: píxeles + fuentes candidatas). Origen: Leandro 02-10 «también replicar estilo (tipografía, animación, etc.) de
subtítulos/texto» (ugc-dinámico con Remotion, `analisis/UGC-DINAMICO-REMOTION.md`).

    "/c/Program Files/Python312/python.exe" scripts/verificar/tipografia_referencia.py <video> --ocr <crudo.json>
        --palabra 6.9:presentado --palabra 14.9:cabeza … [--fuentes <carpeta>…] [--out <json>]

Por palabra (`t:texto real`, con tildes; la caja sale del OCR crudo de `texto_en_video.py --cache`):
  1. cuadro con el texto (t) y cuadro LIMPIO del mismo lugar (el más cercano, ±2 s, sin línea de OCR encima)
  2. glifo = difiere > 45 y es MÁS CLARO que el fondo (o más oscuro, si el texto es oscuro: se elige por mayoría)
     · color del texto = mediana del glifo · contorno/sombra = anillo de 1-6 px alrededor del glifo MÁS OSCURO que el
       fondo limpio (cuánto, qué tan lejos llega, y si está corrido = sombra con desplazamiento)
  3. forma: cada fuente candidata (archivos .ttf/.otf; las variables se prueban en pesos 300-900) dibuja la MISMA
     palabra; se recorta a la tinta, se lleva al tamaño del glifo medido y se compara: IoU de las máscaras (con 1 px
     de tolerancia) y error de proporción ancho/alto. Ranking por palabra y total.
Salida: tabla por consola + JSON (`--out`).
"""
import argparse
import json
import subprocess
import sys
import unicodedata
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")


def norm(t):
    t = unicodedata.normalize("NFD", (t or "").lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn" and c.isalnum())


def cuadro(video, t, w, h):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", str(video), "-frames:v", "1",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(h, w, 3).astype(np.int16) if len(r.stdout) == w * h * 3 else None


def dims(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(video)], capture_output=True, text=True)
    w, h = r.stdout.strip().split(",")[:2]
    return int(w), int(h)


def caja_ocr(lineas, t, texto):
    """la línea del OCR más cercana a t que contiene la palabra → caja normalizada (x0, y0, x1, y1)."""
    n = norm(texto)
    cand = [l for l in lineas if n and n in norm(l["txt"]) and abs(l["t"] - t) <= 0.35]
    if not cand: return None, None
    l = min(cand, key=lambda l: (abs(l["t"] - t), -l["con"]))
    if norm(l["txt"]) != n:   # la línea tiene más palabras: se recorta la parte de esta palabra por proporción
        s = norm(l["txt"]); i = s.find(n); fr0, fr1 = i / len(s), (i + len(n)) / len(s)
        w = l["x1"] - l["x0"]
        return (l["x0"] + w * fr0, l["y0"], l["x0"] + w * fr1, l["y1"]), l
    return (l["x0"], l["y0"], l["x1"], l["y1"]), l


def limpio_umbral(A, caja, W, H):
    """Para TEXTO BLANCO CON CONTORNO OSCURO sin cuadro limpio (03-10): un «limpio» sintético donde la letra (píxeles casi
    blancos y poco saturados, con píxeles oscuros a ≤ 6 px = su contorno) pasa a gris medio y el contorno a ese mismo
    gris; `medir` ve así la letra clara y el anillo oscuro sin depender de reconstruir el fondo. None si no hay letra así."""
    x0, y0, x1, y1 = caja
    a, b = int(max(0, x0 * W - 6)), int(min(W, x1 * W + 6)); c, d = int(max(0, y0 * H - 6)), int(min(H, y1 * H + 6))
    Ac = A[c:d, a:b].astype(np.float64)
    lum, sat = Ac.mean(axis=2), Ac.max(axis=2) - Ac.min(axis=2)
    blanco, oscuro = (lum > 200) & (sat < 45), lum < 70
    cerca = cv2.dilate(oscuro.astype(np.uint8), np.ones((13, 13), np.uint8)).astype(bool)
    letra = blanco & cerca
    if letra.sum() < 60:
        return None
    B = A.copy()
    zona = cv2.dilate(letra.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool)
    B[c:d, a:b][zona] = 128
    return B


def limpio_inpaint(A, caja, W, H):
    """Fondo RECONSTRUIDO bajo la caja (inpainting desde los bordes): el respaldo cuando el texto dura todo el plano y no
    hay cuadro limpio del mismo plano (03-10, carteles de las referencias de R70/R71: uno por plano, plano entero)."""
    x0, y0, x1, y1 = caja
    m = np.zeros((H, W), np.uint8)
    m[max(0, int(y0 * H) - 10):int(y1 * H) + 10, max(0, int(x0 * W) - 10):int(x1 * W) + 10] = 255
    return cv2.inpaint(A.astype(np.uint8), m, 9, cv2.INPAINT_TELEA).astype(A.dtype)


TOL_OCR = 0.051     # media separación entre muestras del OCR: la fija main() con el `fps` del OCR crudo


def limpio(lineas, caja, t, video, W, H, A):
    """cuadro sin texto en esa caja, el más cercano a t (±2 s), y del MISMO PLANO: fuera de las cajas de texto
    difiere de A < 12 niveles (1ª corrida 02-10: tomaba un cuadro de la placa siguiente y el «glifo» era la persona)."""
    x0, y0, x1, y1 = caja
    tiempos = sorted({round(l["t"], 2) for l in lineas if abs(l["t"] - t) <= 2.0})
    pasos = sorted({round(t + k * 0.1, 2) for k in range(-20, 21)} | set(tiempos), key=lambda u: abs(u - t))
    for u in pasos:
        if u < 0 or abs(u - t) < 0.05: continue
        # ⚠ 03-10: con OCR a 2 fps casi ningún instante tiene muestra y «sin línea de OCR» pasaba por «limpio»: se
        # comparaba el texto contra el MISMO texto («no se separa del fondo»). La tolerancia es media muestra del OCR.
        en_u = [l for l in lineas if abs(l["t"] - u) < TOL_OCR]
        if not any(abs(l["t"] - u) < TOL_OCR for l in lineas) and TOL_OCR > 0.051: continue   # sin muestra: no se sabe
        if any(not (l["x1"] < x0 or l["x0"] > x1 or l["y1"] < y0 or l["y0"] > y1) for l in en_u): continue
        f = cuadro(video, u, W, H)
        if f is None: continue
        m = np.ones((H, W), bool)
        for l in [l for l in lineas if abs(l["t"] - u) < 0.051 or abs(l["t"] - t) < 0.051]:
            m[int(l["y0"] * H) - 8:int(l["y1"] * H) + 8, int(l["x0"] * W) - 8:int(l["x1"] * W) + 8] = False
        m[int(y0 * H) - 8:int(y1 * H) + 8, int(x0 * W) - 8:int(x1 * W) + 8] = False
        if np.abs(f - A).max(axis=2)[m].mean() < 12: return f, u
    return None, None


def medir(A, B, caja, W, H):
    """glifo, color, anillo de sombra y CONTRASTE de una palabra (A con texto, B limpio)."""
    x0, y0, x1, y1 = caja
    m = 6
    a, b = int(max(0, x0 * W - m)), int(min(W, x1 * W + m)); c, d = int(max(0, y0 * H - m)), int(min(H, y1 * H + m))
    Ac, Bc = A[c:d, a:b], B[c:d, a:b]
    la, lb = Ac.mean(axis=2), Bc.mean(axis=2)
    dif = np.abs(Ac - Bc).max(axis=2)
    claro, oscuro = (dif > 45) & (la > lb), (dif > 45) & (la < lb)
    pos = claro.sum() >= oscuro.sum()
    # ⚠ 03-10: texto CLARO con CONTORNO grueso oscuro (los carteles de R70/R71): el contorno tiene más píxeles que el
    # relleno y ganaba la mayoría → se medía la forma del contorno. Si casi todo lo oscuro está pegado a lo claro
    # (≤ 8 px), lo oscuro es el contorno y la letra es la clara.
    if not pos and claro.sum() >= 40:
        cerca = cv2.dilate(claro.astype(np.uint8), np.ones((33, 33), np.uint8)).astype(bool)   # contorno + sombra corrida ≤ 16 px
        if (oscuro & cerca).sum() >= 0.7 * oscuro.sum():
            pos = True
    g = claro if pos else oscuro
    if g.sum() < 40: return None
    color = np.median(Ac[g], axis=0)
    # anillo alrededor del glifo: ¿más oscuro que el fondo? (contorno / sombra)
    g8 = g.astype(np.uint8)
    anillos = []
    for k in range(1, 7):
        dil = cv2.dilate(g8, np.ones((2 * k + 1, 2 * k + 1), np.uint8)).astype(bool)
        prev = cv2.dilate(g8, np.ones((2 * k - 1, 2 * k - 1), np.uint8)).astype(bool)
        ring = dil & ~prev
        anillos.append(float(np.median((lb - la)[ring])) if ring.any() else 0.0)
    # sombra corrida: centroide de lo oscurecido vs centroide del glifo
    osc = (lb - la > 25) & ~cv2.dilate(g8, np.ones((3, 3), np.uint8)).astype(bool)
    corr = None
    if osc.sum() > 30:
        gy, gx = np.nonzero(g); oy, ox = np.nonzero(osc)
        corr = [round(float(ox.mean() - gx.mean()), 1), round(float(oy.mean() - gy.mean()), 1)]
    ys, xs = np.nonzero(g)
    tinta = g[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    # contraste WCAG contra el fondo INMEDIATO (núcleo de la letra vs el 90 % más claro de un anillo de ~1-4 % del alto
    # del cuadro), el mismo que mide verificar_render.py sobre nuestro render (escalado a la resolución del video)
    k1, k2 = max(1, round(H * 0.001)), max(3, round(H * 0.0042))
    d2 = cv2.dilate(g8, np.ones((2 * k1 + 1,) * 2, np.uint8)); d8 = cv2.dilate(g8, np.ones((2 * k2 + 1,) * 2, np.uint8))
    anillo = (d8 > 0) & (d2 == 0); nuc = cv2.erode(g8, np.ones((3, 3), np.uint8)) > 0
    def lum(x):
        c = x / 255.0; c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
        return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]
    L = lum(Ac.astype(np.float64)); k = None
    if anillo.any() and nuc.any():
        lt, lf = float(np.median(L[nuc])), float(np.percentile(L[anillo], 90)); k = round((max(lt, lf) + 0.05) / (min(lt, lf) + 0.05), 2)
    return {"positivo": bool(pos), "color": "#%02X%02X%02X" % tuple(int(v) for v in color), "contraste": k,
            "oscurece_anillo_1a6px": [round(v, 1) for v in anillos], "sombra_corrida_px": corr,
            "alto_tinta_px": int(tinta.shape[0]), "ancho_tinta_px": int(tinta.shape[1]), "_tinta": tinta}


def variantes(fuentes):
    out = []
    for f in fuentes:
        try:
            ft = ImageFont.truetype(str(f), 200)
        except Exception:  # noqa: BLE001
            continue
        try:
            ejes = ft.get_variation_axes()
        except Exception:  # noqa: BLE001
            ejes = None
        if ejes and any(str(e.get("name", b"")).lower().find("weight") >= 0 or e.get("name") in (b"Weight", "Weight") for e in ejes):
            for w in (300, 400, 500, 600, 700, 800, 900):
                vals = []
                for e in ejes:
                    nm = e.get("name"); nm = nm.decode() if isinstance(nm, bytes) else str(nm)
                    vals.append(max(e["minimum"], min(e["maximum"], w)) if "eight" in nm else e["default"])
                out.append((f"{f.stem} w{w}", f, vals))
        else:
            out.append((f.stem, f, None))
    return out


def dibujar(texto, f, ejes):
    ft = ImageFont.truetype(str(f), 200)
    if ejes is not None:
        try: ft.set_variation_by_axes(ejes)
        except Exception: return None  # noqa: BLE001,E701
    bb = ft.getbbox(texto)
    im = Image.new("L", (bb[2] - bb[0] + 40, bb[3] - bb[1] + 40), 0)
    ImageDraw.Draw(im).text((20 - bb[0], 20 - bb[1]), texto, font=ft, fill=255)
    a = np.array(im) > 127
    ys, xs = np.nonzero(a)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1] if len(xs) else None


def parecido(ref, cand):
    h, w = ref.shape
    c = cv2.resize(cand.astype(np.uint8) * 255, (w, h), interpolation=cv2.INTER_AREA) > 127
    k = np.ones((3, 3), np.uint8)
    rd, cd = cv2.dilate(ref.astype(np.uint8), k).astype(bool), cv2.dilate(c.astype(np.uint8), k).astype(bool)
    iou = ((ref & cd).sum() + (c & rd).sum()) / max(1, ref.sum() + c.sum())
    asp = abs(np.log((cand.shape[1] / cand.shape[0]) / (w / h)))
    tinta = abs(np.log(max(1, c.sum()) / max(1, ref.sum())))   # peso: cuánta tinta a igual caja
    return float(iou), float(asp), float(tinta)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--ocr", required=True)
    ap.add_argument("--palabra", action="append", required=True, help="t:texto real (con tildes)")
    ap.add_argument("--fuentes", action="append", default=[], help="carpeta o archivo de fuentes candidatas")
    ap.add_argument("--out")
    ap.add_argument("--limpio", help="video SIN texto del mismo plano (nuestro av_nosubs) como cuadro limpio; "
                                     "con --offset = segundo del limpio donde arranca <video> (tramo de prueba)")
    ap.add_argument("--offset", type=float, default=0.0)
    a = ap.parse_args()
    V = Path(a.video); W, H = dims(V)
    _ocr = json.loads(Path(a.ocr).read_text(encoding="utf-8"))
    lineas = _ocr["lineas"]
    global TOL_OCR
    TOL_OCR = max(0.051, 0.5 / float(_ocr.get("fps") or 20) + 0.01)
    fs = []
    for p in a.fuentes or [str(Path(__file__).resolve().parents[2] / "fonts")]:
        p = Path(p)
        fs += [p] if p.is_file() else sorted(x for x in p.rglob("*") if x.suffix.lower() in (".ttf", ".otf"))
    vs = variantes(fs)
    print(f"{len(vs)} variantes de {len(fs)} archivos")
    res, total = [], {}
    for pw in a.palabra:
        t, txt = pw.split(":", 1); t = float(t)
        caja, l = caja_ocr(lineas, t, txt)
        if not caja: print(f"   «{txt}» {t}: no está en el OCR"); continue
        A = cuadro(V, l["t"], W, H)
        if a.limpio:   # nuestro render: el limpio es el mismo instante del video sin texto
            B, tb = cuadro(Path(a.limpio), l["t"] + a.offset, W, H), l["t"] + a.offset
        else:
            B, tb = limpio(lineas, caja, l["t"], V, W, H, A) if A is not None else (None, None)
        if A is None: print(f"   «{txt}»: sin cuadro"); continue
        m = medir(A, B, caja, W, H) if B is not None else None
        if not m:                     # sin limpio del mismo plano (cartel de plano entero): 1º texto blanco con contorno
            Bu = limpio_umbral(A, caja, W, H)
            if Bu is not None:
                B, tb = Bu, "umbral"
                m = medir(A, B, caja, W, H)
        if not m:                     # 2º fondo reconstruido
            B, tb = limpio_inpaint(A, caja, W, H), "inpaint"
            m = medir(A, B, caja, W, H)
        if not m: print(f"   «{txt}»: no se separa del fondo"); continue
        tinta = m.pop("_tinta")
        sc = []
        for nom, f, ej in vs:
            c = dibujar(txt, f, ej)
            if c is None: continue
            iou, asp, ti = parecido(tinta, c)
            sc.append((iou - 1.5 * asp - 0.5 * ti, nom, iou, asp, ti))
        sc.sort(reverse=True)
        for s, nom, *_ in sc: total[nom] = total.get(nom, 0) + s
        res.append({"t": l["t"], "texto": txt, "limpio_t": tb, **m,
                    "ranking": [{"fuente": n, "puntaje": round(s, 3), "iou": round(i, 3), "proporcion": round(p, 3), "tinta": round(k, 3)}
                                for s, n, i, p, k in sc[:8]]})
        print(f"«{txt}» {l['t']:.2f} s · {m['color']} {'claro' if m['positivo'] else 'OSCURO'} sobre el fondo · contraste {m['contraste']}:1 · "
              f"tinta {m['alto_tinta_px']}×{m['ancho_tinta_px']} px · anillo {m['oscurece_anillo_1a6px']} · sombra corrida {m['sombra_corrida_px']}")
        print("   " + " · ".join(f"{n} {i:.2f}/{p:.2f}/{k:.2f}" for s, n, i, p, k in sc[:5]))
    rk = sorted(total.items(), key=lambda x: -x[1])
    print("TOTAL: " + " · ".join(f"{n} {s / max(1, len(res)):.3f}" for n, s in rk[:10]))
    if a.out:
        Path(a.out).write_text(json.dumps({"video": V.name, "palabras": res, "total": [{"fuente": n, "promedio": round(s / max(1, len(res)), 3)} for n, s in rk[:20]]},
                                          ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
