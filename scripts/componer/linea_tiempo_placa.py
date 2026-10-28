"""linea_tiempo_placa.py — LÍNEA DE TIEMPO animada con código, partida en PLANOS (mitad de ARRIBA del split).

QUÉ HACE
  Una línea horizontal con N hitos (nodos) que se ENCIENDEN en DORADO al ritmo de la voz, con un rótulo BLANCO
  arriba de cada nodo («2 SEMANAS», «1 MES», «3 MESES»), y la parte en PLANOS como si fuera filmada: un mp4 por
  plano (`<nombre>-1.mp4` … `<nombre>-N.mp4`), cada uno con su ENCUADRE (general / cerrado / medio / travelling).
  Fondo #1A1A1A liso · nodo apagado = anillo gris #6B6B6B · nodo encendido = disco dorado #C8941E con halo y onda ·
  tramo recorrido = línea dorada sólida con brillo · tramo por recorrer = punteado gris · rótulos Red Hat Display
  800 BLANCO (contraste medido: oro 6,4 · blanco 17,4 sobre #1A1A1A). Sin otros textos ni datos (sin escala).
  Encendido = 7 cuadros: gris→oro en 3, pop ×1,08 del nodo y del rótulo (anclado abajo), onda dorada ~10 cuadros.

TIEMPOS — todos RELATIVOS al inicio del tramo de la línea de tiempo (= 0)
  --dur     largo total del tramo (s).
  --cortes  instantes de los cortes entre planos (N-1 valores crecientes dentro de (0, dur)).
  --hitos   instante en que se ENCIENDE cada nodo (= ataque de la palabra: «semanas», «mes», «meses»).
  Con el ARMADO: cada valor = t en el armado − t de inicio del tramo. El mp4 del plano k se pega en
  (inicio del tramo + corte k-1). Cada plano dura su tramo + `--cola` (0,2 s, la animación sigue) y nunca más de
  2,2 s (tope de b-roll, `tope_broll.py`); un plano > 2,24 s corta con error (salvo `--tolerancia`: UNO hasta 2,6 s).
  El punto dorado sale del inicio y llega al nodo 1 en su hito; espera ahí hasta el plano `travelling` (si hay) y
  llega a cada nodo siguiente justo en su hito (después de `--espera` 0,5 s quieto en el anterior).

ENCUADRES (`--encuadres`, uno por plano, en orden; default = el plan de H68)
  general         los N nodos y rótulos enteros (escala automática).
  cerrado:i       sobre el nodo i (1 = el primero); el rótulo más largo ≈ 80 % del ancho.
  medio:i         sobre el nodo i a 0,8 × cerrado.
  travelling:i-j  la cámara viaja del nodo i al j mientras avanza la línea (0,6 × cerrado).
  En cerrado/medio la cámara se corre sola (≤ ±200) para que ningún rótulo encendido ni nodo quede CORTADO por el
  borde (entero adentro o entero afuera). El ÚLTIMO plano late suave (último nodo 1 → 1,06, período 0,8 s;
  `--sin-latido` lo apaga). Si un hito cae en un plano donde no se ve su nodo, avisa.

GEOMETRÍA
  Lienzo 1080×1920 a escala 1 en el split `orden: clip_arriba` (franja_y 447): lo legible queda en `--zona` 500-1260
  (centro 880), fuera de la costura y del sub (≈1280-1400). Todo lo demás es fondo liso.
  TAMAÑO (aviso A6 del 28-10): el alto de la «l» de los rótulos es ≥ `--alto-l` (47 px; regla 46, piso 41 de Red Hat
  Display) en TODOS los planos. El general achica la SEPARACIÓN de los nodos (no la letra) hasta que los N rótulos
  entren en fila con 40 px de margen y ≥ 40 px entre rótulo y rótulo; si así no entran, frena («no entran en fila»:
  acortar los rótulos o apilarlos en vertical). Cada sidecar trae `alto_l_px` (calculado con la fuente).

SALIDAS
  <out-dir>/<nombre>-<k>.mp4        H.264 yuv420p, convertido y etiquetado bt709, 30 fps, sin audio.
  <out-dir>/<nombre>-<k>.mp4.json   sidecar: plano, tiempos, cámara, sha1, ORO MEDIDO en el mp4 decodificado.
  <out-dir>/<nombre>.json           resumen de los planos + el comando exacto para re-renderizar.
  --tira <jpg>     hoja de contacto (un cuadro por plano, ventana visible del split, del mp4 ya codificado).
  --cuadros <dir>  JPG 540 de ancho por plano (mitad del plano y hito + 0,3 s) para `leer_frames.py`.
  Nunca pisa: si ya existe un mp4 de salida frena (re-render = `--forzar`).

USO (H68, tiempos del plan sobre el crudo)
  python scripts/componer/linea_tiempo_placa.py --out-dir <proy>/ad1/broll --nombre h68-cuerpo-linea-tiempo \
      --cortes 1.17 2.42 3.45 5.39 6.29 7.65 --dur 9.46 --hitos 0.65 3.61 5.55 --forzar
  Rótulos: --etiquetas "2 SEMANAS" "1 MES" "3 MESES" (≤ 15 caracteres, 1 renglón). Tarda ~1 min, sin GPU.
"""
import argparse
import hashlib
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

