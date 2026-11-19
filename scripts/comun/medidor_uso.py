# -*- coding: utf-8 -*-
"""MEDIDOR DE USO EN VIVO (28-10, Leandro aprobó el control «vara + medidor» de la auditoría de tokens; diseño en
`Downloads/AUDITORIA-TOKENS-2026-10-28/5-vara-y-medidor.md`). 0 tokens de API: lee las transcripciones del disco.

Unidad ÚNICA: EQ_MODELO (la de `transcripts_claude.unidades()`), en millones (M). 1 % del plan semanal ≈ 14 M
(ESTIMADO; se cambia en `analisis/_costos/vara-procesos.json` → `plan_1pct_eq`).

Cómo lee (incremental, nunca relee 8 GB como `uso_ventana.py`):
  · Recorre `~/.claude/projects/*/` y toma sólo los .jsonl tocados HOY (coordinadores, `subagents/agent-*` y
    `subagents/workflows/wf_*/agent-*`). Cada archivo guarda su offset en `~/.claude/control_contexto/medidor/estado.json`.
  · Un archivo creado hace > 36 h arranca en la medianoche (búsqueda binaria por `timestamp`), no en 0.
  · Cada mensaje assistant se cuenta UNA vez (message.id) y se acredita al DÍA LOCAL de su `timestamp`.
  · Un escaneo cada ≥ 20 s (global, con candado de archivo), con presupuesto de 1,5 s: si hay mucho atraso
    (el 1.er escaneo del día) se completa en las llamadas siguientes y la barra dice «midiendo…».

Procesos (vara en `analisis/_costos/vara-procesos.json`; se recalcula con `scripts/analisis/vara_actualizar.py`):
  · Agentes: por su `[TAREA: TIPO · …]` → EDICION-HOOK (adN) · EDICION-CUERPO («CUERPO») · EDICION-COMPLETO
    («complet») · CORRECCION · VERIFICACION (ANALISIS de una tanda; aviso con el 3.er agente). Los agentes del
    mismo (proceso, tanda, pieza) se SUMAN (continuaciones/relevos).
  · Coordinador: tanda activa = la última nombrada en un `[TAREA … H<NN>]` de Agent/Workflow o en un comando
    Bash; PREPARACIÓN = desde que aparece la tanda hasta el 1.er agente de EDICIÓN (coordinador + agentes de esa
    ventana; tiempo activo = huecos entre pasos topados en 5 min); RENOVADA = desde la 1.ª edición
    (coordinador + agentes con esa tanda).
Avisos: una línea, sólo al CRUZAR un umbral (2× la vara; día 8 % y 12 %), una vez por sesión/agente.
18-11 ALARMA EN VIVO del coordinador (H77: 1330 pasos del coordinador y 16 agentes para 6 piezas = 43,4 M eq):
  · `estado["tandas"][T]` acumula (todas las sesiones, poda a 14 días) los PASOS del coordinador desde que su sesión
    lanzó la 1.ª EDICION/CORRECCION de T, y los agentes EDICION/CORRECCION de T con su pieza.
  · Avisa una vez por sesión con > `coord_pasos_max` (300) pasos o > `agentes_por_pieza_max` (1,5) agentes por pieza
    (piezas = las del rótulo de los agentes o las carpetas adN de `Downloads/<T>`, la mayor). Vara: esas 2 claves.

Uso a mano:
  python scripts/comun/medidor_uso.py                   barra + procesos de hoy (todas las sesiones)
  python scripts/comun/medidor_uso.py --sesion <sid>    lo mismo, con «este chat» = <sid>
  python scripts/comun/medidor_uso.py --json            el resumen entero en JSON
"""
import datetime as _dt
import json
import os
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve()
REPO = AQUI.parents[2]
if str(REPO / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO / "scripts"))
from comun import transcripts_claude as TC  # noqa: E402

PROYECTOS = Path(os.environ.get("MEDIDOR_PROYECTOS") or os.path.expanduser("~/.claude/projects"))
DIR = Path(os.environ.get("MEDIDOR_DIR") or os.path.expanduser("~/.claude/control_contexto/medidor"))
VARA_JSON = Path(os.environ.get("MEDIDOR_VARA") or REPO / "analisis" / "_costos" / "vara-procesos.json")

PLAN_1PCT_EQ = 14e6          # ESTIMADO (auditoría 28-10); lo pisa `plan_1pct_eq` de la vara
INTERVALO_S = 20             # un escaneo global cada ≥ 20 s
PRESUPUESTO_S = 1.5          # tope de lectura por escaneo (el resto queda para el siguiente)
LOCK_VENCE_S = 30
NUEVO_H = 36                 # archivos creados hace ≤ 36 h se leen desde 0
HUECO_ACTIVO_S = 300         # tiempo activo de preparación: huecos entre pasos topados en 5 min
ACTIVO_MIN = 10              # «chat activo» = un paso en los últimos 10 min

