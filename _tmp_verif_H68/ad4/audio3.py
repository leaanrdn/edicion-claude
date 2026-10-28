import numpy as np
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
sr=48000
c=np.fromfile(D+"c.f32",dtype=np.float32).astype(np.float64)
h=np.fromfile(D+"h.f32",dtype=np.float32).astype(np.float64)
b=np.fromfile(D+"b.f32",dtype=np.float32).astype(np.float64)
m=np.fromfile(D+"m.f32",dtype=np.float32).astype(np.float64)
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
def env(x,w=0.01):
    n=int(w*sr); k=len(x)//n
    return np.array([db(x[i*n:(i+1)*n]) for i in range(k)])
eh=env(h); eb=env(b)
print("hook env last 1.0s (10ms) dB:")
print(np.round(eh[-100:],0).astype(int).tolist())
print("body env first 0.6s:")
print(np.round(eb[:60],0).astype(int).tolist())
# voice thresholds
for th in (-50,-45,-40,-35):
    v=np.where(eh>th)[0]; vb=np.where(eb>th)[0]
    print(f"th {th}: hook last voiced {(v[-1]+1)*0.01:.3f} of {len(h)/sr:.3f}; body first voiced {vb[0]*0.01:.3f}; gap={(len(h)/sr-(v[-1]+1)*0.01)+vb[0]*0.01:.3f}")
# fit hook in completo at offset 0.0149 and body at 6.910
oh=int(round(0.0149375*sr)); ob=int(round(6.91*sr))
def fit(seg,ref):
    g=np.dot(seg,ref)/np.dot(ref,ref); return g,seg-g*ref
n=min(len(h),ob-oh)
res_h=[]
for t0 in np.arange(0,6.5,1.0):
    i=int(t0*sr); j=min(int((t0+1)*sr),n)
    g,r=fit(c[oh+i:oh+j],h[i:j]); print(f"hook t{t0:.0f} gain {g:.3f} resid {db(r):.1f} dB voice {db(h[i:j]):.1f} comp {db(c[oh+i:oh+j]):.1f}")
for t0 in np.arange(0,56.5,4.0):
    i=int(t0*sr); j=min(int((t0+4)*sr),len(b))
    j=min(j,len(c)-ob)
    if j<=i: break
    g,r=fit(c[ob+i:ob+j],b[i:j]); print(f"body t{t0:.0f} gain {g:.3f} resid {db(r):.1f} dB voice {db(b[i:j]):.1f} comp {db(c[ob+i:ob+j]):.1f}")
