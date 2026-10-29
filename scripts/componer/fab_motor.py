# -*- coding: utf-8 -*-
"""fab_motor.py — MOTOR de MUESTRAS FABRICADAS de recursos visuales (29-10, HERRAMIENTA).

Lo usan `fab_recursos.py` (línea de comandos) y las recetas `fab_recetas_a.py` / `fab_recetas_b.py`.
Fabrica una muestra corta de un recurso (cartel, texto eventual, placa, sub, choque A/B) SOBRE un a-roll
de la casa, con su sonido, sin tocar nada entregado:

  * lee la ventana del video base con ffmpeg en STREAMING (rgb24 1080x1920 30 fps, -ss antes de -i;
    nunca el video entero en RAM), y el matte (gris) si la receta dibuja DETRÁS de la persona;
  * corre la receta sobre cada cuadro (numpy float32 0..1; sprites RGBA PREMULTIPLICADOS hechos con
    PIL/cv2: textos, cajas, íconos, imágenes, emoji 3D, cuadros de b-roll);
  * codifica por pipe (libx264 crf 19 yuv420p) y arma el audio aparte: la voz de la ventana (repetida
    por variante A/B) + los SFX de `SONIDOS/` (ya nivelados a -22 LUFS M) → AAC, mux con -c:v copy;
  * CONTRASTE: todo texto que se dibuja con `medir=` se mide contra el fondo REAL de ese cuadro
    (anillo de 7 px alrededor del glifo, DESPUÉS de la sombra; mediana de luminancia; WCAG
    (L1+0.05)/(L2+0.05)); queda el mínimo por etiqueta. Umbral 4,5 (3,0 si es MAYÚSCULA >= 50 px).
  * RAM: antes de cada muestra corre `scripts/estado/quien_frena.py`; si sale 1 espera de a 60 s
    (máx. 30 min) — regla de la casa para renderizar.
Sin zona segura (bordes 0 y 1920). Sin ventanas de consola (CREATE_NO_WINDOW).
"""
import json
import math
import os
import subprocess
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]          # EdicionClaude
DL = RAIZ.parent                                    # Downloads
FONTS = RAIZ / 'fonts'
SONIDOS = RAIZ / 'SONIDOS'
EMOJI3D = RAIZ / 'recursos' / 'emoji3d'
COMENTARIOS = DL / 'comments'
LOGO_MENTRA = DL / 'LOGO MENTRA.png'
PY_SISTEMA = 'C:/Program Files/Python312/python.exe'
W, H, FPS = 1080, 1920, 30
NOWIN = 0x08000000 if os.name == 'nt' else 0
FFMPEG = 'ffmpeg'

# ───────────────────────────── bases (a-roll de Gonza, H67 R2, FOUNDER entregado) ─────────────────────────────
_P = DL / 'FOUNDER' / 'FOUNDER-H67-R2-AUDIO-SILENCIO'


def _base(ad, top, cuello, x0, x1, frases, limpia=True):
    if limpia:   # video_concat (a-roll limpio, sin pip/b-roll/subs) + su voz + su matte
        c = _P / ad / 'edit' / '_compose'
        video, audio, alfa = c / 'video_concat.mp4', c / 'voz.wav', c / 'video_concat_alfa.mp4'
    else:        # ad1: av_nosubs_prebroll (sin subs ni b-roll) con su propio audio, sin matte
        video = _P / ad / 'edit' / 'av_nosubs_prebroll.mp4'
        audio, alfa = video, None
    return dict(video=video, audio=audio, alfa=alfa, top=top, cuello=cuello, menton=cuello - 45,
                x0=x0, x1=x1, cxc=int((x0 + x1) / 2), sub_top=cuello + 32, frases=frases)


BASES = {
    'ad6': _base('ad6', 446, 1212, 88, 840, [
        (0.00, 0.90, 'HAY MÁS DE'), (0.90, 1.84, '5000 PERSONAS'), (1.84, 2.44, 'EN ARGENTINA'),
        (2.44, 3.12, 'CON TINNITUS'), (3.12, 3.50, 'QUE ESTÁN'), (3.50, 4.08, 'VOLVIENDO'),
        (4.08, 4.62, 'A ESCUCHAR'), (4.62, 5.27, 'EL SILENCIO'), (5.27, 5.96, 'Y MUCHAS'),
        (5.96, 6.95, 'PASARON LOS 50')]),
    'ad5': _base('ad5', 488, 1202, 118, 806, [
        (0.00, 0.76, 'SI SOS MAYOR'), (0.76, 1.68, 'DE 55'), (1.68, 2.60, 'Y YA'), (2.60, 3.32, 'NI TE ACORDÁS'),
        (3.32, 3.80, 'CÓMO SUENA'), (3.80, 4.42, 'EL SILENCIO'), (4.42, 4.86, 'SIN ESE'), (4.86, 5.24, 'PITIDO'),
        (5.24, 5.91, 'EN EL OÍDO,'), (6.14, 6.60, 'QUÉDATE.')]),
    'ad3': _base('ad3', 480, 1192, 126, 800, [
        (0.00, 0.82, 'SI PARA VOS'), (0.82, 1.50, 'EL SILENCIO'), (1.50, 2.00, 'ES LO PEOR'), (2.00, 2.86, 'DEL DÍA,'),
        (2.86, 3.36, 'PORQUE AHÍ ES'), (3.36, 3.88, 'CUANDO MÁS'), (3.88, 4.54, 'SUENA EL PITIDO'),
        (4.54, 5.30, 'EN EL OÍDO,'), (5.30, 6.00, 'ESCUCHA ESTO.')]),
    'ad1': _base('ad1', 462, 1208, 94, 856, [
        (0.00, 0.68, 'UNO DE NUESTROS'), (0.68, 1.16, 'CLIENTES'), (1.16, 1.80, 'CON TINNITUS'),
        (1.80, 2.44, 'NOS MANDÓ UN'), (2.44, 3.02, 'AUDIO DE'), (3.02, 3.98, '10 SEGUNDOS.'),
        (3.98, 4.98, 'NO SE ESCUCHABA'), (4.98, 5.61, 'NADA.'), (5.61, 6.21, 'ERA SU PIEZA'),
        (6.21, 6.65, 'A LA NOCHE'), (6.65, 7.53, 'Y NOS DIJO QUE'), (7.53, 8.43, 'POR PRIMERA VEZ'),
        (8.43, 9.33, 'EN AÑOS'), (9.33, 10.09, 'NO ESCUCHABA EL'), (10.09, 10.49, 'PITIDO'),
        (10.49, 11.23, 'EN EL OÍDO.')], limpia=False),
}

