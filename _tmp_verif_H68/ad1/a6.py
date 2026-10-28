import numpy as np, wave
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
SR=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
hook,cue,comp=rd('hook'),rd('cuerpo'),rd('comp')
F=int(0.005*SR)
def env(x):
    n=len(x)//F; return 20*np.log10(np.sqrt((x[:n*F].reshape(n,F)**2).mean(axis=1))+1e-9)
eh=env(hook); ec=env(cue)
print('hook env last 0.4 s (5ms steps, dB):'); print([round(float(v)) for v in eh[-80:]])
print('cuerpo env first 0.3 s:'); print([round(float(v)) for v in ec[:60]])
print('hook env around its louder words: median voiced %.1f dB'%np.median(eh[eh>-40]))
print('cuerpo median voiced %.1f dB'%np.median(ec[ec>-40]))
# energy of speech decay: typical word-final decay length in hook: look at other pauses in hook: none.
# Compare to H67
