# -*- coding: utf-8 -*-
"""costo_edicion.py — LA MEDICIÓN de base para toda optimización (framework: analisis/OPTIMIZAR-FRAMEWORK.md).

    python scripts/analisis/costo_edicion.py                         # últimos 7 días, por pieza
    python scripts/analisis/costo_edicion.py --desde 2026-09-25 --hasta 2026-09-28
    python scripts/analisis/costo_edicion.py --corte "2026-09-28 12:00"   # ANTES vs DESPUÉS de un cambio
    python scripts/analisis/costo_edicion.py --json analisis/_costos/base-2026-09-28.json

Lee TODAS las transcripciones del proyecto (sesiones principales + agentes) y mide, por agente:
  pasos (respuestas de la API, agrupadas por `message.id` — ⚠ contar por LÍNEA infla 1,5-3×: una respuesta
  se guarda en varias líneas con el mismo `usage`; error cometido el 28-09 antes de este script) ·
  tokens reales (input + cache_write + cache_read + output) · costo equivalente (cache_read ×0,1 ·
  cache_write ×1,25 · output ×5) · minutos reales (primer → último paso) · corridas de `editar.py` ·
  reparto por categoría (de costo_agentes.py) · la PIEZA (del prompt del agente: «R67 c5», «adMA3», «lejo4»).
Con `--corte` imprime mediana y p75 por pieza ANTES y DESPUÉS: es la única forma de decir «ahorró X» con certeza.
"""
import argparse, datetime as dt, json, re, statistics, sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
from costo_agentes import analizar  # noqa: E402  (misma cuenta por message.id y mismas categorías)
import transcripts_claude as TC  # noqa: E402  (24-10: UNA lectura de transcripciones; ve también subagents/workflows/wf_*)
import tanda_nombre as TN  # noqa: E402

BASE = TC.BASE   # los otros medidores lo importan de acá
PIEZA = re.compile(r"\b(R\d{2})\b[\s/\-·,]*(?:pieza\s*)?\b((?:c|ad)[A-Z]*\d+[a-z]?)\b|\b(FOUNDER)\b.*?\b(lejo\d|adh\d)\b|\b(lejo\d|adh\d)\b", re.I | re.S)


# ⛔ TIPO DE TAREA (28-09, Leandro: «lo de hoy fueron solamente tareas de transcripciones»): la base mezclaba
# ediciones completas con correcciones puntuales, herramientas, análisis y PDFs — comparar eso como «costo por
# edición» es comparar peras con manzanas. Se clasifica por el PEDIDO del agente; el orden importa (la primera
# que matchea gana: una «vuelta» sobre una pieza es CORRECCION aunque diga «Pieza»).
# ⚠ Se mira sólo el COMIENZO del pedido (VENTANA): el 28-09, buscando en los primeros 1500 caracteres, 18 de 20
# «TRANSCRIBIR» eran ediciones cuyo brief NOMBRA un paso («quitar la marca antes de transcribir»). Lo que se pide
# está al principio; los pasos, más abajo. Verificar la clasificación con `--piezas` antes de creerle.
VENTANA = 300
TAREAS = [
    ("OTRA",        r"^\s*\[SYSTEM NOTIFICATION"),
    ("ANALISIS",    r"\bAN[ÁA]LISIS\b|\bAnaliz[áa]|\bficha VISUAL|\bdesglos"),
    ("HERRAMIENTA", r"\bConstru[íi]|\bVALID[ÁA]\b|\bcre[áa] (el |un )?script"),
    ("PDF",         r"\bPDF\b"),
    ("CORRECCION",  r"esta vuelta|\bRetom[áa]|re-?entregar|re-?quemar|\bdarle M[ÁA]S|\breemplazar\b|\balargar\b|"
                    r"punto \d+ de «DECISIONES|\bTarea acotada|\bcorreg|ya entregada"),
    ("TRANSCRIBIR", r"\btranscrib|\bWhisper\b"),
    ("EDICION",     r"\bEdit[áa]r?\b|\bPieza\b|\bcompleto\b|hac[ée] la tarea de"),
]


