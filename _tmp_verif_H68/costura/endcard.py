# -*- coding: utf-8 -*-
import numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
frames = ns["frames"]; D = ns["D"]
E = "C:/Users/user/Downloads/R68/ad7/animar_endcard_20261004005542.mp4"
fe = frames(E, 54, 96)
print("endcard fuente cuadros a 30 fps:", len(fe))
def norm(x):
    return x - x.mean(axis=(1, 2), keepdims=True)
for i in range(1, 7):
    comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    fc = frames(comp, 54, 96)
    n = len(fc)
    best = None
    for o in range(-8, 9):
        s = n - 180 + o
        seg = fc[s:s + len(fe)]
        if len(seg) < len(fe):
            # completo termina antes: compara lo que hay
            m = len(seg)
            d = np.abs(norm(seg) - norm(fe[:m])).mean(axis=(1, 2))
        else:
            d = np.abs(norm(seg) - norm(fe)).mean(axis=(1, 2))
        sc = d.mean()
        if best is None or sc < best[0]:
            best = (sc, o, d, len(seg))
    sc, o, d, m = best
    # ultimo cuadro de la fuente en el completo?
    lastfe = fe[-1]
    dl = [round(float(np.abs(norm(fc[k:k + 1]) - norm(lastfe[None])).mean()), 2) for k in range(n - 4, n)]
    print(f"ad{i}: mejor offset del inicio del endcard = cuadro {n - 180 + o} (esperado {n - 180}), cuadros fuente comparados {m}/{len(fe)}, MAD medio {sc:.2f}, max {d.max():.2f}; cuadros del completo desde el endcard {n - (n - 180 + o)}; dif ultimos 4 cuadros del completo vs ultimo cuadro fuente {dl}")
