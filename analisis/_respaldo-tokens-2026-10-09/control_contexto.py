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
COORD_AVISO_K, COORD_AVISO_PASOS = 200_000, 80
COORD_ORDEN_K, COORD_ORDEN_PASOS = 250_000, 100
COORD_REPETIR = 15            # nivel 2: recordar cada N pasos (PostToolUse)
# Subagentes (Sonnet). Medido 08-10 sobre 214 agentes de 6 días: 16 pasan 150 pasos/380 k y gastan
# 275 M de 2.564 M DESPUÉS de ese punto (ctx mediano en el paso 150: 345 k).
AGENTE_AVISO_K, AGENTE_AVISO_PASOS = 320_000, 120
AGENTE_ORDEN_K, AGENTE_ORDEN_PASOS = 380_000, 150
AGENTE_REPETIR = 10

PROYECTO_CC = os.path.expanduser(r"~/.claude/projects/c--Users-user-Downloads-EdicionClaude")
DIR_ESTADO = os.path.expanduser(r"~/.claude/control_contexto")
DOWNLOADS = r"C:\Users\user\Downloads"
REPO = os.path.join(DOWNLOADS, "EdicionClaude")
ESTE = ".claude/hooks/control_contexto.py"

RE_AGENTE = re.compile(r"agentId: (a[0-9a-f]{16})")
RE_STATUS = re.compile(r"<status>(\w+)</status>")
RE_TASK = re.compile(r"<task-id>(a[0-9a-f]{16})</task-id>")


def _fines(txt):
    """[(agent_id, status)] de los <task-notification>. Llegan como líneas `queue-operation`/`attachment`
    (no `user`), y un mismo aviso puede traer VARIOS task-id antes de un solo <status> (08-10, b2bdab36:
    «2 background agents didn't finish…» → stopped)."""
    out = []
    partes = RE_STATUS.split(txt)
    for seg, st in zip(partes[0::2], partes[1::2]):
        if st in ("completed", "failed", "killed", "stopped"):
            out += [(a, st) for a in RE_TASK.findall(seg[-2000:])]
    return out


# ── lectura incremental del transcript ──────────────────────────────────────────────────────────
def _estado_vacio():
    return {"offset": 0, "pasos": 0, "ctx": 0, "ultimo_id": None, "lanzados": [], "terminados": [],
            "nivel_avisado": 0, "pasos_aviso": 0}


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
    if b'"compact_boundary"' in raw:
        try:
            x = json.loads(raw)
        except ValueError:
            return
        if x.get("type") == "system" and x.get("subtype") == "compact_boundary":
            est.update(pasos=0, ultimo_id=None, nivel_avisado=0, pasos_aviso=0)
        return
    if b'"type":"assistant"' in raw:
        try:
            x = json.loads(raw)
        except ValueError:
            return
        if x.get("type") != "assistant":
            return
        m = x.get("message") or {}
        mid = m.get("id")
        ctx = _uso(m)
        if ctx:
            est["ctx"] = ctx
        if mid and mid != est["ultimo_id"]:
            est["ultimo_id"] = mid
            est["pasos"] += 1
            if al_paso:
                al_paso(est["pasos"], est["ctx"])
        return
    if b"agentId: a" in raw or b"<task-id>a" in raw:
        txt = raw.decode("utf-8", "replace").replace("\\n", "\n")
        for a in RE_AGENTE.findall(txt):
            if a not in est["lanzados"]:
                est["lanzados"].append(a)
        for a, _st in _fines(txt):
            if a not in est["terminados"]:
                est["terminados"].append(a)


def actualizar(transcript, al_paso=None, est=None):
    est = est or _leer_estado(transcript)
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
def nivel(ctx, pasos, agente):
    if agente:
        if ctx >= AGENTE_ORDEN_K or pasos >= AGENTE_ORDEN_PASOS:
            return 2
        return 1 if (ctx >= AGENTE_AVISO_K or pasos >= AGENTE_AVISO_PASOS) else 0
    if ctx >= COORD_ORDEN_K or pasos >= COORD_ORDEN_PASOS:
        return 2
    return 1 if (ctx >= COORD_AVISO_K or pasos >= COORD_AVISO_PASOS) else 0


def _k(ctx):
    return f"{round(ctx / 1000)} k"


