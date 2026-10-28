import numpy as np,sys
sys.path.insert(0,'C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3')
from a5 import Ys,F
x=Ys(F+'FOUNDER-H68-R1-SILENCIO-ad3.mp4'.replace('SILENCIO','REVERTIR').replace('FOUNDER-H68','FOUNDER-H68-R1-REVERTIR/FOUNDER-H68').replace('-R1-REVERTIR-R1-REVERTIR','-R1-REVERTIR').replace('-ad3.mp4','-ad3-completo.mp4'),W=135,H=240)
n=len(x)
def d(i,j): return float(np.abs(x[i]-x[j]).mean())
intr=[]
for i in range(1,n-1):
    a=d(i-1,i); b=d(i,i+1); c=d(i-1,i+1)
    if min(a,b)>6 and c<0.5*min(a,b): intr.append((i,round(i/30,3),round(a,1),round(b,1),round(c,1)))
print('intruder candidates (A-B-A):',intr)
# union window diffs
print('union d(i-1,i) frames 196-214:',[(i,round(d(i-1,i),1)) for i in range(196,215)])
# micro planos: cut = d>18 outside luz window 199-211
cuts=[i for i in range(1,n) if d(i-1,i)>18 and not(199<=i<=211)]
pl=np.diff([0]+cuts+[n])
print('n cuts',len(cuts),'min plane frames',pl.min(),'= %.3f s'%(pl.min()/30),'planes<0.3s:',[(cuts[i-1] if i>0 else 0,int(p)) for i,p in enumerate(pl) if p<9])
