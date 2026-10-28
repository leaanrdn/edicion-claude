# -*- coding: utf-8 -*-
"""uso_ventana.py — gasto de Claude de TODAS las sesiones del proyecto en una ventana de tiempo (hora local).

    python scripts/analisis/uso_ventana.py "2026-10-28 03:50" "2026-10-28 11:25" [--semana "2026-10-21 15:00"] [--json out.json]

Por sesión (coordinador + sus agentes), por transcripción (top), por hora y por día de la semana.
Unidades de transcripts_claude.unidades(): CRUDO y EQ_MODELO (Opus ×5/3, cache 1 h ×2; ESTIMADO).
Nació en la auditoría de tokens del NON-STOP H67/H68 (28-10): `analisis/_costos/AUDITORIA-TOKENS-NOCHE-H67-H68-2810.md`.
"""
import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
import transcripts_claude as TC  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("desde")
ap.add_argument("hasta")
ap.add_argument("--semana", default=None, help="inicio de la ventana semanal (para la proporción)")
ap.add_argument("--json", default=None)
ap.add_argument("--top", type=int, default=45)
a = ap.parse_args()
P = lambda s: datetime.strptime(s, "%Y-%m-%d %H:%M")
D0, D1 = P(a.desde), P(a.hasta)
W0 = P(a.semana) if a.semana else None


def titulo(p):
    for d in TC._lineas(p):
        if d.get("type") == "user":
            t = TC._texto((d.get("message") or {}).get("content")).strip().replace("\n", " ")
            if t and not t.startswith("<") and not t.startswith("[Request"):
                return t[:90]
    return "?"


def ctx(m):
    u = m["usage"]
    return (u.get("input_tokens", 0) or 0) + (u.get("cache_creation_input_tokens", 0) or 0) + (u.get("cache_read_input_tokens", 0) or 0)


filas, ses = [], defaultdict(lambda: {"coord": None, "agentes": [], "titulo": "?"})
hora = defaultdict(lambda: defaultdict(float))
semana_dia = defaultdict(float)
semana_ses = defaultdict(float)
for d in TC.iter_transcripts():
    p = d["path"]
    try:
        if p.stat().st_mtime < (W0 or D0).timestamp():
            continue
    except OSError:
        continue
    if W0:
        for m in TC.mensajes(p, W0, D1):
            u = TC.unidades([m])
            semana_dia[m["ts"].strftime("%m-%d")] += u["eq_modelo"]
            semana_ses[d["sesion"]] += u["eq_modelo"]
    ms = TC.mensajes(p, D0, D1)
    if not ms:
        continue
    U = TC.unidades(ms)
    cs = [ctx(m) for m in ms]
    meta = d["meta"] or {}
    if d["tipo"] == "coordinador":
        etiqueta = "COORDINADOR"
    else:
        t, pz = TC.tarea(p)
        etiqueta = (meta.get("description") or "") + (f" [{t} · {pz}]" if t else "")
    fila = {"sesion": d["sesion"][:8], "tipo": d["tipo"], "id": (d["agent_id"] or "")[:17], "wf": d["wf_id"] or "",
            "fase": meta.get("workflowPhase", ""), "agentType": meta.get("agentType", ""),
            "etiqueta": etiqueta.strip()[:110], "modelos": {k.replace("claude-", ""): v["pasos"] for k, v in U["por_modelo"].items()},
            "pasos": U["pasos"], "crudo": U["crudo"], "eq_modelo": U["eq_modelo"], "out": U["out"],
            "ctx_max": max(cs), "ctx_prom": sum(cs) / len(cs),
            "t0": ms[0]["ts"].strftime("%H:%M"), "t1": ms[-1]["ts"].strftime("%H:%M")}
    filas.append(fila)
    if d["tipo"] == "coordinador":
        ses[d["sesion"]]["coord"] = fila
        ses[d["sesion"]]["titulo"] = titulo(p)
    else:
        ses[d["sesion"]]["agentes"].append(fila)
    for m in ms:
        u = TC.unidades([m])
        k = "coord" if d["tipo"] == "coordinador" else ("wf" if d["tipo"] == "agente_wf" else "agente")
        hora[m["ts"].strftime("%H")][k] += u["eq_modelo"]

