# -*- coding: utf-8 -*-
"""test_medir_zoom.py — medir_zoom_apertura.py contra clips SINTÉTICOS con zoom conocido (error < 1 % de escala).
Casos: (A) 1 -> 1,10 en 8 cuadros lineal, centro (0,30; 0,40), luego quieto; (B) punch seco 1 -> 1,08 en 2 cuadros;
(C) 1 -> 1,13 en 6 y vuelve a 1 en 6 (como zoom_in_borroso); (D) corte de plano al cuadro 20 reinicia la escala.
Uso: python scripts/verificar/test_medir_zoom.py  (exit 0 = pasa)"""
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "analisis"))
import medir_zoom_apertura as M  # noqa: E402

W, H = 1080, 1920
rng = np.random.default_rng(7)


def textura(seed):
    r = np.random.default_rng(seed)
    base = cv2.resize(r.integers(0, 255, (60, 34, 3), dtype=np.uint8), (W, H), interpolation=cv2.INTER_CUBIC)
    fino = cv2.resize(r.integers(0, 255, (240, 135, 3), dtype=np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)
    img = cv2.addWeighted(base, 0.7, fino, 0.3, 0)
    for _ in range(40):
        cv2.circle(img, (int(r.integers(0, W)), int(r.integers(0, H))), int(r.integers(15, 90)),
                   [int(x) for x in r.integers(0, 255, 3)], -1)
    return img


def render(escalas, centro, img):
    """escala s en torno de `centro` (0-1): el punto fijo no se mueve."""
    cx, cy = centro[0] * W, centro[1] * H
    out = []
    for s in escalas:
        Mx = np.array([[s, 0, (1 - s) * cx], [0, s, (1 - s) * cy]], dtype=np.float32)
        out.append(cv2.warpAffine(img, Mx, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT))
    return out


def escribir(frames, ruta):
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", str(ruta)], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()


fallas = []


def chk(n, ok, d=""):
    print(("PASA " if ok else "FALLA"), n, d)
    if not ok:
        fallas.append(n)


tmp = Path(tempfile.mkdtemp())
img = textura(1)
C = (0.30, 0.40)
# A: lineal 8 cuadros 1 -> 1,10, luego 22 quietos
esc = [1 + 0.10 * min(i, 8) / 8 for i in range(30)]
escribir(render(esc, C, img), tmp / "a.mp4")
r = M.medir(tmp / "a.mp4", 1.0, ocr=False, cabeza=False)
e = r["eventos"][0] if r["eventos"] else {}
chk("A: detecta 1 evento", len(r["eventos"]) == 1, str(r["eventos"])[:200])
chk("A: escala maxima 1,10 +-0,01", abs(e.get("S_a", 0) - 1.10) <= 0.01, f"S_a={e.get('S_a')}")
chk("A: cuadros 0->8 +-1", e.get("cuadro_ini") in (0, 1) and abs(e.get("cuadro_fin", 99) - 8) <= 1, f"{e.get('cuadro_ini')}->{e.get('cuadro_fin')}")
chk("A: lineal progresivo", e.get("curva") == "lineal" and e.get("tipo") in ("progresivo", "rapido"), f"{e.get('curva')} {e.get('tipo')}")
pf = e.get("punto_fijo") or [9, 9]
chk("A: punto fijo (0,30; 0,40) +-0,03", abs(pf[0] - C[0]) <= 0.03 and abs(pf[1] - C[1]) <= 0.03, str(pf))
chk("A: se queda", "SE QUEDA" in e.get("despues", ""), e.get("despues", ""))
# B: punch seco
esc = [1.0] * 5 + [1.04, 1.08] + [1.08] * 15
escribir(render(esc, (0.5, 0.35), img), tmp / "b.mp4")
r = M.medir(tmp / "b.mp4", 1.0, ocr=False, cabeza=False)
e = r["eventos"][0] if r["eventos"] else {}
chk("B: punch seco 1,08 +-0,01", e.get("tipo") == "seco/punch" and abs(e.get("S_a", 0) / e.get("S_de", 1) - 1.08) <= 0.01, str(e)[:160])
# C: sube y vuelve (6 + 6)
esc = [1 + 0.13 * i / 6 for i in range(7)] + [1 + 0.13 * (6 - i) / 6 for i in range(1, 7)] + [1.0] * 14
escribir(render(esc, (0.6, 0.3), img), tmp / "c.mp4")
r = M.medir(tmp / "c.mp4", 1.0, ocr=False, cabeza=False)
ev = r["eventos"]
chk("C: dos eventos (sube y baja)", len(ev) == 2, str([(x['S_de'], x['S_a']) for x in ev]))
if len(ev) == 2:
    chk("C: pico 1,13 +-0,01", abs(ev[0]["S_a"] - 1.13) <= 0.01, str(ev[0]["S_a"]))
    chk("C: VUELVE", "VUELVE" in ev[0]["despues"], ev[0]["despues"])
# D: corte de plano al cuadro 20 (otra textura): la escala se reinicia
f1 = render([1 + 0.10 * min(i, 8) / 8 for i in range(20)], C, img)
f2 = render([1.0] * 10, C, textura(2))
escribir(f1 + f2, tmp / "d.mp4")
r = M.medir(tmp / "d.mp4", 1.0, ocr=False, cabeza=False)
chk("D: corte en el cuadro 20", r["cortes_cuadros"] == [20], str(r["cortes_cuadros"]))
chk("D: sin eventos fantasma tras el corte", all(x["plano"] == 0 for x in r["eventos"]), str([x["plano"] for x in r["eventos"]]))
sys.exit(1 if fallas else 0)
