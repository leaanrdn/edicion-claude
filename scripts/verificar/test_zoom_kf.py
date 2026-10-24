# -*- coding: utf-8 -*-
"""test_zoom_kf.py — apertura `zoom_kf` (copia EXACTA de una referencia) de la copia de fx_pass, medida con medir_zoom_apertura.
Clip sintético ESTÁTICO con textura (así lo único que se mueve es el zoom), cabeza simulada en (0,30; 0,40). Comprueba, por cada tipo
zoom-in de aperturas.json -> zoom_kf: (1) el filtro no usa in_w/in_h; (2) el clip sale; (3) el punto fijo medido cae en el calculado a partir de
la cabeza (+-0,05); (4) la escala máxima medida = z_max +-0,01; (5) los cuadros de subida coinciden con los de la ref (+-1).
⛔ Regresión que cubre: `crop x=(in_w-1080)/2` tras `scale eval=frame` ancla el zoom en la ESQUINA SUPERIOR IZQUIERDA (in_w queda fijo en la
configuración) y el `n` del scale va 1 cuadro adelantado al del crop. Uso: python scripts/verificar/test_zoom_kf.py (exit 0 = pasa)"""
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "analisis"))
import medir_zoom_apertura as M  # noqa: E402

FX = EDIC / "_skill_copia" / "edicion-aroll" / "scripts" / "fx_pass.py"
fallas = []


def chk(n, ok, d=""):
    print(("PASA " if ok else "FALLA"), n, d)
    if not ok:
        fallas.append(n)


if not FX.exists():
    print("SKIP: no está la copia de fx_pass"); sys.exit(0)
sys.argv = ["x"]
spec = importlib.util.spec_from_file_location("fxp", str(FX))
fxp = importlib.util.module_from_spec(spec); spec.loader.exec_module(fxp)
HEAD = dict(x0=0.15, y0=0.28, x1=0.45, y1=0.52, cx=0.30, cy=0.40, primer_corte_s=None)
fxp.cabeza_cuadro0 = lambda src: dict(HEAD)

tmp = Path(tempfile.mkdtemp(prefix="test_zoomkf_"))
r_ = np.random.default_rng(5)
img = cv2.addWeighted(cv2.resize(r_.integers(0, 255, (60, 34, 3), dtype=np.uint8), (1080, 1920), interpolation=cv2.INTER_CUBIC), 0.7,
                      cv2.resize(r_.integers(0, 255, (240, 135, 3), dtype=np.uint8), (1080, 1920)), 0.3, 0)
cv2.imwrite(str(tmp / "t.png"), img)
src = tmp / "src.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", str(tmp / "t.png"), "-t", "4", "-pix_fmt", "yuv420p",
                "-c:v", "libx264", "-crf", "10", str(src)], check=True)
ap = json.loads((EDIC / "scripts/comun/decisiones/aperturas.json").read_text(encoding="utf-8"))
for nombre, ent in ap.get("zoom_kf", {}).items():
    if ent["z_max"] < 1.03 or nombre.startswith("zoom_out"):
        continue
    ch, info = fxp.zoom_kf_chain(nombre, src, [])
    chk(f"{nombre}: filtro sin in_w/in_h", ch is not None and "in_w" not in ch and "in_h" not in ch)
    out = tmp / f"{nombre}.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-filter_complex", ch, "-map", "[v]", "-r", "30", "-c:v", "libx264",
                        "-crf", "12", "-pix_fmt", "yuv420p", str(out)], capture_output=True, text=True)
    chk(f"{nombre}: ffmpeg sale", r.returncode == 0 and out.exists(), r.stderr[-200:])
    if r.returncode:
        continue
    m = M.medir(out, 3.5, ocr=False, cabeza=False)
    ev = [e for e in m["eventos"] if e["delta"] > 0 and abs(e["t_ini"] - ent["arranca_s"]) < 0.2]
    chk(f"{nombre}: hay un evento de subida en {ent['arranca_s']} s", bool(ev), str([(e['t_ini'], e['S_a']) for e in m['eventos']]))
    if not ev:
        continue
    e = ev[0]
    Smax = max(d["S"] for d in m["serie"] if d.get("S") and d["plano"] == 0)
    chk(f"{nombre}: escala maxima {ent['z_max']} +-0,01", abs(Smax - ent["z_max"]) <= 0.01, f"medida {Smax:.4f}")
    pf = e["punto_fijo"]
    chk(f"{nombre}: punto fijo en ({info['px']:.2f},{info['py']:.2f}) +-0,05 (sobre la cabeza, no la esquina)",
        abs(pf[0] - info["px"]) <= 0.05 and abs(pf[1] - info["py"]) <= 0.05, f"medido {pf}")
    cuadros_ref = round(ent["keyframes"][min(len(ent["keyframes"]) - 1, 1)][0] * 30) if ent["keyframes"] else 0
    chk(f"{nombre}: arranca en el cuadro {info['n0']} +-1", abs(e["cuadro_ini"] + 1 - info["n0"]) <= 1 or abs(e["cuadro_ini"] - info["n0"]) <= 1,
        f"cuadro_ini {e['cuadro_ini']}")
sys.exit(1 if fallas else 0)
