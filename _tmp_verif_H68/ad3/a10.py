import numpy as np, wave
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
sr=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
mus=rd('mus'); resid=np.load(D+'resid.npy'); comp=rd('comp')
off=-0.005; o=int(round(off*sr))
def g(a,b):
    i0=int(a*sr); i1=int(b*sr)
    w=resid[i0:i1]; m=mus[i0+o:i1+o]
    return (w*m).sum()/(m*m).sum()
print('gain by 1s windows (rel. to music WAV; 1.0=0 dB)')
for a in range(1,63):
    gg=g(a,a+1); print(a,round(gg,3),round(20*np.log10(abs(gg)+1e-9),1),end=' | ')
print()
print('fade last 8 s, 0.5 s windows:')
for a in np.arange(55.5,63.5,0.5):
    gg=g(a,a+0.5); print(round(a,1),round(gg,3),round(20*np.log10(abs(gg)+1e-9),1),end=' | ')
print()
print('comp tail rms per 0.1 s (last 1.2 s):',[round(20*np.log10(np.sqrt((comp[int(t*sr):int((t+0.1)*sr)]**2).mean())+1e-9),1) for t in np.arange(62.4,63.6,0.1)])
print('abs last sample',comp[-50:].round(4)[:5], 'peak last 20ms',np.abs(comp[-960:]).max())
# music segment ref gain from audio at start (first 0.3 s of comp)
print('comp first 0.3s rms dB',20*np.log10(np.sqrt((comp[:int(0.3*sr)]**2).mean())+1e-9),' music first 0.3s rms dB',20*np.log10(np.sqrt((mus[:int(0.3*sr)]**2).mean())+1e-9))
# music file section used: LUFS later via ffmpeg
