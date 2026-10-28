import numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
W,H=135,240
def rd(n):
    a=np.fromfile(D+n+'.gray',dtype=np.uint8); return a.reshape(-1,H,W).astype(np.float64)
comp,src,cuerpo=rd('comp'),rd('src'),rd('cuerpo')
print('src frames',len(src))
off=248
n=min(len(src),len(comp)-off)
m=np.array([((src[i]-comp[i+off])**2).mean() for i in range(n)])
print('src vs comp(off 248): mean %.2f max %.2f; frames>4: %d first %s'%(m.mean(),m.max(),(m>4).sum(),np.where(m>4)[0][:20].tolist()))
print('mean lum diff src-comp %.2f'%np.mean([src[i].mean()-comp[i+off].mean() for i in range(0,n,10)]))
m2=np.array([((src[i]-cuerpo[i])**2).mean() for i in range(min(len(src),len(cuerpo)))])
print('src vs FINAL-CLAUDE cuerpo: frames>20: %d ranges: '%(m2>20).sum())
idx=np.where(m2>20)[0]
if len(idx):
    s=idx[0];p=idx[0]
    for i in idx[1:]:
        if i!=p+1: print('  %d-%d (%.2f-%.2fs)'%(s,p,s/30,p/30)); s=i
        p=i
    print('  %d-%d (%.2f-%.2fs)'%(s,p,s/30,p/30))
print('mean lum diff src-cuerpoFC %.2f'%np.mean([src[i].mean()-cuerpo[i].mean() for i in range(0,len(cuerpo),10)]))
