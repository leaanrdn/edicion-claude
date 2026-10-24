"""g4_nuestro_med.py <mp4> <f0> <f1> <x0,y0,x1,y1 zona rotulo> <x0,y0,x1,y1 zona sub> : por cuadro (30 fps) brillo p99 de la zona del rotulo,
brillo p30 de la zona (fondo) y bbox de pixeles >235 en la zona del sub."""
import sys, subprocess, numpy as np
v, f0, f1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
zr = [int(x) for x in sys.argv[4].split(',')]
zs = [int(x) for x in sys.argv[5].split(',')]
p = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', 'fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, 1920, 1080, 3)
for n in range(f0, min(f1, len(a))):
    g = a[n].astype(np.float32).mean(-1)
    z = g[zr[1]:zr[3], zr[0]:zr[2]]
    s = g[zs[1]:zs[3], zs[0]:zs[2]] > 235
    ys, xs = np.where(s)
    sb = (int(xs.min() + zs[0]), int(xs.max() + zs[0]), int(ys.min() + zs[1]), int(ys.max() + zs[1]), int(s.sum())) if s.sum() > 40 else None
    print(f'n{n} t{n / 30:.3f} rot99={np.percentile(z, 99):.0f} bg30={np.percentile(z, 30):.0f} sub={sb}')
