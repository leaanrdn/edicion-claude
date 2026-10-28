# -*- coding: utf-8 -*-
import numpy as np, subprocess
src = open("C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/costura/medir.py", encoding="utf-8").read().rsplit("main(int", 1)[0]
ns = {}
exec(src, ns)
frames = ns["frames"]; D = ns["D"]
for i in (1, 2):
    p = f"{D}/FINAL CLAUDE/FOUNDER-H67-R1-SILENCIO/FOUNDER-H67-R1-SILENCIO-ad{i}-completo.mp4"
    f = frames(p, 54, 96)
    lum = f.mean(axis=(1, 2)); d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
    big = [k + 1 for k in range(len(d)) if d[k] > 40][:6]
    print("ad", i, "primeros cortes fuertes", big)
    k0 = big[0] if big else 0
    for s in big[:2]:
        print(" ", " ".join(f"{k}:{lum[k]:.0f}:{d[k]:.1f}" for k in range(s - 6, s + 10)))
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    import re
    print(re.findall(r"Peak:\s+([-\d.]+) dBFS", r.stderr), re.findall(r"I:\s+([-\d.]+) LUFS", r.stderr))
