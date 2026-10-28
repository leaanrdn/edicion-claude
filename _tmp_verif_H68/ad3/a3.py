import numpy as np,re
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
def ld(n):
    return np.array([float(re.search(r'All:([0-9.]+)',l).group(1)) for l in open(D+n)])
a=ld('ssim_cuerpo.txt')
idx=np.where(a<0.975)[0]
# group
g=[];s=None
for i in idx:
    if s is None: s=p=i
    elif i==p+1: p=i
    else: g.append((s,p)); s=p=i
if s is not None: g.append((s,p))
for s,p in g: print('cuerpo frames',s,p,'t_cuerpo',round(s/30,3),round((p+1)/30,3),'min',a[s:p+1].min().round(3),'mean',a[s:p+1].mean().round(3))
print('median',np.median(a))
