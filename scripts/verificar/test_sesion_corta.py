# -*- coding: utf-8 -*-
"""test_sesion_corta.py — 18-11 (Leandro «si a todo»): «una tanda por sesión», hecho cumplir y medido.
  · `.claude/hooks/candados.py`: LANZAR `[TAREA: EDICION|CORRECCION · …]` (Agent o Workflow) en una sesión SUCIA
    (contexto +60 k sobre su piso, compactada, u OTRA tanda/tema: Flow, Cola Flow, HERRAMIENTA, XC, FOUNDER…) →
    relevo a una pestaña nueva con la cola; si el relevo no se puede, deny «sesión nueva: <ruta> — una tanda por
    sesión (18-11)». Sesión limpia, 2.º editor de la misma tanda, SendMessage y subagentes → pasan. Error → fail-open.
  · `scripts/comun/tema_sesion.py`: fuente ÚNICA de TANDA/OTRA_COSA/temas (la importan costo_total_renovada,
    costo_renovacion y candados; nadie copia el regex) + atribución: HERRAMIENTA/XC/Cola Flow no se cargan a la tanda.
  · `cola_actualizar.py --crear` + `prellenar_edicion.asegurar_cola`: la tanda tiene su cola desde el prellenado.
Forma copiada de `test_control_gasto.py` (tmp + variables de entorno, hooks por subprocess, RELEVO_NO_ABRIR: no se abre
ninguna pestaña real; el lanzador se reemplaza en proceso). Uso: python -P scripts/verificar/test_sesion_corta.py"""
import datetime as dt
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
HOOKS = EDIC / ".claude" / "hooks"
tmp = Path(tempfile.mkdtemp(prefix="test_sesion_corta_"))
EST = tmp / "estado"
DL = tmp / "dl"
PROY = tmp / "projects" / "proyecto"
for p in (EST, DL / "H77" / "ad1", DL / "H77" / "ad2", PROY):
    p.mkdir(parents=True, exist_ok=True)
COLA = DL / "H77" / "_SIGUIENTE-SESION.md"
ENV = {**os.environ, "PYTHONUTF8": "1", "CANDADOS_DIR": str(EST), "RELEVO_DIR": str(EST), "CONTROL_CONTEXTO_DIR": str(EST),
       "NONSTOP_FLAG": str(tmp / "nonstop.json"), "RELEVO_DOWNLOADS": str(DL), "CONTROL_CONTEXTO_DOWNLOADS": str(DL),
       "RELEVO_NO_ABRIR": "1", "CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL": "sonnet"}
for k in ("CANDADOS_OFF", "SESION_CORTA_OFF"):
    ENV.pop(k, None)
os.environ.update(ENV)
fallas = []


def chk(n, ok, detalle=""):
    print(("PASA " if ok else "FALLA"), n, "" if ok else f"({str(detalle)[:300]})")
    if not ok:
        fallas.append(n)


def iso():
    return dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z")


def linea(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":")) + "\n"


def paso(mid, ctx, herramienta=None, entrada=None):
    cont = [{"type": "tool_use", "id": f"tu_{mid}", "name": herramienta, "input": entrada or {}}] if herramienta else \
        [{"type": "text", "text": "ok"}]
    return linea({"type": "assistant", "timestamp": iso(),
                  "message": {"id": mid, "model": "claude-opus-5-5", "role": "assistant", "content": cont,
                              "usage": {"input_tokens": 10, "cache_creation_input_tokens": 0,
                                        "cache_read_input_tokens": ctx - 10, "output_tokens": 50}}})


def bash(mid, ctx, cmd):
    return paso(mid, ctx, "Bash", {"command": cmd})


def pedido(texto):
    return linea({"type": "user", "timestamp": iso(), "message": {"role": "user", "content": texto}})


COMPACTA = linea({"type": "system", "subtype": "compact_boundary", "timestamp": iso(), "content": "Conversation compacted"})


def sesion(sid, lineas):
    p = PROY / f"{sid}.jsonl"
    p.write_text("".join(lineas), encoding="utf-8")
    return str(p)


def mod(nombre, ruta):
    sp = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


EDITOR_AD3 = "[TAREA: EDICION · H77 ad3] Editá ad3 de H77 con el editor de la casa."
LIMPIA = [pedido("editá H77, de una"), bash("m1", 72_000, "python -P scripts/estado/estado_reno.py H77"),
          bash("m2", 95_000, "python -P scripts/guion/prellenar_edicion.py H77")]
SEGUNDO = LIMPIA + [paso("m3", 104_000, "Agent", {"prompt": "[TAREA: EDICION · H77 ad1] Editá ad1.", "subagent_type": "editor"}),
                    paso("m4", 112_000)]
