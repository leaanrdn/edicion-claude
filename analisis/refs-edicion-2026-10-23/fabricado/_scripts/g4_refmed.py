"""g4_refmed.py: mide en la ref v12 (720x1280) el alfa del rotulo por cuadro, y bbox/alto del sub y del rotulo."""
import subprocess, numpy as np, sys
R = 'C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs/v12.mp4'
t0, t1 = 11.70, 12.95
p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', R, '-vf', 'fps=30', '-f', 'rawvideo',
                    '-pix_fmt', 'rgb24', '-'], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, 1280, 720, 3).astype(np.float32)
print(len(a), 'cuadros')
for i, f in enumerate(a):
    t = t0 + i / 30
    g = f.mean(-1)
    # rotulo linea 1: zona izquierda de 'TITU' (x 15..160, y 590..690 en 720x1280 => cell*2.667)
    z = g[560:700, 10:170]
    top = np.percentile(z, 99)
    bg = np.percentile(z, 30)
    # sub: banda y 860-920 (1080 -> 1346 => 897 en 720)
    s = g[870:925, 150:570]
    sm = s > 200
    ys, xs = np.where(sm)
    sb = (xs.min() + 150, xs.max() + 150, ys.min() + 870, ys.max() + 870, int(sm.sum())) if sm.sum() > 30 else None
    print(f'{t:.2f} rot99={top:.0f} bg30={bg:.0f} sub={sb}')
