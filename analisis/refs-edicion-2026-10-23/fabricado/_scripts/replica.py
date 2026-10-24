"""RÉPLICA FIEL capa por capa (grupo PROFUNDIDAD, refs-fabricar 23-10).
Uso (.venv-voz): python replica.py detras|popout|cifra|desenfoque|byn
Cada modo copia de la referencia TODAS las capas (rótulo, sub, fondo) con SU estilo y las pone sobre material nuestro."""
import sys, time, json
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *

BASE = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
FD = 'C:/Users/user/Downloads/EdicionClaude/fonts/'
A = DL + '_PRUEBA-SISTEMA-22-10/ad4/edit/'
A_FR, A_AL, A_VOZ = A + '_compose/video_concat.mp4', A + '_compose/video_concat_alfa.mp4', A + '_compose/voz.wav'
INTER = GF + 'Inter/Inter_opsz_wght.ttf'
POP = GF + 'Poppins/Poppins-Bold.ttf'
FRAUNCES = FD + 'mascotillas-refe/Fraunces.ttf'
BEBAS = FD + 'BebasNeue/'
WHITE = (255, 255, 255)
LIME = (214, 236, 110)     # acento de v10 (verde lima)
CORAL = (255, 92, 92)      # acento de v13


def lf(path, size, axes=None):
    f = ImageFont.truetype(path, int(size))
    if axes:
        try:
            f.set_variation_by_axes(axes)
        except Exception as e:
            print('axes', e)
    return f


def fit(path, txt, target_w, axes=None, start=200):
    sz = start
    for _ in range(25):
        f = lf(path, sz, axes)
        bb = f.getbbox(txt, anchor='ls')
        w = bb[2] - bb[0]
        if abs(w - target_w) < 2:
            break
        sz = max(8, int(round(sz * target_w / w)))
    return lf(path, sz, axes), sz


def layer_c(txt, f, cx, cy, shadow=(18, 0.5, 6), color=None, left=None):
    """capa del texto con su centro vertical (de la caja de tinta) en cy. left = x del borde izquierdo (si no, centrado en cx)."""
    bb = f.getbbox(txt, anchor='ls')
    base = cy - (bb[1] + bb[3]) / 2
    if left is not None:
        lay = Image.new('L', (W, H), 0)
        ImageDraw.Draw(lay).text((left, base), txt, font=f, fill=255, anchor='ls')
        a = np.asarray(lay, np.float32) / 255.0
        sh = None
        if shadow:
            M = np.float32([[1, 0, 0], [0, 1, shadow[2]]])
            sh = cv2.GaussianBlur(cv2.warpAffine(a, M, (W, H)), (0, 0), shadow[0] / 2.0) * shadow[1]
        return a, sh
    return text_layer(txt, f, cx, base, shadow=shadow, anchor='ms')


def glow_of(a, sig=22, k=0.9):
    return cv2.GaussianBlur(a, (0, 0), sig) * k


def sub_words(words, f, y, lag=2, upper=False, color=WHITE, shadow=(10, 0.6, 3), t_end=99):
    """palabra por encuadre, SECO, entra lag cuadros después del ataque de su palabra. words=[(txt,t_ini)]"""
    out = []
    for i, (txt, ts) in enumerate(words):
        te = words[i + 1][1] if i + 1 < len(words) else t_end
        a, sh = text_layer(txt.upper() if upper else txt, f, W / 2, y, shadow=shadow, color=color)
        out.append((ts + lag / FPS, te + lag / FPS, a, sh))
    return out


def paint_subs(o, subs, t, color=WHITE):
    for t0, t1, a, sh in subs:
        if t0 <= t < t1:
            paint(o, a, sh, color)
            return


def head_top(al, t0, dur):
    tops = [np.where((m > 128).sum(axis=1) > 6)[0].min() for m in read_frames(al, t0, dur, gray=True)]
    return int(np.median(tops))


