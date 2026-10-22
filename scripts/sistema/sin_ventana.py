"""Helper para lanzar procesos SIN ventana de consola visible (Windows).

Leandro 09-10: «no quiero que me aparezcan» ventanas de PowerShell/consola.

Por qué:
- Sin CREATE_NO_WINDOW, un hijo de consola abre una ventana visible.
- NUNCA usar DETACHED_PROCESS (0x8): deja al proceso SIN consola y TODO hijo
  de consola que lance (python, ffmpeg, powershell, nvidia-smi, git...) abre
  una ventana NUEVA. Para «soltar» un proceso: detach=True usa
  CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP (conserva una consola oculta).
- También se pide STARTF_USESHOWWINDOW + SW_HIDE por si el hijo crea ventana.

Uso:
    from sistema.sin_ventana import kwargs_sin_ventana
    subprocess.run(cmd, **kwargs_sin_ventana())
    subprocess.Popen(cmd, **kwargs_sin_ventana(detach=True))
"""
import subprocess
import sys

_WIN = sys.platform == "win32"

CREATE_NO_WINDOW = 0x08000000 if _WIN else 0
CREATE_NEW_PROCESS_GROUP = 0x00000200 if _WIN else 0
FLAGS_SIN_VENTANA = CREATE_NO_WINDOW


def _padre_tiene_consola():
    try:
        import ctypes
        return bool(ctypes.windll.kernel32.GetConsoleWindow())
    except Exception:
        return False


def kwargs_sin_ventana(detach=False):
    """Devuelve el dict de kwargs para subprocess.run/Popen sin ventana.

    detach=False: SÓLO startupinfo SW_HIDE, sin CREATE_NO_WINDOW. Con
    CREATE_NO_WINDOW el hijo recibe una consola nueva oculta y, si hereda la
    salida (stdout=None), esa salida se PIERDE (editar.py correr/test_cortes/
    estado_tanda, medido 09-10). SW_HIDE oculta la consola si se crea una.
    detach=True: CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP (sobrevive al
    padre; quien lo llama redirige la salida a un log), sin DETACHED_PROCESS.
    En no-Windows devuelve {}.
    """
    if not _WIN:
        return {}
    si = subprocess.STARTUPINFO()
    si.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    si.wShowWindow = 0  # SW_HIDE
    if not detach:
        return {"startupinfo": si}
    return {"creationflags": CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP, "startupinfo": si}
