# -*- coding: utf-8 -*-
"""eventual_tipografia.py — TEXTO DINÁMICO (= texto eventual) BIEN DE ENTRADA: letra A / letra B (Leandro 02-11).

Regla (reglas/SUBS-CARTELES-OVERLAYS.md § TEXTO DINÁMICO: TIPOGRAFÍA A y B; datos en `decisiones/eventual_tipografia_a.json`):
  · A = una de las 54 de `fonts/EventualA/`: UNA por video (todos sus textos dinámicos) y VARÍA en la tanda.
  · B = Instrument Serif Italic, SÓLO mezclada con la A en un texto de 2+ renglones REALES (un renglón o una palabra).
  · una sola letra (sin B, B en 1 renglón, todo-B) → A en MAYÚSCULAS.
  · mayúsculas «como el video» (SONIDO-QUE-NO-EXISTE): renglón A como se escribe · palabra A dentro de un renglón B en
    MAYÚS · la B en oración, nunca en MAYÚS. Nunca DM Serif.
La A la ELIGE el sistema (`prellenar_edicion.py` / `ficha_pieza.py --decisiones-auto` → `"eventual_a"` en la pieza del
`_edicion.json`, determinista: una A ya asignada no cambia; y si una pieza llega sin A, `editar.py` se la da antes de editar,
02-11 noche, choque D). El editor escribe SÓLO el texto y marca la B con «_»:
`¿Y si el silencio\\n_no existiera?_` (renglón) · `_sin fuente_ EXTERNA.` (palabras). Lo aplican `texto_pantalla.py`,
`eventual_barra.py`, `textos_renglones.py` y LUMINA: sin gate que corrija después (Leandro 02-11).
El .ttf con que se DIBUJA la A sale SIEMPRE de `ttf_a(e)` (22-11: trae el interletrado de la A, p. ej. Inter −7,4 % del em);
`ruta(e["archivo"])` = la A sin apretar (cartel del letterbox, mínimo de tamaño).

⛔⛔ (02-11 noche, choque C) la A VARÍA en TODA LA H, no sólo en la carpeta: una H puede traer VARIAS renovadas (H66 = 4
carpetas `FOUNDER-H66-R1…R4` + el cuerpo `FOUNDER-CUERPO-H66-FR`). Las A «usadas» = las de TODAS las carpetas de tanda de la
misma H (`clave_h`: `tanda_nombre.resolver` + alias de carpeta del registro; FOUNDER y no FOUNDER; buscadas en la carpeta madre
y, si es Downloads o Downloads/FOUNDER, también en la otra). No cuentan `-CRUDOS`, `-10S`, `_*`/`.*` (`_old`, `_backup`,
`_SOMBRA…`) ni nombres con old/backup/bak/sombra. Tanda que no resuelve a una H (R<NN>, muestras) → sólo su carpeta.
Asignar + escribir va con un candado por H (`asignar_y_escribir`): dos editores de dos renovadas de la misma H no eligen la
misma A a la vez.

CLI:
    python scripts/comun/eventual_tipografia.py <TANDA>                                  # la A de cada pieza
    python scripts/comun/eventual_tipografia.py <TANDA> --h                              # + las A de toda la H (repetidas)
    python scripts/comun/eventual_tipografia.py <TANDA> --asignar [--piezas ad1,ad3] [--seco] [--incluir-editadas]
`--asignar` sólo da A a las piezas que no la tienen y NO tienen `edit/final.mp4` (lo editado/entregado sigue con su letra
de antes; `--incluir-editadas` = también esas, sólo si se re-editan enteras). Escribe con backup en `<TANDA>/_backup/`.
"""
import hashlib
import json
import re
import shutil
import sys
import tempfile
import time
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
DATOS = EDIC / "scripts" / "comun" / "decisiones" / "eventual_tipografia_a.json"
CLAVE = "eventual_a"                       # clave de la pieza en `_edicion.json` (ruta relativa a EDIC del archivo A)
ARCH_B = "InstrumentSerif-Italic.ttf"
# Proporciones MEDIDAS en la referencia (scripts/sonido_que_no_existe/armar_video.py, TITULOS): A en oración 92 px ·
# A en MAYÚS dentro de un renglón B 84 px · B 118 px; la A de ahí es Red Hat Display (08 de la lista).
REF_A = "fonts/EventualA/08-red_hat_display.ttf"
REF_A_PX, REF_A_MAYUS_PX, REF_B_PX = 92.0, 84.0, 118.0
ESC_A_MAYUS_EN_B = round(REF_A_MAYUS_PX / REF_A_PX, 3)      # 0,913
PASO = 11                                  # coprimo con 54: recorre la lista entera saltando de grupo
_ABRE = re.compile(r"^([¿¡\"«(*'“]*)_")
_CIERRA = re.compile(r"_([.,;:!?…\"»)*'”]*)$")


