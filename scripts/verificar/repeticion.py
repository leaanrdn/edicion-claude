# -*- coding: utf-8 -*-
"""Qué se REPITIÓ en una sesión, y cuánto costó repetirlo.

    python scripts/verificar/repeticion.py                  # la sesión más reciente
    python scripts/verificar/repeticion.py <id-de-sesion>

⛔ POR QUÉ. Repetir es el gasto que menos se nota: cada vuelta cuesta lo mismo que la primera
(~60k eq) y además **suma a la historia, que se vuelve a pagar en cada request posterior**. No
toda repetición es desperdicio —rehacer un build después de un arreglo es necesario— así que se
separan tres clases y sólo dos son grasa:

  · COMANDO IDÉNTICO   mismo string, dos veces → casi siempre grasa (polleo, re-chequeo)
  · ARCHIVO REESCRITO  el mismo .py escrito N veces → parametrizarlo en vez de reescribirlo
  · ARCHIVO RE-LEÍDO   el mismo archivo leído N veces → ya estaba en la historia
  · BUILD por pieza    necesario tras cada arreglo; sólo mirar si el número es alto
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
P = Path.home() / ".claude" / "projects" / "C--Users-user-Downloads-EdicionClaude"
if len(sys.argv) > 1:
    TR = P / f"{sys.argv[1]}.jsonl"
else:
    TR = max(P.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)

cmds, writes, reads, builds = Counter(), Counter(), Counter(), Counter()
n_tool = 0
for linea in TR.open(encoding="utf-8"):
    try:
        d = json.loads(linea)
    except Exception:
        continue
    m = d.get("message") or {}
    if (m.get("role") or d.get("type")) != "assistant":
        continue
    for b in (m.get("content") or []):
        if not (isinstance(b, dict) and b.get("type") == "tool_use"):
            continue
        n_tool += 1
        nom, inp = b.get("name", ""), (b.get("input") or {})
        if nom in ("Bash", "PowerShell"):
            c = " ".join(str(inp.get("command", "")).split())
            cmds[c] += 1
            mm = re.search(r"editar\.py\s+(\S+)\s+(\S+)", c)
            if mm and "--solo job" not in c and "-n" not in c.split():
                builds[f"{mm.group(1)}/{mm.group(2)}"] += 1
        elif nom in ("Write", "Edit"):
            writes[Path(str(inp.get("file_path", ""))).name] += 1
        elif nom == "Read":
            reads[Path(str(inp.get("file_path", ""))).name] += 1

print(f"{TR.name[:8]}…  ·  {n_tool:,} llamadas a herramienta\n")


def bloque(tit, c, minimo, nota=""):
    rep = [(k, v) for k, v in c.most_common() if v >= minimo]
    extra = sum(v - 1 for _, v in rep)
    print(f"### {tit}: {len(rep)} distintos · {extra} repeticiones  {nota}")
    for k, v in rep[:12]:
        print(f"   ×{v:<3} {k[:96]}")
    if len(rep) > 12:
        print(f"   … y {len(rep)-12} más")
    print()
    return extra


g1 = bloque("COMANDOS IDÉNTICOS", cmds, 2, "← grasa casi siempre")
g2 = bloque("ARCHIVOS REESCRITOS", writes, 3, "← candidatos a parametrizar")
g3 = bloque("ARCHIVOS RE-LEÍDOS", reads, 2, "← ya estaban en la historia")
bloque("BUILDS por pieza", builds, 2, "← necesarios tras cada arreglo; mirar si el número es alto")

print(f"Repeticiones evitables (comandos + re-lecturas): {g1+g3}")
print(f"  a ~60.000 eq cada una  ≈  {(g1+g3)*60000:,} eq")
print(f"Reescrituras de archivo: {g2}  → cada una es output ×5 y queda en la historia")
