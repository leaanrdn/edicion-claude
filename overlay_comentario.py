# -*- coding: utf-8 -*-
"""Convierte la captura de comentario (JPEG con checkerboard) en un PNG con alpha listo para overlay.

    python overlay_comentario.py <captura.jpeg> <salida.png> [ancho_destino]

El generador entrega estas tarjetas sobre un **damero gris de transparencia**, no sobre un fondo
real. Pegarlas tal cual mete el damero en el anuncio. Acá se recorta la tarjeta por su bounding box
claro y se le devuelve el **alpha con esquinas redondeadas**, que es como está diseñada.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
ancho = int(sys.argv[3]) if len(sys.argv) > 3 else 900

im = Image.open(src).convert("RGB")
g = im.convert("L")
W, H = im.size

# La tarjeta es el bloque CLARO (>=210). El damero ronda 100-160, así que separa limpio.
px = g.load()
cols = [x for x in range(W) if sum(px[x, y] >= 210 for y in range(0, H, 4)) > (H // 4) * 0.35]
rows = [y for y in range(H) if sum(px[x, y] >= 210 for x in range(0, W, 4)) > (W // 4) * 0.35]
if not cols or not rows:
    sys.exit(f"no encuentro la tarjeta en {src.name}")
x0, x1, y0, y1 = min(cols), max(cols), min(rows), max(rows)
card = im.crop((x0, y0, x1 + 1, y1 + 1))

# alpha con las esquinas redondeadas de la tarjeta original
w, h = card.size
r = int(min(w, h) * 0.13)
mask = Image.new("L", (w, h), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=255)
card.putalpha(mask)

card = card.resize((ancho, max(1, round(h * ancho / w))), Image.LANCZOS)
card.save(dst)
print(f"{src.name} -> {dst.name}  {card.size[0]}x{card.size[1]}  (recorte {x0},{y0} {w}x{h})")
