# -*- coding: utf-8 -*-
"""Qué hay LIBRE en el banco de b-roll, carpeta por carpeta, cruzado contra el ledger.

    python scripts/verificar/banco_libre.py                      # inventario completo
    python scripts/verificar/banco_libre.py oido/circulacion …   # los nombres de esas carpetas

⛔ SE CRUZA ANTES DE ELEGIR, no después: el ledger lo chequea el `build`, o sea que un clip ya
usado se rechaza **al final de todo el trabajo**.
⛔ Y el ledger se lee por `videos → {reno: {clips: [...]}}`. Leer las claves de la raíz da «todo
libre» — me pasó.
⚠ El ledger sólo tiene lo ya CERRADO: los clips usados en la sesión en curso hay que llevarlos
a mano. Un clip entra **una vez por cuenta**.

⚠ Y «libre» ≠ «usable»: en toda carpeta con **menos de 7 libres** hay que mirarlos TODOS por frame
(`hoja_escasos.py`). Medido: `medico/ugc` decía 3 libres y son **0**. `IMPREVISTOS.md` §5.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
B = Path.home() / "Downloads" / "BANCO CLIPS MENTRA LABS"
LED = Path.home() / "Downloads" / "EdicionClaude" / "MENTRALABS B-ROLL" / "_LEDGER.json"

if not B.exists():
    sys.exit(f"!! no existe el banco en {B}")
led = json.loads(LED.read_text(encoding="utf-8")) if LED.exists() else {}
usados = {Path(str(r)).name for v in (led.get("videos") or {}).values()
          for r in (v.get("clips") or [])}

# `--tanda R64`: suma lo usado en la tanda EN CURSO, que el ledger recién ve al cerrarla
# (job.json · compose.json · storyboard.json de Downloads/<TANDA>/*/edit/). Sin esto, en R64-c4
# salían «libres» 7 clips que ya estaban en c1/c2/c3/c6.
_args = sys.argv[1:]
if "--tanda" in _args:
    import re
    _i = _args.index("--tanda")
    _tanda = _args[_i + 1]
    del _args[_i:_i + 2]
    _n0 = len(usados)
    for js in (Path.home() / "Downloads" / _tanda).glob("*/edit/*.json"):
        if js.name in ("timeline.json", "timeline_raw.json"):
            continue
        for m in re.findall(r'[^"/\\]+\.mp4', js.read_text(encoding="utf-8", errors="ignore")):
            usados.add(m)
    print(f"tanda {_tanda}: +{len(usados) - _n0} clips usados en la tanda en curso")
sys.argv[1:] = _args

def _sufijos(nombre):
    """El nombre y cada cola tras un «__»: el banco nuevo re-publicó clips viejos con prefijo
    (`CEREBRO__…`, `adulto__…`) y el ledger los tiene con el nombre pelado. Sin esto, la copia
    con prefijo de un clip YA USADO sale «libre» (R64: 7 de los 10 candidatos de c4)."""
    partes = nombre.split("__")
    return {"__".join(partes[i:]) for i in range(len(partes))}


usados_nucleo = set().union(*(_sufijos(u) for u in usados)) if usados else set()


def _usado(nombre):
    return bool(_sufijos(nombre) & usados_nucleo)


libres, total = defaultdict(list), defaultdict(int)
for p in B.rglob("*.mp4"):
    if "_DESCARTADOS" in p.parts or "_DUPLICADOS" in p.parts:   # _DUPLICADOS: 30 tomas enteras apartadas 2026-09-24
        continue
    c = "/".join(p.relative_to(B).parts[:-1])
    total[c] += 1
    if not _usado(p.name):
        libres[c].append(p)

n_lib = sum(len(v) for v in libres.values())
print(f"ledger: {len(usados)} clips ya usados")
print(f"banco : {sum(total.values())} clips · {n_lib} libres\n")

pedidas = sys.argv[1:]
if not pedidas:
    print(" libres / total   carpeta")
    for c in sorted(total):
        n = len(libres.get(c, []))
        flag = "   ⚠ mirar TODOS por frame" if 0 < n < 7 else ("   ⛔ sin material" if n == 0 else "")
        print(f"   {n:3} / {total[c]:3}     {c}{flag}")
else:
    for c in pedidas:
        ps = libres.get(c, [])
        print(f"\n=== {c}  ({len(ps)} libres de {total.get(c,0)})")
        if 0 < len(ps) < 7:
            print("    ⚠ carpeta ESCASA: mirar todos por frame antes de recomendar")
        for p in sorted(ps, key=lambda x: x.name.lower()):
            print(f"   {p.name}")
