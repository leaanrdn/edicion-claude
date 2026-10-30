# -*- coding: utf-8 -*-
"""fab_recetas_a.py — recetas de MUESTRAS FABRICADAS (29-10): las PRIORITARIAS (P) y la parte A (refs v17-v20).
Cada receta dibuja un cuadro (c.img) en el tiempo de PIEZA c.t; los tiempos salen de las palabras de su base."""
from fab_motor import *  # noqa: F401,F403

BLANCO = (255, 255, 255)
AMARILLO_V17 = hexrgb('#F9D804')
CIAN_SEL = hexrgb('#1FB5FF')
ROSA_SEL = hexrgb('#FF4FA3')


# ═════════════════════════ PRIORITARIAS (Leandro 29-10 18:2x) ═════════════════════════
@receta('EVENTUAL-APILADO', 'EVENTUAL APILADO + SUB A LA VEZ',
        'el sub normal arriba y, pegada debajo, la palabra clave en serif amarilla que sube (2 veces, 1,3-1,4 s)',
        'choque (2 lecturas a la vez)', 'ad6', 0.0, 7.0, parte='P', ref='v17 CLAVE SERIF',
        sfx=[('pop!.WAV', 0.87, 0.45), ('pop!.WAV', 4.70, 0.45)])
def r_eventual_apilado(c):
    sub_casa(c)
    sub_base = c.B['sub_top'] + alto_mayus(SUB_ALIAS, SUB_PX)
    for pal, a, b in (('5000', 0.87, 2.20), ('silencio', 4.70, 6.10)):
        if a <= c.t < b:
            s = texto(pal, 'dmserif', 108, AMARILLO_V17)
            top = sub_base + 18
            cy = top + (s.ink[3] - s.ink[1]) / 2
            x = ease_out(rampa(c.t, a, 0.23))
            op = min(1.0, rampa(c.t, a, 0.12)) * envolvente(c.t, a, b, 0.0, 0.13)
            # 'fuerte': con la «nube» la serif amarilla medía 3,1:1 sobre la remera (18:54) → sombreado fuerte, sin caja
            poner_texto(c, s, 540, cy + 63 * (1 - x), op=op, sombra='fuerte', medir='clave')


DOS_PESOS = [  # unidad de 2 renglones: (desde, hasta, (renglón chico, t), (renglón grande = el de la clave, t))
    (0.00, 1.84, ('HAY MÁS DE', 0.00), ('5000 PERSONAS', 0.90)),
    (1.84, 3.12, ('EN ARGENTINA', 1.84), ('CON TINNITUS', 2.44)),
    (3.12, 4.08, ('QUE ESTÁN', 3.12), ('VOLVIENDO', 3.50)),
    (4.08, 5.27, ('A ESCUCHAR', 4.08), ('EL SILENCIO', 4.62)),
    (5.27, 7.00, ('Y MUCHAS', 5.27), ('PASARON LOS 50', 5.96)),
]


@receta('SUB-DOS-PESOS', 'SUB DE DOS TAMAÑOS (DOS PESOS)',
        'sub en 2 renglones: el de la palabra clave ×1,4; cada renglón entra con fundido + desenfoque de 4 cuadros',
        'nuevo', 'ad6', 0.0, 7.0, parte='P', ref='v21 SUB DOS PESOS + v17 SUB DESENFOQUE')
def r_sub_dos_pesos(c):
    chico, grande = ('mont-semi', 46), ('mont-black', 64)
    base1 = c.B['sub_top'] + alto_mayus(*chico)
    base2 = base1 + 16 + alto_mayus(*grande)
    for a, b, (t1, ta), (t2, tb) in DOS_PESOS:
        if a <= c.t < b:
            for txt, tt, (al, px), by in ((t1, ta, chico, base1), (t2, tb, grande, base2)):
                if c.t >= tt:
                    op, bl = entrada_desenfoque(c.t, tt)
                    s = texto(txt, al, px, BLANCO)
                    poner_texto(c, s, 540, cy_de_base(s, by), op=op, blur=bl, medir='sub')


CLAVES_AD6 = {'5000 PERSONAS': '5000', 'EN ARGENTINA': 'ARGENTINA', 'CON TINNITUS': 'TINNITUS',
              'EL SILENCIO': 'SILENCIO', 'PASARON LOS 50': '50'}


@receta('SUB-KEYWORD', 'SUB CON PALABRA CLAVE ×1,8',
        'sub de un renglón: la palabra clave ×1,8 en la misma línea de base (en seco); la frase entra con fundido + desenfoque',
        'nuevo', 'ad6', 0.0, 7.0, parte='P', ref='v22 SUB KEYWORD + v17 SUB DESENFOQUE')
def r_sub_keyword(c):
    chico, grande = ('mont-semi', 46), ('mont-black', 83)
    base_y = c.B['sub_top'] + alto_mayus(*grande)
    f = frase_en(c.base_id, c.t)
    if not f:
        return
    a, b, txt = f
    clave = CLAVES_AD6.get(txt)
    items = [(w, *(grande if w == clave else chico), BLANCO) for w in txt.split()]
    op, bl = entrada_desenfoque(c.t, a)
    fila(c, items, 540, base_y, gap=16, op=op, blur=bl, sombra='fuerte', medir='sub')  # «nube» = 2,7:1 en «A» (46 px)


@receta('SUB-DESENFOQUE', 'SUB DE UN TAMAÑO + ENTRADA CON DESENFOQUE',
        'el sub de siempre (un tamaño); cada frase entra con fundido + desenfoque de 4 cuadros (para comparar)',
        'parecido', 'ad6', 0.0, 7.0, parte='P', ref='v17 SUB DESENFOQUE')
def r_sub_desenfoque(c):
    sub_casa(c, entrada='desenfoque')


def _eventual_lineas(c, lineas, cx=540, gap=44, top=None):
    """lineas = [(t_aparece, [(palabra, alias, px)])]; entra cada renglón con pop corto. Devuelve cajas por renglón."""
    top = c.B['sub_top'] if top is None else top
    out = []
    y = top
    for tt, palabras in lineas:
        al, px = palabras[0][1], palabras[0][2]
        base_y = y + alto_mayus(al, px)
        if c.t >= tt:
            k = rampa(c.t, tt, 5 / FPS)
            op = clamp01(k * 1.5)
            items = [(p, a, x, BLANCO) for p, a, x in palabras]
            cajas = fila(c, items, cx, base_y, op=op, sombra='fuerte', medir='eventual')  # «nube» = 2,8:1
            out.append(cajas)
        else:
            out.append(None)
        y = base_y + gap
    return out


@receta('CAJA-SELECCION', 'CAJA DE SELECCIÓN SOBRE LA PALABRA CLAVE',
        'texto eventual con un marco fino de selección (manijas en las esquinas, sin relleno) alrededor de la clave',
        'nuevo', 'ad3', 0.0, 6.0, parte='P', ref='v18 / v19',
        sfx=[('pop!.WAV', 0.82, 0.30), ('Computer Mouse Click.WAV', 1.08, 0.9), ('Computer Mouse Click.WAV', 1.62, 0.9),
             ('pop!.WAV', 3.88, 0.30), ('Computer Mouse Click.WAV', 4.28, 0.9)])
def r_caja_seleccion(c):
    E1, E2 = (0.82, 2.86), (3.88, 5.30)
    sub_casa(c, quitar=(E1, E2))
    if E1[0] <= c.t < E1[1]:
        r = _eventual_lineas(c, [(0.82, [('el', 'inter-black', 100), ('silencio', 'inter-black', 100)]),
                                 (1.50, [(w, 'inter-black', 72) for w in 'es lo peor del día'.split()])])
        if r[0] and c.t >= 1.08:
            k = rampa(c.t, 1.08, 3 / FPS)
            marco_seleccion(c, r[0][1], CIAN_SEL, op=clamp01(k * 2), escala=1.05 - 0.05 * ease_out(k))
        if r[1] and c.t >= 1.62:
            k = rampa(c.t, 1.62, 3 / FPS)
            marco_seleccion(c, union(*r[1][1:]), ROSA_SEL, op=clamp01(k * 2), escala=1.05 - 0.05 * ease_out(k))
    elif E2[0] <= c.t < E2[1]:
        r = _eventual_lineas(c, [(3.88, [(w, 'inter-black', 88) for w in ('suena', 'el', 'pitido')]),
                                 (4.54, [(w, 'inter-black', 72) for w in ('en', 'el', 'oído')])])
        if r[0] and c.t >= 4.28:
            k = rampa(c.t, 4.28, 3 / FPS)
            marco_seleccion(c, r[0][2], CIAN_SEL, op=clamp01(k * 2), escala=1.05 - 0.05 * ease_out(k))


