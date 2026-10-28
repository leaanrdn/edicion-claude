# -*- coding: utf-8 -*-
"""CHAT INACTIVO (recordatorio automático, UserPromptSubmit; 28-10, orden de Leandro: «sesiones con más de 1,5 h
inactivas se deben cerrar»).

Si el chat lleva más de 90 min sin actividad, el mensaje NO entra: se escribe el checkpoint (el de
`control_contexto.py`, sin estado_reno), se abre una pestaña NUEVA de la extensión con el prompt PRECARGADO
(`vscode://anthropic.claude-code/open?prompt=…`, con `os.startfile`: sin ventana de consola) y se contesta
«Chat inactivo X h: seguí en un chat nuevo». El prompt = 1.ª línea de la cola de la tanda nombrada en el chat; si no
hay cola, «Leé <checkpoint> y seguí».

Actividad = el `timestamp` del último mensaje del modelo o resultado de herramienta (NO el mtime del .jsonl: el
mensaje nuevo ya está escrito cuando corre el hook) o el último cambio de un subagente de la sesión.
Además: un chat RELEVADO por el NON-STOP (`relevo_chat.py`) contesta «seguí en la sesión <id>».

Apagar: variable de entorno CHAT_INACTIVO_OFF=1 o sacar la entrada de `.claude/settings.json`.
Pasar igual: empezar el mensaje con «#seguir». Minutos: CHAT_INACTIVO_MIN (90).
Cualquier error → deja pasar.
"""
import datetime as _dt
import glob
import importlib.util
import json
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
DIR_ESTADO = os.environ.get("CONTROL_CONTEXTO_DIR") or os.path.expanduser(r"~/.claude/control_contexto")
LIMITE_MIN = float(os.environ.get("CHAT_INACTIVO_MIN") or 90)
REABRIR_MIN = 10            # dentro de 10 min no se abre otra pestaña por el mismo chat


def _modulo(nombre, ruta):
    sp = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _epoch(ts):
    try:
        return _dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def ultima_actividad(transcript):
    """Epoch del último paso del modelo / resultado de herramienta (lee la cola del .jsonl: 2 MB, si no 16 MB) o del
    último cambio de un subagente de la sesión. None = el chat no tiene ningún paso del modelo."""
    t = None
    try:
        tam = os.path.getsize(transcript)
        for bloque in (2 << 20, 16 << 20):
            with open(transcript, "rb") as f:
                f.seek(max(0, tam - bloque))
                datos = f.read()
            for raw in reversed(datos.split(b"\n")):
                if b'"type":"assistant"' not in raw and b'"tool_result"' not in raw:
                    continue
                try:
                    x = json.loads(raw)
                except ValueError:
                    continue
                es_paso = x.get("type") == "assistant" or (
                    x.get("type") == "user" and isinstance((x.get("message") or {}).get("content"), list)
                    and any(isinstance(b, dict) and b.get("type") == "tool_result" for b in x["message"]["content"]))
                if es_paso:
                    t = _epoch(x.get("timestamp"))
                    if t:
                        break
            if t or bloque >= tam:
                break
    except OSError:
        return None
    base = transcript[:-6] if transcript.lower().endswith(".jsonl") else transcript
    for p in glob.glob(os.path.join(glob.escape(base), "subagents", "*.jsonl")) + \
            glob.glob(os.path.join(glob.escape(base), "subagents", "workflows", "*", "*.jsonl")):
        try:
            m = os.path.getmtime(p)
        except OSError:
            continue
        if t is not None and m > t:
            t = m
    return t


def _bloquear(motivo):
    print(json.dumps({"decision": "block", "reason": motivo}, ensure_ascii=True))


def decidir(d, ahora=None):
    """None = deja pasar; str = motivo del bloqueo. Con efectos: checkpoint + pestaña (una vez cada 10 min)."""
    ahora = ahora or time.time()
    if os.environ.get("CHAT_INACTIVO_OFF") or d.get("agent_id"):
        return None
    prompt = str(d.get("prompt") or "").lstrip()
    if prompt.startswith(("#seguir", "/")):
        return None
    tr, sid = d.get("transcript_path") or "", d.get("session_id") or ""
    if not tr or not os.path.exists(tr):
        return None
    rc = _modulo("relevo_chat_ci", os.path.join(RAIZ, "scripts", "sistema", "relevo_chat.py"))
    mk = rc.marca(sid) if sid else None
    if mk:
        return (f"Este chat quedó RELEVADO por el NON-STOP ({mk.get('t', '')}): seguí en la sesión {mk.get('nuevo')} "
                f"(«{mk.get('nombre', '')}»). Para escribir igual acá: empezá el mensaje con #seguir.")
    t = ultima_actividad(tr)
    if t is None or ahora - t <= LIMITE_MIN * 60:
        return None
    horas = f"{(ahora - t) / 3600:.1f}".replace(".", ",")
    marca = os.path.join(DIR_ESTADO, f"inactivo-{sid}.json")
    previo = None
    try:
        with open(marca, encoding="utf-8") as f:
            previo = json.load(f)
        if ahora - float(previo.get("t", 0)) > REABRIR_MIN * 60:
            previo = None
    except (OSError, ValueError):
        previo = None
    if previo:
        cp, nuevo, abierta = previo.get("cp", ""), previo.get("prompt", ""), False
    else:
        cp = ""
        try:
            cc = _modulo("control_contexto_ci", os.path.join(AQUI, "control_contexto.py"))
            cp = cc.escribir_checkpoint(tr, sid, "inactivo", con_estado=False)
        except Exception:  # noqa: BLE001
            cp = ""
        cola = rc.ultima_cola(tr, tope_mb=16)
        nuevo = rc.primera_linea(rc.leer_cola(cola)) if cola else ""
        if not nuevo:
            nuevo = f"Leé {cp} y seguí." if cp else "Leé el último _CHECKPOINT-AUTO de la tanda y seguí."
        abierta = rc.abrir_pestana(nuevo)
        try:
            os.makedirs(DIR_ESTADO, exist_ok=True)
            with open(marca, "w", encoding="utf-8") as f:
                json.dump({"t": ahora, "cp": cp, "prompt": nuevo}, f, ensure_ascii=False)
        except OSError:
            pass
    donde = ("Ya abrí una pestaña nueva con el prompt precargado" if abierta else
             "Abrí una pestaña nueva de Claude Code y pegá")
    return (f"Chat inactivo {horas} h: seguí en un chat nuevo. {donde}: «{nuevo[:160]}»"
            + (f" (checkpoint {cp})" if cp else "") + ". Para escribir igual acá: empezá el mensaje con #seguir.")


def hook():
    try:
        d = json.load(sys.stdin)
    except ValueError:
        return
    motivo = decidir(d)
    if motivo:
        _bloquear(motivo)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        hook()
    except Exception:  # noqa: BLE001 — un recordatorio jamás frena la sesión por un error propio
        pass
