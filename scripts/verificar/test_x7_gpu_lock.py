# -*- coding: utf-8 -*-
"""test_x7_gpu_lock.py — X7 (auditoría 24-10): turno de Whisper ocupado -> rc 75 + «turno ocupado: reintentar», espera por defecto
540 s (< tope de 600 s del Bash). Aislado: TMP/TEMP apuntan a una carpeta propia; el dueño del turno es un proceso vivo falso.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_x7_gpu_lock.py"""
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
T = Path(tempfile.mkdtemp(prefix="test_x7_"))
env = {**os.environ, "TMP": str(T), "TEMP": str(T), "TMPDIR": str(T), "PYTHONIOENCODING": "utf-8", "PYTHONPATH": str(EDIC)}
env.pop("WHISPER_ESPERA_TURNO", None)
env.pop("EDICION_WHISPER_LOCK_PID", None)

# 1) el valor por defecto
r = subprocess.run([sys.executable, "-c", "from scripts.comun import gpu_lock as g; print(g.ESPERA_TURNO_MAX, g.RC_TURNO_OCUPADO)"],
                   capture_output=True, text=True, env=env, cwd=str(EDIC))
chk("espera por defecto 540 s y rc 75", r.stdout.split() == ["540", "75"], r.stdout + r.stderr[-200:])
chk("540 < 600 (tope del Bash)", r.stdout.split()[:1] == ["540"] and int(r.stdout.split()[0]) < 600)

# 2) turno tomado por un proceso VIVO ajeno: espera 3 s (env) y sale con rc 75 + mensaje
dueno = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
try:
    (T / "edicionclaude_whisper.lock").write_text(f"{dueno.pid} {time.time()} dueno falso", encoding="utf-8")
    env2 = {**env, "WHISPER_ESPERA_TURNO": "3"}
    t0 = time.time()
    r = subprocess.run([sys.executable, "-c", "from scripts.comun import gpu_lock as g; g.whisper_dispositivo('test x7')"],
                       capture_output=True, text=True, env=env2, cwd=str(EDIC), timeout=120)
    dt = time.time() - t0
    chk("turno ocupado: rc 75", r.returncode == 75, f"rc={r.returncode} {r.stderr[-300:]}")
    chk("mensaje «turno ocupado: reintentar»", "turno ocupado: reintentar" in r.stderr, r.stderr[-300:])
    chk("esperó ~3 s (no se colgó)", 2.5 <= dt < 30, f"{dt:.1f} s")
finally:
    dueno.kill()

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