FUENTES = {
    'mont-xb': 'Montserrat/static/Montserrat-ExtraBold.ttf', 'mont-black': 'Montserrat/static/Montserrat-Black.ttf',
    'mont-bold': 'Montserrat/static/Montserrat-Bold.ttf', 'mont-semi': 'Montserrat/static/Montserrat-SemiBold.ttf',
    'mont-blackit': 'Montserrat/static/Montserrat-BlackItalic.ttf',
    'mont-apretada': 'MontserratApretada/static/MontserratApretada-ExtraBold.ttf',
    'inter-reg': 'Inter/static/Inter_24pt-Regular.ttf', 'inter-semi': 'Inter/static/Inter_24pt-SemiBold.ttf',
    'inter-bold': 'Inter/static/Inter_24pt-Bold.ttf', 'inter-xb': 'Inter/static/Inter_24pt-ExtraBold.ttf',
    'inter-black': 'Inter/static/Inter_24pt-Black.ttf', 'inter-blackit': 'Inter/static/Inter_24pt-BlackItalic.ttf',
    'serif-it': 'InstrumentSerif/InstrumentSerif-Italic.ttf', 'serif': 'InstrumentSerif/InstrumentSerif-Regular.ttf',
    'dmserif': 'DMSerifDisplay/DMSerifDisplay-Regular.ttf', 'anton': 'Anton/Anton-Regular.ttf',
    'bebas': 'BebasNeue/BebasNeue-Regular.ttf', 'pacifico': 'Pacifico/Pacifico-Regular.ttf',
    'fraunces': 'Fraunces/Fraunces-VF.ttf', 'poppins': 'Poppins/Poppins-ExtraBold.ttf',
    'redhat-bold': 'RedHatDisplay/static/RedHatDisplay-Bold.ttf',
}

# ───────────────────────────── registro de recetas ─────────────────────────────
RECETAS = {}


def receta(nombre, titulo, que, tipo, base, t0, dur, parte='A', variantes=None, sfx=(), alfa=False,
           brolls=None, ref=''):
    """Registra una receta. `fn(c)` dibuja sobre c.img el cuadro de tiempo c.t (tiempo de PIEZA).
    variantes: [('A', 'como la ref'), ('B', 'como hoy')] → un solo archivo, A y después B (choques).
    sfx: [(archivo de SONIDOS, t de pieza, volumen, variante|None)].
    brolls: {nombre: (ruta, segundo de inicio en el clip, ancho, alto)} → c.broll(nombre)."""
    def deco(fn):
        RECETAS[nombre] = dict(nombre=nombre, titulo=titulo, que=que, tipo=tipo, base=base, t0=t0, dur=dur,
                               parte=parte, variantes=variantes, sfx=list(sfx), alfa=alfa,
                               brolls=brolls or {}, ref=ref, fn=fn)
        return fn
    return deco


# ───────────────────────────── curvas ─────────────────────────────
def clamp01(x):
    return 0.0 if x <= 0 else (1.0 if x >= 1 else x)


def ease_out(x):
    x = clamp01(x)
    return 1 - (1 - x) ** 3


def ease_in(x):
    x = clamp01(x)
    return x ** 3


def ease_io(x):
    x = clamp01(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def rampa(t, a, d):
    """0→1 entre a y a+d (lineal)."""
    return clamp01((t - a) / d) if d > 0 else (1.0 if t >= a else 0.0)


def envolvente(t, a, b, fin=0.1, fout=0.1):
    """Opacidad de algo visible entre a y b con fundidos de entrada/salida (0 fuera)."""
    if t < a or t >= b:
        return 0.0
    v = 1.0
    if fin > 0:
        v = min(v, (t - a) / fin)
    if fout > 0:
        v = min(v, (b - t) / fout)
    return clamp01(v)


def pop(t, a, d=0.22, sobre=1.14, desde=0.0):
    """Escala con rebote: desde → sobre → 1 en d segundos."""
    x = (t - a) / d
    if x <= 0:
        return desde
    if x >= 1:
        return 1.0
    if x < 0.6:
        return desde + (sobre - desde) * ease_out(x / 0.6)
    return sobre + (1 - sobre) * ease_io((x - 0.6) / 0.4)


def cuadros_desde(t, a):
    return int(math.floor((t - a) * FPS + 1e-4))


# ───────────────────────────── sprites ─────────────────────────────
class Spr:
    """Sprite RGBA premultiplicado (float32 0..1). base = línea de base (texto); mask/color = para medir."""
    __slots__ = ('rgb', 'a', 'w', 'h', 'base', 'mask', 'color', 'ink', 'txt', 'px', 'off')

    def __init__(self, rgb, a, base=0, mask=None, color=None):
        self.rgb, self.a = rgb, a
        self.h, self.w = a.shape
        self.base, self.mask, self.color = base, mask, color
        self.ink = (0, 0, self.w, self.h)
        self.txt, self.px, self.off = '', 0, 0


def de_rgba(arr_u8):
    arr = arr_u8.astype(np.float32) / 255.0
    a = np.ascontiguousarray(arr[..., 3])
    return Spr(np.ascontiguousarray(arr[..., :3] * a[..., None]), a)


def de_pil(im):
    return de_rgba(np.asarray(im.convert('RGBA')))


def hexrgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


_FC, _SC = {}, {}


def fuente(alias, px, var=None):
    key = (alias, int(round(px)), tuple(sorted(var.items())) if var else None)
    f = _FC.get(key)
    if f is None:
        f = ImageFont.truetype(str(FONTS / FUENTES[alias]), int(round(px)))
        if var:
            try:
                vals = []
                for e in f.get_variation_axes():
                    nom = e.get('name', b'')
                    nom = (nom.decode('latin-1', 'ignore') if isinstance(nom, bytes) else str(nom)).lower()
                    v = e.get('default', e['minimum'])
                    for k, val in var.items():
                        kk = k.lower()
                        if ((kk == 'wght' and 'weight' in nom) or (kk == 'opsz' and 'optical' in nom)
                                or (kk == 'soft' and 'soft' in nom) or (kk == 'wonk' and 'wonk' in nom)):
                            v = max(e['minimum'], min(e['maximum'], val))
                    vals.append(v)
                f.set_variation_by_axes(vals)
            except Exception:
                pass
        _FC[key] = f
    return f


def texto(txt, alias='mont-xb', px=64, color=(255, 255, 255), tracking=0, var=None):
    """Sprite de UN renglón. base = y de la línea de base dentro del sprite; ink = caja de tinta."""
    color = tuple(color[:3])
    key = ('t', txt, alias, int(round(px)), color, tracking, tuple(sorted(var.items())) if var else None)
    s = _SC.get(key)
    if s is not None:
        return s
    f = fuente(alias, px, var)
    pad = 8
    l, t, r, b = f.getbbox(txt or ' ', anchor='ls')
    if tracking:
        xs, x = [], 0.0
        for ch in txt:
            xs.append(x)
            x += f.getlength(ch) + tracking
        ancho = x - tracking
        w = int(math.ceil(ancho + 2 * pad - min(l, 0) + abs(tracking) + 4))
    else:
        w = int(math.ceil(r - l + 2 * pad))
    h = int(math.ceil(b - t + 2 * pad))
    im = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(im)
    ox, oy = pad - min(l, 0) if tracking else pad - l, pad - t
    if tracking:
        for ch, xx in zip(txt, xs):
            d.text((ox + xx, oy), ch, font=f, fill=255, anchor='ls')
    else:
        d.text((ox, oy), txt, font=f, fill=255, anchor='ls')
    m = np.asarray(im, np.float32) / 255.0
    rgb = m[..., None] * (np.array(color, np.float32) / 255.0)
    s = Spr(rgb, m, base=oy, mask=m, color=color)
    ys, xs_ = np.nonzero(m > 0.4)
    if len(xs_):
        s.ink = (int(xs_.min()), int(ys.min()), int(xs_.max()) + 1, int(ys.max()) + 1)
    s.txt, s.px = txt, px
    _SC[key] = s
    return s


def alto_mayus(alias, px):
    """Alto de la mayúscula (tinta de 'H') en px."""
    s = texto('H', alias, px)
    return s.ink[3] - s.ink[1]


def ancho_tinta(s):
    return s.ink[2] - s.ink[0]


def caja(w, h, r=0, color=(255, 255, 255), alfa=1.0, borde=0, borde_color=None, borde_alfa=1.0, sup=3):
    """Caja redondeada antialias (supersample). Sin relleno: alfa=0 + borde."""
    key = ('c', int(w), int(h), int(r), tuple(color[:3]), round(alfa, 3), int(borde),
           tuple(borde_color[:3]) if borde_color else None, round(borde_alfa, 3))
    s = _SC.get(key)
    if s is not None:
        return s
    W2, H2 = int(w) * sup, int(h) * sup
    im = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if alfa > 0:
        d.rounded_rectangle([0, 0, W2 - 1, H2 - 1], radius=int(r * sup), fill=tuple(color[:3]) + (int(255 * alfa),))
    if borde > 0:
        bc = tuple((borde_color or color)[:3]) + (int(255 * borde_alfa),)
        if alfa > 0:
            lay = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
            ImageDraw.Draw(lay).rounded_rectangle([0, 0, W2 - 1, H2 - 1], radius=int(r * sup), outline=bc,
                                                  width=int(borde * sup))
            im = Image.alpha_composite(im, lay)
        else:
            d.rounded_rectangle([0, 0, W2 - 1, H2 - 1], radius=int(r * sup), outline=bc, width=int(borde * sup))
    im = im.resize((int(w), int(h)), Image.LANCZOS)
    s = de_pil(im)
    _SC[key] = s
    return s


def imagen(ruta, ancho=None, alto=None, radio=0, sombra=False):
    key = ('i', str(ruta), ancho, alto, radio)
    s = _SC.get(key)
    if s is not None:
        return s
    im = Image.open(ruta).convert('RGBA')
    if ancho and not alto:
        alto = int(round(im.height * ancho / im.width))
    elif alto and not ancho:
        ancho = int(round(im.width * alto / im.height))
    if ancho:
        im = im.resize((int(ancho), int(alto)), Image.LANCZOS)
    if radio:
        m = Image.new('L', (im.width * 3, im.height * 3), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, m.width - 1, m.height - 1], radius=radio * 3, fill=255)
        m = m.resize(im.size, Image.LANCZOS)
        a = np.minimum(np.asarray(im)[..., 3], np.asarray(m))
        arr = np.asarray(im).copy()
        arr[..., 3] = a
        im = Image.fromarray(arr, 'RGBA')
    s = de_pil(im)
    _SC[key] = s
    return s


