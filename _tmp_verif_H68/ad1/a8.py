import numpy as np, wave
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
SR=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
comp,cue,h67=rd('comp'),rd('cuerpo'),rd('h67')
def clickscore(x,t0,t1):
    a=x[int(t0*SR):int(t1*SR)]
    # 2nd difference vs local rms (200 samples)
    d2=np.abs(np.diff(a,2))
    loc=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'))[1:-1]+1e-4
    sc=d2/loc
    i=int(np.argmax(sc)); return sc[i], t0+(i+1)/SR, d2[i], loc[i]
for name,x,t0,t1 in [('H68 junction 7.9-9.2',comp,7.9,9.2),('H68 body 12-50',comp,12,50),('H68 hook 0.5-7.5',comp,0.5,7.5),('H67 junction (5.2-6.5)',h67,5.2,6.5),('H67 body 10-40',h67,10,40)]:
    print(name,'max click score %.2f at %.4f (d2 %.3f local rms %.4f)'%clickscore(x,t0,t1))
i=int(8.5804*SR)
print('samples around 8.5804:',[round(float(v),3) for v in comp[i-12:i+12]])
# compare against FC cuerpo samples if the same section
# body sample alignment: comp[8.276+t] vs cue: residual in first 0.5 s
LB=397246
seg=comp[LB:LB+int(0.6*SR)]-cue[:int(0.6*SR)]
print('comp body head minus cuerpo (music+sfx) rms dB per 50ms:',[round(20*np.log10(np.sqrt(np.mean(seg[k:k+2400]**2))+1e-9),1) for k in range(0,len(seg)-2400,2400)])
