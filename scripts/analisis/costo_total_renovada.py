# -*- coding: utf-8 -*-
"""costo_total_renovada.py — cuánto gastó UNA RENOVADA de punta a punta, en tokens de Claude y en % del plan semanal.

    python scripts/analisis/costo_total_renovada.py H29                    # informe en pantalla
    python scripts/analisis/costo_total_renovada.py H29 H70 H71 H72 H73 --guardar
        → analisis/_costos/<T>-costo-total.md + analisis/_costos/costo-total-renovadas.json

Leandro 11-11: «deben haber reportes de costo de absolutamente todo lo que tenga que ver con una renovada, siempre.
desde el primer instante del analisis de REFS, hasta la entrega.» Antes había dos medidores sueltos: `costo_renovacion.py`
(los docs) y `costo_edicion_tanda.py` (la edición). Ninguno medía la GENERACIÓN EN FLOW con Claude in Chrome (10-11),
ni la entrega. Éste suma TODO en una pasada, con las mismas unidades (EQ_MODELO de `transcripts_claude.unidades`).

ETAPAS (en este orden en el informe):
  REFS      bajar el Drive de la renovada + análisis de los videos de referencia
  DOCS      guión de trabajo, bloques, gates, PDF de producción
  FLOW      generar en Google Flow (agentes Claude in Chrome + el coordinador que los arma), bajar y colocar los clips
  EDICION   prellenar, ficha, plan de b-roll, editores, cierre, rojos, correcciones
  ENTREGA   FINAL CLAUDE → Drive (servir_cors, conector)
  SISTEMA   reglas, scripts y memoria escritos EN MEDIO de la tanda (costo real, pero mejora el sistema, no la pieza)
  OTRO      pasos de la tanda sin ninguna marca de etapa (charla, estado, preguntas)
  MEDIR costo (costo_*, uso_*) NO se suma a ninguna tanda.

CÓMO ATRIBUYE (la misma lógica de `costo_renovacion.py`, extendida):
  · TANDA: un agente toma la(s) tanda(s) que nombra su pedido inicial (o su descripción); el coordinador, la que nombra
    cada paso o el último pedido de Leandro (el paso que no nombra ninguna HEREDA; un pedido sobre otra cosa
    —FOUNDER, Zilvora…— corta la herencia). «H70-H73» = las 4. Si un paso nombra varias, se reparte en partes iguales.
    Sólo cuentan las tandas que existen en disco (así «&H00FFFFFF» de un sub no es la tanda H00). R76 = H29 (alias).
  · 18-11 (sesión corta): TANDA/OTRA_COSA viven en `scripts/comun/tema_sesion.py` (fuente única; candados.py y
    costo_renovacion.py usan los mismos). OTRA_COSA suma HERRAMIENTA / XC / Cola Flow; un agente de trabajo de SISTEMA
    (HERRAMIENTA, XC, programar Cola Flow) y el paso del coordinador que lo lanza NO se cargan a la tanda aunque la
    nombren («medido en H77»): van a «sin tanda». Generar en Flow sigue siendo la etapa FLOW de la renovada.
  · ETAPA: un agente de Flow / EDICION / HERRAMIENTA va entero a FLOW / EDICION / SISTEMA; el resto, por paso, según
    el comando o archivo que toca (tabla MARCAS); el paso sin marca hereda la etapa del anterior de la misma sesión.
⚠ Es atribución por MENCIÓN y herencia, no una etiqueta: la columna «directo» dice qué parte nombró su tanda.
⚠ % semanal = EQ_MODELO / `plan_1pct_eq` de `analisis/_costos/vara-procesos.json` (ESTIMADO, 28-10: 1 % ≈ 14 M).
"""
import argparse
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comun"))
import transcripts_claude as tc  # noqa: E402
import tema_sesion as TS  # noqa: E402  — 18-11: TANDA/OTRA_COSA/menciones, fuente única (re-exportados abajo)
from tema_sesion import ALIAS, OTRA_COSA, RANGO, TANDA, _canon, menciones, tandas_en_disco  # noqa: E402,F401

RAIZ = AQUI.parents[1]
DL = RAIZ.parent
COSTOS = Path(os.environ.get("EDICION_COSTOS_DIR") or RAIZ / "analisis/_costos")

ETAPAS = ["REFS", "DOCS", "FLOW", "EDICION", "ENTREGA", "SISTEMA", "OTRO"]
SUB_DOCS = {"DESCARGA": "REFS", "REFERENCIAS": "REFS", "GUION": "DOCS", "BLOQUES": "DOCS", "GATES": "DOCS", "PDF": "DOCS"}

