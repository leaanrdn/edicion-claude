# -*- coding: utf-8 -*-
"""test_plan_broll_founder.py — «cada 3 s de a-roll pasa algo» (GONZA_5S / HUECO) es regla FOUNDER: fuera de FOUNDER el
plan de b-roll lo AVISA, no lo da rojo (12-11, H74).

Copia la forma de test_bajadas_a_pieza.py (chk + fallas + exit 1). Lo que rompía:
  `plan_broll.py` daba ROJO `GONZA_5S` («> 3 s de Gonza solo») en CUALQUIER pieza, y el aviso HUECO decía «huecos_broll del
  cierre lo da ROJO»; pero el cierre corre huecos_broll SÓLO en FOUNDER (`cierre_pieza.py`: `"FOUNDER" in Path(tanda).parts`).
  En renovadas/réplicas (H29 ad2, H70 ad4, R74 ad2 09-10) el coordinador tenía que DECLARAR `GONZA_5S` a mano en el plan
  para un rojo que el cierre nunca iba a dar. Ahora: UNA condición `scripts/comun/tipo_pieza.es_founder(tanda)` que usan el
  cierre y el plan; fuera de FOUNDER GONZA_5S/HUECO van como aviso informativo.
Corre plan_broll EN SECO (`--plan <copia temporal>` sin `--aplicar`: no escribe split.json, ficha ni ledger) con el plan
real de la pieza SIN la declaración de GONZA_5S. No toca H74.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
DL = EDIC.parent
PB = EDIC / "scripts" / "banco" / "plan_broll.py"

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


# ---------------------------------------------------------------- 1 · la condición única
try:
    from comun.tipo_pieza import es_founder  # noqa: E402
except ImportError as e:
    es_founder = None
    chk("existe scripts/comun/tipo_pieza.es_founder(tanda)", False, f"({e})")
if es_founder:
    chk("es_founder: Downloads/FOUNDER/FOUNDER-CUERPO-H69-UM y «FOUNDER/FOUNDER-R4-ANG» → sí",
        es_founder(DL / "FOUNDER" / "FOUNDER-CUERPO-H69-UM") and es_founder("FOUNDER/FOUNDER-R4-ANG"))
    chk("es_founder: Downloads/H74 · H70-LEAN · «A - ÁNGULOS FOUNDER-…» (no está bajo FOUNDER/) → no",
        not any(es_founder(DL / n) for n in ("H74", "H70-LEAN", "A - ÁNGULOS FOUNDER-20261006T205617Z-1-001")))
src_c = (EDIC / "scripts" / "verificar" / "cierre_pieza.py").read_text(encoding="utf-8")
chk("cierre_pieza usa tipo_pieza.es_founder (no su propio `\"FOUNDER\" in …parts`)",
    "es_founder(" in src_c and '"FOUNDER" in Path(str(tanda)).parts' not in src_c)


# ---------------------------------------------------------------- 2 · plan_broll en seco, sin la declaración
def plan_sin_gonza(proy, pieza):
    """salida de plan_broll con el _PLAN-BROLL.json real de la pieza menos `declarado.GONZA_5S` (copia temporal)."""
    plan = json.loads((DL / proy / pieza / "_PLAN-BROLL.json").read_text(encoding="utf-8"))
    (plan.get("declarado") or {}).pop("GONZA_5S", None)
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "_PLAN-BROLL.json"
        f.write_text(json.dumps(plan, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([sys.executable, str(PB), proy, pieza, "--plan", str(f)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", cwd=str(EDIC), timeout=600)
    return r.stdout + r.stderr


ROJO = re.compile(r"^\s*!! GONZA_5S", re.M)
if (DL / "H70-LEAN" / "ad4" / "_PLAN-BROLL.json").exists():
    out = plan_sin_gonza("H70-LEAN", "ad4")
    chk("H70 ad4 (renovada, no FOUNDER) sin declarar: GONZA_5S NO es rojo", not ROJO.search(out),
        f"→ {[l.strip()[:90] for l in out.splitlines() if 'GONZA_5S' in l]}")
    chk("H70 ad4: el hueco > 3 s sigue AVISADO (informativo)", bool(re.search(r"⚠ GONZA_5S .*8\.0 s", out)),
        f"→ {[l.strip()[:90] for l in out.splitlines() if 'GONZA_5S' in l]}")
    chk("H70 ad4: el aviso HUECO no dice «lo da ROJO» (el cierre no corre huecos_broll fuera de FOUNDER)",
        not re.search(r"⚠ HUECO .*lo da ROJO", out), f"→ {[l.strip()[:110] for l in out.splitlines() if '⚠ HUECO' in l]}")
if (DL / "FOUNDER" / "FOUNDER-CUERPO-H69-UM" / "ad1" / "_PLAN-BROLL.json").exists():
    out = plan_sin_gonza("FOUNDER/FOUNDER-CUERPO-H69-UM", "ad1")
    chk("FOUNDER-CUERPO-H69-UM ad1 sin declarar: GONZA_5S SIGUE rojo (la regla FOUNDER no cambia)", bool(ROJO.search(out)),
        f"→ {[l.strip()[:90] for l in out.splitlines() if 'GONZA_5S' in l]}")
    chk("FOUNDER ad1: el aviso HUECO sigue diciendo que el cierre lo da ROJO", bool(re.search(r"⚠ HUECO .*lo da ROJO", out)))

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
