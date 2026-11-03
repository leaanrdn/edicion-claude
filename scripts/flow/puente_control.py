"""puente_control.py (0.6.0, cola-flow-v2l) — lo que el puente suma para que Claude controle Flow SIN tocar el panel.

  mirar [--pestana N]                       la pestaña de Flow en TEXTO (≤ 60 renglones): tarjetas, avisos, modelo, costo, desafío
  captura [--pestana N]                     JPEG (calidad 70, ancho ≤ 1280) → Downloads/COLA-FLOW/_capturas/flow-HHMMSS.jpg
  pestanas                                  id · título · ruta SIN query · activa · proyecto · corrida
  f5 [--pestana N | --todas] [--forzar]     F5; con algo en vuelo sólo con --forzar; con freno o desafío, NUNCA
  enfocar N [--forzar]                      esa pestaña al frente
  abrir <url> [--forzar]                    SÓLO https://flow.google.com/… (otro host, http, puerto o usuario: rechazo)
+ `estado` avisa si Chrome corre archivos distintos de la carpeta viva (huellas SHA-256 que manda la extensión).
+ el modelo de VIDEO es FIJO (Leandro 27-10): lo lee de extension-v2/comun.js (CF.MODELO_VIDEO, una sola fuente) y
  `ajustes --modelo-video <otro>` se rechaza acá (2.ª llave; la 1.ª es la extensión).

Lo importa puente_flow.py (importlib, desde su carpeta); si falta, el puente anda igual sin estos comandos. Sólo comandos
CON NOMBRE (lista blanca): nada de JS que venga de afuera. Nada de query strings ni URLs de medios en lo que se imprime.
"""
from __future__ import annotations

import base64
import hashlib
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

ACCIONES = {"mirar", "captura", "pestanas", "f5", "enfocar", "abrir"}
ACTUAN = {"f5", "enfocar", "abrir"}
# los mismos que hashea control.js (sólo estos nombres se comparan: nunca una ruta que venga de la foto)
ARCHIVOS = ("background.js", "comun.js", "content.js", "control.js", "mirar.js", "panel.html", "panel.js", "panel.css",
            "selectores.json", "selectores-v2.json")
MAX_JPG = 15 * 1000 * 1000
MODELO_VIDEO_DEF = "Veo 3.1 - Lite [Lower Priority]"
_CFG: dict = {"downloads": None, "ext2": None, "modelo": None}


def configurar(downloads: Path, ext2: Path) -> None:
    _CFG.update(downloads=Path(downloads), ext2=Path(ext2), modelo=None)


def modelo_video() -> str:
    """CF.MODELO_VIDEO de extension-v2/comun.js (la única fuente)."""
    if not _CFG["modelo"]:
        m = None
        try:
            m = re.search(r"CF\.MODELO_VIDEO\s*=\s*'([^']+)'", (_CFG["ext2"] / "comun.js").read_text(encoding="utf-8"))
        except Exception:
            pass
        _CFG["modelo"] = m.group(1) if m else MODELO_VIDEO_DEF
    return _CFG["modelo"]


def norm(s: str) -> str:   # como CF.norm: sin tildes, guiones plegados, minúsculas, espacios simples
    s = "".join(c for c in unicodedata.normalize("NFD", str(s or "")) if not unicodedata.combining(c))
    s = re.sub(r"[‐-―−]", "-", s)
    return re.sub(r"\s+", " ", s.lower()).strip()


def url_flow_mala(u) -> str | None:
    """None si es https://flow.google.com/… ; si no, por qué no."""
    try:
        p = urlsplit(str(u or "").strip())
        port = p.port
    except ValueError:
        return "URL inválida"
    if p.scheme != "https":
        return "sólo https"
    if (p.hostname or "") != "flow.google.com":
        return "otro host"
    if p.username or p.password or "@" in p.netloc:
        return "con usuario"
    if port is not None:
        return "con puerto"
    return None


_URL_RX = re.compile(r"\b(?:https?://|blob:|data:)[^\s\"'«»<>()]+", re.I)


def sin_urls(s) -> str:
    """URL de Flow → sólo origen + ruta; cualquier otra (flow-content.google, blob:, data:) → «[medio]»."""
    def uno(m):
        u = m.group(0)
        return u.split("?")[0].split("#")[0] if re.match(r"https://flow\.google\.com(/|$)", u, re.I) else "[medio]"
    return _URL_RX.sub(uno, str(s if s is not None else ""))


