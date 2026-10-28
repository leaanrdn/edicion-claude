# -*- coding: utf-8 -*-
import subprocess, re
D = "C:/Users/user/Downloads"
NH = {1: 248, 2: 153, 3: 202, 4: 207, 5: 224, 6: 223}
def lufs(p, ss=None, t=None):
    a = ["ffmpeg", "-hide_banner", "-nostats"]
    if ss is not None: a += ["-ss", str(ss)]
    if t is not None: a += ["-t", str(t)]
    a += ["-i", p, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]
    r = subprocess.run(a, capture_output=True, text=True)
    m = re.search(r"I:\s+(-?[\d.]+) LUFS", r.stderr[r.stderr.rfind("Summary"):])
    tp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr[r.stderr.rfind("Summary"):])
    return m.group(1) if m else None, tp.group(1) if tp else None
for i in range(1, 7):
    p = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"
    ec0 = NH[i] / 30 + 50.9
    total = lufs(p)
    music = lufs(p, ss=ec0 + 0.3, t=4.2)
    voz_hook = lufs(f"{D}/FOUNDER/FOUNDER-H68-R1-REVERTIR/ad{i}/edit/final_sinmusica.mp4")
    print(f"ad{i}: completo LUFS/TP {total}; música sola (endcard) LUFS {music[0]}; hook suelto LUFS/TP {voz_hook}")
print("cuerpo suelto (Downloads, con sello):", lufs(f"{D}/FOUNDER-CUERPO-H68-DD-ad1.mp4"))
