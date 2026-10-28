import subprocess, numpy as np, sys, os
B = "C:/Users/user/Downloads/FINAL CLAUDE/"
OUT = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad2/"
F = {
 "comp": B + "FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad2-completo.mp4",
 "hook": B + "FOUNDER-H68-R1-REVERTIR-ad2.mp4",
 "body": B + "FOUNDER-CUERPO-H68-DD-ad1.mp4",
 "h67": B + "FOUNDER-H67-R1-SILENCIO/FOUNDER-H67-R1-SILENCIO-ad2-completo.mp4",
}
W, H = 108, 192
for k, p in F.items():
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8).reshape(-1, H, W)
    np.save(OUT + f"v_{k}.npy", a)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True)
    s = np.frombuffer(r.stdout, np.float32)
    np.save(OUT + f"a_{k}.npy", s)
    print(k, a.shape, s.shape, len(s) / 48000)
