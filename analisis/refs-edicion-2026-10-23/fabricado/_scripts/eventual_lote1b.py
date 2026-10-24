"""LOTE 1 · CORRECCION (23-10): v13d (NOCHE + sub palabra a palabra + reencuadre), v10c (zoom/reencuadre por palabra), v01x (NO x4 con material real).
Reusa eventual_lote1.py. Uso: python eventual_lote1b.py v13d|v10c|v01x|todo"""
import sys, os
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eventual_lote1 import *          # noqa: F401,F403
from eventual_lote1 import (fnt, fit_size, mk, place, Sub, renderizar, par, f_, FPS, W, H, BEBAS, INTER, FRAUN, POPPINS_SB,
                            CLIP_C, CLIP_D, BLANCO, CORAL, LIMA, FAB, FO)
from PIL import ImageFont


def zoom(fr, s, px=560.0, py=700.0, tx=0.0):
    """punch-in / reencuadre: escala >= 1,0 alrededor de (px,py) (+ traslación tx). Nunca < 1,0 (aroll_escala)."""
    assert s >= 1.0
    if s == 1.0 and tx == 0:
        return fr
    M = np.float32([[s, 0, px * (1 - s) + tx], [0, s, py * (1 - s)]])
    return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return 1 - (1 - u) ** 3


# ---------------------------------------------------------------- v13-d
def v13d():
    s0, dur = 7.2, 7.1
    s_sub = fit_size(BEBAS, None, '2 - 3 REELS', 497)
    s_blanco = fit_size(BEBAS, None, 'DEJA MÍNIMO', 454)
    s_cifra = fit_size(BEBAS, None, '24HRS', 583)
    s_post = fit_size(BEBAS, None, 'PARA QUE CADA', 624)         # sub posterior de la ref: 624 px el 1.er renglón
    gl_b, gl_c = (BLANCO, 9, .55), (CORAL, 12, .8)
    sub = Sub([('Y SE TOMA', 7.28, 7.92), ('MUY FÁCIL', 7.92, 8.50)],
              lambda t: mk(t, fnt(BEBAS, s_sub), BLANCO, shadow=(8, .5, 3), glow=gl_b), 540, 1197, s0, fade=5)
    W1 = lambda t: mk(t, fnt(BEBAS, s_blanco), BLANCO, shadow=(8, .55, 3), glow=gl_b)
    C1 = lambda t: mk(t, fnt(BEBAS, s_cifra), CORAL, shadow=(10, .5, 4), glow=gl_c)
    E1 = [(W1('SON'), 1252), (C1('15 GOTAS'), 1412), (W1('A LA MAÑANA'), 1572)]
    E2 = [(W1('15 GOTAS A LA'), 1252), (C1('NOCHE'), 1412), (W1('DEBAJO DE LA LENGUA'), 1572)]
    print('v13d anchos E2:', [l.width - 160 for l, _ in E2], 'tam', s_sub, s_blanco, s_cifra, s_post)
    a1, b1 = f_(8.50, s0), f_(10.04, s0)          # «15 GOTAS A LA MAÑANA»: de «son» al 2.º «15» (corte seco entre uno y otro)
    a2, b2 = f_(10.04, s0), f_(12.88, s0)         # «15 GOTAS A LA NOCHE ... DEBAJO DE LA LENGUA»
    fz = f_(12.90, s0)                            # corte + reencuadre cuando vuelve el sub (ref: 10,73 con el sub «PARA»)
    ZS = 1.25                                     # cara de D 380 px -> 475 px (la ref: 470)
    # sub posterior: 2 renglones, cada palabra a su tiempo (medido en la ref a 30 fps)
    f_post = fnt(BEBAS, s_post)
    l1 = ['Y', 'NO,', 'NO', 'ES']
    t1 = [13.10, 13.26, 13.38, 13.54]
    l2, t2 = ['MÁGICO'], [13.80]
    sp = f_post.getlength(' ')
    def pos(words):
        tot = sum(f_post.getlength(w) for w in words) + sp * (len(words) - 1)
        x, out = 540 - tot / 2, []
        for w in words:
            lw = f_post.getlength(w)
            out.append((w, x + lw / 2))
            x += lw + sp
        return out
    PW = []
    for (w, cx), t in zip(pos(l1), t1):
        PW.append((mk(w, f_post, BLANCO, shadow=(8, .5, 3), glow=gl_b), cx, 1170, f_(t, s0), 4, 0))
    for (w, cx), t in zip(pos(l2), t2):
        PW.append((mk(w, f_post, BLANCO, shadow=(8, .5, 3), glow=gl_b), cx, 1286, f_(t, s0), 7, 13))   # sube 13 px mientras entra (medido)

    def pf(n, fr):
        if n >= fz:
            fr = zoom(fr, ZS)
        if a1 <= n < b1:
            for lay, y in E1:
                place(fr, lay, 540, y)
        elif a2 <= n < b2:
            for lay, y in E2:
                place(fr, lay, 540, y)
        elif n < a1:
            sub.draw(fr, n)
        for lay, cx, y, f0, nf, rise in PW:
            if n >= f0:
                k = n - f0
                place(fr, lay, cx, y, alpha=min(1.0, (k + 1) / nf), dy=rise * (1 - ease(k / (nf + 1.0))))
        return fr
    seg = renderizar('v13d_CIFRA-CORAL', CLIP_D, s0, dur, pf)
    par('v13d_CIFRA-CORAL', 'CIFRA coral 15 GOTAS + NOCHE', 'v13', 6.4, 13.5, '15', 8.58 - s0)
    return seg


