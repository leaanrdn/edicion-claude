import numpy as np
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
sr=48000
c=np.fromfile(D+"c.f32",dtype=np.float32).astype(np.float64)
d=np.abs(np.diff(c))
# local context: rms of d over +-5 ms excluding the sample
k=240
cs=np.concatenate([[0],np.cumsum(d**2)])
idx=np.arange(k,len(d)-k)
loc=np.sqrt((cs[idx+k]-cs[idx-k])/(2*k)+1e-12)
ratio=d[idx]/loc
top=np.argsort(ratio)[::-1][:12]
print("top ratio (|d| / local rms d), t, |d|:")
for i in top: print("  t=%.3f ratio=%.1f |d|=%.3f"%((idx[i])/sr,ratio[i],d[idx[i]]))
u=int(6.90*sr)
seg=slice(u-2*sr-k,u+2*sr-k)
r=ratio[u-2*sr-k:u+2*sr-k]; print("union +-2s: max ratio %.1f at t=%.3f"%(r.max(),(u-2*sr+r.argmax())/sr))
# near-union voice+music envelope each 50ms 6.5-7.5
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
print("env 50ms 6.6-7.3:"," ".join("%.0f"%db(c[int(t*sr):int((t+0.05)*sr)]) for t in np.arange(6.6,7.3,0.05)))
# stereo? count samples clipped
print("samples >=0.999:",int((np.abs(c)>=0.999).sum()))