# ─────────────────────────────── datos ───────────────────────────────
@lru_cache(maxsize=1)
def datos():
    return json.loads(DATOS.read_text(encoding="utf-8"))


def lista_a():
    return sorted(datos()["tipografia_a"], key=lambda e: int(e["n"]))


def archivo_b():
    return datos()["tipografia_b"]["archivo"]


def ruta(archivo):
    """Ruta absoluta de un archivo de la lista (relativo a EDIC)."""
    p = Path(str(archivo))
    return p if p.is_absolute() else EDIC / p


def es_b(nombre):
    return bool(nombre) and Path(str(nombre)).name.casefold() == ARCH_B.casefold()


def es_dm_serif(nombre):
    return bool(nombre) and "dmserif" in re.sub(r"[\s_\-]", "", Path(str(nombre)).name.casefold())


def resolver_a(valor):
    """Entrada de la lista A para `valor` = ruta (rel./abs.), nombre de archivo, n.º o nombre de la letra. None si no es A."""
    if valor is None or str(valor).strip() == "":
        return None
    v = str(valor).strip()
    if v.isdigit():
        return next((e for e in lista_a() if int(e["n"]) == int(v)), None)
    nom = Path(v.replace("\\", "/")).name.casefold()
    for e in lista_a():
        if Path(e["archivo"]).name.casefold() == nom:
            return e
    vc = v.casefold()
    return next((e for e in lista_a() if e["nombre"].casefold() == vc), None)


# ─────────────── interletrado de la A (22-11, Leandro: Inter −74 = `tracking_pct` −7,4) ───────────────
# ⛔ La UNA función que da el .ttf de la A para DIBUJAR un texto dinámico: `ttf_a`. El tracking vive en los DATOS (`tracking_pct`
# de la entrada en decisiones/eventual_tipografia_a.json, % del em = la convención de subs.py) y se METE EN EL ARCHIVO (copia
# derivada con `fuente_apretada.apretar`, como MontserratApretada del cartel `mayuscula`): así entra en la MEDICIÓN (fit, renglones,
# 75 %) y en el QUEMADO de los cuatro dibujantes (texto_pantalla · eventual_barra · textos_renglones · marca_texto) y de LUMINA
# (libass) sin tocar su layout. Los ESPACIOS conservan su avance (subs.py: «EL TRACKING NO SE LE APLICA AL ESPACIO ENTRE
# PALABRAS»). `ruta()` sigue dando el archivo SIN apretar: la usan el cartel del letterbox (texto básico: sin tracking) y
# `minimo_tipografia` mide la A sin apretar (`sin_tracking`): la vara del mínimo no cambia (regla 22-10).
DIR_TRK = EDIC / "fonts" / "EventualA" / "_tracking"


def tracking_pct(valor):
    """`tracking_pct` (% del em) de la A `valor` (entrada, ruta, nombre o n.º); 0.0 si no tiene o no es A."""
    e = valor if isinstance(valor, dict) else resolver_a(valor)
    try:
        return float((e or {}).get("tracking_pct") or 0.0)
    except (TypeError, ValueError):
        return 0.0


def _etiqueta_trk(e, pct):
    return f"EventualA-{int(e['n']):02d};tracking{pct:+.2f}pct;sin-espacios"


def _familia_trk(e, pct):
    return f"{e['nombre']} Trk{abs(pct):g}".replace(".", "")


