import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c, b = lv("compY"), lv("bodyY")
off=224
for i in (1280,1287,1295,1310,1330,1336,1340):
    d=c[off+i]-b[i]
    print("f",i,"t %.2f"%(i/30),"mean signed %.1f"%d.mean(),"by 8 row-bands",[round(float(d[r*24:(r+1)*24].mean()),1) for r in range(8)],"cols",[round(float(d[:,k*27:(k+1)*27].mean()),1) for k in range(4)])
# body luma over that window
print("body mean", [round(float(b[i].mean()),1) for i in range(1280,1345,5)])
print("comp mean", [round(float(c[off+i].mean()),1) for i in range(1280,1345,5)])
# body start window: signed diff first 12 frames with comp luma
print("comp first 14 frames after union mean", [round(float(c[off+i].mean()),1) for i in range(-3,12)])
print("body first 14", [round(float(b[i].mean()),1) for i in range(0,12)])
