# -*- coding: utf-8 -*-
"""test_medidores.py — prueba de la base común de los medidores de tokens (auditoría 24-10).
Cubre scripts/comun/transcripts_claude.py (fixtures sintéticos + 1 caso real de control) y los nombres de scripts/comun/tanda_nombre.py.
Uso: PYTHONIOENCODING=utf-8 python scripts/verificar/test_medidores.py   (exit 0 = todo pasa; SKIP no cuenta como falla)"""
import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
_tmp = tempfile.mkdtemp(prefix="test_medidores_")
os.environ["CLAUDE_TRANSCRIPTS_DIR"] = _tmp
import tanda_nombre as tn          # noqa: E402
import transcripts_claude as tc    # noqa: E402

RES = []


def chk(nombre, ok, detalle=""):
    RES.append((nombre, "PASA" if ok else "FALLA", detalle))


def skip(nombre, why):
    RES.append((nombre, "SKIP", why))


def asist(mid, ts, modelo, i, cw, cr, o, h1=0):
    u = {"input_tokens": i, "cache_creation_input_tokens": cw, "cache_read_input_tokens": cr, "output_tokens": o,
         "cache_creation": {"ephemeral_1h_input_tokens": h1, "ephemeral_5m_input_tokens": cw - h1}}
    return {"type": "assistant", "timestamp": ts, "message": {"id": mid, "model": modelo, "usage": u,
                                                              "content": [{"type": "text", "text": "x"}]}}


def escribir(p, lineas):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(json.dumps(l, ensure_ascii=False) for l in lineas) + "\n", encoding="utf-8")


PRE = ("[Workflow harness — computed task] The task text below was computed at runtime. The computed task text follows:\n"
       "  [TAREA: EDICION · ad3]\n  Editá la pieza ad3 y la c2.\n")

# ---- fixtures: 3 layouts, message.id repetido -------------------------------------------------------------
S = Path(_tmp) / "sesion1"
S_SON, S_OPUS = "claude-sonnet-5-5", "claude-opus-4-5"
# coordinador: m1 repetido 3 veces (3 bloques) -> cuenta UNA; m2 distinto
escribir(Path(_tmp) / "sesion1.jsonl", [
    {"type": "user", "message": {"role": "user", "content": "hola"}},
    asist("m1", "2026-10-23T03:00:00.000Z", S_SON, 10, 1000, 5000, 100, h1=400),
    asist("m1", "2026-10-23T03:00:00.100Z", S_SON, 10, 1000, 5000, 100, h1=400),
    asist("m1", "2026-10-23T03:00:00.200Z", S_SON, 10, 1000, 5000, 100, h1=400),
    asist("m2", "2026-10-23T04:00:00.000Z", S_SON, 1, 0, 2000, 50),
])
# agente clásico (sonnet) y agente de workflow (opus) con ids repetidos
escribir(S / "subagents" / "agent-a.jsonl", [
    {"type": "user", "message": {"role": "user", "content": "[TAREA: CORRECCION · ad7]\npedido"}},
    asist("a1", "2026-10-23T05:00:00.000Z", S_SON, 100, 200, 300, 40),
    asist("a1", "2026-10-23T05:00:00.500Z", S_SON, 100, 200, 300, 40),
])
(S / "subagents" / "agent-a.meta.json").write_text(json.dumps({"agentType": "editor"}), encoding="utf-8")
escribir(S / "subagents" / "workflows" / "wf_x" / "agent-b.jsonl", [
    {"type": "user", "message": {"role": "user", "content": PRE}},
    asist("b1", "2026-10-23T06:00:00.000Z", S_OPUS, 6, 300, 600, 30, h1=300),
    asist("b1", "2026-10-23T06:00:00.100Z", S_OPUS, 6, 300, 600, 30, h1=300),
    asist("b2", "2026-10-23T06:30:00.000Z", S_OPUS, 0, 0, 0, 10),
])

lista = list(tc.iter_transcripts())
tipos = sorted(d["tipo"] for d in lista)
chk("iter: 3 layouts", tipos == ["agente", "agente_wf", "coordinador"], str(tipos))
wf = [d for d in lista if d["tipo"] == "agente_wf"]
chk("iter: wf_id/agent_id", bool(wf) and wf[0]["wf_id"] == "wf_x" and wf[0]["agent_id"] == "b", str(wf and (wf[0]["wf_id"], wf[0]["agent_id"])))
ag = [d for d in lista if d["tipo"] == "agente"]
chk("iter: meta del agente", bool(ag) and ag[0]["meta"].get("agentType") == "editor")
chk("es_agente", tc.es_agente(S / "subagents" / "agent-a.jsonl") and tc.es_agente(S / "subagents" / "workflows" / "wf_x" / "agent-b.jsonl")
    and not tc.es_agente(Path(_tmp) / "sesion1.jsonl"))

