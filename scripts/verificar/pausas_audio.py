# -*- coding: utf-8 -*-
"""pausas_audio.py — las MINIPAUSAS reales de la voz (medidas en la onda, no en Whisper) y si un instante dado
cae en una.

    python scripts/verificar/pausas_audio.py <video|audio> [--min-ms 50] [--db 28]
    python scripts/verificar/pausas_audio.py <video> --en 2.47 7.04 9.40     # ¿cada instante está en una pausa?

⛔ POR QUÉ (Leandro 27-09): *«toda decisión en edición está ligada al guión/audio. el pip croma no lo puedes
switchear cuando se te plazca, sino en una minipausa o recorte por lo menos»*. Whisper pega las palabras (el
`e` de una = el `s` de la siguiente), así que las pausas NO se ven en el transcript: se miden en la envolvente.
Minipausa = tramo de ≥ `--min-ms` con el nivel ≥ `--db` dB por debajo del percentil 90 de la voz (envolvente RMS
de 10 ms). Devuelve [inicio, fin, ms, dB] por pausa; con `--en`, para cada instante la pausa que lo contiene o
la más cercana y a cuántos ms.
"""
import argparse
import subprocess
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
SR = 16000
VENT = 0.010


def envolvente(ruta):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = int(SR * VENT)
    k = len(a) // n
    rms = np.sqrt((a[:k * n].reshape(k, n) ** 2).mean(1) + 1e-12)
    return 20 * np.log10(rms)


def pausas(db, min_ms=50, bajo=28):
    ref = np.percentile(db, 90)
    silencio = db < ref - bajo
    out, i = [], 0
    while i < len(silencio):
        if silencio[i]:
            j = i
            while j < len(silencio) and silencio[j]:
                j += 1
            ms = (j - i) * VENT * 1000
            if ms >= min_ms:
                out.append((i * VENT, j * VENT, ms, float(db[i:j].mean())))
            i = j
        else:
            i += 1
    return out, ref


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("media")
    ap.add_argument("--min-ms", type=float, default=50)
    ap.add_argument("--db", type=float, default=28)
    ap.add_argument("--en", nargs="*", type=float)
    a = ap.parse_args()
    db = envolvente(a.media)
    ps, ref = pausas(db, a.min_ms, a.db)
    if not a.en:
        print(f"# voz p90 {ref:.1f} dB · {len(ps)} minipausas (≥{a.min_ms:.0f} ms, ≥{a.db:.0f} dB abajo)")
        for s, e, ms, lv in ps:
            print(f"  {s:7.2f}-{e:7.2f}  {ms:5.0f} ms  {lv:6.1f} dB")
        return 0
    rojo = 0
    for t in a.en:
        dentro = [p for p in ps if p[0] - 0.02 <= t <= p[1] + 0.02]
        if dentro:
            s, e, ms, _ = dentro[0]
            print(f"  ✓ {t:6.2f}s EN minipausa {s:.2f}-{e:.2f} ({ms:.0f} ms)")
        else:
            rojo += 1
            cer = min(ps, key=lambda p: min(abs(p[0] - t), abs(p[1] - t))) if ps else None
            print(f"  !! {t:6.2f}s EN PLENA VOZ" + (f" · minipausa más cercana {cer[0]:.2f}-{cer[1]:.2f} ({cer[2]:.0f} ms, a "
                                                   f"{min(abs(cer[0]-t), abs(cer[1]-t))*1000:.0f} ms)" if cer else ""))
    return 1 if rojo else 0


if __name__ == "__main__":
    sys.exit(main())
