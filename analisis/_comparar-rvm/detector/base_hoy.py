"""BASE: el detector de hoy (isnet+pose+acepta) en TODOS los cuadros (verdad densa del sistema) y su costo por llamada."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *

res = {}
for k in CLIPS:
    fr, al, fo = frames(CLIPS[k][0]), rvm_alfa(k), fondo(k)
    hay, pct, ts = [], [], []
    for n in range(len(fr)):
        h = al[n] > 127
        sync(); t = time.perf_counter()
        a, p, _ = detector_hoy(fr[n], h, fo)
        sync(); ts.append(time.perf_counter() - t)
        hay.append(bool(a)); pct.append(round(float(p), 2))
    pos = [i for i, x in enumerate(hay) if x]
    pos6 = [i for i in pos if i % 6 == 0]
    res[k] = dict(n=len(fr), hay=hay, pct=pct, ms_llamada=1000 * float(np.mean(ts[2:])),
                  densa=(pos[0], pos[-1], len(pos)) if pos else None, paso6=(pos6[0], pos6[-1], len(pos6)) if pos6 else None)
    print(k, "n", len(fr), "ms/llamada", round(res[k]["ms_llamada"], 1), "densa(1ro,ultimo,#)", res[k]["densa"], "cada6", res[k]["paso6"], flush=True)
json.dump(res, open(os.path.join(CACHE, "hoy.json"), "w"))