def mensaje_coordinador(n, est, session_id):
    vivos = [a for a in est["lanzados"] if a not in est["terminados"]]
    corte = (f"hay {len(vivos)} agente(s) en curso → pedile a Leandro `/compact` (los agentes siguen y avisan)"
             if vivos else "sin agentes en curso → checkpoint y SESIÓN NUEVA (cola `_SIGUIENTE-SESION.md` + `estado_reno.py`)")
    base = f"CONTEXTO {_k(est['ctx'])} · {est['pasos']} pasos"
    if n == 1:
        return (f"⏱ {base}: planificá el corte en el próximo PUNTO SEGURO (nunca con editar.py/render/--aplicar "
                f"corriendo); {corte}.")
    return (f"⛔ {base} (tope {_k(COORD_ORDEN_K)}/{COORD_ORDEN_PASOS}): en el PRÓXIMO PUNTO SEGURO, checkpoint "
            f"(`python {ESTE} --checkpoint {session_id}` + completá la fila de cada agente) y corte; {corte}. "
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
                     ensure_ascii=False))


def transcript_de_agente(transcript, agent_id):
    base = transcript[:-6] if transcript.lower().endswith(".jsonl") else transcript
    return os.path.join(base, "subagents", f"agent-{agent_id}.jsonl")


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


def _proyecto(pedidos):
    """La tanda/proyecto nombrado más recientemente en los pedidos que existe en Downloads."""
    cands = {}
    for raiz in (DOWNLOADS, os.path.join(DOWNLOADS, "FOUNDER")):
        try:
            for n in os.listdir(raiz):
                if os.path.isdir(os.path.join(raiz, n)) and not n.startswith((".", "_")):
                    cands.setdefault(n.lower(), os.path.join(raiz, n))
        except OSError:
            pass
    for txt in reversed(pedidos):
        for tok in re.findall(r"\b(?:FOUNDER-)?R\d{1,3}(?:-[A-Z]+)?\b", txt, re.I):
            for clave in (tok.lower(), "founder-" + tok.lower()):
                if clave in cands:
                    return os.path.basename(cands[clave]), cands[clave]
    return None, os.path.join(DOWNLOADS, "_CHECKPOINTS")


def escribir_checkpoint(transcript, session_id, trigger="manual", custom=""):
    est = actualizar(transcript)
    pedidos, agentes, terminados = _leer_sesion(transcript)
    nombre, carpeta = _proyecto(pedidos)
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
        ult = _ultima_accion(transcript, a) if st != "completed" else ""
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
    if nombre:
        L += ["", f"## Estado en disco (`estado_reno.py {nombre}`)", "", "```"]
        try:
            r = subprocess.run([sys.executable, os.path.join(REPO, "scripts", "estado", "estado_reno.py"), carpeta],
                               capture_output=True, text=True, timeout=45, cwd=REPO,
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
    if ev == "PreCompact":
        ruta = escribir_checkpoint(tr, sid, d.get("trigger", ""), d.get("custom_instructions", ""))
        print(f"Checkpoint automático escrito: {ruta} — después de compactar, completá sus filas «COMPLETAR».")
        return
    if ev == "SessionStart":
        try:
            with open(os.path.join(DIR_ESTADO, f"_checkpoint-{sid}.txt"), encoding="utf-8") as f:
                ruta = f.read().strip()
        except OSError:
            return
        if os.path.exists(ruta) and time.time() - os.path.getmtime(ruta) < 3 * 3600:
            print(f"Se compactó la sesión. Checkpoint: {ruta} — leelo, completá «COMPLETAR» (agentes, pendientes) "
                  f"y seguí desde ahí; agentes en curso se reanudan con SendMessage, no se relanzan.")
        return
    agente = d.get("agent_id")
    if agente:
        tr = transcript_de_agente(tr, agente)
        if not os.path.exists(tr):
            return
    est = actualizar(tr)
    n = nivel(est["ctx"], est["pasos"], bool(agente))
    texto = None
    if ev == "UserPromptSubmit" and not agente:
        if n:
            texto = mensaje_coordinador(n, est, sid)
    elif ev == "PostToolUse":
        repetir = AGENTE_REPETIR if agente else COORD_REPETIR
        if n > est["nivel_avisado"] or (n == 2 and est["pasos"] - est["pasos_aviso"] >= repetir):
            texto = mensaje_agente(n, est, d.get("agent_type", "")) if agente else mensaje_coordinador(n, est, sid)
            est["nivel_avisado"], est["pasos_aviso"] = n, est["pasos"]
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
        e = actualizar(_transcript_de_sesion(a[1]))
        print(f"contexto {_k(e['ctx'])} · {e['pasos']} pasos · nivel {nivel(e['ctx'], e['pasos'], False)} · "
              f"agentes en curso {len([x for x in e['lanzados'] if x not in e['terminados']])}")
    elif a[0] == "--checkpoint" and len(a) >= 2:
        print(escribir_checkpoint(_transcript_de_sesion(a[1]), a[1]))
    else:
        print(__doc__)
