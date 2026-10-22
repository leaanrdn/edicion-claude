"""Evalua un yolo_<variante>.pkl: disparo = deteccion de clase de interes con conf>=thr cuya caja se SOLAPA con la persona (alfa RVM dilatada).
uso: python analiza_yolo.py <variante> [clases_ok_csv]  (clases COCO ids; por defecto 39,41,67,75; World: todas)"""
import sys, os, pickle, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
from scipy import ndimage

var = sys.argv[1]
ok = set(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 else None
R = pickle.load(open(os.path.join(CACHE, f"yolo_{var}.pkl"), "rb"))
hoy = json.load(open(os.path.join(CACHE, "hoy.json")))
GEM = (24, 105)  # Gemini: frasco visible en 24..105 (12 y 120 sin frasco)


def solape(al, q):
    x0, y0, x1, y1 = [int(round(v)) for v in q]
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(PW, x1), min(PH, y1)
    if x1 <= x0 or y1 <= y0:
        return 0.0
    return float((al[y0:y1, x0:x1] > 127).mean())


def disparos(k, thr, minsol=0.15, paso=1):
    al = rvm_alfa(k)
    hit = []
    for n, dets in enumerate(R[k]["det"]):
        if n % paso:
            continue
        for c, s, *q in dets:
            if (ok is None or c in ok) and s >= thr and solape(al[n], q) >= minsol:
                hit.append(n)
                break
    return hit


print(f"== {var}: ms/cuadro medio", round(float(np.mean([np.mean(R[k]['ms']) for k in R])), 1))
for thr in (0.1, 0.2, 0.3, 0.5):
    for paso in (1, 3):
        fila = []
        for k in CLIPS:
            h = disparos(k, thr, paso=paso)
            # entrada = primer cuadro de la primera racha de >=2 disparos consecutivos (en cuadros mirados) ; salida = ultimo de la racha final
            fila.append(f"{k}:{len(h)}" + (f"[{h[0]}-{h[-1]}]" if h else ""))
        print(f" thr {thr} paso {paso}:", "  ".join(fila))
