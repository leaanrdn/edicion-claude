import numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
W,H=135,240
def rd(n):
    a=np.fromfile(D+n+'.gray',dtype=np.uint8); return a.reshape(-1,H,W).astype(np.float64)
comp=rd('comp')
E0=1775
for t in (60.0,62.0,64.0,65.0):
    f=comp[int(t*30)]
    m=np.array([((f-comp[i])**2).mean() for i in range(0,E0-3)])
    print('endcard frame %.1fs: min mse vs frames before endcard %.0f at %.2fs (mean mse all %.0f)'%(t,m.min(),m.argmin()/30,m.mean()))
# endcard internal stability: mse between consecutive frames within endcard
d=np.array([((comp[i]-comp[i-1])**2).mean() for i in range(E0+1,len(comp))])
print('endcard consecutive mse mean %.1f max %.1f at %.2fs'%(d.mean(),d.max(),(E0+1+d.argmax())/30))
print('endcard frames',len(comp)-E0,'= %.3f s ; first frame idx %d (%.3fs)'%((len(comp)-E0)/30,E0,E0/30))
# does the last frame equal earlier endcard frames (frozen tail)?
print('last 6 frames mse to previous:',[round(float(((comp[i]-comp[i-1])**2).mean()),1) for i in range(len(comp)-6,len(comp))])
print('frame E0-1 vs E0 mse %.0f ; E0-1 lum %.1f E0 lum %.1f'%(((comp[E0]-comp[E0-1])**2).mean(),comp[E0-1].mean(),comp[E0].mean()))
