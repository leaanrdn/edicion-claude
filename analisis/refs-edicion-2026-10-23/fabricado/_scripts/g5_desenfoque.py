"""G5 (23-10) DESENFOQUE rehecho capa por capa (ref v13 10,73-13,47). .venv-voz. Material: clip C (_work/C_7.0.mp4, crudo 02 desde 7,0 s).
LOG de la ref (30 fps, medido): eventual 1 = PALABRA POR PALABRA, cada palabra se funde EN SU LUGAR en 4 cuadros (opacidad .25/.5/.8/1, sin mover), +1 cuadro tras el ataque de la voz;
rampa blur+oscuro 4 cuadros smoothstep (luz 153->93 = x0,61) que arranca el MISMO cuadro en que asoma la ventana; ventana SOLO sube (x fija, escala 1,00) con tabla DY medida,
fundido de 7 cuadros y desenfoque 6->0; bloque 2 = otra frase, palabra por palabra; ovalo blanco que se DIBUJA en 5 cuadros alrededor del dato de la ventana;
bloque 3 = linea entera, fundido 7 cuadros con desenfoque y resplandor blanco que queda; clave CORAL entra desde x3,2 -> 1,2 -> 1,04 -> 1 en 4 cuadros con desenfoque;
liberacion = 1 cuadro (de golpe, luz y nitidez), overlays 4 cuadros mas y corte (whip: no hay segundo clip)."""
import sys, time, json
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *

BASE = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
BEBAS = 'C:/Users/user/Downloads/EdicionClaude/fonts/BebasNeue/BebasNeue-Regular.ttf'
FR = BASE + '_work/C_7.0_g5.mp4'     # mismo tramo que C_7.0 pero hasta el fin de la frase (5,06 s: «cura no hay»)
OUT = BASE + 'DESENFOQUE/nuestro.mp4'
CORAL = (255, 92, 92)
WHITE = (255, 255, 255)
DUR = 5.12
DARK, SIG, N_RAMP = 0.34, 7.0, 4
F = lambda t: int(round(t * FPS))
# ---- tiempos (palabras del crudo 02 menos 7,0 s) ----
F_IN = F(0.63)                      # arranca el desenfoque y asoma la ventana (ref: mismo cuadro)
F_B1_OFF = F(1.43)
F_B2_OFF = F(2.10)
F_OVAL = F(1.90)
F_KEY = F(2.70)
F_REL = F(3.50)                     # liberacion de golpe
F_END = F_REL + 4                   # overlays se van (corte)
CY_CARD = 642

# ---- tipografia: Bebas Neue, cap ~105 px (ref 100-108) ----
fnt = ImageFont.truetype(BEBAS, 150)
cap = -fnt.getbbox('H', anchor='ls')[1]
Y1, Y2, YKEY = 1163, 1287, 1325


def word_layers(line, cy, shadow=(10, 0.7, 4)):
    """una capa por palabra en su sitio de la linea centrada (se funden EN SU LUGAR)."""
    total = fnt.getlength(line)
    left0 = (W - total) / 2
    base = cy + cap / 2
    out = []
    words = line.split(' ')
    pre = ''
    for wd in words:
        x = left0 + fnt.getlength(pre)
        lay = Image.new('L', (W, H), 0)
        ImageDraw.Draw(lay).text((x, base), wd, font=fnt, fill=255, anchor='ls')
        a = np.asarray(lay, np.float32) / 255.0
        sh = cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, 0], [0, 1, shadow[2]]]), (W, H)), (0, 0), shadow[0] / 2) * shadow[1]
        out.append((a, sh))
        pre += wd + ' '
    return out


def line_layer(line, cy, f=None, shadow=(10, 0.7, 4)):
    f = f or fnt
    lay = Image.new('L', (W, H), 0)
    ImageDraw.Draw(lay).text((W / 2, cy + cap / 2), line, font=f, fill=255, anchor='ms')
    a = np.asarray(lay, np.float32) / 255.0
    sh = cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, 0], [0, 1, shadow[2]]]), (W, H)), (0, 0), shadow[0] / 2) * shadow[1]
    return a, sh


