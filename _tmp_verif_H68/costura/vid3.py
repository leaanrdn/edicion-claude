# -*- coding: utf-8 -*-
import sys, numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
frames = ns["frames"]; D = ns["D"]; BODY = ns["BODY"]
i = int(sys.argv[1]); nh = int(sys.argv[2])
comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
fc, fb = frames(comp, 108, 192), frames(BODY, 108, 192)
a = fc[nh + 100:nh + 1600]; b = fb[100:1600]
d = a - b
print("sesgo medio (comp-body)", d.mean(), "MAD", np.abs(d).mean())
# regresión lineal a*b+c
A = np.vstack([b.ravel()[::7], np.ones(b.size)[::7]]).T
coef = np.linalg.lstsq(A, a.ravel()[::7], rcond=None)[0]
print("comp = %.4f*body + %.3f" % tuple(coef))
r = a - (coef[0] * b + coef[1])
print("MAD tras ajuste lineal", np.abs(r).mean(), "p99", np.percentile(np.abs(r), 99))
print("luma medio body", b.mean(), "comp", a.mean())
# por 100 cuadros
for k in range(0, 1500, 150):
    print(k, round(a[k:k+150].mean() - b[k:k+150].mean(), 2), round(np.abs(a[k:k+150]-b[k:k+150]).mean(), 2))
