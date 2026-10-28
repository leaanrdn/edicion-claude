import numpy as np, wave
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
SR=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
res,song,comp=rd('res'),rd('song'),rd('comp')
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
# song-referenced: projection of comp onto song at offset 0.005 gives music gain independent of voice
off=int(0.005*SR)
def mg(t,d=0.5):
    a=res[int(t*SR):int((t+d)*SR)]; s=song[int(t*SR)-off:int((t+d)*SR)-off]
    return np.dot(a,s)/np.dot(s,s), db(a), db(s)
print('start: t, music gain(res vs song), res dB, song dB')
for t in np.arange(0.25,2.0,0.25): print('%.2f'%t,*['%.3f'%v for v in mg(t,0.25)])
print('junction')
for t in np.arange(6.5,10.5,0.5): print('%.2f'%t,*['%.3f'%v for v in mg(t)])
print('end: last 8 s')
for t in np.arange(57.0,65.0,0.5):
    d=min(0.5,len(comp)/SR-t)
    if d<=0.05: break
    print('%.2f'%t,*['%.3f'%v for v in mg(t,d)], ' comp dB %.1f'%db(comp[int(t*SR):int((t+d)*SR)]))
print('gain median body (every 1s 10-56):')
g=[mg(t,1.0)[0] for t in range(12,57)]
print('min %.3f med %.3f max %.3f'%(min(g),np.median(g),max(g)))
# last samples
print('last 0.3s of comp rms per 0.05s dB:',[round(db(comp[-int(k*0.05*SR)-int(0.05*SR):len(comp)-int(k*0.05*SR)]),1) for k in range(6,-1,-1)])
print('last sample abs max last 10ms: %.5f'%np.abs(comp[-480:]).max())
