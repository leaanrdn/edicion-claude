import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c, b = lv("compY"), lv("bodyY")
off=224
# per-frame mean signed diff and mad; find frames with |mean diff|>6 or mad>8
md=np.array([c[off+i].mean()-b[i].mean() for i in range(len(b))])
mad=np.array([np.abs(c[off+i]-b[i]).mean() for i in range(len(b))])
print("md mean",md.mean(),"std",md.std())
big=np.where(mad>7)[0]
print("frames mad>7:",len(big))
# group
def groups(ix):
    g=[];s=p=None
    for i in ix:
        if s is None: s=p=i
        elif i==p+1: p=i
        else: g.append((s,p)); s=p=i
    if s is not None: g.append((s,p))
    return g
for s,p in groups(big): print("  frames",s,p,"t %.2f-%.2f"%(s/30,p/30),"max mad %.1f"%mad[s:p+1].max(),"mean signed diff %.1f"%md[s:p+1].mean())
# distribution of mad
print("mad percentiles 5/50/95/99", np.percentile(mad,[5,50,95,99]))
# is darker diff correlated with frame brightness?
bm=np.array([b[i].mean() for i in range(len(b))])
print("corr(md, body mean)", np.corrcoef(md,bm)[0,1])
