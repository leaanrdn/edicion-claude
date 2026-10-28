import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
SR = 48000
c = np.load(D+"a_comp.npy"); h = np.load(D+"a_hook.npy"); b = np.load(D+"a_body.npy"); g = np.load(D+"a_h67.npy")
def env(x, w=480):
    n = len(x)//w
    return np.sqrt((x[:n*w].reshape(n, w)**2).mean(1)+1e-12)
def db(v): return 20*np.log10(v+1e-12)
eh, eb = env(h), env(b)
print("hook env dB per 0.5s:", [round(float(db(eh[i:i+50].mean())),1) for i in range(0, len(eh), 50)])
print("body first 3 s env dB per 0.25s:", [round(float(db(eb[i:i+25].mean())),1) for i in range(0, 300, 25)])
print("body last 8 s env dB per 0.5s:", [round(float(db(eb[i:i+50].mean())),1) for i in range(len(eb)-800, len(eb)-50, 50)])
# speech threshold
thr = -40
sp = db(eh) > thr
idx = np.where(sp)[0]
print("hook speech >-40dB: first %.2f last %.2f" % (idx[0]/100, idx[-1]/100))
spb = db(eb) > thr; ib = np.where(spb)[0]
print("body speech >-40dB: first %.2f last %.2f" % (ib[0]/100, ib[-1]/100))
# gaps in body > 0.3s
gaps = []
prev = None
for i in ib:
    if prev is not None and i-prev > 30: gaps.append((prev/100, i/100))
    prev = i
print("body gaps >0.3s:", gaps[:20], len(gaps))
# audio offset comp vs body: xcorr around 5.1 s using chunk of body voice 10-14 s
from numpy.fft import rfft, irfft
def xc(a, ref, start_guess):
    # find lag of ref in a near guess
    seg = a[int((start_guess-0.5)*SR): int((start_guess+0.5)*SR)+len(ref)]
    n = 1 << (len(seg)+len(ref)).bit_length()
    X = rfft(seg, n); R = rfft(ref, n)
    cc = irfft(X*np.conj(R), n)[:len(seg)-len(ref)+1]
    k = int(np.argmax(cc))
    return (start_guess-0.5) + k/SR, cc[k]/np.sqrt((ref**2).sum()*(seg[k:k+len(ref)]**2).sum())
for t0 in (10, 20, 30, 40, 50):
    ref = b[int(t0*SR): int((t0+3)*SR)]
    off, cor = xc(c, ref, 5.1+t0)
    print("body t=%d..%d -> comp at %.4f (offset %.4f) ncc %.3f" % (t0, t0+3, off, off-t0, cor))
# hook voice vs comp
ref = h[int(1*SR): int(3*SR)]
off, cor = xc(c, ref, 1.0); print("hook 1-3 s -> comp %.4f ncc %.3f" % (off, cor))
