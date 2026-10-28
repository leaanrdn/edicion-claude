import numpy as np, subprocess
from numpy.fft import rfft, irfft
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
SR = 48000
c = np.load(D+"comp_aud.npy").astype(np.float64)
h = np.load(D+"hook_aud.npy").astype(np.float64)
q = np.load(D+"cuer_aud.npy").astype(np.float64)
print("lens s", len(c)/SR, len(h)/SR, len(q)/SR)

def xlag(a, b, maxlag):
    # lag s.t. a[n+lag] ~ b[n]
    n = 1 << int(np.ceil(np.log2(len(a)+len(b))))
    A = rfft(a, n); B = rfft(b, n)
    r = irfft(A*np.conj(B), n)
    lags = np.concatenate([np.arange(0, maxlag+1), np.arange(-maxlag, 0)])
    vals = np.concatenate([r[0:maxlag+1], r[n-maxlag:n]])
    k = np.argmax(vals)
    return int(lags[k])

# cuerpo en completo: lag
seg = q[SR*20:SR*30]
l = xlag(c[SR*20:SR*40], seg, SR*10) if False else None
# search near expected 7.433*SR
exp = int(round(223/30*SR))
w0 = SR*20
a = c[w0+exp-SR//2: w0+exp-SR//2+SR*12]
b = q[w0:w0+SR*10]
n = 1 << 21
r = irfft(rfft(a, n)*np.conj(rfft(b, n)), n)
lag = int(np.argmax(r[:SR])) - 0
lag_samples = lag - SR//2 + exp
print("cuerpo offset en comp (s):", lag_samples/SR, "esperado", exp/SR)
off = lag_samples
# ganancia y residuo en el cuerpo (zona 10..50 s del cuerpo)
def fit(x, y):
    g = float(np.dot(x, y)/np.dot(y, y)); res = x - g*y
    return g, res
m0, m1 = SR*12, SR*30
g, res = fit(c[off+m0:off+m1], q[m0:m1])
print("ganancia voz cuerpo en comp:", g, "=", 20*np.log10(g), "dB; residuo rms/voz rms", np.sqrt((res**2).mean())/np.sqrt(((g*q[m0:m1])**2).mean()))
# hook en comp
hh = h
g_h, res_h = fit(c[:len(h)-SR//10], hh[:len(h)-SR//10])
print("ganancia hook en comp", g_h, 20*np.log10(abs(g_h)))
# residuo completo = comp - g*cuerpo(desplazado) (en cuerpo) ; comp - g_h*hook (en hook)
resid = c.copy()
n_q = len(q)
end = min(len(c), off+n_q)
resid[off:end] = c[off:end] - g*q[:end-off]
resid[:len(h)] = c[:len(h)] - g_h*h
np.save(D+"resid.npy", resid.astype(np.float32))
print("resid rms global dB", 20*np.log10(np.sqrt((resid**2).mean())))
# musica
p = subprocess.run(["ffmpeg","-v","error","-i","C:/Users/user/Downloads/EdicionClaude/MUSIC/monton/Chill Coffee Groove.WAV","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True)
m = np.frombuffer(p.stdout, np.float32).astype(np.float64)
np.save(D+"music.npy", m.astype(np.float32))
print("music len", len(m)/SR)
# resid rms por segundos
rs = [20*np.log10(np.sqrt((resid[i*SR:(i+1)*SR]**2).mean())+1e-9) for i in range(int(len(c)/SR))]
print("resid dB por s:", [round(x,1) for x in rs])
