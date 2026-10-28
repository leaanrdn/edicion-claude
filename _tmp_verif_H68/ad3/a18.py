import numpy as np, wave
from numpy.fft import rfft, irfft
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
sr=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
mus=rd('mus')
def hp(x):
    k=int(sr/60); c=np.cumsum(np.insert(x,0,0)); ma=(c[k:]-c[:-k])/k
    ma=np.concatenate([np.full(k//2,ma[0]),ma,np.full(len(x)-len(ma)-k//2,ma[-1])])[:len(x)]
    return x-ma
mh=hp(mus)
def best(win):
    n=1<<int(np.ceil(np.log2(len(win)+len(mh))))
    c=irfft(rfft(mh,n)*np.conj(rfft(win,n)),n)[:len(mh)-len(win)+1]
    cs=np.cumsum(np.insert(mh**2,0,0)); en=np.sqrt(cs[len(win):]-cs[:-len(win)]+1e-12)
    nc=c/(np.linalg.norm(win)*en); k=int(np.argmax(np.abs(nc))); return round(float(nc[k]),3),round(k/sr,2)
h=hp(rd('hook')); print('hook solo vs music max |corr|, at music t:',best(h[:int(6.5*sr)]))
c=hp(rd('cuerpo'))
for a,b in ((8,12),(20,24),(32,36),(44,48),(51,55),(52.5,56.5)):
    print('cuerpo solo',a,b,best(c[int(a*sr):int(b*sr)]))
# endcard audio region of cuerpo solo: rms
cc=rd('cuerpo'); print('cuerpo solo endcard region rms dB (51-56.9):',round(20*np.log10(np.sqrt((cc[int(51*sr):]**2).mean())+1e-9),1))
