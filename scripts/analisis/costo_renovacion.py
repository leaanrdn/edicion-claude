# -*- coding: utf-8 -*-
"""costo_renovacion.py — QUÉ SE HACE en una renovación y CUÁNTO CUESTA cada etapa (tokens y tiempo), MEDIDO.

    python scripts/analisis/costo_renovacion.py --plan          # ANTES de empezar: las etapas + la base medida
    python scripts/analisis/costo_renovacion.py R70             # AL CERRAR los docs: lo real de esa tanda, contra la base
    python scripts/analisis/costo_renovacion.py R64 R65 R66     # (re)medir varias: actualiza la base

Leandro 01-10: «haz algo para que la próxima vez que traiga una renovación y deba crear los docs de
producción/bloques + análisis de videos de referencia, te informes de lo que se hace + coste de todo
(tokens y tiempo)». `--plan` es lo que se lee (y se le dice a Leandro) antes de la primera etapa; la medición
de la tanda es lo que se le reporta al cerrar. Los números NO se copian a ningún doc: salen de
`analisis/_costos/renovaciones.json`, que este script reescribe cada vez que mide una tanda.

CÓMO MIDE (misma cuenta que `costo_edicion.py`: pasos por `message.id`, tokens reales y «eq»):
  · Cada paso (respuesta de la API) del hilo principal y de los agentes se atribuye a una TANDA por lo que
    NOMBRA en sus tool calls o en el pedido de Leandro (`R69`, `guiones/R69/…`, `_bloques-r69.json`); el paso
    que no nombra ninguna hereda la última. Si nombra dos, se reparte en partes iguales.
  · …y a una ETAPA por el comando/archivo que toca (tabla ETAPAS). El paso sin marca toma la etapa del
    primer comando reconocible de su turno (lo anterior es preparación) o, si ya hubo uno, la del último.
  · TIEMPO = reloj activo: generar + esperar la herramienta. La espera a Leandro (o a un agente en segundo
    plano) NO cuenta. Los minutos de los agentes van aparte: corren en paralelo, no se suman al reloj.
⚠ La atribución es por MENCIÓN y herencia: no es exacta como una etiqueta. La columna «directo» dice qué
  parte de los pasos nombró su etapa (el resto es heredado). Una tanda con «directo» bajo se mira con cuidado.
⚠ Un agente con `[TAREA: EDICION|CORRECCION …]` o de tipo `editor` va entero a EDICION (fuera de los docs).
"""
import argparse, datetime as dt, json, os, re, statistics, sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
from costo_edicion import (BASE, etiqueta_de, ts, TC, info_tanda, entregables, parse_dt, fmt_u, fmt_modelos,  # noqa: E402
                           CORTE_RENOMBRE)
import tanda_nombre as TN  # noqa: E402  (16-10) R<NN> viejo y H<NN> nuevo; R76 = H29

RAIZ = Path(__file__).resolve().parents[2]
COSTOS = Path(os.environ.get("EDICION_COSTOS_DIR") or RAIZ / "analisis/_costos")   # el env es para probar sin tocar el árbol
BASE_JSON = COSTOS / "renovaciones.json"
EXTRA = []   # (clave de salida, info_tanda) de las tandas FOUNDER pedidas por nombre exacto: sus menciones no son «R<NN>/H<NN>»

