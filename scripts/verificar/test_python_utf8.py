# -*- coding: utf-8 -*-
"""test_python_utf8.py — (14-11) los comandos python SUELTOS de los agentes no se caen con UnicodeEncodeError cp1252.

Caso real (revisión de edición 14-11): ~130 crashes «UnicodeEncodeError: 'charmap' codec can't encode character»
en `python -c "..."` de agentes que imprimían «→», «✓», «≈» o tildes con la salida redirigida (pipe a la tool).
Causa: en Windows, con stdout redirigido, Python usa la página de códigos ANSI (cp1252) salvo que esté el MODO UTF-8.
Los scripts del motor ya se llaman con `-X utf8`; los comandos sueltos de los agentes no.
Arreglo de raíz: `"PYTHONUTF8": "1"` en el bloque `env` de ~/.claude/settings.json → todo proceso que lanza Claude Code
(sesiones nuevas, agentes, workflows) hereda el modo UTF-8, sin depender de que cada comando lleve `-X utf8`.

Controles:
  1. settings.json (user) tiene env.PYTHONUTF8 == "1"                          ← falla ANTES del arreglo
  2. un python hijo con ESE env, stdout a pipe, imprime «→ ✓ ñ» → rc 0 y bytes UTF-8
  3. control de causa: el mismo hijo SIN PYTHONUTF8 ni PYTHONIOENCODING rompe (cp1252) — reproduce el síntoma
  (info) si ESTA sesión ya lo hereda (las sesiones abiertas antes del cambio no; las nuevas sí)

Uso: python -P -X utf8 scripts/verificar/test_python_utf8.py   (rc 0 = verde)
     CLAUDE_SETTINGS=<otro settings.json> para probar una copia (así se mostró el rojo antes del arreglo)."""
import json
import os
import subprocess
import sys
from pathlib import Path

SETTINGS = Path(os.environ.get("CLAUDE_SETTINGS") or Path.home() / ".claude" / "settings.json")
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
MUESTRA = "→ ✓ ñ"
CODIGO = f"print({MUESTRA!r})"


def _hijo(env):
    return subprocess.run([sys.executable, "-P", "-c", CODIGO], env=env, capture_output=True)


def _env_sin_utf8():
    e = dict(os.environ)
    for k in ("PYTHONUTF8", "PYTHONIOENCODING", "PYTHONLEGACYWINDOWSSTDIO"):
        e.pop(k, None)
    return e


def main():
    # 1. settings
    try:
        cfg = json.loads(SETTINGS.read_text(encoding="utf-8"))
    except Exception as ex:  # settings roto = TODO el archivo se ignora → rojo
        chk("settings.json se lee como JSON", False, f"{SETTINGS}: {ex}")
        cfg = {}
    env_cfg = cfg.get("env") or {}
    chk("settings.json env.PYTHONUTF8 == \"1\"", env_cfg.get("PYTHONUTF8") == "1",
        f"{SETTINGS} env={sorted(env_cfg)}")
    for k in ("CLAUDE_CODE_SUBAGENT_MODEL", "CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL", "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS"):
        if k in env_cfg:
            continue
        chk(f"settings.json conserva {k}", False, "el arreglo no debe borrar las otras claves de env")

    # 2. hijo con el env de settings, salida a pipe
    e = _env_sin_utf8()
    e.update({k: str(v) for k, v in env_cfg.items()})
    r = _hijo(e)
    ok2 = r.returncode == 0 and r.stdout.decode("utf-8", "replace").strip() == MUESTRA
    chk("python hijo con env de settings imprime «→ ✓ ñ» por pipe", ok2,
        f"rc={r.returncode} out={r.stdout[:40]!r} err={r.stderr.decode('utf-8', 'replace').strip()[-120:]}")

    # 3. control de causa
    r0 = _hijo(_env_sin_utf8())
    rompe = r0.returncode != 0 and b"UnicodeEncodeError" in r0.stderr
    chk("control: sin modo UTF-8 el mismo print rompe (cp1252)", rompe or sys.platform != "win32",
        f"rc={r0.returncode} (si no rompe, la consola ya no es cp1252: el arreglo sigue siendo inocuo)")

    # info
    hereda = os.environ.get("PYTHONUTF8") == "1"
    print(f"(info) esta sesión {'YA hereda' if hereda else 'NO hereda (abierta antes del cambio)'} PYTHONUTF8=1")

    for n, s, d in RES:
        print(f"  [{s}] {n}" + (f"  — {d}" if d and s == "FALLA" else ""))
    malos = [x for x in RES if x[1] == "FALLA"]
    print(f"\n{len(RES) - len(malos)}/{len(RES)} PASA")
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