# La 2 REHECHA (Leandro 29-10 19:0x: «entendiste mal… eventualmente aparece el segundo renglón (no aparece siempre);
# es parte de los subtítulos, no repite palabras del primer renglón»). EVENTUAL-APILADO repetía la clave del sub.
# v17: el sub de 1 renglón QUEDA y debajo entra lo que sigue de la frase («estás comiendo» / «proteína»), serif amarilla
# ×1,7, ≈ 5 px de aire, sube 63 px easeOutQuad 7 c + fundido en S 5 c, −1 c; sale por CORTE con la frase siguiente.
# v19: el sub crece hacia abajo con SU letra, más grande (×1,1-1,7), zoom-blur 6-9 c, centrado con 2 renglones.
# v20: no lo tiene (sub de 1 palabra; sus eventuales van ARRIBA de la cabeza).
SEGUNDO_RENGLON = [  # (entra con la palabra, hasta la frase siguiente, 1.er renglón que QUEDA, 2.º renglón = lo que sigue)
    (0.90, 1.84, 'HAY MÁS DE', '5000 personas'),
    (4.62, 5.27, 'A ESCUCHAR', 'el silencio'),
]
# 29-10 20:5x (HERRAMIENTA, «ya te dije. dame muestra.»): A = RÉPLICA de v17 CAPA POR CAPA (regla 23-10 «muestra de una
# ref = réplica de todo el tramo, no adaptada a la casa»: el sub de v17 también) · B = el mismo recurso CON NUESTRO SUB
# (el 2.º renglón con la letra, el tamaño y la sombra del sub: parte del sub, no un texto aparte). Se quitó la de v19
# (zoom-blur ×1,4): es la FÓRMULA eventual de v19, otro recurso.
V17_SUB = ('inter-semi', 67)            # v17: grotesca semibold, mayúscula ≈ 48-50 px (Inter SemiBold 67 → 49)
V17_BLANCO = hexrgb('#FFFBF8')
V17_CLAVE = ('dmserif', 120)            # v17: serif display amarilla, mayúscula ≈ 80 px (sub : clave ≈ 0,6 : 1)


def _v17(txt):
    """La frase como la escribe v17: minúscula, mayúscula sólo al empezar la oración (y en nombres propios)."""
    t = txt.lower()
    for a, b in (('hay ', 'Hay '), ('argentina', 'Argentina')):
        t = t.replace(a, b)
    return t


@receta('SUB-2DO-RENGLON', 'SUB CON 2.º RENGLÓN EVENTUAL',
        'el sub va en 1 renglón y SÓLO A VECES le aparece debajo un 2.º renglón con lo que SIGUE de la frase (no '
        'repite palabras del 1.º; siempre dice algo); A = réplica de v17 entera (sub en el pecho + serif amarilla que '
        'sube) · B = con nuestro sub (el 2.º renglón con la misma letra del sub)',
        'nuevo', 'ad6', 0.0, 7.0, parte='P', ref='v17 (sub + CLAVE serif = continuación de la frase)',
        variantes=[('A', 'como la ref v17'), ('B', 'con nuestro sub')])
def r_sub_2do_renglon(c):
    if c.var == 'A':                                      # sub de v17: pecho (mayúscula a 180 px del mentón), CORTE
        al, px = V17_SUB
        base1 = c.B['menton'] + 180 + alto_mayus(al, px)

        def renglon1(txt):
            s = texto(_v17(txt), al, px, V17_BLANCO, tracking=-1.5)        # interletra apretada, como v17
            # 'fuerte': con la «nube» medía 3,79:1 (< 4,5, minúscula) sobre el pecho de ad6 (render 29-10 20:5x)
            poner_texto(c, s, 540, cy_de_base(s, base1), sombra='fuerte', medir='sub')
    else:                                                 # nuestro sub: mont-xb 64 MAYÚS, pegado (cuello + 32), CORTE
        base1 = c.B['sub_top'] + alto_mayus(SUB_ALIAS, SUB_PX)

        def renglon1(txt):
            sub_casa(c, txt=txt)
    for a, b, r1, r2 in SEGUNDO_RENGLON:
        a0 = a - 1 / FPS                                  # v17: de −5 a 0 c contra la palabra → 1 cuadro antes
        if not (a0 <= c.t < b):
            continue
        renglon1(r1)                                      # el 1.er renglón QUEDA (no pasa a la frase nueva)
        if c.var == 'A':                                  # v17: serif amarilla, ≈ 95 px de centro a centro, sube 63 px
            s = texto(r2, *V17_CLAVE, AMARILLO_V17)       # easeOutQuad en 7 c + fundido en S de 5 c; sale por CORTE
            u = rampa(c.t, a0, 7 / FPS)
            by = base1 + 30 + alto_mayus(*V17_CLAVE) + 63 * (1 - u) ** 2
            poner_texto(c, s, 540, cy_de_base(s, by), op=ease_io(rampa(c.t, a0, 5 / FPS)), sombra='fuerte',
                        medir='2do renglon')
        else:                                             # misma letra/tamaño/sombra del sub, SECO, interlineado 0,45
            s = texto(r2.upper(), SUB_ALIAS, SUB_PX)
            by = base1 + round(0.45 * alto_mayus(SUB_ALIAS, SUB_PX)) + alto_mayus(SUB_ALIAS, SUB_PX)
            poner_texto(c, s, 540, cy_de_base(s, by), sombra='nube', medir='2do renglon')
        return
    f = frase_en(c.base_id, c.t)
    if f:
        renglon1(f[2])


# ═════════════════════════ PARTE A (refs v17-v20, `analisis/refs-carteles-2026-10-29/_PAR-v17-v20.md`) ═════════════
P_H67 = DL / 'FOUNDER' / 'FOUNDER-H67-R2-AUDIO-SILENCIO'
COMENT = COMENTARIOS / '_sin_fondo'
BANCO_INSOMNIO = (DL / 'BANCO CLIPS MENTRA LABS' / 'insomnio' / 'ugc'
                  / 'adulto-mayor__Man_unable_to_sleep_in_202607142006.mp4')
RISER_LARGO = DL / 'MUESTRAS-RECURSOS' / 'REC-RISER-largo.mp4'      # pico RMS en 2,209 s
PELO = {'ad6': 496, 'ad5': 498, 'ad3': 480, 'ad1': 470}             # tope del pelo (matte; ad1 sin matte)

CIAN_V18, CREMA_V18 = hexrgb('#C5F3FE'), hexrgb('#FDF1C4')
ROJO_TACHADO, GRIS_TACHADO = hexrgb('#E5322D'), hexrgb('#8C8986')    # gris más claro que el #73706D de la ref
AZUL_SEL, NAVY, TEAL = hexrgb('#5585B9'), hexrgb('#0F1B33'), hexrgb('#4FD1C5')
ROJO_CAB, GRIS_UI = hexrgb('#FF5A5F'), hexrgb('#9AA6BF')
CREMA_FUNDA, TOSTADO, ROJO_DETRAS, CIAN_V = hexrgb('#EFE6D2'), hexrgb('#8A5A2B'), hexrgb('#E0302A'), hexrgb('#5CE1E6')


def br(ad, nombre):
    return P_H67 / ad / 'broll' / f'h67-r2-{ad}-{nombre}.mp4'


def arriba(c):
    """Centro del hueco de ARRIBA (y = 0 ↔ pelo): donde va un texto/insert arriba de la cabeza."""
    return PELO[c.base_id] / 2


def base_sub(c, al, px, top=None):
    """Línea de base de un renglón cuyo tope de mayúscula va donde va el sub (cuello + 32)."""
    return (c.B['sub_top'] if top is None else top) + alto_mayus(al, px)


@receta('EMOJI-3D', 'EMOJI 3D DENTRO DE LA PALABRA',
        'texto eventual donde un emoji 3D hace de letra («SILENCI🤫») y una campana se hamaca al lado de «PITIDO»',
        'nuevo', 'ad5', 3.0, 3.4, ref='v17/v18 EMOJI 3D',
        sfx=[('pop!.WAV', 4.06, 0.4), ('Bell 2.WAV', 4.90, 0.35)])