def fade_in(i, nfr=4, a0=0.25):
    """opacidad de la ref: .25/.5/.8/1 en 4 cuadros"""
    return 1.0 if i >= nfr - 1 else a0 + (1 - a0) * (i / (nfr - 1)) if i >= 0 else 0.0


# bloque 1: 2 renglones palabra por palabra; (capa, ataque de la voz)
B1 = [(word_layers('YA PROBARON', Y1)[0], 0.12), (word_layers('YA PROBARON', Y1)[1], 0.64),
      (word_layers('DE TODO', Y2)[0], 1.06), (word_layers('DE TODO', Y2)[1], 1.30)]
B2 = [(l, t) for l, t in zip(word_layers('Y LES DIJERON', Y1), (1.46, 1.64, 1.80))]
B3 = line_layer('QUE EL TINNITUS', Y1)
B3glow = cv2.GaussianBlur(B3[0], (0, 0), 8) * 0.9
fkey = ImageFont.truetype(BEBAS, 238)
for _ in range(20):
    wk = fkey.getlength('NO TIENE CURA')
    if abs(wk - 0.98 * W) < 3:
        break
    fkey = ImageFont.truetype(BEBAS, int(round(fkey.size * 0.98 * W / wk)))
capk = -fkey.getbbox('H', anchor='ls')[1]
lay = Image.new('L', (W, H), 0)
ImageDraw.Draw(lay).text((W / 2, YKEY + capk / 2), 'NO TIENE CURA', font=fkey, fill=255, anchor='ms')
KEY = np.asarray(lay, np.float32) / 255.0
KEYsh = cv2.GaussianBlur(cv2.warpAffine(KEY, np.float32([[1, 0, 0], [0, 1, 4]]), (W, H)), (0, 0), 5) * 0.7
KEYglow = cv2.GaussianBlur(KEY, (0, 0), 20) * 0.9
print('Bebas cap', cap, 'clave size', fkey.size, 'cap clave', capk)

# ---- ventana (comentario REAL) ----
card = Image.open(DL + 'comments/_sin_fondo/20 años tengo con esto, ya me resigné la verdad.png').convert('RGBA')
cw = 760
card = card.resize((cw, int(card.height * cw / card.width)), Image.LANCZOS)
ch = card.height
card_np = np.asarray(card, np.float32) / 255.0
sh_np = cv2.GaussianBlur(np.pad(card_np[..., 3], 40), (0, 0), 16) * 0.55      # sombra suave (pad 40)
DY = [600, 480, 384, 306, 243, 191, 147, 113, 84, 60, 42, 27, 17, 8, 3, 0]   # MEDIDO en la ref (g5_card_track.py): px que le faltan para su sitio, cuadro a cuadro
C_AL = [.15, .3, .5, .7, .85, .95, 1.0]
C_BL = [6, 5, 4, 3, 2, 1, 0]
OV_C = (246, 76)                    # centro del ovalo dentro de la ventana: «20 años»
OV_R = (112, 40)


def paint_card(o, i):
    dy = DY[min(i, len(DY) - 1)]
    al = C_AL[min(i, len(C_AL) - 1)]
    bl = C_BL[min(i, len(C_BL) - 1)]
    x0, y0 = (W - cw) // 2, CY_CARD - ch // 2 + dy
    pad = 40
    # sombra
    sy0 = y0 - pad
    ys0, ys1 = max(sy0, 0), min(sy0 + sh_np.shape[0], H)
    if ys1 > ys0:
        sub = sh_np[ys0 - sy0:ys1 - sy0]
        o[ys0:ys1, x0 - pad:x0 - pad + sh_np.shape[1]] *= (1 - np.roll(sub, 10, 0) * al)[..., None]
    c = card_np
    if bl > 0:
        c = cv2.GaussianBlur(c, (0, 0), bl)
    ya, yb = max(y0, 0), min(y0 + ch, H)
    if yb > ya:
        cc = c[ya - y0:yb - y0]
        a = (cc[..., 3] * al)[..., None]
        o[ya:yb, x0:x0 + cw] = o[ya:yb, x0:x0 + cw] * (1 - a) + cc[..., :3] * 255.0 * a


