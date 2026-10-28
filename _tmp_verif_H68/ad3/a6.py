import numpy as np,subprocess
F='C:/Users/user/Downloads/FINAL CLAUDE/'
C=F+'FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad3-completo.mp4'
B=F+'FOUNDER-CUERPO-H68-DD-ad1.mp4'
W,H=270,480
def fr(p,ss,t):
    cmd=['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',p,'-vf','scale=%d:%d,format=gray'%(W,H),'-f','rawvideo','-']
    r=subprocess.run(cmd,capture_output=True).stdout
    a=np.frombuffer(r,dtype=np.uint8); n=len(a)//(W*H)
    return a[:n*W*H].reshape(n,H,W).astype(np.float32)
for tc,lab in ((42.0,'pre'),(42.7,'low-start'),(43.5,'low'),(45.5,'post')):
    c=fr(C,tc+6.7333,0.4); b=fr(B,tc,0.4); n=min(len(c),len(b))
    d=np.abs(c[:n]-b[:n])
    print(lab,tc,'n',n,'meanabs',d.mean().round(2),'Y comp',c.mean().round(1),'Y cuerpo',b.mean().round(1))
    m=d.mean(0)
    # band rows
    rows=[round(float(m[i:i+60].mean()),1) for i in range(0,H,60)]
    cols=[round(float(m[:,i:i+54].mean()),1) for i in range(0,W,54)]
    print('  rows(60px bands top->bottom)',rows,'cols',cols)
