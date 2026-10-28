import numpy as np
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
sr=48000
c=np.fromfile(D+"c.f32",dtype=np.float32).astype(np.float64)
h=np.fromfile(D+"h.f32",dtype=np.float32).astype(np.float64)
b=np.fromfile(D+"b.f32",dtype=np.float32).astype(np.float64)
m=np.fromfile(D+"m.f32",dtype=np.float32).astype(np.float64)
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
oh=int(round(0.0149375*sr)); ob=int(round(6.91*sr))
# residual music estimate: c - g*voice (hook, body) with per-1s gain
res=np.zeros(len(c))
n=len(c)
def fitseg(i0,i1,voice,vstart):
    # c[i0:i1] vs voice[vstart:...]
    L=i1-i0
    v=voice[vstart:vstart+L]
    if len(v)<L: v=np.concatenate([v,np.zeros(L-len(v))])
    d=np.dot(v,v)
    g=np.dot(c[i0:i1],v)/d if d>1e-9 else 0
    return c[i0:i1]-g*v
for t in np.arange(0,6.9,0.5):
    i=int(t*sr); a=oh+i; z=min(a+int(0.5*sr),ob)
    if a>=z: break
    res[a:z]=fitseg(a,z,h,i)
for t in np.arange(0,56.9,0.5):
    i=int(t*sr); a=ob+i; z=min(a+int(0.5*sr),n)
    if a>=n: break
    res[a:z]=fitseg(a,z,b,i)
res[:oh]=c[:oh]
# music: find offset via ncc of residual chunk (endcard portion, voice-free) against music
def ncc_music(seg,lo,hi,step=1):
    N=1
    while N<len(seg)+len(m): N*=2
    A=np.fft.rfft(seg,N);R=np.fft.rfft(m,N)
    cc=np.fft.irfft(R*np.conj(A),N)
    cs=np.concatenate([[0],np.cumsum(m**2)]); ea=np.sum(seg**2)
    lags=np.arange(lo,min(hi,len(m)-len(seg)))
    er=cs[lags+len(seg)]-cs[lags]
    r=cc[lags]/np.sqrt(ea*er+1e-12)
    i=np.argmax(r); return lags[i],r[i]
# endcard region voice-free: completo 58.0-63.0
s0=int(58.0*sr); seg=c[s0:int(63.0*sr)]
lag,r=ncc_music(seg,0,len(m))
print("music offset at completo t=58.0 ->", lag/sr, "ncc", r, " => music start in completo", 58.0-lag/sr)
moff=58.0-lag/sr
# check coherence along time: residual windows of 3 s vs music at moff
print("window ncc residual vs music at coherent offset (and best local lag):")
for t in np.arange(0.0,63.0,3.0):
    a=int(t*sr); z=int((t+3)*sr)
    seg=res[a:z]
    mi=int(round((t-moff)*sr))
    if mi<0 or mi+len(seg)>len(m): print(t,"out of range"); continue
    ref=m[mi:mi+len(seg)]
    r0=np.dot(seg,ref)/np.sqrt(np.dot(seg,seg)*np.dot(ref,ref)+1e-12)
    lagb,rb=ncc_music(seg,max(0,mi-int(0.5*sr)),mi+int(0.5*sr))
    print(f"t={t:5.1f} ncc@coh={r0:.3f} best lag delta={(lagb-mi)/sr:+.3f}s ncc={rb:.3f} resid dB={db(seg):.1f} music dB={db(ref):.1f}")
np.save(D+"res.npy",res)
