import numpy as np, wave
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
sr=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
x=rd('comp')
def env(a,b,step=0.01): return [round(20*np.log10(np.sqrt((x[int(t*sr):int((t+step)*sr)]**2).mean())+1e-9)) for t in np.arange(a,b,step)]
print('comp rms 10 ms 6.55-6.90:',env(6.55,6.90))
# click: second difference energy per 1 ms
d2=np.abs(np.diff(x,2))
w=48
e=np.array([d2[i:i+w].max() for i in range(0,len(d2)-w,w)])
t=np.arange(len(e))*w/sr
med=np.median(e)
# local median in 0.5 s
loc=np.array([np.median(e[max(0,i-250):i+250]) for i in range(len(e))])
ratio=e/(loc+1e-6)
idx=np.argsort(ratio)[::-1][:8]
print('top click-like 1ms blocks (t, max|d2|, ratio vs local median):',[(round(float(t[i]),3),round(float(e[i]),4),round(float(ratio[i]),1)) for i in idx])
u=(t>6.4)&(t<7.0)
print('union window 6.4-7.0 max ratio',round(float(ratio[u].max()),1),'at',round(float(t[u][ratio[u].argmax()]),3))
# clipping
print('peak comp',np.abs(x).max().round(3))
# voice-level hook vs cuerpo in comp with ebur128-like approx: use ffmpeg later
