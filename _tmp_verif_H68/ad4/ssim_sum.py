import re,numpy as np
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
def load(f):
    return np.array([float(re.search(r"All:([\d.]+)",l).group(1)) for l in open(D+f)])
for f,off in (("ssim_hook.txt",0.0),("ssim_body.txt",6.9)):
    a=load(f); print(f,"n",len(a),"mean %.4f min %.4f (frame %d) p5 %.4f"%(a.mean(),a.min(),a.argmin(),np.percentile(a,5)))
    idx=np.where(a<0.90)[0]; print(" frames <0.90:",len(idx), idx[:40].tolist())
    # per 4 s chunk
    for s in range(0,len(a),120):
        print("  frames %d-%d (t_c %.1f-%.1f): mean %.4f min %.4f"%(s,min(s+119,len(a)-1),off+s/30,off+(s+120)/30,a[s:s+120].mean(),a[s:s+120].min()))
