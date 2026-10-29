# -*- coding: utf-8 -*-
"""fab_recetas_b.py — recetas de MUESTRAS FABRICADAS, parte B (29-10): refs v21-v23, imágenes i1-i5 y choques de B.
Insumos: `analisis/refs-carteles-2026-10-29/_PAR-v21-v22-v23.md`, `v21.md`, `v22.md`, `v23.md`, `imagenes.md`.
Mismo método que la parte A: TODO fabricado sobre el a-roll de Gonza (H67 R2); nada recortado de las refs.
Los textos son lo que SE DICE en cada base (o rótulos sin datos): ni precios, ni vistas, ni cifras inventadas."""
from fab_motor import *  # noqa: F401,F403
from fab_recetas_a import BLANCO, PELO, BANCO_INSOMNIO, br, arriba  # noqa: F401

CORAL = hexrgb('#ED6964')                    # v23
CORAL_OSC = hexrgb('#C93A34')                # coral oscurecido: blanco encima ≥ 4,5 (sobre #ED6964 da 3,1)
CREMA_V21, VERDE_V21 = hexrgb('#F0ECE2'), hexrgb('#147A5B')
VERDE_PLACA, LETRA_PLACA = hexrgb('#11775A'), hexrgb('#ECE9E5')
NOCHE_V21, NOCHE_V21_BORDE = hexrgb('#0A372B'), hexrgb('#06221C')
ROJO_TENIDO, VERDE_TENIDO = hexrgb('#AE3B3D'), hexrgb('#466A14')
AMARILLO_I4, CAJA_I4 = hexrgb('#FCE60E'), hexrgb('#110E11')
AZUL_I5, CREMA_I1, BLANCO_I3 = hexrgb('#4FAFEF'), hexrgb('#F4E3BF'), hexrgb('#F9F7EF')
TINTA, GRIS_TXT = (28, 28, 30), (92, 92, 98)

FUNDIDO_V21 = (0.0, 0.0, 0.39, 0.71, 0.90)          # placa: 2 c vacía + fundido de 3 c (medido en v21)
FUNDIDO_3C = FUNDIDO_V21[2:]                         # el mismo fundido sin los cuadros vacíos
FUNDIDO_BANDA = (0.0, 0.0, 0.0, 0.32, 0.61, 0.93)    # banda: entra vacía y el sub a +3 c (v21)


# ═════════════════════════ ayudas de la parte B ═════════════════════════
def _px_ancho(txt, al, ancho, var=None):
    """Cuerpo (px) para que el texto mida `ancho` px de tinta."""
    return 100.0 * ancho / max(1.0, ancho_tinta(texto(txt, al, 100, var=var)))


def _px_mayus(al, alto):
    """Cuerpo (px) para que la mayúscula mida `alto` px."""
    return 100.0 * alto / max(1.0, alto_mayus(al, 100))


def _fondo(c, color):
    c.img[:] = np.array(color[:3], np.float32) / 255.0


def _op_tabla(t, a, tabla):
    """Opacidad cuadro a cuadro desde a (una tabla medida en la ref); pasada la tabla, 1."""
    k = cuadros_desde(t, a)
    if k < 0:
        return 0.0
    return tabla[k] if k < len(tabla) else 1.0


def _capa(c, region, fn, op=1.0, detras=False):
    """fn() pinta EN el cuadro dentro de `region` (x0, y0, x1, y1): se le aplica opacidad (vidrio/fondos no la
    traen) y, con detras=True, la PERSONA (matte) vuelve a quedar delante."""
    if op <= 0.002:
        return
    x0, y0, x1, y1 = [int(round(v)) for v in region]
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x0 >= x1 or y0 >= y1:
        return
    antes = c.img[y0:y1, x0:x1].copy()
    fn()
    nuevo = c.img[y0:y1, x0:x1]
    if op < 0.999:
        nuevo = antes + (nuevo - antes) * op
    if detras and c.matte is not None:
        m = c.matte[y0:y1, x0:x1][..., None]
        nuevo = nuevo * (1 - m) + antes * m
    c.img[y0:y1, x0:x1] = nuevo


