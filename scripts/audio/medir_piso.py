"""Piso de ruido de cada .wav de una carpeta: cuánto queda en las pausas vs. la voz.

    python scripts/audio/medir_piso.py <carpeta>

Ventanas de 50 ms: piso = percentil 10 (pausas), voz = percentil 90. «voz-piso» alto = más limpio.
Sirve para comparar muestras de `aislar_voz.py` sin escuchar; el oído decide si la voz quedó metálica.
"""
import sys
from pathlib import Path

import numpy as np
import soundfile as sf


def medir(f):
    x, sr = sf.read(str(f))
    if x.ndim > 1:
        x = x.mean(1)
    n = int(sr * 0.05)
    fr = x[: len(x) // n * n].reshape(-1, n)
    r = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    return np.percentile(r, 10), np.percentile(r, 90)


def main():
    carpeta = Path(sys.argv[1])
    print(f"{'archivo':46} {'piso':>7} {'voz':>7} {'voz-piso':>9}")
    for f in sorted(carpeta.glob("*.wav")):
        lo, hi = medir(f)
        print(f"{f.name[:46]:46} {lo:7.1f} {hi:7.1f} {hi - lo:9.1f}")


if __name__ == "__main__":
    main()
