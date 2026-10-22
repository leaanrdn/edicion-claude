"""Elige la fuente (de fonts/) cuyo ancho de texto mejor calza con lo MEDIDO en el subtitulo quemado.

Uso: python scripts/rehook/ajustar_fuente.py <alto_mayuscula_px> "TEXTO1=ancho_px" "TEXTO2=ancho_px" ...
Para cada fuente escala para que la H mida <alto_mayuscula_px> y compara el ancho de cada texto con el medido
(ancho de relleno = caja del OCR menos ~2x contorno). Imprime el ranking por error relativo medio.
"""
import glob
import os
import sys

from PIL import ImageFont

FONTS = os.path.join(os.path.dirname(__file__), "..", "..", "fonts")
cap = float(sys.argv[1])
pares = [(a.rsplit("=", 1)[0], float(a.rsplit("=", 1)[1])) for a in sys.argv[2:]]
res = []
for f in glob.glob(os.path.join(FONTS, "**", "*.ttf"), recursive=True):
    if "Italic" in f or "_candidatas" in f:
        continue
    try:
        font = ImageFont.truetype(f, 200)
        b = font.getbbox("H")
        ch = b[3] - b[1]
        k = cap / ch
        font = ImageFont.truetype(f, int(round(200 * k * 10)) // 10 or 1)
        # medir con tamano 200 y escalar (mas fino que redondear el tamano)
        f200 = ImageFont.truetype(f, 200)
        err = []
        for t, w in pares:
            bb = f200.getbbox(t)
            err.append(abs((bb[2] - bb[0]) * k - w) / w)
        res.append((sum(err) / len(err), os.path.relpath(f, FONTS), round(200 * k, 1)))
    except Exception:
        pass
for e, f, sz in sorted(res)[:12]:
    print(f"{e * 100:5.1f}%  {f}  tamano_px={sz}")
