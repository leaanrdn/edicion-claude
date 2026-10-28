import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
sr=48000
def la(k): return np.fromfile(D+k+".pcm",dtype=np.float32)
ah, ab, mu = la("hook"), la("body"), la("music")
for nm,x in (("hook",ah),("body",ab)):
    L=len(x); y=mu[:L]
    g=(x*y).sum()/(y*y).sum()
    gs=[]
    for s in range(0,L-sr,sr*2):
        xx=x[s:s+sr]; yy=y[s:s+sr]; gs.append((xx*yy).sum()/((yy*yy).sum()+1e-12))
    print(nm,"gain vs track at offset 0: global %.4f, windows max |g| %.3f (comp had 1.08)"%(g,max(abs(v) for v in gs)))
# body from the endcard (silence) rms
print("body endcard rms dB", 20*np.log10(np.sqrt((ab[int(51.0*sr):]**2).mean())+1e-12))
# hook low-level floor in quietest 100 ms
e=np.array([np.sqrt((ah[i:i+4800]**2).mean()) for i in range(0,len(ah)-4800,2400)])
print("hook quietest 100ms dB", 20*np.log10(e.min()+1e-12))
