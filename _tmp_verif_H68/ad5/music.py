import numpy as np
from numpy.fft import rfft, irfft
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
sr=48000
def la(k): return np.fromfile(D+k+".pcm",dtype=np.float32)
ac, ah, ab, mu = la("comp"), la("hook"), la("body"), la("music")
print("music dur", len(mu)/sr, "comp", len(ac)/sr)
def xcorr_offset(seg, ref):
    N=len(ref)+len(seg)
    X=rfft(ref,N)*np.conj(rfft(seg,N)); cc=irfft(X,N)[:len(ref)-len(seg)+1]
    # normalize roughly by local energy of ref
    e=np.cumsum(np.r_[0,ref**2]); L=len(seg)
    loc=np.sqrt(np.maximum(e[L:L+len(cc)]-e[:len(cc)],1e-9))
    cn=cc/(loc*np.sqrt((seg**2).sum()+1e-9))
    k=int(np.argmax(cn)); return k/sr, float(cn[k])
# endcard (voice-free) 59.0-64.0
for (a,b) in ((59.0,64.0),(60.0,63.0)):
    seg=ac[int(a*sr):int(b*sr)]
    off,c=xcorr_offset(seg, mu)
    print("endcard seg %.1f-%.1f -> music offset (music time at seg start) %.3f s, ncc %.3f => music_t = comp_t + %.3f"%(a,b,off,c,off-a))
