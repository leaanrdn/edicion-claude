import numpy as np, wave
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
sr=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
for n in ('comp','comp67'):
    x=rd(n); T=len(x)/sr
    print(n,'len',round(T,3))
    env=[]
    for t in np.arange(T-4.0,T-0.05,0.25):
        s=x[int(t*sr):int((t+0.25)*sr)]
        env.append((round(t-T,2),round(20*np.log10(np.sqrt((s**2).mean())+1e-9),1)))
    print(' rms dB per 0.25 s (t rel. end):',env)
    # fine last 1.5 s per 0.1
    env=[round(20*np.log10(np.sqrt((x[int(t*sr):int((t+0.1)*sr)]**2).mean())+1e-9),1) for t in np.arange(T-1.5,T-0.09,0.1)]
    print(' last 1.5 s per 0.1:',env)
    # voice end: last time > -35 dB 10ms before the endcard? print rms 1s windows from T-12
    print(' rms 1 s windows last 12 s:',[round(20*np.log10(np.sqrt((x[int(t*sr):int((t+1)*sr)]**2).mean())+1e-9),1) for t in np.arange(int(T)-12,int(T))])
