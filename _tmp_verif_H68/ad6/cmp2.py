import subprocess, numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
f = "C:/Users/user/Downloads/FOUNDER-CUERPO-H68-DD-ad1.mp4"
p = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=30,scale=108:192:in_color_matrix=bt709:in_range=tv,format=gray", "-f", "rawvideo", "-"], capture_output=True)
r = np.frombuffer(p.stdout, np.uint8).reshape(-1, 192, 108).astype(np.float32)
np.save(D+"cuerRoot_gray709.npy", r.astype(np.uint8))
c = np.load(D+"comp_gray709.npy").astype(np.float32)
q = np.load(D+"cuer_gray709.npy").astype(np.float32)
print("root cuerpo frames", len(r))
def mse(a, b): return float(((a-b)**2).mean())
n = min(len(r), len(c)-223)
m = np.array([mse(c[223+i], r[i]) for i in range(n)])
print("comp vs cuerpo ROOT (10:55): mse percentiles", np.percentile(m, [50, 90, 99, 100]).round(2))
bad = np.where(m > 60)[0]; bad = bad[bad > 12]
print("frames>60 (excl. 12 primeros):", len(bad), bad[:10])
mq = np.array([mse(r[i], q[i]) for i in range(min(len(r), len(q)))])
b2 = np.where(mq > 60)[0]
print("ROOT vs FINAL CLAUDE cuerpo: frames distintos", len(b2), (b2.min(), b2.max()) if len(b2) else None)
print("mean diff comp-root", float(np.mean([ (c[223+i]-r[i]).mean() for i in range(100, n, 100)])))
