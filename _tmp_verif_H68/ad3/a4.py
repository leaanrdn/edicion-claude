import numpy as np,subprocess
F='C:/Users/user/Downloads/FINAL CLAUDE/'
C=F+'FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad3-completo.mp4'
H=F+'FOUNDER-H68-R1-REVERTIR-ad3.mp4'
B=F+'FOUNDER-CUERPO-H68-DD-ad1.mp4'
W,Hh=270,480
def frames(p,ss,t):
    cmd=['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',p,'-vf','scale=%d:%d,format=rgb24'%(W,Hh),'-f','rawvideo','-']
    r=subprocess.run(cmd,capture_output=True).stdout
    a=np.frombuffer(r,dtype=np.uint8); n=len(a)//(W*Hh*3)
    return a[:n*W*Hh*3].reshape(n,Hh,W,3).astype(np.float32)
def luma(x): return (0.299*x[...,0]+0.587*x[...,1]+0.114*x[...,2])
# union window
c=frames(C,6.0,1.6)   # comp frames 180..
h=frames(H,5.2,1.6)   # hook frames 156..201
b=frames(B,0,1.0)
print('comp n',len(c),'hook n',len(h),'cuerpo n',len(b))
print('comp t, meanY, rel diff vs prev, diff vs hook/cuerpo equivalent')
cl=luma(c)
for i in range(len(c)):
    t=6.0+i/30
    fi=int(round(t*30))
    d_prev=np.abs(cl[i]-cl[i-1]).mean() if i>0 else 0
    ref=None
    if fi<202:
        j=fi-156
        if 0<=j<len(h): ref=np.abs(cl[i]-luma(h[j])).mean(); src='hook'; ry=luma(h[j]).mean()
    else:
        j=fi-202
        if 0<=j<len(b): ref=np.abs(cl[i]-luma(b[j])).mean(); src='cuerpo'; ry=luma(b[j]).mean()
    print(fi,round(t,3),'Y',cl[i].mean().round(1),'dprev',round(float(d_prev),2),src,'ref Y',round(float(ry),1),'absdiff',round(float(ref),2))