W, H, FPS = 1080, 1920, 30
REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "comun"))
try:
    import tope_broll as TB  # noqa: E402
    TOPE = float(TB.TOPE_BROLL_S)
    TOL = float(getattr(TB, "TOLERANCIA_S", 0.04))
    TOPE_EST = float(getattr(TB, "TOPE_ESTIRADO_S", 2.6))
except Exception:  # el tope no puede faltar: valores de 10-10
    TOPE, TOL, TOPE_EST = 2.2, 0.04, 2.6

NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
FUENTE_DEF = REPO / "fonts" / "_candidatas2" / "RedHatDisplay[wght].ttf"

BG = (26, 26, 26)        # #1A1A1A
ORO = (200, 148, 30)     # #C8941E
GRIS = (107, 107, 107)   # #6B6B6B
BLANCO = (255, 255, 255)

# geometría en unidades de MUNDO (escala 1 = píxel del lienzo)
D_MIN = 380.0            # separación mínima entre nodos
R_ON, R_OFF, ANILLO = 26.0, 22.0, 6.0
G_ORO, G_GRIS = 9.0, 6.0
DASH, GAP = 22.0, 14.0
R_CAB, R_INI = 11.0, 8.0
INICIO = -150.0          # la línea arranca 150 a la izquierda del nodo 1
ETQ_PX, ETQ_BASE = 64.0, -52.0   # cuerpo del rótulo y su línea de base (arriba del nodo)
POP, LATIDO = 1.08, 0.03
SS, SH = 2, 4            # supermuestreo y sub-píxel de cv2
BAND0, BAND1 = 440, 1480  # sólo se dibuja esta franja; el resto es fondo
MARGEN_ETQ, MARGEN_NODO = 40.0, 6.0
GAP_ETQ_PX = 40.0        # aire mínimo entre dos rótulos vecinos en el general (px de pantalla)
DEF_ENC = ["general", "cerrado:1", "travelling:1-2", "medio:2", "medio:3", "general", "cerrado:3"]


def lum(rgb):
    def c(v):
        v = v / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * c(r) + 0.7152 * c(g) + 0.0722 * c(b)


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def eoc(u):  # ease out cubic
    return 1 - (1 - u) ** 3


def eios(u):  # ease in-out sine
    return 0.5 - 0.5 * math.cos(math.pi * u)


def cl(v, a=0.0, b=1.0):
    return a if v < a else b if v > b else v


def lerp(a, b, u):
    return a + (b - a) * u


def lerpc(c1, c2, u):
    return tuple(int(round(lerp(x, y, u))) for x, y in zip(c1, c2))


class Rotulos:
    def __init__(self, fuente, peso):
        self.fuente, self.peso = str(fuente), int(peso)
        self._f, self._m = {}, {}

    def font(self, size):
        size = max(4, int(round(size)))
        f = self._f.get(size)
        if f is None:
            f = ImageFont.truetype(self.fuente, size)
            try:
                f.set_variation_by_axes([self.peso])
            except Exception:
                pass  # fuente estática: queda su peso
            self._f[size] = f
        return f

    def bbox(self, texto, size):  # tinta relativa a (izquierda, línea de base)
        return self.font(size).getbbox(texto, anchor="ls")

    def mascara(self, texto, size):
        size = max(4, int(round(size)))
        k = (texto, size)
        m = self._m.get(k)
        if m is None:
            f = self.font(size)
            x0, y0, x1, y1 = f.getbbox(texto, anchor="ls")
            pad = 2
            im = Image.new("L", (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad), 0)
            ImageDraw.Draw(im).text((-x0 + pad, -y0 + pad), texto, font=f, fill=255, anchor="ls")
            m = (np.asarray(im, dtype=np.float32) / 255.0, pad + (x1 - x0) / 2.0, float(-y0 + pad))
            self._m[k] = m
        return m


def P(x, y):
    return (int(round(x * (1 << SH))), int(round(y * (1 << SH))))


def Rr(r):
    return max(1, int(round(r * (1 << SH))))


