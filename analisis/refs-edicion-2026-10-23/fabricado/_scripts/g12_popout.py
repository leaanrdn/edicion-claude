"""g4_popout.py (G4, 23-10): POPOUT rehecho contra v12 2,17-3,53. Cambios: la cabeza SALE del marco con ease-out (arranca 8 px bajo el borde,
sube 88 px en 6 cuadros; el marco sube 9 px), borde del marco a 80 px bajo el pelo (medido), sub 1 cuadro antes de la voz (onset medido),
corte 2 cuadros antes del ataque de la palabra, vida 41 cuadros (1,36 s). Corre con .venv-voz."""
import sys, json, subprocess
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *
from PIL import ImageFont

BASE = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
A = DL + '_PRUEBA-SISTEMA-22-10/ad4/edit/'
A_FR, A_AL, A_VOZ = A + '_compose/video_concat.mp4', A + '_compose/video_concat_alfa.mp4', A + '_compose/voz.wav'
INTER = GF + 'Inter/Inter_opsz_wght.ttf'
POP = GF + 'Poppins/Poppins-Bold.ttf'
T0, DUR = 1.50, 6.60       # g12: hasta el fin de la ORACION (clip A entero, 8,1 s: «...pitido en el oído»)
WHITE = (255, 255, 255)
ROT = (240, 240, 240)


def lf(path, size, axes=None):
    f = ImageFont.truetype(path, int(size))
    if axes:
        f.set_variation_by_axes(axes)
    return f


def fitw(path, txt, tw, axes=None):
    sz = 200
    for _ in range(25):
        f = lf(path, sz, axes)
        w = f.getlength(txt)
        if abs(w - tw) < 2:
            break
        sz = max(8, int(round(sz * tw / w)))
    return lf(path, sz, axes), sz


def onsets(words):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', A_VOZ, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True)
    a = np.frombuffer(p.stdout, np.int16).astype(np.float32) / 32768
    r = np.array([np.sqrt((a[i:i + 160] ** 2).mean()) for i in range(0, len(a) - 160, 160)])
    out = []
    for w, ws in words:
        i0, i1 = int((ws - 0.20) * 100), int((ws + 0.05) * 100)
        loc = r[i0:i1]
        mx = r[i0:int((ws + 0.25) * 100)].max()
        im = int(np.argmin(loc[:max(5, len(loc) - 3)]))
        k = np.where(loc[im:] >= 0.25 * mx)[0]
        t = (i0 + im + (k[0] if len(k) else 0)) / 100
        if out and t < out[-1][1] + 0.12:
            t = out[-1][1] + 0.12
        out.append((w, t))
    return out


def shift(arr, dy):
    return cv2.warpAffine(arr, np.float32([[1, 0, 0], [0, 1, dy]]), (arr.shape[1], arr.shape[0]), flags=cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_REPLICATE)


tops = [np.where((m > 128).sum(axis=1) > 6)[0].min() for m in read_frames(A_AL, T0, DUR, gray=True)]
ht = int(np.median(tops))
WORDS = [('hay', 1.10), ('la', 2.18), ('tele', 2.38), ('prendida', 2.62), ('porque', 3.14), ('la', 3.38), ('estás', 3.58), ('mirando', 3.76), ('y', 4.26), ('dejarla', 4.46), ('prendida', 5.04), ('porque', 5.54), ('no', 5.96), ('paras', 6.24), ('de', 6.42), ('escuchar', 6.64), ('el', 7.08), ('pitido', 7.26), ('en', 7.58), ('el', 7.70), ('oído', 7.82)]
ON = onsets(WORDS)
print('pelo', ht, 'onsets', [(w, round(t, 2)) for w, t in ON])
ON_TELE = dict(ON)['tele']
F_IN = int(round((ON_TELE - T0) * FPS)) - 2          # ref: corte 2 cuadros antes del ataque de la palabra
F_OUT = F_IN + 41                                     # ref: 2,17 -> 3,53 = 41 cuadros
MX0, MX1 = 94, 984                                    # medido: 94-984 (890 de ancho)
MY0 = ht + 80; MY1 = MY0 + 887                        # cabeza 80 px sobre el borde sup. (medido a 30 fps)
R_, BW = 44, 4
fl, _s = fitw(INTER, 'PRENDIDA', 0.76 * W, axes=[14, 800])
cap = -fl.getbbox('H', anchor='ls')[1]
la, lsh = text_layer('LA TELE', fl, W / 2, 20 + cap, shadow=(10, 0.55, 4), anchor='ms')
lb, lbsh = text_layer('PRENDIDA', fl, W / 2, 20 + cap + 18 + cap, shadow=(10, 0.55, 4), anchor='ms')
print('rotulo font', _s, 'cap', cap, 'baselines', 20 + cap, 20 + 2 * cap + 18)
fsub, ssz = fitw(POP, 'recortado', 263)
ysub = ht + 558
subs = []
for i, (w, ts) in enumerate(ON):
    te = ON[i + 1][1] if i + 1 < len(ON) else 99
    a, sh = text_layer(w, fsub, W / 2, ysub, shadow=(10, 0.6, 3))
    subs.append((int(round((ts - T0) * FPS)) - 1, int(round((te - T0) * FPS)) - 1, a, sh))
