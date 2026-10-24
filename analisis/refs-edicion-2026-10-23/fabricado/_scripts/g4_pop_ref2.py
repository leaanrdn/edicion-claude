"""g4_pop_ref2.py: por cuadro (30 fps) de v12 2,17-3,53: borde sup del marco (a x=150, 720 de ancho), pelo (columna de la cabeza), en px de 1080."""
import subprocess, numpy as np
R = 'C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs/v12.mp4'
p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '2.15', '-t', '1.45', '-i', R, '-vf', 'fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                   capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, 1280, 720, 3).astype(np.float32)
S = 1.5
for i, f in enumerate(a):
    g = f.mean(-1)
    t = 2.15 + i / 30
    # borde superior: a x=150 y=330..500 el primer salto fuerte a claro (>150) tras fondo oscuro (<70)
    col = g[330:520, 150]
    up = np.where((col[1:] > 140) & (col[:-1] < 90))[0]
    mt = (up[0] + 331) if len(up) else None
    # pelo: columna x=335, buscar el 1.er pixel oscuro (<45) con 6 oscuros seguidos, entre y=260..520
    c2 = g[260:520, 335]
    pelo = None
    for y in range(len(c2) - 6):
        if (c2[y:y + 6] < 45).all() and y > 5:
            pelo = y + 260
            break
    # ancho del marco a y=600: primer/ultimo salto claro desde el fondo oscuro
    row = g[640, :]
    xs = np.where(np.abs(np.diff(row)) > 60)[0]
    print(f'{t:.2f} marco_top={None if mt is None else int(mt * S)} pelo={None if pelo is None else int(pelo * S)} '
          f'dif={None if (mt is None or pelo is None) else int((mt - pelo) * S)} saltos_y640={[int(x * S) for x in xs[:3]]}..{[int(x * S) for x in xs[-3:]]}')
