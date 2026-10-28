# -*- coding: utf-8 -*-
import sys, numpy as np
sys.argv = [sys.argv[0]] + sys.argv[1:]
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura")
import importlib.util
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
frames = ns["frames"]; D = ns["D"]; BODY = ns["BODY"]
i = int(sys.argv[1])
comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
hook = f"{D}/FOUNDER/FOUNDER-H68-R1-REVERTIR/ad{i}/edit/final_sinmusica.mp4"
fc, fb, fh = frames(comp), frames(BODY), frames(hook)
nh = len(fh)
# para cada cuadro del cuerpo, mejor cuadro del completo en +-8 de nh+k
sh = []
mn = []
for k in range(len(fb)):
    best = (1e9, 0)
    for o in range(-8, 9):
        j = nh + k + o
        if 0 <= j < len(fc):
            d = np.abs(fc[j] - fb[k]).mean()
            if d < best[0]:
                best = (d, o)
    mn.append(best[0]); sh.append(best[1])
mn = np.array(mn); sh = np.array(sh)
print("ad", i, "cuerpo min-MAD med", mn.mean(), "max", mn.max(), "cuadros con minMAD>3:", [int(x) for x in np.where(mn > 3)[0]][:40])
print("shift distribucion", {int(s): int((sh == s).sum()) for s in np.unique(sh)})
# primeros 12 cuadros
print("primeros 12 (k, minMAD, shift):", [(k, round(mn[k], 1), int(sh[k])) for k in range(12)])
print("ultimos 12:", [(k, round(mn[k], 1), int(sh[k])) for k in range(len(fb) - 12, len(fb))])
# hook
nh2 = nh
mh = np.array([min(np.abs(fc[j + o] - fh[j]).mean() for o in range(-8, 9) if 0 <= j + o < len(fc)) for j in range(nh)])
print("hook min-MAD med", mh.mean(), ">3:", [int(x) for x in np.where(mh > 3)[0]][:40])
print("ultimos 8 hook:", [(j, round(mh[j], 1)) for j in range(nh - 8, nh)])
