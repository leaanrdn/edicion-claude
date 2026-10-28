import numpy as np,re
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
sr=48000
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
def env(x,w=0.01):
    n=int(w*sr); k=len(x)//n
    return np.array([db(x[i*n:(i+1)*n]) for i in range(k)])
for tag,hf,bf,cf,yf,hl in (("H67","h67.f32","b67.f32","c67.f32","yavg_c67.txt",172),("H68","h.f32","b.f32","c.f32","yavg_c.txt",207)):
    h=np.fromfile(D+hf,dtype=np.float32).astype(np.float64);b=np.fromfile(D+bf,dtype=np.float32).astype(np.float64);c=np.fromfile(D+cf,dtype=np.float32).astype(np.float64)
    eh=env(h);eb=env(b)
    out=[tag,"hook len %.3f body len %.3f completo %.3f"%(len(h)/sr,len(b)/sr,len(c)/sr)]
    for th in (-40,-35):
        v=np.where(eh>th)[0]; vb=np.where(eb>th)[0]
        out.append("th%d: hook_last %.2f/%.2f body_first %.2f gap %.3f"%(th,(v[-1]+1)*0.01,len(h)/sr,vb[0]*0.01,(len(h)/sr-(v[-1]+1)*0.01)+vb[0]*0.01))
    # body voice end
    vb=np.where(eb>-40)[0]; out.append("body voice end %.2f of %.2f -> tail %.2f s"%((vb[-1]+1)*0.01,len(b)/sr,len(b)/sr-(vb[-1]+1)*0.01))
    y=np.array([float(m.group(1)) for m in re.finditer(r"YAVG=([\d.]+)",open(D+yf).read())])
    hi=np.where(y>165)[0]
    out.append("bright run (>165): %s peak %.1f"%((round(hi[0]/30,2),round((hi[-1]+1)/30,2)) if len(hi) else None,y.max()))
    out.append("hook frames %d => union at %.2f s"%(hl,hl/30))
    # fade end of completo: envelope 0.1s last 1.2 s
    n=int(0.1*sr); tail=c[-int(1.2*sr):]
    out.append("tail env 0.1s: "+" ".join("%.0f"%db(tail[i*n:(i+1)*n]) for i in range(len(tail)//n)))
    # click: max |diff| near union vs overall p99.99
    d=np.abs(np.diff(c)); p=np.percentile(d,99.99)
    u=int(hl/30*sr)
    seg=d[u-2*sr:u+2*sr]
    out.append("max|d| global %.3f p99.99 %.3f union±2s max %.3f at %.3f s"%(d.max(),p,seg.max(),(u-2*sr+seg.argmax())/sr))
    print("\n".join(out)); print()
