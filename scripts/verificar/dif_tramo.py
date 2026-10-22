"""dif_tramo.py — mediana de |entregable − base| (misma métrica que bordes_broll) por cuadro, para ver el margen de un tramo.

    python scripts/verificar/dif_tramo.py <entregable.mp4> <base.mp4> <t0> <t1> [full|split|verde|verde-esq]

Imprime t, mediana (umbral de bordes_broll = 14). Sirve cuando bordes_broll dice «B-ROLL AUSENTE» y se sospecha que el
b-roll es parecido en tono al a-roll (diferencia bajo el umbral) y no que falte.
"""
import subprocess, sys
import numpy as np

sys.path.insert(0, __file__.rsplit("scripts", 1)[0] + "scripts/verificar")
from bordes_broll import leer, zona, FPS  # noqa

v, b, t0, t1 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
modo = sys.argv[5] if len(sys.argv) > 5 else "full"
V, B = leer(v), leer(b)
n = min(len(V), len(B))
z = zona(modo)
for f in range(int(t0 * FPS), min(int(t1 * FPS) + 1, n)):
    print("%.3f %5.1f" % (f / FPS, float(np.median(np.abs(V[f] - B[f])[z]))))
