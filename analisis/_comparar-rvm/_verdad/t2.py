import sys, time, numpy as np, pickle, os
sys.path.insert(0, r"C:\Users\user\Downloads\EdicionClaude\scripts\componer")
import matte_matanyone as mm
import capa_objeto as co
from pathlib import Path
S = r"C:\Users\user\AppData\Local\Temp\claude\c--Users-user-Downloads-EdicionClaude\d1a20820-8a8c-4fa9-a72e-d1564f26f7ba\scratchpad"
v = Path(r"C:\Users\user\Downloads\EdicionClaude\analisis\_comparar-rvm\capas-H4-D\tramo.mp4")
ini, fin = 9, 123
W, H, fps = mm.probe(v)
pw, ph = co.dims(W, H, 720)
cache = os.path.join(S, "det_h4d.pkl")
if os.path.exists(cache):
    fondo, det1 = pickle.load(open(cache, "rb"))
else:
    fondo = mm.analizar(v, 0, pw, ph, False)[1]
    det1 = co.detectar(v, ini, fin - ini, pw, ph, fondo)
    pickle.dump((fondo, det1), open(cache, "wb"))
m0 = det1[0][2] if det1[0][2].any() else None
t0 = time.time()
T = co.seguir_objeto_msam(v, ini, fin, m0, 720, fondo, True, det=det1)
dt = time.time() - t0
print("msam t", round(dt, 1), co.STATS_MSAM)
n = fin - ini
S2 = np.load(os.path.join(S, "T_h4d.npy")) > 0
Tb = T > 0
np.save(os.path.join(S, "T_msam_h4d.npy"), T)
print("cuadros con capa msam", int(Tb.reshape(n, -1).any(1).sum()), "sam2", int(S2.reshape(n, -1).any(1).sum()))
print("area% msam:", [round(100 * Tb[i].mean(), 1) for i in range(0, n, 4)])
print("area% sam2:", [round(100 * S2[i].mean(), 1) for i in range(0, n, 4)])
iou = [(Tb[i] & S2[i]).sum() / max((Tb[i] | S2[i]).sum(), 1) for i in range(n)]
print("iou msam/sam2 por 4:", [round(x, 2) for x in iou[::4]])
ref = {i: det1[i][2] for i in det1}
cov = []
for i in sorted(ref):
    r = ref[i]
    if r.sum() > 300:
        cov.append((ini + i, round(float((Tb[i] & r).sum() / r.sum()), 2)))
print("cov vs isnet-ref (circular):", cov)
