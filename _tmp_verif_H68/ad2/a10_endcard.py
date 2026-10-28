import re, numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
b = []
for l in open(D+"ssim_body.txt"):
    b.append(float(re.search(r"All:([\d.]+)", l).group(1)))
b = np.array(b)
n = len(b)
print("body frames", n, " last 6 s ssim per 0.1 s (body t):")
print([ (round(i/30,1), round(float(b[i:i+3].mean()),3)) for i in range(n-180, n, 3)])
print("last 6 frames:", np.round(b[-6:],3))
# detect scene cuts in comp (numpy) with gray frames, whole video
c = np.load(D+"v_comp.npy").astype(np.float32)
d = np.array([np.mean(np.abs(c[i]-c[i-1])) for i in range(1, len(c))])
print("comp frame-diff > 12 (cuts):", [(i+1, round((i+1)/30,2), round(float(d[i]),1)) for i in range(len(d)) if d[i] > 12])
print("last 8 s mean diff:", round(float(d[-240:].mean()),2))
# endcard frames: compare last frame to every earlier frame
last = c[-3]
ms = np.array([np.mean((c[i]-last)**2) for i in range(len(c))])
near = np.where(ms < 30)[0]
print("comp frames similar to final frame (mse<30): first %.2f s last %.2f s count %d" % (near[0]/30, near[-1]/30, len(near)))
print(" segments:", end=" ")
seg = []; s = near[0]; p = near[0]
for i in near[1:]:
    if i-p > 3: seg.append((round(s/30,2), round(p/30,2))); s = i
    p = i
seg.append((round(s/30,2), round(p/30,2))); print(seg)