def emoji(nombre, px):
    return imagen(EMOJI3D / f'{nombre}.png', ancho=int(px), alto=int(px))


def trazo(puntos, grosor, color, prog=1.0, alfa=1.0, cierre_redondo=True):
    """Polilínea antialias dibujada hasta `prog` (0..1 de su largo). Devuelve (Spr, x0, y0) en coords de cuadro."""
    pts = [(float(x), float(y)) for x, y in puntos]
    largos = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    total = sum(largos) or 1.0
    falta = total * clamp01(prog)
    vis = [pts[0]]
    for i, L in enumerate(largos):
        if falta <= 0:
            break
        if falta >= L:
            vis.append(pts[i + 1])
            falta -= L
        else:
            f = falta / L
            vis.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f))
            falta = 0
    if len(vis) < 2:
        return None, 0, 0
    g = int(math.ceil(grosor)) + 4
    xs = [p[0] for p in vis]
    ys = [p[1] for p in vis]
    x0, y0 = int(min(xs)) - g, int(min(ys)) - g
    w, h = int(max(xs)) - x0 + g + 1, int(max(ys)) - y0 + g + 1
    sup = 3
    im = Image.new('RGBA', (w * sup, h * sup), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = tuple(color[:3]) + (int(255 * alfa),)
    vv = [((x - x0) * sup, (y - y0) * sup) for x, y in vis]
    d.line(vv, fill=col, width=int(grosor * sup), joint='curve')
    if cierre_redondo:
        rr = grosor * sup / 2
        for (x, y) in (vv[0], vv[-1]):
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col)
    im = im.resize((w, h), Image.LANCZOS)
    return de_pil(im), x0, y0