# El ORDEN importa: lo primero que matchea gana.
MARCAS = [(k, re.compile(rx, re.I)) for k, rx in [
    ("MEDICION", r"costo_(renovacion|edicion|agentes|total)|uso_ventana|medidor_uso|vara-procesos|/_costos/|OPTIMIZ"),
    ("FLOW", r"asistido_flow|bitacora_flow|tiempos_flow|cupos_flow|portapapeles\.py|brief-flow|/_flow/|\\_flow\\|"
             r"vigilar_bajadas|desempacar_aroll|colocar_broll|ordenar_ads|doc_h\d+\.py|claude-in-chrome|SIGUE-FLOW|"
             r"SEGUIR-FLOW|flow\.google|PROCEDIMIENTO-FLOW|prediccion_ui|bajadas-\d{4}"),
    ("ENTREGA", r"servir_cors|scripts/drive/|entregar\.py|Google_Drive__(create_file|update_file|copy_file|share_file|"
                r"get_file_metadata|get_file_permissions)"),
    ("DESCARGA", r"bajar_carpeta_drive|Google_Drive__(download_file_content|read_file_content|search_files)|\.docx|/_raw/"),
    ("EDICION", r"editar\.py|ficha_pieza|_FICHA\.md|_edicion\.json|qa_clips_generados|transcribir\.py|transcribir_vo|"
                r"/[RH]\d{2}[^/\"]*/ad\d|FINAL CLAUDE|\"subagent_type\": ?\"editor\"|build\.py|subs\.py|fx_pass|qa_cortes|"
                r"_HISTORIAL|plan_broll|prellenar_edicion|mapear_pieza|prompt-editor|rojos_entrega|estado_reno|"
                r"_PLAN-BROLL|split\.json|MUESTRA-|_SIGUIENTE-SESION|cierre|quien_frena"),
    ("GATES", r"qa_reno|qa_tanda|variedad\.py|qa_prompts_imagen|qa_calco|qa_coherencia"),
    ("PDF", r"scripts/pdf/|pdf_reno|pdf_produccion|pdf_auditoria|presentacion\.(md|pdf)|bloques_pendientes|-placas\.md|"
            r"PRODUCCION\.pdf|fabrica\.py"),
    ("REFERENCIAS", r"preflight_referencias|planos_referencia|objeto_en_mano|inserts_referencia|musica_referencias|"
                    r"identificar_musica|_referencias|_PREFLIGHT|ficha-visual|-referencias\.md|leer_frames|_MAPA-REFERENCIA|"
                    r"analizar-anuncio|shot_analysis"),
    ("BLOQUES", r"_bloques-[rh]\d+\.json|rellenos\.py|armar_bloques|avatar-bloques|cadencia_clip|fonemas"),
    ("GUION", r"partir_10s|guiones/[RH]\d{2}[^/\"]*/mentra-|banco-hooks|_RENOVACIONES|guion_vs_cliente"),
]]
AVISO = re.compile(r"^\s*(<task-notification|<agent-message|\[SYSTEM NOTIFICATION|Subagent hand-back|<system-reminder|"
                   r"<local-command|<command-|This session is being continued|\[Request interrupted)", re.I)
SISTEMA_ARCH = re.compile(r"\.py$|[/\\]reglas[/\\]|CLAUDE\.md$|IMPREVISTOS|SKILL\.md$|[/\\]\.claude[/\\]|[/\\]memory[/\\]|"
                          r"TOOLING|SISTEMA\.md$|ARQUITECTURA|RUNBOOK|_RECETAS", re.I)
SCRATCH = re.compile(r"[/\\]Temp[/\\]claude[/\\]|scratchpad", re.I)
ESCRIBE = {"Edit", "Write", "NotebookEdit", "MultiEdit"}


def etapa_de(s):
    for k, rx in MARCAS:
        if rx.search(s):
            return k
    return None


def _texto_user(c):
    if isinstance(c, str):
        return c
    return "\n".join(x.get("text", "") for x in (c or []) if isinstance(x, dict) and x.get("type") == "text")


