# -*- coding: utf-8 -*-
"""CONTROL DE CONTEXTO (recordatorio automático de Claude Code; Leandro 08-10, propuesta aprobada
`analisis/PROPUESTA-CONTROL-CONTEXTO.md`).

⛔ Vocabulario (Leandro 01-10): con Leandro esto es un «recordatorio automático», nunca «hook».

Por qué existe: el gasto es PASOS × CONTEXTO releído. «Cortar a ~100 pasos» era regla escrita pero
nada la medía: 08-10 la sesión de correcciones R4 llegó a 364 pasos y 140 M en el coordinador; un
`editor` a 130 pasos relee 455 k por paso. Esto mide en el DISCO (el transcript .jsonl), 0 tokens,
y sólo inyecta UNA línea cuando hace falta.

Eventos (registrados en `.claude/settings.json`; el mismo script los despacha por `hook_event_name`):
  · UserPromptSubmit  (coordinador) → a partir del nivel 1, una línea en cada pedido.
  · PostToolUse       (coordinador y SUBAGENTES — los hooks del proyecto corren también dentro de
                      ellos y traen `agent_id`/`agent_type`) → una línea al CRUZAR un nivel y,
                      en el nivel 2, otra cada REPETIR pasos.
  · PreCompact        → escribe `<proyecto>/_CHECKPOINT-AUTO-<dd-mm-HHMM>.md` desde el disco.
  · SessionStart(compact) → le dice al modelo dónde quedó el checkpoint.
  · PreToolUse Bash|PowerShell (18-11, SIN MANOS, Leandro «1, 4 y 5» tras `analisis/_costos/DIAGNOSTICO-SUBA-COSTO-
    EDICION-1811.md`) → la sesión PRINCIPAL que lanzó una EDICION/CORRECCION (`tema_sesion.tareas_edicion`, como
    candados.py punto 5) no corre editar.py/build/render ni ffmpeg/ffprobe/`python -c`/cat-tail de la tanda: RECHAZO
    que dice qué script usar (`sin_manos`); cada uno en `sin_manos.jsonl`. Subagentes y sesiones sin edición, libres.
    Apagar: SIN_MANOS_OFF=1 en el entorno de Claude Code / «env» de settings, o sacar control_contexto.py de la
    entrada PreToolUse «Bash|PowerShell» de LOS DOS settings. Test: `scripts/verificar/test_coordinador_sin_manos.py`.

28-10 (Leandro, «1 sí» y «2 b»; tarea control de gasto):
  · El umbral del COORDINADOR sale de la ventana de compactación de los settings (`umbrales_coord`): aviso = V − 65 k,
    corte = V − 45 k. Al CRUZAR el corte, el checkpoint se escribe solo (antes de que el arnés compacte).
  · PreCompact/SessionStart de un SUBAGENTE llegan con la transcripción del PADRE: ya no escriben ni anuncian el
    checkpoint del coordinador (guardia por `agent_id`, por contexto y por marca de PreCompact de un solo uso).
  · Punto seguro = sin agentes vivos, sin workflows ni Bash pesados en segundo plano (`punto_seguro`).
  · NON-STOP con relevo (`scripts/sistema/nonstop.py on --relevo probar|on`): en el corte + punto seguro →
    `scripts/sistema/relevo_chat.py` (chat nuevo con `claude -p`, sin ventana). Apagado por defecto.
  · Medidor de uso (`scripts/comun/medidor_uso.py`): una línea al cruzar 2× la vara o el 8/12 % del día.

Contexto de un paso = input + cache_creation + cache_read del último mensaje assistant (un paso =
un message.id; el mismo id se repite por bloque de contenido). Los pasos se cuentan desde la última
compactación (`"subtype":"compact_boundary"` en el mismo .jsonl). La lectura es INCREMENTAL (estado en
`~/.claude/control_contexto/`), así cada llamada lee sólo lo nuevo del transcript.

Uso a mano:
  python .claude/hooks/control_contexto.py --probar <transcript.jsonl> [--agente]   en qué paso avisa/ordena
  python .claude/hooks/control_contexto.py --estado <session_id>                    contexto y pasos ahora
  python .claude/hooks/control_contexto.py --checkpoint <session_id>                checkpoint a disco ya
"""
import datetime as _dt
import hashlib
import json
import os
import re
import subprocess
import sys
import time

# ── UMBRALES (un solo lugar; se ajustan tras el piloto) ─────────────────────────────────────────
# Coordinador (Opus). Base de una sesión ≈ 117 k. 95cb2a1b: 200 k en el paso 55, 250 k en el 91.
# 09-10 (plan de tokens, Leandro OK): con el piso bajado (CLAUDE.md 100→12 KB, recordatorio 21→2 KB) el contexto
# útil se mantiene y cada paso relee menos. Antes 200 k/80 y 250 k/100 (medido: 351 k de promedio por paso).
# 09-10 noche (Leandro): corte 150 k → 300 k; el aviso sube igual (80 % del corte, como antes 120/150).
# 10-10 (Leandro): corte 300 k → 380 k (auto compact del arnés a 400 k); aviso al 80 % = 304 k.
# 20-10 (Leandro): corte 380 k → 350 k (auto compact del arnés sigue en 400 k); aviso al 80 % = 280 k.
# 20-10 tarde (Leandro, con 232 k/85 pasos: «es demasiado temprano, avisa siempre cuando vayas 350k»): el coordinador
# avisa y corta SÓLO a 350 k; los pasos ya no disparan nada (tope de pasos = sin límite práctico).
# 26-10 (Leandro, plan de poda D2): avisa a 200 k y corta a 250 k (el 72 % de los pasos pasaba 150 k y con tanto
# contexto se pierden las reglas del medio). Aviso y orden ya no coinciden: antes el aviso nunca salía antes de la orden.
# ⛔ 24-11 (Leandro, PERMANENTE): «Límite de contexto siempre: 350000, no menos» → corte 350 k, aviso 330 k.
COORD_AVISO_K, COORD_AVISO_PASOS = 330_000, 10**9
COORD_ORDEN_K, COORD_ORDEN_PASOS = 350_000, 10**9
COORD_REPETIR = 15            # nivel 2: recordar cada N pasos (PostToolUse)
# Subagentes (Sonnet). Medido 08-10 sobre 214 agentes de 6 días: 16 pasan 150 pasos/380 k y gastan
# 275 M de 2.564 M DESPUÉS de ese punto (ctx mediano en el paso 150: 345 k).
# 09-10: editor promedio 203 k/paso y 137 pasos de mediana → tope a 200 k/100 (relevo con _INFORME.json parcial
# ≈ 1 piso + la ficha, una vez; más barato que seguir con pasos de 300 k). Antes 320 k/120 y 380 k/150.
# 10-10 (Leandro): corte 200 k → 350 k; aviso al 80 % = 280 k. Pasos sin tocar.
AGENTE_AVISO_K, AGENTE_AVISO_PASOS = 280_000, 80
AGENTE_ORDEN_K, AGENTE_ORDEN_PASOS = 350_000, 100
AGENTE_REPETIR = 10
# 09-10: mediciones A MANO (en R71 el coordinador gastó 41,9 M de 106,5 M en «OTRO»: ffprobe, python -c…).
RE_MEDICION = re.compile(r"\bffprobe\b|\bffmpeg\b[^|&;]*\s-i\s|\bpython3?(\.exe)?\s+(-X\s*\S+\s+)?-c\s")
# 09-10: leer estado a mano (cat/head/tail/type de .json/.log/.ass/.txt, Get-Content) es la familia que MÁS pesa
# (cat json 130x, tail/cat .log 195x) → se registra igual que las demás, así «de ahora en más» es comparable con la base.
# Única definición: la importa scripts/analisis/mediciones_a_mano.py.
RE_LEER = re.compile(r"\b(cat|head|tail|type)\b[^|&;]*\.(json|log|ass|txt)\b|\bGet-Content\b", re.I)
MEDICION_AVISOS = (3, 8, 15)
RANKING_MD = "analisis/_costos/mediciones-a-mano.md"
# 18-11 SIN MANOS (H77: el coordinador fue 2/3 del costo de editar, 1330 pasos, haciendo de editor; el aviso de arriba
# salía y se ignoraba). PreToolUse Bash|PowerShell en la sesión PRINCIPAL que lanzó una EDICION/CORRECCION → RECHAZO.
# Primero estos regex (sin abrir nada): el 99 % de los comandos sale acá. Después material de la tanda y la sesión.
_PY = r"\bpython(?:3(?:\.\d+)?|w)?(?:\.exe)?[\"']?\s+(?:-(?:X\s*\S+|[A-Za-z]+)\s+)*"
SM_EDITAR = re.compile(_PY + r"[\"']?(?:[^\s\"']*[/\\])?((?:editar|build|etapa_pieza|parche_ventana|render\w*)\.py)\b",
                       re.I)
