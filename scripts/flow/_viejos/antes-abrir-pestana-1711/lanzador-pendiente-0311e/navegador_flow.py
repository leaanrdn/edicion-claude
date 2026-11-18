"""navegador_flow.py (17-11, HERRAMIENTA I) — el LANZADOR del navegador de Cola Flow: si la extensión no contesta, `puente_flow.py
abrir` abre Brave en EL perfil que tiene Cola Flow (y después la pestaña de «Mentra Labs»). Lo importa puente_control.py.

  · El perfil sale de DATOS y queda FIJADO con su prueba (`puente_flow.py perfil --fijar` → navegador_flow.json):
      Cola Flow (jpmmkaog…) cargada desde ESTA carpeta extension-v2 + la cuenta en su storage + sin la extensión del proveedor.
    Dos posibles → no elige (error con los nombres). Al lanzar se lee SÓLO el perfil fijado y se vuelve a verificar.
  · ⛔ El perfil «a» y «Almir» (regla dura de Leandro: CERO interacción) no se leen NUNCA, ni para descartarlos: se saltean por
    el nombre de Local State antes de abrir su carpeta. Un perfil con la extensión del proveedor no es candidato ni se lanza.
    Sólo brave.exe (el «a» es de Google Chrome: chrome.exe no se lanza nunca).
  · El comando es [brave.exe, --profile-directory=<dir>] SIN url (la pestaña la abre la extensión, con sus trabas).
  · Pruebas: _pruebas/prueba_abrir.py (un «User Data» falso; COLA_FLOW_LANZAR_ANOTAR anota el comando en vez de lanzarlo).
"""
from __future__ import annotations

import json
import os
import re
import subprocess
from datetime import datetime
from pathlib import Path

CF_ID = "jpmmkaogfmegeifahdeihbokinndjcjl"            # Cola Flow v2 (el id sale de la «key» del manifest)
PROVEEDOR_IDS = {"ahjnhifdalnbkggdpanjdopdlgejknod"}  # la del proveedor (de confianza): su perfil no se toca ni se lanza
NUNCA = {"a", "almir"}                                # nombres de perfil que no se leen ni se eligen (sin espacios, minúsculas)
CUENTA = b"leaaroldan"
DIR_RX = re.compile(r"(Default|Profile \d{1,3})")     # el nombre de carpeta de un perfil, entero (nada de «..», barras ni flags)
AQUI = Path(__file__).resolve().parent


def vista_max_s() -> float:   # la extensión «contesta» si consultó al puente hace ≤ esto (su alarma: cada 30 s)
    return float(os.environ.get("COLA_FLOW_VISTA_MAX_S", "45"))


def espera_s() -> float:      # tras lanzar, cuánto se espera a que la extensión consulte (arranque + 1.ª alarma)
    return float(os.environ.get("COLA_FLOW_ESPERA_NAVEGADOR_S", "90"))


def datos_brave() -> Path:
    v = os.environ.get("COLA_FLOW_BRAVE_DATOS")
    return Path(v) if v else Path(os.environ.get("LOCALAPPDATA", "")) / "BraveSoftware" / "Brave-Browser" / "User Data"