def _sobre(base, encima, x=None, y=None):
    """Spr NUEVO: `encima` pegado sobre `base` (centrado si x/y = None). Se cachea con estatico() (la sombra
    se cachea por id: nunca armarlo en cada cuadro)."""
    rgb, a = base.rgb.copy(), base.a.copy()
    x = (base.w - encima.w) // 2 if x is None else int(round(x))
    y = (base.h - encima.h) // 2 if y is None else int(round(y))
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(base.w, x + encima.w), min(base.h, y + encima.h)
    if x0 < x1 and y0 < y1:
        ea = encima.a[y0 - y:y1 - y, x0 - x:x1 - x]
        er = encima.rgb[y0 - y:y1 - y, x0 - x:x1 - x]
        rgb[y0:y1, x0:x1] = rgb[y0:y1, x0:x1] * (1 - ea[..., None]) + er
        a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - ea) + ea
    return Spr(rgb, a)


def _poner_mov(c, s, cx, cy, op=1.0, blur_x=0.0, blur_y=None, escala=1.0, rot=0.0, sombra=None, detras=False):
    """Como poner_sprite, con desenfoque de MOVIMIENTO horizontal (blur_x) en vez de uno parejo."""
    if op <= 0.002:
        return
    m = (1.0 - c.matte) if (detras and c.matte is not None) else None
    by = blur_y if blur_y is not None else (0.31 if blur_x >= 0.3 else 0.0)
    if sombra:
        sp = dict(SOMBRAS[sombra]) if isinstance(sombra, str) else dict(sombra)
        dy = sp.pop('dy', 0)
        sh = sombra_de(s, **sp)
        sh2, (qx, qy) = transformar(sh, escala, rot, blur_x, pivote=(s.w / 2 + sh.off, s.h / 2 + sh.off), blur_y=by)
        pegar(c.img, sh2, cx - qx, cy - qy + dy * escala, op, m)
    s2, (qx, qy) = transformar(s, escala, rot, blur_x, blur_y=by)
    pegar(c.img, s2, cx - qx, cy - qy, op, m)


def _girado(cx, cy, dx, dy, rot):
    """Dónde cae el punto (cx+dx, cy+dy) al girar `rot` grados (sentido de cv2) alrededor de (cx, cy)."""
    a = math.radians(rot)
    return cx + dx * math.cos(a) + dy * math.sin(a), cy - dx * math.sin(a) + dy * math.cos(a)


def _circulo(cx, cy, r, a0=0.0, a1=360.0, n=28):
    return [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]


ICONOS = {   # íconos de LÍNEA en coords 0..1 (cada uno = lista de trazos); se dibujan con _icono()
    'personas': [_circulo(0.5, 0.30, 0.16), _circulo(0.5, 0.98, 0.36, 200, 340)],
    'pin': [_circulo(0.5, 0.38, 0.25, 140, 400) + [(0.5, 0.93)] + [_circulo(0.5, 0.38, 0.25, 140, 140, 1)[0]],
            _circulo(0.5, 0.38, 0.08)],
    'onda': [[(0.08 + 0.84 * i / 40, 0.5 - 0.34 * math.sin(i * 0.9) * math.sin(math.pi * i / 40)) for i in range(41)]],
    'parlante': [[(0.12, 0.38), (0.30, 0.38), (0.50, 0.20), (0.50, 0.80), (0.30, 0.62), (0.12, 0.62), (0.12, 0.38)],
                 [(0.64, 0.38), (0.86, 0.62)], [(0.86, 0.38), (0.64, 0.62)]],
    'campana': [[(0.5, 0.10), (0.5, 0.20)], _circulo(0.5, 0.45, 0.25, 180, 360),
                [(0.25, 0.45), (0.21, 0.72), (0.79, 0.72), (0.75, 0.45)], _circulo(0.5, 0.79, 0.08, 0, 180, 12)],
    'oreja': [_circulo(0.52, 0.42, 0.27, 160, 392) + [(0.60, 0.70), (0.50, 0.87), (0.38, 0.85)],
              _circulo(0.52, 0.45, 0.11, 180, 420)],
    'play': [[(0.32, 0.20), (0.32, 0.80), (0.82, 0.50), (0.32, 0.20)]],
}


