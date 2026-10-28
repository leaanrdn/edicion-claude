import numpy as np,subprocess,re
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
FC="C:/Users/user/Downloads/FINAL CLAUDE/"
C=FC+"FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad4-completo.mp4"
B=FC+"FOUNDER-CUERPO-H68-DD-ad1.mp4"
s=np.array([float(re.search(r"All:([\d.]+)",l).group(1)) for l in open(D+"ssim_body.txt")])
print("ssim body frames 1200-1440 every 10:",[(i,round(s[i],3)) for i in range(1200,1440,10)])
W,Hh=135,240
def frames(f,ss,n):
    d=subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-i",f,"-frames:v",str(n),"-vf",f"scale={W}:{Hh}:flags=area,format=rgb24","-f","rawvideo","-"],capture_output=True).stdout
    a=np.frombuffer(d,dtype=np.uint8); k=len(a)//(W*Hh*3); return a[:k*W*Hh*3].reshape(k,Hh,W,3).astype(np.float32)
for tb in (41.0,43.0,44.0,46.0,48.0,50.0,52.0,55.0):
    c=frames(C,tb+6.9,1)[0]; b=frames(B,tb,1)[0]
    d=np.abs(c-b).mean(axis=2); ys,xs=np.where(d>25)
    bb=(int(xs.min()*8),int(ys.min()*8),int(xs.max()*8+8),int(ys.max()*8+8)) if len(ys) else None
    print(f"body t={tb} meanabs={d.mean():.2f} frac>25={np.mean(d>25):.3f} bbox={bb}")