def curva_bezier(p0, p1, p2, p3=None, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        if p3 is None:
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
        else:
            x = ((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0])
            y = ((1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1])
        out.append((x, y))
    return out


def transformar(s, escala=1.0, rot=0.0, blur=0.0, pivote=None, blur_y=0.0):
    """Escala/rota/desenfoca un sprite. Devuelve (sprite, (x, y) del pivote en el sprite nuevo)."""
    pvx, pvy = pivote if pivote else (s.w / 2, s.h / 2)
    if abs(escala - 1) < 1e-3 and abs(rot) < 1e-3 and blur < 0.3 and blur_y < 0.3:
        return s, (pvx, pvy)
    escala = max(escala, 0.01)
    ang = math.radians(rot)
    ca, sa = abs(math.cos(ang)), abs(math.sin(ang))
    nw, nh = (s.w * ca + s.h * sa) * escala, (s.w * sa + s.h * ca) * escala
    p = int(math.ceil(3 * max(blur, blur_y))) + 4
    ow, oh = int(math.ceil(nw)) + 2 * p, int(math.ceil(nh)) + 2 * p
    M = cv2.getRotationMatrix2D((s.w / 2, s.h / 2), rot, escala)
    M[0, 2] += ow / 2 - s.w / 2
    M[1, 2] += oh / 2 - s.h / 2
    rgb = cv2.warpAffine(s.rgb, M, (ow, oh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    a = cv2.warpAffine(s.a, M, (ow, oh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    if blur >= 0.3 or blur_y >= 0.3:
        bx, by = max(blur, 0.01), max(blur_y if blur_y else blur, 0.01)
        rgb = cv2.GaussianBlur(rgb, (0, 0), sigmaX=bx, sigmaY=by)
        a = cv2.GaussianBlur(a, (0, 0), sigmaX=bx, sigmaY=by)
    t = Spr(rgb, a, color=s.color)
    npx = M[0, 0] * pvx + M[0, 1] * pvy + M[0, 2]
    npy = M[1, 0] * pvx + M[1, 1] * pvy + M[1, 2]
    return t, (npx, npy)


SOMBRAS = {   # la «nube» de la casa y variantes
    'nube': dict(dil=6, sigma=16, op=0.55, dy=4),
    'fuerte': dict(dil=8, sigma=12, op=0.85, dy=3),
    'suave': dict(dil=3, sigma=9, op=0.40, dy=3),
    'dura': dict(dil=0, sigma=2.5, op=0.55, dy=6),
    'glow': dict(dil=4, sigma=18, op=0.9, dy=0),
}
_SH = {}


def sombra_de(s, dil=6, sigma=16, op=0.55, dy=4, color=(0, 0, 0)):
    key = (id(s), dil, sigma, op, tuple(color))
    t = _SH.get(key)
    if t is not None:
        return t
    p = int(dil + 3 * sigma + 2)
    a = np.pad(s.a, p)
    if dil > 0:
        a = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * dil + 1, 2 * dil + 1)))
    if sigma > 0:
        a = cv2.GaussianBlur(a, (0, 0), sigma)
    a = np.clip(a * op, 0, 1).astype(np.float32)
    t = Spr(np.ascontiguousarray(a[..., None] * (np.array(color, np.float32) / 255.0)), a)
    t.off = p
    _SH[key] = t
    return t


# ───────────────────────────── componer sobre el cuadro ─────────────────────────────
def pegar(img, s, x, y, op=1.0, m=None):
    """Pega un sprite premultiplicado con su esquina sup-izq en (x, y). m = máscara extra (H,W) 0..1."""
    if s is None or op <= 0.002:
        return
    x, y = int(round(x)), int(round(y))
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(img.shape[1], x + s.w), min(img.shape[0], y + s.h)
    if x0 >= x1 or y0 >= y1:
        return
    sx, sy = x0 - x, y0 - y
    a = s.a[sy:sy + y1 - y0, sx:sx + x1 - x0]
    rgb = s.rgb[sy:sy + y1 - y0, sx:sx + x1 - x0]
    if op < 0.999:
        a = a * op
        rgb = rgb * op
    if m is not None:
        mm = m[y0:y1, x0:x1]
        a = a * mm
        rgb = rgb * mm[..., None]
    reg = img[y0:y1, x0:x1]
    reg *= (1.0 - a)[..., None]
    reg += rgb


def _lum(rgb):
    c = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def lum_color(col):
    return float(_lum(np.array(col[:3], np.float32).reshape(1, 3) / 255.0)[0])


_ANILLO = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))


def medir_contraste(c, s, x, y, etiqueta, umbral=None):
    if s.mask is None or s.color is None:
        return
    x, y = int(round(x)), int(round(y))
    p = 8
    g = np.pad((s.mask > 0.5).astype(np.uint8), p)
    ring = cv2.dilate(g, _ANILLO) & (1 - g)
    X0, Y0 = x - p, y - p
    x0, y0, x1, y1 = max(0, X0), max(0, Y0), min(W, X0 + g.shape[1]), min(H, Y0 + g.shape[0])
    if x0 >= x1 or y0 >= y1:
        return
    r = ring[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0].astype(bool)
    if r.sum() < 20:
        return
    lf = float(np.median(_lum(np.clip(c.img[y0:y1, x0:x1][r], 0, 1))))
    lt = lum_color(s.color)
    ratio = (max(lf, lt) + 0.05) / (min(lf, lt) + 0.05)
    if umbral is None:
        umbral = 3.0 if (s.txt and s.txt.upper() == s.txt and any(ch.isalpha() for ch in s.txt) and s.px >= 50) else 4.5
    prev = c.medidas.get(etiqueta)
    # queda el PEOR por margen (ratio ÷ umbral), no el ratio más bajo: en una etiqueta con tamaños mezclados
    # (DOS PESOS: 46 px → 4,5 y 64 px MAYÚSCULA → 3,0) el más bajo podía tapar un rojo del otro umbral (29-10)
    if prev is None or ratio / umbral < prev[0] / prev[1]:
        c.medidas[etiqueta] = (round(ratio, 2), umbral, s.txt)


def poner_texto(c, s, cx, cy, op=1.0, escala=1.0, rot=0.0, blur=0.0, sombra='nube', detras=False, medir=None,
                umbral=None, blur_y=0.0, sombra_color=(0, 0, 0)):
    """Dibuja un texto con el CENTRO DE SU TINTA en (cx, cy): sombra → medida → relleno.
    Devuelve la caja de tinta (x0, y0, x1, y1) en coords del cuadro (sin rotación)."""
    if op <= 0.002:
        return None
    ix0, iy0, ix1, iy1 = s.ink
    pvx, pvy = (ix0 + ix1) / 2, (iy0 + iy1) / 2
    m = (1.0 - c.matte) if (detras and c.matte is not None) else None
    if sombra:
        sp = dict(SOMBRAS[sombra]) if isinstance(sombra, str) else dict(sombra)
        dy = sp.pop('dy', 0)
        sh = sombra_de(s, color=sombra_color, **sp)
        sh2, (qx, qy) = transformar(sh, escala, rot, blur, pivote=(pvx + sh.off, pvy + sh.off), blur_y=blur_y)
        pegar(c.img, sh2, cx - qx, cy - qy + dy * escala, op, m)
    s2, (qx, qy) = transformar(s, escala, rot, blur, pivote=(pvx, pvy), blur_y=blur_y)
    x, y = cx - qx, cy - qy
    # se mide quieto o sólo GIRADO (escala ~1, sin desenfoque): el alfa girado hace de máscara
    if medir and op >= 0.95 and c.k % 2 == 0 and blur < 0.3 and blur_y < 0.3 and abs(escala - 1) < 0.02:
        if s2 is not s:
            s2.mask, s2.color, s2.txt, s2.px = s2.a, s.color, s.txt, s.px
        medir_contraste(c, s2, x, y, medir, umbral)
    pegar(c.img, s2, x, y, op, m)
    return (cx - (pvx - ix0) * escala, cy - (pvy - iy0) * escala, cx + (ix1 - pvx) * escala, cy + (iy1 - pvy) * escala)


def cy_de_base(s, base_y):
    """cy (centro de tinta) para que la línea de base del texto quede en base_y."""
    return base_y - s.base + (s.ink[1] + s.ink[3]) / 2