def _icono(c, nombre, cx, cy, tam, color, grosor, prog=1.0, op=1.0):
    """Ícono de LÍNEA centrado en (cx, cy), de `tam` px; prog = cuánto está dibujado (0..1), trazo tras trazo."""
    if op <= 0.002 or prog <= 0:
        return
    trazos = ICONOS[nombre]
    largos = [sum(math.dist(p[i], p[i + 1]) for i in range(len(p) - 1)) for p in trazos]
    falta = sum(largos) * clamp01(prog)
    for pts, L in zip(trazos, largos):
        if falta <= 0:
            break
        f = 1.0 if falta >= L else falta / L
        falta -= L
        spr, x0, y0 = trazo([(cx + (x - 0.5) * tam, cy + (y - 0.5) * tam) for x, y in pts], grosor, color, prog=f)
        if spr is not None:
            pegar(c.img, spr, x0, y0, op)


def _cursor(d, n):
    d.polygon([(0.18 * n, 0.06 * n), (0.18 * n, 0.80 * n), (0.36 * n, 0.63 * n), (0.50 * n, 0.93 * n),
               (0.63 * n, 0.87 * n), (0.49 * n, 0.58 * n), (0.74 * n, 0.58 * n)], fill=255)


def _tenir_fondo(c, color, f):
    """Tiñe SÓLO el fondo (la persona queda natural por el matte): duotono, sombras → color y luces → blanco.
    color=None → blanco y negro."""
    if f <= 0.002:
        return
    g = (0.299 * c.img[..., 0] + 0.587 * c.img[..., 1] + 0.114 * c.img[..., 2])[..., None]
    if color is None:
        duo = np.repeat(g, 3, axis=2)
    else:
        col = np.array(color, np.float32) / 255.0
        duo = col * (1 - g) + g
    m = ((1.0 - c.matte)[..., None] * f) if c.matte is not None else f
    c.img = c.img * (1 - m) + duo * m


def _fondo_radial(c1, c2):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.clip(np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 1.4142, 0, 1)[..., None]
    a, b = np.array(c1, np.float32) / 255.0, np.array(c2, np.float32) / 255.0
    return (a * (1 - d) + b * d).astype(np.float32)


# ═════════════════════════ v21 ═════════════════════════
@receta('PLACA-DUO', 'PLACA DÚO (CREMA → VERDE)',
        'la imagen corta a una placa crema con «EL SILENCIO» en verde y después a una placa verde con «ES LO PEOR / '
        'DEL DÍA» en 2 tamaños; el texto entra con un fundido de 3 cuadros y la placa se va por corte',
        'nuevo', 'ad3', 0.0, 3.4, parte='B', ref='v21 PLACA CREMA + PLACA VERDE',
        sfx=[('click2.WAV', 0.82, 0.30), ('click2.WAV', 1.50, 0.30), ('click2.WAV', 2.86, 0.25)])
def r_placa_duo(c):
    P1, P2 = (0.82, 1.50), (1.50, 2.86)
    sub_casa(c, quitar=(P1, P2))
    if P1[0] <= c.t < P1[1]:
        _fondo(c, CREMA_V21)
        vineta(c, 0.12)
        s = texto('EL SILENCIO', 'mont-xb', _px_ancho('EL SILENCIO', 'mont-xb', 0.57 * W), VERDE_V21)
        poner_texto(c, s, 540, 971, op=_op_tabla(c.t, P1[0], FUNDIDO_V21), sombra=None, medir='placa')
    elif P2[0] <= c.t < P2[1]:
        _fondo(c, VERDE_PLACA)
        vineta(c, 0.12)
        px2 = _px_ancho('DEL DÍA', 'mont-xb', 0.60 * W)
        px1 = px2 / 1.95
        h1, h2 = alto_mayus('mont-xb', px1), alto_mayus('mont-xb', px2)
        gap = 0.45 * h1
        top = 960 - (h1 + gap + h2) / 2
        s1 = texto('ES LO PEOR', 'mont-xb', px1, LETRA_PLACA)
        poner_texto(c, s1, 540, cy_de_base(s1, top + h1), op=_op_tabla(c.t, P2[0], FUNDIDO_V21), sombra=None,
                    medir='placa')
        if c.t >= 2.00:
            s2 = texto('DEL DÍA', 'mont-xb', px2, LETRA_PLACA)
            poner_texto(c, s2, 540, cy_de_base(s2, top + h1 + gap + h2), op=_op_tabla(c.t, 2.00, FUNDIDO_3C),
                        sombra=None, medir='placa')


