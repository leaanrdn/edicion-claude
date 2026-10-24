"""g4_pop_ref.py: marco (borde sup/inf/izq/der) y cabeza de v12 2,13-3,60 a 30 fps (720x1280 -> reporta en 1080)."""
import subprocess, numpy as np, sys
R = 'C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs/v12.mp4'
t0, t1 = 2.13, 3.60
p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', R, '-vf', 'fps=30', '-f', 'rawvideo',
                    '-pix_fmt', 'rgb24', '-'], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, 1280, 720, 3).astype(np.float32)
S = 1.5
for i, f in enumerate(a):
    t = t0 + i / 30
    g = f.mean(-1)
    # borde: columna x=110 (dentro del marco, lejos de la persona) y fila y=600 (centro)
    col = g[:, 110]
    # el marco es mas claro que el fondo oscuro: buscar la fila donde sube > 150 al menos 3 px seguidas
    ys = np.where(col > 120)[0]
    ys = ys[(ys > 250) & (ys < 1150)]
    top = ys.min() if len(ys) else None
    bot = ys.max() if len(ys) else None
    row = g[560, :]
    xs = np.where(row > 120)[0]
    xs = xs[(xs > 20) & (xs < 700)]
    # pelo: fila mas alta con >=8 px muy oscuros (<35) en x 250..470 por encima del marco
    reg = g[200:700, 230:500]
    dark = (reg < 40).sum(1)
    hr = np.where(dark > 10)[0]
    hair = (hr.min() + 200) if len(hr) else None
    if not len(xs):
        print(f'{t:.2f} sin marco'); continue
    print(f'{t:.2f} marco_top={None if top is None else int(top * S)} x=({int(xs.min() * S)},{int(xs.max() * S)}) pelo_y={None if hair is None else int(hair * S)}')
