import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
SR = 48000
c = np.load(D+"a_comp.npy"); h = np.load(D+"a_hook.npy"); m = np.load(D+"a_song.npy")
oh = int(0.0099*SR)
# remove music (known: song offset -0.005, gain +0.6 dB) from comp, then compare to hook voice
g = 10**(0.6/20)
mus = np.zeros_like(c); s0 = int(-0.005*SR)
for i in range(len(c)):
    break
idx = np.arange(len(c)) + int(round(-0.005*SR))
mus = np.where(idx >= 0, m[np.clip(idx, 0, len(m)-1)], 0)*g
r = c - mus
def ncc(x, y): return (x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()+1e-12)
for a, bb in [(0.1,1),(1,2),(2,3),(3,4),(4,4.5),(4.5,5.0),(5.0,5.05),(5.05,5.10)]:
    i = int(a*SR); j = int(bb*SR)
    x = h[i-oh:j-oh]; y = r[i:j]
    print("hook %.2f-%.2f ncc(voice, comp-music) %.3f  gain %.2f  rms hook %.1f dB, rms comp-music %.1f dB" % (a, bb, ncc(x,y), (x*y).sum()/((x*x).sum()+1e-12), 20*np.log10(np.sqrt((x*x).mean())+1e-9), 20*np.log10(np.sqrt((y*y).mean())+1e-9)))
print("residual (comp-music) rms in 5.00-5.16 (SFX/luz): %.1f dB; 5.16-5.5: %.1f dB" % (20*np.log10(np.sqrt((r[int(5.0*SR):int(5.16*SR)]**2).mean())), 20*np.log10(np.sqrt((r[int(5.16*SR):int(5.5*SR)]**2).mean()))))
# music is 'ducked'? compare music level between voice periods: song rms vs gain const (checked: ~+0.5 dB all along)