def leer(p):
    """Eventos en orden: ('u', texto) pedidos de Leandro · ('s', id) pasos; y {id: paso}."""
    ev, pasos = [], {}
    with open(p, encoding="utf-8", errors="replace") as f:
        for ln in f:
            if '"tool_use_id"' in ln:
                continue
            es_a = '"assistant"' in ln
            if not es_a and '"user"' not in ln:
                continue
            try:
                d = json.loads(ln)
            except Exception:
                continue
            ty = d.get("type")
            m = d.get("message") or {}
            if ty == "user":
                if d.get("isMeta") or d.get("isCompactSummary"):
                    continue
                t = _texto_user(m.get("content"))
                if t and not AVISO.match(t):
                    ev.append(("u", t))
            elif ty == "assistant":
                mid = m.get("id") or d.get("uuid")
                st = pasos.get(mid)
                if st is None:
                    if not m.get("usage"):
                        continue
                    st = pasos[mid] = {"usage": m["usage"], "modelo": m.get("model") or "", "ts": d.get("timestamp"),
                                       "txt": [], "escribe": []}
                    ev.append(("s", mid))
                for c in m.get("content") or []:
                    if isinstance(c, dict) and c.get("type") == "tool_use":
                        inp = c.get("input") or {}
                        st["txt"].append(c.get("name", "") + " " + json.dumps(inp, ensure_ascii=False)[:20000])
                        if c.get("name") in ESCRIBE:
                            st["escribe"].append(str(inp.get("file_path") or inp.get("notebook_path") or ""))
    return ev, pasos


def _eqm(st):
    return tc.unidades([{"usage": st["usage"], "modelo": st["modelo"]}])["eq_modelo"]


def cabecera(p, tipo, validas):
    """(etapa forzada, tandas fijas, fuera) de una transcripción: un agente las toma de su pedido/[TAREA]; el coordinador
    no. 18-11: fuera=True = agente de trabajo de SISTEMA (HERRAMIENTA, programar Cola Flow, XC en su encabezado): no se
    carga a ninguna tanda aunque su brief la nombre."""
    forzada, t_fija, fuera = None, set(), False
    if tipo != "coordinador":
        ped = tc.pedido_inicial(p)
        meta = tc._meta(p)
        t_fija = menciones(ped[:6000], validas) or menciones(str(meta.get("description", "")), validas)
        tar = (tc.tarea(p)[0] or "").upper()
        cab = ped[:3000]
        if tar == "HERRAMIENTA" or re.search(r"\b(Implement\w*|Programar|Construir)\b.{0,40}\bCola Flow", cab, re.I):
            forzada = "SISTEMA"            # programar Cola Flow / un script = SISTEMA aunque diga «Flow»
        elif tar in ("EDICION", "CORRECCION") or meta.get("agentType") == "editor":
            forzada = "EDICION"            # antes que FLOW: el brief de un editor nombra los clips «de Flow»
        elif re.search(r"Google Flow|\bFlow\b.*\bH\d{2}|Claude in Chrome|flow\.google", cab, re.I):
            forzada = "FLOW"
        elif tar == "PDF":
            forzada = "DOCS"
        fuera = forzada == "SISTEMA" or (tar not in ("EDICION", "CORRECCION") and "XC" in TS.temas(cab))
        if fuera:
            t_fija = set()
    return forzada, t_fija, fuera


def atribuir(p, tipo, validas, tmin=None, leido=None):
    """Paso a paso, la atribución que suma `procesar`: ({forzada, t_fija}, [(id, ts, eqm, tandas, etapa, directo)]).
    `tandas` = tupla ordenada (vacía = sin tanda; el costo se reparte en partes iguales). `leido` = (ev, pasos) de `leer`
    ya hechos (11-11: `costo_clips_tropiezos.py` lee una sola vez y pide esta misma atribución)."""
    p = Path(p)
    ev, pasos = leido if leido is not None else leer(p)
    forzada, t_fija, fuera = cabecera(p, tipo, validas)
    filas = []
    cur_t, cur_e = set(t_fija), None
    for kind, x in ev:
        if kind == "u":
            if tipo == "coordinador":
                m = menciones(x, validas)
                if m:
                    cur_t = m
                elif OTRA_COSA.search(x):
                    cur_t = set()
            continue
        st = pasos[x]
        txt = "\n".join(st["txt"])
        e = etapa_de(txt) if txt else None
        if e == "MEDICION":
            cur_e = "MEDICION"
            continue
        directo = False
        if fuera:
            ts_ = set()
        elif t_fija:
            ts_ = t_fija
            directo = True
        else:
            m = menciones(txt, validas) if txt else set()
            if m:
                cur_t, directo = m, True
            ts_ = cur_t
            if txt and TS.temas(txt) & TS.TRABAJO_SISTEMA:     # 18-11: lanzar/escribir HERRAMIENTA·XC·Cola Flow
                ts_, directo = set(), False                  # (este paso; la herencia sigue para el próximo)
        if e:
            cur_e = SUB_DOCS.get(e, e)
        etapa = forzada or cur_e
        if not forzada and any(SISTEMA_ARCH.search(f) and not SCRATCH.search(f) for f in st["escribe"]):
            etapa = "SISTEMA"
        if etapa in (None, "MEDICION"):
            etapa = "OTRO" if etapa is None else None
        if etapa is None:
            continue
        if tmin and (st["ts"] or "")[:19] < tmin:
            continue
        filas.append((x, st["ts"], _eqm(st), tuple(sorted(ts_)), etapa, directo))
    return {"forzada": forzada, "t_fija": t_fija, "fuera": fuera}, filas