print('sub size', ssz, 'F_IN', F_IN, 'F_OUT', F_OUT)
im = Image.new('L', (W * 2, H * 2), 0)
ImageDraw.Draw(im).rounded_rectangle([MX0 * 2, MY0 * 2, MX1 * 2, MY1 * 2], R_ * 2, fill=255)
inner = cv2.resize(np.asarray(im), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
im2 = Image.new('L', (W * 2, H * 2), 0)
ImageDraw.Draw(im2).rounded_rectangle([(MX0 + BW) * 2, (MY0 + BW) * 2, (MX1 - BW) * 2, (MY1 - BW) * 2], (R_ - BW) * 2, fill=255)
ring = np.clip(inner - cv2.resize(np.asarray(im2), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0, 0, 1)
glow = cv2.GaussianBlur(inner, (0, 0), 18) * 0.28 * (1 - inner)


def blur_dark(x, dark, sig):
    small = cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    bl = cv2.resize(cv2.GaussianBlur(small, (0, 0), sig / 4), (W, H), interpolation=cv2.INTER_LINEAR)
    return bl * (1 - dark)


w = Writer(BASE + 'POPOUT/nuestro.mp4', A_VOZ, T0, DUR)
n = 0
log = []
for x, m in zip(read_frames(A_FR, T0, DUR), read_frames(A_AL, T0, DUR, gray=True)):
    mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 0.8)
    x = x.astype(np.float32)
    if F_IN <= n < F_OUT:
        u = n - F_IN
        e = 0.0 if u <= 1 else 1 - (1 - min(1.0, (u - 1) / 5.0)) ** 2     # ref: 2 cuadros quieto, luego ease-out de 5 (progreso 0,42/0,61/0,75/0,95)
        dp, dm = 88 * (1 - e), 9 * (1 - e)
        bg = blur_dark(x, 0.80, 30)
        inn, rg, gl = shift(inner, dm), shift(ring, dm), shift(glow, dm)
        xin = shift(x, dm)
        o = bg * (1 - inn[..., None]) + xin * inn[..., None]
        o = o + gl[..., None] * 255.0 * 0.5
        o = o * (1 - rg[..., None]) + np.float32([250, 244, 232]) * rg[..., None]
        xp, mp = shift(x, dp), shift(mf, dp)
        mp[:int(dp)] = 0
        o = o * (1 - mp[..., None]) + xp * mp[..., None]
        paint(o, la, lsh, ROT); paint(o, lb, lbsh, ROT)
        if u in (0, 1, 2, 3, 4, 5, 6, 10):
            log.append((n, u, round(dp, 1), round(dm, 1)))
    else:
        o = x.copy()
    for f0, f1, a, sh in subs:
        if f0 <= n < f1:
            paint(o, a, sh, WHITE)
            break
    w.write(np.clip(o, 0, 255))
    n += 1
w.close()
print('cuadros', n, 'marco', (MX0, MY0, MX1, MY1), 'log (n,u,dp,dm)', log)
json.dump({'nombre': 'POPOUT · MARCO RECORTADO, la cabeza rompe el borde', 'ref': 'v12', 't0': 2.17, 't1': 3.53, 'palabra': 'tele',
           't_palabra_nuestro': round(ON_TELE - T0, 2)}, open(BASE + 'POPOUT/par.json', 'w'), ensure_ascii=False)
