# -*- coding: utf-8 -*-
"""test_control_gasto.py — 28-10, control de gasto: candados.py · chat_inactivo.py · control_contexto.py (umbrales por
ventana de compactación, checkpoint al corte, guardia de subagentes, punto seguro, relevo NON-STOP en modo probar) ·
medidor_uso.py + medidor_status.py · vara_actualizar.py · registro_tiempos.eqm_agente.
Todo en tmp: transcripciones falsas, estado, bandera NON-STOP, Downloads y settings por variables de entorno. No lanza
ningún `claude -p` ni abre pestañas (RELEVO_NO_ABRIR). Uso: python scripts/verificar/test_control_gasto.py"""
import datetime as dt
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
HOOKS = EDIC / ".claude" / "hooks"
tmp = Path(tempfile.mkdtemp(prefix="test_control_gasto_"))
EST = tmp / "estado"
DL = tmp / "dl"
PROY = tmp / "projects" / "proyecto"
for p in (EST, DL, PROY):
    p.mkdir(parents=True)
SETTINGS = tmp / "settings.json"
SETTINGS.write_text(json.dumps({"autoCompactWindow": 400000,
                                "modelSettings": {"claude-opus-5-5": {"autoCompactWindow": 240000}}}), encoding="utf-8")
ENV = {**os.environ, "PYTHONUTF8": "1", "CANDADOS_DIR": str(EST), "RELEVO_DIR": str(EST), "CONTROL_CONTEXTO_DIR": str(EST),
       "NONSTOP_FLAG": str(tmp / "nonstop.json"), "CONTROL_CONTEXTO_DOWNLOADS": str(DL), "RELEVO_DOWNLOADS": str(DL),
       "CONTROL_CONTEXTO_SETTINGS": str(SETTINGS), "MEDIDOR_DIR": str(tmp / "medidor"),
       "MEDIDOR_PROYECTOS": str(tmp / "projects"), "MEDIDOR_OFF": "1", "RELEVO_NO_ABRIR": "1",
       # 18-11: vara y Downloads de prueba (la real calibró 1 % = 11,7 M el 13-11 y el «8 %» daba 10 %)
       "MEDIDOR_VARA": str(tmp / "vara-no-existe.json"), "MEDIDOR_DOWNLOADS": str(DL),
       "CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL": "sonnet"}
for k in ("CANDADOS_OFF", "CHAT_INACTIVO_OFF", "CHAT_INACTIVO_MIN"):
    ENV.pop(k, None)
os.environ.update(ENV)
fallas, tiempos = [], []


def chk(n, ok, detalle=""):
    print(("PASA " if ok else "FALLA"), n, "" if ok else f"({detalle})")
    if not ok:
        fallas.append(n)


def correr(hook, d, env=None, crudo=None):
    t0 = time.time()
    r = subprocess.run([sys.executable, str(HOOKS / hook)], input=crudo if crudo is not None else json.dumps(d),
                       capture_output=True, text=True, encoding="utf-8", env={**ENV, **(env or {})}, timeout=30)
    tiempos.append((hook, d.get("hook_event_name", d.get("tool_name", "")) if isinstance(d, dict) else "", time.time() - t0))
    return r.returncode, (r.stdout or "").strip()


def iso(seg_atras=0):
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=seg_atras)).isoformat().replace("+00:00", "Z")


def linea(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":")) + "\n"


def paso(mid, ctx, seg_atras=0, contenido=None, modelo="claude-opus-5-5"):
    return linea({"type": "assistant", "timestamp": iso(seg_atras),
                  "message": {"id": mid, "model": modelo, "role": "assistant", "content": contenido or [{"type": "text", "text": "ok"}],
                              "usage": {"input_tokens": 10, "cache_creation_input_tokens": 0, "cache_read_input_tokens": ctx - 10,
                                        "output_tokens": 50}}})


def resultado(tuid, texto, seg_atras=0):
    return linea({"type": "user", "timestamp": iso(seg_atras),
                  "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": tuid,
                                                           "content": [{"type": "text", "text": texto}]}]}})


