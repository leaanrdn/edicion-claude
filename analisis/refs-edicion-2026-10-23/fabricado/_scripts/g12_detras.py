"""g4_detras.py (G4, 23-10): DETRAS rehecho capa por capa a 30 fps contra v12 11,70-12,83.
Corre con .venv-voz. Cambios contra replica.py: reencuadre x1,52 -> corte -> fondo oscuro, fundido LINEAL 7 cuadros 0,17->1,0,
sub SECO 1 cuadro antes de la voz (onset medido por energia), sub en blanco 2 cuadros en el corte, rotulo con la palabra clave
(PITIDO) FUERA de la cabeza, salida seca."""
import sys, time, json
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
import subprocess
from prof_lib import *
from PIL import ImageFont

BASE = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
A = DL + '_PRUEBA-SISTEMA-22-10/ad4/edit/'
A_FR, A_AL, A_VOZ = A + '_compose/video_concat.mp4', A + '_compose/video_concat_alfa.mp4', A + '_compose/voz.wav'
INTER = GF + 'Inter/Inter_opsz_wght.ttf'
POP = GF + 'Poppins/Poppins-Bold.ttf'
T0, DUR = 5.10, 3.0333
NF = int(round(DUR * FPS))


def lf(path, size, axes=None):
    f = ImageFont.truetype(path, int(size))
    if axes:
        f.set_variation_by_axes(axes)
    return f


def fit(path, txt, target_w, axes=None):
    sz = 200
    for _ in range(25):
        f = lf(path, sz, axes)
        bb = f.getbbox(txt, anchor='ls')
        w = bb[2] - bb[0]
        if abs(w - target_w) < 2:
            break
        sz = max(8, int(round(sz * target_w / w)))
    return lf(path, sz, axes), sz


def onsets(words):
    """onset real de cada palabra: primer cuadro de 10 ms con energia >= 25 % del maximo local, en [ws-0,20, ws+0,05]."""
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', A_VOZ, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True)
    a = np.frombuffer(p.stdout, np.int16).astype(np.float32) / 32768
    r = np.array([np.sqrt((a[i:i + 160] ** 2).mean()) for i in range(0, len(a) - 160, 160)])
    out = []
    for w, ws in words:
        i0, i1 = int((ws - 0.20) * 100), int((ws + 0.05) * 100)
        loc = r[i0:i1]
        mx = r[int((ws - 0.20) * 100):int((ws + 0.25) * 100)].max()
        im = int(np.argmin(loc[:max(5, len(loc) - 3)]))      # el valle antes de la palabra
        k = np.where(loc[im:] >= 0.25 * mx)[0]
        out.append((w, (i0 + im + (k[0] if len(k) else 0)) / 100))
    return out


WORDS = [('prendida', 5.04), ('porque', 5.54), ('no', 5.96), ('paras', 6.24), ('de', 6.44), ('escuchar', 6.64),
         ('el', 7.08), ('pitido', 7.26), ('en', 7.58), ('el', 7.70), ('oído', 7.82)]
ON = onsets(WORDS)
print('onsets', [(w, round(t, 2)) for w, t in ON])
ON_ESC = dict(ON)['escuchar']
ON_PIT = dict(ON)['pitido']
L = int(round((ON_PIT - T0) * FPS)) - 2          # g12: en la ref corte+oscurecido y título llegan JUNTOS: el corte va a «pitido» -2 cuadros
FT = L                                           # (antes caía en «escuchar», 0,5 s antes del título)
print('L', L, 't', T0 + L / FPS, 'FT', FT)
ZOOM0, ZOOM1 = 1.52, 1.19                          # ref: cara 556 / 434 / 365 px
FACE = (545, 420)                                  # centro de cara de nuestro plano; la ref baja la cara ~89 px al aterrizar
ORG = (FACE[0], FACE[1] + 171)

