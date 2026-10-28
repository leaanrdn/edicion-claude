import numpy as np,sys
sys.path.insert(0,'C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3')
from a5 import Ys,F
x=Ys(F+'FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad3-completo.mp4')
n=len(x); fl=x.reshape(n,-1)
fl=fl-fl.mean(1,keepdims=True); fl/= (np.linalg.norm(fl,axis=1,keepdims=True)+1e-9)
for ref in (n-170,n-120,n-60,n-5):
    c=fl@fl[ref]
    out=np.where((c>0.9))[0]
    pre=out[out<n-185]
    print('ref frame',ref,'t',round(ref/30,2),'matches>0.9 before endcard window:',pre.tolist()[:10],'max corr outside last 185 fr:',round(float(c[:n-185].max()),3))
# endcard internal: frames within endcard start (n-180) cut check
y=x.mean((1,2))
print('endcard start frame',n-180,'t',round((n-180)/30,3),'Y before/after',y[n-182:n-177].round(1))
print('last 6 frames Y',y[-6:].round(1),'diff last frames',np.abs(np.diff(x[-6:],axis=0)).mean((1,2)).round(2))
d=np.abs(np.diff(x[n-180:],axis=0)).mean((1,2))
print('endcard max dprev',d.max().round(2),'at',int(d.argmax()),'min',d.min().round(3))