def run(out, fr, al, t0, dur, audio, fn):
    w = Writer(out, audio, t0 if audio == A_VOZ else 0.0, dur)
    n = 0
    for x, m in zip(read_frames(fr, t0 if fr == A_FR else 0.0, dur), read_frames(al, t0 if al == A_AL else 0.0, dur, gray=True)):
        t = n / FPS
        xf = x.astype(np.float32)
        mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 0.8)
        w.write(np.clip(fn(n, t, xf, mf), 0, 255))
        n += 1
    w.close()
    return n


def par(nombre, d, ref, t0, t1, palabra, tp):
    json.dump({'nombre': nombre, 'ref': ref, 't0': t0, 't1': t1, 'palabra': palabra, 't_palabra_nuestro': round(tp, 2)},
              open(BASE + d + '/par.json', 'w'), ensure_ascii=False)


def blur_dark(x, k, dark, sig):
    if sig < 12:      # sigma chico (medido en la ref v13: 3,6 px): desenfoque a resolucion completa
        return (x * (1 - k) + cv2.GaussianBlur(x, (0, 0), sig) * k) * (1 - dark * k)
    small = cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    bl = cv2.resize(cv2.GaussianBlur(small, (0, 0), sig / 4), (W, H), interpolation=cv2.INTER_LINEAR)
    return (x * (1 - k) + bl * k) * (1 - dark * k)


MODE = sys.argv[1]
T_START = time.time()

# ============================================================ DETRAS (v12 11,73-13,0)
if MODE == 'detras':
    t0, dur = 5.10, 3.0333
    ht = head_top(A_AL, t0, dur)
    # rótulo 3 renglones MAYÚS sans ExtraBold gris-blanco; anchos de la ref 88 / 80 / 86 % y offsets a la cabeza (ref: pelo 520)
    lines = [('ESCUCHAR', .98, 146), ('EL PITIDO', .96, 348), ('EN EL OÍDO', .98, 523)]
    LAY = []
    for txt, wf, off in lines:
        f, sz = fit(INTER, txt, wf * W, axes=[14, 800])
        a, sh = layer_c(txt, f, W / 2, ht + off, shadow=(14, 0.35, 4))
        LAY.append((a, sh, sz, ht + off))
    print('pelo', ht, 'renglones y/tamaño', [(l[3], l[2]) for l in LAY])
    fsub = lf(POP, 54)
    ysub = ht + 826
    subs = sub_words([('prendida', 5.04), ('porque', 5.54), ('no', 5.96), ('paras', 6.24), ('de', 6.44), ('escuchar', 6.64),
                      ('el', 7.08), ('pitido', 7.26), ('en', 7.58), ('el', 7.70), ('oído', 7.82)], fsub, ysub)
    T_IN, T_OUT = 6.64, 7.80          # entra con «escuchar»; vida 1,16 s (ref 1,15 s)
    f_in = int(round((T_IN - t0) * FPS)); f_out = int(round((T_OUT - t0) * FPS))
    vis = []

    def fn(n, t, x, mf):
        tt = t0 + t
        if f_in <= n < f_out:
            u = n - f_in
            k = 0.35 + 0.57 * smooth(u / 6.0)         # gris -> blanco en 6 cuadros (0,2 s)
            bg = x * 0.38 + (x.mean(-1, keepdims=True)) * 0.0    # fondo oscurecido como la ref
            bg = x * 0.40
            for a, sh, sz, yy in LAY:
                paint(bg, a, sh, (236, 236, 236), k=k)
                vis.append(float((a * (1 - mf)).sum() / a.sum())) if u == 10 else None
            o = bg * (1 - mf[..., None]) + x * mf[..., None]
        else:
            o = x.copy()
        paint_subs(o, subs, tt)
        return o
    n = run(BASE + 'DETRAS/nuestro.mp4', A_FR, A_AL, t0, dur, A_VOZ, fn)
    par('DETRAS · rótulo en 3 renglones detrás de la silueta', 'DETRAS', 'v12', 11.73, 13.0, 'escuchar', T_IN - t0)
    print('visible por renglón (cuadro 10)', [round(v, 2) for v in vis], 'cuadros', n)

