import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
def lv(k): return np.fromfile(D+k+".gray",dtype=np.uint8).reshape(-1,192,108).astype(np.float32)
def la(k): return np.fromfile(D+k+".pcm",dtype=np.float32)
c, h, b = lv("comp"), lv("hook"), lv("body")
def mad(x,y): return float(np.abs(x-y).mean())
# hook vs completo frame a frame
print("HOOK vs COMP frames 0..N: mad")
dh = [mad(c[i],h[i]) for i in range(len(h))]
print("hook max mad", max(dh), "mean", np.mean(dh), "n>3:", [ (i,round(d,2)) for i,d in enumerate(dh) if d>3][:20])
# find offset of body in comp: scan
best=None
for off in range(len(h)-30, len(h)+30):
    n=min(len(b), len(c)-off)
    idx=np.linspace(0,n-1,12).astype(int)
    m=np.mean([mad(c[off+i],b[i]) for i in idx])
    if best is None or m<best[0]: best=(m,off)
    if off in (len(h)-1,len(h),len(h)+1): print("off",off,"m",m)
print("best off", best, "= s", best[1]/30)
off=best[1]
# comp frames beyond hook and body: sample 12 points
n=min(len(b), len(c)-off)
print("n compared", n, "len body", len(b), "comp tail beyond body", len(c)-off-len(b))
mads=np.array([mad(c[off+i],b[i]) for i in range(n)])
print("body vs comp mad mean", mads.mean(), "max", mads.max(), "frames >2:", np.where(mads>2)[0][:40])
for i in np.linspace(0,n-1,12).astype(int): print("  body f",i,"t",round(i/30,2),"comp f",off+i,"mad",round(mads[i],3))
# hook points
for i in np.linspace(0,len(h)-1,6).astype(int): print("  hook f",i,"mad",round(dh[i],3))
# audio: hook region and body region alignment
ac, ah, ab = la("comp"), la("hook"), la("body")
sr=48000
# hook audio in comp (voice + music?) compare correlation
def corr(x,y):
    x=x-x.mean(); y=y-y.mean()
    return float((x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()+1e-12))
print("audio hook len", len(ah)/sr, "body len", len(ab)/sr, "comp", len(ac)/sr)
# body audio start in comp: cross-correlate via FFT on first 5 s after expected
exp=off/30
seg=ab[sr*1:sr*6]
win=ac[int((exp-0.5)*sr):int((exp+7.5)*sr)]
from numpy.fft import rfft, irfft
N=len(win)+len(seg)
X=rfft(win,N)*np.conj(rfft(seg,N)); cc=irfft(X,N)[:len(win)-len(seg)]
k=int(np.argmax(cc)); print("body audio start in comp (s, from seg at 1s):", (exp-0.5)+k/sr-1.0, "expected", exp)
seg=ah[sr*1:sr*5]
win=ac[0:int(8*sr)]
N=len(win)+len(seg)
X=rfft(win,N)*np.conj(rfft(seg,N)); cc=irfft(X,N)[:len(win)-len(seg)]
k=int(np.argmax(cc)); print("hook audio start in comp:", k/sr-1.0)
