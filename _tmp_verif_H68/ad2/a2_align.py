import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
c = np.load(D+"v_comp.npy").astype(np.float32); h = np.load(D+"v_hook.npy").astype(np.float32); b = np.load(D+"v_body.npy").astype(np.float32)
def mse(x, y): return float(np.mean((x-y)**2))
# hook vs comp offset 0
m = [mse(c[i], h[i]) for i in range(len(h))]
print("hook vs comp frame-by-frame MSE: first bad frames")
for i,v in enumerate(m):
    if v > 4: print(" hook f", i, "t=%.3f"%(i/30), "mse %.1f"%v)
print(" max mse hook region", max(m), "mean", np.mean(m))
# body offset search: comp frame j matches body frame i = j - d
best = {}
for i in [0, 5, 100, 400, 800, 1200, 1500, 1650]:
    ms = [mse(c[j], b[i]) for j in range(len(c))]
    j = int(np.argmin(ms)); best[i] = (j, min(ms))
    print("body f", i, "-> comp f", j, "d=", j-i, "mse %.2f"%min(ms))
# for each comp frame, d candidate: determine the d, then mse for all body frames
ds = [v[0]-k for k,v in best.items()]
d = int(np.median(ds)); print("d =", d)
mm = []
for i in range(len(b)):
    j = i + d
    if j < len(c): mm.append(mse(c[j], b[i]))
mm = np.array(mm)
print("body vs comp offset d: n=%d mean mse %.2f max %.2f" % (len(mm), mm.mean(), mm.max()))
bad = np.where(mm > 4)[0]
print("body frames with mse>4:", len(bad), bad[:40], bad[-40:])
print("comp frames count", len(c), " body end in comp frame", len(b)+d, "of", len(c))
# which body frames are missing at start/end
for i in range(0, 12): print(" body f%d -> comp f%d mse %.2f"%(i, i+d, mm[i]))
for i in range(len(mm)-14, len(mm)): print(" body f%d -> comp f%d mse %.2f"%(i, i+d, mm[i]))
# comp frames between hook end and body start
print("hook len frames", len(h), "body starts in comp at f", d, "t=%.3f"%(d/30))
for j in range(len(h)-6, d+4): print(" comp f%d t=%.3f  mse_hookLast %.1f  mse_bodyFirst %.1f" % (j, j/30, mse(c[j], h[-1]), mse(c[j], b[0])))
