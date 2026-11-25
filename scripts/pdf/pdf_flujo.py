"""07-11 (Leandro aprobó el rediseño del doc de producción: «si, hazlo»): el LAYOUT NUEVO del PDF para las piezas que
`flujo_produccion.pieza` puede ordenar (y las que van en Google Omni). Lo llama `pdf_auditoria.build`; las piezas que
no encajan (VO sobre b-roll, sólo b-roll…), las auditorías y el cierre siguen con el layout de siempre, sin cambios.

Spec: el canvas aprobado (Main.dc.html, A4 de 794 px → × 0,75 = pt). Lo que cambia respecto de la spec, a propósito:
márgenes de 17 mm (los de siempre: las piezas viejas del mismo doc quedan iguales) y el texto copiable entero en sus
4 renglones (en la spec se recorta; acá tiene que entrar completo para copiarlo con triple clic).

Íconos: los SVG de la spec (viewBox 24, trazo 1,8, puntas redondas) dibujados con el canvas de reportlab. Los que van
dentro de un renglón de texto (tijera del relleno, reloj, persona…) usan `<onDraw>` de reportlab + un hueco del ancho
del ícono (un espacio duro con el cuerpo justo), así el texto corre alrededor como en el canvas.

El texto que se copia NO se arma acá: sale de `pdf_auditoria.texto_copiable` / `partes_celda` (vía `flujo_produccion`)
y se dibuja con `pdf_auditoria._renglones` (el espía de los tests lo ve igual que en el layout viejo), en el orden de
`flujo_produccion.orden_copias`."""
import math
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import CondPageBreak, Flowable, KeepTogether, PageBreak, Spacer, Table, TableStyle

import flujo_produccion as FP

FONTS = Path(r"C:\Users\user\Downloads\EdicionClaude\fonts\Poppins")
if "PopM" not in pdfmetrics.getRegisteredFontNames():
    pdfmetrics.registerFont(TTFont("PopM", str(FONTS / "Poppins-Medium.ttf")))

# ───────── tokens de la spec ─────────
INK = colors.HexColor("#18211E")
MUT = colors.HexColor("#5C6762")
ACC = colors.HexColor("#0F6E56")
LINEA = colors.HexColor("#E2E7E4")
RIEL = colors.HexColor("#CFE2DB")
SUP = colors.HexColor("#F4F6F5")
NANO = colors.HexColor("#E35D00")       # imagen · Nanobanana
VEO = colors.HexColor("#7A00E6")        # video · bloque · Veo 3.1
ROJO = colors.HexColor("#C62828")       # relleno
PUNTOS = colors.HexColor("#CBD3CF")     # borde punteado de la franja de copia
BORDE_FR = colors.HexColor("#DCE2DF")   # borde de la columna del frasco
BLANCO = colors.white
TOPE = 5.5 * 0.75                       # .cp .r: 5,5 px — el cuerpo máximo de los 4 renglones de copia
RIEL_W, RIEL_GAP, RIEL_X = 48.0, 13.5, 24.0     # .row: 64 px + 18 px · .ln: left 31 px, 2 px
PAD_X, PAD_Y = 12.0, 10.5               # .blk: 14 px 16 px
FRASCO_W = 112.5                        # columna del frasco: 150 px
ALTO_UTIL = 720                         # una fila de riel más alta que esto se parte (no entra en una página)


def _pa():
    return FP._pa()


def _P(texto, st):
    return _pa().Paragraph(texto, st)


def _st(nombre, font="Pop", size=9.75, leading=None, color=INK, **k):
    return ParagraphStyle(nombre, fontName=font, fontSize=size, leading=leading or round(size * 1.4, 2),
                          textColor=color, **k)


st_h1 = _st("f_h1", "PopB", 22.5, 25.9)
st_sub = _st("f_sub", "Pop", 10.5, 15.75, MUT)
st_th = _st("f_th", "PopM", 9, 13.5, MUT)
st_td = _st("f_td", "Pop", 9.75, 13.5)
st_tdb = _st("f_tdb", "PopSB", 9.75, 13.5)
st_tdm = _st("f_tdm", "Pop", 9.75, 13.5, MUT)
st_tdo = _st("f_tdo", "PopM", 9.75, 13.5)
st_ley = _st("f_ley", "Pop", 9, 12.6)
st_h2 = _st("f_h2", "PopB", 25.5, 28.1)
st_fmt = _st("f_fmt", "PopM", 12, 18)
st_dato = _st("f_dato", "Pop", 9.75, 13.5)
st_cap = _st("f_cap", "Pop", 9, 11.7, MUT)
st_h3 = _st("f_h3", "PopSB", 13.5, 17.5)
st_intro = _st("f_intro", "Pop", 9.75, 13.5, MUT)
st_n = _st("f_n", "PopB", 12.75, 16.5, ACC)
st_pd = _st("f_pd", "Pop", 9, 13.5, MUT)
st_habla = _st("f_habla", "Pop", 10.5, 15.75)
st_img = _st("f_img", "PopM", 9, 11.5)
st_paso = _st("f_paso", "PopSB", 9, 12, ACC)
st_nom = _st("f_nom", "PopB", 15, 18)
st_nota = _st("f_nota", "Pop", 9, 12, MUT)
st_tool = _st("f_tool", "PopM", 9, 12)
st_pr = _st("f_pr", "Pop", 11.25, 17.4)
st_bq = _st("f_bq", "PopSB", 12, 16)
st_dicho = _st("f_dicho", "PopM", 12, 18)
st_tec = _st("f_tec", "Pop", 9, 13, MUT)
st_adj = _st("f_adj", "PopSB", 9, 12)
st_ruta = _st("f_ruta", "Pop", 9, 12.15, MUT, wordWrap="CJK")
st_rh = _st("f_rh", "PopSB", 10.5, 14.5)
st_rb = _st("f_rb", "Pop", 9.75, 14)
st_omni = _st("f_omni", "PopM", 10.5, 15)
# secciones de siempre (b-roll, clips superimportantes, endcard…) con los tokens nuevos; mismo cuerpo que antes
st_x = _st("f_x", "Pop", 8.8, 12.6)
st_xi = _st("f_xi", "Pop", 8.8, 12.6, leftIndent=9, bulletIndent=2)
st_xq = _st("f_xq", "PopI", 8.6, 12.2)
st_xc = _st("f_xc", "Pop", 7.0, 9.4, MUT)
st_xtc = _st("f_xtc", "Pop", 7.4, 9.8)
st_xth = _st("f_xth", "PopM", 7.4, 9.8, MUT)