DOWNLOADS = Path(os.environ.get("MEDIDOR_DOWNLOADS") or REPO.parent)    # piezas de una tanda = sus carpetas adN
TANDAS_DIAS = 14             # el acumulador por tanda (pasos del coordinador, agentes) se poda a los 14 días

VARA_DEFECTO = {
    "plan_1pct_eq": PLAN_1PCT_EQ, "anota_x": 1.5, "aviso_x": 2.0, "dia_umbral_pct": [8, 12], "dia_barra_pct": 4,
    # 18-11 (H77, DIAGNOSTICO-SUBA-COSTO-EDICION-1811): tanda barata = coordinador ≤ 270 pasos y ≤ 9 agentes / 6 piezas
    "coord_pasos_max": 300, "agentes_por_pieza_max": 1.5,
    "procesos": {
        "RENOVADA": {"M": 15.6}, "EDICION-HOOK": {"M": 0.9, "min": 25}, "EDICION-CUERPO": {"M": 10, "min": 120},
        "EDICION-COMPLETO": {"M": 2.5, "min": 60}, "PREPARACION": {"M": 10, "min": 90},
        "CORRECCION": {"min": 10, "aviso_x": 3}, "VERIFICACION": {"M": 0, "max_agentes": 2},
    },
}

RE_H = re.compile(r"(?<![A-Za-z0-9])H(\d{2,3})(?![0-9])")
RE_RANGO_H = re.compile(r"H\d{2,3}-H\d{2,3}")
RE_PIEZA = re.compile(r"(?<![-\w])(ad\d+|c\d+)\b", re.I)
RE_TAREA_TXT = re.compile(r"\[TAREA:\s*([A-ZÁÉÍÓÚÑ_]+)\s*[·\-]\s*([^\]]*?)\s*\]")
RE_CMD_TANDA = re.compile(r"\b(estado_reno|editar|ficha_pieza|prellenar_edicion|plan_broll|mapear_pieza|qa_reno|"
                          r"transcribir_vo|armar_storyboard|entregar|cola_actualizar)\.py\b")
RE_EDICION_WF = re.compile(r"\[TAREA:\s*(EDICION|CORRECCION)|agentType\s*:\s*['\"`]editor['\"`]")


# ── utilidades ──────────────────────────────────────────────────────────────────────────────────
def _m(x):
    """millones con coma: 12,3 M."""
    return f"{x / 1e6:.1f}".replace(".", ",")


