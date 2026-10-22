"""caja_sub_y.py — mide (por diferencia de píxeles, sin mirar cuadros) la caja del subtítulo `caja`.

    python scripts/verificar/caja_sub_y.py <con_sub.mp4> <sin_sub.mp4> <t1> [<t2> ...] [--ymax 1700]

Por cada instante t: extrae el cuadro de las dos versiones, marca los píxeles que difieren y
devuelve la caja (x0,x1,y0,y1, alto, centro y, % de la altura). Sirve para fijar el `mv` de un
estilo `caja` a una altura (centro de la caja) y para comparar la caja contra cabeza/cuello.
"""
import subprocess, sys
import numpy as np

W, H = 1080, 1920


def frame(p, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", p, "-frames:v", "1",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(H, W, 3).astype(int)


args = [a for a in sys.argv[1:] if not a.startswith("--")]
con, sin, ts = args[0], args[1], [float(x) for x in args[2:]]
for t in ts:
    d = np.abs(frame(con, t) - frame(sin, t)).sum(2) > 60
    ys, xs = np.where(d[250:1700] if False else d)
    if len(ys) == 0:
        print(f"t={t}: sin diferencia"); continue
    # fila válida = >120 px cambiados (descarta cartel/ruido suelto)
    filas = np.where(d.sum(1) > 120)[0]
    y0, y1 = filas.min(), filas.max()
    cols = np.where(d[y0:y1 + 1].sum(0) > 20)[0]
    print(f"t={t}: x {cols.min()}-{cols.max()}  y {y0}-{y1}  alto {y1 - y0 + 1}  centro {(y0 + y1) / 2:.0f} ({(y0 + y1) / 2 / H * 100:.1f} %)")
