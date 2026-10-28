import numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
W,H=135,240
def rd(n):
    a=np.fromfile(D+n+'.gray',dtype=np.uint8); return a.reshape(-1,H,W).astype(np.float64)
comp,src=rd('comp'),rd('src')
off=248
for i in [66,67,115,169,230,335,504,655,845,946]:
    r=[]
    for k in (-1,0,1):
        r.append(round(float(((comp[off+i]-src[i+k])**2).mean()),1))
    print('body f',i,'%.2fs'%(i/30),'comp vs src[i-1,i,i+1]',r)
