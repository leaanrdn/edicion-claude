# -*- coding: utf-8 -*-
"""tono_planos.py — tinnitus (4000 Hz) por TRAMO con nivel propio (FUERTE / SUAVE), sobre el audio de un mp4 ya hecho.

Nace en H60 ad3 (20-10): «tono FUERTE sobre 03a y tono SUAVE sobre 03b» — `sonido_broll.py` sólo sabe poner UN tono en el
primer clip que cubre la palabra «zumbido». Acá el tramo y el nivel se dicen a mano. Nunca dos tonos a la vez (se valida).
Sólo re-mezcla el AUDIO (el video va copiado). El nivel se MIDE: voz = RMS de los 50 ms más fuertes del tramo (como sonido_broll).

  python scripts/componer/tono_planos.py <entrada.mp4> <salida.mp4> --tramo T0 T1 DB [--tramo T0 T1 DB …] [--dry]

DB = dB POR DEBAJO de la voz del tramo (fuerte ≈ 4, normal 12, suave ≈ 20). Fades 0,06 s entrada / 0,25 s salida.
"""
import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
SR = 48000
TONO = next((p for p in (EDIC / "SONIDOS" / "tinnitus-4000hz.mp3", EDIC / "SONIDOS" / "sonido tinnitus" / "tinnitus-4000hz.mp3")
             if p.exists()), None)


def leer(path, t0=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t0)] + (["-t", str(dur)] if dur else []) + \
          ["-i", str(path), "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def rms_db(x):
    return 20 * np.log10(max(float(np.sqrt(np.mean(x ** 2))), 1e-9))


def voz_db(mix, t0, t1):
    seg = mix[int(t0 * SR):int(t1 * SR)].mean(axis=1)
    w = int(0.05 * SR)
    r = [rms_db(seg[i:i + w]) for i in range(0, max(len(seg) - w, 1), w)]
    return float(np.mean(sorted(r)[-3:])) if r else -30.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("--tramo", nargs=3, action="append", type=float, metavar=("T0", "T1", "DB"), required=True)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    if TONO is None:
        print("!! no encuentro SONIDOS/tinnitus-4000hz.mp3"); return 1
    tr = sorted(a.tramo)
    for (a0, a1, _), (b0, b1, _) in zip(tr, tr[1:]):
        if b0 < a1:
            print(f"!! los tramos se pisan ({a0}-{a1} y {b0}-{b1}): nunca dos tonos a la vez"); return 1
    mix = leer(a.entrada)
    out = mix.copy()
    for t0, t1, db in tr:
        d = t1 - t0
        tono = leer(TONO, 0, d)
        if len(tono) < int(d * SR):
            tono = np.tile(tono, (int(d * SR) // max(len(tono), 1) + 1, 1))[:int(d * SR)]
        ref = voz_db(mix, t0, t1)
        tono = tono * 10 ** ((ref - db - rms_db(tono)) / 20)
        n = len(tono)
        fi, fo = int(0.06 * SR), int(0.25 * SR)
        env = np.ones(n, dtype=np.float32)
        env[:fi] = np.linspace(0, 1, fi)
        env[-fo:] = np.minimum(env[-fo:], np.linspace(1, 0, fo))
        tono = tono * env[:, None]
        i0 = int(t0 * SR)
        k = min(n, len(out) - i0)
        out[i0:i0 + k] += tono[:k]
        print(f"   tono {t0:.2f}-{t1:.2f} s · voz {ref:.1f} dB · {db:g} dB bajo la voz")
    pk = float(np.max(np.abs(out)))
    if pk > 0.98:
        out *= 0.98 / pk
        print(f"   (pico {pk:.2f} → normalizado)")
    if a.dry:
        return 0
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
