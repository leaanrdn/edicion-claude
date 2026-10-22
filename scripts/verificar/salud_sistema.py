# -*- coding: utf-8 -*-
"""Salud del SISTEMA: ¿todo indexado? ¿callejones sin salida? ¿recursos «cerrados»?

    python scripts/verificar/salud_sistema.py

Tres mediciones, porque son tres preguntas distintas:

  A · MEMORIAS   — recorrido desde `MEMORY.md`. Lo que no se alcanza no existe en la práctica.
                   ⚠ «0 huérfanos» NO alcanza: un archivo puede estar enlazado sólo desde otro
                   que tampoco se alcanza. Hay que RECORRER el grafo.
  B · ROTOS      — referencias a scripts/docs que no existen: al seguirlas, callejón sin salida.
                   Ya pasó: `CLAUDE.md` documentó una regla diciendo «hecho en `asmr61.py`» y ese
                   archivo se fue con su scratchpad.
  C · CERRADOS   — scripts con la ruta de UNA pieza adentro y SIN argumentos. Ante un pedido
                   distinto obligan a reescribir en vez de invocar; fue el 36 % del costo de
                   corregir un defecto.

⚠ NO cuenta como problema que un guión de tanda vieja no esté enlazado: eso es CONTENIDO y se
encuentra por convención de ruta (`guiones/H<NN>/` o `guiones/R<NN>-<DIA>/`), no por enlace.
"""
import re
import sys
from collections import deque
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
R = Path.home() / "Downloads" / "EdicionClaude"
MEM = Path.home() / ".claude" / "projects" / "C--Users-user-Downloads-EdicionClaude" / "memory"
SKILLS = Path.home() / ".claude" / "skills"
REF = re.compile(r"[\w\-./]+\.(?:md|py)")
LINK = re.compile(r"\[[^\]]*\]\(([^)]+\.md)\)|\[\[([a-z0-9-]+)\]\]")
# contenido y archivo: no se indexan, se encuentran por ruta
CONTENIDO = ("_legacy", "_backups", "_archivo", "guiones/", "FINAL/", "MENTRALABS B-ROLL/",
             "broll-style-ref/", "feedback/", "__pycache__", "node_modules")

# ---- A · memorias -----------------------------------------------------------------------------
mem = {p.name for p in MEM.glob("*.md")}
visto, cola = {"MEMORY.md"}, deque(["MEMORY.md"])
while cola:
    p = MEM / cola.popleft()
    if not p.exists():
        continue
    for a, b in LINK.findall(p.read_text(encoding="utf-8", errors="ignore")):
        d = a if a else b + ".md"
        if d in mem and d not in visto:
            visto.add(d); cola.append(d)
inal = sorted(mem - visto)
print(f"A · MEMORIAS: {len(mem)} · alcanzables desde MEMORY.md: {len(visto)}")
print(f"    {'⛔ INALCANZABLES: ' + str(len(inal)) if inal else '✅ todas alcanzables'}")
for f in inal[:20]:
    print(f"       {f}")

# ---- B · referencias rotas --------------------------------------------------------------------
existe = {p.name for b in (R, SKILLS) for p in b.rglob("*.py")
          if "__pycache__" not in p.as_posix()}
existe |= {p.name for p in R.rglob("*.md")} | mem
existe |= {p.name for p in (Path.home() / "Downloads").glob("*.md")}
docs = [p for p in R.glob("*.md")] + list((R / "analisis").glob("*.md"))
rotos = {}
for p in docs:
    t = p.read_text(encoding="utf-8", errors="ignore")
    for m in set(REF.findall(t)):
        n = Path(m).name
        # los comodines del texto («MENTRA-*-como-se-hacen.md») dejan fragmentos: no son refs
        if n.startswith("-") or len(n) < 6:
            continue
        if n not in existe:
            rotos.setdefault(p.name, set()).add(n)
tot_r = sum(len(v) for v in rotos.values())
print(f"\nB · REFERENCIAS ROTAS en los docs de raíz y analisis/: {tot_r}")
for d, v in sorted(rotos.items()):
    print(f"    {d}: {', '.join(sorted(v))}")

# ---- C · scripts cerrados ---------------------------------------------------------------------
PIEZA = re.compile(r"[\\/](?:[RH]\d+|ad\d+|c\d+)[\\/]", re.I)
print("\nC · SCRIPTS: ¿parametrizados o cerrados?")
for nom, base, pat in (("motor  (skills/edicion-aroll)", SKILLS / "edicion-aroll", "**/*.py"),
                       ("repo   (EdicionClaude)", R, "*.py"),
                       ("verificadores (scripts/verificar)", R / "scripts" / "verificar", "*.py")):
    if not base.exists():
        continue
    ab, ce = 0, []
    for p in base.glob(pat):
        if "__pycache__" in p.as_posix():
            continue
        t = p.read_text(encoding="utf-8", errors="ignore")
        if PIEZA.search(t) and "argparse" not in t and "sys.argv" not in t:
            ce.append(p.name)
        else:
            ab += 1
    print(f"    {nom}:  {ab} parametrizados · {len(ce)} cerrados")
    for n in sorted(ce)[:10]:
        print(f"        ⛔ {n}")
