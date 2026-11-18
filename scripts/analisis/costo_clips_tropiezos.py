# -*- coding: utf-8 -*-
"""costo_clips_tropiezos.py — cuántos clips llevó cada renovada y cuánto costaron sus TROPIEZOS → el costo del proceso ÓPTIMO.

    python -P scripts/analisis/costo_clips_tropiezos.py H29 H70 H71 H72 H73              # una tabla por renovada
    python -P scripts/analisis/costo_clips_tropiezos.py H73 --detalle 10                  # + agentes y las 10 ventanas más caras
    python -P scripts/analisis/costo_clips_tropiezos.py H29 H70 H71 H72 H73 --guardar     # analisis/_costos/<T>-clips-tropiezos.md
                                                                                          #   + analisis/_costos/clips-tropiezos.json
    (también lo llama `costo_total_renovada.py --guardar`: sección «Clips y tropiezos» al final de <T>-costo-total.md)

Leandro 11-11: «para saber de manera precisa lo que gastaría el proceso de manera óptima, midamos la cantidad de clips de
cada renovada, y los costos de los errores/complicaciones del proceso de cada renovada.»

CÓMO MIDE (0 tokens; misma atribución tanda/etapa que `costo_total_renovada.atribuir`, así las sumas cierran con aquél):
 1. CLIPS (CERTERO = contar): por pieza, lo que pedía el doc (`asistido_flow.unidades` sobre los docs de la tanda), los PEGAR
    de la bitácora con su multiplicidad (a-roll bN ×2 · b-roll BN-video ×1 · imagen BN-imagen/imgN ×2), etiquetas repetidas
    (reenvíos), LISTO, DESCARGA, los mp4 de `_flow/bajadas-*` y los takes del timeline (a-roll usado).
 2. FLOW (MEDIDO): la transcripción de cada agente de Flow se corta en VENTANAS: de un `--pegar` (la línea «· hh:mm:ss PEGAR
    adN etiqueta» que la bitácora imprime en el resultado del Bash) al siguiente. Además ARRANQUE (1.er paso → 1.er PEGAR),
    DESCARGAS (mv/bajadas; un agente de descargas va entero) y PRE-BITÁCORA (antes de la 1.ª fila de la bitácora: H70).
    · Ventana LIMPIA: sin ERROR/AVISO/NOTA de tropiezo impresos, sin «SIN TURNO»/«FRENO» del portapapeles, sin
      `portapapeles.py frenar`, `cupos_flow*.py cerrar`, `prediccion_ui … =falla`, ni error de la herramienta de Chrome.
    · Costo ÓPTIMO por unidad = mediana de las ventanas limpias de UNA etiqueta pegada por 1.ª vez (no la última del agente),
      por tipo (video a-roll · video b-roll · imagen), sobre TODAS las tandas con bitácora.
    · Ventana con tropiezo: va al tipo que la marcó lo que pasa de la mediana, con tope en lo que el tropiezo explica:
      falla de UN paso (error/timeout de Chrome, error de un script, SIN TURNO, falla de UI) = 2 × ese paso; las demás
      (Veo, aviso, error del agente, rehacer) = desde el paso que la vio hasta el próximo PEGAR. El resto queda en PROD
      (variación). Reenvío (etiqueta ya pegada): la ventana entera, a la causa de la falla anotada de esa etiqueta.
    · ARRANQUE: el 1.º de cada (tanda, pestaña) es base; los demás son RELEVO y van a su causa (AVISO previo en una bitácora,
      contexto largo, plan mode, pestaña colgada…; o «encargo nuevo» si no hubo falla).
    · COORDINADOR (etapa FLOW): de cada AVISO de la bitácora hasta que relanza agentes (Agent/SendMessage) = manejo de aviso.
 3. EDICION: base = mediana del costo de editor por pieza, sobre las piezas verdes al 1.er cierre (`_logs/_tiempos_pasos.jsonl`)
    con un solo editor y sin corrección. Extra = rojos (pasos del editor entre un cierre en rojo y el verde siguiente) ·
    correcciones (agente CORRECCION/fix) · relevo de editor (arranque del 2.º editor) · coordinador sobre rojos (palabra clave).
 4. SISTEMA (herramientas a mitad de tanda): todo es tropiezo.
 5. ÓPTIMO = etiquetas × mediana limpia por tipo + un arranque/cierre por encargo (agente de Flow lanzado SIN falla previa:
    el diseño es un agente por encargo) + descargas y coordinación a la mediana por
    clip + EDICION real − sus tropiezos (renovada tipo: mediana por pieza de eso) + REFS/DOCS/ENTREGA/OTRO y
    PRE-BITÁCORA tal cual.
    REAL = ÓPTIMO + TROPIEZOS + VARIACIÓN (lo no asignable: ventanas limpias sobre/bajo la mediana, coordinación, etc.).
⚠ Tipos de dato: CERTERO = conteo · MEDIDO = tokens de pasos identificados por comando · DEDUCIDO = % semanal
  (1 % ≈ 14 M EQ_MODELO, ESTIMADO) y la causa asignada por palabra clave o por herencia.
⚠ Alcance: pasos desde --desde-paso (default 2026-11-10 13:22; la bitácora de Flow existe desde el 10-11 15:01). Lo de antes
  (Leandro a mano, Cola Flow) no tiene bitácora y no se mide acá.
"""
import argparse
import csv
import json
import re
import statistics
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