# ⛔ LA ETIQUETA MANDA (28-09): todo pedido a un agente empieza con `[TAREA: <TIPO> · <pieza>]` (CLAUDE.md,
# Protocolo). Con etiqueta la clasificación es EXACTA; lo de abajo (adivinar por texto) queda sólo para los
# agentes viejos, sin etiqueta.
ETIQUETA = re.compile(r"\[TAREA:\s*([A-ZÁÉÍÓÚ]+)\s*(?:·\s*([^\]]*))?\]", re.I)


def etiqueta_de(txt):
    m = ETIQUETA.search(txt[:400])
    return (m.group(1).upper().replace("Ó", "O").replace("Á", "A").replace("Í", "I"), (m.group(2) or "").strip().upper() or None) if m else (None, None)


def tarea_de(txt):
    t, _ = etiqueta_de(txt)
    if t:
        return t
    for nombre, rx in TAREAS:
        if re.search(rx, txt[:VENTANA], re.I):
            return nombre
    return "OTRA"


def ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone().replace(tzinfo=None) if s else None


def prompt_de(p):
    t = TC.pedido_inicial(p)       # sin el preámbulo «[Workflow harness…]» de los agentes de workflow
    if t:
        return t
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines()[:6]:
        try:
            d = json.loads(l)
        except Exception:
            continue
        m = d.get("message") or {}
        if d.get("type") == "user":
            c = m.get("content")
            return c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict))
    return ""


def pieza_de(txt):
    _, p = etiqueta_de(txt)
    if p:
        return p
    m = PIEZA.search(txt[:3000])
    if not m:
        return "?"
    g = [x for x in m.groups() if x]
    return " ".join(g[:2]).upper() if len(g) > 1 else g[0].upper()


# ---- 24-10 (auditoría de medidores): ventana, tanda por NOMBRE EXACTO y las 3 unidades --------------------------------
# Compartido con costo_edicion_tanda.py y costo_renovacion.py (importan de acá). Antes la tanda se atribuía recortando el
# nombre (FOUNDER-H60-RENOVADA-7 → FOUNDER-H60 = otra tanda) y los agentes de workflow no se veían: H61 dio «0,0 M».
_BARE = re.compile(r"^([RH]\d{1,3})$", re.I)    # nombre CORTO de Leandro; «FOUNDER-H60» (con prefijo) es el de la carpeta, literal
_FOUNDER_CLAVE = re.compile(r"^FOUNDER-(H\d+)-RENOVADA-(\d+)$", re.I)
# 28-10: nombres nuevos de FOUNDER (FOUNDER-H67-R1-SILENCIO = hooks; su cuerpo vive en FOUNDER-CUERPO-H67-SI). Sin esto
# h quedaba None y el «editar h67» de Leandro se leía como «habla de OTRA tanda» (apagaba el tema del coordinador).
_FOUNDER_R = re.compile(r"^FOUNDER-(H\d+)-R\d+-", re.I)
_FOUNDER_RN = re.compile(r"^FOUNDER-(H\d+)-R(\d+)-", re.I)
_CORTO_R = re.compile(r"^(?:FOUNDER-)?(H\d+)[\s\-_]*R(\d+)$", re.I)     # 01-11: «H66 R4» · «H66-R4» · «FOUNDER-H66-R4»


def parse_dt(s):
    """«AAAA-MM-DD HH:MM» (hora local de la máquina) → datetime naive; None si no viene."""
    return dt.datetime.fromisoformat(str(s).strip().replace("T", " ")) if s else None


PARAGUAS = re.compile(r"^FOUNDER-H\d+-H\d+$", re.I)   # 28-10: FOUNDER-H66-H69 = la cola COMPARTIDA de 4 renovadas, no una tanda


def _candidatas(prefijo):
    """Carpetas «<prefijo>-*» (sin -CRUDOS/-10S ni la carpeta paraguas FOUNDER-H66-H69) en Downloads/ y Downloads/FOUNDER/.
    28-10: el paraguas contaba como 2.ª carpeta de H66 → «h66» pelado dejaba de ser de FOUNDER-H66-R1-SUPLEMENTO."""
    out = set()
    for b in (TN.DL, TN.DL / "FOUNDER"):
        if b.is_dir():
            out |= {d.name for d in b.iterdir() if d.is_dir() and re.match(rf"^{re.escape(prefijo)}-", d.name, re.I)
                    and not re.search(r"-(CRUDOS|10S)$", d.name, re.I) and not PARAGUAS.match(d.name)}
    return sorted(out)