# (clave, qué se hace, con qué) — en el ORDEN en que se hace. Es lo que imprime `--plan`.
ETAPAS = [
    ("DESCARGA",    "bajar el Drive de la renovada (docx de guiones + un video de referencia por pieza)",
                    "scripts/drive/bajar_carpeta_drive.py <URL> --tanda RNN"),
    ("REFERENCIAS", "análisis de los videos de referencia EN TEXTO: plano a plano, HABLA/VO, sexo-edad, objeto en mano, "
                    "inserts (Gemini, 1 llamada por video) + música de cada referencia + ficha visual (subagente Sonnet)",
                    "scripts/verificar/preflight_referencias.py Downloads/RNN · scripts/musica/musica_referencias.py · "
                    "analisis/_PROMPT-ficha-visual-referencias.md"),
    ("GUION",       "guión de trabajo: partir el texto en bloques de 8 s, matriz (formato real de cada referencia) y "
                    "mostrarla a Leandro ANTES del spec",
                    "scripts/guion/partir_10s.py <docx.md> --clip 8 --md"),
    ("BLOQUES",     "spec + rellenos + el doc de bloques GENERADO (prompts de imagen, audiolines, b-roll)",
                    "_bloques-rNN.json → scripts/guion/rellenos.py --aplicar → armar_bloques.py"),
    ("GATES",       "el gate único de la tanda hasta verde",
                    "python qa_reno.py guiones/RNN/"),
    ("PDF",         "PDF de producción generado + auditoría + bloques pendientes + cola de la tanda",
                    "scripts/pdf/pdf_produccion_desde_bloques.py → pdf_auditoria.py → bloques_pendientes.py"),
]
DOCS = [e[0] for e in ETAPAS]
# Fuera del TOTAL DOCS, en filas aparte (se informan, no se esconden):
FUERA = [("OTRO", "OTRO (turnos de la tanda sin comando reconocible: charla, lecturas, decisiones)"),
         ("SISTEMA", "SISTEMA (herramientas y reglas escritas durante la tanda)"),
         ("EDICION", "EDICION (cuando llegan los clips; se mide por pieza con costo_edicion.py)")]

# El ORDEN de prueba importa (el comando del PDF nombra el doc de bloques; `armar_bloques` nombra el guión).
MARCAS = [(k, re.compile(rx, re.I)) for k, rx in [
    # medir el costo no es costo de la tanda: el paso se DESCARTA y corta la herencia (01-10: la sesión que
    # escribió este script nombraba R68/R69 en sus comandos y se las cargaba a esas tandas)
    ("MEDICION",    r"costo_renovacion|costo_edicion|costo_agentes|OPTIMIZ"),
    ("EDICION",    r"editar\.py|ficha_pieza|_FICHA\.md|_edicion\.json|qa_clips_generados|transcribir\.py|/R\d{2}/ad[A-Z]*\d|"
                    r"FINAL CLAUDE|\"subagent_type\": ?\"editor\"|build\.py|subs\.py|fx_pass|qa_cortes|_HISTORIAL"),
    ("GATES",       r"qa_reno|qa_tanda|variedad\.py|qa_prompts_imagen|qa_calco|qa_coherencia"),
    ("PDF",         r"scripts/pdf/|pdf_reno|pdf_produccion|pdf_auditoria|presentacion\.(md|pdf)|bloques_pendientes|-placas\.md"),
    ("REFERENCIAS", r"preflight_referencias|planos_referencia|objeto_en_mano|inserts_referencia|musica_referencias|"
                    r"identificar_musica|_referencias|_PREFLIGHT|ficha-visual|-referencias\.md|leer_frames"),
    ("DESCARGA",    r"bajar_carpeta_drive|Google_Drive|\.docx|/_raw/"),
    ("BLOQUES",     r"_bloques-r\d+\.json|rellenos\.py|armar_bloques|avatar-bloques|cadencia_clip"),
    ("GUION",       r"partir_10s|guiones/R\d{2}[^/\"]*/mentra-r\d+|banco-hooks|_RENOVACIONES"),
]]
# (16-10) R<NN> viejo y H<NN> nuevo (un H pegado a «R<NN>-» o «FOUNDER-» es etiqueta, no tanda); se cuenta por nombre canon
from tema_sesion import TANDA  # noqa: E402  — 18-11: fuente única (scripts/comun/tema_sesion.py), no una copia
# Un pedido que habla de OTRA cosa sin nombrar tanda corta la herencia (si no, FOUNDER heredaba la última reno).
from tema_sesion import OTRA_COSA  # noqa: E402  — 18-11: + HERRAMIENTA / XC / Cola Flow (la misma de costo_total_renovada y candados)
AVISO = re.compile(r"^\s*(<task-notification|<agent-message|\[SYSTEM NOTIFICATION|Subagent hand-back|<system-reminder|<local-command|<command-)", re.I)


