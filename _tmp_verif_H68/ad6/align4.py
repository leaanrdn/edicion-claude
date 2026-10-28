import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
c = np.load(D+"comp_gray709.npy").astype(np.float32)
q = np.load(D+"cuer_gray709.npy").astype(np.float32)
def mse(a, b): return float(((a-b)**2).mean())
m = np.array([mse(c[223+i], q[i]) for i in range(len(q))])
idx = np.where(m>60)[0]
idx = idx[idx>12]
print("frames cuerpo con mse>60 (excl. los 12 primeros):", len(idx))
# group contiguous
g=[];
for i in idx:
    if g and i-g[-1][-1]<=1: g[-1].append(i)
    else: g.append([i])
for x in g: print("cuerpo frames", x[0], "-", x[-1], "t_cuerpo", round(x[0]/30,3), "-", round((x[-1]+1)/30,3), "t_comp", round((x[0]+223)/30,3), "max mse", round(float(m[x].max()),0))
# for those frames, best match in cuerpo (any idx within +-30)
for x in g:
    for i in (x[0], x[len(x)//2], x[-1]):
        ms=[(mse(c[223+i], q[j]), j) for j in range(max(0,i-40), min(len(q), i+40))]
        mm, j = min(ms)
        print("  comp", 223+i, "best q", j, "(esperado", i, ") mse", round(mm,1))
