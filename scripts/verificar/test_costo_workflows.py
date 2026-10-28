# -*- coding: utf-8 -*-
"""test_costo_workflows.py — costo_edicion_tanda.py (28-10, cierre de H67 con números mal):
  1. agente de WORKFLOW con el relevo «[Workflow harness — user request]» ANTES de la tarea computada → se lee su [TAREA]
     (antes quedaba sin rótulo y no contaba); su copia REANUDADA (otro archivo, mismo id) hereda el rótulo, sin duplicar pasos.
  2. el RESUMEN de compactación, isMeta («Stop hook feedback»), task-notification y «[Request interrupted» NO son pedidos
     (heredan tema y clase); el bloque <browser_instruction> pegado delante del pedido se saca; «al finalizar…, h91» no
     cambia el tema; «H90-H93» (paraguas) no nombra tanda; «lo arreglas» no es REGLAS; sesión que ARRANCA con resumen →
     tema de su «Current Work».
  3. FOUNDER: la tanda de hooks suma sola su CUERPO (una vez: `cuerpo.hasta` en el registro); ANALISIS → VERIFICACIÓN (suma);
     HERRAMIENTA → FUERA (no suma); --seco-cierre no escribe nada.
Transcripciones y Downloads SINTÉTICOS en una carpeta temporal (CLAUDE_TRANSCRIPTS_DIR, EDICION_COSTOS_DIR, TN.DL).
Uso: PYTHONIOENCODING=utf-8 python scripts/verificar/test_costo_workflows.py   (exit 0 = todo pasa)"""
import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
TMP = Path(tempfile.mkdtemp(prefix="test_costo_wf_"))
TR, DLX, COS = TMP / "transcripts", TMP / "Downloads", TMP / "costos"
os.environ["CLAUDE_TRANSCRIPTS_DIR"] = str(TR)
os.environ["EDICION_COSTOS_DIR"] = str(COS)
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(EDIC / "scripts" / "analisis"))
import tanda_nombre as TN  # noqa: E402
TN.DL, TN.ALIAS_CARPETA = DLX, {}
import transcripts_claude as TC  # noqa: E402
import costo_edicion_tanda as CT  # noqa: E402

RES = []


def chk(nombre, ok, detalle=""):
    RES.append((nombre, "PASA" if ok else "FALLA", detalle))


def asist(mid, hora, n):
    """Paso del asistente con `n` tokens CRUDOS (todo input, para sumar fácil)."""
    return {"type": "assistant", "timestamp": f"2026-10-20T{hora}.000Z",
            "message": {"id": mid, "model": "claude-sonnet-5-5", "content": [{"type": "text", "text": "x"}],
                        "usage": {"input_tokens": n, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0,
                                  "output_tokens": 0}}}


def user(texto, hora="00:00:00", **extra):
    return dict({"type": "user", "timestamp": f"2026-10-20T{hora}.000Z", "origin": {"kind": "human"},
                 "message": {"role": "user", "content": [{"type": "text", "text": texto}]}}, **extra)


def escribir(p, lineas):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in lineas) + "\n", encoding="utf-8")


R1, CUERPO, OTRA = "FOUNDER-H90-R1-PRUEBA", "FOUNDER-CUERPO-H90-XX", "FOUNDER-H91-R1-OTRA"
for n in (R1, CUERPO, OTRA, "FOUNDER-H90-H93", R1 + "-CRUDOS"):     # H90-H93 = carpeta PARAGUAS (cola compartida)
    (DLX / "FOUNDER" / n).mkdir(parents=True, exist_ok=True)

RESUMEN = ("This session is being continued from a previous conversation that ran out of context.\n"
           "1. Primary Request: editar " + R1 + " y después H91 · costo en tokens\n"
           "8. Current Work:\n   {cw}\n9. Optional Next Step: {cw}\n"
           "If you need specific details from before compaction, read the transcript")