def r_emoji_3d(c):
    E1, E2 = (3.80, 4.42), (4.86, 5.91)
    sub_casa(c, quitar=(E1, E2))
    if E1[0] <= c.t < E1[1]:
        b1 = base_sub(c, 'inter-black', 56)
        s1 = texto('EL', 'inter-black', 56)
        poner_texto(c, s1, 540, cy_de_base(s1, b1), op=rampa(c.t, E1[0], 3 / FPS), sombra='fuerte',
                    medir='eventual')
        if c.t >= 3.96:
            s2 = texto('SILENCI', 'inter-black', 124)
            hm = alto_mayus('inter-black', 124)
            b2 = b1 + 24 + hm
            em, gap = int(hm * 1.32), 6
            x0 = 540 - (ancho_tinta(s2) + gap + em) / 2
            poner_texto(c, s2, x0 + ancho_tinta(s2) / 2, cy_de_base(s2, b2), op=rampa(c.t, 3.96, 3 / FPS),
                        sombra='fuerte', medir='eventual')
            if c.t >= 4.06:
                poner_sprite(c, emoji('silencio', em), x0 + ancho_tinta(s2) + gap + em / 2, b2 - hm / 2,
                             escala=pop(c.t, 4.06, 0.24, 1.18), sombra='nube')
    elif E2[0] <= c.t < E2[1]:
        s = texto('PITIDO', 'inter-black', 130)
        hm = alto_mayus('inter-black', 130)
        b = base_sub(c, 'inter-black', 130)
        em, gap = int(hm * 1.3), 16
        x0 = 540 - (ancho_tinta(s) + gap + em) / 2
        poner_texto(c, s, x0 + ancho_tinta(s) / 2, cy_de_base(s, b), escala=pop(c.t, E2[0], 0.22, 1.12, 0.6),
                    sombra='fuerte', medir='eventual')
        if c.t >= 4.90:
            dt = c.t - 4.90
            rot = -12 + 18 * math.sin(2 * math.pi * 2.4 * dt) * math.exp(-1.6 * dt)
            poner_sprite(c, emoji('campana', em), x0 + ancho_tinta(s) + gap + em / 2, b - hm / 2, rot=rot,
                         escala=pop(c.t, 4.90, 0.2, 1.15, 0.5), sombra='nube')
        if c.t >= 5.24:
            s3 = texto('EN EL OÍDO', 'inter-black', 56)
            b3 = b + 26 + alto_mayus('inter-black', 56)
            poner_texto(c, s3, 540, cy_de_base(s3, b3), op=rampa(c.t, 5.24, 3 / FPS), sombra='fuerte',
                        medir='eventual')


FUENTES_SILENCIO = [('fraunces', 150, CIAN_V, {'wght': 900, 'opsz': 144}), ('anton', 170, BLANCO, None),
                    ('pacifico', 120, AMARILLO_V17, None), ('dmserif', 156, BLANCO, None)]


@receta('FUENTE-QUE-CAMBIA', 'PALABRA QUE CAMBIA DE LETRA',
        'texto eventual: «silencio» cambia de letra y de color 4 veces seguidas (cada 6 cuadros) y queda en serif; '
        'zoom suave a la cara', 'nuevo', 'ad6', 2.9, 3.1, ref='v18 FUENTE QUE CAMBIA',
        sfx=[('click2.WAV', 4.62 + i * 6 / FPS, 0.35) for i in range(4)])
def r_fuente_que_cambia(c):
    z = 1 + 0.23 * ease_out(rampa(c.t, 4.62, 0.14))
    zoom(c, z, 515, 800)
    top = tras_zoom(c.B['cuello'], z) + 32
    E = (3.50, 5.50)
    sub_casa(c, top=top, quitar=(E,))
    if not (E[0] <= c.t < E[1]):
        return
    pal = [('volviendo', 3.50), ('a', 4.08), ('escuchar', 4.30), ('el', 4.62)]
    b1 = top + alto_mayus('inter-semi', 46)
    fila(c, [(w, 'inter-semi', 46, BLANCO) for w, _ in pal], 540, b1,
         ops=[rampa(c.t, tt, 3 / FPS) for _, tt in pal], sombra='fuerte', medir='eventual')
    if c.t >= 4.62:
        al, px, col, var = FUENTES_SILENCIO[min(3, cuadros_desde(c.t, 4.62) // 6)]
        s = texto('silencio', al, px, col, var=var)
        poner_texto(c, s, 540, cy_de_base(s, b1 + 30 + alto_mayus('dmserif', 156)), sombra='fuerte',
                    medir='eventual')


def _ibeam(c, x, cy, alto, op=1.0):
    """Cursor de texto «I» oscuro con borde blanco, centrado en x."""
    y0, y1 = cy - alto / 2, cy + alto / 2
    for w, h, col, yy in ((10, alto, BLANCO, y0), (40, 10, BLANCO, y0), (40, 10, BLANCO, y1 - 10),
                          (4, alto - 4, (25, 25, 35), y0 + 2), (34, 4, (25, 25, 35), y0 + 3),
                          (34, 4, (25, 25, 35), y1 - 7)):
        pegar(c.img, caja(w, h, 2, col), x - w / 2, yy, op)


@receta('SELECCION-ARRASTRADA', 'TEXTO QUE SE SELECCIONA ARRASTRANDO',
        'arriba de la cabeza «SILENCIO» aparece apagado y un cursor lo selecciona de izquierda a derecha '
        '(resaltado azul, como en un editor de texto)', 'nuevo', 'ad6', 3.9, 2.0, ref='v18/v20 SELECCIÓN',
        sfx=[('Computer Mouse Click.WAV', 4.74, 0.9), ('Computer Mouse Click.WAV', 5.29, 0.9)])
def r_seleccion_arrastrada(c):
    E = (4.62, 5.60)
    sub_casa(c, quitar=(E,))
    if not (E[0] <= c.t < E[1]):
        return
    s = texto('SILENCIO', 'inter-black', 100 * 630 / ancho_tinta(texto('SILENCIO', 'inter-black', 100)))
    ix0, iy0, ix1, iy1 = s.ink
    w, h = ix1 - ix0, iy1 - iy0
    cy, X0, pad = arriba(c), 540 - w / 2, 18
    op = rampa(c.t, E[0], 4 / FPS) * envolvente(c.t, E[0], E[1], 0, 0.12)
    poner_texto(c, s, 540, cy, op=0.35 * op, sombra='suave')                 # «sin seleccionar»
    k = ease_io(rampa(c.t, 4.76, 0.51))
    if k > 0:
        bw = max(2.0, (w + 2 * pad) * k)
        pegar(c.img, caja(bw, h + 2 * pad + 8, 6, AZUL_SEL, alfa=0.8), X0 - pad, cy - h / 2 - pad - 4, op)
        if k < 1:                                                           # lo seleccionado, en blanco
            pegar(c.img, recortar(s, 0, ix0 - pad + bw), 540 - (ix0 + ix1) / 2, cy - (iy0 + iy1) / 2, op)
        else:
            poner_texto(c, s, 540, cy, op=op, sombra=None, medir='seleccion')
    if 4.70 <= c.t < 5.45:
        _ibeam(c, X0 - pad + (w + 2 * pad) * k, cy, h + 2 * pad + 30, op)


ALREDEDOR = [('5000', 132, AMARILLO_V17, 300, 360, -6, 0.90), ('PERSONAS', 60, BLANCO, 770, 430, 5, 1.32),
             ('ARGENTINA', 76, BLANCO, 935, 800, -90, 1.96), ('TINNITUS', 76, BLANCO, 150, 820, 90, 2.72)]


@receta('PALABRAS-ALREDEDOR', 'PALABRAS CLAVE ALREDEDOR DE LA CABEZA',
        'las palabras clave aparecen una por una alrededor de la cabeza (arriba y a los costados, algunas giradas) '
        'cuando se dicen', 'nuevo', 'ad6', 0.2, 3.2, ref='v19/v20 PALABRAS ALREDEDOR',
        sfx=[('pop!.WAV', a[-1], 0.35) for a in ALREDEDOR])
def r_palabras_alrededor(c):
    E = (0.90, 3.20)
    sub_casa(c, quitar=(E,))
    if not (E[0] <= c.t < E[1]):
        return
    fo = envolvente(c.t, E[0], E[1], 0, 0.1)
    for txt, px, col, x, y, rot, tt in ALREDEDOR:
        if c.t >= tt:
            poner_texto(c, texto(txt, 'inter-black', px, col), x, y, op=fo, escala=pop(c.t, tt, 0.22, 1.1, 0.85),
                        rot=rot, sombra='fuerte', medir='palabras')


def _plancha():
    p = np.empty((H, W, 3), np.float32)
    p[:] = np.array(hexrgb('#2F7A57'), np.float32) / 255.0
    g = np.array(hexrgb('#7FC4A0'), np.float32) / 255.0
    for i, x in enumerate(range(27, W, 54)):
        e = 3 if i % 5 == 0 else 1
        p[:, x:x + e] = p[:, x:x + e] * 0.45 + g * 0.55
    for i, y in enumerate(range(15, H, 54)):
        e = 3 if i % 5 == 0 else 1
        p[y:y + e, :] = p[y:y + e, :] * 0.45 + g * 0.55
    return p


def _disco(r=290):
    yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32) + 0.5
    d = np.sqrt(xx ** 2 + yy ** 2)
    ang = np.arctan2(yy, xx)
    hue = ((ang / (2 * np.pi) * 2) % 1.0) * 179
    hsv = np.stack([hue, np.full_like(hue, 80), np.full_like(hue, 240)], -1).astype(np.uint8)
    irid = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB).astype(np.float32) / 255.0
    rgb = irid * 0.5 + (0.78 + 0.14 * np.cos(ang * 6))[..., None] * 0.5               # iridiscente + plateado
    rgb = rgb * (1 - 0.18 * ((d > 62) & (d < 70)))[..., None]                          # anillo interior
    a = (np.clip(r - d, 0, 1) * np.clip(d - 44, 0, 1)).astype(np.float32)            # borde y agujero
    return Spr(np.ascontiguousarray(rgb * a[..., None]), a)


