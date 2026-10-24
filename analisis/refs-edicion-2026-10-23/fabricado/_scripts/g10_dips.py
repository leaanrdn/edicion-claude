"""g10: valles de energía de un material. Uso: python g10_dips.py <clave> [umbral=0.2]"""
import sys
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from g10_fin import *

k = sys.argv[1]; th = float(sys.argv[2]) if len(sys.argv) > 2 else 0.2
p, t0, d = M[k]
e = env(p); ref = np.percentile(e, 90)
s = np.convolve(e, np.ones(3) / 3, 'same') / ref
out = []; i = 0
while i < len(s):
    if s[i] < th:
        j = i
        while j < len(s) and s[j] < th:
            j += 1
        out.append((round(i * .02, 2), round(j * .02, 2), round(float(s[i:j].min()), 2)))
        i = j
    else:
        i += 1
print(k, 'tramo', t0, round(t0 + d, 2), 'valles(ini,fin,min):', [o for o in out if o[1] > t0 - 0.3 and o[0] < t0 + d + 3.5])
