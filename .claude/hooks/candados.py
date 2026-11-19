# -*- coding: utf-8 -*-
"""CANDADOS de gasto (28-10, Leandro aprobó tras la noche NON-STOP H67/H68 = 30 % del plan semanal;
auditoría `analisis/_costos/AUDITORIA-TOKENS-NOCHE-H67-H68-2810.md`, diseño en
`Downloads/AUDITORIA-TOKENS-2026-10-28/5-vara-y-medidor.md` §2.6).

Recordatorio automático PreToolUse, matcher `Workflow|SendMessage|Agent`. Rechaza (permissionDecision: deny) SÓLO
con un match seguro; ante cualquier duda o error deja pasar (fail-open):
  1. Workflow cuyo script (campo `script` o el archivo de `scriptPath`) le pide a un agent() `model` Opus o
     `agentType` herramienta-max: adentro de un Workflow corre en SONNET igual (env
     CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL; 13 M tirados el 28-10). Se lee el JS con un tokenizador (strings,
     templates, comentarios): «opus» dentro del texto de un prompt NO cuenta, sólo como valor de `model:`.
  2. SendMessage a un id que es agente de WORKFLOW (existe `<sesión>/subagents/workflows/*/agent-<id>.jsonl`):
     levanta una COPIA y quedan 2 editores en la misma pieza (3 veces el 28-10, 11,5 M).
  3. Con NON-STOP prendido (`scripts/sistema/nonstop.py`): Workflows de revisión / refutación / verificación
     (por el `name` del meta, las etiquetas de sus agentes, el archivo o un `[TAREA: ANALISIS · … verificación]`).
  4. Chat RELEVADO (NON-STOP, `scripts/sistema/relevo_chat.py`): el coordinador viejo ya no lanza Agent/Workflow/
     SendMessage; sigue la sesión nueva.
  5. SESIÓN CORTA (18-11, Leandro «si a todo»; H77: el coordinador gastó 18,0 M eq contra 6,3 M de los editores, en UNA
     sesión larga mezclada con Flow, Cola Flow y XC). LANZAR `[TAREA: EDICION|CORRECCION · …]` (Agent, o un Workflow
     que lo lanza) desde una sesión SUCIA:
       a) contexto +60 k sobre su PISO (el 1.er paso ya trae ~70 k de sistema; tope del piso 90 k) o ya COMPACTADA
          (`control_contexto.actualizar`, sin reimplementar la cuenta), o
       b) ya trabajó OTRA tanda o tema: ≥ 3 pedidos/pasos que nombran otra tanda o Flow / Cola Flow / HERRAMIENTA / XC /
          FOUNDER… sin nombrar la tanda que se lanza (`scripts/comun/tema_sesion.huella`, el mismo regex del costo)
     → RELEVO: `cola_actualizar.py <T> --crear` arma la cola, se abre una pestaña NUEVA con su 1.ª línea precargada
     (`relevo_chat.abrir_pestana`, el mecanismo de `chat_inactivo.py`; una vez cada 10 min) y el lanzamiento se rechaza
     acá. Si no se puede: deny «sesión nueva: <ruta de _SIGUIENTE-SESION.md> — una tanda por sesión (18-11)».
     QUÉ lanza: `tema_sesion.tareas_edicion` (el 1.er rótulo de los 3000 car. del prompt; antes 300, ver IMPREVISTOS 18-11).
     NO cuentan: SendMessage (reanudar un editor vivo), subagentes, el 2.º editor de la misma tanda en sesión limpia.
     Apagar sólo éste: SESION_CORTA_OFF=1. Test: `scripts/verificar/test_sesion_corta.py`.
Cada rechazo queda en `~/.claude/control_contexto/candados.jsonl`.

Apagar: sacar la entrada `candados.py` de `PreToolUse` en `.claude/settings.json` (o CANDADOS_OFF=1 en el entorno).
Probar a mano: `python .claude/hooks/candados.py --probar <archivo.js>` (dice si el script se rechazaría).
"""
import datetime as _dt
import glob
import importlib.util
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DIR_ESTADO = Path(os.environ.get("CANDADOS_DIR") or os.path.expanduser("~/.claude/control_contexto"))

