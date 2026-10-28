import numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
W,H=135,240
def rd(n):
    a=np.fromfile(D+n+'.gray',dtype=np.uint8); return a.reshape(-1,H,W).astype(np.float64)
comp,cuerpo=rd('comp'),rd('cuerpo')
offs=[];ms=[]
for i in range(len(cuerpo)):
    lo=max(0,i+230);hi=min(len(comp),i+262)
    if lo>=hi: offs.append(None);ms.append(None);continue
    c=[((cuerpo[i]-comp[j])**2).mean() for j in range(lo,hi)]
    k=int(np.argmin(c)); offs.append(lo+k-i); ms.append(c[k])
ms=np.array([m if m is not None else np.nan for m in ms])
# runs of offset
run=[];s=0
for i in range(1,len(offs)+1):
    if i==len(offs) or offs[i]!=offs[s]:
        run.append((s,i-1,offs[s],float(np.nanmean(ms[s:i])))); s=i
print('runs (cuerpo frame start,end, offset, mean mse):')
for r in run[:80]: print(r)
print('n runs',len(run))
print('mse>6 frames (best):',[ (i,round(m,1)) for i,m in enumerate(ms) if m>6][:80])