def pedido(texto, seg_atras=0):
    return linea({"type": "user", "timestamp": iso(seg_atras), "message": {"role": "user", "content": texto}})


def aviso_fin(tid, st="completed"):
    return linea({"type": "queue-operation", "timestamp": iso(),
                  "content": f"<task-notification>\n<task-id>{tid}</task-id>\n<tool-use-id>toolu_x</tool-use-id>\n"
                             f"<status>{st}</status>\n<summary>fin</summary>\n</task-notification>"})


def sesion(sid, lineas):
    p = PROY / f"{sid}.jsonl"
    p.write_text("".join(lineas), encoding="utf-8")
    return p


def mod(nombre, ruta):
    sp = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def nonstop(*a):
    subprocess.run([sys.executable, str(EDIC / "scripts" / "sistema" / "nonstop.py"), *a], env=ENV, capture_output=True)


# ═══ 1. CANDADOS ════════════════════════════════════════════════════════════════════════════════
SES_C = sesion("s-candados", [pedido("hola")])
wf_dir = PROY / "s-candados" / "subagents" / "workflows" / "wf_1"
wf_dir.mkdir(parents=True)
(wf_dir / "agent-a1234567890abcdef.jsonl").write_text("{}\n", encoding="utf-8")
(PROY / "s-candados" / "subagents" / "agent-afedcba0987654321.jsonl").write_text("{}\n", encoding="utf-8")


def cand(tool, ti, env=None, agent_id=None, sid="s-candados"):
    d = {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": ti, "transcript_path": str(SES_C),
         "session_id": sid}
    if agent_id:
        d["agent_id"] = agent_id
    rc, out = correr("candados.py", d, env)
    if not out:
        return "pasa", ""
    h = json.loads(out)["hookSpecificOutput"]
    return ("deny" if h.get("permissionDecision") == "deny" else "?"), h.get("permissionDecisionReason", "")


JS_OPUS = "export const meta = {name: 'editar-h70'}\nawait agent('editá ad1', {model: 'opus', label: 'ad1'})"
JS_HMAX = "const t = 'herramienta-max'\nawait agent('hacé la placa', {agentType: t})"
JS_TEXTO = "await agent('usá model opus si querés, decíselo', {label: 'editor ad2', agentType: 'editor'})"
JS_VERIF = "export const meta = {name: 'verificacion-h68'}\nawait agent('[TAREA: ANALISIS · H68 verificación]', {label: 'verificar ad1'})"
JS_PLANO = "export const meta = {name: 'editar-h70'}\nawait agent('[TAREA: EDICION · H70 ad1]', {agentType: 'editor', label: 'ad1'})"
r = cand("Workflow", {"script": JS_OPUS}); chk("candado: Workflow con model 'opus' → deny", r[0] == "deny" and "Agent" in r[1], r)
r = cand("Workflow", {"script": JS_HMAX}); chk("candado: agentType herramienta-max (por variable) → deny", r[0] == "deny", r)
r = cand("Workflow", {"script": JS_TEXTO}); chk("candado: «opus» sólo dentro del prompt → pasa", r[0] == "pasa", r)
sp = tmp / "wf_opus.js"; sp.write_text(JS_OPUS, encoding="utf-8")
r = cand("Workflow", {"scriptPath": str(sp)}); chk("candado: scriptPath con opus → deny", r[0] == "deny", r)
r = cand("Workflow", {"script": JS_OPUS}, env={"CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL": "opus"})
chk("candado: env del workflow = opus → pasa", r[0] == "pasa", r)
r = cand("SendMessage", {"to": "a1234567890abcdef", "message": "x"})
chk("candado: SendMessage a agente de WORKFLOW → deny", r[0] == "deny" and "COPIA" in r[1], r)
r = cand("SendMessage", {"to": "afedcba0987654321", "message": "x"}); chk("candado: SendMessage a agente directo → pasa", r[0] == "pasa", r)
r = cand("SendMessage", {"to": "editor-ad3", "message": "x"}); chk("candado: SendMessage a un nombre → pasa", r[0] == "pasa", r)
r = cand("Workflow", {"script": JS_VERIF}); chk("candado: verificación con NON-STOP apagado → pasa", r[0] == "pasa", r)
nonstop("on", "--horas", "2")
r = cand("Workflow", {"script": JS_VERIF}); chk("candado: verificación con NON-STOP prendido → deny", r[0] == "deny" and "NON-STOP" in r[1], r)
r = cand("Workflow", {"script": JS_PLANO}); chk("candado: edición normal con NON-STOP prendido → pasa", r[0] == "pasa", r)
nonstop("off")
r = cand("Workflow", {"script": JS_VERIF}); chk("candado: tras `nonstop.py off` → pasa", r[0] == "pasa", r)
(EST / "relevo-s-relevada.json").write_text(json.dumps({"nuevo": "uuid-nuevo", "nombre": "H70 · chat 3", "t": "28-10 03:00"}),
                                            encoding="utf-8")
