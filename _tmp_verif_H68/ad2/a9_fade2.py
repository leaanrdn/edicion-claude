import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
SR = 48000
c = np.load(D+"a_comp.npy"); m = np.load(D+"a_song.npy")
off = -0.005
print("fade: per 0.1 s from 60.0 to 62.0, gain vs song (dB) and rms dB")
out = []
for t0 in np.arange(60.0, 61.95, 0.1):
    i = int(t0*SR); n = int(0.1*SR)
    y = c[i:i+n]; x = m[int((t0+off)*SR): int((t0+off)*SR)+n]
    n = min(len(x), len(y)); x = x[:n]; y = y[:n]
    g = (x*y).sum()/(x*x).sum()
    out.append("%.1f:%.1f" % (t0, 20*np.log10(abs(g)+1e-9)))
print(" ".join(out))
print("last samples abs max (last 10 ms):", np.abs(c[-480:]).max(), " last 100 ms rms dB", 20*np.log10(np.sqrt((c[-4800:]**2).mean())+1e-9))
# silence/gaps in the comp (voice region) >0.25 s below -50 dB, 10 ms env
w=480; n=len(c)//w; e = 20*np.log10(np.sqrt((c[:n*w].reshape(n,w)**2).mean(1))+1e-9)
low = e < -45
print("comp frames <-45 dB:", np.where(low)[0][:20]/100)
