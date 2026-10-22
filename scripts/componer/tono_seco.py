# -*- coding: utf-8 -*-
"""tono_seco.py — tinnitus 4000 Hz por TRAMO que ENTRA Y SALE EN SECO (sin fundido) y con nivel RELATIVO A LA VOZ DE TODA LA PIEZA.

H60 ad4 v2 (20-10, Leandro 22:10): «el tono entra y sale en seco, que la diferencia de volumen entre ambos sea notoria».
`tono_planos.py` tiene fades fijos (0,06 s entrada / 0,25 s salida) y mide la voz DENTRO del tramo (en un congelado mudo da
cualquier cosa). Éste: referencia = promedio de los 3 cuadros de 50 ms más fuertes de TODO el audio; el tono arranca en el
1.er muestreo del tramo y corta en el último.

  python scripts/componer/tono_seco.py <entrada.mp4> <salida.mp4> --tramo T0 T1 DB [--tramo ...]   (DB = dB bajo la voz)
"""
import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tono_planos import SR, TONO, leer, rms_db  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("salida")
    ap.add_argument("--tramo", nargs=3, action="append", type=float, required=True, metavar=("T0", "T1", "DB"))
    a = ap.parse_args()
    tr = sorted(a.tramo)
    for (a0, a1, _), (b0, b1, _) in zip(tr, tr[1:]):
        if b0 < a1:
            print("!! tramos que se pisan"); return 1
    mix = leer(a.entrada)
    seg = mix.mean(axis=1); w = int(0.05 * SR)
    r = [rms_db(seg[i:i + w]) for i in range(0, len(seg) - w, w)]
    ref = float(np.mean(sorted(r)[-3:]))
    out = mix.copy()
    for t0, t1, db in tr:
        n = int(round((t1 - t0) * SR))
        tono = leer(TONO, 0, t1 - t0)
        if len(tono) < n:
            tono = np.tile(tono, (n // max(len(tono), 1) + 1, 1))
        tono = tono[:n]
        tono = tono * 10 ** ((ref - db - rms_db(tono)) / 20)
        i0 = int(round(t0 * SR)); k = min(n, len(out) - i0)
        out[i0:i0 + k] += tono[:k]
        print(f"   tono SECO {t0:.3f}-{t1:.3f} s · voz {ref:.1f} dB · tono {ref - db:.1f} dB ({db:g} bajo la voz)")
    pk = float(np.max(np.abs(out)))
    if pk > 0.98:
        out *= 0.98 / pk; print(f"   (pico {pk:.2f} normalizado)")
    tmp = Path(a.salida).with_suffix(".tono.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(tmp)],
                   input=out.astype(np.float32).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.entrada, "-i", str(tmp), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", a.salida], check=True)
    tmp.unlink(missing_ok=True)
    print(f"   OK → {a.salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
