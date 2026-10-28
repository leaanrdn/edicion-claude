# -*- coding: utf-8 -*-
"""test_bordes_broll_pip_ancho.py — 28-10 (H66 cuerpo, 3.ª vez el falso rojo): `bordes_broll.zona_t` reconoce el croma al CENTRO
por el ancho REAL del pip (`pip_estandar.pips_ancho`: `ancho`, o `alto` × crop si falta) y AVISA cuando no puede usar el alfa
(antes: `except` mudo → costados 12 %). Fixture sintético en tmp (máscara 1 s hecha con ffmpeg).
Uso: python scripts/verificar/test_bordes_broll_pip_ancho.py   (exit 0 = pasa)"""
import contextlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import bordes_broll as BB  # noqa: E402

fallas = []
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def zona(e, a=0.0, b=0.9):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        z = BB.zona_t("verde", 1056, e, a, b)
    return z, out.getvalue()


T = Path(tempfile.mkdtemp(prefix="test_bordes_pip_"))
try:
    e = T / "edit"
    (e / "_compose").mkdir(parents=True)
    # máscara: persona = franja blanca al centro (x 200-880), fondo negro a los costados
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=black:s=1080x1920:d=1:r=30",
                    "-vf", "drawbox=x=200:y=0:w=680:h=1920:color=white:t=fill", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    str(e / "_compose" / "alfa.mp4")], check=True, creationflags=NO_WINDOW)
    costados = BB.zona("verde")

    def compose(pip):
        (e / "compose.json").write_text(json.dumps({"pips": [pip]}), encoding="utf-8")

    base = {"mask": "_compose/alfa.mp4", "crop": [0, 0, 1080, 1920], "t0": 0.0, "t1": 1.0, "src_t0": 0.0, "x": 0, "y": 0}

    # (1) H66: croma CENTRO con `alto: 1.0` y SIN `ancho` → zona = alfa (antes: costados 12 %)
    compose({**base, "alto": 1.0})
    z, txt = zona(e)
    chk("croma centro alto 1.0 sin ancho: usa el alfa", z.shape == costados.shape and not (z == costados).all()
        and bool(z[:, 2].all()) and not bool(z[:, 27].any()), f"suma {z.sum()} vs costados {costados.sum()}")
    chk("croma centro alto 1.0 sin ancho: sin aviso", "⚠" not in txt, txt.strip())

    # (2) con `ancho: 1080` (el parche a mano del editor) → igual que (1)
    compose({**base, "alto": 1.0, "ancho": 1080})
    z2, _ = zona(e)
    chk("croma centro con ancho 1080: mismo resultado", (z2 == z).all())

    # (3) pip de ESQUINA (alto 0.45, crop 1080x1500 → 622 px) → costados de siempre, sin aviso
    compose({**base, "alto": 0.45, "crop": [0, 420, 1080, 1500], "y": 1056})
    z3, txt3 = zona(e)
    chk("pip esquina 0.45: costados 12 %", (z3 == costados).all())
    chk("pip esquina 0.45: sin aviso", "⚠" not in txt3, txt3.strip())

    # (4) máscara que falta → costados + AVISO visible (antes mudo)
    BB._AVISOS.clear()
    compose({**base, "alto": 1.0, "mask": "_compose/no_existe.mp4"})
    z4, txt4 = zona(e)
    chk("máscara rota: cae a costados", (z4 == costados).all())
    chk("máscara rota: AVISA (no mudo)", "⚠" in txt4 and "costados" in txt4, txt4.strip())
    # un solo aviso por tramo aunque zona_t se llame 3 veces
    _, txt4b = zona(e)
    chk("máscara rota: el aviso no se repite", txt4b.strip() == "", txt4b.strip())

    # (5) sin compose.json → costados, sin aviso
    (e / "compose.json").unlink()
    z5, txt5 = zona(e)
    chk("sin compose.json: costados sin aviso", (z5 == costados).all() and "⚠" not in txt5)
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