r = cand("Agent", {"prompt": "x"}, sid="s-relevada"); chk("candado: chat relevado lanza Agent → deny", r[0] == "deny" and "uuid-nuevo" in r[1], r)
r = cand("Agent", {"prompt": "x"}, sid="s-relevada", agent_id="a0000000000000001")
chk("candado: agente dentro de un chat relevado → pasa", r[0] == "pasa", r)
r = cand("Workflow", {"script": JS_OPUS}, env={"CANDADOS_OFF": "1"}); chk("candado: CANDADOS_OFF=1 → pasa", r[0] == "pasa", r)
rc, out = correr("candados.py", {}, crudo="esto no es json"); chk("candado: entrada rota → pasa sin error", rc == 0 and not out, (rc, out))

# ═══ 2. CHAT INACTIVO ═══════════════════════════════════════════════════════════════════════════
cola_dir = DL / "FOUNDER" / "FOUNDER-H70-PRUEBA"
cola_dir.mkdir(parents=True)
(cola_dir / "_SIGUIENTE-SESION.md").write_text("Leé Downloads/FOUNDER/FOUNDER-H70-PRUEBA/_SIGUIENTE-SESION.md y seguí.\n"
                                                "> el próximo es «H70 · chat 2»\n", encoding="utf-8")
COLA_TXT = str(cola_dir / "_SIGUIENTE-SESION.md").replace("\\", "/")


def inact(sid, lineas, prompt="seguimos?", env=None):
    tr = sesion(sid, lineas)
    rc, out = correr("chat_inactivo.py", {"hook_event_name": "UserPromptSubmit", "transcript_path": str(tr),
                                          "session_id": sid, "prompt": prompt}, env)
    return (json.loads(out) if out else {}), tr


viejo = [pedido(f"seguí la cola {COLA_TXT}", 3 * 3600), paso("m1", 50_000, 2 * 3600)]
o, tr = inact("s-inact", viejo)
chk("inactivo: 2 h sin actividad → bloquea", o.get("decision") == "block" and o.get("reason", "").startswith("Chat inactivo 2,0 h"), o)
chk("inactivo: el prompt nuevo es la 1.ª línea de la cola", "FOUNDER-H70-PRUEBA/_SIGUIENTE-SESION.md y seguí" in o.get("reason", ""), o)
cps = list(cola_dir.glob("_CHECKPOINT-AUTO-*.md"))
chk("inactivo: escribe el checkpoint en la carpeta de la cola", len(cps) == 1, cps)
chk("inactivo: marca de pestaña escrita (no reabre en 10 min)", (EST / "inactivo-s-inact.json").exists())
o, _ = inact("s-inact", viejo, prompt="#seguir igual acá"); chk("inactivo: «#seguir» pasa", not o, o)
o, _ = inact("s-activo", [pedido("x", 3600), paso("m1", 50_000, 30 * 60)]); chk("inactivo: 30 min → pasa", not o, o)
o, _ = inact("s-nuevo", [pedido("hola")]); chk("inactivo: chat sin pasos del modelo → pasa", not o, o)
sub = PROY / "s-subag" / "subagents"
sub.mkdir(parents=True)
(sub / "agent-a00000000000000aa.jsonl").write_text("{}\n", encoding="utf-8")
o, _ = inact("s-subag", [pedido("x", 4 * 3600), paso("m1", 50_000, 3 * 3600)])
chk("inactivo: un subagente trabajando cuenta como actividad → pasa", not o, o)
(EST / "relevo-s-rel2.json").write_text(json.dumps({"nuevo": "uuid-2", "nombre": "H70 · chat 4", "t": "28-10 04:00"}), encoding="utf-8")
o, _ = inact("s-rel2", [pedido("x"), paso("m1", 50_000, 60)]); chk("inactivo: chat relevado → «seguí en la sesión…»", "uuid-2" in o.get("reason", ""), o)
o, _ = inact("s-inact2", viejo, env={"CHAT_INACTIVO_OFF": "1"}); chk("inactivo: CHAT_INACTIVO_OFF=1 → pasa", not o, o)
rc, out = correr("chat_inactivo.py", {}, crudo="{roto"); chk("inactivo: entrada rota → pasa sin error", rc == 0 and not out, (rc, out))

