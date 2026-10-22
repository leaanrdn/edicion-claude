# -*- coding: utf-8 -*-
# Hook SessionStart: al abrir/retomar la sesión, por cada TANDA activa que siga en disco refresca
# su _ESTADO.md e IMPRIME material sin editar + el recordatorio de re-lanzar el watcher (que muere
# al cerrarse la sesión). Su stdout entra como contexto. No spawnea el watcher (un hook no puede
# re-invocar la sesión). Memoria watcher-estado-tanda-edicion.
import os, sys, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); DL=r"C:/Users/user/Downloads"
# 09-10 (plan de tokens): vacío. R61-R63 eran tandas viejas que se imprimían (~2 KB, todo «FALTA») en CADA sesión.
# Para vigilar una tanda nueva, agregala acá mientras se edita y sacala al cerrarla.
TANDAS=[]
activas=[t for t in TANDAS if os.path.isdir(os.path.join(DL,t))]
if not activas: sys.exit(0)
# Sin ventana de consola (hook sin dependencias: constante copiada de scripts/sistema/sin_ventana.py).
_NW = {}
if os.name == "nt":
    _NW["creationflags"] = 0x08000000  # CREATE_NO_WINDOW
    try:
        _si = subprocess.STARTUPINFO(); _si.dwFlags |= subprocess.STARTF_USESHOWWINDOW; _si.wShowWindow = 0
        _NW["startupinfo"] = _si
    except Exception:
        pass
try:
    out=subprocess.run([sys.executable, os.path.join(HERE,"estado_tanda.py"), *activas],
                       capture_output=True, text=True, encoding="utf-8", timeout=60, **_NW).stdout
except Exception as e:
    out=f"(no se pudo correr estado_tanda.py: {e})"
print("=== ESTADO DE TANDAS AL ARRANCAR LA SESIÓN ===")
print(out.strip())
print()
print("El watcher NO sobrevive al cierre de sesión. Si vas a editar apenas caiga un clip,")
print("RE-LANZALO:  python scripts/watcher/watch_tanda.py R61 R62 R63   (en background)")
print("y revisá arriba si alguna tanda ya trae clips sin editar (entró sin watcher).")
