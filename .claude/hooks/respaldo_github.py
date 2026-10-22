# -*- coding: utf-8 -*-
"""Hook SessionEnd (22-10): respaldo en GitHub al cerrar cada sesión, en segundo plano y sin ventana.
Lógica en `scripts/sistema/respaldo_github.py`."""
import subprocess
import sys

subprocess.run([sys.executable, "C:/Users/user/Downloads/EdicionClaude/scripts/sistema/respaldo_github.py", "--fondo"],
               creationflags=0x08000000, stdin=subprocess.DEVNULL)
