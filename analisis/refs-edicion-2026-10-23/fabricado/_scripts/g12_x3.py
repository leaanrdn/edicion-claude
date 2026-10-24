"""G8 (23-10) · v01b_REPETIDA-X3 rehecha con 3 capas nuevas: (1) «NO» ALREDEDOR de la cabeza y 3 de 4 DETRAS de la persona (recorte g8_tramo),
(2) el sub se ESCONDE mientras estan los «NO» y la pildora, (3) PILDORA indigo con icono «NO podés escuchar» (la de la ref: «MUY buen contenido»).
Uso: python g8_x3.py   (Python312; necesita _work/g8_tramo_alfa.mp4/ y g8_layout.json de g8_search.py)"""
import sys, os, json, time
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eventual_lote1 import fnt, mk, place, Sub, par, f_, FPS, W, H, INTER, BLANCO, FAB, FO
from lib_texto import read_frames, write_video
import prof_lib

SRC = FO + 'FOUNDER-H39-FIN-DE-ANIO/ad10/01.mp4'
FR_M = FAB + '_work/g8_tramo_alfa.mp4/g8_tramo_frente.mp4'
AL_M = FAB + '_work/g8_tramo_alfa.mp4/g8_tramo_alfa.mp4'
S0, DUR, M0 = 3.6, 7.32, 4.4   # g10: DUR hasta el fin de «...no podés hacer nada.» (silencio 10,82-10,98 -> 10,92)
# (S0 = inicio del tramo del render, M0 = inicio del tramo recortado)
OFF = f_(M0, S0)                      # cuadro del render donde empieza la alfa
CAP = 260                             # mayuscula de «NO» (ref 124 px; ×2,1; ×3 = 372 no entra con >= 60 % visible)
VIS_MIN = 0.55    # g12: 0,60 -> 0,55 (el margen de 30 px mete el NO #3 0,02 mas bajo el brazo; sigue legible)

# --- «NO»: tinta exacta
num = mk('NO', fnt(INTER, int(round(CAP / 0.727)), [14, 800]), BLANCO, shadow=(10, .4, 4))
a_ = np.asarray(num)[..., 3] > 128
ys, xs = np.nonzero(a_)
ink = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)           # en coords de la capa
ink_w, ink_h = ink[2] - ink[0], ink[3] - ink[1]
ink_c = ((ink[0] + ink[2]) / 2, (ink[1] + ink[3]) / 2)
lay_c = (num.width / 2, num.height / 2)
# esquinas sup-izq de la tinta (x0,y0): #1 arriba-der sobre el pelo · #2 izq a altura de la frente · #3 der a altura de la mejilla · #4 arriba-izq (4.º hueco)
POS = [(1048 - ink_w, 170), (32, 386), (1048 - ink_w, 830), (32, 20)]      # g12: margen >= 30 px a los bordes (antes 6)
BEHIND = [False, True, True, True]    # #1 va delante (no toca a la persona, como en la ref); #2, #3 y #4 DETRAS
print('NO tinta', ink_w, 'x', ink_h, 'cap', CAP, 'pos', POS)

ts = [4.60, 5.54, 6.56, 7.78]
F_ON = [f_(t, S0) - 1 for t in ts]                 # 1 cuadro antes de la palabra (ref: -1 a -1,4)
F_OFF = f_(7.94, S0) + 1                           # salen juntos, secos, 1 cuadro tras empezar la palabra siguiente (ref +1)
F_PILL0 = F_OFF + 1                                # pildora 1 cuadro despues de la salida (ref 36,767 -> 36,80)
F_PILL1 = f_(8.533, S0) + 1                        # sale seca; el sub vuelve con «una» (8,56)
print('NO on', F_ON, 'off', F_OFF, 'pildora', F_PILL0, F_PILL1)


def lay_no(x0, y0):
    cx = x0 + ink_w / 2 + (lay_c[0] - ink_c[0])
    cy = y0 + ink_h / 2 + (lay_c[1] - ink_c[1])
    return cx, cy


# --- sub: Inter 600 60 px SECO, y 1250 (chin 980 + 270); se esconde con el primer «NO» y vuelve con «una»
mkS = lambda t: mk(t, fnt(INTER, 60, [14, 600]), BLANCO, shadow=(7, .35, 2))
sub = Sub([('se va', 3.46, 3.82), ('con vos', 3.82, 4.34), ('vos', 4.34, ts[0] + 0.0), ('una', 8.56, 8.78), ('conversación', 8.78, 9.40),
              ('no podés', 9.42, 9.86), ('hacer', 9.86, 10.40), ('nada', 10.40, 10.92)], mkS, 540, 1250, S0, fade=0)
SUB_OFF0 = F_ON[0]                                 # el sub se apaga con el 1.er «NO»