AQUI = Path(__file__).resolve().parent
for _p in (AQUI, AQUI.parent / "comun", AQUI.parent / "flow"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
import costo_total_renovada as ctr  # noqa: E402
import transcripts_claude as tc  # noqa: E402

RAIZ, DL, COSTOS = ctr.RAIZ, ctr.DL, ctr.COSTOS
DESDE_PASO = "2026-11-10 13:22"
TIPOS = ("aroll", "broll", "imagen")
NOMBRE = {"aroll": "video a-roll", "broll": "video b-roll", "imagen": "imagen"}
MULT = {"aroll": 2, "broll": 1, "imagen": 2}

# la línea que imprime `bitacora_flow.anotar` («· hh:mm:ss.mmm EVENTO pieza bloque detalle»; el «·» puede llegar como «�»)
PRINT = re.compile(r"^\S (\d\d:\d\d:\d\d\.\d{3}) (PEGAR|LISTO|AVISO|NOTA|DESCARGA|ERROR|ENVIADO|PAUSA)"
                   r"(?: (\S*))?(?: (\S*))?(?: (.*?))?\r?$", re.M)
# …y el COMANDO que la escribe (muchos agentes cortan la salida con `| tail -1` y la línea no se ve)
PEG_CMD = [re.compile(r'asistido_flow\.py"?\s+"?([HR]\d{2})(?:-LEAN)?"?\s+"?(ad\d+)"?[^;&|\n]*?--pegar[ =]"?([A-Za-z][\w-]*)'),
           re.compile(r'bitacora_flow\.py"?\s+"?([HR]\d{2})(?:-LEAN)?"?\s+pegar\s+"?(ad\d+)"?\s+"?([A-Za-z][\w-]*)', re.I)]
EVT_CMD = re.compile(r'bitacora_flow\.py"?\s+"?([HR]\d{2})(?:-LEAN)?"?\s+(ERROR|AVISO|NOTA|LISTO|ENVIADO)\s+', re.I)
B64 = re.compile(r'"data":\s*"[A-Za-z0-9+/=]{200,}"')
T_CMD = re.compile(r"(?:asistido_flow|bitacora_flow|bajada_flow)\.py\"?\s+\"?([HR]\d{2})\b")
DESC_RX = re.compile(r"(?i)descarg|(?<![/\\])download|mv1\.sh|mover\S*\.sh|p\dmv\.sh|mv_p\d\.sh|bajadas-\d|registrar_bajadas|"
                     r"vigilar_bajadas|desempacar|colocar_broll|\.zip\b|bajada_flow")   # bajada_flow: 12-11, reemplaza ls+mv
ROJO_KW = re.compile(r"ROJO|\brojo|rojos_entrega|corrig|CORRECCION|quien_frena|diagnostico_rojo|MUESTRA-")
FLOWISH = re.compile(r"(?i)brief-flow|google flow|\bflow\b|pesta[ñn]a")
EDITORISH = re.compile(r"(?i)^\s*editor\b|\beditor\b.{0,20}\bad\d|\[TAREA:\s*(EDICION|CORRECCION)")

# tipo de tropiezo → cómo se sabe la causa
DATO = {
    "AVISO actividad inusual": "bitácora", "política (rechazo)": "bitácora", "Veo: sin audio": "bitácora",
    "Veo: falla de generación": "bitácora", "activo no encontrado (avatar/imagen)": "bitácora",
    "pestaña colgada / timeout": "bitácora+herramienta", "timeout de captura (Chrome)": "herramienta",
    "error de herramienta Chrome": "herramienta", "portapapeles: sin turno / freno": "script",
    "freno (portapapeles frenar)": "script", "cupo cerrado (otro)": "script", "falla de UI (predicción)": "script",
    "error de comando (scripts de Flow)": "script", "error operativo del agente": "bitácora (palabra)",
    "imagen rehecha (calidad)": "bitácora (palabra)", "material rehecho (madres)": "bitácora (palabra)",
    "ajuste «sin sonido»": "bitácora (palabra)", "descarga repetida": "bitácora (palabra)",
    "contexto largo (corte)": "bitácora (palabra)", "freno/paro del agente": "bitácora (palabra)",
    "otro ERROR": "bitácora",
}
PRIORIDAD = list(DATO)
# fallas de UN paso (la llamada falla y se reintenta): su costo = 2 × ese paso; las demás (Veo, aviso, error del
# agente…) cuestan desde el paso que la vio hasta el próximo PEGAR. Tope: lo que la ventana excede a la mediana.
UN_PASO = {"error de herramienta Chrome", "timeout de captura (Chrome)", "error de comando (scripts de Flow)",
           "falla de UI (predicción)", "portapapeles: sin turno / freno"}


def costo_tropiezo(w, P):
    """EQ atribuible al tropiezo dentro de la ventana (DEDUCIDO; lo que sobra queda en PROD = variación)."""
    ps = w["pasos"]
    for j, i in enumerate(ps):
        if set(P[i]["sen"]) - UN_PASO:
            k = max(0, j - 1)                      # el paso anterior es el que lo vio (captura)
            return (sum(P[x]["eqm"] for x in ps[k:])
                    + sum(2 * P[x]["eqm"] for x in ps[:k] if P[x]["sen"]))
    return sum(2 * P[x]["eqm"] for x in ps if P[x]["sen"])


META_MSG = {"aroll": 2, "broll": 3}   # BRIEF-FLOW-COMUN § Capturar punto 6 (12-11): mensajes del modelo por envío


def _limpia(w):
    """Ventana LIMPIA (la vara de las medianas del óptimo): sin señales, no la última del agente, UNA etiqueta pegada
    por 1.ª vez, de un tipo conocido, con costo y fuera de la pre-bitácora."""
    return (not w["sen"] and not w["ultima"] and len(w["labs"]) == 1 and not w["labs"][0][4]
            and w["labs"][0][3] in TIPOS and w["costo"] > 0 and not w["a"]["pre"])


def mensajes_por_envio(ventanas, T=None):
    """{tipo: (mediana de mensajes, mediana de costo, envíos, envíos dentro de la meta | None)} sobre las ventanas limpias
    de la tanda T (o de todas). Un mensaje = un paso del modelo (`w["pasos"]`) y cada uno relee todo el contexto del
    agente: el costo de un envío = mensajes × contexto (medido 12-11 en H70–H74)."""
    g = {}
    for w in ventanas:
        if _limpia(w) and (T is None or w["labs"][0][0] == T):
            g.setdefault(w["labs"][0][3], []).append((len(w["pasos"]), w["costo"]))
    return {k: (statistics.median(n for n, _ in x), statistics.median(c for _, c in x), len(x),
                sum(n <= META_MSG[k] for n, _ in x) if k in META_MSG else None) for k, x in g.items()}


def _ctx(u):
    """Tokens de contexto que leyó un paso (entrada + caché leída + caché escrita)."""
    return (u.get("input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0)


def crecimiento_por_envio(ventanas, T=None):
    """(mediana de lo que suma el contexto de un agente de un envío al siguiente, n saltos), de la tanda T o de todas.
    Cada captura y cada comando quedan adentro y se releen en todos los mensajes siguientes (BRIEF punto 7, 12-11).
    Por agente y en orden de hora; un salto negativo es una compactación y no cuenta."""
    por = {}
    for w in ventanas:
        if w["labs"] and not w["a"]["pre"] and w.get("ctx0") and (T is None or w["labs"][0][0] == T):
            por.setdefault(w["a"]["id"], []).append((w["ts"], w["ctx0"]))
    d = []
    for xs in por.values():
        xs.sort()
        d += [b[1] - a[1] for a, b in zip(xs, xs[1:]) if b[1] > a[1]]
    return (statistics.median(d), len(d)) if d else (0, 0)


def _utc(s):
    d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    return d.astimezone(timezone.utc)


def dir_tanda(T):
    d = DL / f"{T}-LEAN"
    return d if d.exists() else DL / T


def norm(b):
    return re.sub(r"-v\d+$", "", b or "")


def tipo_et(b):
    b = norm(b)
    if re.fullmatch(r"b\d+[a-z]?(-video)?", b):
        return "aroll"
    if re.fullmatch(r"B\d+[a-z]?-video", b):
        return "broll"
    if re.fullmatch(r"B\d+[a-z]?-(imagen|fija)|img\d+", b):   # -fija: b-roll IMAGEN fija (13-11, H76)
        return "imagen"
    return "otro"


def clave_falla(b):
    m = re.match(r"(img\d+|[bB]\d+[a-z]?)", b or "")
    return m.group(1) if m else (b or "")


def tipo_evento(ev, det):
    """Tipo de tropiezo de una fila ERROR/AVISO/NOTA (None = NOTA informativa)."""
    d = (det or "").lower()
    if ev == "AVISO":
        return "AVISO actividad inusual" if "inusual" in d or "polit" not in d else "política (rechazo)"
    if ev == "ERROR":
        if re.search(r"pol[ií]tic|terceros", d):
            return "política (rechazo)"
        if "audio" in d:
            return "Veo: sin audio"
        if re.search(r"no se pudo (generar el video|completar)", d):
            return "Veo: falla de generación"
        if "no encuentro" in d:
            return "activo no encontrado (avatar/imagen)"
        if re.search(r"sin foco|tipe|otra pieza", d):
            return "error operativo del agente"
        return "otro ERROR"
    if ev != "NOTA":
        return None
    if "cupo cerrado" in d:
        if re.search(r"aviso|inusual", d):
            return "AVISO actividad inusual"
        if "audio" in d:
            return "Veo: sin audio"
        if "polit" in d:
            return "política (rechazo)"
        if "rehace" in d:
            return "material rehecho (madres)"
        return "cupo cerrado (otro)"
    if re.search(r"inusual|frenad[oa] por aviso|por freno|freno de p\d", d):
        return "AVISO actividad inusual"
    if re.search(r"timeout|no responde|dej[oó] de responder|desaparec|colgad", d):
        return "pestaña colgada / timeout"
    if re.search(r"no encontr|no est[aá]\b|no aparece|no encuentro|no esta\)", d):
        return "activo no encontrado (avatar/imagen)"
    if re.search(r"por error|error m[ií]o|fue un error|error de etiqueta|falsos|sin foco|incidente|comando de m[aá]s|"
                 r"comando de lectura", d):
        return "error operativo del agente"
    if re.search(r"contexto (largo|agotado)|corte por contexto|corta en punto limpio|\bcorte (c\d|por|tras)", d):
        return "contexto largo (corte)"
    if re.search(r"madres? (se rehace|nuevas)|se rehacen", d):
        return "material rehecho (madres)"
    if re.search(r"regener|rehac|\d+ intentos|invertido|salieron con|descartada", d):
        return "imagen rehecha (calidad)"
    if "sin sonido" in d and re.search(r"ajuste|prendid|\bon\b|\boff\b", d):
        return "ajuste «sin sonido»"
    if re.search(r"dos veces|veces \(doble|de nuevo por error|bajado de nuevo|-dup", d):
        return "descarga repetida"
    if re.search(r"\bparo\b", d):
        return "freno/paro del agente"
    return None


# ───────────────────────────── lectura (una pasada por transcripción, en 3 procesos) ─────────────────────────────
def _cmd(name, inp):
    if name == "Bash":
        return str(inp.get("command") or "")
    if name in ("Agent", "Task"):
        return f"Agent {inp.get('description', '')} {str(inp.get('prompt', ''))[:400]}"
    if name == "SendMessage":
        return f"SendMessage {inp.get('to', '')} {str(inp.get('message', ''))[:200]}"
    return name.replace("mcp__claude-in-chrome__", "chrome:") + " " + json.dumps(inp, ensure_ascii=False)[:200]


def leer_todo(p):
    """(ev, pasos) idénticos a `ctr.leer` + {id_paso: {cmds, tabs, res}} + último texto del agente."""
    ev, pasos, extra, uso = [], {}, {}, {}
    ultimo = ""
    with open(p, encoding="utf-8", errors="replace") as f:
        for ln in f:
            if '"tool_use_id"' in ln:                      # resultado de herramienta (ctr.leer los saltea)
                if '"tool_result"' not in ln:
                    continue
                if len(ln) > 60000:
                    ln = B64.sub('"data":""', ln)
                try:
                    d = json.loads(ln)
                except Exception:
                    continue
                c = (d.get("message") or {}).get("content") if d.get("type") == "user" else None
                if not isinstance(c, list):
                    continue
                for it in c:
                    if not isinstance(it, dict) or it.get("type") != "tool_result":
                        continue
                    u = uso.get(it.get("tool_use_id"))
                    if not u:
                        continue
                    cc = it.get("content")
                    t = cc if isinstance(cc, str) else "\n".join(
                        x.get("text", "") for x in cc or [] if isinstance(x, dict) and x.get("type") == "text")
                    extra[u[0]]["res"].append((u[1], u[2], t[:20000], bool(it.get("is_error"))))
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
                t = ctr._texto_user(m.get("content"))
                if t and not ctr.AVISO.match(t):
                    ev.append(("u", t))
            elif ty == "assistant":
                mid = m.get("id") or d.get("uuid")
                st = pasos.get(mid)
                if st is None:
                    if not m.get("usage"):
                        continue
                    st = pasos[mid] = {"usage": m["usage"], "modelo": m.get("model") or "", "ts": d.get("timestamp"),
                                       "txt": [], "escribe": []}
                    extra[mid] = {"cmds": [], "tabs": [], "res": []}
                    ev.append(("s", mid))
                for c in m.get("content") or []:
                    if not isinstance(c, dict):
                        continue
                    if c.get("type") == "text" and c.get("text", "").strip():
                        ultimo = c["text"]
                    if c.get("type") != "tool_use":
                        continue
                    inp = c.get("input") or {}
                    js = json.dumps(inp, ensure_ascii=False)
                    st["txt"].append(c.get("name", "") + " " + js[:20000])
                    if c.get("name") in ctr.ESCRIBE:
                        st["escribe"].append(str(inp.get("file_path") or inp.get("notebook_path") or ""))
                    nm = c.get("name", "")
                    if nm in ("SubagentHandback",) and inp.get("message"):
                        ultimo = str(inp["message"])
                    if mid in extra:
                        cmd = _cmd(nm, inp)
                        extra[mid]["cmds"].append((nm, cmd))
                        extra[mid]["tabs"] += re.findall(r'"tabId":\s*(\d+)', js)
                        uso[c.get("id")] = (mid, nm, cmd)
    return ev, pasos, extra, ultimo


def _resto_arg(s):
    """El argumento libre de `bitacora_flow.py <T> NOTA …`: entre comillas, o hasta el primer `2>&1`, `|`, `;`, `&&`, `>`."""
    s = s.lstrip()
    if s[:1] in "\"'":
        q, j = s[0], 1
        while j < len(s) and not (s[j] == q and s[j - 1] != "\\"):
            j += 1
        return s[1:j]
    m = re.search(r"\s*(?:2>&1|\||;|&&|>)", s)
    return s[:m.start()] if m else s


def anclas_de_comando(cmd):
    out = []
    for rx in PEG_CMD:
        for m in rx.finditer(cmd):
            out.append((m.group(1).upper(), "", "PEGAR", m.group(2), m.group(3), ""))
    for m in EVT_CMD.finditer(cmd):
        E, resto = m.group(2).upper(), _resto_arg(cmd[m.end():])
        if E in ("LISTO", "ENVIADO"):
            w = resto.split()
            out.append((m.group(1).upper(), "", E, w[0] if w else "", w[1] if len(w) > 1 else "", " ".join(w[2:])[:160]))
        else:
            out.append((m.group(1).upper(), "", E, "", "", resto[:160]))
    return out


GRUPOS = (("PEGAR",), ("ERROR", "AVISO", "NOTA"), ("LISTO", "ENVIADO"), ("DESCARGA",))


def senales(cmds, res, t_def):
    """Señales de tropiezo de UN paso + las filas de bitácora que escribió (anclas): de la línea impresa o, si la salida
    se cortó (`| tail -1`), del comando mismo — por grupo, la fuente que más filas da."""
    sen, anclas = set(), []
    for nm, cmd in cmds:
        if nm == "Bash":
            if re.search(r"portapapeles\.py\S*\s+frenar", cmd):
                sen.add("freno (portapapeles frenar)")
            if re.search(r"cupos_flow\w*\.py\S*\s+cerrar", cmd):
                sen.add("cupo cerrado (otro)")
            if re.search(r"prediccion_ui\.py.*=\s*falla", cmd):
                sen.add("falla de UI (predicción)")
    for nm, cmd, t, err in res:
        if nm == "Bash":
            if "asistido_flow" in cmd or "bitacora_flow" in cmd:
                mt = T_CMD.search(cmd)
                T = mt.group(1).upper() if mt else t_def
                pr = [(T, m.group(1), m.group(2), m.group(3) or "", m.group(4) or "", (m.group(5) or "")[:160])
                      for m in PRINT.finditer(t)]
                cm = anclas_de_comando(cmd)
                if ("Traceback" in t or (err and "PEGAR" not in t)) and "portapapeles OK" not in t:
                    cm = [x for x in cm if x[2] != "PEGAR"]          # el --pegar falló: no hubo fila
                for g in GRUPOS:
                    a1 = [x for x in pr if x[2] in g]
                    a2 = [x for x in cm if x[2] in g]
                    anclas += a1 if len(a1) >= len(a2) else a2
            if "portapapeles" in cmd and re.search(r"(?m)^\s*(SIN TURNO|FRENO\b)", t):
                sen.add("portapapeles: sin turno / freno")
            if err and re.search(r"asistido_flow|portapapeles|bitacora_flow|cupos_flow", cmd):
                sen.add("error de comando (scripts de Flow)")
        elif nm.startswith("mcp__claude-in-chrome__"):
            if err or t.startswith("Error") or "<tool_use_error>" in t[:200]:
                sen.add("timeout de captura (Chrome)" if re.search(r"timed out|timeout", t[:3000], re.I)
                        else "error de herramienta Chrome")
    for a in anclas:
        if a[2] in ("ERROR", "AVISO", "NOTA"):
            k = tipo_evento(a[2], a[5])
            if k:
                sen.add(k)
    return sen, anclas


def _trabajo(args):
    p, tipo, validas, tmin, quiero = args
    p = Path(p)
    try:
        ev, pasos, extra, ultimo = leer_todo(p)
        cab, filas = ctr.atribuir(p, tipo, validas, tmin, (ev, pasos))
    except Exception:
        return None
    filas = [f for f in filas if set(f[3]) & quiero]
    if not filas:
        return None
    t_fija = sorted(cab["t_fija"])
    t_def = t_fija[0] if len(t_fija) == 1 else None
    out = []
    for mid, ts, v, tds, etapa, _dir in filas:
        x = extra.get(mid) or {"cmds": [], "tabs": [], "res": []}
        sen, anclas = senales(x["cmds"], x["res"], t_def or (tds[0] if len(tds) == 1 else None))
        cmd = " ⏎ ".join(c[:300] for _, c in x["cmds"])[:700]
        tabs = x["tabs"]
        out.append({"id": mid, "ts": ts, "eqm": v, "tandas": tds, "etapa": etapa, "cmd": cmd, "sen": sorted(sen),
                    "ctx": _ctx((pasos.get(mid) or {}).get("usage") or {}),
                    "anclas": anclas, "tab": max(set(tabs), key=tabs.count) if tabs else None,
                    "desc": bool(DESC_RX.search(cmd)) and not any(a[2] == "PEGAR" for a in anclas),
                    "relanza": bool(re.match(r"(Agent .*|SendMessage )", cmd) and (cmd.startswith("SendMessage")
                                                                                   or FLOWISH.search(cmd)))})
    meta = tc._meta(p) if tipo != "coordinador" else {}
    tar = tc.tarea(p) if tipo != "coordinador" else (None, None)
    ped = tc.pedido_inicial(p)[:1500] if tipo != "coordinador" else ""
    return {"path": str(p), "id": p.stem.replace("agent-", "")[:8], "tipo": tipo, "forzada": cab["forzada"],
            "t_fija": t_fija, "desc": str(meta.get("description") or ""), "agentType": meta.get("agentType"),
            "tarea": list(tar), "pedido": ped, "ultimo": ultimo[-1500:], "pasos": out}


def escanear(desde_paso=DESDE_PASO, workers=3, quiero=None):
    validas = ctr.tandas_en_disco()
    tmin = _utc(datetime.fromisoformat(desde_paso).astimezone().isoformat()).strftime("%Y-%m-%dT%H:%M:%S")
    corte = datetime.fromisoformat(desde_paso).timestamp()          # modificada antes = ningún paso después
    quiero = set(quiero or validas)
    trabajos = []
    for d in tc.iter_transcripts():
        try:
            if d["path"].stat().st_mtime < corte:
                continue
        except OSError:
            continue
        trabajos.append((str(d["path"]), d["tipo"], validas, tmin, quiero))
    trabajos.sort(key=lambda a: -Path(a[0]).stat().st_size)      # el más grande primero (el coordinador)
    res = []
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for r in ex.map(_trabajo, trabajos, chunksize=1):
            if r:
                res.append(r)
    return res, len(trabajos), tmin


# ───────────────────────────── disco: bitácoras, docs, edición ─────────────────────────────
def tandas_con_bitacora():
    out = set()
    for p in DL.glob("*/_flow/bitacora.csv"):
        m = re.match(r"([HR]\d{2})(-LEAN)?$", p.parent.parent.name)
        if m:
            out.add(ctr._canon(m.group(1)))
    return out


def bitacora(T):
    p = dir_tanda(T) / "_flow" / "bitacora.csv"
    rows = []
    if not p.exists():
        return rows
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            try:
                r["t"] = _utc(r["hora"])
            except Exception:
                continue
            rows.append(r)
    return rows


_TXT = {}


def _seccion(doc, T, n):
    if doc not in _TXT:
        try:
            _TXT[doc] = doc.read_text(encoding="utf-8")
        except Exception:
            _TXT[doc] = ""
    txt = _TXT[doc]
    m = re.search(rf"^## {re.escape(T)} · c{n}\b.*$", txt, re.M)
    if not m:
        return None
    fin = re.search(r"^## ", txt[m.end():], re.M)
    return txt[m.end(): m.end() + fin.start()] if fin else txt[m.end():]


def necesarios(T, docs_extra=()):
    """{adN: {etiqueta: tipo}} — unión de las etiquetas de todos los docs de la tanda (asistido_flow.unidades)."""
    try:
        import asistido_flow as af
    except Exception:
        return {}
    docs = list(af.DOCS) + sorted((dir_tanda(T) / "_flow").glob("*.md")) + [Path(x) for x in docs_extra]
    out = {}
    for n in range(1, 10):
        labs = {}
        for doc in dict.fromkeys(docs):
            sec = _seccion(doc, T, n) if doc.exists() else None
            if not sec:
                continue
            try:
                for _cl, et, _t in af.unidades(sec):
                    b = et.split()[0]
                    labs[norm(b)] = tipo_et(b)
            except Exception:
                continue
        if labs:
            out[f"ad{n}"] = labs
    return out


def cierres(T):
    """{pieza: [(fin_utc, rc)]} de los cierres de `_logs/_tiempos_pasos.jsonl`."""
    out = {}
    p = dir_tanda(T) / "_logs" / "_tiempos_pasos.jsonl"
    if not p.exists():
        return out
    for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            d = json.loads(ln)
            if d.get("paso") == "cierre":
                out.setdefault(d["pieza"], []).append((_utc(d["fin"]), int(d["rc"])))
        except Exception:
            continue
    for v in out.values():
        v.sort()
    return out


def piezas_editadas(T, tmin_dt):
    """Piezas con al menos un cierre (`_tiempos_pasos.jsonl`) desde tmin: las que se editaron en el período."""
    return {pz for pz, cs in cierres(T).items() if any(f >= tmin_dt for f, _rc in cs)}


def timeline(T, pieza):
    try:
        j = json.loads((dir_tanda(T) / pieza / "edit" / "timeline.json").read_text(encoding="utf-8"))
        return float(j.get("out_end") or 0), len(j.get("takes") or [])
    except Exception:
        return 0.0, None


def conteos(T, filas, tmin_dt):
    """Conteos CERTEROS por pieza desde la bitácora + doc + bajadas + timeline."""
    nec = necesarios(T)
    pz = {}

    def P(x):
        return pz.setdefault(x, {"nec": {k: 0 for k in TIPOS}, "peg": {k: 0 for k in TIPOS}, "dist": {k: 0 for k in TIPOS},
                                 "listo": 0, "desc": 0, "mp4": 0, "usados": None, "dur": 0.0, "_vistas": set()})
    for pieza, labs in nec.items():
        for b, ty in labs.items():
            if ty in TIPOS:
                P(pieza)["nec"][ty] += 1
    for r in filas:
        ev, pieza, b = r["evento"], r.get("pieza") or "", r.get("bloque") or ""
        if ev == "PEGAR" and pieza:
            ty = tipo_et(b)
            if ty in TIPOS:
                x = P(pieza)
                x["peg"][ty] += 1
                if norm(b) not in x["_vistas"]:
                    x["_vistas"].add(norm(b))
                    x["dist"][ty] += 1
        elif ev == "LISTO" and pieza:
            P(pieza)["listo"] += 1
        elif ev == "DESCARGA":
            m = re.search(r"(ad\d+)-", r.get("detalle") or "")
            if m:
                P(m.group(1))["desc"] += 1
    for mp4 in (dir_tanda(T) / "_flow").glob("bajadas-*/**/*.mp4"):
        m = re.match(r"(ad\d+)-", mp4.name)
        if m:
            P(m.group(1))["mp4"] += 1
    for pieza, x in pz.items():
        x["dur"], x["usados"] = timeline(T, pieza)
        x.pop("_vistas")
    return dict(sorted(pz.items()))


# ───────────────────────────── análisis ─────────────────────────────
def _pestana(a):
    for s in (a["desc"], a["pedido"][:700]):
        m = re.search(r"(?i)\bp(?:esta[ñn]a)?\s*(\d)\b", s)
        if m:
            return "p" + m.group(1)
    tabs = [s["tab"] for s in a["pasos"] if s["tab"]]
    return ("tab" + max(set(tabs), key=tabs.count)) if tabs else "?"


def _es_descargas(a, n_peg):
    return n_peg == 0 and re.search(r"(?i)descarg|\bbajar\b|download", a["desc"] + " " + a["pedido"][:600])


CAUSA_TXT = [
    ("contexto largo", r"(?i)contexto|se te hace largo|\b350\b|PARCIAL|punto limpio|corto? (ac[aá]|por)"),
    ("plan mode (agentes congelados)", r"(?i)plan mode|congelad"),
    ("pestaña colgada / timeout", r"(?i)colgad|recarg|no responde|dej[oó] de responder|timeouts? seguidos|desaparec"),
    ("ajuste «sin sonido»", r"(?i)sin sonido"),
    ("material rehecho (madres)", r"(?i)rehac|madres nuevas|reenv"),
]


CAUSA_BIT = ("contexto largo (corte)", "pestaña colgada / timeout", "freno/paro del agente", "material rehecho (madres)",
             "ajuste «sin sonido»")
SIN_FALLA = "encargo nuevo (sin falla)"
TANDA_ENTERA = ("AVISO actividad inusual", "material rehecho (madres)", "pestaña colgada / timeout", "contexto largo (corte)",
                "ajuste «sin sonido»")


def causa_relevo(a, prev, avisos, filas_T):
    """Por qué hizo falta otro agente en esa pestaña (DEDUCIDO): un AVISO en cualquier bitácora o una NOTA/ERROR de su
    tanda (corte por contexto, pestaña colgada, madres rehechas…) entre el último paso del anterior −20 min y su arranque;
    si no, palabras del pedido / del cierre del anterior; si no, «encargo nuevo» (un agente por encargo: no es falla)."""
    t0 = _utc(a["pasos"][0]["ts"])
    if prev:
        p1 = _utc(prev["pasos"][-1]["ts"])
        if any(p1 - timedelta(minutes=20) <= x <= t0 for x in avisos):
            return "AVISO actividad inusual"
        cand = []
        for r in filas_T:
            if r["evento"] in ("NOTA", "ERROR") and p1 - timedelta(minutes=20) <= r["t"] <= t0:
                k = tipo_evento(r["evento"], r["detalle"])
                if k in CAUSA_BIT:
                    propia = re.match(rf"\s*{re.escape(a['pest'])}\b", r["detalle"] or "") is not None
                    cand.append((not propia, CAUSA_BIT.index(k), k))
        if cand:
            return min(cand)[2]
    txt = a["pedido"][:1500] + "\n" + (prev["ultimo"] if prev else "")
    for nom, rx in CAUSA_TXT:
        if re.search(rx, txt):
            return nom
    return SIN_FALLA


def analizar(res, tandas, tmin, pct1):
    tmin_dt = _utc(tmin + "Z")
    pool = sorted(tandas_con_bitacora() | set(tandas))
    bit = {T: bitacora(T) for T in pool}
    t_bit0 = {T: min((r["t"] for r in rs), default=None) for T, rs in bit.items()}
    avisos = sorted(r["t"] for rs in bit.values() for r in rs if r["evento"] == "AVISO")

    def antes_bit(s):
        """Paso anterior a la 1.ª fila de la bitácora de TODAS sus tandas (H70: Leandro/Cola Flow, sin bitácora)."""
        t = _utc(s["ts"])
        return bool(s["tandas"]) and all(t_bit0.get(T) and t < t_bit0[T] for T in s["tandas"])
    # fallas anotadas por etiqueta (para la causa de un reenvío) y las que tocan a toda la tanda
    fallas, fallas_T = {}, {}
    for T, rs in bit.items():
        for r in rs:
            if r["evento"] in ("ERROR", "AVISO", "NOTA"):
                k = tipo_evento(r["evento"], r["detalle"])
                if not k:
                    continue
                det = r["detalle"] or ""
                refs = re.findall(r"(ad\d+)\s+((?:img|[bB])\d+[a-z]?)", det)
                if r.get("pieza") and r.get("bloque"):
                    refs.append((r["pieza"], r["bloque"]))
                if not refs:          # «B7-video falló…», «B9, B16/B17 …» sin la pieza → vale para cualquier pieza
                    refs = [("*", b) for b in re.findall(r"(?<![\w-])((?:img|B)\d+[a-z]?)(?![\w])", det)]
                for pieza, b in refs:
                    fallas.setdefault((T, pieza, clave_falla(b)), []).append((r["t"], k))
                if not refs and k in TANDA_ENTERA:
                    fallas_T.setdefault(T, []).append((r["t"], k))

    coord = [a for a in res if a["tipo"] == "coordinador"]
    flow = [a for a in res if a["tipo"] != "coordinador" and a["forzada"] == "FLOW"]
    for a in res:
        for s in a["pasos"]:
            s["asig"] = []          # [(categoría, tipo, peso)]

    # ── agentes de Flow: roles, ventanas ──
    anclas_glob = []
    for a in flow:
        a["n_peg"] = sum(1 for s in a["pasos"] for x in s["anclas"] if x[2] == "PEGAR")
        a["T"] = (a["t_fija"][0] if len(a["t_fija"]) == 1 else
                  (max(a["t_fija"], key=lambda t: sum(1 for s in a["pasos"] for x in s["anclas"] if x[0] == t))
                   if a["t_fija"] else "?"))
        a["pest"] = _pestana(a)
        a["t0"] = _utc(a["pasos"][0]["ts"])
        a["pre"] = bool(t_bit0.get(a["T"]) and a["t0"] < t_bit0[a["T"]])
        for i, s in enumerate(a["pasos"]):
            for k, x in enumerate(s["anclas"]):
                if x[2] == "PEGAR" and x[3]:
                    anclas_glob.append((_utc(s["ts"]), a["id"], i, k, x[0] or a["T"], x[3], norm(x[4])))
    anclas_glob.sort()
    vista, repetida = {}, {}
    for t, aid, i, k, T, pieza, b in anclas_glob:
        key = (T, pieza, b)
        if key in vista:
            t_prev, aid_prev = vista[key]
            ventana = (t_prev - timedelta(minutes=2), t + timedelta(minutes=1))
            fs = [f for q in ((T, pieza, clave_falla(b)), (T, "*", clave_falla(b))) for f in fallas.get(q, [])
                  if ventana[0] <= f[0] <= ventana[1]]
            ft = [f for f in fallas_T.get(T, []) if t_prev <= f[0] <= t] + [(x, "AVISO actividad inusual") for x in avisos
                                                                              if t_prev <= x <= t]
            if fs:
                causa = max(fs)[1]
            elif ft:
                causa = max(ft)[1]
            elif aid_prev == aid and (t - t_prev).total_seconds() <= 60:
                causa = "repegado (pegado fallido)"
            else:
                causa = "sin causa anotada"
            repetida[(aid, i, k)] = causa
        vista[key] = (t, aid)

    for a in flow:
        if not a["n_peg"] and EDITORISH.search(a["desc"] + " " + a["pedido"][:400]):
            a["rol"] = "ajeno (editor con etapa FLOW por su pedido)"
    gen = sorted([a for a in flow if "rol" not in a and not _es_descargas(a, a["n_peg"])], key=lambda a: a["t0"])
    vistos, prev_de = set(), {}
    for a in gen:
        key = (a["T"], a["pest"])
        if key not in vistos:
            a["rol"] = "base"
            vistos.add(key)
        else:
            c = causa_relevo(a, prev_de.get(key), avisos, bit.get(a["T"], []))
            a["rol"] = "encargo nuevo" if c == SIN_FALLA else "relevo · " + c
        prev_de[key] = a
    for a in flow:
        a.setdefault("rol", "descargas")

    ventanas = []
    for a in flow:
        P = a["pasos"]
        idx = [i for i, s in enumerate(P) if any(x[2] == "PEGAR" and x[3] for x in s["anclas"])]
        primero = idx[0] if idx else len(P)
        for i, s in enumerate(P):
            if s["etapa"] != "FLOW":
                s["asig"] = [("OTRAS", s["etapa"], 1.0)]
            elif antes_bit(s):
                s["asig"] = [("PRE", "pre-bitácora", 1.0)]
            elif a["rol"].startswith("ajeno"):
                s["asig"] = [("AJENO", "editor", 1.0)]
            elif a["rol"] == "descargas" or s["desc"]:
                s["asig"] = [("TROPIEZO", _prio(s["sen"]), 1.0)] if s["sen"] else [("DESC", "base", 1.0)]
            elif i < primero:
                if a["rol"] in ("base", "encargo nuevo"):
                    s["asig"] = [("ARRANQUE", "base", 1.0)]
                else:
                    s["asig"] = [("TROPIEZO", a["rol"], 1.0)]
        for j, i0 in enumerate(idx):
            i1 = idx[j + 1] if j + 1 < len(idx) else len(P)
            pasos = [i for i in range(i0, i1) if not P[i]["asig"]]
            labs = [(x[0] or a["T"], x[3], norm(x[4]), tipo_et(x[4]), repetida.get((a["id"], i0, k)))
                    for k, x in enumerate(P[i0]["anclas"]) if x[2] == "PEGAR" and x[3]]
            sen = set()
            for i in pasos:
                sen |= set(P[i]["sen"])
            ventanas.append({"a": a, "pasos": pasos, "labs": labs, "sen": sen, "ultima": j + 1 == len(idx), "ctx0": P[i0].get("ctx", 0),
                             "costo": sum(P[i]["eqm"] for i in pasos), "ts": P[i0]["ts"]})

    # ── medianas limpias por tipo (todas las tandas con bitácora) ──
    limpias = {k: [] for k in TIPOS}
    for w in ventanas:
        if _limpia(w):
            limpias[w["labs"][0][3]].append(w["costo"])
    med = {k: (statistics.median(v) if v else 0.0) for k, v in limpias.items()}
    n_trop = {k: 0 for k in TIPOS}

    for w in ventanas:
        a, P, C = w["a"], w["a"]["pasos"], w["costo"]
        if not w["pasos"]:
            continue
        rep = [x for x in w["labs"] if x[4]]
        nuevos = [x for x in w["labs"] if not x[4]]
        partes = []
        if rep and not nuevos:
            partes.append(("TROPIEZO", "reenvío · " + rep[0][4], C))
        else:
            e_rep = sum(med.get(x[3], 0.0) for x in rep)
            rp = min(C, e_rep)
            if rp:
                partes.append(("TROPIEZO", "reenvío · " + rep[0][4], rp))
            R = C - rp
            e_new = sum(med.get(x[3], 0.0) for x in nuevos)
            ty = nuevos[0][3] if len(nuevos) == 1 else "varias"
            if w["sen"]:
                ex = min(max(R - min(R, e_new), 0.0), costo_tropiezo(w, P))
                partes.append(("PROD", ty, R - ex))
                if ex > 0:
                    partes.append(("TROPIEZO", _prio(w["sen"]), ex))
                for x in nuevos:
                    if x[3] in n_trop:
                        n_trop[x[3]] += 1
            elif w["ultima"] and e_new:
                base = min(R, e_new)
                partes.append(("PROD", ty, base))
                if R - base > 0:
                    partes.append(("CIERRE", "base", R - base) if a["rol"] in ("base", "encargo nuevo")
                                  else ("TROPIEZO", a["rol"], R - base))
            else:
                partes.append(("PROD", ty, R))
        partes = [x for x in partes if x[2] > 0]
        w["partes"] = partes
        for i in w["pasos"]:
            P[i]["asig"] = [(c, t, v / C) for c, t, v in partes] if C else [("PROD", "varias", 1.0)]
        w["extra"] = sum(v for c, t, v in partes if c == "TROPIEZO")
    for a in flow:     # pasos sin ventana (agente sin PEGAR, después de la última ancla ya cubiertos)
        for s in a["pasos"]:
            if not s["asig"]:
                s["asig"] = ([("ARRANQUE", "base", 1.0)] if a["rol"] in ("base", "encargo nuevo")
                             else [("TROPIEZO", a["rol"], 1.0)])

    # ── coordinador: manejo de aviso / descargas / base ──
    relanzas = sorted(_utc(s["ts"]) for a in coord for s in a["pasos"] if s["relanza"])
    vent_aviso = []
    for x in avisos:
        fin = next((r for r in relanzas if r > x), x + timedelta(hours=6))
        vent_aviso.append((x, min(fin, x + timedelta(hours=6))))
    for a in res:
        if a["tipo"] == "coordinador" or a["forzada"] != "FLOW":
            for s in a["pasos"]:
                if s["asig"]:
                    continue
                if s["etapa"] == "FLOW":
                    t = _utc(s["ts"])
                    if antes_bit(s):
                        s["asig"] = [("PRE", "pre-bitácora", 1.0)]
                    elif any(x0 <= t <= x1 for x0, x1 in vent_aviso):
                        s["asig"] = [("TROPIEZO", "manejo de AVISO (coordinador)", 1.0)]
                    elif s["sen"] and a["tipo"] == "coordinador":
                        s["asig"] = [("TROPIEZO", _prio(s["sen"]), 1.0)]
                    elif s["desc"]:
                        s["asig"] = [("DESC", "coordinador", 1.0)]
                    else:
                        s["asig"] = [("COORD", "base", 1.0)]
                elif s["etapa"] == "SISTEMA":
                    s["asig"] = [("TROPIEZO", "SISTEMA: herramientas/reglas a mitad de tanda", 1.0)]
    # ── edición ──
    ed = editar_analisis(res, pool, tmin_dt)
    for a in res:
        for s in a["pasos"]:
            if not s["asig"]:
                s["asig"] = [("OTRAS", s["etapa"], 1.0)]

    # ── agregados por tanda (partes por tanda iguales a costo_total_renovada) ──
    tot = {}
    for a in res:
        for s in a["pasos"]:
            if not s["tandas"]:
                continue
            parte = s["eqm"] / len(s["tandas"])
            for T in s["tandas"]:
                x = tot.setdefault(T, {"etapas": {}, "cat": {}, "trop": {}, "flow_ag": {}})
                x["etapas"][s["etapa"]] = x["etapas"].get(s["etapa"], 0.0) + parte
                for c, ty, w in s["asig"]:
                    x["cat"][(c, ty)] = x["cat"].get((c, ty), 0.0) + parte * w
                    if c == "TROPIEZO":
                        x["trop"][ty] = x["trop"].get(ty, 0.0) + parte * w
                if a["tipo"] != "coordinador" and a["forzada"] == "FLOW":
                    x["flow_ag"][a["id"]] = x["flow_ag"].get(a["id"], 0.0) + parte

    # ── unidades: arranque/cierre base, descargas y coordinación por clip ──
    base_ag = []
    for a in flow:
        if a["rol"] in ("base", "encargo nuevo") and not a["pre"] and a["n_peg"]:
            base_ag.append(sum(s["eqm"] * w for s in a["pasos"] for c, ty, w in s["asig"] if c in ("ARRANQUE", "CIERRE")))
    u_arr = statistics.median(base_ag) if base_ag else 0.0
    dist = {}
    for t, aid, i, k, T, pieza, b in anclas_glob:
        dist.setdefault(T, set()).add((pieza, b))
    tasa_desc, tasa_coord = [], []
    for T in pool:
        x = tot.get(T)
        if not x:
            continue
        n_lab = len(dist.get(T, ()))
        n_desc = sum(1 for r in bit[T] if r["evento"] == "DESCARGA" and r["t"] >= tmin_dt)
        dsc = sum(v for (c, _t), v in x["cat"].items() if c == "DESC")
        crd = sum(v for (c, _t), v in x["cat"].items() if c == "COORD")
        if n_desc and dsc:
            tasa_desc.append(dsc / n_desc)
        if n_lab and crd:
            tasa_coord.append(crd / n_lab)
    u_desc = statistics.median(tasa_desc) if tasa_desc else 0.0
    u_coord = statistics.median(tasa_coord) if tasa_coord else 0.0
    unidades = {"med": med, "n": {k: len(v) for k, v in limpias.items()}, "n_trop": n_trop,
                "arranque": u_arr, "n_arranque": len(base_ag), "desc_video": u_desc, "n_desc": len(tasa_desc),
                "coord_clip": u_coord, "n_coord": len(tasa_coord), **ed["unidades"]}

    # ── por renovada: real, óptimo, tropiezos, variación ──
    out = {}
    for T in tandas:
        x = tot.get(T, {"etapas": {}, "cat": {}, "trop": {}, "flow_ag": {}})
        cnt = conteos(T, bit.get(T, []), tmin_dt)
        labs = {k: 0 for k in TIPOS}
        for pieza, b in dist.get(T, ()):
            ty = tipo_et(b)
            if ty in labs:
                labs[ty] += 1
        n_videos = labs["aroll"] * 2 + labs["broll"]
        pest = [a["id"] for a in flow if a["T"] == T and a["rol"] in ("base", "encargo nuevo") and a["n_peg"] and not a["pre"]]
        e = x["etapas"]
        real = sum(e.values())
        cat = x["cat"]
        pre = sum(v for (c, _t), v in cat.items() if c == "PRE")
        comp = {"envíos": sum(labs[k] * med[k] for k in TIPOS), "arranques": len(pest) * u_arr,
                "descargas": n_videos * u_desc, "coordinación": sum(labs.values()) * u_coord, "pre-bitácora": pre}
        opt_flow = sum(comp.values())
        edt = ed["tandas"].get(T, {"piezas": []})
        ed_trop = sum(v for k, v in x["trop"].items() if k.startswith("edición:"))
        opt_ed = e.get("EDICION", 0.0) - ed_trop          # base = lo de EDICION que no es rojo/corrección/relevo
        edt["n_piezas"] = len(piezas_editadas(T, tmin_dt) | {p["pieza"] for p in edt["piezas"]})
        resto = sum(v for k, v in e.items() if k in ("REFS", "DOCS", "ENTREGA", "OTRO"))
        trop = dict(sorted(x["trop"].items(), key=lambda kv: -kv[1]))
        opt = opt_flow + opt_ed + resto
        piezas_peg = {pz for pz, _b in dist.get(T, ())}
        out[T] = {"conteos": cnt, "etiquetas_agentes": labs, "videos": n_videos, "encargos": sorted(pest),
                  "piezas_flow": len(piezas_peg), "opt_comp": comp,
                  "real": real, "etapas": e, "flow_real": e.get("FLOW", 0.0), "flow_opt": opt_flow,
                  "ed_real": e.get("EDICION", 0.0), "ed_opt": opt_ed, "ed": edt, "sistema": e.get("SISTEMA", 0.0),
                  "resto": resto, "pre": pre, "opt": opt, "trop": trop, "trop_total": sum(trop.values()),
                  "variacion": real - opt - sum(trop.values()),
                  "cat": {f"{c}|{t}": v for (c, t), v in cat.items()},
                  "agentes": [_fila_agente(a, x["flow_ag"].get(a["id"], 0.0)) for a in sorted(flow, key=lambda a: a["t0"])
                              if a["T"] == T or T in a["t_fija"]]}
    # verificación: suma de partes de cada agente de Flow = su total
    dif = []
    for a in flow:
        tot_a = sum(s["eqm"] for s in a["pasos"])
        partes = sum(s["eqm"] * w for s in a["pasos"] for _c, _t, w in s["asig"])
        if tot_a:
            dif.append(abs(partes - tot_a) / tot_a)
    cobertura = {}
    for T in tandas:
        n_csv = sum(1 for r in bit.get(T, []) if r["evento"] == "PEGAR" and "agente" in (r["detalle"] or "") and r["t"] >= tmin_dt)
        n_tr = sum(1 for g in anclas_glob if g[4] == T)
        cobertura[T] = (n_tr, n_csv)
    ap = [len(o["encargos"]) / o["piezas_flow"] for o in out.values() if o["piezas_flow"]]
    unidades["encargos_pieza"] = statistics.median(ap) if ap else 0.0
    bp = [o["ed_opt"] / o["ed"]["n_piezas"] for o in out.values() if o["ed"].get("n_piezas")]
    unidades["ed_base_pieza"] = statistics.median(bp) if bp else 0.0
    unidades["n_ed_base"] = len(bp)
    tipo = renovada_tipo(out, unidades, pool, bit)
    verif = {"max_dif_agente": max(dif) if dif else 0.0, "n_agentes_flow": len(flow), "cobertura_pegar": cobertura}
    return out, unidades, tipo, verif, ventanas


def _prio(sen):
    sen = list(sen)
    for k in PRIORIDAD:
        if k in sen:
            return k
    return sen[0] if sen else "otro"


def _fila_agente(a, costo):
    return {"id": a["id"], "desc": a["desc"][:60], "pestana": a["pest"], "rol": a["rol"], "pegar": a["n_peg"],
            "desde": a["pasos"][0]["ts"], "eqm": costo, "pre": a["pre"]}


def editar_analisis(res, pool, tmin_dt):
    """Edición: asigna cada paso de editor/corrección/coordinador-EDICION y devuelve bases por pieza."""
    eds = [a for a in res if a["tipo"] != "coordinador" and a["forzada"] == "EDICION"]
    grupos = {}
    for a in eds:
        T = a["t_fija"][0] if len(a["t_fija"]) == 1 else None
        m = re.search(r"\bad(\d+)\b", (a["tarea"][1] or "") + " " + a["desc"] + " " + a["pedido"][:300], re.I)
        pieza = f"ad{m.group(1)}" if m else None
        a["T"], a["pieza"] = T, pieza
        a["correccion"] = ((a["tarea"][0] or "").upper() == "CORRECCION"
                           or bool(re.search(r"(?i)\b(fix|correg|corrig|correc|arregl|parche)", a["desc"] + " " + a["pedido"][:200])))
        a["t0"] = _utc(a["pasos"][0]["ts"])
        if T and pieza:
            grupos.setdefault((T, pieza), []).append(a)
    cie = {T: cierres(T) for T in pool}
    piezas, tandas = [], {}
    for (T, pieza), ags in grupos.items():
        ags.sort(key=lambda a: a["t0"])
        rojos = []
        cs = cie.get(T, {}).get(pieza, [])
        abierto = None
        for fin, rc in cs:
            if rc and abierto is None:
                abierto = fin
            elif not rc and abierto is not None:
                rojos.append((abierto, fin))
                abierto = None
        if abierto is not None:
            rojos.append((abierto, abierto + timedelta(hours=12)))
        principal = None
        costo = {"base": 0.0, "rojo": 0.0, "corr": 0.0, "relevo": 0.0}
        for a in ags:
            if a["correccion"]:
                rol = "corr"
            elif principal is None:
                principal, rol = a, "base"
            else:
                rol = "relevo"
            ya_edita = rol != "relevo"
            for s in a["pasos"]:
                if s["etapa"] != "EDICION":
                    continue
                if "editar.py" in s["cmd"]:
                    ya_edita = True
                t = _utc(s["ts"])
                if rol == "corr":
                    k, ty = "corr", "edición: corrección"
                elif not ya_edita:
                    k, ty = "relevo", "edición: relevo de editor"
                elif any(x0 <= t <= x1 for x0, x1 in rojos):
                    k, ty = "rojo", "edición: rojo del cierre"
                else:
                    k, ty = "base", None
                s["asig"] = [("ED", "editor", 1.0)] if ty is None else [("TROPIEZO", ty, 1.0)]
                costo[k] += s["eqm"]
        dur, _ = timeline(T, pieza)
        verde1 = bool(cs) and cs[0][1] == 0
        limpio = verde1 and len(ags) == 1 and not ags[0]["correccion"] and ags[0]["t0"] >= tmin_dt
        piezas.append({"T": T, "pieza": pieza, "dur": dur, "verde_1er_cierre": verde1, "editores": len(ags),
                       "limpia": limpio, "rojos_cierre": sum(1 for _f, rc in cs if rc), "cierres": len(cs), **costo})
        tt = tandas.setdefault(T, {"n_piezas": 0, "piezas": []})
        tt["n_piezas"] += 1
        tt["piezas"].append(piezas[-1])
    # coordinador y otros agentes en EDICION
    coord_base = {}
    for a in res:
        if a["forzada"] == "EDICION" and a["tipo"] != "coordinador":
            continue
        for s in a["pasos"]:
            if s["asig"] or s["etapa"] != "EDICION":
                continue
            if a["tipo"] == "coordinador" and ROJO_KW.search(s["cmd"]):
                s["asig"] = [("TROPIEZO", "edición: coordinador sobre rojos", 1.0)]
            else:
                s["asig"] = [("ED", "coordinador" if a["tipo"] == "coordinador" else "otros agentes", 1.0)]
                for T in s["tandas"]:
                    coord_base[T] = coord_base.get(T, 0.0) + s["eqm"] / len(s["tandas"])
    lim = [p for p in piezas if p["limpia"]]
    ed_pieza = statistics.median([p["base"] for p in lim]) if lim else 0.0
    ed_seg = statistics.median([p["base"] / p["dur"] for p in lim if p["dur"]]) if any(p["dur"] for p in lim) else 0.0
    cp = [coord_base[T] / v["n_piezas"] for T, v in tandas.items() if v["n_piezas"] and coord_base.get(T)]
    return {"tandas": tandas, "unidades": {"ed_pieza": ed_pieza, "ed_seg": ed_seg, "n_ed": len(lim),
                                           "ed_coord_pieza": statistics.median(cp) if cp else 0.0, "n_ed_coord": len(cp)}}


def renovada_tipo(out, u, pool, bit):
    """7 piezas con los clips promedio por pieza que pedían los docs (todas las tandas con doc)."""
    tot, n = {k: 0 for k in TIPOS}, 0
    for T in pool:
        for pieza, labs in necesarios(T).items():
            n += 1
            for ty in labs.values():
                if ty in tot:
                    tot[ty] += 1
    prom = {k: (tot[k] / n if n else 0.0) for k in TIPOS}
    P = 7
    labs = {k: prom[k] * P for k in TIPOS}
    videos = labs["aroll"] * 2 + labs["broll"]
    flow = (sum(labs[k] * u["med"][k] for k in TIPOS) + P * u["encargos_pieza"] * u["arranque"] + videos * u["desc_video"]
            + sum(labs.values()) * u["coord_clip"])
    ed = P * u["ed_base_pieza"]
    try:
        j = json.loads((COSTOS / "costo-total-renovadas.json").read_text(encoding="utf-8"))
        resto = statistics.median([sum(v["etapas"][e]["eqm"] for e in ("REFS", "DOCS", "ENTREGA", "OTRO")) for v in j.values()])
        fuente = "mediana de costo-total-renovadas.json (renovada entera)"
    except Exception:
        resto = statistics.median([o["resto"] for o in out.values()]) if out else 0.0
        fuente = "mediana de estas tandas desde --desde-paso"
    return {"piezas_doc": n, "prom_pieza": prom, "etiquetas": labs, "clips": {k: labs[k] * MULT[k] for k in TIPOS},
            "flow": flow, "edicion": ed, "resto": resto, "resto_fuente": fuente, "total": flow + ed + resto}


# ───────────────────────────── salida ─────────────────────────────
def _p(v, pct1):
    return f"{v / pct1:.2f} %"


def _m(v):
    return f"{v / 1e6:.1f} M"


def mensajes_md(ventanas, T, pct1):
    """Renglones del informe: mensajes por envío de la tanda contra todas las tandas y la meta del BRIEF (12-11)."""
    m, todo = mensajes_por_envio(ventanas, T), mensajes_por_envio(ventanas)
    if not m:
        return []
    L = ["", "**Mensajes por envío** (MEDIDO; envíos limpios. Cada mensaje relee todo el contexto del agente: costo de un "
         "envío = mensajes × contexto. Meta BRIEF-FLOW-COMUN 12-11: a-roll 2 · b-roll 3)", "",
         "| tipo | mensajes (mediana) | costo por envío | envíos | dentro de la meta | todas las tandas |", "|---|---|---|---|---|---|"]
    for k in TIPOS:
        if k not in m:
            continue
        n, c, cnt, ok = m[k]
        tm = todo[k]
        meta = f"meta {META_MSG[k]}: {ok}/{cnt}" if k in META_MSG else "sin meta"
        L.append(f"| {NOMBRE[k]} | {n:g} | {c / 1e3:.0f} k | {cnt} | {meta} | "
                 f"{tm[0]:g} msgs · {tm[1] / 1e3:.0f} k · {tm[2]} envíos |")
    g, gt = crecimiento_por_envio(ventanas, T), crecimiento_por_envio(ventanas)
    if g[1]:
        L += ["", f"Contexto que suma cada envío (MEDIDO, mediana de {g[1]} saltos por agente): **{g[0] / 1e3:.1f} k** · "
                  f"todas las tandas {gt[0] / 1e3:.1f} k · objetivo ~3 k (ESTIMADO 12-11: zoom en vez de captura, BRIEF punto 7)"]
    return L


def informe(T, r, u, tipo, pct1, ventanas=None, detalle=0):
    L = [f"### {T} — clips y tropiezos (pasos desde {DESDE_PASO}; 1 % semanal ≈ {pct1 / 1e6:.0f} M EQ, ESTIMADO)", ""]
    c = r["conteos"]
    nec = {k: sum(x["nec"][k] for x in c.values()) for k in TIPOS}
    peg = {k: sum(x["peg"][k] for x in c.values()) for k in TIPOS}
    dst = {k: sum(x["dist"][k] for x in c.values()) for k in TIPOS}
    L += ["**Clips (CERTERO: conteo de doc + bitácora + disco)**", "",
          "| | " + " | ".join(NOMBRE[k] for k in TIPOS) + " | total clips |", "|---|---|---|---|---|"]

    def fila(nom, d, mult=True):
        cl = sum(d[k] * (MULT[k] if mult else 1) for k in TIPOS)
        return f"| {nom} | " + " | ".join(f"{d[k]} → {d[k] * MULT[k]}" if mult else str(d[k]) for k in TIPOS) + f" | {cl} |"
    L.append(fila("necesarios (doc: envíos → clips)", nec))
    L.append(fila("pegados (PEGAR → clips)", peg))
    L.append(fila("etiquetas distintas pegadas", dst))
    L.append(fila("reenvíos (PEGAR − distintas)", {k: peg[k] - dst[k] for k in TIPOS}, mult=False))
    clips_nec = sum(nec[k] * MULT[k] for k in TIPOS)
    clips_peg = sum(peg[k] * MULT[k] for k in TIPOS)
    clips_dst = sum(dst[k] * MULT[k] for k in TIPOS)
    lis = sum(x["listo"] for x in c.values())
    des = sum(x["desc"] for x in c.values())
    mp4 = sum(x["mp4"] for x in c.values())
    usa = sum(x["usados"] or 0 for x in c.values())
    L += ["", f"LISTO {lis} · DESCARGA {des} · mp4 en bajadas {mp4} · a-roll usado (takes del timeline) {usa} · "
              + (f"desperdicio pegados/distintas = {clips_peg / clips_dst:.2f}× · " if clips_dst else "")
              + (f"pegados/necesarios = {clips_peg / clips_nec:.2f}× · distintas/necesarios = {clips_dst / clips_nec:.0%} "
                 "(< 100 % = parte se generó antes de la bitácora o sigue en curso)" if clips_nec else ""), ""]
    L += ["**Costo (tokens MEDIDOS; % semanal DEDUCIDO)**", "", "| concepto | real | óptimo | tropiezo | dato |", "|---|---|---|---|---|"]
    L.append(f"| FLOW | {_p(r['flow_real'], pct1)} | {_p(r['flow_opt'], pct1)} | | MEDIDO |")
    oc, ea = r["opt_comp"], r["etiquetas_agentes"]
    L.append(f"| ↳ óptimo FLOW = envíos ({ea['aroll']} a-roll · {ea['broll']} b-roll · {ea['imagen']} imagen × mediana) {_p(oc['envíos'], pct1)} "
             f"+ arranques ({len(r['encargos'])} encargos) {_p(oc['arranques'], pct1)} + descargas ({r['videos']} videos) {_p(oc['descargas'], pct1)} "
             f"+ coordinación {_p(oc['coordinación'], pct1)} + pre-bitácora {_p(oc['pre-bitácora'], pct1)} | | | | DEDUCIDO (medianas × conteos) |")
    L.append(f"| EDICION | {_p(r['ed_real'], pct1)} | {_p(r['ed_opt'], pct1)} | | MEDIDO |")
    L.append(f"| SISTEMA (a mitad de tanda) | {_p(r['sistema'], pct1)} | 0 | {_p(r['sistema'], pct1)} | MEDIDO |")
    L.append(f"| REFS·DOCS·ENTREGA·OTRO | {_p(r['resto'], pct1)} | {_p(r['resto'], pct1)} | | MEDIDO (tal cual) |")
    for ty, v in r["trop"].items():
        if ty.startswith("SISTEMA"):
            continue
        dato = "DEDUCIDO (palabra/herencia)" if ty.startswith(("relevo", "reenvío", "edición: coord")) else \
            f"MEDIDO · causa {DATO.get(ty, 'DEDUCIDA')}"
        L.append(f"| ↳ {ty} | | | {_p(v, pct1)} | {dato} |")
    L.append(f"| variación (no asignable) | | | {_p(r['variacion'], pct1)} | resto: real − óptimo − tropiezos |")
    L.append(f"| **TOTAL** | **{_p(r['real'], pct1)}** ({_m(r['real'])}) | **{_p(r['opt'], pct1)}** ({_m(r['opt'])}) | "
             f"**{_p(r['trop_total'], pct1)}** | |")
    if r["pre"]:
        L.append(f"\n⚠ {_p(r['pre'], pct1)} de FLOW es PRE-BITÁCORA (antes de la 1.ª fila): entra tal cual en real y óptimo.")
    if ventanas:
        L += mensajes_md(ventanas, T, pct1)
    e = r["ed"]
    if e.get("piezas"):
        L += ["", "**Edición por pieza** (MEDIDO; rojo = pasos entre un cierre rojo y el verde)", "",
              "| pieza | seg | editores | verde 1.er cierre | cierres rojos | base | rojo | corrección | relevo |", "|---|---|---|---|---|---|---|---|---|"]
        for p in sorted(e["piezas"], key=lambda p: p["pieza"]):
            L.append(f"| {p['pieza']} | {p['dur']:.0f} | {p['editores']} | {('sí' if p['verde_1er_cierre'] else 'no') if p.get('cierres') else '— (sin cierre)'} | {p['rojos_cierre']} | "
                     f"{_p(p['base'], pct1)} | {_p(p['rojo'], pct1)} | {_p(p['corr'], pct1)} | {_p(p['relevo'], pct1)} |")
    if detalle:
        L += ["", "**Piezas (CERTERO)**", "", "| pieza | necesarios a/b/i | pegados a/b/i | distintas a/b/i | LISTO | DESCARGA | mp4 | a-roll usado |",
              "|---|---|---|---|---|---|---|---|"]
        for pz, x in c.items():
            f3 = lambda d: "/".join(str(d[k]) for k in TIPOS)  # noqa: E731
            L.append(f"| {pz} | {f3(x['nec'])} | {f3(x['peg'])} | {f3(x['dist'])} | {x['listo']} | {x['desc']} | {x['mp4']} | {x['usados'] if x['usados'] is not None else '—'} |")
        L += ["", "**Agentes de Flow**", "", "| agente | pestaña | rol | PEGAR | costo | |", "|---|---|---|---|---|---|"]
        for a in r["agentes"]:
            L.append(f"| {a['id']} {a['desc'][:40]} | {a['pestana']} | {a['rol']} | {a['pegar']} | {_p(a['eqm'], pct1)} | {'pre-bitácora' if a['pre'] else ''} |")
        if ventanas:
            ws = sorted([w for w in ventanas if w.get("extra") and (w["labs"] and w["labs"][0][0] == T)], key=lambda w: -w["extra"])[:detalle]
            if ws:
                L += ["", f"**Las {len(ws)} ventanas con más extra**", "", "| hora (UTC) | agente | etiqueta | costo | extra | tipo |", "|---|---|---|---|---|---|"]
                for w in ws:
                    lab = ", ".join(f"{x[1]} {x[2]}" for x in w["labs"])
                    ty = "; ".join(t for c_, t, v in w["partes"] if c_ == "TROPIEZO")
                    L.append(f"| {w['ts'][5:19]} | {w['a']['id']} | {lab} | {_p(w['costo'], pct1)} | {_p(w['extra'], pct1)} | {ty} |")
    return "\n".join(L) + "\n"


def unidades_md(u, tipo, pct1):
    L = ["**Costo óptimo por unidad** (mediana de ventanas limpias; MEDIDO, todas las tandas con bitácora)", "",
         "| unidad | mediana | % semanal | n limpias | n con tropiezo |", "|---|---|---|---|---|"]
    for k in TIPOS:
        L.append(f"| envío de {NOMBRE[k]} (×{MULT[k]}) | {u['med'][k] / 1e3:.0f} k | {u['med'][k] / pct1:.3f} % | {u['n'][k]} | {u['n_trop'][k]} |")
    L.append(f"| arranque + cierre de un agente de Flow (por encargo) | {u['arranque'] / 1e3:.0f} k | {u['arranque'] / pct1:.3f} % | {u['n_arranque']} agentes | |")
    L.append(f"| encargos (agentes sin falla) por pieza | {u['encargos_pieza']:.2f} | | (mediana de tandas) | |")
    L.append(f"| descarga por video | {u['desc_video'] / 1e3:.0f} k | {u['desc_video'] / pct1:.3f} % | {u['n_desc']} tandas | |")
    L.append(f"| coordinación FLOW por etiqueta | {u['coord_clip'] / 1e3:.0f} k | {u['coord_clip'] / pct1:.3f} % | {u['n_coord']} tandas | |")
    L.append(f"| EDICION base por pieza editada (editor + coordinador, sin rojos/correcciones/relevos) | {u['ed_base_pieza'] / 1e6:.2f} M | "
             f"{u['ed_base_pieza'] / pct1:.2f} % | {u['n_ed_base']} tandas | |")
    L.append(f"| sólo el editor, piezas verdes al 1.er cierre | {u['ed_pieza'] / 1e6:.2f} M | {u['ed_pieza'] / pct1:.2f} % | {u['n_ed']} piezas | |")
    L.append(f"| editor por segundo de video | {u['ed_seg'] / 1e3:.0f} k | {u['ed_seg'] / pct1:.3f} % | {u['n_ed']} piezas | |")
    L.append(f"| coordinador EDICION por pieza | {u['ed_coord_pieza'] / 1e6:.2f} M | {u['ed_coord_pieza'] / pct1:.2f} % | {u['n_ed_coord']} tandas | |")
    t = tipo
    L += ["", f"**Renovada tipo (7 piezas; clips promedio por pieza de {t['piezas_doc']} piezas con doc: "
              + " · ".join(f"{t['prom_pieza'][k]:.1f} {NOMBRE[k]}" for k in TIPOS) + ")**", "",
          "| | FLOW | EDICION | REFS·DOCS·ENTREGA·OTRO | **TOTAL óptimo** |", "|---|---|---|---|---|",
          f"| renovada tipo | {_p(t['flow'], pct1)} | {_p(t['edicion'], pct1)} | {_p(t['resto'], pct1)} | **{_p(t['total'], pct1)}** ({_m(t['total'])}) |",
          "", f"(REFS·DOCS·ENTREGA·OTRO = {t['resto_fuente']}; clips: "
              + " · ".join(f"{t['clips'][k]:.0f} {NOMBRE[k]}" for k in TIPOS) + ")"]
    return "\n".join(L) + "\n"


def medir(tandas, desde_paso=DESDE_PASO, workers=3):
    pct1 = _pct1()
    pool = sorted(tandas_con_bitacora() | set(tandas))
    res, n, tmin = escanear(desde_paso, workers, set(pool))
    out, u, tipo, verif, ventanas = analizar(res, pool, tmin, pct1)     # unidades sobre todo el pool
    verif["cobertura_pegar"] = {T: x for T, x in verif["cobertura_pegar"].items() if T in tandas}
    return out, u, tipo, verif, ventanas, n, pct1


def _pct1():
    try:
        return float(json.loads((COSTOS / "vara-procesos.json").read_text(encoding="utf-8"))["plan_1pct_eq"])
    except Exception:
        return 14e6


def secciones_md(tandas, workers=3):
    """Para `costo_total_renovada.py --guardar`: {T: «## Clips y tropiezos …»}."""
    tandas = [ctr._canon(t.split("-")[0]) for t in tandas]
    out, u, tipo, verif, ventanas, n, pct1 = medir(tandas, DESDE_PASO, workers)
    um = unidades_md(u, tipo, pct1)
    return {T: "\n## Clips y tropiezos (`costo_clips_tropiezos.py`)\n\n" + informe(T, out[T], u, tipo, pct1, ventanas) + "\n" + um
            for T in tandas if T in out}


def main():
    global DESDE_PASO
    ap = argparse.ArgumentParser()
    ap.add_argument("tandas", nargs="+")
    ap.add_argument("--guardar", action="store_true")
    ap.add_argument("--detalle", type=int, default=0, help="por pieza, agentes de Flow y las N ventanas con más extra")
    ap.add_argument("--desde-paso", default=DESDE_PASO)
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    DESDE_PASO = a.desde_paso
    t0 = time.time()
    tandas = [ctr._canon(t.split("-")[0]) for t in a.tandas]
    out, u, tipo, verif, ventanas, n, pct1 = medir(tandas, a.desde_paso, min(a.workers, 3))
    print("| renovada | clips nec. | clips distintos | clips pegados | desperdicio (peg./dist.) | REAL | ÓPTIMO | tropiezos | variación | FLOW real→ópt | EDICION real→ópt | SISTEMA |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for T in tandas:
        r = out[T]
        c = r["conteos"]
        cn = sum(x["nec"][k] * MULT[k] for x in c.values() for k in TIPOS)
        cp = sum(x["peg"][k] * MULT[k] for x in c.values() for k in TIPOS)
        cd = sum(x["dist"][k] * MULT[k] for x in c.values() for k in TIPOS)
        print(f"| {T} | {cn} | {cd} | {cp} | {cp / cd if cd else 0:.2f}× | {_p(r['real'], pct1)} | {_p(r['opt'], pct1)} | {_p(r['trop_total'], pct1)} | "
              f"{_p(r['variacion'], pct1)} | {_p(r['flow_real'], pct1)}→{_p(r['flow_opt'], pct1)} | {_p(r['ed_real'], pct1)}→{_p(r['ed_opt'], pct1)} | {_p(r['sistema'], pct1)} |")
    t = tipo
    print(f"| **tipo (7 p.)** | {sum(t['clips'].values()):.0f} | | | | | **{_p(t['total'], pct1)}** | | | →{_p(t['flow'], pct1)} | →{_p(t['edicion'], pct1)} | 0 |")
    print()
    print(unidades_md(u, tipo, pct1))
    for T in tandas:
        print(informe(T, out[T], u, tipo, pct1, ventanas, a.detalle))
    cob = " · ".join(f"{T} {x[0]}/{x[1]}" for T, x in verif["cobertura_pegar"].items())
    print(f"verificación: {verif['n_agentes_flow']} agentes de Flow · máx. diferencia partes vs total {verif['max_dif_agente'] * 100:.3f} % · "
          f"PEGAR hallados en transcripciones / filas «agente» de la bitácora: {cob}")
    print(f"({n} transcripciones leídas · {time.time() - t0:.0f} s · 0 tokens)")
    if a.guardar:
        um = unidades_md(u, tipo, pct1)
        j = COSTOS / "clips-tropiezos.json"
        try:
            base = json.loads(j.read_text(encoding="utf-8"))
        except Exception:
            base = {}
        for T in tandas:
            (COSTOS / f"{T}-clips-tropiezos.md").write_text(
                f"# {T} — clips y tropiezos\n\nMedido {datetime.now():%Y-%m-%d %H:%M} con `scripts/analisis/costo_clips_tropiezos.py`.\n\n"
                + informe(T, out[T], u, tipo, pct1, ventanas, max(a.detalle, 10)) + "\n" + um, encoding="utf-8")
            r = dict(out[T])
            base[T] = {**r, "medido": datetime.now().isoformat(timespec="minutes")}
        base["_unidades"] = {**u, "medido": datetime.now().isoformat(timespec="minutes")}
        base["_renovada_tipo"] = tipo
        j.write_text(json.dumps(base, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
        print(f"guardado: {j} + <T>-clips-tropiezos.md")


if __name__ == "__main__":
    main()