def poner_sprite(c, s, cx, cy, op=1.0, escala=1.0, rot=0.0, blur=0.0, detras=False, sombra=None):
    """Imagen/caja centrada en (cx, cy) con transformaciones; sombra opcional (dict de SOMBRAS)."""
    m = (1.0 - c.matte) if (detras and c.matte is not None) else None
    if sombra:
        sp = dict(SOMBRAS[sombra]) if isinstance(sombra, str) else dict(sombra)
        dy = sp.pop('dy', 0)
        sh = sombra_de(s, **sp)
        sh2, (qx, qy) = transformar(sh, escala, rot, blur, pivote=(s.w / 2 + sh.off, s.h / 2 + sh.off))
        pegar(c.img, sh2, cx - qx, cy - qy + dy * escala, op, m)
    s2, (qx, qy) = transformar(s, escala, rot, blur)
    pegar(c.img, s2, cx - qx, cy - qy, op, m)


def poner_cuadro(c, fr_u8, x, y, op=1.0, radio=0):
    """Pega un cuadro de video (uint8 HxWx3) en (x, y), con esquinas redondeadas opcionales."""
    h, w = fr_u8.shape[:2]
    rgb = fr_u8.astype(np.float32) / 255.0
    if radio:
        m = caja(w, h, radio, (255, 255, 255)).a
    else:
        m = np.ones((h, w), np.float32)
    s = Spr(rgb * m[..., None], m)
    pegar(c.img, s, x, y, op)


