"""Saca el SUBTÍTULO QUEMADO de un cuadro de referencia antes de subirlo a Flow (Leandro 15-11, H77: «recuerda que debes
sacarle los subtitulos a las imagenes que cargas»). Si el cuadro adjunto trae el sub, Nano Banana lo copia en la madre.

uso:  python -P scripts/flow/sin_subs_cuadro.py <cuadro.jpg …> [--sufijo LIMPIO] [--ver] [--hoja <salida.jpg>]
      → <nombre con «CUADRO» cambiado por «LIMPIO»>.jpg al lado (o <nombre> LIMPIO.jpg); --ver sólo lista lo que lee el OCR.

Cómo: RapidOCR (CPU) lee el cuadro; el SUBTÍTULO = la caja con ESTILO de sub (trazo casi negro + relleno muy claro o de
color: placa blanca con letra negra, o letra clara con contorno) más ancha centrada (±18 % del ancho) en la franja 35–92 % de
alto, más sus vecinas pegadas del mismo renglón. Etiqueta del producto, rótulos tallados y carteles del fondo quedan.
Máscara: placa blanca (sub con caja) → la placa entera; letras con contorno (sin caja) → sólo los trazos (relleno claro o
de color + contorno oscuro) engordados 3 px. Relleno = cv2.inpaint TELEA (forma de `verificar/tipografia_referencia.py`
limpio_inpaint). Control: el OCR del limpio no puede volver a leer texto en esa franja → si lee, «!! QUEDA TEXTO».
"""
from __future__ import annotations

import sys
from pathlib import Path

import cv2
import numpy as np

FRANJA = (0.35, 0.92)   # alto relativo donde viven los subtítulos de las refs
CENTRO = 0.18           # |centro x − mitad| ≤ CENTRO × ancho


def ocr(img):
    from rapidocr_onnxruntime import RapidOCR
    if not hasattr(ocr, "m"):
        ocr.m = RapidOCR()
    res, _ = ocr.m(img)
    cajas = []
    for quad, txt, conf in res or []:
        q = np.array(quad, float)
        x0, y0 = q.min(0)
        x1, y1 = q.max(0)
        cajas.append({"t": txt, "c": float(conf), "x0": x0, "y0": y0, "x1": x1, "y1": y1})
    return cajas


def estilo(img, c):
    """(oscuro, claro) = fracción de trazo casi negro y de relleno muy claro/de color en la caja: el sub de redes tiene los
    dos (placa blanca + letra negra, o letra clara/amarilla/verde + contorno negro); un rótulo tallado o impreso, no."""
    z = img[int(c["y0"]):int(c["y1"]) + 1, int(c["x0"]):int(c["x1"]) + 1]
    hsv = cv2.cvtColor(z, cv2.COLOR_BGR2HSV)
    S, V = hsv[..., 1].astype(int), hsv[..., 2].astype(int)
    return float((V < 60).mean()), float(((V > 225) & ((S < 40) | (S > 120))).mean())


def es_sub(img, c, W, H):
    osc, cla = estilo(img, c)
    return (FRANJA[0] * H <= (c["y0"] + c["y1"]) / 2 <= FRANJA[1] * H and osc >= 0.06 and cla >= 0.12)


def renglon_sub(cajas, W, H, img=None):
    """El renglón del subtítulo: la caja con estilo de sub más ANCHA centrada (±CENTRO) y, en el mismo renglón, las vecinas
    pegadas con el mismo estilo (palabras que el OCR leyó sueltas)."""
    if img is None:
        return []
    cand = [c for c in cajas if es_sub(img, c, W, H)]
    cent = [c for c in cand if abs((c["x0"] + c["x1"]) / 2 - W / 2) <= CENTRO * W]
    if not cent:
        return []
    main = max(cent, key=lambda c: c["x1"] - c["x0"])
    h, cy = main["y1"] - main["y0"], (main["y0"] + main["y1"]) / 2
    linea, cambio = [main], True
    while cambio:
        cambio = False
        for c in cand:
            if c in linea or abs((c["y0"] + c["y1"]) / 2 - cy) > 0.5 * h:
                continue
            if any(min(abs(c["x0"] - l["x1"]), abs(l["x0"] - c["x1"])) < 1.5 * h for l in linea):
                linea.append(c)
                cambio = True
    return linea