# ---------------------------------------------------------------- v10-c
def v10c():
    s0, dur = 20.9, 3.6
    s_big = fit_size(FRAUN, [144, 800, 0, 0], 'pillar', 659)
    fb = fnt(FRAUN, s_big, [144, 800, 0, 0])
    sh = (10, .45, 4)
    P = {'melisa': mk('melisa', fb, BLANCO, shadow=sh), 'ginkgo': mk('ginkgo', fb, LIMA, shadow=sh),
         'biloba': mk('biloba', fb, BLANCO, shadow=sh), 'b6': mk('b6', fb, LIMA, shadow=sh)}
    subL = {}
    def sublay(t):
        if t not in subL:
            subL[t] = mk(t, fnt(POPPINS_SB, 58), BLANCO, shadow=(6, .4, 2))
        return subL[t]
    sub_b = [('activos', 20.90, 21.54), ('b9', 23.92, 24.54)]
    sub_b = [(t, f_(a, s0), f_(b, s0)) for t, a, b in sub_b]
    ev = [('melisa', 21.54, 22.12, 1.30), ('ginkgo', 22.12, 22.64, 1.0), ('biloba', 22.64, 23.14, 1.30), ('b6', 23.14, 23.92, 1.0)]
    ev = [(k, f_(a, s0), f_(b, s0) - 1, s) for k, a, b, s in ev]
    pop = [0.25, 0.5, 1.15, 1.09, 1.0]
    # plano por cuadro: corte 1 cuadro ANTES de cada palabra (ref: corte 9,67 / texto 9,73; 10,23 / 10,27; 10,67 / 10,67; 11,20 / 11,27)
    plan = [(0, 1.0)] + [(a - 1, s) for k, a, b, s in ev]
    def escala(n):
        s = 1.0
        for f0, ss in plan:
            if n >= f0:
                s = ss
        return s

    def pf(n, fr):
        s = escala(n)
        fr = zoom(fr, s, tx=60 if s > 1.0 else 0)       # reencuadre cerrado: cara corrida a la derecha (ref: x 500 -> 626)
        hair = 700 - 240 * s                             # pelo del plano (460 a 1,0; 388 a 1,3)
        activo = False
        for k, a, b, ss in ev:
            if a <= n < b:
                activo = True
                kk, lay, cy = n - a, P[k], hair - 150
                if k == 'melisa':
                    place(fr, lay, 540, cy, alpha=min(1.0, (kk + 1) / 4.0))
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
                else:
                    if kk < 2:
                        w = lay.width // 2
                        for x0, dyy, al in ((0, -38 if kk == 0 else 22, 1.0), (w, 30 if kk == 0 else -18, 0.0 if kk == 0 else 1.0)):
                            piece = Image.new('RGBA', lay.size, (0, 0, 0, 0))
                            piece.paste(lay.crop((x0, 0, x0 + w, lay.height)), (x0, 0))
                            place(fr, piece, 540, cy, alpha=al, dy=dyy)
                    else:
                        place(fr, lay, 540, cy)
        if not activo:
            for t, a, b in sub_b:
                if a <= n < b:
                    place(fr, sublay(t), 540, hair - 40)
        return fr
    print('v10c planos:', plan)
    seg = renderizar('v10c_PALABRAS-ENORMES', CLIP_C, s0, dur, pf)
    par('v10c_PALABRAS-ENORMES', 'Palabras enormes x activo', 'v10', 9.2, 12.8, 'melisa', 21.54 - s0)
    return seg


# ---------------------------------------------------------------- v01-x  NO x4 (material real: H39 ad10)
def v01x():
    src = FO + 'FOUNDER-H39-FIN-DE-ANIO/ad10/01.mp4'
    s0, dur = 3.6, 5.8
    s_num = 230                                 # mayúscula 230 px (la X2 usó 110): el ancho de 2 letras manda, 2 por fila en 1080
    mkS = lambda t: mk(t, fnt(INTER, 60, [14, 600]), BLANCO, shadow=(7, .35, 2))
    chin = 980
    pal = [('se va', 3.46, 3.82), ('con vos', 3.82, 4.34), ('vos', 4.34, 4.60), ('descansar', 4.96, 5.54), ('te', 5.70, 6.00), ('dormir', 6.00, 6.56),
           ('disfrutar', 7.30, 7.78), ('escuchar', 8.14, 8.56), ('una', 8.56, 8.78), ('conversación', 8.78, 9.40)]
    sub = Sub(pal, mkS, 540, chin + 270, s0, fade=0)
    num = mk('NO', fnt(INTER, s_num, [14, 800]), BLANCO, shadow=(10, .4, 4))
    print('v01x ancho NO', num.width - 160, 'alto', num.height - 160)
    huecos = [(850, 200), (175, 620), (800, 1130), (250, 200)]      # arriba-der, arriba-izq, abajo-der, abajo-izq (cara 330-760 x 460-980 libre)
    ts = [4.60, 5.54, 6.56, 7.78]
    ev = [(f_(t, s0), h) for t, h in zip(ts, huecos)]
    f_end = f_(8.30, s0)

    def pf(n, fr):
        sub.draw(fr, n)
        if n < f_end:
            for f0, (x, y) in ev:
                if n >= f0:
                    place(fr, num, x, y)
        return fr
    seg = renderizar('v01b_REPETIDA-X3', src, s0, dur, pf)
    par('v01b_REPETIDA-X3', 'Palabra repetida x4', 'v01', 32.2, 38.0, 'no', 4.60 - s0)
    return seg


if __name__ == '__main__':
    q = sys.argv[1:] or ['todo']
    for k, fn in {'v13d': v13d, 'v10c': v10c, 'v01x': v01x}.items():
        if 'todo' in q or k in q:
            print(k, 'render s:', fn())
