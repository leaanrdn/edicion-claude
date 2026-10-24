"""g5_tira.py video t0 t1 fps prefijo [ancho=270] [cols=4] [filas=3] -> tiras con el tiempo escrito."""
import sys, numpy as np, cv2
v, t0, t1, fps, pre = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
tw = int(sys.argv[6]) if len(sys.argv) > 6 else 270
cols = int(sys.argv[7]) if len(sys.argv) > 7 else 4
rows = int(sys.argv[8]) if len(sys.argv) > 8 else 3
cap = cv2.VideoCapture(v)
vf = cap.get(cv2.CAP_PROP_FPS)
n = int(round((t1 - t0) * fps))
frames = []
for i in range(n):
    t = t0 + i / fps
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * vf)))
    ok, f = cap.read()
    if not ok:
        break
    h = int(f.shape[0] * tw / f.shape[1])
    f = cv2.resize(f, (tw, h), interpolation=cv2.INTER_AREA)
    cv2.putText(f, '%.2f' % t, (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    frames.append(f)
per = cols * rows
for s in range(0, len(frames), per):
    ch = frames[s:s + per]
    while len(ch) < per:
        ch.append(np.zeros_like(frames[0]))
    g = np.vstack([np.hstack(ch[r * cols:(r + 1) * cols]) for r in range(rows)])
    cv2.imwrite('%s_%02d.jpg' % (pre, s // per), g, [cv2.IMWRITE_JPEG_QUALITY, 85])
print(len(frames), 'cuadros')
