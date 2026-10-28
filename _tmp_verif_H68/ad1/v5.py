import numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
W,H=135,240
def rd(n):
    a=np.fromfile(D+n+'.gray',dtype=np.uint8); return a.reshape(-1,H,W).astype(np.float64)
comp,src,hook=rd('comp'),rd('src'),rd('hook')
print('junction trace: comp frame, t, meanlum, mse prev, mse vs hook(if<248) , mse vs src(body f=idx-248)')
for j in range(236,266):
    mp=((comp[j]-comp[j-1])**2).mean()
    mh=((comp[j]-hook[j])**2).mean() if j<248 else float('nan')
    ms=((comp[j]-src[j-248])**2).mean() if j>=248 else float('nan')
    print(j,'%.3f'%(j/30),'%.1f'%comp[j].mean(),'%.1f'%mp,'%.1f'%mh,'%.1f'%ms)
print('hook last frames own lum:',[round(hook[i].mean(),1) for i in range(236,248)])
print('src first frames own lum:',[round(src[i].mean(),1) for i in range(0,14)])
# cuts over whole comp: mse prev>thr
d=np.array([0]+[((comp[i]-comp[i-1])**2).mean() for i in range(1,len(comp))])
cuts=np.where(d>300)[0]
print('frames with mse_prev>300:',[(int(c),round(c/30,2),round(d[c])) for c in cuts])
# mean luminance spikes (luz): lum > local+25
lum=comp.mean(axis=(1,2))
sp=np.where(lum>np.convolve(lum,np.ones(31)/31,'same')+25)[0]
print('lum spikes (>+25 vs local avg):',sp.tolist())