# SISTEMA = escribir herramientas o reglas (un .py, reglas/, CLAUDE.md, IMPREVISTOS, skill, hook, memoria) en
# medio de la tanda. Es costo real pero NO de producir la tanda: va en fila aparte, fuera del TOTAL DOCS
# (01-10: la sesión que construyó `preflight_referencias.py` le cargaba 189 pasos a «REFERENCIAS» de R68).
SISTEMA = re.compile(r"\.py$|/reglas/|CLAUDE\.md$|IMPREVISTOS|SKILL\.md$|/\.claude/|/memory/|TOOLING|SISTEMA\.md$|"
                     r"ARQUITECTURA|RUNBOOK|/analisis/_PROMPT", re.I)


def etapa_de(s):
    for k, rx in MARCAS:
        if rx.search(s):
            return k
    return None


def etapa_de_paso(tools):
    """La etapa de un paso sale de sus tool calls; escribir un archivo del sistema manda sobre lo que nombre."""
    s = json.dumps([t.get("input") for t in tools], ensure_ascii=False).replace("\\\\", "/")
    if MARCAS[0][1].search(s):
        return "MEDICION", s
    for t in tools:
        fp = str((t.get("input") or {}).get("file_path") or "").replace("\\", "/")
        if t.get("name") in ("Edit", "Write", "NotebookEdit") and SISTEMA.search(fp):
            return "SISTEMA", s
    return etapa_de(s), s


def tandas_de(s, t=None):
    """Tandas nombradas en un texto. `t` = hora del texto: las H de Leandro se corrieron el 22-10 (CORTE_RENOMBRE),
    una «H59» anterior es otra carpeta que la «H59» de hoy (ver costo_edicion.info_tanda)."""
    out = {TN.canon(("R" + r) if r else ("H" + h)) for r, h in TANDA.findall(s)}
    if EXTRA:
        viejo = bool(t and ts(t) and ts(t) < CORTE_RENOMBRE)
        out |= {k for k, i in EXTRA if i["rx_mencion_viejo" if viejo else "rx_mencion"].search(s)}
    return sorted(out)


