"""Tope del pelo POR CUADRO (python de .venv-voz: ultralytics yolov8n-pose + escaneo de luma sobre la columna de la nariz). Uso: pelo_frames.py clip.mp4 out.json"""
import sys, json, subprocess, numpy as np
from ultralytics import YOLO
src, out = sys.argv[1], sys.argv[2]
W, H = 1080, 1920
m = YOLO("C:/Users/user/Downloads/EdicionClaude/yolov8n-pose.pt")
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H},fps=30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     stdout=subprocess.PIPE)
res = []
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    r = m(fr, verbose=False)[0]
    if r.keypoints is None or len(r.boxes) == 0:
        res.append(None)
        continue
    k = r.keypoints.xy[int(r.boxes.conf.argmax())].cpu().numpy()
    nx, ny = k[0]
    ey = (k[1][1] + k[2][1]) / 2
    lum = fr.astype(np.float32).mean(2)
    x0, x1 = int(nx - 90), int(nx + 90)
    top = None
    hair = False
    for y in range(int(ey) - 20, 60, -2):  # subir desde los ojos: piel -> pelo oscuro -> fondo claro
        v = lum[y:y + 2, x0:x1].mean()
        if not hair and v < 80:
            hair = True
        elif hair and v > 105:
            top = y + 2
            break
    res.append({"nx": float(nx), "ny": float(ny), "ey": float(ey), "pelo": top})
json.dump(res, open(out, "w"))
print(len(res), [r["pelo"] if r else None for r in res[::15]])