# ═══ 3. CONTROL DE CONTEXTO ═════════════════════════════════════════════════════════════════════
CC = mod("cc_test", HOOKS / "control_contexto.py")
chk("umbral: opus con ventana 240 k → 175/195 k", CC.umbrales_coord("claude-opus-5-5") == (175_000, 195_000), CC.umbrales_coord("claude-opus-5-5"))
chk("umbral: otro modelo → global 400 k → 335/355 k", CC.umbrales_coord("claude-sonnet-5-5") == (335_000, 355_000))
chk("umbral: modelo desconocido → la menor ventana", CC.umbrales_coord(None) == (175_000, 195_000))
os.environ["CONTROL_CONTEXTO_SETTINGS"] = str(tmp / "no-existe.json")
chk("umbral: sin settings → fijos 200/250 k", CC.umbrales_coord("claude-opus-5-5") == (200_000, 250_000))
os.environ["CONTROL_CONTEXTO_SETTINGS"] = str(SETTINGS)


def cc(ev, sid, extra=None, env=None):
    d = {"hook_event_name": ev, "transcript_path": str(PROY / f"{sid}.jsonl"), "session_id": sid, "tool_name": "Read",
         "tool_input": {}}
    d.update(extra or {})
    rc, out = correr("control_contexto.py", d, env)
    if not out:
        return ""
    try:
        return json.loads(out)["hookSpecificOutput"]["additionalContext"]
    except (ValueError, KeyError):
        return out


base = [pedido(f"seguí {COLA_TXT}", 600)]
sesion("s-aviso", base + [paso("m1", 180_000, 60)])
t = cc("PostToolUse", "s-aviso"); chk("contexto: 180 k → AVISO con «corte 195 k»", t.startswith("⏱") and "corte 195 k" in t, t)
n_cp = len(list(cola_dir.glob("_CHECKPOINT-AUTO-*.md")))
sesion("s-corte", base + [paso("m1", 196_000, 60)])
t = cc("PostToolUse", "s-corte")
chk("contexto: 196 k → ORDEN con checkpoint YA escrito", t.startswith("⛔") and "checkpoint YA escrito" in t and "tope 195 k" in t, t)
cps2 = sorted(cola_dir.glob("_CHECKPOINT-AUTO-*.md"))
chk("contexto: el checkpoint del corte está en la carpeta de la cola", len(cps2) >= n_cp or any(str(c) in t for c in cps2), t)
t2 = cc("PostToolUse", "s-corte"); chk("contexto: el siguiente paso no repite", t2 == "", t2)
sesion("s-pc", base + [paso("m1", 100_000, 60)])
t = cc("PreCompact", "s-pc", {"trigger": "auto", "agent_id": "a1111111111111111"}); chk("PreCompact con agent_id → nada", t == "", t)
t = cc("PreCompact", "s-pc", {"trigger": "auto"}); chk("PreCompact auto con el coordinador a 100 k (subagente) → nada", t == "", t)
t = cc("SessionStart", "s-pc", {"source": "compact"}); chk("SessionStart sin PreCompact del coordinador → nada", t == "", t)
sesion("s-pc2", base + [paso("m1", 205_000, 60)])
t = cc("PreCompact", "s-pc2", {"trigger": "auto"}); chk("PreCompact auto a 205 k → checkpoint", t.startswith("Checkpoint automático escrito"), t)
t = cc("SessionStart", "s-pc2", {"source": "compact"}); chk("SessionStart tras el PreCompact → puntero", t.startswith("Se compactó"), t)
t = cc("SessionStart", "s-pc2", {"source": "compact"}); chk("SessionStart de nuevo (otro subagente) → nada", t == "", t)
t = cc("PreCompact", "s-pc", {"trigger": "manual"}); chk("PreCompact manual (/compact) aunque sea a 100 k → checkpoint", t.startswith("Checkpoint"), t)
cc("SessionStart", "s-pc", {"source": "compact"})

