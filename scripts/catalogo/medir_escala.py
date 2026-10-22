"""medir_escala.py — ¿cuánto cambió el ENCUADRE entre dos instantes de un video? (verificación numérica del catálogo).

    python scripts/catalogo/medir_escala.py <video> <t_a> <t_b> [<t_c> ...]

Estima, con ORB + estimateAffinePartial2D, la escala relativa de cada instante contra el primero (1,00 = igual) y la
diferencia media de píxeles. Sirve donde un modelo de visión chico no distingue un zoom del 10-20 %.
"""
import subprocess
import sys

import cv2
import numpy as np


def cuadro(v, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", v, "-frames:v", "1", "-vf", "scale=540:-1",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    return cv2.imdecode(np.frombuffer(r.stdout, np.uint8), cv2.IMREAD_GRAYSCALE)


v = sys.argv[1]
ts = [float(x) for x in sys.argv[2:]]
base = cuadro(v, ts[0])
orb = cv2.ORB_create(1500)
kb, db = orb.detectAndCompute(base, None)
for t in ts[1:]:
    f = cuadro(v, t)
    kf, df = orb.detectAndCompute(f, None)
    esc = None
    if db is not None and df is not None:
        m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(db, df)
        if len(m) >= 12:
            A, _ = cv2.estimateAffinePartial2D(np.float32([kb[x.queryIdx].pt for x in m]), np.float32([kf[x.trainIdx].pt for x in m]))
            if A is not None:
                esc = float(np.hypot(A[0, 0], A[1, 0]))
    dif = float(np.abs(base.astype(int) - f.astype(int)).mean())
    print(f"t={t:.2f} vs t={ts[0]:.2f}: escala {esc if esc is None else round(esc, 3)} · dif media {dif:.1f}")
