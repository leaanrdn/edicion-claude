"""DESENFOQUE: al entrar un recurso grande (card de comentario REAL) el FONDO se desenfoca y oscurece ~50 % en 5 cuadros
con curva; la persona (recorte) queda nitida; el recurso entra en su palabra. Clip C (FOUNDER-CUERPO-ESCEPTICOS/ad1/02.mp4,
tramo 7.0-11.6 recortado con matte_matanyone). Uso: python desenfoque.py"""
import sys, time, json
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *

BASE = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
FR, AL = BASE + '_work/C_7.0.mp4', BASE + '_work/C_7.0_alfa.mp4'
OUT = BASE + 'DESENFOQUE/'
T0, DUR = 7.0, 4.6
T_PROB = 7.64 - T0            # «probaron»
T_OUT_CARD = 2.90             # la card se va y el foco vuelve (en «cura»)
N_RAMP = 5                    # cuadros de la rampa
DARK, SIG = 0.34, 3.6         # MEDIDO (23-10, desenfoque_medir.py): ref v13 = sigma 3,6 px (a 1080) y x0,66 de luz; antes sigma 24 y x0,5 borraba a la persona
CARD = DL + 'comments/_sin_fondo/20 años tengo con esto, ya me resigné la verdad.png'

m_all = [np.where((m > 128).sum(axis=1) > 6)[0].min() for m in read_frames(AL, T0 - T0, DUR, gray=True)]
top_hair = int(np.median(m_all))
chin = top_hair + 530
card = Image.open(CARD).convert('RGBA')
cw = 900
card = card.resize((cw, int(card.height * cw / card.width)), Image.LANCZOS)
ch_ = card.height
cy = chin + 215 + ch_ // 2      # debajo del sub, sobre el torso (pasivo)
sh_lay = Image.new('L', (W, H), 0)
sh_lay.paste(card.split()[3], ((W - cw) // 2, cy - ch_ // 2 + 14))
sh_np = cv2.GaussianBlur(np.asarray(sh_lay, np.float32) / 255.0, (0, 0), 16) * 0.55
card_np = np.zeros((H, W, 4), np.float32)
card_np[cy - ch_ // 2:cy - ch_ // 2 + ch_, (W - cw) // 2:(W - cw) // 2 + cw] = np.asarray(card, np.float32) / 255.0
print('pelo', top_hair, 'mentón~', chin, 'card y', cy - ch_ // 2, '-', cy + ch_ // 2, 'ancho', cw)

subs = sub_cache([('ya', 0.12, 0.64), ('probaron de todo', 0.64, 1.46), ('y les dijeron', 1.46, 2.12), ('que el tinnitus', 2.12, 2.76),
                  ('no tiene cura', 2.76, 3.54), ('y es verdad', 3.54, 4.6)], y=chin + 90)
f_in = int(round(T_PROB * FPS))
f_out = int(round(T_OUT_CARD * FPS))
w = Writer(OUT + 'nuestro.mp4', FR, 0.0, DUR)
n = 0
t_start = time.time()
ks = []
for fr, m in zip(read_frames(FR, 0, DUR), read_frames(AL, 0, DUR, gray=True)):
    t = n / FPS
    x = fr.astype(np.float32)
    mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 0.8)[..., None]
    k = smooth((n - f_in) / N_RAMP) if n < f_out else 1 - smooth((n - f_out) / N_RAMP)
    k = clamp(k) if n >= f_in else 0.0
    if k > 0:
        bl = cv2.GaussianBlur(x, (0, 0), SIG)
        o = (x * (1 - k) + bl * k) * (1 - DARK * k)      # TODO el cuadro (persona incluida), como la ref
        # card: entra con back desde 0,88, fundido 3 cuadros
        u = (n - f_in) / FPS
        kc = smooth(u / 0.10) if n < f_out else 1 - smooth((n - f_out) / N_RAMP)
        sc = 0.88 + 0.12 * out_back(u / 0.22) if n < f_out else 1.0
        cimg = scale_about(card_np, sc, W / 2, cy)
        sh = scale_about(sh_np, sc, W / 2, cy)
        o = o * (1 - (sh * kc)[..., None])
        ca = (cimg[..., 3] * kc)[..., None]
        o = o * (1 - ca) + cimg[..., :3] * 255.0 * ca
    else:
        o = x.copy()
    paint_sub(o, subs, t)
    ks.append(round(k, 2))
    w.write(np.clip(o, 0, 255))
    n += 1
w.close()
json.dump({'nombre': 'DESENFOQUE · fondo desenfocado y oscurecido al entrar la card', 'ref': 'v13', 't0': 10.73, 't1': 13.47,
           'palabra': 'probaron', 't_palabra_nuestro': round(T_PROB, 2)}, open(OUT + 'par.json', 'w'), ensure_ascii=False)
print('rampa k alrededor de f_in', ks[f_in - 1:f_in + N_RAMP + 1], 'f_in', f_in, 'seg', round(time.time() - t_start, 1))
