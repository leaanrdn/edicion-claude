# -*- coding: utf-8 -*-
"""medir_altura_letra.py — mide en PÍXELES la tinta de un texto renderizado (imagen o cuadro de video).

    python scripts/verificar/medir_altura_letra.py <imagen.png|video.mp4> [--t 1.0] [--tinta oscura|clara] [--roi x0,y0,x1,y1]

Imprime el bbox de la tinta (x0,y0,x1,y1), su alto, y los márgenes laterales contra el ancho de la imagen. Con un texto
de UNA letra alta («l», «hl»…) el alto de la tinta es el alto de ascendente del estándar (49 px a 1080). Con un cartel
de caja (PNG con alfa) sólo cuenta la tinta dentro de la caja. Nació 07-10 (estándar fijo de texto en pantalla) para
verificar con números, sin mirar cuadros.
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")


def cargar(src, t):
    p = Path(src)
    if p.suffix.lower() in (".mp4", ".mov", ".mkv"):
        tmp = Path(tempfile.gettempdir()) / f"_mal_{p.stem}_{t}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(p), "-frames:v", "1", str(tmp)], check=True)
        p = tmp
    return Image.open(p).convert("RGBA")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--t", type=float, default=1.0)
    ap.add_argument("--tinta", choices=("oscura", "clara"), default="oscura")
    ap.add_argument("--umbral", type=int, default=110)
    ap.add_argument("--roi")
    a = ap.parse_args()
    im = cargar(a.src, a.t)
    arr = np.asarray(im).astype(int)
    lum = arr[..., :3].mean(axis=2)
    ink = (lum < a.umbral) if a.tinta == "oscura" else (lum > 255 - a.umbral)
    ink &= arr[..., 3] > 128
    if a.roi:
        x0, y0, x1, y1 = (int(v) for v in a.roi.split(","))
        m = np.zeros_like(ink)
        m[y0:y1, x0:x1] = True
        ink &= m
    ys, xs = np.where(ink)
    if not len(ys):
        sys.exit("sin tinta")
    W = im.size[0]
    print(f"imagen {im.size[0]}x{im.size[1]} · tinta x {xs.min()}-{xs.max()} · y {ys.min()}-{ys.max()} · "
          f"ALTO {ys.max() - ys.min() + 1} px · ANCHO {xs.max() - xs.min() + 1} px · "
          f"margen izq {xs.min()} px · der {W - 1 - xs.max()} px")


if __name__ == "__main__":
    main()
