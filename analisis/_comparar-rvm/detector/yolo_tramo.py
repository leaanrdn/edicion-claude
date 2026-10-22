"""Regla de disparo de YOLO -> PRIMER tramo con producto (entrada, salida, caja de arranque) sobre un yolo_<variante>.pkl.
Mirada cada PASO cuadros (1 o 3); acierto = clase de interes (botella/vaso/celular/jarron), conf>=THR, caja que solapa >=15 % con la persona (alfa RVM);
tramo = primera racha de aciertos con huecos <= UNIR (15 cuadros) y >= MIN_ACIERTOS aciertos. Salida: entrada = 1.er acierto, salida = ultimo, caja = la del acierto de mayor conf en los 3 primeros.
uso: python yolo_tramo.py <variante> [thr=0.25] [paso=3] [min_aciertos=2]"""
import sys, os, pickle, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *

OK = {39, 41, 67, 75}
UNIR = 15


def aciertos(R, k, al, thr, paso, off=0):
    out = []
    for n in range(off, len(R[k]["det"]), paso):
        mejor = None
        for c, s, x0, y0, x1, y1 in R[k]["det"][n]:
            if c in OK and s >= thr:
                xa, ya, xb, yb = [max(0, int(round(v))) for v in (x0, y0, x1, y1)]
                xb, yb = min(PW, xb), min(PH, yb)
                if xb > xa and yb > ya and (al[n][ya:yb, xa:xb] > 127).mean() >= 0.15 and (mejor is None or s > mejor[0]):
                    mejor = (s, [x0, y0, x1, y1])
        if mejor:
            out.append((n, mejor[0], mejor[1]))
    return out


def tramo(ac, min_ac=2):
    """primera racha (huecos <= UNIR) con >= min_ac aciertos -> (entrada, salida, caja) o None"""
    run = []
    for a in ac:
        if run and a[0] - run[-1][0] > UNIR:
            if len(run) >= min_ac:
                break
            run = []
        run.append(a)
    if len(run) < min_ac:
        return None
    b = max(run[:3], key=lambda r: r[1])
    return run[0][0], run[-1][0], [int(v) for v in b[2]]


if __name__ == "__main__":
    var = sys.argv[1]
    thr = float(sys.argv[2]) if len(sys.argv) > 2 else 0.25
    paso = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    mina = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    R = pickle.load(open(os.path.join(CACHE, f"yolo_{var}.pkl"), "rb"))
    print(f"== {var} thr {thr} paso {paso} min_aciertos {mina}: ms/cuadro mirado {np.mean([np.mean(R[k]['ms']) for k in R]):.1f}")
    for k in CLIPS:
        al = rvm_alfa(k)
        ac = aciertos(R, k, al, thr, paso)
        t = tramo(ac, mina)
        print(f"  {k:6s} aciertos {len(ac):3d}  tramo: {t}")
