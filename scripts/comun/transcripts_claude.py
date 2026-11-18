# -*- coding: utf-8 -*-
"""transcripts_claude.py — UNA sola lectura de las transcripciones de Claude Code para todos los medidores de tokens (auditoría 24-10).

Antes 6 medidores filtraban `p.parent.name == 'subagents'` y NO veían los agentes de workflow
(`<sesion>/subagents/workflows/wf_<id>/agent-*.jsonl`): H61 daba «0,0 M» cuando lo real eran ≈66 M.

Tres layouts bajo BASE:
    <sesion>.jsonl                                          tipo 'coordinador'
    <sesion>/subagents/agent-<id>.jsonl (+ .meta.json)      tipo 'agente'
    <sesion>/subagents/workflows/wf_<id>/agent-<id>.jsonl   tipo 'agente_wf'

API (sin side effects al importar):
    iter_transcripts(base=None) -> dict {path, tipo, sesion, agent_id, wf_id, meta}
    es_agente(p)                -> bool
    pedido_inicial(p) / tarea(p)-> texto del 1.er user sin el preámbulo de workflow (salteando el relevo «user request»)
                                   / (TIPO, pieza) del [TAREA: TIPO · pieza]
    mensajes(p, desde, hasta)   -> assistant DEDUPLICADOS por message.id (el mismo id viene repetido, una línea por bloque)
    unidades(msgs)              -> {crudo, eq, eq_modelo, pasos, in, cw, cw_1h, cw_5m, cr, out, por_modelo}
    piezas(textos)              -> set de adN/cN distintos (las continuaciones no cuentan como piezas)
"""
import json
import os
import re
from datetime import datetime
from pathlib import Path

BASE = Path(os.environ.get("CLAUDE_TRANSCRIPTS_DIR")
            or r"C:\Users\user\.claude\projects\c--Users-user-Downloads-EdicionClaude")

# ESTIMADO, relativo a Sonnet (1.0): Opus 5/3, Haiku 1/3. Sólo para eq_modelo.
PRECIO_REL = {"sonnet": 1.0, "opus": 5 / 3, "haiku": 1 / 3}

_PIEZA = re.compile(r"(?<![-\w])(ad\d+|c\d+)\b", re.I)
_TAREA = re.compile(r"\[TAREA:\s*([A-ZÁÉÍÓÚÑ_]+)\s*[·\-]\s*([^\]]*?)\s*\]")


def _base(base):
    return Path(base) if base else Path(os.environ.get("CLAUDE_TRANSCRIPTS_DIR") or BASE)


def es_agente(p):
    p = Path(p)
    return "subagents" in p.parts and p.name.startswith("agent-") and p.suffix == ".jsonl"


def _meta(p):
    m = p.with_suffix(".meta.json")
    try:
        return json.loads(m.read_text(encoding="utf-8")) if m.is_file() else {}
    except Exception:
        return {}


# 06-11 (réplicas LEAN H70-H73): una sesión abierta desde la carpeta de usuario (VS Code en C:/Users/user) guarda su
# transcripción en `C--Users-user`, no en la de EdicionClaude → costo_renovacion daba «ninguna transcripción la nombra»
# y fijaba la base con H70 ≈ 0. Sin base explícita ni CLAUDE_TRANSCRIPTS_DIR se recorren las dos (la extra pesa ~0,6 GB).
EXTRA_DIRS = [Path("C:/Users/user/.claude/projects/C--Users-user")]


def _raices(base):
    if base or os.environ.get("CLAUDE_TRANSCRIPTS_DIR"):
        return [_base(base)]
    return [BASE] + [d for d in EXTRA_DIRS if d != BASE]


def iter_transcripts(base=None):
    """Cada .jsonl bajo `base` clasificado por layout (ver docstring del módulo). Sin `base` ni env: BASE + EXTRA_DIRS."""
    for b in _raices(base):
        if b.is_dir():
            yield from _iter_una(b)


def _iter_una(b):
    for p in sorted(b.rglob("*.jsonl")):
        rel = p.relative_to(b).parts
        d = {"path": p, "tipo": "coordinador", "sesion": rel[0] if len(rel) > 1 else p.stem,
             "agent_id": None, "wf_id": None, "meta": {}}
        if es_agente(p):
            d["agent_id"] = p.stem[len("agent-"):]
            d["meta"] = _meta(p)
            wf = [x for x in p.parts if x.startswith("wf_")]
            d["tipo"], d["wf_id"] = ("agente_wf", wf[-1]) if wf else ("agente", None)
        yield d


