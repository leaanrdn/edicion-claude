import numpy as np, wave
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
SR=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
res,song,comp=rd('res'),rd('song'),rd('comp')
off=int(0.005*SR)
def db(x): return round(20*np.log10(np.sqrt(np.mean(x**2))+1e-9),1)
print('t, comp dB, song dB, ratio(comp/song) dB, corr')
for t in np.arange(63.0,63.7,0.05):
    a=comp[int(t*SR):int((t+0.05)*SR)]; s=song[int(t*SR)-off:int(t*SR)-off+len(a)]
    c=np.dot(a,s)/np.sqrt(np.dot(a,a)*np.dot(s,s)+1e-12)
    print('%.2f %6.1f %6.1f %5.1f  %.2f'%(t,db(a),db(s),db(a)-db(s),c))
# Is the dip also elsewhere (frequency of dips in gain <1.3 over 0.1s windows in non-voice part 59-63.9)?
bad=[]
for t in np.arange(8.6,63.9,0.1):
    a=res[int(t*SR):int((t+0.1)*SR)]; s=song[int(t*SR)-off:int(t*SR)-off+len(a)]
    if np.dot(s,s)<1e-3: continue
    g=np.dot(a,s)/np.dot(s,s)
    if g<1.5 or g>2.3: bad.append((round(t,1),round(float(g),2)))
print('0.1s windows with music gain outside 1.5-2.3 (8.6-63.9):',bad)
