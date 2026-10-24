# -*- coding: utf-8 -*-
"""autoria_sistema.py — AVISO de AUTORÍA (§28, 24-10): quién tocó gates/cierre/motor y cuánto cambió. NUNCA da rojo (rc 0).

    python scripts/sistema/autoria_sistema.py [--desde "YYYY-MM-DD HH:MM"] [--md]

Junta (1) el log del hook `.claude/hooks/proteger_sistema.py` (`analisis/_tiempos/autoria_sistema.jsonl`: editor bloqueado, agente que
tocó un protegido, coordinador) y (2) `git diff --stat HEAD` + commits desde `--desde` sobre las rutas protegidas
(scripts/verificar, cierre/motor, .claude/hooks|agents, scripts/comun/decisiones). Lo llama `costo_edicion_tanda.py --cerrar`.
"""
import argparse
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
RUTAS = ["scripts/verificar", "scripts/comun/decisiones", ".claude/hooks", ".claude/agents", "editar.py", "qa_reno.py", "subs.py", "build*.py"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde", default="")
    a = ap.parse_args()
    log = EDIC / "analisis" / "_tiempos" / "autoria_sistema.jsonl"
    filas = []
    if log.exists():
        for l in log.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                x = json.loads(l)
            except ValueError:
                continue
            if not a.desde or x.get("ts", "") >= a.desde:
                filas.append(x)
    print("AUTORIA del sistema (aviso, no rojo):")
    if not filas:
        print("  hook: sin registros en la ventana")
    else:
        c = Counter((x["quien"], x["resultado"]) for x in filas)
        print("  hook: " + " · ".join(f"{q} {r} x{n}" for (q, r), n in sorted(c.items())))
        for x in [x for x in filas if x["resultado"] == "bloqueado"][:5]:
            print(f"   - BLOQUEADO a {x['quien']}: {x['archivo'].rsplit('/', 1)[-1]} ({x['ts']})")
    for rotulo, cmd in (("git diff --stat (sin commitear)", ["git", "diff", "--stat", "HEAD", "--"] + RUTAS),
                        ("commits desde la ventana", ["git", "log", "--stat", "--format=%h %s", "--since=" + (a.desde or "1 day ago"), "--"] + RUTAS)):
        try:
            out = subprocess.run(cmd, cwd=str(EDIC), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60).stdout.strip()
        except Exception as e:  # noqa: BLE001
            out = f"(no pude correr git: {e})"
        print(f"  {rotulo}: " + ("sin cambios" if not out else "\n" + "\n".join("    " + l for l in out.splitlines()[-25:])))
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(main())
