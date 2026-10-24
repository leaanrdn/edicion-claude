"""g5_ramp.py video t0 t1 x0,y0,x1,y1(fracciones) : luz media y nitidez (varianza del Laplaciano) por cuadro a 30 fps en una zona libre de texto.
Sirve para la rampa de desenfoque/oscurecido. Uso: python g5_ramp.py ref.mp4 10.9 11.5 0,0.02,1,0.12"""
import sys, numpy as np, cv2
v, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
x0, y0, x1, y1 = [float(q) for q in sys.argv[4].split(',')]
cap = cv2.VideoCapture(v)
vf = cap.get(cv2.CAP_PROP_FPS)
n = int(round((t1 - t0) * 30))
for i in range(n + 1):
    t = t0 + i / 30
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * vf)))
    ok, f = cap.read()
    if not ok:
        break
    H, W = f.shape[:2]
    g = cv2.cvtColor(f[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)], cv2.COLOR_BGR2GRAY).astype(np.float32)
    lap = cv2.Laplacian(cv2.resize(g, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.CV_32F).var()
    print('%.2f  luz %.1f  nitidez %.1f' % (t, g.mean(), lap))
