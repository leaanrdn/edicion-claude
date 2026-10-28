import numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
W,H=135,240
a=np.fromfile(D+'h67.gray',dtype=np.uint8).reshape(-1,H,W).astype(np.float64)
d=np.array([0]+[((a[i]-a[i-1])**2).mean() for i in range(1,len(a))])
c=[(i,round(i/30,3),round(d[i])) for i in range(len(d)-300,len(d)) if d[i]>1500]
print('H67 frames',len(a),'%.3fs'%(len(a)/30),'cuts last 10s',c)
if c: print('H67 endcard length %.3f s'%((len(a)-c[-1][0])/30))
# luz around the junction body offset 5.443 -> frame 163
lum=a.mean(axis=(1,2)); print('H67 lum 150-185:',[round(float(v)) for v in lum[150:185]])
