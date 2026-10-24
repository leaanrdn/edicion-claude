# -*- coding: utf-8 -*-
"""Tira de cuadros de UNA referencia, con el tiempo de cada cuadro (para mirar una animación, un corte, un zoom).
    python tira.py v03 12.0 13.2 [--fps 10]            -> hasta 12 cuadros, 4x3, 270x480 c/u
    python tira.py v03 12.0 13.2 --recorte 0.55-0.85   -> sólo esa franja vertical (fracción del alto), más grande
    python tira.py v03 12.4 --cuadro                   -> UN cuadro a 540x960
Imprime la ruta del .jpg."""
import sys, os, subprocess, argparse
import numpy as np, cv2

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs")
# los mp4 los deja prep_refs.py acá (23-10: los H62 no estaban en BASE y la tira fallaba)
PREP = (r"C:\Users\user\AppData\Local\Temp\claude\c--Users-user-Downloads-EdicionClaude"
        r"\0e53d610-dc9a-49f9-95d9-cc99186653d0\scratchpad\refs")
ap = argparse.ArgumentParser()
ap.add_argument("vid"); ap.add_argument("t0", type=float); ap.add_argument("t1", type=float, nargs="?")
ap.add_argument("--fps", type=float, default=10); ap.add_argument("--recorte", default="")
ap.add_argument("--cuadro", action="store_true")
a = ap.parse_args()
src = next((p for p in (os.path.join(BASE, f"{a.vid}.mp4"), os.path.join(PREP, f"{a.vid}.mp4")) if os.path.exists(p)),
           None)
if src is None:
    sys.exit(f"no está {a.vid}.mp4 en {BASE} ni en {PREP} (correr prep_refs.py)")
od = os.path.join(BASE, a.vid, "tiras"); os.makedirs(od, exist_ok=True)
# tamaño REAL del video (antes fijo 720x1280: con los H62 en 1080x1920 grab() devolvía None)
VW, VH = (int(x) for x in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                          "stream=width,height", "-of", "csv=p=0", src],
                                         capture_output=True, text=True).stdout.strip().split(",")[:2])


def grab(t):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "bgr24", "-"], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(VH, VW, 3) if len(p.stdout) == VW * VH * 3 else None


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
    fr = fr[int(r0 * VH):int(r1 * VH)]
    if a.recorte:
        tw = 540; th = int(fr.shape[0] * tw / VW)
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
