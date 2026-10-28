# -*- coding: utf-8 -*-
import numpy as np
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
frames = ns["frames"]; D = ns["D"]; BODY = ns["BODY"]
f = frames(BODY, 54, 96)
lum = f.mean(axis=(1, 2)); d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
def pr(a, b):
    print(" ".join(f"{k}:{lum[k]:.0f}:{d[k]:.1f}" for k in range(a, b)))
print("body inicio"); pr(0, 14)
print("body 62-72"); pr(62, 72)
print("body 1455-1465"); pr(1455, 1465)
print("body fin 1695-1706"); pr(1695, 1706)
# endcard: cuando arranca (cambio fuerte cerca de 50.9 s)
big = [(k + 1, round(d[k], 1)) for k in range(len(d)) if d[k] > 12 and k > 1400]
print("cortes tras 46 s:", big)
for h in range(6):
    pass
print("len", len(f))
