# -*- coding: utf-8 -*-
"""orientacion_toma.py — ¿la toma / el entregable está AL DERECHO o ESPEJADO? Se MIDE con OCR (no con Gemma/Gemini).

    "C:/Program Files/Python312/python.exe" scripts/verificar/orientacion_toma.py <video> [t1 t2 …] [--paso 0.2]

Lee cada cuadro tal cual y volteado (RapidOCR) y suma la confianza de las palabras de marca (MENTRA, LABS, 60 ml, BX…).
Sale: AL DERECHO | ESPEJADO | SIN TEXTO (no decide: probar otros instantes o comparar el fondo contra una toma ya medida).
Nació 13-10 (cuerpo R4-MADRE ad7): Gemma contradijo a Gemma en la MISMA toma (derecho a 1,5 s, invertido a 3 s); el OCR no.
Requiere rapidocr_onnxruntime + cv2 (Python312 de la casa).
"""
import os
import subprocess
import sys
import tempfile

import cv2
from rapidocr_onnxruntime import RapidOCR

CLAVES = ("MENT", "RA", "LABS", "60", "ML", "BX", "SUPLEMENTO")


def duracion(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    paso = 0.2
    if "--paso" in a:
        i = a.index("--paso")
        paso = float(a[i + 1])
        del a[i:i + 2]
    v = a[0]
    ts = [float(x) for x in a[1:]]
    if not ts:
        d, t = duracion(v), 0.3
        while t < d:
            ts.append(round(t, 2))
            t += paso
    ocr = RapidOCR()
    tot = {"orig": 0.0, "flip": 0.0}
    p = os.path.join(tempfile.gettempdir(), "orientacion_toma.png")
    for t in ts:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", v, "-frames:v", "1", p], check=True)
        im = cv2.imread(p)
        for n, x in (("orig", im), ("flip", cv2.flip(im, 1))):
            res, _ = ocr(x)
            sc = sum(float(r[2]) for r in (res or []) if len(r[1]) >= 3 and any(k in r[1].upper() for k in CLAVES))
            tot[n] += sc
    veredicto = "SIN TEXTO"
    if max(tot.values()) >= 0.8:
        veredicto = "AL DERECHO" if tot["orig"] > 2 * tot["flip"] else ("ESPEJADO" if tot["flip"] > 2 * tot["orig"] else "DUDOSO")
    print("%s: %s  (confianza tal cual %.2f · volteado %.2f · %d cuadros)" % (os.path.basename(v), veredicto, tot["orig"], tot["flip"], len(ts)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
