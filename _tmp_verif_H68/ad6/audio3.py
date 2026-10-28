import numpy as np
from numpy.fft import rfft, irfft
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
SR = 48000
c = np.load(D+"comp_aud.npy").astype(np.float64)
h = np.load(D+"hook_aud.npy").astype(np.float64)
q = np.load(D+"cuer_aud.npy").astype(np.float64)
m = np.load(D+"music.npy").astype(np.float64)
lh = int(round(0.014917*SR)); lq = int(round(7.442958*SR))
def fit(x, y):
    g = float(np.dot(x, y)/np.dot(y, y)); return g, x-g*y
res = c.copy()
g_h, r_h = fit(c[lh:lh+len(h)], h)
res[lh:lh+len(h)] = r_h
res[:lh] = c[:lh]
print("g hook", g_h, 20*np.log10(g_h))
# cuerpo en dos mitades para ver si hay deriva de ganancia
n = len(q)
gs = []
for a in range(0, n-SR, SR*5):
    b = min(a+SR*5, n)
    if lq+b > len(c): break
    g, _ = fit(c[lq+a:lq+b], q[a:b]); gs.append(round(g,3))
print("g cuerpo por 5 s", gs)
end = min(len(c), lq+n)
g_q, r_q = fit(c[lq+SR*8:lq+SR*50], q[SR*8:SR*50])
print("g_q", g_q)
res[lq:end] = c[lq:end] - g_q*q[:end-lq]
# el hueco entre hook y cuerpo (luz) queda tal cual
np.save(D+"resid2.npy", res.astype(np.float32))
def db(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
print("resid dB/s:", [round(db(res[i*SR:(i+1)*SR]),1) for i in range(int(len(res)/SR))])
# correlacion contra musica: ventanas de 3 s, resample a 8k por promedio; busqueda de lag en toda la pista
def ds(x, k=6):
    L = len(x)//k*k; return x[:L].reshape(-1,k).mean(1)
mr = ds(m); sr2 = SR//6
rr = ds(res)
# filtro simple: quitar media
mr = mr-mr.mean()
N = 1<<21
M = rfft(mr, N)
out = []
for t0 in range(0, int(len(res)/SR)-3, 2):
    w = rr[t0*sr2:(t0+3)*sr2]
    w = w-w.mean()
    r = irfft(M*np.conj(rfft(w, N)), N)[:len(mr)-len(w)]
    # normalizar
    k = int(np.argmax(r))
    # norm corr
    seg = mr[k:k+len(w)]
    cn = float(np.dot(seg, w)/np.sqrt((seg**2).sum()*(w**2).sum()+1e-12))
    out.append((t0, k/sr2, t0-k/sr2, cn))
for t0, lag, d, cn in out: print("ventana", t0, "->pista", round(lag,2), "offset(comp-pista)", round(d,2), "corr", round(cn,2))