def procesar(args):
    """Un .jsonl → {(tanda, etapa, tipo): [eqm, pasos, directo_eqm, ts0, ts1]} + sin tanda."""
    p, tipo, validas, tmin = args          # tmin: ISO UTC «AAAA-MM-DDTHH:MM:SS» o None (sólo pasos desde ahí)
    p = Path(p)
    try:
        leido = leer(p)
    except Exception:
        return {}, 0.0, {}
    agg, sin, contrib = {}, 0.0, {}
    for _id, ts, v, ts_, etapa, directo in atribuir(p, tipo, validas, tmin, leido)[1]:
        if not ts_:
            sin += v
            continue
        parte = v / len(ts_)
        for t in ts_:
            ce = contrib.setdefault(t, {})
            ce[etapa] = ce.get(etapa, 0.0) + parte
            k = (t, etapa, "agentes" if tipo != "coordinador" else "coordinador")
            a = agg.setdefault(k, [0.0, 0, 0.0, None, None])
            a[0] += parte
            a[1] += 1
            a[2] += parte if directo else 0.0
            if ts:
                a[3] = ts if a[3] is None or ts < a[3] else a[3]
                a[4] = ts if a[4] is None or ts > a[4] else a[4]
    if contrib:
        if tipo == "coordinador":
            rot = "coordinador " + p.stem[:8]
        else:
            m_ = tc._meta(p)
            rot = f"agente {p.parent.parent.name[:8]} · " + " ".join(str(m_.get("description") or tc.pedido_inicial(p)[:70]).split())
        contrib = {t: (rot, d) for t, d in contrib.items()}
    return agg, sin, contrib


def medir(desde_mtime, workers=3, tmin=None):
    validas = tandas_en_disco()
    trabajos = []
    for d in tc.iter_transcripts():
        p = d["path"]
        try:
            if p.stat().st_mtime < desde_mtime:
                continue
        except OSError:
            continue
        trabajos.append((str(p), d["tipo"], validas, tmin))
    total, sin, aportes = {}, 0.0, {}
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for agg, s, contrib in ex.map(procesar, trabajos, chunksize=4):
            sin += s
            for t, (rot, d) in contrib.items():
                aportes.setdefault(t, []).append((sum(d.values()), rot, d))
            for k, a in agg.items():
                b = total.setdefault(k, [0.0, 0, 0.0, None, None])
                b[0] += a[0]
                b[1] += a[1]
                b[2] += a[2]
                for i, f in ((3, min), (4, max)):
                    if a[i]:
                        b[i] = a[i] if b[i] is None else f(b[i], a[i])
    return total, sin, len(trabajos), aportes


def resumen(total, tandas, pct1):
    out = {}
    for t in tandas:
        filas = {k: v for k, v in total.items() if k[0] == t}
        et = {e: {"eqm": 0.0, "coord": 0.0, "agentes": 0.0, "pasos": 0} for e in ETAPAS}
        tot = dire = 0.0
        t0 = t1 = None
        for (_, e, tipo), a in filas.items():
            et[e]["eqm"] += a[0]
            et[e]["coord" if tipo == "coordinador" else "agentes"] += a[0]
            et[e]["pasos"] += a[1]
            tot += a[0]
            dire += a[2]
            if a[3]:
                t0 = a[3] if t0 is None else min(t0, a[3])
            if a[4]:
                t1 = a[4] if t1 is None else max(t1, a[4])
        out[t] = {"eqm": tot, "pct": tot / pct1, "directo": (dire / tot) if tot else 0.0,
                  "desde": t0, "hasta": t1,
                  "etapas": {e: {**v, "pct": v["eqm"] / pct1} for e, v in et.items()}}
    return out


def _f(ts):
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().strftime("%d-%m %H:%M")
    except Exception:
        return "?"