MSG_OPUS = ("⛔ CANDADO: este Workflow pide un agente Opus / `herramienta-max` ({donde}). Dentro de un Workflow corre en "
            "SONNET (env CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL={env}; medido 28-10: 13 M tirados). Lanzá ese trabajo con "
            "`Agent` directo (`model: \"opus\"`, subagent_type herramienta-max) y dejá en el Workflow sólo trabajo Sonnet.")
MSG_SEND = ("⛔ CANDADO: «{to}» es un agente de un WORKFLOW. SendMessage no le llega a él: levanta una COPIA nueva que "
            "edita la MISMA pieza (pasó 3 veces el 28-10). Escribí la decisión al disco (`edit/_DECISIONES.md`) y esperá "
            "a que el workflow termine, o lanzá un `Agent` directo, y marcá lo de ese agente como PARCIAL.")
MSG_NONSTOP = ("⛔ NON-STOP: sin workflows ni fases de revisión/refutación/verificación ({donde}; H68 gastó 100 M en eso). "
               "Sacá esos agentes del script: verifica el cierre (gates: `estado_reno.py`, `qa_reno.py`). Si queda un "
               "rojo que los gates no resuelven: UN `Agent` directo (`model: \"opus\"`) o la decisión escrita al disco. "
               "Apagar NON-STOP: `python scripts/sistema/nonstop.py off`.")
MSG_RELEVO = ("⛔ Este chat ya se RELEVÓ ({cuando}): la tanda sigue en la sesión {nuevo} («{nombre}»). No lances nada "
              "más desde acá: respondé UNA línea «relevado → {nuevo}» y terminá.")
MSG_SESION_NUEVA = "⛔ sesión nueva: {ruta} — una tanda por sesión (18-11). Esta sesión está sucia: {motivo}."
MSG_SESION_RELEVO = ("⛔ SESIÓN CORTA: esta sesión está sucia ({motivo}). {donde} una pestaña NUEVA de Claude Code con «{prompt}» "
                     "precargado: «{tag}» se lanza desde ahí. Acá no lances más editores: si lo que ibas a lanzar no está "
                     "en la cola, anotalo como fila PENDIENTE y cerrá con UNA línea «relevado → chat nuevo». "
                     "sesión nueva: {ruta} — una tanda por sesión (18-11).")
SC_CRECE = 60_000           # contexto que puede crecer una sesión sobre su piso antes de lanzar otro editor
SC_PISO_TOPE = 90_000       # el piso (1.er paso, ~70 k) nunca se toma por encima de esto
SC_EVENTOS = 3              # pedidos/pasos sobre OTRA tanda o tema que la ensucian (1-2 = mención pasajera)
SC_REABRIR_MIN = 10         # una pestaña de relevo por sesión cada 10 min (como chat_inactivo.REABRIR_MIN)
COLA_ACT = REPO / "scripts" / "estado" / "cola_actualizar.py"

RE_REVISION = re.compile(r"(?<![a-záéíóúñ])(revisar|revisor|revisores|revision-adversarial|refutar|refutador|refutacion|"
                         r"refutación|verificar|verificador|verificacion|verificación|critico|crítico|criticos|auditar|"
                         r"auditor|review|reviewer|reviewers|verify|verifier|refute|refuter|critic|critique|adversarial)"
                         r"(?![a-záéíóúñ])", re.I)
RE_TAREA = re.compile(r"\[TAREA:\s*([A-ZÁÉÍÓÚÑ_]+)\s*[·\-]\s*([^\]]*?)\s*\]")
CLAVES_TIPO = {"agentType", "agent_type", "subagent_type", "subagentType"}
CLAVES_ETIQUETA = {"label", "phase", "title", "name"}


