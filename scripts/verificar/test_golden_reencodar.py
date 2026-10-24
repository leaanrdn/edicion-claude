# -*- coding: utf-8 -*-
"""test_golden_reencodar.py — `golden_comparar.py --reencodar-a` (Leandro 24-10, G2 pregunta 11).

    python scripts/verificar/test_golden_reencodar.py

B = A codificado UNA vez más con el codificador del motor (lo que le pasa al COMPLETO contra su entregable). Sin la opción,
A y B no son idénticos (generación extra); con `--reencodar-a`, A pasa por la misma codificación y queda T0 contra B.
`EDICION_NO_NVENC=1`: libx264 es determinista (NVENC no garantiza bits iguales entre corridas).
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PY = sys.executable


def main():
    env = {**os.environ, "EDICION_NO_NVENC": "1", "PYTHONIOENCODING": "utf-8"}
    d = Path(tempfile.mkdtemp(prefix="test_golden_reenc_"))
    a, b = d / "a.mp4", d / "b.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=540x960:r=30:d=2", "-f", "lavfi", "-i",
                    "sine=f=440:d=2", "-c:v", "libx264", "-crf", "23", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    "-shortest", str(a)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(a), "-map", "0:v:0", "-map", "0:a", "-c:v", "libx264", "-crf", "18",
                    "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", str(b)], check=True)
    casos = []
    r = subprocess.run([PY, str(AQUI / "golden_comparar.py"), str(a), str(b), "--nivel", "T0"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env)
    casos.append(("sin --reencodar-a: A y B NO son T0 (B tiene una codificación más)", r.returncode == 1))
    r = subprocess.run([PY, str(AQUI / "golden_comparar.py"), str(a), str(b), "--nivel", "T0", "--reencodar-a"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    casos.append(("con --reencodar-a: A re-codificado = B (T0)", r.returncode == 0 and "re-codificado una vez" in r.stdout))
    r = subprocess.run([PY, str(AQUI / "golden_comparar.py"), str(a), str(d / "no.mp4"), "--reencodar-a"], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", env=env)
    casos.append(("entrada que no existe: rc 2", r.returncode == 2))
    fallos = 0
    for txt, ok in casos:
        print(("PASA  " if ok else "FALLA ") + txt)
        fallos += not ok
    print(f"{len(casos) - fallos}/{len(casos)} PASA")
    sys.exit(1 if fallos else 0)


if __name__ == "__main__":
    main()
