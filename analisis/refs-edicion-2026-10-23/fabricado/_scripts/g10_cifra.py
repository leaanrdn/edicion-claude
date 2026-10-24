"""g4_cifra.py (G4, 23-10): CIFRA rehecho contra v10 0-2,87 (titular de 5 capas, estatico, seco desde el cuadro 0).
Cambios contra replica.py: Abril Fatface con interletra NEGATIVA (la ref se pisa: «al mes»), «+» grueso, sans Poppins Bold,
orden de capas (sans ENCIMA del lima), «Hoy / somos / +5000 / personas» (sin «más de» + «+» duplicado), «en/Argentina» a x=723 como la ref,
vida 2,9 s, sub 1 cuadro antes de la voz (onset medido). Corre con .venv-voz."""
import sys, json, subprocess
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *
from PIL import ImageFont

BASE = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
FR, AL, AU = BASE + '_work/B_12.9_frente.mp4', BASE + '_work/B_12.9_alfa.mp4', BASE + '_work/B_12.9.mp4'
FNT = 'C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/g4/fnt/AbrilFatface-Regular.ttf'
POP = GF + 'Poppins/Poppins-Bold.ttf'
T0, DUR = 12.9, 4.46     # g10: termina en el silencio (4,22-4,50 del clip) tras «bajarlo»; antes 4,6 cortaba el arranque de «y…»
WHITE, LIME = (255, 255, 255), (214, 236, 110)
TRACK = -0.055          # em; la ref se pisa («al mes», «50»)


def head_top(al, t0, dur):
    tops = [np.where((m > 128).sum(axis=1) > 6)[0].min() for m in read_frames(al, t0, dur, gray=True)]
    return int(np.median(tops))


def adv(f, txt, track):
    sz = f.size
    xs, x = [], 0.0
    for ch in txt:
        xs.append(x)
        x += f.getlength(ch) + track * sz
    return xs, x - track * sz


def mk(path, txt, target_w, track, axes=None):
    sz = 200
    for _ in range(25):
        f = ImageFont.truetype(path, sz)
        _, w = adv(f, txt, track)
        if abs(w - target_w) < 2:
            break
        sz = max(8, int(round(sz * target_w / w)))
    return ImageFont.truetype(path, sz), sz


def lay(txt, f, track, cx=None, left=None, cy=0, shadow=(14, 0.45, 5)):
    """capa con interletra; centrada en cx o con borde izq en `left`; cy = centro de la TINTA."""
    xs, w = adv(f, txt, track)
    x0 = (cx - w / 2) if cx is not None else left
    im = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(im)
    for ch, x in zip(txt, xs):
        d.text((x0 + x, 1000), ch, font=f, fill=255, anchor='ls')
    a = np.asarray(im, np.float32) / 255.0
    ys = np.where(a.max(1) > 0.5)[0]
    dy = cy - (ys.min() + ys.max()) / 2
    M = np.float32([[1, 0, 0], [0, 1, dy]])
    a = cv2.warpAffine(a, M, (W, H))
    sh = cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, 0], [0, 1, shadow[2]]]), (W, H)), (0, 0), shadow[0] / 2) * shadow[1]
    ys = np.where(a.max(1) > 0.5)[0]
    xs_ = np.where(a.max(0) > 0.5)[0]
    return a, sh, (int(xs_.min()), int(xs_.max()), int(ys.min()), int(ys.max()))


def onsets(words):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', AU, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True)
    a = np.frombuffer(p.stdout, np.int16).astype(np.float32) / 32768
    r = np.array([np.sqrt((a[i:i + 160] ** 2).mean()) for i in range(0, len(a) - 160, 160)])
    out = []
    for w, ws in words:               # ws = tiempo del crudo; el clip empieza en T0
        ws -= T0
        i0, i1 = int((ws - 0.20) * 100), int((ws + 0.05) * 100)
        loc = r[i0:i1]
        mx = r[i0:int((ws + 0.25) * 100)].max()
        im = int(np.argmin(loc[:max(5, len(loc) - 3)]))
        k = np.where(loc[im:] >= 0.25 * mx)[0]
        out.append((w, (i0 + im + (k[0] if len(k) else 0)) / 100))
    return out


