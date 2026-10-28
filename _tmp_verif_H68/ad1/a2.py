import numpy as np, wave
from numpy.fft import rfft, irfft
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
SR=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
def wr(n,x):
    w=wave.open(D+n+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()); w.close()
comp,hook,cue,src,song=[rd(n) for n in ['comp','hook','cuerpo','src','song']]
LH=int(round(0.0149*SR)); LB=int(round(8.2760*SR))
print('LH',LH,'LB',LB)
# place
H=np.zeros_like(comp); H[LH:LH+len(hook)]=hook[:len(comp)-LH]
B=np.zeros_like(comp); n=min(len(cue),len(comp)-LB); B[LB:LB+n]=cue[:n]
S=np.zeros_like(comp); n=min(len(src),len(comp)-LB); S[LB:LB+n]=src[:n]
# sample-accurate lag refinement for hook and body via xcorr on voiced segment
def lag(a,b,rng=200):
    n=1<<int(np.ceil(np.log2(len(a)+len(b))))
    c=irfft(rfft(a,n)*np.conj(rfft(b,n)),n)
    cs=np.concatenate([c[:rng+1],c[-rng:]]); idx=np.argmax(cs)
    return idx if idx<=rng else idx-(2*rng+1)
print('hook lag refine (samples) comp vs hook[1:7s]', lag(comp[SR:7*SR],H[SR:7*SR]))
print('body lag refine comp vs cue @20-30s', lag(comp[28*SR:38*SR],B[28*SR:38*SR]))
# gain LS in 1s windows for voice
def gains(X,t0,t1):
    out=[]
    for t in np.arange(t0,t1,1.0):
        a=comp[int(t*SR):int((t+1)*SR)]; x=X[int(t*SR):int((t+1)*SR)]
        if np.sum(x**2)<1e-3: out.append((t,None)); continue
        g=np.dot(a,x)/np.dot(x,x); out.append((t,round(float(g),3)))
    return out
print('hook gain per sec',gains(H,0,8))
print('body gain per sec (cuerpoFC)',gains(B,9,64))
print('body gain per sec (src)',gains(S,9,64))
