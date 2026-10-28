import numpy as np,subprocess
FC="C:/Users/user/Downloads/FINAL CLAUDE/"
C=FC+"FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad4-completo.mp4"
H=FC+"FOUNDER-H68-R1-REVERTIR-ad4.mp4"
W,Hh=135,240
def frames(f,ss,n,step=1):
    cmd=["ffmpeg","-v","error","-ss",str(ss),"-i",f,"-frames:v",str(n),"-vf",f"scale={W}:{Hh}:flags=area,format=rgb24","-f","rawvideo","-"]
    d=subprocess.run(cmd,capture_output=True).stdout
    a=np.frombuffer(d,dtype=np.uint8); k=len(a)//(W*Hh*3)
    return a[:k*W*Hh*3].reshape(k,Hh,W,3).astype(np.float32)
c=frames(C,0,207); x=frames(H,0,207)
for i in range(0,207,15):
    d=np.abs(c[i]-x[i]).mean(axis=2)
    ys,xs=np.where(d>25)
    if len(ys): bb=(xs.min()*8,ys.min()*8,xs.max()*8+8,ys.max()*8+8)
    else: bb=None
    print(f"t={i/30:.2f} meanabs={d.mean():.2f} frac>25={np.mean(d>25):.3f} bbox(px)={bb}  Ycomp={c[i].mean():.1f} Yhook={x[i].mean():.1f}")
