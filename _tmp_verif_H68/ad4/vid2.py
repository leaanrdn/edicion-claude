import numpy as np,subprocess,re
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
FC="C:/Users/user/Downloads/FINAL CLAUDE/"
C=FC+"FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad4-completo.mp4"
y=np.array([float(m.group(1)) for m in re.finditer(r"YAVG=([\d.]+)",open(D+"yavg_c.txt").read())])
print("frames",len(y))
# luz: frames with YAVG > 170 or jump
dy=np.diff(y)
hi=np.where(y>165)[0]
runs=[];s=None;p=None
for i in hi:
    if s is None: s=i
    elif i!=p+1: runs.append((s,p)); s=i
    p=i
if s is not None: runs.append((s,p))
print("bright runs (YAVG>165):",[(round(a/30,2),round((b+1)/30,2),round(y[a:b+1].max(),1)) for a,b in runs])
jumps=np.where(np.abs(dy)>25)[0]
print("big YAVG jumps (>25) at t:",[(round((i+1)/30,2),round(dy[i],1)) for i in jumps])
# low (black) frames
print("min YAVG",y.min(),"frames <16:",np.where(y<16)[0].tolist())
# endcard doble: low res gray frames
W,H=54,96
d=subprocess.run(["ffmpeg","-v","error","-i",C,"-vf",f"scale={W}:{H}:flags=area,format=gray","-f","rawvideo","-"],capture_output=True).stdout
a=np.frombuffer(d,dtype=np.uint8).reshape(-1,H,W).astype(np.float32)
print("lowres frames",len(a))
def ncc(x,z):
    x=x-x.mean();z=z-z.mean(); return float((x*z).sum()/np.sqrt((x*x).sum()*(z*z).sum()+1e-9))
ref=a[int(60.0*30)]
sims=np.array([ncc(ref,a[i]) for i in range(len(a))])
print("endcard ref frame t=60.0; ncc over time:")
idx=np.where(sims>0.9)[0]
print(" frames with ncc>0.9: first %.2f last %.2f count %d"%(idx[0]/30,idx[-1]/30,len(idx)))
pre=sims[:int(57.5*30)]
print(" max ncc BEFORE 57.5s: %.3f at t=%.2f"%(pre.max(),pre.argmax()/30))
# endcard start: first frame where ncc>0.9 contiguous to end
i=len(a)-1
while i>0 and sims[i-1]>0.9: i-=1
print(" endcard contiguous start t=%.3f; duration to end %.3f s"%(i/30,(len(a)-i)/30))
# last frames static? diff between consecutive frames in last 20 frames
print("last 12 frames mean abs diff vs previous:",[round(float(np.abs(a[j]-a[j-1]).mean()),2) for j in range(len(a)-12,len(a))])
print("last 12 frames YAVG:",[round(float(v),1) for v in y[-12:]])
