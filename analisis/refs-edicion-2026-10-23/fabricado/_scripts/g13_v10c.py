"""LOTE 1 · REVISION A FONDO G7 (23-10, g7): v10c, v13d, v01x con las aperturas MEDIDAS a 30 fps cuadro a cuadro.
Reusa eventual_lote1.py / eventual_lote1b.py. Uso: python eventual_lote1c.py v10c|v13d|v01x|todo   (Python312)"""
import sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eventual_lote1 import (fnt, fit_size, mk, place, Sub, renderizar, par, f_, FPS, W, H, BEBAS, INTER, FRAUN, POPPINS_SB,
                            CLIP_C, CLIP_D, BLANCO, CORAL, LIMA, FAB, FO)
from eventual_lote1b import zoom, ease


def mk_letters(texto, f, color, shadow=(10, .45, 4), pad=80):
    """una capa RGBA POR LETRA, todas del tamano y la geometria de mk(texto): (capas, centros de tinta (x,y) en la capa)."""
    d = ImageDraw.Draw(Image.new('L', (8, 8)))
    bb = d.textbbox((0, 0), texto, font=f, anchor='ls')
    left, top = bb[0], bb[1]
    ww, hh = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
    ox, oy = pad - left, pad - top
    out, cen = [], []
    for i, ch in enumerate(texto):
        xa = f.getlength(texto[:i + 1]) - f.getlength(ch)
        t = Image.new('RGBA', (ww, hh), (0, 0, 0, 0))
        ImageDraw.Draw(t).text((ox + xa, oy), ch, font=f, fill=color + (255,), anchor='ls')
        a = t.getchannel('A')
        sb, sa, sdy = shadow
        s = Image.new('RGBA', (ww, hh), (0, 0, 0, 0))
        s.putalpha(a.filter(ImageFilter.GaussianBlur(sb)).point(lambda v: int(v * sa)))
        s2 = Image.new('RGBA', (ww, hh), (0, 0, 0, 0))
        s2.paste(s, (0, sdy))
        out.append(Image.alpha_composite(s2, t))
        bx = a.getbbox()
        cen.append(((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2))
    return out, cen, (ww, hh)


def place_letter(fr, lay, cen, size, cx, cy, sc, alpha=1.0, dy=0.0, blur=0.0):
    """pone la letra escalada `sc` ALREDEDOR DE SU CENTRO de tinta; (cx,cy) = centro de la palabra entera (centro de la capa)."""
    ww, hh = size
    tx, ty = cx + (cen[0] - ww / 2), cy + (cen[1] - hh / 2)          # donde cae el centro de tinta
    lcx, lcy = tx - sc * (cen[0] - ww / 2), ty - sc * (cen[1] - hh / 2)
    place(fr, lay, lcx, lcy, sc=sc, alpha=alpha, blur=blur, dy=dy)


def corchetes(fr, x0, y0, x1, y1, alpha, largo=44, grosor=4):
    """4 esquinas en L, blancas (marco de seleccion de la ref v10 «pillar»)."""
    ov = fr.copy()
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        cv2.line(ov, (x, y), (x + sx * largo, y), (255, 255, 255), grosor)
        cv2.line(ov, (x, y), (x, y + sy * largo), (255, 255, 255), grosor)
    fr[:] = cv2.addWeighted(ov, alpha, fr, 1 - alpha, 0)


# g13 (23-10 noche): desplazamiento (dx, dy) por palabra para que ninguna toque (>= 30 px) la lampara; ver medicion en la FICHA
OFF = {'melisa': {1.0: (0, 0), 1.3: (-40, 10)}, 'ginkgo': {1.0: (0, 115), 1.3: (0, 0)},
       'biloba': {1.0: (-110, 50), 1.3: (-70, 10)}, 'b6': {1.0: (-160, 0), 1.3: (0, 0)}}      # medido con scratchpad/m_v10c2.py (distancia >= 33 px a la lampara)


KS = {'melisa': 1.0, 'ginkgo': 0.92, 'biloba': 0.92, 'b6': 1.0}     # factor del cuerpo (297 px) por palabra


def off(w, s):
    v = OFF[w]
    return v[round(s, 2)] if isinstance(v, dict) else v


# ---------------------------------------------------------------- v10-c  PALABRAS ENORMES (aperturas medidas a 30 fps)
def v10c():
    s0, dur = 20.9, 5.8      # g10: hasta el fin de la lista «...b9, b12, vitamina C y selenio» (silencio 26,60-27,04 -> 26,70)
    s_big = 297       # media medida en la ref v10 de los 4 cuerpos (289 pillar / 302 theme / 296 topic / 298 format); mismo cuerpo en las 4
    fb = fnt(FRAUN, s_big, [144, 800, 0, 0])
    sh = (10, .45, 4)
    fbw = {w: fnt(FRAUN, int(round(s_big * KS[w])), [144, 800, 0, 0]) for w in KS}      # g13: cuerpo por palabra (KS = 1,0 salvo que la lampara obligue a achicar)
    P = {'melisa': mk('melisa', fbw['melisa'], BLANCO, shadow=sh), 'ginkgo': mk('ginkgo', fbw['ginkgo'], LIMA, shadow=sh)}
    LB = {'biloba': mk_letters('biloba', fbw['biloba'], BLANCO, sh), 'b6': mk_letters('B6', fbw['b6'], LIMA, sh)}   # g13 (23-10 noche): vitaminas en mayúscula
    WB = mk('biloba', fb, BLANCO, shadow=sh)      # capa de la palabra entera: sirve de referencia de centro
    subL = {}

    def sublay(t):
        if t not in subL:
            subL[t] = mk(t, fnt(POPPINS_SB, 58), BLANCO, shadow=(6, .4, 2))
        return subL[t]
    # frames de las palabras del crudo (Whisper) y offsets de la ref MEDIDOS a 30 fps (ESPEC v10c § Cuadro a cuadro REF)
    wf = {k: f_(t, s0) for k, t in (('melisa', 21.54), ('ginkgo', 22.12), ('biloba', 22.64), ('b6', 23.14))}
    cut = {'melisa': wf['melisa'] - 2, 'ginkgo': wf['ginkgo'], 'biloba': wf['biloba'], 'b6': wf['b6'] - 4}
    esc = {'melisa': 1.3, 'ginkgo': 1.0, 'biloba': 1.3, 'b6': 1.0}
    plan = [(0, 1.0)] + [(cut[k], esc[k]) for k in ('melisa', 'ginkgo', 'biloba', 'b6')]
    ini = {'melisa': wf['melisa'] - 1, 'ginkgo': cut['ginkgo'] + 1, 'biloba': cut['biloba'], 'b6': cut['b6'] + 2}
    fin = {'melisa': cut['ginkgo'], 'ginkgo': cut['biloba'], 'biloba': cut['b6'] + 1, 'b6': f_(23.92, s0)}
    sub_b = [('activos', 0, cut['melisa']), ('B9', f_(23.92, s0), f_(24.54, s0)),
             ('B12', f_(24.54, s0), f_(25.14, s0)), ('vitamina C', f_(25.14, s0), f_(26.0, s0)), ('y selenio', f_(26.0, s0), f_(26.7, s0) + 1)]
    # ginkgo («theme» en la ref): desliza desde la IZQUIERDA con opacidad, 7 cuadros (10,267 -> 10,467), px 1080 = medido x1,5
    sl_dx = [-689, -590, -366, -228, -120, -45, -6, 0]
    sl_al = [.25, .40, .55, .70, .85, .95, 1.0, 1.0]
    # biloba («topic»): pop por cuadro (10,667 -> 10,867): escala, opacidad, letra relativa a la palabra
    pop_sc = [0.12, 0.25, 0.56, 0.97, 1.20, 1.05, 1.0]
    pop_al = [.20, .85, 1.0, 1.0, 1.0, 1.0, 1.0]
    pop_lf = [.55, .75, .92, 1, 1, 1, 1]
    # b6 («format»): letras por grupo A (f,m) / B (o,a) / C (r,t), escala-dy-opacidad por cuadro (11,267 -> 11,333)
    GA = [(.68, 0, 1), (1.0, 0, 1), (1.05, 0, 1), (1.01, 0, 1)]
    GB = [(.25, 22, 1), (.85, 38, 1), (1.05, 0, 1), (1.01, 0, 1)]
    GC = [(0, 0, 0), (1.0, 0, 1), (1.05, 0, 1), (1.01, 0, 1)]
    grp = ['A', 'B', 'C', 'A', 'B', 'C']

    def escala(n):
        s = 1.0
        for f0, ss in plan:
            if n >= f0:
                s = ss
        return s

    def pf(n, fr):
        s = escala(n)
        fr = zoom(fr, s, tx=60 if s > 1.0 else 0)
        hair = 700 - 240 * s
        cy = hair - 150
        # sub (sin sub en la ref: copiado de otro tramo de la ref), SECO
        for t, a, b in sub_b:
            if a <= n < b:
                place(fr, sublay(t), 540, hair - 40)
        # melisa = «pillar»: marco con velo + corchetes, el texto aparece en 3 cuadros
        k = n - wf['melisa']                                  # k=-1: 9,70 (tick) · 0: 9,733 marco vacío · 1: 9,767 · 2: 9,80 · 3: 9,833 pleno
        if -1 <= k < fin['melisa'] - wf['melisa']:
            lay = P['melisa']
            cw, ch = lay.width - 160, lay.height - 160
            cxm, cym = 540 + off('melisa', s)[0], cy + off('melisa', s)[1]
            x0, x1 = int(cxm - cw / 2) - 58, int(cxm + cw / 2) + 58
            y0, y1 = int(cym - ch / 2) - 28, int(cym + ch / 2) + 28
            if k == -1:                                       # sólo el tick de la izquierda (la ref lo dibuja a medias)
                ov = fr.copy()
                cv2.line(ov, (x0, y0 + 40), (x0 + 44, y0 + 40), (255, 255, 255), 4)
                fr[:] = cv2.addWeighted(ov, .6, fr, .4, 0)
            else:
                veil = [.26, .18, .10][k] if k < 3 else 0
                if veil:
                    ov = fr.copy()
                    cv2.rectangle(ov, (x0, y0), (x1, y1), (255, 255, 255), -1)
                    fr[:] = cv2.addWeighted(ov, veil, fr, 1 - veil, 0)
                tk = [1, 1, 1, .8, .6, .4][k] if k < 6 else 0
                if tk:
                    corchetes(fr, x0, y0, x1, y1, tk)
                al = [0, .40, .85][k] if k < 3 else 1.0
                if al:
                    place(fr, lay, cxm, cym, alpha=al)
        # ginkgo = «theme»
        k = n - ini['ginkgo']
        if 0 <= k < fin['ginkgo'] - ini['ginkgo']:
            kk = min(k, 7)
            place(fr, P['ginkgo'], 540 + off('ginkgo', s)[0] + sl_dx[kk], cy + off('ginkgo', s)[1],alpha=sl_al[kk], blur=(4 if kk < 4 else 0))
        # biloba = «topic»
        k = n - ini['biloba']
        if 0 <= k < fin['biloba'] - ini['biloba']:
            lays, cens, size = LB['biloba']
            kk = min(k, 6)
            ws = pop_sc[kk]
            # posiciones de palabra escaladas; letra a pop_lf*ws
            for lay, cen in zip(lays, cens):
                dx = (cen[0] - size[0] / 2) * ws
                dy_ = (cen[1] - size[1] / 2) * ws
                sc_l = ws * pop_lf[kk]
                place(fr, lay, 540 + off('biloba', s)[0] + dx - sc_l * (cen[0] - size[0] / 2), cy + off('biloba', s)[1] + dy_ - sc_l * (cen[1] - size[1] / 2), sc=sc_l, alpha=pop_al[kk],
                      blur=(3 if kk < 3 else 0))
        # b6 = «format»
        k = n - ini['b6']
        if 0 <= k < fin['b6'] - ini['b6']:
            lays, cens, size = LB['b6']
            kk = min(k, 3)
            for i, (lay, cen) in enumerate(zip(lays, cens)):
                g = {'A': GA, 'B': GB, 'C': GC}[grp[i]][kk]
                if g[2]:
                    place_letter(fr, lay, cen, size, 540 + off('b6', s)[0], cy + off('b6', s)[1], g[0], alpha=1.0, dy=g[1]) if g[0] > 0 else None
        return fr
    print('v10c planos:', plan, 'ini', ini, 'fin', fin)
    seg = renderizar('v10c_PALABRAS-ENORMES', CLIP_C, s0, dur, pf)
    par('v10c_PALABRAS-ENORMES', 'Palabras enormes x activo', 'v10', 9.2, 12.8, 'melisa', 21.54 - s0)
    return seg


# ---------------------------------------------------------------- v13-d  CIFRA CORAL (cartel 1 + cartel 2 medido + sub posterior con apertura medida)
def v13d():
    s0, dur = 7.2, 7.1
    s_sub = fit_size(BEBAS, None, '2 - 3 REELS', 497)
    s_blanco = fit_size(BEBAS, None, 'DEJA MÍNIMO', 454)             # cartel 1 (24HRS): blancos 118 / cifra 292
    s_cifra = fit_size(BEBAS, None, '24HRS', 583)
    # cartel 2 de la ref («AL MENOS / 4 HISTORIAS / X SEMANA», 18,80-21,0): blancos 144-145 / cifra 223 (razón 1,54) · centros 1238/1381/1524
    s_w2 = min(145, fit_size(BEBAS, None, 'DEBAJO DE LA LENGUA', 940))
    s_c2 = int(round(s_w2 * 223 / 145))
    s_post = fit_size(BEBAS, None, 'PARA QUE CADA', 624)
    gl_b, gl_c = (BLANCO, 9, .55), (CORAL, 12, .8)
    W1 = lambda t: mk(t, fnt(BEBAS, s_blanco), BLANCO, shadow=(8, .55, 3), glow=gl_b)
    C1 = lambda t: mk(t, fnt(BEBAS, s_cifra), CORAL, shadow=(10, .5, 4), glow=gl_c)
    W2 = lambda t: mk(t, fnt(BEBAS, s_w2), BLANCO, shadow=(8, .55, 3), glow=gl_b)
    C2 = lambda t: mk(t, fnt(BEBAS, s_c2), CORAL, shadow=(10, .5, 4), glow=gl_c)
    E1 = [(W1('SON'), 1252), (C1('15 GOTAS'), 1412), (W1('A LA MAÑANA'), 1572)]
    E2 = [(W2('15 GOTAS A LA'), 1238), (C2('NOCHE'), 1381), (W2('DEBAJO DE LA LENGUA'), 1524)]
    print('v13d tamaños cartel1', s_blanco, s_cifra, 'cartel2', s_w2, s_c2, 'anchos E2', [l.width - 160 for l, _ in E2])
    sub = Sub([('Y SE TOMA', 7.28, 7.92), ('MUY FÁCIL', 7.92, 8.50)],
              lambda t: mk(t, fnt(BEBAS, s_sub), BLANCO, shadow=(8, .5, 3), glow=gl_b), 540, 1197, s0, fade=5)
    a1, b1 = f_(8.50, s0), f_(10.04, s0)
    a2 = f_(10.04, s0)
    cut = f_(13.10, s0)                                  # ref: el cartel sale en el corte y el sub arranca 1 cuadro después (10,70 / 10,733 / 10,767)
    ZS = 1.25
    yy = np.arange(H, dtype=np.float32)
    grad = (0.55 * np.clip((yy - 1245) / (1860 - 1245), 0, 1))[:, None, None]      # sombreado de piso del cartel 2 (medido en la ref: 0 -> 55 %)
    # sub posterior: palabra / cuadros de fundido / cuadros de la palabra del crudo (offset de la ref: PARA +1, QUE 0, CADA -2, PUBLICACIÓN -2)
    f_post = fnt(BEBAS, s_post)
    l1 = [('Y', 13.10, 1, 5), ('NO,', 13.26, 0, 3), ('NO', 13.38, -2, 4), ('ES', 13.54, -2, 4)]
    sp = f_post.getlength(' ')
    tot = sum(f_post.getlength(w) for w, *_ in l1) + sp * (len(l1) - 1)
    x, PW = 540 - tot / 2, []
    for w, t, off, nf in l1:
        lw = f_post.getlength(w)
        PW.append((mk(w, f_post, BLANCO, shadow=(8, .5, 3), glow=gl_b), x + lw / 2, 1170, f_(t, s0) + off, nf, 0, 0.0))
        x += lw + sp
    PW.append((mk('MÁGICO', f_post, BLANCO, shadow=(8, .5, 3), glow=gl_b), 540, 1286, f_(13.80, s0) - 2, 8, 13, .25))

    def pf(n, fr):
        if n >= cut:
            fr = zoom(fr, ZS)
        if a1 <= n < b1:
            for lay, y in E1:
                place(fr, lay, 540, y)
        elif a2 <= n < cut:
            fr = (fr.astype(np.float32) * (1 - grad)).astype(np.uint8)
            for lay, y in E2:
                place(fr, lay, 540, y)
        elif n < a1:
            sub.draw(fr, n)
        for lay, cx, y, f0, nf, rise, a_ini in PW:
            if n >= f0:
                k = n - f0
                al = min(1.0, a_ini + (1 - a_ini) * (k / (nf - 1.0 if nf > 1 else 1)))
                place(fr, lay, cx, y, alpha=al, dy=rise * (1 - ease(k / (nf + 1.0))))
        return fr
    seg = renderizar('v13d_CIFRA-CORAL', CLIP_D, s0, dur, pf)
    par('v13d_CIFRA-CORAL', 'CIFRA coral 15 GOTAS + NOCHE', 'v13', 6.4, 13.5, '15', 8.58 - s0)
    return seg


# ---------------------------------------------------------------- v01-x  NO x4 (aperturas MEDIDAS: «MUY» x3 de v01 a 30 fps)
def v01x():
    src = FO + 'FOUNDER-H39-FIN-DE-ANIO/ad10/01.mp4'
    s0, dur = 3.6, 5.8
    mkS = lambda t: mk(t, fnt(INTER, 60, [14, 600]), BLANCO, shadow=(7, .35, 2))
    chin = 980
    pal = [('se va', 3.46, 3.82), ('con vos', 3.82, 4.34), ('vos', 4.34, 4.60), ('descansar', 4.96, 5.54), ('te', 5.70, 6.00), ('dormir', 6.00, 6.56),
           ('disfrutar', 7.30, 7.78), ('escuchar', 8.14, 8.56), ('una', 8.56, 8.78), ('conversación', 8.78, 9.40)]
    sub = Sub(pal, mkS, 540, chin + 270, s0, fade=0)
    CAP = 230                                   # mayúscula máx. que deja 4 «NO» sin chocar entre sí ni con la cara (medido abajo)
    s_num = int(round(CAP / 0.727))
    num = mk('NO', fnt(INTER, s_num, [14, 800]), BLANCO, shadow=(10, .4, 4))
    nw, nh = num.width - 160, num.height - 160
    huecos = [(800, 170), (260, 255), (800, 1430), (260, 1730)]      # arriba-der, arriba-izq (escalonado), abajo-der, abajo-izq
    cara = (250, 390, 790, 970)                                      # pelo-mentón x 280-760 / y 420-940, +20 px de aire
    boxes = [(x - nw / 2, y - nh / 2, x + nw / 2, y + nh / 2) for x, y in huecos]
    for i, b in enumerate(boxes):
        assert b[0] >= 10 and b[2] <= 1070 and b[1] >= 10 and b[3] <= 1910, ('borde', i, b)
        assert b[2] <= cara[0] or b[0] >= cara[2] or b[3] <= cara[1] or b[1] >= cara[3], ('cara', i, b)
        for j in range(i):
            c = boxes[j]
            assert b[2] <= c[0] or b[0] >= c[2] or b[3] <= c[1] or b[1] >= c[3], ('choca', i, j)
    print('v01x «NO» ink %dx%d (cap %d) cajas:' % (nw, nh, CAP), [tuple(round(v) for v in b) for b in boxes])
    ts = [4.60, 5.54, 6.56, 7.78]
    ev = [(f_(t, s0) - 1, h) for t, h in zip(ts, huecos)]            # ref: «MUY» cae 1 cuadro ANTES de su palabra (36,03 vs 36,08 · 36,47 vs 36,50)
    f_end = f_(7.94, s0) + 1                                         # ref: salen juntos 1 cuadro después de que empieza la palabra siguiente (36,77 vs 36,74)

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
    for k, fn in {'v10c': v10c, 'v13d': v13d, 'v01x': v01x}.items():
        if 'todo' in q or k in q:
            print(k, 'render s:', fn())
