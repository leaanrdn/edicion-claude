import numpy as np, subprocess
from numpy.fft import rfft, irfft
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
SR = 48000
c = np.load(D+"a_comp.npy"); h = np.load(D+"a_hook.npy"); b = np.load(D+"a_body.npy")
r = subprocess.run(["ffmpeg","-v","error","-i","C:/Users/user/Downloads/EdicionClaude/MUSIC/monton/HappyTimeStores.WAV","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True)
m = np.frombuffer(r.stdout, np.float32); np.save(D+"a_song.npy", m)
print("song len", len(m)/SR)
# reconstruct voice at comp timeline
v = np.zeros_like(c)
oh = int(0.0099*SR); ob = int(5.110*SR)
v[oh:oh+len(h)] = h[:len(c)-oh]
# crossfade region: body overrides after ob
n = min(len(b), len(c)-ob)
v[ob:ob+n] = b[:n]
# hook voice before ob stays (hook tail small)
# per-0.5s least squares gain, residual
res = c.copy()
seg = SR//2
gains = []
for i in range(0, len(c)-seg, seg):
    x = v[i:i+seg]; y = c[i:i+seg]
    den = (x*x).sum()
    g = (x*y).sum()/den if den > 1e-6 else 0
    gains.append(g)
    res[i:i+seg] = y - g*x
gains = np.array(gains)
print("voice gain (comp/standalone) median %.3f min %.3f max %.3f" % (np.median(gains), gains.min(), gains.max()))
print(" gains first 14:", np.round(gains[:14],3))
np.save(D+"a_res.npy", res)
# xcorr of residual 6s windows with the song, search lag over entire song
def best(win, t0):
    seg = res[int(t0*SR):int((t0+6)*SR)]
    seg = seg - seg.mean()
    n = 1 << (len(m)+len(seg)).bit_length()
    X = rfft(m, n); R = rfft(seg, n)
    cc = irfft(X*np.conj(R), n)[:len(m)-len(seg)+1]
    # normalize by local energy
    e = np.cumsum(np.concatenate([[0], m.astype(np.float64)**2]))
    loc = np.sqrt(np.maximum(e[len(seg):len(seg)+len(cc)] - e[:len(cc)], 1e-9)) * np.sqrt((seg**2).sum())
    nc = cc/loc
    k = int(np.argmax(nc))
    return k/SR, nc[k]
print("window t0 -> song offset (song_time - comp_time), ncc")
for t0 in [0.2, 6, 12, 18, 24, 30, 36, 42, 48, 54, 55.9]:
    s, nc = best(None, t0)
    print(" comp %.1f..%.1f -> song %.3f  offset %.3f  ncc %.3f" % (t0, t0+6, s, s-t0, nc))
