# -*- coding: utf-8 -*-
import sys, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
frames = ns["frames"]; D = ns["D"]
BODY2 = "C:/Users/user/Downloads/FOUNDER-CUERPO-H68-DD-ad1.mp4"
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
fb = frames(BODY2, 108, 192)
for i in range(1, 7):
    comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    fc = frames(comp, 108, 192)
    nh = NH[i]
    a = fc[nh:nh + len(fb)]
    d = np.abs((a - a.mean(axis=(1, 2), keepdims=True)) - (fb - fb.mean(axis=(1, 2), keepdims=True))).mean(axis=(1, 2))
    bad = np.where(d > 1.8)[0]
    rg = []
    for k in bad:
        if rg and k - rg[-1][1] <= 2:
            rg[-1][1] = int(k)
        else:
            rg.append([int(k), int(k)])
    print(f"ad{i}: vs cuerpo CON sello/flecha (Downloads/): rangos con dif>1.8: {[(a_, b_, round(a_ / 30, 2), round(b_ / 30, 2), round(float(d[a_:b_ + 1].max()), 1)) for a_, b_ in rg]} | MAD med {d.mean():.2f} | ventana flecha 1477-1497 max {d[1477:1498].max():.2f} | ventana sello 1286-1336 max {d[1286:1337].max():.2f}")
