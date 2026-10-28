import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
SR = 48000
c = np.load(D+"a_comp.npy"); m = np.load(D+"a_song.npy"); b = np.load(D+"a_body.npy")
off = -0.005
def gain(t0, w):
    i = int(t0*SR); n = int(w*SR)
    y = c[i:i+n]; x = m[int((t0+off)*SR): int((t0+off)*SR)+n]
    n = min(len(x), len(y)); x = x[:n]; y = y[:n]
    g = (x*y).sum()/(x*x).sum()
    ncc = (x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum())
    return g, ncc
print("music gain fits (comp/song) from 49 s on, per 0.5 s: t, gain dB, ncc, rms comp dB")
for t0 in np.arange(49, 62.0, 0.5):
    g, ncc = gain(t0, 0.5)
    rms = 20*np.log10(np.sqrt((c[int(t0*SR):int((t0+0.5)*SR)]**2).mean())+1e-9)
    print("  %.1f  %6.1f dB  ncc %.3f  rms %.1f" % (t0, 20*np.log10(abs(g)+1e-9), ncc, rms))
# voice end in body (>-40 dB) = body time 50.74 ; comp = +5.110
print("voice end comp ~ %.2f" % (50.74+5.11))
# gain over time in clean (no voice) stretches only exist at end. check gain at several mid points estimated by LS regardless of voice
print("mid-video music gain estimates (voice-contaminated, LS over 4 s):")
for t0 in (1, 8, 15, 22, 29, 36, 43, 47):
    g, ncc = gain(t0, 4.0); print("  %d  %.1f dB ncc %.2f" % (t0, 20*np.log10(abs(g)+1e-9), ncc))
