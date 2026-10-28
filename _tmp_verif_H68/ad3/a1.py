import numpy as np, wave, sys
from numpy.fft import rfft, irfft
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
def rd(n):
    w=wave.open(D+n+'.wav'); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768; return x
sr=48000
comp=rd('comp'); hook=rd('hook'); cu=rd('cuerpo'); mus=rd('mus')
print('len s comp',len(comp)/sr,'hook',len(hook)/sr,'cuerpo',len(cu)/sr)
def xc(a,b):
    n=1<<int(np.ceil(np.log2(len(a)+len(b))))
    A=rfft(a,n);B=rfft(b,n)
    c=irfft(A*np.conj(B),n)
    # c[k] = sum a[t+k] b[t]
    k=np.argmax(c[:len(a)])
    return k, c[k]/ (np.linalg.norm(b)*np.linalg.norm(a[k:k+len(b)])+1e-12)
# hook vs comp: segments of hook
for t0 in [0,1,2,3,4,5]:
    seg=hook[int(t0*sr):int((t0+1)*sr)]
    if len(seg)<sr*0.5: continue
    k,c=xc(comp[:int(12*sr)],seg)
    print('hook seg',t0,'-> comp at',round(k/sr,4),'offset',round(k/sr-t0,4),'corr',round(c,3))
# cuerpo segs
for t0 in [0,2,5,10,15,20,25,30,35,40,45,50,55]:
    seg=cu[int(t0*sr):int((t0+1.5)*sr)]
    if len(seg)<sr*0.5: continue
    k,c=xc(comp,seg)
    print('cuerpo seg',t0,'-> comp at',round(k/sr,4),'offset',round(k/sr-t0,4),'corr',round(c,3))