def leer(p):
    """→ lista de pasos {tandas, etapa, directo, tokens, eq, seg, t} de una transcripción (hilo o agente)."""
    lineas = []
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            lineas.append(json.loads(l))
        except Exception:
            pass                                   # línea truncada de la sesión en curso
    sub = TC.es_agente(p)          # también los de workflow (subagents/workflows/wf_*)
    grupos, eventos = {}, []
    for d in lineas:
        m, t = d.get("message") or {}, d.get("timestamp")
        if not t:
            continue
        if d.get("type") == "assistant" and m.get("usage"):
            mid = m.get("id") or d.get("uuid")
            g = grupos.setdefault(mid, {"u": m["usage"], "tools": [], "t": t, "seg": 0.0, "modelo": m.get("model") or ""})
            g["tools"] += [c for c in (m.get("content") or []) if isinstance(c, dict) and c.get("type") == "tool_use"]
            eventos.append(("a", t, mid))
        elif d.get("type") == "user":
            c = m.get("content")
            if isinstance(c, list) and any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
                eventos.append(("r", t, None))
            else:
                txt = c if isinstance(c, str) else " ".join(x.get("text", "") for x in (c or []) if isinstance(x, dict))
                eventos.append(("u", t, txt))
    if not grupos:
        return []
    # estado inicial: en un agente, la tanda y la etapa salen de SU pedido y la tanda queda fija
    tandas, etapa, fija, forzada = [], None, False, None
    if sub:
        pedido = TC.pedido_inicial(p) or next((x[2] for x in eventos if x[0] == "u"), "")   # sin el preámbulo de workflow
        tipo = TC._meta(p).get("agentType", "")
        tandas, fija = tandas_de(pedido[:3000], eventos[0][1] if eventos else None), True
        if etiqueta_de(pedido)[0] in ("EDICION", "CORRECCION") or tipo == "editor":
            forzada = "EDICION"
        etapa = forzada or etapa_de(pedido[:1500])
    pasos, turno, visto, ultimo, previo = [], [], set(), None, None

    def cerrar_turno():
        # sin marca ANTES del primer comando reconocible del turno → es preparación de ese comando
        primero = next((x["etapa"] for x in turno if x["directo"]), None)
        for x in turno:
            if x["directo"]:
                break
            if primero:
                x["etapa"] = primero
        turno.clear()

    for tipo_ev, t, dato in eventos:
        if previo and tipo_ev != "u":              # la espera a Leandro / a un aviso no es trabajo
            seg = (ts(t) - ts(previo)).total_seconds()
            mid = dato if tipo_ev == "a" else ultimo
            if mid in grupos and seg > 0:
                grupos[mid]["seg"] += seg
        previo = t
        if tipo_ev == "u":
            if not AVISO.search(dato or ""):
                cerrar_turno()
                if not sub:
                    etapa = None                   # la etapa NO cruza un pedido de Leandro: turno sin comando → OTRO
                if not fija:
                    tm = tandas_de((dato or "")[:800], t)
                    if tm:
                        tandas = tm
                    elif OTRA_COSA.search((dato or "")[:800]):
                        tandas, etapa = [], None
            continue
        if tipo_ev != "a" or dato in visto:
            if tipo_ev == "a":
                ultimo = dato
            continue
        visto.add(dato); ultimo = dato
        g = grupos[dato]
        e, s = etapa_de_paso(g["tools"])
        if e == "MEDICION":
            if not fija:
                tandas = []
            etapa = None
            continue
        if not fija:
            tm = tandas_de(s, g["t"])
            if tm:
                tandas = tm
        e = forzada or e
        if e:
            etapa = e
        u = g["u"]
        raw = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("output_tokens", 0)
        eq = u.get("input_tokens", 0) + 1.25 * u.get("cache_creation_input_tokens", 0) + 0.1 * u.get("cache_read_input_tokens", 0) + 5 * u.get("output_tokens", 0)
        eqm = TC.unidades([{"usage": u, "modelo": g["modelo"]}])["eq_modelo"]
        paso = dict(tandas=list(tandas), etapa=etapa or "OTRO", directo=bool(e), tokens=raw, eq=eq, eq_modelo=eqm,
                    modelo=g["modelo"] or "?", g=g, t=g["t"], agente=sub)
        pasos.append(paso); turno.append(paso)
    cerrar_turno()
    for x in pasos:
        x["seg"] = x.pop("g")["seg"]
    return pasos


