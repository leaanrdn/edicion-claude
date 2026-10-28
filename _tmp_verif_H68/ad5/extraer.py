import subprocess, numpy as np, os, sys
D = "C:/Users/user/Downloads/EdicionClaude/_tmp_verif_H68/ad5/"
F = "C:/Users/user/Downloads/FINAL CLAUDE/"
files = {
 "comp": F + "FOUNDER-H68-R1-REVERTIR/FOUNDER-H68-R1-REVERTIR-ad5-completo.mp4",
 "hook": F + "FOUNDER-H68-R1-REVERTIR-ad5.mp4",
 "body": F + "FOUNDER-CUERPO-H68-DD-ad1.mp4",
 "h67": F + "FOUNDER-H67-R1-SILENCIO/FOUNDER-H67-R1-SILENCIO-ad5-completo.mp4",
}
for k, p in files.items():
    if not os.path.exists(p):
        print("no existe", k, p); continue
    # audio mono 48k float
    subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-vn","-ac","1","-ar","48000","-f","f32le",D+k+".pcm"],check=True)
    # video gray 108x192
    subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-an","-vf","scale=108:192,format=gray","-f","rawvideo",D+k+".gray"],check=True)
    a = np.fromfile(D+k+".pcm",dtype=np.float32)
    v = np.fromfile(D+k+".gray",dtype=np.uint8).reshape(-1,192,108)
    print(k, "audio s", len(a)/48000, "frames", len(v), "dur", len(v)/30)