def _e(s):
    return str(s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _hex(c):
    return "#" + c.hexval()[2:]


def _coma(x):
    return f"{x:.1f}".replace(".", ",").replace(",0", "") if isinstance(x, float) else str(x)


# ───────── íconos de la spec (SVG viewBox 24) dibujados con el canvas ─────────
ICONOS = {
    "img": [("rect", 3, 3, 18, 18, 3), ("circle", 9, 9, 1.8), ("path", "M21 15l-4.5-4.5L6 21")],
    "video": [("rect", 2.5, 6, 13, 12, 2.5), ("path", "M15.5 10.5l6-3.5v10l-6-3.5")],
    "reloj": [("circle", 12, 12, 9), ("path", "M12 7v5l3 2")],
    "libro": [("rect", 4, 3, 16, 18, 2), ("path", "M9 3v18"), ("path", "M4 8h5"), ("path", "M4 16h5")],
    "carpeta": [("path", "M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z")],
    "clip": [("path", "M20.5 11.5l-8.4 8.4a5 5 0 0 1-7.1-7.1l8.4-8.4a3.3 3.3 0 0 1 4.7 4.7l-8.4 8.4a1.7 1.7 0 0 1"
                      "-2.4-2.4l7.7-7.7")],
    "tijera": [("circle", 6, 6, 3), ("circle", 6, 18, 3), ("path", "M20 4L8.1 15.9"), ("path", "M14.5 14.5L20 20"),
               ("path", "M8.1 8.1L12 12")],
    "copiar": [("rect", 9, 9, 12, 12, 2), ("path", "M5 15V5a2 2 0 0 1 2-2h10")],
    "flecha": [("path", "M7 17L17 7"), ("path", "M9 7h8v8")],
    "persona": [("circle", 12, 8, 4), ("path", "M4 21a8 8 0 0 1 16 0")],
}
_TOK = re.compile(r"[MmLlHhVvAaZz]|-?(?:\d+\.?\d*|\.\d+)")


def _arco(x1, y1, rx, ry, fa, fs, x2, y2):
    """Arco SVG (sin rotación) → curvas de Bézier [(c1x, c1y, c2x, c2y, x, y)] (SVG 1.1, apéndice F.6)."""
    if not rx or not ry or (x1 == x2 and y1 == y2):
        return [(x1, y1, x2, y2, x2, y2)]
    xp, yp = (x1 - x2) / 2, (y1 - y2) / 2
    lam = xp * xp / (rx * rx) + yp * yp / (ry * ry)
    if lam > 1:
        rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
    num = rx * rx * ry * ry - rx * rx * yp * yp - ry * ry * xp * xp
    den = rx * rx * yp * yp + ry * ry * xp * xp
    co = math.sqrt(max(0.0, num / den)) * (-1 if fa == fs else 1)
    cxp, cyp = co * rx * yp / ry, -co * ry * xp / rx
    cx, cy = cxp + (x1 + x2) / 2, cyp + (y1 + y2) / 2

    def ang(ux, uy, vx, vy):
        return math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
    t1 = ang(1, 0, (xp - cxp) / rx, (yp - cyp) / ry)
    dt = ang((xp - cxp) / rx, (yp - cyp) / ry, (-xp - cxp) / rx, (-yp - cyp) / ry)
    if not fs and dt > 0:
        dt -= 2 * math.pi
    elif fs and dt < 0:
        dt += 2 * math.pi
    n = max(1, math.ceil(abs(dt) / (math.pi / 2) - 1e-9))
    seg = dt / n
    al = 4 / 3 * math.tan(seg / 4)
    out = []
    for k in range(n):
        a1, a2 = t1 + k * seg, t1 + (k + 1) * seg
        p1x, p1y = cx + rx * math.cos(a1), cy + ry * math.sin(a1)
        p2x, p2y = cx + rx * math.cos(a2), cy + ry * math.sin(a2)
        out.append((p1x - al * rx * math.sin(a1), p1y + al * ry * math.cos(a1),
                    p2x + al * rx * math.sin(a2), p2y - al * ry * math.cos(a2), p2x, p2y))
    return out


def _camino(canv, d, X, Y):
    toks, i, cmd = _TOK.findall(d), 0, None
    p = canv.beginPath()
    cx = cy = sx = sy = 0.0

    def num():
        nonlocal i
        i += 1
        return float(toks[i - 1])
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]
            i += 1
        if cmd in "Zz":
            p.close()
            cx, cy = sx, sy
            continue
        rel, C = cmd.islower(), cmd.upper()
        ox, oy = (cx, cy) if rel else (0.0, 0.0)
        if C == "M":
            cx, cy = num() + ox, num() + oy
            sx, sy = cx, cy
            p.moveTo(X(cx), Y(cy))
            cmd = "l" if rel else "L"
        elif C == "L":
            cx, cy = num() + ox, num() + oy
            p.lineTo(X(cx), Y(cy))
        elif C == "H":
            cx = num() + ox
            p.lineTo(X(cx), Y(cy))
        elif C == "V":
            cy = num() + oy
            p.lineTo(X(cx), Y(cy))
        elif C == "A":
            rx, ry, _rot, fa, fs = num(), num(), num(), num(), num()
            x, y = num() + ox, num() + oy
            for c1x, c1y, c2x, c2y, ex, ey in _arco(cx, cy, rx, ry, int(fa), int(fs), x, y):
                p.curveTo(X(c1x), Y(c1y), X(c2x), Y(c2y), X(ex), Y(ey))
            cx, cy = x, y
        else:
            raise ValueError(f"comando SVG no soportado: {cmd}")
    return p


def icono(canv, nombre, x, y, s, color):
    """Ícono `nombre` de la spec en el cuadrado (x, y, s×s) — (x, y) = esquina de abajo a la izquierda."""
    k = s / 24.0
    X = lambda px: x + px * k          # noqa: E731
    Y = lambda py: y + s - py * k      # noqa: E731
    canv.saveState()
    canv.setStrokeColor(color)
    canv.setLineWidth(1.8 * k)
    canv.setLineCap(1)
    canv.setLineJoin(1)
    for el in ICONOS[nombre]:
        if el[0] == "rect":
            _, rx, ry, w, h, r = el
            canv.roundRect(X(rx), Y(ry + h), w * k, h * k, r * k, stroke=1, fill=0)
        elif el[0] == "circle":
            _, cx, cy, r = el
            canv.circle(X(cx), Y(cy), r * k, stroke=1, fill=0)
        else:
            canv.drawPath(_camino(canv, el[1], X, Y), stroke=1, fill=0)
    canv.restoreState()


def caja(canv, tipo, x, y, w, h, n="", fs=0, borde=1.5, radio=None):
    """Cuadro 9:16 de imagen: «fr» madre (verde lleno, número blanco) · «fo» derivada (blanco, borde verde)."""
    canv.saveState()
    r = radio if radio is not None else min(3.75, w * 0.18)
    if tipo == "fr":
        canv.setFillColor(ACC)
        canv.roundRect(x, y, w, h, r, stroke=0, fill=1)
        canv.setFillColor(BLANCO)
    else:
        canv.setFillColor(BLANCO)
        canv.setStrokeColor(ACC)
        canv.setLineWidth(borde)
        canv.roundRect(x + borde / 2, y + borde / 2, w - borde, h - borde, r, stroke=1, fill=1)
        canv.setFillColor(ACC)
    if n != "" and fs:
        canv.setFont("PopB", fs)
        canv.drawCentredString(x + w / 2, y + h / 2 - fs * 0.36, str(n))
    canv.restoreState()


