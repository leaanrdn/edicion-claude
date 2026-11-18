# -*- coding: utf-8 -*-
"""tiempos_flow.py — los TIEMPOS de cada envío a Google Flow con Claude in Chrome. 0 tokens: lee las transcripciones.

Leandro 10-11: «siempre debes anotar los tiempos de generación: cada momento que apretás generar, los tiempos en
relación al clip generado, cuánto tardás en apretar generar, generaciones en 1 minuto».

    python -P scripts/flow/tiempos_flow.py <T> [--fecha AAAA-MM-DD] [--desde HH:MM] [--hasta HH:MM] [--sesion <id|ruta.jsonl>]

Cruza cada acción de `mcp__claude-in-chrome__*` (hora de la transcripción: la sesión principal y sus subagentes) con
`Downloads/<T>-LEAN/_flow/bitacora.csv` (`bitacora_flow.py`: PEGAR = qué bloque · LISTO · AVISO · PAUSA). Imprime y
escribe `Downloads/<T>-LEAN/_flow/TIEMPOS-<fecha>.md`:
  - por envío: hora · bloque · cómo entró el texto (type = la extensión lo escribe de golpe · ctrl+v = pegado) ·
    s texto→enviar · s desde el envío anterior · envíos en los 60 s previos · envíos en curso (sin LISTO) ·
    s generando (envío → LISTO) · aviso
  - resumen: envíos, máximo por minuto y por 10 min, medianas, LISTO → próximo envío (la «reacción»).
Las acciones de un `browser_batch` comparten la hora del lote: se estiman sumando sus `wait` (≈). LISTO = la 1.ª vez
que el agente lo VIO terminado (cota superior del tiempo de generación).
"""
import argparse
import re
import csv
import json
import statistics
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path.home() / "Downloads"
PROY = Path.home() / ".claude" / "projects" / "C--Users-user"
# botón enviar: composer (884,845) · vista de edición (798,840). Las coordenadas se corren unos px.
ENVIAR = [((876, 892), (835, 853)), ((790, 806), (830, 846))]
TEXTO = ((380, 910), (740, 830))          # caja del composer / de la vista de edición
DUR = {"left_click": 0.3, "type": 0.6, "key": 0.2, "screenshot": 1.0, "zoom": 1.0, "hover": 0.3, "mouse_move": 0.2,
       "scroll": 0.4}



def _dir_tanda(T):
    """Downloads/<T>-LEAN; si no existe y existe Downloads/<T> (tandas viejas, H29 11-11), esa."""
    d = DL / (T if T.endswith("-LEAN") else f"{T}-LEAN")
    return d if d.is_dir() or not (DL / T).is_dir() else DL / T

def en(c, caja):
    return c and caja[0][0] <= c[0] <= caja[0][1] and caja[1][0] <= c[1] <= caja[1][1]


def transcripciones(sesion, dia):
    if sesion:
        p = Path(sesion)
        if p.suffix != ".jsonl":
            p = PROY / f"{sesion}.jsonl"
        base = [p]
    else:
        t0 = datetime.combine(dia, datetime.min.time()).timestamp()
        base = [p for p in PROY.glob("*.jsonl") if p.stat().st_mtime >= t0]
    out = []
    for p in base:
        out.append(p)
        sub = p.with_suffix("") / "subagents"
        if sub.is_dir():
            out += [q for q in sub.glob("*.jsonl") if q.stat().st_mtime >= p.stat().st_mtime - 86400 * 7]
    return out


def acciones(rutas, dia):
    ev = []
    for p in rutas:
        quien = "sub" if p.parent.name == "subagents" else "principal"
        for ln in p.open(encoding="utf-8", errors="replace"):
            if "claude-in-chrome" not in ln:
                continue
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            ts = d.get("timestamp")
            if not ts:
                continue
            t0 = datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone()
            if t0.date() != dia:
                continue
            for c in (d.get("message") or {}).get("content") or []:
                if not isinstance(c, dict) or c.get("type") != "tool_use" or "claude-in-chrome" not in c.get("name", ""):
                    continue
                corto, inp = c["name"].split("__")[-1], c.get("input") or {}
                if corto == "computer":
                    ev.append((t0, False, quien, inp))
                elif corto == "browser_batch":
                    cum = 0.0
                    for s in inp.get("actions", []):
                        i2 = s.get("input", s) if isinstance(s, dict) else {}
                        ev.append((t0 + timedelta(seconds=cum), True, quien, i2))
                        a = i2.get("action")
                        cum += float(i2.get("duration") or 0) if a == "wait" else DUR.get(a, 0.3)
    ev.sort(key=lambda e: e[0])
    return ev