def anillo_alfa(cv, xc, yc, r, grosor, color, alfa):
    if alfa <= 0.01:
        return
    pad = r + grosor + 4
    x0, y0 = int(max(0, xc - pad)), int(max(0, yc - pad))
    x1, y1 = int(min(cv.shape[1], xc + pad)), int(min(cv.shape[0], yc + pad))
    if x0 >= x1 or y0 >= y1:
        return
    roi = cv[y0:y1, x0:x1]
    capa = roi.copy()
    cv2.circle(capa, P(xc - x0, yc - y0), Rr(r), color, max(1, int(round(grosor))), cv2.LINE_AA, SH)
    cv[y0:y1, x0:x1] = cv2.addWeighted(capa, alfa, roi, 1 - alfa, 0)


def pegar(cv, arr, ox, oy, color, alfa):
    h, w = arr.shape
    x0, y0 = int(round(ox)), int(round(oy))
    cx0, cy0 = max(0, x0), max(0, y0)
    cx1, cy1 = min(cv.shape[1], x0 + w), min(cv.shape[0], y0 + h)
    if cx0 >= cx1 or cy0 >= cy1 or alfa <= 0.003:
        return
    a = arr[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0, None] * float(alfa)
    roi = cv[cy0:cy1, cx0:cx1].astype(np.float32)
    roi = roi * (1 - a) + np.array(color, np.float32) * a
    cv[cy0:cy1, cx0:cx1] = np.clip(roi + 0.5, 0, 255).astype(np.uint8)


def parse_enc(e, n):
    e = e.strip().lower()
    if e == "general":
        return ("general", None, None)
    tipo, _, arg = e.partition(":")
    try:
        if tipo in ("cerrado", "medio"):
            i = int(arg) - 1
            if 0 <= i < n:
                return (tipo, i, None)
        elif tipo == "travelling":
            a, _, b = arg.partition("-")
            i, j = int(a) - 1, int(b) - 1
            if 0 <= i < n and 0 <= j < n and i != j:
                return (tipo, i, j)
    except ValueError:
        pass
    raise SystemExit(f"!! encuadre inválido «{e}» (general · cerrado:i · medio:i · travelling:i-j, i de 1 a {n})")


