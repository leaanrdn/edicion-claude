import re, numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
def load(f):
    out = []
    for l in open(D+f):
        m = re.search(r"n:(\d+) .*? All:([\d.]+)", l)
        out.append(float(m.group(2)))
    return np.array(out)
b = load("ssim_body.txt"); h = load("ssim_hook.txt")[:154]
print("BODY ssim n=%d mean %.4f min %.4f" % (len(b), b.mean(), b.min()))
print(" body frames ssim<0.9:", [(i, round(b[i],3)) for i in range(len(b)) if b[i] < 0.9])
print(" body ssim at points (s of body):", [(round(i/30,1), round(b[i],4)) for i in range(0, len(b), 150)])
print("HOOK ssim n=%d mean %.4f" % (len(h), h.mean()))
print(" hook frames ssim<0.95:", [(i, round(h[i],3)) for i in range(len(h)) if h[i] < 0.95])
print(" hook ssim at points:", [(round(i/30,2), round(h[i],4)) for i in range(0, 154, 15)])
