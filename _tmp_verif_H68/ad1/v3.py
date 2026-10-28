import numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
W,H=135,240
def rd(n):
    a=np.fromfile(D+n+'.gray',dtype=np.uint8); return a.reshape(-1,H,W).astype(np.float64)
comp,cuerpo=rd('comp'),rd('cuerpo')
off=248
m=np.array([((cuerpo[i]-comp[i+off])**2).mean() for i in range(1275,1535)])
for i in range(1275,1535,5):
    print(i, '%.2fs'%(i/30), round(m[i-1275],1), 'meanlum cuerpo %.1f comp %.1f'%(cuerpo[i].mean(),comp[i+off].mean()))
for i in [1290,1310,1400,1500]:
    d=np.abs(cuerpo[i]-comp[i+off])
    print('frame',i,'block abs diff (rows of 30px x 5 cols of 27px)')
    for r in range(0,H,30):
        print(' '.join('%5.0f'%d[r:r+30,c:c+27].mean() for c in range(0,W,27)))
