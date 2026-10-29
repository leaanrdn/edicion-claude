#!/usr/bin/env python3
"""taco_calendario.py — TACO DE CALENDARIO al que se le ARRANCAN las hojas («DÍA 1 → 30»), hecho con código.

Nació en H69 ad2 (28-10, HERRAMIENTA Opus MAX): fondo C1 del hook FOUNDER «… tinnitus, en 30 días…», con Gonza en
PIP croma centrado SIN achicar (sólo se reemplaza el fondo) y el taco ARRIBA del pelo. Es la opción A de
`Downloads/MUESTRA-H69-ad2-calendario-ABC.png` (Leandro 28-10 22:5x, «ad2 sí, está bien»), animada.

NO ES `calendario_placa.py` (placa BLANCA con grilla de 90 casilleros crema que se pintan de dorado, cabecera beige con
2 argollas doradas, Red Hat Text). Para la regla FOUNDER de b-roll (una placa re-renderizada = el MISMO recurso) este
es OTRO dibujo: UNA hoja grande por día en un taco de hojas, barra oscura con espiral de anillos plateados, Bebas Neue
+ Montserrat, fondo oscuro y cálido. No comparte código de dibujo con aquel.

QUÉ SE VE
  Fondo: degradé vertical oscuro y cálido + halo cálido detrás del taco (sin ningún elemento; con tramado fijo para
  que el degradé no haga escalones en H.264). Taco centrado en X: barra oscura con --anillos anillos plateados arriba,
  hoja CREMA apaisada (--proporcion alto/ancho) con cabecera #1A1A1A («DÍA» en BLANCO, Bebas), el número en #1A1A1A
  (Bebas) y «de 30» al pie del número (Montserrat SemiBold), el canto del taco debajo (4 cantos → 1 a medida que se
  acaban las hojas) y sombra suave. El ÚLTIMO número en DORADO #C8941E con borde #1A1A1A (dorado sobre crema da
  2,3:1 medido; con el borde: 6,3 dorado/borde y 14,8 borde/hoja). Letras: SÓLO #1A1A1A · #FFFFFF · #C8941E (paleta Mentra
  25-10); otro color de letra → aviso «!! fuera de la PALETA» y `paleta_ok: false` en el sidecar.

ANIMACIÓN
  Cada hoja se ARRANCA: se curva hacia cámara desde abajo con un leve giro (se ve el borde rasgado arriba), se DESPEGA
  (el taco da un tironcito de --tiron px) y VUELA arriba-derecha (--lado) girando, con desenfoque de movimiento
  (--muestras submuestras, obturador 180°) y su sombra sobre el taco. Ritmo que ACELERA: los intervalos entre
  arranques bajan en progresión geométrica (--acelera 0,84) y cada hoja tarda --k-dur × su intervalo (entre --dmin y
  --dmax). Se resuelve solo para que la ÚLTIMA hoja salga del cuadro justo en --t-final; desde ahí el último número
  queda QUIETO hasta --dur (default 2,17 − 0,40 = 1,77 → 0,40 s quieto dentro de un tramo de 2,17 s, y margen hasta
  2,8 s). Nada baja de la zona: las hojas suben; el sidecar trae el y MEDIDO de todo lo que no es fondo, cuadro a cuadro.

GEOMETRÍA (todo en px del cuadro 1080×1920)
  --y Y        tope del taco (arriba de los anillos), default 30
  --alto A     alto TOTAL del taco (anillos → cola de la sombra), default 350 → hoja 440×281, número Bebas 239 px
  --escala K   multiplica el tamaño que da --alto (el tope queda en --y) · --ancho N fija el ancho de hoja (ignora --alto)
  --x X        centro horizontal, default 540
  Para correrlo cuando se mida el pelo real sobre el armado: --y 30 --alto <pelo − 30 − margen>.

SALIDAS (nunca pisa: si la salida existe frena; re-render = --forzar)
  --out X.mp4  1080×1920 H.264 yuv420p, BT.709 tv (matriz y etiquetas), 30 fps, SIN alfa (fondo completo), sin audio.
  X.mp4.json   sidecar: secuencia y horario de cada hoja (arranca/se despega/sale), t_final y quieto_desde, geometría
               (y del taco, tamaños de letra), MEDIDO en el render (y mín/máx de todo lo que no es fondo, en el taco
               quieto y en todo el clip) y en el archivo DECODIFICADO (crema, cabecera, dorado → WCAG), probe, sha1,
               comando.
  --cuadros DIR [--t-cuadros 0.15,1.0,2.1]   PNG del mp4 YA codificado para `leer_frames.py --local`, en 3 carpetas
               (una pregunta por carpeta): DIR/ cuadros enteros · DIR/recortes/ el taco recortado en los mismos tiempos ·
               DIR/tira/ 8 recortes EN ORDEN (antes del 1.er arranque → el último quieto). Con el cuadro entero Gemma
               dice «hojas quietas» aunque una vuele: el movimiento se pregunta sobre recortes/ y tira/ (28-10: recortes
               «la de adelante se está despegando hacia arriba, debajo el 2 / el 5»; tira «un calendario… las hojas se van
               desprendiendo… el último cuadro muestra el día 30»). La identidad («calendario») sale mejor en cuadros quietos.
  --muestra X.png [--t-muestra …] [--silueta-y 400] [--rotulo "H69 ad2 · fondo C1"]   tira de cuadros con su tiempo y
               una silueta gris de cabeza y hombros centrada (el PIP de Gonza, tope del pelo en --silueta-y) para Leandro.
  Sale 1 si un control falla: y máx del contenido > --y + --alto + 6, cuadros/duración/etiquetas BT.709, o la última
  hoja no salió del cuadro.

USO (H69 ad2)
  python scripts/componer/taco_calendario.py --out "<proy>/ad2/broll/h69-ad2-taco-calendario.mp4" \
      --muestra "C:/Users/user/Downloads/MUESTRA-H69-ad2-taco.png" --cuadros <scratch>/taco
  Otra secuencia/tiempo: --secuencia 1,4,9,16,30 --t-final 1.5 --dur 2.6 · más chico: --alto 300 · 30 en negro:
  --final-negro · sin «de 30»: --sin-de · colores: --hoja --fondo "#3E2F23,#120D0A" --barra --anillo.
  Tarda ~10-20 s (CPU, sin GPU; 10 s medido 28-10 con --muestra y --cuadros).
"""
import argparse
import hashlib
import json
import math
import random
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "comun"))
import interprete  # noqa: E402

interprete.asegurar("cv2", "numpy", "PIL")
import cv2  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter, ImageFont  # noqa: E402

W, H, FPS = 1080, 1920, 30
F_NUM = REPO / "fonts" / "BebasNeue" / "BebasNeue-Regular.ttf"
F_DE = REPO / "fonts" / "Montserrat" / "static" / "Montserrat-SemiBold.ttf"