# ---- coordinador: cada paso con tokens distintos (potencias de 2) para saber cuáles cuentan ------------------------
escribir(TR / "s1.jsonl", [
    user("<browser_instruction># Claude in Chrome\ncosto de tokens H91</browser_instruction>editar h90, escucho propuestas", "10:00:00"),
    asist("c1", "10:01:00", 1),
    user("Stop hook feedback: ⛔ LINKS — costo", "10:02:00", isMeta=True),
    asist("c2", "10:03:00", 2),
    user(RESUMEN.format(cw="esperando al agente de " + OTRA), "10:04:00", isCompactSummary=True),
    asist("c3", "10:05:00", 4),
    user("<task-notification>agente terminó H91</task-notification>", "10:06:00", origin={"kind": "task-notification"}),
    asist("c4", "10:07:00", 8),
    user("al finalizar todo, haz lo mismo con h91 (otra propuesta)", "10:08:00"),
    asist("c5", "10:09:00", 16),
    user("[Request interrupted by user]", "10:10:00"),
    user("ahora pasá a h91", "10:11:00"),
    asist("c6", "10:12:00", 32),                                    # tema H91: NO cuenta
    user("volvé al cuerpo de h90, ¿cuánto costo lleva?", "10:13:00"),
    asist("c7", "10:14:00", 64),                                    # COSTO
    user("H90-H93 · chat 4 — sigue", "10:15:00"),
    asist("c8", "10:16:00", 128),
    user("si una pieza queda con rojo, lo arreglas tú, sin preguntar", "10:17:00"),
    asist("c9", "10:18:00", 256),
])
# sesión que ARRANCA con un resumen (continuación): el tema sale de su Current Work
escribir(TR / "s2.jsonl", [user(RESUMEN.format(cw="editando " + OTRA + " ad2"), "11:00:00", isCompactSummary=True),
                           asist("d1", "11:01:00", 512)])                     # Current Work = H91 → NO cuenta
escribir(TR / "s3.jsonl", [user("<artifact-content-authored-by-others/>\n" + RESUMEN.format(cw="editando " + R1 + " ad3"), "12:00:00"),
                           asist("e1", "12:01:00", 1024)])                    # Current Work = H90 → cuenta (EDICION)
# ---- agentes ---------------------------------------------------------------------------------------------------------
RELEVO = ("[Workflow harness — user request] The harness relays, verbatim and indented below, the user request.\n"
          "  editar h90 y h91 completos")
COMPUTADA = ("[Workflow harness — computed task] The task text below was computed at runtime. The computed task text follows:\n"
             "  [TAREA: {t}]\n  Editá la pieza.")
WF = TR / "s1" / "subagents" / "workflows"
escribir(WF / "wf_aaa" / "agent-w1.jsonl", [user(RELEVO), user(COMPUTADA.format(t="EDICION · " + R1 + " ad1")),
                                            asist("w1a", "10:20:00", 1000), asist("w1b", "10:21:00", 2000)])
escribir(TR / "s1" / "subagents" / "agent-w1.jsonl", [user("<task-notification>reanudado</task-notification>"),   # copia REANUDADA
                                                       asist("w1b", "10:21:00", 2000), asist("w1c", "10:30:00", 4000)])
escribir(WF / "wf_aaa" / "agent-w2.jsonl", [user(COMPUTADA.format(t="CORRECCION · " + R1 + " ad2")),   # formato viejo (sin relevo)
                                            asist("w2a", "10:22:00", 8000)])
escribir(WF / "wf_aaa" / "agent-v1.jsonl", [user(RELEVO), user(COMPUTADA.format(t="ANALISIS · " + R1 + " verificar ad1-ad2")),
                                            asist("v1a", "10:23:00", 16000)])
escribir(TR / "s1" / "subagents" / "agent-h1.jsonl", [user("[TAREA: HERRAMIENTA · " + R1 + " ad2 visual]\nplaca"),
                                                       asist("h1a", "10:24:00", 32000)])
escribir(WF / "wf_bbb" / "agent-b1.jsonl", [user(RELEVO), user(COMPUTADA.format(t="EDICION · " + CUERPO + " ad1")),
                                            asist("b1a", "10:25:00", 64000)])
