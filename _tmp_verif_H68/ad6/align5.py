import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
c = np.load(D+"comp_gray709.npy").astype(np.float32)
q = np.load(D+"cuer_gray709.npy").astype(np.float32)
for i in (1280, 1286, 1300, 1320, 1336, 1340):
    d = c[223+i]-q[i]
    ad = np.abs(d)
    ys, xs = np.where(ad>40)
    print(i, "lum comp", round(float(c[223+i].mean()),1), "lum q", round(float(q[i].mean()),1), "pix>40:", len(ys), "bbox y", (ys.min(), ys.max()) if len(ys) else None, "x", (xs.min(), xs.max()) if len(xs) else None, "signo medio", round(float(d[ad>40].mean()),1) if len(ys) else None)
