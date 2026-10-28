import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c, b, fs, ff = lv("compY"), lv("bodyY"), lv("fsY"), lv("ffY")
off=224
n=min(len(b),len(fs),len(ff))
print("n",len(b),len(fs),len(ff))
def md(a,bb): return np.array([np.abs(a[i]-bb[i]).mean() for i in range(n)])
m_cb = np.array([np.abs(c[off+i]-b[i]).mean() for i in range(n)])
m_cfs= np.array([np.abs(c[off+i]-fs[i]).mean() for i in range(n)])
m_cff= np.array([np.abs(c[off+i]-ff[i]).mean() for i in range(n)])
m_bfs= md(b,fs); m_bff=md(b,ff)
print("mean mad comp-body %.2f comp-flecha_sello %.2f comp-flecha %.2f body-flecha_sello %.2f body-flecha %.2f"%(m_cb.mean(),m_cfs.mean(),m_cff.mean(),m_bfs.mean(),m_bff.mean()))
# frames with big diff body vs flecha_sello (sello windows) and body vs flecha
def groups(ix):
    g=[];s=p=None
    for i in ix:
        if s is None: s=p=i
        elif i==p+1: p=i
        else: g.append((s,p)); s=p=i
    if s is not None: g.append((s,p))
    return g
for nm,m in (("body vs final_flecha",m_bff),("body vs flecha_sello",m_bfs),("comp vs flecha_sello",m_cfs),("comp vs body",m_cb)):
    ix=np.where(m>7)[0]
    print(nm,[(s,p,"%.2f-%.2fs"%(s/30,p/30)) for s,p in groups(ix)])
