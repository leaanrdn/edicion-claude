"""G8 (23-10): geometria de la cabeza NUESTRA por cuadro desde la alfa del recorte (tramo 4.4-8.2 de ad10/01) -> g8_geom.json.
Cabeza = filas T..T+380 (pelo->mentón aprox.); L/R = extremos de la alfa en la fila T+260 (zona de la cara, sin manos si la mano no sube)."""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_texto import read_frames, W, H
FAB = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
AL = FAB + '_work/g8_tramo_alfa.mp4/g8_tramo_alfa.mp4'
out = []
for n, a in enumerate(read_frames(AL, 0, 3.8)):
    a = a[..., 0] if a.ndim == 3 else a
    m = a > 128
    cols = m[:, 200:900].any(1)
    T = int(np.argmax(cols))
    row = m[T + 260]
    xs = np.nonzero(row[150:950])[0] + 150
    out.append([n, T, int(xs.min()), int(xs.max())])
arr = np.array(out)
json.dump(out, open(FAB + '_work/g8_geom.json', 'w'))
print('cuadros', len(out), 'T med', np.median(arr[:, 1]), 'min/max', arr[:, 1].min(), arr[:, 1].max(), '| L med', np.median(arr[:, 2]), 'R med', np.median(arr[:, 3]))
for i in range(0, len(out), 12):
    print(out[i])
