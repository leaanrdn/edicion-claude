import numpy as np, wave
from numpy.fft import rfft, irfft
D='C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad1/'
SR=48000
def rd(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
def wr(n,x):
    w=wave.open(D+n+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()); w.close()
comp,hook,cue,song=[rd(n) for n in ['comp','hook','cuerpo','song']]
LH=715+1; LB=397248-2
X=np.zeros_like(comp); X[LH:LH+len(hook)]=hook[:len(comp)-LH]
n=min(len(cue),len(comp)-LB); Y=np.zeros_like(comp); Y[LB:LB+n]=cue[:n]
V=X+Y  # voice reference
res=np.zeros_like(comp)
win=SR//2
for s in range(0,len(comp),win):
    a=comp[s:s+win]; v=V[s:s+win]
    d=np.dot(v,v)
    g=np.dot(a,v)/d if d>1e-2 else 0.0
    res[s:s+win]=a-g*v
wr('res',res)
# global xcorr of residual windows vs song
def best(seg):
    n=1<<int(np.ceil(np.log2(len(song)+len(seg))))
    c=irfft(rfft(song,n)*np.conj(rfft(seg,n)),n)[:len(song)-len(seg)+1]
    cs=np.concatenate([[0],np.cumsum(song**2)]); e=cs[len(seg):len(seg)+len(c)]-cs[:len(c)]
    nn=c/np.sqrt(e*np.sum(seg**2)+1e-12)
    i=int(np.argmax(nn)); return i/SR,float(nn[i])
print('window comp_t -> song_pos, corr, offset(comp_t - song_pos)')
rows=[]
for t in list(np.arange(0.0,8.0,2.0))+list(np.arange(8.6,64.0,3.0)):
    seg=res[int(t*SR):int((t+2)*SR)]
    p,c=best(seg); rows.append((t,p,c)); print('%.1f -> %.3f  corr %.3f  off %.3f'%(t,p,c,t-p))
