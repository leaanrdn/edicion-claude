# -*- coding: utf-8 -*-
"""costo_edicion_tanda.py — cuántos tokens de CLAUDE gasta EDITAR una tanda (agentes + coordinador), y en qué.

    python scripts/analisis/costo_edicion_tanda.py R69 --inicio          # REGISTRO: marca que empieza la edición
    python scripts/analisis/costo_edicion_tanda.py R69                   # mide desde el inicio registrado
    python scripts/analisis/costo_edicion_tanda.py R69 --cerrar          # mide, guarda el informe y cierra el registro
    python scripts/analisis/costo_edicion_tanda.py R68 --desde "2026-10-01 22:00" --hasta "2026-10-04 12:00"
    python scripts/analisis/costo_edicion_tanda.py FOUNDER-H61-RENOVADA-5 --desde "2026-10-22 21:00" --hasta "2026-10-23 02:30"
    python scripts/analisis/costo_edicion_tanda.py "H66 R4" --cerrar      # FOUNDER-H66-R4-*: también «H66-R4» o la ruta FOUNDER/…

Leandro 04-10: «cuántos tokens gasta Claude en la edición de una renovada… estimados correctos, no alejados;
agenda un registro para la próxima renovada a editar».

TRES UNIDADES, siempre juntas (auditoría 24-10; antes cada medidor decía una y no se podían comparar):
  CRUDO     = input + cache_write + cache_read + output (lo que muestra el arnés; el «M» de siempre)
  EQ        = input + 1,25·cache_write + 0,1·cache_read + 5·output (la fórmula de costo_agentes.py)
  EQ_MODELO = EQ con el cache de 1 h a ×2 y el precio relativo del modelo (opus ×5/3, haiku ×1/3) — estimado
- AGENTES: los subagentes (también los de workflow: subagents/workflows/wf_*) cuyo `[TAREA: EDICION|CORRECCION · <tanda> adN]`
  nombra la tanda. La tanda se atribuye por NOMBRE EXACTO de carpeta (FOUNDER-H60-RENOVADA-7 ≠ -4) + alias del registro
  (FOUNDER-H59-RENOVADA-3 = H54). Nombre ambiguo («H60») → pide --desde/--hasta, nunca devuelve 0.
- COORDINADOR: cada paso de una sesión principal se atribuye al TEMA del último pedido de Leandro en esa sesión
  (un pedido que nombra la tanda lo fija; uno que nombra otra lo cambia; «sigue» hereda) y se cuenta SÓLO dentro de la
  ventana --desde/--hasta. Cada pedido se clasifica además en EDICION / ESTADO / REGLAS / ENTREGA / COSTO.
  ⭐ 01-11 FOUNDER-H<NN>-R<n>-* (las R de una H se editan EN PARALELO en el mismo chat, «H66-H69»): el tema por pedido daba
  COORDINADOR 0 (ningún pedido nombra la R: «seguí con la cola») → se cuenta POR PASO: el paso cuyo texto (pedido, prompt de
  agente, comando, ruta) nombra la R (`FOUNDER-H66-R4`, «H66 R4», «H66-R4», …/FOUNDER/FOUNDER-H66-R4-…) y los que lo siguen hasta
  que otro paso nombre OTRA R. Los agentes de TODAS las sesiones se toman por rótulo (también los de otro chat).
  Nombre: «H66 R4» / «H66-R4» / la ruta con FOUNDER/ → FOUNDER-H66-R4-<NOMBRE> (`costo_edicion.info_tanda`).
  Un RESUMEN DE COMPACTACIÓN y las líneas del arnés (isMeta, task-notification, peer, «[Request interrupted») NO son
  pedidos: heredan tema y clase (28-10: los resúmenes se llevaban la clase COSTO); sólo una sesión que ARRANCA con el
  resumen toma el tema de su «Current Work». «al finalizar…, h68» no cambia el tema; «H66-H69» (rango) no nombra tanda.
- VERIFICACIÓN (28-10): agentes [TAREA: ANALISIS · <tanda> …] → línea propia, SUMA al TOTAL (no a «por pieza»).
  FUERA: otros tipos que nombran la tanda (HERRAMIENTA, OTRA…) → se informan con sus tokens y rótulos, NO suman.
- CUERPO (28-10): FOUNDER-H<NN>-R<n>-* suma solo su FOUNDER-CUERPO-H<NN>-* (agentes por rótulo; el coordinador UNA vez,
  en la misma pasada). El registro guarda `cuerpo.hasta`: otra R de la misma H lo cuenta sólo desde ahí. `--sin-cuerpo` lo saca.
- piezas = adN/cN DISTINTOS (las correcciones de una pieza no suman pieza).
- ⭐ 18-11 AGENTES POR PIEZA (H77: 16 agentes / 6 piezas = 2,7; tanda barata ≤ 1,5): línea propia con las PASADAS separadas —
  «V<n>» de la descripción del Agent (`agent-<id>.meta.json`) o del rótulo; sin «V», un hueco > 6 h abre pasada nueva — con
  fecha y piezas repetidas («V1 15-11: 7 agentes (ad6 ×2)»). Un agente reanudado (mismo agent_id en 2 archivos) cuenta UNA vez.
  La vara es la del medidor en vivo (`medidor_uso.cargar_vara()["agentes_por_pieza_max"]`). Test: test_coordinador_sin_manos.py.
- ⚠ CERO SOSPECHOSO: si la tanda tiene entregables (FINAL CLAUDE con mp4, ENTREGA/, alias) y el total da 0 → rc 2 y NO se guarda.
Ventana: el registro (`analisis/_costos/registro-edicion.json`) separa la edición de la etapa de docs, que ocurre antes.
"""
import argparse, datetime as dt, json, os, re, subprocess, sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from costo_agentes import analizar, categoria  # noqa: E402
from costo_edicion import (BASE, ts, prompt_de, tarea_de, pieza_de, TC, TN, info_tanda, entregables,  # noqa: E402,F401
                           tarea_pieza, piezas_de, agente_es_de, fmt_u, fmt_modelos, u_json, parse_dt, CORTE_RENOMBRE,
                           _candidatas)