# totales a mano: coord m1 (10,1000,5000,100) + m2 (1,0,2000,50)
m = tc.mensajes(Path(_tmp) / "sesion1.jsonl")
chk("mensajes: dedup por id", len(m) == 2, f"{len(m)} mensajes")
u = tc.unidades(m)
crudo = (10 + 1000 + 5000 + 100) + (1 + 0 + 2000 + 50)
eq = (10 + 1250 + 500 + 500) + (1 + 0 + 200 + 250)
eqm = (10 + 2 * 400 + 1.25 * 600 + 500 + 500) + (1 + 200 + 250)       # sonnet = 1.0
chk("unidades: crudo/pasos/in/cw/cr/out", (u["crudo"], u["pasos"], u["in"], u["cw"], u["cr"], u["out"]) == (crudo, 2, 11, 1000, 7000, 150),
    str((u["crudo"], u["pasos"], u["in"], u["cw"], u["cr"], u["out"])))
chk("unidades: cw_1h/cw_5m", (u["cw_1h"], u["cw_5m"]) == (400, 600), str((u["cw_1h"], u["cw_5m"])))
chk("unidades: eq", abs(u["eq"] - eq) < 1e-9, f"{u['eq']} vs {eq}")
chk("unidades: eq_modelo sonnet", abs(u["eq_modelo"] - eqm) < 1e-9, f"{u['eq_modelo']} vs {eqm}")
mw = tc.mensajes(S / "subagents" / "workflows" / "wf_x" / "agent-b.jsonl")
uw = tc.unidades(mw)
eqw = (6 + 2 * 300 + 0 + 60 + 150) + 50
chk("unidades: opus x5/3 y por_modelo", len(mw) == 2 and abs(uw["eq_modelo"] - eqw * 5 / 3) < 1e-9
    and list(uw["por_modelo"]) == [S_OPUS] and uw["por_modelo"][S_OPUS]["pasos"] == 2, f"{uw['eq_modelo']} vs {eqw * 5 / 3}")
ua = tc.unidades(tc.mensajes(S / "subagents" / "agent-a.jsonl"))
chk("unidades: agente clásico dedup", (ua["pasos"], ua["crudo"]) == (1, 640), str((ua["pasos"], ua["crudo"])))
chk("unidades: lista vacía", tc.unidades([])["crudo"] == 0)

# ventana: timestamps UTC, desde/hasta en hora local. 03:00Z y 04:00Z -> sólo el 2.º
loc = lambda iso: datetime.fromisoformat(iso).astimezone()
v = tc.mensajes(Path(_tmp) / "sesion1.jsonl", desde=loc("2026-10-23T03:30:00+00:00").replace(tzinfo=None))
chk("ventana: desde naive (hora local)", [x["id"] for x in v] == ["m2"], str([x["id"] for x in v]))
v = tc.mensajes(Path(_tmp) / "sesion1.jsonl", hasta=datetime(2026, 10, 23, 3, 30, tzinfo=timezone.utc))
chk("ventana: hasta aware", [x["id"] for x in v] == ["m1"], str([x["id"] for x in v]))

# pedido_inicial / tarea / piezas
pi = tc.pedido_inicial(S / "subagents" / "workflows" / "wf_x" / "agent-b.jsonl")
chk("pedido_inicial: sin preámbulo", pi.startswith("[TAREA: EDICION · ad3]") and "Workflow harness" not in pi, repr(pi[:50]))
chk("tarea: wf", tc.tarea(S / "subagents" / "workflows" / "wf_x" / "agent-b.jsonl") == ("EDICION", "ad3"))
chk("tarea: agente clásico", tc.tarea(S / "subagents" / "agent-a.jsonl") == ("CORRECCION", "ad7"))
chk("tarea: sin rótulo", tc.tarea(Path(_tmp) / "sesion1.jsonl") == (None, None))
chk("piezas: distintas, sin continuaciones",
    tc.piezas(["EDICION ad3", "continuá ad3 (ad3 otra vez)", "c2 y C2", "H61-ad9x", "FOUNDER-c4", "x-ad5"]) == {"ad3", "c2"},
    str(tc.piezas(["EDICION ad3", "continuá ad3 (ad3 otra vez)", "c2 y C2", "H61-ad9x", "FOUNDER-c4", "x-ad5"])))

# ---- nombres de tanda ------------------------------------------------------------------------------------
for x, canon in [("R76", "H29"), ("H29", "H29"), ("R75-H19", "R75"), ("FOUNDER-H60-RENOVADA-4", "FOUNDER-H60"),
                 ("FOUNDER-H60-RENOVADA-7", "FOUNDER-H60"), ("FOUNDER-H61-RENOVADA-5", "FOUNDER-H61")]:
    chk(f"canon({x}) [resolver sin cambios]", tn.canon(x) == canon, tn.canon(x))