# ── íconos DENTRO de un renglón de texto: <onDraw> + un hueco del ancho justo ──
_NBSP = pdfmetrics.stringWidth("\xa0", "Pop", 1)


def _hueco(w, fs):
    """Hueco de `w` pt en un renglón de cuerpo `fs`: espacios duros a ese cuerpo + uno más chico para el resto. Ninguno
    más grande que el texto (un espacio de cuerpo grande le agranda el renglón a reportlab y corre todo para abajo)."""
    u = _NBSP * fs
    n = int(w // u)
    r = w - n * u
    s = f'<font name="Pop" size="{fs}">' + "\xa0" * n + "</font>" if n else ""
    return s + (f'<font name="Pop" size="{r / _NBSP:.3f}">\xa0</font>' if r > 0.01 else "")


def ic(nombre, tam, color, fs, gap=4.5):
    """Ícono en línea: `fs` = cuerpo del texto que lo rodea (para centrarlo en la altura de las minúsculas)."""
    return f'<onDraw name="ico" label="i|{nombre}|{tam}|{_hex(color)}|{fs}"/>' + _hueco(tam + gap, fs)


def cj(tipo, w, h, fs, gap=0.0):
    """Cuadrito 9:16 en línea (madre «fr» / derivada «fo»), sin número."""
    return f'<onDraw name="ico" label="c|{tipo}|{w}|{h}|{fs}"/>' + _hueco(w + gap, fs)


def _cb_ico(canv, kind, label):
    info = canv._curr_tx_info
    x, y = info["cur_x"], info["cur_y"]
    p = label.split("|")
    if p[0] == "i":
        tam, fs = float(p[2]), float(p[4])
        icono(canv, p[1], x, y + fs * 0.36 - tam / 2, tam, colors.HexColor(p[3]))
    else:
        w, h, fs = float(p[2]), float(p[3]), float(p[4])
        caja(canv, p[1], x, y + fs * 0.36 - h / 2, w, h, borde=1.125, radio=1.5)


def _registrar(canv):
    if canv.getNamedCB("ico") is None:
        canv.setNamedCB("ico", _cb_ico)


# ───────── flowables propios ─────────
class Registro(Flowable):
    """Va primero: registra el callback de los íconos en línea en el canvas (dura todo el documento)."""

    def wrap(self, aw, ah):
        return 0, 0

    def draw(self):
        _registrar(self.canv)


def _medir(flows, w):
    return [f.wrap(w, 1e6)[1] for f in flows]


def _apilar(canv, flows, hs, x, y_top):
    y = y_top
    for f, h in zip(flows, hs):
        y -= h
        f.drawOn(canv, x, y)


def _partir(flows, w, alto):
    """Parte una pila de flowables en (los que entran en `alto`, el resto) — partiendo el que queda a caballo si se
    deja. ([], flows) si no entra ni el primero."""
    a, usado = [], 0.0
    for j, f in enumerate(flows):
        h = f.wrap(w, 1e6)[1]
        if usado + h <= alto:
            a.append(f)
            usado += h
            continue
        partes = f.split(w, alto - usado) if alto - usado > 20 else []
        if len(partes) >= 2:
            return a + [partes[0]], list(partes[1:]) + list(flows[j + 1:])
        return a, list(flows[j:])
    return a, []


class Caja(Flowable):
    """.blk: fondo con esquinas redondeadas (o borde) y una pila de flowables adentro."""

    def __init__(self, flows, fondo=SUP, borde=None, pad=(PAD_X, PAD_Y), radio=6.0, arriba=True, abajo=True):
        super().__init__()
        self.flows, self.fondo, self.borde, self.pad, self.radio = list(flows), fondo, borde, pad, radio
        self.arriba, self.abajo = arriba, abajo

    def wrap(self, aw, ah):
        self.w = aw
        self.hs = _medir(self.flows, aw - 2 * self.pad[0])
        self.h = sum(self.hs) + self.pad[1] * (self.arriba + self.abajo)
        return aw, self.h

    def split(self, aw, ah):
        self.wrap(aw, ah)
        a, b = _partir(self.flows, aw - 2 * self.pad[0], ah - self.pad[1] * 2)
        if not a or not b:
            return []
        k = dict(fondo=self.fondo, borde=self.borde, pad=self.pad, radio=self.radio)
        return [Caja(a, arriba=self.arriba, abajo=False, **k), Caja(b, arriba=False, abajo=self.abajo, **k)]

    def draw(self):
        c = self.canv
        _registrar(c)
        c.saveState()
        if self.fondo is not None:
            c.setFillColor(self.fondo)
        if self.borde is not None:
            c.setStrokeColor(self.borde)
            c.setLineWidth(0.75)
        c.roundRect(0, 0, self.w, self.h, self.radio, stroke=int(self.borde is not None),
                    fill=int(self.fondo is not None))
        c.restoreState()
        _apilar(c, self.flows, self.hs, self.pad[0], self.h - (self.pad[1] if self.arriba else 0))


class Icono(Flowable):
    def __init__(self, nombre, tam, color):
        super().__init__()
        self.nombre, self.tam, self.color = nombre, tam, color

    def wrap(self, aw, ah):
        return self.tam, self.tam

    def draw(self):
        icono(self.canv, self.nombre, 0, 0, self.tam, self.color)


class Cuadro(Flowable):
    def __init__(self, tipo, w, h, n="", fs=0, borde=1.125, radio=2.25):
        super().__init__()
        self.tipo, self.w, self.h, self.n, self.fs, self.borde, self.radio = tipo, w, h, n, fs, borde, radio

    def wrap(self, aw, ah):
        return self.w, self.h

    def draw(self):
        caja(self.canv, self.tipo, 0, 0, self.w, self.h, self.n, self.fs, self.borde, self.radio)


class Cajitas(Flowable):
    """La fila de cuadritos del índice: una verde por madre, una de borde por derivada (8,25 × 15 pt)."""

    def __init__(self, madres, derivadas, w=8.25, h=15.0):
        super().__init__()
        self.m, self.d, self.cw, self.ch = madres, derivadas, w, h

    def wrap(self, aw, ah):
        self.width = (self.m + self.d) * (self.cw + 2.25) + (3.75 if self.m and self.d else 0)
        return self.width, self.ch

    def draw(self):
        x = 0.0
        for k in range(self.m + self.d):
            if k == self.m and self.m:
                x += 3.75
            caja(self.canv, "fr" if k < self.m else "fo", x, 0, self.cw, self.ch, borde=1.125, radio=1.5)
            x += self.cw + 2.25


class Regla(Flowable):
    """Regla verde de 3 px con puntas redondeadas (arranque de cada pieza)."""

    def wrap(self, aw, ah):
        self.w = aw
        return aw, 2.25

    def draw(self):
        self.canv.saveState()
        self.canv.setFillColor(ACC)
        self.canv.roundRect(0, 0, self.w, 2.25, 1.125, stroke=0, fill=1)
        self.canv.restoreState()


class Imagen(Flowable):
    """Imagen recortada para CUBRIR el cuadro (object-fit: cover) o entera (contain) con esquinas redondeadas."""

    def __init__(self, ruta, w, h, radio=3.0, cubrir=True, fondo=None, pad=(0, 0)):
        super().__init__()
        self.ruta, self.w, self.h, self.radio, self.cubrir, self.fondo, self.pad = ruta, w, h, radio, cubrir, fondo, pad

    def wrap(self, aw, ah):
        return self.w, self.h

    def draw(self):
        c = self.canv
        try:
            ir = ImageReader(str(self.ruta))
            iw, ih = ir.getSize()
        except Exception:                                    # noqa: BLE001 — sin la imagen, el cuadro vacío
            return
        c.saveState()
        p = c.beginPath()
        p.roundRect(0, 0, self.w, self.h, self.radio)
        c.clipPath(p, stroke=0, fill=0)
        if self.fondo is not None:
            c.setFillColor(self.fondo)
            c.rect(0, 0, self.w, self.h, stroke=0, fill=1)
        bw, bh = self.w - 2 * self.pad[0], self.h - 2 * self.pad[1]
        e = (max if self.cubrir else min)(bw / iw, bh / ih)
        dw, dh = iw * e, ih * e
        c.drawImage(ir, self.pad[0] + (bw - dw) / 2, self.pad[1] + (bh - dh) / 2, dw, dh, mask="auto")
        c.restoreState()


class TiraCopia(Flowable):
    """.cp: franja de copia — borde punteado arriba, ícono de copiar y los 4 renglones de siempre (mismo texto que
    el botón del .html), en naranja (Nanobanana) o violeta (bloque / Veo). `_renglones` se llama UNA vez, acá."""

    def __init__(self, texto, tipo, ancho):
        super().__init__()
        self.tipo = tipo
        self.color = NANO if tipo == "nano" else VEO
        self.tw = ancho - 10.5 - 7.5
        # el cuerpo de la spec (5,5 px) sin cambiarle la firma a `_renglones` (los espías de los tests la usan tal
        # cual): `_renglones` toma min(7, 0,97·ancho/largo) → con este «ancho» da min(TOPE, 0,97·tw/largo).
        largo = max(pdfmetrics.stringWidth(texto or "", "Pop", 1), 1)
        self.rs = list(_pa()._renglones(texto, min(self.tw, TOPE * largo / 0.97), self.color) or [])

    def wrap(self, aw, ah):
        self.w = aw
        self.hs = _medir(self.rs, self.tw)
        self.h = 9 + 6.75 + sum(self.hs)
        return aw, self.h

    def draw(self):
        c = self.canv
        c.saveState()
        c.setStrokeColor(PUNTOS)
        c.setLineWidth(0.75)
        c.setDash(2.2, 1.6)
        c.line(0, self.h - 9, self.w, self.h - 9)
        c.restoreState()
        cuerpo = sum(self.hs)
        icono(c, "copiar", 0, cuerpo / 2 - 5.25, 10.5, self.color)
        _apilar(c, self.rs, self.hs, 18, cuerpo)


def _nodo_alto(nodo, cap_lineas=1):
    if nodo is None:
        return 0
    if nodo[0] == "madre":
        return 58.5
    if nodo[0] == "derivada":
        return 39.75 + 4.5 + 10.8 * cap_lineas
    return 19.5


def _cap(nombre, ancho=56.0):
    """El nombre de la madre bajo el cuadro de una derivada: 9 pt; en 2 renglones si no entra; si no, más chico."""
    fs = 9.0
    if pdfmetrics.stringWidth(nombre, "PopSB", fs) <= ancho:
        return [nombre], fs
    w = nombre.split()
    if len(w) > 1:
        mejor = min(((" ".join(w[:k]), " ".join(w[k:])) for k in range(1, len(w))),
                    key=lambda ab: max(pdfmetrics.stringWidth(x, "PopSB", fs) for x in ab))
        lineas = list(mejor)
    else:
        lineas = [nombre]
    mx = max(pdfmetrics.stringWidth(x, "PopSB", fs) for x in lineas)
    return lineas, max(6.0, fs * min(1.0, ancho / mx))


class FilaRiel(Flowable):
    """.row: el riel (línea de la familia + nodo) y el cuerpo del paso. `nodo`: ("madre", n) · ("derivada", n,
    nombre de la madre) · ("video",) · None (continuación de una fila partida)."""

    def __init__(self, nodo, cuerpo, ultima, pad_abajo=21.0):
        super().__init__()
        self.nodo, self.cuerpo, self.ultima, self.pad_abajo = nodo, list(cuerpo), ultima, pad_abajo
        self.cap = _cap(nodo[2]) if nodo and nodo[0] == "derivada" else None

    def wrap(self, aw, ah):
        self.w = aw
        self.bw = aw - RIEL_W - RIEL_GAP
        self.hs = _medir(self.cuerpo, self.bw)
        self.h = max(sum(self.hs) + self.pad_abajo, _nodo_alto(self.nodo, len(self.cap[0]) if self.cap else 1))
        return aw, self.h

    def split(self, aw, ah):
        self.wrap(aw, ah)
        if self.h <= ALTO_UTIL:
            return []                                   # entra entera en la página siguiente
        a, b = _partir(self.cuerpo, self.bw, ah)
        if not a or not b:
            return []
        return [FilaRiel(self.nodo, a, False, 0.0), FilaRiel(None, b, self.ultima, self.pad_abajo)]

    def draw(self):
        c = self.canv
        _registrar(c)
        c.saveState()
        c.setStrokeColor(RIEL)
        c.setLineWidth(1.5)
        c.line(RIEL_X, self.h, RIEL_X, self.h - 12 if self.ultima else 0)
        c.restoreState()
        top = self.h
        nd = self.nodo
        if nd and nd[0] == "madre":
            caja(c, "fr", RIEL_X - 16.5, top - 58.5, 33, 58.5, nd[1], 16.5, radio=3.75)
        elif nd and nd[0] == "derivada":
            caja(c, "fo", RIEL_X - 11.25, top - 39.75, 22.5, 39.75, nd[1], 11.25, borde=1.5, radio=2.25)
            lineas, fs = self.cap
            alto = 2.25 * 2 + 10.8 * len(lineas)
            ancho = max(pdfmetrics.stringWidth(x, "PopSB", fs) for x in lineas) + 4
            y0 = top - 39.75 - alto
            c.saveState()
            c.setFillColor(BLANCO)
            c.rect(RIEL_X - ancho / 2, y0, ancho, alto, stroke=0, fill=1)
            c.setFillColor(ACC)
            c.setFont("PopSB", fs)
            for j, x in enumerate(lineas):
                c.drawCentredString(RIEL_X, top - 39.75 - 2.25 - 10.8 * (j + 1) + (10.8 - fs) / 2 + 1.2, x)
            c.restoreState()
        elif nd and nd[0] == "video":
            c.saveState()
            c.setFillColor(VEO)
            c.circle(RIEL_X, top - 9.75, 9.75, stroke=0, fill=1)
            c.restoreState()
            icono(c, "video", RIEL_X - 5.25, top - 9.75 - 5.25, 10.5, BLANCO)
        _apilar(c, self.cuerpo, self.hs, RIEL_W + RIEL_GAP, top)


def _dos(izq, der, w, der_w, valign="BOTTOM", gap=9.0, pad_top=0.0):
    """Fila con algo a la izquierda y algo pegado a la derecha (.hd)."""
    t = Table([[izq, der]], colWidths=[w - der_w, der_w])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), valign), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, 0), gap),
                           ("TOPPADDING", (0, 0), (-1, -1), pad_top), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def _herramienta(nombre, txt, color):
    w = 12 + 4.5 + pdfmetrics.stringWidth(txt, "PopM", 9) + 4
    return _P(ic(nombre, 12, color, 9) + _e(txt), st_tool), w