def exe_brave() -> Path | None:
    v = os.environ.get("COLA_FLOW_BRAVE_EXE")
    cands = [Path(v)] if v else [Path(os.environ.get(k, "")) / "BraveSoftware" / "Brave-Browser" / "Application" / "brave.exe"
                                 for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
    return next((p for p in cands if p.name.lower() == "brave.exe" and p.is_file()), None)


def cfg_path() -> Path:
    return Path(os.environ.get("COLA_FLOW_NAVEGADOR_CFG") or AQUI / "navegador_flow.json")


def _prohibido(nombre) -> bool:
    return str(nombre or "").strip().lower() in NUNCA


def _json(p: Path) -> dict:
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def perfiles(datos: Path) -> dict | None:
    """{dir: nombre} de Local State (sin abrir ninguna carpeta de perfil) · None = no hay Brave ahí."""
    ic = ((_json(Path(datos) / "Local State").get("profile") or {}).get("info_cache"))
    if not isinstance(ic, dict):
        return None
    return {d: str((v or {}).get("name") or "") for d, v in ic.items()}


def _misma(a, b) -> bool:
    return os.path.normcase(os.path.realpath(str(a))) == os.path.normcase(os.path.realpath(str(b)))


def mirar_perfil(datos: Path, d: str, ext2: Path) -> dict:
    """Lo que dice la carpeta de UN perfil (nunca se llama con «a»/«Almir»): de dónde carga Cola Flow, si tiene la del
    proveedor, cuántas veces está la cuenta en el storage de Cola Flow."""
    p = Path(datos) / d
    st = {}
    for n in ("Preferences", "Secure Preferences"):   # las desempaquetadas viven en Secure Preferences
        st.update(((_json(p / n).get("extensions") or {}).get("settings") or {}))
    desde = (st.get(CF_ID) or {}).get("path") if isinstance(st.get(CF_ID), dict) else None
    cuenta = 0
    les = p / "Local Extension Settings" / CF_ID
    if les.is_dir():
        for f in les.iterdir():
            try:
                cuenta += f.read_bytes().count(CUENTA) if f.is_file() else 0
            except OSError:
                pass
    return {"dir": d, "cf": bool(desde) and _misma(desde, ext2), "desde": desde, "proveedor": bool(PROVEEDOR_IDS & set(st)),
            "cuenta": cuenta}


def _prueba(m: dict, ext2: Path) -> str:
    return (f"Cola Flow ({CF_ID[:8]}…) cargada desde {Path(ext2)} · «{CUENTA.decode()}» {m['cuenta']} {'vez' if m['cuenta'] == 1 else 'veces'} en su storage · "
            f"sin la extensión del proveedor · no es ningún perfil prohibido")


def identificar(datos: Path, ext2: Path) -> tuple[dict | None, str | None]:
    """El perfil de Brave con Cola Flow de ESTA carpeta + la cuenta, sin la del proveedor · (None, error) si no hay o hay dos."""
    ps = perfiles(datos)
    if ps is None:
        return None, f"no encuentro Brave: falta {Path(datos) / 'Local State'}"
    cands = []
    for d, nombre in ps.items():
        if _prohibido(nombre) or not DIR_RX.fullmatch(d):
            continue   # ⛔ ni se abre su carpeta
        m = mirar_perfil(datos, d, ext2)
        if m["cf"] and not m["proveedor"] and m["cuenta"] > 0:
            cands.append({**m, "nombre": nombre})
    if not cands:
        return None, (f"ningún perfil de Brave tiene Cola Flow cargada desde {Path(ext2)} con la cuenta {CUENTA.decode()} en su "
                      "storage (y sin la del proveedor): no lanzo nada")
    if len(cands) > 1:
        return None, ("no elijo: hay " + str(len(cands)) + " perfiles posibles: " + ", ".join(f"«{c['nombre']}» ({c['dir']})" for c in cands)
                      + ". Fijá el correcto: puente_flow.py perfil --fijar --dir \"Profile N\"")
    c = cands[0]
    return {"dir": c["dir"], "nombre": c["nombre"], "prueba": _prueba(c, ext2)}, None


def _exe_malo(exe) -> str | None:
    p = Path(str(exe or ""))
    if p.name.lower() != "brave.exe":
        return f"sólo lanzo brave.exe (el fijado es «{p.name or '?'}»)"
    if not p.is_file():
        return f"no encuentro brave.exe en {p}"
    return None


def _verificar(datos: Path, d: str, ext2: Path, nombre_fijado: str | None = None) -> tuple[dict | None, str | None]:
    """UN perfil por su carpeta: nombre en Local State (prohibido → sin leerlo), Cola Flow de esta carpeta, sin proveedor."""
    if not isinstance(d, str) or not DIR_RX.fullmatch(d):
        return None, f"carpeta de perfil inválida «{str(d)[:40]}»: volvé a fijar (puente_flow.py perfil --fijar)"
    ps = perfiles(datos)
    if ps is None:
        return None, f"no encuentro Brave: falta {Path(datos) / 'Local State'}"
    if d not in ps:
        return None, f"el perfil {d} ya no está en Brave: volvé a fijar (puente_flow.py perfil --fijar)"
    if _prohibido(ps[d]):
        return None, f"el perfil {d} es uno que Claude nunca toca: no lo leo ni lo lanzo"
    if nombre_fijado is not None and ps[d] != nombre_fijado:
        return None, f"el perfil {d} cambió de nombre («{nombre_fijado}» → «{ps[d]}»): volvé a fijar (puente_flow.py perfil --fijar)"
    m = mirar_perfil(datos, d, ext2)
    if m["proveedor"]:
        return None, f"el perfil {d} tiene la extensión del proveedor: no lo lanzo"
    if not m["cf"]:
        return None, f"el perfil {d} no carga Cola Flow desde {Path(ext2)}: no lo lanzo (volvé a fijar cuando esté)"
    return {"dir": d, "nombre": ps[d], "prueba": _prueba(m, ext2)}, None


def fijar(datos: Path, ext2: Path, cfg: Path, exe, dir_: str | None = None) -> tuple[dict | None, str | None]:
    """Identifica (o verifica el `dir_` pedido) y lo anota con su prueba en `cfg`."""
    mal = _exe_malo(exe)
    if mal:
        return None, mal
    if dir_ is not None:
        if not isinstance(dir_, str) or not DIR_RX.fullmatch(dir_):
            return None, f"carpeta de perfil inválida «{str(dir_)[:40]}» (Default o Profile N)"
        r, err = _verificar(datos, dir_, ext2)
    else:
        r, err = identificar(datos, ext2)
    if err:
        return None, err
    c = {**r, "exe": str(exe), "extension": str(Path(ext2)), "fijado": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    Path(cfg).write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return c, None


def leer_cfg(cfg: Path) -> dict | None:
    return _json(Path(cfg)) or None


def preparar(datos: Path, ext2: Path, cfg: Path) -> tuple[list | None, str | None, str | None]:
    """(argv, prueba, None) del perfil FIJADO, verificado de nuevo (sólo se lee ése) · (None, None, error) si algo no cierra."""
    c = leer_cfg(cfg)
    if not c:
        return None, None, f"no hay perfil de Brave fijado ({Path(cfg).name}): corré puente_flow.py perfil --fijar"
    if _prohibido(c.get("nombre")):
        return None, None, "el perfil fijado es uno que Claude nunca toca: no lanzo nada (volvé a fijar: puente_flow.py perfil --fijar)"
    d = c.get("dir")
    if not isinstance(d, str) or not DIR_RX.fullmatch(d):
        return None, None, f"carpeta de perfil fijada inválida «{str(d)[:40]}»: volvé a fijar (puente_flow.py perfil --fijar)"
    mal = _exe_malo(c.get("exe"))
    if mal:
        return None, None, mal
    r, err = _verificar(datos, d, ext2, str(c.get("nombre") or ""))
    if err:
        return None, None, err
    return [str(Path(c["exe"])), f"--profile-directory={d}"], f"«{r['nombre']}» ({d}) · {r['prueba']}", None


def mostrar(argv: list) -> str:
    """El comando como se pegaría en una consola."""
    def q(x):
        if x.startswith("--") and "=" in x:
            k, v = x.split("=", 1)
            return f'{k}="{v}"'
        return f'"{x}"' if " " in x else x
    return " ".join(q(str(x)) for x in argv)


def lanzar(argv: list) -> None:
    """Brave suelto (sobrevive a la CLI). Sin kwargs_sin_ventana: su SW_HIDE escondería la 1.ª ventana de Brave (es GUI)."""
    anota = os.environ.get("COLA_FLOW_LANZAR_ANOTAR")   # sólo pruebas: se anota el comando, no se lanza nada
    if anota:
        with open(anota, "a", encoding="utf-8") as f:
            f.write(json.dumps([str(x) for x in argv]) + "\n")
        return
    kw = {"creationflags": 0x00000200} if os.name == "nt" else {"start_new_session": True}   # CREATE_NEW_PROCESS_GROUP
    subprocess.Popen([str(x) for x in argv], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                     close_fds=True, **kw)
