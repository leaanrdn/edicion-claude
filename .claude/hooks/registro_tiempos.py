# -*- coding: utf-8 -*-
"""REGISTRO AUTOMATICO DE TIEMPOS DE CADA PROCESO (recordatorio automatico; Leandro 20-10: «necesito SI O SI
se registren los tiempos de CADA PROCESO en la proxima renovada»).

Por que: en H59/H60 `_tiempos.jsonl` quedo VACIO (dependia de que alguien corriera `tiempos_founder.py --marca`)
y los logs de `_logs/` se pisan y no tienen hora -> los tiempos por paso hubo que reconstruirlos de los transcripts.
Ahora nada depende de acordarse:
  PreToolUse  (Bash|PowerShell) -> guarda la hora de inicio del comando.
  PostToolUse (Bash|PowerShell) -> una linea en analisis/_tiempos/procesos.jsonl (tanda, pieza, proceso, seg).
  SubagentStop                  -> una linea con el agente entero (su [TAREA: ...], inicio, fin, seg).
Los pasos INTERNOS de editar.py (build, subs, cartel, fx, cierre) los escribe editar.py en
<tanda>/_logs/_tiempos_pasos.jsonl. Informe: `python scripts/estado/tiempos_procesos.py <T>`.
Nunca frena nada: cualquier error se traga; sin stdout (no entra al contexto).
"""
import datetime as dt
import json
import os
import re
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIR = os.path.join(RAIZ, "analisis", "_tiempos")
ESTADO = os.path.join(DIR, "_en_curso")
LOG = os.path.join(DIR, "procesos.jsonl")

RE_TANDA = re.compile(r"\b((?:FOUNDER-)?[HR]\d{2,3}(?:-(?!CRUDOS\b)[\w]+)*)", re.I)   # 24-10: sin el sufijo -CRUDOS
RE_PIEZA = re.compile(r"(?<![-\w])(ad\d+|c\d+)\b", re.I)   # 24-10: «cut -c1-80» ya no es la pieza c1
# 24-10: comandos de lectura: si el comando EMPIEZA con uno, el .py que menciona es un argumento, no una corrida
RE_LECTURA = re.compile(r"^\s*(?:cd\s+\S+\s*(?:&&|;)\s*)?(?:\w+=\S*\s+)*(?:grep|sed|cat|head|tail|ls|rg|wc|find|echo)\b")


def proceso_de(cmd):
    m = None if RE_LECTURA.match(cmd) else re.search(r"([\w-]+)\.py\b", cmd)
    if m:
        nombre = m.group(1)
        if nombre == "editar":
            for flag in ("--solo", "--desde", "--hasta"):
                f = re.search(flag + r"\s+(\S+)", cmd)
                if f:
                    nombre += f" {flag[2:]} {f.group(1)}"
        return nombre
    m = re.match(r"\s*(?:cd\s+\S+\s*(?:&&|;)\s*)?([\w.-]+)", cmd)
    return m.group(1) if m else "?"


def tanda_pieza(texto):
    t = RE_TANDA.search(texto or "")
    p = RE_PIEZA.search(texto or "")
    return (t.group(1) if t else None), (p.group(1).lower() if p else None)


def escribir(fila):
    os.makedirs(DIR, exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(fila, ensure_ascii=False) + "\n")


def ahora():
    return dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def eqm_agente(ruta, tope_s=6):
    """28-10 (control de gasto): EQ_MODELO del agente entero, en M (la cuenta de `transcripts_claude.unidades`, un
    mensaje por message.id). Así `procesos.jsonl` lleva tiempo Y tokens y `vara_actualizar.py` recalcula la vara.
    None si tarda más de `tope_s` o algo falla (el hook tiene 10 s)."""
    try:
        if os.path.join(RAIZ, "scripts") not in sys.path:
            sys.path.insert(0, os.path.join(RAIZ, "scripts"))
        from comun import transcripts_claude as TC
        t0, vistos, msgs = time.time(), set(), []
        with open(ruta, "rb") as f:
            for raw in f:
                if b'"usage"' not in raw or b'"assistant"' not in raw:
                    continue
                m = (json.loads(raw).get("message") or {})
                mid = m.get("id")
                if not mid or mid in vistos or not m.get("usage"):
                    continue
                vistos.add(mid)
                msgs.append({"usage": m["usage"], "modelo": m.get("model")})
                if time.time() - t0 > tope_s:
                    return None
        return round(TC.unidades(msgs)["eq_modelo"] / 1e6, 3)
    except Exception:
        return None


