import numpy as np,subprocess
F='C:/Users/user/Downloads/FINAL CLAUDE/'
C=F+'FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad3-completo.mp4'
H=F+'FOUNDER-H68-R1-REVERTIR-ad3.mp4'
W,Hh=270,480
def fr(p,ss,t):
    cmd=['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',p,'-vf','scale=%d:%d,format=gray'%(W,Hh),'-f','rawvideo','-']
    r=subprocess.run(cmd,capture_output=True).stdout
    a=np.frombuffer(r,dtype=np.uint8); n=len(a)//(W*Hh)
    return a[:n*W*Hh].reshape(n,Hh,W).astype(np.float32)
for t,lab in ((2.0,'ok'),(4.3,'low')):
    c=fr(C,t,0.2);h=fr(H,t,0.2);n=min(len(c),len(h))
    d=np.abs(c[:n]-h[:n]).mean(0)
    print(lab,t,'meanabs',d.mean().round(2),'Y comp',c.mean().round(1),'hook',h.mean().round(1))
    print(' rows',[round(float(d[i:i+60].mean()),1) for i in range(0,Hh,60)],'cols',[round(float(d[:,i:i+54].mean()),1) for i in range(0,W,54)])
    ys,xs=np.where(d>25)
    if len(ys): print(' bbox d>25 (x0,y0,x1,y1 in 1080x1920):',int(xs.min()*4),int(ys.min()*4),int(xs.max()*4),int(ys.max()*4),'n px',len(ys))