def envios(ev):
    """[(t, aprox, como, t_texto)]: cada clic en enviar con el último ingreso de texto largo antes."""
    # 10-11 tarde: la ventana cambió de tamaño (1554×784) y las cajas fijas dejaron de ver los envíos → además de las
    # coordenadas, manda el `action_summary` del agente («Envía bloque 4», «Foco en texto», «Pega bloque 4»).
    out, texto, ultimo_clic, ultimo_res = [], None, None, ""
    for t, aprox, _q, a in ev:
        acc, co = a.get("action"), a.get("coordinate")
        res = (a.get("action_summary") or "").lower()
        if acc == "left_click":
            if any(en(co, b) for b in ENVIAR) or re.match(r"(env[ií]a|send)", res):
                out.append({"t": t, "aprox": aprox, "como": texto[0] if texto else "?",
                            "t_texto": texto[1] if texto else None})
                texto = None
            ultimo_clic, ultimo_res = co, res
        elif acc == "type" and len(a.get("text") or "") >= 80:
            texto = ("type", t)
        elif acc == "key" and "ctrl+v" in str(a.get("text", "")).lower() and (
                en(ultimo_clic, TEXTO) or "texto" in ultimo_res or res.startswith("pega")):
            texto = ("ctrl+v", t)
    return out


def bitacora(T, dia):
    f = _dir_tanda(T) / "_flow" / "bitacora.csv"
    if not f.exists():
        return []
    filas = []
    for r in csv.DictReader(f.open(encoding="utf-8")):
        t = datetime.fromisoformat(r["hora"])
        if t.date() == dia:
            filas.append({**r, "t": t})
    return filas


