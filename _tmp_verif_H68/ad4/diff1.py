import numpy as np,subprocess
FC="C:/Users/user/Downloads/FINAL CLAUDE/"
C=FC+"FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad4-completo.mp4"
H=FC+"FOUNDER-H68-R1-REVERTIR-ad4.mp4"
B=FC+"FOUNDER-CUERPO-H68-DD-ad1.mp4"
W,Hh=135,240
def frames(f,ss,n):
    cmd=["ffmpeg","-v","error","-ss",str(ss),"-i",f,"-frames:v",str(n),"-vf",f"scale={W}:{Hh}:flags=area,format=rgb24","-f","rawvideo","-"]
    d=subprocess.run(cmd,capture_output=True).stdout
    a=np.frombuffer(d,dtype=np.uint8); k=len(a)//(W*Hh*3)
    return a[:k*W*Hh*3].reshape(k,Hh,W,3).astype(np.float32)
def rep(name,c,x,t0):
    n=min(len(c),len(x))
    for i in range(n):
        d=np.abs(c[i]-x[i]).mean(axis=2)
        rows=d.mean(axis=1); cols=d.mean(axis=0)
        print(f"{name} t={t0+i/30:.2f} meanabs={d.mean():.2f} Ycomp={c[i].mean():.1f} Yref={x[i].mean():.1f} maxrow={rows.argmax()*8}px({rows.max():.1f}) frac>25={np.mean(d>25):.3f}")
# hook end: hook frames 190..206
c=frames(C,190/30,17); x=frames(H,190/30,17); rep("hook",c,x,190/30)
# body start 0..14
c=frames(C,207/30,15); x=frames(B,0,15); rep("body",c,x,6.9)
