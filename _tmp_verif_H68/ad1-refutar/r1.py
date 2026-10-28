import subprocess, numpy as np, sys
D = "C:/Users/user/Downloads/"
A = D + "FINAL CLAUDE/FOUNDER-CUERPO-H68-DD-ad1.mp4"
B = D + "FOUNDER/FOUNDER-CUERPO-H68-DD/ad1/edit/final_flecha_sello.mp4"
C = D + "FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad1-completo.mp4"
W, H = 270, 480

def frames(path, t0, t1):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", path, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    n = len(raw) // (W * H)
    return np.frombuffer(raw[: n * W * H], np.uint8).reshape(n, W, H if False else W) if False else np.frombuffer(raw[: n * W * H], np.uint8).reshape(n, H, W).astype(float)

# find the offset hook length in completo: compare A (cuerpo suelto) vs C over a stable window
def mse(a, b):
    return ((a - b) ** 2).mean()

# frame-by-frame diff A vs B across the whole body (30 fps?)
import json
def fps(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate,nb_frames,width,height", "-of", "json", p], capture_output=True, text=True).stdout
    return json.loads(o)["streams"][0]
for p in (A, B, C):
    print(p.split("/")[-1], fps(p))

t0, t1 = 40.0, 52.0
fa = frames(A, t0, t1); fb = frames(B, t0, t1)
n = min(len(fa), len(fb))
print("frames", len(fa), len(fb))
r = []
for i in range(n):
    r.append(mse(fa[i], fb[i]))
r = np.array(r)
idx = np.where(r > 20)[0]
print("frames con mse>20 (t abs):", [(round(t0 + i / 30, 2), round(r[i], 0)) for i in idx[:5]], "...", len(idx))
if len(idx):
    print("rango", t0 + idx[0] / 30, t0 + idx[-1] / 30)
print("mse base mediana", np.median(r))
