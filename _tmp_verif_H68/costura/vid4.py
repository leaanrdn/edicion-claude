# -*- coding: utf-8 -*-
import sys, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
frames = ns["frames"]; D = ns["D"]
comp = f"{D}/FINAL CLAUDE/FOUNDER-H67-R1-SILENCIO/FOUNDER-H67-R1-SILENCIO-ad1-completo.mp4"
body = f"{D}/FINAL CLAUDE/FOUNDER-CUERPO-H67-SI-ad1.mp4"
fc, fb = frames(comp, 108, 192), frames(body, 108, 192)
print(len(fc), len(fb))
b = fb[300:900]
best = None
for o in range(100, len(fc) - len(fb) + 400):
    if o + 900 > len(fc): break
    a = fc[o + 300:o + 900]
    dd = np.abs((a - a.mean()) - (b - b.mean())).mean()
    if best is None or dd < best[0]: best = (dd, o)
print("offset", best)
o = best[1]
a = fc[o + 300:o + 900]
print("sesgo H67 (comp-body)", (a - b).mean(), "MAD", np.abs(a - b).mean())
