# -*- coding: utf-8 -*-
# Hook SessionStart: al abrir/retomar la sesión, por cada TANDA activa que siga en disco refresca
# su _ESTADO.md e IMPRIME material sin editar + el recordatorio de re-lanzar el watcher (que muere
# al cerrarse la sesión). Su stdout entra como contexto. No spawnea el watcher (un hook no puede
# re-invocar la sesión). Memoria watcher-estado-tanda-edicion.
import os, sys, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); DL=r"C:/Users/user/Downloads"
TANDAS=["R61","R62","R63"]                       # tandas de reuso activas
activas=[t for t in TANDAS if os.path.isdir(os.path.join(DL,t))]
if not activas: sys.exit(0)
try:
    out=subprocess.run([sys.executable, os.path.join(HERE,"estado_tanda.py"), *activas],
                       capture_output=True, text=True, encoding="utf-8", timeout=60).stdout
except Exception as e:
    out=f"(no se pudo correr estado_tanda.py: {e})"
print("=== ESTADO DE TANDAS AL ARRANCAR LA SESIÓN ===")
print(out.strip())
print()
print("El watcher NO sobrevive al cierre de sesión. Si vas a editar apenas caiga un clip,")
print("RE-LANZALO:  python scripts/watcher/watch_tanda.py R61 R62 R63   (en background)")
print("y revisá arriba si alguna tanda ya trae clips sin editar (entró sin watcher).")
