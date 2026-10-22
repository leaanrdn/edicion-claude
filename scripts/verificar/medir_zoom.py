"""medir_zoom.py — mide SIN mirar frames la escala por cuadro de un zoom progresivo (zoom_tramos.py) y su suavidad.

    python scripts/verificar/medir_zoom.py <sin_zoom.mp4> <con_zoom.mp4> <t0> <t1> [--ancla 1300 | --cy 760]

Por cada cuadro de [t0, t1] ajusta la escala s que mejor lleva el cuadro SIN zoom al cuadro CON zoom (mínimo error, resolución
mitad) y reporta: error de ajuste (PSNR), pasos entre cuadros (deben ser todos ≥ 0 en un in, ≤ 0 en un out), el salto máximo
y la 2.ª diferencia máxima (aceleración; un temblor/jitter sub-pixel la dispara). Verificado 06-10: ver TOOLING.md.
"""
import subprocess
import sys

import numpy as np
from scipy.ndimage import map_coordinates

src, out, t0, t1 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
cy = float(sys.argv[sys.argv.index("--cy") + 1]) if "--cy" in sys.argv else None
ancla = float(sys.argv[sys.argv.index("--ancla") + 1]) if "--ancla" in sys.argv else 1300.0
W, H, FPS = 540, 960, 30   # mitad de 1080x1920


def frames(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0 - 0.5 / FPS:.4f}", "-i", p, "-t", f"{t1 - t0:.4f}", "-vf",
                        f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, H, W).astype(np.float32)


A, B = frames(src), frames(out)
n = min(len(A), len(B))
yy, xx = np.mgrid[0:H:2, 0:W:2].astype(np.float32)   # submuestreo para velocidad


def render(a, s):
    if cy is not None: y0 = min(max(cy / 2 - H / (2 * s), 0), H - H / s)
    else: y0 = min(max(ancla / 2 * (1 - 1 / s), 0), H - H / s)
    x0 = (W - W / s) / 2
    return map_coordinates(a, [y0 + yy / s, x0 + xx / s], order=1, mode="nearest")


def err(a, b, s): return float(np.mean((render(a, s) - b[::2, ::2]) ** 2))


S, P = [], []
for i in range(n):
    lo, hi = 1.0, 1.25
    for _ in range(26):   # sección áurea
        m1, m2 = lo + (hi - lo) * 0.382, lo + (hi - lo) * 0.618
        if err(A[i], B[i], m1) < err(A[i], B[i], m2): hi = m2
        else: lo = m1
    s = (lo + hi) / 2; S.append(s)
    P.append(10 * np.log10(255 ** 2 / max(err(A[i], B[i], s), 1e-6)))
S = np.array(S); d = np.diff(S); d2 = np.diff(d)
print(f"cuadros {n} · s: {S[0]:.4f} → {S[-1]:.4f} (máx {S.max():.4f}) · PSNR ajuste mín {min(P):.1f} dB / media {np.mean(P):.1f} dB")
print(f"paso máx {np.abs(d).max():.5f} · retrocesos (< -0,0004): {int((d < -0.0004).sum())} · avances (> +0,0004): {int((d > 0.0004).sum())}"
      f" · |2.ª dif| máx {np.abs(d2).max():.5f} (mediana {np.median(np.abs(d2)):.5f})")
