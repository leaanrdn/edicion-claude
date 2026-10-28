import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
c = np.load(D+"comp_gray.npy").astype(np.float32)
h = np.load(D+"hook_gray.npy").astype(np.float32)
q = np.load(D+"cuer_gray.npy").astype(np.float32)
def mse(a, b): return float(((a-b)**2).mean())
# for comp frames 200..260 find best cuerpo frame and best hook frame
for i in list(range(214, 240)):
    mh = [mse(c[i], h[j]) for j in range(max(0,len(h)-12), len(h))]
    jh = int(np.argmin(mh))+max(0,len(h)-12)
    mq = [mse(c[i], q[j]) for j in range(0, 40)]
    jq = int(np.argmin(mq))
    print(i, round(i/30,3), "hook best", jh, round(min(mh),1), "| cuerpo best", jq, round(min(mq),1), "| lum", round(float(c[i].mean()),1))
# overall: for sample comp frames in cuerpo, best offset
print("---")
for i in [300, 600, 900, 1200, 1500, 1800, 1900, 1925]:
    ms = [(mse(c[i], q[j]), j) for j in range(max(0, i-230), min(len(q), i-215))]
    m, j = min(ms)
    print(i, "best q idx", j, "off", i-j, round(m,1))
