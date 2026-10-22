"""energia_ventana.py — RMS (dB) cada 10 ms de una ventana de un clip crudo, para ubicar fin audible / ruidos.

    python scripts/verificar/energia_ventana.py <clip.mp4> <t0> <t1> [--umbral -40]

Imprime una línea por 20 ms (máx de 10 ms) y al final: último instante sobre el umbral y tramos sobre umbral.
"""
import subprocess, sys
import numpy as np

clip, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
um = float(sys.argv[sys.argv.index('--umbral') + 1]) if '--umbral' in sys.argv else -40.0
r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', clip, '-vn', '-ac', '1',
                    '-ar', '16000', '-f', 's16le', '-'], capture_output=True)
x = np.frombuffer(r.stdout, dtype=np.int16).astype(np.float64) / 32768
n = 160
db = []
for i in range(0, len(x) - n + 1, n):
    v = np.sqrt(np.mean(x[i:i + n] ** 2)) + 1e-9
    db.append(20 * np.log10(v))
db = np.array(db)
for i in range(0, len(db) - 1, 2):
    print('%.3f %6.1f' % (t0 + i * 0.01, max(db[i], db[i + 1])))
on = db > um
tr, ini = [], None
for i, o in enumerate(on):
    if o and ini is None: ini = i
    if not o and ini is not None: tr.append((t0 + ini * .01, t0 + i * .01)); ini = None
if ini is not None: tr.append((t0 + ini * .01, t0 + len(on) * .01))
print('tramos sobre %.0f dB:' % um, ' '.join('%.2f-%.2f' % t for t in tr))
