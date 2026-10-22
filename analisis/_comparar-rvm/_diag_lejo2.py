"""LEJO F4: ¿el cuadro 0 es el raro? alfa en los píxeles de la zona que difieren del cuadro 0 (imagen quieta)."""
import subprocess
import numpy as np
from scipy import ndimage

R = r"C:\Users\user\Downloads\EdicionClaude\analisis\_comparar-rvm\LEJO-F4"
w, h = 360, 640


def leer(p, fmt, ch):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", fmt, "-"],
                       capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape((-1, h, w, ch) if ch > 1 else (-1, h, w))


img = leer(R + r"\tramo.mp4", "rgb24", 3).astype(np.float32)
for nombre, ruta in (("rapido", R + r"\rapido\tramo_alfa.mp4"), ("viejo", R + r"\tramo_alfa.mp4")):
    a = leer(ruta, "gray", 1)
    n = len(a)
    meta = np.zeros((h, w), np.int32)
    im0 = ndimage.uniform_filter(img[0], size=(5, 5, 1))
    est0 = a[0] > 127
    est = est0.copy()
    for t in range(1, n):
        im = ndimage.uniform_filter(img[t], size=(5, 5, 1))
        nuevo = np.where(a[t] > 192, True, np.where(a[t] < 64, False, est))
        meta += (nuevo ^ est0) & (np.abs(im - im0).max(axis=2) < 8)
        est = nuevo
    S = meta >= 0.15 * n
    S[:, :200] = False; S[:, 270:] = False; S[:120] = False; S[205:] = False
    print(nombre, "pixeles flagged:", int(S.sum()), "(%.2f %%)" % (100 * S.sum() / (w * h)))
    if S.sum():
        ys, xs = np.nonzero(S)
        print("  bbox x", xs.min(), xs.max(), "y", ys.min(), ys.max())
        fr = [float((a[t][S] > 127).mean()) for t in (0, 1, 2, 3, 5, 10, 30, 60, 90, 120, 150, 178)]
        print("  fracción alfa>127 en S, cuadros 0,1,2,3,5,10,30,60,90,120,150,178:", [round(x, 2) for x in fr])
        print("  color medio en S (cuadro 0):", img[0][S].mean(axis=0).round(0), "· cuadro 90:", img[90][S].mean(axis=0).round(0))
