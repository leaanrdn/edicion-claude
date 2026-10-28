# -*- coding: utf-8 -*-
"""test_huecos_broll_post_fx.py — 28-10 (H66 cuerpo): `huecos_broll` (modelo 3 s) cuenta como EVENTO los `insert_*` declarados en
`_edicion.json[adN].post_fx` (ventana del registro de post_fx.py; insert_oido sin parámetros → `edit/_insert_oido.json`), con la
misma excepción del insert de producto del CTA. El modelo `--legacy` (4 s) NO cambia. Fixture sintético en tmp.
Uso: python scripts/verificar/test_huecos_broll_post_fx.py   (exit 0 = pasa)"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
GATE = EDIC / "scripts" / "verificar" / "huecos_broll.py"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra and not ok else ""))
    if not ok:
        fallas.append(n)


def correr(post_fx, oido=None, legacy=False):
    """pieza falsa de 6 s de a-roll full (sin b-roll, sin zooms): rc del gate y su salida."""
    T = Path(tempfile.mkdtemp(prefix="test_huecos_pfx_"))
    try:
        E = T / "ad1" / "edit"
        E.mkdir(parents=True)
        (E / "timeline.json").write_text(json.dumps({"out_end": 6.0, "words": [], "takes": []}), encoding="utf-8")
        (T / "_edicion.json").write_text(json.dumps({"ad1": {"post_fx": post_fx}}), encoding="utf-8")
        if oido:
            (E / "_insert_oido.json").write_text(json.dumps(oido), encoding="utf-8")
        if legacy:      # --legacy mide el largo con ffprobe sobre av_nosubs.mp4 (no lee timeline.json)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=black:s=16x16:d=6:r=30", "-c:v", "libx264",
                            "-pix_fmt", "yuv420p", str(E / "av_nosubs.mp4")], check=True, creationflags=NO_WINDOW)
        args = [sys.executable, str(GATE), str(E)] + (["--legacy", "--max", "4.0"] if legacy else [])
        r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=NO_WINDOW)
        return r.returncode, r.stdout + r.stderr
    finally:
        shutil.rmtree(T, ignore_errors=True)


rc, out = correr([])
chk("sin post_fx: 6 s sin evento → rojo", rc == 1, out)
rc, out = correr([{"paso": "insert_recuadro", "imagen": "BANCO/oido/x.mp4", "desde": 2.0, "hasta": 3.0, "ancho_pct": 45}])
chk("insert_recuadro de post_fx 2-3 s → verde (0-2 · 2-3 · 3-6)", rc == 0, out)
rc, out = correr([{"paso": "insert_recuadro", "imagen": "BANCO/producto/frasco_cta.png", "desde": 2.0, "hasta": 3.0}])
chk("insert de producto del CTA en post_fx: NO cuenta → rojo", rc == 1, out)
rc, out = correr([{"paso": "insert_oido"}], oido={"desde": 2.5, "hasta": 3.5})
chk("insert_oido sin parámetros → ventana de _insert_oido.json → verde", rc == 0, out)
rc, out = correr([{"paso": "tinnitus", "t0": 2.0, "t1": 3.0, "db": 12}])
chk("tinnitus (sonido) NO es evento visual → rojo", rc == 1, out)
rc, out = correr([{"paso": "insert_recuadro", "imagen": "x.mp4", "desde": 2.0, "hasta": 3.0}], legacy=True)
chk("--legacy 4 s NO cambia: el insert de post_fx no corta → rojo (6 s > 4)", rc == 1, out)

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