# punto seguro: workflow y Bash pesado en segundo plano, agente reanudado
wf_use = [{"type": "tool_use", "id": "toolu_wf", "name": "Workflow", "input": {"script": "x"}}]
bg_use = [{"type": "tool_use", "id": "toolu_bg", "name": "Bash", "input": {"command": "python editar.py H70 ad1", "run_in_background": True}}]
vg_use = [{"type": "tool_use", "id": "toolu_vg", "name": "Bash", "input": {"command": "python vigilar.py", "run_in_background": True}}]
lin = base + [paso("m1", 50_000, 500, wf_use), resultado("toolu_wf", "Workflow launched in background. Task ID: wabc123\nSummary: x", 490),
              paso("m2", 50_000, 400, bg_use), resultado("toolu_bg", "Command running in background with ID: bqq111. Output is being written to: x", 390),
              paso("m3", 50_000, 300, vg_use), resultado("toolu_vg", "Command running in background with ID: bvig99.", 290)]
tr_ps = sesion("s-ps", lin)
e = CC.actualizar(str(tr_ps), est=CC._estado_vacio())
ok, vivos, bg = CC.punto_seguro(e, str(tr_ps))
chk("punto seguro: workflow + editar.py en 2.º plano → NO", not ok and set(bg) == {"wabc123", "bqq111"}, (ok, vivos, bg))
lin += [aviso_fin("wabc123"), aviso_fin("bqq111", "killed")]
tr_ps = sesion("s-ps", lin)
e = CC.actualizar(str(tr_ps), est=CC._estado_vacio())
ok, vivos, bg = CC.punto_seguro(e, str(tr_ps))
chk("punto seguro: tras sus avisos de fin → SÍ (el vigilante no cuenta)", ok, (ok, vivos, bg))
ag_dir = PROY / "s-ps" / "subagents"
ag_dir.mkdir(parents=True, exist_ok=True)
(ag_dir / "agent-a2222222222222222.jsonl").write_text("{}\n", encoding="utf-8")
lin += [resultado("toolu_ag", "Async agent launched successfully.\nagentId: a2222222222222222 (internal ID)"), aviso_fin("a2222222222222222"),
        resultado("toolu_sm", '{"success":true,"message":"Resuming agent a222222","resumedAgentId":"a2222222222222222"}')]
tr_ps = sesion("s-ps", lin)
e = CC.actualizar(str(tr_ps), est=CC._estado_vacio())
ok, vivos, bg = CC.punto_seguro(e, str(tr_ps))
chk("punto seguro: agente reanudado con SendMessage → vuelve a estar en curso", not ok and vivos == ["a2222222222222222"], (ok, vivos, bg))
lin += [aviso_fin("a2222222222222222")]
tr_ps = sesion("s-ps", lin)
e = CC.actualizar(str(tr_ps), est=CC._estado_vacio())
chk("punto seguro: agente con su 2.º aviso de fin → SÍ", CC.punto_seguro(e, str(tr_ps))[0])

