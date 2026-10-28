import numpy as np
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
sr=48000
c=np.fromfile(D+"c.f32",dtype=np.float32).astype(np.float64)
h=np.fromfile(D+"h.f32",dtype=np.float32).astype(np.float64)
b=np.fromfile(D+"b.f32",dtype=np.float32).astype(np.float64)
m=np.fromfile(D+"m.f32",dtype=np.float32).astype(np.float64)
res=np.load(D+"res.npy")
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
mo=int(0.005*sr)
print("music gain fit at start (0.25 s windows):")
for t in np.arange(0,1.5,0.25):
    a=int(t*sr); z=int((t+0.25)*sr); ref=m[max(a-mo,0):z-mo]; seg=res[a:z]
    if a-mo<0: ref=np.concatenate([np.zeros(mo),m[:z-mo]])
    g=np.dot(seg,ref)/(np.dot(ref,ref)+1e-12); print(" t=%.2f gain %.3f"%(t,g))
print("gain across union 0.25 s windows 5.5..8.5:")
for t in np.arange(5.5,8.5,0.25):
    a=int(t*sr); z=int((t+0.25)*sr); ref=m[a-mo:z-mo]; seg=res[a:z]
    g=np.dot(seg,ref)/np.dot(ref,ref); print(" t=%.2f gain %.3f (%.1f dB)"%(t,g,20*np.log10(abs(g)+1e-9)))
# music inside hook / body alone (ncc vs music at best lag within 0..86s? use offset 0)
def ncc(x,y): x=x-x.mean();y=y-y.mean(); return np.dot(x,y)/np.sqrt(np.dot(x,x)*np.dot(y,y)+1e-12)
print("hook alone vs music[0:6.9] ncc %.3f"%ncc(h[:int(6.9*sr)],m[:int(6.9*sr)]))
bb=b
for t in (0,10,20,30,40):
    a=int(t*sr); print("body alone t=%d..%d vs music at offset (6.9+t) ncc %.3f"%(t,t+3,ncc(b[a:a+3*sr],m[a+int(6.9*sr):a+int(6.9*sr)+3*sr])))
print("body digital-silence tail (>51.0 s): max abs %.6f"%np.abs(b[int(51.0*sr):]).max())
print("hook alone abs mean last 0.3s %.6f"%np.abs(h[-int(0.3*sr):]).mean())
# voice level difference hook vs body (RMS dB over voiced frames > -35 dB 10ms)
def vrms(x):
    n=int(0.01*sr);k=len(x)//n;e=np.array([db(x[i*n:(i+1)*n]) for i in range(k)]);v=e>-35
    return 10*np.log10(np.mean(10**(e[v]/10))),v.mean()
print("voice active-frame power dB: hook %.1f (voiced %.2f) body %.1f (voiced %.2f)"%(vrms(h)+vrms(b)[:1]+vrms(b)[1:]) if False else "")
vh=vrms(h);vb=vrms(b);print("voice power dB (voiced frames): hook %.2f body %.2f diff %.2f"%(vh[0],vb[0],vh[0]-vb[0]))