# --- pildora (ref: 700x122 en 1080, capsula, #2C29AA, icono circulo-check lavanda 45 px, texto Inter 500 blanco cap 42 px)
def pildora(texto):
    SS = 4
    f = fnt(INTER, 58 * SS, [14, 500])
    tw = f.getlength(texto)
    padL, ico, gap, padR, h = 48 * SS, 45 * SS, 21 * SS, 52 * SS, 122 * SS
    w = int(padL + ico + gap + tw + padR)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=(44, 41, 170, 255))
    # icono: circulo con borde fino lavanda + X (la frase es negativa: el check de la ref pasa a X)
    cx, cy, r = padL + ico // 2, h // 2, ico // 2
    col = (178, 176, 255, 255)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=int(2.6 * SS))
    k = int(r * 0.36)
    d.line((cx - k, cy - k, cx + k, cy + k), fill=col, width=int(2.6 * SS))
    d.line((cx - k, cy + k, cx + k, cy - k), fill=col, width=int(2.6 * SS))
    d.text((padL + ico + gap, h // 2 + 0.36 * 58 * SS * 0.727 * 1.0), texto, font=f, fill=(255, 255, 255, 255), anchor='ls')
    out = im.resize((w // SS, h // SS), Image.LANCZOS)
    # el layer de place() espera pad: lo dejamos sin pad (centrado exacto)
    return out


PILL_TXT = 'NO podés escuchar'
PILL = pildora(PILL_TXT)
PILL_Y = 1366                                      # ref: mentón + 355 px (ref 1129 con mentón 774) ×1,13 sobre nuestro mentón ≈ 965
print('pildora', PILL.size, 'y', PILL_Y)

NOS = [lay_no(*p) for p in POS]


def frames():
    t0 = time.time()
    base = read_frames(SRC, S0, DUR)
    fr_m = prof_lib.read_frames(FR_M, 0, 3.8)
    al_m = prof_lib.read_frames(AL_M, 0, 3.8, gray=True)
    vis_min = [1.0] * 4
    log = []
    for n, fr in enumerate(base):
        x = fr.copy()
        in_m = OFF <= n < OFF + 114
        if in_m:
            fm, am = next(fr_m), next(al_m)       # el recorte tiene 114 cuadros (4,4 -> 8,2); los «NO» viven en 29-130
            m = cv2.GaussianBlur(am.astype(np.float32) / 255.0, (0, 0), 0.8)[..., None]
        on = [F_ON[k] <= n < F_OFF for k in range(4)]
        # 1) «NO» detras de la persona (y el #1 que va delante se dibuja despues)
        for k in range(4):
            if on[k] and BEHIND[k]:
                place(x, num, *NOS[k])
        if in_m and any(on[k] and BEHIND[k] for k in range(4)):
            x = np.clip(x.astype(np.float32) * (1 - m) + fm.astype(np.float32) * m, 0, 255).astype(np.uint8)
        # 2) visibilidad de cada «NO» (tinta no tapada por la persona)
        if in_m:
            for k in range(4):
                if on[k]:
                    x0, y0 = POS[k]
                    sub_m = m[y0:y0 + ink_h, x0:x0 + ink_w, 0]
                    ink_a = a_[ink[1]:ink[3], ink[0]:ink[2]]
                    hh, ww = min(sub_m.shape[0], ink_a.shape[0]), min(sub_m.shape[1], ink_a.shape[1])
                    v = float(((1 - sub_m[:hh, :ww]) * ink_a[:hh, :ww]).sum() / ink_a.sum())
                    if BEHIND[k]:
                        vis_min[k] = min(vis_min[k], v)
        # 3) «NO» delante
        for k in range(4):
            if on[k] and not BEHIND[k]:
                place(x, num, *NOS[k])
        # 4) pildora (delante de todo, seca, 0 cuadros) y sub (escondido mientras hay «NO» o pildora)
        if F_PILL0 <= n < F_PILL1:
            place(x, PILL, 540, PILL_Y)
        elif n < SUB_OFF0 or n >= F_PILL1:
            sub.draw(x, n)
        yield x
    print('visibilidad minima de cada «NO» (detras): ', [round(v, 2) for v in vis_min], 's', round(time.time() - t0, 1))
    assert all(v >= VIS_MIN for k, v in enumerate(vis_min) if BEHIND[k]), vis_min


if __name__ == '__main__':
    out = FAB + 'v01b_REPETIDA-X3/nuestro.mp4'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    t = time.time()
    write_video(frames(), out, SRC, S0, DUR)
    print('render s', round(time.time() - t, 1))
    par('v01b_REPETIDA-X3', 'Palabra repetida x4', 'v01', 34.3, 39.6, 'no', ts[0] - S0)
