# -*- coding: utf-8 -*-
"""test_golden_comparar.py — clips sintéticos (6 s): idéntico, re-encode, 1 cuadro corrido, tramo cambiado.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_golden_comparar.py"""
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import golden_comparar as g  # noqa: E402

PY = "C:/Program Files/Python312/python.exe"
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_golden_"))
FPS, W, H = 30, 104, 192


def frames(seed, n):
    rng = np.random.RandomState(seed)
    base = rng.randint(0, 255, (H // 8, W // 8)).astype(np.uint8)
    import cv2
    base = cv2.GaussianBlur(np.kron(base, np.ones((8, 8), np.uint8)), (0, 0), 6)
    return [np.roll(base, i, axis=1) for i in range(n)]


def clip(nombre, tramos, crf=18):
    """tramos: [(seed, n_cuadros)]. Audio: un tono distinto por tramo."""
    fr, au = [], []
    for seed, n in tramos:
        fr += frames(seed, n)
        t = np.arange(int(n / FPS * 16000)) / 16000
        au.append(0.3 * np.sin(2 * np.pi * (300 + 100 * (seed % 7)) * t))
    au = np.concatenate(au)
    wav = T / (nombre + ".wav")
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000)
        w.writeframes((np.clip(au, -1, 1) * 32767).astype(np.int16).tobytes())
    out = T / (nombre + ".mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", str(wav), "-c:v", "libx264", "-crf", str(crf), "-pix_fmt", "yuv420p", "-threads", "1",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", str(out)], stdin=subprocess.PIPE)
    for f in fr:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    return out


BASE = [(1, 45), (2, 45), (3, 45), (4, 45)]       # 6 s, cortes en 45, 90, 135
A = clip("a", BASE)
B_copia = T / "b_copia.mp4"; shutil.copy(A, B_copia)
r = g.comparar(A, B_copia)
chk("identico: T0", r["T0"]["ok"] and r["nivel_alcanzado"] == "T0" and r["pasa"], r["nivel_alcanzado"])

R = T / "re.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(A), "-c:v", "libx264", "-crf", "26", "-pix_fmt", "yuv420p", "-threads", "1",
                "-c:a", "aac", "-b:a", "96k", str(R)])
r = g.comparar(A, R)
chk("re-encode: T0 no, T1 si, T2 si", (not r["T0"]["ok"]) and r["T1"]["ok"] and r["T2"]["ok"] and r["pasa"],
    f"alcanzado {r['nivel_alcanzado']} ssim {r['T2']['ssim_peor']} audio {r['T2']['audio']}")

C1 = clip("c1", [(1, 45), (2, 46), (3, 45), (4, 44)])
r = g.comparar(A, C1, nivel="T1")
chk("1 cuadro corrido: T1 pasa (+-1), T0 no", r["T1"]["ok"] and not r["T0"]["ok"] and r["pasa"], f"{r['T1']['cortes_b']}")
C3 = clip("c3", [(1, 45), (2, 48), (3, 45), (4, 42)])
r = g.comparar(A, C3, nivel="T1")
chk("3 cuadros corridos: T1 no pasa", (not r["T1"]["ok"]) and not r["pasa"], f"{r['T1']['solo_en_a']} {r['T1']['solo_en_b']}")

D = clip("d", [(1, 45), (2, 45), (9, 45), (4, 45)])
r = g.comparar(A, D)
chk("tramo cambiado: T1 si, T2 no, peor tramo en el 3.o plano",
    r["T1"]["ok"] and not r["T2"]["ok"] and 3.0 <= r["T2"]["ssim_peor"]["desde_s"] < 4.5 and not r["pasa"],
    f"ssim {r['T2']['ssim_peor']} audio {r['T2']['audio']}")

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(A), "-af", "apad=pad_dur=0.2", "-c:v", "copy", "-c:a", "aac", str(T / "ap.mp4")])
r = g.comparar(A, T / "ap.mp4")
chk("audio mas largo: T2 no pasa por el largo (video igual)", r["T2"]["ssim_ok"] and not r["T2"]["audio_ok"] and not r["pasa"],
    f"{r['T2']['audio']}")

a1, a2 = T / "1.ass", T / "2.ass"
a1.write_text("[Events]\nDialogue: 0,0:00:00.00,0:00:01.00,S,,0,0,0,,hola\n", encoding="utf-8")
a2.write_text("[Events]\nDialogue: 0,0:00:00.00,0:00:01.00,S,,0,0,0,,chau\n", encoding="utf-8")
chk("ass igual", g.comparar(A, R, str(a1), str(a1), "T1")["pasa"])
chk("ass distinto: T1 no pasa", not g.comparar(A, R, str(a1), str(a2), "T1")["pasa"])

CLI = str(EDIC / "scripts/verificar/golden_comparar.py")
rc = subprocess.run([PY, CLI, str(A), str(B_copia), "--nivel", "T0", "--json"], capture_output=True).returncode
chk("CLI rc 0 identico", rc == 0, str(rc))
rc = subprocess.run([PY, CLI, str(A), str(D)], capture_output=True).returncode
chk("CLI rc 1 cambiado", rc == 1, str(rc))
rc = subprocess.run([PY, CLI, str(A), str(T / "no.mp4")], capture_output=True).returncode
chk("CLI rc 2 entrada invalida", rc == 2, str(rc))

for n, e, d in RES:
    print(f"{e:6} {n}" + (f"  [{d}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
