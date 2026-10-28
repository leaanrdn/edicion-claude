import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".raw",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
c=lv("compY")
n=len(c)
d1=np.array([np.abs(c[i]-c[i+1]).mean() for i in range(n-1)])  # d1[i] = i vs i+1
print("frames",n)
print("union area: frame-to-frame mad (i->i+1) f214..f245")
for i in range(214,246): print(" f%d (%.3fs)->%d: mad %.1f luma %.1f"%(i,i/30,i+1,d1[i],c[i].mean()))
# intruder detection across whole video
sus=[]
for i in range(1,n-1):
    a=d1[i-1]; b=d1[i]; skip=np.abs(c[i-1]-c[i+1]).mean()
    if min(a,b)>6 and skip<0.45*min(a,b):
        sus.append((i,round(i/30,3),round(a,1),round(b,1),round(skip,1)))
print("intruder-like frames (both neighbours differ >6, skip-diff small):",sus)
# cuts: d1 peaks > 12 (hard cuts)
cuts=[i+1 for i in range(n-1) if d1[i]>14]
print("hard-cut frames (mad>14):",[(i,round(i/30,2)) for i in cuts])
gaps=np.diff([0]+cuts+[n])/30
print("plane lengths <0.3 s:",[(round(cuts[k-1]/30,2) if k>0 else 0, round(g,3)) for k,g in enumerate(gaps) if g<0.3])