# ───────── la portada nueva: h1 · índice con cuadritos · leyenda · resumen ─────────
def _cols(tb):
    return [FP.norm(c) for c in tb.get("cols") or []]


def _escalar(ws, total):
    s = float(sum(ws)) or 1.0
    return [w * total / s for w in ws]


def indice(cfg, piezas, W):
    tb = cfg.get("tablero") or {}
    por_n = {FP.norm(v.get("n")): v for v in cfg.get("videos", [])}
    if tb.get("rows"):
        cols = list(tb["cols"])
        ws = list(tb.get("widths") or [1] * len(cols))
        filas = [list(r) for r in tb["rows"]]
    else:                                            # sin tablero: lo arma de las piezas
        cols, ws = ["pieza", "formato", "a generar", "imágenes"], [55, 200, 80, 120]
        filas = [[v["n"], (piezas.get(id(v)) or {}).get("datos", {}).get("formato") or "", "", ""]
                 for v in cfg.get("videos", [])]
    k = [FP.norm(c) for c in cols]
    if "IMAGENES" not in k and any(not p["omni"] for p in piezas.values()):
        j = max(range(len(ws)), key=lambda i: ws[i])
        ws[j] -= 75
        ag = next((i + 1 for i, c in enumerate(k) if c.startswith("AGENERAR")), len(cols))
        cols.insert(ag, "imágenes")
        ws.insert(ag, 75)
        k.insert(ag, "IMAGENES")
        for r in filas:
            r.insert(ag, "")
    ws = _escalar(ws, W)
    j_gen = next((i for i, c in enumerate(k) if c.startswith("AGENERAR")), None)
    data = [[_P(_e(FP.visible(c)), st_th) for c in cols]]
    span = []
    for i, r in enumerate(filas, 1):
        v = por_n.get(FP.norm(r[0]))
        p = piezas.get(id(v)) if v is not None else None
        fila = []
        for j, (cl, x) in enumerate(zip(k, r)):
            if cl.startswith("PIEZA"):
                fila.append(_P(FP._sin_tags(x) and _e(FP._sin_tags(x)), st_tdb))
            elif cl.startswith("IMAGENES") and p and not p["omni"]:
                fila.append(Cajitas(p["datos"]["madres"], p["datos"]["derivadas"]))
            elif cl.startswith("CARPETA"):
                fila.append(_P(str(x), st_tdm))
            elif cl.startswith("FORMATO"):
                fila.append(_P(_e(FP.visible(FP._sin_tags(x))), st_td))
            else:
                fila.append(_P(str(x), st_td))
        if p and p["omni"] and j_gen is not None:
            doc = Path(str(p["omni"]["doc"]).replace("\\", "/")).name
            fila[j_gen] = _P(ic("flecha", 12, ACC, 9.75, 6) + f"Va en Google Omni: {_e(doc)}", st_tdo)
            for j in range(j_gen + 1, len(fila)):
                fila[j] = ""
            span.append(("SPAN", (j_gen, i), (len(fila) - 1, i)))
        data.append(fila)
    t = Table(data, colWidths=ws, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("VALIGN", (0, 0), (-1, 0), "BOTTOM"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 7.5),
                           ("TOPPADDING", (0, 0), (-1, 0), 0), ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
                           ("TOPPADDING", (0, 1), (-1, -1), 9.75), ("BOTTOMPADDING", (0, 1), (-1, -1), 9.75),
                           ("LINEBELOW", (0, 0), (-1, 0), 0.75, INK), ("LINEBELOW", (0, 1), (-1, -1), 0.75, LINEA)]
                          + span))
    return t


