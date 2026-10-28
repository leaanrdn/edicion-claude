import numpy as np,subprocess
FC="C:/Users/user/Downloads/FINAL CLAUDE/"
C=FC+"FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad4-completo.mp4"
H=FC+"FOUNDER-H68-R1-REVERTIR-ad4.mp4"
W,Hh=1080,1920
def fr(f,t):
    d=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",f,"-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(d,dtype=np.uint8).reshape(Hh,W,3).astype(np.float64)
def lum(a):
    x=a/255.0; x=np.where(x<=0.03928,x/12.92,((x+0.055)/1.055)**2.4)
    return 0.2126*x[...,0]+0.7152*x[...,1]+0.0722*x[...,2]
from scipy import ndimage as ndi
for t in (6.0,6.5):
    for name,f in (("completo",C),("hook",H)):
        a=fr(f,t); L=lum(a)
        reg=np.zeros((Hh,W),bool); reg[1250:1800,:]=True
        txt=(a.min(axis=2)>=245)&reg
        # keep only text pixels in central columns: coat is also near-white; text pixels = very white and thick: erode
        txt=ndi.binary_opening(txt,iterations=3)
        ring=ndi.binary_dilation(txt,iterations=14)&~ndi.binary_dilation(txt,iterations=3)
        Lt=L[txt].mean() if txt.any() else float('nan'); Lr=L[ring].mean() if ring.any() else float('nan')
        # ratio against the lightest 25% and mean of ring
        cr=(Lt+0.05)/(Lr+0.05)
        p25=np.percentile(L[ring],75) if ring.any() else float('nan')
        print(f"t={t} {name}: text px {txt.sum()} Lt={Lt:.3f} Lring_mean={Lr:.3f} contrast mean={cr:.2f} ring p75 L={p25:.3f} contrast vs p75={(Lt+0.05)/(p25+0.05):.2f}")