VENT = (95, 579, 887, 623)    # x, y, w, h (v21: ventana en x 95-982, y 579-1202)


@receta('VENTANA-FONDO', 'VENTANA SOBRE FONDO DE COLOR',
        'la persona pasa a una ventana redondeada sobre un fondo verde noche y el sub sube arriba; dentro de la misma '
        'ventana cambia el contenido (b-roll y vuelve la persona) y al final vuelve a pantalla completa',
        'nuevo', 'ad3', 2.4, 3.4, parte='B', ref='v21 VENTANA',
        brolls={'hilo': (br('ad3', 'hilo-rojo'), 0.0, VENT[2], VENT[3])},
        sfx=[('click2.WAV', 2.86, 0.3), ('click2.WAV', 3.88, 0.25), ('click2.WAV', 4.54, 0.25),
             ('click2.WAV', 5.30, 0.3)])
def r_ventana_fondo(c):
    T = (2.86, 5.30)
    if not (T[0] <= c.t < T[1]):
        sub_casa(c)
        return
    x, y, w, h = VENT
    if 3.88 <= c.t < 4.54:
        fr = c.broll('hilo')
    else:                                           # recorte de la persona con el aspecto de la ventana
        alto = int(round(W * h / w))
        y0 = 836 - alto // 2
        fr = cv2.resize(c.img[y0:y0 + alto], (w, h), interpolation=cv2.INTER_AREA) * 255.0
    c.img = estatico('fondo_v21', lambda: _fondo_radial(NOCHE_V21, NOCHE_V21_BORDE)).copy()
    poner_tarjeta_video(c, fr, x + w / 2, y + h / 2, radio=36, sombra='suave')
    sub_casa(c, top=438 - alto_mayus(SUB_ALIAS, SUB_PX) / 2)      # v21: el sub va arriba (y 376-500)


BANDA = (579, 808)        # v21: imagen 0-578 · banda negra 579-807 · persona desde 808
UNIDADES_BANDA = [        # (desde, hasta, (renglón chico, t), (renglón grande, t))
    (0.00, 1.68, ('SI SOS MAYOR', 0.00), ('DE 55', 0.76)),
    (1.68, 3.32, ('Y YA', 1.68), ('NI TE ACORDÁS', 2.60)),
]


@receta('SPLIT-BANDA', 'SPLIT CON BANDA NEGRA Y SUB DE 2 TAMAÑOS',
        'arriba un b-roll, en el medio una banda negra con el sub en 2 tamaños y abajo la persona; después corta a '
        'pantalla completa', 'nuevo', 'ad5', 0.0, 4.0, parte='B', ref='v21 SPLIT BANDA',
        brolls={'reloj': (br('ad5', 'reloj-pendulo'), 0.0, W, BANDA[0]),
                'bosque': (br('ad5', 'bosque-nieve'), 0.0, W, BANDA[0])},
        sfx=[('click2.WAV', 1.68, 0.2), ('click2.WAV', 3.32, 0.3)])
def r_split_banda(c):
    if c.t >= 3.32:
        sub_casa(c)
        return
    persona = c.img[380:380 + H - BANDA[1]].copy()
    c.img[BANDA[1]:] = persona
    c.img[BANDA[0]:BANDA[1]] = 0.0
    c.img[:BANDA[0]] = c.broll('reloj' if c.t < 1.68 else 'bosque').astype(np.float32) * (1.0 / 255.0)
    chico, grande = ('mont-semi', 46), ('mont-black', 64)
    h1, h2 = alto_mayus(*chico), alto_mayus(*grande)
    top = (BANDA[0] + BANDA[1]) / 2 - (h1 + 16 + h2) / 2
    for a, b, (t1, ta), (t2, tb) in UNIDADES_BANDA:
        if not (a <= c.t < b):
            continue
        for txt, tt, (al, px), by in ((t1, ta, chico, top + h1), (t2, tb, grande, top + h1 + 16 + h2)):
            if c.t >= tt:
                s = texto(txt, al, px, BLANCO)
                poner_texto(c, s, 540, cy_de_base(s, by), op=_op_tabla(c.t, tt, FUNDIDO_BANDA if tt == 0 else FUNDIDO_3C),
                            sombra=None, medir='sub')