def leyenda(W):
    iw = W - 27
    cw = (iw - 30) / 3
    items = [(Cuadro("fr", 15, 27, 1, 9, radio=2.25), "Imagen madre, con su número", INK),
             (Cuadro("fo", 15, 27, 1, 9, radio=2.25), "Derivada: adentro, el número de su madre", INK),
             (Icono("img", 15, NANO), "Imagen en Nanobanana", INK),
             (Icono("video", 15, VEO), "Video en Veo 3.1, con la imagen adjunta", INK),
             (Icono("clip", 15, INK), "Adjuntá esta foto", INK),
             (Icono("tijera", 15, ROJO), "Relleno: se corta al editar", ROJO)]

    def item(fl, txt, color):
        t = Table([[fl, _P(f"<font color='{_hex(color)}'>{_e(txt)}</font>", st_ley)]], colWidths=[15, cw - 15])
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("LEFTPADDING", (1, 0), (1, 0), 7.5),
                               ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
        return t
    filas = [[item(*x) for x in items[:3]], [item(*x) for x in items[3:]]]
    t = Table(filas, colWidths=[cw + 15, cw + 15, cw])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, 0), 10.5), ("BOTTOMPADDING", (0, 1), (-1, 1), 0)]))
    return Caja([t], fondo=None, borde=LINEA, pad=(13.5, 12), radio=6)


def portada(cfg, piezas, W):
    F = [Registro(), _P(cfg["titulo"], st_h1), Spacer(1, 4.5), _P(cfg["subtitulo"], st_sub), Spacer(1, 27)]
    tb = cfg.get("tablero") or {}
    if tb.get("titulo"):
        F += [_P(_e(FP.visible(FP._sin_tags(tb["titulo"]))), st_h3), Spacer(1, 7.5)]
    F += [indice(cfg, piezas, W)]
    if tb.get("nota"):
        F += [Spacer(1, 6), _P(tb["nota"], st_nota)]
    F += [Spacer(1, 21), leyenda(W)]
    textos = list(cfg.get("resumen") or []) + list(cfg.get("lectura") or [])
    if textos:
        F += [Spacer(1, 27)]
        if cfg.get("resumen"):
            F += [_P("Resumen", st_h3), Spacer(1, 6)]
        for t, b in textos:
            F += [KeepTogether([_P(t, st_rh), Spacer(1, 1.5), _P(b, st_rb)]), Spacer(1, 9)]
    return F + [PageBreak()]


