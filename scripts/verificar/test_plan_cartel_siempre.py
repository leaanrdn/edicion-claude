# -*- coding: utf-8 -*-
"""test_plan_cartel_siempre.py — ninguna receta del plan de edición es «SIN cartel» (12-11, Leandro: «cambialo»).

Copia la forma de test_ficha_cartel.py (chk + fallas + exit 1). Lo que rompía:
  `scripts/plan/catalogo_plan.json` tenía `"cartel": "nunca"` en las recetas A · C · D · FA, y `plan_edicion.py`
  (armar: «nunca» → SIN · validar: «la receta X es SIN cartel» si traía cartel) lo hacía cumplir. Choca con
  SUBS-CARTELES-OVERLAYS § 29-10 20:2x: cartel / texto estático en TODOS los videos. Leandro (12-11) decidió que mande
  la regla 29-10: esas recetas pasan a `"siempre"`.
Ahora: el chequeo vive en `plan_edicion.rojos_cartel(n, r, rc, c)` (lo usa `validar`): un video sin cartel es ROJO
en cualquier receta; `mayuscula_sin_sub` sigue exigiendo MAYUSCULA.

    python scripts/verificar/test_plan_cartel_siempre.py                                  # catálogo y plan vigentes
    python scripts/verificar/test_plan_cartel_siempre.py <catalogo.json> <plan_edicion.py> # p. ej. los de _viejos (FALLAN)
"""
import importlib.util
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
CATP = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else EDIC / "scripts" / "plan" / "catalogo_plan.json"
SRC = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else EDIC / "scripts" / "plan" / "plan_edicion.py"

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


cat = json.loads(CATP.read_text(encoding="utf-8"))
nunca = [r for r, rc in cat["recetas"].items() if rc.get("cartel") == "nunca"]
chk("catálogo: ninguna receta con \"cartel\": \"nunca\" (29-10: cartel en TODOS)", not nunca, f"→ {nunca}")
chk("catálogo: A · C · D · FA = \"siempre\"",
    all(cat["recetas"].get(r, {}).get("cartel") == "siempre" for r in ("A", "C", "D", "FA")),
    f"→ {[(r, cat['recetas'].get(r, {}).get('cartel')) for r in ('A', 'C', 'D', 'FA')]}")

spec = importlib.util.spec_from_file_location("plan_edicion_t", SRC)
mod = importlib.util.module_from_spec(spec)
sys.path.insert(0, str(EDIC))
try:
    spec.loader.exec_module(mod)
except (SystemExit, Exception) as e:  # un plan_edicion de _viejos no encuentra su catálogo al lado
    pass
rc_fn = getattr(mod, "rojos_cartel", None)
chk("plan_edicion.rojos_cartel existe (el chequeo en UNA función)", rc_fn is not None)
if rc_fn:
    for r in ("A", "B", "C", "D", "E", "FA", "FC"):
        rc = cat["recetas"][r]
        chk(f"receta {r} sin cartel (SIN) → ROJO", bool(rc_fn("H00 v1", r, rc, "SIN")))
        chk(f"receta {r} sin cartel (vacío) → ROJO", bool(rc_fn("H00 v1", r, rc, "")))
    chk("receta A con cartel NEGRA → sin rojo", not rc_fn("H00 v1", "A", cat["recetas"]["A"], "NEGRA"))
    chk("receta FB (mayuscula_sin_sub) con NEGRA → ROJO (sigue exigiendo MAYUSCULA)",
        bool(rc_fn("H00 v1", "FB", cat["recetas"]["FB"], "NEGRA")))
    chk("receta FB con MAYUSCULA → sin rojo", not rc_fn("H00 v1", "FB", cat["recetas"]["FB"], "MAYUSCULA"))
src = SRC.read_text(encoding="utf-8")
chk("armar no traduce ninguna política a SIN", '"nunca": "SIN"' not in src)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
