# -*- coding: utf-8 -*-
"""test_coordinador_sin_manos.py — control de gasto del COORDINADOR en edición (18-11, diagnóstico
`analisis/_costos/DIAGNOSTICO-SUBA-COSTO-EDICION-1811.md`: H77 costó 43,4 M eq, 2/3 del coordinador haciendo de editor).

Copia la forma de test_control_gasto.py (todo en tmp: transcripciones falsas, estado y medidor por variables de entorno;
los hooks corren como subprocess con el JSON del evento). Cubre:
  1. SIN MANOS (`.claude/hooks/control_contexto.py`, PreToolUse Bash|PowerShell): en la sesión PRINCIPAL que coordina
     EDICION/CORRECCION se rechazan editar.py/build/render, ffmpeg/ffprobe sobre material de la tanda, `python -c` sobre
     json/log de pieza y cat/tail de logs; pasan los scripts (entregar, pieza_info, estado_reno, ram_commit), los
     subagentes, las sesiones sin edición (Flow, /analizar-anuncio, HERRAMIENTA) y SIN_MANOS_OFF=1. Registrado en los
     DOS settings.
  2. `tema_sesion.tareas_edicion` (candados.py punto 5 la usa): el [TAREA] en el carácter 911/1953 (aviso «⚠ En paralelo
     corre otro editor…» de H77) se ve; un brief HERRAMIENTA que CITA un [TAREA: CORRECCION] no es una edición.
  3. `entregar.py <T> <p> cel`: la copia liviana para el celular (scale=-2:1280, crf 28) sin ffmpeg a mano.
  4. Medidor (`scripts/comun/medidor_uso.py`): alarma en vivo con el coordinador > 300 pasos en la edición de una tanda
     y con > 1,5 agentes EDICION/CORRECCION por pieza (una vez por sesión).
  5. `costo_edicion_tanda.py`: línea «agentes por pieza» + pasadas V1/V2/V3 (forma de H77: 16 agentes, 6 piezas).
Uso: python -P scripts/verificar/test_coordinador_sin_manos.py
"""
import datetime as dt
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
HOOKS = EDIC / ".claude" / "hooks"
tmp = Path(tempfile.mkdtemp(prefix="test_sin_manos_"))
EST, PROY, DLT = tmp / "estado", tmp / "projects" / "proyecto", tmp / "dl"
for p in (EST, PROY, DLT):
    p.mkdir(parents=True)
ENV = {**os.environ, "PYTHONUTF8": "1", "CONTROL_CONTEXTO_DIR": str(EST), "MEDIDOR_OFF": "1",
       "MEDIDOR_DIR": str(tmp / "medidor"), "MEDIDOR_PROYECTOS": str(tmp / "projects"),
       "MEDIDOR_VARA": str(tmp / "vara-no-existe.json"), "MEDIDOR_DOWNLOADS": str(DLT)}
ENV.pop("SIN_MANOS_OFF", None)
os.environ.update(ENV)
fallas, tiempos = [], []


def chk(n, ok, detalle=""):
    print(("PASA " if ok else "FALLA"), n, "" if ok else f"({detalle})")
    if not ok:
        fallas.append(n)


def mod(nombre, ruta):
    sp = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def iso(seg_atras=0):
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=seg_atras)).isoformat().replace("+00:00", "Z")


def linea(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":")) + "\n"


def paso(mid, contenido=None, seg_atras=0, ctx=80_000):
    return linea({"type": "assistant", "timestamp": iso(seg_atras),
                  "message": {"id": mid, "model": "claude-opus-5-5", "role": "assistant",
                              "content": contenido or [{"type": "text", "text": "ok"}],
                              "usage": {"input_tokens": 10, "cache_creation_input_tokens": 0,
                                        "cache_read_input_tokens": ctx - 10, "output_tokens": 50}}})


def agente(prompt, desc="Editar", tipo="general-purpose", tuid="toolu_ag"):
    return [{"type": "tool_use", "id": tuid, "name": "Agent",
             "input": {"description": desc, "subagent_type": tipo, "prompt": prompt}}]