def tabla(res):
    cab = "| renovada | " + " | ".join(ETAPAS) + " | **TOTAL** | directo | desde → hasta |"
    sep = "|---" * (len(ETAPAS) + 4) + "|"
    filas = [cab, sep]
    for t, r in res.items():
        c = " | ".join(f"{r['etapas'][e]['pct']:.2f} %" if r["etapas"][e]["eqm"] else "—" for e in ETAPAS)
        filas.append(f"| {t} | {c} | **{r['pct']:.1f} %** | {r['directo'] * 100:.0f} % | {_f(r['desde'])} → {_f(r['hasta'])} |")
    return "\n".join(filas)


def detalle(t, r, pct1):
    lin = [f"# {t} — costo total de la renovada (de las REFS a la entrega)", "",
           f"Medido {datetime.now():%Y-%m-%d %H:%M} con `scripts/analisis/costo_total_renovada.py` · 1 % semanal ≈ "
           f"{pct1 / 1e6:.0f} M EQ_MODELO (ESTIMADO) · directo {r['directo'] * 100:.0f} % · {_f(r['desde'])} → {_f(r['hasta'])}", "",
           "| etapa | % semanal | EQ_MODELO | coordinador | agentes | pasos |", "|---|---|---|---|---|---|"]
    for e in ETAPAS:
        v = r["etapas"][e]
        if v["eqm"]:
            lin.append(f"| {e} | {v['pct']:.2f} % | {v['eqm'] / 1e6:.1f} M | {v['coord'] / 1e6:.1f} M | "
                       f"{v['agentes'] / 1e6:.1f} M | {v['pasos']} |")
    lin.append(f"| **TOTAL** | **{r['pct']:.1f} %** | **{r['eqm'] / 1e6:.1f} M** | | | |")
    return "\n".join(lin) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tandas", nargs="+")
    ap.add_argument("--desde", default="2026-10-15", help="ignora transcripciones no tocadas desde esa fecha (velocidad)")
    ap.add_argument("--guardar", action="store_true")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--desde-paso", default=None, help="sólo pasos desde esa hora local (2026-11-10 13:22); la atribución mira toda la historia")
    ap.add_argument("--detalle", type=int, default=0, help="las N transcripciones que más aportan a cada tanda")
    a = ap.parse_args()
    tandas = [_canon(t.split("-")[0]) for t in a.tandas]
    try:
        pct1 = float(json.loads((COSTOS / "vara-procesos.json").read_text(encoding="utf-8"))["plan_1pct_eq"])
    except Exception:
        pct1 = 14e6
    tmin = None
    if a.desde_paso:
        from datetime import timezone
        tmin = datetime.fromisoformat(a.desde_paso).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
        if a.guardar:
            sys.exit("--desde-paso sólo informa (el .md guardado es la renovada entera)")
    total, sin, n, aportes = medir(datetime.fromisoformat(a.desde).timestamp(), a.workers, tmin)
    res = resumen(total, tandas, pct1)
    print(tabla(res))
    for t in tandas:
        top = sorted(aportes.get(t, []), key=lambda x: -x[0])[:a.detalle]
        if top:
            print(f"\n{t} — de dónde sale (top {len(top)}):")
            for v, rot, d in top:
                et = " · ".join(f"{e} {w / pct1:.2f}" for e, w in sorted(d.items(), key=lambda x: -x[1]) if w / pct1 >= 0.01)
                print(f"  {v / pct1:5.2f} %  {rot[:90]}  [{et}]")
    tt = sum(r["eqm"] for r in res.values()) + sin
    print(f"\n({n} transcripciones · sin tanda {sin / pct1:.1f} % · TODO lo medido {tt / pct1:.1f} %"
          f"{' desde ' + a.desde_paso if a.desde_paso else ''} · 1 % ≈ {pct1 / 1e6:.0f} M EQ_MODELO, ESTIMADO)")
    if a.guardar:
        j = COSTOS / "costo-total-renovadas.json"
        try:
            base = json.loads(j.read_text(encoding="utf-8"))
        except Exception:
            base = {}
        secs = {}
        try:      # 11-11 (Leandro): clips por renovada + costo de los tropiezos → proceso óptimo, en el mismo informe
            sys.path.insert(0, str(AQUI))
            import costo_clips_tropiezos as cct
            secs = cct.secciones_md(list(res), workers=a.workers)
        except Exception as e:
            print(f"(sección «Clips y tropiezos» no salió: {e!r})")
        for t, r in res.items():
            base[t] = {**r, "medido": datetime.now().isoformat(timespec="minutes")}
            (COSTOS / f"{t}-costo-total.md").write_text(detalle(t, r, pct1) + secs.get(t, ""), encoding="utf-8")
        j.write_text(json.dumps(base, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"guardado: {j} + <T>-costo-total.md")


if __name__ == "__main__":
    main()