RAIZ = Path(__file__).resolve().parents[2]
COSTOS = Path(os.environ.get("EDICION_COSTOS_DIR") or RAIZ / "analisis/_costos")   # el env es para probar sin tocar el árbol
REG = COSTOS / "registro-edicion.json"
TANDA = re.compile(r"\b([RH]\d{2})\b", re.I)    # (16-10) R<NN> viejo y H<NN> nuevo: «hay otra tanda nombrada»
AVISO = re.compile(r"task-notification|SYSTEM NOTIFICATION|Subagent hand-back|agent-message|^\s*<", re.I)
# 28-10: bloques que el arnés/extensión pega DELANTE del texto de Leandro (se sacan; lo que queda es el pedido)
ETIQUETA_PEGADA = re.compile(r"^(?:\s*<(browser_instruction|ide_opened_file|ide_selection|ide_diagnostics|system-reminder)\b[^>]*>"
                             r".*?</\1>)+", re.S | re.I)
INTERRUMPIDO = re.compile(r"^\[Request interrupted", re.I)
RESUMEN = re.compile(r"^\s*(?:<[\w\-]+\s*/>.*?)?This session is being continued from a previous conversation", re.S | re.I)
COLA_RESUMEN = re.compile(r"^[ \t]*(?:#+[ \t]*)?(?:\d+\.[ \t]*)?\**Current Work\b", re.I | re.M)
# 28-10: «al finalizar todo, haz lo mismo con h68» NO cambia el tema: la otra tanda va DESPUÉS (H67 perdía 43 M así)
LUEGO = re.compile(r"al (finalizar|terminar|acabar)|cuando (termin|acab|finalic)|despu[eé]s de (eso|esto|todo|terminar|finalizar)"
                   r"|una vez (que )?(termin|finalic)", re.I)
PARAGUAS_TXT = re.compile(r"(?:FOUNDER-)?H\d+-H\d+", re.I)    # «H66-H69 · chat 3», FOUNDER-H66-H69/: un RANGO, no una tanda
CLASE = [  # primera que matchea
    ("COSTO",   r"token|cu[aá]nto (cuesta|gast)|costo|ahorro"),
    # 28-10: \bregla — «lo ARREGLAS tú, sin preguntar» se clasificaba REGLAS (40 M de edición de H67 como «reglas»)
    ("REGLAS",  r"a[ñn]ad|al sistema|\breglas?\b|asent|protocolo|imprevist"),
    ("ESTADO",  r"estado|qu[eé] falta|\bahora\?|est[aá]n? bien|ya est[aá]n|c[oó]mo va"),
    ("ENTREGA", r"descargas|p[aá]same|dame (el|la)|archivo"),
]
SIN_VENTANA = 0x08000000 if os.name == "nt" else 0     # CREATE_NO_WINDOW: ninguna consola a la vista


def leer_reg():
    try:
        return json.loads(REG.read_text(encoding="utf-8"))
    except Exception:
        return {}


def clase_de(txt):
    for n, rx in CLASE:
        if re.search(rx, txt, re.I):
            return n
    return "EDICION"


def _texto_user(d):
    """Texto de una línea user sin tool_result (None si no es eso)."""
    if d.get("type") != "user":
        return None
    c = (d.get("message") or {}).get("content")
    if isinstance(c, str):
        return c.strip()
    if isinstance(c, list):
        if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
            return None
        return " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text").strip()
    return None


def es_resumen(d, t=None):
    """¿Es un RESUMEN DE COMPACTACIÓN? (bandera del arnés, o el texto de siempre en transcripciones viejas)."""
    t = _texto_user(d) if t is None else t
    return bool(t) and (bool(d.get("isCompactSummary")) or bool(RESUMEN.match(t[:3000])))


def texto_pedido(d):
    """Texto de un pedido REAL de Leandro (línea user con bloques de texto, sin tool_result); None si no lo es.
    28-10: NO son pedidos (heredan el tema y la clase del anterior): el resumen de compactación, las líneas del arnés
    (`isMeta`: «Stop hook feedback», skills, imágenes, mensajes de otra sesión), las de `origin.kind` ≠ human
    (task-notification, peer) y «[Request interrupted…]». El bloque <browser_instruction>/<ide_…> que la extensión
    PEGA delante del pedido se saca (antes tiraba el pedido entero: «editar h67…» no existía para el medidor)."""
    t = _texto_user(d)
    if not t or d.get("isMeta") or es_resumen(d, t):
        return None
    kind = (d.get("origin") or {}).get("kind")
    if kind and kind != "human":
        return None
    t = ETIQUETA_PEGADA.sub("", t).strip()
    return None if not t or AVISO.search(t[:200]) or INTERRUMPIDO.match(t) else t


def cola_resumen(t):
    """Del resumen de compactación, lo que se ESTABA HACIENDO y lo que SIGUE («Current Work» + «Optional Next Step»).
    El resto (pedido original, todos los mensajes, pendientes) repite la historia y nombra todas las tandas.
    None si el resumen no trae esa sección (formato distinto) → hereda el tema."""
    m = COLA_RESUMEN.search(t)
    if not m:
        return None
    return t[m.start():].split("\nIf you need specific details from before compaction", 1)[0]


def _tema(t, t_ped, infos, on):
    """Nuevo valor del tema tras un texto: nombra la tanda (o una de `infos` desde su propio inicio) → True; nombra OTRA → False
    (salvo «al finalizar…, h68»: la otra va DESPUÉS → hereda); no nombra ninguna → hereda. `infos` = [(info, desde_propio | None)].
    Un rango («H66-H69», la carpeta paraguas) no nombra ninguna tanda."""
    t = PARAGUAS_TXT.sub(" ", t)
    for i, d0 in infos:
        rx = i["rx_mencion_viejo"] if (t_ped and t_ped < CORTE_RENOMBRE) else i["rx_mencion"]
        if rx.search(t) and (d0 is None or not t_ped or t_ped >= d0):
            return True
    otras = [m for m in (TANDA.search(t), re.search(r"FOUNDER-H\d+", t, re.I)) if m]
    if otras:
        if on and LUEGO.search(t[:min(m.start() for m in otras)]):
            return on                                       # «al finalizar todo, haz lo mismo con h68»
        return False                                        # habla de OTRA tanda: cambia el tema
    return on


