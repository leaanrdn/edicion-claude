"""cabeza_en_panel.py — REGLA 22-10 (Leandro): en PANTALLA DIVIDIDA la cabeza del a-roll va CENTRADA en su mitad
(vertical y horizontal). Mide, por plano de `edit/split.json` (orden clip_arriba: persona abajo; si no, arriba), la
cabeza (pelo -> menton, YuNet CPU sobre `av_nosubs_prebroll.mp4`) y dice cuanto BAJAR (delta) para que su centro caiga
en el centro del panel de la persona, mas el desvio horizontal (centro x vs 540).
Uso (.venv-voz): cabeza_en_panel.py <tanda> <pieza> [--delta-actual]   (con --delta-actual lee el log _split_aroll.log
y muestra donde cae el centro con el delta vigente). Sin escribir nada. pelo = cara.y - 0,10*alto ; menton = cara.y + alto.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pelo_aroll as P  # noqa: E402

DL = Path.home() / "Downloads"


def resolver(tanda, pieza):
    for base in (DL / "FOUNDER" / tanda, DL / tanda, Path(tanda)):
        if (base / pieza / "edit").exists():
            return base / pieza / "edit"
    sys.exit(f"!! no encuentro {tanda}/{pieza}/edit")


def cabezas(edit, t0, t1, paso=0.25):
    import cv2
    src = P.fuente_aroll(edit)
    yn = cv2.FaceDetectorYN.create(str(P.MODELO), "", (P.W, P.H), 0.7, 0.3, 5000)
    n = max(1, int(round((t1 - t0) / paso)))
    out = []
    for fr in P._cuadros(src, t0, paso, n):
        _, caras = yn.detect(fr)
        if caras is None:
            continue
        caras = [q for q in caras if q[2] >= 0.08 * P.W and (q[1] + q[3] / 2) < P.H * 0.6]   # misma condicion que pelo_aroll
        if not caras:
            continue
        r = max(caras, key=lambda q: q[2] * q[3])
        x, y, w, h = [float(v) for v in r[:4]]
        out.append(((y - 0.10 * h) * 2, (y + h) * 2, (x + w / 2) * 2))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza")
    ap.add_argument("--delta-actual", action="store_true")
    a = ap.parse_args()
    edit = resolver(a.tanda, a.pieza)
    S = json.load(open(edit / "split.json", encoding="utf-8"))
    cy = int(S.get("costura_y", 960))
    actuales = []
    if a.delta_actual and (edit / "_split_aroll.log").exists():
        actuales = [int(m) for m in re.findall(r"delta (\d+),", (edit / "_split_aroll.log").read_text(encoding="utf-8"))]
    for k, p in enumerate(S["planos"]):
        lst = cabezas(edit, p["t0"], p["t1"])
        if not lst:
            print(f"plano {k}: sin cara medible"); continue
        pelo = min(c[0] for c in lst); men = max(c[1] for c in lst); cx = float(np.mean([c[2] for c in lst]))
        if p.get("orden") == "clip_arriba":
            p0, p1 = cy, 1920
        else:
            p0, p1 = 0, cy
        centro_panel = (p0 + p1) / 2
        centro_cab = (pelo + men) / 2
        delta_ideal = round(centro_panel - centro_cab)
        linea = (f"plano {k} {p['t0']}-{p['t1']}: cabeza pelo {pelo:.0f} menton {men:.0f} (centro {centro_cab:.0f}) · panel {p0}-{p1} "
                 f"centro {centro_panel:.0f} · delta ideal {delta_ideal} · centro x {cx:.0f} (Δ{cx - 540:+.0f} vs 540)")
        if k < len(actuales):
            d = actuales[k]
            linea += f" · delta vigente {d} -> centro {centro_cab + d:.0f} (Δ{centro_cab + d - centro_panel:+.0f}), menton a {p1 - (men + d):.0f} px del borde"
        print(linea)


main()
