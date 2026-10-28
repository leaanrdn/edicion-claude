import numpy as np, re
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".gray",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c, b = lv("comp"), lv("body")
off=224
rows=[]
for l in open(D+"ssim_body.txt"):
    m=re.search(r"n:(\d+) Y:([\d.]+)",l)
    if m: rows.append(float(m.group(2)))
y=np.array(rows)
# for each frame check shift alignment: compare comp[off+i] with body[i+s] s in -2..2
agree=[]
for i in range(0,len(b),1):
    ds=[]
    for s in (-1,0,1):
        j=i+s
        if 0<=j<len(b) and off+i<len(c): ds.append(float(np.abs(c[off+i]-b[j]).mean()))
        else: ds.append(99)
    agree.append(ds)
agree=np.array(agree)
best=np.argmin(agree,axis=1)-1
print("frames where best shift != 0:", int((best!=0).sum()), "of", len(b))
bad=np.where(y<0.9)[0]
print("among bad ssim: best shift counts", {s:int((best[bad]==s).sum()) for s in (-1,0,1)})
# spatial location of diff on worst frames
worst=np.argsort(y)[:12]
for i in sorted(worst):
    d=np.abs(c[off+i]-b[i])
    ys,xs=np.where(d>25)
    if len(ys): print("frame",i,"t",round(i/30,2),"ssimY",y[i],"n px>25:",len(ys),"bbox y",ys.min(),ys.max(),"x",xs.min(),xs.max(),"(of 192x108)", "mad",round(float(d.mean()),2))
    else: print("frame",i,"t",round(i/30,2),"ssimY",y[i],"no px>25 mad",round(float(d.mean()),2))
# Typical bad (ssim .8-.9) frames
mid=[i for i in bad if 0.8<y[i]<0.9][:8]
for i in mid:
    d=np.abs(c[off+i]-b[i]); ys,xs=np.where(d>15)
    print("midframe",i,"t",round(i/30,2),"ssim",y[i],"n px>15",len(ys), ("bbox y %d-%d x %d-%d"%(ys.min(),ys.max(),xs.min(),xs.max())) if len(ys) else "")
# row profile of mean diff across all frames
dd=np.zeros((192,))
for i in range(0,len(b),10): dd+=np.abs(c[off+i]-b[i]).mean(axis=1)
dd/= len(range(0,len(b),10))
print("row profile (per 12 rows)", [round(float(dd[r*12:(r+1)*12].mean()),2) for r in range(16)])
