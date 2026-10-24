"""G5 (23-10) BYN rehecho capa por capa (ref v07 11,95-15,94). .venv-voz. Material: clip E (FOUNDER-H46-TRES-RAZONES/ad2/01.mp4, 7,03 s).
LOG ref (30 fps): 11,95 CORTE SECO color -> toma B/N distinta y MAS ABIERTA (cara x0,80); 14,55 CORTE SECO a color con cara x1,20; camara quieta (ORB escala 1,000 en ambos tramos);
sin rampa de saturacion; el B/N es una CITA del guion ('"escribeme un viral ... que quiero hablar"') que el color refuta ('mas vale que no te va a funcionar');
SUB serif regular minuscula blanca, 1-3 palabras por bloque, SECO (cambia de un cuadro al otro), 3 cuadros ANTES de la voz, igual en color y en B/N, con comillas de apertura y cierre, y=960 fijo.
Nuestro: la cita = «lo primero que escuchas es ese pitido en el oido» (B/N, x1,0); el color la refuta («estas son tres razones para probar algo distinto», x1,2)."""
import sys, time, json
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *

BASE = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
SRC = DL + 'FOUNDER/FOUNDER-H46-TRES-RAZONES/ad2/01.mp4'
IS = 'C:/Users/user/Downloads/EdicionClaude/fonts/InstrumentSerif/InstrumentSerif-Regular.ttf'
DUR = 7.03
F = lambda t: int(round(t * FPS))
CUT_IN, CUT_OUT = F(1.20), F(4.40)
ZOOM_COLOR, ANCLA = 1.2, (540.0, 760.0)
YSUB = 1010                      # ref: 260 px bajo el menton (0,64 anchos de cara); aca la cabeza se inclina, 1010 no pisa la boca
LEAD = 3                         # el sub sale 3 cuadros antes de la voz (ref: -3 a -4)

# tamaño del serif: «un viral» mide 180 px a 1080 en la ref
sz = 70
for _ in range(15):
    f = ImageFont.truetype(IS, sz)
    wv = f.getlength('un viral')
    if abs(wv - 180) < 2:
        break
    sz = max(20, int(round(sz * 180 / wv)))
f = ImageFont.truetype(IS, sz)
print('serif size', sz)
# (texto, inicio s)  — color pre / B/N cita / color refutacion
CH = [('si te despertás', 0.0, 1.20),
      ('“y lo primero', 1.20, 1.78 - LEAD / FPS), ('que escuchás', 1.78 - LEAD / FPS, 2.42 - LEAD / FPS),
      ('es ese pitido', 2.42 - LEAD / FPS, 3.30 - LEAD / FPS), ('en el oído”', 3.30 - LEAD / FPS, 4.40),
      ('estas son', 4.40, 4.76 - LEAD / FPS), ('tres razones', 4.76 - LEAD / FPS, 5.42 - LEAD / FPS),
      ('para probar', 5.42 - LEAD / FPS, 6.06 - LEAD / FPS), ('algo distinto.', 6.06 - LEAD / FPS, 6.95)]
CACHE = [(F(a), F(b), *text_layer(t, f, W / 2, YSUB, shadow=(10, 0.55, 3))) for t, a, b in CH]


def punch(x, s):
    M = np.float32([[s, 0, ANCLA[0] * (1 - s)], [0, s, ANCLA[1] * (1 - s)]])
    return cv2.warpAffine(x, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


w = Writer(BASE + 'BYN/nuestro.mp4', SRC, 0.0, DUR)
n = 0
t_start = time.time()
for fr in read_frames(SRC, 0, DUR):
    x = fr.astype(np.float32)
    if CUT_IN <= n < CUT_OUT:            # B/N, toma abierta (x1,0), un poco mas de contraste
        g = (x * np.float32([0.299, 0.587, 0.114])).sum(-1, keepdims=True)
        g = (g - 128) * 1.06 + 128
        o = np.repeat(g, 3, axis=2)
    else:                                  # color, toma mas cerrada (x1,2)
        o = punch(x, ZOOM_COLOR)
    for a, b, al, sh in CACHE:
        if a <= n < b:
            paint(o, al, sh, (255, 255, 255))
            break
    w.write(np.clip(o, 0, 255))
    n += 1
w.close()
json.dump({'nombre': 'BYN · cita en blanco y negro que el color refuta', 'ref': 'v07', 't0': 11.0, 't1': 15.94, 'palabra': 'lo',
           't_palabra_nuestro': 1.32}, open(BASE + 'BYN/par.json', 'w'), ensure_ascii=False)
print('cuadros', n, 'cortes', CUT_IN, CUT_OUT, 'seg', round(time.time() - t_start, 1))
