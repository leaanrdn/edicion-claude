# -*- coding: utf-8 -*-
import json, numpy as np, re
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
O = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura"
W = {}
for i in range(1, 7):
    d = json.load(open(f"{O}/words_ad{i}.json", encoding="utf-8"))
    s = NH[i] / 30
    W[i] = [(re.sub(r"\W", "", w.lower()), t0 - s, t1 - s) for w, t0, t1 in d["words"] if t0 >= s - 0.05 and t0 < s + 52]
    # cortar hasta 'hoy'
    idx = [k for k, w in enumerate(W[i]) if w[0] == "hoy"]
    W[i] = W[i][: idx[-1] + 1] if idx else W[i]
for i in range(1, 7):
    a = W[i]
    n = len(a)
    ref = W[2]
    m = min(n, len(ref))
    same = sum(1 for k in range(m) if a[k][0] == ref[k][0])
    dt = [a[k][1] - ref[k][1] for k in range(m) if a[k][0] == ref[k][0]]
    print(f"ad{i}: palabras del cuerpo {n} (ref ad2 {len(ref)}), coinciden en posición {same}; desfase de inicio de palabra vs ad2: med {np.median(dt):.2f} min {min(dt):.2f} max {max(dt):.2f}; fin 'hoy' a {a[-1][2]:.2f} s del cuerpo; primeras: {[w[0] for w in a[:6]]}")