CRECIDA = LIMPIA + [bash("m3", 120_000, "python -P editar.py H77 ad1 --solo cierre"), paso("m4", 133_000)]
COMPACTADA = LIMPIA + [COMPACTA, paso("m5", 40_000)]
OTRA_TANDA = LIMPIA + [pedido("ahora pasá a H76")] + [bash(f"o{i}", 96_000 + i, f"python -P editar.py H76 ad{i} --solo cierre")
                                                     for i in (1, 2, 3)]
FLOW = LIMPIA + [paso(f"f{i}", 96_000 + i, "mcp__claude-in-chrome__computer", {"action": "left_click", "coordinate": [10, i]})
                 for i in (1, 2, 3)]
XC = LIMPIA + [paso(f"x{i}", 96_000 + i, "Agent", {"prompt": f"[TAREA: HERRAMIENTA · XC P{i}] integrá el recurso",
                                                   "subagent_type": "herramienta-max"}) for i in (1, 2, 3)]
PASAJERA = LIMPIA + [bash("p1", 96_000, "cat C:/Users/user/Downloads/H76/ad1/_edicion.json")]


def hook_candados(sid, tr, tool="Agent", ti=None, agent_id=None):
    d = {"hook_event_name": "PreToolUse", "session_id": sid, "transcript_path": tr, "tool_name": tool,
         "tool_input": ti if ti is not None else {"prompt": EDITOR_AD3, "subagent_type": "editor"}}
    if agent_id:
        d["agent_id"] = agent_id
    r = subprocess.run([sys.executable, "-P", str(HOOKS / "candados.py")], input=json.dumps(d), capture_output=True,
                       text=True, encoding="utf-8", env=ENV, timeout=60)
    out = (r.stdout or "").strip()
    try:
        motivo = json.loads(out)["hookSpecificOutput"]["permissionDecisionReason"] if out else None
    except (ValueError, KeyError, TypeError):
        motivo = f"<salida rara rc={r.returncode}: {out[:200]}>"
    return motivo, r.returncode


def nc(s):
    return os.path.normcase(str(s or ""))


# ── 1. candados por subprocess (fallback: RELEVO_NO_ABRIR → deny con la ruta) ──────────────────────────────────────
print("== candados: sesión limpia / sucia (subprocess, sin pestañas)")
m, rc = hook_candados("s-limpia", sesion("s-limpia", LIMPIA))
chk("limpia (1.ª tanda, +23 k) → pasa", m is None and rc == 0, m)
m, rc = hook_candados("s-segundo", sesion("s-segundo", SEGUNDO))
chk("2.º editor de la MISMA tanda en sesión limpia → pasa", m is None, m)
m, rc = hook_candados("s-crecida", sesion("s-crecida", CRECIDA))
chk("+61 k sobre el piso → deny «sesión nueva: <ruta> — una tanda por sesión (18-11)»",
    bool(m) and "sesión nueva: " in m and "una tanda por sesión (18-11)" in m and nc(COLA) in nc(m), m)
chk("…y la cola de la tanda quedó armada (cola_actualizar --crear)", COLA.is_file())
txt_cola = COLA.read_text(encoding="utf-8") if COLA.is_file() else ""
chk("cola nueva: 1.ª línea «Leé … y hacé la próxima tarea pendiente.» + tabla # | tarea | estado + ad1/ad2",
    txt_cola.startswith("Leé ") and "| # | tarea | estado |" in txt_cola and "ad1" in txt_cola and "ad2" in txt_cola,
    txt_cola[:300])