chk("resolver: -4 y -7 comparten prefijo (comportamiento viejo)", tn.canon("FOUNDER-H60-RENOVADA-4") == tn.canon("FOUNDER-H60-RENOVADA-7"))
chk("ALIAS_CARPETA: H60-R4 -> H59", tn.ALIAS_CARPETA.get("FOUNDER-H60-RENOVADA-4") == "H59")
chk("ALIAS_CARPETA: H59-R3 -> H54", tn.ALIAS_CARPETA.get("FOUNDER-H59-RENOVADA-3") == "H54")
chk("alias_carpeta(-CRUDOS)", tn.alias_carpeta("FOUNDER-H60-RENOVADA-4-CRUDOS") == "H59")
chk("alias_carpeta: sin alias", tn.alias_carpeta("FOUNDER-H61-RENOVADA-5") is None)
# clave_exacta depende de carpetas reales en Downloads (sólo lectura)
FD = tn.DL / "FOUNDER"
if (FD / "FOUNDER-H60-RENOVADA-4").is_dir() and (FD / "FOUNDER-H60-RENOVADA-7").is_dir():
    chk("clave_exacta(H60-R4)", tn.clave_exacta("FOUNDER-H60-RENOVADA-4") == "FOUNDER-H60-RENOVADA-4")
    chk("clave_exacta(H60-R7)", tn.clave_exacta("FOUNDER-H60-RENOVADA-7") == "FOUNDER-H60-RENOVADA-7")
    chk("clave_exacta(FOUNDER-H60) ambiguo -> None", tn.clave_exacta("FOUNDER-H60") is None)
    chk("clave_exacta(ruta absoluta)", tn.clave_exacta(str(FD / "FOUNDER-H60-RENOVADA-7")) == "FOUNDER-H60-RENOVADA-7")
else:
    skip("clave_exacta(H60-R4/R7/ambiguo)", "no existen las carpetas FOUNDER-H60-RENOVADA-4/-7 en Downloads/FOUNDER")
if (FD / "FOUNDER-H61-RENOVADA-5").is_dir():
    chk("clave_exacta(H61-R5)", tn.clave_exacta("FOUNDER-H61-RENOVADA-5") == "FOUNDER-H61-RENOVADA-5")
    chk("clave_exacta(FOUNDER-H61) único -> la carpeta", tn.clave_exacta("FOUNDER-H61") == "FOUNDER-H61-RENOVADA-5")
else:
    skip("clave_exacta(H61-R5)", "no existe FOUNDER-H61-RENOVADA-5")
chk("clave_exacta(inexistente) -> None", tn.clave_exacta("FOUNDER-H999-NOEXISTE") is None)

# ---- caso real de control: suma a mano (json puro) vs la librería ----------------------------------------
REAL = (Path.home() / ".claude" / "projects" / "c--Users-user-Downloads-EdicionClaude" / "4821e38a-9f6c-4f3e-8c5c-af6e8858d198"
        / "subagents" / "workflows" / "wf_06707fc7-329")
real = sorted(REAL.glob("agent-*.jsonl")) if REAL.is_dir() else []
if real:
    p = max(real, key=lambda x: x.stat().st_size)
    por_id = {}
    for ln in open(p, encoding="utf-8"):
        d = json.loads(ln)
        mm = d.get("message") or {}
        if d.get("type") == "assistant" and mm.get("usage"):
            por_id[mm.get("id") or d.get("uuid")] = mm["usage"]
    A = dict(i=0, cw=0, cr=0, o=0)
    for uu in por_id.values():
        A["i"] += uu.get("input_tokens", 0)
        A["cw"] += uu.get("cache_creation_input_tokens", 0)
        A["cr"] += uu.get("cache_read_input_tokens", 0)
        A["o"] += uu.get("output_tokens", 0)
    # la librería leyendo desde el layout real (base distinta, sin tocar el env)
    ur = tc.unidades(tc.mensajes(p))
    ok = (ur["pasos"], ur["in"], ur["cw"], ur["cr"], ur["out"], ur["crudo"]) == (len(por_id), A["i"], A["cw"], A["cr"], A["o"], sum(A.values()))
    chk("REAL: unidades == suma a mano", ok, f"{p.name}: pasos={ur['pasos']} in={ur['in']} cw={ur['cw']} cr={ur['cr']} out={ur['out']} crudo={ur['crudo']} eq={ur['eq']:.0f} eq_modelo={ur['eq_modelo']:.0f}")
    tt = tc.tarea(p)
    chk("REAL: tarea() lee el rótulo del pedido de workflow", tt[0] is not None, str(tt))
    tot = tc.unidades([x for q in real for x in tc.mensajes(q)])
    chk("REAL: wf_06707fc7-329 entero > 0", tot["crudo"] > 0, f"{len(real)} agentes, crudo={tot['crudo']:,} eq_modelo={tot['eq_modelo']:,.0f}")
else:
    skip("REAL: wf_06707fc7-329", "no está la carpeta de transcripciones")

# ---- tabla ------------------------------------------------------------------------------------------------
w = max(len(r[0]) for r in RES)
for n, e, d in RES:
    print(f"{e:5} {n.ljust(w)}  {d}")
f = [r for r in RES if r[1] == "FALLA"]
print(f"\n{sum(r[1] == 'PASA' for r in RES)} pasan · {len(f)} fallan · {sum(r[1] == 'SKIP' for r in RES)} skip")
sys.exit(1 if f else 0)