# rotulo: 2 renglones ENCIMA/rozando la cabeza (clave visible) + 1 detras
pelo = 262
# G9: GEOMETRIA DE LA REF v12 (medida): los 3 renglones a la altura de la cara, la cara tapa el centro.
# ref: ojos y=810, cara (Haar) 374 px de ancho; centros de renglon -0,404 / +0,152 / +0,598 anchos-de-cara desde los ojos;
# anchos 88 / 80 / 82 % del cuadro. Nuestro: ojos y=608, cara 526 px.
EYES, FW = 608, 526
# G10 (regla Leandro 23-10, texto DETRAS de la cabeza): <= 8 caracteres por renglón, 1 renglón, palabra que se DICE y entra cuando se dice.
K_ROW = float(sys.argv[1]) if len(sys.argv) > 1 else -0.55   # arriba del 1.er renglón de la ref (-0,404): 74 % visible
lines = [('PITIDO', .88, K_ROW)]       # ancho de renglón de la ref 80-88 %
LAY = []
for i, (txt, wf, k_) in enumerate(lines):
    f, sz = fit(INTER, txt, wf * W, axes=[14, 800])
    cap = -f.getbbox('H', anchor='ls')[1]
    base_y = EYES + k_ * FW + cap / 2
    a, sh = text_layer(txt, f, W / 2, base_y, shadow=(14, 0.35, 4), anchor='ms')
    LAY.append((txt, a, sh, sz, cap, base_y))
print('renglones', [(l[0], l[3], l[4], l[5]) for l in LAY])

# sub: ancho de «títulos» de la ref = 163 px
f54 = lf(POP, 54)
w54 = f54.getlength('títulos')
ssz = int(round(54 * 163 / w54))
fsub = lf(POP, ssz)
print('sub size', ssz)
YSUB = pelo + 826
subs = []
for i, (w, ts) in enumerate(ON):
    te = ON[i + 1][1] if i + 1 < len(ON) else 99
    a, sh = text_layer(w, fsub, W / 2, YSUB, shadow=(10, 0.6, 3))
    f0 = int(round((ts - T0) * FPS)) - 1
    f1 = int(round((te - T0) * FPS)) - 1
    subs.append((f0, f1, a, sh, w))

ROT_COL = (210, 210, 210)
vis = {}
log = []


def fn(n, t, x, mf):
    h, w_ = x.shape[:2]
    if n < L - 1:
        o = scale_about(x, ZOOM0, *ORG)
        m = None
    elif n == L - 1:
        o = scale_about(x, ZOOM1, *ORG)
        m = None
    else:
        o = x.copy()
        m = mf
    if m is not None and n >= L:                 # g10: el fondo oscuro sigue hasta el final (el rótulo entra en «pitido», 18 cuadros después)
        bg = x * 0.52     # absoluto de la ref (bg p30 = 59) sobre nuestra pared (45 con x0,40)
        if n >= FT:
            u = n - FT
            k = min(1.0, 0.17 + 0.8 * u / 6.0)
            for txt, a, sh, sz, cap, by in LAY:
                paint(bg, a, sh, ROT_COL, k=k)
                if u == 12:
                    vis[txt] = float((a * (1 - mf)).sum() / a.sum())
        o = bg * (1 - mf[..., None]) + x * mf[..., None]
    # sub: seco; en blanco los 2 cuadros del corte
    if not (L - 1 <= n <= L):
        for f0, f1, a, sh, w in subs:
            if f0 <= n < f1:
                paint(o, a, sh, (255, 255, 255))
                break
    return o


w = Writer(BASE + 'DETRAS/nuestro.mp4', A_VOZ, T0, DUR)
n = 0
for x, m in zip(read_frames(A_FR, T0, DUR), read_frames(A_AL, T0, DUR, gray=True)):
    mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 0.8)
    w.write(np.clip(fn(n, n / FPS, x.astype(np.float32), mf), 0, 255))
    n += 1
w.close()
print('cuadros', n, 'visible por renglon (cuadro L+13)', {k: round(v, 2) for k, v in vis.items()})
json.dump({'nombre': 'DETRAS · rótulo en 3 renglones detrás de la silueta', 'ref': 'v12', 't0': 11.67, 't1': 12.83, 'palabra': 'pitido',
           't_palabra_nuestro': round(ON_PIT - T0, 2)}, open(BASE + 'DETRAS/par.json', 'w'), ensure_ascii=False)
print('L frame idx', L, 'rotulo frames', L + 1, '-', L + 31)