m, _ = hook_candados("s-compactada", sesion("s-compactada", COMPACTADA))
chk("sesión compactada → deny", bool(m) and "una tanda por sesión (18-11)" in m, m)
m, _ = hook_candados("s-otra", sesion("s-otra", OTRA_TANDA))
chk("trabajó OTRA tanda (H76 ×4) → deny y lo dice", bool(m) and "una tanda por sesión (18-11)" in m and "H76" in m, m)
m, _ = hook_candados("s-flow", sesion("s-flow", FLOW))
chk("trabajó en Flow (claude-in-chrome ×3) → deny", bool(m) and "FLOW" in m, m)
m, _ = hook_candados("s-xc", sesion("s-xc", XC))
chk("lanzó HERRAMIENTA/XC ×3 → deny", bool(m) and ("HERRAMIENTA" in m or "XC" in m), m)
m, _ = hook_candados("s-pasajera", sesion("s-pasajera", PASAJERA))
chk("una mención pasajera de otra tanda (1 paso) → pasa", m is None, m)
TR_SUCIA = sesion("s-sucia", CRECIDA)
m, _ = hook_candados("s-sucia", TR_SUCIA, tool="SendMessage", ti={"to": "a0123456789abcdef", "message": "seguí con ad3"})
chk("SendMessage que reanuda un editor vivo en sesión sucia → pasa", m is None, m)
m, _ = hook_candados("s-sucia", TR_SUCIA, agent_id="a0123456789abcdef")
chk("un SUBAGENTE que lanza EDICION → pasa (la regla es del coordinador)", m is None, m)
m, _ = hook_candados("s-sucia", TR_SUCIA, ti={"prompt": "[TAREA: ANALISIS · H77 refs] mirá las refs"})
chk("Agent sin EDICION/CORRECCION en sesión sucia → pasa", m is None, m)
m, _ = hook_candados("s-sucia", TR_SUCIA, ti={"prompt": "[TAREA: CORRECCION · H77 ad2] corregí el cartel"})
chk("CORRECCION en sesión sucia → deny", bool(m) and "una tanda por sesión (18-11)" in m, m)
JS = "export const meta = {name: 'editar-h77'}\nawait agent('[TAREA: EDICION · H77 ad1] editá', {agentType: 'editor'})"
m, _ = hook_candados("s-sucia", TR_SUCIA, tool="Workflow", ti={"script": JS})
chk("Workflow que lanza EDICION en sesión sucia → deny", bool(m) and "una tanda por sesión (18-11)" in m, m)
m, rc = hook_candados("s-roto", str(EST))          # transcript = una CARPETA → excepción adentro
chk("excepción adentro del hook (transcript ilegible) → fail-open (pasa, rc 0)", m is None and rc == 0, (m, rc))

# ── 2. relevo con el lanzador reemplazado (en proceso) ─────────────────────────────────────────────────────────────
print("== candados: relevo automático (lanzador falso)")
abiertas = []
try:
    CAND = mod("candados_sc", HOOKS / "candados.py")
    CAND._abrir = lambda prompt: abiertas.append(prompt) or True
    d = {"session_id": "s-relevo", "transcript_path": sesion("s-relevo", CRECIDA), "tool_name": "Agent",
         "tool_input": {"prompt": EDITOR_AD3, "subagent_type": "editor"}}
    m1 = CAND.decidir(d)
    m2 = CAND.decidir(d)
    chk("sesión sucia → abre UNA pestaña nueva con la 1.ª línea de la cola + qué iba a lanzar",
        len(abiertas) == 1 and abiertas[0].startswith("Leé ") and "_SIGUIENTE-SESION.md" in abiertas[0]
        and "[TAREA: EDICION · H77 ad3]" in abiertas[0], abiertas)
    chk("…y le dice al coordinador que la pestaña está abierta (deny igual: no lanza desde acá)",
        bool(m1) and "pestaña" in m1 and "una tanda por sesión (18-11)" in m1, m1)
    chk("2.º intento dentro de 10 min → no abre otra pestaña", len(abiertas) == 1 and bool(m2), (len(abiertas), m2))
    CAND2 = mod("candados_sc2", HOOKS / "candados.py")
    CAND2._sesion_sucia = lambda *a, **k: 1 / 0
    chk("excepción en el chequeo de sesión corta (en proceso) → None (fail-open)", CAND2.decidir(d) is None)
except Exception as ex:  # noqa: BLE001 — antes del cambio no existen _abrir/_sesion_sucia: eso es FALLA, no un crash
    chk("relevo en proceso (lanzador inyectado)", False, repr(ex))