def info_tanda(x):
    """Resuelve el nombre pedido a la tanda REAL. → dict:
      clave   nombre literal de la carpeta («FOUNDER-H60-RENOVADA-7»); None si es ambigua o es una tanda vieja sin carpeta
      h       el nombre que usa Leandro (H54 para la carpeta FOUNDER-H59-RENOVADA-3: ALIAS_CARPETA)
      ambiguo True si el nombre matchea varias carpetas («FOUNDER-H60», «H60») → el medidor exige --desde/--hasta
      arch    nombre para los archivos de salida · rx_agente / rx_mencion regex para atribuir agentes / pedidos.
    01-11: acepta también la RUTA «FOUNDER/FOUNDER-H66-R4-SOLO-LA-EDAD» y el nombre corto «H66 R4» / «H66-R4» /
    «FOUNDER-H66-R4» → la carpeta FOUNDER-H66-R4-* (si hay una sola)."""
    X = re.sub(r"^(?:.*[/\\])?(?=FOUNDER-)", "", str(x).strip().rstrip("/\\")).upper()   # «FOUNDER/FOUNDER-H66-R4-…» → la carpeta
    mr = _CORTO_R.match(X)
    if mr:                                                  # «H66 R4» → FOUNDER-H66-R4-SOLO-LA-EDAD
        cr = _candidatas(f"FOUNDER-{mr.group(1)}-R{mr.group(2)}")
        if len(cr) == 1:
            X = cr[0].upper()
    info = dict(pedido=str(x), clave=None, h=None, ambiguo=False, prefijo=None, nombres=[])
    m = _BARE.match(X)
    if m:
        hh = TN.canon(m.group(1))                          # R76 → H29
        inv = [c for c, v in TN.ALIAS_CARPETA.items() if v == hh]
        clave = inv[0] if inv else (TN.clave_exacta("FOUNDER-" + hh) if hh.startswith("H") else None)
        pref = "FOUNDER-" + hh
        info["h"] = hh
    else:
        clave = TN.clave_exacta(X)
        pref = X
    if clave is None:
        cand = _candidatas(pref) if pref.startswith("FOUNDER-") else []
        if m:       # nombre CORTO (así habla Leandro): «H60» es la carpeta sin alias (-7); FOUNDER-H60-RENOVADA-4 es H59
            cand = [c for c in cand if not TN.alias_carpeta(c)]
        if len(cand) > 1:
            info["ambiguo"], info["prefijo"] = True, pref
        elif len(cand) == 1:
            clave = cand[0]
    if clave:
        mm = _FOUNDER_CLAVE.match(clave) or _FOUNDER_R.match(clave)
        info["clave"] = clave
        info["h"] = TN.alias_carpeta(clave) or (mm.group(1).upper() if mm else info["h"])
    elif not info["ambiguo"]:
        t = TN.resolver(X)
        info["nombres"] = list(t.nombres) if t else [X]
        info["h"] = info["h"] or (t.canon if t else X)
    info["arch"] = info["clave"] or (TN.canon(X) if _BARE.match(X) else X)
    info["rx_agente"], info["rx_mencion"], info["rx_mencion_viejo"] = _regex_tanda(info)
    return info


# Las H de Leandro se corrieron el 22-10 00:01 (FINAL CLAUDE renombrado; RENOVADAS-REGISTRO: «FOUNDER-H59-RENOVADA-3 = H54»,
# «FOUNDER-H60-RENOVADA-4 = H59»). Antes de esa hora «H59» en sus pedidos es la carpeta FOUNDER-H59-RENOVADA-3 (hoy H54).
CORTE_RENOMBRE = dt.datetime(2026, 10, 22, 0, 0)


