import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
for k in ("comp", "h67"):
    c = np.load(D+f"v_{k}.npy").astype(np.float32)
    lum = c.reshape(len(c), -1).mean(1)
    d = [round(float(np.mean(np.abs(c[i]-c[i-1]))),1) for i in range(1, 10)]
    print(k, "luma f0..9", [round(float(x)) for x in lum[:10]], "diffs", d)
c = np.load(D+"v_comp.npy").astype(np.float32)
print("comp luma f0, f6, f10 mean:", c[0].mean(), c[6].mean(), c[10].mean(), " f0 vs f10 mse", float(np.mean((c[0]-c[10])**2)))
# cut at 2.43 and 4.0 in the hook
d = [(i, round(float(np.mean(np.abs(c[i]-c[i-1]))),1)) for i in range(68, 78)]
print("hook around 2.43:", d)