# ── tokenizador JS mínimo ───────────────────────────────────────────────────────────────────────
_PUNCT_ANTES_REGEX = set("(,=:[!&|?{};+-*%<>~^")
_KW_ANTES_REGEX = {"return", "typeof", "case", "do", "else", "in", "of", "new", "delete", "void", "throw", "yield", "await"}


def tokens(js):
    """[(tipo, valor)] con tipo en str/id/num/p. Los templates `…${expr}…` dan un str con el texto literal y,
    además, los tokens de cada ${expr}. Comentarios fuera. Lanza ValueError si algo no cierra."""
    out = []
    i, n = 0, len(js)

    def ultimo_significativo():
        return out[-1] if out else ("p", ";")

    while i < n:
        c = js[i]
        if c in " \t\r\n﻿":
            i += 1
        elif js.startswith("//", i):
            j = js.find("\n", i)
            i = n if j < 0 else j
        elif js.startswith("/*", i):
            j = js.find("*/", i + 2)
            if j < 0:
                raise ValueError("comentario sin cerrar")
            i = j + 2
        elif c in "'\"":
            j, buf = i + 1, []
            while j < n and js[j] != c:
                if js[j] == "\\":
                    buf.append(js[j:j + 2])
                    j += 2
                    continue
                if js[j] == "\n":
                    raise ValueError("string sin cerrar")
                buf.append(js[j])
                j += 1
            if j >= n:
                raise ValueError("string sin cerrar")
            out.append(("str", "".join(buf)))
            i = j + 1
        elif c == "`":
            i = _template(js, i, out)
        elif c == "/":
            t, v = ultimo_significativo()
            if (t == "p" and v in _PUNCT_ANTES_REGEX) or (t == "id" and v in _KW_ANTES_REGEX):
                j, en_clase = i + 1, False
                while j < n:
                    ch = js[j]
                    if ch == "\\":
                        j += 2
                        continue
                    if ch == "[":
                        en_clase = True
                    elif ch == "]":
                        en_clase = False
                    elif ch == "/" and not en_clase:
                        break
                    elif ch == "\n":
                        raise ValueError("regex sin cerrar")
                    j += 1
                j += 1
                while j < n and (js[j].isalnum()):
                    j += 1
                out.append(("re", js[i:j]))
                i = j
            else:
                out.append(("p", "/"))
                i += 1
        elif c.isalpha() or c in "_$":
            j = i + 1
            while j < n and (js[j].isalnum() or js[j] in "_$"):
                j += 1
            out.append(("id", js[i:j]))
            i = j
        elif c.isdigit():
            j = i + 1
            while j < n and (js[j].isalnum() or js[j] in "._"):
                j += 1
            out.append(("num", js[i:j]))
            i = j
        else:
            out.append(("p", c))
            i += 1
    return out


def _template(js, i, out):
    """Template literal desde js[i] == '`'. Agrega ("str", literal) + los tokens de cada ${…}. Devuelve el índice final."""
    j, n, lit = i + 1, len(js), []
    while j < n:
        ch = js[j]
        if ch == "\\":
            lit.append(js[j:j + 2])
            j += 2
        elif ch == "`":
            out.append(("str", "".join(lit)))
            return j + 1
        elif js.startswith("${", j):
            k, prof = j + 2, 1
            ini = k
            while k < n and prof:          # encontrar el } que cierra, respetando strings/templates anidados
                cc = js[k]
                if cc in "'\"":
                    q = cc
                    k += 1
                    while k < n and js[k] != q:
                        k += 2 if js[k] == "\\" else 1
                elif cc == "`":
                    sub = []
                    k = _template(js, k, sub) - 1
                elif cc == "{":
                    prof += 1
                elif cc == "}":
                    prof -= 1
                k += 1
            if prof:
                raise ValueError("${ sin cerrar")
            out.extend(tokens(js[ini:k - 1]))
            lit.append("${…}")
            j = k
        else:
            lit.append(ch)
            j += 1
    raise ValueError("template sin cerrar")