# 01-11: FOUNDER-H<NN>-R<n>-*: dos renovadas se coordinan en la MISMA sesión, a la par (H66 R4 + H68 R3 el 31-10) y Leandro
# casi nunca nombra la tanda en sus pedidos («ad3 está hace un rato igual»). El tema se fija además PASO A PASO: un paso del
# coordinador (texto + inputs de sus herramientas) que nombra ESTA tanda la prende; uno que nombra OTRA renovada la apaga;
# los que no nombran ninguna heredan. Sólo para FOUNDER-H<NN>-R<n> (las R<NN>/H viejas no cambian de número).
OTRA_R = re.compile(r"FOUNDER-CUERPO-H\d+|(?<![A-Z0-9])(?:FOUNDER-)?H\d{2,3}[\s\-_/·]*R(?:ENOVADA)?[\s\-_]*\d+(?!\d)", re.I)


def _texto_paso(m):
    """Texto de una línea assistant: bloques de texto + inputs de tool_use (lo que el coordinador ESCRIBE/LANZA)."""
    out = []
    for c in m.get("content") or []:
        if isinstance(c, dict):
            if c.get("type") == "text":
                out.append(c.get("text") or "")
            elif c.get("type") == "tool_use":
                out.append(json.dumps(c.get("input") or {}, ensure_ascii=False))
    return "\n".join(out)


def _nombra_paso(t, t0, infos):
    """(nombra ESTA tanda —o su cuerpo, desde su propio inicio—, nombra OTRA renovada) en el texto de un paso."""
    t = PARAGUAS_TXT.sub(" ", t)
    esta = False
    for i, d0 in infos:
        if i["rx_mencion"].search(t) and (d0 is None or not t0 or t0 >= d0):
            esta = True
        t = i["rx_mencion"].sub(" ", t)
    return esta, bool(OTRA_R.search(t))


def coordinador(p, info, desde, hasta, extra=()):
    """Pasos de una sesión principal atribuidos a la tanda (por tema del último pedido), DENTRO de la ventana.
    `extra` = [(info, desde_propio)]: otras tandas que entran en la cuenta (el CUERPO de un FOUNDER) — una sola pasada,
    el coordinador se cuenta UNA vez. Un RESUMEN DE COMPACTACIÓN no es un pedido: HEREDA tema y clase del último pedido.
    Sólo si la sesión ARRANCA con el resumen (continuación en otro archivo: no hay pedido previo) el tema sale de su
    «Current Work / Optional Next Step». (Medido 28-10: tomar el tema de ESA cola en mitad de sesión se equivocaba — nombra
    los agentes de fondo: 17 M de H66 iban a H67.)
    01-11: FOUNDER-H<NN>-R<n>-* además PASO A PASO (OTRA_R, arriba): el paso que nombra esta tanda cuenta y la prende; el
    que nombra otra renovada no cuenta y la apaga; el resto hereda.
    → (por_clase, por_cat, msgs) con msgs en el formato de transcripts_claude.unidades()."""
    infos = [(info, None)] + list(extra)
    on, clase, hubo_pedido = False, "EDICION", False
    grupos, orden = {}, []
    por_paso = bool(_R_FOUNDER.match(info.get("clave") or ""))
    pend = []                                      # por_paso: líneas assistant del paso en curso (mismo message.id)

    def cerrar_paso():
        nonlocal on
        if not pend:
            return
        d0_, m0_ = pend[0]
        mid_ = m0_.get("id") or d0_.get("uuid")
        txt = "\n".join(_texto_paso(m_) for _, m_ in pend)
        esta, otra = _nombra_paso(txt, ts(d0_.get("timestamp")), infos)
        cuenta = True if esta else (False if otra else on)
        if esta and not otra:
            on = True
        elif otra and not esta:
            on = False
        if cuenta:
            if mid_ not in grupos:
                grupos[mid_] = dict(u=m0_["usage"], tools=[], ts=d0_.get("timestamp"), clase=clase, modelo=m0_.get("model") or "")
                orden.append(mid_)
            for _, m_ in pend:
                grupos[mid_]["tools"] += [c for c in (m_.get("content") or []) if isinstance(c, dict) and c.get("type") == "tool_use"]
        pend.clear()

    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            d = json.loads(l)
        except Exception:
            continue
        if por_paso:
            m = d.get("message") or {}
            if d.get("type") == "assistant" and m.get("usage"):
                if pend and (m.get("id") or d.get("uuid")) != (pend[0][1].get("id") or pend[0][0].get("uuid")):
                    cerrar_paso()
                pend.append((d, m))
                continue
            cerrar_paso()
        if d.get("type") == "user" and es_resumen(d):
            cola = None if hubo_pedido else cola_resumen(_texto_user(d) or "")
            if cola is not None:
                on = _tema(cola, ts(d.get("timestamp")), infos, on)
            continue
        t = texto_pedido(d)
        if t is not None:
            hubo_pedido = True
            on = _tema(t, ts(d.get("timestamp")), infos, on)
            clase = clase_de(t)
            continue
        m = d.get("message") or {}
        if d.get("type") != "assistant" or not m.get("usage") or not on:
            continue
        mid = m.get("id") or d.get("uuid")
        if mid not in grupos:
            grupos[mid] = dict(u=m["usage"], tools=[], ts=d.get("timestamp"), clase=clase, modelo=m.get("model") or "")
            orden.append(mid)
        grupos[mid]["tools"] += [c for c in (m.get("content") or []) if isinstance(c, dict) and c.get("type") == "tool_use"]
    cerrar_paso()
    por_clase, por_cat, msgs = defaultdict(float), defaultdict(float), []
    for mid in orden:
        g = grupos[mid]
        t0 = ts(g["ts"])
        if not t0 or t0 < desde or t0 >= hasta:
            continue
        u = g["u"]
        raw = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("output_tokens", 0)
        msgs.append({"id": mid, "ts": t0, "modelo": g["modelo"], "usage": u})
        por_clase[g["clase"]] += raw
        cats = [categoria(x["name"], x.get("input") or {}) for x in g["tools"]] or ["TEXTO"]
        for c in cats:
            por_cat[c] += raw / len(cats)
    return por_clase, por_cat, msgs