def medir(objetivo, desde, hasta=None, ventana=False):
    """→ {tanda: {etapa: {hilo|agentes: {pasos, tokens, eq, eq_modelo, min, directo}}, _t0, _t1, _totales}}
    `ventana`: --desde/--hasta explícitos → cuenta sólo los PASOS dentro de [desde, hasta) (agentes y hilo);
    si no, `desde` sólo descarta transcripciones viejas (como siempre)."""
    out = {t: defaultdict(lambda: {"hilo": defaultdict(float), "agentes": defaultdict(float)}) for t in objetivo}
    tot = {t: {"hilo": defaultdict(float), "agentes": defaultdict(float)} for t in objetivo}
    modelos = {t: defaultdict(lambda: defaultdict(float)) for t in objetivo}
    rango = {t: [None, None] for t in objetivo}
    extra = {k: i for k, i in EXTRA}
    pats = [i["rx_mencion"].pattern + "|" + i["rx_mencion_viejo"].pattern if t in extra else re.escape(t)
            for t in objetivo for i in [extra.get(t)]]
    rx = re.compile("|".join(pats), re.I)
    for tr in TC.iter_transcripts():               # coordinador + agentes + agentes de workflow (wf_*)
        p = tr["path"]
        if dt.datetime.fromtimestamp(p.stat().st_mtime) < desde:
            continue
        if not rx.search(p.read_text(encoding="utf-8", errors="replace")):
            continue                               # la transcripción no nombra ninguna de las tandas pedidas
        for x in leer(p):
            if ventana and not (desde <= ts(x["t"]) < (hasta or dt.datetime.now())):
                continue
            for t in x["tandas"]:
                if t not in out:
                    continue
                k = 1 / len(x["tandas"])
                quien = "agentes" if x["agente"] else "hilo"
                c = out[t][x["etapa"]][quien]
                c["pasos"] += k; c["tokens"] += k * x["tokens"]; c["eq"] += k * x["eq"]; c["eq_modelo"] += k * x["eq_modelo"]
                c["min"] += k * x["seg"] / 60; c["directo"] += k * x["directo"]
                T = tot[t][quien]
                T["pasos"] += k; T["crudo"] += k * x["tokens"]; T["eq"] += k * x["eq"]; T["eq_modelo"] += k * x["eq_modelo"]
                M_ = modelos[t][x["modelo"]]
                M_["pasos"] += k; M_["crudo"] += k * x["tokens"]; M_["eq"] += k * x["eq"]; M_["eq_modelo"] += k * x["eq_modelo"]
                r = rango[t]
                r[0] = min(r[0] or x["t"], x["t"]); r[1] = max(r[1] or x["t"], x["t"])
    res = {}
    for t in objetivo:
        if not out[t]:
            continue
        res[t] = {e: {q: {k: round(v, 1) for k, v in c.items()} for q, c in d.items() if c} for e, d in out[t].items()}
        res[t]["_t0"], res[t]["_t1"] = (ts(rango[t][0]).isoformat(timespec="minutes"), ts(rango[t][1]).isoformat(timespec="minutes"))
        # campos NUEVOS (24-10): las 3 unidades de TODAS las etapas + reparto por modelo (los de arriba no cambian)
        res[t]["_totales"] = {q: {k: round(v) for k, v in c.items()} for q, c in tot[t].items()}
        res[t]["_por_modelo"] = {m: {k: round(v) for k, v in c.items()} for m, c in modelos[t].items()}
    return res


def suma(d, etapas, quien, k):
    return sum(d.get(e, {}).get(quien, {}).get(k, 0) for e in etapas)


def M(v):
    return f"{v/1e6:6.1f} M"


def base():
    b = json.loads(BASE_JSON.read_text(encoding="utf-8")) if BASE_JSON.exists() else {}
    return {TN.canon(k): v for k, v in b.items()}     # (16-10) la fila escrita como R76 vive ahora como H29


def mediana(b, etapas, quien, k, excluir=()):
    v = [suma(d, etapas, quien, k) for t, d in b.items() if t not in excluir]
    return statistics.median(v) if v else None


