import numpy as np, wave
from numpy.fft import rfft, irfft
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
SR=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
hook,cue,comp=rd('h67hook'),rd('h67cue'),rd('h67')
print('H67 lens: hook %.3f cue %.3f comp %.3f'%(len(hook)/SR,len(cue)/SR,len(comp)/SR))
def locate(seg, ref):
    n=1<<int(np.ceil(np.log2(len(ref)+len(seg))))
    c=irfft(rfft(ref,n)*np.conj(rfft(seg,n)),n)[:len(ref)-len(seg)+1]
    cs=np.concatenate([[0],np.cumsum(ref**2)]); e=cs[len(seg):len(seg)+len(c)]-cs[:len(c)]
    nn=c/np.sqrt(e*np.sum(seg**2)+1e-12); i=int(np.argmax(nn)); return i/SR,nn[i]
lh=locate(hook[SR:SR+SR],comp[:12*SR]); lh=(lh[0]-1.0,lh[1])
lb=locate(cue[3*SR:4*SR],comp); lb=(lb[0]-3.0,lb[1])
print('H67 hook offset %.4f corr %.3f ; body offset %.4f corr %.3f'%(lh[0],lh[1],lb[0],lb[1]))
F=int(0.005*SR)
def env(x):
    n=len(x)//F; return 20*np.log10(np.sqrt((x[:n*F].reshape(n,F)**2).mean(axis=1))+1e-9)
eh=env(hook); ec=env(cue)
for th in (-35,-40,-45,-50):
    he=(np.where(eh>th)[0][-1]+1)*0.005+lh[0]; bs=np.where(ec>th)[0][0]*0.005+lb[0]
    print('H67 thr %d: hook voice ends %.3f ; body starts %.3f ; gap %.3f'%(th,he,bs,bs-he))
print('H67 hook env last 0.3s',[round(float(v)) for v in eh[-60:]])
print('H67 cue env first 0.3s',[round(float(v)) for v in ec[:60]])
print('H67 body start in comp %.3f ; comp - (hook+cuerpo) = %.3f'%(lb[0],len(comp)/SR-(len(hook)+len(cue))/SR))