def info_junta(infos):
    """Varias tandas editadas en la MISMA sesión (H54 + H59 el 20-10): el coordinador no se puede partir por tanda,
    se mide UNA vez con las menciones de todas (si no, cada una se cargaba la sesión entera)."""
    return dict(infos[0], rx_mencion=re.compile("|".join(i["rx_mencion"].pattern for i in infos), re.I),
                rx_mencion_viejo=re.compile("|".join(i["rx_mencion_viejo"].pattern for i in infos), re.I))


_R_FOUNDER = re.compile(r"^FOUNDER-(H\d+)-R\d+-", re.I)


def cuerpos_de(info):
    """FOUNDER (27-10): una renovada = tanda de HOOKS (FOUNDER-H67-R1-SILENCIO) + su CUERPO (FOUNDER-CUERPO-H67-SI).
    → carpetas FOUNDER-CUERPO-<H>-* de una tanda FOUNDER-<H>-R<n>-*; [] para cualquier otra."""
    m = _R_FOUNDER.match(info.get("clave") or "")
    return _candidatas(f"FOUNDER-CUERPO-{m.group(1).upper()}") if m else []


def ya_contado(reg, nombre, salvo=None):
    """Hasta cuándo `nombre` ya está contado en OTRA fila cerrada del registro (como tanda propia o como su `cuerpo`).
    Varias R de una misma H comparten el cuerpo: el 2.º cierre lo cuenta sólo DESPUÉS de lo que ya contó el 1.º."""
    out = []
    for k, r in reg.items():
        if k == salvo or not isinstance(r, dict):
            continue
        if k == nombre and r.get("cierre") and len(r.get("ventana") or []) == 2:
            out.append(r["ventana"][1])
        c = r.get("cuerpo") or {}
        if c.get("tanda") == nombre and c.get("hasta"):
            out.append(c["hasta"])
    return max(parse_dt(x) for x in out) if out else None


def rotulo_agente(p, hermanos):
    """(TIPO, rótulo, pedido) del agente. 28-10: un agente de workflow REANUDADO (SendMessage) sigue en OTRO archivo con el
    mismo agent_id (`<sesion>/subagents/agent-<id>.jsonl`), sin [TAREA] (su 1.er user es la notificación o el mensaje):
    hereda el rótulo del archivo que lo tiene. Los pasos no se repiten entre archivos (medido: 0-1 message.id en común)."""
    t, pz = TC.tarea(p)
    if t is None:
        for q in hermanos:
            if q != p:
                tq, pzq = TC.tarea(q)
                if tq:
                    return tq, (pzq or "").strip(), TC.pedido_inicial(q)
    return tarea_pieza(p)


def medir(info, desde, hasta, con=()):
    """→ (ag, co). ag = agentes de EDICION/CORRECCION; además trae ag["verif"] (ANALISIS que nombran la tanda: suman al
    TOTAL en su propia línea) y ag["fuera"] (otros tipos que nombran la tanda —HERRAMIENTA…—: NO suman, se informan).
    Un `con` puede traer "desde" propio (el CUERPO de un FOUNDER: desde donde no está contado ya en otro cierre)."""
    infos = [info] + list(con)
    junto = info_junta(infos) if con else info
    extra = [(i, i.get("desde")) for i in con]
    ag = dict(n=0, piezas=defaultdict(float), piezas_set=set(), cat=defaultdict(float), msgs=[])
    por_aid = {}                                   # 18-11: agentes por pieza (uno por agent_id) → ag["lista"]
    co = dict(sesiones=0, clase=defaultdict(float), cat=defaultdict(float), msgs=[], ids=[])
    verif = dict(n=0, msgs=[], rotulos=[])
    fuera = defaultdict(lambda: dict(n=0, tok=0, rotulos=[]))
    vistos = set()                                 # message.id ya contados (un agente reanudado vive en 2 archivos)
    trs = list(TC.iter_transcripts())              # coordinador + agentes + agentes de workflow (subagents/workflows/wf_*)
    por_id = defaultdict(list)
    for tr in trs:
        if tr["agent_id"]:
            por_id[tr["agent_id"]].append(tr["path"])
    for tr in trs:
        p = tr["path"]
        if dt.datetime.fromtimestamp(p.stat().st_mtime) < desde:
            continue
        if tr["tipo"] != "coordinador":
            tipo, rotulo, pr = rotulo_agente(p, por_id.get(tr["agent_id"], ()))
            dueno = next((i for i in infos if agente_es_de(i, rotulo, pr)), None)
            if not dueno:
                continue
            ms = [m for m in TC.mensajes(p, max(desde, dueno.get("desde") or desde), hasta) if m["id"] not in vistos]
            if not ms:
                continue
            vistos |= {m["id"] for m in ms}
            tok = TC.unidades(ms)["crudo"]
            etq = f"{rotulo or '?'} ({tr['wf_id'] or tr['sesion'][:8]})"
            if tipo == "ANALISIS":                 # verificación de la tanda: suma al TOTAL, en su línea (no «por pieza»)
                verif["n"] += 1
                verif["msgs"] += ms
                verif["rotulos"].append(etq)
                continue
            if tipo not in ("EDICION", "CORRECCION"):
                f = fuera[tipo or "OTRA"]
                f["n"] += 1
                f["tok"] += tok
                f["rotulos"].append(etq)
                continue
            ag["n"] += 1
            ag["msgs"] += ms
            pref = dueno.get("etq", f"{dueno['h']}:" if con else "")
            pz = {pref + x for x in piezas_de(rotulo, pr)}
            ag["piezas_set"] |= pz
            x = por_aid.setdefault(tr["agent_id"] or str(p), dict(t0=ms[0]["ts"], piezas=[], desc=""))
            x["t0"] = min(x["t0"], min(m["ts"] for m in ms))
            x["piezas"] = sorted(set(x["piezas"]) | pz)
            x["desc"] = " · ".join([x["desc"]] * bool(x["desc"]) + [s for s in (_desc_agente(p), rotulo) if s and s not in x["desc"]])
            resto = dueno["rx_agente"].sub("", rotulo or "").strip(" ·-:") or "sin rótulo"   # «completos», «c2»…
            ag["piezas"]["/".join(sorted(x.upper() for x in pz)) or f"?({resto[:24]})"] += tok
            pasos, _ = analizar(p)
            d0 = max(desde, dueno.get("desde") or desde)
            for x in pasos:
                if ts(x[3]) and d0 <= ts(x[3]) < hasta:
                    for c in x[2]:
                        ag["cat"][c] += x[0] / len(x[2])
        else:
            raw = p.read_text(encoding="utf-8", errors="replace")
            if not (junto["rx_mencion"].search(raw) or junto["rx_mencion_viejo"].search(raw)):
                continue                            # la sesión nunca nombra la tanda
            pc, pcat, msgs = coordinador(p, info, desde, hasta, extra)
            if not msgs:
                continue
            co["sesiones"] += 1
            co["ids"].append(tr["sesion"][:8])
            co["msgs"] += msgs
            for k, v in pc.items():
                co["clase"][k] += v
            for k, v in pcat.items():
                co["cat"][k] += v
    ag["u"], co["u"], verif["u"] = TC.unidades(ag["msgs"]), TC.unidades(co["msgs"]), TC.unidades(verif["msgs"])
    # campos de siempre (los lee piloto_tokens y el registro): tok = CRUDO, eq, pasos
    ag.update(tok=ag["u"]["crudo"], eq=ag["u"]["eq"], pasos=ag["u"]["pasos"])
    co.update(tok=co["u"]["crudo"], eq=co["u"]["eq"], n=co["u"]["pasos"])
    verif.update(tok=verif["u"]["crudo"], pasos=verif["u"]["pasos"])
    ag["verif"], ag["fuera"] = verif, dict(fuera)
    ag["lista"] = list(por_aid.values())
    return ag, co


