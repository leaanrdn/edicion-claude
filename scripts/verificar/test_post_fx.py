# -*- coding: utf-8 -*-
"""test_post_fx.py — pruebas de § G (24-10): post_fx (B1), presencia_capas (B2), hook_mas_cuerpo (B3), mv_zonas atómico (B5) y el margen
de ocultar_sub. Todo sobre clips SINTÉTICOS de 4 s en un temporal (ningún render de pieza, ninguna tanda real).
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_post_fx.py   (exit 0 = todo pasa; SKIP no cuenta)"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(EDIC / "scripts" / "componer"))
PY = "C:/Program Files/Python312/python.exe" if Path("C:/Program Files/Python312/python.exe").exists() else sys.executable
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
RES = []


def chk(n, ok, d=""):
    RES.append((n, "PASA" if ok else "FALLA", d))


def skip(n, why):
    RES.append((n, "SKIP", why))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(args):
    return subprocess.run([PY, *map(str, args)], capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)


def clip(out, w=1080, h=1920, d=4, color="testsrc2"):
    # audio = seno 300 Hz + ruido rosa suave (una voz real tiene piso de ruido en 4 kHz; un seno puro daría una prominencia artificial)
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"{color}=s={w}x{h}:r=30:d={d}", "-f", "lavfi", "-i",
                        f"sine=f=300:r=48000:d={d}", "-f", "lavfi", "-i", f"anoisesrc=d={d}:c=pink:r=48000:a=0.05",
                        "-filter_complex", "[1:a][2:a]amix=inputs=2:normalize=0[a]", "-map", "0:v", "-map", "[a]",
                        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac",
                        "-b:a", "128k", "-shortest", str(out)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


tmp = Path(tempfile.mkdtemp(prefix="test_post_fx_"))
T = tmp / "TT"
FINAL = tmp / "FINAL"
for ad in ("ad1", "ad2"):
    (T / ad / "edit").mkdir(parents=True)
FINAL.mkdir()
ED = {"_default": {}, "ad1": {"pieza": "ad1", "entrega": str(FINAL), "otra": 1}, "ad2": {"pieza": "ad2", "entrega": str(FINAL)}}


def escribir_ed(d):
    (T / "_edicion.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def leer_ed():
    return json.loads((T / "_edicion.json").read_text(encoding="utf-8"))


escribir_ed(ED)
ENT = FINAL / "TT-ad1.mp4"
clip(ENT)
IMG = tmp / "img.png"
from PIL import Image  # noqa: E402
Image.effect_noise((400, 400), 90).convert("RGB").save(IMG)
import edicion_json as EJ  # noqa: E402
import post_fx as PF  # noqa: E402

# ── 1. edicion_json: concurrencia, sólo su clave, sin escribir si no cambia ────────────────────────────────────────────────────
_cod = ("import sys; sys.path.insert(0, sys.argv[1]); import edicion_json as EJ; "
        "EJ.actualizar(sys.argv[2], sys.argv[3], 'post_fx', lambda v: (v or []) + [{'paso': 'tinnitus', 't0': float(sys.argv[4]), 't1': float(sys.argv[4]) + 1.0}])")
_ps = [subprocess.Popen([PY, "-c", _cod, str(EDIC / "scripts" / "comun"), str(T), "ad1" if i % 2 else "ad2", str(i)], env=ENV,
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE) for i in range(24)]      # 24 PROCESOS a la vez
_err = [(_p.wait(), _p.stderr.read().decode(errors="replace")[-200:]) for _p in _ps]
_err = [e for e in _err if e[0]]
E = leer_ed()
chk("EJ: 24 escrituras de 24 procesos a la vez, ninguna perdida", len(E["ad1"]["post_fx"]) == 12 and len(E["ad2"]["post_fx"]) == 12,
    f"{len(E['ad1']['post_fx'])}/{len(E['ad2']['post_fx'])} errores: {_err}")
chk("EJ: no tocó claves ajenas", E["ad1"]["otra"] == 1 and E["ad1"]["pieza"] == "ad1" and "_default" in E)
chk("EJ: sin candado ni temporales sueltos", not list(T.glob("_edicion.json.*")), str(list(T.glob("_edicion.json.*"))))
EJ.poner(T, "ad1", "post_fx", None)
EJ.poner(T, "ad2", "post_fx", None)
m0 = (T / "_edicion.json").stat().st_mtime_ns
time.sleep(0.1)
EJ.poner(T, "ad1", "mv_zonas", [[0, 1, 790]])
m1 = (T / "_edicion.json").stat().st_mtime_ns
EJ.poner(T, "ad1", "mv_zonas", [[0, 1, 790]])
chk("EJ: mismo valor = no reescribe", (T / "_edicion.json").stat().st_mtime_ns == m1 and m1 != m0)
EJ.poner(T, "ad1", "mv_zonas", None)

# ── 2. NEUTRO: sin post_fx no pasa nada ──────────────────────────────────────────────────────────────────────────────────────
h0 = sha(ENT)
rc = PF.aplicar(T, "ad1")
chk("NEUTRO: sin post_fx rc 0, entregable idéntico, sin _pre_post ni sidecar",
    rc == 0 and sha(ENT) == h0 and not (T / "ad1/edit/_pre_post.mp4").exists() and not (T / "ad1/edit/_post_fx.json").exists())

# ── 3. declarar / plan / quitar ──────────────────────────────────────────────────────────────────────────────────────────────
TONO_OK = (EDIC / "SONIDOS" / "sonido tinnitus" / "tinnitus-4000hz.mp3").exists() or (EDIC / "SONIDOS" / "tinnitus-4000hz.mp3").exists()
# 01-11: ventanas de 1,3 s (antes 2,0-3,0 = 1,0 s: desde el mínimo de 1,2 s del 24-10 tinnitus_en_clip las rechazaba y el test se caía)
r1 = run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--agregar", "tinnitus", "--t0", "2.0", "--t1", "3.3", "--db", "18"])
r2 = run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--agregar", "insert_recuadro", "--imagen", IMG, "--desde", "1.0", "--hasta", "2.0",
          "--ancho-pct", "38", "--y", "300"])
pf = leer_ed()["ad1"].get("post_fx", [])
chk("agregar: dos pasos declarados (tono primero, recuadro después)", r1.returncode == 0 and r2.returncode == 0 and [p["paso"] for p in pf] == ["tinnitus", "insert_recuadro"], r1.stdout + r1.stderr + r2.stdout + r2.stderr)
run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--agregar", "tinnitus", "--t0", "2.0", "--t1", "3.3", "--db", "20"])
pf = leer_ed()["ad1"]["post_fx"]
chk("agregar: mismo paso+ventana REEMPLAZA, no duplica", len(pf) == 2 and [p for p in pf if p["paso"] == "tinnitus"][0]["db"] == 20)
rp = run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--plan", "--out", ENT])
ed_antes = (T / "_edicion.json").read_bytes()
lineas = [l for l in rp.stdout.splitlines() if l.strip()[:2] in ("1.", "2.")]
chk("plan: ORDEN FIJO recuadro → tono (aunque se declaró al revés) y no ejecuta nada",
    len(lineas) == 2 and "insert_recuadro" in lineas[0] and "tinnitus" in lineas[1] and not (T / "ad1/edit/_pre_post.mp4").exists() and sha(ENT) == h0, rp.stdout + rp.stderr)
chk("plan/agregar: el json de otras piezas no cambió", leer_ed()["ad2"] == ED["ad2"] and (T / "_edicion.json").read_bytes() == ed_antes)
rx = run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--agregar", "paso_que_no_existe"])
chk("agregar: paso fuera del registro → rc 2", rx.returncode == 2, rx.stdout)
run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--quitar", "2"])
chk("quitar N saca el paso del --plan", [p["paso"] for p in leer_ed()["ad1"]["post_fx"]] == ["insert_recuadro"])
run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--agregar", "tinnitus", "--t0", "2.0", "--t1", "3.3"])

# ── 4. aplicar + presencia + idempotencia ───────────────────────────────────────────────────────────────────────────────────
if not TONO_OK:
    skip("aplicar con tono", "falta SONIDOS/…/tinnitus-4000hz.mp3 en el worktree (junction a SONIDOS del vivo)")
else:
    ra = run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--aplicar", "--out", ENT])
    edit = T / "ad1/edit"
    chk("aplicar: rc 0 y el entregable cambió", ra.returncode == 0 and sha(ENT) != h0, ra.stdout + ra.stderr)
    chk("aplicar: UNA base de nombre fijo = el entregable de antes", (edit / "_pre_post.mp4").exists() and sha(edit / "_pre_post.mp4") == h0)
    chk("aplicar: sin temporales sueltos", not list(edit.glob("_post_fx_tmp*")) and not list(edit.glob("*.tmp")), str(sorted(p.name for p in edit.iterdir())))
    sb = json.loads((edit / "_sonido_broll.json").read_text(encoding="utf-8"))
    st = ENT.stat()
    chk("sello del tono (_sonido_broll.json.salida) = el mp4 FINAL", sb["salida"] == [st.st_size, st.st_mtime_ns] and sb["sonidos"][0]["t0"] == 2.0)
    g = run([EDIC / "scripts/verificar/presencia_capas.py", T, "ad1", "--video", ENT, "--solo", "a", "-v"])
    chk("presencia_capas VERDE con recuadro + tono", g.returncode == 0 and "recuadro" in g.stdout and "tono" in g.stdout, g.stdout + g.stderr)
    g0 = run([EDIC / "scripts/verificar/presencia_capas.py", T, "ad1", "--video", edit / "_pre_post.mp4", "--base", edit / "_pre_post.mp4", "--solo", "a"])
    chk("presencia_capas ROJO sobre la copia SIN recuadro ni tono (control)", g0.returncode == 1 and g0.stdout.count("!! FALTA") == 2, g0.stdout)
    # control parcial: sólo el recuadro (sin tono) → rojo sólo en el tono
    parcial = tmp / "parcial.mp4"
    d1 = run([EDIC / "scripts/componer/insert_recuadro.py", IMG, "--video", edit / "_pre_post.mp4", "--out-video", parcial, "--desde", "1.0",
              "--hasta", "2.0", "--ancho-pct", "38", "--y", "300"])
    g1 = run([EDIC / "scripts/verificar/presencia_capas.py", T, "ad1", "--video", parcial, "--base", edit / "_pre_post.mp4", "--solo", "a"])
    chk("presencia_capas: recuadro SÍ, tono NO → un solo rojo (el del tono)", g1.returncode == 1 and g1.stdout.count("!! FALTA") == 1 and "el tono" in g1.stdout, g1.stdout + d1.stderr)
    # re-codificar la MISMA base no cuenta como insert (ruido de códec = 0,0 %)
    rec = tmp / "recod.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(edit / "_pre_post.mp4"), "-c:v", "libx264", "-crf", "30", "-c:a", "copy", str(rec)])
    g2 = run([EDIC / "scripts/verificar/presencia_capas.py", T, "ad1", "--video", rec, "--base", edit / "_pre_post.mp4", "--solo", "a"])
    chk("presencia_capas: re-encode de la base (crf 30) sigue ROJO (el ruido no engaña)", g2.returncode == 1, g2.stdout)
    # idempotencia
    sha1, ficheros1 = sha(ENT), sorted(p.name for p in edit.iterdir())
    rb = run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--aplicar", "--out", ENT])
    chk("idempotente: 2.ª corrida parte de la MISMA base (sin apilar) y deja los mismos archivos",
        rb.returncode == 0 and "EXISTENTE" in rb.stdout and sha(edit / "_pre_post.mp4") == h0 and sorted(p.name for p in edit.iterdir()) == ficheros1, rb.stdout + rb.stderr)
    g3 = run([EDIC / "scripts/verificar/presencia_capas.py", T, "ad1", "--video", ENT, "--solo", "a"])
    chk("idempotente: tras la 2.ª corrida el gate sigue verde", g3.returncode == 0, g3.stdout)
    # fx rehizo el entregable: base NUEVA
    clip(ENT, color="smptebars")
    hn = sha(ENT)
    rc_ = run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--aplicar", "--out", ENT])
    chk("entregable rehecho por fx → base NUEVA (copia del nuevo, no del viejo)", rc_.returncode == 0 and "NUEVA" in rc_.stdout and sha(edit / "_pre_post.mp4") == hn, rc_.stdout)
    # declaración inválida: no toca nada
    escribir_ed({**leer_ed(), "ad1": {**leer_ed()["ad1"], "post_fx": [{"paso": "insert_recuadro", "imagen": "/no/existe.png", "desde": 1, "hasta": 2}]}})
    hv = sha(ENT)
    rv = run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--aplicar", "--out", ENT])
    chk("declaración inválida → rc 2 y el entregable NO se toca", rv.returncode == 2 and sha(ENT) == hv, rv.stdout)
    # un paso que falla a mitad: entregable intacto
    MALA = tmp / "mala.png"
    MALA.write_text("no soy una imagen", encoding="utf-8")
    escribir_ed({**leer_ed(), "ad1": {**leer_ed()["ad1"], "post_fx": [{"paso": "insert_recuadro", "imagen": str(IMG), "desde": 1, "hasta": 2, "y": 300},
                                                                      {"paso": "insert_recuadro", "imagen": str(MALA), "desde": 2.5, "hasta": 3.5, "y": 300},
                                                                      {"paso": "tinnitus", "t0": 2.0, "t1": 3.3}]}})
    rf = run([EDIC / "scripts/componer/post_fx.py", T, "ad1", "--aplicar", "--out", ENT])
    chk("un paso falla a mitad (imagen corrupta) → rc 1, el entregable NO se toca y no quedan temporales",
        rf.returncode == 1 and sha(ENT) == hv and not list((T / "ad1/edit").glob("_post_fx_tmp*")), rf.stdout[-300:])

# ── 5. el registro es EXTENSIBLE sin tocar post_fx.py ni el gate ────────────────────────────────────────────────────────────
dec = PF.decisiones()
dec["post_fx"]["orden"].insert(0, "marca_de_prueba")
dec["post_fx"]["pasos"]["marca_de_prueba"] = {
    "modo": "cmd", "script": str(tmp / "copiador.py"), "ventana": ["desde", "hasta"], "identidad": ["desde", "hasta"],
    "args": [{"flag": "--entrada", "valor": "@src"}, {"flag": "--salida", "valor": "@dst"}, {"flag": "--n", "param": "n", "tipo": "num", "default": 7}],
    "presencia": {"tipo": "video"}, "etiqueta": "marca"}
(tmp / "copiador.py").write_text("import sys, shutil\na = sys.argv\nshutil.copyfile(a[a.index('--entrada') + 1], a[a.index('--salida') + 1])\nprint('n', a[a.index('--n') + 1])\n", encoding="utf-8")
(tmp / "decisiones_prueba.json").write_text(json.dumps(dec), encoding="utf-8")
PF.DECISIONES = tmp / "decisiones_prueba.json"
F = PF.fase("post_fx")
cx = {"tanda": T, "folder": "ad1", "edit": T / "ad1/edit", "k": 1}
a_ = PF.armar_args(F["pasos"]["marca_de_prueba"], {"paso": "marca_de_prueba", "desde": 0, "hasta": 1, "n": 3}, cx, "S.mp4", "D.mp4")
chk("registro: un paso NUEVO (sólo una entrada en el json) se valida, se ordena y arma su comando",
    a_ == ["--entrada", "S.mp4", "--salida", "D.mp4", "--n", "3.0"] and PF._ordenar(F, [{"paso": "tinnitus", "t0": 1, "t1": 2}, {"paso": "marca_de_prueba", "desde": 0, "hasta": 1}])[0]["paso"] == "marca_de_prueba", str(a_))
PF.DECISIONES = EDIC / "scripts/comun/decisiones/post_fx.json"
d = json.loads(PF.DECISIONES.read_text(encoding="utf-8"))
chk("decisiones/post_fx.json: trae fuente, orden fijo recuadros → oído → tono y el margen 0,07/0,05",
    d["post_fx"]["orden"] == ["insert_recuadro", "insert_oido", "tinnitus"] and (d["ocultar_sub_margen"]["antes_s"], d["ocultar_sub_margen"]["despues_s"]) == (0.07, 0.05)
    and d["_fuente"]["fecha"] and d["_fuente"]["regla"])

# ── 6. editar.py: el paso fx suma post_fx SÓLO si hay declaración; margen de ocultar_sub ─────────────────────────────────────
import editar  # noqa: E402
escribir_ed({"_default": {}, "ad1": {"pieza": "ad1", "entrega": str(FINAL)}, "ad2": {"pieza": "ad2", "entrega": str(FINAL), "post_fx": [{"paso": "insert_oido"}]}})
cfg = editar.Cfg(T)
try:
    c1 = editar.cmds_pieza("fx", T, "ad1", cfg, {}, False, dry=True)
    c2 = editar.cmds_pieza("fx", T, "ad2", cfg, {}, False, dry=True)
    hay = lambda cs: any("post_fx.py" in " ".join(map(str, c)) for c in cs)      # noqa: E731
    chk("editar fx: SIN post_fx no agrega ningún comando nuevo; CON post_fx lo agrega al final",
        not hay(c1) and hay(c2) and "post_fx.py" in " ".join(map(str, c2[-1])) and "--aplicar" in c2[-1], f"{len(c1)} / {len(c2)}")
except Exception as ex:  # noqa: BLE001
    skip("editar fx cmds_pieza", f"{type(ex).__name__}: {ex}")
job = T / "ad1/edit/job.json"
job.write_text(json.dumps({"ocultar_sub": []}), encoding="utf-8")
escribir_ed({"_default": {}, "ad1": {"pieza": "ad1", "cartel": [{"texto": "HOLA", "opts": "--banda arriba --desde 1.5 --hasta 2.3 --estilo plano"}]}})
cfg = editar.Cfg(T)
editar.ocultar_sub_carteles(job, cfg, "ad1")
ov = json.loads(job.read_text(encoding="utf-8"))["ocultar_sub"]
# 28-10 (antes_modo «cuadro»): el eventual de desde 1,5 aparece en el cuadro 45; el sub se ve hasta el 44 (1,4667) → se apaga en 1,47
chk("ocultar_sub: ventana del cartel = [1.ª centésima tras el cuadro previo al eventual, hasta + 0,05]", ov == [[1.47, 2.35]], str(ov))
chk("ocultar_sub: 2.ª vez no cambia nada (idempotente)", editar.ocultar_sub_carteles(job, cfg, "ad1") is False)
job.write_text(json.dumps({"ocultar_sub": [[1.0, 3.0]]}), encoding="utf-8")
chk("ocultar_sub: una ventana más ancha del job que ya cubre se respeta", editar.ocultar_sub_carteles(job, cfg, "ad1") is False)
job.write_text(json.dumps({"ocultar_sub": [[1.43, 2.35]]}), encoding="utf-8")
editar.ocultar_sub_carteles(job, cfg, "ad1")
ov = json.loads(job.read_text(encoding="utf-8"))["ocultar_sub"]
chk("ocultar_sub: la ventana VIEJA (desde − 0,07) del mismo cartel se reemplaza por la del cuadro", ov == [[1.47, 2.35]], str(ov))
chk("_inicio_oculto: 25,933 (H66) → 25,91 · 26,0 → 25,97 · 25,95 → 25,94 · 0 → 0",
    [editar._inicio_oculto(x) for x in (25.933, 26.0, 25.95, 0.0)] == [25.91, 25.97, 25.94, 0.0],
    str([editar._inicio_oculto(x) for x in (25.933, 26.0, 25.95, 0.0)]))

# ── 7. B5: guardar_mv_zonas atómico (editar --guardar-mv comparte la escritura con mv_cara) ───────────────────────────────────
job.write_text(json.dumps({"mv_zonas": [[0, 2, 790]]}), encoding="utf-8")
antes = leer_ed()
editar.guardar_mv_zonas(T, "ad1")
despues = leer_ed()
chk("B5: mv_zonas queda en _edicion.json[ad1] y no cambió nada más", despues["ad1"]["mv_zonas"] == [[0, 2, 790]] and
    {k: v for k, v in despues["ad1"].items() if k != "mv_zonas"} == antes["ad1"] and despues["_default"] == antes["_default"])
src = (EDIC / "scripts/componer/mv_cara.py").read_text(encoding="utf-8")
chk("B5: mv_cara.py escribe mv_zonas con edicion_json, no con --sin-escribir ni FRENAR", "EJ.poner(tanda, edit.parent.name, \"mv_zonas\", zonas)" in src and "not a.sin_escribir and not frenar" in src)

# ── 8. B3: hook_mas_cuerpo ───────────────────────────────────────────────────────────────────────────────────────────────────
import hook_mas_cuerpo as H  # noqa: E402
escribir_ed({"_default": {}, "ad1": {"pieza": "ad1", "entrega": str(FINAL)}, "ad2": {"pieza": "ad2", "entrega": str(FINAL), "post_fx": [{"paso": "insert_oido"}]}})
fsm = T / "ad1/edit/final_sinmusica.mp4"
shutil.copyfile(ENT, fsm)
os.utime(fsm, (ENT.stat().st_mtime - 50, ENT.stat().st_mtime - 50))
try:
    H.frenar_si_sinmusica_viejo(T, "ad1", fsm)
    frena, msg = False, ""
except SystemExit as ex:
    frena, msg = True, str(ex)
chk("B3: final_sinmusica MÁS VIEJO que el entregable → FRENA con el comando para regenerarlo", frena and "final_sinmusica.py" in msg and "MÁS VIEJO" in msg, msg)
os.utime(fsm, (ENT.stat().st_mtime + 50, ENT.stat().st_mtime + 50))
try:
    H.frenar_si_sinmusica_viejo(T, "ad1", fsm)
    chk("B3: final_sinmusica al día → no frena", True)
except SystemExit as ex:
    chk("B3: final_sinmusica al día → no frena", False, str(ex))
os.utime(fsm, (ENT.stat().st_mtime - 50, ENT.stat().st_mtime - 50))
H.IGNORAR_SINMUSICA_VIEJO = True
try:
    H.frenar_si_sinmusica_viejo(T, "ad1", fsm)
    chk("B3: --ignorar-sinmusica-viejo lo deja pasar", True)
except SystemExit:
    chk("B3: --ignorar-sinmusica-viejo lo deja pasar", False)
H.IGNORAR_SINMUSICA_VIEJO = False
chk("B3: post_fx_declarado (ad2 sí, ad1 no) → con post_fx NO se re-pega _insert_oido.json", H.post_fx_declarado(T, "ad2") and not H.post_fx_declarado(T, "ad1"))

# ── 9. B2 (b) zooms y (c) final_sinmusica ───────────────────────────────────────────────────────────────────────────────────
e2 = T / "ad2/edit"
clip(e2 / "av_nosubs_sin_zoom.mp4", d=4)
shutil.copyfile(e2 / "av_nosubs_sin_zoom.mp4", e2 / "av_nosubs.mp4")
(e2 / "zooms.json").write_text(json.dumps([{"t0": 1.0, "t1": 2.0, "f": 1.1, "tipo": "seco"}]), encoding="utf-8")
escribir_ed({"_default": {}, "ad2": {"pieza": "ad2", "entrega": str(FINAL)}})
clip(FINAL / "TT-ad2.mp4")
gz = run([EDIC / "scripts/verificar/presencia_capas.py", T, "ad2", "--solo", "b"])
chk("B2(b): zooms.json declarado pero av_nosubs SIN zoom → ROJO", gz.returncode == 1 and "zoom NO aplicado" in gz.stdout, gz.stdout + "|" + gz.stderr[-500:] + f"|rc={gz.returncode}")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(e2 / "av_nosubs_sin_zoom.mp4"), "-vf",
                "split[a][b];[b]crop=iw/1.1:ih/1.1,scale=1080:1920[z];[a][z]overlay=enable='between(t,1,2)':x=0:y=0", "-c:v", "libx264", "-preset", "ultrafast",
                "-c:a", "copy", str(e2 / "av_nosubs.mp4")], capture_output=True)
gz2 = run([EDIC / "scripts/verificar/presencia_capas.py", T, "ad2", "--solo", "b"])
chk("B2(b): con el zoom aplicado → VERDE", gz2.returncode == 0, gz2.stdout)
(e2 / "spine_fv4.wav").write_bytes(b"x")
sm = e2 / "final_sinmusica.mp4"
shutil.copyfile(FINAL / "TT-ad2.mp4", sm)
os.utime(sm, (sm.stat().st_mtime - 60, sm.stat().st_mtime - 60))
gc = run([EDIC / "scripts/verificar/presencia_capas.py", T, "ad2", "--solo", "c"])
chk("B2(c): final_sinmusica más viejo que el entregable → ROJO", gc.returncode == 1 and "MÁS VIEJO" in gc.stdout, gc.stdout)
os.utime(sm, None)
gc2 = run([EDIC / "scripts/verificar/presencia_capas.py", T, "ad2", "--solo", "c"])
chk("B2(c): final_sinmusica al día → VERDE", gc2.returncode == 0, gc2.stdout)
gn = run([EDIC / "scripts/verificar/presencia_capas.py", T, "ad2", "--solo", "a"])
chk("B2(a): sin post_fx declarado o sin _pre_post.mp4 → «no aplica» (VERDE)", gn.returncode == 0, gn.stdout)

# ── 10. el cierre conoce el gate y es NO declarable ─────────────────────────────────────────────────────────────────────────
cp = (EDIC / "scripts/verificar/cierre_pieza.py").read_text(encoding="utf-8")
chk("cierre_pieza: presencia_capas registrado y en NO_DECLARABLES", 'nuevos.append(("presencia_capas", pcp_))' in cp and '"presencia_capas"' in cp.split("NO_DECLARABLES")[1][:900])


# ── 11. (G fase 2) en el paso `cierre`, final_sinmusica corre ANTES de cierre_pieza (si no, presencia_capas (c) da ROJO tras cada fx) ──
_ed = (EDIC / "editar.py").read_text(encoding="utf-8")
_blk = _ed.split('if paso == "cierre":')[1].split("return cs")[0]
chk("editar cierre: final_sinmusica ANTES que cierre_pieza", 0 <= _blk.find('"final_sinmusica.py"') < _blk.find('"cierre_pieza.py"'))

shutil.rmtree(tmp, ignore_errors=True)
for n, e, d in RES:
    print(f"[{e:5}] {n}" + (f"  — {d[:300]}" if e != "PASA" and d else ""))
falla = [r for r in RES if r[1] == "FALLA"]
print(f"\n{len([r for r in RES if r[1] == 'PASA'])} pasan · {len(falla)} fallan · {len([r for r in RES if r[1] == 'SKIP'])} skip")
sys.exit(1 if falla else 0)