def _regex_tanda(info):
    NB, NA = r"(?<![A-Z0-9])", r"(?![A-Z0-9])"
    bare = lambda h: r"(?<![A-Z0-9-])" + re.escape(h) + NA
    A, M, V = [], [], []   # A = rótulo de agente · M = además, formas con que Leandro nombra la tanda · V = su H de ANTES del 22-10
    if info["clave"]:
        c, h = info["clave"], info["h"]
        A.append(NB + re.escape(c) + NA)
        mm = _FOUNDER_CLAVE.match(c)
        if mm and h:
            A.append(NB + re.escape(f"FOUNDER-{h}-RENOVADA-{mm.group(2)}") + NA)          # así se llama en FINAL CLAUDE
            M.append(NB + re.escape(h) + rf"[\s\-_/·]*R(?:ENOVADA)?[\s\-_]*{mm.group(2)}(?!\d)")   # «H60 R7» / «H60-R7»
        mr = _FOUNDER_RN.match(c)
        if mr:      # 01-11: los editores se rotulan «[TAREA: EDICION · H66 R4 ad2]» (no el nombre de la carpeta): H66 R4 daba 0
            A.append(NB + re.escape(mr.group(1)) + rf"[\s\-_/·]*R[\s\-_]*{mr.group(2)}(?!\d)")
        pf = re.match(r"(FOUNDER-H\d+)-", c, re.I)
        if pf:
            todas = _candidatas(pf.group(1))
            propias = [x for x in todas if not TN.alias_carpeta(x)]
            # la H pelada («h61») sólo si es de ESA tanda: alias explícito, o la única carpeta sin alias con ese prefijo
            if h and (TN.alias_carpeta(c) or len(propias) == 1):
                A.append(bare(h))
            # antes del renombrado «H59» era el prefijo literal de la carpeta; sólo si ese prefijo no es de dos carpetas
            if TN.alias_carpeta(c) or len(todas) == 1:
                V.append(bare(pf.group(1)[len("FOUNDER-"):]))
    elif info["ambiguo"]:
        A.append(NB + re.escape(info["prefijo"].upper()) + "-")
        M.append(bare(info["prefijo"].upper().replace("FOUNDER-", "")))      # «h60» pelada: las carpetas del prefijo, juntas
    else:
        A.append(NB + "(?:" + "|".join(re.escape(x.upper()) for x in info["nombres"]) + ")" + NA)
    base = [a for a in A if not a.startswith("(?<![A-Z0-9-])")]            # sin la H pelada (cambia con el renombrado)
    cmp = lambda l: re.compile("|".join(l), re.I)
    return cmp(A), cmp(A + M), cmp(base + M + V)


def entregables(info):
    """Evidencia de que la tanda YA se entregó (si el medidor da 0 con esto, el 0 es mentira): lista de textos.
    FINAL CLAUDE/<tanda>/ con mp4 · ENTREGA/ en la carpeta de trabajo · carpeta con alias (ALIAS_CARPETA)."""
    out, FC = [], TN.DL / "FINAL CLAUDE"
    nombres = set()
    if info["clave"]:
        nombres.add(info["clave"].upper())
        mm = _FOUNDER_CLAVE.match(info["clave"])
        if mm and info["h"]:
            nombres.add(f"FOUNDER-{info['h']}-RENOVADA-{mm.group(2)}".upper())
    elif info["nombres"]:
        nombres |= {n.upper() for n in info["nombres"]}
    if FC.is_dir() and nombres:
        for d in FC.iterdir():
            n = d.name.upper()
            if d.is_dir() and any(n == x or (not info["clave"] and re.match(rf"^{re.escape(x)}-", n)) for x in nombres):
                if any(d.rglob("*.mp4")):
                    out.append(f"FINAL CLAUDE/{d.name}/ con mp4")
            elif d.is_file() and d.suffix.lower() == ".mp4" and any(n.startswith(x + "-") for x in nombres):
                out.append(f"FINAL CLAUDE/{d.name}")
    if info["clave"]:
        try:
            ent = TN.dl_dir(info["clave"]) / "ENTREGA"
            if ent.is_dir() and any(ent.iterdir()):
                out.append(f"{ent.parent.name}/ENTREGA/")
        except Exception:
            pass
        if TN.alias_carpeta(info["clave"]):
            out.append(f"alias {info['clave']} = {info['h']}")
    return out[:6]


def tarea_pieza(p):
    """(TIPO, rótulo de pieza, pedido) del agente: [TAREA: TIPO · pieza] del pedido SIN el preámbulo de workflow."""
    t, pz = TC.tarea(p)
    ped = TC.pedido_inicial(p)
    if t is None:                                            # agentes viejos sin rótulo
        t, pz = tarea_de(ped), (pieza_de(ped) if ped else None)
    return t, (pz or "").strip(), ped


