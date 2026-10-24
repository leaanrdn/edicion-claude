"""G5 (23-10) v13a_HOOK-DETRAS rehecho capa por capa (ref v13 0,0-4,0 + cola hasta el fin de la frase). .venv-voz. Material: clip A (ya recortado).
LOG ref (15 fps efectivos, medido):
 0,00-0,55  persona llega DESENFOCADA (nitidez 5 -> 310: casi quieta hasta 0,3 y cae rapido 0,4-0,53) y la camara baja de x1,115 a x1,0 (ORB) · cartel de 3 renglones presente desde el cuadro 0, sin apertura
 2,62-2,88  LUZ: velo rosa -> naranja desde la izquierda, lavado, 1 cuadro BLANCO (2,88) · 2,90 CORTE a toma mas cerrada (cara x1,26) con velo .5 · 2,93 limpio
 2,97-3,08  2.a luz calida de 3 cuadros · 3,12-3,6 empuje de camara x1,0 -> x1,12 (ORB; 1+0,12(1-exp(-t/0,17)))
 2,93  eventual 1 «SI QUIERES» blanco, funde 5 cuadros (gris -> blanco) · 3,20-3,33 «CRECER» CORAL grande con desenfoque que se asienta en 3 cuadros + resplandor · 3,55 ambos CORTAN
 3,60-3,93 eventual 2 PALABRA POR PALABRA («TIENES», «QUE», «PUBLICAR»), cada una se funde EN SU LUGAR (.25/.5/.8/1) 1-2 cuadros antes de su voz · sin sub corriente
La muestra sigue (mismo estilo) hasta el fin de la frase del clip A (8,06 s)."""
import sys, time, json
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from lote4 import *

NAME = 'v13a_HOOK-DETRAS'
DUR = 8.1
F = lambda t: int(round(t * FPS))
T_CUT = 3.14                          # 'porque' (nuestro «si»): corte + luz
f_cut = F(T_CUT)
ANCLA = (540.0, 640.0)

# ---------- cartel (igual que antes: 3 renglones, el 3.o detras de la frente) ----------
P, _ = hair_top(0.0, 0.7)
# REGLA 23-10 (Leandro): el texto DETRAS de la cabeza = <= 8 caracteres por renglon (ideal 1 renglon): «OÍDO?» (5). «EN EL» pasa al renglon coral (arriba del pelo, libre).
# g11 (23-10): «EN EL» ya no cuelga del renglon 2: pasa chico y DELANTE al renglon de «OÍDO?» (gigante detras); renglon 2 = «POR EL PITIDO»
l1_txt, l2_txt, l3_txt, l3a_txt = '¿Dejás la tele prendida', 'POR EL PITIDO', 'OÍDO?', 'EN EL'
f1 = ImageFont.truetype(IS_IT, fit_size(IS_IT, l1_txt, 0.62 * W))
f2 = ImageFont.truetype(ANTON, fit_size(ANTON, l2_txt, 0.62 * W))
f3 = ImageFont.truetype(ANTON, fit_size(ANTON, l3_txt, 0.74 * W))
f3a = ImageFont.truetype(ANTON, fit_size(ANTON, l3a_txt, 0.13 * W))
GAP3 = 24
w3, w3a = f3.getlength(l3_txt), f3a.getlength(l3a_txt)
x3_0 = (W - (w3a + GAP3 + w3)) / 2           # bloque «EN EL OÍDO?» centrado (<= 0,92 W)
c2, c3 = cap_h(f2), cap_h(f3)
base2 = 262 - 18
base3 = base2 + 44 + c3                  # la parte alta de «OÍDO?» arranca a la altura del pelo: queda detras de la frente
base1 = base2 - c2 - int(0.28 * c2)
WH = (255, 255, 255)
L1 = Line(l1_txt, f1, W / 2, base1, shadow=(14, 0.6, 5), color=WH)
L2 = Line(l2_txt, f2, W / 2, base2, shadow=(16, 0.6, 6), stroke=3, stroke_color=WH, color=CORAL,
          colors={i: WH for i in range(len('POR EL PITIDO'), len(l2_txt))})
L3 = Line(l3_txt, f3, x3_0 + w3a + GAP3 + w3 / 2, base3, shadow=(16, 0.6, 6), color=WH)
L3a = Line(l3a_txt, f3a, x3_0 + w3a / 2, base3, shadow=(14, 0.6, 5), color=WH)   # chico, DELANTE de la cabeza
print('bloque 3: %.0f%% del ancho' % (100 * (w3a + GAP3 + w3) / W), 'renglon 2: %.0f%%' % (100 * f2.getlength(l2_txt) / W))
print('cartel sizes', f1.size, f2.size, f3.size, 'cap', c2, c3, 'bases', base1, base2, base3, 'top1', base1 - cap_h(f1))