def med(xs):
    xs = [x for x in xs if x is not None]
    return f"{statistics.median(xs):.1f}" if xs else "—"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("T")
    ap.add_argument("--fecha")
    ap.add_argument("--desde")
    ap.add_argument("--hasta")
    ap.add_argument("--sesion")
    a = ap.parse_args()
    T = a.T.upper()
    dia = datetime.strptime(a.fecha, "%Y-%m-%d").date() if a.fecha else datetime.now().date()
    ev = acciones(transcripciones(a.sesion, dia), dia)
    if a.desde:
        ev = [x for x in ev if x[0].strftime("%H:%M") >= a.desde]
    if a.hasta:
        ev = [x for x in ev if x[0].strftime("%H:%M") <= a.hasta]
    E = envios(ev)
    B = bitacora(T, dia)
    if a.desde:
        B = [b for b in B if b["t"].strftime("%H:%M") >= a.desde]
    if a.hasta:
        B = [b for b in B if b["t"].strftime("%H:%M") <= a.hasta]
    pegar = [b for b in B if b["evento"] == "PEGAR"]
    # modo asistido (asistido_flow.py): Leandro envía A MANO y aprieta Enter → ENVIADO en la bitácora = un envío más.
    for b in B:
        if b["evento"] == "ENVIADO":
            pp = [p for p in pegar if (p["pieza"], p["bloque"]) == (b["pieza"], b["bloque"]) and p["t"] <= b["t"]]
            E.append({"t": b["t"], "aprox": False, "como": "a mano", "t_texto": pp[-1]["t"] if pp else None,
                      "mano": f'{b["pieza"]} {b["bloque"]}'})
    E.sort(key=lambda e: e["t"])
    listos = {(b["pieza"], b["bloque"]): b["t"] for b in B if b["evento"] == "LISTO"}
    avisos = [b for b in B if b["evento"] == "AVISO"]
    for e in E:
        prev = [b for b in pegar if b["t"] <= e["t"] + timedelta(seconds=2)]
        e["que"] = e.get("mano") or (f'{prev[-1]["pieza"]} {prev[-1]["bloque"]}' if prev else "")
        e["listo"] = listos.get(tuple(e["que"].split(" ", 1))) if e["que"] else None
    filas = []
    for i, e in enumerate(E):
        t = e["t"]
        gap = (t - E[i - 1]["t"]).total_seconds() if i else None
        txt = (t - e["t_texto"]).total_seconds() if e["t_texto"] else None
        min1 = sum(1 for x in E[: i + 1] if (t - x["t"]).total_seconds() <= 60)
        curso = sum(1 for x in E[:i] if x["listo"] is None or x["listo"] > t) if listos else None
        gen = (e["listo"] - t).total_seconds() if e["listo"] else None
        av = [b["detalle"] for b in avisos if t <= b["t"] <= (E[i + 1]["t"] if i + 1 < len(E) else t + timedelta(hours=1))]
        filas.append((t, e, gap, txt, min1, curso, gen, av))
    lin = [f"# Tiempos de Flow · {T} · {dia}", "",
           "| hora | bloque | texto | s texto→enviar | s desde el anterior | envíos en 60 s | en curso | s generando | aviso |",
           "|---|---|---|---|---|---|---|---|---|"]
    for t, e, gap, txt, min1, curso, gen, av in filas:
        lin.append(f"| {t:%H:%M:%S}{' ≈' if e['aprox'] else ''} | {e['que'] or '?'} | {e['como']} | "
                   f"{'' if txt is None else f'{txt:.1f}'} | {'' if gap is None else f'{gap:.0f}'} | {min1} | "
                   f"{'' if curso is None else curso} | {'' if gen is None else f'{gen:.0f}'} | {'; '.join(av)[:60]} |")
    gaps = [f[2] for f in filas]
    max10 = max((sum(1 for x in E if 0 <= (e["t"] - x["t"]).total_seconds() <= 600) for e in E), default=0)
    reac = []
    for (_k, tl) in listos.items():
        nxt = [e["t"] for e in E if e["t"] > tl]
        if nxt:
            reac.append((nxt[0] - tl).total_seconds())
    lin += ["", f"- envíos: **{len(E)}** · máximo en 1 min: **{max((f[4] for f in filas), default=0)}** · "
                f"máximo en 10 min: **{max10}**",
            f"- mediana entre envíos: {med(gaps)} s · mínimo: {min((g for g in gaps if g is not None), default=0):.0f} s",
            f"- mediana texto→enviar: {med([f[3] for f in filas])} s · texto: "
            + ", ".join(f"{k} ×{sum(1 for e in E if e['como'] == k)}" for k in ("type", "ctrl+v", "a mano", "?")
                        if any(e["como"] == k for e in E)),
            f"- generación (envío → LISTO visto): mediana {med([f[6] for f in filas])} s · "
            f"LISTO → próximo envío: mediana {med(reac)} s",
            f"- pausas al azar anotadas: {sum(1 for b in B if b['evento'] == 'PAUSA')} · avisos: {len(avisos)}"]
    print("\n".join(lin))
    # Leandro 10-11: «SIEMPRE ANOTA CADA TIEMPO, TODO» → además de los envíos, CADA acción con su hora y su Δ.
    lin += ["", "## Todas las acciones", "", "| hora | Δ s | quién | acción | detalle |", "|---|---|---|---|---|"]
    prev = None
    for t, aprox, quien, x in ev:
        acc = x.get("action") or "?"
        if acc == "type":
            det = f"{len(x.get('text') or '')} car."
        elif acc == "wait":
            det = f"{x.get('duration')} s"
        else:
            det = x.get("coordinate") or x.get("text") or x.get("region") or ""
        dt = "" if prev is None else f"{(t - prev).total_seconds():.1f}"
        lin.append(f"| {t:%H:%M:%S}{' ≈' if aprox else ''} | {dt} | {quien} | {acc} | {str(det)[:40]} |")
        prev = t
    for b in B:
        det = f"{b['pieza']} {b['bloque']} {b['detalle']}".strip()[:60]
        lin.append(f"| {b['t']:%H:%M:%S} | | bitácora | {b['evento']} | {det} |")
    txt = "\n".join(lin)
    print(f"\n(+ {len(ev)} acciones y {len(B)} filas de bitácora en el archivo)")
    out = _dir_tanda(T) / "_flow" / f"TIEMPOS-{dia}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(txt + "\n", encoding="utf-8")
    print(f"\n→ {out}")


if __name__ == "__main__":
    main()