def paint_oval(o, i, nfr=5):
    """ovalo blanco que se DIBUJA en nfr cuadros (desde la izquierda, sentido horario), trazo 4 px"""
    ang = 360.0 * min(1.0, (i + 1) / nfr)
    lay = np.zeros((H, W), np.uint8)
    cx, cy = (W - cw) // 2 + OV_C[0], CY_CARD - ch // 2 + OV_C[1]
    cv2.ellipse(lay, (cx, cy), OV_R, 0, 180, 180 + ang, 255, 4, cv2.LINE_AA)
    a = (lay.astype(np.float32) / 255.0)[..., None]
    o[:] = o * (1 - a * 0.95) + np.float32(CORAL) * a * 0.95    # coral (acento unico): la ref lo traza en blanco sobre un reel oscuro, la card nuestra es blanca


t_start = time.time()
w = Writer(OUT, FR, 0.0, DUR)
n = 0
ks = []
for fr in read_frames(FR, 0, DUR):
    x = fr.astype(np.float32)
    if n < F_IN:
        k = 0.0
    elif n < F_REL:
        k = smooth((n - F_IN + 1) / N_RAMP)     # 0,16 / 0,5 / 0,84 / 1 (ref: luz 143,5/124/103,5/93)
    else:
        k = 0.0                                  # liberacion de golpe
    o = (x * (1 - k) + cv2.GaussianBlur(x, (0, 0), SIG) * k) * (1 - DARK * k) if k > 0 else x.copy()
    ks.append(round(k, 2))
    overlays = F_IN <= n < F_END
    if F_IN <= n < F_END:           # ventana y ovalo POR DEBAJO de los textos (como la ref)
        i = n - F_IN
        paint_card(o, i)
        if n >= F_OVAL:
            paint_oval(o, n - F_OVAL)
    # bloque 1 (palabra por palabra, en su lugar)
    if n < F_B1_OFF:
        for (a, sh), ts in B1:
            i = n - (F(ts) + 1)
            if i >= 0:
                paint(o, a, sh, WHITE, k=fade_in(i))
    if F_B1_OFF <= n < F_B2_OFF:
        for (a, sh), ts in B2:
            i = n - (F(ts) + 1)
            if i >= 0:
                paint(o, a, sh, WHITE, k=fade_in(i))
    if F(2.12) + 1 <= n < F_END:
        i = n - (F(2.12) + 1)
        al = smooth((i + 1) / 7)
        bl = 6.0 * (1 - smooth((i + 1) / 7))
        a, sh = B3
        if bl > 0.3:
            a = cv2.GaussianBlur(a, (0, 0), bl)
            sh = cv2.GaussianBlur(sh, (0, 0), bl)
        gl = B3glow * al
        o = o + gl[..., None] * 255.0 * 0.55 * (1 - 0.0)
        paint(o, a, sh, WHITE, k=al)
    if F_KEY <= n < F_END:
        i = n - F_KEY
        SC = [3.2, 1.2, 1.04, 1.0]
        AL = [.45, .85, 1.0, 1.0]
        BL = [12, 4, 1, 0]
        sc, al, bl = SC[min(i, 3)], AL[min(i, 3)], BL[min(i, 3)]
        key, ksh, kgl = KEY, KEYsh, KEYglow
        if sc != 1.0:
            key, ksh, kgl = (scale_about(q, sc, W / 2, YKEY) for q in (key, ksh, kgl))
        if bl > 0:
            key, ksh, kgl = (cv2.GaussianBlur(q, (0, 0), bl) for q in (key, ksh, kgl))
        o = o + (kgl * al)[..., None] * np.float32(CORAL) * 0.8
        paint(o, key, ksh, CORAL, k=al)
    w.write(np.clip(o, 0, 255))
    n += 1
w.close()
json.dump({'nombre': 'DESENFOQUE · fondo desenfocado al entrar la ventana + eventuales Bebas palabra por palabra', 'ref': 'v13', 't0': 10.73,
           't1': 13.47, 'palabra': 'probaron', 't_palabra_nuestro': round(F_IN / FPS + 0.01, 2)}, open(BASE + 'DESENFOQUE/par.json', 'w'), ensure_ascii=False)
print('k', ks[F_IN - 1:F_IN + 6], 'f_in', F_IN, 'rel', F_REL, 'cuadros', n, 'seg', round(time.time() - t_start, 1))
