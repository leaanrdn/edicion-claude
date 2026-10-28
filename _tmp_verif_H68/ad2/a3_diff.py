import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
c = np.load(D+"v_comp.npy").astype(np.float32); h = np.load(D+"v_hook.npy").astype(np.float32); b = np.load(D+"v_body.npy").astype(np.float32)
def mse(x, y): return float(np.mean((x-y)**2))
print("hook f130 vs comp f130: signed mean diff", (c[130]-h[130]).mean(), "mean c", c[130].mean(), "mean h", h[130].mean())
d = np.abs(c[130]-h[130])
print(" rows with diff (every 16):", [round(float(d[r:r+16].mean()),1) for r in range(0,192,16)])
print(" cols (every 12):", [round(float(d[:,r:r+12].mean()),1) for r in range(0,108,12)])
# body diff
for dd in (151,152,153,154):
    print("d",dd, [round(mse(c[i+dd], b[i]),1) for i in (50,300,700,1000,1300,1600,1690)])
j=300
dif = c[j+153]-b[j]
print("body f300 signed mean", dif.mean())
d = np.abs(dif)
print(" rows:", [round(float(d[r:r+16].mean()),1) for r in range(0,192,16)])
print(" cols:", [round(float(d[:,r:r+12].mean()),1) for r in range(0,108,12)])
# hook region 120 vs 121
print("hook f118..123 vs comp mse:", [round(mse(c[i],h[i]),1) for i in range(118,124)])
print("comp f118..124 mean luma", [round(float(c[i].mean()),1) for i in range(118,125)])
print("hook f118..124 mean luma", [round(float(h[i].mean()),1) for i in range(118,125)])
# comp frame luma timeline around 3.5..6s
print("comp luma 140..170", [round(float(c[i].mean()),0) for i in range(140,170)])
print("hook luma 140..153", [round(float(h[i].mean()),0) for i in range(140,154)])
print("body luma 0..14", [round(float(b[i].mean()),0) for i in range(0,14)])
