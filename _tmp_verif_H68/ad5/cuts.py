import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c, b, fs = lv("compY"), lv("bodyY"), lv("fsY")
off=224
def d1(x): return np.array([np.abs(x[i]-x[i+1]).mean() for i in range(len(x)-1)])
dc=d1(c[off:]); db=d1(b); dfs=d1(fs)
def cuts(d,th=14): return [i+1 for i in range(len(d)) if d[i]>th]
cc,cb,cf=cuts(dc),cuts(db),cuts(dfs)
print("body cuts (delivered):",cb)
print("body cuts (comp-224):  ",cc)
print("body cuts final_flecha_sello:",cf)
print("only in comp:",sorted(set(cc)-set(cb)),"only in body:",sorted(set(cb)-set(cc)))
for i in (66,67,68,1457,1458,1459,1460):
    print(" f",i,"mad comp %.1f body %.1f fs %.1f"%(dc[i] if i<len(dc) else -1, db[i], dfs[i]))
# frame sequence around comp 1683..1686 (body 1459-1462)
for i in range(1457,1465): print(" body f",i,"comp-d %.1f body-d %.1f fs-d %.1f luma c %.1f b %.1f"%(dc[i],db[i],dfs[i],c[off+i].mean(),b[i].mean()))
