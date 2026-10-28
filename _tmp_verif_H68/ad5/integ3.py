import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".gray",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c, b, h = lv("h67"), lv("b67"), lv("h67h")
def mad(x,y): return float(np.abs(x-y).mean())
print(len(c), len(b), len(h))
best=None
for off in range(len(h)-10,len(h)+10):
    n=min(len(b),len(c)-off)
    idx=np.linspace(0,n-1,10).astype(int)
    m=np.mean([mad(c[off+i],b[i]) for i in idx])
    if best is None or m<best[0]: best=(m,off)
print("H67 best off", best, best[1]/30)
off=best[1]
idx=np.linspace(0,len(c)-off-1,10).astype(int)
print("H67 body vs comp mad", [round(mad(c[off+i],b[i]),2) for i in idx])
print("luma", [(round(float(c[off+i].mean()),1),round(float(b[i].mean()),1)) for i in idx])
print("H67 hook mad all", np.mean([mad(c[i],h[i]) for i in range(len(h))]))
