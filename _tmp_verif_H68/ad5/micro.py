import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
b=lv("bodyY")
def show(rng):
    fr=list(rng)
    print("pairwise mad matrix frames",fr)
    for i in fr: print(" %d:"%i," ".join("%5.1f"%np.abs(b[i]-b[j]).mean() for j in fr), "luma %.1f"%b[i].mean())
show(range(64,71))
show(range(1456,1464))
# also bottom band / top band changes between 1459 and 1461
for a,c in ((1459,1460),(1460,1461),(66,67),(67,68)):
    d=np.abs(b[a]-b[c]); print("frames",a,c,"mad rows(8 bands)",[round(float(d[r*24:(r+1)*24].mean()),1) for r in range(8)])
