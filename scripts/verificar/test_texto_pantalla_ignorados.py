# -*- coding: utf-8 -*-
"""test_texto_pantalla_ignorados.py — 28-10 (H66 cuerpo, #71): `texto_pantalla.py` AVISA cuando ignora un flag de tamaño:
`--fs` con `--ancho-pct` (LEGADO: el cuerpo se busca para llenar el ancho) y `--cap-max` / `--ancho-pct-renglon` cuando el tamaño por
renglón está apagado (por `--fs`, `--ancho-pct`…). Con el camino estándar (default) no avisa nada. Render sólo PNG (`--out`), sin video.
Uso: python scripts/verificar/test_texto_pantalla_ignorados.py   (exit 0 = pasa)"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
TP = EDIC / "texto_pantalla.py"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


T = Path(tempfile.mkdtemp(prefix="test_tp_ign_"))


def tp(*args):
    r = subprocess.run([sys.executable, str(TP), *args, "--out", str(T / "c.png")], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", cwd=str(T), creationflags=NO_WINDOW,
                       env={**os.environ, "PYTHONUTF8": "1"})
    return r.returncode, r.stdout + r.stderr


try:
    rc, o = tp("6 ACTIVOS MÁS", "--estilo", "sombra", "--ancho-pct", "85", "--cap-max", "200")
    chk("--ancho-pct + --cap-max: avisa --cap-max IGNORADO (lo apaga --ancho-pct)", rc == 0 and "--cap-max IGNORADO" in o
        and "--ancho-pct" in o.split("--cap-max IGNORADO")[1].splitlines()[0], o[-600:])
    rc, o = tp("Pero sí lo frena", "--estilo", "sombra", "--fs", "60", "--ancho-pct", "75")
    chk("--fs + --ancho-pct: avisa --fs IGNORADO", rc == 0 and "--fs 60 IGNORADO" in o, o[-600:])
    rc, o = tp("60 días de garantía", "--estilo", "sombra", "--fs", "90", "--cap-max", "140", "--ancho-pct-renglon", "80")
    chk("--fs + --cap-max + --ancho-pct-renglon: avisa los dos IGNORADOS (lo apaga --fs)",
        rc == 0 and "--cap-max / --ancho-pct-renglon IGNORADO" in o and "lo apaga --fs" in o, o[-600:])
    rc, o = tp("6 ACTIVOS MÁS", "--estilo", "sombra")
    chk("estándar (tamaño por renglón): sin aviso", rc == 0 and "IGNORADO" not in o and "TAMAÑO POR RENGLÓN" in o, o[-600:])
    rc, o = tp("6 ACTIVOS MÁS", "--estilo", "sombra", "--cap-max", "120")
    chk("estándar + --cap-max: actúa, sin aviso", rc == 0 and "IGNORADO" not in o, o[-600:])
    rc, o = tp("6 ACTIVOS MÁS", "--estilo", "sombra", "--fs", "80")
    chk("--fs solo (sin --cap-max): sin aviso de ignorado", rc == 0 and "IGNORADO" not in o, o[-600:])
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
