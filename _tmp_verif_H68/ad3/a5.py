import numpy as np,subprocess,sys
F='C:/Users/user/Downloads/FINAL CLAUDE/'
def Ys(p,W=90,H=160):
    cmd=['ffmpeg','-v','error','-i',p,'-vf','scale=%d:%d,format=gray'%(W,H),'-f','rawvideo','-']
    r=subprocess.run(cmd,capture_output=True).stdout
    a=np.frombuffer(r,dtype=np.uint8); n=len(a)//(W*H)
    return a[:n*W*H].reshape(n,H,W).astype(np.float32)
def rep(name,p):
    x=Ys(p); y=x.mean((1,2)); n=len(y)
    d=np.abs(np.diff(x,axis=0)).mean((1,2))
    print('==',name,'frames',n)
    # luz: Y above local median by >20
    med=np.array([np.median(y[max(0,i-15):i+16]) for i in range(n)])
    hi=np.where(y-med>20)[0]
    g=[];s=None
    for i in hi:
        if s is None: s=pp=i
        elif i<=pp+2: pp=i
        else: g.append((s,pp)); s=pp=i
    if s is not None: g.append((s,pp))
    print(' luz-like groups (frame range, t, maxY-med):',[(a,b,round(a/30,2),round(float((y-med)[a:b+1].max()),1)) for a,b in g])
    cuts=np.where(d>18)[0]+1
    print(' hard cuts (dprev>18) frames/t:',[(int(c),round(c/30,2),round(float(d[c-1]),1)) for c in cuts])
    # black
    print(' Y<12 frames:',np.where(y<12)[0].tolist()[:20])
    # freeze: diff<0.05 runs
    fr=np.where(d<0.05)[0]
    print(' near-static frames (d<0.05) count',len(fr),fr[:30].tolist())
    return y,d
if __name__=='__main__':
    which=sys.argv[1]
    if which=='h68': rep('H68 ad3 completo',F+'FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad3-completo.mp4')
    if which=='h67': rep('H67 ad3 completo',F+'FOUNDER-H67-R1-SILENCIO/FOUNDER-H67-R1-SILENCIO-ad3-completo.mp4')
    if which=='hook': rep('hook',F+'FOUNDER-H68-R1-REVERTIR-ad3.mp4')
    if which=='cuerpo': rep('cuerpo',F+'FOUNDER-CUERPO-H68-DD-ad1.mp4')