# ═════════════════════════ v22 ═════════════════════════
@receta('NUMERO-DE-PASO', 'NÚMERO GRANDE + EL SUB A SU DERECHA',
        'cuando dice «10 segundos», un «10» enorme en itálica blanca entra a la izquierda con zoom y el resto '
        '(«SEGUNDOS.») se arma a su derecha', 'nuevo', 'ad1', 2.2, 2.2, parte='B', ref='v22 NÚMERO DE PASO',
        sfx=[('Whoosh Large.WAV', 2.98, 0.3)])
def r_numero_de_paso(c):
    E = (3.02, 3.98)
    sub_casa(c, quitar=(E,))
    if not (E[0] <= c.t < E[1]):
        return
    sn = texto('10', 'mont-blackit', _px_mayus('mont-blackit', 240), BLANCO)
    top, x0 = c.B['menton'] + 20, 120
    k = cuadros_desde(c.t, E[0])
    esc, bl, op = ((2.5, 10.0, 0.6), (1.75, 5.0, 0.9))[k] if k < 2 else (1.0, 0.0, 1.0)   # zoom-blur ×2,5 → 1 en 2 c
    poner_texto(c, sn, x0 + ancho_tinta(sn) / 2, top + (sn.ink[3] - sn.ink[1]) / 2, op=op, escala=esc, blur=bl,
                sombra='fuerte', medir='numero')
    if c.t >= 3.24:
        xs = x0 + ancho_tinta(sn) + 34
        s = texto('SEGUNDOS.', 'mont-xb', min(72.0, _px_ancho('SEGUNDOS.', 'mont-xb', W - 40 - xs)), BLANCO)
        poner_texto(c, s, xs + ancho_tinta(s) / 2, top + (s.ink[3] - s.ink[1]) / 2, op=_op_tabla(c.t, 3.24, FUNDIDO_3C),
                    sombra='fuerte', medir='sub')


BANNER = (100, 1281, 900, 139)                  # v22: x 100-1000, y 1281-1420
NOTI_DY, NOTI_OP = (138, 12, -5, 0), (0.22, 0.89, 1.0, 1.0)


def _banner(c, x, y, op):
    w, h = BANNER[2], BANNER[3]
    _capa(c, (x - 3, y - 3, x + w + 3, y + h + 3),
          lambda: vidrio(c, x, y, w, h, r=36, sigma=22, tinte=(250, 250, 252), alfa=0.80, borde_alfa=0.6), op=op)
    ic = estatico('ic_mic', lambda: _sobre(caja(92, 92, 22, (232, 232, 238)), emoji('microfono', 70)))
    poner_sprite(c, ic, x + 26 + 46, y + h / 2, op=op)
    s1 = texto('Cliente', 'inter-bold', 40, TINTA)
    poner_texto(c, s1, x + 142 + ancho_tinta(s1) / 2, y + 48, op=op, sombra=None, medir='banner')
    s2 = texto('Mensaje de voz · 0:10', 'inter-reg', 34, GRIS_TXT)
    poner_texto(c, s2, x + 142 + ancho_tinta(s2) / 2, y + 96, op=op, sombra=None, medir='banner')
    s3 = texto('ahora', 'inter-reg', 30, GRIS_TXT)
    poner_texto(c, s3, x + w - 34 - ancho_tinta(s3) / 2, y + 48, op=op, sombra=None, medir='banner')


@receta('NOTIFICACION', 'NOTIFICACIÓN QUE SUBE',
        'cuando dice «nos mandó un audio», sube una notificación de vidrio blanco («Cliente · Mensaje de voz · 0:10») '
        'y se va con un fundido; mientras está, el sub no va', 'nuevo', 'ad1', 1.4, 2.8, parte='B',
        ref='v22 NOTIFICACIÓN', sfx=[('Ding.WAV', 2.44, 0.35)])