NEGRO = (26, 26, 26)         # #1A1A1A
BLANCO = (255, 255, 255)
ORO = (200, 148, 30)         # #C8941E
PALETA_LETRA = {"#1A1A1A", "#FFFFFF", "#C8941E"}

# proporciones del taco, en fracción del ANCHO DE HOJA (a)
R_ANILLO_SOBRE = 0.036       # el anillo asoma sobre la barra
R_BARRA_H = 0.085
R_SOLAPE = 0.040             # la barra tapa el tope de la hoja (línea de rasgado)
R_BARRA_X = 0.035            # la barra sobresale a cada lado
R_CAPA = 0.0075              # canto de cada hoja de abajo
CAPAS_MAX = 4
R_SOMBRA_DX, R_SOMBRA_DY, R_SOMBRA_SIG = 0.016, 0.022, 0.018
R_COLA = 0.045               # sombra visible debajo del último canto (dy + 1,2 σ: lo que difiere del fondo > 6 niveles)
# interior de la hoja, en fracción del ALTO DE HOJA
R_CAB = 0.26                 # cabecera oscura (desde el tope; la barra tapa R_SOLAPE·a)
R_NUM_TOP = 0.32             # tope de los dígitos
R_NUM_BASE = 0.925           # línea de base del número y de «de 30»
R_DE = 0.115                 # cuerpo de «de 30»


# ───────────────────────────── utilidades ─────────────────────────────
def hexrgb(s):
    s = str(s).strip().lstrip("#")
    if len(s) != 6:
        raise argparse.ArgumentTypeError(f"color «{s}»: va #RRGGBB")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def rgbhex(c):
    return "#%02X%02X%02X" % tuple(int(round(v)) for v in c[:3])


def _lin(v):
    v = v / 255.0
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def wcag(c1, c2):
    l1, l2 = (0.2126 * _lin(c[0]) + 0.7152 * _lin(c[1]) + 0.0722 * _lin(c[2]) for c in (c1, c2))
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def suave(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def fuente(ruta, px):
    return ImageFont.truetype(str(ruta), max(1, int(round(px))))


def alto_digitos(ruta):
    """alto de los dígitos (tope → base) por px de cuerpo, MEDIDO en la fuente."""
    f = fuente(ruta, 1000)
    return -f.getbbox("0123456789", anchor="ls")[1] / 1000.0


def ffprobe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                        "stream=width,height,pix_fmt,r_frame_rate,nb_read_frames,color_space,color_primaries,"
                        "color_transfer,color_range,codec_name:format=duration", "-of", "json", str(p)],
                       capture_output=True, text=True)
    j = json.loads(r.stdout or "{}")
    s = (j.get("streams") or [{}])[0]
    return {"codec": s.get("codec_name"), "w": s.get("width"), "h": s.get("height"), "pix_fmt": s.get("pix_fmt"),
            "fps": s.get("r_frame_rate"), "cuadros": int(s.get("nb_read_frames") or 0),
            "dur": round(float((j.get("format") or {}).get("duration") or 0), 4),
            "color": [s.get("color_range"), s.get("color_space"), s.get("color_primaries"), s.get("color_transfer")]}


