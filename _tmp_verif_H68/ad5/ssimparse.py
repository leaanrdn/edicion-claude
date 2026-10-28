import re, numpy as np, sys
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
rows=[]
for l in open(D+sys.argv[1]):
    m=re.search(r"n:(\d+) Y:([\d.]+) U:([\d.]+) V:([\d.]+) All:([\d.]+)",l)
    if m: rows.append([float(x) for x in m.groups()])
a=np.array(rows); print("frames",len(a))
y=a[:,1]
print("Y mean",y.mean(),"min",y.min(),"p5",np.percentile(y,5),"median",np.median(y))
step=len(a)//20
for i in range(0,len(a),step): print(" n",int(a[i,0]),"t",round((a[i,0]-1)/30,2),"Y",a[i,1],"U",a[i,2],"V",a[i,3])
bad=np.where(y<0.9)[0]
print("n bad<0.9:",len(bad), "ranges:")
if len(bad):
    s=bad[0];p=bad[0]
    for i in bad[1:]:
        if i!=p+1: print("  ",s,p, "t",round(s/30,2),round(p/30,2),"minY",y[s:p+1].min()); s=i
        p=i
    print("  ",s,p,"t",round(s/30,2),round(p/30,2),"minY",y[s:p+1].min())