# ── 3. tema_sesion = fuente única; atribución de costo ────────────────────────────────────────────────────────────
print("== tema_sesion + costo_total_renovada")
try:
    sys.path.insert(0, str(EDIC / "scripts" / "comun"))
    sys.path.insert(0, str(EDIC / "scripts" / "analisis"))
    import tema_sesion as TS
    import costo_total_renovada as CTR
    import costo_renovacion as CR
    chk("costo_total_renovada y costo_renovacion usan EL MISMO OTRA_COSA/TANDA de tema_sesion (no copias)",
        CTR.OTRA_COSA is TS.OTRA_COSA and CR.OTRA_COSA is TS.OTRA_COSA and CTR.TANDA is TS.TANDA and CR.TANDA is TS.TANDA)
    chk("OTRA_COSA conserva lo de antes (FOUNDER, Zilvora, lejo3)",
        all(TS.OTRA_COSA.search(s) for s in ("FOUNDER cuerpo", "zilvora", "lejo3 hook")))
    chk("OTRA_COSA suma Cola Flow / HERRAMIENTA / XC",
        all(TS.OTRA_COSA.search(s) for s in ("arreglá Cola Flow", "[TAREA: HERRAMIENTA · P1]", "lo de XC",
                                             "_recursos-xception/CATALOGO.md")), "")
    chk("…pero no la herramienta del MCP ni «xc» suelto", not TS.OTRA_COSA.search("mcp__cola-flow__estado")
        and not TS.OTRA_COSA.search("exceso xc"))
    chk("temas(): Flow por claude-in-chrome y scripts/flow/ (no desempacar_aroll)",
        TS.temas("mcp__claude-in-chrome__computer") == {"FLOW"} and "FLOW" in TS.temas("python scripts/flow/cola.py")
        and not TS.temas("python scripts/flow/desempacar_aroll.py H77"))
    validas = TS.tandas_en_disco()
    # agente HERRAMIENTA cuyo brief nombra H77 → antes se cargaba a H77 como SISTEMA; ahora a ninguna tanda
    ag = PROY / "s-coord" / "subagents" / "agent-a1111111111111111.jsonl"
    ag.parent.mkdir(parents=True, exist_ok=True)
    ag.write_text(pedido("[TAREA: HERRAMIENTA · gates de cartel] medido en H77: el cartel tapa la cara")
                  + bash("g1", 30_000, "python -P scripts/verificar/test_zonas.py H77") + paso("g2", 35_000), encoding="utf-8")
    _, filas = CTR.atribuir(ag, "agente", validas)
    chk("agente HERRAMIENTA que nombra H77 → no se carga a la tanda", filas and all(f[3] == () for f in filas), filas)
    co = PROY / "s-coord.jsonl"
    co.write_text(pedido("seguí con H77") + bash("c1", 70_000, "python -P scripts/estado/estado_reno.py H77")
                  + paso("c2", 75_000, "Agent", {"prompt": "[TAREA: HERRAMIENTA · XC P2] integrá"})
                  + bash("c3", 78_000, "python -P editar.py --solo cierre")
                  + pedido("ahora arreglá Cola Flow") + bash("c4", 80_000, "python -P scripts/flow/cola.py --estado"),
                  encoding="utf-8")
    _, filas = CTR.atribuir(co, "coordinador", validas)
    por = {f[0]: f[3] for f in filas}
    chk("coordinador: H77 → H77; lanzar HERRAMIENTA no va a H77 (el paso siguiente sí hereda); pedido «Cola Flow» "
        "corta la herencia", por.get("c1") == ("H77",) and por.get("c2") == () and por.get("c3") == ("H77",)
        and por.get("c4") == (), por)
except Exception as ex:  # noqa: BLE001
    chk("tema_sesion / atribución", False, repr(ex))

# ── 4. la cola existe desde el prellenado ─────────────────────────────────────────────────────────────────────────
print("== cola_actualizar --crear / prellenar_edicion.asegurar_cola")
T2 = tmp / "dl2" / "H77"
(T2 / "ad1").mkdir(parents=True)
try:
    PRE = mod("prellenar_sc", EDIC / "scripts" / "guion" / "prellenar_edicion.py")
    PRE.asegurar_cola(T2)
    c2 = T2 / "_SIGUIENTE-SESION.md"
    chk("prellenar_edicion.asegurar_cola crea la cola de una tanda sin cola", c2.is_file())
    antes = c2.read_text(encoding="utf-8") if c2.is_file() else ""
    PRE.asegurar_cola(T2)
    despues = c2.read_text(encoding="utf-8") if c2.is_file() else ""
    chk("2.ª vez no la duplica (sólo actualiza filas)", antes.count("| # | tarea | estado |") == 1
        and despues.count("| # | tarea | estado |") == 1 and despues.count("ad1 editar") == 1, despues[:400])
except Exception as ex:  # noqa: BLE001
    chk("asegurar_cola", False, repr(ex))
r = subprocess.run([sys.executable, "-P", str(EDIC / "scripts" / "estado" / "cola_actualizar.py"), str(tmp / "dl3" / "H77"),
                    "--crear"], capture_output=True, text=True, encoding="utf-8", env=ENV, timeout=60)
chk("--crear sobre una carpeta que no existe → no inventa la carpeta (rc ≠ 0)",
    r.returncode != 0 and not (tmp / "dl3").exists(), (r.returncode, r.stdout[-200:]))

print(f"\n{'OK' if not fallas else 'FALLAS: ' + str(len(fallas))} · tmp {tmp}")
sys.exit(1 if fallas else 0)
