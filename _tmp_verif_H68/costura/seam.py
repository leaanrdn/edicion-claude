# -*- coding: utf-8 -*-
import sys, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
frames = ns["frames"]; D = ns["D"]
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
for i in range(1, 7):
    comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    f = frames(comp, 54, 96)
    nh = NH[i]
    lum = f.mean(axis=(1, 2))
    d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))  # d[k] = f[k+1]-f[k]
    print(f"== ad{i} seam cuadro {nh} (t={nh/30:.3f})")
    print("  k:lum:dif->sig  " + " ".join(f"{k}:{lum[k]:.0f}:{d[k]:.1f}" for k in range(nh - 7, nh + 9)))
    # intrusos en todo el video: cuadro k tal que d[k-1] y d[k] altos y |f[k+1]-f[k-1]| bajo
    intr = []
    for k in range(1, len(f) - 1):
        d2 = np.abs(f[k + 1] - f[k - 1]).mean()
        if d[k - 1] > 6 and d[k] > 6 and d2 < 0.4 * min(d[k - 1], d[k]):
            intr.append((k, round(float(d[k - 1]), 1), round(float(d[k]), 1), round(float(d2), 1)))
    print("  intrusos:", intr)
    # cortes duros (d>12) y distancia entre ellos
    cuts = [k + 1 for k in range(len(d)) if d[k] > 12]
    short = [(a, b, round((b - a) / 30, 2)) for a, b in zip(cuts, cuts[1:]) if (b - a) < 9]
    print("  cortes>12:", len(cuts), " planos <0.3s:", short)
    print("  cortes cerca del seam:", [c for c in cuts if abs(c - nh) < 40])
    np.save(f"C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/lum_ad{i}.npy", lum)
