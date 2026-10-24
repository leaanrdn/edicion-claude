"""DETRAS (PITIDO detras del pelo) y BYN (color -> blanco y negro) sobre el clip A. Uso: python detras_byn.py detras|byn"""
import sys, time, json
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *

A = DL + '_PRUEBA-SISTEMA-22-10/ad4/edit/'
FRENTE = A + '_compose/video_concat.mp4'
ALFA = A + '_compose/video_concat_alfa.mp4'
VOZ = A + '_compose/voz.wav'
OUT = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
# palabras medidas con Whisper sobre el tramo (voz.wav del clip A), segundos del clip
T_PITIDO = 7.26
T_NO = 5.96

mode = sys.argv[1]
t_start = time.time()

if mode == 'detras':
    t0, dur = 5.10, 3.0333
    subs = sub_cache([('prendida', 5.04, 5.54), ('porque no', 5.54, 6.24), ('paras de', 6.24, 6.64),
                      ('escuchar el', 6.64, 7.16)])
    # --- texto: PITIDO en Anton, renglon al 75 % del ancho ---
    fp = GF + 'Anton/Anton-Regular.ttf'
    sz = 200
    for _ in range(30):
        f = ImageFont.truetype(fp, sz)
        bb = f.getbbox('PITIDO')
        wtxt = bb[2] - bb[0]
        if abs(wtxt - 0.75 * W) < 3:
            break
        sz = int(sz * (0.75 * W) / wtxt) or sz
    f = ImageFont.truetype(fp, sz)
    bb = f.getbbox('PITIDO', anchor='ms')
    cap = -bb[1]
    # alto del pelo (fila mas alta de la persona) en el tramo, de la mascara
    tops = []
    for m in read_frames(ALFA, t0, dur, gray=True):
        rows = np.where((m > 128).sum(axis=1) > 6)[0]
        tops.append(rows.min())
    top_hair = int(np.median(tops))
    baseline = top_hair + 112  # el pelo tapa ~110 px de la base de las letras centrales
    a_txt, sh_txt = text_layer('PITIDO', f, W / 2, baseline, shadow=(22, 0.55, 8), anchor='ms')
    print('size', sz, 'cap', cap, 'pelo', top_hair, 'baseline', baseline, 'top texto', baseline - cap, 'ancho', wtxt)
    f_in = int(round((T_PITIDO - 2 / FPS - t0) * FPS))   # entra 2 cuadros ANTES de la palabra
    w = Writer(OUT + 'DETRAS/nuestro.mp4', VOZ, t0, dur)
    vis = []
    n = 0
    for fr, m in zip(read_frames(FRENTE, t0, dur), read_frames(ALFA, t0, dur, gray=True)):
        t = t0 + n / FPS
        base = fr.astype(np.float32)
        mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 0.8)
        if n >= f_in:
            u = (n - f_in) / FPS
            k = smooth(u / 0.10)                 # fundido 3 cuadros
            sc = 0.86 + 0.14 * out_back(u / 0.20)  # entra con back (6 cuadros)
            tb = base.copy()
            paint(tb, a_txt, sh_txt, (255, 247, 233), k=k, sc=sc, px=W / 2, py=baseline - cap / 2)
            out = comp_person(tb, base, mf)
            at = scale_about(a_txt, sc, W / 2, baseline - cap / 2)
            vis.append(float((at * (1 - mf)).sum() / max(at.sum(), 1)))
        else:
            out = base.copy()
            paint_sub(out, subs, t)
        w.write(np.clip(out, 0, 255))
        n += 1
    w.close()
    json.dump({'nombre': 'DETRAS · PITIDO detrás del pelo', 'ref': 'v12', 't0': 11.73, 't1': 13.0, 'palabra': 'pitido',
               't_palabra_nuestro': round(T_PITIDO - t0, 2)}, open(OUT + 'DETRAS/par.json', 'w'), ensure_ascii=False)
    print('visible min/final', round(min(vis), 3), round(vis[-1], 3), 'frames vida', len(vis), 'f_in', f_in,
          't_entra_clip', round(t0 + f_in / FPS, 3), 'seg', round(time.time() - t_start, 1))

elif mode == 'byn':
    t0, dur = 3.14, 4.9933
    subs = sub_cache([('porque la', 3.14, 3.58), ('estás mirando', 3.58, 4.26), ('y dejarla', 4.26, 5.04),
                      ('prendida', 5.04, 5.54), ('porque no', 5.54, 6.24), ('paras de', 6.24, 6.64),
                      ('escuchar el', 6.64, 7.26), ('pitido', 7.26, 7.58), ('en el oído', 7.58, 8.2)])
    w = Writer(OUT + 'BYN/nuestro.mp4', VOZ, t0, dur)
    n = 0
    f0 = int(round((T_NO - t0) * FPS))     # en la palabra «no»
    sats = []
    for fr in read_frames(FRENTE, t0, dur):
        t = t0 + n / FPS
        x = fr.astype(np.float32)
        s = 1.0 - smooth((n - f0) / 3.0)      # 3 cuadros
        g = (x * np.float32([0.299, 0.587, 0.114])).sum(-1, keepdims=True)
        g = (g - 128) * (1 + 0.08 * (1 - s)) + 128   # un toque de contraste al apagar el color
        out = g + s * (x - g)
        sats.append(round(s, 2))
        paint_sub(out, subs, t)
        w.write(np.clip(out, 0, 255))
        n += 1
    w.close()
    json.dump({'nombre': 'BYN · color a blanco y negro como código de lo malo', 'ref': 'v07', 't0': 11.95, 't1': 15.94,
               'palabra': 'no paras', 't_palabra_nuestro': round(T_NO - t0, 2)}, open(OUT + 'BYN/par.json', 'w'), ensure_ascii=False)
    print('f0', f0, 'sat alrededor', sats[f0 - 1:f0 + 5], 'seg', round(time.time() - t_start, 1))