def subagente(ev):
    ruta = ev.get("agent_transcript_path") or ""
    tarea, ini = "", None
    try:
        with open(ruta, encoding="utf-8") as f:
            for i, ln in enumerate(f):
                e = json.loads(ln)
                if ini is None and e.get("timestamp"):
                    ini = dt.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).astimezone()
                c = (e.get("message") or {}).get("content")
                if not tarea and e.get("type") == "user":
                    txt = c if isinstance(c, str) else " ".join(
                        b.get("text", "") for b in (c or []) if isinstance(b, dict))
                    m = re.search(r"\[TAREA:[^\]]*\]", txt)
                    tarea = m.group(0) if m else txt[:120]
                if tarea and ini:
                    break
    except Exception:
        pass
    fin = dt.datetime.now().astimezone()
    t, p = tanda_pieza(tarea)
    fila = {"tipo": "agente", "tanda": t, "pieza": p, "proceso": tarea[:160],
            "agente": ev.get("agent_id"), "agent_type": ev.get("agent_type"),
            "ini": ini.strftime("%Y-%m-%d %H:%M:%S") if ini else None, "fin": ahora(),
            "seg": round((fin - ini).total_seconds(), 1) if ini else None,
            "sesion": (ev.get("session_id") or "")[:8]}
    eqm = eqm_agente(ruta) if ruta else None          # 28-10: tokens del agente (M de EQ_MODELO)
    if eqm is not None:
        fila["eqm"] = eqm
    if "/workflows/" in ruta.replace("\\", "/"):
        fila["wf"] = True
    escribir(fila)


def main():
    try:
        ev = json.loads(sys.stdin.read() or "{}")
    except Exception:
        return
    nombre = ev.get("hook_event_name")
    if nombre == "SubagentStop":
        subagente(ev)
        return
    if ev.get("tool_name") not in ("Bash", "PowerShell"):
        return
    uid = ev.get("tool_use_id") or ""
    if not uid:
        return
    os.makedirs(ESTADO, exist_ok=True)
    marca = os.path.join(ESTADO, re.sub(r"[^\w-]", "_", uid))
    if nombre == "PreToolUse":
        with open(marca, "w", encoding="utf-8") as f:
            f.write(str(time.time()))
        return
    if nombre not in ("PostToolUse", "PostToolUseFailure"):
        return
    fallo = nombre == "PostToolUseFailure"
    try:
        with open(marca, encoding="utf-8") as f:
            t0 = float(f.read())
        os.remove(marca)
    except Exception:
        return
    seg = time.time() - t0
    dur = ev.get("duration_ms")
    if fallo and isinstance(dur, (int, float)):
        seg = dur / 1000.0
    cmd = (ev.get("tool_input") or {}).get("command", "")
    t, p = tanda_pieza(cmd)
    fila = {"tipo": "comando", "tanda": t, "pieza": p, "proceso": proceso_de(cmd),
            "ini": dt.datetime.fromtimestamp(t0).strftime("%Y-%m-%d %H:%M:%S"), "fin": ahora(),
            "seg": round(seg, 1), "agente": ev.get("agent_id"), "tool_use_id": uid,
            "sesion": (ev.get("session_id") or "")[:8], "cmd": cmd[:240]}
    if fallo:
        # 1.ª línea de «error» = «Exit code N»; sin número -> rc null (campos del payload todos opcionales)
        err = ev.get("error")
        primera = (err if isinstance(err, str) else "").lstrip().split("\n", 1)[0]
        m = re.match(r"Exit code\s+(-?\d+)", primera, re.I)
        fila["rc"] = int(m.group(1)) if m else None
        fila["fallo"] = True
        if ev.get("is_interrupt"):
            fila["interrumpido"] = True
    escribir(fila)


if __name__ == "__main__":
    try:
        main()
    except BaseException:       # corre en TODAS las sesiones: jamás bloquea, rc 0 y sin salida
        pass
    sys.exit(0)
