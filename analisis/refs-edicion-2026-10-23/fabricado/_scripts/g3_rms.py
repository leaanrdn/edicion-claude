"""g3: RMS (dB) cada 30 ms del audio de un tramo. Uso: g3_rms.py <src> <t0> <dur> <centro1,centro2,...>  (tiempos del tramo)"""
import sys, subprocess, numpy as np
src, t0, dur = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(dur), "-i", src, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(float)


def rms(x0, x1):
    s = a[int(x0 * 16000):int(x1 * 16000)]
    return 20 * np.log10(np.sqrt((s ** 2).mean()) + 1) if len(s) else 0


for c in [float(x) for x in sys.argv[4].split(",")]:
    print(c, [round(rms(c - 0.15 + 0.033 * k, c - 0.117 + 0.033 * k)) for k in range(10)])
