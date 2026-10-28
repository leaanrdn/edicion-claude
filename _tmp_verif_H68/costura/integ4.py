# -*- coding: utf-8 -*-
import sys, json, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
audio = ns["audio"]; D = ns["D"]; BODY = ns["BODY"]; SR = ns["SR"]
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
ab = audio(BODY)
i = int(sys.argv[1])
comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
ac = audio(comp)
off = int(round(NH[i] / 30 * SR))
W = SR
out = []
for tt in range(1, 50, 3):
    s = tt * SR
    r = ab[s:s + W]
    best = (-1, 0)
    for sh in range(-1600, 1601, 2):
        q = off + s + sh
        c = ac[q:q + W]
        cc = np.dot(r, c) / (np.sqrt(np.dot(r, r) * np.dot(c, c)) + 1e-12)
        if cc > best[0]:
            best = (cc, sh)
    out.append((tt, round(best[0], 2), round(best[1] / SR * 1000, 1)))
print("ad", i, "(t_cuerpo, corr, desfase ms):", out)
