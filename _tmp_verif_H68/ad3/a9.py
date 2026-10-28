import numpy as np, wave
from numpy.fft import rfft, irfft
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
sr=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
mus=rd('mus'); resid=np.load(D+'resid.npy'); comp=rd('comp')
def hp(x):  # simple highpass 60Hz via FFT-free diff? use moving-average removal
    k=int(sr/60); c=np.cumsum(np.insert(x,0,0)); ma=(c[k:]-c[:-k])/k
    ma=np.concatenate([np.full(k//2,ma[0]),ma,np.full(len(x)-len(ma)-k//2,ma[-1])])[:len(x)]
    return x-ma
mus_h=hp(mus)
def xc(win,ref):
    n=1<<int(np.ceil(np.log2(len(win)+len(ref))))
    c=irfft(rfft(ref,n)*np.conj(rfft(win,n)),n)[:len(ref)-len(win)+1]
    # normalised
    cs=np.cumsum(np.insert(ref**2,0,0)); en=np.sqrt(cs[len(win):]-cs[:-len(win)]+1e-12)
    nc=c/(np.linalg.norm(win)*en)
    k=int(np.argmax(nc)); return k,nc[k],c[k]/ (np.linalg.norm(win)**2)
res=[]
for (a,b) in ((0.3,2.3),(2.3,4.3),(4.3,6.3),(8.0,12.0),(14.0,18.0),(20.0,24.0),(26.0,30.0),(32.0,36.0),(38.0,42.0),(44.0,48.0),(51.0,55.0),(58.0,60.5),(60.5,62.5)):
    w=hp(resid[int(a*sr):int(b*sr)])
    k,nc,g=xc(w,mus_h)
    print('comp %.1f-%.1f -> music t=%.3f  (music_off = %.3f) corr %.3f gain %.3f (%.1f dB)'%(a,b,k/sr,k/sr-a,nc,g,20*np.log10(abs(g)+1e-9)))
