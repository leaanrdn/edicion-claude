"""CIFRA: «+5000» monumental DETRAS de la cabeza y «personas» / «en Argentina» DELANTE, mas abajo (sandwich).
Clip B (FOUNDER-CUERPO-ESCEPTICOS/ad1/04.mp4, tramo 12.9-17.5 ya recortado con matte_matanyone). Uso: python cifra.py"""
import sys, time, json
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *

BASE = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
FR, AL = BASE + '_work/B_12.9.mp4', BASE + '_work/B_12.9_alfa.mp4'
OUT = BASE + 'CIFRA/'
T0, DUR = 12.9, 4.6
# tiempos del CRUDO (transcripts/04.json) pasados al tramo
T_5000, T_PERS, T_ARG, T_QUE = 14.40 - T0, 14.60 - T0, 15.28 - T0, 15.70 - T0
T_FIN = 2.95
LIFT = 0.35          # fraccion del alto de la cifra que queda POR DEBAJO del pelo (la cabeza la pisa)

m_all = [np.where((m > 128).sum(axis=1) > 6)[0].min() for m in read_frames(AL, T0, DUR, gray=True)]
top_hair = int(np.median(m_all))
# cifra: Anton, ancho <= 1000 (los bordes son 0 y 1080: sin zona segura)
fp = GF + 'Anton/Anton-Regular.ttf'
sz = 300
for _ in range(25):
    f = ImageFont.truetype(fp, sz)
    bb = f.getbbox('+5000', anchor='ls')
    wtxt = bb[2] - bb[0]
    if abs(wtxt - 1000) < 3:
        break
    sz = int(sz * 1000 / wtxt)
f = ImageFont.truetype(fp, sz)
bb = f.getbbox('5000', anchor='ls')
cap = -bb[1]
baseline = top_hair + int(LIFT * cap)
a_c, sh_c = text_layer('+5000', f, W / 2, baseline, shadow=(24, 0.5, 8), anchor='ms')
py_c = baseline - cap / 2
# delante: «personas» y «en Argentina» sobre el torso, bajo el mentón (mentón ~ pelo + 530)
chin = top_hair + 530
ff = ImageFont.truetype(GF + 'Poppins/Poppins-Bold.ttf', 150)
y_front = chin + 330
a_p, sh_p = text_layer('personas', ff, W / 2, y_front, shadow=(18, 0.65, 6))
ff2 = ImageFont.truetype(GF + 'Poppins/Poppins-Bold.ttf', 128)
a_a, sh_a = text_layer('en Argentina', ff2, W / 2, y_front, shadow=(18, 0.65, 6))
print('pelo', top_hair, 'cifra size', sz, 'alto cifra px', cap, '=', round(100 * cap / H, 1), '% del alto; ancho', wtxt, 'baseline', baseline, 'y front', y_front)

subs = sub_cache([('hoy somos', 0.50, 0.86), ('más de', 0.86, T_5000 - 2 / FPS), ('que ya', T_QUE, 3.18), ('lo usamos', 3.18, 3.60),
                  ('para bajarlo', 3.60, 4.6)], y=chin + 90)
f_c = int(round((T_5000 - 2 / FPS) * FPS))      # la cifra entra 2 cuadros ANTES de la palabra
f_p = int(round(T_PERS * FPS))                   # «personas» en su palabra (0 cuadros)
f_a = int(round(T_ARG * FPS))
f_end = int(round(T_FIN * FPS))
w = Writer(OUT + 'nuestro.mp4', FR, 0, DUR) if False else None
# audio = el del tramo recortado
w = Writer(OUT + 'nuestro.mp4', FR, 0.0, DUR)
vis = []
n = 0
t_start = time.time()
for fr, m in zip(read_frames(FR, 0, DUR), read_frames(AL, 0, DUR, gray=True)):
    t = n / FPS
    x = fr.astype(np.float32)
    mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 0.8)
    if f_c <= n < f_end + 4:
        u = (n - f_c) / FPS
        k = smooth(u / 0.10)
        sc = 0.80 + 0.20 * out_back(u / 0.25)
        if n >= f_end:                               # salida: 4 cuadros
            k *= 1 - smooth((n - f_end) / 4.0)
        tb = x.copy()
        paint(tb, a_c, sh_c, (255, 247, 233), k=k, sc=sc, px=W / 2, py=py_c)
        o = comp_person(tb, x, mf)
        at = scale_about(a_c, sc, W / 2, py_c)
        if n < f_end:
            vis.append(float((at * (1 - mf)).sum() / max(at.sum(), 1)))
        # delante (sin recorte): personas -> en Argentina, mas abajo, con su propia entrada
        for (nin, nout, a_, s_) in ((f_p, f_a, a_p, sh_p), (f_a, f_end + 4, a_a, sh_a)):
            if nin <= n < nout:
                uu = (n - nin) / FPS
                kk = smooth(uu / 0.07) * (1 - (smooth((n - f_end) / 4.0) if n >= f_end else 0))
                s2 = 0.9 + 0.1 * out_back(uu / 0.2)
                paint(o, a_, s_, (255, 255, 255), k=kk, sc=s2, px=W / 2, py=y_front)
    else:
        o = x.copy()
        paint_sub(o, subs, t)
        o = o
    w.write(np.clip(o, 0, 255))
    n += 1
w.close()
json.dump({'nombre': 'CIFRA · +5000 detrás, «personas» delante', 'ref': 'v10', 't0': 0.0, 't1': 3.0, 'palabra': '5000',
           't_palabra_nuestro': round(T_5000, 2)}, open(OUT + 'par.json', 'w'), ensure_ascii=False)
print('visible cifra min', round(min(vis), 3), 'medio', round(float(np.mean(vis)), 3), 'f_c', f_c, 'f_p', f_p, 'f_a', f_a, 'seg', round(time.time() - t_start, 1))
