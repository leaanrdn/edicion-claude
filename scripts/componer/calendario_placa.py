#!/usr/bin/env python3
"""calendario_placa.py — CALENDARIO de días (90 por default) que se llena en DORADO por ETAPAS, hecho con código.

Nació en H69 cuerpo ad1 «Un mes» (28-10, HERRAMIENTA Opus): Gonza cuenta las etapas («La primera semana…» · «A las dos
semanas…» · «Al mes…» · «Y a los tres meses…») y la LÍNEA DE TIEMPO de H68 (`linea_tiempo_placa.py`) ya había usado
esas etiquetas. Esto dice lo mismo sin una sola palabra: los días se pintan de dorado.

QUÉ SE VE
  Placa BLANCA, esquinas redondeadas, sombra suave #1A1A1A · cabecera BEIGE con dos argollas DORADAS (se lee
  «calendario» sin texto; --sin-cabecera la saca) · grilla --cols × filas de casilleros CREMA con borde beige y el
  número del día en #1A1A1A (Red Hat Text 700). Día MARCADO = casillero DORADO #C8941E con el número en #1A1A1A
  (WCAG ≈ 6,4; blanco sobre dorado daría ≈ 2,7 → NO). Ningún otro texto. Paleta Mentra: blanco · dorado · #1A1A1A
  (letra y sombra); crema (blanco + 10 % de dorado) y beige (+ 32 %) son TINTES de la paleta, no colores nuevos.
  10 columnas × 9 filas para 90: «1 mes» = las 3 primeras filas justas, «3 meses» = la grilla entera.

ANIMACIÓN (por clip, acumulativa entre etapas)
  · cuadro 0: la placa entra con el pop de la casa (0,90 → 1 en --pop-cuadros 5; 0 = seca) con los días de las
    etapas anteriores YA dorados;
  · los días del rango se marcan uno tras otro (orden de lectura) o en OLA diagonal (rangos de > 20 días): cada
    casillero = pop dorado de --pop-celda 0,20 s desde su centro; el 1.º arranca en --t-marca 0,20 s (la placa ya
    quieta: primero se ve lo acumulado, después lo nuevo) y el último TERMINA en --fin-marca 0,80 s;
  · después queda QUIETO hasta --dur (2,0 s). Sin salida: el corte seco lo da --hasta de `overlay_alfa.py`.

ETAPAS  --etapas 7,14,30,90 (último día de cada una) → etapa 1 = días 1-7 · 2 = 8-14 · 3 = 15-30 · 4 = 31-90.
        --etapa N usa esa tabla · --rango A-B marca A..B con 1..A-1 ya dorados (otro plan, otra cantidad de días).

SALIDAS (nunca pisa: si una salida existe frena; re-render = --forzar)
  <x>.mov   OVERLAY: ProRes 4444 yuva444p10le, BT.709 tv en stream Y cuadro, alfa recto, 30 fps, sin audio. Lienzo =
            placa + margen de la sombra, la placa CENTRADA en el lienzo. Ancho de la placa = --ancho (600 px ≈ 56 %:
            entra pegada bajo el sub de un talking head; más chica → --ancho menor, números más chicos).
  <x>.mp4   PLANO DE ARRIBA del split (`split_aroll.py`, `orden: clip_arriba`): 1080×1920 H.264 yuv420p bt709, sin
            alfa: fondo crema (blanco + 14 % de dorado) y la placa centrada en --zona 500-1260 (la franja que queda
            entera con costura 960 → franja_y 447, y con la 1056 de default → franja_y 399; fuera del sub).
  <x>.json  sidecar: etapa, rango, tiempos de cada marca, geometría (lienzo, placa, arriba_visible), tamaño del número,
            MEDIDO en el archivo DECODIFICADO (oro, crema y tinta; WCAG número/dorado y número/crema; casilleros
            dorados contados en el 1.er cuadro quieto y en el último; alfa en esquina/placa/sombra), probe, sha1,
            comando y cómo PEGAR.
  --todas   todas las etapas como <nombre>-e<k>.mov + <nombre>-e<k>-split.mp4 de --split-de (default: la última) +
            <nombre>.json (resumen y comando).
  --tira X.jpg       6 cuadros por clip (0 · 0,1 · 0,3 · 0,5 · 0,7 s · último) del archivo YA codificado.
  --cuadros DIR      PNG del último cuadro de cada clip (el .mov aplanado sobre gris) para `leer_frames.py --local`.
  --registrar P adN  anota cada clip en <P>/_BROLL-USADOS.md con `registrar_broll.py --nuevo`.
  Sale 1 si un control medido falla (contraste < 4,5, conteo de dorados, alfa, etiquetas BT.709, cuadros).

PEGAR (overlay; DESPUÉS de fx: cada `editar.py --hasta fx` lo borra)
  overlay_alfa.py <x>.mov --video <entregable> --out-video <nuevo> --t0 <T0> --hasta <T1> --x <X> --y <Y>
      X = (1080 − ancho_lienzo)/2 centrada (o el centro que pida el lado con aire − ancho_lienzo/2)
      Y = (borde de arriba buscado: sub/cuello + 35) − arriba_visible   (arriba_visible = tope de las argollas)
  split: en `edit/split.json` un plano {modo: "split", orden: "clip_arriba", clip: <x>.mp4, in: 0} (sin franja_y).

USO (H69)
  python scripts/componer/calendario_placa.py --todas --out-dir <proy>/ad1/broll --nombre h69-cuerpo-calendario \
      --cuadros <scratch>/cal --registrar FOUNDER-CUERPO-H69-UM ad1
  python scripts/componer/calendario_placa.py --out X.mov --etapa 2 [--ancho 520] [--pop-cuadros 0]
  python scripts/componer/calendario_placa.py --out X.mp4 --rango 31-90       # plano del split
  Tarda ~3 s por clip (CPU, sin GPU).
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
    except Exception:  # noqa: BLE001
        pass

REPO = Path(__file__).resolve().parents[2]
FUENTE_DEF = REPO / "fonts" / "_candidatas2" / "RedHatText[wght].ttf"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
W, H = 1080, 1920
SS = 4                      # supermuestreo del dibujo (se baja con INTER_AREA)
ETAPAS_DEF = "7,14,30,90"   # semana 1 · 2 semanas · 1 mes · 3 meses
WCAG_MIN = 4.5

ORO = (200, 148, 30)        # #C8941E
NEGRO = (26, 26, 26)        # #1A1A1A
BLANCO = (255, 255, 255)


def tinte(f):
    """blanco + f de dorado: crema/beige son tintes de la paleta, no colores nuevos."""
    return tuple(int(round(255 * (1 - f) + c * f)) for c in ORO)


CREMA = tinte(0.10)          # casillero vacío
BEIGE = tinte(0.32)          # borde del casillero + cabecera
FONDO_SPLIT = tinte(0.14)    # fondo del plano de arriba del split (la placa blanca encima)
GRIS_PRUEBA = (128, 128, 128)


def hexa(c):
    return "#%02X%02X%02X" % tuple(int(round(v)) for v in c[:3])


# ───────────────────────── color ─────────────────────────
def lum(rgb):
    def c(v):
        v = v / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = [float(x) for x in rgb[:3]]
    return 0.2126 * c(r) + 0.7152 * c(g) + 0.0722 * c(b)


def wcag(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def ease_pop(p):
    """pop de la casa (card_redonda / sello_garantia): 0 → sobrepaso ≈1,05 → 1."""
    p = min(max(p, 0.0), 1.0)
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


# ───────────────────────── geometría ─────────────────────────
class Geo:
    """Todo en px del LIENZO (la placa centrada, margen para sombra y argollas). p = paso de la grilla (entero:
    todos los casilleros comparten la misma fase subpíxel → un solo parche dorado por escala)."""

    def __init__(self, p, cols, total, cabecera=True):
        self.p, self.cols, self.total, self.cab = int(p), int(cols), int(total), bool(cabecera)
        p = self.p
        self.rows = math.ceil(total / cols)
        self.tw = 0.86 * p                       # lado del casillero
        self.tr = 0.18 * p                       # radio del casillero
        self.borde = max(1.0, 0.035 * p)         # borde beige del casillero vacío
        self.hh = 0.70 * p if cabecera else 0.0  # cabecera beige
        self.gap = 0.38 * p if cabecera else 0.50 * p
        self.ring_up = 0.24 * p if cabecera else 0.0
        self.rw = 0.15 * p
        gw = (cols - 1) * p + self.tw
        gh = (self.rows - 1) * p + self.tw
        self.cw = int(math.ceil(gw + 2 * 0.50 * p))
        self.pad_x = (self.cw - gw) / 2
        self.ch = int(math.ceil(self.hh + self.gap + gh + 0.50 * p))
        self.cr = 0.40 * p                       # radio de la placa
        self.sig, self.dy, self.sh_a = 0.30 * p, 0.14 * p, 0.28
        m = int(math.ceil(max(3 * self.sig + self.dy, self.ring_up) + 2))
        self.Wc = self.cw + 2 * m + (self.cw + 2 * m) % 2
        self.Hc = self.ch + 2 * m + (self.ch + 2 * m) % 2
        self.x0 = (self.Wc - self.cw) // 2
        self.y0 = (self.Hc - self.ch) // 2
        self.cx, self.cy = self.x0 + self.cw / 2, self.y0 + self.ch / 2
        self.arriba_visible = int(math.floor(self.y0 - self.ring_up))

    @staticmethod
    def p_por_ancho(ancho, cols):
        return int(math.floor(ancho / (cols + 0.86)))

    @staticmethod
    def alto_por_p(rows, cabecera):
        return (rows + 1.68) if cabecera else (rows + 0.86)   # (argollas +) cabecera + gap + grilla + pad

    def fila_col(self, d):
        return divmod(d - 1, self.cols)

    def celda(self, d):
        r, c = self.fila_col(d)
        return (self.x0 + self.pad_x + c * self.p, self.y0 + self.hh + self.gap + r * self.p)

    def dict(self):
        return {"paso_px": self.p, "columnas": self.cols, "filas": self.rows, "lado_casillero_px": round(self.tw, 1),
                "lienzo": [self.Wc, self.Hc],
                "placa": {"x": self.x0, "y": self.y0, "w": self.cw, "h": self.ch, "radio": round(self.cr, 1)},
                "arriba_visible": self.arriba_visible, "cabecera": self.cab,
                "sombra": {"sigma": round(self.sig, 1), "dy": round(self.dy, 1), "alfa": self.sh_a}}


def fuente(ruta, px, peso):
    f = ImageFont.truetype(str(ruta), max(1, int(round(px))))
    try:
        f.set_variation_by_axes([peso])
    except Exception:  # noqa: BLE001 — fuente estática: va como viene
        pass
    return f


class Capas:
    """Capas fijas del clip (cobertura float32 0-1 a tamaño final) + parches dorados por escala."""

    def __init__(self, g, ruta_fuente, peso):
        self.g = g
        Wc, Hc = g.Wc, g.Hc

        def lienzo():
            return Image.new("L", (Wc * SS, Hc * SS), 0)

        def bajar(im):
            return cv2.resize(np.asarray(im, np.float32) / 255.0, (Wc, Hc), interpolation=cv2.INTER_AREA)

        def caja(x0, y0, x1, y1):
            return [int(round(x0 * SS)), int(round(y0 * SS)), int(round(x1 * SS)) - 1, int(round(y1 * SS)) - 1]

        # placa
        im = lienzo()
        ImageDraw.Draw(im).rounded_rectangle(caja(g.x0, g.y0, g.x0 + g.cw, g.y0 + g.ch), radius=int(g.cr * SS), fill=255)
        self.placa = bajar(im)
        # cabecera = placa ∩ franja de arriba
        cab = None
        if g.cab:
            a = np.asarray(im).copy()
            a[int(round((g.y0 + g.hh) * SS)):, :] = 0
            cab = bajar(Image.fromarray(a))
        # sombra: la placa difusa, corrida hacia abajo
        sh = cv2.GaussianBlur(self.placa, (0, 0), g.sig)
        M = np.float32([[1, 0, 0], [0, 1, g.dy]])
        self.sombra = cv2.warpAffine(sh, M, (Wc, Hc), flags=cv2.INTER_LINEAR, borderValue=0) * g.sh_a
        # argollas doradas
        arg = None
        if g.cab:
            im = lienzo()
            d = ImageDraw.Draw(im)
            for fx in (0.25, 0.75):
                rx = g.x0 + g.cw * fx
                d.rounded_rectangle(caja(rx - g.rw / 2, g.y0 - g.ring_up, rx + g.rw / 2, g.y0 + g.hh * 0.62),
                                    radius=int(g.rw / 2 * SS), fill=255)
            arg = bajar(im)
        # casilleros: relleno crema + borde beige
        imf, imb = lienzo(), lienzo()
        df, db = ImageDraw.Draw(imf), ImageDraw.Draw(imb)
        for dd in range(1, g.total + 1):
            tx, ty = g.celda(dd)
            cj = caja(tx, ty, tx + g.tw, ty + g.tw)
            df.rounded_rectangle(cj, radius=int(g.tr * SS), fill=255)
            db.rounded_rectangle(cj, radius=int(g.tr * SS), outline=255, width=max(1, int(round(g.borde * SS))))
        self.casillero = bajar(imf)
        self.borde = bajar(imb)
        # números (el más ancho ≤ 70 % del casillero; ≤ 0,58 del paso)
        f100 = fuente(ruta_fuente, 100, peso)
        ancho_max = max((lambda b: b[2] - b[0])(f100.getbbox(str(dd), anchor="ls")) for dd in range(1, g.total + 1))
        self.fs = min(0.58 * g.p, 0.70 * g.tw / (ancho_max / 100.0))
        fnum = fuente(ruta_fuente, self.fs * SS, peso)
        ref = fnum.getbbox("0123456789", anchor="ls")            # misma línea de base para todos los números
        self.alto_cifra = (ref[3] - ref[1]) / SS
        im = lienzo()
        d = ImageDraw.Draw(im)
        self.tinta = {}
        for dd in range(1, g.total + 1):
            tx, ty = g.celda(dd)
            cxs, cys = (tx + g.tw / 2) * SS, (ty + g.tw / 2) * SS
            bb = fnum.getbbox(str(dd), anchor="ls")
            xp, yb = cxs - (bb[0] + bb[2]) / 2, cys - (ref[1] + ref[3]) / 2
            d.text((xp, yb), str(dd), font=fnum, fill=255, anchor="ls")
            self.tinta[dd] = ((xp + bb[0]) / SS, (yb + bb[1]) / SS, (xp + bb[2]) / SS, (yb + bb[3]) / SS)
        self.num = bajar(im)
        # base premultiplicada: sombra → placa → cabecera → casilleros → bordes → argollas
        self.rgb = np.zeros((Hc, Wc, 3), np.float32)
        self.a = np.zeros((Hc, Wc), np.float32)
        componer(self.rgb, self.a, self.sombra, NEGRO)
        componer(self.rgb, self.a, self.placa, BLANCO)
        if cab is not None:
            componer(self.rgb, self.a, cab, BEIGE)
        componer(self.rgb, self.a, self.casillero, CREMA)
        componer(self.rgb, self.a, self.borde, BEIGE)
        if arg is not None:
            componer(self.rgb, self.a, arg, ORO)
        # parches dorados (misma fase subpíxel en todos los casilleros)
        tx1, ty1 = g.celda(1)
        self.fx, self.fy = tx1 - math.floor(tx1), ty1 - math.floor(ty1)
        self.e = int(math.ceil(0.08 * g.tw)) + 2
        self.P = int(math.ceil(g.tw)) + 2 * self.e + 1
        self._cache = {}

    def origen(self, d):
        tx, ty = self.g.celda(d)
        return int(math.floor(tx)) - self.e, int(math.floor(ty)) - self.e

    def parche(self, s):
        k = round(float(s), 3)
        if k not in self._cache:
            g, P = self.g, self.P
            im = Image.new("L", (P * SS, P * SS), 0)
            c0x, c0y = self.e + self.fx + g.tw / 2, self.e + self.fy + g.tw / 2
            lado = g.tw * k
            x0, y0, x1, y1 = c0x - lado / 2, c0y - lado / 2, c0x + lado / 2, c0y + lado / 2
            ImageDraw.Draw(im).rounded_rectangle(
                [int(round(x0 * SS)), int(round(y0 * SS)), int(round(x1 * SS)) - 1, int(round(y1 * SS)) - 1],
                radius=max(1, int(g.tr * k * SS)), fill=255)
            self._cache[k] = cv2.resize(np.asarray(im, np.float32) / 255.0, (P, P), interpolation=cv2.INTER_AREA)
        return self._cache[k]


def componer(rgb, a, cov, color, ox=0, oy=0):
    """`cov` (cobertura 0-1) de un color liso SOBRE (rgb premultiplicado, a), en (ox, oy); recorta al lienzo."""
    Hh, Ww = a.shape
    h, w = cov.shape
    X0, Y0, X1, Y1 = max(0, ox), max(0, oy), min(Ww, ox + w), min(Hh, oy + h)
    if X1 <= X0 or Y1 <= Y0:
        return
    c = cov[Y0 - oy:Y1 - oy, X0 - ox:X1 - ox]
    inv = 1.0 - c
    rgb[Y0:Y1, X0:X1] = rgb[Y0:Y1, X0:X1] * inv[..., None] + c[..., None] * np.asarray(color, np.float32)
    a[Y0:Y1, X0:X1] = a[Y0:Y1, X0:X1] * inv + c


# ───────────────────────── tiempos ─────────────────────────
def horario(g, dias, orden, t_ini, fin, pop):
    """{día: t de arranque del pop}. El último pop TERMINA en `fin`."""
    n = len(dias)
    if not n:
        return {}
    if orden == "ola":
        r0 = min(g.fila_col(d)[0] for d in dias)
        ks = [(g.fila_col(d)[0] - r0) + 0.55 * g.fila_col(d)[1] for d in dias]
        k0, k1 = min(ks), max(ks)
        us = [(k - k0) / (k1 - k0) if k1 > k0 else 0.0 for k in ks]
    else:
        us = [i / (n - 1) if n > 1 else 0.0 for i in range(n)]
    span = max(0.0, fin - pop - t_ini)
    return {d: round(t_ini + span * u, 4) for d, u in zip(dias, us)}


def cuadros(g, cp, A, B, hor, nf, fps, pop_celda, pop_cuadros):
    """genera (rgb premultiplicado, a) por cuadro."""
    for f in range(nf):
        t = f / fps
        rgb, a = cp.rgb.copy(), cp.a.copy()
        for d in range(1, g.total + 1):
            if d < A:
                s = 1.0
            elif d <= B:
                u = (t - hor[d]) / pop_celda
                if u <= 0:
                    continue
                s = ease_pop(u)
            else:
                continue
            if s <= 0.004:
                continue
            ox, oy = cp.origen(d)
            componer(rgb, a, cp.parche(s), ORO, ox, oy)
        componer(rgb, a, cp.num, NEGRO)
        if pop_cuadros > 0 and f < pop_cuadros:
            k = 0.90 + 0.10 * ease_pop(f / pop_cuadros)
            M = np.float32([[k, 0, g.cx * (1 - k)], [0, k, g.cy * (1 - k)]])
            rgb = cv2.warpAffine(rgb, M, (g.Wc, g.Hc), flags=cv2.INTER_LINEAR, borderValue=0)
            a = cv2.warpAffine(a, M, (g.Wc, g.Hc), flags=cv2.INTER_LINEAR, borderValue=0)
            op = 0.60 if f == 0 else 1.0
            rgb *= op
            a *= op
        yield rgb, a


def a_rgba(rgb, a):
    am = np.maximum(a, 1e-6)[..., None]
    out = np.empty(a.shape + (4,), np.uint8)
    out[..., :3] = (np.clip(rgb / am, 0, 255) + 0.5).astype(np.uint8)
    out[..., :3][a <= 1e-6] = 0
    out[..., 3] = (np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)
    return out


def sobre_fondo(rgb, a, fondo, ox, oy):
    """premultiplicado sobre un fondo RGB uint8 (en ox, oy; recorta)."""
    out = fondo.astype(np.float32).copy()
    Hh, Ww = out.shape[:2]
    h, w = a.shape
    X0, Y0, X1, Y1 = max(0, ox), max(0, oy), min(Ww, ox + w), min(Hh, oy + h)
    if X1 > X0 and Y1 > Y0:
        aa = a[Y0 - oy:Y1 - oy, X0 - ox:X1 - ox][..., None]
        out[Y0:Y1, X0:X1] = rgb[Y0 - oy:Y1 - oy, X0 - ox:X1 - ox] + out[Y0:Y1, X0:X1] * (1 - aa)
    return (np.clip(out, 0, 255) + 0.5).astype(np.uint8)


# ───────────────────────── ffmpeg ─────────────────────────
def sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def probe(p):
    q = ["ffprobe", "-v", "error", "-select_streams", "v:0"]
    r = subprocess.run(q + ["-count_frames", "-show_entries",
                            "stream=codec_name,profile,pix_fmt,width,height,r_frame_rate,nb_read_frames,"
                            "color_range,color_space,color_transfer,color_primaries:format=duration,nb_streams",
                            "-of", "json", str(p)], capture_output=True, text=True, creationflags=NO_WINDOW)
    j = json.loads(r.stdout or "{}")
    s = (j.get("streams") or [{}])[0]
    r2 = subprocess.run(q + ["-read_intervals", "%+#1", "-show_entries",
                             "frame=color_range,color_space,color_primaries,color_transfer", "-of", "json", str(p)],
                        capture_output=True, text=True, creationflags=NO_WINDOW)
    fr = (json.loads(r2.stdout or "{}").get("frames") or [{}])[0]
    fmt = j.get("format") or {}
    return {"codec": s.get("codec_name"), "perfil": s.get("profile"), "pix_fmt": s.get("pix_fmt"),
            "w": s.get("width"), "h": s.get("height"), "fps": s.get("r_frame_rate"),
            "cuadros": int(s.get("nb_read_frames") or 0), "dur": round(float(fmt.get("duration") or 0), 4),
            "streams": int(fmt.get("nb_streams") or 0),
            "stream_rango_matriz_prim_trc": [s.get("color_range"), s.get("color_space"),
                                             s.get("color_primaries"), s.get("color_transfer")],
            "cuadro_rango_matriz_prim_trc": [fr.get("color_range"), fr.get("color_space"),
                                             fr.get("color_primaries"), fr.get("color_transfer")]}


def etiquetas_ok(pb):
    return all(pb[k] == ["tv", "bt709", "bt709", "bt709"]
               for k in ("stream_rango_matriz_prim_trc", "cuadro_rango_matriz_prim_trc"))


def reetiquetar(out):
    """ffmpeg 8.1: si igual quedó «unknown» → sin recodificar (bsf = cuadro; -color_* = átomo colr)."""
    tmp = out.with_name(out.stem + "-tag" + out.suffix)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(out), "-map", "0", "-c", "copy",
                        "-bsf:v", "prores_metadata=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                        "-color_range", "tv", str(tmp)], capture_output=True, text=True, creationflags=NO_WINDOW)
    if r.returncode != 0:
        raise SystemExit(f"!! re-etiquetado falló: {r.stderr[-600:]}")
    tmp.replace(out)


VF_709 = "scale=out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:" \
         "colorspace=bt709:range=tv"


def abrir_ffmpeg(out, w, h, fps, alfa, crf):
    if alfa:
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba",
               "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-vf", VF_709 + ",format=yuva444p10le",
               "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-vendor", "apl0",
               "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
               "-an", str(out)]
    else:
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-vf", VF_709 + ",format=yuv420p",
               "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", str(crf),
               "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
               "-color_range", "tv", "-movflags", "+faststart", "-an", str(out)]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE, creationflags=NO_WINDOW)


def decod(path, k, w, h, alfa):
    """cuadro k (índice exacto) decodificado BT.709 → RGB(A) uint8."""
    pix = "rgba" if alfa else "rgb24"
    vf = f"select=eq(n\\,{k}),scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format={pix}"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(path), "-vf", vf,
                        "-fps_mode", "passthrough", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", pix, "-"],
                       capture_output=True, creationflags=NO_WINDOW)
    c = 4 if alfa else 3
    if r.returncode or len(r.stdout) < w * h * c:
        return None
    return np.frombuffer(r.stdout[:w * h * c], np.uint8).reshape(h, w, c).copy()


# ───────────────────────── medir ─────────────────────────
def medir(path, alfa, g, cp, ox, oy, nf, A, B, k_q):
    """colores, contraste WCAG y conteo de dorados en el archivo DECODIFICADO. k_q = 1.er cuadro con la placa quieta
    (fin del pop): ahí se cuentan los dorados «al arrancar» y se mide la crema (el último día, vacío en toda etapa)."""
    w, h = (g.Wc, g.Hc) if alfa else (W, H)
    fr_q, fr_u = decod(path, k_q, w, h, alfa), decod(path, nf - 1, w, h, alfa)
    if fr_q is None or fr_u is None:
        return {"error": "no se pudo decodificar"}

    def relleno(fr, d):
        tx, ty = g.celda(d)
        tx, ty, tw = tx + ox, ty + oy, g.tw
        xa, xb = int(math.ceil(tx + 0.22 * tw)), int(math.floor(tx + 0.78 * tw))
        px = []
        for f0, f1 in ((0.10, 0.20), (0.82, 0.90)):          # franjas sin número (arriba y abajo de la cifra)
            ya, yb = int(math.ceil(ty + f0 * tw)), int(math.floor(ty + f1 * tw))
            px.append(fr[ya:yb + 1, xa:xb + 1, :3].reshape(-1, 3))
        return np.median(np.concatenate(px), axis=0)

    def tinta(fr, d):
        l, t, r, b = cp.tinta[d]
        ya, yb, xa, xb = int(math.floor(t)), int(math.ceil(b)), int(math.floor(l)), int(math.ceil(r))
        cov = cp.num[ya:yb, xa:xb]
        reg = fr[ya + oy:yb + oy, xa + ox:xb + ox, :3]
        for umbral in (0.97, 0.90, 0.80):
            m = cov >= umbral
            if m.sum() >= 6:
                return np.median(reg[m], axis=0), int(m.sum())
        return np.median(reg.reshape(-1, 3), axis=0), 0

    def dorados(fr):
        out = []
        for d in range(1, g.total + 1):
            c = relleno(fr, d)
            if np.linalg.norm(c - np.array(ORO)) < np.linalg.norm(c - np.array(CREMA)):
                out.append(d)
        return out

    oro_d = B if B >= 1 else 1
    c_oro = relleno(fr_u, oro_d)
    t_oro, n_oro = tinta(fr_u, oro_d)
    d_crema = g.total if B < g.total else None
    # crema: en el cuadro quieto (antes de que llegue la ola) el último día está vacío en TODAS las etapas
    c_crema = relleno(fr_q, g.total)
    t_crema, n_crema = tinta(fr_q, g.total)
    dq, du = dorados(fr_q), dorados(fr_u)
    res = {
        "cuadro_quieto": k_q, "cuadro_ultimo": nf - 1,
        "oro": [int(round(v)) for v in c_oro], "oro_dia": oro_d,
        "tinta_sobre_oro": [int(round(v)) for v in t_oro], "px_nucleo_tinta_oro": n_oro,
        "crema": [int(round(v)) for v in c_crema], "crema_dia": g.total, "crema_cuadro": k_q,
        "tinta_sobre_crema": [int(round(v)) for v in t_crema], "px_nucleo_tinta_crema": n_crema,
        "wcag_numero_sobre_oro": round(wcag(t_oro, c_oro), 2),
        "wcag_numero_sobre_crema": round(wcag(t_crema, c_crema), 2),
        "dorados_cuadro_quieto": len(dq), "dorados_ultimo": len(du),
        "rango_dorado_ultimo": [du[0], du[-1]] if du else None,
        "dorados_contiguos": du == list(range(1, len(du) + 1)),
        "crema_ultimo_cuadro_dia": d_crema,
    }
    if alfa:
        cxi, cyi = int(g.cx), int(g.cy)
        ys = int(min(g.Hc - 1, g.y0 + g.ch + g.dy + 0.5 * g.sig))
        res["alfa"] = {"esquina": int(fr_u[1, 1, 3]), "placa": int(fr_u[cyi, cxi, 3]), "sombra": int(fr_u[ys, cxi, 3])}
    return res


def controles(med, pb, alfa, nf, fps, A, B):
    """lista de fallas (vacía = OK)."""
    mal = []
    if "error" in med:
        return [med["error"]]
    if med["wcag_numero_sobre_oro"] < WCAG_MIN:
        mal.append(f"número sobre dorado {med['wcag_numero_sobre_oro']} < {WCAG_MIN}")
    if med["wcag_numero_sobre_crema"] < WCAG_MIN:
        mal.append(f"número sobre crema {med['wcag_numero_sobre_crema']} < {WCAG_MIN}")
    if med.get("cuadro_quieto_sin_marcas") and med["dorados_cuadro_quieto"] != A - 1:
        mal.append(f"dorados al arrancar {med['dorados_cuadro_quieto']} ≠ {A - 1}")
    if med["dorados_ultimo"] != B or not med["dorados_contiguos"]:
        mal.append(f"dorados al final {med['dorados_ultimo']} (contiguos {med['dorados_contiguos']}) ≠ 1-{B}")
    if alfa:
        al = med.get("alfa", {})
        if not (al.get("esquina", 255) == 0 and al.get("placa", 0) == 255 and 0 < al.get("sombra", 0) < 255):
            mal.append(f"alfa raro {al}")
        if not str(pb.get("pix_fmt", "")).startswith("yuva444"):
            mal.append(f"pix_fmt {pb.get('pix_fmt')} sin alfa")
    elif pb.get("pix_fmt") != "yuv420p":
        mal.append(f"pix_fmt {pb.get('pix_fmt')}")
    if pb.get("fps") != f"{fps}/1":
        mal.append(f"fps {pb.get('fps')}")
    if pb.get("cuadros") != nf:
        mal.append(f"cuadros {pb.get('cuadros')} ≠ {nf}")
    if pb.get("streams") != 1:
        mal.append(f"{pb.get('streams')} streams (¿audio?)")
    if not etiquetas_ok(pb):
        mal.append(f"etiquetas {pb['stream_rango_matriz_prim_trc']} / {pb['cuadro_rango_matriz_prim_trc']}")
    return mal


# ───────────────────────── un clip ─────────────────────────
def render_clip(out, A, B, etapa, tipo, a, total, cmd_txt):
    alfa = tipo == "overlay"
    cab = not a.sin_cabecera
    rows = math.ceil(total / a.cols)
    if alfa:
        p = Geo.p_por_ancho(a.ancho, a.cols)
    else:
        z0, z1 = [int(v) for v in a.zona.split("-")]
        p_alto = int(math.floor((z1 - z0) / Geo.alto_por_p(rows, cab)))
        p_ancho = Geo.p_por_ancho(min(a.ancho_split or 10 ** 6, W - 80), a.cols)
        p = min(p_alto, p_ancho)
    if p < 20:
        raise SystemExit(f"!! paso de grilla {p} px: no se lee (más --ancho / menos --cols)")
    g = Geo(p, a.cols, total, cab)
    cp = Capas(g, a.fuente, a.peso)
    dias = list(range(A, B + 1))
    orden = a.orden if a.orden != "auto" else ("ola" if len(dias) > 20 else "lectura")
    hor = horario(g, dias, orden, a.t_marca, a.fin_marca, a.pop_celda)
    nf = int(round(a.dur * a.fps))
    if alfa:
        ox = oy = 0
        w, h = g.Wc, g.Hc
    else:
        z0, z1 = [int(v) for v in a.zona.split("-")]
        zc = (z0 + z1) / 2
        vis_h = g.ch + g.ring_up
        ox = int(round(W / 2 - g.cx))
        oy = int(round(zc - vis_h / 2 - (g.y0 - g.ring_up)))
        w, h = W, H
        fondo = np.empty((H, W, 3), np.uint8)
        fondo[:] = FONDO_SPLIT
    out.parent.mkdir(parents=True, exist_ok=True)
    side = out.with_suffix(".json")
    for p_ in (out, side):
        if p_.exists():
            p_.unlink()
    pr = abrir_ffmpeg(out, w, h, a.fps, alfa, a.crf)
    try:
        for rgb, al in cuadros(g, cp, A, B, hor, nf, a.fps, a.pop_celda, a.pop_cuadros):
            fr = a_rgba(rgb, al) if alfa else sobre_fondo(rgb, al, fondo, ox, oy)
            pr.stdin.write(np.ascontiguousarray(fr).tobytes())
        pr.stdin.close()
    except BrokenPipeError:
        pass
    err = pr.stderr.read().decode("utf-8", "replace")
    if pr.wait() != 0:
        raise SystemExit(f"!! ffmpeg falló ({pr.returncode}): {err[-800:]}")
    pb = probe(out)
    if alfa and not etiquetas_ok(pb):
        reetiquetar(out)
        pb = probe(out)
    k_q = min(nf - 1, max(0, a.pop_cuadros))
    med = medir(out, alfa, g, cp, ox, oy, nf, A, B, k_q)
    med["cuadro_quieto_sin_marcas"] = bool(not hor or min(hor.values()) >= k_q / a.fps)
    mal = controles(med, pb, alfa, nf, a.fps, A, B)
    sc = {
        "archivo": str(out), "tipo": "overlay ProRes 4444 con alfa" if alfa else "plano de ARRIBA del split (sin alfa)",
        "etapa": etapa, "rango": [A, B], "dorados_al_entrar": A - 1, "orden": orden,
        "dur": round(nf / a.fps, 4), "fps": a.fps, "cuadros": nf,
        "tiempos": {"t_marca": a.t_marca, "fin_marca": a.fin_marca, "pop_celda": a.pop_celda,
                    "pop_placa_cuadros": a.pop_cuadros, "quieto_desde": a.fin_marca},
        "marcas": [{"dia": d, "t": hor[d]} for d in dias],
        "geometria": g.dict(),
        "numero": {"fuente": Path(a.fuente).name, "peso": a.peso, "fs_px": round(cp.fs, 1),
                   "alto_cifra_px": round(cp.alto_cifra, 1)},
        "colores": {"oro": hexa(ORO), "tinta": hexa(NEGRO), "placa": hexa(BLANCO), "crema": hexa(CREMA),
                    "beige": hexa(BEIGE), **({} if alfa else {"fondo_split": hexa(FONDO_SPLIT)})},
        "medido": med, "probe": pb, "sha1": sha1(out), "controles": mal or "OK",
        "comando": cmd_txt,
        "creado": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    if alfa:
        sc["pegar"] = {
            "x_centrado": (W - g.Wc) // 2,
            "y_formula": f"Y = (borde de arriba buscado, p. ej. fondo del sub o cuello + 35) − {g.arriba_visible}",
            "placa_en_lienzo": [g.x0, g.y0, g.x0 + g.cw, g.y0 + g.ch],
            "overlay_alfa": (f"python scripts/componer/overlay_alfa.py \"{out}\" --video <entregable.mp4> "
                             f"--out-video <nuevo.mp4> --t0 <T0> --hasta <T1> --x {(W - g.Wc) // 2} --y <Y>"),
            "nota": "sin salida animada: el corte seco lo da --hasta; --pop-cuadros 0 si entra pegado a la etapa anterior",
        }
    else:
        z0, z1 = [int(v) for v in a.zona.split("-")]
        sc["split"] = {"zona": [z0, z1], "placa_en_cuadro": [ox + g.x0, oy + g.y0, ox + g.x0 + g.cw, oy + g.y0 + g.ch],
                       "plano_split_json": {"modo": "split", "orden": "clip_arriba", "clip": str(out), "in": 0},
                       "nota": "sin franja_y: el default centra la franja (447 con costura 960, 399 con 1056)"}
    side.write_text(json.dumps(sc, ensure_ascii=False, indent=1), encoding="utf-8")
    est = "OK" if not mal else "!! " + " · ".join(mal)
    print(f"{out.name}: {w}x{h} {nf} cuadros {nf / a.fps:.2f} s {pb.get('pix_fmt')} · días {A}-{B} ({orden}) · "
          f"dorados {med.get('dorados_cuadro_quieto')}→{med.get('dorados_ultimo')} · WCAG nº/oro "
          f"{med.get('wcag_numero_sobre_oro')} nº/crema {med.get('wcag_numero_sobre_crema')} · cifra "
          f"{cp.alto_cifra:.0f} px · {est}")
    return {"out": out, "alfa": alfa, "g": g, "ox": ox, "oy": oy, "nf": nf, "mal": mal, "A": A, "B": B,
            "etapa": etapa, "sidecar": side, "split_zona": None if alfa else [int(v) for v in a.zona.split("-")]}


# ───────────────────────── tira / cuadros / registro ─────────────────────────
def a_vista(r, fr):
    """cuadro decodificado → RGB para mirar: el .mov aplanado sobre gris; el split recortado a la zona (±60)."""
    if r["alfa"]:
        al = fr[..., 3:4].astype(np.float32) / 255.0
        return (fr[..., :3] * al + np.array(GRIS_PRUEBA, np.float32) * (1 - al) + 0.5).astype(np.uint8)
    z0, z1 = r["split_zona"]
    return fr[max(0, z0 - 60):min(H, z1 + 60)]


def guardar_cuadros(res, carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)
    hechos = []
    for r in res:
        w, h = (r["g"].Wc, r["g"].Hc) if r["alfa"] else (W, H)
        fr = decod(r["out"], r["nf"] - 1, w, h, r["alfa"])
        if fr is None:
            continue
        p = carpeta / f"{r['out'].stem}-ultimo.png"
        Image.fromarray(a_vista(r, fr)).save(p)
        hechos.append(p)
    return hechos


def guardar_tira(res, ruta, fps):
    filas = []
    for r in res:
        w, h = (r["g"].Wc, r["g"].Hc) if r["alfa"] else (W, H)
        ks = sorted({min(r["nf"] - 1, int(round(t * fps))) for t in (0, 0.1, 0.3, 0.5, 0.7)} | {r["nf"] - 1})
        ims = []
        for k in ks:
            fr = decod(r["out"], k, w, h, r["alfa"])
            if fr is None:
                continue
            v = a_vista(r, fr)
            esc = 260 / v.shape[0]
            ims.append(cv2.resize(v, (int(v.shape[1] * esc), 260), interpolation=cv2.INTER_AREA))
        if ims:
            filas.append(np.hstack(ims))
    if not filas:
        return None
    ancho = max(f.shape[1] for f in filas)
    filas = [np.pad(f, ((0, 6), (0, ancho - f.shape[1]), (0, 0)), constant_values=255) for f in filas]
    ruta.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.vstack(filas)).save(ruta, quality=90)
    return ruta


def registrar(res, proy, adn):
    rb = REPO / "scripts" / "banco" / "registrar_broll.py"
    for r in res:
        A, B = r["A"], r["B"]
        uso = (f"calendario {r['g'].total} días placa (código) etapa {r['etapa'] or '-'}: días {A}-{B} "
               + ("· overlay con alfa (recuadro)" if r["alfa"] else "· mitad de arriba del split"))
        p = subprocess.run([sys.executable, str(rb), proy, adn, "--nuevo", str(r["out"]), "--uso", uso],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=NO_WINDOW)
        print("   registrar_broll:", (p.stdout or p.stderr).strip().splitlines()[-1] if (p.stdout or p.stderr) else p.returncode)


# ───────────────────────── main ─────────────────────────
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", help="UN clip: .mov = overlay ProRes 4444 con alfa · .mp4 = plano de ARRIBA del split")
    ap.add_argument("--etapa", type=int, help="1..N de --etapas (marca esa etapa; las anteriores ya doradas)")
    ap.add_argument("--rango", help="A-B: marca los días A..B (1..A-1 ya dorados)")
    ap.add_argument("--todas", action="store_true", help="todas las etapas .mov + split de --split-de (pide --out-dir --nombre)")
    ap.add_argument("--out-dir")
    ap.add_argument("--nombre")
    ap.add_argument("--split-de", default=None, help="con --todas: etapas que además salen como .mp4 del split "
                                                     "(default: la última; \"\" = ninguna)")
    ap.add_argument("--etapas", default=ETAPAS_DEF, help="último día de cada etapa (default 7,14,30,90)")
    ap.add_argument("--total", type=int, default=None, help="días del calendario (default: el último de --etapas)")
    ap.add_argument("--cols", type=int, default=10, help="columnas (10 → 9 filas para 90; 15 → 6 filas, apaisado)")
    ap.add_argument("--dur", type=float, default=2.0)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--t-marca", type=float, default=0.20,
                    help="s en que arranca el 1.er casillero (después del pop de la placa)")
    ap.add_argument("--fin-marca", type=float, default=0.80, help="s en que TERMINA el pop del último casillero")
    ap.add_argument("--pop-celda", type=float, default=0.20, help="duración del pop dorado de cada casillero (s)")
    ap.add_argument("--pop-cuadros", type=int, default=5, help="pop de entrada de la placa (cuadros; 0 = seca)")
    ap.add_argument("--orden", choices=("auto", "lectura", "ola"), default="auto",
                    help="auto = ola diagonal si el rango tiene > 20 días, si no de a uno en orden")
    ap.add_argument("--ancho", type=int, default=600, help="overlay: ancho de la PLACA en px de 1080×1920 (600 ≈ 56 %%)")
    ap.add_argument("--zona", default="500-1260", help="split: franja y0-y1 del 1080×1920 donde va la placa")
    ap.add_argument("--ancho-split", type=int, default=None, help="split: tope de ancho de la placa (default: lo que "
                                                                    "entre en --zona)")
    ap.add_argument("--sin-cabecera", action="store_true", help="sin la franja beige con argollas doradas")
    ap.add_argument("--fuente", default=str(FUENTE_DEF))
    ap.add_argument("--peso", type=int, default=700)
    ap.add_argument("--crf", type=int, default=14, help="split .mp4 (libx264)")
    ap.add_argument("--tira", help="JPG: 6 cuadros por clip del archivo YA codificado")
    ap.add_argument("--cuadros", help="carpeta: PNG del último cuadro de cada clip (para leer_frames.py --local)")
    ap.add_argument("--registrar", nargs=2, metavar=("PROYECTO", "ADN"),
                    help="anota cada clip con registrar_broll.py <PROYECTO> <ADN> --nuevo")
    ap.add_argument("--forzar", action="store_true", help="re-render: pisa salidas existentes")
    a = ap.parse_args(argv)
    t0 = time.time()

    try:
        etapas = [int(x) for x in a.etapas.split(",") if x.strip()]
    except ValueError:
        raise SystemExit(f"!! --etapas «{a.etapas}»: van enteros separados por coma (7,14,30,90)")
    if not etapas or etapas != sorted(set(etapas)) or etapas[0] < 1:
        raise SystemExit(f"!! --etapas «{a.etapas}»: crecientes y ≥ 1")
    total = a.total or etapas[-1]
    if etapas[-1] > total:
        raise SystemExit(f"!! --total {total} < último día de --etapas ({etapas[-1]})")
    if a.cols < 2:
        raise SystemExit("!! --cols ≥ 2")
    if not (0 <= a.t_marca and a.t_marca + a.pop_celda <= a.fin_marca <= a.dur):
        raise SystemExit("!! tiempos: 0 ≤ --t-marca, --t-marca + --pop-celda ≤ --fin-marca ≤ --dur")
    if not Path(a.fuente).exists():
        raise SystemExit(f"!! no existe la fuente {a.fuente}")

    def rango_etapa(k):
        if not 1 <= k <= len(etapas):
            raise SystemExit(f"!! --etapa {k}: hay {len(etapas)} etapas ({a.etapas})")
        return (etapas[k - 2] + 1 if k > 1 else 1), etapas[k - 1]

    trabajos = []   # (out, A, B, etapa, tipo)
    if a.todas:
        if not (a.out_dir and a.nombre):
            raise SystemExit("!! --todas pide --out-dir y --nombre")
        od = Path(a.out_dir)
        for k in range(1, len(etapas) + 1):
            trabajos.append((od / f"{a.nombre}-e{k}.mov", *rango_etapa(k), k, "overlay"))
        sp = [len(etapas)] if a.split_de is None else [int(x) for x in a.split_de.split(",") if x.strip()]
        for k in sp:
            trabajos.append((od / f"{a.nombre}-e{k}-split.mp4", *rango_etapa(k), k, "split"))
    else:
        if not a.out or (a.etapa is None) == (a.rango is None):
            raise SystemExit("!! un clip: --out X.mov|X.mp4 y UNO de --etapa N / --rango A-B (o --todas)")
        out = Path(a.out)
        if out.suffix.lower() not in (".mov", ".mp4"):
            raise SystemExit("!! --out: .mov (overlay con alfa) o .mp4 (plano del split)")
        if a.etapa is not None:
            A, B = rango_etapa(a.etapa)
            k = a.etapa
        else:
            try:
                A, B = [int(v) for v in a.rango.split("-")]
            except ValueError:
                raise SystemExit(f"!! --rango «{a.rango}»: va A-B (8-14)")
            k = next((i + 1 for i in range(len(etapas)) if rango_etapa(i + 1) == (A, B)), None)
        if not 1 <= A <= B <= total:
            raise SystemExit(f"!! rango {A}-{B} fuera de 1-{total}")
        trabajos.append((out, A, B, k, "overlay" if out.suffix.lower() == ".mov" else "split"))

    ya = [str(t[0]) for t in trabajos if t[0].exists()]
    if ya and not a.forzar:
        raise SystemExit("!! ya existe (no se pisa; --forzar para re-render):\n   " + "\n   ".join(ya))
    cmd_txt = "python scripts/componer/calendario_placa.py " + " ".join(
        f'"{x}"' if (" " in x or "\\" in x or "/" in x) else x for x in (argv if argv is not None else sys.argv[1:]))

    res = [render_clip(out, A, B, k, tipo, a, total, cmd_txt) for out, A, B, k, tipo in trabajos]
    if a.cuadros:
        hechos = guardar_cuadros(res, Path(a.cuadros))
        print(f"cuadros: {len(hechos)} PNG en {a.cuadros}")
    if a.tira:
        t = guardar_tira(res, Path(a.tira), a.fps)
        print(f"tira: {t}")
    if a.registrar:
        registrar(res, *a.registrar)
    if a.todas:
        resumen = Path(a.out_dir) / f"{a.nombre}.json"
        resumen.write_text(json.dumps({
            "clips": [{"archivo": str(r["out"]), "sidecar": str(r["sidecar"]), "etapa": r["etapa"],
                       "rango": [r["A"], r["B"]], "tipo": "overlay" if r["alfa"] else "split",
                       "controles": r["mal"] or "OK"} for r in res],
            "etapas": etapas, "total": total, "comando": cmd_txt, "creado": time.strftime("%Y-%m-%d %H:%M:%S"),
            "segundos": round(time.time() - t0, 1)}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"resumen: {resumen}")
    malos = [r["out"].name for r in res if r["mal"]]
    print(f"{len(res)} clip(s) en {time.time() - t0:.0f} s · " + ("TODO OK" if not malos else "!! con fallas: " + ", ".join(malos)))
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