def _pestana_mala(v) -> bool:
    if v in (None, ""):
        return False
    try:
        return int(v) < 0 or str(int(v)) != str(v).strip()
    except (TypeError, ValueError):
        return True


def traba(foto: dict | None, accion: str, d: dict) -> str | None:
    """2.ª llave del puente (la extensión también lo rechaza): modelo de video fijo, abrir sólo Flow, freno → nada que
    actúe, F5 con algo en vuelo sólo con --forzar. Un DESAFÍO a la vista lo ve la extensión (mira la página)."""
    if accion == "ajustes" and "modelo_video" in d:
        v = str(d.get("modelo_video") or "").strip()
        if v and norm(v) != norm(modelo_video()):
            return f"el modelo de video es fijo: {modelo_video()} (regla de Leandro)"
        return None
    if accion not in ACCIONES:
        return None
    if _pestana_mala(d.get("pestana")):
        return "pestaña inválida (un número de `puente_flow.py pestanas`)"
    if accion == "abrir":
        mala = url_flow_mala(d.get("url"))
        if mala:
            return f"Sólo abro https://flow.google.com/… ({mala})"
    if accion not in ACTUAN or not foto:
        return None
    fc = foto.get("freno_cuenta")
    if fc:
        return (f"FRENO DE CUENTA puesto («{sin_urls(fc.get('texto') or fc.get('motivo') or '')[:120]}»): nada que actúe pasa, "
                "ni con --forzar. Lo levanta Leandro, desde el panel")
    if accion == "f5" and not d.get("forzar"):
        run = foto.get("run") or {}
        rt = run.get("tabId")
        p = d.get("pestana")
        if d.get("todas") or p in (None, "") or (rt is not None and int(p) == rt):
            oc = [str(x) for x in foto.get("ocupado") or []]
            if not oc and run.get("estado") in ("corriendo", "espera") and not run.get("cortado"):
                oc = [f"la corrida está {run.get('estado')}"]
            if oc:
                return ("No hago F5: hay algo en vuelo — " + " · ".join(oc)[:500]
                        + " (con --forzar igual lo hago: lo que salió y no se vio llegar queda DUDOSO, nunca se reenvía)")
    return None


def al_resultado(t: dict | None, d: dict) -> None:
    """captura: el JPEG va al disco y SALE del resultado (no queda en la memoria del puente ni en /api/status)."""
    if not t or t.get("accion") != "captura":
        return
    datos = d.get("datos")
    if not isinstance(datos, dict) or "jpg_b64" not in datos:
        return
    b64 = datos.pop("jpg_b64")
    try:
        b = base64.b64decode(str(b64 or ""), validate=True)
    except Exception:
        b = b""
    if not b.startswith(b"\xff\xd8") or len(b) > MAX_JPG:
        d.update(ok=False, error="captura: lo que llegó no es un JPEG (o pasa de 15 MB)")
        datos.update(ok=False)
        return
    carpeta = (_CFG["downloads"] or Path.home() / "Downloads") / "COLA-FLOW" / "_capturas"
    carpeta.mkdir(parents=True, exist_ok=True)
    base = f"flow-{datetime.now():%H%M%S}"
    p = carpeta / f"{base}.jpg"
    k = 2
    while p.exists():
        p = carpeta / f"{base}-{k}.jpg"
        k += 1
    p.write_bytes(b)
    datos.update(ruta=str(p), bytes=len(b))


def avisos_estado(f: dict) -> list[str]:
    """⚠ si las huellas que manda la extensión no son las de extension-v2/ (otra carpeta cargada, o cambió el disco)."""
    arch = (f.get("control") or {}).get("archivos") if isinstance(f.get("control"), dict) else None
    ext2 = _CFG["ext2"]
    if not isinstance(arch, dict) or not ext2:
        return []
    dif = []
    for n in ARCHIVOS:
        h = arch.get(n)
        if not isinstance(h, str) or not h:
            continue   # la extensión no lo pudo leer: no se compara
        p = ext2 / n
        if not p.exists():
            dif.append(n + " (no está en la carpeta viva)")
        elif hashlib.sha256(p.read_bytes()).hexdigest() != h.lower():
            dif.append(n)
    if not dif:
        return []
    return ["⚠ Chrome corre archivos distintos de la carpeta viva (¿cargada desde una copia? mirá chrome://extensions › "
            "Cargado desde): " + ", ".join(dif),
            f"   carpeta viva: {ext2} · si es ésa y cambió el disco: puente_flow.py recargar"]


