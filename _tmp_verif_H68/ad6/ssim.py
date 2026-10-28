import subprocess, re
B = "C:/Users/user/Downloads/FINAL CLAUDE/"
C = B + "FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad6-completo.mp4"
Q = "C:/Users/user/Downloads/FOUNDER-CUERPO-H68-DD-ad1.mp4"   # cuerpo de Downloads (10:55)
Q2 = B + "FOUNDER-CUERPO-H68-DD-ad1.mp4"                       # cuerpo FINAL CLAUDE (10:05)
H = B + "FOUNDER-H68-R1-REVERTIR-V2/FOUNDER-H68-R1-REVERTIR-ad6.mp4"
OFF = 223/30
def ssim(a, ta, b, tb, dur):
    cmd = ["ffmpeg", "-nostats", "-ss", f"{ta:.3f}", "-t", f"{dur}", "-i", a, "-ss", f"{tb:.3f}", "-t", f"{dur}", "-i", b, "-lavfi",
           "[0:v]scale=540:960,setparams=range=tv:colorspace=bt709[a];[1:v]scale=540:960,setparams=range=tv:colorspace=bt709[b];[a][b]ssim", "-f", "null", "-"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    m = re.findall(r"All:([0-9.]+)", p.stderr)
    return float(m[-1]) if m else None
print("COMPLETO vs CUERPO(Downloads 10:55), 1 s cada punto")
for t in (1.0, 5.0, 12.0, 20.0, 28.0, 36.0, 40.0, 47.0, 51.5, 54.0, 55.5):
    print(f" t_cuerpo={t:5.1f} comp={t+OFF:6.2f} ssim={ssim(C, t+OFF, Q, t, 1)}")
print("COMPLETO vs CUERPO(FINAL CLAUDE 10:05)")
for t in (5.0, 20.0, 43.0, 44.0, 53.0):
    print(f" t_cuerpo={t:5.1f} ssim={ssim(C, t+OFF, Q2, t, 1)}")
print("COMPLETO vs HOOK(V2)")
for t in (0.3, 1.5, 3.0, 4.5, 6.0, 7.0):
    print(f" t_hook={t:4.1f} ssim={ssim(C, t, H, t, 0.3)}")
print("COLA: ultimos 6 s completo vs cuerpo, ssim cada 0.5 s (0.1 s medido al promedio de 3 cuadros)")
for k in range(0, 12):
    t = 50.9 + k*0.5
    print(f" t_cuerpo={t:5.2f} ssim={ssim(C, t+OFF, Q, t, 0.1)}")
