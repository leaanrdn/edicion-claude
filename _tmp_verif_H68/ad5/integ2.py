import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".gray",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c, h, b = lv("comp"), lv("hook"), lv("body")
def mad(x,y): return float(np.abs(x-y).mean())
def corr(x,y):
    x=x.ravel()-x.mean(); y=y.ravel()-y.mean()
    return float((x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()+1e-9))
for sh in (-2,-1,0,1,2):
    idx=np.linspace(10,1690,10).astype(int)
    print("shift",sh,"mad",np.mean([mad(c[224+i+sh],b[i]) for i in idx]),"corr",np.mean([corr(c[224+i+sh],b[i]) for i in idx]))
idx=np.linspace(0,1706,10).astype(int)
print("luma comp vs body", [(round(float(c[224+i].mean()),1),round(float(b[i].mean()),1)) for i in idx])
# where does mad concentrate (spatial)
i=800
d=np.abs(c[224+i]-b[i]); print("rows mad by 8 bands", [round(float(d[r*24:(r+1)*24].mean()),1) for r in range(8)])
print("cols", [round(float(d[:,r*27:(r+1)*27].mean()),1) for r in range(4)])
# hook last frames
print("hook vs comp last 10 frames mad", [round(mad(c[i],h[i]),1) for i in range(214,224)])
# comp frames 214..232 luma
print("comp luma 214..232", [round(float(c[i].mean()),1) for i in range(214,234)])
print("hook luma 214..223", [round(float(h[i].mean()),1) for i in range(214,224)])
print("body luma 0..9", [round(float(b[i].mean()),1) for i in range(0,10)])
# comp frame t vs hook mad all
dh=[mad(c[i],h[i]) for i in range(224)]
print("hook mad >3 count", sum(d>3 for d in dh), "frames", [i for i,d in enumerate(dh) if d>3][:5], "...")