class Linea:
    """Mundo: nodos, rótulos, punto dorado, cámaras por plano."""

    def __init__(self, a, rot):
        self.a, self.rot = a, rot
        self.etq = a.etiquetas
        self.n = len(self.etq)
        self.h = list(a.hitos)
        # medidas de los rótulos en mundo (cuerpo ETQ_PX)
        ref = 640
        self.bb = []
        for t in self.etq:
            x0, y0, x1, y1 = rot.bbox(t, ref)
            k = ETQ_PX / ref
            self.bb.append((x1 - x0) * k)  # ancho de tinta
        self.y0tinta = min(rot.bbox(t, ref)[1] for t in self.etq) * ETQ_PX / ref  # negativo
        # alto de la «l» por unidad de cuerpo → escala mínima para que el rótulo mida --alto-l px
        self.l_ratio = -rot.bbox("l", ref)[1] / ref
        self.s_min = a.alto_l / (self.l_ratio * ETQ_PX)
        mg = MARGEN_ETQ + 1.0
        d = D_MIN
        if self.n > 1:
            d_lab = max(self.bb[i] / 2 + self.bb[i + 1] / 2 + GAP_ETQ_PX / self.s_min for i in range(self.n - 1))
            d_fit = ((W - 2 * mg) / self.s_min - (self.bb[0] + self.bb[-1]) * POP / 2) / (self.n - 1)
            if d_lab > d_fit + 1e-6:
                raise SystemExit(f"!! los {self.n} rótulos no entran en fila con la «l» a {a.alto_l:g} px "
                                 f"(harían falta {d_lab:.0f} de separación y entran {d_fit:.0f}): acortá los rótulos "
                                 f"o apilalos en una línea vertical")
            d = max(min(D_MIN, d_fit), d_lab)
        self.d = d
        self.x = [i * d for i in range(self.n)]
        top = ETQ_BASE + self.y0tinta * POP
        bot = R_ON * POP
        self.cy = (top + bot) / 2.0
        self.alto = bot - top
        self.yc = (a.zona[0] + a.zona[1]) / 2.0
        anchos = max(self.bb)
        self.s_c = min(2.6, a.cerrado_ancho * W / anchos, (a.zona[1] - a.zona[0]) * 0.80 / self.alto)
        xlab0 = min(self.x[i] - self.bb[i] * POP / 2 for i in range(self.n))
        xmax = max(self.x[-1] + R_ON * POP, max(self.x[i] + self.bb[i] * POP / 2 for i in range(self.n)))
        s_alto = (a.zona[1] - a.zona[0]) / self.alto
        xmin = min(INICIO - R_INI, xlab0)
        if (W - 2 * mg) / (xmax - xmin) < self.s_min:  # el punto de inicio queda afuera: entra desde el borde
            xmin = min(xlab0, -R_ON * POP)
        self.s_g = min((W - 2 * mg) / (xmax - xmin), s_alto)
        if self.s_g < self.s_min * 0.999:
            raise SystemExit(f"!! el general no llega a la «l» de {a.alto_l:g} px (la --zona es baja)")
        self.cx_g = (xmin + xmax) / 2

    def alto_l_px(self, s):
        return ETQ_PX * s * self.l_ratio
        self.segs = []
        self.ultimo_t0 = None

    # --- punto dorado ---------------------------------------------------------------------------------
    def armar_segmentos(self, planos):
        h = self.h
        trav = {}
        for (t0, t1, enc) in planos:
            if enc[0] == "travelling" and enc[2] == enc[1] + 1:
                trav[enc[2]] = t0
        dur0 = cl(h[0], 0.25, 1.0)
        segs = [(h[0] - dur0, h[0], INICIO, self.x[0])]
        for k in range(1, self.n):
            ta = trav.get(k, h[k - 1] + self.a.espera)
            ta = max(ta, h[k - 1] + 2.0 / FPS)
            ta = min(ta, h[k] - 0.25)
            segs.append((ta, h[k], self.x[k - 1], self.x[k]))
        self.segs = segs

    def cabeza(self, t):
        x = INICIO
        for (ta, tb, xa, xb) in self.segs:
            if t < ta:
                return xa  # quieto en el nodo anterior (o en el inicio)
            if t < tb:
                return lerp(xa, xb, ((t - ta) / (tb - ta)) ** 1.6)  # llega con velocidad = golpe
            x = xb
        return x

    # --- cámaras --------------------------------------------------------------------------------------
    def ext_etq(self, i):
        hw = self.bb[i] * POP / 2
        return self.x[i] - hw, self.x[i] + hw

    def chequeo(self, s, cx, t1):
        malos = []
        for i in range(self.n):
            if self.h[i] <= t1:  # rótulo encendido dentro del plano
                x0, x1 = self.ext_etq(i)
                X0, X1 = (x0 - cx) * s + W / 2, (x1 - cx) * s + W / 2
                if not ((X0 >= MARGEN_ETQ and X1 <= W - MARGEN_ETQ) or X1 <= 0 or X0 >= W):
                    malos.append(f"rótulo {i + 1}")
            r = R_ON * POP * (1 + 2 * LATIDO)
            X0, X1 = (self.x[i] - r - cx) * s + W / 2, (self.x[i] + r - cx) * s + W / 2
            if not ((X0 >= MARGEN_NODO and X1 <= W - MARGEN_NODO) or X1 <= 0 or X0 >= W):
                malos.append(f"nodo {i + 1}")
        return malos

    def camara_fija(self, enc, t1):
        tipo, i, _ = enc
        if tipo == "general":
            return self.s_g, self.cx_g, self.chequeo(self.s_g, self.cx_g, t1)
        s = self.s_c if tipo == "cerrado" else self.s_c * self.a.medio
        base = self.x[i]
        for _ in range(10):
            for d in sorted(range(-200, 201, 10), key=lambda v: (abs(v), v < 0)):
                if not self.chequeo(s, base + d, t1):
                    return s, base + d, []
            s *= 1.05
        return s, base, self.chequeo(s, base, t1)

    def camara(self, plano, t):
        t0, t1, enc, fija = plano["t0"], plano["t1"], plano["enc"], plano["cam"]
        if enc[0] != "travelling":
            return fija
        s = self.s_c * self.a.travelling
        i, j = enc[1], enc[2]
        sg = 1 if self.x[j] > self.x[i] else -1
        xa, xb = self.x[i] + sg * 60, self.x[j] - sg * 60
        u = eios(cl((t - t0) / max(1e-6, t1 - t0)))
        return (s, lerp(xa, xb, u), self.cy)

    # --- dibujo ---------------------------------------------------------------------------------------
    def estado(self, i, t):
        """(c gris→oro, pop nodo, alfa rótulo, escala rótulo, u de la onda o None)."""
        dt = t - self.h[i]
        if dt < 0:
            return 0.0, 1.0, 0.0, 1.0, None
        f = 1.0 / FPS
        c = cl((dt + f) / (3 * f))
        u = cl((dt + f) / (7 * f))
        pop = 1 + (POP - 1) * math.sin(math.pi * u) if u < 1 else 1.0
        if u < 0.45:
            se = 0.9 + 0.18 * eoc(u / 0.45)
        elif u < 1:
            se = POP - (POP - 1) * eios((u - 0.45) / 0.55)
        else:
            se = 1.0
        uo = dt / (10 * f)
        return c, pop, c, se, (uo if uo < 1 else None)

    def cuadro(self, t, cam, latir):
        s, cx, cy = cam
        yc = self.yc
        bh = BAND1 - BAND0

        def Xf(x):
            return (x - cx) * s + W / 2

        def Yf(y):
            return (y - cy) * s + yc - BAND0

        hx = self.cabeza(t)
        y_lin = Yf(0.0)
        respira = 1.0 + 0.08 * math.sin(2 * math.pi * t / 1.6)
        # --- brillo (a 1/4 de resolución, borroso) ---
        q = 0.25
        gw, gh = W // 4, bh // 4
        g = np.zeros((gh, gw), np.uint8)
        if hx > INICIO + 0.5:
            cv2.line(g, P(Xf(INICIO) * q, y_lin * q), P(Xf(hx) * q, y_lin * q), 150,
                     max(1, int(round(G_ORO * s * q * 1.6))), cv2.LINE_AA, SH)
        cv2.circle(g, P(Xf(hx) * q, y_lin * q), Rr(R_CAB * s * q * 1.5), 200, -1, cv2.LINE_AA, SH)
        for i in range(self.n):
            c, pop, _, _, _ = self.estado(i, t)
            if c > 0:
                cv2.circle(g, P(Xf(self.x[i]) * q, y_lin * q), Rr(R_ON * s * q * 1.5 * pop), int(255 * c), -1,
                           cv2.LINE_AA, SH)
        sig = max(1.5, 4.0 * min(1.6, s))
        gf = cv2.GaussianBlur(g, (0, 0), sig).astype(np.float32) / 255.0
        gf = cv2.resize(gf, (W, bh), interpolation=cv2.INTER_LINEAR)
        k = 0.42 * respira
        base = np.empty((bh, W, 3), np.float32)
        for ch in range(3):
            base[..., ch] = BG[ch] + gf * ORO[ch] * k
        base = np.clip(base + 0.5, 0, 255).astype(np.uint8)
        cvs = cv2.resize(base, (W * SS, bh * SS), interpolation=cv2.INTER_LINEAR)

        def X(x):
            return Xf(x) * SS

        Y = y_lin * SS
        # --- punteado gris (todo el recorrido; el oro lo tapa) ---
        xvis0, xvis1 = cx - W / (2 * s) - 40, cx + W / (2 * s) + 40
        gg = max(1, int(round(G_GRIS * s * SS)))
        x = INICIO
        while x < self.x[-1]:
            xe = min(x + DASH, self.x[-1])
            if xe >= xvis0 and x <= xvis1:
                cv2.line(cvs, P(X(x), Y), P(X(xe), Y), GRIS, gg, cv2.LINE_AA, SH)
            x += DASH + GAP
        # punto de inicio
        cv2.circle(cvs, P(X(INICIO), Y), Rr(R_INI * s * SS), ORO if hx > INICIO + 1 else GRIS, -1, cv2.LINE_AA, SH)
        # --- tramo dorado ---
        if hx > INICIO + 0.5:
            cv2.line(cvs, P(X(INICIO), Y), P(X(hx), Y), ORO, max(1, int(round(G_ORO * s * SS))), cv2.LINE_AA, SH)
        # --- nodos ---
        ondas, rotulos = [], []
        for i in range(self.n):
            c, pop, ra, se, uo = self.estado(i, t)
            xc = X(self.x[i])
            lat = 1.0
            if latir and i == self.n - 1 and c >= 1:
                lat = 1 + LATIDO * (1 - math.cos(2 * math.pi * (t - self.ultimo_t0) / 0.8))
            if c <= 0:
                cv2.circle(cvs, P(xc, Y), Rr((R_OFF + ANILLO / 2 + 1) * s * SS), BG, -1, cv2.LINE_AA, SH)
                cv2.circle(cvs, P(xc, Y), Rr(R_OFF * s * SS), GRIS, max(1, int(round(ANILLO * s * SS))),
                           cv2.LINE_AA, SH)
            elif c < 1:
                r = lerp(R_OFF, R_ON, c) * pop * s * SS
                cv2.circle(cvs, P(xc, Y), Rr(r + ANILLO * s * SS / 2), lerpc(BG, ORO, c), -1, cv2.LINE_AA, SH)
                cv2.circle(cvs, P(xc, Y), Rr(r), lerpc(GRIS, ORO, c), max(1, int(round(ANILLO * s * SS))),
                           cv2.LINE_AA, SH)
            else:
                cv2.circle(cvs, P(xc, Y), Rr(R_ON * pop * lat * s * SS), ORO, -1, cv2.LINE_AA, SH)
            if uo is not None:
                ondas.append((xc, uo))
            if ra > 0:
                rotulos.append((i, ra, se))
        # --- punto dorado (cabeza) ---
        cv2.circle(cvs, P(X(hx), Y), Rr(R_CAB * s * SS), ORO, -1, cv2.LINE_AA, SH)
        # --- ondas ---
        for xc, uo in ondas:
            r = R_ON * (1 + 1.6 * eoc(uo)) * s * SS
            anillo_alfa(cvs, xc, Y, r, 4.0 * s * SS, ORO, 0.85 * (1 - uo) ** 1.5)
        # --- rótulos ---
        for i, ra, se in rotulos:
            arr, icx, brow = self.rot.mascara(self.etq[i], ETQ_PX * s * se * SS)
            pegar(cvs, arr, X(self.x[i]) - icx, Yf(ETQ_BASE) * SS - brow, BLANCO, ra)
        band = cv2.resize(cvs, (W, bh), interpolation=cv2.INTER_AREA)
        fr = np.empty((H, W, 3), np.uint8)
        fr[:] = BG
        fr[BAND0:BAND1] = band
        return fr


def sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def decodificar(mp4, t):
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(mp4), "-frames:v", "1",
           "-vf", "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    r = subprocess.run(cmd, capture_output=True, creationflags=NO_WINDOW)
    if r.returncode or len(r.stdout) < W * H * 3:
        return None
    return np.frombuffer(r.stdout[:W * H * 3], np.uint8).reshape(H, W, 3)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out-dir", required=True, help="carpeta de salida (p. ej. <proy>/ad1/broll)")
    ap.add_argument("--nombre", default="linea-tiempo", help="prefijo: <nombre>-1.mp4 … <nombre>-N.mp4")
    ap.add_argument("--cortes", type=float, nargs="*", default=[], help="cortes entre planos (s, relativos)")
    ap.add_argument("--dur", type=float, required=True, help="largo del tramo (s)")
    ap.add_argument("--hitos", type=float, nargs="+", required=True, help="t en que se enciende cada nodo")
    ap.add_argument("--etiquetas", nargs="+", default=["2 SEMANAS", "1 MES", "3 MESES"])
    ap.add_argument("--encuadres", nargs="+", default=None, help="uno por plano (default = plan H68, 7 planos)")
    ap.add_argument("--cola", type=float, default=0.2, help="margen al final de cada plano (s)")
    ap.add_argument("--espera", type=float, default=0.5, help="quieto en un nodo antes de seguir (s)")
    ap.add_argument("--zona", type=float, nargs=2, default=[500, 1260], help="filas legibles del lienzo")
    ap.add_argument("--ventana", type=int, nargs=2, default=[447, 1472], help="filas visibles en el split")
    ap.add_argument("--cerrado-ancho", type=float, default=0.80, help="rótulo más largo / ancho en cerrado")
    ap.add_argument("--medio", type=float, default=0.80, help="escala medio = × cerrado")
    ap.add_argument("--travelling", type=float, default=0.60, help="escala travelling = × cerrado")
    ap.add_argument("--sin-latido", action="store_true", help="el último nodo no late en el último plano")
    ap.add_argument("--alto-l", type=float, default=47.0,
                    help="alto mínimo de la «l» de los rótulos en px, en todos los planos (regla 46, piso 41)")
    ap.add_argument("--fuente", default=str(FUENTE_DEF))
    ap.add_argument("--peso", type=int, default=800)
    ap.add_argument("--crf", type=int, default=14)
    ap.add_argument("--tolerancia", action="store_true", help="UN plano puede llegar a 2,6 s")
    ap.add_argument("--tira", help="hoja de contacto JPG")
    ap.add_argument("--cuadros", help="carpeta para JPG de verificación (540 de ancho)")
    ap.add_argument("--forzar", action="store_true", help="pisar los mp4 existentes")
    a = ap.parse_args(argv)

    n = len(a.etiquetas)
    for e in a.etiquetas:
        if len(e) > 15 or "\n" in e:
            raise SystemExit(f"!! rótulo «{e}»: ≤ 15 caracteres y 1 renglón")
    if len(a.hitos) != n:
        raise SystemExit(f"!! {len(a.hitos)} hitos para {n} rótulos")
    if any(b <= x for x, b in zip(a.hitos, a.hitos[1:])) or a.hitos[0] < 0 or a.hitos[-1] >= a.dur:
        raise SystemExit("!! hitos: crecientes y dentro de [0, dur)")
    cortes = list(a.cortes)
    if any(b <= x for x, b in zip(cortes, cortes[1:])) or (cortes and (cortes[0] <= 0 or cortes[-1] >= a.dur)):
        raise SystemExit("!! cortes: crecientes y dentro de (0, dur)")
    encs_txt = a.encuadres or (DEF_ENC if len(cortes) == 6 else None)
    if encs_txt is None or len(encs_txt) != len(cortes) + 1:
        raise SystemExit(f"!! hacen falta {len(cortes) + 1} encuadres (--encuadres), uno por plano")
    encs = [parse_enc(e, n) for e in encs_txt]
    if not Path(a.fuente).exists():
        raise SystemExit(f"!! no está la fuente {a.fuente}")

    lims = [0.0] + cortes + [a.dur]
    planos, avisos, estirados = [], [], 0
    for k in range(len(encs)):
        t0, t1 = lims[k], lims[k + 1]
        largo = t1 - t0
        if largo < 0.3:
            raise SystemExit(f"!! plano {k + 1} dura {largo:.2f} s (< 0,3 s = micro-plano)")
        if largo < 0.8:
            avisos.append(f"plano {k + 1} dura {largo:.2f} s (< 0,8 s)")
        if largo > TOPE + TOL:
            if a.tolerancia and largo <= TOPE_EST + TOL and estirados == 0:
                estirados += 1
                avisos.append(f"plano {k + 1} ESTIRADO a {largo:.2f} s (--tolerancia)")
            else:
                raise SystemExit(f"!! plano {k + 1} dura {largo:.2f} s > {TOPE} s (tope de b-roll): agregá un corte")
        nf = int(round(min(largo + a.cola, max(TOPE, largo)) * FPS))
        planos.append({"k": k + 1, "t0": t0, "t1": t1, "enc": encs[k], "txt": encs_txt[k], "nf": nf})

    out_dir = Path(a.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    salidas = [out_dir / f"{a.nombre}-{p['k']}.mp4" for p in planos]
    if not a.forzar:
        ya = [str(s) for s in salidas if s.exists()]
        if ya:
            raise SystemExit("!! ya existen (usar --forzar): " + ", ".join(ya))

    rot = Rotulos(a.fuente, a.peso)
    L = Linea(a, rot)
    L.armar_segmentos([(p["t0"], p["t1"], p["enc"]) for p in planos])
    L.ultimo_t0 = planos[-1]["t0"]
    for p in planos:
        if p["enc"][0] == "travelling":
            p["cam"] = None
            continue
        s, cx, malos = L.camara_fija(p["enc"], p["t1"])
        p["cam"] = (s, cx, L.cy)
        if malos:
            avisos.append(f"plano {p['k']} ({p['txt']}): cortado por el borde: {', '.join(malos)}")
    for p in planos:
        s = L.s_c * a.travelling if p["cam"] is None else p["cam"][0]
        p["alto_l"] = L.alto_l_px(s)
        if p["alto_l"] < a.alto_l - 0.5:
            raise SystemExit(f"!! plano {p['k']} ({p['txt']}): la «l» de los rótulos mide {p['alto_l']:.1f} px "
                             f"< {a.alto_l:g} (subí --travelling / --medio o acortá los rótulos)")
    for i, hit in enumerate(L.h):
        p = next(pp for pp in planos if pp["t0"] <= hit < pp["t1"])
        s, cx, _ = L.camara(p, hit)
        X = (L.x[i] - cx) * s + W / 2
        if X + R_ON * s < 0 or X - R_ON * s > W:
            avisos.append(f"el hito {i + 1} ({a.etiquetas[i]}, {hit:.2f} s) cae en el plano {p['k']} sin su nodo")
    for av in avisos:
        print("aviso:", av)

    t_ini = time.time()
    resumen = []
    for p, mp4 in zip(planos, salidas):
        side = mp4.with_name(mp4.name + ".json")
        if side.exists():
            side.unlink()
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               # ffmpeg 8: -color_primaries/-color_trc solos NO etiquetan (mandan las props del cuadro) → setparams
               "-vf", "scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:"
                      "colorspace=bt709:range=tv,format=yuv420p",
               "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", str(a.crf),
               "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
               "-color_range", "tv", "-movflags", "+faststart", "-an", str(mp4)]
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=NO_WINDOW)
        try:
            for f in range(p["nf"]):
                t = p["t0"] + f / FPS
                fr = L.cuadro(t, L.camara(p, t), not a.sin_latido and p is planos[-1])
                pr.stdin.write(fr.tobytes())
            pr.stdin.close()
            if pr.wait() != 0:
                raise RuntimeError(f"ffmpeg falló en {mp4.name}")
        except BaseException:
            try:
                pr.kill()
            except Exception:
                pass
            if mp4.exists():
                mp4.unlink()
            raise
        # oro medido en el mp4 decodificado: centro de un nodo encendido visible a mitad del plano
        oro = None
        tm = (p["t0"] + p["t1"]) / 2
        s, cx, cy = L.camara(p, tm)
        for i in range(n):
            if L.h[i] + 0.3 <= tm:
                X = (L.x[i] - cx) * s + W / 2
                Yp = (0 - cy) * s + L.yc
                if 30 < X < W - 30:
                    img = decodificar(mp4, tm - p["t0"])
                    if img is not None:
                        m = img[int(Yp) - 2:int(Yp) + 3, int(X) - 2:int(X) + 3].reshape(-1, 3).mean(0)
                        oro = {"t": round(tm - p["t0"], 3), "nodo": i + 1, "rgb": [round(v, 1) for v in m],
                               "dif_max": round(float(np.abs(m - np.array(ORO)).max()), 1)}
                    break
        info = {"script": "linea_tiempo_placa.py", "plano": p["k"], "encuadre": p["txt"],
                "t0": round(p["t0"], 3), "t1": round(p["t1"], 3), "largo_plano": round(p["t1"] - p["t0"], 3),
                "dur_archivo": round(p["nf"] / FPS, 3), "cuadros": p["nf"], "cola": a.cola,
                "camara": (None if p["cam"] is None else
                           {"escala": round(p["cam"][0], 3), "cx": round(p["cam"][1], 1)}),
                "hitos_en_plano": [round(hh, 3) for hh in L.h if p["t0"] <= hh < p["t1"]],
                "alto_l_px": round(p["alto_l"], 1),
                "oro_medido": oro, "sha1": sha1(mp4), "bytes": mp4.stat().st_size}
        side.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf8")
        resumen.append(info)
        print(f"plano {p['k']} {p['txt']:<15} {p['t0']:5.2f}→{p['t1']:5.2f}  archivo {info['dur_archivo']:.2f} s  "
              f"«l» {p['alto_l']:.1f} px  oro {'—' if not oro else oro['dif_max']}  → {mp4.name}")

    comando = ("python scripts/componer/linea_tiempo_placa.py --out-dir \"" + str(out_dir).replace("\\", "/") +
               f"\" --nombre {a.nombre} --cortes " + " ".join(f"{c:g}" for c in cortes) +
               f" --dur {a.dur:g} --hitos " + " ".join(f"{hh:g}" for hh in a.hitos) +
               " --etiquetas " + " ".join(f"\"{e}\"" for e in a.etiquetas) +
               " --encuadres " + " ".join(encs_txt) + f" --alto-l {a.alto_l:g} --forzar")
    total = {"script": "linea_tiempo_placa.py", "nombre": a.nombre, "dur": a.dur, "cortes": cortes,
             "hitos": a.hitos, "etiquetas": a.etiquetas, "encuadres": encs_txt, "alto_l": a.alto_l,
             "separacion_nodos": round(L.d, 1), "planos": resumen,
             "avisos": avisos, "contraste": {"oro": round(contraste(ORO, BG), 2),
                                             "blanco": round(contraste(BLANCO, BG), 2),
                                             "gris": round(contraste(GRIS, BG), 2)},
             "comando": comando, "seg": round(time.time() - t_ini, 1)}
    (out_dir / f"{a.nombre}.json").write_text(json.dumps(total, ensure_ascii=False, indent=1), encoding="utf8")

    v0, v1 = a.ventana
    if a.tira or a.cuadros:
        tiles = []
        if a.cuadros:
            Path(a.cuadros).mkdir(parents=True, exist_ok=True)
        for p, mp4 in zip(planos, salidas):
            ts = [(p["t0"] + p["t1"]) / 2]
            ts += [hh + 0.3 for hh in L.h if p["t0"] <= hh < p["t1"] and hh + 0.3 < p["t1"]]
            for j, tt in enumerate(ts):
                img = decodificar(mp4, tt - p["t0"])
                if img is None:
                    continue
                vis = np.ascontiguousarray(img[v0:v1, :, ::-1])
                if a.cuadros:
                    sm = cv2.resize(vis, (540, int(round((v1 - v0) * 540 / W))), interpolation=cv2.INTER_AREA)
                    cv2.imwrite(str(Path(a.cuadros) / f"{a.nombre}-{p['k']}-t{tt:.2f}.jpg"), sm,
                                [cv2.IMWRITE_JPEG_QUALITY, 88])
                if j == len(ts) - 1:
                    tl = cv2.resize(vis, (360, int(round((v1 - v0) * 360 / W))), interpolation=cv2.INTER_AREA)
                    cv2.putText(tl, f"{p['k']} {p['txt']} t{tt:.2f}", (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                                (255, 255, 255), 1, cv2.LINE_AA)
                    tiles.append(tl)
        if a.tira and tiles:
            cols = 4
            th, tw = tiles[0].shape[:2]
            rows = (len(tiles) + cols - 1) // cols
            hoja = np.full((rows * (th + 6), cols * (tw + 6), 3), 60, np.uint8)
            for idx, tl in enumerate(tiles):
                r, c = divmod(idx, cols)
                hoja[r * (th + 6):r * (th + 6) + th, c * (tw + 6):c * (tw + 6) + tw] = tl
            Path(a.tira).parent.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(a.tira), hoja, [cv2.IMWRITE_JPEG_QUALITY, 88])
            print("tira:", a.tira)
    print(f"ok · {len(planos)} planos · {total['seg']} s · resumen {out_dir / (a.nombre + '.json')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
