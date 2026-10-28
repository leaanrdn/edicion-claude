import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c, h = lv("compY"), lv("hookY")
for i in (125,128,130,133,137,140,145,149,150,152):
    d=c[i]-h[i]
    ys,xs=np.where(np.abs(d)>25)
    print("f",i,"t %.2f"%(i/30),"mean signed %.2f"%d.mean(),"n>25:",len(ys), ("bbox y %d-%d x %d-%d"%(ys.min(),ys.max(),xs.min(),xs.max())) if len(ys) else "", "rows",[round(float(d[r*24:(r+1)*24].mean()),1) for r in range(8)])
# which region: signed diff mean in bbox
i=145
d=c[i]-h[i]; ys,xs=np.where(np.abs(d)>25)
print("signed mean within bbox", d[ys.min():ys.max()+1, xs.min():xs.max()+1].mean())
print("comp mean in bbox", c[i][ys.min():ys.max()+1, xs.min():xs.max()+1].mean(), "hook", h[i][ys.min():ys.max()+1, xs.min():xs.max()+1].mean())
