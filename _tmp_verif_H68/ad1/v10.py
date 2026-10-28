import numpy as np
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
W,H=135,240
a=np.fromfile(D+'comp.gray',dtype=np.uint8).reshape(-1,H,W).astype(np.float64)
def m(i,j): return round(float(((a[i]-a[j])**2).mean()))
for rng in [(128,138),(156,166)]:
    print('consecutive mse',[(i,m(i,i-1)) for i in range(*rng)])
print('131 vs 135:',m(131,135),' 131 vs 136',m(131,136),' 158 vs 164',m(158,164))
# in the hook region, frames 0..247: mse>300 list with frame ids already known: 42, 59-74 run, 132, 134, 160-161
# smallest gaps between hard cuts (mse>3000) across whole comp, excluding junction 245-258
d=np.array([0]+[((a[i]-a[i-1])**2).mean() for i in range(1,len(a))])
hard=[i for i in range(len(d)) if d[i]>2000 and not (240<=i<=262)]
print('hard cuts (mse>2000) outside junction:',[round(i/30,2) for i in hard])
gaps=np.diff(hard)/30
print('min plano between hard cuts: %.3f s'%gaps.min(), 'pairs <0.5 s:',[(round(hard[k]/30,2),round(hard[k+1]/30,2)) for k in np.where(gaps<0.5)[0]])