@receta('PLACA-DISCO', 'PLACA: FUNDA DE DISCO',
        'un segundo de placa: sobre una plancha de corte verde entra una funda de disco que dice «silencio.» y '
        'el CD sale girando', 'nuevo', 'ad6', 4.0, 2.2, ref='v20 PLACA',
        sfx=[('Fast Whoosh 10.WAV', 4.48, 0.5), ('click.WAV', 4.70, 0.5)])
def r_placa_disco(c):
    P = (4.50, 5.50)
    sub_casa(c, quitar=(P,))
    if not (P[0] <= c.t < P[1]):
        return
    c.img = estatico('plancha', _plancha).copy()
    fy = 1046 + (H + 320 - 1046) * (1 - ease_out(rampa(c.t, P[0], 6 / FPS)))     # la funda entra desde abajo
    kd = ease_io(rampa(c.t, 4.66, 0.30))
    poner_sprite(c, estatico('disco', _disco), 420 + 330 * kd, fy, rot=-(c.t - P[0]) * 220)
    poner_sprite(c, caja(600, 612, 6, CREMA_FUNDA), 420, fy, sombra='fuerte')
    poner_texto(c, texto('silencio.', 'dmserif', 112, TOSTADO), 420, fy + 150, sombra=None, medir='funda')


FLASH_F = (0.45, 0.9, 1.0, 0.75, 0.5, 0.28, 0.12)


@receta('FLASH-RAYAS', 'DESTELLO CON RAYAS (tapa un zoom)',
        'un destello cálido con rayas diagonales, de 7 cuadros, tapa un zoom seco a la cara (es LUZ)',
        'choque (LUZ)', 'ad6', 0.5, 2.2, ref='v17 FLASH',
        sfx=[('Fast Whoosh 10.WAV', 1.22, 0.5), ('camera shutter.WAV', 1.32, 0.6)])
def r_flash_rayas(c):
    k = cuadros_desde(c.t, 1.32)
    z = 1.25 if k >= 1 else 1.0
    zoom(c, z, 515, 800)
    if 0 <= k < len(FLASH_F):
        rayas(c, FLASH_F[k], 120 * k)
        destello(c, 0.55 * FLASH_F[k])
    sub_casa(c, top=tras_zoom(c.B['cuello'], z) + 32)


def _onda_plana():
    rng = np.random.default_rng(3)
    return trazo([(x, 1.6 * rng.standard_normal()) for x in np.linspace(0, 824, 207)], 3, TEAL)


@receta('DEMO-TIMELINE', 'DEMO: EL AUDIO EN UN EDITOR',
        'se desenfoca el fondo y aparece un editor de audio con el audio del cliente: 10 segundos de onda plana '
        '(no se oye nada) y el cabezal rojo que avanza', 'nuevo', 'ad1', 2.2, 3.6, ref='v20 DEMO',
        sfx=[('click.WAV', 3.98, 0.5)])
def r_demo_timeline(c):
    E = (2.44, 5.61)
    sub_casa(c, quitar=(E,))
    if not (E[0] <= c.t < E[1]):
        return
    k = ease_out(rampa(c.t, E[0], 6 / FPS)) * envolvente(c.t, E[0], E[1], 0, 4 / FPS)
    desenfocar(c, 16 * k)
    oscurecer(c, 0.45 * k)
    X, Y, PW, PH = 80, 720, 920, 360
    pegar(c.img, caja(PW, PH, 28, NAVY, alfa=0.96), X, Y, k)
    s = texto('audio_cliente.m4a', 'inter-semi', 36, BLANCO)
    poner_texto(c, s, X + 48 + ancho_tinta(s) / 2, Y + 64, op=k, sombra=None, medir='panel')
    s = texto('0:10', 'inter-semi', 36, GRIS_UI)
    poner_texto(c, s, X + PW - 48 - ancho_tinta(s) / 2, Y + 64, op=k, sombra=None, medir='panel')
    x0, x1, yr = X + 48, X + PW - 48, Y + 128
    pegar(c.img, caja(x1 - x0, 2, 0, GRIS_UI), x0, yr, k)
    for i in range(11):
        xt = x0 + (x1 - x0) * i / 10
        hh = 16 if i % 5 == 0 else 8
        pegar(c.img, caja(2, hh, 0, GRIS_UI), xt - 1, yr - hh, k)
        if i % 5 == 0:
            st = texto(f'0:{i:02d}', 'inter-reg', 26, GRIS_UI)
            wt = ancho_tinta(st)
            poner_texto(c, st, min(max(xt, x0 + wt / 2), x1 - wt / 2), yr + 30, op=k, sombra=None)
    pegar(c.img, caja(x1 - x0, 150, 14, (22, 34, 60)), x0, Y + 170, k)
    ond, ox, oy = estatico('onda_plana', _onda_plana)
    pegar(c.img, ond, x0 + ox, Y + 245 + oy, k)
    xp = x0 + min(x1 - x0, 14 * max(0, cuadros_desde(c.t, 3.98)))
    pegar(c.img, caja(4, 210, 2, ROJO_CAB), xp - 2, Y + 118, k)
    pegar(c.img, caja(20, 20, 10, ROJO_CAB), xp - 10, Y + 108, k)


@receta('PAR-DE-REELS', 'DOS VIDEOS CHICOS ARRIBA',
        'dos videítos verticales (como reels) aparecen arriba de la cabeza y cambian de clip a mitad de la frase',
        'nuevo', 'ad3', 2.7, 2.7, ref='v19 PAR DE REELS',
        brolls={'apaga': (br('ad3', 'sala-apaga'), 0.0, 230, 410), 'blanca': (br('ad3', 'sala-blanca'), 0.0, 230, 410),
                'hilo': (br('ad3', 'hilo-rojo'), 0.0, 230, 410), 'banco': (BANCO_INSOMNIO, 1.0, 230, 410)},
        sfx=[('pop!.WAV', 2.86, 0.35), ('click2.WAV', 4.28, 0.4)])
def r_par_de_reels(c):
    sub_casa(c)
    if not (2.86 <= c.t < 5.30):
        return
    esc = pop(c.t, 2.86, 0.24, 1.08, 0.6)
    op = clamp01(rampa(c.t, 2.86, 3 / FPS) * 1.5) * envolvente(c.t, 2.86, 5.30, 0, 4 / FPS)
    for nom, cx in zip(('apaga', 'blanca') if c.t < 4.28 else ('hilo', 'banco'), (405, 675)):
        poner_tarjeta_video(c, c.broll(nom), cx, arriba(c), radio=24, op=op, escala=esc, borde=4)


