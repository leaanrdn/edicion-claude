import numpy as np, wave, sys
from numpy.fft import rfft, irfft
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
def rd(n):
    w=wave.open(D+n+'.wav'); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768; return x
SR=48000
comp,hook,cuerpo,song,h67=[rd(n) for n in ['comp','hook','cuerpo','song','h67']]
print('len s comp %.3f hook %.3f cuerpo %.3f song %.3f'%(len(comp)/SR,len(hook)/SR,len(cuerpo)/SR,len(song)/SR))
def xc(a,b):
    n=1<<int(np.ceil(np.log2(len(a)+len(b))))
    c=irfft(rfft(a,n)*np.conj(rfft(b,n)),n)
    return c
def locate(seg, ref, name):
    # find lag where seg best matches ref (ref longer)
    c=xc(ref,seg)[:len(ref)-len(seg)+1]
    # normalise
    cs=np.cumsum(ref**2); cs=np.concatenate([[0],cs])
    e=cs[len(seg):len(seg)+len(c)]-cs[:len(c)]
    nn=c/np.sqrt(e*np.sum(seg**2)+1e-12)
    i=np.argmax(nn); print(name,'lag %.4f s corr %.3f'%(i/SR,nn[i])); return i,nn[i]
# hook vs completo (head of comp)
for t0 in [0.5,2,4,6]:
    seg=hook[int(t0*SR):int((t0+1.5)*SR)]
    locate(seg,comp[:int(12*SR)],'hook seg@%.1f in comp'%t0)
# cuerpo segs in comp
for t0 in [0,0.3,1,5,15,30,45,50,54,55.5]:
    seg=cuerpo[int(t0*SR):int((t0+1.2)*SR)]
    if len(seg)<SR*0.5: continue
    i,cv=locate(seg,comp,'cuerpo seg@%.2f in comp'%t0)
    print('   => body offset in comp %.4f'%(i/SR-t0))
