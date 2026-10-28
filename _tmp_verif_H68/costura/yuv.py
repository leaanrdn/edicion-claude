# -*- coding: utf-8 -*-
import subprocess, numpy as np
D = "C:/Users/user/Downloads"
def yuv(p, t, w=108, h=192):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", p, "-frames:v", "1", "-vf", f"scale={w}:{h}:flags=area,format=yuv444p", "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8).reshape(3, h, w).astype(float)
    return a.reshape(3, -1).mean(axis=1)
body = f"{D}/FINAL CLAUDE/FOUNDER-CUERPO-H68-DD-ad1.mp4"
comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad1-completo.mp4"
hook = f"{D}/FOUNDER/FOUNDER-H68-R1-REVERTIR/ad1/edit/final_sinmusica.mp4"
for t in (10, 25, 40, 50.5):
    print("t body", t, "Y,U,V body", yuv(body, t).round(1), "comp", yuv(comp, t + 248 / 30).round(1))
print("hook t=3 hook", yuv(hook, 3).round(1), "comp", yuv(comp, 3).round(1))
# seam
print("hook ult (7.9) standalone", yuv(hook, 7.9).round(1), "comp", yuv(comp, 7.9).round(1))
print("body ini (0.5) standalone", yuv(body, 0.5).round(1), "comp", yuv(comp, 8.27 + 0.5).round(1))