def informe(t, d, b):
    L = [f"# {t} — costo de la renovación (medido {dt.datetime.now():%Y-%m-%d %H:%M}) · actividad {d['_t0']} → {d['_t1']}", "",
         "| etapa | hilo: pasos | hilo: tokens | hilo: min | agentes: pasos | agentes: tokens | agentes: min | directo | base (mediana, hilo+agentes) |",
         "|---|---|---|---|---|---|---|---|---|"]
    otros = [x for x in b if x != t]
    def fila(nombre, etapas):
        hp, ht, hm = (suma(d, etapas, "hilo", k) for k in ("pasos", "tokens", "min"))
        ap, at, am = (suma(d, etapas, "agentes", k) for k in ("pasos", "tokens", "min"))
        dr = suma(d, etapas, "hilo", "directo") + suma(d, etapas, "agentes", "directo")
        bt = (mediana(b, etapas, "hilo", "tokens", (t,)) or 0) + (mediana(b, etapas, "agentes", "tokens", (t,)) or 0)
        bm = mediana(b, etapas, "hilo", "min", (t,))
        ref = f"{M(bt)} · {bm:.0f} min de hilo (n={len(otros)})" if otros else "sin base"
        pct = f"{100*dr/(hp+ap):.0f} %" if hp + ap else "—"
        return f"| {nombre} | {hp:.0f} | {M(ht)} | {hm:.0f} | {ap:.0f} | {M(at)} | {am:.0f} | {pct} | {ref} |"
    for e in DOCS:
        if e in d:
            L.append(fila(e, [e]))
    L.append(fila("**TOTAL DOCS**", DOCS))
    for e, nombre in FUERA:
        if e in d:
            L.append(fila(nombre, [e]))
    tt = d.get("_totales")
    if tt:     # (24-10) las 3 unidades de TODAS las etapas, hilo y agentes, y el reparto por modelo
        U = lambda q: dict(crudo=tt[q].get("crudo", 0), eq=tt[q].get("eq", 0), eq_modelo=tt[q].get("eq_modelo", 0), pasos=tt[q].get("pasos", 0))
        L += ["", f"**Unidades (todas las etapas)** — hilo: {fmt_u(U('hilo'))} · agentes: {fmt_u(U('agentes'))}",
              "por modelo: " + fmt_modelos({"por_modelo": d.get("_por_modelo", {})})]
    L += ["", "tokens = reales (input + caché + output) = CRUDO · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con caché 1 h ×2 y precio del "
          "modelo (estimado) · min de hilo = reloj activo, sin la espera a Leandro · los min de "
          "agentes corren en paralelo, no se suman · «directo» = pasos que nombraron su etapa (el resto, heredado).",
          "Atribución por mención (`costo_renovacion.py`, cabecera): MEDIDO con ese margen, no exacto."]
    return "\n".join(L)


def plan():
    b = base()
    print("RENOVACIÓN — QUÉ SE HACE Y CUÁNTO CUESTA (docs de producción/bloques + análisis de referencias)")
    if b:
        print(f"base MEDIDA sobre {len(b)} tanda(s): {', '.join(sorted(b))} — mediana por etapa (hilo principal + agentes)\n")
    else:
        print("⚠ SIN BASE todavía: `python scripts/analisis/costo_renovacion.py R68 R69` la crea. Decir «sin medir».\n")
    for i, (e, que, con) in enumerate(ETAPAS, 1):
        print(f"{i}. {e} — {que}\n     con: {con}")
        if b:
            ht, hm, hp = (mediana(b, [e], "hilo", k) for k in ("tokens", "min", "pasos"))
            at, am = (mediana(b, [e], "agentes", k) for k in ("tokens", "min"))
            print(f"     costo: hilo {M(ht)} · {hm:.0f} min · {hp:.0f} pasos   +   agentes {M(at)} · {am:.0f} min")
    if b:
        tot = [suma(d, DOCS, "hilo", "tokens") + suma(d, DOCS, "agentes", "tokens") for d in b.values()]
        mn = [suma(d, DOCS, "hilo", "min") for d in b.values()]
        print(f"\nTOTAL DOCS por tanda: mediana {M(statistics.median(tot))} · {statistics.median(mn):.0f} min de hilo "
              f"(rango {M(min(tot)).strip()} – {M(max(tot)).strip()} · {min(mn):.0f}–{max(mn):.0f} min; n={len(b)}: con n chico, decirlo)")
        for e, nombre in FUERA[:2]:
            v = [suma(d, [e], "hilo", "tokens") + suma(d, [e], "agentes", "tokens") for d in b.values()]
            print(f"  + fuera del total · {nombre}: mediana {M(statistics.median(v)).strip()} (rango {M(min(v)).strip()} – {M(max(v)).strip()})")
    print("\nLa EDICIÓN (cuando llegan los clips) se mide aparte: `costo_edicion.py --tarea EDICION` (por pieza).")
    print("⛔ ANTES de la primera etapa: decirle a Leandro estas etapas con su costo (MEDIDO, n y rango).")
    print("⛔ AL CERRAR los docs: `python scripts/analisis/costo_renovacion.py R<NN>` y reportarle lo real contra esta base.")


PENDIENTE = BASE_JSON.parent / "_PENDIENTE-primer-uso-real.md"


