import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c=lv("compY"); n=len(c)
ec=c[1800]  # endcard frame, comp 60.0s
d=np.array([np.abs(c[i]-ec).mean() for i in range(1751)])
print("endcard frame vs all earlier frames (0..1750): min mad %.1f at frame %d (%.2fs); frames with mad<8: %d"%(d.min(),d.argmin(),d.argmin()/30,(d<8).sum()))
# endcard internal stability: frames 1751..1930 vs 1800
e=np.array([np.abs(c[i]-ec).mean() for i in range(1751,n)])
print("endcard frames 1751..%d vs frame 1800: max mad %.2f mean %.2f"%(n-1,e.max(),e.mean()))
print("last-frame luma",float(c[-1].mean()),"first endcard frame luma",float(c[1751].mean()),"frame before",float(c[1750].mean()))
# fade at the end of video? luma tail
print("luma last 10 frames",[round(float(c[i].mean()),1) for i in range(n-10,n)])
# any dark/black frames in whole video
L=c.reshape(n,-1).mean(axis=1)
print("min luma",float(L.min()),"at frame",int(L.argmin()))
# freeze: consecutive identical frames outside endcard
same=[i for i in range(n-1) if np.abs(c[i]-c[i+1]).mean()<0.05]
def groups(ix):
    g=[];s=p=None
    for i in ix:
        if s is None: s=p=i
        elif i==p+1: p=i
        else: g.append((s,p)); s=p=i
    if s is not None: g.append((s,p))
    return g
print("near-identical consecutive frame runs (mad<0.05):",[(s,p+1,"%.2f-%.2fs"%(s/30,(p+1)/30)) for s,p in groups(same) if p-s+1>=3])
