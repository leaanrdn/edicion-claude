"""G8: busca la caja mayor de «NO» que entra en las 4 zonas alrededor de la cabeza con >= VIS visible (min en su vida) usando la alfa real.
Uso: python g8_search.py [VIS=0.62]. Escribe g8_layout.json (cap, centros)."""
import sys, os, json, itertools
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eventual_lote1 import fnt, mk, INTER, BLANCO, f_
from prof_lib import read_frames, W, H
FAB = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
AL = FAB + '_work/g8_tramo_alfa.mp4/g8_tramo_alfa.mp4'
VIS = float(sys.argv[1]) if len(sys.argv) > 1 else 0.62
S = 4                                   # reduccion
OFF = 24                                # cuadro del render donde empieza la alfa (4.4 - 3.6)
al = []
for a in read_frames(AL, 0, 3.8, gray=True):
    al.append(cv2.resize(a, (W // S, H // S), interpolation=cv2.INTER_AREA) > 128)
al = np.array(al)                       # (115, 480, 270)
s0 = 3.6
ts = [4.60, 5.54, 6.56, 7.78]
start = [f_(t, s0) - 1 for t in ts]
end = f_(7.94, s0) + 1
life = [(a - OFF, end - OFF) for a in start]
pers = [al[a:b].astype(np.float32) for a, b in life]    # por NO: (frames, 480, 270)


def mask_no(cap):
    num = mk('NO', fnt(INTER, int(round(cap / 0.727)), [14, 800]), BLANCO, shadow=None)
    a = np.asarray(num)[..., 3] > 128
    ys, xs = np.nonzero(a)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return a


def vis_at(k, m, x0, y0):
    """fraccion visible (min sobre su vida) del NO k con tinta m (full res) con esquina sup-izq (x0,y0)."""
    h, w = m.shape
    ms = cv2.resize(m.astype(np.float32), (max(1, w // S), max(1, h // S)), interpolation=cv2.INTER_AREA) > 0.5
    xs, ys = x0 // S, y0 // S
    if xs < 0 or ys < 0 or xs + ms.shape[1] > W // S or ys + ms.shape[0] > H // S:
        return 0.0, None
    reg = pers[k][:, ys:ys + ms.shape[0], xs:xs + ms.shape[1]]
    tot = ms.sum()
    vis = ((1 - reg) * ms[None]).sum((1, 2)) / tot
    return float(vis.min()), float(vis.mean())


if __name__ == '__main__':
    out = {}
    for cap in range(380, 200, -10):
        m = mask_no(cap)
        h, w = m.shape
        # zonas: 0 arriba-der (x1 pegado a 1074), 1 izq a la altura del pelo/frente (x0=6), 2 der a la altura de la cara (x1=1074), 3 arriba-izq (x0=6)
        best = {}
        # geometria de la ref (relativa a la cabeza: pelo y~449, cara 333-759): #1 arriba-der sobre el pelo, #2 izq a altura de frente/ojos,
        # #3 der a altura de mejilla/mentón, #4 arriba-izq (el 4.º hueco). cy = centro vertical de la tinta.
        cand = {0: [(1074 - w, y) for y in range(0, 449 - h + 40, 8)],
                1: [(6, cy - h // 2) for cy in range(520, 700, 8)],
                2: [(1074 - w, cy - h // 2) for cy in range(780, 1000, 8)],
                3: [(6, y) for y in range(0, 449 - h + 40, 8)]}
        ok = {}
        for k in range(4):
            ok[k] = []
            for (x0, y0) in cand[k]:
                v = vis_at(k, m, x0, y0)
                if v[0] >= VIS:
                    ok[k].append((x0, y0, v[0]))
        n_ok = [len(ok[k]) for k in range(4)]
        sel = None
        if all(n_ok):
            # combinacion sin choque (gap 24) maximizando la visibilidad minima; zonas 0 y 3 son las que chocan
            for c in itertools.product(*[ok[k][::2] for k in range(4)]):
                boxes = [(c[k][0], c[k][1], c[k][0] + w, c[k][1] + h) for k in range(4)]
                good = True
                for i in range(4):
                    for j in range(i):
                        a, b = boxes[i], boxes[j]
                        if not (a[2] + 24 <= b[0] or b[2] + 24 <= a[0] or a[3] + 24 <= b[1] or b[3] + 24 <= a[1]):
                            good = False
                            break
                    if not good:
                        break
                if good:
                    sc = min(x[2] for x in c)
                    if sel is None or sc > sel[0]:
                        sel = (sc, c)
        print('cap', cap, 'tinta', w, 'x', h, 'candidatos por zona', n_ok, '->', 'OK vis_min %.2f' % sel[0] if sel else 'no entra')
        if sel:
            out = {'cap': cap, 'w': w, 'h': h, 'zonas': [(int(x), int(y), round(v, 2)) for x, y, v in sel[1]]}
            break
    json.dump(out, open(FAB + '_work/g8_layout.json', 'w'))
    print(out)