# ───────── una pieza ─────────
SIGLAS = {"VO", "UGC", "POV", "IA", "CTA", "PIP", "ASMR", "TV"}
PROPIOS = {"OMNI": "Omni", "VEO": "Veo", "MENTRA": "Mentra", "NANOBANANA": "Nanobanana", "GOOGLE": "Google"}
PALABRA_MAYUS = re.compile(r"\b[A-ZÁÉÍÓÚÑ][A-ZÁÉÍÓÚÑ\-]*[A-ZÁÉÍÓÚÑ]\b")


def en_oracion(s):
    """El formato de la cabecera en oración, como la spec: «PIZARRA FACELESS · A-ROLL DE 10 s» → «Pizarra faceless · a-roll
    de 10 s» · «PIZARRA FACELESS en OMNI» → «Pizarra faceless en Omni». Las siglas (VO, UGC, POV…) quedan."""
    s = PALABRA_MAYUS.sub(lambda m: m.group(0) if m.group(0) in SIGLAS else PROPIOS.get(m.group(0), m.group(0).lower()),
                          str(s or ""))
    return s[:1].upper() + s[1:]


def _cabecera(v, p, W):
    d = p["datos"]
    izq = [_P(_e(v["n"]), st_h2), Spacer(1, 3)]
    if d.get("formato"):
        izq += [_P(_e(en_oracion(d["formato"])), st_fmt)]
    datos = []
    if not p["omni"]:
        dm = d.get("dur_media")
        datos.append(ic("reloj", 12, ACC, 9.75, 6) + f"{d['bloques']} bloque{'s' * (d['bloques'] != 1)}"
                     + (f" de unos {_coma(dm)} s" if dm else ""))
        md, dv = d["madres"], d["derivadas"]
        txt = f"{md} madre{'s' * (md != 1)}" + (f" y {dv} derivada{'s' * (dv != 1)}" if dv else "")
        datos.append(cj("fr", 8.25, 15, 9.75, 2.25) + (cj("fo", 8.25, 15, 9.75, 0) if dv else "") + _hueco(6, 9.75) + txt)
    if d.get("ref"):
        datos.append(ic("libro", 12, ACC, 9.75, 6) + f"Referencia {_e(d['ref'])}"
                     + (f", nivel {_e(d['nivel'].lower())}" if d.get("nivel") else ""))
    if d.get("carpeta"):
        datos.append(ic("carpeta", 12, ACC, 9.75, 6) + _e(d["carpeta"]))
    ref = FP.referencia(p) if not p["omni"] else next(
        (s for s in v.get("secciones") or [] if str(s.get("t", "")).startswith("REFERENCIA")), None)
    fig_w = 63.0 if ref and ref.get("img") and Path(ref["img"]).exists() else 0.0
    iw = W - (fig_w + 21 if fig_w else 0)
    if datos:
        cw = (iw - 15) / 2
        filas = [[_P(datos[i], st_dato), _P(datos[i + 1], st_dato) if i + 1 < len(datos) else ""]
                 for i in range(0, len(datos), 2)]
        t = Table(filas, colWidths=[cw + 15, cw], hAlign="LEFT")
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, -1), 15),
                               ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5)]))
        izq += [Spacer(1, 9), t]
    if not fig_w:
        return [Regla(), Spacer(1, 16.5)] + izq
    cap = FP._sin_tags(ref.get("img_cap", "")).split(" · ")[0].replace(" @ ", " · ")
    fig = [_P(_e(cap), st_cap), Spacer(1, 4.5), Imagen(ref["img"], 63, 112, radio=3)]
    t = Table([[izq, fig]], colWidths=[iw + 21, fig_w])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, 0), 21),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return [Regla(), Spacer(1, 16.5), t]


class CuadroNombre(Flowable):
    """Columna derecha de «El video, en orden»: el cuadro (madre / derivada con el n.º de su madre) + el nombre."""

    def __init__(self, g):
        super().__init__()
        self.g = g

    def wrap(self, aw, ah):
        self.w = aw
        self.tw = aw - 15 - 6
        nom = self.g["imagen"]
        self.fs = max(6.5, min(9.0, 9.0 * self.tw / max(pdfmetrics.stringWidth(nom, "PopM", 9.0), 1)))
        return aw, 27

    def draw(self):
        c = self.canv
        caja(c, "fo" if self.g["es_derivada"] else "fr", 0, 0, 15, 27, self.g["madre_n"], 9, borde=1.125, radio=2.25)
        c.saveState()
        c.setFillColor(INK)
        c.setFont("PopM", self.fs)
        c.drawString(21, 13.5 - self.fs * 0.36, self.g["imagen"])
        c.restoreState()


def _video_en_orden(p, W):
    data = []
    for g in p["guion"]:
        pd = " · ".join(x for x in (g.get("parte"), g.get("dur")) if x)
        mid = ([_P(_e(pd), st_pd), Spacer(1, 1.5)] if pd else []) + [_P(_e(g["habla"]), st_habla)]
        data.append([_P(str(g["n"]), st_n), mid, CuadroNombre(g)])
    t = Table(data, colWidths=[33, W - 33 - 96, 96], hAlign="LEFT")
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (1, 0), (1, -1), 10.5),
                           ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
                           ("LINEABOVE", (0, 0), (-1, 0), 0.75, INK), ("LINEBELOW", (0, 0), (-1, -1), 0.75, LINEA)]))
    return [CondPageBreak(120), Spacer(1, 27), _P("El video, en orden", st_h3), Spacer(1, 3), t]


def _frasco():
    import etiqueta_mentra as EM
    ruta = EM.FOTO
    col = [_P(ic("clip", 12, INK, 9, 4.5) + "Adjuntá", st_adj), Spacer(1, 6)]
    if Path(ruta).exists():
        col += [Imagen(ruta, 42, 76.5, radio=3, cubrir=False, fondo=BLANCO, pad=(7.5, 3)), Spacer(1, 6)]
    col += [_P(_e(str(ruta)), st_ruta)]
    return col


def _miniatura(ruta, lado=360):
    """Copia chica (≤ `lado` px) de una foto de AVATARS para no meter 2-3 MB por foto en el PDF. La clave lleva el
    NOMBRE CON EXTENSIÓN: en AVATARS conviven `m (24).png` y `m (24).jpeg` (otras personas, 25-11)."""
    import tempfile
    ruta = Path(ruta)
    try:
        dst = Path(tempfile.gettempdir()) / "pdf_flujo_mini" / f"{ruta.name}.{int(ruta.stat().st_mtime)}.{lado}.png"
        if not dst.is_file():
            from PIL import Image
            dst.parent.mkdir(parents=True, exist_ok=True)
            with Image.open(ruta) as im:
                im.thumbnail((lado, lado))
                im.save(dst)
        return dst
    except Exception:                                    # noqa: BLE001 — sin PIL o foto rota: la original
        return ruta