def _lineas(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        for ln in f:
            try:
                yield json.loads(ln)
            except Exception:
                continue


def _texto(content):
    if isinstance(content, str):
        return content
    return "\n".join(c.get("text", "") for c in (content or []) if isinstance(c, dict) and c.get("type") == "text")


_RELEVO = re.compile(r"^\[Workflow harness\W+user request\]", re.I)


def _desindentar(t):
    return "\n".join(l[2:] if l.startswith("  ") else l for l in t.split("\n"))


def pedido_inicial(p):
    """Texto del 1.er mensaje user SIN el preámbulo «[Workflow harness — computed task]…» (llega hasta la línea
    «The computed task text follows:»; el resto viene indentado 2 espacios, se des-indenta).
    28-10: los workflows nuevos mandan ANTES otro mensaje, «[Workflow harness — user request]» (el pedido de Leandro
    retransmitido, sin [TAREA]); la tarea computada llega en el 2.º. Se saltea el relevo (si no hay 2.º, queda el relevo)."""
    relevo = None
    for d in _lineas(p):
        if d.get("type") != "user":
            continue
        t = _texto((d.get("message") or {}).get("content"))
        if t.startswith("[Workflow harness"):
            m = re.search(r"computed task text follows:[ \t]*\n", t)
            if not m and _RELEVO.match(t):
                if relevo is None:
                    relevo = _desindentar(t.split("\n", 1)[-1]).strip()
                continue
            t = t[m.end():] if m else t.split("\n", 1)[-1]
            t = _desindentar(t)
        return t.strip()
    return relevo or ""


def tarea(p):
    """(TIPO, pieza) del rótulo `[TAREA: TIPO · pieza]` del pedido inicial; (None, None) si no está."""
    m = _TAREA.search(pedido_inicial(p))
    return (m.group(1), m.group(2)) if m else (None, None)


def _ts(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except Exception:
        return None


def _aware(dt):
    """datetime naive = hora local de la máquina; aware queda como está."""
    return dt.astimezone() if dt.tzinfo is None else dt


def mensajes(p, desde=None, hasta=None):
    """Mensajes assistant con usage, deduplicados por message.id: [{id, ts (aware, hora local), modelo, usage}].
    desde/hasta: datetimes (naive = hora local AR de la máquina, o aware); ventana [desde, hasta)."""
    d0 = _aware(desde) if desde else None
    d1 = _aware(hasta) if hasta else None
    vistos, out = set(), []
    for d in _lineas(p):
        m = d.get("message") or {}
        if d.get("type") != "assistant" or not m.get("usage"):
            continue
        mid = m.get("id") or d.get("uuid")
        if mid in vistos:
            continue
        vistos.add(mid)
        ts = _ts(d.get("timestamp"))
        ts = ts.astimezone() if ts else None
        if (d0 or d1) and ts is None:
            continue
        if (d0 and ts < d0) or (d1 and ts >= d1):
            continue
        out.append({"id": mid, "ts": ts, "modelo": m.get("model") or "", "usage": m["usage"]})
    return out


def _precio(modelo):
    m = (modelo or "").lower()
    for k, v in PRECIO_REL.items():
        if k in m:
            return v
    return 1.0


def _desglose(u):
    cw = u.get("cache_creation_input_tokens", 0) or 0
    cc = u.get("cache_creation") or {}
    h1 = cc.get("ephemeral_1h_input_tokens", 0) or 0
    m5 = cc.get("ephemeral_5m_input_tokens", 0) or 0
    if h1 + m5 < cw:                      # sin desglose (o incompleto): el resto cuenta como 5 min
        m5 += cw - h1 - m5
    return cw, h1, m5


def unidades(msgs):
    """Totales de una lista de `mensajes()`. CRUDO = in+cw+cr+out. EQ = fórmula de costo_agentes.py
    (in + 1,25·cw + 0,1·cr + 5·out). EQ_MODELO = (in + 2·cw_1h + 1,25·cw_5m + 0,1·cr + 5·out) · PRECIO_REL[modelo]."""
    T = {"crudo": 0, "eq": 0.0, "eq_modelo": 0.0, "pasos": 0, "in": 0, "cw": 0, "cw_1h": 0, "cw_5m": 0, "cr": 0, "out": 0,
         "por_modelo": {}}
    for m in msgs:
        u = m["usage"]
        i, cr, o = u.get("input_tokens", 0) or 0, u.get("cache_read_input_tokens", 0) or 0, u.get("output_tokens", 0) or 0
        cw, h1, m5 = _desglose(u)
        eq = i + 1.25 * cw + 0.1 * cr + 5 * o
        eqm = (i + 2 * h1 + 1.25 * m5 + 0.1 * cr + 5 * o) * _precio(m["modelo"])
        crudo = i + cw + cr + o
        for k, v in (("in", i), ("cw", cw), ("cw_1h", h1), ("cw_5m", m5), ("cr", cr), ("out", o),
                     ("crudo", crudo), ("eq", eq), ("eq_modelo", eqm), ("pasos", 1)):
            T[k] += v
        pm = T["por_modelo"].setdefault(m["modelo"] or "?", {"pasos": 0, "crudo": 0, "eq": 0.0, "eq_modelo": 0.0})
        pm["pasos"] += 1
        pm["crudo"] += crudo
        pm["eq"] += eq
        pm["eq_modelo"] += eqm
    return T


def piezas(textos):
    """Set de adN/cN DISTINTOS (minúscula) hallados en los textos."""
    return {m.group(1).lower() for t in textos for m in _PIEZA.finditer(str(t))}