# ── efectos de cuadro entero ──
def zoom(c, s, cx=540, cy=960):
    if abs(s - 1) < 1e-3:
        return
    M = np.float32([[s, 0, cx - s * cx], [0, s, cy - s * cy]])
    c.img = cv2.warpAffine(c.img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if c.matte is not None:
        c.matte = cv2.warpAffine(c.matte, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def desenfocar_arr(a, sigma):
    """Desenfoque de un arreglo (por reducción si sigma > 6: rápido y sin bandas)."""
    if sigma < 0.3:
        return a
    if sigma > 6:
        f = 4
        ch, cw = max(1, a.shape[0] // f), max(1, a.shape[1] // f)
        sm = cv2.resize(a, (cw, ch), interpolation=cv2.INTER_AREA)
        sm = cv2.GaussianBlur(sm, (0, 0), sigma / f)
        return cv2.resize(sm, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_LINEAR)
    return cv2.GaussianBlur(a, (0, 0), sigma)


def desenfocar(c, sigma, region=None):
    if sigma < 0.3:
        return
    _bl = lambda a: desenfocar_arr(a, sigma)  # noqa: E731
    if region is None:
        c.img = _bl(c.img)
    else:
        x0, y0, x1, y1 = [int(v) for v in region]
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        c.img[y0:y1, x0:x1] = _bl(np.ascontiguousarray(c.img[y0:y1, x0:x1]))


def oscurecer(c, f):
    if f > 0:
        c.img *= (1 - f)


def tenir(c, color, f):
    if f > 0:
        col = np.array(color, np.float32) / 255.0
        c.img = c.img * (1 - f) + col * f


def blanco_negro(c, f=1.0):
    if f > 0:
        g = (0.299 * c.img[..., 0] + 0.587 * c.img[..., 1] + 0.114 * c.img[..., 2])[..., None]
        c.img = c.img * (1 - f) + g * f


_VIN = {}


def vineta(c, fuerza=0.5, radio=0.75):
    key = (round(radio, 3),)
    m = _VIN.get(key)
    if m is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 1.4142
        m = np.clip((d - radio * 0.55) / (1 - radio * 0.55), 0, 1) ** 1.6
        _VIN[key] = m.astype(np.float32)
    c.img *= (1 - fuerza * m)[..., None]


def luz_calida(c, f, lado='der'):
    """LUZ (light-leak cálido) — sólo para las muestras de choque/LUZ."""
    if f <= 0:
        return
    key = ('luz', lado)
    m = _VIN.get(key)
    if m is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        cx = W * (1.05 if lado == 'der' else -0.05)
        d = np.sqrt(((xx - cx) / W) ** 2 + ((yy - H * 0.35) / H) ** 2)
        m = np.clip(1.2 - d * 1.6, 0, 1).astype(np.float32)
        _VIN[key] = m
    col = np.array([1.0, 0.62, 0.25], np.float32)
    c.img = 1 - (1 - c.img) * (1 - (m * f)[..., None] * col)


def destello(c, f):
    if f > 0:
        c.img = c.img * (1 - f) + f


def vidrio(c, x, y, w, h, r=36, sigma=22, tinte=(255, 255, 255), alfa=0.18, borde_alfa=0.35):
    """Panel de vidrio esmerilado: desenfoca el cuadro adentro de la caja + tinte + borde fino."""
    x, y, w, h = int(x), int(y), int(w), int(h)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x0 >= x1 or y0 >= y1:
        return
    reg = np.ascontiguousarray(c.img[y0:y1, x0:x1])
    f = 4
    sm = cv2.resize(reg, (max(1, (x1 - x0) // f), max(1, (y1 - y0) // f)), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), sigma / f)
    bl = cv2.resize(sm, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
    col = np.array(tinte, np.float32) / 255.0
    bl = bl * (1 - alfa) + col * alfa
    m = caja(w, h, r, (255, 255, 255)).a[y0 - y:y1 - y, x0 - x:x1 - x][..., None]
    c.img[y0:y1, x0:x1] = reg * (1 - m) + bl * m
    if borde_alfa > 0:
        pegar(c.img, caja(w, h, r, (255, 255, 255), alfa=0, borde=2, borde_color=(255, 255, 255),
                          borde_alfa=borde_alfa), x, y)


_RAYAS = {}


def rayas(c, f, desplaz=0.0, ang=25, color=(1.0, 0.78, 0.5)):
    """Rayas de luz diagonales (perfil 1-D de gaussianas, inclinadas `ang` grados de la vertical), mezcla
    SCREEN cálida; `desplaz` en px las corre (p. ej. 120 px por cuadro). Es LUZ: sólo muestras/choques."""
    if f <= 0:
        return
    e = _RAYAS.get(ang)
    if e is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        th = math.radians(ang)
        u = xx * math.cos(th) + yy * math.sin(th)
        u -= u.min()
        L = int(u.max()) + 4000
        rng = np.random.default_rng(7)
        prof = np.zeros(L, np.float32)
        xs = np.arange(L, dtype=np.float32)
        for _ in range(L // 90):
            m0, sd, amp = rng.uniform(0, L), rng.uniform(4, 40), rng.uniform(0.25, 1.0)
            lo, hi = int(max(0, m0 - 4 * sd)), int(min(L, m0 + 4 * sd))
            prof[lo:hi] += amp * np.exp(-0.5 * ((xs[lo:hi] - m0) / sd) ** 2)
        e = _RAYAS[ang] = (u.astype(np.int32), np.clip(prof, 0, 1), L)
    ui, prof, L = e
    m = prof[(ui + int(desplaz)) % L]
    col = np.array(color, np.float32)
    c.img = 1 - (1 - c.img) * (1 - (m * f)[..., None] * col)


def poner_tarjeta_video(c, fr_u8, cx, cy, radio=22, op=1.0, escala=1.0, rot=0.0, sombra='nube', borde=0,
                        borde_color=(255, 255, 255)):
    """Un cuadro de video (uint8) como TARJETA centrada en (cx, cy): esquinas redondeadas, escala/giro y sombra
    CACHEADA (la de una caja del mismo tamaño: nunca la de un sprite que nace en cada cuadro)."""
    if op <= 0.002:
        return
    h, w = fr_u8.shape[:2]
    base = caja(w, h, radio, (255, 255, 255))
    if sombra:
        sp = dict(SOMBRAS[sombra]) if isinstance(sombra, str) else dict(sombra)
        dy = sp.pop('dy', 0)
        sh = sombra_de(base, **sp)
        sh2, (qx, qy) = transformar(sh, escala, rot, 0, pivote=(w / 2 + sh.off, h / 2 + sh.off))
        pegar(c.img, sh2, cx - qx, cy - qy + dy * escala, op)
    m = base.a
    s = Spr((fr_u8.astype(np.float32) * (1.0 / 255.0)) * m[..., None], m)
    s2, (qx, qy) = transformar(s, escala, rot)
    pegar(c.img, s2, cx - qx, cy - qy, op)
    if borde:
        b = caja(w, h, radio, borde_color, alfa=0, borde=borde, borde_color=borde_color)
        b2, (qx, qy) = transformar(b, escala, rot)
        pegar(c.img, b2, cx - qx, cy - qy, op)


def dibujo(clave, px, fn, color=(28, 28, 30)):
    """Ícono PLANO dibujado con PIL a 4x (fn(d, n) dibuja en blanco sobre un lienzo n x n) → Spr cacheado."""
    key = ('dib', clave, int(px), tuple(color[:3]))
    s = _SC.get(key)
    if s is not None:
        return s
    n = int(px) * 4
    im = Image.new('L', (n, n), 0)
    fn(ImageDraw.Draw(im), n)
    im = im.resize((int(px), int(px)), Image.LANCZOS)
    m = np.asarray(im, np.float32) / 255.0
    s = Spr(np.ascontiguousarray(m[..., None] * (np.array(color[:3], np.float32) / 255.0)), m)
    _SC[key] = s
    return s


def _campana(d, n):
    cx = n / 2
    d.ellipse([cx - 0.07 * n, 0.06 * n, cx + 0.07 * n, 0.20 * n], fill=255)                      # asa
    d.ellipse([cx - 0.27 * n, 0.14 * n, cx + 0.27 * n, 0.62 * n], fill=255)                      # cúpula
    d.polygon([(cx - 0.27 * n, 0.38 * n), (cx + 0.27 * n, 0.38 * n), (cx + 0.38 * n, 0.72 * n),
               (cx - 0.38 * n, 0.72 * n)], fill=255)                                             # falda
    d.rounded_rectangle([cx - 0.43 * n, 0.69 * n, cx + 0.43 * n, 0.78 * n], radius=int(0.045 * n), fill=255)
    d.ellipse([cx - 0.09 * n, 0.78 * n, cx + 0.09 * n, 0.94 * n], fill=255)                      # badajo


def campana_plana(px=124, color=(28, 28, 30)):
    return dibujo('campana', px, _campana, color)


_ESTAT = {}


def estatico(clave, fn):
    """Cachea algo que se arma UNA vez por corrida (fondos, ondas, discos)."""
    v = _ESTAT.get(clave)
    if v is None:
        v = _ESTAT[clave] = fn()
    return v


# ───────────────────────────── el sub de la casa ─────────────────────────────
SUB_ALIAS, SUB_PX = 'mont-xb', 64


def frase_en(base_id, t):
    for a, b, txt in BASES[base_id]['frases']:
        if a <= t < b:
            return a, b, txt
    return None


def entrada_desenfoque(t, a, n=4, blur0=7.0):
    """Fundido + desenfoque de n cuadros desde a → (op, blur)."""
    k = cuadros_desde(t, a)
    if k >= n - 1:
        return 1.0, 0.0
    if k < 0:
        return 0.0, 0.0
    f = (k + 1) / n
    return f, blur0 * (1 - f) / (1 - 1 / n)


def sub_casa(c, px=SUB_PX, alias=SUB_ALIAS, color=(255, 255, 255), top=None, entrada=None, op=1.0,
             medir='sub', sombra='nube', cx=540, quitar=(), txt=None):
    """El sub estándar de la casa (frase del momento, MAYÚSCULA, nube), PEGADO bajo el cuello
    (tope de la mayúscula = cuello + 32). quitar = tramos (a, b) donde NO va (lo reemplaza un eventual).
    txt = otro texto en vez de la frase del momento (p. ej. la frase cortada antes de un eventual)."""
    for a, b in quitar:
        if a <= c.t < b:
            return None
    f = frase_en(c.base_id, c.t)
    if not f:
        return None
    a, b, txt = f if txt is None else (f[0], f[1], txt)
    s = texto(txt, alias, px, color)
    top = c.B['sub_top'] if top is None else top
    base_y = top + alto_mayus(alias, px)
    blur = 0.0
    if entrada == 'desenfoque':
        op2, blur = entrada_desenfoque(c.t, a)
        op *= op2
    return poner_texto(c, s, cx, cy_de_base(s, base_y), op=op, blur=blur, sombra=sombra, medir=medir)


def fila(c, items, cx, base_y, gap=None, op=1.0, blur=0.0, sombra='nube', medir=None, detras=False,
         alinear='centro', ops=None, escala=1.0):
    """Palabras en UNA línea de base, centradas en cx (alinear='izq' → borde izq en cx; 'der' → borde der en cx).
    items = [(texto, alias, px, color)]; ops = opacidad por palabra (la fila no salta: se ubica con TODAS).
    Devuelve la caja de tinta de cada palabra (coords de cuadro)."""
    sprs = [texto(t, a, p, col) for t, a, p, col in items]
    if gap is None:
        gap = 0.27 * min(p for _, _, p, _ in items)
    anchos = [s.ink[2] - s.ink[0] for s in sprs]
    total = sum(anchos) + gap * (len(sprs) - 1)
    x = {'centro': cx - total / 2, 'izq': cx, 'der': cx - total}[alinear]
    cajas = []
    for i, (s, wv) in enumerate(zip(sprs, anchos)):
        o = op * (ops[i] if ops is not None else 1.0)
        cajas.append(poner_texto(c, s, x + wv / 2, cy_de_base(s, base_y), op=o, blur=blur, sombra=sombra,
                                 medir=medir, detras=detras, escala=escala) if o > 0.002 else None)
        x += wv + gap
    return cajas


def ancho_fila(items, gap=None):
    sprs = [texto(t, a, p, col) for t, a, p, col in items]
    if gap is None:
        gap = 0.27 * min(p for _, _, p, _ in items)
    return sum(s.ink[2] - s.ink[0] for s in sprs) + gap * (len(sprs) - 1)


def union(*cajas):
    cs = [b for b in cajas if b]
    return (min(b[0] for b in cs), min(b[1] for b in cs), max(b[2] for b in cs), max(b[3] for b in cs))


def marco_seleccion(c, caja_tinta, color, op=1.0, pad=18, grosor=4, manija=18, escala=1.0):
    """Caja de SELECCIÓN estilo Canva/Figma: marco fino SIN relleno + manijas cuadradas en las esquinas."""
    if op <= 0.002 or not caja_tinta:
        return
    x0, y0, x1, y1 = caja_tinta
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w, h = (x1 - x0 + 2 * pad) * escala, (y1 - y0 + 2 * pad) * escala
    X0, Y0 = cx - w / 2, cy - h / 2
    pegar(c.img, caja(w, h, 0, color, alfa=0, borde=grosor, borde_color=color), X0, Y0, op)
    m = caja(manija, manija, 3, (255, 255, 255), alfa=1, borde=3, borde_color=color)
    for hx, hy in ((X0, Y0), (X0 + w, Y0), (X0, Y0 + h), (X0 + w, Y0 + h)):
        pegar(c.img, m, hx - manija / 2, hy - manija / 2, op)
    return (X0, Y0, X0 + w, Y0 + h)


def etiqueta_variante(c, letra, texto_):
    s = texto(f'{letra} · {texto_}', 'inter-bold', 34, (255, 255, 255))
    w = ancho_tinta(s) + 40
    pegar(c.img, caja(w, 62, 31, (0, 0, 0), alfa=0.62), 28, 28)
    poner_texto(c, s, 28 + w / 2, 28 + 31, sombra=None)


def halo(c, s, cx, cy, color, op=1.0, dil=4, sigma=18, escala=1.0, detras=False):
    """Sólo el HALO (glow de color) de un texto centrado como poner_texto; va ANTES de la sombra y el relleno."""
    if op <= 0.002:
        return
    ix0, iy0, ix1, iy1 = s.ink
    pvx, pvy = (ix0 + ix1) / 2, (iy0 + iy1) / 2
    sh = sombra_de(s, dil=dil, sigma=sigma, op=1.0, color=color)
    sh2, (qx, qy) = transformar(sh, escala, 0, 0, pivote=(pvx + sh.off, pvy + sh.off))
    m = (1.0 - c.matte) if (detras and c.matte is not None) else None
    pegar(c.img, sh2, cx - qx, cy - qy, op, m)


def recortar(s, x0=0, x1=None, y0=0, y1=None):
    """Sub-sprite (columnas x0:x1, filas y0:y1) — para revelar un texto de a poco (no se mide)."""
    x1 = s.w if x1 is None else max(0, min(s.w, int(x1)))
    y1 = s.h if y1 is None else max(0, min(s.h, int(y1)))
    x0, y0 = max(0, int(x0)), max(0, int(y0))
    if x1 <= x0 or y1 <= y0:
        return None
    return Spr(np.ascontiguousarray(s.rgb[y0:y1, x0:x1]), np.ascontiguousarray(s.a[y0:y1, x0:x1]))


def poner_texto_banda(c, s, cx, cy, y0, y1, dy=0.0, op=1.0, sombra='nube', medir=None):
    """Texto centrado en (cx, cy + dy) que SÓLO se ve dentro de la banda horizontal y0..y1 (SUBE CON MÁSCARA).
    Con dy = 0 y op >= 0,95 se mide igual que poner_texto."""
    if op <= 0.002:
        return None
    if abs(dy) < 0.5:
        return poner_texto(c, s, cx, cy, op=op, sombra=sombra, medir=medir)
    m = np.zeros((H, W), np.float32)
    m[max(0, int(y0)):max(0, min(H, int(y1))), :] = 1.0
    ix0, iy0, ix1, iy1 = s.ink
    pvx, pvy = (ix0 + ix1) / 2, (iy0 + iy1) / 2
    if sombra:
        sp = dict(SOMBRAS[sombra]) if isinstance(sombra, str) else dict(sombra)
        sdy = sp.pop('dy', 0)
        sh = sombra_de(s, **sp)
        pegar(c.img, sh, cx - pvx - sh.off, cy + dy - pvy - sh.off + sdy, op, m)
    pegar(c.img, s, cx - pvx, cy + dy - pvy, op, m)
    return None


def tras_zoom(y, s, cy=800):
    """Dónde queda una altura y del cuadro después de zoom(s) centrado en cy."""
    return cy + s * (y - cy)


def probar(nombre, paso=3):
    """Corre la receta EN SECO (cuadro gris, matte elíptico, b-roll gris), cada `paso` cuadros: caza errores
    de código sin leer video, sin codificar y sin RAM. Devuelve ms por cuadro."""
    R = RECETAS[nombre]
    n = int(round(R['dur'] * FPS))
    fondo = np.full((H, W, 3), 0.35, np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    mat = ((((xx - 515) / 230.0) ** 2 + ((yy - 800) / 330.0) ** 2) <= 1).astype(np.float32)
    t0, m = time.time(), 0
    for letra, rot in (R['variantes'] or [(None, None)]):
        c = Ctx(R, letra)
        c.broll = lambda nom, _R=R: np.full((_R['brolls'][nom][3], _R['brolls'][nom][2], 3), 90, np.uint8)
        for k in range(0, n, paso):
            c.k, c.tl = k, k / FPS
            c.t = R['t0'] + c.tl
            c.img = fondo.copy()
            c.matte = mat.copy() if R['alfa'] else None
            R['fn'](c)
            if letra:
                etiqueta_variante(c, letra, rot)
            m += 1
    return round((time.time() - t0) * 1000 / max(1, m), 1)


# ───────────────────────────── lectura / escritura / audio ─────────────────────────────
class Lector:
    def __init__(self, ruta, ss, dur, w=W, h=H, gris=False, loop=False):
        vf = f'scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={FPS}'
        cmd = [FFMPEG, '-v', 'error']
        if loop:
            cmd += ['-stream_loop', '-1']
        cmd += ['-ss', f'{max(0.0, ss):.3f}', '-i', str(ruta), '-t', f'{dur + 0.5:.3f}', '-an', '-vf', vf,
                '-f', 'rawvideo', '-pix_fmt', 'gray' if gris else 'rgb24', '-']
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, creationflags=NOWIN,
                                  bufsize=w * h * 3 * 2)
        self.n = w * h * (1 if gris else 3)
        self.shape = (h, w) if gris else (h, w, 3)
        self.ult = np.zeros(self.shape, np.uint8)

    def sig(self):
        b = self.p.stdout.read(self.n)
        if b is not None and len(b) == self.n:
            self.ult = np.frombuffer(b, np.uint8).reshape(self.shape)
        return self.ult

    def cerrar(self):
        try:
            self.p.stdout.close()
        except Exception:
            pass
        try:
            self.p.kill()
            self.p.wait(timeout=5)
        except Exception:
            pass


class Ctx:
    def __init__(self, R, var):
        self.R, self.var = R, var
        self.base_id = R['base']
        self.B = BASES[R['base']]
        self.img = None
        self.matte = None
        self.k, self.t, self.tl = 0, 0.0, 0.0
        self.medidas = {}
        self.estado = {}
        self._br = {}

    def broll(self, nombre):
        e = self._br.get(nombre)
        if e is None:
            ruta, ss, w, h = self.R['brolls'][nombre]
            lec = Lector(ruta, ss, self.R['dur'] + 1, w=w, h=h, loop=True)
            e = self._br[nombre] = [lec, self.k - 1, None]
        lec, ultk, fr = e
        while ultk < self.k:
            fr = lec.sig()
            ultk += 1
        e[1], e[2] = ultk, fr
        return fr

    def cerrar(self):
        for e in self._br.values():
            e[0].cerrar()
        self._br = {}


def esperar_ram(max_min=30, log=print):
    qf = RAIZ / 'scripts' / 'estado' / 'quien_frena.py'
    t0 = time.time()
    while True:
        r = subprocess.run([PY_SISTEMA, str(qf)], capture_output=True, text=True, encoding='utf-8', errors='replace',
                           creationflags=NOWIN)
        if r.returncode == 0:
            return True
        linea = (r.stdout or '').strip().splitlines()[:1]
        if time.time() - t0 > max_min * 60:
            log(f'RAM: sigue alta tras {max_min} min ({linea}) → no renderizo')
            return False
        log(f'RAM alta ({linea[0] if linea else "?"}) → espero 60 s')
        time.sleep(60)


def _audio_y_mux(R, tmp_video, out, n_var):
    B = BASES[R['base']]
    dur = R['dur']
    cmd = [FFMPEG, '-v', 'error', '-y', '-i', str(tmp_video)]
    for _ in range(n_var):
        cmd += ['-ss', f'{R["t0"]:.3f}', '-t', f'{dur + 0.3:.3f}', '-i', str(B['audio'])]
    fil, labs = [], []
    fmt = 'aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo'
    for i in range(n_var):
        fil.append(f'[{1 + i}:a]{fmt},apad=whole_dur={dur:.3f},atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[v{i}]')
        labs.append(f'[v{i}]')
    if n_var > 1:
        fil.append(f'{"".join(labs)}concat=n={n_var}:v=0:a=1[voz]')
    else:
        fil.append('[v0]anull[voz]')
    idx = 1 + n_var
    mix = ['[voz]']
    nombres_var = [v[0] for v in (R['variantes'] or [])]
    for j, (arch, t, vol, *rest) in enumerate(R['sfx']):
        var = rest[0] if rest else None
        largo = rest[1] if len(rest) > 1 else None          # recorta el SFX a `largo` s
        for vi in range(n_var):
            if var is not None and (vi >= len(nombres_var) or nombres_var[vi] != var):
                continue
            ts = vi * dur + (t - R['t0'])
            salto = 0.0
            if ts < vi * dur:                                 # arranca antes de la ventana → se entra al SFX
                salto, ts = vi * dur - ts, vi * dur
            if ts >= n_var * dur:
                continue
            if salto > 0:
                cmd += ['-ss', f'{salto:.3f}']
            if largo:
                cmd += ['-t', f'{largo:.3f}']
            cmd += ['-i', str(SONIDOS / arch)]
            ms = int(round(ts * 1000))
            fil.append(f'[{idx}:a]{fmt},volume={vol},adelay={ms}|{ms}[s{idx}]')
            mix.append(f'[s{idx}]')
            idx += 1
    if len(mix) > 1:
        fil.append(f'{"".join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first:dropout_transition=0[aout]')
        alab = '[aout]'
    else:
        alab = '[voz]'
    cmd += ['-filter_complex', ';'.join(fil), '-map', '0:v', '-map', alab, '-c:v', 'copy', '-c:a', 'aac',
            '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', creationflags=NOWIN)
    if r.returncode != 0:
        raise RuntimeError('audio/mux: ' + (r.stderr or '')[-800:])


def nombre_archivo(nombre):
    import unicodedata
    n = unicodedata.normalize('NFKD', nombre).encode('ascii', 'ignore').decode('ascii')
    return f'MUESTRA-FAB-{n.upper()}.mp4'


def fabricar(nombre, out_dir, log=print):
    R = RECETAS[nombre]
    B = BASES[R['base']]
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / nombre_archivo(nombre)
    tmp = out_dir / f'_tmp_{out.stem}.mp4'
    variantes = R['variantes'] or [(None, None)]
    n = int(round(R['dur'] * FPS))
    enc = subprocess.Popen([FFMPEG, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
                            '-pix_fmt', 'yuv420p', str(tmp)], stdin=subprocess.PIPE, stderr=subprocess.DEVNULL,
                           creationflags=NOWIN)
    medidas = {}
    t_ini = time.time()
    try:
        for letra, rotulo in variantes:
            c = Ctx(R, letra)
            lec = Lector(B['video'], R['t0'], R['dur'])
            lal = Lector(B['alfa'], R['t0'], R['dur'], gris=True) if (R['alfa'] and B['alfa']) else None
            try:
                for k in range(n):
                    c.k, c.tl = k, k / FPS
                    c.t = R['t0'] + c.tl
                    c.img = lec.sig().astype(np.float32) * (1.0 / 255.0)
                    c.matte = (lal.sig().astype(np.float32) * (1.0 / 255.0)) if lal else None
                    R['fn'](c)
                    if letra:
                        etiqueta_variante(c, letra, rotulo)
                    enc.stdin.write(np.clip(c.img * 255.0 + 0.5, 0, 255).astype(np.uint8).tobytes())
            finally:
                lec.cerrar()
                if lal:
                    lal.cerrar()
                c.cerrar()
            for et, v in c.medidas.items():
                et2 = f'{letra}:{et}' if letra else et
                if et2 not in medidas or v[0] / v[1] < medidas[et2][0] / medidas[et2][1]:
                    medidas[et2] = v
    finally:
        enc.stdin.close()
        enc.wait()
    _audio_y_mux(R, tmp, out, len(variantes))
    try:
        tmp.unlink()
    except OSError:
        pass
    seg = round(time.time() - t_ini, 1)
    malos = {k: v for k, v in medidas.items() if v[0] < v[1]}
    log(f'{out.name}: {len(variantes) * R["dur"]:.1f} s · {seg} s de render · contraste '
        + ('OK' if not malos else 'BAJO ' + ', '.join(f'{k}={v[0]}<{v[1]}' for k, v in malos.items())))
    return dict(nombre=nombre, archivo=str(out), segundos_render=seg,
                contraste={k: dict(ratio=v[0], umbral=v[1], texto=v[2], ok=v[0] >= v[1]) for k, v in medidas.items()})