def piezas_de(rotulo, pedido):
    """adN/cN DISTINTOS de un agente (las continuaciones/correcciones de la misma pieza no suman)."""
    return TC.piezas([rotulo]) or TC.piezas([pedido[:300]])


def agente_es_de(info, rotulo, pedido):
    """¿El agente es de esta tanda? Con rótulo manda el rótulo (el brief nombra otras tandas para comparar)."""
    return bool(info["rx_agente"].search((rotulo or pedido[:300]).upper()))


def fmt_u(u):
    """Las 3 unidades + pasos en una línea."""
    return (f"CRUDO {u['crudo'] / 1e6:.1f} M · EQ {u['eq'] / 1e6:.1f} M · EQ_MODELO {u['eq_modelo'] / 1e6:.1f} M · "
            f"{u['pasos']} pasos")


def fmt_modelos(u):
    pm = u.get("por_modelo") or {}
    return " · ".join(f"{k.replace('claude-', '')} {v['pasos']}p {v['crudo'] / 1e6:.1f} M (eq_modelo {v['eq_modelo'] / 1e6:.1f} M)"
                      for k, v in sorted(pm.items(), key=lambda kv: -kv[1]["crudo"])) or "—"


def u_json(u):
    """`unidades()` redondeada para guardar (campos NUEVOS; los viejos de cada json no se tocan)."""
    return {"crudo": u["crudo"], "eq": round(u["eq"]), "eq_modelo": round(u["eq_modelo"]), "pasos": u["pasos"],
            "in": u["in"], "cw": u["cw"], "cr": u["cr"], "out": u["out"],
            "por_modelo": {k: {q: round(w) for q, w in v.items()} for k, v in u["por_modelo"].items()}}


def corridas_editar(p):
    n = 0
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        if "editar.py" in l and '"tool_use"' in l:
            try:
                for c in (json.loads(l).get("message") or {}).get("content") or []:
                    if c.get("type") == "tool_use" and "editar.py" in json.dumps(c.get("input"), ensure_ascii=False):
                        n += 1
            except Exception:
                pass
    return n


def medir(desde, hasta):
    filas = []
    for tr in TC.iter_transcripts():               # coordinador + agentes + agentes de workflow (wf_*)
        p = tr["path"]
        mt = dt.datetime.fromtimestamp(p.stat().st_mtime)
        if mt < desde:
            continue
        sub = TC.es_agente(p)
        tipo = (tr["meta"].get("agentType") or "?") if sub else "principal"
        pasos, docs = analizar(p)
        if not pasos:
            continue
        t0, t1 = ts(pasos[0][3]), ts(pasos[-1][3])
        if not t0 or t0 < desde or t0 > hasta:
            continue
        cat = defaultdict(float)
        for raw, eq, cats, _ in pasos:
            for c in cats:
                cat[c] += raw / len(cats)
        pr = prompt_de(p) if sub else ""
        u = TC.unidades(TC.mensajes(p))           # las 3 unidades: tokens = CRUDO · eq · eq_modelo (precio por modelo)
        filas.append(dict(tipo=tipo, archivo=p.stem, pieza=pieza_de(pr) if sub else "-",
                          tarea=tarea_de(pr) if sub else "SESION",
                          wf=tr["wf_id"], sesion=tr["sesion"][:8],
                          t0=t0.isoformat(timespec="minutes"), pasos=len(pasos),
                          tokens=sum(x[0] for x in pasos), eq=sum(x[1] for x in pasos),
                          eq_modelo=round(u["eq_modelo"]), por_modelo=u_json(u)["por_modelo"],
                          minutos=round((t1 - t0).total_seconds() / 60, 1),
                          editar=corridas_editar(p) if sub else 0,
                          cat={k: round(v) for k, v in cat.items()}))
    return filas


