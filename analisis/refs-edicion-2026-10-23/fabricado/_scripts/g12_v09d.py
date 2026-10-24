"""LOTE 1 · TEXTO EVENTUAL (refs-fabricar 23-10). 5 muestras que replican, capa por capa, el tramo de la referencia:
sub de la ref ANTES (con SU estilo) -> eventual entrando con la MISMA apertura medida -> vuelta del sub.
Uso: python eventual_lote1.py v13d|v09d|v11c|v10c|v01b|todo     (Python312, cv2+PIL). No toca scripts/ ni el motor."""
import sys, os, json, time
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_texto import read_frames, write_video, W, H, FPS

FD = 'C:/Users/user/Downloads/EdicionClaude/fonts/'
FAB = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
FO = 'C:/Users/user/Downloads/FOUNDER/'
CLIP_C = FO + 'FOUNDER-CUERPO-ESCEPTICOS/ad1/02.mp4'
CLIP_D = FO + 'FOUNDER-CUERPO-ESCEPTICOS/ad1/03.mp4'
CLIP_F = FO + 'FOUNDER-R4-JOACO/ad6/03.mp4'
BEBAS = FD + 'BebasNeue/BebasNeue-Regular.ttf'
INSTR = FD + 'InstrumentSerif/InstrumentSerif-Regular.ttf'
INTER = FD + 'Inter/Inter-VariableFont_opsz,wght.ttf'
FRAUN = FD + 'mascotillas-refe/Fraunces.ttf'
POPPINS_SB = FD + 'Poppins/Poppins-SemiBold.ttf'
BLANCO = (255, 255, 255)
CORAL = (236, 92, 98)
LIMA = (214, 230, 115)
AMARILLO = (255, 212, 0)


# ---------------------------------------------------------------- utilidades
def fnt(path, size, axes=None):
    f = ImageFont.truetype(path, int(size))
    if axes:
        f.set_variation_by_axes(axes)
    return f


def ancho(texto, f, track=0.0):
    return f.getlength(texto) + track * len(texto)


def fit_size(path, axes, texto, w_obj, track_em=0.0):
    s = 100
    for _ in range(12):
        f = fnt(path, s, axes)
        w = ancho(texto, f, track_em * s)
        s = s * w_obj / w
    return int(round(s))


def mk(texto, f, color, shadow=(10, .5, 4), glow=None, pad=80, stroke=0, track=0.0):
    d = ImageDraw.Draw(Image.new('L', (8, 8)))
    if track:
        xs, x = [], 0.0
        for ch in texto:
            xs.append(x)
            x += f.getlength(ch) + track
        wtot = x - track
        bb = d.textbbox((0, 0), texto, font=f, anchor='ls')
        top, bot = bb[1], bb[3]
        w, h = int(wtot), bot - top
        left = 0
    else:
        bb = d.textbbox((0, 0), texto, font=f, anchor='ls', stroke_width=stroke)
        left, top, bot = bb[0], bb[1], bb[3]
        w, h = bb[2] - bb[0], bb[3] - bb[1]
    ww, hh = w + 2 * pad, h + 2 * pad
    ox, oy = pad - left, pad - top
    t = Image.new('RGBA', (ww, hh), (0, 0, 0, 0))
    dr = ImageDraw.Draw(t)
    if track:
        for ch, x in zip(texto, xs):
            dr.text((pad + x, oy), ch, font=f, fill=color + (255,), anchor='ls')
    else:
        dr.text((ox, oy), texto, font=f, fill=color + (255,), anchor='ls', stroke_width=stroke, stroke_fill=color + (255,))
    out = Image.new('RGBA', (ww, hh), (0, 0, 0, 0))
    a = t.getchannel('A')
    if glow:
        gcol, gb, ga = glow
        g = Image.new('RGBA', (ww, hh), gcol + (0,))
        g.putalpha(a.filter(ImageFilter.GaussianBlur(gb)).point(lambda v: min(255, int(v * ga))))
        out = Image.alpha_composite(out, g)
    if shadow:
        sb, sa, sdy = shadow
        s = Image.new('RGBA', (ww, hh), (0, 0, 0, 0))
        s.putalpha(a.filter(ImageFilter.GaussianBlur(sb)).point(lambda v: int(v * sa)))
        s2 = Image.new('RGBA', (ww, hh), (0, 0, 0, 0))
        s2.paste(s, (0, sdy))
        out = Image.alpha_composite(out, s2)
    return Image.alpha_composite(out, t)


