import numpy as np
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
sr=48000
c=np.fromfile(D+"c.f32",dtype=np.float32).astype(np.float64)
m=np.fromfile(D+"m.f32",dtype=np.float32).astype(np.float64)
res=np.load(D+"res.npy")
moff=0.005
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
mo=int(round(moff*sr))
# gain of music vs source in windows
print("music gain fit (c-voice vs music source) per 3s and endcard 0.25 s envelope")
for t in np.arange(3,63,3.0):
    a=int(t*sr); z=int((t+3)*sr); z=min(z,len(c))
    ref=m[a-mo:z-mo]; seg=res[a:z]
    g=np.dot(seg,ref)/np.dot(ref,ref)
    print(f"t={t:5.1f} gain={g:.3f} ({20*np.log10(abs(g)+1e-9):+.1f} dB)")
print("completo envelope last 8s, 0.25 s:")
for t in np.arange(55.75,63.8,0.25):
    a=int(t*sr); z=min(int((t+0.25)*sr),len(c))
    print(f"{t:6.2f} {db(c[a:z]):6.1f} dB")
