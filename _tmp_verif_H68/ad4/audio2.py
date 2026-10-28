import numpy as np
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
sr=48000
c=np.fromfile(D+"c.f32",dtype=np.float32).astype(np.float64)
h=np.fromfile(D+"h.f32",dtype=np.float64 if False else np.float32).astype(np.float64)
b=np.fromfile(D+"b.f32",dtype=np.float32).astype(np.float64)
def ncc_best(a,ref,lo,hi):
    best=(-2,0)
    # brute normalized corr via fft
    n=1
    while n<len(a)+len(ref): n*=2
    A=np.fft.rfft(a,n);R=np.fft.rfft(ref,n)
    cc=np.fft.irfft(R*np.conj(A),n)
    # energy of ref windows
    cs=np.concatenate([[0],np.cumsum(ref**2)])
    ea=np.sum(a**2)
    out=[]
    for lag in range(lo,hi):
        er=cs[lag+len(a)]-cs[lag]
        out.append(cc[lag]/np.sqrt(ea*er+1e-12))
    out=np.array(out); i=np.argmax(out)
    return lo+i,out[i]
print("HOOK windows (hook t -> completo lag)")
for t in np.arange(0,6.5,0.75):
    a=h[int(t*sr):int((t+0.7)*sr)]
    lag,r=ncc_best(a,c[:int(8*sr)],int(max(0,t-0.5)*sr),int((t+0.5)*sr))
    print(f"hook t={t:.2f} -> completo t={lag/sr:.4f} (delta {lag/sr-t:+.4f}) ncc={r:.3f}")
print("BODY windows")
for t in np.arange(0,56.5,4.0):
    a=b[int(t*sr):int((t+0.7)*sr)]
    lo=int((6.0+t)*sr); hi=int((8.0+t)*sr)
    lag,r=ncc_best(a,c,lo,min(hi,len(c)-len(a)-1))
    print(f"body t={t:.2f} -> completo t={lag/sr:.4f} (delta {lag/sr-t:+.4f}) ncc={r:.3f}")
