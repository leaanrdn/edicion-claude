import subprocess, numpy as np, os, sys
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad6/"
B = "C:/Users/user/Downloads/FINAL CLAUDE/"
F = {
 "comp": B + "FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad6-completo.mp4",
 "hook": B + "FOUNDER-H68-R1-REVERTIR-V2/FOUNDER-H68-R1-REVERTIR-ad6.mp4",
 "cuer": B + "FOUNDER-CUERPO-H68-DD-ad1.mp4",
 "h67": B + "FOUNDER-H67-R1-SILENCIO/FOUNDER-H67-R1-SILENCIO-ad6-completo.mp4",
}
for k, f in F.items():
    # gray frames 108x192 @30
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=30,scale=108:192,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(p.stdout, np.uint8).reshape(-1, 192, 108)
    np.save(D + k + "_gray.npy", a)
    # audio mono 48k float32
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True)
    w = np.frombuffer(p.stdout, np.float32)
    np.save(D + k + "_aud.npy", w)
    print(k, a.shape, w.shape, w.shape[0] / 48000)
