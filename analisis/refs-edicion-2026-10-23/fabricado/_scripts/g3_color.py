"""g3: color del texto = media del 3 % mas brillante de una caja (lienzo 1080x1920) en el cuadro t. Uso: g3_color.py <video> <t> <x0> <y0> <x1> <y1> [pct=97] [oscuro]"""
import sys
import numpy as np
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
import g3_tools as g

v, t = sys.argv[1], float(sys.argv[2])
x0, y0, x1, y1 = [int(x) for x in sys.argv[3:7]]
pct = float(sys.argv[7]) if len(sys.argv) > 7 else 97
a, _, _ = g.frames(v, t, t + 0.04, 30, 1080)
box = a[0][y0:y1, x0:x1].reshape(-1, 3).astype(float)
lum = box.mean(1)
sel = box[lum >= np.percentile(lum, pct)] if len(sys.argv) <= 8 else box[lum <= np.percentile(lum, 100 - pct)]
print("color", [int(round(c)) for c in sel.mean(0)], "n", len(sel))
