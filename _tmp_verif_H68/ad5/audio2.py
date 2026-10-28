import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
sr=48000
def la(k): return np.fromfile(D+k+".pcm",dtype=np.float32)
ac, ah, ab = la("comp"), la("hook"), la("body")
def env(x,w=0.02):
    n=int(w*sr); m=len(x)//n
    return 20*np.log10(np.sqrt((x[:m*n].reshape(m,n)**2).mean(axis=1))+1e-9)
eh, eb, ec = env(ah), env(ab), env(ac)
print("hook last 1.0 s env dB per 20ms:")
print(" ".join("%d"%round(v) for v in eh[-50:]))
print("body first 1.0 s:")
print(" ".join("%d"%round(v) for v in eb[:50]))
print("comp 6.9-8.5 s (per 20 ms):")
s=int(6.9/0.02); e=int(8.5/0.02)
print(" ".join("%d"%round(v) for v in ec[s:e]))
# silence floor in hook
print("hook env min", eh.min(), "body env min", eb.min())
print("body last 1.5 s before 50.9: ")
s=int(49.5/0.02); e=int(51.5/0.02)
print(" ".join("%d"%round(v) for v in eb[s:e]))
