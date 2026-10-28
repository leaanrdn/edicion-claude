import numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
W,H=135,240
def rd(n):
    a=np.fromfile(D+n+'.gray',dtype=np.uint8); return a.reshape(-1,H,W).astype(np.float64)
comp,src,cuerpo=rd('comp'),rd('src'),rd('cuerpo')
off=248
lc=comp.mean(axis=(1,2)); ls=src.mean(axis=(1,2)); lf=cuerpo.mean(axis=(1,2))
print('last 12 comp lum:',[round(x,1) for x in lc[-12:]])
print('last 12 src lum:',[round(x,1) for x in ls[-12:]])
print('last 12 cuerpoFC lum:',[round(x,1) for x in lf[-12:]])
for j in [792,839,1067,1192]:
    print('comp frame',j,'%.2fs'%(j/30),'body f',j-off,'lum comp',[round(x,0) for x in lc[j-3:j+4]],'src',[round(x,0) for x in ls[j-off-3:j-off+4]])
# endcard: frames SSIM-ish: compare last 6.1s of comp vs last 6.1s of cuerpoFC, mse per 0.1s
def tail(a,n): return a[-n:]
n=int(6.2*30)
cc=comp[-n:]; ff=cuerpo[-n:]
print('endcard align comp tail vs cuerpoFC tail, mse per 3 frames:')
print([round(float(((cc[i]-ff[i])**2).mean()),1) for i in range(0,n,3)])
# best alignment check in tail
for sh in range(-6,7):
    a=comp[-n-6:-6] if False else None
best=[]
for sh in range(-8,9):
    s=len(comp)-n+sh
    if s<0 or s+n>len(comp): continue
    best.append((float(np.mean([((comp[s+i]-cuerpo[len(cuerpo)-n+i])**2).mean() for i in range(0,n,5)])),sh))
print('shift scan (mean mse, shift):',sorted(best)[:4])
# cuerpoFC endcard start: abrupt cut near 50.9s
dF=np.array([0]+[((cuerpo[i]-cuerpo[i-1])**2).mean() for i in range(1,len(cuerpo))])
print('cuerpoFC big cuts in last 12 s:',[(i,round(i/30,2),round(dF[i])) for i in range(len(dF)-360,len(dF)) if dF[i]>1500])
dC=np.array([0]+[((comp[i]-comp[i-1])**2).mean() for i in range(1,len(comp))])
print('comp big cuts in last 12 s:',[(i,round(i/30,3),round(dC[i])) for i in range(len(dC)-360,len(dC)) if dC[i]>1500])
