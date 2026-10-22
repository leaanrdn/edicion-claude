"""fondo_captura.py — fondo de 'captura de comentario' de ANCHO A ANCHO (12-10, H25/H26).
Recorta la PNG SOLO en el blanco de alrededor (bbox de lo no-blanco + --pad), la escala a 1080 px de ancho,
pinta el resaltado amarillo (multiply) por renglon en coords de la PNG ORIGINAL y arma un mp4 1080x1920 sobre blanco.
  python scripts/componer/fondo_captura.py --png c.png --solo-medir            (bbox y bandas de texto)
  python scripts/componer/fondo_captura.py --png c.png --out edit/fondo_captura.mp4 --dur 16 --y 520 \
     --cajas "240,14,437,30;240,34,407,49" [--t-amarillo 1.9] [--pad 4] [--crop x0,y0,x1,y1]
--cajas: "x0,y0,x1,y1;..." (px PNG original). --t-amarillo: el amarillo aparece en ese segundo (antes, captura sin resaltar).
Imprime la geometria en 1080 (cajas1080) para medir el amarillo contra el cuadro compuesto."""
import argparse, subprocess, os, sys
import cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--png", required=True); ap.add_argument("--out"); ap.add_argument("--dur", type=float, default=16)
ap.add_argument("--y", type=int, default=520); ap.add_argument("--cajas", default=""); ap.add_argument("--pad", type=int, default=4)
ap.add_argument("--crop"); ap.add_argument("--t-amarillo", type=float, default=0.0); ap.add_argument("--solo-medir", action="store_true")
ap.add_argument("--pad-caja", type=int, default=3)
a = ap.parse_args()
im = cv2.imread(a.png)
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); m = g < 235
ys, xs = np.where(m)
if a.crop:
    X0, Y0, X1, Y1 = map(int, a.crop.split(","))
else:
    X0, Y0 = max(0, xs.min() - a.pad), max(0, ys.min() - a.pad)
    X1, Y1 = min(im.shape[1], xs.max() + 1 + a.pad), min(im.shape[0], ys.max() + 1 + a.pad)
print("png", im.shape[1], im.shape[0], "bbox contenido", xs.min(), ys.min(), xs.max(), ys.max(), "crop", X0, Y0, X1, Y1)
if a.solo_medir:
    sub = (g < 200); rows = sub.sum(1); on = False
    for y, v in enumerate(rows):
        if v > 0 and not on:
            y0 = y; on = True
        elif v == 0 and on:
            on = False; c = np.where(sub[y0:y].any(0))[0]; print("banda y", y0, y - 1, "x", c.min(), c.max())
    sys.exit()
S = 1080 / (X1 - X0)
cr = im[Y0:Y1, X0:X1].astype(np.float32)
H = int(round((Y1 - Y0) * S))
big = cv2.resize(cr, (1080, H), interpolation=cv2.INTER_CUBIC)
yel = np.array([100, 228, 255], np.float32) / 255.0
mask = np.zeros(big.shape[:2], np.uint8); cajas1080 = []
for c in [c for c in a.cajas.split(";") if c.strip()]:
    x0, y0, x1, y1 = map(int, c.split(","))
    p0 = (int((x0 - a.pad_caja - X0) * S), int((y0 - a.pad_caja - Y0) * S))
    p1 = (int((x1 + a.pad_caja - X0) * S), int((y1 + a.pad_caja - Y0) * S))
    cv2.rectangle(mask, p0, p1, 255, -1); cajas1080.append([p0[0], p0[1] + a.y, p1[0], p1[1] + a.y])
mk = cv2.GaussianBlur(mask, (0, 0), 1.2).astype(np.float32)[..., None] / 255.0
amar = np.clip(big * (1 - mk) + big * yel * mk, 0, 255).astype(np.uint8)
big = np.clip(big, 0, 255).astype(np.uint8)


def lienzo(card):
    c = np.full((1920, 1080, 3), 255, np.uint8); c[a.y:a.y + H] = card; return c


d = os.path.dirname(os.path.abspath(a.out))
pn, pa = os.path.join(d, "_fondo_plano.png"), os.path.join(d, "_fondo_amarillo.png")
cv2.imwrite(pa, lienzo(amar)); cv2.imwrite(pn, lienzo(big))


def seg(png, t, out):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", png, "-t", f"{t}",
                    "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-r", "30", out], check=True)


if a.t_amarillo > 0.05:
    s1, s2, lst = os.path.join(d, "_fs1.mp4"), os.path.join(d, "_fs2.mp4"), os.path.join(d, "_fs.txt")
    seg(pn, a.t_amarillo, s1); seg(pa, a.dur - a.t_amarillo, s2)
    open(lst, "w").write(f"file '{s1}'\nfile '{s2}'\n".replace("\\", "/"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", a.out], check=True)
    for f in (s1, s2, lst):
        os.remove(f)
else:
    seg(pa, a.dur, a.out)
print("card y", a.y, a.y + H, "alto", H, "escala", round(S, 4), "cajas1080", cajas1080, "->", a.out)