# ===================================================================== CLI
def agregar(sub, con_espera) -> None:
    p = con_espera(sub.add_parser("mirar", help="la pestaña de Flow en TEXTO (≤ 60 renglones): tarjetas, avisos, modelo, costo, desafío"))
    p.add_argument("--pestana", type=int, help="id de `pestanas` (default: la de la corrida / la única / la activa)")
    p = con_espera(sub.add_parser("captura", help="JPEG de la pestaña de Flow → Downloads/COLA-FLOW/_capturas/"))
    p.add_argument("--pestana", type=int)
    con_espera(sub.add_parser("pestanas", help="las pestañas de Flow: id, título, ruta (sin query), activa, proyecto"))
    p = con_espera(sub.add_parser("f5", help="F5 de una pestaña de Flow (con algo en vuelo sólo con --forzar; con freno o desafío, nunca)"))
    g = p.add_mutually_exclusive_group()
    g.add_argument("--pestana", type=int)
    g.add_argument("--todas", action="store_true")
    p.add_argument("--forzar", action="store_true", help="aunque haya algo en vuelo (lo que salió y no llegó queda DUDOSO)")
    p = con_espera(sub.add_parser("enfocar", help="esa pestaña de Flow al frente"))
    p.add_argument("pestana", type=int)
    p.add_argument("--forzar", action="store_true", help="aunque deje atrás la pestaña donde corre la cola")
    p = con_espera(sub.add_parser("abrir", help="abre https://flow.google.com/… en una pestaña nueva"))
    p.add_argument("url")
    p.add_argument("--forzar", action="store_true", help="al frente aunque la cola corra (si no, se abre atrás)")


def maneja(cmd: str) -> bool:
    return cmd in ACCIONES


def correr(a, pf) -> None:
    """pf = el módulo puente_flow (encargar, VENCE_S…)."""
    if a.cmd == "abrir":
        mala = url_flow_mala(a.url)
        if mala:
            print(f"✗ abrir: Sólo abro https://flow.google.com/… ({mala})")
            sys.exit(1)
    d = {}
    for k in ("pestana", "todas", "forzar", "url"):
        v = getattr(a, k, None)
        if v not in (None, False):
            d[k] = v
    t = pf.encargar(a.cmd, d, a.esperar)
    if not t:
        return
    res = t.get("resultado") or {}
    if t.get("estado") != "hecha" or not res.get("ok", True):
        print(f"✗ {a.cmd}: " + sin_urls(t.get("error") or res.get("error") or "falló")[:700])
        sys.exit(1)
    nota = f" · ⚠ {sin_urls(res['nota'])}" if res.get("nota") else ""
    if a.cmd == "mirar":
        print(sin_urls(res.get("texto") or "(sin texto)"))
    elif a.cmd == "captura":
        kb = (res.get("bytes") or 0) // 1024
        print(f"✓ captura de la pestaña {res.get('pestana')}: {res.get('ruta')} ({res.get('ancho')}×{res.get('alto')}, {kb} KB)")
    elif a.cmd == "pestanas":
        ps = res.get("pestanas") or []
        if not ps:
            print("No hay pestañas de Flow abiertas")
        for x in ps:
            print(f"  {x.get('id'):>6} {'▶' if x.get('activa') else ' '} {sin_urls(x.get('ruta') or '')[:70]:<70} "
                  f"«{sin_urls(x.get('titulo') or '')[:40]}»" + (f" · proyecto {x['proyecto']}" if x.get("proyecto") else "")
                  + (" · CORRE LA COLA" if x.get("corrida") else ""))
    elif a.cmd == "f5":
        print(f"✓ F5 de la(s) pestaña(s) {', '.join(str(x) for x in res.get('f5') or [])}"
              + (" · FORZADO con algo en vuelo (lo que no se vio llegar queda DUDOSO)" if res.get("forzado") else "") + nota)
    elif a.cmd == "enfocar":
        print(f"✓ pestaña {res.get('pestana')} al frente" + nota)
    elif a.cmd == "abrir":
        print(f"✓ abrí {sin_urls(res.get('ruta') or '')} (pestaña {res.get('pestana')}, "
              + ("al frente" if res.get("al_frente") else "en segundo plano: la cola corre") + ")" + nota)
