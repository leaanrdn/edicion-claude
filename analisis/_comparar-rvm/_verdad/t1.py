import sys, time, numpy as np, json
sys.path.insert(0, r"C:\Users\user\Downloads\EdicionClaude\scripts\componer")
import matte_matanyone as mm
import capa_objeto as co
from pathlib import Path
v = Path(r"C:\Users\user\Downloads\EdicionClaude\analisis\_comparar-rvm\capas-H4-D\tramo.mp4")
ini, fin = int(sys.argv[1]), int(sys.argv[2])
W, H, fps = mm.probe(v)
pw, ph = co.dims(W, H, 720)
fondo = mm.analizar(v, 0, pw, ph, False)[1]
n = fin - ini
# referencia cada cuadro (isnet, circular): objetos aceptados por cuadro
t0 = time.time()
det1 = co.detectar(v, ini, n, pw, ph, fondo)
ref = {i: det1[i][2] for i in det1}
print("detectar", time.time() - t0)
m0 = det1[0][2] if det1[0][2].any() else None
res = {}
for atras in (0, 6, 12, 18):
    t0 = time.time()
    T = co.seguir_objeto(v, ini, fin, m0, 720, fondo, True, det=det1, atras=atras)
    dt = time.time() - t0
    cov = []
    for i in sorted(ref):
        r = ref[i]
        if r.sum() > 300:
            cov.append((ini + i, round(float(((T[i] > 0) & r).sum() / r.sum()), 2)))
    pres = int(sum(T[i].any() for i in range(n)))
    v_ = [c for _, c in cov]
    print("atras", atras, "t", round(dt, 1), "cuadros_con_capa", pres, "n_ref", len(cov), "medio", round(float(np.mean(v_)), 3), "peor", min(v_), "<0.9:", sum(1 for c in v_ if c < 0.9), flush=True)
    print("  ", [c for c in cov if c[1] < 0.9], flush=True)
    res[atras] = T
np.save(r"C:\Users\user\AppData\Local\Temp\claude\c--Users-user-Downloads-EdicionClaude\d1a20820-8a8c-4fa9-a72e-d1564f26f7ba\scratchpad\T_h4d.npy", res[12])