def pedido(texto, seg_atras=0):
    return linea({"type": "user", "timestamp": iso(seg_atras), "message": {"role": "user", "content": texto}})


def sesion(sid, lineas):
    p = PROY / f"{sid}.jsonl"
    p.write_text("".join(lineas), encoding="utf-8")
    return p


AVISO_H77 = ("⚠ En paralelo corre otro editor sobre H77 ad2 (y el de ad3 por terminar): no toques nada de esas piezas. "
             * 9)[:900]
BRIEF_ED = AVISO_H77 + "\n\n[TAREA: CORRECCION · H77 ad5]\n\nSos un agente `editor`…"
BRIEF_HERR = ("[TAREA: HERRAMIENTA · control de gasto]\nEjemplo de lo que lanza el coordinador: "
              "«[TAREA: CORRECCION · H77 ad1]». No edites nada.")

# ═══ 2. tema_sesion.tareas_edicion (+ candados) ══════════════════════════════════════════════════
TS = mod("ts_test", EDIC / "scripts" / "comun" / "tema_sesion.py")
f = getattr(TS, "tareas_edicion", None)
chk("tema_sesion.tareas_edicion existe", callable(f))
if callable(f):
    chk("tareas_edicion: [TAREA] en el carácter 911 (aviso «⚠ En paralelo…» de H77) → se ve",
        f(BRIEF_ED) == ["[TAREA: CORRECCION · H77 ad5]"], f(BRIEF_ED))
    chk("tareas_edicion: brief HERRAMIENTA que CITA un [TAREA: CORRECCION] → no es edición", f(BRIEF_HERR) == [],
        f(BRIEF_HERR))
    chk("tareas_edicion: «[TAREA: CORRECCIÓN · H77 ad3]» con tilde → sí", f("[TAREA: CORRECCIÓN · H77 ad3] x") != [])
    chk("tareas_edicion: Workflow (todas) → las EDICION de todo el script",
        f("agent('[TAREA: EDICION · H80 ad1]'); agent('[TAREA: ANALISIS · H80]'); agent('[TAREA: EDICION · H80 ad2]')",
          solo_primera=False) == ["[TAREA: EDICION · H80 ad1]", "[TAREA: EDICION · H80 ad2]"])
CD = mod("cd_test", HOOKS / "candados.py")
chk("candados._tags_edicion: Agent con el [TAREA] en el carácter 911 → lo ve (antes miraba 300)",
    CD._tags_edicion("Agent", {"prompt": BRIEF_ED}) == ["[TAREA: CORRECCION · H77 ad5]"],
    CD._tags_edicion("Agent", {"prompt": BRIEF_ED}))
chk("candados._tags_edicion: brief HERRAMIENTA que cita un [TAREA: CORRECCION] → []",
    CD._tags_edicion("Agent", {"prompt": BRIEF_HERR}) == [], CD._tags_edicion("Agent", {"prompt": BRIEF_HERR}))

# ═══ 1. SIN MANOS ═══════════════════════════════════════════════════════════════════════════════
S_ED = sesion("s-ed", [pedido("corregí H77 según lo que pidió el cliente", 900),
                       paso("m1", agente(BRIEF_ED, "Editar H77 ad5 V2"), 800),
                       paso("m2", None, 700)])
S_EDITOR = sesion("s-editor", [pedido("editá H78", 900),
                               paso("m1", agente("Editá la pieza ad1 de H78 (sin rótulo)", "Editar H78 ad1", "editor"), 800)])
S_LIBRE = sesion("s-libre", [pedido("/analizar-anuncio Downloads/H78/_referencias/ref1.mp4", 900), paso("m1", None, 800)])
S_HERR = sesion("s-herr", [pedido("herramienta", 900), paso("m1", agente(BRIEF_HERR, "HERRAMIENTA"), 800)])


