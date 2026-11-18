"""Cards de edición de las réplicas «Videos de Lean» (06-11): capturas web genéricas, publicaciones truchas, sello, placa.

Uso:  python -P scripts/componer/cards_replicas_lean.py            (arma todas las de la lista CARDS)
      python -P scripts/componer/cards_replicas_lean.py H73        (sólo las de esa tanda)

Reglas: sin marcas, logos, dominios ni nombres reales de sitios (ni Mercado Libre); textos del cliente verbatim; lo que
no dice el cliente (títulos de la captura) queda declarado en el LEEME de cada carpeta. Frascos de las copias = dibujo
de gotero GENÉRICO sin etiqueta (nunca el frasco Mentra). Salen a `Downloads/<T>-LEAN/cards-cK-<REF>/`.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
DL = RAIZ.parent
F = RAIZ / "fonts" / "Poppins"
FRASCO_MENTRA = DL / "AVATARS" / "productoMentra.png"
ROJO_X = (214, 40, 40, 230)


def fuente(peso, px):
    return ImageFont.truetype(str(F / f"Poppins-{peso}.ttf"), px)


def centrado(d, cx, y, txt, fnt, fill, stroke=0, stroke_fill=None):
    w = d.textlength(txt, font=fnt)
    d.text((cx - w / 2, y), txt, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)


def espaciado(d, cx, y, txt, fnt, fill, extra, stroke=0, stroke_fill=None):
    """Texto centrado con `extra` px entre letras (el contorno grueso de Poppins pega las letras sin aire)."""
    w = sum(d.textlength(c, font=fnt) + extra for c in txt) - extra
    x = cx - w / 2
    for c in txt:
        d.text((x, y), c, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
        x += d.textlength(c, font=fnt) + extra


def envolver(d, txt, fnt, ancho):
    renglones, act = [], ""
    for p in txt.split():
        prueba = (act + " " + p).strip()
        if d.textlength(prueba, font=fnt) <= ancho:
            act = prueba
        else:
            renglones.append(act)
            act = p
    if act:
        renglones.append(act)
    return renglones


def frasco_generico(w, h, fondo=(238, 238, 238)):
    """Gotero ámbar con tapa negra y etiqueta en blanco: la «copia» sin marca."""
    im = Image.new("RGBA", (w, h), fondo + (255,))
    d = ImageDraw.Draw(im)
    cx = w // 2
    bw, bh = int(w * 0.46), int(h * 0.52)
    by = int(h * 0.40)
    d.rounded_rectangle([cx - bw // 2, by, cx + bw // 2, by + bh], radius=int(bw * 0.18), fill=(122, 62, 22))
    d.rectangle([cx - bw // 2 + 10, by + 14, cx - bw // 2 + 22, by + bh - 20], fill=(160, 96, 48))  # brillo
    nw = int(bw * 0.42)
    d.rectangle([cx - nw // 2, by - int(h * 0.06), cx + nw // 2, by + 6], fill=(30, 30, 30))
    cw = int(bw * 0.52)
    d.rounded_rectangle([cx - cw // 2, by - int(h * 0.13), cx + cw // 2, by - int(h * 0.05)], radius=8, fill=(20, 20, 20))
    pw = int(cw * 0.55)
    d.rounded_rectangle([cx - pw // 2, int(h * 0.08), cx + pw // 2, by - int(h * 0.12)], radius=pw // 2, fill=(20, 20, 20))
    lw, lh = int(bw * 0.82), int(bh * 0.46)
    d.rectangle([cx - lw // 2, by + int(bh * 0.30), cx + lw // 2, by + int(bh * 0.30) + lh], fill=(246, 244, 238))
    return im


def estrella(d, cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy - rr * math.sin(a)))
    d.polygon(pts, fill=fill)


def cruz_roja(im, grosor=34, margen=40):
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    w, h = im.size
    d.line([(margen, margen), (w - margen, h - margen)], fill=ROJO_X, width=grosor)
    d.line([(w - margen, margen), (margen, h - margen)], fill=ROJO_X, width=grosor)
    return Image.alpha_composite(im, capa)


def tarjeta(w, h, radio=36, fill=(255, 255, 255, 255)):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], radius=radio, fill=fill, outline=(215, 215, 215, 255), width=3)
    return im


# ───────────────────────────────────────────────────────────── H73 c1 (O01)

def h73_card1():
    im = tarjeta(1080, 560)
    im.alpha_composite(frasco_generico(340, 480), (40, 40))
    d = ImageDraw.Draw(im)
    x = 420
    d.text((x, 60), "Gotas para el zumbido", font=fuente("SemiBold", 50), fill=(25, 25, 25))
    d.text((x, 122), "en el oído", font=fuente("SemiBold", 50), fill=(25, 25, 25))
    d.text((x, 225), "$ 12.999", font=fuente("Bold", 84), fill=(25, 25, 25))
    d.text((x, 345), "Envío gratis", font=fuente("Medium", 38), fill=(0, 150, 80))
    for i in range(5):
        estrella(d, x + 24 + i * 56, 455, 24, (245, 180, 0) if i < 4 else (210, 210, 210))
    return cruz_roja(im)


def h73_card2():
    im = tarjeta(1080, 940)
    d = ImageDraw.Draw(im)
    precios = ["$ 9.500", "$ 11.200", "$ 14.800", "$ 8.990", "$ 13.400", "$ 10.700"]
    cw, ch = 330, 440
    for k, pr in enumerate(precios):
        col, fil = k % 3, k // 3
        x0, y0 = 45 + col * (cw + 15), 30 + fil * (ch + 20)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=20, fill=(250, 250, 250), outline=(225, 225, 225), width=2)
        im.alpha_composite(frasco_generico(cw - 40, 250, fondo=(240, 240, 240)), (x0 + 20, y0 + 20))
        d.text((x0 + 22, y0 + 285), "Gotas zumbido oído", font=fuente("Medium", 25), fill=(40, 40, 40))
        d.text((x0 + 22, y0 + 335), pr, font=fuente("Bold", 54), fill=(25, 25, 25))
    return cruz_roja(im, grosor=44, margen=50)


def h73_card3():
    im = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    verde = (30, 86, 49)
    d.ellipse([6, 6, 394, 394], fill=(255, 255, 255), outline=verde, width=16)
    d.ellipse([34, 34, 366, 366], outline=verde, width=4)
    centrado(d, 200, 45, "60", fuente("Black", 165), verde)
    centrado(d, 200, 238, "DÍAS DE", fuente("Bold", 38), verde)
    centrado(d, 200, 280, "GARANTÍA", fuente("Bold", 38), verde)
    return im


def h73_card4():
    im = tarjeta(1080, 560, radio=44, fill=(18, 18, 18, 235))
    d = ImageDraw.Draw(im)
    centrado(d, 540, 20, "3x2", fuente("Black", 220), (255, 255, 255))
    centrado(d, 540, 300, "Envío gratis", fuente("Bold", 76), (255, 255, 255))
    centrado(d, 540, 410, "3 cuotas sin interés", fuente("Bold", 76), (255, 255, 255))
    return im


def h73_card5():
    im = tarjeta(1080, 640)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 30, 410, 610], radius=24, fill=(28, 26, 24))
    fr = Image.open(FRASCO_MENTRA).convert("RGBA")
    fr = fr.resize((int(fr.width * 520 / fr.height), 520), Image.LANCZOS)
    im.alpha_composite(fr, (220 - fr.width // 2, 60))
    x = 450
    d.text((x, 50), "Mentra", font=fuente("Bold", 64), fill=(25, 25, 25))
    d.text((x, 135), "Gotero sublingual", font=fuente("Medium", 44), fill=(70, 70, 70))
    d.text((x, 215), "3x2 · hasta hoy", font=fuente("Bold", 56), fill=(25, 25, 25))
    d.rounded_rectangle([x, 315, 1040, 425], radius=55, fill=(0, 158, 96))
    centrado(d, (x + 1040) // 2, 337, "COMPRAR AHORA", fuente("Bold", 48), (255, 255, 255))
    for k, et in enumerate(["Envío gratis", "60 días", "3 cuotas"]):
        cx = x + 95 + k * 200
        d.ellipse([cx - 38, 470, cx + 38, 546], fill=(232, 245, 238), outline=(0, 158, 96), width=4)
        d.line([(cx - 16, 508), (cx - 4, 522), (cx + 18, 494)], fill=(0, 158, 96), width=7)
        centrado(d, cx, 556, et, fuente("Medium", 28), (60, 60, 60))
    return im


def h73_card5b():
    im = Image.new("RGBA", (1080, 330), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    espaciado(d, 540, 10, "Tocá acá abajo", fuente("ExtraBold", 92), (255, 255, 255), 9, stroke=7, stroke_fill=(0, 0, 0))
    cx, y = 540, 170
    flecha = [(cx - 30, y), (cx + 30, y), (cx + 30, y + 70), (cx + 75, y + 70), (cx, y + 145), (cx - 75, y + 70), (cx - 30, y + 70)]
    d.polygon(flecha, fill=(255, 255, 255), outline=(0, 0, 0), width=8)
    return im


# ───────────────────────────────────────────────────────────── H72 c3 (PR05)

def h72_garantia(oscura=False):
    W, H = 1080, 1920
    im = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 150], fill=(243, 243, 243))
    d.rounded_rectangle([60, 48, W - 60, 112], radius=32, fill=(225, 225, 225))  # barra sin URL
    verde = (0, 150, 120)
    cx = W // 2
    escudo = [(cx, 260), (cx + 120, 305), (cx + 110, 455), (cx, 540), (cx - 110, 455), (cx - 120, 305)]
    d.polygon(escudo, fill=verde)
    d.line([(cx - 50, 400), (cx - 10, 445), (cx + 60, 350)], fill=(255, 255, 255), width=22)
    y = 600
    for r in ["Probalo 60 días,", "sin riesgo"]:
        centrado(d, cx, y, r, fuente("Bold", 84), (20, 20, 20))
        y += 108
    y += 40
    cuerpo = "Si vos no notás que baja, te vamos a devolver todo el dinero sin excusas."
    for r in envolver(d, cuerpo, fuente("Regular", 50), 880):
        centrado(d, cx, y, r, fuente("Regular", 50), (95, 95, 95))
        y += 72
    fr = Image.open(FRASCO_MENTRA).convert("RGBA")
    fr = fr.resize((int(fr.width * 560 / fr.height), 560), Image.LANCZOS)
    im.alpha_composite(fr, (cx - fr.width // 2, y + 50))
    d.rounded_rectangle([140, 1700, W - 140, 1820], radius=60, fill=(0, 140, 140))
    centrado(d, cx, 1722, "PEDIR 3x2", fuente("Bold", 60), (255, 255, 255))
    if oscura:
        im = Image.alpha_composite(im, Image.new("RGBA", (W, H), (0, 0, 0, 128)))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([110, 830, W - 110, 1090], radius=36, fill=(88, 88, 88, 245))
        centrado(d, cx, 870, "Garantía de devolución", fuente("Bold", 66), (255, 255, 255))
        centrado(d, cx, 965, "del dinero", fuente("Bold", 66), (255, 255, 255))
    return im


# ───────────────────────────────────────────────────────────── H73 c5 (O09)

def _escudo_puntos(w, h, m=0):
    """Contorno de escudo heráldico (borde superior recto con esquinas, lados rectos, punta abajo), con margen m."""
    x0, x1, y0 = m, w - m, m
    yl, yp = h * 0.52, h - m
    pts = [(x0, y0 + 18), (x0 + 18, y0), (x1 - 18, y0), (x1, y0 + 18), (x1, yl)]
    for i in range(1, 41):  # curva derecha hasta la PUNTA (tangente vertical arriba, ángulo abajo)
        t = i / 40
        pts.append((x1 - (x1 - w / 2) * t ** 2.2, yl + (yp - yl) * t))
    for i in range(39, -1, -1):  # curva izquierda de vuelta
        t = i / 40
        pts.append((x0 + (w / 2 - x0) * t ** 2.2, yl + (yp - yl) * t))
    return pts


def _degrade(w, h, arriba, abajo):
    g = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(g)
    for y in range(h):
        t = y / max(h - 1, 1)
        d.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(arriba, abajo)) + (255,))
    return g


def h73_c5_escudo():
    """Escudo dorado metálico con borde biselado y brillo; «60» grande y «días» debajo en marrón oscuro (aroll-c5)."""
    W, H = 440, 520
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for m, arriba, abajo in ((0, (120, 82, 14), (196, 146, 38)),     # bisel exterior (oscuro)
                             (14, (255, 236, 160), (176, 124, 22)),  # filo claro
                             (26, (236, 190, 70), (150, 100, 14))):  # cara del escudo
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).polygon(_escudo_puntos(W, H, m), fill=255)
        im.paste(_degrade(W, H, arriba, abajo), (0, 0), mask)
    brillo = Image.new("L", (W, H), 0)
    ImageDraw.Draw(brillo).polygon([(40, 30), (230, 30), (90, 330), (40, 330)], fill=70)
    cara = Image.new("L", (W, H), 0)
    ImageDraw.Draw(cara).polygon(_escudo_puntos(W, H, 26), fill=255)
    from PIL import ImageChops
    im.paste(Image.new("RGBA", (W, H), (255, 255, 240, 255)), (0, 0), ImageChops.multiply(brillo, cara))
    d = ImageDraw.Draw(im)
    marron, luz = (74, 42, 12), (255, 228, 150)
    for txt, f, y in (("60", fuente("Black", 210), 70), ("días", fuente("Bold", 78), 300)):
        centrado(d, W / 2 + 3, y + 3, txt, f, luz)  # relieve
        centrado(d, W / 2, y, txt, f, marron)
    return im


# ───────────────────────────────────────────────────────────── H73 c3 (O05)

def h73_c3_sticker(renglones, px=60, peso="ExtraBold"):
    """Sticker de la placa P25: caja dorada redondeada con borde claro y texto blanco en negrita (como la ref).
    Blanco sobre dorado no llega a contraste: contorno marrón + sombra (el cartel debe leerse sobre el video)."""
    f = fuente(peso, px)
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    anchos = [tmp.textlength(r, font=f) for r in renglones]
    alto_r = int(px * 1.12)
    W, H = int(max(anchos) + px * 1.3), int(alto_r * len(renglones) + px * 0.75)
    im = Image.new("RGBA", (W + 16, H + 16), (0, 0, 0, 0))
    sombra = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle([10, 12, W + 10, H + 12], radius=int(px * 0.45), fill=(60, 35, 5, 110))
    im.alpha_composite(sombra)
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([4, 4, W + 4, H + 4], radius=int(px * 0.45), fill=255)
    im.paste(_degrade(im.width, im.height, (246, 204, 92), (184, 128, 24)), (0, 0), mask)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, W + 4, H + 4], radius=int(px * 0.45), outline=(255, 240, 190), width=max(4, px // 12))
    y = 4 + (H - alto_r * len(renglones)) / 2 - px * 0.12
    for r in renglones:
        centrado(d, 4 + W / 2, y, r, f, (255, 255, 255), stroke=max(3, px // 15), stroke_fill=(96, 58, 8))
        y += alto_r
    return im


# ───────────────────────────────────────────────────────────── H73 c4 (O07)

def h73_c4_caja(renglones):
    """Caja de preguntas genérica (sin logo ni nombre de red): encabezado chico gris + caja blanca muy redondeada,
    texto negro. Ancho 840 (≈78 % de 1080). El texto va verbatim (TEXTO HOOK del cliente), partido a mano en renglones
    parejos (envolver() dejaba «precio» solo); la letra baja hasta que el renglón más largo entra."""
    W = 840
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    px = 50
    while max(tmp.textlength(r, font=fuente("SemiBold", px)) for r in renglones) > W - 80:
        px -= 1
    fb = fuente("SemiBold", px)
    H = 70 + 62 * len(renglones) + 70
    im = Image.new("RGBA", (W + 20, H + 20), (0, 0, 0, 0))
    sombra = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle([12, 16, W + 12, H + 16], radius=48, fill=(0, 0, 0, 70))
    im.alpha_composite(sombra)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, W + 4, H + 4], radius=48, fill=(255, 255, 255))
    d.rounded_rectangle([4, 4, W + 4, 66], radius=48, fill=(236, 236, 238))
    d.rectangle([4, 40, W + 4, 66], fill=(236, 236, 238))
    centrado(d, 4 + W / 2, 14, "Caja de preguntas ↓".replace("↓", "").strip(), fuente("Medium", 30), (120, 120, 125))
    y = 66 + 34
    for r in renglones:
        centrado(d, 4 + W / 2, y, r, fb, (20, 20, 20))
        y += 62
    return im


def h73_c4_placa():
    """Placa de la oferta: caja oscura redondeada, texto blanco en negrita, 4 renglones (cifras = las de la VOZ del
    cliente; la pantalla del guión llegó cortada, ver IMPREVISTOS 06-11). Ancho 830 (≈77 %)."""
    W, H = 830, 560
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], radius=44, fill=(22, 22, 26, 238), outline=(255, 255, 255, 60), width=3)
    y = 34
    for txt, f in (("3x2", fuente("Black", 150)), ("$77.990", fuente("Bold", 72)),
                   ("3 cuotas de $25.997", fuente("Bold", 56)), ("ENVÍO GRATIS · 60 DÍAS", fuente("Bold", 50))):
        centrado(d, W / 2, y, txt, f, (255, 255, 255))
        y += {150: 190, 72: 100, 56: 86, 50: 80}[f.size]
    return im


# ───────────────────────────────────────────────────────────── H72 c7 (PR13)

def h72_c7_sello():
    """Sello circular dentado gris metálico «60 / DÍAS DE / GARANTÍA» (arriba a la derecha sobre c7-P42)."""
    import math
    W = 420
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    c, n = W / 2, 36
    pts = [(c + (W / 2 - (0 if i % 2 == 0 else 18)) * math.cos(math.pi * i / n),
            c + (W / 2 - (0 if i % 2 == 0 else 18)) * math.sin(math.pi * i / n)) for i in range(2 * n)]
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    im.paste(_degrade(W, W, (226, 228, 232), (120, 124, 132)), (0, 0), mask)
    d = ImageDraw.Draw(im)
    d.ellipse([46, 46, W - 46, W - 46], outline=(80, 84, 92), width=6)
    d.ellipse([60, 60, W - 60, W - 60], outline=(245, 246, 248), width=3)
    oscuro = (34, 36, 42)
    centrado(d, c, 84, "60", fuente("Black", 140), oscuro)
    centrado(d, c, 240, "DÍAS DE", fuente("Bold", 36), oscuro)
    centrado(d, c, 280, "GARANTÍA", fuente("Bold", 36), oscuro)  # 40 px tocaba el aro interior
    return im


def h72_c7_placa_cuotas():
    """Placa blanca a todo el ancho, borde recto, «3 CUOTAS SIN INTERÉS» negro extranegrita en un renglón (y 10-20 %)."""
    W, H = 1080, 192
    im = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    d = ImageDraw.Draw(im)
    px = 92
    while d.textlength("3 CUOTAS SIN INTERÉS", font=fuente("ExtraBold", px)) > W - 90:
        px -= 2
    centrado(d, W / 2, (H - px * 1.22) / 2, "3 CUOTAS SIN INTERÉS", fuente("ExtraBold", px), (10, 10, 10))
    return im


def h72_c7_dato():
    """Cartel de dato a pantalla completa (reemplaza el «render 3D de un fondo» de c7-P21): fondo oscuro cálido,
    «+5.000» grande y «EN ARGENTINA» debajo, blanco y centrado."""
    W, H = 1080, 1920
    im = _degrade(W, H, (58, 34, 22), (18, 10, 8))
    luz = Image.new("L", (W, H), 0)
    ImageDraw.Draw(luz).ellipse([90, 560, 990, 1360], fill=60)
    from PIL import ImageFilter
    im.paste(Image.new("RGBA", (W, H), (255, 170, 90, 255)), (0, 0), luz.filter(ImageFilter.GaussianBlur(140)))
    d = ImageDraw.Draw(im)
    centrado(d, W / 2, 720, "+5.000", fuente("Black", 230), (255, 255, 255))
    espaciado(d, W / 2, 1020, "EN ARGENTINA", fuente("Bold", 70), (255, 255, 255), 6)
    return im


CARDS = {  # tanda → [(subcarpeta, {archivo: función}), …]
    "H73": [("cards-c1-O01", {
        "card1-publicacion-trucha.png": h73_card1,
        "card2-grilla-truchas.png": h73_card2,
        "card3-sello-60-dias.png": h73_card3,
        "card4-placa-oferta.png": h73_card4,
        "card5-captura-tienda.png": h73_card5,
        "card5b-toca-aca-abajo.png": h73_card5b,
    }), ("cards-c3-O05", {
        "sticker1-3x2.png": lambda: h73_c3_sticker(["3X2"], px=150, peso="Black"),
        "sticker2-envio-gratis.png": lambda: h73_c3_sticker(["ENVÍO GRATIS"]),
        "sticker3-3-cuotas-sin-interes.png": lambda: h73_c3_sticker(["3 CUOTAS", "SIN INTERÉS"]),
        "sticker4-garantia-60-dias.png": lambda: h73_c3_sticker(["GARANTÍA", "60 DÍAS"]),
    }), ("cards-c4-O07", {
        "card1-caja-preguntas.png": lambda: h73_c4_caja(
            ["Me interesó comprar Mentra", "para el zumbido en el oído,", "pero me pareció caro el precio"]),
        "card1b-caja-preguntas-ALTERNATIVA-corta.png": lambda: h73_c4_caja(
            ["Me interesó comprar Mentra,", "pero me pareció caro el precio."]),
        "card2-placa-oferta.png": h73_c4_placa,
    }), ("cards-c5-O09", {
        "card-escudo-60-dias.png": h73_c5_escudo,
    })],
    "H72": [("cards-c3-PR05", {
        "card-garantia-1-pagina.png": lambda: h72_garantia(False),
        "card-garantia-2-oscura.png": lambda: h72_garantia(True),
    }), ("cards-c7-PR13", {  # + card1 comentario TikTok = MCP ugc-generadores (no se pisa)
        "card2-sello-60-dias.png": h72_c7_sello,
        "card3-placa-3-cuotas.png": h72_c7_placa_cuotas,
        "card4-dato-5000-pantalla-completa.png": h72_c7_dato,
    })],
}


def main():
    pedidas = [a.upper() for a in sys.argv[1:]] or list(CARDS)
    for t in pedidas:
        for sub, fns in CARDS[t]:
            out = DL / f"{t}-LEAN" / sub
            out.mkdir(parents=True, exist_ok=True)
            for nombre, fn in fns.items():
                fn().save(out / nombre)
                print(out / nombre)
    return 0


if __name__ == "__main__":
    sys.exit(main())