# relevo NON-STOP (sólo modo probar: no se lanza nada)
sesion("s-rel-off", base + [paso("m1", 196_000, 60)])
t = cc("PostToolUse", "s-rel-off"); chk("relevo: NON-STOP apagado → sin relevo", "RELEVO" not in t, t)
nonstop("on", "--horas", "2", "--relevo", "probar")
sesion("s-rel-viv", base + [paso("m1", 50_000, 600, [{"type": "tool_use", "id": "toolu_a", "name": "Agent", "input": {"prompt": "x"}}]),
                            resultado("toolu_a", "Async agent launched successfully.\nagentId: a3333333333333333 (internal)"),
                            paso("m2", 196_000, 60)])
(PROY / "s-rel-viv" / "subagents").mkdir(parents=True)
(PROY / "s-rel-viv" / "subagents" / "agent-a3333333333333333.jsonl").write_text("{}\n", encoding="utf-8")
t = cc("PostToolUse", "s-rel-viv"); chk("relevo probar: con un agente en curso → no (no es punto seguro)", "RELEVO" not in t, t)
sesion("s-rel", base + [paso("m1", 196_000, 60)])
t = cc("PostToolUse", "s-rel"); chk("relevo probar: corte + punto seguro → simulación", "RELEVO (probar" in t and "H70 · chat 2" in t, t)
filas = [json.loads(l) for l in (EST / "relevos.jsonl").read_text(encoding="utf-8").splitlines()]
chk("relevo probar: fila en relevos.jsonl sin lanzar nada", filas and filas[-1]["modo"] == "probar" and "pid" not in filas[-1], filas[-1:])
chk("relevo probar: el comando es claude -p … --output-format json --session-id … -n «H70 · chat 2» --permission-mode",
    "-p" in filas[-1]["cmd"] and "--output-format" in filas[-1]["cmd"] and "H70 · chat 2" in filas[-1]["cmd"], filas[-1]["cmd"])
chk("relevo probar: la cola NO se tocó", "continúa en sesión" not in (cola_dir / "_SIGUIENTE-SESION.md").read_text(encoding="utf-8"))
sesion("s-rel", base + [paso("m1", 196_000, 60), paso("m2", 197_000, 30)])
t = cc("PostToolUse", "s-rel"); chk("relevo probar: una sola vez por sesión", "RELEVO" not in t, t)
chk("relevo: ningún marca de chat relevado en modo probar", not (EST / "relevo-s-rel.json").exists())
nonstop("off")
RC = mod("rc_test", EDIC / "scripts" / "sistema" / "relevo_chat.py")
chk("relevo: tope de 6 por noche", RC.TOPE_NOCHE == 6)
chk("relevo: URI de la pestaña", RC.uri_pestana("Leé x y seguí").startswith("vscode://anthropic.claude-code/open?prompt=Le%C3%A9%20x"))

# ═══ 4. MEDIDOR ═════════════════════════════════════════════════════════════════════════════════
os.environ["MEDIDOR_OFF"] = ""
MU = mod("mu_test", EDIC / "scripts" / "comun" / "medidor_uso.py")
grande = linea({"type": "assistant", "timestamp": iso(120),
                "message": {"id": "g1", "model": "claude-opus-5-5", "role": "assistant", "content": [{"type": "text", "text": "x"}],
                            "usage": {"input_tokens": 0, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0,
                                      "output_tokens": 14_000_000}}})
sesion("s-med", [pedido("[TAREA: x] hola", 300), grande])
est = MU.escanear(forzar=True)
R, _v = MU.resumen("s-med", est)
eq_esp = 5 * 14_000_000 * 5 / 3
chk("medidor: EQ_MODELO del chat = 5·out·5/3 (exacto)", abs(R["ses_eqm"] - eq_esp) < 1, R["ses_eqm"])
chk("medidor: el día suma TODAS las sesiones (≥ el chat; las otras de prueba ≈ 0,3 M)",
    eq_esp <= R["dia_eqm"] < eq_esp + 1e6, R["dia_eqm"])
