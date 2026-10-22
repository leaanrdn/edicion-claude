# -*- coding: utf-8 -*-
"""PreToolUse (Bash|PowerShell): bloquea EDITAR/ESCRIBIR archivos de texto desde el shell.

Regla de la casa (memoria `editar-archivos-nunca-desde-el-shell`): ningún archivo se edita desde el
shell — ni heredoc, ni `python -c`, ni `sed -i`, ni Set-Content. Se usa Edit/Write. Hasta el
27-09 era sólo prosa y un agente la rompió igual (REFORMA-SISTEMA-2026-09-27, F1).

Deja pasar: medios (.mp4 .wav .png …), redirecciones a /dev/null · $null · NUL, 2>&1, pipes, y
scripts que escriben sus propias salidas (python x.py). Sólo mira el TEXTO del comando.
"""
import json
import re
import sys

TXT = r"\.(py|md|json|txt|ass|srt|tsv|csv|ya?ml|js|ts|html|css|ini|cfg|toml|ps1|sh|bat)\b"
PATRONES = [
    (r"<<-?\s*['\"]?\w+['\"]?", "heredoc"),                         # cat > x <<EOF · python - <<EOF
    # 30-09: el patrón viejo (`open\(.*['"][wa]`) bloqueaba LECTURAS — cualquier string posterior que empezara con
    # w/a ('words', 'aroll', 'takes'…) — y 4 agentes perdieron vueltas en un día. Ahora mira el argumento de MODO.
    (r"\bpython[0-9.]*\s+(-X\s+\S+\s+)*-c\b.*\bopen\([^()]*,\s*(mode\s*=\s*)?['\"][wax][bt+]*['\"]",
     "python -c con open(...,'w')"),
    (r"\bpython[0-9.]*\s+(-X\s+\S+\s+)*-c\b.*\.write_text\(", "python -c con write_text"),
    (r"\b(sed|perl)\s+(-\w*\s+)*-i", "sed/perl -i"),
    (r"\b(Set-Content|Add-Content|Out-File)\b", "Set-Content/Add-Content/Out-File"),
    (r"\[(System\.)?IO\.File\]::(Write|Append)", "[IO.File]::Write*"),
    (r"(?<![0-9&])>>?\s*['\"]?[^\s|&;'\"]*" + TXT, "redirección > a un archivo de texto"),
    (r"\btee\b(\s+-a)?\s+['\"]?[^\s|&;'\"]*" + TXT, "tee a un archivo de texto"),
]

MSG = ("Regla de la casa: ningún archivo se edita desde el shell — usá Edit/Write "
       "(IMPREVISTOS / memoria editar-archivos-nunca-desde-el-shell). Detectado: {}")


def main():
    try:
        d = json.load(sys.stdin)
    except Exception:
        return 0
    cmd = (d.get("tool_input") or {}).get("command") or ""
    for pat, nombre in PATRONES:
        if re.search(pat, cmd, flags=re.I | re.S):
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": MSG.format(nombre)}}))   # ASCII-escape: Windows cp1252 rompía los acentos
            return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
