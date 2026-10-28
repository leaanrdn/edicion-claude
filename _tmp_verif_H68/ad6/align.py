import numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
c = np.load(D+"comp_gray.npy").astype(np.float32)
h = np.load(D+"hook_gray.npy").astype(np.float32)
q = np.load(D+"cuer_gray.npy").astype(np.float32)
def mse(a, b): return float(((a-b)**2).mean())
# comp vs hook per frame
mh = np.array([mse(c[i], h[i]) for i in range(len(h))])
print("comp vs hook: frames con mse<4:", int((mh<4).sum()), "de", len(h))
bad = np.where(mh>=4)[0]
print("hook frames mse>=4:", bad[:40], mh[bad][:40].round(1))
# find offset cuerpo in comp using frame 300 of cuerpo
best=None
for off in range(150, 260):
    s = np.mean([mse(c[off+i], q[i]) for i in (100, 500, 900, 1300)])
    if best is None or s<best[0]: best=(s,off)
print("offset best", best)
off = best[1]
mq = np.array([mse(c[off+i], q[i]) if off+i < len(c) else np.nan for i in range(len(q))])
print("cuerpo frames matching mse<4:", int((mq<4).sum()), "de", len(q), "len comp-off", len(c)-off)
bad = np.where(~(mq<4))[0]
print("cuerpo bad frames idx (first 60):", bad[:60], mq[bad][:60].round(1))
print("bad frames count", len(bad))
# psnr summary
def psnr(m): return 10*np.log10(255**2/max(m,1e-6))
print("psnr hook seg mean", psnr(mh.mean()), "min", psnr(mh.max()))
print("psnr cuerpo seg mean", psnr(np.nanmean(mq)), "min", psnr(np.nanmax(mq)))
print("hook len frames", len(h), "t_end", len(h)/30, "off/30", off/30)