def ttf_a(valor):
    """Ruta del .ttf con que se DIBUJA la A `valor` en un texto dinámico. Sin `tracking_pct` = `ruta(archivo)` (igual que antes);
    con tracking = `fonts/EventualA/_tracking/<mismo nombre>` (mismo nombre de archivo: `resolver_a` lo sigue reconociendo),
    generada sola si falta o quedó vieja (otro tracking o fuente más nueva), escritura atómica (varios editores a la vez).
    `valor` = entrada de la lista o lo que acepta `resolver_a`. Lo que no es A → `ruta(valor)` tal cual."""
    e = valor if isinstance(valor, dict) else resolver_a(valor)
    if not e:
        return ruta(valor)
    src = ruta(e["archivo"])
    pct = tracking_pct(e)
    if not pct:
        return src
    dst = DIR_TRK / Path(e["archivo"]).name
    etq = _etiqueta_trk(e, pct)
    if not _trk_al_dia(dst, src, etq):
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import os
        from fuente_apretada import apretar
        DIR_TRK.mkdir(parents=True, exist_ok=True)
        tmp = dst.with_name(f".{dst.stem}.{os.getpid()}.{time.time_ns()}.tmp.ttf")
        try:
            apretar(src, tmp, pct / 100.0, _familia_trk(e, pct), sin_espacios=True, etiqueta=etq)
            os.replace(tmp, dst)
        finally:
            if tmp.exists():
                tmp.unlink()
    return dst


def _trk_al_dia(dst, src, etq):
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
        return False
    try:
        from fontTools.ttLib import TTFont
        return TTFont(str(dst), lazy=True)["name"].getDebugName(3) == etq
    except Exception:  # noqa: BLE001 — ilegible = se regenera
        return False


def sin_tracking(path):
    """La A SIN apretar de una copia de `DIR_TRK` (para medir lo que no lleva tracking: el mínimo de tamaño); otra ruta → igual."""
    p = Path(str(path))
    if p.parent.name == DIR_TRK.name and p.parent.parent.name == DIR_TRK.parent.name:
        e = resolver_a(p.name)
        if e:
            return ruta(e["archivo"])
    return p


# ─────────────────────────────── elegir la A ───────────────────────────────
def _semilla(tanda):
    return int(hashlib.md5(str(tanda).encode("utf-8")).hexdigest(), 16) % len(lista_a())


def a_de_cfg(pc):
    """Entrada A de la config de UNA pieza (dict) o None."""
    return resolver_a(pc.get(CLAVE)) if isinstance(pc, dict) else None


def usadas_en_tanda(ecfg, excepto=None):
    """[archivo A] que ya usan las otras piezas: su `eventual_a` y toda ruta `fonts/EventualA/…` en sus opts."""
    out = []
    for p, v in (ecfg or {}).items():
        if p.startswith("_") or p == excepto or not isinstance(v, dict):
            continue
        e = a_de_cfg(v)
        if e:
            out.append(e["archivo"])
        for m in re.finditer(r"EventualA[\\/]+([\w.\-]+\.(?:ttf|otf))", json.dumps(v, ensure_ascii=False)):
            e2 = resolver_a(m.group(1))
            if e2 and e2["archivo"] not in out:
                out.append(e2["archivo"])
    return out


def elegir_a(usadas, tanda, ambito="la tanda"):
    """-> (entrada, por qué). Determinista: arranca en md5(tanda) y avanza de a PASO por la lista; toma la 1.ª que `usadas`
    no tiene, de OTRO grupo que la última asignada si se puede. Si las 54 están usadas: la menos usada (y lo dice).
    `ambito` = sólo el texto del porqué («la tanda» · «la H66 (5 carpetas)»)."""
    L = lista_a()
    s = _semilla(tanda)
    orden = [L[(s + PASO * k) % len(L)] for k in range(len(L))]
    libres = [e for e in orden if e["archivo"] not in usadas]
    if libres:
        ult = next((e for e in L if usadas and e["archivo"] == usadas[-1]), None)
        e = next((x for x in libres if not ult or x["grupo"] != ult["grupo"]), libres[0])
        return e, f"A sin repetir en {ambito} ({len(usadas)} usada(s)) · grupo {e['grupo']}"
    cuenta = {e["archivo"]: usadas.count(e["archivo"]) for e in L}
    e = min(orden, key=lambda x: cuenta[x["archivo"]])
    return e, f"⚠ las {len(L)} A ya están usadas en {ambito}: la menos usada ({cuenta[e['archivo']]} vez/veces)"