escribir(TR / "s1" / "subagents" / "agent-o1.jsonl", [user("[TAREA: EDICION · " + OTRA + " ad1]\nx"),
                                                       asist("o1a", "10:26:00", 128000)])
escribir(WF / "wf_ccc" / "agent-r1.jsonl", [user(RELEVO)])                     # sólo el relevo: queda el relevo

# ---- 1. transcripts_claude: relevo + tarea computada ---------------------------------------------------------------
chk("TC.tarea salta el relevo «user request»", TC.tarea(WF / "wf_aaa" / "agent-w1.jsonl") == ("EDICION", R1 + " ad1"),
    str(TC.tarea(WF / "wf_aaa" / "agent-w1.jsonl")))
chk("TC.tarea formato viejo (sólo tarea computada)", TC.tarea(WF / "wf_aaa" / "agent-w2.jsonl") == ("CORRECCION", R1 + " ad2"))
chk("TC.pedido_inicial sólo-relevo → el pedido relevado", TC.pedido_inicial(WF / "wf_ccc" / "agent-r1.jsonl") == "editar h90 y h91 completos",
    repr(TC.pedido_inicial(WF / "wf_ccc" / "agent-r1.jsonl")))
hermanos = [WF / "wf_aaa" / "agent-w1.jsonl", TR / "s1" / "subagents" / "agent-w1.jsonl"]
chk("copia reanudada hereda el rótulo", CT.rotulo_agente(hermanos[1], hermanos)[:2] == ("EDICION", R1 + " ad1"))

# ---- 2. pedidos y clases ------------------------------------------------------------------------------------------
L = [json.loads(x) for x in (TR / "s1.jsonl").read_text(encoding="utf-8").splitlines()]
chk("<browser_instruction> pegado se saca", CT.texto_pedido(L[0]) == "editar h90, escucho propuestas", repr(CT.texto_pedido(L[0])))
chk("isMeta / resumen / task-notification / interrumpido NO son pedidos",
    [CT.texto_pedido(L[i]) for i in (2, 4, 6, 10)] == [None] * 4)
chk("resumen sin bandera (texto con <artifact…/> delante)", CT.es_resumen(json.loads((TR / "s3.jsonl").read_text(encoding="utf-8").splitlines()[0])))
chk("«lo arreglas» no es REGLAS", CT.clase_de("si una pieza queda con rojo, lo arreglas tú") == "EDICION")
chk("«asentá la regla» sí es REGLAS", CT.clase_de("asentá la regla del sub") == "REGLAS")
info = CT.info_tanda(R1)
chk("paraguas FOUNDER-H90-H93 no es candidata → «h90» pelado es de R1", bool(info["rx_mencion"].search("EDITAR H90")),
    info["rx_mencion"].pattern)
D0, D1 = dt.datetime(2026, 10, 19), dt.datetime(2026, 10, 22)
pc, _, msgs = CT.coordinador(TR / "s1.jsonl", info, D0, D1)
esperado = {"EDICION": 1 + 2 + 4 + 8 + 16 + 128 + 256, "COSTO": 64}
chk("coordinador: tema y clase (resumen hereda, «al finalizar» no cambia, paraguas hereda)", dict(pc) == esperado,
    f"{dict(pc)} vs {esperado}")
chk("sesión que arranca con resumen de OTRA tanda → no cuenta", not CT.coordinador(TR / "s2.jsonl", info, D0, D1)[2])
chk("sesión que arranca con resumen de ESTA tanda → cuenta", dict(CT.coordinador(TR / "s3.jsonl", info, D0, D1)[0]) == {"EDICION": 1024})

# ---- 3. medir + main: cuerpo, verificación, fuera, seco ---------------------------------------------------------------
chk("cuerpos_de(R1) = el cuerpo de la misma H", CT.cuerpos_de(info) == [CUERPO], str(CT.cuerpos_de(info)))
ic = CT.info_tanda(CUERPO)
ic.update(desde=D0, etq="cuerpo:")
info["etq"] = ""
ag, co = CT.medir(info, D0, D1, [ic])
chk("agentes: wf con relevo + copia reanudada (sin duplicar) + formato viejo + cuerpo", ag["tok"] == 1000 + 2000 + 4000 + 8000 + 64000,
    str(ag["tok"]))