def _valor(tk, k):
    """Tokens del valor que empieza en tk[k] hasta la `,` `}` `)` `]` de nivel 0."""
    prof, out = 0, []
    while k < len(tk):
        t, v = tk[k]
        if t == "p" and v in "([{":
            prof += 1
        elif t == "p" and v in ")]}":
            if prof == 0:
                break
            prof -= 1
        elif t == "p" and v == "," and prof == 0:
            break
        out.append((t, v))
        k += 1
    return out


def analizar_script(js):
    """{'opus': [motivos], 'revision': [motivos]} de un script de Workflow."""
    res = {"opus": [], "revision": []}
    try:
        tk = tokens(js)
    except (ValueError, RecursionError):
        tk = None
    if tk is None:                              # respaldo: regex sobre el texto crudo (menos fino)
        for m in re.finditer(r"\bmodel\s*:\s*['\"`]([^'\"`\n]*opus[^'\"`\n]*)['\"`]", js, re.I):
            res["opus"].append(f"model: '{m.group(1)}'")
        for m in re.finditer(r"\b(agentType|agent_type|subagent_type)\s*:\s*['\"`]herramienta-max['\"`]", js):
            res["opus"].append(f"{m.group(1)}: 'herramienta-max'")
        for m in re.finditer(r"\b(label|phase|title|name)\s*:\s*['\"`]([^'\"`\n]{1,120})['\"`]", js):
            if RE_REVISION.search(m.group(2)):
                res["revision"].append(f"{m.group(1)}: '{m.group(2)}'")
        return res
    # identificadores ligados a un string: const X = 'opus…'
    ligados = {}
    for k in range(len(tk) - 2):
        if tk[k][0] == "id" and tk[k + 1] == ("p", "=") and tk[k + 2][0] == "str" and (k + 3 >= len(tk) or tk[k + 3] != ("p", "=")):
            ligados[tk[k][1]] = tk[k + 2][1]
    for k in range(len(tk) - 1):
        t, v = tk[k]
        if t not in ("id", "str") or tk[k + 1] != ("p", ":"):
            continue
        if k > 0 and tk[k - 1] == ("p", "?"):    # a ? b : c — no es una clave
            continue
        val = _valor(tk, k + 2)
        strs = [s for tt, s in val if tt == "str"] + [ligados[s] for tt, s in val if tt == "id" and s in ligados]
        if v == "model":
            for s in strs:
                if "opus" in s.lower():
                    res["opus"].append(f"model: '{s}'")
        elif v in CLAVES_TIPO:
            for s in strs:
                if s.strip().lower() == "herramienta-max":
                    res["opus"].append(f"{v}: '{s}'")
        elif v in CLAVES_ETIQUETA:
            for s in strs:
                if RE_REVISION.search(s[:160]):
                    res["revision"].append(f"{v}: '{s[:60]}'")
    # forma abreviada { model } con const model = 'opus'
    for k in range(1, len(tk) - 1):
        if tk[k] == ("id", "model") and tk[k - 1] in (("p", "{"), ("p", ",")) and tk[k + 1] in (("p", ","), ("p", "}")):
            if "opus" in str(ligados.get("model", "")).lower():
                res["opus"].append("model (abreviado) = 'opus'")
    # [TAREA: ANALISIS · … verificación/refutar …] dentro de los prompts
    for t, s in tk:
        if t == "str":
            for m in RE_TAREA.finditer(s):
                if m.group(1).upper() == "ANALISIS" and RE_REVISION.search(m.group(2)):
                    res["revision"].append(m.group(0)[:80])
    return res


# ── entorno ─────────────────────────────────────────────────────────────────────────────────────
def _env_workflow():
    """Valor de CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL: entorno o bloque `env` de los settings."""
    v = os.environ.get("CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL")
    if v:
        return v
    for p in (REPO / ".claude" / "settings.local.json", REPO / ".claude" / "settings.json",
              Path(os.path.expanduser("~/.claude/settings.json"))):
        try:
            with open(p, encoding="utf-8") as f:
                v = (json.load(f).get("env") or {}).get("CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL")
            if v:
                return v
        except (OSError, ValueError, AttributeError):
            continue
    return ""


