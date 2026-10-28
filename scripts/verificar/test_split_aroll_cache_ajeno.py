# -*- coding: utf-8 -*-
"""test_split_aroll_cache_ajeno.py — 28-10 (H66 cuerpo ad1, 02:29): `espacio_insert.py` escribe `edit/_cabeza_cuello.json` con
SU esquema ({"tramos": […]}, sin «cajas»); `split_aroll.py` con `orden: clip_arriba` + `delta: auto` hacía `cc["cajas"]` →
KeyError, recomponer_verdes en rojo y la etapa av midió un av_nosubs SIN el split (76 «A-ROLL ASOMA» atribuidos al zoom).
Ahora: sin «cajas» se mide igual y se FUSIONA (las «tramos» de espacio_insert quedan). Fixture sintético en tmp (1 s lavfi;
sin persona → «no tiene cajas en el plano», salida CLARA en vez de KeyError).
Uso: python scripts/verificar/test_split_aroll_cache_ajeno.py [--script <split_aroll.py>]   (exit 0 = pasa)"""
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


T = Path(tempfile.mkdtemp(prefix="test_split_cache_"))
try:
    e = T / "ad1" / "edit"
    e.mkdir(parents=True)
    ff("-f", "lavfi", "-i", "testsrc=s=1080x1920:d=1:r=30", "-f", "lavfi", "-i", "sine=d=1", "-c:v", "libx264",
       "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(e / "av_nosubs.mp4"))
    ff("-f", "lavfi", "-i", "color=green:s=1080x1920:d=2:r=30", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(T / "ad1" / "clip.mp4"))
    (e / "split.json").write_text(json.dumps({"costura_y": 960, "planos": [
        {"t0": 0.0, "t1": 1.0, "modo": "split", "orden": "clip_arriba", "delta": "auto", "clip": "clip.mp4"}]}), encoding="utf-8")
    ajeno = {"tramos": [{"desde": 0.0, "hasta": 1.0, "top": 476, "cuello": 1170, "x0": 130, "x1": 1070, "muestras": 3}]}
    (e / "_cabeza_cuello.json").write_text(json.dumps(ajeno), encoding="utf-8")
    r = subprocess.run([sys.executable, str(SCRIPT), str(e)], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", creationflags=NO_WINDOW, env={**os.environ, "PYTHONUTF8": "1"})
    out = r.stdout + r.stderr
    chk("cache con el esquema de espacio_insert: sin KeyError", "KeyError" not in out, out[-600:])
    d = json.loads((e / "_cabeza_cuello.json").read_text(encoding="utf-8"))
    chk("se midió: el json trae «cajas»", "cajas" in d, str(list(d))[:200])
    chk("se fusionó: las «tramos» de espacio_insert siguen", d.get("tramos") == ajeno["tramos"], str(d.get("tramos"))[:200])
    chk("sin persona → salida clara («no tiene cajas» o delta medido)", "no tiene cajas" in out or "delta auto:" in out, out[-600:])
finally:
    shutil.rmtree(T, ignore_errors=True)

print("\n" + ("TODO PASA" if not fallas else f"{len(fallas)} FALLA(N): {', '.join(fallas)}"))
sys.exit(1 if fallas else 0)