# ============================================================ POPOUT (v12 2,17-3,53)
elif MODE == 'popout':
    t0, dur = 1.50, 3.0
    ht = head_top(A_AL, t0, dur)
    T_IN, T_OUT = 2.38, 3.74           # corte seco al marco en «tele»; vida 1,36 s (ref 1,36 s)
    f_in = int(round((T_IN - t0) * FPS)); f_out = int(round((T_OUT - t0) * FPS))
    MX0, MX1 = 98, 982
    MY0 = ht + 36; MY1 = MY0 + 887       # ref: borde 36 px bajo la cabeza, marco 884x887
    R, BW = 44, 4
    fl, _s = fit(INTER, 'PRENDIDA', 0.76 * W, axes=[14, 800])   # renglón largo al 76 % (ref), mismo cuerpo en los 2
    la, lsh = layer_c('LA TELE', fl, W / 2, 75, shadow=(10, 0.55, 4))
    lb, lbsh = layer_c('PRENDIDA', fl, W / 2, 195, shadow=(10, 0.55, 4))
    fsub = lf(POP, 54)
    ysub = ht + 558
    subs = sub_words([('hay', 1.50 - 0.4), ('la', 2.18), ('tele', 2.38), ('prendida', 2.62), ('porque', 3.14), ('la', 3.38), ('estás', 3.58), ('mirando', 3.76)],
                     fsub, ysub)
    im = Image.new('L', (W * 2, H * 2), 0)
    ImageDraw.Draw(im).rounded_rectangle([MX0 * 2, MY0 * 2, MX1 * 2, MY1 * 2], R * 2, fill=255)
    inner = cv2.resize(np.asarray(im), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
    im2 = Image.new('L', (W * 2, H * 2), 0)
    ImageDraw.Draw(im2).rounded_rectangle([(MX0 + BW) * 2, (MY0 + BW) * 2, (MX1 - BW) * 2, (MY1 - BW) * 2], (R - BW) * 2, fill=255)
    ring = np.clip(inner - cv2.resize(np.asarray(im2), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0, 0, 1)
    glow = cv2.GaussianBlur(inner, (0, 0), 18) * 0.28 * (1 - inner)
    print('pelo', ht, 'marco', (MX0, MY0, MX1, MY1), 'sub y', ysub)
    rom = []

    def fn(n, t, x, mf):
        tt = t0 + t
        if f_in <= n < f_out:
            bg = blur_dark(x, 1.0, 0.80, 30)                      # a-roll desenfocado y oscurecido (x0,20)
            o = bg * (1 - inner[..., None]) + x * inner[..., None]
            o = o + glow[..., None] * 255.0 * 0.5
            o = o * (1 - ring[..., None]) + np.float32([250, 244, 232]) * ring[..., None]
            o = o * (1 - mf[..., None]) + x * mf[..., None]       # persona recortada, nítida, sobre todo (rompe el borde)
            paint(o, la, lsh, WHITE); paint(o, lb, lbsh, WHITE)
            if n == f_in + 4:
                rom.append((ht, MY0))
        else:
            o = x.copy()
        paint_subs(o, subs, tt)
        return o
    n = run(BASE + 'POPOUT/nuestro.mp4', A_FR, A_AL, t0, dur, A_VOZ, fn)
    par('POPOUT · MARCO RECORTADO, la cabeza rompe el borde', 'POPOUT', 'v12', 2.17, 3.53, 'tele', T_IN - t0)
    print('pelo / borde sup', rom, 'cuadros', n)

# ============================================================ CIFRA (v10 0-3)
elif MODE == 'cifra':
    FR, AL = BASE + '_work/B_12.9_frente.mp4', BASE + '_work/B_12.9_alfa.mp4'
    T0, DUR = 12.9, 4.6
    ht = head_top(AL, 0.0, DUR)
    T_IN, T_OUT = 13.40 - T0, 16.40 - T0     # vida 3,0 s como la ref; entra en «Hoy»
    f_in = int(round(T_IN * FPS)); f_out = int(round(T_OUT * FPS))
    # offsets ref (pelo 855): 'Así es como' -383 · 'produzco' -293 · '+50' +40 · 'piezas/contenido' +305/+360 · 'al mes' +595
    SER = [144, 800, 0, 0]
    f_big, sz_big = fit(FRAUNCES, '+5000', 0.98 * W, axes=SER)
    f_lime, sz_lime = fit(FRAUNCES, 'produzco', 0.77 * W, axes=SER)   # tamaño de «produzco» de la ref, igual para «más de»
    f_front, sz_front = fit(FRAUNCES, 'personas', 0.80 * W, axes=SER)
    f_sm = lf(INTER, 56, [14, 800]); f_sm2 = lf(INTER, 42, [14, 800])
    yc = {'hoy': ht - 383, 'mas': ht - 293, 'big': ht + 40, 'en1': ht + 305, 'en2': ht + 360, 'pers': ht + 595}
    # los renglones de arriba no pueden salirse del cuadro: se corre todo el bloque de arriba (declarado)
    shift = max(0, 70 - yc['hoy'])
    for k_ in ('hoy', 'mas'):
        yc[k_] += shift
    yc['big'] += shift // 2
    bb = f_big.getbbox('+5000', anchor='ls')
    L_big = layer_c('+5000', f_big, W / 2, yc['big'], shadow=(24, 0.35, 8))
    L_mas = layer_c('más de', f_lime, W / 2, yc['mas'], shadow=(12, 0.45, 5))
    xl = W / 2 - 0.77 * W / 2
    L_hoy = layer_c('Hoy somos', f_sm, 0, yc['hoy'], shadow=(8, 0.5, 3), left=xl)
    L_en1 = layer_c('en', f_sm2, 0, yc['en1'], shadow=(8, 0.5, 3), left=0.78 * W)
    L_en2 = layer_c('Argentina', f_sm2, 0, yc['en2'], shadow=(8, 0.5, 3), left=0.78 * W)
    L_per = layer_c('personas', f_front, W / 2, yc['pers'], shadow=(16, 0.5, 6))
    fsub = lf(POP, 46)
    ysub = max(90, ht - 45)
    subs = sub_words([('más', 13.76 - T0 - 0.0), ('de', 14.0 - T0), ('que', 15.70 - T0 + 0.7), ('ya', 15.96 - T0 + 0.7)], fsub, ysub)
    subs = sub_words([('que', 15.70 - T0), ('ya', 15.96 - T0), ('lo', 16.08 - T0), ('usamos', 16.22 - T0), ('para', 16.50 - T0),
                      ('bajarlo', 16.72 - T0), ('y', 17.22 - T0)], fsub, ysub)
    print('pelo', ht, 'tamaños big/lime/front', sz_big, sz_lime, sz_front, 'alto cifra px', -bb[1], '=', round(100 * -bb[1] / H, 1), '%', 'desplazo arriba', shift, 'yc', yc)
    vis = []

    def fn(n, t, x, mf):
        if f_in <= n < f_out:
            u = n - f_in
            o = x.copy()
            paint(o, *L_big, (255, 255, 255))
            vis.append(float((L_big[0] * (1 - mf)).sum() / L_big[0].sum())) if u == 5 else None
            o = o * (1 - mf[..., None]) + x * mf[..., None]           # persona delante de la cifra
            for L, c in ((L_hoy, WHITE), (L_mas, LIME), (L_en1, WHITE), (L_en2, WHITE), (L_per, LIME)):
                paint(o, *L, c)
        else:
            o = x.copy()
            paint_subs(o, subs, t)
        return o
    n = run(BASE + 'CIFRA/nuestro.mp4', FR, AL, T0, DUR, BASE + '_work/B_12.9.mp4', fn)
    par('CIFRA · titular de 5 capas, +5000 detrás de la cabeza', 'CIFRA', 'v10', 0.0, 3.0, '5000', 14.40 - T0)
    print('visible cifra', [round(v, 2) for v in vis], 'cuadros', n)

# ============================================================ DESENFOQUE (v13 10,73-13,47)
elif MODE == 'desenfoque':
    FR = BASE + '_work/C_7.0.mp4'
    AL = FR     # sin recorte: la ref desenfoca TODO el cuadro (persona incluida); la máscara no se usa
    T0, DUR = 7.0, 4.6
    T_CARD = 7.64 - T0
    T_END = 3.90
    N_RAMP = 5
    f_in = int(round(T_CARD * FPS)); f_out = int(round(T_END * FPS))
    CARD = DL + 'comments/_sin_fondo/20 años tengo con esto, ya me resigné la verdad.png'
    card = Image.open(CARD).convert('RGBA')
    cw = 760
    card = card.resize((cw, int(card.height * cw / card.width)), Image.LANCZOS)
    CY = 640
    sh_lay = Image.new('L', (W, H), 0); sh_lay.paste(card.split()[3], ((W - cw) // 2, CY - card.height // 2 + 16))
    sh_np = cv2.GaussianBlur(np.asarray(sh_lay, np.float32) / 255.0, (0, 0), 18) * 0.6
    card_np = np.zeros((H, W, 4), np.float32)
    card_np[CY - card.height // 2:CY - card.height // 2 + card.height, (W - cw) // 2:(W - cw) // 2 + cw] = np.asarray(card, np.float32) / 255.0
    # eventuales: Bebas Neue, MAYÚS, torso y 1165 / 1290 (ref), blanco; clave en CORAL con resplandor, grande y 1327
    fb = lf(BEBAS + 'BebasNeue-Regular.ttf', 150)
    def two(l1, l2):
        return [layer_c(l1, fb, W / 2, 1165, shadow=(10, 0.7, 4)), layer_c(l2, fb, W / 2, 1290, shadow=(10, 0.7, 4))]
    def one(l):
        return [layer_c(l, fb, W / 2, 1230, shadow=(10, 0.7, 4))]
    fkey, szk = fit(BEBAS + 'BebasNeue-Regular.ttf', 'NO TIENE CURA', 0.98 * W)
    Lkey = layer_c('NO TIENE CURA', fkey, W / 2, 1327, shadow=(10, 0.7, 4))
    Gkey = glow_of(Lkey[0], 20, 1.0)
    chunks = [(0.64, 1.64, two('YA PROBARON', 'DE TODO')), (1.64, 2.12, one('Y LES DIJERON')), (2.12, 2.76, one('QUE EL TINNITUS'))]
    print('Bebas cap', fb.getbbox('A', anchor='ls'), 'clave tam', szk, 'card', card.size)
    ks = []

    def fn(n, t, x, mf):
        k = 0.0
        if f_in <= n < f_out:
            k = smooth((n - f_in) / N_RAMP)
        elif n >= f_out:
            k = 1 - smooth((n - f_out) / N_RAMP)
        if k <= 0:
            return x.copy()
        o = blur_dark(x, k, 0.34, 7.0)        # TODO el cuadro (como la ref). MEDIDO 23-10 (desenfoque_medir.py, Laplaciano en banda media): sigma 7 px y x0,66 de luz (antes sigma 32 y x0,55: la persona desaparecia)
        if n < f_out + N_RAMP:
            u = (n - f_in) / FPS
            kc = smooth(u / 0.1) * k if n >= f_in else 0
            sc = 0.90 + 0.10 * out_back(u / 0.22) if n < f_out else 1.0
            dy = 120 * (1 - out_cubic(u / 0.20)) if n < f_out else 0
            M = np.float32([[sc, 0, W / 2 * (1 - sc)], [0, sc, CY * (1 - sc) + dy]])
            cimg = cv2.warpAffine(card_np, M, (W, H)); shd = cv2.warpAffine(sh_np, M, (W, H))
            o = o * (1 - (shd * kc)[..., None])
            ca = (cimg[..., 3] * kc)[..., None]
            o = o * (1 - ca) + cimg[..., :3] * 255.0 * ca
        tt = t
        for a, b, L in chunks:
            if a + 2 / FPS <= tt < b + 2 / FPS:
                for La in L:
                    paint(o, La[0], La[1], WHITE, k=k)
        if 2.76 + 2 / FPS <= tt < 3.95:
            u = tt - 2.76 - 2 / FPS
            sc = 0.92 + 0.08 * out_back(u / 0.15)
            ga = scale_about(Gkey, sc, W / 2, 1327)
            o = o + ga[..., None] * np.float32(CORAL) * 0.8
            paint(o, Lkey[0], Lkey[1], CORAL, k=k, sc=sc, px=W / 2, py=1327)
        ks.append(k)
        return o
    n = run(BASE + 'DESENFOQUE/nuestro.mp4', FR, AL, T0, DUR, FR, fn)
    par('DESENFOQUE · fondo desenfocado al entrar la ventana + eventuales Bebas', 'DESENFOQUE', 'v13', 10.73, 13.47, 'probaron', T_CARD)
    print('rampa', [round(v, 2) for v in ks[f_in - 1:f_in + 7]], 'cuadros', n)

# ============================================================ BYN (v07 11,95-15,94)
elif MODE == 'byn':
    t0, dur = 3.14, 4.9933
    T_CUT = 5.96                       # «no»: corte seco a toma más cerrada + B/N
    ZOOM = 1.20
    f_cut = int(round((T_CUT - t0) * FPS))
    ht = head_top(A_AL, 5.0, 2.0)
    fs = lf(GF.replace('gfonts/', '') + '../fonts/InstrumentSerif/InstrumentSerif-Regular.ttf', 62) if False else lf(FD + 'InstrumentSerif/InstrumentSerif-Regular.ttf', 66)
    YS = 965
    subs = sub_words([('porque la', 3.14), ('estás mirando', 3.58), ('y dejarla', 4.26), ('prendida', 5.04), ('porque no', 5.54),
                      ('paras de', 6.24), ('escuchar el', 6.64), ('pitido', 7.26), ('en el oído', 7.58)], fs, YS, lag=1, shadow=(8, 0.55, 3))
    cx, cy = 540, 560   # centro de la cara: el plano cerrado crece desde ahí

    def fn(n, t, x, mf):
        tt = t0 + t
        if n >= f_cut:
            M = np.float32([[ZOOM, 0, cx * (1 - ZOOM)], [0, ZOOM, cy * (1 - ZOOM)]])
            x = cv2.warpAffine(x, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            g = (x * np.float32([0.299, 0.587, 0.114])).sum(-1, keepdims=True)
            x = np.repeat(g, 3, -1)
            x = (x - 128) * 1.06 + 128
        o = x.copy()
        paint_subs(o, subs, tt)
        return o
    n = run(BASE + 'BYN/nuestro.mp4', A_FR, A_AL, t0, dur, A_VOZ, fn)
    par('BYN · toma más cerrada en blanco y negro como código de lo malo', 'BYN', 'v07', 11.95, 15.94, 'no', T_CUT - t0)
    print('pelo', ht, 'cuadros', n, 'corte en cuadro', f_cut)

print('seg', round(time.time() - T_START, 1))
