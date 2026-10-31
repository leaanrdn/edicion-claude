# -*- coding: utf-8 -*-
"""test_leer_video_colgado.py — 31-10 (GATES-VELOCIDAD chat 3): `sub_vs_cabeza_pip.leer_video` (lo usan 11 scripts) lee los
MISMOS bytes que la lectura vieja (`capture_output`), y un ffmpeg que deja de entregar cuadros se mata a los
TOPE_CUADRO_S, se relee UNA vez y el 2.º cuelgue es error (nunca menos cuadros en silencio). Video sintético; el cuelgue,
con un ffmpeg FALSO. Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_leer_video_colgado.py"""
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import sub_vs_cabeza_pip as m  # noqa: E402

RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_leer_video_"))
subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "lavfi", "-i", "testsrc2=d=4:s=270x480:r=30", "-c:v", "libx264",
                "-pix_fmt", "yuv420p", str(T / "v.mp4")], check=True, stdin=subprocess.DEVNULL)


def viejo(ruta, w, h, t0, paso, n, gris=False):
    """la lectura de antes del 31-10, tal cual (referencia)"""
    pix = "gray" if gris else "rgb24"
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(ruta), "-vf",
           f"fps={1/paso:.4f}:round=up,scale={w}:{h}", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", pix, "-"]
    raw = subprocess.run(cmd, capture_output=True, stdin=subprocess.DEVNULL).stdout
    c = 1 if gris else 3
    k = len(raw) // (w * h * c)
    a = np.frombuffer(raw[: k * w * h * c], np.uint8)
    return a.reshape(k, h, w) if gris else a.reshape(k, h, w, 3)


# 1) mismos bytes y misma forma: color, gris, y una ventana que pasa el final del video (vuelven menos cuadros)
for nom, args in (("color", (270, 480, 0.5, 0.25, 8)), ("gris", (270, 480, 1.0, 0.1, 12, True)),
                  ("pasa el final", (135, 240, 3.0, 0.25, 10))):
    a, b = m.leer_video(T / "v.mp4", *args), viejo(T / "v.mp4", *args)
    chk(f"mismos cuadros ({nom})", a.shape == b.shape and np.array_equal(a, b), f"{a.shape} vs {b.shape}")

# 2) ffmpeg FALSO: entrega 1 cuadro y se queda quieto → `_crudo` lo mata a los TOPE_CUADRO_S y avisa (None)
tam = 16 * 16 * 3
falso = [sys.executable, "-c", f"import sys,time; sys.stdout.buffer.write(bytes({tam})); sys.stdout.flush(); time.sleep(60)"]
m.TOPE_CUADRO_S = 2.0
t0 = time.time()
buf, k = m._crudo(falso, tam, 3)
dt = time.time() - t0
chk("cuelgue → se mata al tope", buf is None and 1.5 < dt < 10, f"{dt:.1f} s")

# 3) un cuelgue y la relectura sale bien → los cuadros correctos; dos cuelgues → error, no menos cuadros
real, vueltas = m._crudo, []


def una_vez(cmd, tam_, n):
    vueltas.append(1)
    return (None, 0) if len(vueltas) == 1 else real(cmd, tam_, n)


m._crudo = una_vez
a = m.leer_video(T / "v.mp4", 270, 480, 0.5, 0.25, 8)
chk("1 cuelgue → relee y vuelve completo", len(vueltas) == 2 and np.array_equal(a, viejo(T / "v.mp4", 270, 480, 0.5, 0.25, 8)))
m._crudo = lambda cmd, tam_, n: (None, 0)
try:
    m.leer_video(T / "v.mp4", 270, 480, 0.5, 0.25, 8)
    chk("2 cuelgues → error", False, "no levantó")
except RuntimeError as e:
    chk("2 cuelgues → error", "colgado 2 veces" in str(e))
m._crudo = real

shutil.rmtree(T, ignore_errors=True)
for n, r, d in RES:
    print(f"  {r:5}  {n}  {d}")
mal = sum(r == "FALLA" for _, r, _ in RES)
print(f"{len(RES) - mal}/{len(RES)} PASA")
sys.exit(1 if mal else 0)
