"""g2_escala.py <video> <t0> <t1> [y0 y1 en px de 1280]: escala del fondo cuadro a cuadro (30 fps) vía ORB+affine parcial sobre una banda.
Imprime: t, escala acumulada vs el 1.er cuadro, salto vs el cuadro anterior (marca los >=3 %)."""
import sys, subprocess
import numpy as np, cv2
v, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
y0, y1 = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 380)
W, H = 360, 640
p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", v, "-vf", f"fps=30,scale={W}:{H}", "-f", "rawvideo",
                      "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE, creationflags=0x08000000)
orb = cv2.ORB_create(800)
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
prev, acc, i = None, 1.0, 0
sy0, sy1 = int(y0 * H / 1280), int(y1 * H / 1280)
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H:
        break
    g = np.frombuffer(b, np.uint8).reshape(H, W)[sy0:sy1]
    kp, ds = orb.detectAndCompute(g, None)
    s = 1.0
    if prev is not None and ds is not None and prev[1] is not None and len(kp) > 8:
        m = bf.match(prev[1], ds)
        if len(m) > 8:
            a = np.float32([prev[0][x.queryIdx].pt for x in m])
            c = np.float32([kp[x.trainIdx].pt for x in m])
            M, inl = cv2.estimateAffinePartial2D(a, c, ransacReprojThreshold=2.0)
            if M is not None and inl.sum() > 8:
                s = float(np.hypot(M[0, 0], M[1, 0]))
    acc *= s
    flag = "  <-- SALTO %+.1f%%" % ((s - 1) * 100) if abs(s - 1) >= 0.03 else ""
    print(f"{t0 + i / 30:.2f} acc {acc:.3f} paso {s:.3f}{flag}")
    prev = (kp, ds)
    i += 1
