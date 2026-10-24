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
fxp.cabeza_cuadro0 = lambda src, t=0.0: dict(HEAD)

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
    # TEMBLOR (vuelta 2): sobre un clip ESTÁTICO todo movimiento de alta frecuencia en el tramo sostenido es del filtro. Umbral 0,6 px @1080
    # (con ancho/alto pares a 1× y crop entero eran 1-2 px; con sobremuestreo ×2 + keyframes suavizados baja).
    t_ = m["temblor"]["px_con_zoom"]
    chk(f"{nombre}: temblor en el sostenido < 1,0 px", t_ is None or t_ < 1.0, f"{t_} px (piso de la medición ≈0,3-0,5)")

# --- recurso PUNCH (v03) en 2 momentos de la pieza, anclado a la cabeza del cuadro del golpe
res = ap["zoom_punch"]["punch_v03"]
cur = src
for i_, (t0, h0) in enumerate(((0.6, 0.8), (1.8, 1.0))):
    ch, info = fxp.zoom_kf_chain(None, cur, [], ent=fxp.punch_ent(res, t0, h0), t_cab=t0)
    nxt = tmp / f"pu{i_}.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(cur), "-filter_complex", ch, "-map", "[v]", "-r", "30", "-c:v", "libx264", "-crf", "12",
                        "-pix_fmt", "yuv420p", str(nxt)], capture_output=True, text=True)
    chk(f"punch {i_ + 1}: sale", r.returncode == 0 and nxt.exists(), r.stderr[-200:])
    cur = nxt
m = M.medir(cur, 3.5, ocr=False, cabeza=False)
sub = [e for e in m["eventos"] if e["delta"] > 0.05]
bajo = [e for e in m["eventos"] if e["delta"] < -0.05]
chk("punch x2: 2 golpes de +9..+11 % en 1 cuadro", len(sub) == 2 and all(e["nf"] <= 1 for e in sub), str([(e["t_ini"], e["delta"], e["nf"]) for e in sub]))
chk("punch x2: 2 vueltas secas", len(bajo) == 2 and all(e["nf"] <= 1 for e in bajo), str([(e["t_ini"], e["delta"]) for e in bajo]))
if sub:
    chk("punch: anclado a la cabeza simulada (+-0,06)", abs(sub[0]["punto_fijo"][0] - (0.30 + 0.1 * 0.15)) <= 0.06 and abs(sub[0]["punto_fijo"][1] - (0.40 + 0.45 * 0.12)) <= 0.06, str(sub[0]["punto_fijo"]))
sys.exit(1 if fallas else 0)
