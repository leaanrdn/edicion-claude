import numpy as np, subprocess
from numpy.fft import rfft, irfft
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
SR = 48000
c = np.load(D+"comp_aud.npy").astype(np.float64)
h = np.load(D+"hook_aud.npy").astype(np.float64)
a = c[:int(9*SR)]
n = 1 << 20
r = irfft(rfft(a, n)*np.conj(rfft(h, n)), n)
k = int(np.argmax(r[:SR*2])); print("lag hook en comp (s)", k/SR, "corr norm", r[k]/np.sqrt((a[k:k+len(h)]**2).sum()*(h**2).sum()))
# también hook izq/der
for ch in (0, 1):
    p = subprocess.run(["ffmpeg","-v","error","-i","C:/Users/user/Downloads/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR-V2/FOUNDER-H68-R1-REVERTIR-ad6.mp4","-af",f"pan=mono|c0=c{ch}","-ar","48000","-f","f32le","-"],capture_output=True)
    x = np.frombuffer(p.stdout, np.float32).astype(np.float64)
    r = irfft(rfft(a, n)*np.conj(rfft(x, n)), n)
    k = int(np.argmax(r[:SR*2])); print("canal", ch, "rms", np.sqrt((x**2).mean()), "lag", k/SR, "corr", r[k]/np.sqrt((a[k:k+len(x)]**2).sum()*(x**2).sum()))
# envolventes por 0.25 s
def env(x, w=SR//4): return [round(20*np.log10(np.sqrt((x[i:i+w]**2).mean())+1e-9),1) for i in range(0, len(x)-w+1, w)]
print("env comp 0-9 s", env(c[:9*SR]))
print("env hook     ", env(h))
