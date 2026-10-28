import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
sr=48000
def la(k): return np.fromfile(D+k+".pcm",dtype=np.float32)
ac, ah, ab, mu = la("comp"), la("hook"), la("body"), la("music")
v=np.zeros(len(ac),dtype=np.float32)
oh=int(round(0.0149*sr)); ob=int(round(7.4766*sr))
v[oh:oh+len(ah)]=ah[:len(ac)-oh]
n=min(len(ab),len(ac)-ob); v[ob:ob+n]=ab[:n]
mo=int(round(-0.005*sr)); idx=np.arange(len(ac))+mo
m=np.zeros(len(ac),dtype=np.float32); ok=(idx>=0)&(idx<len(mu)); m[ok]=mu[idx[ok]]
# comp minus music (gain 1.08)
r=ac-1.08*m
W=int(0.1*sr)
nw=len(ac)//W
def db(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
missing=[];extra=[];corrs=[]
for i in range(nw):
    s=i*W; vs=v[s:s+W]; rs=r[s:s+W]
    dv=db(vs); dr=db(rs)
    if dv>-28 and dr<dv-8: missing.append((round(s/sr,2),round(dv,1),round(dr,1)))
    if dv<-45 and dr>-40: extra.append((round(s/sr,2),round(dv,1),round(dr,1)))
    if dv>-30:
        c=np.corrcoef(vs,rs)[0,1]; corrs.append((s/sr,c))
cs=np.array([c for _,c in corrs])
print("windows w/ voice:",len(cs),"corr(voice,comp-music) mean %.3f min %.3f p5 %.3f"%(cs.mean(),cs.min(),np.percentile(cs,5)))
print("low-corr windows (<0.8):",[(round(t,1),round(c,2)) for t,c in corrs if c<0.8][:20])
print("voice missing in comp:",missing)
print("extra sound in comp where source silent (excluding music-explained):",extra[:20])
# duplicate / repeated words at union: autocorrelation of comp voice residual near union: check if the hook's last 0.5s audio equals body's first 0.5s
a=r[int(6.9*sr):int(7.45*sr)]; b=r[int(7.52*sr):int(8.07*sr)]
print("corr last hook 0.55s vs first body 0.55s: %.3f"%np.corrcoef(a,b)[0,1])
# comp residual vs source RMS at the union per 20ms
print("resid dB 7.30-7.62 per 20ms:",[round(db(r[i:i+960]),0) for i in range(int(7.30*sr),int(7.62*sr),960)])
