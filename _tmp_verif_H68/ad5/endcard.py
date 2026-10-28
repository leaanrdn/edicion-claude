import numpy as np, re
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
rows=[]
for l in open(D+"ssim_body.txt"):
    m=re.search(r"n:(\d+) Y:([\d.]+) U:([\d.]+) V:([\d.]+) All:([\d.]+)",l)
    if m: rows.append([float(x) for x in m.groups()])
a=np.array(rows)
n=len(a)
print("body frames",n)
# endcard region: body t 50.9 -> 56.9 : frames 1527..1706
st=int(round(50.9*30))
print("endcard frames",st,"-",n-1)
for t in np.arange(50.0,56.95,0.1):
    i=int(round(t*30))
    if i<n: print("  body t %.1f (comp t %.2f) ssimY %.4f U %.4f V %.4f"%(t,t+7.4667,a[i,1],a[i,2],a[i,3]))
print("endcard mean Y", a[st:,1].mean(), "min", a[st:,1].min(), "pre-endcard last 2s mean", a[st-60:st,1].mean())
print("last 6 frames ssimY",a[-6:,1])