POR_QUE_FUERA = {"HERRAMIENTA": "scripts, extensiones y visuales con código (Opus): se cuentan como SISTEMA aunque nombren una pieza",
                 "OTRA": "plan de b-roll, Drive, entregas: producción fuera de editar",
                 "PDF": "documento", "TRANSCRIBIR": "transcripción previa"}


def _v(ag):
    """La verificación de `ag` (vacía si `ag` viene de un medir viejo/falso)."""
    return ag.get("verif") or dict(n=0, tok=0, pasos=0, rotulos=[], u=dict(crudo=0, eq=0, eq_modelo=0))


def pct(d, tot):
    return " · ".join(f"{k} {v / 1e6:.1f} M ({100 * v / tot:.0f} %)" for k, v in sorted(d.items(), key=lambda kv: -kv[1])) if tot else "—"


RE_PASADA = re.compile(r"(?<![A-Za-z0-9])V(\d{1,2})(?![0-9])", re.I)   # «Editor V2 H77 ad6», «H77 ad3 V3»
HUECO_PASADA_H = 6                                                       # sin «V<n>»: > 6 h sin agentes = pasada nueva


def _desc_agente(p):
    """La «description» del Agent (`agent-<id>.meta.json`): ahí el coordinador escribe «V2», «Terminar…». '' si no hay."""
    try:
        return json.loads(p.with_suffix(".meta.json").read_text(encoding="utf-8")).get("description") or ""
    except (OSError, ValueError, AttributeError):
        return ""


def _tope_agxp():
    """La vara de agentes por pieza es la del medidor en vivo (una sola fuente: vara-procesos.json o 1,5)."""
    try:
        if str(RAIZ / "scripts") not in sys.path:
            sys.path.append(str(RAIZ / "scripts"))
        from comun import medidor_uso as MU
        return float(MU.cargar_vara().get("agentes_por_pieza_max") or 1.5)
    except Exception:  # noqa: BLE001 — el informe nunca se rompe por la vara
        return 1.5


def _coma(x):
    return f"{x:.1f}".replace(".", ",")


def pasadas(lista):
    """[{v, n, fechas, rep}] de una lista de agentes {t0, piezas, desc}. La pasada sale de «V<n>» en la descripción; sin
    «V», el agente sigue la pasada del anterior salvo un hueco > HUECO_PASADA_H (entonces abre la siguiente)."""
    grupos, ult, actual, prev = defaultdict(list), 0, None, None
    for x in sorted(lista, key=lambda x: x["t0"]):
        if prev is None or x["t0"] - prev > dt.timedelta(hours=HUECO_PASADA_H):
            actual = None
        prev = x["t0"]
        m = RE_PASADA.search(x.get("desc") or "")
        actual = int(m.group(1)) if m else (actual if actual is not None else ult + 1)
        ult = max(ult, actual)
        grupos[actual].append(x)
    out = []
    for v in sorted(grupos):
        xs = grupos[v]
        cnt = defaultdict(int)
        for x in xs:
            for pz in x.get("piezas") or ():
                cnt[pz] += 1
        nat = lambda s: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", s)]  # noqa: E731
        out.append(dict(v=v, n=len(xs), fechas=list(dict.fromkeys(x["t0"].astimezone().strftime("%d-%m") for x in xs)),
                        rep={k: cnt[k] for k in sorted(cnt, key=nat) if cnt[k] > 1}))
    return out


