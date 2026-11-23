"""puente_control.py (0.6.0, cola-flow-v2l) — lo que el puente suma para que Claude controle Flow SIN tocar el panel.

  mirar [--pestana N]                       la pestaña de Flow en TEXTO (≤ 60 renglones): tarjetas, avisos, modelo, costo, desafío
  captura [--pestana N]                     JPEG (calidad 70, ancho ≤ 1280) → Downloads/COLA-FLOW/_capturas/flow-HHMMSS.jpg
  pestanas                                  id · título · ruta SIN query · activa · proyecto · corrida
  f5 [--pestana N | --todas] [--forzar]     F5; con algo en vuelo sólo con --forzar; con freno o desafío, NUNCA
  enfocar N [--forzar]                      esa pestaña al frente
  abrir [url] [--ventana] [--cerrar-huerfanas] [--forzar] [--seco]
                                            SÓLO https://flow.google.com/… (otro host, http, puerto o usuario: rechazo) ·
                                            (17-11) sin url = «Mentra Labs» (la extensión pone el proyecto) · (0.7.2.24,
                                            Leandro 20-11) SIEMPRE en una VENTANA PROPIA nueva, sin foco, a la derecha 1/3 +
                                            100 px (--ventana queda por compatibilidad; --forzar = con foco) · --cerrar-huerfanas = después
                                            cierra las pestañas de Flow que no contestan (SÓLO con nada en vuelo) · puente
                                            apagado → lo prende · la extensión sin consultar → lanza el navegador FIJADO A
                                            MANO en navegador_flow.json (Leandro 17-11, opción A; nunca con FRENO DE CUENTA ni
                                            «actividad inusual»; nadie lee ni lista perfiles) · --seco = dice qué haría, no
                                            prende, no lanza ni abre nada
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
import time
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
    if accion == "abrir" and d.get("url") is not None:   # (17-11) sin url = «Mentra Labs» (la arma la extensión); "" sigue mala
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
    # (0.7.2.34, en vivo 23-11) 2+ capturas seguidas sin respuesta de Chrome (getLayoutMetrics / captureScreenshot): GPU de Brave
    # colgada. Sólo el aviso con la receta; matar el proceso de GPU lo hace Leandro a mano
    nd = (f.get("control") or {}).get("no_dibuja") if isinstance(f.get("control"), dict) else None
    gpu = [f"⚠ {nd.get('aviso')} ({nd.get('n')} capturas seguidas sin respuesta: {nd.get('que')})"] if isinstance(nd, dict) and nd.get("aviso") else []
    ext2 = _CFG["ext2"]
    if not isinstance(arch, dict) or not ext2:
        return gpu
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
        return gpu
    return gpu + ["⚠ Chrome corre archivos distintos de la carpeta viva (¿cargada desde una copia? mirá chrome://extensions › "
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
    p = con_espera(sub.add_parser("abrir", help="abre https://flow.google.com/… (sin url: «Mentra Labs») SIEMPRE en una ventana "
                                                "PROPIA nueva, sin foco (0.7.2.24, Leandro 20-11: nunca en una ventana ya abierta); "
                                                "con el puente apagado, lo prende; si la "
                                                "extensión no contesta, lanza el navegador fijado a mano (navegador_flow.json)"))
    p.add_argument("url", nargs="?", help="default: el proyecto «Mentra Labs» (el anotado de la cuenta)")
    p.add_argument("--forzar", action="store_true", help="con foco (al frente); sin esto, la ventana nueva nace sin foco")
    p.add_argument("--ventana", action="store_true", help="(compatibilidad: desde 0.7.2.24 siempre es una ventana propia nueva)")
    p.add_argument("--cerrar-huerfanas", dest="cerrar_huerfanas", action="store_true",
                   help="después cierra las pestañas de Flow que no contestan (sólo con nada en vuelo y la nueva contestando)")
    p.add_argument("--seco", action="store_true", help="dice qué haría (prender el puente / lanzar el navegador) sin hacerlo ni abrir nada")
    p.set_defaults(esperar=60)


def maneja(cmd: str) -> bool:
    return cmd in ACCIONES


def _navegador():   # (17-11) navegador_flow.py, al lado — como _control() de puente_flow.py (con -I la carpeta no está en sys.path)
    import importlib.util
    spec = importlib.util.spec_from_file_location("navegador_flow", Path(__file__).resolve().parent / "navegador_flow.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _vista(pf):
    st, h = pf.llamar("GET", "/api/health", con_clave=False, timeout=2)
    return st, (h or {}).get("extension_vista_s")


def _esperar_consulta(pf, tope: float, desde: float) -> float | None:
    """Espera ≤ tope s a que la extensión consulte al puente DESPUÉS de `desde` (time.time()) · los s que tardó, o None."""
    t0 = time.time()
    while time.time() - t0 < tope:
        time.sleep(1)
        _, v = _vista(pf)
        if v is not None and v < time.time() - desde:
            return time.time() - desde
    return None


def _frenado(pf, st) -> str | None:
    """Lo que frena el lanzamiento: FRENO DE CUENTA o «actividad inusual» en la foto del puente o, sin foto (puente apagado o recién
    prendido: la foto vive en memoria), en la última que vio (CASA/freno.json, puente_flow.guardar_freno)."""
    f = None
    if st is not None:
        s2, f = pf.llamar("GET", "/api/estado")
        f = f if s2 == 200 and isinstance(f, dict) and not f.get("sin_foto") else None
    if f is not None:
        q = pf.que_hacer(f)
        return traba(f, "abrir", {}) or ("«actividad inusual» esperando a Leandro: lo levanta él, desde el panel"
                                          if q and q[0].startswith("inusual") else None)
    g = pf.freno_guardado()
    return (f"la última foto que vio el puente ({g.get('t')}) tenía FRENO DE CUENTA o «actividad inusual». Lo levanta Leandro, desde "
            "el panel; si ya lo levantó, que abra Brave él: con la 1.ª foto sin freno el puente lo olvida") if g else None


def asegurar_navegador(a, pf) -> None:
    """(17-11, HERRAMIENTA I · opción A de Leandro) `abrir` con el puente APAGADO: lo prende y espera ≤ gracia_s() la 1.ª consulta
    de la extensión (su alarma: cada 30 s). Si la extensión NO contesta: lanza el navegador con lo FIJADO A MANO en
    navegador_flow.json (navegador_flow.preparar: sólo arma [exe] + args; nadie lee ni lista perfiles — regla 03-11 e, punto 7) y
    espera ≤ espera_s() a que consulte. Con FRENO DE CUENTA o «actividad inusual» en la última foto (la del puente o, sin ella,
    CASA/freno.json), nada. Lo que la extensión ve al conectarse (desafío) lo frena su traba (1.ª llave, control.js)."""
    nv = _navegador()
    st, vista = _vista(pf)
    if st is None:
        if a.seco:
            print(f"… el puente está apagado: lo prendería y esperaría ≤ {nv.gracia_s():.0f} s a que la extensión consulte")
        else:
            print(f"… el puente estaba apagado: lo prendo y espero ≤ {nv.gracia_s():.0f} s a que la extensión consulte")
            t0 = time.time()
            pf.cmd_prender(None)
            tarda = _esperar_consulta(pf, nv.gracia_s(), t0)
            if tarda is not None:
                print(f"… la extensión consultó a los {tarda:.0f} s")
                return
            st, vista = _vista(pf)
    if vista is not None and vista <= nv.vista_max_s():
        if a.seco:
            print(f"✓ la extensión contesta (hace {vista:.0f} s): no lanzo nada; sin --seco abre la pestaña")
            sys.exit(0)
        return
    tr = _frenado(pf, st)
    if tr:
        print(f"✗ abrir: {tr} — no lanzo el navegador ni abro nada")
        sys.exit(1)
    argv, nombre, err = nv.preparar(nv.cfg_path())
    if err:
        print("✗ abrir: la extensión no contesta y no lanzo el navegador: " + err)
        sys.exit(1)
    quien = "nunca consultó" if vista is None else f"consultó hace {vista:.0f} s"
    if a.seco:
        print(f"… la extensión no contesta ({quien}): lanzaría {nv.mostrar(argv)}\n  fijado a mano: «{nombre}» "
              f"({nv.cfg_path().name})\n  y después abriría {sin_urls(a.url) if a.url else '«Mentra Labs»'}")
        sys.exit(0)
    print(f"… la extensión no contesta ({quien}): lanzo {nv.mostrar(argv)} («{nombre}», fijado a mano)")
    t0 = time.time()
    nv.lanzar(argv)
    tarda = _esperar_consulta(pf, nv.espera_s(), t0)
    if tarda is not None:
        print(f"… la extensión se conectó a los {tarda:.0f} s")
        return
    print(f"✗ abrir: lancé el navegador y la extensión no se conectó en {nv.espera_s():.0f} s (¿Cola Flow prendida en ese perfil? "
          "puente_flow.py estado). No lo relanzo")
    sys.exit(1)


def correr(a, pf) -> None:
    """pf = el módulo puente_flow (encargar, VENCE_S…)."""
    if a.cmd == "abrir":
        mala = url_flow_mala(a.url) if a.url is not None else None
        if mala:
            print(f"✗ abrir: Sólo abro https://flow.google.com/… ({mala})")
            sys.exit(1)
        asegurar_navegador(a, pf)
    d = {}
    for k in ("pestana", "todas", "forzar", "url", "ventana", "cerrar_huerfanas"):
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
        hu = ""
        if res.get("cerradas"):
            hu = " · cerré la(s) huérfana(s) " + ", ".join(str(x) for x in res["cerradas"])
        elif getattr(a, "cerrar_huerfanas", False) and not res.get("no_cerre"):
            hu = " · no había huérfanas"
        hu += f" · ⚠ {sin_urls(res['no_cerre'])}" if res.get("no_cerre") else ""
        print(f"✓ abrí {sin_urls(res.get('ruta') or '')}" + (f" en una ventana nueva (propia: {res.get('ventana')})" if res.get("ventana_nueva") else "")
              + f" (pestaña {res.get('pestana')}, " + ("al frente" if res.get("al_frente") else "sin foco")
              + ")" + hu + nota)