def sm(cmd, ses=S_ED, tool="Bash", agent_id=None, env=None, cwd="C:/Users/user/Downloads/EdicionClaude"):
    d = {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": {"command": cmd},
         "transcript_path": str(ses), "session_id": ses.stem, "cwd": cwd}
    if agent_id:
        d.update(agent_id=agent_id, agent_type="editor")
    t0 = time.time()
    r = subprocess.run([sys.executable, str(HOOKS / "control_contexto.py")], input=json.dumps(d), capture_output=True,
                       text=True, encoding="utf-8", env={**ENV, **(env or {})}, timeout=30)
    tiempos.append((cmd[:40], time.time() - t0))
    out = (r.stdout or "").strip()
    if not out:
        return "pasa", ""
    try:
        h = json.loads(out)["hookSpecificOutput"]
    except (ValueError, KeyError):
        return "?", out
    return ("deny" if h.get("permissionDecision") == "deny" else "?"), h.get("permissionDecisionReason", "")


BLOQ = [
    ("editar.py", "cd C:/Users/user/Downloads/EdicionClaude && python -P editar.py H77 ad1 --solo cierre", "brief"),
    ("editar.py con python.exe entre comillas",
     'PYTHONUTF8=1 "C:\\Program Files\\Python312\\python.exe" -P C:/Users/user/Downloads/EdicionClaude/editar.py H77 ad3',
     "brief"),
    ("build.py", "python scripts/motor/build.py Downloads/H77/ad2/edit/job.json", "brief"),
    ("ffprobe del FINAL", 'ffprobe -v error -show_entries format=duration "C:/Users/user/Downloads/FINAL CLAUDE/H77-V2/H77-ad1.mp4"',
     "pieza_info.py"),
    ("ffmpeg cel a mano", 'ffmpeg -i "C:/Users/user/Downloads/FINAL CLAUDE/H77-V2/H77-ad1.mp4" -vf scale=-2:1280 -c:v libx264 '
                          "-crf 28 Downloads/H77/_cel/H77-ad1-V2-cel.mp4", "entregar.py"),
    ("ffmpeg tira de frames", "ffmpeg -ss 3 -i Downloads/H77/ad3/edit/final.mp4 -frames:v 1 x.png", "muestra_rojo.py"),
    ("python -c sobre job.json", "python -c \"import json; print(json.load(open('Downloads/H77/ad1/edit/job.json'))['music'])\"",
     "pieza_info.py"),
    ("python -P -c sobre _INFORME", "python -P -c \"import json;d=json.load(open(r'C:/Users/user/Downloads/H77/ad2/_INFORME.json'))\"",
     "pieza_info.py"),
    ("tail de log", "tail -50 C:/Users/user/Downloads/H77/_logs/ad1.log", "pieza_info.py"),
    ("cat de json de pieza", "cat Downloads/H77/ad4/edit/_cierre.json", "pieza_info.py"),
    ("grep de log", "grep -n ROJO C:/Users/user/Downloads/H77/_logs/ad3.log", "pieza_info.py"),
]
for n, cmd, alt in BLOQ:
    r = sm(cmd)
    chk(f"sin manos: {n} → deny que nombra {alt}", r[0] == "deny" and alt in r[1] and "SIN_MANOS_OFF" in r[1], r)
r = sm(r"Get-Content C:\Users\user\Downloads\H77\_logs\ad3.log -Tail 40", tool="PowerShell")
chk("sin manos: PowerShell Get-Content de log → deny", r[0] == "deny", r)
r = sm("ffprobe -v error ad1/edit/final.mp4", cwd="C:/Users/user/Downloads/H77")
chk("sin manos: ffprobe con ruta relativa y cwd en la tanda → deny", r[0] == "deny", r)