def linea_agentes_por_pieza(lista, piezas_n, tope=None):
    """«agentes por pieza: 16 agentes / 6 piezas = 2,7 (alarma > 1,5) ⚠ · pasadas: V1 15-11: 7 agentes (ad6 ×2) · …»."""
    tope = _tope_agxp() if tope is None else tope
    n, pn = len(lista), max(1, int(piezas_n or 0))
    r = n / pn
    pas = []
    for p in pasadas(lista):
        s = f"V{p['v']} {'/'.join(p['fechas'])}: {p['n']} agente" + ("s" if p["n"] != 1 else "")
        if p["rep"]:
            s += " (" + ", ".join(f"{k} ×{c}" for k, c in p["rep"].items()) + ")"
        pas.append(s)
    return (f"agentes por pieza: {n} agente{'s' if n != 1 else ''} / {pn} pieza{'s' if pn != 1 else ''} = {_coma(r)} "
            f"(alarma > {_coma(tope)}){' ⚠ ALARMA' if r > tope else ''}" + (" · pasadas: " + " · ".join(pas) if pas else ""))


def informe(nombre, desde, hasta, ag, co, piezas_n=None, cuerpo=None):
    v = _v(ag)
    tot = ag["tok"] + co["tok"] + v["tok"]
    eq = ag["u"]["eq"] + co["u"]["eq"] + v["u"]["eq"]
    eqm = ag["u"]["eq_modelo"] + co["u"]["eq_modelo"] + v["u"]["eq_modelo"]
    n = piezas_n or len(ag["piezas_set"]) or len([k for k in ag["piezas"] if k != "?"]) or 1
    L = [f"# {nombre} — costo de EDICIÓN en tokens de Claude ({desde:%d-%m %H:%M} → {hasta:%d-%m %H:%M})", "",
         f"**TOTAL {tot / 1e6:.1f} M tokens** (eq {eq / 1e6:.1f} M · eq_modelo {eqm / 1e6:.1f} M) · {n} piezas → **{tot / n / 1e6:.1f} M por pieza**"
         + (f" · TOTAL = agentes + coordinador + verificación {v['tok'] / 1e6:.1f} M" if v["tok"] else ""), ""]
    if cuerpo:
        L += [f"- CUERPO incluido: {cuerpo['tanda']} desde {cuerpo['desde']} (sus agentes suman en AGENTES/VERIFICACIÓN con «cuerpo:»; "
              "el coordinador se cuenta UNA vez)"]
    L += [f"- AGENTES: {ag['tok'] / 1e6:.1f} M (eq {ag['eq'] / 1e6:.1f} M · eq_modelo {ag['u']['eq_modelo'] / 1e6:.1f} M) · {ag['n']} agentes · {ag['pasos']} pasos",
         f"  - unidades: {fmt_u(ag['u'])}",
         f"  - por modelo: {fmt_modelos(ag['u'])}",
         f"  - piezas ({len(ag['piezas_set'])} distintas: {', '.join(sorted(ag['piezas_set'])) or '—'}) · tokens por pieza: "
         + " · ".join(f"{k} {v_ / 1e6:.1f}" for k, v_ in sorted(ag["piezas"].items()))]
    if ag.get("lista"):
        L += [f"  - {linea_agentes_por_pieza(ag['lista'], n)}"]
    L += [f"  - en qué: {pct(ag['cat'], ag['tok'])}"]
    if v["n"]:
        L += [f"- VERIFICACIÓN (agentes ANALISIS que nombran la tanda; suma al TOTAL, no a «por pieza»): {v['tok'] / 1e6:.1f} M "
              f"(eq {v['u']['eq'] / 1e6:.1f} M · eq_modelo {v['u']['eq_modelo'] / 1e6:.1f} M) · {v['n']} agentes · {v['pasos']} pasos"]
    fuera = ag.get("fuera") or {}
    if fuera:
        L += [f"- FUERA del total: {sum(f['tok'] for f in fuera.values()) / 1e6:.1f} M que nombran la tanda pero NO son "
              "editar/corregir/verificar (se informan, no suman)"]
        for k, f in sorted(fuera.items(), key=lambda kv: -kv[1]["tok"]):
            rot = "; ".join(f["rotulos"][:4]) + (f" (+{len(f['rotulos']) - 4})" if len(f["rotulos"]) > 4 else "")
            L += [f"  - {k} {f['tok'] / 1e6:.1f} M · {f['n']} agentes ({POR_QUE_FUERA.get(k, 'tipo no es de edición')}): {rot}"]
    L += [f"- COORDINADOR: {co['tok'] / 1e6:.1f} M (eq {co['eq'] / 1e6:.1f} M · eq_modelo {co['u']['eq_modelo'] / 1e6:.1f} M) · {co['sesiones']} sesiones · {co['n']} pasos",
         f"  - unidades: {fmt_u(co['u'])}",
         f"  - por modelo: {fmt_modelos(co['u'])}",
         f"  - sesiones: {', '.join(co['ids']) or '—'} · ventana {desde:%Y-%m-%d %H:%M} → {hasta:%Y-%m-%d %H:%M}",
         f"  - por pedido: {pct(co['clase'], co['tok'])}",
         f"  - en qué: {pct(co['cat'], co['tok'])}", "",
         "Unidades: CRUDO = input+cache_write+cache_read+output · EQ = in+1,25·cw+0,1·cr+5·out · EQ_MODELO = EQ con el caché de 1 h a ×2 "
         "y el precio del modelo (opus ×5/3, haiku ×1/3; estimado).",
         "Categorías: OTRO = comandos sueltos (ffmpeg/ffprobe/python -c, medir y diagnosticar a mano) · PIPELINE = editar.py y "
         "render · CONTROL = gates · LEER_DOC = reglas/cola/ficha · CONFIG = editar json/py · TEXTO = respuestas sin herramientas."]
    return "\n".join(L)


