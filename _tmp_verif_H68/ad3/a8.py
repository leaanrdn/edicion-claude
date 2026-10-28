import numpy as np, wave
from numpy.fft import rfft, irfft
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad3/'
sr=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
comp=rd('comp'); hook=rd('hook'); cu=rd('cuerpo'); mus=rd('mus')
def xc(a,b):
    n=1<<int(np.ceil(np.log2(len(a)+len(b))))
    c=irfft(rfft(a,n)*np.conj(rfft(b,n)),n)
    k=int(np.argmax(c[:len(a)-len(b)+1])); return k
lag_h=xc(comp[:int(8*sr)],hook[int(0.5*sr):int(6.5*sr)])-int(0.5*sr)
lag_c=xc(comp[int(8*sr):int(40*sr)],cu[int(1.5*sr):int(30*sr)])+int(8*sr)-int(1.5*sr)
print('lag hook samples',lag_h,round(lag_h/sr,4),'lag cuerpo',lag_c,round(lag_c/sr,4))
# stem projected onto comp timeline
stem=np.zeros_like(comp)
hs=hook[:max(0,len(comp)-lag_h)];
# hook: only up to its end; cuerpo from lag_c
n=min(len(hook),len(comp)-lag_h); stem[lag_h:lag_h+n]=hook[:n]
n=min(len(cu),len(comp)-lag_c); stem2=np.zeros_like(comp); stem2[lag_c:lag_c+n]=cu[:n]
print('hook end in comp (s)',(lag_h+len(hook))/sr,'cuerpo start in comp',lag_c/sr,'cuerpo end in comp',(lag_c+len(cu))/sr,'comp end',len(comp)/sr)
stem_all=stem.copy()
# overlap?
ov=(lag_h+len(hook))-lag_c
print('overlap hook/cuerpo audio samples',ov)
stem_all[lag_c:lag_c+len(cu)]+=cu[:len(comp)-lag_c]
# voice activity from stems: rms 10ms
def act(x,thr_db=-45,win=0.01):
    w=int(win*sr); nfr=len(x)//w
    r=np.sqrt((x[:nfr*w].reshape(nfr,w)**2).mean(1)+1e-12)
    return 20*np.log10(r)
ah=act(hook); ac=act(cu)
voice_h=np.where(ah>-45)[0]; voice_c=np.where(ac>-45)[0]
print('hook voice first/last (s, 10ms thr -45dB):',voice_h[0]*0.01,(voice_h[-1]+1)*0.01,' hook len',len(hook)/sr)
print('cuerpo voice first/last:',voice_c[0]*0.01,(voice_c[-1]+1)*0.01,' cuerpo len',len(cu)/sr)
for thr in (-40,-35,-50):
    vh=np.where(ah>thr)[0]; vc=np.where(ac>thr)[0]
    he=lag_h/sr+(vh[-1]+1)*0.01; cs=lag_c/sr+vc[0]*0.01
    print('thr',thr,'hook voice end comp t',round(he,3),'cuerpo voice start comp t',round(cs,3),'costura audio',round(cs-he,3))
# spectral-ish: also use band 100-4000? skip
# fit gain per 0.5 s and residual
resid=np.zeros_like(comp); gains=[]
w=int(0.5*sr)
for i in range(0,len(comp)-w,w):
    s=stem_all[i:i+w]; c=comp[i:i+w]
    d=(s*s).sum()
    if d>1e-3:
        a=(s*c).sum()/d; resid[i:i+w]=c-a*s; gains.append((i/sr,a))
    else:
        resid[i:i+w]=c
g=np.array(gains)
print('voice gain stem->comp (dB) hook region(t<6.6):',round(20*np.log10(np.median(g[g[:,0]<6.5,1])),2),' cuerpo region:',round(20*np.log10(np.median(g[(g[:,0]>7.5)&(g[:,0]<57),1])),2))
np.save(D+'resid.npy',resid)
# residual rms over time in 1 s
for t in range(0,64,4):
    seg=resid[t*sr:(t+1)*sr]
    if len(seg): print('t',t,'resid rms dB',round(20*np.log10(np.sqrt((seg**2).mean())+1e-9),1),end=' | ')
print()
