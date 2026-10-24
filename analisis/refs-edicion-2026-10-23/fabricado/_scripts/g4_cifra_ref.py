"""g4_cifra_ref.py: deriva de los textos de v10 0-2,9 a 30 fps (centroide/bbox de lima y del blanco grande, 720x1280)."""
import subprocess, numpy as np
R = 'C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs/v10.mp4'
p = subprocess.run(['ffmpeg', '-v', 'error', '-t', '2.95', '-i', R, '-vf', 'fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, 1280, 720, 3).astype(np.int16)
print(len(a), 'cuadros')
base = None
for n in range(0, len(a), 6):
    f = a[n]
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    lima = (r > 170) & (g > 200) & (b < 150) & (g - b > 80)
    top = lima[100:480]
    bot = lima[480:]
    def bb(m, y0):
        ys, xs = np.where(m)
        return (int(xs.min()), int(xs.max()), int(ys.min() + y0), int(ys.max() + y0)) if len(xs) > 200 else None
    wh = (r > 245) & (g > 245) & (b > 245)
    big = wh[160:520, 0:720]
    ys, xs = np.where(big)
    print(f'{n / 30:.2f} lima_arriba={bb(top, 100)} lima_abajo={bb(bot, 480)} blanco_grande n={int(big.sum())} bbox=({xs.min()},{xs.max()},{ys.min() + 160},{ys.max() + 160})')