# ─────────────────────────────── la H entera (02-11 noche, choque C) ───────────────────────────────
# No cuentan: CRUDOS / 10S (material, no tanda), ocultas o con «_» adelante (_old, _backup, _SOMBRA…, _bak…) y nombres con
# old/backup/bak/sombra como palabra (FOUNDER-H66-R1-old, H66_backup…).
_FUERA_H = re.compile(r"^[_.]|-CRUDOS(?:-|$)|-10S$|(?:^|[-_ ])(?:old|backup|bak|sombra)(?=[-_ \d]|$)", re.I)


def _tn():
    if str(EDIC / "scripts" / "comun") not in sys.path:
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import tanda_nombre as _TN
    return _TN


def cuenta_en_h(nombre):
    """¿una carpeta con este nombre cuenta para las A de su H? (no CRUDOS/10S/_old/_backup/_SOMBRA…)."""
    n = Path(str(nombre).replace("\\", "/")).name
    return bool(n) and not _FUERA_H.search(n)


def clave_h(nombre):
    """'H66' para cualquier carpeta de tanda de la H 66 (`FOUNDER-H66-R1-SUPLEMENTO`, `FOUNDER-CUERPO-H66-FR`, `H66-REF`…).
    El alias de carpeta del registro manda (`FOUNDER-H60-RENOVADA-4` es la H59) y un R con alias a H también (R76 → H29).
    None si no resuelve a una H (R<NN> viejas, muestras, BENCH…) o si la carpeta no cuenta (`cuenta_en_h`)."""
    n = Path(str(nombre).replace("\\", "/")).name
    if not cuenta_en_h(n):
        return None
    try:
        TN = _tn()
        t = TN.resolver(TN.alias_carpeta(n) or n)
    except Exception:  # noqa: BLE001 — sin resolvedor = como antes (sólo la carpeta)
        return None
    c = re.sub(r"^FOUNDER-", "", t.canon, flags=re.I) if t else ""
    return c.upper() if re.fullmatch(r"H\d+", c, re.I) else None


def _bases_h(tdir):
    """Dónde viven las otras carpetas de la H: la madre de `tdir` y, si la madre es `…/FOUNDER`, la de arriba; si no, su
    `FOUNDER/` (= Downloads y Downloads/FOUNDER en la casa; lo mismo en una carpeta temporal de prueba)."""
    m = tdir.parent
    otra = m.parent if m.name.casefold() == "founder" else m / "FOUNDER"
    return [b for b in dict.fromkeys([m, otra]) if b.is_dir()]


def hermanas_de_h(tdir):
    """-> (h, [(carpeta, ecfg)], avisos): las OTRAS carpetas de tanda (con `_edicion.json`) de la misma H que `tdir`, en orden
    de nombre. h None (tanda sin H) → []."""
    tdir = Path(tdir).resolve()
    h = clave_h(tdir.name)
    if not h:
        return None, [], []
    out, avisos = [], []
    for b in _bases_h(tdir):
        try:
            hijas = sorted((d for d in b.iterdir() if d.is_dir()), key=lambda d: d.name.casefold())
        except OSError:
            continue
        for d in hijas:
            f = d / "_edicion.json"
            if clave_h(d.name) != h or not f.exists() or d.resolve() == tdir:
                continue
            try:
                out.append((d, json.loads(f.read_text(encoding="utf-8"))))
            except Exception as ex:  # noqa: BLE001
                avisos.append(f"{d.name}/_edicion.json no se pudo leer ({type(ex).__name__}): sus A no cuentan para la {h}")
    return h, out, avisos


def usadas_en_h(tdir):
    """-> (h, [archivo A] de las OTRAS carpetas de la H (con repetidas, para «la menos usada»), n.º de carpetas, avisos)."""
    h, hermanas, avisos = hermanas_de_h(tdir)
    usadas = [a for _, ec in hermanas for a in usadas_en_tanda(ec)]
    return h, usadas, len(hermanas), avisos