SM_FF = re.compile(r"(?<![\w.-])(ffmpeg|ffprobe)(?:\.exe)?[\"']?\s", re.I)
SM_PYC = re.compile(_PY + r"-c\s", re.I)
SM_DATOS = re.compile(r"\.(json|log|ass|srt)\b", re.I)
SM_LEER = re.compile(r"(?<![\w-])(cat|head|tail|type|less|more|grep|rg|findstr|Get-Content|gc|Select-String|sls)\b"
                     r"[^|&;]*\.(json|log|ass|srt)\b", re.I)
SM_MATERIAL = re.compile(r"FINAL CLAUDE|[/\\](?:edit|_logs|_cel|_PREVIEW)[/\\]|_INFORME|_FICHA|"
                         r"(?<![A-Za-z0-9])ad\d{1,2}[/\\]", re.I)
SM_LIBRE = re.compile(r"^\s*(?:cd\s+[^&;|]+?\s*(?:&&|;)\s*)*(?:git|echo|printf|Write-Output)\b", re.I)
SM_PIEZA = re.compile(r"(?<![A-Za-z0-9])(ad\d{1,2})(?![0-9])", re.I)
SM_QUE = {
    "editar": "correr {s} es trabajo del EDITOR: brief a un agente `[TAREA: CORRECCION · {t} {p}]` (la ficha) o "
              "SendMessage al editor vivo de esa pieza; estado: `estado_reno.py {t}`",
    "ff": "medidas y cuadros ya tienen script: `pieza_info.py {t} {p} probe <archivo>` / `media` · cuadros de un rojo: "
          "`muestra_rojo.py {t} {p} <gate>` · copia al celular: `entregar.py {t} {p} cel [--sufijo V2]` · final: "
          "`entregar.py {t} {p} final`",
    "pyc": "`pieza_info.py {t} {p} config|timeline|texto|informe|rojo|json <archivo>` · estado: `estado_reno.py {t}`",
    "leer": "`pieza_info.py {t} {p} log [etapa]` (líneas marcadas + cola) · `pieza_info.py {t} {p} informe` · el rojo: "
            "Read de `{t}/{p}/edit/_ROJO.md`",
}
MSG_SIN_MANOS = ("⛔ SIN MANOS (18-11): esta sesión COORDINA una edición ({tag}); el coordinador no corre esto a mano "
                 "(H77: 2/3 del costo de editar fue el coordinador haciendo de editor). En su lugar: {que}. Si falta una "
                 "medida, se pide a un script (`receta.py <término>`). Emergencia: SIN_MANOS_OFF=1 en el entorno de "
                 "Claude Code o en «env» de settings (puesto en la línea del comando no le llega a este recordatorio).")

PROYECTO_CC = os.path.expanduser(r"~/.claude/projects/c--Users-user-Downloads-EdicionClaude")
DIR_ESTADO = os.environ.get("CONTROL_CONTEXTO_DIR") or os.path.expanduser(r"~/.claude/control_contexto")
REPO = os.path.join(r"C:\Users\user\Downloads", "EdicionClaude")
DOWNLOADS = os.environ.get("CONTROL_CONTEXTO_DOWNLOADS") or r"C:\Users\user\Downloads"   # env = pruebas
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # repo de ESTE archivo
ESTE = ".claude/hooks/control_contexto.py"

# 28-10 (Leandro, «1 sí»): el arnés compacta según `autoCompactWindow` (por modelo en `modelSettings`, gana sobre el
# global). Con 240 k compacta a ~205 k y el corte fijo de 250 k NUNCA se disparaba (un chat compactó 17 veces sin
# cortar). El umbral del coordinador SIGUE a esa ventana: aviso = V − 65 k · corte = V − 45 k (240 k → 175/195 k).
# Sin ventana en los settings quedan los fijos de arriba. CONTROL_CONTEXTO_SETTINGS (rutas con «;») = pruebas.
# 24-11 (Leandro «350000, no menos»): ventana de Opus 240 k → 400 k en ~/.claude/settings.json; margen 70/50 k →
# aviso 330 k · corte 350 k. El corte nunca baja de 350 k (piso en umbrales_coord).
COORD_AVISO_MARGEN, COORD_ORDEN_MARGEN = 70_000, 50_000
COORD_PISO_CORTE = 350_000
SETTINGS = [os.path.expanduser("~/.claude/settings.json"), os.path.join(REPO, ".claude", "settings.json"),
            os.path.join(REPO, ".claude", "settings.local.json")]
