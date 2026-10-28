import numpy as np, subprocess
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
SR = 48000
res = np.load(D+"resid2.npy").astype(np.float64)
m = np.load(D+"music.npy").astype(np.float64)
def gm(a, b):
    x = res[int(a*SR):int(b*SR)]; y = m[int(a*SR):int(b*SR)]
    return float(np.dot(x, y)/np.dot(y, y)), float(np.dot(x,y)/np.sqrt((x**2).sum()*(y**2).sum()))
print("ganancia musica (dB) y corr a offset 0:")
for a in [0,0.5,1,2,3,4,5,6,7,8,10,15,20,30,40,50,55,58,60]:
    g, c = gm(a, a+1)
    print(f" t={a:5.1f} g={20*np.log10(abs(g)+1e-9):6.1f} dB  corr={c:.2f}")
print("fade final (ventanas 0.25 s):")
for a in np.arange(60.0, 64.25, 0.25):
    g, c = gm(a, a+0.25)
    print(f" t={a:6.2f} g={20*np.log10(abs(g)+1e-9):6.1f} dB corr={c:.2f}")
# nivel de musica: LUFS de la pista escalada por ganancia media 12..55
g_med = np.median([gm(a, a+2)[0] for a in range(12, 56, 2)])
print("g mediana", g_med, 20*np.log10(g_med))
seg = (g_med*m[:int(64.32*SR)]).astype(np.float32)
seg.tofile(D+"music_scaled.f32")
p = subprocess.run(["ffmpeg","-nostats","-f","f32le","-ar","48000","-ac","1","-i",D+"music_scaled.f32","-af","ebur128","-f","null","-"],capture_output=True,text=True)
print([l for l in p.stderr.splitlines() if "I:" in l][-1:])
# musica en la union: amplitud 7.0-8.0 cada 0.1 s
print("union: residuo rms por 0.1 s 6.8..8.4")
for a in np.arange(6.8, 8.4, 0.1):
    x = res[int(a*SR):int((a+0.1)*SR)]
    print(f" {a:.1f} {20*np.log10(np.sqrt((x**2).mean())+1e-9):6.1f}")