def place(fr, lay, cx, cy, sc=1.0, alpha=1.0, blur=0.0, dy=0.0):
    """compone `lay` (RGBA PIL) centrada en (cx,cy+dy) sobre `fr` (np uint8, se modifica)."""
    im = lay
    if abs(sc - 1) > 1e-3:
        im = im.resize((max(2, round(im.width * sc)), max(2, round(im.height * sc))), Image.LANCZOS)
    arr = np.asarray(im).astype(np.float32)
    a = arr[..., 3:4] / 255.0
    if blur > 0.3:
        pm = np.concatenate([arr[..., :3] * a, a], axis=2)
        pm = cv2.GaussianBlur(pm, (0, 0), blur)
        a = pm[..., 3:4]
        arr = np.concatenate([pm[..., :3] / np.maximum(a, 1e-4), a * 255.0], axis=2)
    a = a * alpha
    h, w = arr.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy + dy - h / 2))
    X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if X1 <= X0 or Y1 <= Y0:
        return fr
    s = arr[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    aa = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    reg = fr[Y0:Y1, X0:X1].astype(np.float32)
    fr[Y0:Y1, X0:X1] = np.clip(reg * (1 - aa) + s[..., :3] * aa, 0, 255).astype(np.uint8)
    return fr


class Sub:
    """subtitulo con SU estilo: bloques (texto, t0, t1) en tiempo del clip fuente; fade = cuadros de apertura (0 = SECO)."""

    def __init__(s, bloques, mkfn, cx, cy, s0, fade=0):
        s.b = [(t, round((a - s0) * FPS), round((b - s0) * FPS)) for t, a, b in bloques]
        s.cx, s.cy, s.fade, s.cache, s.mkfn = cx, cy, fade, {}, mkfn

    def draw(s, fr, n):
        for t, f0, f1 in s.b:
            if f0 <= n < f1:
                if t not in s.cache:
                    s.cache[t] = s.mkfn(t)
                al = 1.0 if not s.fade else min(1.0, (n - f0 + 1) / s.fade)
                return place(fr, s.cache[t], s.cx, s.cy, alpha=al)
        return fr


def renderizar(carpeta, src, s0, dur, per_frame):
    out = FAB + carpeta + '/nuestro.mp4'
    os.makedirs(FAB + carpeta, exist_ok=True)
    t = time.time()

    def gen():
        for n, fr in enumerate(read_frames(src, s0, dur)):
            yield per_frame(n, fr.copy())

    write_video(gen(), out, src, s0, dur)
    return round(time.time() - t, 1)


def par(carpeta, nombre, ref, t0, t1, palabra, t_pal):
    assert len(nombre) <= 30, nombre
    json.dump({'nombre': nombre, 'ref': ref, 't0': t0, 't1': t1, 'palabra': palabra, 't_palabra_nuestro': round(t_pal, 2)},
              open(FAB + carpeta + '/par.json', 'w', encoding='utf-8'), ensure_ascii=False)


def f_(t, s0):
    return round((t - s0) * FPS)


# ---------------------------------------------------------------- v13-d  CIFRA CORAL
def v13d():
    s0, dur = 7.2, 5.4
    # medido en la ref (1080 de ancho): sub «2 - 3 REELS» 46 % del ancho; cartel: DEJA MINIMO 42 %, 24HRS 54 %, ENTRE VIDEOS 47 %
    s_sub = fit_size(BEBAS, None, '2 - 3 REELS', 497)
    s_blanco = fit_size(BEBAS, None, 'DEJA MÍNIMO', 454)
    s_cifra = fit_size(BEBAS, None, '24HRS', 583)
    gl_b = (BLANCO, 9, .55)
    gl_c = (CORAL, 12, .8)
    sub = Sub([('Y SE TOMA', 7.28, 7.92), ('MUY FÁCIL', 7.92, 8.50), ('DEBAJO DE', 11.68, 12.26), ('LA LENGUA', 12.26, 12.90)],
              lambda t: mk(t, fnt(BEBAS, s_sub), BLANCO, shadow=(8, .5, 3), glow=gl_b), 540, 1197, s0, fade=5)
    L1 = mk('SON', fnt(BEBAS, s_blanco), BLANCO, shadow=(8, .55, 3), glow=gl_b)
    L2 = mk('15 GOTAS', fnt(BEBAS, s_cifra), CORAL, shadow=(10, .5, 4), glow=gl_c)
    L3 = mk('A LA MAÑANA', fnt(BEBAS, s_blanco), BLANCO, shadow=(8, .55, 3), glow=gl_b)
    f_in, f_out = f_(8.50, s0), f_(11.30, s0)
    print('v13d tamaños sub/blanco/cifra', s_sub, s_blanco, s_cifra, 'ancho cifra', L2.width - 160)

    def pf(n, fr):
        if f_in <= n < f_out:
            place(fr, L1, 540, 1252)
            place(fr, L2, 540, 1412)
            place(fr, L3, 540, 1572)
        else:
            sub.draw(fr, n)
        return fr
    seg = renderizar('v13d_CIFRA-CORAL', CLIP_D, s0, dur, pf)
    par('v13d_CIFRA-CORAL', 'CIFRA coral 15 GOTAS', 'v13', 6.4, 11.8, '15', 8.58 - s0)
    return seg


# ---------------------------------------------------------------- v09-d  EVENTUAL 2 TAMAÑOS
def v09d():
    s0, dur = 19.0, 7.7       # g12: hasta el fin de la ORACIÓN (la lista termina en «selenio», 26,74)
    s_sub = fit_size(INSTR, None, 'en oferta', 270)
    s_big = fit_size(INSTR, None, 'EXPONENCIAL', 540)
    print('v09d tamaños sub/big', s_sub, s_big)
    mkS = lambda t: mk(t, fnt(INSTR, s_sub), BLANCO, shadow=(7, .5, 3))
    chin = 900                          # mentón de C (medido a ojo en tira 4x)
    y_sub, y_big = chin + 183, chin + 255   # offsets de la ref: sub 183 px y eventual 255 px bajo el mentón
    sub = Sub([('es un', 19.24, 19.66), ('gotero', 19.66, 20.62), ('con activos', 20.62, 21.54),
                ('melisa', 21.54, 22.12), ('ginkgo biloba', 22.12, 23.14), ('B6', 23.14, 23.92), ('B9', 23.92, 24.54), ('B12', 24.54, 25.14),
                ('vitamina C', 25.14, 26.0), ('y selenio', 26.0, 26.74)], mkS, 540, y_sub, s0, fade=0)   # 23-10 noche (coordinador): B6/B9/B12/C en mayúscula
    big = mk('SUBLINGUAL', fnt(INSTR, s_big), BLANCO, shadow=(8, .55, 3), stroke=1)
    f_in, f_out = f_(19.92, s0) - 4, f_(19.92, s0) - 4 + 24         # entra 4 cuadros antes de la palabra, 0,8 s
    # la ref mantiene el sub chico («en oferta») bajo el grande: aca «gotero»

    def pf(n, fr):
        sub.draw(fr, n)
        if f_in <= n < f_out:
            place(fr, big, 540, y_big)
        return fr
    seg = renderizar('v09d_EVENTUAL-2-TAMANOS', CLIP_C, s0, dur, pf)
    par('v09d_EVENTUAL-2-TAMANOS', 'EVENTUAL 2 tamaños', 'v09', 41.3, 44.3, 'sublingual', 19.92 - s0)
    return seg


# ---------------------------------------------------------------- v11-c  CTA AMARILLO
def v11c():
    s0, dur = 16.5, 3.12      # g10: voz termina en 19,42 -> corta en 19,62
    s_sub = fit_size(INTER, [14, 700], 'comentá páginas', 580, -0.03)
    s_cta = min(fit_size(INTER, [14, 900], '"PÁGINAS"', 720, -0.04), fit_size(INTER, [14, 900], '"COMENTARIOS"', 880, -0.04))
    print('v11c tamaños sub/cta', s_sub, s_cta)
    mkS = lambda t: mk(t, fnt(INTER, s_sub, [14, 700]), BLANCO, shadow=(9, .55, 3), track=-0.03 * s_sub)
    chin = 860
    y_sub = chin + 178
    y_cta = y_sub + 109
    sub = Sub([('y no te lo', 17.12, 17.62), ('digo yo', 17.62, 18.10), ('te lo dicen', 18.10, 18.58), ('estos comentarios', 18.58, 19.64)],
              mkS, 540, y_sub, s0, fade=0)
    cta = mk('"COMENTARIOS"', fnt(INTER, s_cta, [14, 900]), AMARILLO, shadow=(8, .5, 3), track=-0.04 * s_cta)
    f0 = f_(18.58, s0) - 2          # la ref arranca el fantasma 2 cuadros antes del cambio de sub (32,17 vs sub 32,23)
    print('v11c f0', f0)

    def pf(n, fr):
        sub.draw(fr, n)
        k = n - f0
        if k >= 0:
            u = min(k / FPS / 0.50, 1.0)
            e = 1 - (1 - u) ** 3                       # ease-out cúbica (curva medida: +165 px -> 0 en ~0,5 s)
            dy = 170 * (1 - e) - 6 * np.sin(np.pi * min(k / 14.0, 1.0)) * (1 - e) * 0     # sin rebote visible
            blur = 14 * (1 - min(k / 9.0, 1.0)) ** 1.5
            al = 0.35 + 0.65 * min(k / 5.0, 1.0)
            place(fr, cta, 540, y_cta, alpha=al, blur=blur, dy=dy)
        return fr
    seg = renderizar('v11c_CTA-AMARILLO', CLIP_F, s0, dur, pf)
    par('v11c_CTA-AMARILLO', 'CTA amarillo COMENTARIOS', 'v11', 31.0, 34.0, 'comentarios', 18.84 - s0)
    return seg


# ---------------------------------------------------------------- v10-c  PALABRAS ENORMES
def v10c():
    s0, dur = 20.9, 3.6
    s_big = fit_size(FRAUN, [144, 800, 0, 0], 'pillar', 659)
    s_sub = 58
    print('v10c tamaño big', s_big)
    fb = fnt(FRAUN, s_big, [144, 800, 0, 0])
    sh = (10, .45, 4)
    mkw = lambda t, c: mk(t, fb, c, shadow=sh)
    P = {'melisa': mkw('melisa', BLANCO), 'ginkgo': mkw('ginkgo', LIMA), 'biloba': mkw('biloba', BLANCO), 'b6': mkw('B6', LIMA)}
    hair = 460
    sub = Sub([('activos', 20.90, 21.54), ('B9', 23.92, 24.54)], lambda t: mk(t, fnt(POPPINS_SB, s_sub), BLANCO, shadow=(6, .4, 2)), 540, hair - 40, s0, fade=0)
    ev = [('melisa', 21.54, 22.12, 215), ('ginkgo', 22.12, 22.64, 270), ('biloba', 22.64, 23.14, 215), ('b6', 23.14, 23.92, 270)]
    ev = [(k, f_(a, s0), f_(b, s0) - 1, cy) for k, a, b, cy in ev]       # 1 cuadro de hueco entre palabras (ref: 10,23 vacío)
    pop = [0.25, 0.5, 1.15, 1.09, 1.0]
    rng = np.random.RandomState(4)

    def pf(n, fr):
        activo = False
        for k, a, b, cy in ev:
            if a <= n < b:
                activo = True
                kk = n - a
                lay = P[k]
                if k == 'melisa':
                    al = min(1.0, (kk + 1) / 4.0)
                    place(fr, lay, 540, cy, alpha=al)
                    if kk < 3:
                        cw, ch = lay.width - 160, lay.height - 160
                        x0, y0, x1, y1 = int(540 - cw / 2) - 12, int(cy - ch / 2) - 12, int(540 + cw / 2) + 12, int(cy + ch / 2) + 12
                        cv2.rectangle(fr, (x0, y0), (x1, y1), (225, 225, 225), 1)
                        for (xx, yy) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
                            cv2.rectangle(fr, (xx - 5, yy - 5), (xx + 5, yy + 5), (255, 255, 255), -1)
                elif k == 'ginkgo':
                    place(fr, lay, 540, cy, alpha=min(1.0, (kk + 1) / 4.0), blur=5 * max(0, 1 - kk / 3.0))
                elif k == 'biloba':
                    place(fr, lay, 540, cy, sc=pop[min(kk, len(pop) - 1)])
                else:                                       # b6: letras desfasadas 2 cuadros (la ref: «f o r m _ t» en 11,27-11,30)
                    if kk < 2:
                        w = lay.width // 2
                        for i, (x0, dyy, al) in enumerate(((0, -38 if kk == 0 else 22, 1.0), (w, 30 if kk == 0 else -18, 0.0 if kk == 0 else 1.0))):
                            piece = Image.new('RGBA', lay.size, (0, 0, 0, 0))
                            piece.paste(lay.crop((x0, 0, x0 + w, lay.height)), (x0, 0))
                            place(fr, piece, 540, cy, alpha=al, dy=dyy)
                    else:
                        place(fr, lay, 540, cy)
        if not activo:
            sub.draw(fr, n)
        return fr
    seg = renderizar('v10c_PALABRAS-ENORMES', CLIP_C, s0, dur, pf)
    par('v10c_PALABRAS-ENORMES', 'Palabras enormes x activo', 'v10', 9.2, 12.8, 'melisa', 21.54 - s0)
    return seg


# ---------------------------------------------------------------- v01-b  PALABRA REPETIDA
def v01b():
    s0, dur = 8.0, 3.0
    s_sub = 60
    # «MUY» ref: mayúscula 110 px (Inter 800, cap 0,727 em)
    s_num = int(round(110 / 0.727))
    mkS = lambda t: mk(t, fnt(INTER, s_sub, [14, 600]), BLANCO, shadow=(7, .35, 2))
    chin = 940
    y_sub = chin + 270
    pal = [('son', 8.50, 8.92), ('gotas', 8.92, 9.22), ('a la', 9.22, 9.50), ('mañana', 9.50, 9.76), ('y', 9.76, 10.04), ('gotas', 10.38, 10.72),
           ('a la', 10.72, 10.94), ('noche', 10.94, 11.30), ('muy', 7.68, 7.92), ('fácil', 7.92, 8.50)]
    sub = Sub(pal, mkS, 540, y_sub, s0, fade=0)
    num = mk('15', fnt(INTER, s_num, [14, 800]), BLANCO, shadow=(8, .4, 3))
    ev = [(f_(8.58, s0), (830, 250)), (f_(10.04, s0), (300, 545))]
    f_end = f_(10.78, s0)
    print('v01b tamaño num', s_num)

    def pf(n, fr):
        sub.draw(fr, n)
        if n < f_end:
            for f0, (x, y) in ev:
                if n >= f0:
                    place(fr, num, x, y)
        return fr
    seg = renderizar('v01b_REPETIDA-X2', CLIP_D, s0, dur, pf)
    par('v01b_REPETIDA-X2', 'Palabra repetida x2', 'v01', 34.4, 37.4, '15', 8.58 - s0)
    return seg


if __name__ == '__main__':
    quien = sys.argv[1:] or ['todo']
    tabla = {'v13d': v13d, 'v09d': v09d, 'v11c': v11c, 'v10c': v10c, 'v01b': v01b}
    for k, fn in tabla.items():
        if 'todo' in quien or k in quien:
            print(k, 'render s:', fn())
