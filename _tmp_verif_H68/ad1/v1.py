import numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
W,H=135,240
def rd(n):
    a=np.fromfile(D+n+'.gray',dtype=np.uint8); return a.reshape(-1,H,W).astype(np.float64)
comp,hook,cuerpo=rd('comp'),rd('hook'),rd('cuerpo')
print('frames',len(comp),len(hook),len(cuerpo))
def mse(a,b): return np.mean((a-b)**2)
# hook vs comp head
d=[mse(hook[i],comp[i]) for i in range(len(hook))]
d=np.array(d); print('hook vs comp[0:%d] mse mean %.2f max %.2f at %d; frames with mse>4: %s'%(len(hook),d.mean(),d.max(),d.argmax(),np.where(d>4)[0].tolist()))
# body offset in frames: find best k s.t. comp[k+i]~cuerpo[i]
for i in [0,1,2,100,500,1000,1500,1700]:
    best=None
    for k in range(0,len(comp)-i):
        m=mse(cuerpo[i],comp[k+i]) if False else None
    # search near expected
    cand=[(mse(cuerpo[i],comp[j]),j) for j in range(max(0,i+240),min(len(comp),i+260))]
    m,j=min(cand); print('cuerpo f%d -> comp f%d (offset %d) mse %.2f'%(i,j,j-i,m))
# per-frame offset consistency & residual diff over the whole body
off=248
res=[]
for i in range(len(cuerpo)):
    j=i+off
    if j<len(comp): res.append(mse(cuerpo[i],comp[j]))
res=np.array(res); print('body vs comp offset %d: n=%d mean %.2f; frames mse>4: %s'%(off,len(res),res.mean(),np.where(res>4)[0].tolist()[:60]))
print('frames of cuerpo not in comp:',len(cuerpo)-len(res), ' cuerpo idx',len(res),'..',len(cuerpo)-1)