PASAN = [
    ("entregar.py cel", "python -P scripts/entregar.py H77 ad1 cel --sufijo V2"),
    ("entregar.py final", "python -P scripts/entregar.py H77 ad1 final"),
    ("pieza_info probe", 'python -P scripts/estado/pieza_info.py H77 ad1 probe "FINAL CLAUDE/H77-V2/H77-ad1.mp4"'),
    ("pieza_info log", "python -P scripts/estado/pieza_info.py H77 ad1 log cierre"),
    ("estado_reno", "python -P scripts/estado/estado_reno.py H77"),
    ("muestra_rojo", "python -P scripts/verificar/muestra_rojo.py H77 ad3 bordes"),
    ("ram_commit --esperar", "python -P scripts/comun/ram_commit.py --esperar 600"),
    ("git commit que nombra editar.py y ffmpeg", 'git commit -m "editar.py: ffmpeg de H77" -- editar.py'),
    ("grep en el código", "grep -n ffprobe scripts/estado/pieza_info.py"),
    ("ffmpeg -version", "ffmpeg -version"),
    ("python -c sin archivos", "python -c \"print(2+2)\""),
    ("cat de un .md de la tanda", "cat C:/Users/user/Downloads/H77/_SIGUIENTE-SESION.md"),
]
for n, cmd in PASAN:
    r = sm(cmd)
    chk(f"sin manos: {n} → pasa", r[0] == "pasa", r)
r = sm("python -P editar.py H77 ad1", agent_id="a1234567890abcdef")
chk("sin manos: el EDITOR (subagente) corre editar.py → pasa", r[0] == "pasa", r)
r = sm("python -P editar.py H78 ad1", ses=S_EDITOR)
chk("sin manos: sesión que lanzó un subagent_type editor (sin rótulo) → deny", r[0] == "deny", r)
for n, ses in (("/analizar-anuncio (sin edición)", S_LIBRE), ("HERRAMIENTA que cita un [TAREA: CORRECCION]", S_HERR)):
    r = sm("ffprobe -v error C:/Users/user/Downloads/H78/_referencias/ref1.mp4", ses=ses)
    r2 = sm("python -P editar.py H78 ad1", ses=ses)
    chk(f"sin manos: {n} → ffprobe y editar.py pasan", r[0] == "pasa" and r2[0] == "pasa", (r, r2))
r = sm("python -P editar.py H77 ad1", env={"SIN_MANOS_OFF": "1"})
chk("sin manos: SIN_MANOS_OFF=1 → pasa", r[0] == "pasa", r)
r = sm("ffprobe x.mp4", tool="Read")
chk("sin manos: otra herramienta → pasa", r[0] == "pasa", r)
fila = [json.loads(l) for l in (EST / "sin_manos.jsonl").read_text(encoding="utf-8").splitlines()] \
    if (EST / "sin_manos.jsonl").exists() else []
chk("sin manos: cada rechazo queda en sin_manos.jsonl", len(fila) >= len(BLOQ) and fila[0].get("sesion") == "s-ed",
    len(fila))
# la sesión vieja (estado previo a este cambio, sin la clave «edicion») igual se reconoce
cc_estado = mod("cc_test", HOOKS / "control_contexto.py")
e = cc_estado.actualizar(str(S_ED), est=cc_estado._estado_vacio())
e.pop("edicion", None)
cc_estado._guardar_estado(str(S_ED), e)
r = sm("python -P editar.py H77 ad1")
chk("sin manos: estado guardado ANTES de este cambio (sin «edicion») → igual deny", r[0] == "deny", r)
peor = max(tiempos, key=lambda x: x[1])
chk(f"sin manos: cada llamada < 2 s (peor «{peor[0]}» {peor[1]:.2f} s)", peor[1] < 2)

for ruta in (EDIC / ".claude" / "settings.json", Path.home() / ".claude" / "settings.json"):
    d = json.loads(ruta.read_text(encoding="utf-8"))
    ok = any("Bash" in (e.get("matcher") or "") and "PowerShell" in (e.get("matcher") or "")
             and any("control_contexto.py" in h.get("command", "") for h in e.get("hooks", []))
             for e in d.get("hooks", {}).get("PreToolUse", []))
    chk(f"settings: PreToolUse Bash|PowerShell → control_contexto.py en {ruta}", ok)

# ═══ 3. entregar.py cel ═════════════════════════════════════════════════════════════════════════
E = mod("entregar_test", EDIC / "scripts" / "entregar.py")
T = "H97"
tdir = tmp / "dl" / T
(tdir / "ad1").mkdir(parents=True)
FIN = tmp / "FINAL CLAUDE"
for v in ("V2", "V3"):
    (FIN / f"{T}-{v}").mkdir(parents=True)
