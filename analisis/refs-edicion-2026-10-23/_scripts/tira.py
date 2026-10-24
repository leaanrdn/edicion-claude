# -*- coding: utf-8 -*-
"""Tira de cuadros de UNA referencia, con el tiempo de cada cuadro (para mirar una animación, un corte, un zoom).
    python tira.py v03 12.0 13.2 [--fps 10]            -> hasta 12 cuadros, 4x3, 270x480 c/u
    python tira.py v03 12.0 13.2 --recorte 0.55-0.85   -> sólo esa franja vertical (fracción del alto), más grande
    python tira.py v03 12.4 --cuadro                   -> UN cuadro a 540x960
Imprime la ruta del .jpg."""
import sys, os, subprocess, argparse
import numpy as np, cv2

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs")
ap = argparse.ArgumentParser()
ap.add_argument("vid"); ap.add_argument("t0", type=float); ap.add_argument("t1", type=float, nargs="?")
ap.add_argument("--fps", type=float, default=10); ap.add_argument("--recorte", default="")
ap.add_argument("--cuadro", action="store_true")
a = ap.parse_args()
src = os.path.join(BASE, f"{a.vid}.mp4")
od = os.path.join(BASE, a.vid, "tiras"); os.makedirs(od, exist_ok=True)


def grab(t):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "bgr24", "-"], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(1280, 720, 3) if len(p.stdout) == 720 * 1280 * 3 else None


if a.cuadro or a.t1 is None:
    fr = grab(a.t0)
    out = os.path.join(od, f"c_{a.t0:.2f}.jpg")
    im = cv2.resize(fr, (540, 960), interpolation=cv2.INTER_AREA)
    cv2.putText(im, f"{a.t0:.2f}s", (8, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    cv2.imwrite(out, im, [cv2.IMWRITE_JPEG_QUALITY, 85]); print(out); sys.exit()
n = min(12, max(2, int(round((a.t1 - a.t0) * a.fps)) + 1))
ts = [a.t0 + (a.t1 - a.t0) * i / (n - 1) for i in range(n)]
r0, r1 = (0.0, 1.0)
if a.recorte:
    r0, r1 = (float(x) for x in a.recorte.split("-"))
tiles = []
for t in ts:
    fr = grab(t)
    if fr is None:
        continue
    fr = fr[int(r0 * 1280):int(r1 * 1280)]
    if a.recorte:
        tw = 540; th = int(fr.shape[0] * tw / 720)
    else:
        tw, th = 270, 480
    im = cv2.resize(fr, (tw, th), interpolation=cv2.INTER_AREA)
    lab = np.full((22, tw, 3), 255, np.uint8)
    cv2.putText(lab, f"{t:.2f}s", (5, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 2)
    tiles.append(np.vstack([lab, im]))
cols = 2 if a.recorte else 4
while len(tiles) % cols:
    tiles.append(np.full_like(tiles[0], 255))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
out = os.path.join(od, f"t_{a.t0:.2f}-{a.t1:.2f}{'_r' if a.recorte else ''}.jpg")
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 82]); print(out)
