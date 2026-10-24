# -*- coding: utf-8 -*-
"""test_proteger_sistema.py — §28 (24-10): hook PreToolUse .claude/hooks/proteger_sistema.py con entradas JSON sintéticas por stdin.
Transcripts de agente falsos en tmp (`<sesión>/subagents/agent-<id>.jsonl`, 1.er mensaje = brief). Uso: python scripts/verificar/test_proteger_sistema.py"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
HOOK = EDIC / ".claude" / "hooks" / "proteger_sistema.py"
tmp = Path(tempfile.mkdtemp(prefix="test_proteger_"))
SES = tmp / "sesion.jsonl"
SES.write_text("{}\n", encoding="utf-8")
(tmp / "sesion" / "subagents").mkdir(parents=True)
LOG = tmp / "autoria.jsonl"


def agente(aid, brief):
    (tmp / "sesion" / "subagents" / f"agent-{aid}.jsonl").write_text(
        json.dumps({"type": "user", "message": {"role": "user", "content": brief}}) + "\n", encoding="utf-8")


agente("aedit", "[TAREA: EDICION · H63 ad1]\nEditá la pieza.")
agente("acorr", "[TAREA: CORRECCION · H63 ad1]\nCorregí.")
agente("aperm", "[TAREA: EDICION · H63 ad1]\nPERMISO-SCRIPT: aroll_escala.py\nEditá.")
agente("aherr", "[TAREA: HERRAMIENTA · C]\nCódigo.")
fallas = []


def correr(tool, ti, aid=None):
    d = {"tool_name": tool, "tool_input": ti, "transcript_path": str(SES)}
    if aid:
        d["agent_id"] = aid
    r = subprocess.run([sys.executable, str(HOOK)], input=json.dumps(d), capture_output=True, text=True, encoding="utf-8",
                       env={**os.environ, "PROTEGER_LOG": str(LOG)})
    if not r.stdout.strip():
        return "pasa", ""
    h = json.loads(r.stdout)["hookSpecificOutput"]
    return ("deny" if h.get("permissionDecision") == "deny" else "aviso"), h.get("permissionDecisionReason") or h.get("additionalContext", "")


def chk(n, got, esp):
    ok = got == esp
    print(("PASA " if ok else "FALLA"), n, "" if ok else f"(salió {got}, esperaba {esp})")
    if not ok:
        fallas.append(n)


P = lambda rel: str(EDIC / rel)  # noqa: E731
GATE, MOTOR, DEC = P("scripts/verificar/aroll_escala.py"), P("editar.py"), P("scripts/comun/decisiones/aperturas.json")
chk("coordinador edita gate existente: pasa", correr("Edit", {"file_path": GATE})[0], "pasa")
chk("editor edita gate existente: DENY", correr("Edit", {"file_path": GATE}, "aedit")[0], "deny")
chk("editor (CORRECCION) edita motor: DENY", correr("Write", {"file_path": MOTOR}, "acorr")[0], "deny")
chk("editor edita qa_reno.py: DENY", correr("Edit", {"file_path": P("qa_reno.py")}, "aedit")[0], "deny")
chk("editor edita hook existente: DENY", correr("Edit", {"file_path": P(".claude/hooks/control_contexto.py")}, "aedit")[0], "deny")
chk("editor edita agents/editor.md: DENY", correr("Edit", {"file_path": P(".claude/agents/editor.md")}, "aedit")[0], "deny")
chk("editor edita decisiones/*.json: DENY", correr("Edit", {"file_path": DEC}, "aedit")[0], "deny")
chk("editor crea gate NUEVO: pasa", correr("Write", {"file_path": P("scripts/verificar/nuevo_inexistente_xyz.py")}, "aedit")[0], "pasa")
chk("editor edita TOOLING.md: pasa", correr("Edit", {"file_path": P("TOOLING.md")}, "aedit")[0], "pasa")
chk("editor edita scripts/componer existente: pasa", correr("Edit", {"file_path": P("scripts/componer/hook_mas_cuerpo.py")}, "aedit")[0], "pasa")
chk("editor con PERMISO-SCRIPT del archivo: permitido (con AVISO de autoría)", correr("Edit", {"file_path": GATE}, "aperm")[0], "aviso")
chk("editor con PERMISO-SCRIPT de OTRO archivo: DENY", correr("Edit", {"file_path": MOTOR}, "aperm")[0], "deny")
chk("HERRAMIENTA edita gate: pasa con AVISO", correr("Edit", {"file_path": GATE}, "aherr")[0], "aviso")
chk("agente sin transcript legible: falla abierto", correr("Edit", {"file_path": GATE}, "no_existe")[0], "aviso")
chk("Bash editor: cp hacia gate existente: DENY", correr("Bash", {"command": f"cp /tmp/x.py {GATE}"}, "aedit")[0], "deny")
chk("Bash editor: sed -i sobre motor: DENY", correr("Bash", {"command": f"sed -i s/a/b/ {MOTOR}"}, "aedit")[0], "deny")
chk("Bash editor: redirección hacia gate: DENY", correr("Bash", {"command": f"echo x > {GATE}"}, "aedit")[0], "deny")
chk("Bash editor: git checkout del gate: DENY", correr("Bash", {"command": f"git checkout -- {GATE}"}, "aedit")[0], "deny")
chk("Bash editor: correr el gate con > log.txt: pasa", correr("Bash", {"command": f"python {GATE} a b > log.txt"}, "aedit")[0], "pasa")
chk("Bash editor: leer el gate: pasa", correr("Bash", {"command": f"cat {GATE}"}, "aedit")[0], "pasa")
chk("Bash editor: cp DESDE el gate hacia otro lado: pasa", correr("Bash", {"command": f"cp {GATE} /tmp/copia.py"}, "aedit")[0], "pasa")
chk("Bash editor: python -c open(..,'w') sobre el gate: AVISO",
    correr("Bash", {"command": f"python -c \"open('{GATE}','w')\""}, "aedit")[0], "aviso")
chk("Bash HERRAMIENTA: cp hacia gate: pasa", correr("Bash", {"command": f"cp /tmp/x.py {GATE}"}, "aherr")[0], "pasa")
chk("Bash coordinador: pasa", correr("Bash", {"command": f"cp /tmp/x.py {GATE}"})[0], "pasa")
lin = [json.loads(x) for x in LOG.read_text(encoding="utf-8").splitlines()]
chk("log de autoría registra bloqueos y permitidos", {x["resultado"] for x in lin} >= {"bloqueado", "permitido", "aviso"}, True)
chk("log: el coordinador consta como «coordinador»", any(x["quien"] == "coordinador" for x in lin), True)
sys.exit(1 if fallas else 0)