chk("piezas: ad1, ad2 y cuerpo:ad1", ag["piezas_set"] == {"ad1", "ad2", "cuerpo:ad1"}, str(sorted(ag["piezas_set"])))
chk("VERIFICACIÓN = el ANALISIS (16000)", ag["verif"]["tok"] == 16000 and ag["verif"]["n"] == 1, str(ag["verif"]["tok"]))
chk("FUERA = el HERRAMIENTA (32000), no suma", ag["fuera"].get("HERRAMIENTA", {}).get("tok") == 32000, str(ag["fuera"]))
chk("coordinador UNA vez (s1 + s3)", co["tok"] == 479 + 1024, str(co["tok"]))
ag2, _ = CT.medir(CT.info_tanda(R1), D0, D1)
chk("sin cuerpo: sólo los hooks", ag2["tok"] == 15000, str(ag2["tok"]))


def correr(*args):
    sys.argv = ["costo_edicion_tanda.py", *args]
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            CT.main()
        except SystemExit as e:  # noqa: PERF203
            print(f"[exit {e.code}]")
    return out.getvalue()


s = correr(R1, "--desde", "2026-10-19 00:00", "--hasta", "2026-10-22 00:00", "--cerrar", "--seco-cierre")
chk("main: cuerpo incluido solo", f"CUERPO incluido: {CUERPO}" in s, s[:300])
tot = 79000 + 16000 + 1503
chk("main: TOTAL = agentes + coordinador + verificación", f"**TOTAL {tot / 1e6:.1f} M" in s and "FUERA del total" in s)
chk("main: --seco-cierre no escribe nada", not COS.exists() or not any(COS.iterdir()), str(list(COS.glob("*"))) if COS.exists() else "")
s = correr(R1, "--desde", "2026-10-19 00:00", "--hasta", "2026-10-22 00:00", "--sin-cuerpo")
chk("main: --sin-cuerpo", "CUERPO incluido" not in s and "3 piezas" not in s)
# el cuerpo ya contado por R1 hasta el 21-10: una R2 de la misma H lo suma sólo DESDE ahí
COS.mkdir(parents=True, exist_ok=True)
reg = {R1: {"cierre": "2026-10-21 00:00:00", "ventana": ["2026-10-19 00:00", "2026-10-21 00:00"],
            "cuerpo": {"tanda": CUERPO, "desde": "2026-10-19 00:00", "hasta": "2026-10-21 00:00"}}}
CT.REG.write_text(json.dumps(reg), encoding="utf-8")
antes = CT.REG.read_bytes()
chk("ya_contado: el cuerpo, por la fila de R1", CT.ya_contado(reg, CUERPO) == dt.datetime(2026, 10, 21))
chk("ya_contado: la propia fila no cuenta", CT.ya_contado(reg, R1, salvo=R1) is None)
(DLX / "FOUNDER" / "FOUNDER-H90-R2-SEGUNDA").mkdir()
s = correr("FOUNDER-H90-R2-SEGUNDA", "--desde", "2026-10-19 00:00", "--hasta", "2026-10-22 00:00", "--cerrar", "--seco-cierre")
chk("R2: el cuerpo entra DESDE lo ya contado (sus agentes del 20-10 no)", f"CUERPO incluido: {CUERPO} desde 2026-10-21 00:00" in s
    and "cuerpo:ad1" not in s, s[:400])
chk("R2 seco: el registro no cambia", CT.REG.read_bytes() == antes)

w = max(len(r[0]) for r in RES)
for n, e, d in RES:
    print(f"{e:5} {n.ljust(w)}  {d if e != 'PASA' else ''}")
f = [r for r in RES if r[1] == "FALLA"]
print(f"\n{sum(r[1] == 'PASA' for r in RES)} pasan · {len(f)} fallan")
sys.exit(1 if f else 0)
