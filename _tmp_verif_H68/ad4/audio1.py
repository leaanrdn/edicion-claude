import numpy as np
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
sr=48000
c=np.fromfile(D+"c.f32",dtype=np.float32)
h=np.fromfile(D+"h.f32",dtype=np.float32)
b=np.fromfile(D+"b.f32",dtype=np.float32)
m=np.fromfile(D+"m.f32",dtype=np.float32)
print("len s c,h,b,m",len(c)/sr,len(h)/sr,len(b)/sr,len(m)/sr)
# find offset of hook in completo via xcorr of first 3s
def xc(a,ref,lo,hi):
    # return best lag (samples) in [lo,hi] of a within ref via FFT
    n=1
    while n<len(a)+len(ref): n*=2
    A=np.fft.rfft(a,n);R=np.fft.rfft(ref,n)
    cc=np.fft.irfft(R*np.conj(A),n)
    seg=cc[lo:hi]
    i=np.argmax(seg)
    na=np.sqrt(np.sum(a**2));
    return lo+i, seg[i]
# hook in completo
lag,v=xc(h[:sr*3],c[:sr*10],0,sr*2)
print("hook offset in completo s",lag/sr, "corr raw",v)
# body in completo: use body 2s..10s (voice)
lag2,v2=xc(b[sr*2:sr*8],c,int(sr*6),int(sr*9)+sr*2)
print("body offset (body t=2 at completo)",lag2/sr, "-> body start in completo", lag2/sr-2)
bstart=lag2/sr-2
print("hook len",len(h)/sr)
# gain fit
def fit(seg,ref):
    g=np.dot(seg,ref)/np.dot(ref,ref)
    res=seg-g*ref
    return g,res
n=min(len(h),int(bstart*sr))
g,res=fit(c[:n],h[:n]); print("hook gain",g, "resid rms dB",20*np.log10(np.sqrt(np.mean(res**2))+1e-12))
i0=int(round(bstart*sr));
g2,res2=fit(c[i0:i0+len(b)],b[:len(c)-i0]); print("body gain",g2,"resid rms dB",20*np.log10(np.sqrt(np.mean(res2**2))+1e-12), "len",len(c)-i0, len(b))