def cuadro_decodificado(mp4, k):
    """cuadro k del mp4 YA codificado, RGB uint8 (BT.709 tv → pc)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf",
                        f"select=eq(n\\,{int(k)}),scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24",
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    if len(r.stdout) < W * H * 3:
        raise RuntimeError(f"no pude decodificar el cuadro {k} de {mp4}: {r.stderr.decode(errors='replace')[-300:]}")
    return np.frombuffer(r.stdout[:W * H * 3], np.uint8).reshape(H, W, 3)


# ───────────────────────────── geometría ─────────────────────────────
class Geo:
    def __init__(self, a, cx, ytop, prop, total):
        self.a = a = float(a)
        self.total = int(total)
        self.pw, self.ph = int(round(a)), int(round(prop * a))
        self.P = 4                                   # borde transparente de la hoja (suaviza al deformar)
        self.barra_h, self.solape, self.barra_x = R_BARRA_H * a, R_SOLAPE * a, R_BARRA_X * a
        self.anillo_sobre, self.capa = R_ANILLO_SOBRE * a, R_CAPA * a
        self.x0 = int(round(cx - self.pw / 2))
        self.y0 = int(round(ytop + self.anillo_sobre + self.barra_h - self.solape))   # tope de la hoja
        self.ybar0 = self.y0 + self.solape - self.barra_h
        self.ytop = self.ybar0 - self.anillo_sobre
        self.radio = 0.03 * self.pw
        self.sdx, self.sdy, self.ssig = R_SOMBRA_DX * a, R_SOMBRA_DY * a, R_SOMBRA_SIG * a
        self.ybot = self.y0 + self.ph + CAPAS_MAX * self.capa + R_COLA * a
        self.hb = R_CAB * self.ph
        self.num_base = R_NUM_BASE * self.ph
        self.fs_num = (R_NUM_BASE - R_NUM_TOP) * self.ph / alto_digitos(F_NUM)
        self.fs_dia = 0.54 * (self.hb - self.solape) / alto_digitos(F_NUM)
        self.fs_de = R_DE * self.ph
        self.cx = self.x0 + self.pw / 2
        self.cy = self.y0 + self.ph / 2

    @staticmethod
    def alto_por_ancho(prop):
        return R_ANILLO_SOBRE + R_BARRA_H - R_SOLAPE + prop + CAPAS_MAX * R_CAPA + R_COLA

    def dic(self):
        return {"ancho_hoja": self.pw, "alto_hoja": self.ph, "x_hoja": self.x0, "y_hoja": self.y0,
                "y_tope_taco": round(self.ytop, 1), "y_fondo_taco": round(self.ybot, 1),
                "barra": [round(self.ybar0, 1), round(self.ybar0 + self.barra_h, 1)],
                "cuerpo_numero_px": round(self.fs_num, 1), "cuerpo_dia_px": round(self.fs_dia, 1),
                "cuerpo_de_px": round(self.fs_de, 1), "cabecera_px": round(self.hb, 1)}


# ───────────────────────────── dibujo ─────────────────────────────
def hoja_img(g, num, final, col, de30, rasgada, rng, ss=3):
    """Hoja RGBA (straight) con borde transparente g.P. rasgada=True → sin lo que queda bajo la barra (dientes)."""
    P, S = g.P, ss
    Wp, Hp = g.pw + 2 * P, g.ph + 2 * P
    # papel con degradé (antes del texto: las letras quedan en su color exacto)
    yy = (np.arange(Hp * S, dtype=np.float32) / S - P)[:, None]
    f = np.ones_like(yy)
    f = f - 0.045 * np.clip((yy - g.hb) / max(1.0, g.ph - g.hb), 0, 1)               # un poco más oscuro abajo
    banda = 0.03 * g.ph
    f = f - 0.10 * (1 - suave_arr(np.clip((yy - g.hb) / banda, 0, 1))) * (yy >= g.hb)   # sombra bajo la cabecera
    rgb = np.empty((Hp * S, Wp * S, 3), np.float32)
    rgb[:] = np.array(col["hoja"], np.float32) * f[..., None]
    cab = (yy < g.hb)[..., 0]
    rgb[cab] = np.array(col["cab"], np.float32)
    m = Image.new("L", (Wp * S, Hp * S), 0)
    dm = ImageDraw.Draw(m)
    x0, y0, x1, y1 = P * S, P * S, (P + g.pw) * S - 1, (P + g.ph) * S - 1
    r = int(round(g.radio * S))
    dm.rounded_rectangle((x0, y0, x1, y1), radius=r, fill=255)
    dm.rectangle((x0, y0, x1, y0 + r), fill=255)                                   # arriba: esquinas rectas
    if rasgada:                                                                     # dientes del rasgado
        per, prof = 0.024 * g.pw, 0.010 * g.pw
        pts, u = [], -P
        while u <= g.pw + P + per:
            pts.append(((u + P) * S, (P + g.solape) * S))
            pts.append(((u + per / 2 + P) * S, (P + g.solape + prof * rng.uniform(0.55, 1.0)) * S))
            u += per
        dm.polygon([(0, 0), (Wp * S, 0), (Wp * S, (P + g.solape) * S)] + pts[::-1] + [(0, (P + g.solape) * S)],
                   fill=0)
    im = Image.fromarray(np.dstack([np.clip(rgb + 0.5, 0, 255).astype(np.uint8), np.asarray(m)]), "RGBA")
    d = ImageDraw.Draw(im)
    fd = fuente(F_NUM, g.fs_dia * S)
    bb = fd.getbbox("DIA", anchor="ms")                                            # centra las MAYÚSCULAS (sin tilde)
    yb = (P + (g.solape + g.hb) / 2) * S - (bb[1] + bb[3]) / 2
    d.text(((P + g.pw / 2) * S, yb), "DÍA", font=fd, fill=col["dia"], anchor="ms")
    fn = fuente(F_NUM, g.fs_num * S)
    txt = str(num)
    wn = fn.getlength(txt)
    tot, fde, gap, txt_de = wn, None, 0.0, f"de {g.total}"
    if de30:
        fde = fuente(F_DE, g.fs_de * S)
        gap = 0.035 * g.pw * S
        tot = wn + gap + fde.getlength(txt_de)
    xs = (P + g.pw / 2) * S - tot / 2
    yb = (P + g.num_base) * S
    if final and col["final"] != col["tinta"]:
        sw = max(1, int(round(0.02 * g.fs_num * S)))
        d.text((xs, yb), txt, font=fn, fill=col["final"], anchor="ls", stroke_width=sw, stroke_fill=col["tinta"])
    else:
        d.text((xs, yb), txt, font=fn, fill=col["tinta"], anchor="ls")
    if de30:
        d.text((xs + wn + gap, yb), txt_de, font=fde, fill=col["tinta"], anchor="ls")
    return im.resize((Wp, Hp), Image.LANCZOS)


def suave_arr(x):
    return x * x * (3 - 2 * x)


def capa_base(g, capas, col, RH, ss=3):
    """sombra del taco + cantos de las hojas de abajo (RGBA del ancho del cuadro × RH)."""
    S = ss
    im = Image.new("RGBA", (W * S, RH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = int(round(g.radio * S))
    for i in range(capas, 0, -1):
        fac = 0.90 - 0.055 * i
        c = tuple(int(round(v * fac)) for v in col["hoja"])
        dy = i * g.capa
        d.rounded_rectangle((g.x0 * S, (g.y0 + dy) * S, (g.x0 + g.pw) * S - 1, (g.y0 + g.ph + dy) * S - 1),
                            radius=r, fill=c + (255,))
    im = im.resize((W, RH), Image.LANCZOS)
    m = Image.new("L", (W, RH), 0)
    ImageDraw.Draw(m).rounded_rectangle((g.x0 + g.sdx, g.ybar0 + g.sdy, g.x0 + g.pw + g.sdx,
                                         g.y0 + g.ph + capas * g.capa + g.sdy), radius=g.radio, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(g.ssig))
    sh = Image.new("RGBA", (W, RH), (0, 0, 0, 0))
    sh.putalpha(m.point(lambda v: int(v * 0.62)))
    return Image.alpha_composite(sh, im)


def capa_tapa(g, col, RH, n_anillos, ss=3):
    """barra oscura + anillos plateados + su sombra sobre la hoja (va ENCIMA de la hoja quieta)."""
    S, a = ss, g.a
    bx0, bx1 = g.x0 - g.barra_x, g.x0 + g.pw + g.barra_x
    by0, by1 = g.ybar0, g.ybar0 + g.barra_h
    sm = Image.new("L", (W, RH), 0)                                     # sombra de la barra sobre la hoja
    ImageDraw.Draw(sm).rectangle((g.x0, by1 - 2, g.x0 + g.pw, by1 + 0.022 * a), fill=255)
    sm = sm.filter(ImageFilter.GaussianBlur(0.012 * a))
    out = Image.new("RGBA", (W, RH), (0, 0, 0, 0))
    out.putalpha(sm.point(lambda v: int(v * 0.45)))
    im = Image.new("RGBA", (W * S, RH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def sc(*xy):
        return [v * S for v in xy]

    rb = 0.24 * g.barra_h
    d.rounded_rectangle(sc(bx0, by0, bx1, by1), radius=rb * S, fill=col["barra"] + (255,))
    claro = tuple(min(255, int(v * 1.55) + 8) for v in col["barra"])
    oscuro = tuple(int(v * 0.6) for v in col["barra"])
    d.rounded_rectangle(sc(bx0 + 0.012 * a, by0 + 0.10 * g.barra_h, bx1 - 0.012 * a, by0 + 0.22 * g.barra_h),
                        radius=0.06 * g.barra_h * S, fill=claro + (255,))
    d.rounded_rectangle(sc(bx0 + 0.006 * a, by1 - 0.16 * g.barra_h, bx1 - 0.006 * a, by1 - 0.04 * g.barra_h),
                        radius=0.06 * g.barra_h * S, fill=oscuro + (255,))
    n = max(2, int(n_anillos))
    rw, wl = 0.020 * a, 0.012 * a
    base_y = by0 + 0.56 * g.barra_h
    brillo = tuple(min(255, int(v * 1.12) + 12) for v in col["anillo"])
    sombra = tuple(int(v * 0.55) for v in col["anillo"])
    for k in range(n):
        xr = g.x0 + g.pw * (0.09 + 0.82 * k / (n - 1))
        d.ellipse(sc(xr - 0.027 * a, by0 + 0.38 * g.barra_h, xr + 0.027 * a, by0 + 0.74 * g.barra_h),
                  fill=(14, 12, 11, 255))                               # ranura
        caja = sc(xr - rw, g.ytop, xr + rw, base_y + (base_y - g.ytop))
        d.arc([caja[0] + wl * 0.35 * S, caja[1] + wl * 0.35 * S, caja[2] + wl * 0.35 * S, caja[3] + wl * 0.35 * S],
              start=180, end=360, fill=sombra + (255,), width=int(round(wl * S)))
        d.arc(caja, start=180, end=360, fill=col["anillo"] + (255,), width=int(round(wl * S)))
        d.arc([caja[0] + wl * 0.25 * S, caja[1] + wl * 0.12 * S, caja[2] - wl * 0.25 * S, caja[3]],
              start=200, end=290, fill=brillo + (255,), width=max(1, int(round(wl * 0.35 * S))))
    im = im.resize((W, RH), Image.LANCZOS)
    return Image.alpha_composite(out, im)


def premult(im):
    a = np.asarray(im).astype(np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]
    return a


def fondo(col, cx, cy, rng):
    y = np.arange(H, dtype=np.float32)[:, None] / (H - 1)
    t = suave_arr(y)
    A, B = np.array(col["fondo_a"], np.float32), np.array(col["fondo_b"], np.float32)
    base = A * (1 - t[..., None]) + B * t[..., None]
    xx = (np.arange(W, dtype=np.float32)[None, :] - cx) / (0.55 * W)
    yy = (np.arange(H, dtype=np.float32)[:, None] - cy) / (0.22 * H)
    halo = np.exp(-(xx * xx + yy * yy) / 2.0)
    base = base + halo[..., None] * np.array(col["halo"], np.float32)
    base = base + (rng.random((H, W, 3), dtype=np.float32) - 0.5)                  # tramado fijo
    return np.clip(base + 0.5, 0, 255).astype(np.uint8)


# ───────────────────────────── animación ─────────────────────────────
def horario(n_hojas, t0, tf, r, k_dur, dmin, dmax):
    """arranques s_k y duraciones d_k (intervalos geométricos) con s_último + d_último = tf."""
    def armar(i0):
        iv = [i0 * r ** k for k in range(n_hojas)]
        d = [min(dmax, max(dmin, k_dur * x)) for x in iv]
        s = [t0]
        for k in range(n_hojas - 1):
            s.append(s[-1] + iv[k])
        return s, d, iv
    lo, hi = 1e-4, 10.0
    for _ in range(100):
        mid = (lo + hi) / 2
        s, d, _ = armar(mid)
        if s[-1] + d[-1] > tf:
            hi = mid
        else:
            lo = mid
    return armar((lo + hi) / 2)


class Hoja:
    """una hoja que se arranca: horario, parámetros (con un poco de azar) y su estado en el tiempo."""

    def __init__(self, g, k, de, a_num, s, d, sig, rng, peel):
        self.g, self.k, self.de, self.a_num, self.s, self.d, self.sig, self.peel = g, k, de, a_num, s, d, sig, peel
        self.phi = rng.uniform(70, 78)
        self.aleteo = rng.uniform(6, 12)
        self.psi_p, self.psi_v = rng.uniform(7, 11), rng.uniform(12, 20)
        self.giro = rng.uniform(24, 36)
        ang = math.radians(rng.uniform(52, 64))
        self.dir = (math.cos(ang) * sig, -math.sin(ang))
        self.L = 1.05 * g.a
        self.Lz = rng.uniform(0.25, 0.35) * g.a
        self.t_desp = s + peel * d

    def estado(self, tau):
        g, p = self.g, self.peel
        a = suave(tau / p) if tau < p else 1.0
        b = 0.0 if tau < p else min(1.0, (tau - p) / (1 - p))
        e = b ** 1.7
        lc = (g.ph - g.solape) * (0.30 + 0.70 * a)
        phi = math.radians(self.phi) * a + math.radians(self.aleteo) * math.sin(2 * math.pi * 1.4 * b) * b
        return {"kap": phi / lc if phi > 1e-5 else 0.0, "vb": g.ph - lc,
                "psi": math.radians(self.psi_p) * a + math.radians(self.psi_v) * e,
                "th": self.sig * math.radians(self.giro) * e,
                "t": (self.dir[0] * self.L * e, self.dir[1] * self.L * e, self.Lz * e), "a": a, "b": b}

    def puntos(self, u, v, st):
        g = self.g
        X = g.x0 + u
        if st["kap"] > 0:
            k, vb = st["kap"], st["vb"]
            phi = k * np.clip(v - vb, 0, None)
            Y = np.where(v > vb, g.y0 + vb + np.sin(phi) / k, g.y0 + v)
            Z = np.where(v > vb, (1 - np.cos(phi)) / k, 0.0)
        else:
            Y, Z = g.y0 + v + 0 * u, 0.0 * u
        xa = g.x0 if self.sig > 0 else g.x0 + g.pw                      # eje del giro: el borde que se queda
        dx = X - xa
        X = xa + dx * math.cos(st["psi"])
        Z = Z + self.sig * dx * math.sin(st["psi"])
        px, py = g.cx, g.cy
        c, s = math.cos(st["th"]), math.sin(st["th"])
        X2 = px + (X - px) * c - (Y - py) * s
        Y2 = py + (X - px) * s + (Y - py) * c
        tx, ty, tz = st["t"]
        return X2 + tx, Y2 + ty, Z + tz


def proyectar(X, Y, Z, cam):
    f, cx, cy = cam
    k = f / np.maximum(f - Z, 1.0)
    return cx + (X - cx) * k, cy + (Y - cy) * k


def contorno(hoja, st, cam, n=24):
    g = hoja.g
    v = np.linspace(g.solape, g.ph, n)
    xl, yl = proyectar(*hoja.puntos(np.zeros_like(v), v, st), cam)
    xr, yr = proyectar(*hoja.puntos(np.full_like(v, g.pw), v, st), cam)
    return np.concatenate([np.stack([xl, yl], 1), np.stack([xr, yr], 1)[::-1]])


LUZ = np.array([-0.35, -0.55, 1.0]) / np.linalg.norm([-0.35, -0.55, 1.0])


def pintar_hoja(buf, ox, oy, hoja, src, st, cam, tiras=16, ov=3):
    """deforma la hoja (premultiplicada, con borde g.P) en tiras planas → buf (premultiplicado, cubre la zona del
    cuadro [ox, ox+ancho) × [oy, oy+alto)) con «over». Devuelve [y mín, y máx] proyectados (sin recortar)."""
    g = hoja.g
    P = g.P
    Hs, Ws = src.shape[:2]
    BH, BW = buf.shape[:2]
    vs = np.linspace(g.solape - 2, g.ph + P, tiras + 1)
    bbox_y = [1e9, -1e9]
    for i in range(tiras):
        r0 = max(0, int(math.floor(vs[i] + P - ov)))
        r1 = min(Hs, int(math.ceil(vs[i + 1] + P + ov)))
        if r1 - r0 < 2:
            continue
        v_a, v_b = r0 - P, r1 - P
        u = np.array([-P, g.pw + P, g.pw + P, -P], np.float64)
        v = np.array([v_a, v_a, v_b, v_b], np.float64)
        X, Y, Z = hoja.puntos(u, v, st)
        e1 = np.array([X[1] - X[0], Y[1] - Y[0], Z[1] - Z[0]])
        e2 = np.array([X[3] - X[0], Y[3] - Y[0], Z[3] - Z[0]])
        nrm = np.cross(e1, e2)
        nn = np.linalg.norm(nrm)
        if nn < 1e-9:
            continue
        nrm = nrm / nn
        if nrm[2] < 0.04:                                               # de canto o de espaldas: no se ve
            continue
        rel = float(nrm @ LUZ) / LUZ[2]
        luz = min(1.12, max(0.55, 1 + 0.6 * (rel - 1)))
        xs, ys = proyectar(X, Y, Z, cam)
        bx0, by0 = int(math.floor(xs.min())) - 2, int(math.floor(ys.min())) - 2
        bx1, by1 = int(math.ceil(xs.max())) + 2, int(math.ceil(ys.max())) + 2
        bbox_y = [min(bbox_y[0], ys.min()), max(bbox_y[1], ys.max())]
        cx0, cy0, cx1, cy1 = max(ox, bx0), max(oy, by0), min(ox + BW, bx1), min(oy + BH, by1)
        if cx1 <= cx0 or cy1 <= cy0:
            continue
        s4 = np.float32([[-0.5, -0.5], [Ws - 0.5, -0.5], [Ws - 0.5, r1 - r0 - 0.5], [-0.5, r1 - r0 - 0.5]])
        d4 = np.float32(np.stack([xs - 0.5 - cx0, ys - 0.5 - cy0], 1))
        Hm = cv2.getPerspectiveTransform(s4, d4)
        wv = cv2.warpPerspective(src[r0:r1], Hm, (cx1 - cx0, cy1 - cy0), flags=cv2.INTER_LINEAR,
                                 borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        if luz != 1.0:
            wv[..., :3] *= luz
        dst = buf[cy0 - oy:cy1 - oy, cx0 - ox:cx1 - ox]
        dst *= (1.0 - wv[..., 3:4])
        dst += wv
    return bbox_y


# ───────────────────────────── principal ─────────────────────────────
def main():
    for flujo in (sys.stdout, sys.stderr):                             # consola cp1252: «→», «·» y tildes (también
        try:                                                           # en --help, que recetas.py lee por tubería)
            flujo.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="X.mp4 (1080×1920, sin alfa)")
    ap.add_argument("--secuencia", default="1,2,3,5,8,12,17,23,30", help="números de las hojas, en orden")
    ap.add_argument("--dur", type=float, default=2.8, help="duración total (s), ≥ t-final + 0,4")
    ap.add_argument("--t-primera", type=float, default=0.25, help="arranca la 1.ª hoja (s)")
    ap.add_argument("--t-final", type=float, default=1.77, help="la última hoja ya salió del cuadro (s)")
    ap.add_argument("--acelera", type=float, default=0.84, help="razón entre intervalos (<1 = acelera)")
    ap.add_argument("--k-dur", type=float, default=1.25, help="duración de cada hoja = k × su intervalo")
    ap.add_argument("--dmin", type=float, default=0.17)
    ap.add_argument("--dmax", type=float, default=0.42)
    ap.add_argument("--peel", type=float, default=0.40, help="fracción de la hoja que es curvarse (el resto, volar)")
    ap.add_argument("--lado", choices=["der", "izq", "alterna"], default="der")
    ap.add_argument("--semilla", type=int, default=69)
    ap.add_argument("--y", type=float, default=30.0, help="tope del taco (arriba de los anillos)")
    ap.add_argument("--alto", type=float, default=350.0, help="alto TOTAL del taco (anillos → sombra)")
    ap.add_argument("--escala", type=float, default=1.0)
    ap.add_argument("--ancho", type=float, default=None, help="ancho de hoja en px (ignora --alto)")
    ap.add_argument("--x", type=float, default=540.0, help="centro horizontal")
    ap.add_argument("--proporcion", type=float, default=0.64, help="alto/ancho de la hoja")
    ap.add_argument("--anillos", type=int, default=7)
    ap.add_argument("--sin-de", action="store_true", help="sin «de 30»")
    ap.add_argument("--final-negro", action="store_true", help="el último número en #1A1A1A (no dorado)")
    ap.add_argument("--hoja", type=hexrgb, default=(246, 243, 236))
    ap.add_argument("--cabecera", type=hexrgb, default=NEGRO)
    ap.add_argument("--tinta", type=hexrgb, default=NEGRO)
    ap.add_argument("--dia", type=hexrgb, default=BLANCO, help="color de «DÍA»")
    ap.add_argument("--final", type=hexrgb, default=ORO, help="color del último número")
    ap.add_argument("--fondo", default="#3E2F23,#120D0A", help="degradé: arriba,abajo")
    ap.add_argument("--halo", default="#120D08", help="halo cálido detrás del taco (se SUMA al fondo)")
    ap.add_argument("--barra", type=hexrgb, default=(46, 42, 38))
    ap.add_argument("--anillo", type=hexrgb, default=(206, 201, 193))
    ap.add_argument("--muestras", type=int, default=5, help="submuestras MÍNIMAS de desenfoque de movimiento: suben solas hasta 48 (≤ 3 px entre copias); 1 = sin desenfoque")
    ap.add_argument("--focal", type=float, default=1700.0, help="perspectiva (px)")
    ap.add_argument("--tiron", type=float, default=None, help="tironcito del taco al despegar (px; default 0,007·ancho)")
    ap.add_argument("--crf", type=int, default=14)
    ap.add_argument("--cuadros", default=None, help="DIR: PNG del mp4 codificado en --t-cuadros")
    ap.add_argument("--t-cuadros", default="0.15,1.0,2.1")
    ap.add_argument("--muestra", default=None, help="X.png: tira de cuadros con tiempo + silueta del PIP")
    ap.add_argument("--t-muestra", default="0.10,0.42,0.95,1.45,2.05")
    ap.add_argument("--silueta-y", type=float, default=400.0, help="tope del pelo de la silueta de la muestra")
    ap.add_argument("--rotulo", default="H69 ad2 · fondo C1", help="primer renglón de la muestra (pieza · fondo)")
    ap.add_argument("--forzar", action="store_true", help="pisar la salida si existe")
    args = ap.parse_args()

    t_ini = time.time()
    out = Path(args.out)
    if out.exists() and not args.forzar:
        sys.exit(f"!! {out} ya existe (nunca pisa): --forzar para re-render")
    out.parent.mkdir(parents=True, exist_ok=True)
    seq = [int(x) for x in str(args.secuencia).replace(" ", "").split(",") if x]
    if len(seq) < 2:
        sys.exit("!! --secuencia necesita ≥ 2 números")
    fa, fb = (hexrgb(c) for c in args.fondo.split(","))
    col = {"hoja": args.hoja, "cab": args.cabecera, "tinta": args.tinta, "dia": args.dia,
           "final": args.tinta if args.final_negro else args.final, "fondo_a": fa, "fondo_b": fb,
           "halo": hexrgb(args.halo), "barra": args.barra, "anillo": args.anillo}
    letras = {rgbhex(col["tinta"]), rgbhex(col["dia"]), rgbhex(col["final"])}
    paleta_ok = letras <= PALETA_LETRA
    if not paleta_ok:
        print(f"!! color de letra fuera de la PALETA Mentra: {sorted(letras - PALETA_LETRA)}")
    if args.dur < args.t_final + 0.4:
        print(f"!! --dur {args.dur} < t-final + 0,4 = {args.t_final + 0.4:.2f}: el último número queda quieto poco")

    prop = args.proporcion
    a = (args.ancho if args.ancho else args.alto / Geo.alto_por_ancho(prop)) * args.escala
    g = Geo(a, args.x, args.y, prop, seq[-1])
    limite = args.y + (args.alto if not args.ancho else Geo.alto_por_ancho(prop) * a) * (1 if args.ancho else args.escala)
    if g.fs_num < 220:
        print(f"!! número Bebas de {g.fs_num:.0f} px (< 220): se lee chico — subí --alto/--escala")
    RH = int(min(H, math.ceil(max(g.ybot, limite) + 90)))
    rng_np = np.random.default_rng(args.semilla)
    rng = random.Random(args.semilla)

    # horario
    n_h = len(seq) - 1
    s, d, iv = horario(n_h, args.t_primera, args.t_final, args.acelera, args.k_dur, args.dmin, args.dmax)
    lados = {"der": [1] * n_h, "izq": [-1] * n_h, "alterna": [1 if k % 2 == 0 else -1 for k in range(n_h)]}[args.lado]
    hojas = [Hoja(g, k, seq[k], seq[k + 1], s[k], d[k], lados[k], rng, args.peel) for k in range(n_h)]
    cam = (args.focal, g.cx, g.cy)

    # largo del vuelo: que al final la hoja haya salido del cuadro (arriba o por su costado)
    for h in hojas:
        for _ in range(40):
            c = contorno(h, h.estado(1.0), cam)
            fuera = c[:, 1].max() < -2 or (h.sig > 0 and c[:, 0].min() > W + 2) or (h.sig < 0 and c[:, 0].max() < -2)
            if fuera:
                break
            h.L *= 1.08

    # imágenes
    hojas_quietas = {n: hoja_img(g, n, n == seq[-1], col, not args.sin_de, False, rng) for n in seq}
    hojas_vuelo = {n: premult(hoja_img(g, n, n == seq[-1], col, not args.sin_de, True, rng)) for n in seq[:-1]}
    tapa = capa_tapa(g, col, RH, args.anillos)
    bases = {}
    bg = fondo(col, g.cx, g.cy, rng_np)
    bg_reg = bg[:RH].astype(np.float32) / 255.0
    cache = {}

    def capas_de(n_desp):
        quedan = seq[-1] - seq[n_desp] + 1
        return max(1, min(CAPAS_MAX, int(round(CAPAS_MAX * quedan / seq[-1]))))

    def estatico(top_i, capas):
        key = (top_i, capas)
        if key not in cache:
            if capas not in bases:
                bases[capas] = capa_base(g, capas, col, RH)
            lay = bases[capas].copy()
            lay.alpha_composite(hojas_quietas[seq[top_i]], (g.x0 - g.P, g.y0 - g.P))
            lay.alpha_composite(tapa)
            pm = premult(lay)
            cache[key] = pm[..., :3] + bg_reg * (1.0 - pm[..., 3:4])
        return cache[key]

    tiron = args.tiron if args.tiron is not None else 0.007 * g.a
    n_cuadros = int(round(args.dur * FPS))
    hs = 0.25 / FPS                                                      # medio obturador de 180°
    tmp = out.with_name(out.stem + ".tmp" + out.suffix)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,"
           "format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv",
           "-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-crf", str(args.crf),
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
           "-movflags", "+faststart", "-an", str(tmp)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    med = {"y_min": [], "y_max": [], "x_min": [], "x_max": []}
    vuelo_ymax, salio, n_max_muestras = -1e9, True, 1
    oro_mask = None
    bg_u8_reg = bg[:RH]
    for fi in range(n_cuadros):
        t = fi / FPS
        n_arr = sum(1 for h in hojas if t + hs >= h.s)                   # hojas ya arrancadas (o arrancando)
        n_desp = sum(1 for h in hojas if t >= h.t_desp)                   # hojas ya despegadas
        j = 0
        for h in hojas:
            if 0 <= t - h.t_desp < 0.10:
                j = int(round(tiron * (1 - (t - h.t_desp) / 0.10)))
        reg = estatico(n_arr, capas_de(n_desp)).copy()
        if j > 0:
            reg = np.concatenate([reg[j:], bg_reg[RH - j:]], 0)
        activas = [h for h in hojas if t + hs >= h.s and t - hs <= h.s + h.d]
        # sombras de las hojas en el aire (submuestra central)
        for h in activas:
            tau = (t - h.s) / h.d
            if tau < 0 or tau > 1:
                continue
            st = h.estado(tau)
            c = contorno(h, st, cam)
            X, Y, Z = h.puntos(np.array([0.0, g.pw, g.pw, 0.0]), np.array([g.solape, g.solape, g.ph, g.ph]), st)
            zm = float(np.mean(Z))
            if zm < 1:
                continue
            op = 0.42 * (1 - st["b"]) * math.exp(-zm / 500)
            m = np.zeros((RH, W), np.uint8)
            pts = c + np.array([h.sig * 0.10 * zm, 0.22 * zm])
            cv2.fillPoly(m, [np.round(pts * 4).astype(np.int32)], 255, lineType=cv2.LINE_AA, shift=2)
            sg = 1.5 + 0.05 * zm
            mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), sg)
            reg *= (1.0 - op * mf)[..., None]
        # hojas en el aire: la más nueva abajo, la más vieja (más cerca de cámara) arriba
        for h in sorted(activas, key=lambda q: -q.s):
            # submuestras según cuánto se mueve en el obturador (≤ 3 px entre copias: sin «fantasmas»)
            def est(ts):
                return h.estado(min(1.0, max(0.0, (ts - h.s) / h.d)))
            nm = 1
            if args.muestras > 1:
                mov = float(np.max(np.hypot(*(contorno(h, est(t + hs), cam) - contorno(h, est(t - hs), cam)).T)))
                nm = int(min(48, max(args.muestras, math.ceil(mov / 3.0))))
            n_max_muestras = max(n_max_muestras, nm)
            tiempos = [t + (q / (nm - 1) - 0.5) * 2 * hs for q in range(nm)] if nm > 1 else [t]
            tiempos = [ts for ts in tiempos if (ts - h.s) / h.d <= 1.0]
            if not tiempos:
                continue
            cs = np.concatenate([contorno(h, est(ts), cam) for ts in tiempos])
            ox, oy = max(0, int(cs[:, 0].min()) - 14), max(0, int(cs[:, 1].min()) - 14)
            ex, ey = min(W, int(cs[:, 0].max()) + 15), min(RH, int(cs[:, 1].max()) + 15)
            vuelo_ymax = max(vuelo_ymax, float(cs[:, 1].max()))
            if ex <= ox or ey <= oy:
                continue
            buf = np.zeros((ey - oy, ex - ox, 4), np.float32)
            for ts in tiempos:
                tmpb = np.zeros_like(buf)
                pintar_hoja(tmpb, ox, oy, h, hojas_vuelo[h.de], est(ts), cam)
                buf += tmpb
            buf /= nm
            reg[oy:ey, ox:ex] = buf[..., :3] + reg[oy:ey, ox:ex] * (1.0 - buf[..., 3:4])
        fr = bg.copy()
        q8 = np.clip(reg * 255.0 + 0.5, 0, 255).astype(np.uint8)
        fr[:RH] = q8
        dif = np.abs(q8.astype(np.int16) - bg_u8_reg.astype(np.int16)).max(2) > 6
        rows, cols = np.where(dif.any(1))[0], np.where(dif.any(0))[0]
        if rows.size:
            med["y_min"].append(int(rows[0]))
            med["y_max"].append(int(rows[-1]))
            med["x_min"].append(int(cols[0]))
            med["x_max"].append(int(cols[-1]))
        if fi == n_cuadros - 1:
            oro_mask = (np.abs(q8.astype(np.int16) - np.array(col["final"], np.int16)).max(2) <= 10).astype(np.uint8)
        ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    rc = ff.wait()
    if rc != 0:
        sys.exit(f"!! ffmpeg salió {rc}")
    for h in hojas:                                                      # ¿salió del cuadro al final?
        c = contorno(h, h.estado(1.0), cam)
        h.fuera = bool(c[:, 1].max() < 0 or (h.sig > 0 and c[:, 0].min() > W) or (h.sig < 0 and c[:, 0].max() < 0))
        salio = salio and h.fuera
    tmp.replace(out)

    # ── medir el archivo codificado ──
    pb = ffprobe(out)
    ultimo = cuadro_decodificado(out, n_cuadros - 1)
    px_hoja = (int(g.x0 + 0.05 * g.pw), int(g.y0 + 0.62 * g.ph))
    px_cab = (int(g.x0 + 0.06 * g.pw), int(g.y0 + (g.solape + g.hb) / 2))
    c_hoja = [int(v) for v in ultimo[px_hoja[1], px_hoja[0]]]
    c_cab = [int(v) for v in ultimo[px_cab[1], px_cab[0]]]
    c_oro = None
    if oro_mask is not None and oro_mask.any():
        dt = cv2.distanceTransform(oro_mask, cv2.DIST_L2, 5)
        yy, xx = np.unravel_index(int(np.argmax(dt)), dt.shape)
        c_oro = [int(v) for v in ultimo[yy, xx]]
    contr = {"tinta/hoja": wcag(col["tinta"], c_hoja), "dia/cabecera": wcag(col["dia"], c_cab)}
    if c_oro and col["final"] != col["tinta"]:
        contr.update({"final/borde": wcag(c_oro, col["tinta"]), "borde/hoja": wcag(col["tinta"], c_hoja),
                      "final/hoja_sin_borde": wcag(c_oro, c_hoja)})
    quieto = {k: v[0] if v else None for k, v in med.items()}
    total = {"y_min": min(med["y_min"]) if med["y_min"] else None, "y_max": max(med["y_max"]) if med["y_max"] else None,
             "x_min": min(med["x_min"]) if med["x_min"] else None, "x_max": max(med["x_max"]) if med["x_max"] else None}
    ok_y = total["y_max"] is not None and total["y_max"] <= limite + 6
    ok_pb = (pb["w"], pb["h"], pb["pix_fmt"], pb["cuadros"]) == (W, H, "yuv420p", n_cuadros) and \
        pb["color"] == ["tv", "bt709", "bt709", "bt709"] and pb["fps"] == f"{FPS}/1"
    t_final_real = max(h.s + h.d for h in hojas)
    side = {
        "script": "scripts/componer/taco_calendario.py", "fecha": time.strftime("%Y-%m-%d %H:%M:%S"),
        "comando": "python scripts/componer/taco_calendario.py " + " ".join(sys.argv[1:]),
        "salida": str(out), "sha1": hashlib.sha1(out.read_bytes()).hexdigest(), "probe": pb,
        "secuencia": seq, "dur": round(n_cuadros / FPS, 4),
        "hojas": [{"de": h.de, "a": h.a_num, "arranca": round(h.s, 3), "se_despega": round(h.t_desp, 3),
                   "sale": round(h.s + h.d, 3), "lado": "der" if h.sig > 0 else "izq", "salio_del_cuadro": h.fuera}
                  for h in hojas],
        "intervalos": [round(x, 3) for x in iv],
        "t_final": round(t_final_real, 3), "quieto_desde": round(t_final_real, 3),
        "quieto_en_tramo_2_17": round(2.17 - t_final_real, 3),
        "geometria": g.dic(), "limite_y": round(limite, 1),
        "medido_render": {"taco_quieto_cuadro0": quieto, "todo_el_clip": total,
                          "vuelo_y_max_proyectado": round(vuelo_ymax, 1) if vuelo_ymax > -1e8 else None,
                          "submuestras_max": n_max_muestras,
                          "nota": "y de todo lo que difiere del fondo en > 6 niveles (sombras incluidas)"},
        "medido_decodificado": {"hoja": c_hoja, "cabecera": c_cab, "final": c_oro, "wcag": contr,
                                "px_hoja": px_hoja, "px_cabecera": px_cab},
        "colores": {k: rgbhex(v) for k, v in col.items()}, "paleta_ok": paleta_ok,
        "controles": {"y_dentro": ok_y, "probe": ok_pb, "hojas_salen": salio},
        "segundos": round(time.time() - t_ini, 1),
    }
    Path(str(out) + ".json").write_text(json.dumps(side, ensure_ascii=False, indent=1), encoding="utf-8")

    # ── cuadros para leer_frames y muestra ──
    if args.cuadros:
        dd = Path(args.cuadros)
        dd.mkdir(parents=True, exist_ok=True)
        t_cuadros = [float(x) for x in args.t_cuadros.split(",") if x]
        for tc in t_cuadros:
            k = min(n_cuadros - 1, int(round(tc * FPS)))
            Image.fromarray(cuadro_decodificado(out, k)).save(dd / f"{out.stem}_t{tc:.2f}.png")
        t_tira = recortes_y_tira(out, dd, g, hojas, n_cuadros, t_cuadros, t_final_real)
        print(f"cuadros {dd} (enteros) · {dd / 'recortes'} · {dd / 'tira'} (8 recortes en orden: "
              + ", ".join(f"{t:.2f}" for t in t_tira) + " s)")
    if args.muestra:
        hacer_muestra(out, Path(args.muestra), [float(x) for x in args.t_muestra.split(",") if x], n_cuadros,
                      args.silueta_y, g, args.rotulo, seq)

    print(f"{out}  {pb['w']}x{pb['h']} {pb['fps']} {pb['cuadros']} cuadros {pb['dur']} s  {pb['color']}")
    print(f"hoja {g.pw}x{g.ph} en x {g.x0}-{g.x0 + g.pw} · taco y {g.ytop:.0f}-{g.ybot:.0f} (límite {limite:.0f}) · "
          f"número Bebas {g.fs_num:.0f} px · «DÍA» {g.fs_dia:.0f} px · «de 30» {g.fs_de:.0f} px")
    print("arranques: " + " · ".join(f"{h.de}→{h.a_num} {h.s:.2f}s" for h in hojas)
          + f" · último quieto desde {t_final_real:.2f} s (en un tramo de 2,17: {2.17 - t_final_real:.2f} s)")
    print(f"medido: taco quieto y {quieto['y_min']}-{quieto['y_max']} · todo el clip y {total['y_min']}-{total['y_max']}"
          f" · WCAG {contr}")
    fallas = [k for k, v in side["controles"].items() if not v]
    if fallas:
        print("!! FALLA: " + ", ".join(fallas))
        sys.exit(1)
    print(f"OK · {side['segundos']} s · sidecar {out}.json")


def recortes_y_tira(mp4, dd, g, hojas, n_cuadros, t_cuadros, t_final):
    """para `leer_frames --local` (28-10): con el cuadro ENTERO (taco de 440 px arriba de 1080×1920) Gemma dice «hojas
    quietas» aunque una vuele y en pleno vuelo «libro»/«impresora»; con el RECORTE del taco sí ve «se despega hacia
    arriba» y lee el número de abajo. → DIR/recortes/ (uno por --t-cuadros) y DIR/tira/ (8 recortes EN ORDEN y sin
    rótulos: antes del 1.er arranque, despegue, vuelos que aceleran, el último quieto). Devuelve los tiempos de la tira."""
    hw = 0.73 * g.pw
    x0, x1 = max(0, int(g.cx - hw)), min(W, int(g.cx + hw))
    y0, y1 = max(0, int(g.ytop - 30)), min(H, int(g.ybot + 80))

    def rec(k):
        return Image.fromarray(cuadro_decodificado(mp4, k)[y0:y1, x0:x1])

    (dd / "recortes").mkdir(parents=True, exist_ok=True)
    for tc in t_cuadros:
        rec(min(n_cuadros - 1, int(round(tc * FPS)))).save(dd / "recortes" / f"{mp4.stem}_t{tc:.2f}_recorte.png")
    n, p0 = len(hojas), hojas[0].peel

    def en(i, fr):                                        # instante de la hoja i a la fracción fr de su recorrido
        h = hojas[max(0, min(i, n - 1))]
        return h.s + fr * h.d

    ts = [max(0.0, hojas[0].s - 0.10), en(0, 0.6 * p0), en(0, p0 + 0.2 * (1 - p0)), en(1, 0.65), en(n // 3, 0.6),
          en(n // 2, 0.6), en(n - 2, 0.6), (t_final + n_cuadros / FPS) / 2]
    ks = sorted({min(n_cuadros - 1, int(round(t * FPS))) for t in ts})
    tw, pad, cols = 400, 8, 4
    th = int(round(tw * (y1 - y0) / (x1 - x0)))
    filas = math.ceil(len(ks) / cols)
    tira = Image.new("RGB", (cols * tw + (cols - 1) * pad, filas * th + (filas - 1) * pad), (0, 0, 0))
    for i, k in enumerate(ks):
        tira.paste(rec(k).resize((tw, th), Image.LANCZOS), ((i % cols) * (tw + pad), (i // cols) * (th + pad)))
    (dd / "tira").mkdir(parents=True, exist_ok=True)
    tira.save(dd / "tira" / f"{mp4.stem}_tira{len(ks)}.png")
    return [k / FPS for k in ks]


def hacer_muestra(mp4, png, tiempos, n_cuadros, y_pelo, g, rotulo, seq):
    tw, th, gap, top = 400, 711, 18, 132
    hoja = Image.new("RGB", (len(tiempos) * (tw + gap) + gap, top + th + gap), (18, 18, 18))
    d = ImageDraw.Draw(hoja)
    f1, f2 = fuente(F_DE, 32), fuente(F_DE, 24)
    d.text((gap, 14), f"{rotulo} · taco de calendario ({seq[0]}→{seq[-1]})", font=f1, fill=(240, 240, 240))
    d.text((gap, 56), f"gris = Gonza simulado (pelo en y {y_pelo:.0f}) · taco y {g.ytop:.0f}-{g.ybot:.0f}",
           font=f2, fill=(190, 190, 190))
    for i, tc in enumerate(tiempos):
        k = min(n_cuadros - 1, int(round(tc * FPS)))
        im = Image.fromarray(cuadro_decodificado(mp4, k)).convert("RGBA")
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
        o = ImageDraw.Draw(ov)
        gris, cx = (150, 150, 150, 225), W / 2
        o.ellipse((cx - 195, y_pelo, cx + 195, y_pelo + 500), fill=gris)                       # cabeza
        o.rectangle((cx - 85, y_pelo + 430, cx + 85, y_pelo + 640), fill=gris)                 # cuello
        o.ellipse((cx - 540, y_pelo + 590, cx + 540, y_pelo + 1190), fill=gris)               # hombros
        o.rectangle((cx - 540, y_pelo + 890, cx + 540, H), fill=gris)
        im = Image.alpha_composite(im, ov).convert("RGB").resize((tw, th), Image.LANCZOS)
        x = gap + i * (tw + gap)
        hoja.paste(im, (x, top))
        d.text((x + tw / 2, top - 8), f"{tc:.2f} s".replace(".", ","), font=f2, fill=(255, 255, 255), anchor="ms")
    png.parent.mkdir(parents=True, exist_ok=True)
    hoja.save(png)
    print(f"muestra {png} {hoja.size}")


if __name__ == "__main__":
    main()
