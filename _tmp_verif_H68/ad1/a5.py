import numpy as np, wave
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
SR=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
hook,cue,comp,song=rd('hook'),rd('cuerpo'),rd('comp'),rd('song')
LH=716; LB=397246
F=int(0.005*SR)
def env(x):
    n=len(x)//F; return 20*np.log10(np.sqrt((x[:n*F].reshape(n,F)**2).mean(axis=1))+1e-9)
eh=env(hook); ec=env(cue)
for th in (-35,-40,-45,-50,-55):
    hv=np.where(eh>th)[0]; cv=np.where(ec>th)[0]
    he=(hv[-1]+1)*0.005+LH/SR; bs=cv[0]*0.005+LB/SR
    print('thr %d dB: hook voice ends comp %.3f ; body voice starts comp %.3f ; gap %.3f s'%(th,he,bs,bs-he))
# hook alone
print('hook alone last voiced (thr -45): %.3f of %.3f ; cuerpo first voiced: %.3f'%((np.where(eh>-45)[0][-1]+1)*0.005,len(hook)/SR,np.where(ec>-45)[0][0]*0.005))
# Cuerpo end of CTA voice and endcard start
vv=np.where(ec>-45)[0]; print('cuerpo last voiced (thr -45): %.3f of %.3f'%((vv[-1]+1)*0.005,len(cue)/SR))
# gaps >0.25 inside voice (thr -45) near end
d=np.diff(vv); g=np.where(d>int(0.2/0.005))[0]
print('cuerpo gaps >0.2s (start,len):',[(round((vv[i]+1)*0.005,3),round((d[i]-1)*0.005,3)) for i in g][-6:])
# comp envelope around junction 7.9-8.9 (comp includes music)
ec2=env(comp)
print('comp env dB 5ms from 8.0 to 8.7 every 25ms:',[round(float(ec2[int(t/0.005)]),0) for t in np.arange(8.0,8.7,0.025)])
# click detection around junction: max abs sample diff in 7.9-8.9 vs typical
seg=comp[int(7.9*SR):int(8.9*SR)]; dd=np.abs(np.diff(seg)); print('max |diff| junction %.4f ; typical (p99.9 of file) %.4f'%(dd.max(),np.percentile(np.abs(np.diff(comp)),99.9)))
i=int(np.argmax(dd)); print(' at t=%.4f'%(7.9+i/SR))
# cuerpo (voice-only) first 0.4s vs hook(voice only) last: how comp voice envelope between
