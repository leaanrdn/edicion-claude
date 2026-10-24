"""g10: mide el círculo rojo a mano alzada de la ref v01 (3,0-5,2 s). Python: .venv-voz."""
import subprocess, numpy as np, cv2, json
S = 'C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs/v01.mp4'
T0, DUR = 3.0, 2.3
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(T0), '-t', str(DUR), '-i', S, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                     capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 1280, 720, 3)
res = []
prev = None
for i, f in enumerate(fr):
    b, g, r = [f[..., k].astype(int) for k in range(3)]
    m = (r > 150) & (g < 90) & (b < 90) & (r - g > 90)
    m[:900] = False
    ys, xs = np.nonzero(m)
    t = round(T0 + i / 30, 3)
    if len(xs) < 15:
        res.append((t, 0)); continue
    res.append((t, len(xs), int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())))
last = None
for r_ in res:
    if r_[1] != 0 or (last is not None and last != 0):
        print(r_)
    last = r_[1]
# color medio y grosor al final del trazo
k = max(range(len(res)), key=lambda j: res[j][1])
f = fr[k]; b, g, r = [f[..., c].astype(int) for c in range(3)]
m = (r > 150) & (g < 90) & (b < 90) & (r - g > 90); m[:900] = False
print('max en', res[k][0], 'color RGB medio', [int(x[m].mean()) for x in (r, g, b)])
dist = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 3)
print('grosor aprox (2*max local medio) px de 720:', round(float(2 * dist[m].mean()), 1), 'max', round(float(2 * dist.max()), 1))
