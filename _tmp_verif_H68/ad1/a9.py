import numpy as np, wave
from numpy.fft import rfft, irfft
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
SR=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
res,song,comp,hook,cue=rd('res'),rd('song'),rd('comp'),rd('hook'),rd('cuerpo')
off=int(0.005*SR)
print('fade-out: t, music gain (res/song), 0.1 s windows')
for t in np.arange(62.8,65.1,0.1):
    a=res[int(t*SR):int((t+0.1)*SR)]; s=song[int(t*SR)-off:int(t*SR)-off+len(a)]
    if len(a)<100: break
    print('%.1f %.2f'%(t,np.dot(a,s)/np.dot(s,s)), end=' | ')
print()
def best(seg):
    n=1<<int(np.ceil(np.log2(len(song)+len(seg))))
    c=irfft(rfft(song,n)*np.conj(rfft(seg,n)),n)[:len(song)-len(seg)+1]
    cs=np.concatenate([[0],np.cumsum(song**2)]); e=cs[len(seg):len(seg)+len(c)]-cs[:len(c)]
    nn=c/np.sqrt(e*np.sum(seg**2)+1e-12); i=int(np.argmax(nn)); return i/SR,float(nn[i])
# standalone files: any song presence? use voiceless-ish residual: high-pass nothing; just report best corr over 3 s windows
for name,x,ts in [('hook',hook,[0.5,3,5.5]),('cuerpo',cue,[12,25,40,48])]:
    for t in ts:
        seg=x[int(t*SR):int((t+2.5)*SR)]
        print(name,'win %.1f best corr vs song %.3f at song pos %.2f'%(t,best(seg)[1],best(seg)[0]))
# endcard digital silence in cuerpo
e=cue[int(51.0*SR):]; print('cuerpo from 51.0 s: max abs %.6f'%np.abs(e).max())
# hook has any music? compare comp-vs-hook residual at 0-8 vs that predicted: music gain at hook region
print('music gain in 0.5-8.0 hook region: ',[round(float(np.dot(res[int(t*SR):int((t+1)*SR)],song[int(t*SR)-off:int((t+1)*SR)-off])/np.dot(song[int(t*SR)-off:int((t+1)*SR)-off],song[int(t*SR)-off:int((t+1)*SR)-off])),2) for t in range(1,8)])
