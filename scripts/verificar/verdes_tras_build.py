# -*- coding: utf-8 -*-
"""verdes_tras_build.py — FRENO después de un (re)build: si la pieza tenía PANTALLAS VERDES / fondos / esquina compuestos
APARTE (`edit/compose.json` inserts o `edit/_broll_extra.json` tramos «fondo»/«esquina»), el build acaba de BORRARLOS.

    python scripts/verificar/verdes_tras_build.py <TANDA> <adN>     (lo corre `editar.py` al final del paso `build`)

07-10 (R4-MADRE ad5 y ad6): una corrección con `editar.py --desde build` re-armó el split y entregó SIN las pantallas
verdes (M6: 3 tramos al 0-9 %; Leandro lo vio). Este paso sale 1 con la receta, para que nadie siga de largo:
  compuesto con verdes (marco_pip con `compose.json`, o el `_compose/compuesto_verde.mp4` guardado) → copiarlo a
  `av_nosubs_prebroll.mp4` → `split_aroll.py <edit> --job` → `zoom_tramos.py --aplicar` → música diferida si la había
  → `editar.py <T> <adN> --desde qa_build`. Las mattes se desfasan si el build cambió el largo: medir el offset (PSNR).
Sale 0 si la pieza no tiene composición aparte (primer build, piezas sin pantalla verde).
"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    e = Path(sys.argv[1]) / sys.argv[2] / "edit"
    if not e.exists():
        e = Path(__file__).resolve().parents[3] / sys.argv[1] / sys.argv[2] / "edit"
    verdes = []
    c = e / "compose.json"
    if c.exists():
        verdes += [(x["t0"], x["t1"]) for x in json.loads(c.read_text(encoding="utf-8")).get("inserts", [])]
    b = e / "_broll_extra.json"
    if b.exists():
        verdes += [(x["t0"], x["t1"]) for x in json.loads(b.read_text(encoding="utf-8")).get("tramos", [])
                   if x.get("tipo") in ("fondo", "esquina", "verde")]
    if not verdes:
        print("verdes_tras_build: la pieza no tiene composición aparte — sigue")
        return 0
    print(f"!! ROJO verdes_tras_build: el build acaba de BORRAR {len(verdes)} tramo(s) de pantalla verde/fondo compuestos "
          f"aparte ({', '.join(f'{a:.2f}-{b:.2f}' for a, b in sorted(verdes)[:6])}…).")
    print("   Re-aplicá la composición ANTES de seguir (receta en el docstring de este script y en IMPREVISTOS 07-10) y "
          "después `editar.py <T> <adN> --desde qa_build`. Verificá con `scripts/verificar/bordes_broll.py`.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
