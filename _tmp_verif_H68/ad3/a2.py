import numpy as np,re
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
def ld(n):
    v=[]
    for l in open(D+n):
        m=re.search(r'All:([0-9.]+) \(([0-9.inf]+)\)',l); v.append(float(m.group(1)))
    return np.array(v)
for n,off in (('ssim_hook.txt',0),('ssim_cuerpo.txt',202)):
    a=ld(n); print(n,len(a),'mean',a.mean().round(4),'min',a.min().round(4),'argmin frame',a.argmin(), 't_comp',round((a.argmin()+off)/30,3))
    bad=np.where(a<0.90)[0]; print(' <0.90 count',len(bad), [(int(i),round(float(a[i]),3)) for i in bad[:20]])
    # points
    pts=np.linspace(0,len(a)-1,10).astype(int)
    print(' pts',[(int(i),round(float(a[i]),3)) for i in pts])
    print(' first5',a[:5].round(3),'last8',a[-8:].round(3))