def cierre_extras(info, tanda, seco):
    """Al cerrar: tiempos por paso de la tanda + piloto del plan de tokens. NUNCA rompen el cierre (si fallan, avisan)."""
    nombre_t = info["clave"] or tanda
    cmds = [("tiempos por paso", [sys.executable, str(RAIZ / "scripts/estado/tiempos_procesos.py"), nombre_t, "--md"]),
            ("piloto plan de tokens", [sys.executable, str(Path(__file__).with_name("piloto_tokens.py")), tanda]),
            # 24-10 (§28): AVISO de autoría — quién tocó gates/cierre/motor + git diff --stat de esas rutas (nunca rojo)
            ("autoría del sistema", [sys.executable, str(RAIZ / "scripts/sistema/autoria_sistema.py")])]
    # 11-11 (Leandro: «reportes de costo de absolutamente todo… desde el primer instante del análisis de REFS hasta la
    # entrega»): el costo TOTAL de la renovada, por etapa y en % semanal → analisis/_costos/<T>-costo-total.md
    if re.match(r"^[RH]\d{2}$", str(tanda), re.I):
        cmds.insert(0, ("costo TOTAL de la renovada (REFS → entrega, % semanal)",
                        [sys.executable, "-P", str(Path(__file__).with_name("costo_total_renovada.py")), tanda, "--guardar"]))
    for rotulo, cmd in cmds:
        print(f"\n--- {rotulo} ---")
        if seco:
            print("(--seco-cierre) ejecutaría: " + " ".join(cmd[1:]))
            continue
        try:
            pr = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                                timeout=300 if "TOTAL" in rotulo else 120, cwd=str(RAIZ), creationflags=SIN_VENTANA)
            out = (pr.stdout or pr.stderr or "sin salida").strip().split("\n")
            if "TOTAL" in rotulo:
                out = out[:3] + out[-1:]
            print("\n".join(out[:5] if "piloto" in rotulo else (out[:30] if "autoría" in rotulo else (out if "TOTAL" in rotulo else out[-3:]))) + (f"\n(rc {pr.returncode})" if pr.returncode else ""))
        except Exception as e:  # noqa: BLE001
            print(f"(aviso: {rotulo} no corrió: {e}; el cierre quedó bien)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda", help="H61 · FOUNDER-H61-RENOVADA-5 (nombre EXACTO de la carpeta; «FOUNDER-H60» es ambiguo)")
    ap.add_argument("--inicio", action="store_true", help="registra el comienzo de la edición de la tanda (ahora)")
    ap.add_argument("--cerrar", action="store_true", help="mide, guarda el informe y registra el cierre")
    ap.add_argument("--desde", help="«AAAA-MM-DD HH:MM» hora local")
    ap.add_argument("--hasta", help="«AAAA-MM-DD HH:MM» hora local (default: ahora)")
    ap.add_argument("--piezas", type=int, help="cantidad de piezas (si no, los adN/cN distintos que nombran los agentes)")
    ap.add_argument("--con", action="append", default=[], metavar="TANDA",
                    help="medir JUNTAS tandas editadas en la misma sesión (el coordinador se cuenta una vez); sólo informa, no con --cerrar")
    ap.add_argument("--seco-cierre", action="store_true", help="con --cerrar: muestra qué correría (tiempos, piloto) sin ejecutarlo")
    ap.add_argument("--sin-cuerpo", action="store_true",
                    help="FOUNDER-H<NN>-R<n>-*: NO sumar su FOUNDER-CUERPO-H<NN>-* (por defecto entra, una sola vez en el registro)")
    a = ap.parse_args()
    info = info_tanda(a.tanda)
    con = [info_tanda(x) for x in a.con]
    if con and a.cerrar:
        sys.exit("--con sólo informa (el registro es de UNA tanda): corré cada una con su ventana para --cerrar")
    tanda = info["arch"] + "".join("+" + c["arch"] for c in con)
    if con:
        info["ambiguo"] = info["ambiguo"] or any(c["ambiguo"] for c in con)
    if info["ambiguo"] and not a.desde:
        sys.exit(f"{a.tanda}: nombre AMBIGUO (matchea varias carpetas {info['prefijo']}-*). Pedí el nombre exacto de la carpeta "
                 f"(p. ej. FOUNDER-H60-RENOVADA-7) o una ventana: --desde \"AAAA-MM-DD HH:MM\" --hasta \"AAAA-MM-DD HH:MM\"")
    reg = leer_reg()
    for k in list(reg):                          # la fila escrita como R76 vive como H29
        if re.fullmatch(r"[RH]\d{1,3}", k) and TN.canon(k) != k and TN.canon(k) not in reg:
            reg[TN.canon(k)] = reg.pop(k)
    ahora = dt.datetime.now().replace(microsecond=0)
    if a.inicio:
        reg.setdefault(tanda, {})["inicio"] = ahora.isoformat(sep=" ")
        REG.parent.mkdir(parents=True, exist_ok=True)
        REG.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"registro: {tanda} edición desde {ahora:%Y-%m-%d %H:%M} → al cerrar: costo_edicion_tanda.py {tanda} --cerrar")
        return
    r = reg.get(tanda, {})
    # el inicio lo anota la 1.ª corrida de editar.py; la ficha y las decisiones del coordinador van ANTES → 3 h de margen
    # (la etapa de docs de la tanda es días antes, no entra; los pasos igual tienen que nombrar la tanda para contar)
    desde = (parse_dt(a.desde) if a.desde else
             dt.datetime.fromisoformat(r["inicio"]) - dt.timedelta(hours=3) if r.get("inicio") else None)
    if not desde:   # 19-10: FOUNDER/H<NN> nunca pasan por `--inicio` → inicio inferido = la _FICHA.md más vieja de la tanda (-3 h)
        try:
            if info["clave"]:
                dirs = [TN.dl_dir(info["clave"])]
            else:
                dirs = [TN.dl_dir(tanda)] + sorted((TN.DL / "FOUNDER").glob(f"FOUNDER-{tanda}*")) + sorted(TN.DL.glob(f"{tanda}-*"))
            fi = [(f.stat().st_mtime, d.name) for d in dirs if d.is_dir() and not d.name.endswith("-CRUDOS")
                  for f in d.glob("ad*/_FICHA.md")]
            if fi:
                desde = dt.datetime.fromtimestamp(min(fi)[0]) - dt.timedelta(hours=3)
                print(f"(sin inicio registrado: inferido de la ficha más vieja de {min(fi)[1]} → desde {desde:%d-%m %H:%M}; "
                      f"el coordinador cuenta sólo los pedidos que nombran {tanda}; ajustar con --desde)")
        except Exception:  # noqa: BLE001
            desde = None
    if not desde:
        sys.exit(f"{tanda}: sin inicio registrado — `--inicio` al empezar a editar, o `--desde \"AAAA-MM-DD HH:MM\"`")
    hasta = parse_dt(a.hasta) if a.hasta else ahora
    previo = ya_contado(reg, tanda, salvo=tanda)
    if previo and previo > desde:                # esta tanda ya entró como CUERPO en el cierre de otra: no se cuenta dos veces
        print(f"({tanda} ya está contada hasta {previo:%d-%m %H:%M} en otro cierre del registro → desde {previo:%d-%m %H:%M})")
        desde = previo
    cuerpo = None
    if not con and not a.sin_cuerpo:
        cands = cuerpos_de(info)
        if len(cands) > 1:
            print(f"(aviso: {tanda} tiene {len(cands)} carpetas de cuerpo ({', '.join(cands)}): ninguna entra sola — "
                  f"medilas con --con, sin --cerrar)")
        elif cands:
            ic = info_tanda(cands[0])
            d_c = max(desde, ya_contado(reg, ic["arch"], salvo=tanda) or desde)
            if d_c < hasta:
                ic.update(desde=d_c, etq="cuerpo:")
                info["etq"] = ""                     # las piezas de los hooks van sin prefijo (ad1…); las del cuerpo, «cuerpo:ad1»
                con = [ic]
                cuerpo = dict(tanda=ic["arch"], desde=f"{d_c:%Y-%m-%d %H:%M}", hasta=f"{hasta:%Y-%m-%d %H:%M}")
            else:
                print(f"(cuerpo {ic['arch']} ya contado hasta {d_c:%d-%m %H:%M} en otro cierre: no entra)")
    ag, co = medir(info, desde, hasta, con)
    txt = informe(tanda, desde, hasta, ag, co, a.piezas, cuerpo)
    print(txt)
    # ⚠ ALARMA DE CERO: una tanda con entregables NO puede costar 0 (H61 dio «0,0 M» por no ver los agentes de workflow)
    ent = [e for i in [info] + con for e in entregables(i)]
    if ent and (ag["pasos"] + co["n"] == 0 or ag["tok"] + co["tok"] == 0):
        print(f"\n⚠ CERO SOSPECHOSO: {tanda} tiene entregables ({'; '.join(ent)}) pero el medidor da 0 pasos / 0 tokens "
              f"en {desde:%Y-%m-%d %H:%M} → {hasta:%Y-%m-%d %H:%M}. NO se guarda nada. Revisar la ventana (--desde/--hasta) o el nombre de la tanda.")
        sys.exit(2)
    for quien, x, pasos in (("agentes", ag, ag["pasos"]), ("coordinador", co, co["n"])):
        if not pasos:
            print(f"(aviso: {quien} en 0 pasos en esta ventana{' — ¿ventana corta?' if quien == 'agentes' else ': ninguna sesión principal nombra la tanda ahí'})")
    if a.cerrar:
        out = COSTOS / f"{tanda}-costo-edicion.md"
        if a.seco_cierre:   # 28-10 (#74): el modo «ver sin escribir» escribía el informe y el registro igual
            print(f"\n(--seco-cierre) NO se escribe {out.name} ni se cierra el registro de {tanda}")
            cierre_extras(info, tanda, True)
            return
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(txt + "\n", encoding="utf-8")
        v = _v(ag)
        r.update(cierre=ahora.isoformat(sep=" "), total_M=round((ag["tok"] + co["tok"] + v["tok"]) / 1e6, 1),
                 agentes_M=round(ag["tok"] / 1e6, 1), coordinador_M=round(co["tok"] / 1e6, 1),
                 # campos NUEVOS (24-10): las 3 unidades, pasos, piezas y ventana; los de arriba no cambian de nombre
                 ventana=[f"{desde:%Y-%m-%d %H:%M}", f"{hasta:%Y-%m-%d %H:%M}"],
                 agentes_u=u_json(ag["u"]), coordinador_u=u_json(co["u"]),
                 piezas_n=a.piezas or len(ag["piezas_set"]), piezas=sorted(ag["piezas_set"]),
                 total_crudo=ag["u"]["crudo"] + co["u"]["crudo"] + v["u"]["crudo"],
                 total_eq=round(ag["u"]["eq"] + co["u"]["eq"] + v["u"]["eq"]),
                 total_eq_modelo=round(ag["u"]["eq_modelo"] + co["u"]["eq_modelo"] + v["u"]["eq_modelo"]),
                 total_pasos=ag["pasos"] + co["n"] + v["pasos"],
                 # 28-10: total_M INCLUYE la verificación (ANALISIS de la tanda); antes del 28-10 no existía esta línea
                 verificacion_M=round(v["tok"] / 1e6, 1), verificacion_n=v["n"],
                 fuera_M=round(sum(f["tok"] for f in (ag.get("fuera") or {}).values()) / 1e6, 1),
                 fuera={k: dict(M=round(f["tok"] / 1e6, 1), n=f["n"]) for k, f in (ag.get("fuera") or {}).items()})
        if ag.get("lista"):                          # 18-11: agentes por pieza + pasadas (V1 vs V2/V3)
            pn = max(1, a.piezas or len(ag["piezas_set"]))
            r.update(agentes_por_pieza=round(len(ag["lista"]) / pn, 2),
                     pasadas={f"V{p['v']}": dict(n=p["n"], fechas=p["fechas"], repetidas=p["rep"]) for p in pasadas(ag["lista"])})
        if v["n"]:
            r["verificacion_u"] = u_json(v["u"])
        if cuerpo:
            r["cuerpo"] = cuerpo                     # el próximo cierre de otra R de la misma H cuenta el cuerpo DESDE cuerpo.hasta
        else:
            r.pop("cuerpo", None)
        reg[tanda] = r
        REG.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
        try:
            rel = out.relative_to(RAIZ)
        except ValueError:
            rel = out
        print(f"\nguardado: {rel} · registro cerrado")
        # (09-10) piloto del plan de tokens + (24-10) tiempos por paso de la tanda; nunca rompen el cierre
        cierre_extras(info, tanda, a.seco_cierre)


if __name__ == "__main__":
    main()