# Un PreCompact «auto» con el coordinador MUY por debajo de su ventana es de un SUBAGENTE (llega con la transcripción
# del padre; 28-10 escribió el checkpoint del coordinador en Downloads/R55 al compactar un agente HERRAMIENTA).
PRECOMPACT_SUBAGENTE_MARGEN = 80_000
# Punto seguro: Bash/PowerShell en segundo plano que cuentan como «algo corriendo» (los demás, p. ej. un vigilante, no).
RE_PESADO = re.compile(r"editar\.py|render|--aplicar|\bffmpeg\b|build\.py|parche_ventana|entregar\.py|etapa_pieza",
                       re.I)
BG_VENCE_S = 4 * 3600          # un segundo plano sin aviso de fin en 4 h se da por muerto
AGENTE_MUDO_S = 3600           # un agente sin aviso de fin cuyo transcript no se toca hace 1 h se da por muerto

RE_AGENTE = re.compile(r"agentId: (a[0-9a-f]{16})")
RE_STATUS = re.compile(r"<status>(\w+)</status>")
RE_TASK = re.compile(r"<task-id>(a[0-9a-f]{16})</task-id>")
RE_TASK_ANY = re.compile(r"<task-id>([A-Za-z0-9_-]{4,40})</task-id>")
RE_BG_ID = re.compile(r"(?:running in background with ID|Workflow launched in background\. Task ID): ([A-Za-z0-9_-]{4,40})")
RE_REANUDADO = re.compile(r"resumedAgentId\W+(a[0-9a-f]{16})")


def _fines(txt, rx=RE_TASK):
    """[(agent_id, status)] de los <task-notification>. Llegan como líneas `queue-operation`/`attachment`
    (no `user`), y un mismo aviso puede traer VARIOS task-id antes de un solo <status> (08-10, b2bdab36:
    «2 background agents didn't finish…» → stopped). `rx=RE_TASK_ANY` = también Bash/Workflow en segundo plano."""
    out = []
    partes = RE_STATUS.split(txt)
    for seg, st in zip(partes[0::2], partes[1::2]):
        if st in ("completed", "failed", "killed", "stopped"):
            out += [(a, st) for a in rx.findall(seg[-2000:])]
    return out


def _epoch(ts):
    try:
        return _dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00")).timestamp()
    except ValueError:
        return time.time()


# ── ventana de compactación → umbrales del coordinador (28-10) ──────────────────────────────────
def _settings():
    rutas = os.environ.get("CONTROL_CONTEXTO_SETTINGS")
    out = []
    for p in (rutas.split(";") if rutas else SETTINGS):
        try:
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
            if isinstance(d, dict):
                out.append(d)
        except (OSError, ValueError):
            continue
    return out


def ventana_compactacion(modelo=None):
    """`autoCompactWindow` que aplica al modelo: `modelSettings.<modelo>` gana sobre el global; cada archivo pisa al
    anterior (usuario → proyecto → local). Modelo desconocido → la MENOR de todas (cortar antes es seguro; después de
    la compactación, no). None si los settings no traen ninguna."""
    glob_v, por_modelo = None, {}
    for d in _settings():
        v = d.get("autoCompactWindow")
        if isinstance(v, (int, float)) and v > 0:
            glob_v = int(v)
        ms = d.get("modelSettings")
        if isinstance(ms, dict):
            for k, cfg in ms.items():
                w = cfg.get("autoCompactWindow") if isinstance(cfg, dict) else None
                if isinstance(w, (int, float)) and w > 0:
                    por_modelo[str(k).lower()] = int(w)
    if modelo:
        m = str(modelo).lower()
        if m in por_modelo:
            return por_modelo[m]
        for k in sorted(por_modelo, key=len, reverse=True):
            if m.startswith(k) or k in m:
                return por_modelo[k]
        return glob_v
    vals = list(por_modelo.values()) + ([glob_v] if glob_v else [])
    return min(vals) if vals else None