def r_notificacion(c):
    E = (2.44, 3.98)
    sub_casa(c, quitar=((E[0], E[1] + 5 / FPS),))
    k = cuadros_desde(c.t, E[0])
    if k < 0:
        return
    if c.t < E[1]:
        dy = NOTI_DY[k] if k < len(NOTI_DY) else 0
        op = NOTI_OP[k] if k < len(NOTI_OP) else 1.0
    else:
        k2 = cuadros_desde(c.t, E[1])
        if k2 >= 5:
            return
        dy, op = 0, 1 - (k2 + 1) / 6                # fundido de 5 c
    _banner(c, BANNER[0], BANNER[1] + dy, op)


CARRU = [('silencio', 3.96), ('campana', 4.86), ('oreja', 5.48)]
PASO_CARRU = (150, 100, 50, 30)                 # px por cuadro (suma 330 = una tarjeta + aire), v22


def _pos_carru(t):
    """Posición del carrusel (tarjetas corridas) y su velocidad (px/cuadro)."""
    pos, vel = -1.0, 0.0
    for i, (_, tt) in enumerate(CARRU):
        k = cuadros_desde(t, tt)
        if k < 0:
            break
        hecho = sum(PASO_CARRU[:k + 1]) if k < len(PASO_CARRU) else 330
        pos = (i - 1) + hecho / 330.0
        vel = PASO_CARRU[k] if k < len(PASO_CARRU) else 0.0
    return pos, vel


@receta('CARRUSEL', 'CARRUSEL DE TARJETAS',
        'abajo, una fila de tarjetas blancas con íconos 3D avanza de a una (de derecha a izquierda, con desenfoque de '
        'movimiento) en cada palabra clave, con un cursor que hace clic; al final se va desenfocándose',
        'nuevo', 'ad5', 3.4, 2.9, parte='B', ref='v22 CARRUSEL + FUNDIDO BORROSO de salida',
        sfx=[('Computer Mouse Click.WAV', t, 0.8) for _, t in CARRU])
def r_carrusel(c):
    sub_casa(c)
    FIN = 5.91
    if c.t < CARRU[0][1]:
        return
    kf = cuadros_desde(c.t, FIN)
    if kf >= 4:
        return
    pos, vel = _pos_carru(c.t)
    op_g, bl_g = clamp01((cuadros_desde(c.t, CARRU[0][1]) + 1) / 3), 0.0
    if kf >= 0:
        op_g *= 1 - (kf + 1) / 4
        bl_g = 6.0 * (kf + 1)
    cy, activo = 1580, int(round(pos))
    for j, (nom, _) in enumerate(CARRU):
        x = 540 + 330 * (j - pos)
        if -200 < x < W + 200:
            card = estatico(('card', nom), lambda nom=nom: _sobre(caja(290, 280, 40, BLANCO), emoji(nom, 190)))
            _poner_mov(c, card, x, cy, op=op_g * (1.0 if j == activo else 0.45), blur_x=max(bl_g, vel / 6.0),
                       blur_y=bl_g if bl_g > 0 else None, sombra='suave')
    ult = max(tt for _, tt in CARRU if tt <= c.t)
    kk = cuadros_desde(c.t, ult)
    poner_sprite(c, dibujo('cursor', 76, _cursor, BLANCO), 540 + 118, cy + 112, op=op_g,
                 escala=0.84 if kk < 2 else 1.0, sombra='suave')


CHIPS = [(3.80, 'silencio', 'El silencio', 'cómo suena', hexrgb('#8FE3A0'), VERDE_TENIDO),
         (4.86, 'campana', 'El pitido', 'en el oído', hexrgb('#FF9A90'), ROJO_TENIDO)]
CHIP_W, CHIP_H = 568, 140                         # v22: píldora en x 272-840


