import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
SR = 48000
c = np.load(D+"a_comp.npy"); h = np.load(D+"a_hook.npy"); b = np.load(D+"a_body.npy")
v = np.zeros_like(c)
oh = int(0.0099*SR); ob = int(5.110*SR)
v[oh:oh+len(h)] = h[:len(c)-oh]
n = min(len(b), len(c)-ob); v[ob:ob+n] = b[:n]
w = int(0.1*SR)
bad = []
for i in range(0, len(c)-w, w):
    x = v[i:i+w]; y = c[i:i+w]
    ex = np.sqrt((x*x).mean())
    if ex < 0.003: continue
    ncc = (x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum())
    g = (x*y).sum()/(x*x).sum()
    if ncc < 0.9 or g < 0.7 or g > 1.4: bad.append((round(i/SR,1), round(float(ncc),2), round(float(g),2)))
print("0.1 s windows with voice where comp deviates (t, ncc, gain):", bad)
# explicit join region 4.9..5.5
for t in np.arange(4.9, 5.5, 0.1):
    i = int(t*SR); x = v[i:i+w]; y = c[i:i+w]
    print("  %.1f ncc %.2f gain %.2f rmsx %.1f dB rmsy %.1f dB" % (t, (x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()+1e-12), (x*y).sum()/((x*x).sum()+1e-12), 20*np.log10(np.sqrt((x*x).mean())+1e-9), 20*np.log10(np.sqrt((y*y).mean())+1e-9)))
# voice RMS (speech frames only) hook vs body, in comp
def vr(x):
    e = x.reshape(-1, 480).mean(1) if False else None
def speech_rms(x):
    n = len(x)//480; fr = x[:n*480].reshape(n, 480); r = np.sqrt((fr**2).mean(1)); m = r > 10**(-40/20)
    return 20*np.log10(np.sqrt((fr[m]**2).mean()))
print("speech rms dB in comp: hook (0.1-5.0) %.1f, body (5.2-55.8) %.1f ; standalone hook %.1f body %.1f" % (
  speech_rms(c[int(0.1*SR):int(5.0*SR)]), speech_rms(c[int(5.2*SR):int(55.8*SR)]), speech_rms(h[int(0.1*SR):int(5.0*SR)]), speech_rms(b[:int(50.7*SR)])))