def umbrales_coord(modelo=None):
    """(aviso, corte) del coordinador en tokens de contexto."""
    v = ventana_compactacion(modelo)
    if not v:
        return COORD_AVISO_K, COORD_ORDEN_K
    return (max(v - COORD_AVISO_MARGEN, v // 2, COORD_PISO_CORTE - 20_000),
            max(v - COORD_ORDEN_MARGEN, v * 3 // 5, COORD_PISO_CORTE))


# ── lectura incremental del transcript ──────────────────────────────────────────────────────────
def _estado_vacio():
    return {"offset": 0, "pasos": 0, "ctx": 0, "ultimo_id": None, "lanzados": [], "terminados": [],
            "nivel_avisado": 0, "pasos_aviso": 0, "modelo": None, "pend": {}, "bg": {}, "edicion": None}


_TS = []


def _ts():
    """`scripts/comun/tema_sesion.py` (TANDA, tareas_edicion), cargado una vez y sólo si hace falta; None si falla."""
    if not _TS:
        try:
            _TS.append(_modulo("tema_sesion_cc", os.path.join(RAIZ, "scripts", "comun", "tema_sesion.py")))
        except Exception:  # noqa: BLE001
            _TS.append(None)
    return _TS[0]


def _tag_edicion(nombre, i):
    """El `[TAREA: EDICION|CORRECCION · …]` que LANZA este Agent/Workflow (`tema_sesion.tareas_edicion`, la misma
    función que candados.py punto 5) o «editor: <descripción>» si es un `subagent_type: editor` sin rótulo. None si no."""
    try:
        ts = _ts()
        if not ts:
            return None
        if nombre == "Workflow":
            script = str(i.get("script") or "")
            if not script and i.get("scriptPath") and os.path.isfile(str(i["scriptPath"])):
                with open(str(i["scriptPath"]), encoding="utf-8", errors="replace") as f:
                    script = f.read()
            tags = ts.tareas_edicion(script, solo_primera=False)
        else:
            tags = ts.tareas_edicion(i.get("prompt"))
            if not tags and str(i.get("subagent_type") or "").lower() == "editor":
                tags = [f"editor: {str(i.get('description') or '')[:60]}"]
        return tags[0] if tags else None
    except Exception:  # noqa: BLE001 — nunca rompe la lectura del transcript
        return None


def _edicion_previa(transcript, hasta):
    """Estado guardado ANTES del 18-11 (sin la clave «edicion»): busca en lo ya leído [0, hasta) un lanzamiento de
    edición. Sólo abre las líneas con tool_use y un rótulo EDICION/CORRECCION o `subagent_type` editor."""
    tag = None
    if not hasta:
        return None
    try:
        with open(transcript, "rb") as f:
            datos = f.read(hasta)
    except OSError:
        return None
    for raw in datos.split(b"\n"):
        if b'"tool_use"' in raw and (b"[TAREA: EDIC" in raw or b"[TAREA: CORREC" in raw
                                     or b'"subagent_type":"editor"' in raw):
            try:
                x = json.loads(raw)
            except ValueError:
                continue
            for b in (x.get("message") or {}).get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in ("Agent", "Task", "Workflow"):
                    tag = _tag_edicion(b.get("name"), b.get("input") or {}) or tag
    return tag


def _asegurar(est):
    for k, v in (("modelo", None), ("pend", {}), ("bg", {})):
        est.setdefault(k, v)
    return est


def _ruta_estado(transcript):
    os.makedirs(DIR_ESTADO, exist_ok=True)
    h = hashlib.sha1(transcript.lower().encode("utf-8")).hexdigest()[:16]
    return os.path.join(DIR_ESTADO, h + ".json")


def _leer_estado(transcript):
    try:
        with open(_ruta_estado(transcript), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return _estado_vacio()


def _guardar_estado(transcript, est):
    tmp = _ruta_estado(transcript) + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(est, f)
    os.replace(tmp, _ruta_estado(transcript))


def _uso(msg):
    u = msg.get("usage") or {}
    return (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0) + \
        (u.get("cache_read_input_tokens") or 0)


def _procesar_linea(raw, est, al_paso=None):
    """Actualiza `est` con una línea del .jsonl. `al_paso(pasos, ctx)` se llama en cada paso nuevo."""
    # 28-10: una línea que sólo MENCIONA «compact_boundary» o «"type":"assistant"» (p. ej. la salida de un grep sobre
    # transcripciones) ya no corta el procesamiento: sigue a los chequeos de agentes y segundo plano.
    x = None
    if b'"compact_boundary"' in raw:
        try:
            x = json.loads(raw)
        except ValueError:
            return
        if x.get("type") == "system" and x.get("subtype") == "compact_boundary":
            est.update(pasos=0, ultimo_id=None, nivel_avisado=0, pasos_aviso=0)
            return
    if x is None and b'"type":"assistant"' in raw:
        try:
            x = json.loads(raw)
        except ValueError:
            return
    if x is not None and x.get("type") == "assistant":
        m = x.get("message") or {}
        mid = m.get("id")
        ctx = _uso(m)
        if ctx:
            est["ctx"] = ctx
        if m.get("model") and not str(m["model"]).startswith("<"):       # «<synthetic>» no es un modelo
            est["modelo"] = m["model"]
        if b'"tool_use"' in raw:                                           # 28-10: lo que queda corriendo
            for b in m.get("content") or []:
                if not (isinstance(b, dict) and b.get("type") == "tool_use"):
                    continue
                i = b.get("input") or {}
                if b.get("name") in ("Agent", "Task", "Workflow"):              # 18-11: ¿lanza una edición?
                    est["edicion"] = _tag_edicion(b.get("name"), i) or est.get("edicion")
                if b.get("name") == "Workflow" or (
                        b.get("name") in ("Bash", "PowerShell") and i.get("run_in_background")
                        and RE_PESADO.search(str(i.get("command", "")))):
                    est["pend"][b.get("id")] = b.get("name")
                    if len(est["pend"]) > 40:
                        est["pend"].pop(next(iter(est["pend"])))
        if mid and mid != est["ultimo_id"]:
            est["ultimo_id"] = mid
            est["pasos"] += 1
            if al_paso:
                al_paso(est["pasos"], est["ctx"])
        return
    if est["pend"] and (b"background with ID: " in raw or b"Task ID: " in raw) and b'"tool_result"' in raw:
        try:
            x = x if x is not None else json.loads(raw)
        except ValueError:
            x = {}
        c = (x.get("message") or {}).get("content")
        for b in (c if isinstance(c, list) else []):
            if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("tool_use_id") in est["pend"]:
                est["pend"].pop(b["tool_use_id"])
                mm = RE_BG_ID.search(json.dumps(b.get("content"), ensure_ascii=False))
                if mm:
                    est["bg"][mm.group(1)] = _epoch(x.get("timestamp"))
    if b"resumedAgentId" in raw:                     # SendMessage a un agente terminado lo vuelve a poner en curso
        for a in RE_REANUDADO.findall(raw.decode("utf-8", "replace")):
            if a in est["terminados"]:
                est["terminados"].remove(a)
            if a not in est["lanzados"]:
                est["lanzados"].append(a)
    if b"agentId: a" in raw or b"<task-id>" in raw:
        txt = raw.decode("utf-8", "replace").replace("\\n", "\n")
        for a in RE_AGENTE.findall(txt):
            if a not in est["lanzados"]:
                est["lanzados"].append(a)
        for a, _st in _fines(txt):
            if a not in est["terminados"]:
                est["terminados"].append(a)
        if est["bg"]:
            for t, _st in _fines(txt, RE_TASK_ANY):
                est["bg"].pop(t, None)


def actualizar(transcript, al_paso=None, est=None):
    est = _asegurar(est or _leer_estado(transcript))
    if "edicion" not in est:                                  # estado de antes del 18-11
        est["edicion"] = _edicion_previa(transcript, est["offset"])
    try:
        tam = os.path.getsize(transcript)
    except OSError:
        return est
    if tam < est["offset"]:          # archivo nuevo/rotado
        est = _estado_vacio()
    with open(transcript, "rb") as f:
        f.seek(est["offset"])
        datos = f.read()
    corte = datos.rfind(b"\n")
    if corte < 0:
        return est
    for raw in datos[:corte].split(b"\n"):
        if raw.strip():
            _procesar_linea(raw, est, al_paso)
    est["offset"] += corte + 1
    return est


# ── niveles y mensajes ──────────────────────────────────────────────────────────────────────────
def nivel(ctx, pasos, agente, modelo=None):
    if agente:
        if ctx >= AGENTE_ORDEN_K or pasos >= AGENTE_ORDEN_PASOS:
            return 2
        return 1 if (ctx >= AGENTE_AVISO_K or pasos >= AGENTE_AVISO_PASOS) else 0
    aviso_k, orden_k = umbrales_coord(modelo)
    if ctx >= orden_k or pasos >= COORD_ORDEN_PASOS:
        return 2
    return 1 if (ctx >= aviso_k or pasos >= COORD_AVISO_PASOS) else 0


def _k(ctx):
    return f"{round(ctx / 1000)} k"


def _vivos(est, transcript=None, ahora=None):
    """Agentes en curso: lanzados sin aviso de fin. Con `transcript`, uno cuyo .jsonl no se toca hace AGENTE_MUDO_S
    se da por muerto (aviso perdido)."""
    ahora = ahora or time.time()
    out = []
    for a in est["lanzados"]:
        if a in est["terminados"]:
            continue
        if transcript:
            p = transcript_de_agente(transcript, a)
            try:
                if ahora - os.path.getmtime(p) > AGENTE_MUDO_S:
                    continue
            except OSError:
                pass
        out.append(a)
    return out


def punto_seguro(est, transcript=None, ahora=None):
    """(seguro, agentes vivos, segundo plano vivo). Seguro = nada corriendo que avise a ESTE chat."""
    ahora = ahora or time.time()
    vivos = _vivos(est, transcript, ahora)
    bg = [k for k, t in (est.get("bg") or {}).items() if ahora - t < BG_VENCE_S]
    return (not vivos and not bg), vivos, bg


def mensaje_coordinador(n, est, session_id, cp=None):
    vivos = [a for a in est["lanzados"] if a not in est["terminados"]]
    corte = (f"hay {len(vivos)} agente(s) en curso → pedile a Leandro `/compact` (los agentes siguen y avisan)"
             if vivos else "sin agentes en curso → checkpoint y SESIÓN NUEVA (cola `_SIGUIENTE-SESION.md` + `estado_reno.py`)")
    base = f"CONTEXTO {_k(est['ctx'])} · {est['pasos']} pasos"
    _aviso, orden_k = umbrales_coord(est.get("modelo"))
    if n == 1:
        return (f"⏱ {base} (corte {_k(orden_k)}, antes de que el arnés compacte): planificá el corte en el próximo "
                f"PUNTO SEGURO (nunca con editar.py/render/--aplicar corriendo); {corte}.")
    cp_txt = (f"checkpoint YA escrito: {cp} (completá la fila de cada agente)" if cp else
              f"checkpoint (`python {ESTE} --checkpoint {session_id}` + completá la fila de cada agente)")
    return (f"⛔ {base} (tope {_k(orden_k)}): en el PRÓXIMO PUNTO SEGURO, {cp_txt} y corte; {corte}. "
            f"Decíselo a Leandro en UNA línea. No arranques un tema nuevo en esta sesión.")


def mensaje_agente(n, est, agent_type):
    base = f"CONTEXTO {_k(est['ctx'])} · {est['pasos']} pasos"
    if n == 1:
        return (f"⏱ {base}: te acercás al tope del agente ({_k(AGENTE_ORDEN_K)} o {AGENTE_ORDEN_PASOS} pasos). "
                f"No abras temas nuevos; cerrá el paso en curso y encaminá la entrega.")
    if agent_type == "editor":
        return (f"⛔ TOPE DEL AGENTE ({base}): al terminar el comando en curso (nunca a mitad de editar.py, render o "
                f"--aplicar) escribí `<pieza>/_INFORME.json` PARCIAL (\"parcial\": true, \"quede_en\", \"falta\", "
                f"\"siguiente_comando\", archivos a medio hacer) y respondé UNA línea `<T> <pieza>: parcial — ver "
                f"_INFORME.json`. No sigas: el coordinador lanza otro editor que arranca desde ese parcial.")
    return (f"⛔ TOPE DEL AGENTE ({base}): terminá el comando en curso, dejá por escrito qué quedó hecho y qué falta "
            f"(archivo o respuesta final) y terminá. No sigas.")


def _salida_contexto(evento, texto):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": evento, "additionalContext": texto}},
                     ensure_ascii=True))     # 09-10: consola cp1252 (emoji/tildes)


def transcript_de_agente(transcript, agent_id):
    base = transcript[:-6] if transcript.lower().endswith(".jsonl") else transcript
    directo = os.path.join(base, "subagents", f"agent-{agent_id}.jsonl")
    if os.path.exists(directo):
        return directo
    # 24-10: los agentes de workflow viven en subagents/workflows/wf_*/agent-<id>.jsonl
    import glob
    hallados = glob.glob(os.path.join(glob.escape(base), "subagents", "**", f"agent-{glob.escape(str(agent_id))}.jsonl"),
                         recursive=True)
    return hallados[0] if hallados else directo


# ── checkpoint ──────────────────────────────────────────────────────────────────────────────────
def _texto_usuario(x):
    c = (x.get("message") or {}).get("content")
    if isinstance(c, str):
        t = c
    elif isinstance(c, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c):
            return None
        t = " ".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")
    else:
        return None
    t = t.strip()
    if not t or t.startswith(("<task-notification", "<system-reminder", "<local-command", "<command-",
                              "[SYSTEM NOTIFICATION", "Caveat:")) or x.get("isMeta"):
        return None
    return t


def _leer_sesion(transcript):
    """Pedidos de Leandro, agentes lanzados (id → descripción/tipo/tarea) y terminados."""
    pedidos, agentes, por_tool, terminados = [], {}, {}, {}
    with open(transcript, encoding="utf-8", errors="replace") as f:
        for l in f:
            if "<task-id>a" in l:
                for a, st in _fines(l.replace("\\n", "\n")):
                    terminados[a] = st
            try:
                x = json.loads(l)
            except ValueError:
                continue
            t = x.get("type")
            if t == "system" and x.get("subtype") == "compact_boundary":
                pedidos.append("— (compactación) —")
            if t == "assistant":
                for b in (x.get("message") or {}).get("content") or []:
                    if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "Agent":
                        i = b.get("input") or {}
                        tarea = re.match(r"\s*(\[TAREA:[^\]]*\])", i.get("prompt", ""))
                        por_tool[b.get("id")] = {"desc": i.get("description", ""),
                                                 "tipo": i.get("subagent_type", "general-purpose"),
                                                 "tarea": tarea.group(1) if tarea else ""}
            elif t == "user":
                c = (x.get("message") or {}).get("content")
                if isinstance(c, list):
                    for b in c:
                        if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("tool_use_id") in por_tool:
                            m = RE_AGENTE.search(json.dumps(b.get("content"), ensure_ascii=False))
                            if m:
                                agentes[m.group(1)] = por_tool[b["tool_use_id"]]
                txt = _texto_usuario(x)
                if txt:
                    pedidos.append(txt)
    return pedidos, agentes, terminados


def _ultima_accion(transcript, agent_id):
    p = transcript_de_agente(transcript, agent_id)
    ult = ""
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            for l in f:
                if '"tool_use"' not in l:
                    continue
                try:
                    x = json.loads(l)
                except ValueError:
                    continue
                for b in (x.get("message") or {}).get("content") or []:
                    if isinstance(b, dict) and b.get("type") == "tool_use":
                        i = b.get("input") or {}
                        ult = f"{b.get('name')}: {i.get('description') or i.get('command') or i.get('file_path') or ''}"
    except OSError:
        return "(sin transcript)"
    return ult.replace("\n", " ")[:140]


def _modulo(nombre, ruta):
    import importlib.util as _iu
    sp = _iu.spec_from_file_location(nombre, ruta)
    m = _iu.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _cola_de(transcript):
    """La última `_SIGUIENTE-SESION.md` nombrada en la sesión (28-10: así un FOUNDER-H66-H69 no cae en Downloads/R55)."""
    try:
        rc = _modulo("relevo_chat_cc", os.path.join(RAIZ, "scripts", "sistema", "relevo_chat.py"))
        return rc.ultima_cola(transcript, tope_mb=16)
    except Exception:  # noqa: BLE001
        return None


def _proyecto(pedidos, transcript=None):
    """La tanda/proyecto de la sesión: 1.º la carpeta de la última cola nombrada; si no, la tanda nombrada más
    recientemente en los pedidos que existe en Downloads (R<NN> o H<NN>, también dentro de «FOUNDER-H66-H69»)."""
    if transcript:
        cola = _cola_de(transcript)
        if cola:
            return cola.parent.name, str(cola.parent)
    cands = {}
    for raiz in (DOWNLOADS, os.path.join(DOWNLOADS, "FOUNDER")):
        try:
            for n in os.listdir(raiz):
                if os.path.isdir(os.path.join(raiz, n)) and not n.startswith((".", "_")):
                    cands.setdefault(n.lower(), os.path.join(raiz, n))
        except OSError:
            pass
    for txt in reversed(pedidos):
        for tok in re.findall(r"\b(?:FOUNDER-)?[RH]\d{1,3}(?:-[A-Z0-9]+)?\b", txt, re.I):
            t = tok.lower()
            for clave in (t, "founder-" + t):
                if clave in cands:
                    return os.path.basename(cands[clave]), cands[clave]
            suelto = re.sub(r"^founder-", "", t).split("-")[0]
            for clave in sorted(cands):
                if re.search(rf"(?<![a-z0-9]){re.escape(suelto)}(?![0-9])", clave):
                    return os.path.basename(cands[clave]), cands[clave]
    return None, os.path.join(DOWNLOADS, "_CHECKPOINTS")


def escribir_checkpoint(transcript, session_id, trigger="manual", custom="", con_estado=True):
    """`con_estado=False` (28-10): sin `estado_reno.py` (tarda hasta 45 s) → apto para hooks de 10 s."""
    t0 = time.time()
    est = actualizar(transcript)
    pedidos, agentes, terminados = _leer_sesion(transcript)
    nombre, carpeta = _proyecto(pedidos, transcript)
    os.makedirs(carpeta, exist_ok=True)
    ahora = _dt.datetime.now()
    ruta = os.path.join(carpeta, f"_CHECKPOINT-AUTO-{ahora:%d-%m-%H%M}.md")
    L = [f"# CHECKPOINT AUTOMÁTICO {ahora:%d-%m %H:%M} — {nombre or 'sin proyecto detectado'}",
         "",
         f"Sesión `{session_id}` · disparo `{trigger}` · contexto {_k(est['ctx'])} · {est['pasos']} pasos desde la "
         f"última compactación. Lo escribe `{ESTE}` desde el DISCO; ⛔ el modelo completa lo marcado «COMPLETAR».",
         ""]
    if custom:
        L += [f"Instrucciones del /compact: {custom}", ""]
    L += ["## Agentes de la sesión (reanudar con SendMessage al id, nunca relanzar)", "",
          "| id | tipo | tarea / descripción | estado | última acción | backup / cómo saber si terminó |",
          "|---|---|---|---|---|---|"]
    if not agentes:
        L.append("| — | | ninguno | | | |")
    for a, d in agentes.items():
        st = terminados.get(a)
        if st == "completed" or (not con_estado and time.time() - t0 > 5):     # hook de 10 s: no se pasa
            ult = "" if st == "completed" else "(sin leer: tiempo)"
        else:
            ult = _ultima_accion(transcript, a)
        if st == "completed" or ult.startswith("SubagentHandback"):
            estado, ult = "terminado", ""
        elif st == "stopped":
            estado = "⚠ CORTADO (reanudar con SendMessage)"
        elif st:
            estado = f"⚠ {st}"
        else:
            estado = "⏳ EN CURSO"
        L.append(f"| {a} | {d['tipo']} | {d['tarea']} {d['desc']} | {estado} | {ult} | COMPLETAR |")
    L += ["", "## Últimos pedidos de Leandro (más nuevo al final)", ""]
    for p in [p for p in pedidos if not p.startswith("— (")][-6:]:
        L.append("- " + p.replace("\n", " ")[:400])
    if nombre and not con_estado:
        L += ["", f"## Estado en disco: correr `python scripts/estado/estado_reno.py \"{carpeta}\"` (no se corrió acá)"]
    if nombre and con_estado:
        L += ["", f"## Estado en disco (`estado_reno.py {nombre}`)", "", "```"]
        try:
            r = subprocess.run([sys.executable, os.path.join(REPO, "scripts", "estado", "estado_reno.py"), carpeta],
                               capture_output=True, text=True, timeout=45, cwd=REPO,
                               creationflags=(0x08000000 if os.name == "nt" else 0),  # CREATE_NO_WINDOW: sin ventana
                               env=dict(os.environ, PYTHONUTF8="1"), encoding="utf-8", errors="replace")
            salida = (r.stdout or "").strip() or (r.stderr or "").strip().splitlines()[-1:] or ["(sin salida)"]
            L.append(salida if isinstance(salida, str) else "\n".join(salida))
        except Exception as e:  # noqa: BLE001 — el checkpoint no se cae por el estado
            L.append(f"(estado_reno no corrió: {e})")
        L.append("```")
    L += ["", "## COMPLETAR (el modelo, antes de seguir)", "",
          "- Preguntas abiertas a Leandro:", "- Pendientes y próximo paso:", "- Backups hechos (rutas):", ""]
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    with open(os.path.join(DIR_ESTADO, f"_checkpoint-{session_id}.txt"), "w", encoding="utf-8") as f:
        f.write(ruta)
    return ruta


# ── registro de mediciones a mano (09-10) ───────────────────────────────────────────────────────
# Cada medición queda en mediciones.jsonl; `scripts/analisis/mediciones_a_mano.py` la agrupa por patrón
# y dice QUÉ HACER (script que ya la cubre / candidato a flag). Cero salida al modelo; nunca rompe el hook.
def _registrar_medicion(cmd, sesion, agente, agent_type):
    try:
        os.makedirs(DIR_ESTADO, exist_ok=True)
        fila = {"t": _dt.datetime.now().isoformat(timespec="seconds"), "sesion": sesion,
                "agente": agente or "", "agent_type": agent_type or "", "cmd": cmd[:300]}
        with open(os.path.join(DIR_ESTADO, "mediciones.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(fila, ensure_ascii=False) + "\n")
    except Exception:
        pass


def _que_hacer(cmd):
    """Acción concreta para ESTE comando, desde las REGLAS de mediciones_a_mano.py (única fuente de «qué hacer»).
    Devuelve '' si no hay regla o algo falla; cuando la acción es «dejar» tampoco se dice nada. (09-10)"""
    try:
        import importlib.util as _iu
        sp = _iu.spec_from_file_location("mediciones_a_mano", os.path.join(REPO, "scripts", "analisis", "mediciones_a_mano.py"))
        m = _iu.module_from_spec(sp)
        sp.loader.exec_module(m)
        accion, _est = m.que_hacer(m.normalizar(cmd), 1)
        return "" if accion.startswith("dejar") else accion.replace("\n", " ")[:220]
    except Exception:
        return ""


# ── 28-10: compactación, relevo NON-STOP y medidor ──────────────────────────────────────────────
def _log_compact(d):
    """Qué claves trae un PreCompact/SessionStart (para saber si el de un subagente trae `agent_id`). Sin contenido."""
    try:
        os.makedirs(DIR_ESTADO, exist_ok=True)
        fila = {"t": _dt.datetime.now().isoformat(timespec="seconds"), "ev": d.get("hook_event_name"),
                "sid": d.get("session_id", "")[:8], "claves": sorted(d), "agent_id": d.get("agent_id"),
                "agent_type": d.get("agent_type"), "trigger": d.get("trigger"), "source": d.get("source")}
        with open(os.path.join(DIR_ESTADO, "compactaciones.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(fila, ensure_ascii=False) + "\n")
    except Exception:  # noqa: BLE001
        pass


def _relevo_nonstop(tr, sid, est):
    """NON-STOP con relevo (`nonstop.py on --relevo probar|on`) + corte + PUNTO SEGURO → chat nuevo (o su simulación).
    Una sola vez por sesión. Apagado por defecto (relevo off)."""
    try:
        ns = _modulo("nonstop_cc", os.path.join(RAIZ, "scripts", "sistema", "nonstop.py"))
        if not ns.activo():
            return None
        modo = ns.modo_relevo()
        if modo not in ("probar", "on"):
            return None
        seguro, _vivos_, _bg = punto_seguro(est, tr)
        if not seguro:
            return None
        rc = _modulo("relevo_chat_cc", os.path.join(RAIZ, "scripts", "sistema", "relevo_chat.py"))
        _ok, txt = rc.lanzar_relevo(tr, sid, modo)
        est["relevo"] = modo
        return txt
    except Exception:  # noqa: BLE001 — el relevo jamás rompe el hook
        return None


def _medidor(sid, agente):
    """Avisos del medidor de uso (una línea al cruzar 2× la vara o el 8/12 % del día; nunca en cada herramienta)."""
    if os.environ.get("MEDIDOR_OFF"):
        return ""
    try:
        mu = _modulo("medidor_uso_cc", os.path.join(RAIZ, "scripts", "comun", "medidor_uso.py"))
        return mu.evaluar(sid, agente) or ""
    except Exception:  # noqa: BLE001
        return ""


# ── 18-11: SIN MANOS (PreToolUse Bash|PowerShell) ───────────────────────────────────────────────
def _tanda_pieza(*textos):
    ts, t, p = _ts(), None, None
    for s in textos:
        s = str(s or "")
        m = ts.TANDA.search(s) if (ts and not t) else None
        if m:
            t = (f"R{m.group(1)}" if m.group(1) else f"H{m.group(2)}").upper()
        m = None if p else SM_PIEZA.search(s)
        if m:
            p = m.group(1).lower()
    return t or "<T>", p or "<p>"


def sin_manos(d):
    """None = pasa · str = por qué se rechaza. Rechaza SÓLO en la sesión PRINCIPAL (sin `agent_id`) que ya lanzó una
    EDICION/CORRECCION (`est["edicion"]`): editar.py/build/render/parche_ventana/etapa_pieza; ffmpeg/ffprobe, `python -c`
    sobre json/log y cat/tail/grep/Get-Content de json/log CON material de la tanda (H<NN>, FINAL CLAUDE, edit/, _logs/,
    _cel/, _INFORME, adN/; en el comando o en el cwd). Libres: subagentes, sesiones sin edición (Flow, /analizar-anuncio,
    HERRAMIENTA), git/echo, los scripts (entregar, pieza_info, estado_reno, muestra_rojo, ram_commit) y SIN_MANOS_OFF=1."""
    if os.environ.get("SIN_MANOS_OFF") or d.get("agent_id") or d.get("tool_name") not in ("Bash", "PowerShell"):
        return None
    cmd = str((d.get("tool_input") or {}).get("command", ""))
    if not cmd.strip() or SM_LIBRE.match(cmd):
        return None
    m = SM_EDITAR.search(cmd)
    cat, s = ("editar", m.group(1)) if m else (None, "")
    if not cat:
        cat = ("ff" if SM_FF.search(cmd) else "pyc" if (SM_PYC.search(cmd) and SM_DATOS.search(cmd))
               else "leer" if SM_LEER.search(cmd) else None)
        if not cat:
            return None
        cwd, ts = str(d.get("cwd") or ""), _ts()
        if not (SM_MATERIAL.search(cmd) or (ts and (ts.TANDA.search(cmd) or ts.TANDA.search(cwd)))):
            return None
    tr = d.get("transcript_path") or ""
    tag = actualizar(tr).get("edicion") if tr and os.path.exists(tr) else None
    if not tag:
        return None
    t, p = _tanda_pieza(cmd, d.get("cwd"), tag)
    return MSG_SIN_MANOS.format(tag=tag, que=SM_QUE[cat].format(s=s, t=t, p=p))


def _registrar_sin_manos(d, motivo):
    try:
        os.makedirs(DIR_ESTADO, exist_ok=True)
        fila = {"t": _dt.datetime.now().isoformat(timespec="seconds"), "sesion": d.get("session_id", ""),
                "cmd": str((d.get("tool_input") or {}).get("command", ""))[:300], "motivo": motivo[:200]}
        with open(os.path.join(DIR_ESTADO, "sin_manos.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(fila, ensure_ascii=False) + "\n")
    except Exception:  # noqa: BLE001
        pass


# ── despacho del evento ─────────────────────────────────────────────────────────────────────────
def hook():
    try:
        d = json.load(sys.stdin)
    except ValueError:
        return
    ev = d.get("hook_event_name", "")
    tr = d.get("transcript_path") or ""
    sid = d.get("session_id", "")
    if not tr or not os.path.exists(tr):
        return
    if ev == "PreToolUse":                     # 18-11 SIN MANOS: rechazo con el formato de candados.hook
        motivo = sin_manos(d)
        if motivo:
            _registrar_sin_manos(d, motivo)
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                     "permissionDecisionReason": motivo}}, ensure_ascii=True))
        return
    marca_pc = os.path.join(DIR_ESTADO, f"_precompact-{sid}.txt")
    if ev == "PreCompact":
        _log_compact(d)
        if d.get("agent_id"):
            return
        if d.get("trigger") == "auto":
            est = actualizar(tr)
            v = ventana_compactacion(est.get("modelo"))
            if v and est["ctx"] < v - PRECOMPACT_SUBAGENTE_MARGEN:
                return       # compacta un SUBAGENTE (trae la transcripción del padre): no es del coordinador
        ruta = escribir_checkpoint(tr, sid, d.get("trigger", ""), d.get("custom_instructions", ""))
        with open(marca_pc, "w", encoding="utf-8") as f:
            f.write(ruta)
        # 28-10: esta línea entra al RESUMEN de la compactación (la lee el modelo que resume): se deja en UNA.
        print(f"Checkpoint automático escrito: {ruta} — después de compactar, completá sus filas «COMPLETAR».")
        return
    if ev == "SessionStart":
        _log_compact(d)
        if d.get("agent_id"):
            return
        # 28-10: sólo tras un PreCompact DEL COORDINADOR (marca de un solo uso, ≤ 15 min). Antes, la compactación de
        # un subagente le anunciaba al agente el checkpoint del coordinador.
        try:
            with open(marca_pc, encoding="utf-8") as f:
                ruta = f.read().strip()
            vieja = time.time() - os.path.getmtime(marca_pc) > 15 * 60
            os.remove(marca_pc)
        except OSError:
            return
        if not vieja and os.path.exists(ruta):
            print(f"Se compactó la sesión. Checkpoint: {ruta} — leelo, completá «COMPLETAR» (agentes, pendientes) "
                  f"y seguí desde ahí; agentes en curso se reanudan con SendMessage, no se relanzan.")
        return
    agente = d.get("agent_id")
    if agente:
        tr = transcript_de_agente(tr, agente)
        if not os.path.exists(tr):
            return
    est = actualizar(tr)
    n = nivel(est["ctx"], est["pasos"], bool(agente), est.get("modelo"))
    texto = None
    if ev == "UserPromptSubmit" and not agente:
        if n:
            texto = mensaje_coordinador(n, est, sid)
    elif ev == "PostToolUse":
        repetir = AGENTE_REPETIR if agente else COORD_REPETIR
        if n > est["nivel_avisado"] or (n == 2 and est["pasos"] - est["pasos_aviso"] >= repetir):
            cp = None
            if not agente and n == 2 and est["nivel_avisado"] < 2:
                try:     # 28-10: al CRUZAR el corte, checkpoint YA (antes de que el arnés compacte)
                    cp = escribir_checkpoint(tr, sid, "corte", con_estado=False)
                except Exception:  # noqa: BLE001
                    cp = None
            texto = mensaje_agente(n, est, d.get("agent_type", "")) if agente else mensaje_coordinador(n, est, sid, cp)
            est["nivel_avisado"], est["pasos_aviso"] = n, est["pasos"]
        if not agente and n == 2 and not est.get("relevo"):
            r = _relevo_nonstop(tr, sid, est)
            if r:
                texto = f"{texto}\n{r}" if texto else r
    if ev in ("PostToolUse", "UserPromptSubmit"):
        med = _medidor(sid, agente)
        if med:
            texto = f"{texto}\n{med}" if texto else med
    if ev == "PostToolUse" and d.get("tool_name") in ("Bash", "PowerShell"):
        cmd = str((d.get("tool_input") or {}).get("command", ""))
        if RE_MEDICION.search(cmd) or RE_LEER.search(cmd):
            est["mediciones"] = est.get("mediciones", 0) + 1
            _registrar_medicion(cmd, sid, agente, d.get("agent_type", ""))
            if est["mediciones"] in MEDICION_AVISOS:
                que = _que_hacer(cmd)
                aviso = (f"🔎 {est['mediciones']}.ª medición A MANO en esta sesión (ffprobe/ffmpeg -i/python -c/cat de json o log). "
                         + (f"Para ESTA: {que}. " if que else "")
                         + "Catálogo: `pieza_info.py <T> <p> config|timeline|texto|media|informe|rojo|log|json <f>|probe <f>` · "
                         f"`estado_reno.py <T>` · `scripts/_RECETAS.md` · ranking con QUÉ HACER: {RANKING_MD}. "
                         "Lo que el cierre ya midió no se re-mide; si se repite, va a un script.")
                texto = f"{texto}\n{aviso}" if texto else aviso
    _guardar_estado(tr, est)
    if texto:
        _salida_contexto(ev, texto)


def probar(transcript, agente):
    est = _estado_vacio()
    vistos = {}

    def al_paso(p, c):
        n = nivel(c, p, agente)
        if n and n not in vistos:
            vistos[n] = (p, c)
    actualizar(transcript, al_paso, est)
    print(f"{os.path.basename(transcript)}: {est['pasos']} pasos (desde la última compactación), "
          f"contexto final {_k(est['ctx'])}")
    for n, nombre in ((1, "AVISO"), (2, "ORDEN")):
        if n in vistos:
            print(f"  {nombre} en el paso {vistos[n][0]} (contexto {_k(vistos[n][1])})")
        else:
            print(f"  {nombre}: no se dispara")


def _transcript_de_sesion(sid):
    p = os.path.join(PROYECTO_CC, f"{sid}.jsonl")
    if not os.path.exists(p):
        sys.exit(f"no existe {p}")
    return p


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if not a:
        try:
            hook()
        except Exception:  # noqa: BLE001 — un recordatorio jamás frena la sesión
            pass
    elif a[0] == "--probar" and len(a) >= 2:
        probar(a[1], "--agente" in a)
    elif a[0] == "--estado" and len(a) >= 2:
        trs = _transcript_de_sesion(a[1])
        e = actualizar(trs)
        av, co = umbrales_coord(e.get("modelo"))
        seguro, vv, bg = punto_seguro(e, trs)
        print(f"contexto {_k(e['ctx'])} · {e['pasos']} pasos · nivel {nivel(e['ctx'], e['pasos'], False, e.get('modelo'))}"
              f" · umbrales {_k(av)}/{_k(co)} (modelo {e.get('modelo') or '?'}, ventana "
              f"{ventana_compactacion(e.get('modelo')) or '—'}) · agentes en curso {len(vv)} · segundo plano {len(bg)}"
              f" · punto seguro {'sí' if seguro else 'no'}")
    elif a[0] == "--checkpoint" and len(a) >= 2:
        print(escribir_checkpoint(_transcript_de_sesion(a[1]), a[1]))
    else:
        print(__doc__)
