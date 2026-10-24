"""Mide el desenfoque (varianza del Laplaciano en la zona de la persona, 720x1280) de la ref v13 (11.4-12.9 s) y de NUESTRO clip
con varios sigma. Uso: python desenfoque_medir.py"""
import subprocess, numpy as np, cv2
REF = 'C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/refs/v13.mp4'
B = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
CL = B + '_work/C_7.0.mp4'
Z = (150, 620, 950, 1280)  # x0,x1,y0,y1 en 720x1280 = torso de la persona (fuera de la ventana y del texto eventual de la ref)


def frames(src, t0, dur, fps=5):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(dur), '-i', src, '-vf', f'fps={fps},scale=720:1280', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    p = subprocess.run(cmd, capture_output=True)
    a = np.frombuffer(p.stdout, np.uint8)
    n = a.size // (720 * 1280 * 3)
    return a[:n * 720 * 1280 * 3].reshape(n, 1280, 720, 3)


def lapv(fr):
    g = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY).astype(np.float32)
    z = g[Z[2]:Z[3], Z[0]:Z[1]]
    z = cv2.resize(z, (z.shape[1] // 4, z.shape[0] // 4), interpolation=cv2.INTER_AREA)   # banda media: el ruido del codec no manda
    return float(cv2.Laplacian(z, cv2.CV_32F).var()), float(z.mean())


rv = [lapv(f) for f in frames(REF, 11.6, 1.6)]
print('REF v13 11.6-13.2: lapvar', [round(v[0], 1) for v in rv], 'luma', [round(v[1]) for v in rv])
ref_lv = float(np.median([v[0] for v in rv]))
ref_l = float(np.median([v[1] for v in rv]))
ref_sharp = [lapv(f) for f in frames(REF, 1.2, 1.4)]
print('REF v13 sin desenfoque (1.2-2.6 s) lapvar', round(float(np.median([v[0] for v in ref_sharp])), 1), 'luma', round(float(np.median([v[1] for v in ref_sharp]))))
rs = frames(REF, 1.2, 1.4)
print('--- sigma de la ref: su propio cuadro nítido (1.2-2.6 s) desenfocado y oscurecido x0,66 hasta igualar lapvar', round(ref_lv, 1))
for sg in (2, 3, 4, 5, 6, 8, 10, 12, 16, 20):
    out = [lapv(np.clip(cv2.GaussianBlur(f.astype(np.float32), (0, 0), sg) * 0.66, 0, 255).astype(np.uint8)) for f in rs]
    print('sigma(720)', sg, '= sigma(1080)', round(sg * 1.5, 1), 'lapvar', round(float(np.median([o[0] for o in out])), 2))
src = frames(CL, 0.5, 2.0)
print('NUESTRO sin efecto: lapvar', round(float(np.median([lapv(f)[0] for f in src])), 1), 'luma', round(float(np.median([lapv(f)[1] for f in src]))))
for sg in (4, 6, 8, 10, 12, 16, 20, 24, 32):
    out = []
    for f in src:
        b = cv2.GaussianBlur(f.astype(np.float32), (0, 0), sg * 720 / 1080).astype(np.float32)
        out.append(lapv(np.clip(b * 0.55, 0, 255).astype(np.uint8)))
    print('sigma(1080)', sg, 'lapvar', round(float(np.median([o[0] for o in out])), 1), 'luma', round(float(np.median([o[1] for o in out]))))
print('objetivo ref lapvar', round(ref_lv, 1), 'luma', round(ref_l))
