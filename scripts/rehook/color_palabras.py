"""Diagnostico: como cambia el color del subtitulo quemado (karaoke / entrada) cuadro a cuadro.

Uso: python scripts/rehook/color_palabras.py <video> <t0> <t1> <y0> <y1> [--fps 15] [--amarillo #RRGGBB]
Por cuadro imprime los pixeles AMARILLOS y BLANCOS de la banda y su rango en x: asi se ve si la cartela entra
blanca y pasa a amarilla, o si resalta palabra por palabra.
"""
import subprocess
import sys

import cv2
import numpy as np

v = sys.argv[1]
t0, t1, y0, y1 = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
fps = float(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 15
col = sys.argv[sys.argv.index("--amarillo") + 1] if "--amarillo" in sys.argv else "#F1BF0D"
rgb = [int(col[i:i + 2], 16) for i in (1, 3, 5)]
bgr = np.array(rgb[::-1], np.float32)
p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", v, "-vf", f"fps={fps}", "-f",
                    "image2pipe", "-vcodec", "png", "-"], capture_output=True)
d = p.stdout
sig = b"\x89PNG\r\n\x1a\n"
idx = []
i = d.find(sig)
while i != -1:
    idx.append(i)
    i = d.find(sig, i + 8)
idx.append(len(d))
for k in range(len(idx) - 1):
    img = cv2.imdecode(np.frombuffer(d[idx[k]:idx[k + 1]], np.uint8), cv2.IMREAD_COLOR)[y0:y1].astype(np.float32)
    ye = np.linalg.norm(img - bgr, axis=2) < 50
    bl = (img.min(2) > 238)

    def rng(m):
        c = np.where(m.sum(0) > 2)[0]
        return (int(c.min()), int(c.max())) if len(c) else None

    print(f"t={t0 + k / fps:.2f} amarillo={int(ye.sum()):5d} {rng(ye)}  blanco={int(bl.sum()):5d} {rng(bl)}")