ht = head_top(AL, 0.0, DUR)
print('pelo', ht)
f_lime, sz_lime = mk(FNT, 'produzco', 0.77 * W, TRACK)          # el MISMO cuerpo que «produzco» de la ref (77 %)
f_big, sz_big = mk(FNT, '+5000', 0.98 * W, TRACK)
f_pers, sz_pers = mk(FNT, 'en Argentina', 0.80 * W, TRACK)   # G9: lima grande ABAJO = complemento («al mes» de la ref)
f_s1 = mk(POP, 'Así es como', 365, -0.02)[0]                    # ref: 365 px de ancho
f_s2 = mk(POP, 'personas', 285, -0.02)[0]                     # ref: 285 px
print('tamaños lima/big/pers/sans1/sans2', sz_lime, sz_big, sz_pers, f_s1.size, f_s2.size)
yc = {'hoy': ht - 383, 'som': ht - 293, 'big': ht + 15, 'en1': ht + 305, 'en2': ht + 360, 'pers': ht + 595}
L_som = lay('somos', f_lime, TRACK, cx=W / 2, cy=yc['som'])
L_big = lay('+5000', f_big, TRACK, cx=W / 2, cy=yc['big'], shadow=(24, 0.35, 8))
L_pers = lay('en Argentina', f_pers, TRACK, cx=W / 2, cy=yc['pers'])
L_hoy = lay('Hoy', f_s1, -0.02, left=L_som[2][0], cy=yc['hoy'], shadow=(8, 0.5, 3))
L_en1 = lay('personas', f_s2, -0.02, left=723, cy=(yc['en1'] + yc['en2']) // 2, shadow=(8, 0.5, 3))
for n_, L in (('hoy', L_hoy), ('somos', L_som), ('big', L_big), ('personas', L_en1), ('en Argentina', L_pers)):
    print(n_, 'bbox x', L[2][0], L[2][1], 'y', L[2][2], L[2][3], 'alto', L[2][3] - L[2][2], 'ancho %', round(100 * (L[2][1] - L[2][0]) / W))

WORDS = [('hoy', 13.40), ('que', 15.70), ('ya', 15.96), ('lo', 16.08), ('usamos', 16.22), ('para', 16.50), ('bajarlo', 16.72)]
ON = onsets(WORDS)
print('onsets', [(w, round(t + T0, 2)) for w, t in ON])
F_IN = int(round(ON[0][1] * FPS))                 # entra seco en el ataque de «Hoy»
F_OUT = F_IN + 87                                 # vida 2,9 s (ref: 0 -> 2,87 s)
fsub = ImageFont.truetype(POP, 46)
ysub = max(90, ht - 45)
subs = []
for i, (w, ts) in enumerate(ON[1:]):
    te = ON[i + 2][1] if i + 2 < len(ON) else 99
    a, sh = text_layer(w, fsub, W / 2, ysub, shadow=(10, 0.6, 3))
    subs.append((int(round(ts * FPS)) - 1, int(round(te * FPS)) - 1, a, sh))
vis = {}

w = Writer(BASE + 'CIFRA/nuestro.mp4', AU, 0.0, DUR)
n = 0
for x, m in zip(read_frames(FR, 0.0, DUR), read_frames(AL, 0.0, DUR, gray=True)):
    mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 0.8)
    x = x.astype(np.float32)
    if F_IN <= n < F_OUT:
        o = x.copy()
        paint(o, L_big[0], L_big[1], WHITE)
        o = o * (1 - mf[..., None]) + x * mf[..., None]          # persona delante de la cifra
        for L, c in ((L_som, LIME), (L_pers, LIME), (L_hoy, WHITE), (L_en1, WHITE)):
            paint(o, L[0], L[1], c)
        if n == F_IN + 10:
            vis['big'] = float((L_big[0] * (1 - mf)).sum() / L_big[0].sum())
    else:
        o = x.copy()
        if n >= F_OUT:
            for f0, f1, a, sh in subs:
                if f0 <= n < f1:
                    paint(o, a, sh, WHITE)
                    break
    w.write(np.clip(o, 0, 255))
    n += 1
w.close()
print('cuadros', n, 'titular cuadros', F_IN, '-', F_OUT - 1, 'visible cifra', {k: round(v, 2) for k, v in vis.items()})
json.dump({'nombre': 'CIFRA · titular de 5 capas, +5000 detrás de la cabeza', 'ref': 'v10', 't0': 0.0, 't1': 2.87, 'palabra': '5000',
           't_palabra_nuestro': round(F_IN / FPS, 2)}, open(BASE + 'CIFRA/par.json', 'w'), ensure_ascii=False)
