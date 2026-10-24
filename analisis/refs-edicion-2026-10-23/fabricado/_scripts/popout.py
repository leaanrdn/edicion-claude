"""POPOUT: persona dentro de un MARCO redondeado (borde crema), fuera del marco el mismo a-roll oscurecido y
desenfocado; la cabeza ROMPE el borde superior (silueta recortada por encima del borde). A-roll a escala 1,0.
Clip A (_PRUEBA-SISTEMA-22-10/ad4). Uso: python popout.py"""
import sys, time, json
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *

A = DL + '_PRUEBA-SISTEMA-22-10/ad4/edit/'
FRENTE, ALFA, VOZ = A + '_compose/video_concat.mp4', A + '_compose/video_concat_alfa.mp4', A + '_compose/voz.wav'
OUT = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/POPOUT/'
t0, dur = 0.0, 3.2
T_IN, T_OUT = 0.50, 2.40          # vida del marco (s del clip); entra en «diferencia» (0,48)
CX, CY, RW, RH, R, BW = 540, 985, 900, 1060, 56, 5
OUTSIDE_DARK, BLUR = 0.36, 26
CREMA = np.float32([255, 244, 222])

subs = sub_cache([('hay una', 0.0, 0.48), ('diferencia enorme', 0.48, 1.48), ('entre dejar', 1.48, 2.38),
                  ('la tele', 2.38, 2.62), ('prendida', 2.62, 3.2)])
yy = np.arange(H, dtype=np.float32)[:, None]


def rrect(cx, cy, w, h, r):
    """mascara float (H,W) de un rectangulo redondeado, antialias por 2x."""
    im = Image.new('L', (W * 2, H * 2), 0)
    ImageDraw.Draw(im).rounded_rectangle([(cx - w / 2) * 2, (cy - h / 2) * 2, (cx + w / 2) * 2, (cy + h / 2) * 2], r * 2, fill=255)
    return cv2.resize(np.asarray(im), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0


w = Writer(OUT + 'nuestro.mp4', VOZ, t0, dur)
n = 0
f_in, f_out = int(round(T_IN * FPS)), int(round(T_OUT * FPS))
rompe = []
t_start = time.time()
for fr, m in zip(read_frames(FRENTE, t0, dur), read_frames(ALFA, t0, dur, gray=True)):
    t = t0 + n / FPS
    x = fr.astype(np.float32)
    mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 0.8)
    if f_in <= n <= f_out + 6:
        if n < f_in + 9:                      # entrada: 9 cuadros, back; marco crece de 0,86 a 1
            u = (n - f_in) / 9.0
            s, k = 0.86 + 0.14 * out_back(u, 1.2), smooth(u / 0.7)
        elif n <= f_out:
            s, k = 1.0, 1.0
        else:                                  # salida: 6 cuadros, ease-in
            u = (n - f_out) / 6.0
            s, k = 1.0 - 0.06 * u * u, 1.0 - smooth(u)
        inner = rrect(CX, CY, RW * s, RH * s, R)
        ring = inner - rrect(CX, CY, RW * s - 2 * BW, RH * s - 2 * BW, R - BW)
        small = cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        blur = cv2.resize(cv2.GaussianBlur(small, (0, 0), BLUR / 4), (W, H), interpolation=cv2.INTER_LINEAR)
        outside = x * (1 - k) + (blur * OUTSIDE_DARK) * k
        o = outside * (1 - inner[..., None]) + x * inner[..., None]
        ring_k = (np.clip(ring, 0, 1) * k)[..., None]
        o = o * (1 - ring_k) + CREMA * ring_k
        # la cabeza rompe el borde: persona nitida SOLO por encima del borde superior
        ytop = CY - RH * s / 2
        above = (yy < ytop + BW + 1).astype(np.float32)
        pm = (mf * above)[..., None]
        o = o * (1 - pm) + x * pm
        # medicion: cuanto de la cabeza esta por encima del borde (px de alto)
        rows = np.where((m > 128).sum(axis=1) > 6)[0]
        if n == f_in + 12:
            rompe.append((int(rows.min()), int(ytop)))
    else:
        o = x.copy()
    in_marco = f_in + 9 <= n <= f_out
    paint_sub(o, subs, t)
    w.write(np.clip(o, 0, 255))
    n += 1
w.close()
json.dump({'nombre': 'POPOUT · marco recortado, la cabeza rompe el borde', 'ref': 'v12', 't0': 2.17, 't1': 3.53, 'palabra': 'diferencia',
           't_palabra_nuestro': 0.48}, open(OUT + 'par.json', 'w'), ensure_ascii=False)
print('pelo_y / borde_sup_y', rompe, 'seg', round(time.time() - t_start, 1))
