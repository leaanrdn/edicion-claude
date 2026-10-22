"""Un destacado «detrás de la cabeza» da ROJO por 'la persona tapa X %': ¿es Alejo (real) o el objeto 3D del fondo
(rembg mide cualquier cosa saliente en el av_nosubs compuesto)? Corre `ugc_dinamico --verificar` con `tapado()`
envuelto: por cada llamada con t0 < --hasta, imprime el % con la silueta del CACHE (compuesto) y con la del MATTE
de la persona sola (edit/_compose/matte_orig.mp4|matte.mp4, crop y=360, cadencia del compose).
Uso: python scripts/verificar/tapado_real_vs_3d.py FOUNDER/FOUNDER-R2-LEJO ad5 [--hasta 1.0]"""
import sys, json
from pathlib import Path
import cv2, numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "presets"))
proj, pieza = sys.argv[1], sys.argv[2]
hasta = float(sys.argv[sys.argv.index("--hasta") + 1]) if "--hasta" in sys.argv else 1.0
import ugc_dinamico as U

base = EDIC.parent / proj / pieza / "edit" if not (EDIC / proj).exists() else EDIC / proj / pieza / "edit"
cadencia = json.loads((base / "compose.json").read_text(encoding="utf-8")).get("cadencia", 1.0)
mp = base / "_compose" / "matte_orig.mp4"
if not mp.exists(): mp = base / "_compose" / "matte.mp4"
cap = cv2.VideoCapture(str(mp)); fps = cap.get(cv2.CAP_PROP_FPS)
_cache = {}
def sil_real(t):
    k = int(round(t * cadencia * fps))
    if k in _cache: return _cache[k]
    cap.set(cv2.CAP_PROP_POS_FRAMES, k); ok, fr = cap.read()
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    full = np.zeros((1920, 1080), np.float32); full[360:360 + g.shape[0]] = (g > 128)
    m = cv2.resize(full, (U.SIL_W, U.SIL_H), interpolation=cv2.INTER_AREA) > 0.5
    _cache[k] = ["".join("1" if v else "0" for v in f) for f in m]
    return _cache[k]

orig = U.tapado
def envuelto(cajas, cab, t0, t1):
    r = orig(cajas, cab, t0, t1)
    if t0 < hasta:
        p = cab["paso_s"]; real = 0.0
        tot = sum(U._area(c) for c in cajas)
        for k in range(int(t0 / p), int(t1 / p) + 1):
            s = sil_real(k * p); cub = 0
            for c in cajas:
                for gy in range(max(0, int(c[1] // 40)), min(U.SIL_H, int(c[3] // 40) + 1)):
                    for gx in range(max(0, int(c[0] // 40)), min(U.SIL_W, int(c[2] // 40) + 1)):
                        if s[gy][gx] == "1":
                            cub += U._inter(c, (gx * 40, gy * 40, gx * 40 + 40, gy * 40 + 40))
            real = max(real, cub / max(1, tot))
        print(f"   [MEDIDA] t0={t0:.2f} t1={t1:.2f} cajas={[list(map(int, c)) for c in cajas]} compuesto={r:.0%} SOLO-ALEJO={real:.0%}")
    return r
U.tapado = envuelto
sys.argv = ["ugc_dinamico.py", proj, pieza, "--verificar"]
U.main()
