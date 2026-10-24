# -*- coding: utf-8 -*-
"""test_qa_contraste_skill_env.py — D2 (24-10): qa_contraste_render respeta EDICION_AROLL (antes fijaba ~/.claude/skills/edicion-aroll,
así que con la copia X2 el `subs` pasaba y `qa_subs` re-quemaba con el subs.py VIEJO y daba el mismo rojo «sin altura medida»).
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_qa_contraste_skill_env.py"""
import os
import subprocess
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
codigo = "import qa_contraste_render as q; print(q.SKILL)"
r1 = subprocess.run([sys.executable, "-c", codigo], capture_output=True, text=True, cwd=str(EDIC),
                    env={**os.environ, "EDICION_AROLL": "C:/x/copia-skill", "PYTHONPATH": str(EDIC)})
r2 = subprocess.run([sys.executable, "-c", codigo], capture_output=True, text=True, cwd=str(EDIC),
                    env={**{k: v for k, v in os.environ.items() if k != "EDICION_AROLL"}, "PYTHONPATH": str(EDIC)})
ok1 = Path(r1.stdout.strip()) == Path("C:/x/copia-skill")
ok2 = Path(r2.stdout.strip()) == Path.home() / ".claude" / "skills" / "edicion-aroll"
print(("PASA " if ok1 else "FALLA") + " con EDICION_AROLL usa la copia  " + r1.stdout.strip() + r1.stderr[-200:])
print(("PASA " if ok2 else "FALLA") + " sin la variable usa la skill viva  " + r2.stdout.strip())
sys.exit(0 if ok1 and ok2 else 1)
