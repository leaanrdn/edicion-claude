# -*- coding: utf-8 -*-
"""test_cards_detras_cuadros.py — 28-10 (H66 cuerpo): `cards_detras.py` deja `av_nosubs.mp4` con EXACTAMENTE los cuadros de la base
(`-frames:v <cuadros de av_nosubs_precards>`). Antes, con el frente/alfa del recorte más largo que la base, la salida se estiraba
(+0,1 s en H66) y `aire_bloques` daba «spine NO mapea». Fixture sintético chico en tmp (ffmpeg lavfi).
Uso: python scripts/verificar/test_cards_detras_cuadros.py [--script <cards_detras.py>]   (exit 0 = pasa)"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
SCRIPT = Path(sys.argv[sys.argv.index("--script") + 1]) if "--script" in sys.argv else EDIC / "scripts" / "componer" / "cards_detras.py"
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


def dur_audio(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=duration", "-of", "csv=p=0",
                        str(v)], capture_output=True, text=True, creationflags=NO_WINDOW)
    return round(float(r.stdout.strip() or 0), 3)


def caso(dur_base, dur_recorte, t_detras, t_fin, golpe=False):
    T = Path(tempfile.mkdtemp(prefix="test_cards_detras_"))
    try:
        e = T / "edit"
        (e / "_compose").mkdir(parents=True)
        S = "270x480"
        ff("-f", "lavfi", "-i", f"testsrc=s={S}:d={dur_base}:r=30", "-f", "lavfi", "-i", f"sine=d={dur_base}",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(e / "av_nosubs.mp4"))
        ff("-f", "lavfi", "-i", f"color=red:s={S}:d={dur_recorte}:r=30", "-c:v", "libx264", "-pix_fmt", "yuv420p",
           str(e / "_compose" / "frente.mp4"))
        ff("-f", "lavfi", "-i", f"color=white:s={S}:d={dur_recorte}:r=30", "-vf", "drawbox=x=0:y=0:w=135:h=480:color=black:t=fill",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", str(e / "_compose" / "alfa.mp4"))
        cd = T / "cards"
        cd.mkdir()
        ff("-f", "lavfi", "-i", "color=blue:s=200x80:d=1", "-frames:v", "1", str(cd / "card.png"))
        spec = {"t_detras": t_detras, "t_fin": t_fin, "alfa": "_compose/alfa.mp4", "frente": "_compose/frente.mp4",
                "cards": [{"fuente": str(cd / "card.png"), "ancho": 120, "x": 40, "y": 60, "t0": 0.2 if golpe else 0.0,
                           "radio": 8, **({"golpe": True} if golpe else {})}]}
        (cd / "cards.json").write_text(json.dumps(spec), encoding="utf-8")
        n0, a0 = cuadros(e / "av_nosubs.mp4"), dur_audio(e / "av_nosubs.mp4")
        env = {**os.environ, "PYTHONPATH": str(EDIC / "scripts" / "componer")}
        r = subprocess.run([sys.executable, str(SCRIPT), str(e), str(cd / "cards.json")], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env, creationflags=NO_WINDOW)
        if r.returncode:
            return (n0, a0), (-1, -1), r.stdout + r.stderr
        return (n0, a0), (cuadros(e / "av_nosubs.mp4"), dur_audio(e / "av_nosubs.mp4")), r.stdout
    finally:
        shutil.rmtree(T, ignore_errors=True)


for nombre, args in (("recorte MÁS LARGO que la base", (1.0, 1.5, 0.5, 1.0)), ("recorte del mismo largo", (1.0, 1.0, 0.5, 1.0)),
                     ("con GOLPE", (1.0, 1.5, 0.5, 1.0, True))):
    (n0, a0), (n1, a1), out = caso(*args)
    chk(f"{nombre}: mismos cuadros ({n0} → {n1})", n1 == n0 == 30, out[-400:])
    chk(f"{nombre}: audio intacto ({a0} → {a1} s)", a1 == a0, out[-400:])

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
