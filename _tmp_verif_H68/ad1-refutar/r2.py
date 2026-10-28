import subprocess, numpy as np
D = "C:/Users/user/Downloads/"
A = D + "FINAL CLAUDE/FOUNDER-CUERPO-H68-DD-ad1.mp4"
B = D + "FOUNDER-CUERPO-H68-DD-ad1.mp4"
C = D + "FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad1-completo.mp4"
W, H = 270, 480
def frames(path, t0, t1):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", path, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    n = len(raw) // (W * H)
    return np.frombuffer(raw[: n * W * H], np.uint8).reshape(n, H, W).astype(float)
def mse(a, b): return ((a - b) ** 2).mean()
# 1) Downloads/ (B) vs FINAL CLAUDE (A): ventana sello/flecha
fa = frames(A, 42.0, 51.0); fb = frames(B, 42.0, 51.0)
n = min(len(fa), len(fb))
m = np.array([mse(fa[i], fb[i]) for i in range(n)])
print("A vs B ventana sello 43-44.5 max mse:", m[30:80].max().round(0), " fuera (42-42.8):", m[:25].max().round(1), " (45-49):", m[90:200].max().round(1))
# 2) completo vs B: buscar offset hook
# tomo cuadro del sello en B (t=43.7), buscar en C el cuadro mas parecido entre 50-54
fbs = frames(B, 43.70, 43.77)[0]
fc = frames(C, 50.0, 54.0)
d = [mse(fbs, x) for x in fc]
i = int(np.argmin(d)); print("sello B@43.70 -> en C t=", round(50 + i / 30, 3), "mse", round(d[i], 1), " (offset", round(50 + i / 30 - 43.70, 3), ")")
off = 50 + i / 30 - 43.70
# comparar C vs B y C vs A en ventana sello con offset
fcw = frames(C, 43.0 + off, 44.4 + off); fbw = frames(B, 43.0, 44.4); faw = frames(A, 43.0, 44.4)
n = min(len(fcw), len(fbw))
print("C vs B (sello, con sello)  mse medio:", np.mean([mse(fcw[k], fbw[k]) for k in range(n)]).round(1))
print("C vs A (base sin sello)    mse medio:", np.mean([mse(fcw[k], faw[k]) for k in range(n)]).round(1))
fcw = frames(C, 49.3 + off, 49.9 + off); fbw = frames(B, 49.3, 49.9); faw = frames(A, 49.3, 49.9)
n = min(len(fcw), len(fbw))
print("flecha C vs B:", np.mean([mse(fcw[k], fbw[k]) for k in range(n)]).round(1), " C vs A:", np.mean([mse(fcw[k], faw[k]) for k in range(n)]).round(1))