def asignar(ecfg, piezas, tanda, tdir=None, incluir_editadas=False):
    """-> ({pieza: (archivo, por qué)} a AGREGAR, avisos). No escribe. Una A ya escrita no cambia; pieza con `edit/final.mp4`
    (editada o entregada) no recibe A salvo `incluir_editadas`. Con `tdir` de una H, «usadas» = las de TODA la H (las otras
    carpetas de tanda, leídas del disco) + las de esta carpeta (`ecfg`, en memoria) — 02-11 noche, choque C."""
    agrega, avisos = {}, []
    h, de_h, n_h, av_h = usadas_en_h(tdir) if tdir is not None else (None, [], 0, [])
    avisos += av_h
    ambito = f"la {h} ({n_h + 1} carpeta(s))" if h else "la tanda"
    for p in piezas:
        pc = ecfg.get(p) if isinstance(ecfg.get(p), dict) else {}
        if pc.get(CLAVE):
            if not a_de_cfg(pc):
                avisos.append(f"{p}: `{CLAVE}` = «{pc.get(CLAVE)}» NO es de la lista A (fonts/EventualA/) — no se pisa; corregir a mano")
            continue
        if tdir is not None and not incluir_editadas and (Path(tdir) / p / "edit" / "final.mp4").exists():
            avisos.append(f"{p}: ya editada (edit/final.mp4) → sin A: sus textos dinámicos siguen con la letra de antes")
            continue
        # orden: la H primero y esta carpeta al final → «otro grupo que la última» mira la pieza anterior de ESTA carpeta
        usadas = de_h + usadas_en_tanda(ecfg, excepto=p) + [a for a, _ in agrega.values()]
        e, por = elegir_a(usadas, tanda, ambito)
        agrega[p] = (e["archivo"], f"{e['n']:02d} {e['nombre']} {e['peso']} · {por}")
    return agrega, avisos


def _ej():
    if str(Path(__file__).resolve().parent) not in sys.path:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
    import edicion_json as _EJ
    return _EJ


def escribir(tdir, agrega):
    """Escribe las A en `<tdir>/_edicion.json` (backup en `_backup/`). Sólo agrega la clave (si la pieza ya tiene una, queda
    la que estaba); no toca nada más. Cada clave va con el candado + escritura atómica de `edicion_json` (varios editores
    escriben el mismo `_edicion.json` a la vez)."""
    dst = Path(tdir) / "_edicion.json"
    if not agrega or not dst.exists():
        return None
    bk = Path(tdir) / "_backup"
    bk.mkdir(exist_ok=True)
    shutil.copy2(dst, bk / f"_edicion.{time.strftime('%m%d-%H%M%S')}.json")
    EJ = _ej()
    for p, (arch, _) in agrega.items():
        EJ.actualizar(tdir, p, CLAVE, lambda viejo, a=arch: viejo or a)
    return dst


@contextmanager
def _candado_h(tdir):
    """Candado por H (o por carpeta si no hay H) para elegir + escribir: dos `editar.py` de dos renovadas de la misma H no
    eligen la misma A a la vez. Nunca frena: si no se puede tomar en 30 s, sigue sin él (y lo dice el que llama)."""
    tdir = Path(tdir)
    h = clave_h(tdir.name) or re.sub(r"[^\w.-]+", "_", tdir.name)
    lock = Path(tempfile.gettempdir()) / f"edicionclaude_eventual_a_{h}.lock"
    tomado = False
    try:
        _ej()._tomar(lock, 30.0)
        tomado = True
    except Exception:  # noqa: BLE001
        pass
    try:
        yield tomado
    finally:
        if tomado:
            try:
                lock.unlink()
            except OSError:
                pass


