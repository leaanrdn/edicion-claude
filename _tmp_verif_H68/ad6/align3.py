import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
c = np.load(D+"comp_gray.npy").astype(np.float32)
q = np.load(D+"cuer_gray.npy").astype(np.float32)
def mse(a, b): return float(((a-b)**2).mean())
# difference nature at comp 600 vs q 377
d = c[600]-q[377]
print("mean diff", d.mean(), "std", d.std())
rows = d.mean(axis=1)
print("row mean diff by 12 bands", [round(float(x),1) for x in np.array_split(rows,12) and [b.mean() for b in np.array_split(rows,12)]])
cols = [b.mean() for b in np.array_split(d.mean(axis=0),9)]
print("col bands", [round(float(x),1) for x in cols])
# lum comp vs q
print("lum comp", c[600].mean(), "lum q", q[377].mean())
# tail alignment: for comp frames 1780..1929 print best q idx
for i in range(1780, 1930, 5):
    ms = [(mse(c[i], q[j]), j) for j in range(max(0, i-235), min(len(q), i-205))]
    m, j = min(ms)
    print(i, round(i/30,3), "q", j, "off", i-j, round(m,1), "lum", round(float(c[i].mean()),1))