def _dur(seg):
    seg = int(max(0, seg or 0))
    h, mi = divmod(seg // 60, 60)
    return f"{h} h {mi:02d}" if h else f"{mi} min"


def _x(v):
    return f"{v:.1f}".replace(".", ",")


def _hoy():
    return _dt.date.today().isoformat()


def _medianoche():
    return _dt.datetime.combine(_dt.date.today(), _dt.time()).timestamp()


def _epoch(ts):
    try:
        return _dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00")).timestamp()
    except (TypeError, ValueError):
        return None


def _fecha(ep):
    return _dt.datetime.fromtimestamp(ep).date().isoformat()


def _eqm(usage, modelo):
    return TC.unidades([{"usage": usage, "modelo": modelo}])["eq_modelo"]


def cargar_vara():
    v = json.loads(json.dumps(VARA_DEFECTO))
    try:
        with open(VARA_JSON, encoding="utf-8") as f:
            j = json.load(f)
        for k, val in j.items():
            if k == "procesos" and isinstance(val, dict):
                for p, d in val.items():
                    if isinstance(d, dict):
                        v["procesos"].setdefault(p, {}).update({a: b for a, b in d.items() if not a.startswith("_")})
            elif not k.startswith("_"):
                v[k] = val
    except (OSError, ValueError):
        pass
    return v


def tanda_de(texto):
    """H<NN> de un texto (sin rangos «H66-H69»); None si no hay o es ambiguo."""
    t = RE_RANGO_H.sub(" ", texto or "")
    hs = list(dict.fromkeys("H" + m.group(1) for m in RE_H.finditer(t)))
    return hs[0] if len(hs) == 1 else (hs[0] if hs and "[TAREA" in (texto or "") else None)


def clave_proceso(tipo, resto):
    tipo = (tipo or "").upper()
    resto = resto or ""
    if tipo == "EDICION":
        if re.search(r"cuerpo", resto, re.I):
            return "EDICION-CUERPO"
        if re.search(r"complet", resto, re.I):
            return "EDICION-COMPLETO"
        return "EDICION-HOOK" if RE_PIEZA.search(resto) else "EDICION"
    if tipo == "CORRECCION":
        return "CORRECCION"
    if tipo in ("ANALISIS", "VERIFICACION"):
        return "VERIFICACION" if tanda_de(resto) else "ANALISIS"
    return tipo or "SIN-TAREA"


# ── estado ──────────────────────────────────────────────────────────────────────────────────────
def _ruta_estado():
    return DIR / "estado.json"


def cargar_estado():
    try:
        with open(_ruta_estado(), encoding="utf-8") as f:
            e = json.load(f)
        if isinstance(e, dict) and e.get("v") == 1:
            e.setdefault("tandas", {})
            return e
    except (OSError, ValueError):
        pass
    return {"v": 1, "archivos": {}, "ult_scan": 0, "atrasado": False, "tandas": {}}


def _tanda_acum(tandas, t):
    return tandas.setdefault(t, {"coord_pasos": 0, "agentes": {}, "t1": 0})


def piezas_en_disco(t):
    """Carpetas adN / cN de `Downloads/<T>` (o `<T>-*`): el divisor de «agentes por pieza» aunque falten agentes."""
    d = DOWNLOADS / t
    if not d.is_dir():
        d = next(iter(sorted(DOWNLOADS.glob(f"{t}-*"))), d)
    try:
        return sum(1 for e in os.scandir(d) if e.is_dir() and re.fullmatch(r"(ad|c)\d+", e.name, re.I))
    except OSError:
        return 0


def _guardar_json(ruta, datos):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    tmp = ruta.with_name(ruta.name + f".{os.getpid()}.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, separators=(",", ":"))
    for _ in range(5):
        try:
            os.replace(tmp, ruta)
            return
        except PermissionError:      # Windows: otro proceso lo tiene abierto un instante
            time.sleep(0.05)
    try:
        os.remove(tmp)
    except OSError:
        pass


def _tomar_lock():
    DIR.mkdir(parents=True, exist_ok=True)
    lk = DIR / "scan.lock"
    try:
        fd = os.open(str(lk), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
        return lk
    except FileExistsError:
        try:
            if time.time() - lk.stat().st_mtime > LOCK_VENCE_S:
                os.remove(lk)
                return _tomar_lock()
        except OSError:
            pass
        return None
    except OSError:
        return None


# ── listado de archivos de hoy ──────────────────────────────────────────────────────────────────
def _listar(desde):
    """[(ruta, rel, stat, tipo, sesion, agent_id)] de los .jsonl tocados desde `desde` (epoch)."""
    out = []
    try:
        proyectos = [e for e in os.scandir(PROYECTOS) if e.is_dir()]
    except OSError:
        return out
    for pr in proyectos:
        dirs, activas = [], set()
        try:
            for e in os.scandir(pr.path):
                if e.is_file() and e.name.endswith(".jsonl"):
                    st = e.stat()
                    if st.st_mtime >= desde:
                        activas.add(e.name[:-6])
                        out.append((e.path, f"{pr.name}/{e.name}", st, "coord", e.name[:-6], None))
                elif e.is_dir():
                    dirs.append(e)
        except OSError:
            continue
        for d in dirs:
            try:
                if d.name not in activas and d.stat().st_mtime < desde:
                    continue
                sub = os.path.join(d.path, "subagents")
                if not os.path.isdir(sub):
                    continue
                pend = [(sub, "agente")]
                wfd = os.path.join(sub, "workflows")
                if os.path.isdir(wfd):
                    pend += [(w.path, "wf") for w in os.scandir(wfd) if w.is_dir()]
                for carpeta, tipo in pend:
                    for a in os.scandir(carpeta):
                        if a.is_file() and a.name.startswith("agent-") and a.name.endswith(".jsonl"):
                            st = a.stat()
                            if st.st_mtime >= desde:
                                rel = os.path.relpath(a.path, str(PROYECTOS)).replace("\\", "/")
                                out.append((a.path, rel, st, tipo, d.name, a.name[6:-6]))
            except OSError:
                continue
    return out


def _offset_desde(ruta, t_epoch, tam):
    """Offset de la 1.ª línea con timestamp ≥ t_epoch (búsqueda binaria; las líneas sin timestamp se saltean)."""
    lo, hi = 0, tam
    try:
        with open(ruta, "rb") as f:
            for _ in range(40):
                if hi - lo < 1 << 16:
                    break
                mid = (lo + hi) // 2
                f.seek(mid)
                f.readline()
                pos = f.tell()
                ts = None
                for _k in range(50):
                    raw = f.readline()
                    if not raw:
                        break
                    m = re.search(rb'"timestamp":"([^"]+)"', raw[:4000]) or re.search(rb'"timestamp":"([^"]+)"', raw[-4000:])
                    if m:
                        ts = _epoch(m.group(1).decode("ascii", "replace"))
                        break
                if ts is None or ts >= t_epoch:
                    hi = pos
                else:
                    lo = pos
        return lo
    except OSError:
        return 0


# ── lectura de un archivo ───────────────────────────────────────────────────────────────────────
def _nuevo_archivo(tipo, sesion, aid):
    return {"off": 0, "ids": [], "tipo": tipo, "ses": sesion, "aid": aid, "t0": None, "t1": None, "eqm": 0.0,
            "pasos": 0, "dia": {}, "tarea": None, "co": None}


def _co_vacio():
    return {"activa": None, "tandas": {}}


def _script_workflow(inp):
    s = str(inp.get("script") or "")
    sp = inp.get("scriptPath")
    if not s and sp:
        try:
            with open(sp, encoding="utf-8", errors="replace") as fh:
                s = fh.read(400_000)
        except OSError:
            s = ""
    return s + " " + str(sp or "")


def _co_paso(f, ts, eqm_msg, bloques, nuevo=True, tandas=None):
    """Coordinador: señales de tanda/edición en los tool_use del paso + reloj de la preparación (1 vez por paso).
    `tandas` (estado["tandas"], 18-11): cada paso nuevo con la tanda activa YA en edición suma 1 a sus coord_pasos."""
    co = f["co"] = f.get("co") or _co_vacio()
    for b in bloques:
        if not isinstance(b, dict) or b.get("type") != "tool_use":
            continue
        nom, inp = b.get("name"), b.get("input") or {}
        txt, edicion = "", False
        if nom == "Agent":
            txt = str(inp.get("prompt", ""))[:3000]
            m = RE_TAREA_TXT.search(txt)
            edicion = bool(m and m.group(1).upper() in ("EDICION", "CORRECCION")) or inp.get("subagent_type") == "editor"
            txt = m.group(0) if m else ""
        elif nom == "Workflow":
            s = _script_workflow(inp)
            edicion = bool(RE_EDICION_WF.search(s))
            tareas = RE_TAREA_TXT.findall(s)
            txt = " ".join(f"[TAREA: {a} · {r}]" for a, r in tareas[:3])
            if not tanda_de(txt):                       # sin [TAREA] con tanda: el meta (name/description)
                txt = re.sub(r"(?<![A-Za-z0-9])h(\d{2,3})(?![0-9])", r"H\1", s[:600])
        elif nom in ("Bash", "PowerShell"):
            txt = str(inp.get("command", ""))[:2000]
            if not RE_CMD_TANDA.search(txt):            # sólo scripts que TRABAJAN una tanda (no costo_*, grep…)
                continue
        else:
            continue
        t = tanda_de(txt)
        if not t:
            continue
        td = co["tandas"].setdefault(t, {"t0": ts, "eqm0": f["eqm"] - eqm_msg, "ed_t": None, "eqm_ed": None,
                                         "prep_seg": 0, "ult": ts})
        co["activa"] = t
        if edicion and not td["ed_t"]:
            td["ed_t"], td["eqm_ed"] = ts, f["eqm"]
    a = co.get("activa")
    if nuevo and a and a in co["tandas"]:
        td = co["tandas"][a]
        if not td["ed_t"] and td.get("ult"):
            td["prep_seg"] += min(max(0, ts - td["ult"]), HUECO_ACTIVO_S)
        td["ult"] = ts
        if td["ed_t"] and tandas is not None:
            g = _tanda_acum(tandas, a)
            g["coord_pasos"] += 1
            g["t1"] = max(g["t1"], ts)


def _leer(ruta, f, hasta_t, tandas=None):
    """Lee desde f['off'] hasta EOF o hasta el reloj `hasta_t`. Devuelve True si llegó al final."""
    ids = f["ids"]
    with open(ruta, "rb") as fh:
        fh.seek(f["off"])
        pos, n = f["off"], 0
        for raw in fh:
            if not raw.endswith(b"\n"):
                break                                    # línea a medio escribir: se relee la próxima vez
            pos += len(raw)
            n += 1
            if n % 500 == 0 and time.time() > hasta_t:
                f["off"] = pos
                return False
            if raw.startswith(b'{"type":"api-request') or b'"type":"assistant"' not in raw:
                continue
            try:
                x = json.loads(raw)
            except ValueError:
                continue
            m = x.get("message") or {}
            if x.get("type") != "assistant":
                continue
            ts = _epoch(x.get("timestamp")) or time.time()
            mid = m.get("id") or x.get("uuid")
            # un mismo message.id llega en VARIAS líneas (una por bloque: thinking, texto, cada tool_use): el costo
            # se cuenta en la 1.ª (como transcripts_claude.mensajes), pero los tool_use de TODAS se miran.
            nuevo = bool(m.get("usage")) and mid not in ids
            e = 0.0
            if nuevo:
                ids.append(mid)
                if len(ids) > 30:
                    del ids[0]
                e = _eqm(m["usage"], m.get("model") or "")
                f["eqm"] += e
                f["pasos"] += 1
                dia = _fecha(ts)
                f["dia"][dia] = f["dia"].get(dia, 0.0) + e
                f["t0"] = f["t0"] or ts
                f["t1"] = ts
            if f["tipo"] == "coord":
                _co_paso(f, ts, e, m.get("content") or [], nuevo, tandas)
        f["off"] = pos
    return True


def _tarea_agente(ruta):
    try:
        tipo, resto = TC.tarea(ruta)
    except Exception:
        tipo, resto = None, None
    resto = resto or ""
    return {"tipo": tipo, "resto": resto[:200], "tanda": tanda_de(f"[TAREA: x · {resto}]") if tipo else None,
            "pieza": (RE_PIEZA.search(resto).group(1).lower() if RE_PIEZA.search(resto) else None),
            "clave": clave_proceso(tipo, resto) if tipo else "SIN-TAREA"}


def escanear(forzar=False):
    """Escaneo incremental global. Devuelve el estado (aunque no haya escaneado por intervalo o candado)."""
    est = cargar_estado()
    ahora = time.time()
    if not forzar and ahora - est.get("ult_scan", 0) < INTERVALO_S and not est.get("atrasado"):
        return est
    lk = _tomar_lock()
    if not lk:
        return est
    try:
        est = cargar_estado()                 # releer bajo candado
        hasta_t = time.time() + PRESUPUESTO_S
        m0 = _medianoche()
        archivos = est["archivos"]
        atrasado = False
        for ruta, rel, st, tipo, ses, aid in sorted(_listar(m0), key=lambda r: -r[2].st_mtime):
            f = archivos.get(rel)
            if f is None or st.st_size < f["off"]:
                f = archivos[rel] = _nuevo_archivo(tipo, ses, aid)
                nacido = getattr(st, "st_birthtime", None) or st.st_ctime
                if ahora - nacido > NUEVO_H * 3600 and st.st_size > 1 << 20:
                    f["off"] = _offset_desde(ruta, m0, st.st_size)
            if tipo != "coord" and f["tarea"] is None and st.st_size > 0:
                f["tarea"] = _tarea_agente(ruta)
            if st.st_size == f["off"]:
                continue
            if time.time() > hasta_t:
                atrasado = True
                continue
            try:
                if not _leer(ruta, f, hasta_t, est["tandas"]):
                    atrasado = True
            except OSError:
                continue
        # 18-11: agentes EDICION/CORRECCION por tanda (con su pieza), acumulados aunque se poden sus archivos
        for f in archivos.values():
            ta = f.get("tarea") or {}
            if f["tipo"] != "coord" and ta.get("tanda") and \
                    str(ta.get("tipo") or "").upper().replace("Ó", "O") in ("EDICION", "CORRECCION"):
                g = _tanda_acum(est["tandas"], ta["tanda"])
                g["agentes"][f["aid"]] = ta.get("pieza") or "?"
                g["t1"] = max(g["t1"], f.get("t1") or f.get("t0") or ahora)
        for t in [t for t, g in est["tandas"].items() if g.get("t1", 0) < ahora - TANDAS_DIAS * 86400]:
            del est["tandas"][t]
        # poda: archivos sin pasos de hoy ni de ayer
        ayer = (_dt.date.today() - _dt.timedelta(days=1)).isoformat()
        for rel in [r for r, f in archivos.items() if (f.get("t1") or 0) < m0 - 86400 and not f["dia"].get(_hoy())]:
            del archivos[rel]
        for f in archivos.values():
            f["dia"] = {k: v for k, v in f["dia"].items() if k in (_hoy(), ayer)}
        est["ult_scan"], est["atrasado"] = time.time(), atrasado
        _guardar_json(_ruta_estado(), est)
        return est
    finally:
        try:
            os.remove(lk)
        except OSError:
            pass


# ── resumen ─────────────────────────────────────────────────────────────────────────────────────
def _grupos(archivos):
    """Agentes agrupados por (clave, tanda, pieza): eqm total, segundos de reloj, n, sesiones, ids."""
    g = {}
    for f in archivos.values():
        if f["tipo"] == "coord" or not f.get("tarea"):
            continue
        t = f["tarea"]
        k = (t["clave"], t["tanda"], t["pieza"])
        d = g.setdefault(k, {"clave": k[0], "tanda": k[1], "pieza": k[2], "eqm": 0.0, "seg": 0.0, "n": 0,
                             "ses": set(), "aids": [], "t0": None, "t1": 0, "hoy": 0.0})
        d["eqm"] += f["eqm"]
        d["hoy"] += f["dia"].get(_hoy(), 0.0)
        if f["t0"] and f["t1"]:
            d["seg"] += f["t1"] - f["t0"]
            d["t0"] = min(d["t0"] or f["t0"], f["t0"])
            d["t1"] = max(d["t1"], f["t1"])
        d["n"] += 1
        d["ses"].add(f["ses"])
        d["aids"].append(f["aid"])
    return g


def _ratio(vara_p, eqm, seg):
    """(x, texto vara, texto medido) con x = max(tokens/vara, tiempo/vara)."""
    xs, vtx, mtx = [], [], []
    if vara_p.get("min"):
        xs.append(seg / 60 / vara_p["min"])
        vtx.append(f"{vara_p['min']} min")
    if seg:
        mtx.append(_dur(seg))
    if vara_p.get("M"):
        xs.append(eqm / 1e6 / vara_p["M"])
        vtx.append(f"{_x(vara_p['M'])} M")
    mtx.append(f"{_m(eqm)} M")
    return (max(xs) if xs else 0.0), " / ".join(vtx), " / ".join(mtx)


def resumen(sid=None, est=None):
    est = est or cargar_estado()
    vara = cargar_vara()
    hoy, ahora = _hoy(), time.time()
    arch = est["archivos"]
    plan = float(vara.get("plan_1pct_eq") or PLAN_1PCT_EQ)
    dia = sum(f["dia"].get(hoy, 0.0) for f in arch.values())
    ses_hoy = {}
    for f in arch.values():
        ses_hoy[f["ses"]] = ses_hoy.get(f["ses"], 0.0) + f["dia"].get(hoy, 0.0)
    activas = {f["ses"] for f in arch.values() if f["tipo"] == "coord" and (f.get("t1") or 0) > ahora - ACTIVO_MIN * 60}
    vivos = [f for f in arch.values() if f["tipo"] != "coord" and f["ses"] == sid
             and (f.get("t1") or 0) > ahora - ACTIVO_MIN * 60]
    R = {"dia_eqm": dia, "dia_pct": dia / plan, "plan_1pct": plan, "ses": sid, "ses_eqm": ses_hoy.get(sid, 0.0),
         "chats_activos": len(activas), "agentes_vivos": len(vivos), "atrasado": est.get("atrasado", False),
         "procesos": [], "coord": None}
    grupos = _grupos(arch)
    for k, d in grupos.items():
        vp = vara["procesos"].get(d["clave"])
        x, vt, mt = _ratio(vp, d["eqm"], d["seg"]) if vp else (0.0, "", f"{_m(d['eqm'])} M")
        d.update(x=x, vara_txt=vt, medido_txt=mt, ses=sorted(d["ses"]))
        R["procesos"].append(d)
    R["procesos"].sort(key=lambda d: -d["hoy"])
    # coordinador de esta sesión: tanda activa, preparación y renovada
    co_f = next((f for f in arch.values() if f["tipo"] == "coord" and f["ses"] == sid), None)
    if co_f and (co_f.get("co") or {}).get("activa"):
        t = co_f["co"]["activa"]
        td = co_f["co"]["tandas"][t]
        c = {"tanda": t, "fase": "EDICION" if td["ed_t"] else "PREPARACION"}
        fin_prep = td["ed_t"] or ahora
        prep_ag = sum(f["eqm"] for f in arch.values() if f["tipo"] != "coord" and f["ses"] == sid
                      and f.get("t0") and td["t0"] <= f["t0"] < fin_prep)
        prep_eqm = ((td["eqm_ed"] if td["ed_t"] else co_f["eqm"]) - td["eqm0"]) + prep_ag
        c["prep_eqm"], c["prep_seg"] = prep_eqm, td["prep_seg"]
        c["prep_x"], c["prep_vara"], c["prep_medido"] = _ratio(vara["procesos"].get("PREPARACION", {}), prep_eqm,
                                                               td["prep_seg"])
        if td["ed_t"]:
            ren = (co_f["eqm"] - td["eqm_ed"]) + sum(
                f["eqm"] for f in arch.values() if f["tipo"] != "coord" and f.get("tarea")
                and f["tarea"].get("tanda") == t and (f.get("t0") or 0) >= td["ed_t"])
            c["ren_eqm"] = ren
            c["ren_x"], c["ren_vara"], _ = _ratio(vara["procesos"].get("RENOVADA", {}), ren, 0)
        c["verif_n"] = sum(1 for f in arch.values() if f.get("tarea") and f["tarea"]["clave"] == "VERIFICACION"
                           and f["tarea"]["tanda"] == t)
        g = (est.get("tandas") or {}).get(t) or {}          # 18-11: acumulado de la tanda (todas las sesiones)
        ag = g.get("agentes") or {}
        c["coord_pasos"], c["agentes_n"] = g.get("coord_pasos", 0), len(ag)
        c["piezas_n"] = max(len({p for p in ag.values() if p != "?"}), piezas_en_disco(t))
        R["coord"] = c
    return R, vara


def linea_estado(sid=None, est=None):
    """La barra de estado: una línea, siempre visible, no entra al contexto."""
    R, vara = resumen(sid, est)
    pct = R["dia_pct"]
    partes = [f"hoy {_m(R['dia_eqm'])} M ≈ {_x(pct)} % del plan" + (" (midiendo…)" if R["atrasado"] else "")]
    if sid:
        partes.append(f"chat {_m(R['ses_eqm'])} M")
    c = R["coord"]
    if c:
        if c["fase"] == "PREPARACION":
            partes.append(f"{c['tanda']} PREP {c['prep_medido']} (vara {c['prep_vara']} · {_x(c['prep_x'])}×)")
        elif "ren_eqm" in c:
            partes.append(f"{c['tanda']} EDICIÓN {_m(c['ren_eqm'])} M (vara {c['ren_vara']} · {_x(c['ren_x'])}×)")
    if R["agentes_vivos"]:
        partes.append(f"{R['agentes_vivos']} agente(s)")
    if R["chats_activos"] > 1:
        partes.append(f"{R['chats_activos']} chats activos")
    try:
        from sistema import nonstop
        if nonstop.activo():
            partes.append("NON-STOP")
    except Exception:
        pass
    return " · ".join(partes)


# ── avisos (una vez por umbral) ────────────────────────────────────────────────────────────────
def _avisados(clave):
    try:
        with open(DIR / f"avisados-{clave}.json", encoding="utf-8") as f:
            return set(json.load(f))
    except (OSError, ValueError):
        return set()


def _guardar_avisados(clave, s):
    _guardar_json(DIR / f"avisados-{clave}.json", sorted(s))


def _texto_proceso(d, vara):
    quien = " ".join(x for x in (d["clave"], d["tanda"], d["pieza"]) if x)
    accion = "frená y pensá qué cambió."
    if d["clave"].startswith("EDICION") or d["clave"] == "CORRECCION":
        accion += " Rojo que no sale en 1 vuelta → informe PARCIAL; no sumes revisores ni agentes."
    return f"⏱ {quien} lleva {d['medido_txt']} = {_x(d['x'])}× lo normal (vara {d['vara_txt']}): {accion}"


def _alarma_coordinador(c, vara, ya):
    """18-11: las 2 alarmas en vivo del coordinador en edición (una vez por sesión y tanda; marca en `ya`)."""
    t, out = c["tanda"], []
    tope_p = int(vara.get("coord_pasos_max") or 300)
    if c.get("coord_pasos", 0) > tope_p and f"copasos:{t}" not in ya:
        ya.add(f"copasos:{t}")
        out.append(f"⏱ {t}: el coordinador ya lleva {c['coord_pasos']} pasos en la edición (vara ≤ {tope_p}; tanda "
                   f"barata ≤ 270, H77 1330). Cada paso relee todo el contexto: decidí y delegá — UNA espera por "
                   f"agente (`ram_commit.py --esperar 600`), nada de medir a mano (`estado_reno.py`, `pieza_info.py`) y, "
                   f"si la sesión ya es larga, relevo con `_SIGUIENTE-SESION.md`.")
    tope_a = float(vara.get("agentes_por_pieza_max") or 1.5)
    if c.get("piezas_n") and c.get("agentes_n", 0) / c["piezas_n"] > tope_a and f"agxp:{t}" not in ya:
        ya.add(f"agxp:{t}")
        out.append(f"⏱ {t}: {c['agentes_n']} agentes EDICION/CORRECCION para {c['piezas_n']} piezas = "
                   f"{_x(c['agentes_n'] / c['piezas_n'])} por pieza (vara ≤ {_x(tope_a)}; H77 2,7). Antes de otro: "
                   f"TODAS las correcciones de la pieza en UN brief, y el editor vivo se reanuda (SendMessage), no se "
                   f"relanza.")
    return out


def evaluar(sid, aid=None):
    """Texto (una o más líneas) a inyectar AHORA para esta sesión/agente, o ''. Escanea (con intervalo)."""
    est = escanear()
    R, vara = resumen(sid, est)
    ax = float(vara.get("aviso_x") or 2.0)
    out = []
    if aid:
        ya = _avisados(aid)
        for d in R["procesos"]:
            if aid in d["aids"] and d["x"] >= float(vara["procesos"].get(d["clave"], {}).get("aviso_x") or ax):
                k = f"proc:{d['clave']}:{d['tanda']}:{d['pieza']}"
                if k not in ya:
                    ya.add(k)
                    out.append(_texto_proceso(d, vara))
        if out:
            _guardar_avisados(aid, ya)
        return "\n".join(out)
    if not sid:
        return ""
    ya = _avisados(sid)
    for d in R["procesos"]:
        if sid in d["ses"] and d["x"] >= float(vara["procesos"].get(d["clave"], {}).get("aviso_x") or ax):
            k = f"proc:{d['clave']}:{d['tanda']}:{d['pieza']}"
            if k not in ya:
                ya.add(k)
                out.append(_texto_proceso(d, vara))
    c = R["coord"]
    if c:
        t = c["tanda"]
        if c["prep_x"] >= ax and f"prep:{t}" not in ya:
            ya.add(f"prep:{t}")
            out.append(f"⏱ PREPARACIÓN {t} lleva {c['prep_medido']} = {_x(c['prep_x'])}× lo normal (vara "
                       f"{c['prep_vara']}): frená y pensá qué cambió. Cerrá el plan con lo que hay (fichas con "
                       f"`ficha_pieza.py --decisiones-auto`), sin segunda revisión.")
        if c.get("ren_x", 0) >= ax and f"ren:{t}" not in ya:
            ya.add(f"ren:{t}")
            out.append(f"⏱ RENOVADA {t} lleva {_m(c['ren_eqm'])} M = {_x(c['ren_x'])}× lo normal (vara "
                       f"{c['ren_vara']}): frená y pensá qué cambió.")
        tope_v = int(vara["procesos"].get("VERIFICACION", {}).get("max_agentes") or 2)
        if c["verif_n"] > tope_v and f"verif:{t}" not in ya:
            ya.add(f"verif:{t}")
            out.append(f"⏱ Ya van {c['verif_n']} agentes de verificación en {t} (vara: 0). El cierre y `qa_reno.py` "
                       f"verifican; lanzá 1 más sólo si queda un rojo que los gates no resuelven.")
        out += _alarma_coordinador(c, vara, ya)
    umbrales = sorted(vara.get("dia_umbral_pct") or [8, 12])
    pct = R["dia_pct"]
    cruzados = [u for u in umbrales if pct >= u]
    pendientes = [u for u in cruzados if f"dia:{u}:{_hoy()}" not in ya]
    for u in cruzados:                           # 28-10: el día que arranca ya pasado de los 2 umbrales avisa UNA vez
        ya.add(f"dia:{u}:{_hoy()}")              # (el más alto), no uno por paso
    if pendientes and pendientes[-1] == umbrales[-1]:
        out.append(f"💸 TOPE DEL DÍA: {_x(pct)} % del plan (≈ {_m(R['dia_eqm'])} M EQ, ESTIMADO). Terminá las "
                   f"piezas en curso y pará. Un agente nuevo necesita el OK de Leandro en este chat.")
    elif pendientes:
        top = ", ".join(f"{' '.join(x for x in (d['clave'], d['tanda']) if x)} {_m(d['hoy'])} M"
                        for d in R["procesos"][:2])
        out.append(f"💸 Hoy van {_x(pct)} % del plan semanal (≈ {_m(R['dia_eqm'])} M EQ, ESTIMADO; todas las "
                   f"sesiones, 1 % ≈ {_m(R['plan_1pct'])} M). Lo que más gastó: {top or '—'}. No lances "
                   f"preparación ni verificación nuevas; terminá las piezas en curso.")
    if out or pendientes:
        _guardar_avisados(sid, ya)
    return "\n".join(out)


def _cli(a):
    sid = a[a.index("--sesion") + 1] if "--sesion" in a and a.index("--sesion") + 1 < len(a) else None
    t0 = time.time()
    est = escanear(forzar=True)
    while est.get("atrasado") and time.time() - t0 < 600:
        est = escanear(forzar=True)
    if "--json" in a:
        R, _v = resumen(sid, est)
        for d in R["procesos"]:
            d["ses"] = list(d["ses"])
        print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
        return
    print(linea_estado(sid, est))
    R, _v = resumen(sid, est)
    print(f"(escaneo {time.time() - t0:.1f} s · {len(est['archivos'])} archivos de hoy/ayer)")
    for d in R["procesos"][:15]:
        quien = " ".join(x for x in (d["clave"], d["tanda"], d["pieza"]) if x)
        print(f"  {quien:<40} hoy {_m(d['hoy']):>6} M · total {d['medido_txt']:<18} · {d['n']} agente(s)"
              + (f" · vara {d['vara_txt']} → {_x(d['x'])}×" if d.get("vara_txt") else ""))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    _cli(sys.argv[1:])