def asignar_y_escribir(tdir, piezas, incluir_editadas=False, seco=False):
    """`asignar` + `escribir` con el `_edicion.json` RELEÍDO adentro del candado de la H. -> (agrega, avisos, dst | None).
    Lo usan `editar.py` (pieza que llega sin A) y la CLI `--asignar`. Sin `_edicion.json` → nada."""
    tdir = Path(tdir)
    f = tdir / "_edicion.json"
    if not f.exists():
        return {}, [], None
    with _candado_h(tdir) as tomado:
        ecfg = json.loads(f.read_text(encoding="utf-8"))
        agrega, avisos = asignar(ecfg, piezas, tdir.name, tdir, incluir_editadas)
        if not tomado:
            avisos.append("candado de la H ocupado > 30 s: se asignó sin él (si otra renovada de la H asignaba a la vez, "
                          "mirar `eventual_tipografia.py <T> --h`)")
        dst = escribir(tdir, agrega) if agrega and not seco else None
    return agrega, avisos, dst


def linea_ficha(e):
    """Renglón de la ficha / del plan para la A de la pieza."""
    if not e:
        return ("- **Texto dinámico (02-11):** SIN A asignada → `editar.py` se la da sola antes de editar (sin repetir en la H); "
                "a mano: `python scripts/comun/eventual_tipografia.py <T> --asignar --piezas <p>` (pieza ya editada = sin A, "
                "`texto_pantalla` deja la letra de antes)")
    return (f"- **Texto dinámico (= eventual, 02-11):** letra A = **{e['n']:02d} {e['nombre']} {e['peso']}** (`{e['archivo']}`, "
            f"`\"{CLAVE}\"` de la pieza; la aplica `texto_pantalla.py` sola) · B = Instrument Serif Italic SÓLO en 2+ renglones: "
            "marcar el renglón o la palabra con `_…_` (p. ej. `¿Y si el silencio\\n_no existiera?_`) · NUNCA `--fuente` en un "
            "eventual · una sola letra → A en MAYÚS · renglón A como se escribe, palabra A en renglón B en MAYÚS, B en oración")


# ─────────────────────────────── A del video (por la ruta) ───────────────────────────────
def a_de_video(path):
    """(entrada A, tdir, pieza) de la pieza dueña de `path` (sube hasta el 1.er `_edicion.json`; la pieza = la carpeta de
    abajo). None si no hay tanda, pieza o A."""
    if not path:
        return None
    p = Path(str(path)).resolve()
    tope = DL.resolve()
    for d in [p] + list(p.parents):
        if d == tope or d == d.parent:
            break
        f = d / "_edicion.json"
        if f.exists() and d != p:
            try:
                rel = p.relative_to(d)
                ecfg = json.loads(f.read_text(encoding="utf-8"))
            except Exception:
                return None
            if not rel.parts:
                return None
            pieza = rel.parts[0]
            e = a_de_cfg(ecfg.get(pieza))
            return (e, d, pieza) if e else None
    return None


# ─────────────────────────────── marcas «_» y reglas A/B ───────────────────────────────
def parsear_marcas(texto):
    """-> (lineas [[(palabra, es_b)]], avisos). «_» al principio de una palabra abre la B, al final la cierra (puede cruzar
    renglones). Marcas desparejas → se ignoran todas (sin B) y se avisa. Los «_» nunca se dibujan."""
    lineas, en_b, mal = [], False, False
    for ln in str(texto).split("\n"):
        fila = []
        for tok in ln.split():
            abre, cierra = bool(_ABRE.match(tok)), bool(_CIERRA.search(tok)) and tok.strip("_") != ""
            limpio = tok.replace("_", "")
            if not limpio:
                continue
            if abre:
                mal = mal or en_b
                en_b = True
            fila.append((limpio, en_b))
            if cierra:
                mal = mal or not en_b
                en_b = False
        lineas.append(fila)
    lineas = [f for f in lineas if f]
    avisos = []
    if en_b or mal:
        lineas = [[(w, False) for w, _ in f] for f in lineas]
        avisos.append("marcas «_» desparejas: sin B (todo en la A del video)")
    return lineas, avisos


def hay_b(lineas):
    return any(b for f in lineas for _, b in f)


def sin_b(lineas):
    return [[(w, False) for w, _ in f] for f in lineas]


def marcar_b(lineas, renglones=(), palabras=()):
    """Marca B por renglón (índices 0-based) o por palabra normalizada (todas sus apariciones)."""
    norm = lambda w: w.replace("*", "").strip(".,;:¿?¡!\"«»()…").casefold()
    pal = {norm(p) for p in palabras}
    return [[(w, b or r in renglones or norm(w) in pal) for w, b in f] for r, f in enumerate(lineas)]