def _chip(c, cx, cy, rot, op, nom, titulo, bajada, col_baj):
    w, h = CHIP_W, CHIP_H
    if abs(rot) < 0.5:                            # quieto: vidrio de verdad
        _capa(c, (cx - w / 2 - 3, cy - h / 2 - 3, cx + w / 2 + 3, cy + h / 2 + 3),
              lambda: vidrio(c, cx - w / 2, cy - h / 2, w, h, r=h / 2, sigma=18, tinte=(30, 30, 36), alfa=0.6,
                             borde_alfa=0.25), op=op)
    else:                                         # girado (2 cuadros): la píldora sin desenfoque
        poner_sprite(c, caja(w, h, h / 2, (30, 30, 36), alfa=0.78), cx, cy, op=op, rot=rot)
    ic = estatico(('chipic', nom), lambda: _sobre(caja(110, 110, 26, BLANCO), emoji(nom, 84)))
    poner_sprite(c, ic, *_girado(cx, cy, -w / 2 + 70, 0, rot), op=op, rot=rot)
    s1, s2 = texto(titulo, 'inter-bold', 46, BLANCO), texto(bajada, 'inter-semi', 32, col_baj)
    poner_texto(c, s1, *_girado(cx, cy, -w / 2 + 150 + ancho_tinta(s1) / 2, -20, rot), op=op, rot=rot, sombra=None,
                medir='chip')
    poner_texto(c, s2, *_girado(cx, cy, -w / 2 + 150 + ancho_tinta(s2) / 2, 30, rot), op=op, rot=rot, sombra=None,
                medir='chip')


@receta('CHIP-DE-PRECIO', 'CHIP QUE SUBE + FONDO TEÑIDO (sin precio)',
        'bajo el sub, un chip de vidrio oscuro con ícono y 2 renglones sube despacio; al cambiar de chip se inclina; '
        'el fondo (no la persona) se tiñe de verde en «el silencio» y de rojo en «el pitido»',
        'nuevo', 'ad5', 3.4, 2.8, parte='B', alfa=True, ref='v22 CHIP DE PRECIO (sin precio: no hay precio dicho)',
        sfx=[('pop!.WAV', 3.80, 0.3), ('Fast Whoosh 10.WAV', 4.84, 0.3)])
def r_chip_de_precio(c):
    A, B2, FIN = CHIPS[0][0], CHIPS[1][0], 5.91
    if A <= c.t < B2:
        _tenir_fondo(c, VERDE_TENIDO, 0.85 * clamp01((cuadros_desde(c.t, A) + 1) / 3))
    elif B2 <= c.t < FIN + 4 / FPS:
        if cuadros_desde(c.t, B2) < 2:
            _tenir_fondo(c, None, 1.0)                                      # 2 cuadros en blanco y negro
        else:
            f = 0.85 if c.t < FIN else 0.85 * (1 - (cuadros_desde(c.t, FIN) + 1) / 4)
            _tenir_fondo(c, ROJO_TENIDO, f)
    sub_casa(c)
    if c.t < A or cuadros_desde(c.t, FIN) >= 2:
        return
    i = 0 if c.t < B2 else 1
    a, nom, tit, baj, col, _ = CHIPS[i]
    k = cuadros_desde(c.t, a)
    rot = (10.0, 5.0)[k] if (i == 1 and k < 2) else 0.0                     # cambio de chip: 10° → 5° → 0
    op = clamp01((k + 1) / 3) if i == 0 else 1.0
    if c.t >= FIN:
        op *= 1 - (cuadros_desde(c.t, FIN) + 1) / 3                         # sale con fundido de 2 c
    _chip(c, 540, 1450 - 60 * ease_out(clamp01((c.t - A) / 2.0)), rot, op, nom, tit, baj, col)


LISTA = [(0.90, 'CUÁNTOS', 'más de 5000 personas', 'personas'),
         (1.96, 'DÓNDE', 'en Argentina', 'pin'),
         (2.72, 'QUÉ TIENEN', 'tinnitus', 'onda')]
LISTA_X, LISTA_W, LISTA_H, LISTA_GAP = 112, 808, 136, 40          # v22: x 112-920, 130-140 de alto, 40 de aire


