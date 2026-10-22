# -*- coding: utf-8 -*-
"""aroll_escala.py — GATE del cierre NO DECLARABLE (21-10, Leandro, H36 ad1: «ERROR DE ENCUADRE, NO DEBE IR JAMAS»).

    python scripts/verificar/aroll_escala.py <proy> <adN> [--split X.json]     (rc 0 verde · rc 1 ROJO)

REGLA (reglas/FOUNDER-GRABACION-REAL.md 12-10 H26 ad7, 13-10 H32 ad7, 21-10): JAMAS se achica el encuadre original del a-roll
(nada de `bajar_aroll_titular`, ni borde blureado/espejado alrededor). ROJO si `edit/split.json` tiene un plano con
`titular_bajo`, un clip `*titular_bajo*`, o escala/zoom_aroll/scale < 1,0. Sin split.json = verde (no aplica).
"""
import argparse
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
CLAVES_ESCALA = ("escala", "scale", "zoom_aroll", "aroll_escala")


def rojos_de(split):
    out = []
    for i, p in enumerate(split.get("planos", []) if isinstance(split, dict) else []):
        if not isinstance(p, dict):
            continue
        t = f"plano {i} ({p.get('t0')}-{p.get('t1')}s)"
        if p.get("titular_bajo"):
            out.append(f"{t}: titular_bajo (a-roll achicado con borde blureado)")
        if "titular_bajo" in str(p.get("clip", "")).lower():
            out.append(f"{t}: clip de titular bajo ({Path(str(p['clip'])).name})")
        for k in CLAVES_ESCALA:
            try:
                if k in p and float(p[k]) < 0.999:
                    out.append(f"{t}: {k}={p[k]} < 1,0 (a-roll achicado)")
            except (TypeError, ValueError):
                pass
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza"); ap.add_argument("--split")
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import tanda_nombre as _TN
        tdir = _TN.dl_dir(a.tanda)
    sj = Path(a.split) if a.split else tdir / a.pieza / "edit" / "split.json"
    if not sj.exists():
        print(f"aroll_escala {a.tanda} {a.pieza}: OK - sin split.json (no aplica)")
        return 0
    try:
        S = json.loads(sj.read_text(encoding="utf-8"))
    except Exception as ex:
        print(f"aroll_escala {a.tanda} {a.pieza}: ROJO - no pude leer {sj}: {ex}")
        return 1
    r = rojos_de(S)
    if r:
        print(f"aroll_escala {a.tanda} {a.pieza}: ROJO - a-roll achicado (JAMAS, reglas 12-10/13-10/21-10); "
              "`bajar_aroll_titular.py --quitar` y rehacer desde plan_broll/split")
        for x in r:
            print("   - " + x)
        return 1
    print(f"aroll_escala {a.tanda} {a.pieza}: OK - ningun tramo de a-roll achicado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
