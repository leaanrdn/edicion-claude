import numpy as np, subprocess
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
SR = 48000; LAG = -239
res = np.load(D+"resid2.npy").astype(np.float64)
m = np.load(D+"music.npy").astype(np.float64)
def gm(a, b):
    i, j = max(int(a*SR), -LAG), int(b*SR)
    x = res[i:j]; y = m[i+LAG:j+LAG]
    return float(np.dot(x, y)/np.dot(y, y)), float(np.dot(x,y)/np.sqrt((x**2).sum()*(y**2).sum()+1e-20))
def pr(a, b, st):
    for t in np.arange(a, b, st):
        g, c = gm(t, t+st)
        print(f" t={t:6.2f} g={20*np.log10(abs(g)+1e-9):6.1f} dB corr={c:.2f}")
print("inicio"); pr(0.0, 2.0, 0.25)
print("union"); pr(6.5, 8.5, 0.25)
print("fin"); pr(60.0, 64.0, 0.25)
# musica escalada a su ganancia mediana, LUFS
g_med = float(np.median([gm(a, a+2)[0] for a in range(12, 56, 2)]))
print("g mediana", g_med, 20*np.log10(g_med))
seg = (g_med*m[-LAG:-LAG+int(64.32*SR)]).astype(np.float32)
seg.tofile(D+"music_scaled.f32")
p = subprocess.run(["ffmpeg","-nostats","-f","f32le","-ar","48000","-ac","1","-i",D+"music_scaled.f32","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True)
print([l.strip() for l in p.stderr.splitlines() if "I:" in l][-1:], [l.strip() for l in p.stderr.splitlines() if "Peak:" in l][-1:])
# musica nativa en pista 0..60 s LUFS (ganancia 1)
(m[:60*SR]).astype(np.float32).tofile(D+"music_native.f32")
p = subprocess.run(["ffmpeg","-nostats","-f","f32le","-ar","48000","-ac","1","-i",D+"music_native.f32","-af","ebur128","-f","null","-"],capture_output=True,text=True)
print("pista nativa", [l.strip() for l in p.stderr.splitlines() if "I:" in l][-1:])
# estable por tramos (dB rel.) cada 5 s
print("g por 5 s:", [round(20*np.log10(abs(gm(a, a+5)[0])+1e-9),1) for a in range(0, 60, 5)])
