import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c=lv("compY")
L=c.reshape(len(c),-1).mean(axis=1)
n=len(L)
med=np.array([np.median(L[max(0,i-20):i+21]) for i in range(n)])
hi=np.where(L-med>25)[0]
def groups(ix):
    g=[];s=p=None
    for i in ix:
        if s is None: s=p=i
        elif i<=p+2: p=i
        else: g.append((s,p)); s=p=i
    if s is not None: g.append((s,p))
    return g
print("COMP frames with luma > local median +25:",[(s,p,"%.2f-%.2fs"%(s/30,(p+1)/30),"peak %.0f vs med %.0f"%(L[s:p+1].max(),med[s:p+1].mean())) for s,p in groups(hi)])
# also high-luma frames (white flashes) near-white
print("max luma frame",int(L.argmax()),round(float(L.max()),1))
# H67 union reference
try:
    D2=D
    h=np.fromfile(D+"h67.gray",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
    Lh=h.reshape(len(h),-1).mean(axis=1); mh=np.array([np.median(Lh[max(0,i-20):i+21]) for i in range(len(Lh))])
    print("H67 comp luz:",[(s,p,"%.2f-%.2fs"%(s/30,(p+1)/30)) for s,p in groups(np.where(Lh-mh>25)[0])])
except Exception as e: print(e)
