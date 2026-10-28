# -*- coding: utf-8 -*-
import subprocess, sys, re, json
D = "C:/Users/user/Downloads"
OUT = f"{D}/EdicionClaude/_tmp_verif_H68/costura"
i = int(sys.argv[1])
comp = f"{D}/FINAL CLAUDE/FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad{i}-completo.mp4"


def run(args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", comp] + args + ["-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stderr


res = {"ad": i}
e = run(["-an", "-vf", "blackdetect=d=0.04:pix_th=0.12"])
res["black"] = re.findall(r"black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)", e)
e = run(["-an", "-vf", "freezedetect=n=-55dB:d=0.4"])
res["freeze"] = list(zip(re.findall(r"freeze_start: ([\d.]+)", e), re.findall(r"freeze_end: ([\d.]+)", e), re.findall(r"freeze_duration: ([\d.]+)", e)))
e = run(["-an", "-vf", "scdet=t=14:s=1"])
res["scdet"] = re.findall(r"lavfi.scd.score: ([\d.]+), lavfi.scd.time: ([\d.]+)", e)
e = run(["-vn", "-af", "silencedetect=n=-45dB:d=0.25"])
res["silencio"] = list(zip(re.findall(r"silence_start: (-?[\d.]+)", e), re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", e)))
e = run(["-vn", "-af", "ebur128=peak=true"])
m = re.search(r"Summary:.*", e, re.S)
res["ebur"] = m.group(0) if m else e[-800:]
json.dump(res, open(f"{OUT}/detect_ad{i}.json", "w"), indent=1, ensure_ascii=False)
print("== ad", i)
print("black", res["black"])
print("freeze", res["freeze"])
print("scdet", res["scdet"])
print("silencio", res["silencio"])
print(re.sub(r"\n\s*\n", "\n", res["ebur"])[:700])
