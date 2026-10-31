# -*- coding: utf-8 -*-
"""test_cierre_vigia.py — vigía del cierre (24-10, REFORMAS chat 3): un control cuyo árbol no gasta CPU en CIERRE_VIGIA_S se
anota, se mata y se re-corre UNA vez; ESPERAR el turno de GPU de OTRO proceso no cuenta (31-10: sólo si el árbol del control
lo espera de verdad —marca de gpu_lock._tomar—; un control quieto sin GPU muere aunque otro tenga el turno); un control
ocupado no se toca; stdin nulo.
Aislado: TMP/TEMP propios (los candados de GPU/Whisper viven ahí) y CIERRE_COLGADOS a un archivo propio.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_cierre_vigia.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_vigia_"))
COLG = T / "colgados.jsonl"
env = {**os.environ, "TMP": str(T), "TEMP": str(T), "TMPDIR": str(T), "PYTHONIOENCODING": "utf-8", "PYTHONPATH": str(EDIC),
       "CIERRE_VIGIA_S": "4", "CIERRE_COLGADOS": str(COLG)}
env.pop("CIERRE_TIMEOUT_S", None)
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import cierre_pieza as _C  # noqa: E402  (sólo para saber si hay py-spy: con py-spy las filas traen las pilas)
C_PYSPY = _C._py_spy()


def ejecutar(codigo_control, extra=None):
    """corre cierre_pieza._ejecutar sobre `python -c codigo_control` en un proceso aparte → (rc, texto, segundos)"""
    drv = ("import sys, json; sys.path.insert(0, r'%s'); sys.path.insert(0, r'%s');"
           "import cierre_pieza as C; rc, t = C._ejecutar([sys.executable, '-c', sys.argv[1]], 'ctl_prueba');"
           "print(json.dumps([rc, t]))") % (EDIC, EDIC / "scripts" / "verificar")
    t0 = time.time()
    r = subprocess.run([sys.executable, "-c", drv, codigo_control], capture_output=True, text=True, encoding="utf-8",
                       env={**env, **(extra or {})}, cwd=str(EDIC), timeout=300)
    try:
        rc, txt = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        rc, txt = None, r.stdout[-400:] + r.stderr[-400:]
    return rc, txt, time.time() - t0


def filas():
    return [json.loads(l) for l in COLG.read_text(encoding="utf-8").splitlines()] if COLG.exists() else []


# 1) normal: rc y salida intactos, sin anotar nada
rc, txt, dt = ejecutar("print('hola'); import sys; sys.exit(3)")
chk("control normal: rc y salida intactos", rc == 3 and txt.strip() == "hola", f"{rc} {txt!r}")
chk("control normal: no anota colgados", not filas())

# 2) stdin nulo: el control no hereda un pipe
rc, txt, dt = ejecutar("import msvcrt, _winapi; print(_winapi.GetFileType(msvcrt.get_osfhandle(0)))")
chk("stdin del control = NUL (tipo CHAR, no PIPE)", rc == 0 and txt.strip() == "2", f"{rc} {txt!r}")

# 3) colgado SIEMPRE (proceso hijo quieto): 2 intentos, rc 124, 2 filas con el árbol
rc, txt, dt = ejecutar("import subprocess, sys; subprocess.run([sys.executable, '-c', 'import time; time.sleep(600)'])")
chk("colgado siempre: rc 124 y mensaje del vigía", rc == 124 and "COLGADO (vigía)" in txt, f"{rc} {txt[:200]!r}")
chk("colgado siempre: cortó en ≈2×vigía (no 25 min)", 7 < dt < 90, f"{dt:.1f} s")
fs = filas()
chk("colgado siempre: 2 filas (intento 1 y 2) con el árbol (padre + hijo)",
    [f["intento"] for f in fs] == [1, 2] and all(len(f["procesos"]) >= 2 for f in fs), json.dumps(fs)[:300])
COLG.unlink(missing_ok=True)

# 4) colgado sólo la 1.ª vez: el reintento termina bien
marca = T / "ya_paso"
rc, txt, dt = ejecutar(f"import os, time\nif not os.path.exists(r'{marca}'):\n    open(r'{marca}', 'w').close(); time.sleep(600)\nprint('ok')")
chk("colgado 1 vez: el reintento da rc 0 y avisa", rc == 0 and "ok" in txt and "reintento" in txt, f"{rc} {txt[:200]!r}")
chk("colgado 1 vez: 1 fila", [f["intento"] for f in filas()] == [1], json.dumps(filas())[:200])
COLG.unlink(missing_ok=True)

# 5) ocupado (CPU) más que el vigía: no se toca
rc, txt, dt = ejecutar("import time\nt = time.time()\nwhile time.time() - t < 9: pass\nprint('listo')")
chk("control ocupado 9 s (vigía 4 s): no se mata", rc == 0 and txt.strip() == "listo" and not filas(), f"{rc} {txt!r} {dt:.1f}")

# 6) ESPERANDO de verdad el turno de GPU de OTRO proceso vivo (gpu_lock._tomar deja su marca): no se mata a 0 % de CPU
#    (el control pide el candado con límite 10 s y se rinde: 10 s quietos > vigía de 4 s)
dueno = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(120)"])
try:
    (T / "edicionclaude_gpu.lock").write_text(f"{dueno.pid} {time.time()} dueno falso", encoding="utf-8")
    rc, txt, dt = ejecutar("from scripts.comun import gpu_lock as g\n"
                           "ok = g._tomar(g.LOCK, 'prueba', g.MAX_S, espera=0.5, limite=10)\n"
                           "print('esperé', ok, sorted(m.name for m in g.ESPERANDO.glob('*.*')))")
    chk("espera REAL del turno ajeno (marca): 10 s sin que el vigía lo mate", rc == 0 and txt.startswith("esperé False []")
        and not filas() and dt > 9, f"{rc} {txt!r} {dt:.1f}")

    # 7) 31-10 (H69-R2 ad2: capa_vs_persona sin GPU, 23 min a 0 % con OTRA pieza dueña del turno): control QUIETO que NO
    #    espera ningún candado, con un dueño ajeno vivo → el vigía lo mata a ≈vigía s igual (antes lo perdonaba)
    rc, txt, dt = ejecutar("import subprocess, sys; subprocess.run([sys.executable, '-c', 'import time; time.sleep(600)'])")
    chk("quieto SIN esperar candado + turno ajeno vivo: rc 124 en ≈2×vigía (no lo perdona)",
        rc == 124 and "COLGADO (vigía)" in txt and 7 < dt < 90, f"{rc} {txt[:160]!r} {dt:.1f} s")
    fs = filas()
    chk("quieto sin candado: 2 filas, con la cola de su salida y las pilas del python (py-spy, si está)",
        [f["intento"] for f in fs] == [1, 2] and all("salida_cola" in f for f in fs)
        and (C_PYSPY is None or any(p.get("pilas") for f in fs for p in f["procesos"])), json.dumps(fs)[:400])
    COLG.unlink(missing_ok=True)

    # 8) marca HUÉRFANA de otro pid (proceso muerto que esperaba): no protege a un control quieto
    (T / "edicionclaude_esperando").mkdir(exist_ok=True)
    (T / "edicionclaude_esperando" / "999999.gpu").write_text("0 edicionclaude_gpu.lock", encoding="utf-8")
    rc, txt, dt = ejecutar("import time; time.sleep(600)")
    chk("marca huérfana (pid ajeno al árbol): no protege → rc 124", rc == 124 and 7 < dt < 90, f"{rc} {dt:.1f} s")
    COLG.unlink(missing_ok=True)
finally:
    dueno.kill()
    (T / "edicionclaude_gpu.lock").unlink(missing_ok=True)

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
