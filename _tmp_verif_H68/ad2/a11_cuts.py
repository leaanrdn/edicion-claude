import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
c = np.load(D+"v_comp.npy").astype(np.float32)
b = np.load(D+"v_body.npy").astype(np.float32)
def cuts(x, th):
    d = np.array([np.mean(np.abs(x[i]-x[i-1])) for i in range(1, len(x))])
    return [i+1 for i in range(len(d)) if d[i] > th], d
ci, dc = cuts(c, 25)
print("comp strong cuts (diff>25):", [round(i/30,2) for i in ci])
gaps = [(round(ci[k]/30,2), round((ci[k+1]-ci[k])/30,2)) for k in range(len(ci)-1) if ci[k+1]-ci[k] < 12]
print("planos < 0.4 s (start, dur):", gaps)
bi, db = cuts(b, 25)
print("body-only strong cuts shifted by 5.1 vs comp:")
cs = set(ci); bshift = [i+153 for i in bi]
print(" in body not in comp:", [round(i/30,2) for i in bshift if not any(abs(i-j)<=1 for j in ci)])
print(" in comp (after f165) not in body:", [round(i/30,2) for i in ci if i > 165 and not any(abs(i-j)<=1 for j in bshift)])
# endcard doubled?
ref = c[int(58.0*30)]
ms = np.array([np.mean((c[i]-ref)**2) for i in range(len(c))])
print("frames similar to endcard frame@58.0 (mse<30):", round(float(np.where(ms<30)[0].min()/30),2), round(float(np.where(ms<30)[0].max()/30),2), "n", int((ms<30).sum()))
print("any similar before 55.9 s:", int((ms[:int(55.9*30)]<150).sum()), " min mse before 55.9: %.1f" % ms[:int(55.9*30)].min())
# luz flashes (luma peaks): frames with mean luma > 160
lum = c.reshape(len(c), -1).mean(1)
hi = np.where(lum > 150)[0]
print("luma>150 frames (t):", [round(i/30,2) for i in hi])
print("luma max %.0f at %.2f ; min %.0f at %.2f" % (lum.max(), lum.argmax()/30, lum.min(), lum.argmin()/30))
# intrusive frames in the join: for f 148..170 print luma and diff to prev
print("join f150..166 luma:", [round(float(lum[i])) for i in range(150,167)])
print("join diffs:", [round(float(dc[i-1])) for i in range(150,167)])
