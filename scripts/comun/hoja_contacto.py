# -*- coding: utf-8 -*-
"""hoja_contacto.py — tira de cuadros de un video con un rótulo arriba de cada uno (PNG). Sin GPU, sólo ffmpeg + Pillow.

    from hoja_contacto import hoja_contacto
    hoja_contacto(video, [(t, "rótulo"), ...], salida_png)

Nació dentro de `scripts/verificar/texto_vs_cara_final.py` (`--hoja`); 28-10 se movió acá para que la use también
`scripts/verificar/muestra_rojo.py` (la MUESTRA de un rojo para Leandro, que se armaba a mano). Mismo dibujo que antes:
cuadros de 270×480, rótulo amarillo de ≤ 48 caracteres, hasta 6 por fila.
"""
import subprocess
from pathlib import Path

ANCHO, ALTO, FRANJA, COLS = 270, 480, 30, 6


def hoja_contacto(video, items, salida, ancho=ANCHO, alto=ALTO, cols_max=COLS):
    """items [(t, rotulo)] → png con cuadros del video. -> cantidad de cuadros (0 = no escribió nada)."""
    from PIL import Image, ImageDraw
    tiles = []
    for t, rot in items:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf",
                              f"scale={ancho}:{alto}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True, creationflags=0x08000000 if hasattr(subprocess, "CREATE_NO_WINDOW") else 0).stdout
        if len(raw) < ancho * alto * 3:
            continue
        im = Image.frombytes("RGB", (ancho, alto), raw[:ancho * alto * 3])
        canvas = Image.new("RGB", (ancho, alto + FRANJA), (20, 20, 20))
        canvas.paste(im, (0, FRANJA))
        ImageDraw.Draw(canvas).text((4, 4), rot[:48], fill=(255, 255, 0))
        tiles.append(canvas)
    if not tiles:
        return 0
    cols = min(cols_max, len(tiles))
    filas = (len(tiles) + cols - 1) // cols
    hoja = Image.new("RGB", (cols * ancho, filas * (alto + FRANJA)), (0, 0, 0))
    for i, c in enumerate(tiles):
        hoja.paste(c, ((i % cols) * ancho, (i // cols) * (alto + FRANJA)))
    Path(salida).parent.mkdir(parents=True, exist_ok=True)
    hoja.save(salida)
    print(f"hoja de contacto: {salida} ({len(tiles)} cuadros)")
    return len(tiles)