TOT = sum(f["eq_modelo"] for f in filas)
TOTC = sum(f["crudo"] for f in filas)
M = lambda x: f"{x / 1e6:,.1f}"
print(f"VENTANA {a.desde} → {a.hasta} · {len(filas)} transcripciones · CRUDO {M(TOTC)} M · EQ_MODELO {M(TOT)} M\n")

print("== POR SESIÓN (eq_modelo M) ==")
for s, v in sorted(ses.items(), key=lambda kv: -((kv[1]['coord'] or {}).get('eq_modelo', 0) + sum(x['eq_modelo'] for x in kv[1]['agentes']))):
    c = v["coord"] or {"eq_modelo": 0, "crudo": 0, "pasos": 0, "ctx_prom": 0, "ctx_max": 0, "t0": "", "t1": "", "modelos": {}}
    ag = v["agentes"]
    ea = sum(x["eq_modelo"] for x in ag)
    tot = c["eq_modelo"] + ea
    print(f"{s[:8]} {100 * tot / TOT:5.1f} % · total {M(tot)} · coord {M(c['eq_modelo'])} ({c['pasos']} pasos, ctx prom {c['ctx_prom'] / 1e3:.0f} k, máx {c['ctx_max'] / 1e3:.0f} k, {c['t0']}-{c['t1']}, {c['modelos']})"
          f" · agentes {len(ag)} = {M(ea)} (wf {sum(1 for x in ag if x['tipo'] == 'agente_wf')})")
    print(f"         «{v['titulo']}»")

print("\n== TOP TRANSCRIPCIONES (eq_modelo) ==")
for f in sorted(filas, key=lambda f: -f["eq_modelo"])[:a.top]:
    print(f"{100 * f['eq_modelo'] / TOT:5.1f} % {M(f['eq_modelo']):>7} eq · {M(f['crudo']):>6} crudo · {f['pasos']:>4}p · ctx {f['ctx_prom'] / 1e3:4.0f}k/{f['ctx_max'] / 1e3:4.0f}k · "
          f"{f['t0']}-{f['t1']} · {f['sesion']} {f['tipo'][:9]:9} {f['wf'][:15]:15} {f['agentType'][:16]:16} {f['modelos']} · {f['etiqueta']}")

print("\n== POR TIPO ==")
pt = defaultdict(lambda: [0.0, 0])
for f in filas:
    k = "coordinador" if f["tipo"] == "coordinador" else f"{f['tipo']}:{'/'.join(sorted(f['modelos']))}"
    pt[k][0] += f["eq_modelo"]
    pt[k][1] += 1
for k, (v, n) in sorted(pt.items(), key=lambda kv: -kv[1][0]):
    print(f"{100 * v / TOT:5.1f} % {M(v):>7} · {n:3} transcr. · {k}")

print("\n== POR HORA (eq_modelo M: coord / agentes directos / workflow) ==")
for h in sorted(hora):
    v = hora[h]
    print(f"{h}h  coord {M(v['coord']):>6} · agentes {M(v['agente']):>6} · wf {M(v['wf']):>6} · total {M(sum(v.values())):>6}")

if W0:
    WT = sum(semana_dia.values())
    print(f"\n== SEMANA {a.semana} → {a.hasta}: EQ_MODELO {M(WT)} M · la ventana = {100 * TOT / WT:.1f} % de la semana ==")
    for k in sorted(semana_dia):
        print(f"  {k}: {M(semana_dia[k])} M ({100 * semana_dia[k] / WT:.1f} %)")
    print("  sesiones de la semana (top 12):")
    for s, v in sorted(semana_ses.items(), key=lambda kv: -kv[1])[:12]:
        print(f"   {s[:8]} {M(v)} M ({100 * v / WT:.1f} %)")

if a.json:
    Path(a.json).write_text(json.dumps({"filas": filas, "total_eq_modelo": TOT, "total_crudo": TOTC}, ensure_ascii=False, indent=1), encoding="utf-8")
