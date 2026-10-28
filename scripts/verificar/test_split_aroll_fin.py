# -*- coding: utf-8 -*-
"""test_split_aroll_fin.py — 28-10 (H66-SUPL ad2, pizarra con t1 7,53 y voz hasta 7,067): `split_aroll.py` (fuera de `--ventana`)
RECORTA al fin del a-roll un plano cuyo `t1` lo pasa, con aviso; uno que empieza después del fin se SALTEA con aviso. Antes la
unión daba más cuadros que la base y salía ROJO. Fixture sintético en tmp (1 s de base 1080×1920 hecha con ffmpeg lavfi).
Uso: python scripts/verificar/test_split_aroll_fin.py [--script <split_aroll.py>]   (exit 0 = pasa)"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
SCRIPT = Path(sys.argv[sys.argv.index("--script") + 1]) if "--script" in sys.argv else EDIC / "scripts" / "componer" / "split_aroll.py"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True, creationflags=NO_WINDOW)


def cuadros(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                        "stream=nb_read_packets", "-of", "csv=p=0", str(v)], capture_output=True, text=True, creationflags=NO_WINDOW)
    return int(r.stdout.strip().rstrip(",") or 0)


def caso(planos):
    T = Path(tempfile.mkdtemp(prefix="test_split_fin_"))
    try:
        e = T / "ad1" / "edit"
        e.mkdir(parents=True)
        ff("-f", "lavfi", "-i", "testsrc=s=1080x1920:d=1:r=30", "-f", "lavfi", "-i", "sine=d=1", "-c:v", "libx264",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(e / "av_nosubs.mp4"))
        ff("-f", "lavfi", "-i", "color=green:s=1080x1920:d=2:r=30", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(T / "ad1" / "clip.mp4"))
        (e / "split.json").write_text(json.dumps({"costura_y": 960, "planos": [{**p, "clip": "clip.mp4"} for p in planos]}),
                                      encoding="utf-8")
        r = subprocess.run([sys.executable, str(SCRIPT), str(e)], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", creationflags=NO_WINDOW,
                           env={**os.environ, "PYTHONUTF8": "1"})      # como editar.py (el script imprime «⚠»)
        n = cuadros(e / "av_nosubs.mp4") if not r.returncode else -1
        modos = json.loads((e / "split_modos.json").read_text(encoding="utf-8")) if (e / "split_modos.json").exists() else []
        return r.returncode, n, modos, r.stdout + r.stderr
    finally:
        shutil.rmtree(T, ignore_errors=True)


rc, n, modos, out = caso([{"t0": 0.5, "t1": 1.5, "modo": "full"}])
chk("plano que pasa el fin: rc 0 (antes ROJO de la unión)", rc == 0, out[-500:])
chk("plano que pasa el fin: av_nosubs con los cuadros de la base (30)", n == 30, f"{n}")
chk("plano que pasa el fin: avisa RECORTADO", "RECORTADO" in out, out[-500:])
chk("plano que pasa el fin: split_modos con t1 = fin (1,0 s)", bool(modos) and abs(modos[0]["t1"] - 1.0) < 1e-6, str(modos))
rc, n, modos, out = caso([{"t0": 0.2, "t1": 0.6, "modo": "full"}, {"t0": 1.0, "t1": 1.4, "modo": "full"}])
chk("plano que empieza en el fin: SALTEADO, rc 0, 30 cuadros", rc == 0 and n == 30 and "SALTEADO" in out and len(modos) == 1,
    out[-500:])
rc, n, modos, out = caso([{"t0": 0.2, "t1": 0.6, "modo": "full"}])
chk("plano dentro del a-roll: sin aviso, igual que siempre", rc == 0 and n == 30 and "RECORTADO" not in out and "SALTEADO" not in out,
    out[-500:])

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