def mascara(img, cajas):
    H, W = img.shape[:2]
    m = np.zeros((H, W), np.uint8)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    S, V = hsv[..., 1].astype(int), hsv[..., 2].astype(int)
    for c in cajas:
        h = c["y1"] - c["y0"]
        p = int(0.35 * h)
        x0, y0 = max(0, int(c["x0"]) - p), max(0, int(c["y0"]) - p)
        x1, y1 = min(W, int(c["x1"]) + p), min(H, int(c["y1"]) + p)
        zona = (slice(y0, y1), slice(x0, x1))
        blanco = (V[zona] > 225) & (S[zona] < 35)
        if blanco.mean() > 0.45:      # sub CON placa blanca: se busca la placa entera (componente blanca que toca la caja)
            claro = ((V > 215) & (S < 45)).astype(np.uint8)
            n, lab = cv2.connectedComponents(claro)
            ids = set(np.unique(lab[zona][blanco])) - {0}
            placa = np.isin(lab, list(ids)) if ids else np.zeros_like(claro, bool)
            ys, xs = np.nonzero(placa)
            if len(xs) and (xs.max() - xs.min()) < 0.95 * W and (ys.max() - ys.min()) < 4 * h:
                m[ys.min():ys.max() + 1, xs.min():xs.max() + 1] = 255   # la placa y las letras que tiene adentro
            m[zona] = 255
        else:                          # letras con contorno: sólo los trazos
            trazo = (V[zona] < 80) | ((V[zona] > 200) & (S[zona] < 60)) | ((S[zona] > 120) & (V[zona] > 150))
            m[zona][trazo] = 255
    return cv2.dilate(m, np.ones((7, 7), np.uint8))


def limpiar(ruta: Path, sufijo: str, ver: bool):
    img = cv2.imdecode(np.fromfile(str(ruta), np.uint8), cv2.IMREAD_COLOR)
    H, W = img.shape[:2]
    cajas = ocr(img)
    sub = renglon_sub(cajas, W, H, img)
    if ver:
        for c in cajas:
            marca = "SUB" if c in sub else "   "
            o, l = estilo(img, c)
            print(f"  {marca} osc {o:.2f} cla {l:.2f} · y {c['y0'] / H:.2f}-{c['y1'] / H:.2f} x {c['x0'] / W:.2f}-{c['x1'] / W:.2f} · {c['t']}")
        return None, None
    if not sub:
        print(f"-- {ruta.name}: no encontré subtítulo (nada que sacar)")
        return img, img
    m = mascara(img, sub)
    out = cv2.inpaint(img, m, 9, cv2.INPAINT_TELEA)
    nombre = ruta.stem.replace("CUADRO", sufijo) if "CUADRO" in ruta.stem else f"{ruta.stem} {sufijo}"
    dest = ruta.with_name(nombre + ".jpg")
    cv2.imencode(".jpg", out, [cv2.IMWRITE_JPEG_QUALITY, 95])[1].tofile(str(dest))
    quedan = renglon_sub(ocr(out), W, H, out)
    txt = " ".join(c["t"] for c in sub)
    if quedan:
        print(f"!! QUEDA TEXTO {dest.name}: «{' '.join(c['t'] for c in quedan)}» (sacado: «{txt}»)")
    else:
        print(f"✓ {dest.name}: sin «{txt}» ({int(m.mean() / 2.55)} % del cuadro rellenado)")
    return img, out


def main():
    args = sys.argv[1:]
    ver = "--ver" in args
    sufijo = args[args.index("--sufijo") + 1] if "--sufijo" in args else "LIMPIO"
    hoja = args[args.index("--hoja") + 1] if "--hoja" in args else None
    rutas = [Path(a) for a in args if not a.startswith("--") and a not in (sufijo, hoja)]
    pares = []
    for r in rutas:
        if ver:
            print(r.name)
        a, b = limpiar(r, sufijo, ver)
        if a is not None:
            pares.append((a, b))
    if hoja and pares:
        h = 480
        filas = [np.hstack([cv2.resize(x, (round(x.shape[1] * h / x.shape[0]), h)) for x in par]) for par in pares]
        ancho = max(f.shape[1] for f in filas)
        filas = [np.pad(f, ((0, 0), (0, ancho - f.shape[1]), (0, 0)), constant_values=255) for f in filas]
        mitad = (len(filas) + 1) // 2
        cols = [np.vstack(filas[:mitad]), np.vstack(filas[mitad:] or [np.full_like(filas[0], 255)])]
        alto = max(c.shape[0] for c in cols)
        cols = [np.pad(c, ((0, alto - c.shape[0]), (0, 0), (0, 0)), constant_values=255) for c in cols]
        cv2.imencode(".jpg", np.hstack(cols), [cv2.IMWRITE_JPEG_QUALITY, 80])[1].tofile(hoja)
        print("hoja:", hoja)


if __name__ == "__main__":
    main()