# ---------- eventuales ----------
FSZ = fit_size(ANTON, 'SI QUIERES', 0.50 * W)           # cap ~ ref (100-124 px)
fe = ImageFont.truetype(ANTON, FSZ)
cap_e = cap_h(fe)
Y1 = 1232
TOPE = 0.81


def words_layers(line, cy, color_idx=None, coral_words=()):
    # g11: tope 81 % del ancho (ref «TIENES QUE PUBLICAR» ≈81 %): se achica la letra del renglon si no entra, nunca se corta
    fl = fe if fe.getlength(line) <= TOPE * W else ImageFont.truetype(ANTON, fit_size(ANTON, line, TOPE * W))
    total = fl.getlength(line)
    left0 = (W - total) / 2
    base = cy + cap_e / 2
    out, pre = [], ''
    for wd in line.split(' '):
        x = left0 + fl.getlength(pre)
        lay = Image.new('L', (W, H), 0)
        ImageDraw.Draw(lay).text((x, base), wd, font=fl, fill=255, anchor='ls')
        a = np.asarray(lay, np.float32) / 255.0
        sh = cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, 0], [0, 1, 5]]), (W, H)), (0, 0), 8) * 0.6
        out.append((a, sh, CORAL if wd in coral_words else WH))
        pre += wd + ' '
    print('  eventual «%s»: %.0f%% del ancho, letra %d' % (line, 100 * total / W, fl.size))
    return out


# bloque 2 = SI QUIERES / CRECER  ->  PORQUE LA ESTÁS / MIRANDO
fe1 = fe if fe.getlength('PORQUE LA ESTÁS') <= TOPE * W else ImageFont.truetype(ANTON, fit_size(ANTON, 'PORQUE LA ESTÁS', TOPE * W))
print('  eventual E1: %.0f%% del ancho' % (100 * fe1.getlength('PORQUE LA ESTÁS') / W))
E1 = Line('PORQUE LA ESTÁS', fe1,W / 2, Y1 + cap_e / 2, shadow=(18, 0.6, 5), color=WH)
fk = ImageFont.truetype(ANTON, fit_size(ANTON, 'MIRANDO', 0.80 * W))
E2 = Line('MIRANDO', fk, W / 2, Y1 + cap_e / 2 + 40 + cap_h(fk), shadow=(18, 0.6, 5), color=CORAL)
GL2 = cv2.GaussianBlur(E2.alpha, (0, 0), 16) * 0.9
GL1 = cv2.GaussianBlur(E1.alpha, (0, 0), 9) * 0.7
# bloques de palabra por palabra: (texto, [(palabra, ataque voz)], fin)
BLK = [('Y DEJARLA PRENDIDA', [4.26, 4.46, 5.04], 5.52),
       ('PORQUE NO PARÁS DE', [5.54, 5.96, 6.24, 6.44], 6.62),
       ('ESCUCHAR EL PITIDO', [6.64, 7.08, 7.26], 7.56),
       ('EN EL OÍDO', [7.58, 7.70, 7.82], 8.10)]
BL = []
for txt, ts, te in BLK:
    ws = words_layers(txt, Y1, coral_words=('PITIDO',))
    BL.append((ws, ts, te))
T_E2, T_E2_OFF = 3.76 - 3 / FPS, 4.22
f_e2, f_e2off = F(T_E2), F(T_E2_OFF)
FADE = [.25, .5, .8, 1.0]


def fade_i(i):
    return 0.0 if i < 0 else FADE[min(i, 3)]


# ---------- luz ----------
yy, xx_ = np.mgrid[0:H, 0:W].astype(np.float32)
GRAD = np.clip(1.0 - np.hypot((xx_ - 0) / (0.95 * W), (yy - 0.78 * H) / (0.75 * H)), 0, 1) ** 1.3        # nace en la esquina izquierda-baja
ORANGE = np.float32([255, 150, 95])


def leak_a(o, e):
    """velo rosa/naranja que se vuelve lavado y termina en blanco (e 0..1)"""
    w = (e ** 2.6) * 0.97
    scr = 255.0 - (255.0 - o) * (1 - np.clip(GRAD * min(1.0, e * 1.6) * 0.95, 0, 1)[..., None] * (ORANGE / 255.0))
    o2 = scr * (1 - w) + 255.0 * w
    return o2


