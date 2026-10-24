"""g4_onset.py <media> <t0> <t1> : RMS cada 10 ms (para ver cuándo arranca la voz)."""
import sys, subprocess, numpy as np
src, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', src, '-ac', '1', '-ar', '16000',
                    '-f', 's16le', '-'], capture_output=True)
a = np.frombuffer(p.stdout, np.int16).astype(np.float32) / 32768
n = 160
r = [float(np.sqrt((a[i:i + n] ** 2).mean())) for i in range(0, len(a) - n, n)]
mx = max(r) or 1
print(' '.join(f'{t0 + i * 0.01:.2f}:{int(100 * v / mx)}' for i, v in enumerate(r) if i % 2 == 0))
