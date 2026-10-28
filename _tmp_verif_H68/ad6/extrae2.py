import subprocess, numpy as np
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
B = "C:/Users/user/Downloads/FINAL CLAUDE/"
F = {
 "comp": B + "FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad6-completo.mp4",
 "cuer": B + "FOUNDER-CUERPO-H68-DD-ad1.mp4",
}
for k, f in F.items():
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=30,scale=108:192:in_color_matrix=bt709:in_range=tv,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(p.stdout, np.uint8).reshape(-1, 192, 108)
    np.save(D + k + "_gray709.npy", a)
    print(k, a.shape)
c = np.load(D+"comp_gray709.npy").astype(np.float32)
q = np.load(D+"cuer_gray709.npy").astype(np.float32)
def mse(a, b): return float(((a-b)**2).mean())
print("mean diff frame600", float((c[600]-q[377]).mean()), "mse", mse(c[600], q[377]))
m = np.array([mse(c[223+i], q[i]) for i in range(len(q))])
print("mse por cuerpo frame: percentiles", np.percentile(m,[50,90,99,100]).round(2))
for a in range(0, len(q), 100): print(a, round(float(m[a:a+100].mean()),2), round(float(m[a:a+100].max()),2))
print("last 12 frames mse", m[-12:].round(2))
print("first 14 frames mse", m[:14].round(1))
