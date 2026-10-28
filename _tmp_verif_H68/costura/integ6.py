# -*- coding: utf-8 -*-
import sys, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
frames = ns["frames"]; D = ns["D"]; BODY = ns["BODY"]
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
fb = frames(BODY, 108, 192)
for i in range(1, 7):
    comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    fc = frames(comp, 108, 192)
    nh = NH[i]
    a = fc[nh:nh + len(fb)]
    d = np.abs((a - a.mean(axis=(1, 2), keepdims=True)) - (fb - fb.mean(axis=(1, 2), keepdims=True))).mean(axis=(1, 2))
    bad = np.where(d > 2.5)[0]
    # rangos
    rg = []
    for k in bad:
        if rg and k - rg[-1][1] <= 2:
            rg[-1][1] = int(k)
        else:
            rg.append([int(k), int(k)])
    print(f"ad{i}: rangos con dif>2.5: {[(a, b, round(a / 30, 2), round(b / 30, 2), round(float(d[a:b + 1].max()), 1)) for a, b in rg]}")
    # en el fin: ultimos 12 cuadros del completo vs body
    print("   fin: cuadros comp", len(fc), "body", len(fb), "dif ultimos 5:", [round(float(x), 1) for x in d[-5:]])