def _adjuntos(fotos):
    """25-11: columna «Adjuntá» con la miniatura + el nombre (con extensión) de CADA archivo de la línea de Flow."""
    col = [_P(ic("clip", 12, INK, 9, 4.5) + "Adjuntá", st_adj), Spacer(1, 6)]
    for i, ruta in enumerate(fotos):
        col += ([Spacer(1, 9)] if i else []) + [
            Imagen(_miniatura(ruta), FRASCO_W - 12, 120, radio=3, cubrir=False, fondo=BLANCO, pad=(3, 3)),
            Spacer(1, 4), _P(_e(ruta.name), st_adj)]
    return col


def necesita_frasco(texto):
    """La MISMA regla que el .html (html_produccion.necesita_frasco); si no se puede importar, la de la etiqueta."""
    try:
        from html_produccion import necesita_frasco as nf
    except Exception:                                    # noqa: BLE001
        import etiqueta_mentra as EM
        return EM.con_frasco(FP._sin_tags(texto))
    return nf(texto)


def _fila_imagen(f, W):
    bw = W - RIEL_W - RIEL_GAP
    iw = bw - 2 * PAD_X
    sec = f["sec"]
    izq = [_P(f"Paso {f['paso']} · {'madre' if f['es_madre'] else 'derivada'}", st_paso), Spacer(1, 1.5),
           _P(_e(f["nombre"]), st_nom)]
    resto = sec["t"].split("—", 1)[1].split("·", 1)[1].strip() if "·" in sec["t"].split("—", 1)[-1] else ""
    resto = re.sub(r"^derivada\s*", "", resto).strip(" ·")
    if f.get("padre_nombre"):
        resto = re.sub(r"^←\s*" + re.escape(f["padre_nombre"]) + r"\b\s*", "", resto, flags=re.I).strip()
    resto = resto.strip("()").strip()
    resto = resto[:1].upper() + resto[1:].lower() if resto else ""
    if resto:
        izq += [_P(_e(resto), st_nota)]
    tool, tw = _herramienta("img", "Nanobanana", NANO)
    cuerpo = [_dos(izq, tool, bw, tw, "BOTTOM"), Spacer(1, 7.5)]
    pr = _P(sec.get("cita", ""), st_pr)
    fotos = FP.adjuntos(sec)          # 25-11: la foto de cada archivo a adjuntar (avatar, frasco); sin línea de Flow, el frasco
    if fotos or necesita_frasco(sec.get("cita", "")):
        t = Table([[_adjuntos(fotos) if fotos else _frasco(), pr]], colWidths=[FRASCO_W, iw - FRASCO_W])
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, 0), 12),
                               ("LEFTPADDING", (1, 0), (1, 0), 13.5), ("TOPPADDING", (0, 0), (-1, -1), 0),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 0), ("LINEAFTER", (0, 0), (0, 0), 0.75, BORDE_FR)]))
        caja_f = [t]
    else:
        caja_f = [pr]
    for k in ("texto",):
        if sec.get(k):
            caja_f += [Spacer(1, 6), _P(sec[k], st_nota)]
    txt = _pa().texto_copiable(sec.get("cita", ""))
    if txt:
        caja_f += [TiraCopia(txt, "nano", iw)]
    return FilaRiel(("madre", f["madre_n"]) if f["es_madre"] else ("derivada", f["madre_n"], f["madre_nombre"]),
                    cuerpo + [Caja(caja_f)], False)


def _fila_video(f, W):
    bw = W - RIEL_W - RIEL_GAP
    iw = bw - 2 * PAD_X
    pb = f["partes"]
    cab = f"Bloque {f['n']}"
    meta = []
    if pb.get("parte"):
        meta.append(_e(pb["parte"]))
    if pb.get("dur"):
        meta.append(ic("reloj", 9.75, MUT, 9.75, 3) + _e(pb["dur"]))
    izq = _P(cab + "".join(_hueco(7.5, 9.75) + f"<font name='Pop' size='9.75' color='{_hex(MUT)}'>{m}</font>"
                           for m in meta), st_bq)
    tool, tw = _herramienta("video", "Veo 3.1", VEO)
    cuerpo = [_dos(izq, tool, bw, tw, "MIDDLE", pad_top=1.5), Spacer(1, 7.5)]
    dicho = f"“{_e(pb['habla'])}"
    if pb.get("relleno"):
        dicho += (f" <font color='{_hex(ROJO)}'>" + ic("tijera", 9.75, ROJO, 12, 3) + f"{_e(pb['relleno'])}</font>")
    caja_f = [_P(dicho + "”", st_dicho)]
    tec = []
    if pb.get("cast"):
        tec.append(_P(ic("persona", 9.75, MUT, 9, 4.5) + _e(pb["cast"]), st_tec))
    tec += [_P(_e(t), st_tec) for t in pb.get("tec") or []]
    if tec:
        caja_f += [Spacer(1, 7.5)]
        for j, x in enumerate(tec):
            caja_f += ([Spacer(1, 2.25)] if j else []) + [x]
    for rot, txt in pb.get("copias") or []:
        caja_f += [TiraCopia(txt, FP._tipo(rot), iw)]
    return FilaRiel(("video",), cuerpo + [Caja(caja_f)], False)


def _orden_de_trabajo(p, W):
    n = sum(1 for fam in p["familias"] for f in fam["filas"] if f["tipo"] == "imagen")
    head = [Spacer(1, 33), _P("Orden de trabajo", st_h3), Spacer(1, 3),
            _P(f"{n} paso{'s' * (n != 1)}. Cada imagen y, enseguida, los videos que salen de ella.", st_intro),
            Spacer(1, 16.5)]
    F = []
    for fam in p["familias"]:
        filas = [(_fila_imagen if f["tipo"] == "imagen" else _fila_video)(f, W) for f in fam["filas"]]
        filas[-1].ultima = True
        F += filas + [Spacer(1, 13.5)]
    if F:
        F[0] = KeepTogether(head + [F[0]])
    return [CondPageBreak(160)] + F


def _img_lista(ruta, w, cap=None):
    p = Path(str(ruta))
    if not p.exists():
        return [Spacer(1, 1)]
    iw, ih = ImageReader(str(p)).getSize()
    out = [Imagen(p, w, w * ih / iw, radio=3)]
    if cap:
        out += [Spacer(1, 4.5), _P(cap, st_xc)]
    return out


def _celda(x, ancho):
    """Casilla de una tabla de siempre (b-roll, banco…) con los tokens nuevos: el texto y, si trae prompts, su franja
    de copia (naranja Nanobanana / violeta Veo-Omni-bloque) — mismo `partes_celda` que el layout viejo."""
    partes = _pa().partes_celda(x)
    if partes is None:
        return _P(str(x), st_xtc)
    out = []
    for trozo, rotulo, txt in partes:
        out.append(_P(trozo, st_xtc))
        if rotulo and txt:
            out.append(TiraCopia(txt, FP._tipo(rotulo), ancho))
    return out