def resumen(filas, titulo, tarea=None):
    ed = [f for f in filas if f["tipo"] != "principal" and (tarea is None or f["tarea"] == tarea)]
    pr = [f for f in filas if f["tipo"] == "principal"]
    print(f"\n### {titulo}" + (f" · sólo tarea {tarea}" if tarea else ""))
    if tarea is None and ed:
        cnt = defaultdict(list)
        for f in ed:
            cnt[f["tarea"]].append(f)
        print("  agentes por TIPO DE TAREA (⛔ comparar sólo dentro del mismo tipo — `--tarea EDICION`):")
        for t, g in sorted(cnt.items(), key=lambda x: -len(x[1])):
            md = lambda k: sorted(x[k] for x in g)[len(g) // 2]
            print(f"    {t:12} n={len(g):3} · mediana {md('pasos'):4} pasos · {md('tokens')/1e6:5.1f} M · {md('minutos'):5.0f} min · {md('editar'):3} corridas")
    for nombre, grupo in (("agentes (por agente)", ed), ("sesión principal (por sesión)", pr)):
        if not grupo:
            print(f"  {nombre}: sin datos"); continue
        def q(k, pct):
            v = sorted(f[k] for f in grupo); return v[min(len(v) - 1, int(pct * len(v)))]
        print(f"  {nombre}: n={len(grupo)}")
        for k, u, esc in (("pasos", "", 1), ("tokens", " M", 1e6), ("eq", " M eq", 1e6), ("eq_modelo", " M eq_mod", 1e6),
                          ("minutos", " min", 1), ("editar", " corridas", 1)):
            if k == "editar" and nombre.startswith("sesión"):
                continue
            print(f"    {k:8} mediana {q(k, .5)/esc:8.1f}{u} · p75 {q(k, .75)/esc:8.1f}{u} · total {sum(f[k] for f in grupo)/esc:9.1f}{u}")
    if ed:
        tot = defaultdict(float)
        for f in ed:
            for c, v in f["cat"].items():
                tot[c] += v
        T = sum(tot.values()) or 1
        print("  reparto del gasto del editor por categoría: " + " · ".join(f"{c} {100*v/T:.0f}%" for c, v in sorted(tot.items(), key=lambda x: -x[1])))
        pm = defaultdict(lambda: [0, 0.0, 0.0])
        for f in ed:
            for mod, v in (f.get("por_modelo") or {}).items():
                pm[mod][0] += v["pasos"]; pm[mod][1] += v["crudo"]; pm[mod][2] += v["eq_modelo"]
        print("  reparto por modelo: " + " · ".join(f"{m.replace('claude-', '')} {a}p {b/1e6:.1f} M (eq_mod {c/1e6:.1f} M)"
                                                    for m, (a, b, c) in sorted(pm.items(), key=lambda kv: -kv[1][1])))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde"); ap.add_argument("--hasta"); ap.add_argument("--corte"); ap.add_argument("--json")
    ap.add_argument("--piezas", action="store_true", help="lista cada agente con su pieza y tipo de tarea")
    ap.add_argument("--tarea", help="EDICION · CORRECCION · HERRAMIENTA · ANALISIS · PDF · TRANSCRIBIR · OTRA")
    a = ap.parse_args()
    # --hasta «2026-10-23» = hasta el FIN de ese día (como siempre); con hora «2026-10-23 02:30» = esa hora exacta
    hasta = (dt.datetime.fromisoformat(a.hasta) + (dt.timedelta(days=1) if ":" not in a.hasta else dt.timedelta(0))
             if a.hasta else dt.datetime.now())
    desde = dt.datetime.fromisoformat(a.desde) if a.desde else hasta - dt.timedelta(days=7)
    filas = medir(desde, hasta)
    t = a.tarea.upper() if a.tarea else None
    if a.corte:
        c = dt.datetime.fromisoformat(a.corte)
        resumen([f for f in filas if dt.datetime.fromisoformat(f["t0"]) < c], f"ANTES de {a.corte}", t)
        resumen([f for f in filas if dt.datetime.fromisoformat(f["t0"]) >= c], f"DESPUÉS de {a.corte}", t)
    else:
        resumen(filas, f"{desde:%Y-%m-%d} → {hasta:%Y-%m-%d}", t)
    if a.piezas:
        print("\n  inicio            tarea        pieza        pasos   tokens   eq      eq_mod   min  editar.py")
        for f in sorted((f for f in filas if f["tipo"] != "principal" and (t is None or f["tarea"] == t)), key=lambda f: f["t0"]):
            print(f"  {f['t0']}  {f['tarea']:12} {f['pieza']:11} {f['pasos']:5} {f['tokens']/1e6:6.1f}M {f['eq']/1e6:5.2f}M {f['eq_modelo']/1e6:5.2f}M {f['minutos']:6.0f}  {f['editar']:3}")
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\n-> {a.json}")


if __name__ == "__main__":
    main()
