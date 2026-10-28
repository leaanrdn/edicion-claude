import numpy as np,subprocess
FC="C:/Users/user/Downloads/FINAL CLAUDE/"
H=FC+"FOUNDER-H68-R1-REVERTIR-ad4.mp4"
W,Hh=270,480
d=subprocess.run(["ffmpeg","-v","error","-ss","3.3","-i",H,"-t","1.7","-vf",f"scale={W}:{Hh}:flags=area,format=gray","-f","rawvideo","-"],capture_output=True).stdout
a=np.frombuffer(d,dtype=np.uint8).reshape(-1,Hh,W).astype(np.float32)
print("frames",len(a))
for i in range(1,len(a)):
    t=3.3+i/30
    dd=np.abs(a[i]-a[i-1])
    # also region of PIP (bottom-left 45%) vs fondo (top / right)
    top=dd[:int(Hh*0.55),:].mean(); pip=dd[int(Hh*0.55):,:int(W*0.5)].mean()
    print(f"t={t:.2f} total={dd.mean():.3f} fondo(top)={top:.3f} pip={pip:.3f} max={dd.max():.0f}")
