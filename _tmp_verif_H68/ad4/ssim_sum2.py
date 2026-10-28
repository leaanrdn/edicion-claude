import re,numpy as np
D="C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad4/"
def load(f):
    return np.array([float(re.search(r"All:([\d.]+)",l).group(1)) for l in open(D+f)])
h=load("ssim_hook.txt"); b=load("ssim_body.txt")
print("hook frames 190-206:",[ (i,round(h[i],3)) for i in range(190,207)])
print("body frames 0-14:",[ (i,round(b[i],3)) for i in range(0,15)])
idx=np.where(b[15:]<0.975)[0]+15
print("body frames <0.975 after 15:",len(idx));
# group runs
runs=[];s=None;p=None
for i in idx:
    if s is None: s=i
    elif i!=p+1: runs.append((s,p)); s=i
    p=i
if s is not None: runs.append((s,p))
for r in runs: print(" run body fr %d-%d (t_comp %.2f-%.2f) min %.3f"%(r[0],r[1],6.9+r[0]/30,6.9+(r[1]+1)/30,b[r[0]:r[1]+1].min()))
