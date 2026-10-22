# -*- coding: utf-8 -*-
"""Qué dice un clip, según su transcript. Para juzgar un mapeo con score bajo.

    python scripts/verificar/que_dice.py R64 c5 "hombre hook"
    python scripts/verificar/que_dice.py R64 c2            # todos, con su bloque del job

⛔ CUÁNDO SE USA: `armar_job` coloca TODOS los clips de la carpeta, siempre — no sabe dejar un
bloque vacío. Si el motor entregó **dos tomas de un bloque y ninguna de otro**, la toma que sobra
cae en el bloque vacío con un score bajo. **Score < 0,35 = ese clip no es de ese bloque**; hay que
leer qué dice y sacarlo del job, y pedir el que falta (`IMPREVISTOS.md` §3).
Pasó el mismo día en R64·c2 (0,25) y R64·c5 (0,28) — y en las dos el que faltaba era el bloque de
la FÓRMULA.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _ruta import edit  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
if len(sys.argv) < 3:
    sys.exit(__doc__)
E = edit(sys.argv[1], sys.argv[2])
pats = [p.lower() for p in sys.argv[3:]]
TR = E / "transcripts"
if not TR.exists():
    sys.exit(f"!! no existe {TR} — ¿corriste transcribir?")

bloque = {}
job = E / "job.json"
if job.exists():
    for t in json.loads(job.read_text(encoding="utf-8")).get("takes", []):
        bloque[t["m"]] = (t.get("g") or "")[:70]

for f in sorted(TR.glob("*.json")):
    if pats and not any(p in f.stem.lower() for p in pats):
        continue
    t = json.loads(f.read_text(encoding="utf-8")).get("text", "").strip()
    print(f"--- {f.stem[:50]}")
    if f.stem in bloque:
        print(f"    job  : «{bloque[f.stem]}…»")
    print(f"    dice : {t[:260]}\n")
