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

RE_TANDA = re.compile(r"\b((?:FOUNDER-)?[HR]\d{2,3}(?:-[\w]+)*)", re.I)
RE_PIEZA = re.compile(r"\b(ad\d+|c\d+)\b", re.I)


def proceso_de(cmd):
    m = re.search(r"([\w-]+)\.py\b", cmd)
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
    escribir({"tipo": "agente", "tanda": t, "pieza": p, "proceso": tarea[:160],
              "agente": ev.get("agent_id"), "agent_type": ev.get("agent_type"),
              "ini": ini.strftime("%Y-%m-%d %H:%M:%S") if ini else None, "fin": ahora(),
              "seg": round((fin - ini).total_seconds(), 1) if ini else None,
              "sesion": (ev.get("session_id") or "")[:8]})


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
    if nombre != "PostToolUse":
        return
    try:
        with open(marca, encoding="utf-8") as f:
            t0 = float(f.read())
        os.remove(marca)
    except Exception:
        return
    seg = time.time() - t0
    cmd = (ev.get("tool_input") or {}).get("command", "")
    t, p = tanda_pieza(cmd)
    escribir({"tipo": "comando", "tanda": t, "pieza": p, "proceso": proceso_de(cmd),
              "ini": dt.datetime.fromtimestamp(t0).strftime("%Y-%m-%d %H:%M:%S"), "fin": ahora(),
              "seg": round(seg, 1), "agente": ev.get("agent_id"),
              "sesion": (ev.get("session_id") or "")[:8], "cmd": cmd[:240]})


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
