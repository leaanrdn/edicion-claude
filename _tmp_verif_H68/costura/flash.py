# -*- coding: utf-8 -*-
import numpy as np
O = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura"
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
for i in range(1, 7):
    lum = np.load(f"{O}/lum_ad{i}.npy")
    nh = NH[i]
    out = []
    for k in range(8, len(lum) - 8):
        med = np.median(np.concatenate([lum[k - 8:k - 2], lum[k + 3:k + 9]]))
        if lum[k] - med > 25:
            out.append(k)
    # agrupar
    rg = []
    for k in out:
        if rg and k - rg[-1][1] <= 3:
            rg[-1][1] = k
        else:
            rg.append([k, k])
    print(f"ad{i}: picos de brillo (+25 sobre el entorno) en cuadros {[(a, b, round(a / 30, 2), round(float(lum[a:b + 1].max()), 0)) for a, b in rg]}  (seam {nh}={nh / 30:.2f}s)")
    # caídas bruscas a negro
    dark = np.where(lum < 8)[0]
    print("   cuadros con luma < 8:", dark[:10].tolist(), "n=", len(dark))