def partir(lineas, mayusculas=False):
    """Un solo renglón con B → se parte como el cartel (texto_estandar.partir_renglones) conservando qué palabra es B."""
    if len(lineas) != 1:
        return lineas
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    from texto_estandar import partir_renglones
    pal = lineas[0]
    lns, _ = partir_renglones(" ".join(w for w, _ in pal), mayusculas)
    out, k = [], 0
    for ln in lns:
        n = len(ln.split())
        out.append(pal[k:k + n])
        k += n
    return out if k == len(pal) else lineas


def decidir(lineas, renglones_reales=None):
    """-> (lineas, avisos). La B se anula si: todo el texto es B · menos de 2 renglones (los REALES si se pasan)."""
    if not hay_b(lineas):
        return lineas, []
    n = renglones_reales if renglones_reales is not None else len(lineas)
    if all(b for f in lineas for _, b in f):
        return sin_b(lineas), ["todo el texto en B (también con color): la B nunca va sola → A del video en MAYÚS"]
    if n < 2:
        return sin_b(lineas), [f"B en un texto de {n} renglón: la B sólo va mezclada en 2+ renglones → A del video en MAYÚS"]
    return lineas, []


def _inicio_oracion(prev):
    return prev is None or prev.rstrip("*»\"”)").endswith((".", "?", "!", "…"))


def _oracion(w, inicio):
    """Palabra B en oración: TODA MAYÚS → minúscula (con inicial mayúscula si abre oración)."""
    letras = [c for c in w if c.isalpha()]
    if not letras or not all(c.isupper() for c in letras):
        return w
    w = w.lower()
    if inicio:
        for i, c in enumerate(w):
            if c.isalpha():
                return w[:i] + c.upper() + w[i + 1:]
    return w


def es_renglon_b(fila):
    nb = sum(1 for _, b in fila if b)
    return nb > 0 and nb >= len(fila) - nb


def mayusculas(lineas):
    """Aplica las mayúsculas de la regla. Sin B → todo MAYÚS. Con B: renglón A como viene · palabra A en renglón B → MAYÚS ·
    palabra B en oración."""
    if not hay_b(lineas):
        return [[(w.upper(), False) for w, _ in f] for f in lineas]
    out, prev = [], None
    for f in lineas:
        rb = es_renglon_b(f)
        fila = []
        for w, b in f:
            if b:
                w2 = _oracion(w, _inicio_oracion(prev))
            else:
                w2 = w.upper() if rb else w
            fila.append((w2, b))
            prev = w2
        out.append(fila)
    return out


def texto_de(lineas):
    return "\n".join(" ".join(w for w, _ in f) for f in lineas)


def indices(lineas):
    """-> (índices B, índices A-en-renglón-B) por n.º de palabra del texto (la cuenta de `texto_pantalla._render_pal`)."""
    ib, iam, k = [], [], 0
    for f in lineas:
        rb = es_renglon_b(f)
        for _, b in f:
            if b:
                ib.append(k)
            elif rb:
                iam.append(k)
            k += 1
    return ib, iam


@lru_cache(maxsize=64)
def escala_b(a_archivo):
    """Tamaño de la B respecto de la A (× fs) para que guarde la proporción de la referencia (B 118 px / A 92 px con la A de
    la ref), corregida por la altura de mayúscula de ESTA A. Entre 1,0 y 1,6."""
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    from texto_estandar import cap_ratio
    try:
        k = (REF_B_PX / REF_A_PX) * cap_ratio(ruta(a_archivo)) / cap_ratio(ruta(REF_A))
    except Exception:
        k = REF_B_PX / REF_A_PX
    return round(min(1.6, max(1.0, k)), 3)