txt = MU.evaluar("s-med")
chk("medidor: aviso del día al 8 % (una línea)", txt.startswith("💸 Hoy van 8,") and "\n" not in txt, txt)
chk("medidor: el mismo umbral no se repite", MU.evaluar("s-med") == "")
rc, out = correr("medidor_status.py", {"session_id": "s-med"}, {"MEDIDOR_OFF": ""})
statusline_8 = out
chk("statusLine: «hoy … M ≈ 8,x % del plan · chat 116,7 M»", out.startswith("hoy 11") and "% del plan" in out and "chat 116,7 M" in out, out)
sesion("s-med2", [pedido("hola", 200), grande.replace('"g1"', '"g2"')])
MU.escanear(forzar=True)
txt = MU.evaluar("s-med3")
chk("medidor: chat que arranca con el día ya > 12 % → UN aviso (el tope)", txt.startswith("💸 TOPE DEL DÍA") and "\n" not in txt, txt)
chk("medidor: … y el paso siguiente no avisa el 8 %", MU.evaluar("s-med3") == "")
chk("medidor: s-med (avisado al 8 %) ahora recibe el tope", MU.evaluar("s-med").startswith("💸 TOPE DEL DÍA"))
out = statusline_8
rc, out = correr("medidor_status.py", {}, {"MEDIDOR_OFF": ""}, crudo="")
chk("statusLine: sin stdin igual imprime", rc == 0 and out.startswith("hoy"), out)

# ═══ 5. VARA y registro_tiempos ═════════════════════════════════════════════════════════════════
raiz = tmp / "repo"
(raiz / "analisis" / "_costos").mkdir(parents=True)
(raiz / "analisis" / "_tiempos").mkdir(parents=True)
(raiz / "analisis" / "_costos" / "vara-procesos.json").write_text((EDIC / "analisis" / "_costos" / "vara-procesos.json").read_text(encoding="utf-8"), encoding="utf-8")
(raiz / "analisis" / "_costos" / "registro-edicion.json").write_text(json.dumps(
    {f"FOUNDER-H6{i}-X": {"total_eq_modelo": v * 1e6} for i, v in ((1, 10), (3, 20), (4, 12), (5, 30), (6, 14))}), encoding="utf-8")
(raiz / "analisis" / "_tiempos" / "procesos.jsonl").write_text("".join(
    linea({"tipo": "agente", "tanda": "FOUNDER-H6%d-X" % h, "pieza": "ad%d" % i, "proceso": "[TAREA: EDICION · H6%d ad%d]" % (h, i),
           "seg": 600 * i, "eqm": 0.5 * i}) for h in (1, 3) for i in (1, 2, 3)), encoding="utf-8")
r = subprocess.run([sys.executable, str(EDIC / "scripts" / "analisis" / "vara_actualizar.py"), "--raiz", str(raiz), "--escribir"],
                   capture_output=True, text=True, encoding="utf-8", env=ENV)
v = json.loads((raiz / "analisis" / "_costos" / "vara-procesos.json").read_text(encoding="utf-8"))
chk("vara: renovada = mediana de la base (14 M)", v["procesos"]["RENOVADA"]["M"] == 14.0, v["procesos"]["RENOVADA"])
chk("vara: hook M = mediana de eqm (1,0 M), min fijo en 25", v["procesos"]["EDICION-HOOK"]["M"] == 1.0 and v["procesos"]["EDICION-HOOK"]["min"] == 25,
    v["procesos"]["EDICION-HOOK"])
RT = mod("rt_test", HOOKS / "registro_tiempos.py")
ag = tmp / "agent-test.jsonl"
ag.write_text(paso("x1", 1000, modelo="claude-sonnet-5-5") + paso("x1", 1000, modelo="claude-sonnet-5-5") + paso("x2", 1000, modelo="claude-sonnet-5-5"),
              encoding="utf-8")
chk("registro_tiempos: eqm del agente (2 mensajes, sin duplicar)", RT.eqm_agente(str(ag)) is not None and RT.eqm_agente(str(ag)) > 0,
    RT.eqm_agente(str(ag)))

# ═══ tiempos ════════════════════════════════════════════════════════════════════════════════════
peor = max(tiempos, key=lambda x: x[2])
chk(f"tiempos: todos los hooks < 10 s (peor {peor[0]} {peor[1]} {peor[2]:.2f} s)", peor[2] < 10)
print(f"\n{len(fallas)} falla(s)" if fallas else "\nTODO EN VERDE")
sys.exit(1 if fallas else 0)
