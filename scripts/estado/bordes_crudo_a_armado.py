# -*- coding: utf-8 -*-
"""bordes_crudo_a_armado.py — pasa tiempos del plan (CRUDO de cada clip) al ARMADO de la pieza, a la grilla de cuadros (28-10, EDITOR H68-DD).

    python scripts/estado/bordes_crudo_a_armado.py <TANDA> <pieza> <take>:<t_crudo> [<take>:<t_crudo> …]
    ej.: python scripts/estado/bordes_crudo_a_armado.py FOUNDER/FOUNDER-CUERPO-H68-DD ad1 0:3.90 0:5.72 1:2.40

Por cada borde: armado (s), si cae en un CORTE (pausa recortada → t = punto del corte) o es libre, cuadro floor/ceil/round
(30 fps) y la energía de la voz en ese instante (dB) + el valle más cercano (±80 ms). Mapeo = `timeline.json` takes[].removed
(igual que `scripts/comun/cortes_aroll.cortes`). Regla de borde (bordes_broll): croma/PIP ENTRA <= floor(corte), SALE >= ceil;
split<->split y croma<->croma se tocan = exentos. Take 0 = 01.mp4 (out0 0); take 1 = 02.mp4 (CTA, out0 = largo del cuerpo armado).
Sólo lee; no escribe nada."""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E / "scripts" / "comun"))
import tanda_nombre as TN  # noqa: E402

FPS = 30


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    edit = TN.dl_o(sys.argv[1], True).resolve() / sys.argv[2] / "edit"
    tl = json.loads((edit / "timeline.json").read_text(encoding="utf-8"))

    def mapa(take_i, t):
        tk = tl["takes"][take_i]
        o0, c0, prev = tk["out0"], tk.get("cut0") or 0.0, 0.0
        for a, b in sorted(tk["removed"]):
            a2, b2 = max(a, c0), max(b, c0)
            if b2 <= a2:
                continue
            if t <= a2:
                break
            if t < b2:
                return o0 + (a2 - c0 - prev), "CORTE"
            prev += b2 - a2
        return o0 + (t - c0 - prev), "libre"

    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(edit / "av_nosubs.mp4"), "-vn", "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.float32)
    n = len(a) // 160
    db = 20 * np.log10(np.sqrt((a[:n * 160].reshape(n, 160) ** 2).mean(axis=1) + 1e-12) + 1e-9)
    print(f"{'take:crudo':>11s} {'armado':>8s} {'tipo':>6s} {'f=t*30':>8s} floor ceil round | dB@t   valle±80ms")
    for arg in sys.argv[3:]:
        ti, t = arg.split(":")
        ta, tipo = mapa(int(ti), float(t))
        f = ta * FPS
        i0, i1 = max(int(round((ta - .08) * 100)), 0), int(round((ta + .08) * 100)) + 1
        k = int(np.argmin(db[i0:i1])) + i0
        e = db[min(max(int(round(ta * 100)), 0), n - 1)]
        print(f"{arg:>11s} {ta:8.4f} {tipo:>6s} {f:8.2f} {math.floor(f + 1e-6):5d} {math.ceil(f - 1e-6):4d} {round(f):5d} | {e:6.1f}  {k / 100:6.2f}s {db[k]:6.1f}")


if __name__ == "__main__":
    main()
