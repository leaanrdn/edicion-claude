import numpy as np, subprocess
from numpy.fft import rfft, irfft
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
SR = 48000
res = np.load(D+"resid2.npy").astype(np.float64)
m = np.load(D+"music.npy").astype(np.float64)
def best_lag(a, b, maxlag=3000):
    # res[a:b] ~ g * m[a+lag : b+lag]
    x = res[int(a*SR):int(b*SR)]; n = 1<<20
    y = m[int(a*SR)-maxlag:int(b*SR)+maxlag]
    r = irfft(rfft(y, n)*np.conj(rfft(x, n)), n)[:2*maxlag+1]
    k = int(np.argmax(r)); lag = k-maxlag
    ys = m[int(a*SR)+lag:int(b*SR)+lag]
    g = float(np.dot(x, ys)/np.dot(ys, ys)); c = float(np.dot(x, ys)/np.sqrt((x**2).sum()*(ys**2).sum()))
    return lag, g, c
for a in [1,3,5,8,10,15,20,25,30,35,40,45,50,55,58,60]:
    lag, g, c = best_lag(a, a+2)
    print(f"t={a:3d}-{a+2} lag={lag/SR*1000:7.2f} ms  g={20*np.log10(abs(g)+1e-9):6.1f} dB corr={c:.2f}")