@receta('TARJETA-SOBRE-NEGRO', 'COMENTARIO SOBRE NEGRO',
        'corte a fondo negro con un comentario real en el centro y el sub pegado debajo; después vuelve la persona',
        'parecido', 'ad3', 2.8, 2.8, ref='v19 TARJETA SOBRE NEGRO', sfx=[('pop!.WAV', 3.36, 0.35)])
def r_tarjeta_sobre_negro(c):
    T = (3.36, 5.17)
    if not (T[0] <= c.t < T[1]):
        sub_casa(c)
        return
    c.img[:] = 0.0
    im = imagen(COMENT / 'Por qué el pitido empeora por la noche.png', ancho=872)
    poner_sprite(c, im, 540, 880, escala=pop(c.t, T[0], 0.24, 1.06, 0.85))
    sub_casa(c, top=880 + im.h / 2 + 48)


NEGRO_PAL = [('por', 7.526, 0), ('primera', 7.906, 0), ('vez', 8.146, 0), ('en', 8.426, 1), ('años', 8.846, 1)]


@receta('NEGRO-PROMESA', 'FRASE CLAVE SOBRE NEGRO',
        'corte a negro y la frase clave en letra serif blanca, palabra por palabra mientras se dice '
        '(«por primera vez / en años»)', 'nuevo', 'ad1', 6.6, 3.4, ref='v17 NEGRO')
def r_negro_promesa(c):
    T = (7.33, 9.33)
    if not (T[0] <= c.t < T[1]):
        sub_casa(c)
        return
    c.img[:] = 0.0
    hm = alto_mayus('dmserif', 104)
    for ren, base in ((0, 900), (1, 900 + hm + 40)):
        pals = [p for p in NEGRO_PAL if p[2] == ren]
        fila(c, [(w, 'dmserif', 104, BLANCO) for w, _, _ in pals], 540, base,
             ops=[rampa(c.t, tt, 3 / FPS) for _, tt, _ in pals], sombra=None, medir='negro')


@receta('VIÑETA-CTA', 'VIÑETA EN EL CTA',
        'en la frase final los bordes del cuadro se oscurecen de a poco y queda la cara en foco',
        'nuevo', 'ad3', 3.9, 2.1, ref='v1x VIÑETA')
def r_vineta_cta(c):
    vineta(c, 0.72 * ease_out(rampa(c.t, 5.30, 0.25)))
    sub_casa(c)


@receta('TACHADO-ROJO', 'PALABRA TACHADA EN ROJO',
        'texto eventual: «PITIDO» grande y, cuando dice «en el oído», una raya roja lo tacha y la palabra se apaga '
        'a gris', 'nuevo', 'ad1', 8.0, 3.2, ref='v18 TACHADO', sfx=[('Fast Whoosh 10.WAV', 10.42, 0.45)])
def r_tachado_rojo(c):
    E = (9.33, 11.2)
    sub_casa(c, quitar=(E,))
    if c.t < E[0]:
        return
    h1, h2 = alto_mayus('mont-xb', 64), alto_mayus('mont-black', 120)
    b1 = c.B['sub_top'] + h1
    b2 = b1 + 26 + h2
    b3 = b2 + 30 + h1
    s1 = texto('NO ESCUCHABA EL', 'mont-xb', 64)
    poner_texto(c, s1, 540, cy_de_base(s1, b1), op=rampa(c.t, E[0], 3 / FPS), sombra='fuerte', medir='eventual')
    if c.t >= 10.086:
        k = rampa(c.t, 10.486, 8 / FPS)
        col = tuple(int(round(BLANCO[i] + (GRIS_TACHADO[i] - BLANCO[i]) * k)) for i in range(3))
        s2 = texto('PITIDO', 'mont-black', 120, col)
        cj = poner_texto(c, s2, 540, cy_de_base(s2, b2), escala=pop(c.t, 10.086, 0.2, 1.1, 0.7), sombra='fuerte',
                         medir='eventual' if k == 0 else ('tachado' if k >= 1 else None))
        if k > 0 and cj:
            x0, y0, x1, y1 = cj
            pegar(c.img, caja(max(2.0, (x1 - x0 + 24) * ease_out(k)), 14, 7, ROJO_TACHADO), x0 - 12,
                  (y0 + y1) / 2 - 7)
    if c.t >= 10.486:
        s3 = texto('EN EL OÍDO', 'mont-xb', 64)
        poner_texto(c, s3, 540, cy_de_base(s3, b3), op=rampa(c.t, 10.486, 3 / FPS), sombra='fuerte',
                    medir='eventual')