def leak_b(o, e):
    scr = 255.0 - (255.0 - o) * (1 - (GRAD * 0.6 + 0.4)[..., None] * e * 0.38 * (np.float32([255, 190, 120]) / 255.0))
    return scr


def arrival_sigma(t):
    return float(np.interp(t, [0, .2, .33, .4, .47, .53], [12, 10, 8, 5, 2, 0]))


def cam_scale(t):
    if t < T_CUT:
        return float(np.clip(1.115 - 0.145 * t, 1.0, 1.115))
    tt = t - (T_CUT + 0.22)
    return 1.26 * (1 + (0.12 * (1 - np.exp(-tt / 0.17)) if tt > 0 else 0.0))


st = {'l2': [], 'l3': []}
wr = Writer(BASE + NAME + '/nuestro.mp4', VOZ, 0.0, DUR)
n = 0
t_start = time.time()
for fr, m in zip(read_frames(FRENTE, 0, DUR), read_frames(ALFA, 0, DUR, gray=True)):
    t = n / FPS
    x = fr.astype(np.float32)
    mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 0.8)
    sc = cam_scale(t)
    if sc > 1.0001:
        x = xf(x, sc=sc, cx=ANCLA[0], cy=ANCLA[1])
        mf = xf(mf, sc=sc, cx=ANCLA[0], cy=ANCLA[1])
    sg = arrival_sigma(t) if t < 0.6 else 0.0
    if sg > 0.2:
        x = cv2.GaussianBlur(x, (0, 0), sg)
        mf = cv2.GaussianBlur(mf, (0, 0), sg)
    if n < f_cut:
        tb = x.copy()
        a1 = paint_line(tb, L1)
        a2 = paint_line(tb, L2)
        a3 = paint_line(tb, L3)
        st['l2'].append(vis_of(a2, mf))
        st['l3'].append(vis_of(a3, mf))
        o = comp_person(tb, x, mf)
        paint_line(o, L3a)                       # «EN EL» delante de la cabeza
        # luz A: 8 cuadros hasta el blanco
        i = n - (f_cut - 9)
        if i >= 0:
            e = 1.0 if n == f_cut - 1 else min(1.0, (i + 1) / 8.0)
            o = leak_a(o, e)
    else:
        o = x.copy()
        k = n - f_cut
        if k == 0:
            o = o * 0.5 + 255.0 * 0.5               # cuadro del corte, velo .5
        elif 3 <= k <= 6:
            o = leak_b(o, [.25, .45, .6, .6][k - 3])
        # eventual 1 + clave (bloque 2)
        if k >= 1 and n < f_e2off:
            kk = smooth((k - 1) / 5.0)             # 5 cuadros, gris -> blanco
            paint_line(o, E1, k=kk)
        if f_e2 <= n < f_e2off:
            i = n - f_e2
            al = [.3, .6, .85, 1.0][min(i, 3)]
            bl = [8, 5, 2, 0][min(i, 3)]
            gl = cv2.GaussianBlur(GL2, (0, 0), bl) if bl else GL2
            g = (gl * al)[..., None]
            o = o * (1 - g) + np.float32(CORAL) * g
            o = o + (GL1 * al)[..., None] * 60.0
            if bl:
                E2s = Line.__new__(Line)
                E2s.groups = [(cv2.GaussianBlur(a, (0, 0), bl), c) for a, c in E2.groups]
                E2s.sh = cv2.GaussianBlur(E2.sh, (0, 0), bl)
                paint_line(o, E2s, k=al)
            else:
                paint_line(o, E2, k=al)
        # bloques palabra por palabra
        for ws, ts, te in BL:
            if F(ts[0]) - 2 <= n < F(te):
                for (a, sh, c), tw in zip(ws, ts):
                    i = n - (F(tw) - 2)
                    if i >= 0:
                        paint(o, a, sh, c, k=fade_i(i))
    wr.write(np.clip(o, 0, 255))
    n += 1
wr.close()
json.dump({'nombre': 'HOOK 3 renglones detrás de la cabeza + luz + eventuales', 'ref': 'v13', 't0': 0.0, 't1': 4.0, 'palabra': 'pitido',
           't_palabra_nuestro': 0.0}, open(BASE + NAME + '/par.json', 'w'), ensure_ascii=False)
print('LEGIBILIDAD: coral CLAVE min %.2f medio %.2f | blanca min %.2f medio %.2f' % (min(st['l2']), np.mean(st['l2']), min(st['l3']), np.mean(st['l3'])),
      'cuadros', n, 'seg', round(time.time() - t_start, 1))