src = FIN / f"{T}-V2" / f"{T}-ad1.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=360x640:d=1:r=30", "-f", "lavfi", "-i",
                "sine=d=1", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(src)], check=True)
(FIN / f"{T}-V3" / f"{T}-ad1.mp4").write_bytes(src.read_bytes())
os.utime(FIN / f"{T}-V3" / f"{T}-ad1.mp4", (time.time() + 60, time.time() + 60))   # V3 más nueva
E.FINAL = FIN
E.sonar = None
cel_de = getattr(E, "cel_de", None)
chk("entregar.cel_de existe", callable(cel_de))
if callable(cel_de):
    chk("cel_de: sin sufijo → el final más nuevo (V3) y sufijo V3", cel_de(tdir, "ad1", None) == (FIN / f"{T}-V3" / f"{T}-ad1.mp4", "V3"),
        cel_de(tdir, "ad1", None))
    chk("cel_de: --sufijo V2 → FINAL CLAUDE/H97-V2/H97-ad1.mp4", cel_de(tdir, "ad1", "V2")[0] == src, cel_de(tdir, "ad1", "V2"))
rc = None
try:
    rc = E.main([str(tdir), "ad1", "cel", "--sufijo", "V2", "--con-rojo", "test (sin cierre en tmp)"])
except SystemExit as ex:
    rc = f"exit {ex.code}"
dst = tdir / "_cel" / f"{T}-ad1-V2-cel.mp4"
chk("entregar cel: rc 0 y deja <tanda>/_cel/H97-ad1-V2-cel.mp4", rc == 0 and dst.exists(), rc)
if dst.exists():
    pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,height", "-of", "json", str(dst)],
                        capture_output=True, text=True)
    st = json.loads(pr.stdout).get("streams", [])
    alto = next((s.get("height") for s in st if s.get("height")), None)
    cods = {s.get("codec_name") for s in st}
    chk("entregar cel: 1280 de alto, h264 + aac", alto == 1280 and {"h264", "aac"} <= cods, (alto, cods))
    chk("entregar cel: +faststart (moov antes que mdat)", dst.read_bytes()[:200_000].find(b"moov") <
        max(1, dst.read_bytes().find(b"mdat")), "")

# ═══ 4. medidor: alarma en vivo ═════════════════════════════════════════════════════════════════
os.environ["MEDIDOR_OFF"] = ""
MU = mod("mu_test", EDIC / "scripts" / "comun" / "medidor_uso.py")


def coordinador(sid, tanda, n_pasos, n_agentes_por_pieza):
    lin = [pedido(f"editá {tanda}", 4000)]
    k = 0
    for pz, n in n_agentes_por_pieza.items():
        for _ in range(n):
            k += 1
            lin.append(paso(f"{sid}-ag{k}", agente(f"[TAREA: EDICION · {tanda} {pz}] editá", f"Editar {tanda} {pz}",
                                                   tuid=f"toolu_{k}"), 3600 - k))
            sub = PROY / sid / "subagents"
            sub.mkdir(parents=True, exist_ok=True)
            aid = f"a{abs(hash((sid, k))) % 16**16:016x}"
            (sub / f"agent-{aid}.jsonl").write_text(
                pedido(f"[TAREA: EDICION · {tanda} {pz}] editá", 3500) + paso(f"{aid}-1", None, 3400), encoding="utf-8")
    lin += [paso(f"{sid}-p{i}", [{"type": "tool_use", "id": f"tb{i}", "name": "Bash",
                                  "input": {"command": f"python -P scripts/estado/estado_reno.py {tanda}"}}], 3000 - i)
            for i in range(n_pasos - k)]
    sesion(sid, lin)


coordinador("s-alarma", "H98", 302, {"ad1": 3, "ad2": 1})
coordinador("s-tranqui", "H96", 120, {"ad1": 1, "ad2": 1})
est = MU.escanear(forzar=True)
while est.get("atrasado"):
    est = MU.escanear(forzar=True)