def pendiente(medidas=()):
    """Mientras exista el archivo, se imprime: el flujo nunca corrió en una renovación real y hay que ANOTAR
    cómo salió la primera vez (Leandro 01-10). Al medir, sólo si la tanda es nueva (no estaba en la base)."""
    if PENDIENTE.exists() and (medidas is None or medidas):
        print("\n" + "─" * 100 + "\n" + PENDIENTE.read_text(encoding="utf-8").rstrip() + "\n" + "─" * 100)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("tandas", nargs="*", help="R70 [R71 …] · H61 · FOUNDER-H61-RENOVADA-5 (nombre EXACTO de la carpeta)")
    ap.add_argument("--plan", action="store_true", help="las etapas + la base medida (se lee ANTES de empezar)")
    ap.add_argument("--desde", help="«AAAA-MM-DD HH:MM» hora local: con --desde/--hasta SÓLO cuentan los pasos de esa ventana "
                                    "(agentes e hilo); sin ellos, descarta transcripciones anteriores a la fecha (default: 60 días)")
    ap.add_argument("--hasta", help="«AAAA-MM-DD HH:MM» hora local (default: ahora)")
    ap.add_argument("--no-fijar", action="store_true", help="medir sin tocar la base")
    a = ap.parse_args()
    if a.plan or not a.tandas:
        plan()
        return pendiente(None)
    infos = [info_tanda(t) for t in a.tandas]
    amb = [t for t, i in zip(a.tandas, infos) if i["ambiguo"]]
    if amb and not (a.desde or a.hasta):
        sys.exit(f"{', '.join(amb)}: nombre AMBIGUO (matchea varias carpetas). Pedí el nombre exacto de la carpeta "
                 f"(p. ej. FOUNDER-H60-RENOVADA-7) o una ventana: --desde \"AAAA-MM-DD HH:MM\" --hasta \"AAAA-MM-DD HH:MM\"")
    EXTRA[:] = [(i["arch"], i) for i in infos if i["clave"] or i["ambiguo"]]   # FOUNDER: se atribuye por nombre exacto
    objetivo = [i["arch"] if (i["clave"] or i["ambiguo"]) else TN.canon(t.upper()) for t, i in zip(a.tandas, infos)]
    ventana = bool(a.desde or a.hasta)
    desde = parse_dt(a.desde) if a.desde else dt.datetime.now() - dt.timedelta(days=60)
    hasta = parse_dt(a.hasta) if a.hasta else None
    res, b = medir(objetivo, desde, hasta, ventana), base()
    nuevas = [t for t in res if t not in b]
    cero = []
    for t, i in zip(objetivo, infos):
        if t not in res:
            print(f"{t}: ninguna transcripción la nombra desde {desde:%Y-%m-%d} (los registros duran 90 días)")
            ent = entregables(i)
            if ent:   # ⚠ una tanda con entregables no puede medir 0 (así H61 daba «0,0 M»): no se escribe nada
                print(f"⚠ CERO SOSPECHOSO: {t} tiene entregables ({'; '.join(ent)}) pero el medidor da 0 pasos / 0 tokens"
                      f"{' en la ventana ' + str(desde) + ' → ' + str(hasta or 'ahora') if ventana else ''}. NO se guarda nada.")
                cero.append(t)
            continue
        txt = informe(t, res[t], b)
        print(txt + "\n")
        if not a.no_fijar and not ventana:
            b[t] = res[t]
            BASE_JSON.parent.mkdir(parents=True, exist_ok=True)
            (BASE_JSON.parent / f"{t}-costo-renovacion.md").write_text(txt + "\n", encoding="utf-8")
    if ventana and res and not a.no_fijar:
        print("(ventana explícita --desde/--hasta: medición PARCIAL, no se toca la base)")
    elif not a.no_fijar and res:
        BASE_JSON.parent.mkdir(parents=True, exist_ok=True)
        BASE_JSON.write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
        try:
            print(f"-> base actualizada: {BASE_JSON.relative_to(RAIZ)}")
        except ValueError:
            print(f"-> base actualizada: {BASE_JSON}")
    pendiente(nuevas)
    if cero:
        sys.exit(2)


if __name__ == "__main__":
    main()