def _nonstop_activo():
    try:
        sys.path.insert(0, str(REPO / "scripts"))
        from sistema import nonstop
        return nonstop.activo()
    except Exception:
        return False


def _script_de(ti):
    s = ti.get("script")
    if isinstance(s, str) and s.strip():
        return s, "script"
    sp = ti.get("scriptPath") or ti.get("script_path")
    if isinstance(sp, str) and sp.strip():
        try:
            with open(os.path.expanduser(sp), encoding="utf-8", errors="replace") as f:
                return f.read(2_000_000), os.path.basename(sp.replace("\\", "/"))
        except OSError:
            return "", os.path.basename(sp.replace("\\", "/"))
    return "", ""


def _es_agente_wf(transcript, to):
    if not re.fullmatch(r"a[0-9a-f]{7,24}", to or ""):
        return False                              # nombres: los agentes de workflow no tienen nombre → pasa
    base = transcript[:-6] if transcript.lower().endswith(".jsonl") else transcript
    if not base:
        return False
    patron = os.path.join(glob.escape(base), "subagents", "workflows", "*", f"agent-{to}.jsonl")
    return bool(glob.glob(patron))


def _relevo(sid):
    try:
        with open(DIR_ESTADO / f"relevo-{sid}.json", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


# ── 5. sesión corta (18-11) ─────────────────────────────────────────────────────────────────────
def _modulo(nombre, ruta):
    """Copiado de `chat_inactivo._modulo` (los .py de hooks/scripts no son paquetes)."""
    sp = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _costo():
    """`costo_total_renovada` (su `leer`) y, por él, `tema_sesion` (`.TS`): el MISMO regex con que se mide el costo."""
    p = str(REPO / "scripts" / "analisis")
    if p not in sys.path:
        sys.path.insert(0, p)
    import costo_total_renovada
    return costo_total_renovada


def _tags_edicion(tool, ti):
    """Los `[TAREA: EDICION|CORRECCION · …]` que este Agent (su PRIMER rótulo) o Workflow (todo el script) LANZA —
    `tema_sesion.tareas_edicion` (18-11: antes miraba prompt[:300] y en H77 el aviso «⚠ En paralelo…» corrió el rótulo
    al car. 911/1953: «Editar H77 ad5 V2» y «Terminar H77 ad3 V3» pasaron sin control; y un brief HERRAMIENTA que citaba
    un rótulo CORRECCION en sus 300 car. contaba como edición)."""
    if tool not in ("Agent", "Workflow"):
        return []
    ts = _modulo("tema_sesion_cd", REPO / "scripts" / "comun" / "tema_sesion.py")
    if tool == "Agent":
        return ts.tareas_edicion(ti.get("prompt"))
    return ts.tareas_edicion(_script_de(ti)[0], solo_primera=False)


def _sesion_sucia(tr, objetivo, exentos=()):
    """Por qué la sesión ya no es «corta» (str) o None.
    a) contexto con `control_contexto.actualizar` desde cero (no toca su estado): piso = 1.er paso (tope 90 k), sucia si
       creció +60 k sobre él o si se COMPACTÓ (el contador de pasos volvió a 0: hubo más pasos que los que quedan).
    b) `tema_sesion.huella`: ≥ 3 pedidos/pasos sobre OTRA tanda o tema sin nombrar la tanda `objetivo`."""
    if not tr or not os.path.isfile(tr):
        return None
    cc = _modulo("control_contexto_sc", REPO / ".claude" / "hooks" / "control_contexto.py")
    vistos = []
    est = cc.actualizar(tr, al_paso=lambda _n, ctx: vistos.append(ctx), est=cc._estado_vacio())
    if len(vistos) > est.get("pasos", 0):
        return "ya se compactó"
    ctxs = [c for c in vistos if c]
    if ctxs:
        piso = min(ctxs[0], SC_PISO_TOPE)
        ctx = est.get("ctx") or ctxs[-1]
        if ctx - piso > SC_CRECE:
            return f"contexto {ctx // 1000} k, +{(ctx - piso) // 1000} k sobre su piso de {piso // 1000} k (tope +{SC_CRECE // 1000} k)"
    ctr = _costo()
    cuenta = ctr.TS.huella(ctr.leer(tr), ctr.TS.tandas_en_disco(), objetivo, exentos)
    sucio = sorted(((n, e) for e, n in cuenta.items() if n >= SC_EVENTOS), reverse=True)
    if sucio:
        return "ya trabajó otra tanda/tema: " + ", ".join(f"{e} ×{n}" for n, e in sucio[:4])
    return None


def _abrir(prompt):
    """El lanzador del relevo: `relevo_chat.abrir_pestana` (pestaña nueva de la extensión con el prompt precargado, sin
    enviarlo; el mismo de `chat_inactivo.py`). False con RELEVO_NO_ABRIR. Los tests lo reemplazan."""
    return _modulo("relevo_chat_sc", REPO / "scripts" / "sistema" / "relevo_chat.py").abrir_pestana(prompt)


def _armar_cola(arg):
    """`cola_actualizar.py <T> --crear` (crea la cola si falta, si no actualiza sus filas) → ruta de la cola."""
    try:
        subprocess.run([sys.executable, "-P", str(COLA_ACT), arg, "--crear"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=6, cwd=str(REPO))
    except (OSError, subprocess.SubprocessError):
        pass
    return Path(_modulo("cola_actualizar_sc", COLA_ACT).ruta_cola(arg))


def _relevo_sesion(sid, arg, tag, motivo):
    """Arma la cola, abre UNA pestaña nueva con su 1.ª línea (una vez cada 10 min por sesión) → texto del rechazo."""
    marca = DIR_ESTADO / f"sesion-corta-{sid or 'sin-id'}.json"
    ahora = time.time()
    try:
        previo = json.loads(marca.read_text(encoding="utf-8"))
        if ahora - float(previo.get("t", 0)) > SC_REABRIR_MIN * 60 or previo.get("arg") != arg:
            previo = None
    except (OSError, ValueError, AttributeError):
        previo = None
    if previo:
        cola, prompt, abierta = Path(previo.get("cola", "")), previo.get("prompt", ""), bool(previo.get("abierta"))
        donde = f"Ya abrí hace {max(1, int((ahora - float(previo['t'])) // 60))} min"
    else:
        cola, donde = _armar_cola(arg), "Abrí"
        try:
            primera = next((l.strip() for l in cola.read_text(encoding="utf-8").splitlines() if l.strip()), "")
        except OSError:
            primera = ""
        base = primera if primera.startswith("Leé ") else f"Leé {cola} y hacé la próxima tarea pendiente."
        prompt = f"{base} Relevo 18-11 (sesión {sid[:8]}): lanzar «{tag}»."
        abierta = bool(cola.is_file() and _abrir(prompt))
        try:
            DIR_ESTADO.mkdir(parents=True, exist_ok=True)
            marca.write_text(json.dumps({"t": ahora, "arg": arg, "cola": str(cola), "prompt": prompt, "abierta": abierta,
                                         "motivo": motivo}, ensure_ascii=False), encoding="utf-8")
        except OSError:
            pass
    if abierta:
        return MSG_SESION_RELEVO.format(motivo=motivo, donde=donde, prompt=prompt[:220], tag=tag, ruta=cola)
    return MSG_SESION_NUEVA.format(ruta=cola, motivo=motivo)


def _sesion_corta(d, tool, ti):
    """5. SESIÓN CORTA → texto del rechazo (con relevo) o None. Cualquier error adentro → None (fail-open)."""
    if os.environ.get("SESION_CORTA_OFF") or d.get("agent_id"):
        return None
    try:
        tags = _tags_edicion(tool, ti)
        if not tags:
            return None
        ts = _costo().TS
        validas = ts.tandas_en_disco()
        objetivo = set().union(*(ts.menciones(t, validas) for t in tags))
        if not objetivo:
            return None
        T = sorted(objetivo)[0]
        dl = os.environ.get("RELEVO_DOWNLOADS")                  # tests: otra carpeta Downloads (como relevo_chat.DL)
        arg = str(Path(dl) / T) if dl else T
        exentos = set().union(*(ts.temas(t) for t in tags))      # una tanda FOUNDER no se ensucia por decir FOUNDER
        motivo = _sesion_sucia(d.get("transcript_path") or "", objetivo, exentos)
        return _relevo_sesion(d.get("session_id", ""), arg, tags[0], motivo) if motivo else None
    except Exception:  # noqa: BLE001
        return None


# ── decisión ────────────────────────────────────────────────────────────────────────────────────
def decidir(d):
    """Motivo del rechazo (str) o None si pasa."""
    tool = d.get("tool_name", "")
    ti = d.get("tool_input") or {}
    sid = d.get("session_id", "")
    if not d.get("agent_id") and sid:
        r = _relevo(sid)
        if r and tool in ("Agent", "Workflow", "SendMessage"):
            return MSG_RELEVO.format(cuando=r.get("t", ""), nuevo=r.get("nuevo", "?"), nombre=r.get("nombre", ""))
    if tool in ("Agent", "Workflow"):
        m = _sesion_corta(d, tool, ti)
        if m:
            return m
    if tool == "SendMessage":
        to = str(ti.get("to") or ti.get("recipient") or "")
        if _es_agente_wf(d.get("transcript_path") or "", to):
            return MSG_SEND.format(to=to)
        return None
    if tool != "Workflow":
        return None
    js, origen = _script_de(ti)
    if not js:
        return None
    res = analizar_script(js)
    env = _env_workflow()
    if res["opus"] and env and "opus" not in env.lower():
        return MSG_OPUS.format(donde=", ".join(dict.fromkeys(res["opus"]))[:160], env=env)
    if _nonstop_activo():
        meta = re.search(r"\bmeta\s*=\s*\{([\s\S]{0,600}?)\}", js)
        motivos = list(res["revision"])
        if meta:
            nm = re.search(r"\bname\s*:\s*['\"`]([^'\"`]+)", meta.group(1))
            if nm and RE_REVISION.search(nm.group(1)):
                motivos.insert(0, f"name: '{nm.group(1)}'")
        if origen and origen != "script" and RE_REVISION.search(origen.replace("_", "-")):
            motivos.insert(0, origen)
        if motivos:
            return MSG_NONSTOP.format(donde=", ".join(dict.fromkeys(motivos))[:160])
    return None


def _log(d, motivo):
    try:
        DIR_ESTADO.mkdir(parents=True, exist_ok=True)
        fila = {"t": _dt.datetime.now().isoformat(timespec="seconds"), "sesion": d.get("session_id", ""),
                "agente": d.get("agent_id", ""), "tool": d.get("tool_name", ""), "motivo": motivo[:300]}
        with open(DIR_ESTADO / "candados.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(fila, ensure_ascii=False) + "\n")
    except Exception:
        pass


def hook():
    if os.environ.get("CANDADOS_OFF"):
        return
    try:
        d = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
    except ValueError:
        return
    motivo = decidir(d)
    if not motivo:
        return
    _log(d, motivo)
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                             "permissionDecisionReason": motivo}}, ensure_ascii=True))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) >= 3 and sys.argv[1] == "--probar":
        with open(sys.argv[2], encoding="utf-8", errors="replace") as fh:
            r = analizar_script(fh.read())
        print(json.dumps(r, ensure_ascii=False, indent=1))
        print("env CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL =", _env_workflow() or "(no está)")
        sys.exit(0)
    try:
        hook()
    except Exception:  # noqa: BLE001 — un candado roto jamás frena la sesión
        pass