def armar(texto, a_archivo, renglones_extra=(), palabras_extra=(), mayus_partir=False):
    """Paso completo previo al render: marcas → (renglones/palabras B pedidas por flag) → partir si hace falta → decidir →
    mayúsculas. -> dict(texto, lineas, b, ib, iam, escala_b, avisos)."""
    lineas, av = parsear_marcas(texto)
    if renglones_extra or palabras_extra:
        lineas = marcar_b(partir(lineas, mayus_partir) if renglones_extra else lineas, renglones_extra, palabras_extra)
    if hay_b(lineas):
        lineas = partir(lineas, False)
    lineas, av2 = decidir(lineas)
    lineas = mayusculas(lineas)
    ib, iam = indices(lineas)
    return dict(texto=texto_de(lineas), lineas=lineas, b=bool(ib), ib=ib, iam=iam,
                escala_b=escala_b(a_archivo) if ib else None, avisos=av + av2)


# ─────────────────────────────── CLI ───────────────────────────────
def _tdir(T):
    p = Path(T)
    if p.is_absolute():
        return p
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    import tanda_nombre as _TN
    return _TN.dl_o(T, True)


def main(argv=None):
    import argparse
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="letra A del texto dinámico por pieza (02-11)")
    ap.add_argument("tanda")
    ap.add_argument("--asignar", action="store_true", help="dar A a las piezas sin A (y sin edit/final.mp4)")
    ap.add_argument("--piezas", help="ad1,ad3 (default: todas)")
    ap.add_argument("--seco", action="store_true", help="con --asignar: mostrar sin escribir")
    ap.add_argument("--incluir-editadas", action="store_true", help="también piezas con edit/final.mp4 (re-edición entera)")
    ap.add_argument("--h", action="store_true", help="además, las A de TODAS las carpetas de la misma H (y las repetidas)")
    a = ap.parse_args(argv)
    tdir = _tdir(a.tanda)
    f = tdir / "_edicion.json"
    if not f.exists():
        print(f"!! {tdir.name}: no hay _edicion.json (correr prellenar_edicion.py primero)")
        return 1
    ecfg = json.loads(f.read_text(encoding="utf-8"))
    piezas = sorted({x.name for x in tdir.iterdir() if x.is_dir() and re.fullmatch(r"(ad|c)\d+", x.name)}
                    | {k for k, v in ecfg.items() if not k.startswith("_") and isinstance(v, dict)},
                    key=lambda p: (int(re.sub(r"\D", "", p) or 0), p))
    if a.piezas:
        piezas = [p for p in piezas if p in a.piezas.split(",")]
    agrega, avisos, dst = asignar_y_escribir(tdir, piezas, a.incluir_editadas, a.seco) if a.asignar else ({}, [], None)
    print(f"# letra A del texto dinámico · {tdir.name} · {len(piezas)} pieza(s)")
    for p in piezas:
        e = a_de_cfg(ecfg.get(p))
        if e:
            print(f"- {p}: {e['n']:02d} {e['nombre']} {e['peso']} ({e['grupo']})")
        elif p in agrega:
            print(f"- {p}: + {agrega[p][1]} → `{agrega[p][0]}`")
        else:
            print(f"- {p}: sin A")
    for x in avisos:
        print(f"  ⚠ {x}")
    if dst:
        print(f"OK -> {dst} (backup en {tdir / '_backup'})")
    elif agrega:
        print("(--seco: no se escribe nada)")
    if a.h:
        h, hermanas, av_h = hermanas_de_h(tdir)
        if not h:
            print(f"# {tdir.name} no resuelve a una H: la A varía sólo dentro de la carpeta")
            return 0
        ecfg = json.loads(f.read_text(encoding="utf-8"))
        filas = [(tdir.name, ecfg)] + [(d.name, ec) for d, ec in hermanas]
        todas = [(c, x) for c, ec in filas for x in usadas_en_tanda(ec)]
        rep = sorted({x for _, x in todas if sum(1 for _, y in todas if y == x) > 1})
        print(f"# {h}: {len(filas)} carpeta(s) · {len(todas)} A asignada(s) · {len({x for _, x in todas})} distinta(s)"
              + (f" · REPETIDAS: {', '.join(Path(x).stem for x in rep)}" if rep else " · sin repetir"))
        for c, ec in filas:
            us = usadas_en_tanda(ec)
            print(f"- {c}: {len(us)} A" + (f" ({', '.join(Path(x).stem for x in us)})" if us else ""))
        for x in av_h:
            print(f"  ⚠ {x}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