@receta('LISTA-DE-VIDRIO', 'LISTA DE TARJETAS DE VIDRIO',
        'pegadas al cuello aparecen de a una 3 tarjetas de vidrio verde azulado (ícono de línea + rótulo + lo que se '
        'dice) que suben despacio, con un globito de chat que baja; mientras está la lista, el sub no va',
        'nuevo', 'ad6', 0.6, 3.2, parte='B', ref='v22 LISTA DE VIDRIO',
        sfx=[('pop!.WAV', t, 0.3) for t, _, _, _ in LISTA])
def r_lista_de_vidrio(c):
    FIN = 3.12
    sub_casa(c, quitar=((LISTA[0][0], FIN + 3 / FPS),))
    if c.t < LISTA[0][0] or cuadros_desde(c.t, FIN) >= 3:
        return
    op_g = 1.0 if c.t < FIN else 1 - (cuadros_desde(c.t, FIN) + 1) / 3       # sale con fundido de 3 c
    deriva = 40 * clamp01((c.t - LISTA[0][0]) / 2.6)                         # la lista sigue subiendo ≈ 40 px
    y0 = c.B['sub_top']
    for i, (tt, tit, bajada, ic) in enumerate(LISTA):
        if c.t < tt:
            continue
        k = rampa(c.t, tt, 5 / FPS)
        y = y0 + i * (LISTA_H + LISTA_GAP) + 50 * (1 - ease_out(k)) - deriva
        op = op_g * clamp01(k * 1.6)
        x = LISTA_X
        _capa(c, (x - 3, y - 3, x + LISTA_W + 3, y + LISTA_H + 3),
              lambda x=x, y=y: vidrio(c, x, y, LISTA_W, LISTA_H, r=28, sigma=20, tinte=(14, 84, 78), alfa=0.66,
                                      borde_alfa=0.35), op=op)
        _icono(c, ic, x + 68, y + LISTA_H / 2, 62, BLANCO, 5, prog=rampa(c.t, tt, 10 / FPS), op=op)
        s1, s2 = texto(tit, 'inter-bold', 40, BLANCO), texto(bajada, 'inter-reg', 50, BLANCO)
        poner_texto(c, s1, x + 130 + ancho_tinta(s1) / 2, y + 42, op=op, sombra=None, medir='lista')
        poner_texto(c, s2, x + 130 + ancho_tinta(s2) / 2, y + 94, op=op, sombra=None, medir='lista')
    globo = estatico('globo', lambda: _sobre(caja(96, 74, 26, CORAL), caja(54, 10, 5, BLANCO)))
    poner_sprite(c, globo, LISTA_X + LISTA_W - 10, y0 - 20 + 4 * max(0, cuadros_desde(c.t, LISTA[0][0])) - deriva,
                 op=op_g, sombra='suave')


def _fase_fb(t, corte):
    """v22 FUNDIDO BORROSO, por cuadros alrededor del corte: −1 la vieja se aclara · 0 la nueva muy borrosa y clara
    (texto semitransparente) · 1 menos borrosa · 2 nítida. Devuelve (aclarar, sigma, op del texto) o None."""
    return {-1: (0.30, 0.0, 1.0), 0: (0.30, 18.0, 0.45), 1: (0.12, 7.0, 0.80)}.get(cuadros_desde(t, corte))


@receta('FUNDIDO-BORROSO', 'CAMBIO DE PLANO CON FUNDIDO BORROSO',
        'al pasar de la persona al b-roll (y al volver), el cuadro viejo se aclara y el nuevo entra muy borroso y '
        'claro y en 2 cuadros queda nítido; el sub también entra semitransparente', 'nuevo', 'ad1', 1.6, 3.0,
        parte='B', ref='v22 FUNDIDO BORROSO (ojo: aclara 2 cuadros)',
        brolls={'graba': (br('ad1', 'graba-audio'), 0.0, W, H)})
def r_fundido_borroso(c):
    C1, C2 = 2.44, 3.98
    if C1 <= c.t < C2:
        c.img = c.broll('graba').astype(np.float32) * (1.0 / 255.0)
    op_sub = 1.0
    for corte in (C1, C2):
        f = _fase_fb(c.t, corte)
        if f:
            acl, sg, op_sub = f
            c.img = desenfocar_arr(c.img, sg) if sg > 0 else c.img
            destello(c, acl)
    sub_casa(c, op=op_sub)


# ── FIN PARTE B1 ──
