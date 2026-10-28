import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
sr=48000
def la(k): return np.fromfile(D+k+".pcm",dtype=np.float32)
ac, mu = la("comp"), la("music")
n=len(ac)/sr
print("comp audio dur",n)
# ratio of comp / music rms per 100 ms in last 3 s
mo=int(round(-0.005*sr))
print("t  comp_dB  music_dB  gain")
for t in np.arange(60.0,n-0.05,0.25):
    s=int(t*sr); e=int((t+0.25)*sr)
    if e>len(ac): e=len(ac)
    x=ac[s:e]; y=mu[s+mo:e+mo]
    g=(x*y).sum()/((y*y).sum()+1e-12)
    print("%.2f %6.1f %6.1f %.3f"%(t,20*np.log10(np.sqrt((x**2).mean())+1e-9),20*np.log10(np.sqrt((y**2).mean())+1e-9),g))
# last 100 ms envelope
print("last 300ms per 20ms dB:", [round(20*np.log10(np.sqrt((ac[i:i+960]**2).mean())+1e-9),1) for i in range(len(ac)-14400,len(ac)-960,960)])
print("last sample abs", np.abs(ac[-100:]).max(), "first 50 ms rms", np.sqrt((ac[:2400]**2).mean()))
