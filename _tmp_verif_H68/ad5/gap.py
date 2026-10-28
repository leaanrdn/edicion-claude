import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
sr=48000
def la(k): return np.fromfile(D+k+".pcm",dtype=np.float32)
def env(x,w=0.005):
    n=int(w*sr); m=len(x)//n
    return 20*np.log10(np.sqrt((x[:m*n].reshape(m,n)**2).mean(axis=1))+1e-9)
def gap(x, union, thr):
    e=env(x); w=0.005
    iu=int(union/w)
    # last above thr before union ; first above thr after union
    before=np.where(e[:iu]>thr)[0]; after=np.where(e[iu:]>thr)[0]
    return (before[-1]+1)*w, (after[0]+iu)*w
for name,x,u in (("H68 ad5",la("comp"),7.4667),("H67 ad5",la("h67"),4.8333)):
    for thr in (-24,-27,-30,-33):
        a,b=gap(x,u,thr); print(name,"thr",thr,"last voice end %.3f first voice start %.3f gap %.3f"%(a,b,b-a))
