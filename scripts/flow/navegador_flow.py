"""navegador_flow.py (17-11, HERRAMIENTA I · opción A de Leandro) — el LANZADOR del navegador de Cola Flow: si la extensión no
contesta, `puente_flow.py abrir` abre el navegador con lo FIJADO A MANO en navegador_flow.json (y después la pestaña de «Mentra
Labs»). Lo importa puente_control.py.

  · Leandro 17-11 (opción A): «A- hoy no hay perfiles de Chrome, hoy la que tiene logueado el perfil de leaaroldan (cuenta Ultra)
    se encuentra en Brave perfil 'Google Chrome Lea'». El navegador, su exe y sus argumentos están ESCRITOS en la config, a mano.
  · Este archivo SÓLO arma el comando [exe] + args con la config: no lee ni lista perfiles ni sus datos, ni para verificar
    (regla 03-11 e, punto 7 · reglas/BLOQUES-Y-GENERACION.md). Nunca elige otra cosa: config que falta, vacía o rara → ✗, no lanza.
  · Sólo brave.exe (el perfil «a» es de Google Chrome: chrome.exe no se lanza nunca) · args no vacíos (sin ellos el navegador
    abriría el último perfil usado, que puede ser otro) · cada arg es una bandera «--…» (sin url: la pestaña la abre la extensión,
    con sus trabas) · el nombre de la config nunca es «a» ni «Almir».
  · Pruebas: _pruebas/prueba_abrir.py (config falsa en COLA_FLOW_NAVEGADOR_CFG; COLA_FLOW_LANZAR_ANOTAR anota el comando en vez
    de lanzarlo).
"""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

NUNCA = {"a", "almir"}   # nombres que Leandro prohibió (CERO interacción): una config con ese nombre no se lanza
AQUI = Path(__file__).resolve().parent
CLAVES = ("navegador", "nombre", "exe", "args")


def vista_max_s() -> float:   # la extensión «contesta» si consultó al puente hace ≤ esto (su alarma: cada 30 s)
    return float(os.environ.get("COLA_FLOW_VISTA_MAX_S", "45"))


def espera_s() -> float:      # tras lanzar, cuánto se espera a que la extensión consulte (arranque + 1.ª alarma)
    return float(os.environ.get("COLA_FLOW_ESPERA_NAVEGADOR_S", "90"))


def gracia_s() -> float:      # con el puente recién prendido, cuánto se espera su 1.ª consulta antes de lanzar (la alarma: cada 30 s)
    return float(os.environ.get("COLA_FLOW_GRACIA_S", "35"))


def cfg_path() -> Path:
    return Path(os.environ.get("COLA_FLOW_NAVEGADOR_CFG") or AQUI / "navegador_flow.json")


def leer_cfg(cfg: Path) -> dict | None:
    try:
        d = json.loads(Path(cfg).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return d if isinstance(d, dict) and d else None


def preparar(cfg: Path) -> tuple[list | None, str | None, str | None]:
    """(argv, «nombre» de la config, None) · (None, None, error) si la config falta, está vacía o algo no cierra."""
    c = leer_cfg(cfg)
    if not c:
        return None, None, (f"falta la config del navegador ({Path(cfg).name}) o está vacía: la escribe Leandro a mano "
                            f"(navegador, nombre, exe, args); sin ella no lanzo nada")
    falta = [k for k in CLAVES if not c.get(k)]
    if falta:
        return None, None, f"a {Path(cfg).name} le falta {', '.join(falta)}: no lanzo nada"
    nombre = str(c["nombre"]).strip()
    if nombre.lower() in NUNCA:
        return None, None, f"{Path(cfg).name} nombra «{nombre}», que Claude nunca toca: no lanzo nada"
    if str(c["navegador"]).strip().lower() != "brave":
        return None, None, f"sólo lanzo Brave ({Path(cfg).name} dice «{str(c['navegador'])[:20]}»)"
    exe = Path(str(c["exe"]))
    if exe.name.lower() != "brave.exe":
        return None, None, f"sólo lanzo brave.exe ({Path(cfg).name} dice «{exe.name or '?'}»)"
    if not exe.is_file():
        return None, None, f"no encuentro brave.exe donde dice {Path(cfg).name} ({exe})"
    args = c["args"]
    if not isinstance(args, list) or not all(isinstance(x, str) and x.startswith("--") and len(x) > 2 for x in args):
        return None, None, f"en {Path(cfg).name}, «args» tiene que ser una lista de banderas «--…» (sin url): no lanzo nada"
    return [str(exe)] + list(args), nombre, None


def mostrar(argv: list) -> str:
    """El comando como se pegaría en una consola."""
    def q(x):
        if x.startswith("--") and "=" in x:
            k, v = x.split("=", 1)
            return f'{k}="{v}"'
        return f'"{x}"' if " " in x else x
    return " ".join(q(str(x)) for x in argv)


def lanzar(argv: list) -> None:
    """El navegador suelto (sobrevive a la CLI). Sin kwargs_sin_ventana: su SW_HIDE escondería la 1.ª ventana (es GUI)."""
    anota = os.environ.get("COLA_FLOW_LANZAR_ANOTAR")   # sólo pruebas: se anota el comando, no se lanza nada
    if anota:
        with open(anota, "a", encoding="utf-8") as f:
            f.write(json.dumps([str(x) for x in argv]) + "\n")
        return
    kw = {"creationflags": 0x00000200} if os.name == "nt" else {"start_new_session": True}   # CREATE_NEW_PROCESS_GROUP
    subprocess.Popen([str(x) for x in argv], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                     close_fds=True, **kw)