R, _v = MU.resumen("s-alarma", est)
c = R.get("coord") or {}
chk("medidor: coordinador de H98 = 302 pasos en la edición", c.get("coord_pasos") == 302, c)
chk("medidor: H98 = 4 agentes EDICION/CORRECCION para 2 piezas", (c.get("agentes_n"), c.get("piezas_n")) == (4, 2), c)
txt = MU.evaluar("s-alarma")
chk("medidor: alarma «pasos» (> 300) en vivo", "302 pasos" in txt and "300" in txt, txt)
chk("medidor: alarma «por pieza» (2,0 > 1,5) en vivo", "2,0 por pieza" in txt and "1,5" in txt, txt)
chk("medidor: cada alarma UNA vez por sesión", MU.evaluar("s-alarma") == "")
txt = MU.evaluar("s-tranqui")
chk("medidor: 120 pasos y 1,0 por pieza → sin alarma", "pasos" not in txt and "por pieza" not in txt, txt)
(DLT / "H98" / "ad1").mkdir(parents=True)
for i in range(2, 7):
    (DLT / "H98" / f"ad{i}").mkdir()
R, _v = MU.resumen("s-alarma", MU.cargar_estado())
chk("medidor: con las 6 carpetas adN en Downloads/H98 el divisor es 6 (4/6 = 0,7)", (R.get("coord") or {}).get("piezas_n") == 6,
    R.get("coord"))

# ═══ 5. costo_edicion_tanda: agentes por pieza + pasadas ════════════════════════════════════════
sys.path.insert(0, str(EDIC / "scripts" / "analisis"))
CE = mod("ce_test", EDIC / "scripts" / "analisis" / "costo_edicion_tanda.py")
lp = getattr(CE, "linea_agentes_por_pieza", None)
chk("costo_edicion_tanda.linea_agentes_por_pieza existe", callable(lp))
if callable(lp):
    tz = dt.datetime.now().astimezone().tzinfo
    d15, d18 = dt.datetime(2026, 11, 15, 20, 47, tzinfo=tz), dt.datetime(2026, 11, 18, 14, 22, tzinfo=tz)
    H77 = ([dict(t0=d15 + dt.timedelta(minutes=10 * i), piezas=[p], desc=f"Editar H77 {p}")
            for i, p in enumerate(["ad1", "ad4", "ad2", "ad6", "ad5", "ad3", "ad6"])]
           + [dict(t0=d18 + dt.timedelta(minutes=9 * i), piezas=[p], desc=dsc) for i, (p, dsc) in enumerate([
               ("ad6", "Editor V2 H77 ad6"), ("ad3", "Editor H77 ad3 V2"), ("ad1", "Editor CORRECCIÓN H77 ad1 V2"),
               ("ad6", "Editor CORRECCIÓN H77 ad6 V3"), ("ad3", "Editor CORRECCIÓN H77 ad3 V3"), ("ad4", "Editar H77 ad4 V2"),
               ("ad2", "Editar H77 ad2 V2"), ("ad5", "Editar H77 ad5 V2"), ("ad3", "Terminar H77 ad3 V3")])])
    s = lp(H77, 6)
    chk("costo: «16 agentes / 6 piezas = 2,7» con el tope 1,5", "16 agentes / 6 piezas = 2,7" in s and "1,5" in s, s)
    chk("costo: V1 15-11 = 7 agentes (ad6 ×2)", "V1 15-11: 7 agentes" in s and "ad6 ×2" in s, s)
    chk("costo: V2 18-11 = 6 · V3 18-11 = 3 (ad3 ×2)", "V2 18-11: 6 agentes" in s and "V3 18-11: 3 agentes" in s
        and "ad3 ×2" in s, s)
    sin_v = [dict(t0=d15, piezas=["ad1"], desc="Editar H77 ad1"), dict(t0=d18, piezas=["ad1"], desc="Corregir ad1")]
    s2 = lp(sin_v, 1)
    chk("costo: sin «V<n>» en la descripción, la pasada sale por el hueco de > 6 h (V1 / V2)",
        "V1 15-11: 1 agente" in s2 and "V2 18-11: 1 agente" in s2, s2)

print(f"\n{len(fallas)} falla(s)" if fallas else "\nTODO PASA")
sys.exit(1 if fallas else 0)