def seccion(sec, W):
    """Una sección «de siempre» (antes / después del flujo) con el mismo contenido y los tokens nuevos."""
    s = [Spacer(1, 21), _P(_e(FP.visible(FP._sin_tags(sec.get("t", "")))), st_h3), Spacer(1, 6)]
    if sec.get("cita"):
        q = [_P(f"“{sec['cita']}”", st_xq)]
        if str(sec.get("t", "")).startswith(FP.T_PROMPT):
            t = _pa().texto_copiable(sec["cita"])
            if t:
                q += [TiraCopia(t, "nano", W - 2 * PAD_X)]
        s += [Caja(q), Spacer(1, 6)]
    if sec.get("texto"):
        s += [_P(sec["texto"], st_x)]
    for b in sec.get("bullets") or []:
        s += [_P(f"•&nbsp;&nbsp;{b}", st_xi)]
    if sec.get("img"):
        s += [Spacer(1, 6)] + _img_lista(sec["img"], float(sec.get("img_w", W / 2.835)) * 2.835, sec.get("img_cap"))
    if sec.get("imgs"):
        ims = sec["imgs"]
        wmm = float(sec.get("img_w", min(44, (W / 2.835 - 4 * (len(ims) - 1)) / len(ims))))
        fila = [[_img_lista(x["img"], wmm * 2.835, x.get("cap")) for x in ims]]
        t = Table(fila, colWidths=[(wmm + 4) * 2.835] * len(ims), hAlign="LEFT")
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 4 * 2.835)]))
        s += [Spacer(1, 6), t]
    if sec.get("tabla"):
        tb = sec["tabla"]
        ws = _escalar(tb.get("widths") or [1] * len(tb["cols"]), W)
        data = [[_P(_e(FP.visible(FP._sin_tags(h))), st_xth) for h in tb["cols"]]]
        data += [[_celda(x, ws[j] - 7.5) for j, x in enumerate(r)] for r in tb["rows"]]
        t = Table(data, colWidths=ws, repeatRows=1, hAlign="LEFT")
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 7.5), ("TOPPADDING", (0, 0), (-1, -1), 6),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, 0), 0),
                               ("LINEBELOW", (0, 0), (-1, 0), 0.75, INK),
                               ("LINEBELOW", (0, 1), (-1, -1), 0.75, LINEA)]))
        s += [Spacer(1, 4.5), t]
    return [KeepTogether(s)] if len(s) < 8 and not sec.get("tabla") else s


def pieza(v, p, W):
    """Los flowables de una pieza con el layout nuevo (sin el salto de página del final)."""
    F = [KeepTogether(_cabecera(v, p, W))]
    if p["omni"]:
        doc = str(p["omni"]["doc"])
        F += [Spacer(1, 21), Caja([_P(ic("flecha", 13.5, ACC, 10.5, 7.5) + f"Va en Google Omni: {_e(doc)}", st_omni),
                                   Spacer(1, 3),
                                   _P(_e(p["omni"].get("nota") or "Esta pieza no se arma con Nanobanana + Veo: "
                                         "sale entera de ese doc."), st_intro)])]
        return F
    if v.get("metricas_img"):
        F += [Spacer(1, 9)] + _img_lista(v["metricas_img"], W, v.get("metricas_cap"))
    for s in p.get("antes") or []:
        F += seccion(s, W)
    F += _video_en_orden(p, W)
    F += _orden_de_trabajo(p, W)
    for s in p.get("despues") or []:
        F += seccion(s, W)
    return F


# ───────── el .md gemelo de una pieza con flujo ─────────
def md_pieza(v, p, md, md_sec):
    """Líneas del .md de una pieza nueva, en el MISMO orden que el PDF. `md` / `md_sec` = los de pdf_auditoria."""
    d = p["datos"]
    L = ["---", "", f"## {md(v['n'])} · {md(v.get('archivo', ''))}", "",
         md(v.get("meta", "")) + (f" · **{md(v['veredicto_badge'])}**" if v.get("veredicto_badge") else ""), ""]
    if p["omni"]:
        return L + [f"**Va en Google Omni:** `{p['omni']['doc']}` — "
                    + (p["omni"].get("nota") or "esta pieza sale entera de ese doc."), ""]
    dm = d.get("dur_media")
    L += [f"{d['bloques']} bloques" + (f" de unos {_coma(dm)} s" if dm else "")
          + f" · {d['madres']} madres y {d['derivadas']} derivadas"
          + (f" · referencia {d['ref']}" if d.get("ref") else "") + (f", nivel {d['nivel'].lower()}" if d.get("nivel")
                                                                       else "")
          + (f" · `{d['carpeta']}`" if d.get("carpeta") else ""), ""]
    ref = FP.referencia(p)
    if ref:
        L += md_sec({k: x for k, x in ref.items() if k != "t"}) if ref.get("img") else []
    for s in p.get("antes") or []:
        L += md_sec(s)
    L += ["### El video, en orden", "", "| # | parte · duración | lo que dice | imagen |", "|---|---|---|---|"]
    for g in p["guion"]:
        im = f"{g['imagen']} ({'derivada de ' + g['madre_nombre'] if g['es_derivada'] else 'madre'} {g['madre_n']})"
        L += [f"| {g['n']} | {' · '.join(x for x in (g.get('parte'), g.get('dur')) if x)} | "
              f"{g['habla'].replace('|', chr(92) + '|')} | {im} |"]
    L += ["", "### Orden de trabajo", ""]
    for fam in p["familias"]:
        for f in fam["filas"]:
            if f["tipo"] == "imagen":
                tipo = "madre" if f["es_madre"] else f"derivada de {f.get('padre_nombre') or f['madre_nombre']}"
                L += [f"#### Paso {f['paso']} · {tipo} — {f['nombre']} (Nanobanana)", ""]
                if f["sec"].get("flow"):       # 12-11: «adjuntá: avatar + frasco → renombrar …» del spec (avatar_a_adjuntar)
                    L += [md(f["sec"]["texto"]), ""]
                elif necesita_frasco(f["sec"].get("cita", "")):
                    import etiqueta_mentra as EM
                    L += [f"_adjuntá la foto del frasco: `{EM.FOTO}`_", ""]
                L += ["```", md(f["sec"].get("cita", "")), "```", ""]
            else:
                pb = f["partes"]
                L += [f"#### Bloque {f['n']}" + "".join(f" · {x}" for x in (pb.get("parte"), pb.get("dur")) if x)
                      + " (Veo 3.1)", ""]
                if pb.get("relleno"):
                    L += [f"_relleno (se corta al editar): {pb['relleno']}_", ""]
                for _rot, txt in pb.get("copias") or []:
                    L += ["```", txt, "```", ""]
    for s in p.get("despues") or []:
        L += md_sec(s)
    return L
