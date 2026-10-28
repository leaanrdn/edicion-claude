import numpy as np, wave
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
sr=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16)
for n in ('comp','comp67','cuerpo','hook'):
    r=rd(n); x=r.astype(np.float64)/32768
    print(n,'samples at |x|>=32767:',int((np.abs(r)>=32767).sum()),'>=0.99FS:',int((np.abs(x)>=0.99).sum()),'peak',round(20*np.log10(np.abs(x).max()),2),'dBFS')
    d2=np.abs(np.diff(x,2)); w=48
    e=np.array([d2[i:i+w].max() for i in range(0,len(d2)-w,w)]); t=np.arange(len(e))*w/sr
    loc=np.array([np.median(e[max(0,i-250):i+250]) for i in range(len(e))]); ratio=e/(loc+1e-6)
    idx=np.argsort(ratio)[::-1][:3]
    print('  top click-like:',[(round(float(t[i]),3),round(float(ratio[i]),0)) for i in idx])
# endcard asset audio click around 0.9 s?
