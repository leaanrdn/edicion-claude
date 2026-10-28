import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
sr=48000
def la(k): return np.fromfile(D+k+".pcm",dtype=np.float32)
ac, ah, ab, mu = la("comp"), la("hook"), la("body"), la("music")
v=np.zeros(len(ac),dtype=np.float32)
oh=int(round(0.0149*sr)); ob=int(round(7.4766*sr))
v[oh:oh+len(ah)]=ah[:len(ac)-oh]
n=min(len(ab),len(ac)-ob); v[ob:ob+n]=ab[:n]
mo=int(round(-0.005*sr))  # music_t = comp_t - 0.005 -> music sample index = comp_idx + mo
m=np.zeros(len(ac),dtype=np.float32)
for i in range(len(ac)):
    pass
idx=np.arange(len(ac))+mo
ok=(idx>=0)&(idx<len(mu))
m[ok]=mu[idx[ok]]
W=sr  # 1 s
print("t(s)  voice_gain  music_gain  music_dB(comp-equivalent)  resid_rms_dB  corr(resid,music)")
rows=[]
for s in range(0,len(ac)-W+1,W):
    y=ac[s:s+W]; A=np.vstack([v[s:s+W],m[s:s+W]]).T
    # if voice silent in window the regression is ill-conditioned; ridge
    coef,res,rk,sv=np.linalg.lstsq(A,y,rcond=None)
    pred=A@coef; r=y-pred
    mg=coef[1]
    mdb=20*np.log10(abs(mg)*np.sqrt((m[s:s+W]**2).mean())+1e-9)
    rdb=20*np.log10(np.sqrt((r**2).mean())+1e-9)
    c=np.corrcoef(y-coef[0]*v[s:s+W], m[s:s+W])[0,1]
    rows.append((s/sr,coef[0],mg,mdb,rdb,c))
    print("%5.1f  %6.3f  %6.3f  %6.1f  %6.1f  %6.3f"%rows[-1])