def _peso_broll(t, a=6.206, b=7.526, n=4):
    """Peso del b-roll (0..1) con fundido de n cuadros CENTRADO en cada corte."""
    k1, k2 = cuadros_desde(t, a - (n // 2) / FPS), cuadros_desde(t, b - (n // 2) / FPS)
    if k1 < 0 or k2 >= n:
        return 0.0
    if k1 < n:
        return (k1 + 1) / (n + 1)
    if k2 >= 0:
        return 1 - (k2 + 1) / (n + 1)
    return 1.0


@receta('DESENFOQUE-CRUZADO', 'B-ROLL QUE ENTRA Y SALE DESENFOCADO',
        'el b-roll entra y sale con un fundido desenfocado de 4 cuadros en vez de un corte seco',
        'nuevo', 'ad1', 5.6, 2.4, ref='v17 FUNDIDO BORROSO',
        brolls={'almohada': (br('ad1', 'oreja-almohada'), 0.0, W, H)})
def r_desenfoque_cruzado(c):
    w = _peso_broll(c.t)
    if w > 0:
        fr = c.broll('almohada').astype(np.float32) * (1.0 / 255.0)
        if w < 1:
            sg = 14 * math.sin(math.pi * w)
            c.img = desenfocar_arr(c.img, sg) * (1 - w) + desenfocar_arr(fr, sg) * w
        else:
            c.img = fr
    sub_casa(c)


@receta('ICONO-POP', 'ÍCONO PLANO QUE SALTA',
        'una tarjetita blanca con un ícono plano de campana salta al costado de la cara cuando dice «pitido»',
        'nuevo', 'ad3', 3.0, 3.0, ref='v19 ÍCONO', sfx=[('pop!.WAV', 3.88, 0.4)])
def r_icono_pop(c):
    sub_casa(c)
    T = (3.88, 5.85)
    if not (T[0] <= c.t < T[1] + 0.12):
        return
    if c.t < T[1]:
        esc = pop(c.t, T[0], 0.28, 1.12, 0.4)
        rot = 10 * (1 - ease_out((c.t - T[0]) / 0.28))
        op = clamp01(rampa(c.t, T[0], 2 / FPS) * 1.5)
    else:
        k = rampa(c.t, T[1], 0.12)
        esc, rot, op = 1 - 0.3 * k, 0.0, 1 - k
    poner_sprite(c, caja(232, 188, 44, BLANCO), 930, 760, op=op, escala=esc, rot=rot, sombra='nube')
    poner_sprite(c, campana_plana(124), 930, 760, op=op, escala=esc, rot=rot)


def _diagonal(c, top, sobre, grandes, bajo, chica=('inter-bold', 52), gfont=('inter-black', 160), solape=6,
              gap=14, entrada='pop', ancho_max=860):
    """FÓRMULA EN DIAGONAL: la(s) grande(s) centradas; la chica de ARRIBA alineada al borde IZQUIERDO de la
    primera grande (un poco montada encima) y la de ABAJO al borde DERECHO de la última.
    sobre/bajo = (texto, t) · grandes = [(texto, t, color)] · entrada 'pop' o 'zoom' (×2 → 1 con desenfoque)."""
    ca, pa = chica
    ga, gp = gfont
    wmax = max(ancho_tinta(texto(g[0], ga, gp, g[2])) for g in grandes)
    if wmax > ancho_max:
        gp = int(gp * ancho_max / wmax)
    sg = [texto(g[0], ga, gp, g[2]) for g in grandes]
    x0g, x1g = 540 - ancho_tinta(sg[0]) / 2, 540 + ancho_tinta(sg[-1]) / 2
    b1 = top + alto_mayus(ca, pa)
    hg = alto_mayus(ga, gp)
    bgs, y = [], b1 - solape
    for i in range(len(grandes)):
        y += hg if i == 0 else gap + hg
        bgs.append(y)
    b3 = bgs[-1] + gap + alto_mayus(ca, pa)
    capas = [(g[0], g[1], g[2], ga, gp, bg, 'centro') for g, bg in zip(grandes, bgs)]
    capas += [(sobre[0], sobre[1], BLANCO, ca, pa, b1, 'izq'), (bajo[0], bajo[1], BLANCO, ca, pa, b3, 'der')]
    for txt, tt, col, al, px, base, alin in capas:
        if c.t < tt:
            continue
        s = texto(txt, al, px, col)
        w = ancho_tinta(s)
        cx = {'centro': 540, 'izq': x0g + w / 2, 'der': x1g - w / 2}[alin]
        cy = cy_de_base(s, base)
        if alin == 'centro' and entrada == 'zoom':
            k = rampa(c.t, tt, 7 / FPS)
            e = ease_out(k)
            poner_texto(c, s, cx, cy, op=clamp01(k * 2), escala=2 - e, blur=14 * (1 - e), blur_y=4 * (1 - k),
                        sombra='fuerte', medir='eventual')
        else:
            esc = pop(c.t, tt, 0.2, 1.08, 0.85) if entrada == 'pop' else 1.0
            poner_texto(c, s, cx, cy, op=clamp01(rampa(c.t, tt, 3 / FPS) * 1.5), escala=esc, sombra='fuerte',
                        medir='eventual')


@receta('FORMULA-COLOR', 'FÓRMULA EN DIAGONAL (COLOR)',
        'texto eventual en escalera: chico arriba a la izquierda, la palabra clave grande en color pastel al medio, '
        'chico abajo a la derecha', 'parecido', 'ad6', 0.2, 3.2, ref='v18 FÓRMULA',
        sfx=[('pop!.WAV', 0.90, 0.35), ('pop!.WAV', 1.96, 0.35)])
def r_formula_color(c):
    U = [((0.2, 1.84), ('HAY MÁS DE', 0.2), [('5000', 0.90, CIAN_V18)], ('PERSONAS', 1.32)),
         ((1.84, 3.12), ('EN', 1.84), [('ARGENTINA', 1.96, CREMA_V18)], ('CON TINNITUS', 2.44))]
    sub_casa(c, quitar=[u[0] for u in U])
    for (a, b), sobre, grandes, bajo in U:
        if a <= c.t < b:
            _diagonal(c, c.B['sub_top'], sobre, grandes, bajo)


@receta('FORMULA-BLANCA', 'FÓRMULA EN DIAGONAL (BLANCA)',
        'la misma escalera con la letra del sub, todo en blanco; las dos frases grandes llegan de golpe desde '
        'grandes y borrosas', 'parecido', 'ad3', 0.6, 2.4, ref='v18 FÓRMULA',
        sfx=[('Whoosh Large.WAV', 0.78, 0.25), ('Whoosh Large.WAV', 1.46, 0.25)])
def r_formula_blanca(c):
    E = (0.6, 2.86)
    sub_casa(c, quitar=(E,))
    if E[0] <= c.t < E[1]:
        _diagonal(c, c.B['sub_top'], ('SI PARA VOS', 0.6), [('EL SILENCIO', 0.82, BLANCO), ('ES LO PEOR', 1.50, BLANCO)],
                  ('DEL DÍA', 2.00), chica=('mont-xb', 46), gfont=('mont-black', 112), entrada='zoom')


@receta('COMILLAS-SERIF', 'FRASE ENTRE COMILLAS QUE SUBE',
        'arriba de la cabeza «“el silencio”» en serif itálica sube desde una ranura, con una etiqueta chica encima',
        'parecido', 'ad6', 3.6, 2.4, ref='v17/v18 COMILLAS', sfx=[('Fast Whoosh 10.WAV', 4.58, 0.4)])
def r_comillas_serif(c):
    E = (4.62, 5.45)
    sub_casa(c, quitar=(E,))
    if not (E[0] <= c.t < E[1]):
        return
    s = texto('“el silencio”', 'serif-it', 150, BLANCO)
    cy = arriba(c) + 30
    h = s.ink[3] - s.ink[1]
    k = ease_out(rampa(c.t, E[0], 6 / FPS))
    op = envolvente(c.t, E[0], E[1], 0, 0.1)
    poner_texto_banda(c, s, 540, cy, cy - h / 2 - 30, cy + h / 2 + 30, dy=(1 - k) * (h + 30), op=op,
                      sombra='fuerte', medir='comillas')
    et = texto('volviendo a escuchar', 'inter-semi', 38, BLANCO)
    poner_texto(c, et, 540, cy - h / 2 - 26 - (et.ink[3] - et.ink[1]) / 2,
                op=op * rampa(c.t, E[0] + 2 / FPS, 4 / FPS), sombra='fuerte', medir='etiqueta')


@receta('CTA-ENCIENDE', 'CTA QUE SE ENCIENDE',
        'en «escucha esto» el sub se va y arriba de la cabeza la frase se enciende: blanca con brillo y queda '
        'amarilla con un halo (sin luz en todo el cuadro)', 'parecido', 'ad3', 3.0, 3.0, ref='v1x CTA ENCIENDE',
        sfx=[('Ding.WAV', 5.30, 0.4)])
def r_cta_enciende(c):
    E = (5.30, 6.01)
    sub_casa(c, quitar=(E,))
    if c.t < E[0]:
        return
    k = cuadros_desde(c.t, E[0])
    col = BLANCO if k == 0 else (tuple((a + b) // 2 for a, b in zip(BLANCO, AMARILLO_V17)) if k == 1
                                 else AMARILLO_V17)
    esc = 1.35 - 0.35 * ease_out(rampa(c.t, E[0], 3 / FPS))
    s = texto('“ESCUCHA ESTO”', 'dmserif', 96, col)
    cy = arriba(c) + 10
    halo(c, s, 540, cy, AMARILLO_V17, op=(0.9, 0.7)[k] if k < 2 else 0.45, escala=esc)
    poner_texto(c, s, 540, cy, escala=esc, sombra='fuerte', medir='cta')


@receta('DETRAS-ANCHO', 'TÍTULO GIGANTE DETRÁS DE LA PERSONA',
        'una frase roja enorme, de lado a lado, aparece DETRÁS de la cabeza (la persona la tapa) y encima entra '
        '«“el silencio”» en serif', 'parecido', 'ad6', 3.2, 2.8, alfa=True, ref='v18 DETRÁS',
        sfx=[('Whoosh Large.WAV', 3.42, 0.3)])
def r_detras_ancho(c):
    E = (3.50, 5.45)
    sub_casa(c, quitar=(E,))
    if not (E[0] <= c.t < E[1]):
        return
    s = texto('VOLVER A OÍR', 'anton', 200 * 1000 / ancho_tinta(texto('VOLVER A OÍR', 'anton', 200)), ROJO_DETRAS)
    k = ease_out(rampa(c.t, E[0], 7 / FPS))
    base = PELO[c.base_id] + 43
    op = clamp01(k * 1.4) * envolvente(c.t, E[0], E[1], 0, 0.1)
    poner_texto(c, s, 540, cy_de_base(s, base + 70 * (1 - k)), op=op, sombra='fuerte', detras=True, medir='detras')
    if c.t >= 4.62:
        s2 = texto('“el silencio”', 'serif-it', 120, BLANCO)
        poner_texto(c, s2, 540, cy_de_base(s, base), op=op * rampa(c.t, 4.62, 3 / FPS),
                    escala=pop(c.t, 4.62, 0.2, 1.06, 0.9), sombra='fuerte', medir='comillas')


APERTURAS = [((3.96, 4.42), 'SILENCIO', 'sube con máscara'), ((4.86, 5.50), 'PITIDO', 'zoom con desenfoque'),
             ((6.14, 6.70), 'QUÉDATE', 'sube con fundido')]


@receta('APERTURAS', 'TRES ENTRADAS DE TEXTO',
        'la misma palabra grande entra de 3 maneras para comparar: 1) sube desde una ranura, 2) llega de golpe '
        'desde grande y borrosa, 3) sube con fundido', 'parecido', 'ad5', 3.3, 3.4, ref='v17-v20 APERTURAS',
        sfx=[('Fast Whoosh 10.WAV', 3.92, 0.35), ('Whoosh Large.WAV', 4.80, 0.3), ('pop!.WAV', 6.14, 0.3)])
def r_aperturas(c):
    sub_casa(c, quitar=[e[0] for e in APERTURAS])
    for i, ((a, b), pal, nom) in enumerate(APERTURAS):
        if not (a <= c.t < b):
            continue
        etiqueta_variante(c, str(i + 1), nom)
        s = texto(pal, 'inter-black', 130)
        cy = cy_de_base(s, base_sub(c, 'inter-black', 130))
        h = s.ink[3] - s.ink[1]
        if i == 0:
            k = ease_out(rampa(c.t, a, 6 / FPS))
            poner_texto_banda(c, s, 540, cy, cy - h / 2 - 12, cy + h / 2 + 12, dy=(1 - k) * (h + 12),
                              sombra='fuerte', medir='eventual')
        elif i == 1:
            k = rampa(c.t, a, 7 / FPS)
            e = ease_out(k)
            poner_texto(c, s, 540, cy, op=clamp01(k * 2), escala=2 - e, blur=14 * (1 - e), blur_y=4 * (1 - k),
                        sombra='fuerte', medir='eventual')
        else:
            k = ease_out(rampa(c.t, a, 6 / FPS))
            poner_texto(c, s, 540, cy + 40 * (1 - k), op=k, sombra='fuerte', medir='eventual')


@receta('TIPEO', 'TEXTO QUE SE TIPEA',
        'texto eventual que se escribe letra por letra con un cursor que parpadea («mayor de 55»), con sonido de '
        'teclado', 'parecido', 'ad5', 0.0, 2.6, ref='v19 TIPEO', sfx=[('typing1.WAV', 0.44, 0.5, None, 0.80)])
def r_tipeo(c):
    E = (0.44, 1.68)
    if c.t < E[0]:
        sub_casa(c, txt='SI SOS')
        return
    if c.t >= E[1]:
        sub_casa(c)
        return
    full, al, px = 'mayor de 55', 'inter-bold', 92
    kk = cuadros_desde(c.t, E[0])
    n = min(len(full), kk // 2 + 1)
    f = fuente(al, px)
    x_left = 540 - ancho_tinta(texto(full, al, px)) / 2
    org = x_left - f.getbbox(full, anchor='ls')[0]
    base = base_sub(c, al, px)
    s = texto(full[:n], al, px)
    poner_texto(c, s, x_left + ancho_tinta(s) / 2, cy_de_base(s, base), sombra='fuerte', medir='eventual')
    if n < len(full) or (kk // 8) % 2 == 0:
        hm = alto_mayus(al, px)
        poner_sprite(c, caja(7, hm + 30, 3, BLANCO), org + f.getlength(full[:n]) + 10, base - hm / 2, sombra='nube')


@receta('TRIO', 'TRES RENGLONES CON LETRA MEZCLADA',
        'texto eventual de 3 renglones que se apilan: el del medio en serif amarilla grande («lo peor»), los otros '
        'con la letra del sub', 'nuevo', 'ad3', 0.6, 2.4, ref='v17 TRÍO', sfx=[('pop!.WAV', 1.62, 0.3)])
def r_trio(c):
    E = (0.82, 2.86)
    sub_casa(c, quitar=(E,))
    if not (E[0] <= c.t < E[1]):
        return
    y = c.B['sub_top']
    for txt, al, px, col, tt, gap in (('EL SILENCIO', 'mont-black', 66, BLANCO, 0.82, 20),
                                       ('lo peor', 'dmserif', 132, AMARILLO_V17, 1.62, 34),
                                       ('DEL DÍA', 'mont-black', 66, BLANCO, 2.18, 0)):
        base = y + alto_mayus(al, px)
        if c.t >= tt:
            s = texto(txt, al, px, col)
            k = ease_out(rampa(c.t, tt, 0.24))
            poner_texto(c, s, 540, cy_de_base(s, base) + 40 * (1 - k), op=clamp01(k * 1.6), sombra='fuerte',
                        medir='eventual')
        y = base + gap


UI_COMENT = ['Apenas apago la luz, el pitido en el oído se hace imposible de ignorar',
             'De noche el pitido en el oído no me deja dormir, es desesperante',
             'Me despierto y lo primero que escucho es el pitido en el oído']


@receta('UI-EN-VIVO-ARRIBA', 'COMENTARIOS QUE SE RELEVAN ARRIBA',
        'arriba de la cabeza aparecen comentarios reales, de a uno, que se van reemplazando como en un vivo',
        'nuevo', 'ad3', 0.8, 4.5, ref='v20 UI EN VIVO', sfx=[('pop!.WAV', t, 0.3) for t in (1.08, 2.86, 4.28)])
def r_ui_en_vivo(c):
    sub_casa(c)
    T = (1.08, 2.86, 4.28, 5.30)
    for i in range(3):
        a, b = T[i], T[i + 1]
        if a <= c.t < b:
            k = ease_out(rampa(c.t, a, 6 / FPS))
            op = clamp01(rampa(c.t, a, 4 / FPS)) * (envolvente(c.t, a, b, 0, 3 / FPS) if i == 2 else 1.0)
            poner_sprite(c, imagen(COMENT / f'{UI_COMENT[i]}.png', ancho=560), 540, arriba(c) + 30 * (1 - k), op=op,
                         escala=0.94 + 0.06 * k, sombra='nube')


@receta('LOGO-QUE-CAE', 'LOGO QUE CAE',
        'el logo de Mentra cae desde arriba en una tarjeta blanca, rebota y queda arriba de la cabeza',
        'parecido', 'ad1', 0.0, 2.4, ref='v19 LOGO', sfx=[('pop!.WAV', 0.47, 0.4)])
def r_logo_que_cae(c):
    sub_casa(c)
    LAND, FIN = 0.47, 1.91
    T0 = LAND - 5 / FPS
    if c.t < T0 or c.t >= FIN + 0.17:
        return
    yl = arriba(c) + 15
    if c.t < LAND:
        y = -200 + (yl + 200) * ease_in(rampa(c.t, T0, 5 / FPS))
    else:
        u = (c.t - LAND) / 0.22
        y = yl - (22 * math.sin(math.pi * u) if u < 1 else 0)
    esc, op = 1.0, 1.0
    if c.t >= FIN:
        k = rampa(c.t, FIN, 0.17)
        esc, op = 1 - 0.4 * k, 1 - k
    poner_sprite(c, caja(280, 280, 48, BLANCO), 540, y, op=op, escala=esc, sombra='nube')
    poner_sprite(c, imagen(LOGO_MENTRA, 288, 288), 540, y, op=op, escala=esc)


@receta('RISER-PICO', 'SONIDO QUE SUBE + ZOOM EN EL PICO',
        'un sonido que va creciendo y, justo en su pico («tinnitus»), un zoom seco a la cara que queda',
        'parecido', 'ad6', 0.0, 3.2, ref='v1x RISER',
        sfx=[(str(RISER_LARGO), 0.511, 0.35, None, 2.409), ('Whoosh Large.WAV', 2.62, 0.25)])
def r_riser_pico(c):
    z = 1.12 if c.t >= 2.72 else 1.0
    zoom(c, z, 515, 800)
    sub_casa(c, top=tras_zoom(c.B['cuello'], z) + 32)


# ── choques de A: un archivo con A (como la ref) y B (como hoy) ──
@receta('SUB-EN-EL-PECHO', 'SUB EN EL PECHO',
        'A: el sub más chico y más abajo, en el pecho (≈180 px bajo el mentón) · B: pegado al cuello como hoy',
        'choque (aprobado 29-10 como variante)', 'ad6', 0.0, 3.5, ref='v17-v20',
        variantes=[('A', 'en el pecho'), ('B', 'como hoy')])
def r_sub_en_el_pecho(c):
    if c.var == 'A':
        sub_casa(c, px=50, top=c.B['menton'] + 180)
    else:
        sub_casa(c)


DOS_LECT = [((3.96, 4.86), '“silencio”'), ((4.86, 5.91), '“pitido”')]


@receta('DOS-LECTURAS', 'DOS LECTURAS A LA VEZ',
        'A: la palabra clave arriba de la cabeza Y el sub abajo al mismo tiempo (como la ref) · B: la palabra '
        'arriba y el sub se va', 'choque', 'ad5', 3.3, 3.1, ref='v17-v20',
        variantes=[('A', 'como la ref'), ('B', 'como hoy')])
def r_dos_lecturas(c):
    sub_casa(c, quitar=() if c.var == 'A' else [w[0] for w in DOS_LECT])
    for (a, b), txt in DOS_LECT:
        if a <= c.t < b:
            poner_texto(c, texto(txt, 'serif-it', 150, BLANCO), 540, arriba(c), op=rampa(c.t, a, 3 / FPS),
                        escala=pop(c.t, a, 0.2, 1.06, 0.9), sombra='fuerte', medir='clave')


FREC = [((3.02, 3.98), '10 SEGUNDOS'), ((4.98, 5.61), 'NADA'), ((7.53, 8.43), 'PRIMERA VEZ'),
        ((8.43, 9.33), 'EN AÑOS')]


@receta('FRECUENCIA', 'CUÁNTOS TEXTOS EVENTUALES',
        'A: 4 textos eventuales en 8 s (como la ref) · B: 2 en 8 s', 'choque', 'ad1', 2.0, 8.0, ref='v17-v20',
        variantes=[('A', '4 en 8 s (ref)'), ('B', '2 en 8 s')],
        sfx=[('pop!.WAV', w[0][0], 0.35, 'A') for w in FREC] + [('pop!.WAV', FREC[i][0][0], 0.35, 'B') for i in (0, 2)])
def r_frecuencia(c):
    ventanas = FREC if c.var == 'A' else [FREC[0], FREC[2]]
    sub_casa(c, quitar=[w[0] for w in ventanas])
    for (a, b), txt in ventanas:
        if a <= c.t < b:
            s = texto(txt, 'inter-black', 104, AMARILLO_V17)
            poner_texto(c, s, 540, cy_de_base(s, base_sub(c, 'inter-black', 104)),
                        escala=pop(c.t, a, 0.2, 1.1, 0.8), sombra='fuerte', medir='eventual')


@receta('EVENTUAL-CON-CAJA', 'TEXTO EVENTUAL CON CAJA',
        'A: el texto eventual en una caja blanca con letra negra (como la ref) · B: sin caja, letra blanca con '
        'sombra (como hoy)', 'choque', 'ad3', 0.6, 2.4, ref='v17-v20',
        variantes=[('A', 'con caja (ref)'), ('B', 'sin caja (hoy)')],
        sfx=[('pop!.WAV', 0.82, 0.3), ('pop!.WAV', 1.50, 0.3)])
def r_eventual_con_caja(c):
    V = [((0.82, 1.50), 'EL SILENCIO'), ((1.50, 2.86), 'LO PEOR DEL DÍA')]
    sub_casa(c, quitar=[v[0] for v in V])
    for (a, b), txt in V:
        if not (a <= c.t < b):
            continue
        esc = pop(c.t, a, 0.2, 1.08, 0.85)
        base = base_sub(c, 'inter-black', 84)
        if c.var == 'A':
            s = texto(txt, 'inter-black', 84, (0, 0, 0))
            cy = cy_de_base(s, base)
            poner_sprite(c, caja(ancho_tinta(s) + 56, (s.ink[3] - s.ink[1]) + 44, 18, BLANCO), 540, cy, escala=esc)
            poner_texto(c, s, 540, cy, escala=esc, sombra=None, medir='eventual')
        else:
            s = texto(txt, 'inter-black', 84, BLANCO)
            poner_texto(c, s, 540, cy_de_base(s, base), escala=esc, sombra='fuerte', medir='eventual')


LUZ_F = (0.25, 0.55, 0.85, 1.0, 0.9, 0.72, 0.55, 0.4, 0.27, 0.15, 0.06)


@receta('LUZ-SALIDA-BROLL', 'LUZ AL SALIR DEL B-ROLL',
        'A: al volver del b-roll a la persona, un destello de luz cálida (como la ref) · B: corte seco (como hoy)',
        'choque (LUZ)', 'ad1', 5.6, 2.4, ref='v17-v20',
        variantes=[('A', 'con luz (ref)'), ('B', 'corte seco (hoy)')],
        brolls={'almohada': (br('ad1', 'oreja-almohada'), 0.0, W, H)}, sfx=[('Whoosh Large.WAV', 7.42, 0.25, 'A')])
def r_luz_salida_broll(c):
    if 6.206 <= c.t < 7.526:
        c.img = c.broll('almohada').astype(np.float32) * (1.0 / 255.0)
    if c.var == 'A':
        k = cuadros_desde(c.t, 7.526 - 3 / FPS)
        if 0 <= k < len(LUZ_F):
            luz_calida(c, LUZ_F[k])
            destello(c, 0.25 * LUZ_F[k])
    sub_casa(c)


# ═════════════════════ MUESTRA DE CHOQUE DE UNA PIEZA: H66 R3 ad6 LETTERBOX (29-10 20:5x, HERRAMIENTA) ═════════════════════
# CHOQUE 1 de `Downloads/FOUNDER/FOUNDER-H66-R3-FRENALO/_PROPUESTA-R3.md` (fila ad6): LETTERBOX con barras blancas y la cita
# negra FIJA «APRENDÉ A CONVIVIR CON ESO.», encuadre subido, variante (b) SÓLO SUBTÍTULO con SUB PECHO.
# La base = el crudo `ad6/01.mp4` (6,43 s, ya recortado a su tramo) pasado por `letterbox.py` en una carpeta APARTE
# (nunca en el edit/ de la pieza):
#   D=Downloads/MUESTRAS-FAB/_bases/h66r3-ad6/edit ; mkdir -p "$D" ; cp ".../FOUNDER-H66-R3-FRENALO/ad6/01.mp4" "$D/av_nosubs.mp4"
#   python scripts/componer/letterbox.py "$D" --tramo 0 6.43 --ventana-y 290 --ventana-alto 1240 --crop-y 290 \
#          --cita "APRENDÉ A CONVIVIR CON ESO." --fuente fonts/Helvetica/Helvetica-Bold.ttf --cita-renglones 3 --barras blancas
# --crop-y = --ventana-y → el a-roll queda en SU altura (ni se baja ni se achica): «subido» = la barra de arriba se acorta
# (430 → 290) en vez de bajar a la persona (los letterbox de H68/H69 la bajaban ≈ 90-100 px con crop-y 332-340).
# Medidas (espacio_libre.py 0-6,4 s, paso 0,4): cabeza+cuello y 440-1188 → pelo ≥ 440 (20 px bajo el difuminado 290-420);
# mentón ≈ 1188 − 45 = 1143 (el peor cuadro, 5,6 s). Frases: pausas reales de `pausas_palabras.py` («45» dura hasta la pausa
# 4,10-4,24 → «SE PUEDE FRENAR.» entra en 4,24; «Y TE EXPLICO CÓMO.» tras la pausa 5,21-5,41).
_LB_H66R3 = DL / 'MUESTRAS-FAB' / '_bases' / 'h66r3-ad6' / 'edit'
BASES['h66r3-ad6'] = dict(
    video=_LB_H66R3 / 'av_nosubs.mp4', audio=_LB_H66R3 / 'av_nosubs.mp4', alfa=None, top=440, cuello=1188,
    menton=1188 - 45, x0=116, x1=836, cxc=476, sub_top=1188 + 32, frases=[
        (0.00, 0.68, 'NO HACE FALTA'), (0.68, 1.44, 'QUE TE ACOSTUMBRES'), (1.44, 1.88, 'AL PITIDO'),
        (1.88, 2.48, 'EN EL OÍDO.'), (2.48, 4.24, 'SI PASASTE LOS 45,'), (4.24, 5.41, 'SE PUEDE FRENAR.'),
        (5.41, 6.43, 'Y TE EXPLICO CÓMO.')])


@receta('H66-R3-AD6-LETTERBOX', 'H66 R3 ad6 · LETTERBOX (b) SÓLO SUBTÍTULO + SUB PECHO',
        'letterbox de barras blancas con la cita negra fija; el único texto que corre es el SUBTÍTULO del video, en el '
        'PECHO (tope de la mayúscula a 180 px del mentón), 1 renglón, por corte; sin sub apilado ni texto eventual',
        'choque (CHOQUE 1 de H66 R3)', 'h66r3-ad6', 0.0, 6.43, parte='P', ref='_PROPUESTA-R3.md ad6 · letterbox.py')
def r_h66r3_ad6_letterbox(c):
    # 'fuerte': con la «nube» medía 3,44:1 en «AL PITIDO» sobre la remera (pasa el 3,0 de mayúscula grande, pero justo)
    sub_casa(c, top=c.B['menton'] + 180, medir='sub pecho', sombra='fuerte')
