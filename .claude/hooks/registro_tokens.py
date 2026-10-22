# -*- coding: utf-8 -*-
"""REGISTRO AUTOMATICO DEL PISO DE CONTEXTO (recordatorio automatico, SessionStart; Leandro 09-10).

Por que: las mediciones del «plan de tokens» (piso de contexto por tipo de sesion, plugins que siguen
cargados, agentes en Opus, CLAUDE.md que vuelve a crecer) no se hacian solas ni decian que hacer.
Esto, al abrir/retomar una sesion:
  (a) si hoy no se registro, lanza `scripts/analisis/piso_contexto.py --registrar` DESACOPLADO
      (no se espera; log en analisis/_costos/_logs/) — un hook tiene timeout 10 s;
  (b) imprime los AVISOS vigentes de la ultima registracion (<= 4 lineas, cada uno con su ACCION);
      silencio total si no hay ninguno. Su stdout entra al contexto del modelo: por eso corto.
No corre en matcher «compact» (eso lo hace control_contexto.py). Detalle: scripts/analisis/piso_contexto.py.
"""
import datetime as dt
import json
import os
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPT = os.path.join(RAIZ, "scripts", "analisis", "piso_contexto.py")
ESTADO = os.path.join(RAIZ, "analisis", "_costos", "piso-contexto.json")
LOGS = os.path.join(RAIZ, "analisis", "_costos", "_logs")


def main():
    try:
        sys.stdin.read()  # el evento llega por stdin; no se usa
    except Exception:
        pass
    hoy = dt.date.today().isoformat()
    estado = {}
    try:
        # el json crece (un registro por transcript); solo se necesita «registrado» y «avisos»
        with open(ESTADO, encoding="utf-8") as f:
            estado = json.load(f)
    except Exception:
        pass
    if estado.get("registrado") != hoy and os.path.exists(SCRIPT):
        try:
            os.makedirs(LOGS, exist_ok=True)
            log = open(os.path.join(LOGS, "piso_contexto-%s.log" % hoy), "ab")
            # Sin ventana (Leandro 09-10): NUNCA DETACHED_PROCESS (el hijo sin consola abre una ventana
            # nueva por cada subproceso). CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP = independiente y oculto.
            # Inline (sin importar scripts/sistema/sin_ventana.py) para que el hook no tenga dependencias.
            extra = {}
            if os.name == "nt":
                si = subprocess.STARTUPINFO()
                si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                si.wShowWindow = 0  # SW_HIDE
                extra = {"creationflags": 0x08000000 | 0x00000200, "startupinfo": si}
            env = dict(os.environ, PYTHONUTF8="1")
            subprocess.Popen([sys.executable, SCRIPT, "--registrar"], stdout=log, stderr=log,
                             stdin=subprocess.DEVNULL, close_fds=True,
                             cwd=RAIZ, env=env, **extra)
        except Exception:
            pass
    avisos = estado.get("avisos") or []
    if avisos:
        # ASCII por la consola cp1252; maximo 4 lineas
        out = ["[piso de contexto %s]" % estado.get("registrado", "?")]
        out += [("- " + a)[:230] for a in avisos[:3]]
        if len(avisos) > 3:
            out.append("- (+%d mas: python scripts/analisis/piso_contexto.py)" % (len(avisos) - 3))
        print("\n".join(out).encode("ascii", "replace").decode("ascii"))


if __name__ == "__main__":
    main()
