# -*- coding: utf-8 -*-
"""MUESTRA 02-11, no es regla vigente.

muestra_paletas.py — lámina de PALETAS sobre un cuadro REAL (propuesta de «banco de paletas» para que Leandro decida).
Cada paleta es un paquete: base · texto · acento dominante · 2.º acento puntual · letra de título · letra de texto ·
movimiento. Una por video, sin repetir en la tanda, según el tono del guión (eso lo decide Leandro con esta muestra).

  python scripts/componer/muestra_paletas.py banco        → Downloads/MUESTRA-PALETAS-BANCO.png (4×2, el mismo cuadro)
  python scripts/componer/muestra_paletas.py lima-fondo   → Downloads/MUESTRA-LIMA-FONDO-CLARO.png (lima en 4 fondos)

  flags: --salida PNG · --video MP4 --t S (cuadro base) · --mv-cara JSON (pelo/cuello del motor) · --solo N (una celda
         a 1080×1920) · --volcar DIR (con/sin por elemento, para cruzar con scripts/verificar/contraste_capa.py) ·
         --rescan (lima-fondo: vuelve a medir FINAL CLAUDE, un cuadro cada 0,5 s; si no, usa el caché del temp)
  lima-fondo elige por luminancia medida (sin modelo) y descarta las PLACAS gráficas (es_placa: banda plana o quieta de
  un tono), porque el cuadro más claro de FINAL CLAUDE resultó una card, no una pared.

Sumar una paleta = agregar un dict a PALETAS (los campos están comentados en la primera).

Puesta (las reglas vigentes, sin zona segura: bordes 0 y 1920):
  · CARTEL arriba, centrado en el hueco techo ↔ pelo (pelo_mas_alto de _mv_cara.json), una altura, ≤15 car. en MAYÚSCULA,
    renglón más largo al 75 % del ancho (con caja: la CAJA al 75 %). Caja sólo en el cartel.
  · SUB pegado al cuello del lado con más aire (cuello_mas_bajo + gap), GRANDE (≈85 px de «l»), sin caja, con la NUBE.
  · Detalle del 2.º acento = una onda chica bajo el cartel (dentro de la caja si hay caja): se ve que sólo UNO domina.
Contraste = WCAG 2.x (misma fórmula que qa_composicion): letra contra su caja, o contra el ANILLO de fondo alrededor de la
letra en el render (nube incluida; peor caso: P90 si la letra es clara, P10 si es oscura). Umbral: sub y texto 4,5 ·
cartel GRANDE (mayúscula ≥ 50 px) 3 · gráfico 3. Lo que no llega trae el tono más cercano (mismo matiz) que sí llega.
Nube = la del motor (master.ass: 3 capas negras bord 8/14/16 · blur 20/40/60 · alfa &H08/&H08/&H45 a Poppins SemiBold
fs100), calibrada 02-11 contra libass: dilatar bord px + gauss σ = 0,85·blur (rmse 0,005), escalada por alto de letra
(«l» de esa letra en libass = 42 px).
"""
from __future__ import annotations

import argparse
import colorsys
import json
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[2]
FONTS = ROOT / "fonts"
DOWNLOADS = ROOT.parent
W, H = 1080, 1920
ANCHO_75 = round(W * 0.75)  # 810 px

VIDEO = DOWNLOADS / "FOUNDER" / "FOUNDER-H66-R4-SOLO-LA-EDAD" / "ad1" / "edit" / "av_nosubs_prebroll.mp4"
MV_CARA = VIDEO.parent / "_mv_cara.json"
T_CUADRO = 4.70
YUNET = ROOT / "modelos" / "face_detection_yunet_2023mar.onnx"
FINAL_CLAUDE = DOWNLOADS / "FINAL CLAUDE"
CACHE_FONDOS = Path(tempfile.gettempdir()) / "muestra_paletas_fondos_final_claude.json"

CARTEL = [("¿ES LA ", "letra"), ("EDAD", "palabra"), ("?", "letra")]
SUB = [[("del ", "t"), ("zumbido", "p")], [("en el oído", "t")]]
SUB_L = 85            # SUB GRANDE: alto de tinta de «l/h/k» (px)
INTERLINEA_SUB = 1.42  # base a base, en altos de «l»
PAD_V, PAD_H, RADIO = 0.42, 0.60, 0.32   # caja del cartel, en altos de mayúscula
ONDA = dict(ancho=170, amp=8, trazo=7, ciclos=2.0, gap=0.36)  # detalle del 2.º acento (gap en altos de mayúscula)
GRANDE_PX = 50        # cartel en MAYÚSCULA con letra ≥ 50 px → umbral 3 (28-10)

NUBE_MOTOR = [(8, 20, 0x08), (14, 40, 0x08), (16, 60, 0x45)]        # (bord, blur, alfa ASS) a Poppins SemiBold fs100
NUBE_MEDIA = [(4, 8, 0x20), (8, 20, 0x00), (14, 40, 0x08), (16, 60, 0x45)]   # motor + núcleo ceñido, 1.ª capa opaca
NUBE_FUERTE = [(5, 6, 0x00), (10, 20, 0x00), (16, 40, 0x00), (20, 60, 0x30)]
L_REF = 42.0
SIGMA_BLUR = 0.85


def F(rel: str) -> str:
    p = FONTS / rel
    if not p.exists():
        raise SystemExit(f"falta la letra {p}")
    return str(p)


# ---------------------------------------------------------------------------------------------------------------
# EL BANCO. Campos: n, nombre · base/texto/acento/acento2 (hex o None) · titulo/sub = (archivo en fonts/, nombre a mostrar)
# · caja = rol del color de la caja del cartel (None = sin caja, con nube) · letra/palabra = rol del cartel y de «EDAD»
# (palabra None = igual a letra) · onda = rol del detalle (2.º acento) · sub_texto/sub_palabra = roles del sub ·
# sub_mayus = la palabra clave en MAYÚSCULA (la roja SIEMPRE) · para · mov · nota.  Rol = "base"|"texto"|"acento"|
# "acento2" o un hex directo.
PALETAS = [
    dict(n=1, nombre="LIMA ELÉCTRICA", base="#101010", texto="#FFFFFF", acento="#C6FF3D", acento2="#5B5BFF",
         titulo=("BricolageGrotesque/BricolageGrotesque-ExtraBold.ttf", "Bricolage Grotesque 800"),
         sub=("DMSans/DMSans-Bold.ttf", "DM Sans 700"),
         caja="acento", letra="base", palabra=None, onda="acento2", sub_texto="texto", sub_palabra="acento",
         para="novedad, alarma", mov="enérgico (rebote corto)", nota=""),
    dict(n=2, nombre="DORADO (Mentra vieja)", base=None, texto="#FFFFFF", acento="#C8941E", acento2="#E53935",
         titulo=("Anton/Anton-Regular.ttf", "Anton"),
         sub=("Poppins/Poppins-SemiBold.ttf", "Poppins SemiBold (la del motor)"),
         caja=None, letra="texto", palabra="acento", onda="acento2", sub_texto="texto", sub_palabra="acento",
         para="producto, oferta", mov="POP seco de la casa (propuesto)", nota="rojo sólo para dolor (la onda)"),
    dict(n=3, nombre="ROJO Y NEGRO", base="#0A0A0A", texto="#FAFAFA", acento="#FF3B30", acento2=None,
         titulo=("Archivo/Archivo-Black.ttf", "Archivo Black"), sub=("Archivo/Archivo-Bold.ttf", "Archivo 700"),
         caja="acento", letra="texto", palabra=None, onda="base", sub_texto="texto", sub_palabra="acento",
         sub_mayus=True, para="dolor, urgencia", mov="enérgico", nota="sin 2.º acento: la onda va en el negro base"),
    dict(n=4, nombre="AZUL CONFIANZA", base="#0F1C2E", texto="#F5F7FA", acento="#3B82F6", acento2="#22C55E",
         titulo=("Sora/Sora-ExtraBold.ttf", "Sora 800"), sub=("Inter/static/Inter_18pt-Bold.ttf", "Inter 700"),
         caja="texto", letra="base", palabra="acento", onda="acento2", sub_texto="texto", sub_palabra="acento",
         para="autoridad, explicación médica", mov="suave", nota=""),
    dict(n=5, nombre="VERDE EDITORIAL", base="#F4F1EA", texto="#1E2A24", acento="#2F7D5B", acento2="#E36414",
         titulo=("SchibstedGrotesk/SchibstedGrotesk-ExtraBold.ttf", "Schibsted Grotesk 800"),
         sub=("DMSans/DMSans-Bold.ttf", "DM Sans 700"),
         caja="base", letra="texto", palabra="acento", onda="acento2", sub_texto="base", sub_palabra="acento",
         para="natural, ginkgo", mov="cinematográfico (expo)",
         nota="DM Serif Display (vetada) → Schibsted Grotesk 800"),
    dict(n=6, nombre="AMARILLO REDES (la nuestra)", base=None, texto="#FFFFFF", acento="#FFD21A", acento2="#FF3B30",
         titulo=("Montserrat/static/Montserrat-Black.ttf", "Montserrat Black"),
         sub=("Montserrat/static/Montserrat-ExtraBold.ttf", "Montserrat ExtraBold"),
         caja=None, letra="texto", palabra="acento", onda="acento2", sub_texto="texto", sub_palabra="acento",
         para="todo terreno (caption de redes)", mov="POP (propuesto)", nota="2.º acento rojo: propuesto"),
    dict(n=7, nombre="CORAL PASTEL · MimoPet", base="#FFF4EC", texto="#2B2B2B", acento="#FF6B6B", acento2="#4ECDC4",
         titulo=("Fredoka/Fredoka-Bold.ttf", "Fredoka 700"), sub=("Nunito/Nunito-ExtraBold.ttf", "Nunito 800"),
         caja="base", letra="texto", palabra="acento", onda="acento2", sub_texto="base", sub_palabra="acento",
         para="MimoPet (gatos, ternura)", mov="enérgico", nota=""),
    dict(n=8, nombre="VIOLETA NEÓN · Zilvora", base="#0D0221", texto="#FFFFFF", acento="#B14AED", acento2="#FF2E88",
         titulo=("Unbounded/Unbounded-ExtraBold.ttf", "Unbounded 800"), sub=("Outfit/Outfit-Bold.ttf", "Outfit 700"),
         caja="base", letra="texto", palabra="acento", onda="acento2", sub_texto="texto", sub_palabra="acento",
         para="Zilvora (tecnología, viaje)", mov="enérgico", nota=""),
]


# --------------------------------------------------------------------------------------------------- color / WCAG
def rgb(h: str) -> tuple:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _lin(c):
    c = np.asarray(c, dtype=np.float64) / 255.0
    return np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lum(h: str) -> float:
    r, g, b = _lin(rgb(h))
    return float(0.2126 * r + 0.7152 * g + 0.0722 * b)


def lum_img(a):
    li = _lin(a)
    return 0.2126 * li[..., 0] + 0.7152 * li[..., 1] + 0.0722 * li[..., 2]


def ratio(l1: float, l2: float) -> float:
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def arreglo(h: str, bg: float, umbral: float):
    """El tono más cercano (mismo matiz y saturación, otra luminosidad) que llega al umbral contra bg; None si no hay."""
    r, g, b = (v / 255 for v in rgb(h))
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    sube = lum(h) >= bg
    for i in range(1, 201):
        l2 = ll + (i if sube else -i) * 0.005
        if not 0.0 <= l2 <= 1.0:
            break
        c = "#%02X%02X%02X" % tuple(round(v * 255) for v in colorsys.hls_to_rgb(hh, l2, ss))
        if ratio(lum(c), bg) >= umbral:
            return c, ratio(lum(c), bg)
    return None


def coma(x: float, d: int = 1) -> str:
    return f"{x:.{d}f}".replace(".", ",")


# --------------------------------------------------------------------------------------------------- letra
_FC: dict = {}


def fuente(path: str, size: int):
    k = (path, int(size))
    if k not in _FC:
        _FC[k] = ImageFont.truetype(path, int(size))
    return _FC[k]


def alto(f, chars: str) -> float:
    return max(-f.getbbox(c, anchor="ls")[1] for c in chars)


def medir_linea(f, runs):
    """runs = [(texto, clave)] → ([(texto, clave, dx)], tinta (x0, y0, x1, y1) relativa a (origen, línea de base))."""
    x, out = 0.0, []
    x0 = y0 = 1e9
    x1 = y1 = -1e9
    for txt, k in runs:
        if txt.strip():
            bb = f.getbbox(txt, anchor="ls")
            x0, x1 = min(x0, x + bb[0]), max(x1, x + bb[2])
            y0, y1 = min(y0, bb[1]), max(y1, bb[3])
        out.append((txt, k, x))
        x += f.getlength(txt)
    return out, (x0, y0, x1, y1)


def resolver(fn, objetivo: float, lo: int = 8, hi: int = 700) -> int:
    """El tamaño entero más grande con fn(tamaño) ≤ objetivo (fn creciente)."""
    while hi - lo > 1:
        m = (lo + hi) // 2
        if fn(m) <= objetivo:
            lo = m
        else:
            hi = m
    return lo


def pintar(lineas, w: int, h: int):
    """lineas = [(fuente, runs_con_dx, x_origen, base)] → ({clave: máscara 0..1}, unión)."""
    capas: dict = {}
    for f, runs, ox, base in lineas:
        for txt, k, dx in runs:
            if not txt.strip():
                continue
            im = capas.setdefault(k, Image.new("L", (w, h), 0))
            ImageDraw.Draw(im).text((ox + dx, base), txt, font=f, fill=255, anchor="ls")
    masks = {k: np.asarray(v, dtype=np.float32) / 255.0 for k, v in capas.items()}
    union = np.clip(sum(masks.values()), 0.0, 1.0) if masks else np.zeros((h, w), np.float32)
    return masks, union


def nube(union, k: float, capas):
    """Alfa de la nube negra del motor (calibrada contra libass), escalada por k = alto de letra / 42 px."""
    ys, xs = np.nonzero(union > 0.01)
    out = np.zeros_like(union)
    if not len(xs):
        return out
    h, w = union.shape
    smax = max(SIGMA_BLUR * bl * k for _, bl, _ in capas)
    rmax = max(b * k for b, _, _ in capas)
    m = int(rmax + 4 * smax) + 2
    y0, y1 = max(0, ys.min() - m), min(h, ys.max() + m + 1)
    x0, x1 = max(0, xs.min() - m), min(w, xs.max() + m + 1)
    roi = union[y0:y1, x0:x1]
    acc = np.ones_like(roi)
    for b, bl, a in capas:
        r = max(1, int(round(b * k)))
        ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
        d = cv2.GaussianBlur(cv2.dilate(roi, ker), (0, 0), max(0.5, SIGMA_BLUR * bl * k))
        acc *= 1.0 - d * (1.0 - a / 255.0)
    out[y0:y1, x0:x1] = 1.0 - acc
    return out


SS = 4  # súper-muestreo de las formas (caja, onda)


def forma(w: int, h: int, x0, y0, x1, y1, dibujo):
    X0, Y0 = max(0, int(np.floor(x0)) - 3), max(0, int(np.floor(y0)) - 3)
    X1, Y1 = min(w, int(np.ceil(x1)) + 3), min(h, int(np.ceil(y1)) + 3)
    im = Image.new("L", ((X1 - X0) * SS, (Y1 - Y0) * SS), 0)
    dibujo(ImageDraw.Draw(im), lambda x, y: ((x - X0) * SS, (y - Y0) * SS))
    out = np.zeros((h, w), np.float32)
    out[Y0:Y1, X0:X1] = np.asarray(im.resize((X1 - X0, Y1 - Y0), Image.BOX), dtype=np.float32) / 255.0
    return out


def caja_mask(w, h, x0, y0, x1, y1, r):
    return forma(w, h, x0, y0, x1, y1,
                 lambda d, T: d.rounded_rectangle([T(x0, y0), T(x1, y1)], radius=r * SS, fill=255))


def onda_mask(w, h, xc, yc):
    a, b = xc - ONDA["ancho"] / 2, xc + ONDA["ancho"] / 2
    A, tr = ONDA["amp"], ONDA["trazo"]
    xs = np.linspace(a, b, 160)
    pts = [(x, yc + A * np.sin(2 * np.pi * ONDA["ciclos"] * (x - a) / (b - a))) for x in xs]

    def dib(d, T):
        d.line([T(*p) for p in pts], fill=255, width=int(tr * SS), joint="curve")
        for px, py in (pts[0], pts[-1]):
            cx, cy = T(px, py)
            rr = tr * SS / 2
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=255)
    return forma(w, h, a - tr, yc - A - tr, b + tr, yc + A + tr, dib)


def componer(fondo, capas):
    out = fondo.astype(np.float32) / 255.0
    for m, col in capas:
        c = np.array(col, np.float32) / 255.0
        out = out * (1.0 - m[..., None]) + c * m[..., None]
    return (np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)


def medir(final, mask, union, color: str, caja: str | None, em: float, umbral: float, nombre: str) -> dict:
    if caja:
        bg, metodo = lum(caja), "contra la caja"
    else:
        r = max(3, int(round(0.12 * em)))
        ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
        anillo = cv2.dilate((mask > 0.5).astype(np.uint8), ker).astype(bool)
        anillo &= ~cv2.dilate((union > 0.02).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
        L = lum_img(final[anillo])
        claro = lum(color) >= float(np.median(L))
        bg = float(np.percentile(L, 90 if claro else 10))
        metodo = "anillo P90" if claro else "anillo P10"
    rr = ratio(lum(color), bg)
    return dict(elemento=nombre, color=color, ratio=round(rr, 2), umbral=umbral, fondo_lum=round(bg, 4),
                metodo=metodo, pasa=rr >= umbral, arreglo=None if rr >= umbral else arreglo(color, bg, umbral))


# --------------------------------------------------------------------------------------------------- cuadro base
def cuadro(video: Path, t: float) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
                          "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()


def cara(fondo):
    if not YUNET.exists() or not hasattr(cv2, "FaceDetectorYN"):
        return None
    h, w = fondo.shape[:2]
    det = cv2.FaceDetectorYN.create(str(YUNET), "", (w, h), 0.6, 0.3, 5000)
    _, caras = det.detect(cv2.cvtColor(fondo, cv2.COLOR_RGB2BGR))
    if caras is None or not len(caras):
        return None
    x, y, bw, bh = max(caras, key=lambda c: c[-1])[:4]
    return int(x), int(y), int(x + bw), int(y + bh)


def geometria(mv_cara: Path, fondo) -> dict:
    try:
        f = json.loads(mv_cara.read_text(encoding="utf-8"))["formatos"]["full"]
        return dict(pelo=int(f["pelo_mas_alto"]), cuello=int(f["cuello_mas_bajo"]), lado=f["lado"],
                    gap=int(f.get("gap", 32)), fuente=f"{mv_cara.name} (motor)")
    except Exception:
        c = cara(fondo)
        if not c:
            raise SystemExit("sin _mv_cara.json y sin cara detectada: pasá --mv-cara")
        x0, y0, x1, y1 = c
        pelo, cuello = max(0, int(y0 - 0.35 * (y1 - y0))), int(y1 + 0.30 * (y1 - y0))
        return dict(pelo=pelo, cuello=cuello, lado="abajo" if H - cuello >= pelo else "arriba", gap=32,
                    fuente="YuNet (aprox.)")


# --------------------------------------------------------------------------------------------------- una celda
def _rol(p: dict, rol):
    if rol is None:
        return None
    return rol if str(rol).startswith("#") else p.get(rol)


def celda(p: dict, fondo, geo: dict, capas_nube=NUBE_MOTOR) -> dict:
    h, w = fondo.shape[:2]
    col = lambda r: _rol(p, r)
    caja = col(p.get("caja"))
    letra = col(p["letra"])
    palabra = col(p.get("palabra")) or letra
    onda_c = col(p.get("onda"))
    notas = []

    # ---- CARTEL: renglón (o caja) al 75 %, una altura, centrado en el hueco techo ↔ pelo
    ft = F(p["titulo"][0])

    def ancho(s):
        f = fuente(ft, s)
        _, ink = medir_linea(f, CARTEL)
        return (ink[2] - ink[0]) + (2 * PAD_H * alto(f, "HE") if caja else 0)

    s = resolver(ancho, ANCHO_75)
    hueco = geo["pelo"] if geo["lado"] == "abajo" else h - geo["cuello"]
    while True:
        f = fuente(ft, s)
        runs, ink = medir_linea(f, CARTEL)
        C = alto(f, "HE")
        pv = PAD_V * C if caja else 0
        onda_h = 2 * ONDA["amp"] + ONDA["trazo"] if onda_c else 0
        bajo_base = (ONDA["gap"] * C + onda_h) if onda_c else max(0.0, ink[3])
        alto_grupo = C + bajo_base + 2 * pv
        if alto_grupo <= hueco - 40 or s <= 20:
            break
        s -= 2
    if s < resolver(ancho, ANCHO_75):
        notas.append(f"cartel achicado para entrar en el hueco ({round(ancho(s) / W * 100)} %)")
    cy = hueco / 2 if geo["lado"] == "abajo" else geo["cuello"] + hueco / 2
    base_c = cy - alto_grupo / 2 + pv + C
    ox = w / 2 - (ink[0] + ink[2]) / 2
    runs = [(t, "palabra" if (k == "palabra" and palabra != letra) else "letra", dx) for t, k, dx in runs]
    mc, uc = pintar([(f, runs, ox, base_c)], w, h)
    capas_cartel = []
    caja_xy = None
    if caja:
        bw = (ink[2] - ink[0]) + 2 * PAD_H * C
        caja_xy = (w / 2 - bw / 2, base_c - C - pv, w / 2 + bw / 2, base_c + bajo_base + pv)
        capas_cartel.append((caja_mask(w, h, *caja_xy, RADIO * C), rgb(caja)))
    else:
        capas_cartel.append((nube(uc, C / L_REF, capas_nube), (0, 0, 0)))
    capas_cartel.append((mc["letra"], rgb(letra)))
    if "palabra" in mc:
        capas_cartel.append((mc["palabra"], rgb(palabra)))
    om = None
    if onda_c:
        om = onda_mask(w, h, w / 2, base_c + ONDA["gap"] * C + ONDA["amp"] + ONDA["trazo"] / 2)
        capas_cartel.append((om, rgb(onda_c)))

    # ---- SUB: GRANDE, pegado al cuello del lado con más aire, sin caja, con la nube
    fs_path = F(p["sub"][0])
    ssz = resolver(lambda z: alto(fuente(fs_path, z), "lhk"), SUB_L)
    sub_txt = [[(t.upper() if (k == "p" and p.get("sub_mayus")) else t, k) for t, k in ln] for ln in SUB]
    while True:
        fsub = fuente(fs_path, ssz)
        asc = alto(fsub, "lhk")
        medidas = [medir_linea(fsub, ln) for ln in sub_txt]
        if max(m[1][2] - m[1][0] for m in medidas) <= w - 80 or ssz <= 20:
            break
        ssz -= 2
    if ssz < resolver(lambda z: alto(fuente(fs_path, z), "lhk"), SUB_L):
        notas.append("sub achicado para entrar en el ancho")
    paso = INTERLINEA_SUB * asc
    if geo["lado"] == "abajo":
        base1 = geo["cuello"] + geo["gap"] + asc
    else:
        base1 = geo["pelo"] - geo["gap"] - paso * (len(sub_txt) - 1) - max(0.0, medidas[-1][1][3])
    lineas = []
    for i, (rr, ink_s) in enumerate(medidas):
        k_map = [(t, "p" if (k == "p" and col(p["sub_palabra"]) != col(p["sub_texto"])) else "t", dx)
                 for t, k, dx in rr]
        lineas.append((fsub, k_map, w / 2 - (ink_s[0] + ink_s[2]) / 2, base1 + i * paso))
    ms, us = pintar(lineas, w, h)
    st, sp = col(p["sub_texto"]), col(p["sub_palabra"])
    capas_sub = [(nube(us, asc / L_REF, capas_nube), (0, 0, 0)), (ms["t"], rgb(st))]
    if "p" in ms:
        capas_sub.append((ms["p"], rgb(sp)))

    final = componer(fondo, capas_cartel + capas_sub)

    # ---- medidas
    gr = C >= GRANDE_PX
    u_c = 3.0 if gr else 4.5
    med = [medir(final, mc["letra"], uc, letra, caja, s, u_c, "Cartel")]
    if "palabra" in mc:
        med.append(medir(final, mc["palabra"], uc, palabra, caja, s, u_c, "Cartel «EDAD»"))
    med.append(medir(final, ms["t"], us, st, None, ssz, 4.5, "Sub"))
    if "p" in ms:
        med.append(medir(final, ms["p"], us, sp, None, ssz, 4.5, f"Sub «{sub_txt[0][1][0]}»"))
    if om is not None:
        med.append(medir(final, om, om, onda_c, caja, 40, 3.0, "Onda 2.º acento (gráfico)"))
    c_box = cara(fondo)
    if c_box:
        x0, y0, x1, y1 = c_box
        if (np.maximum(uc, us)[y0:y1, x0:x1] > 0.5).any():
            notas.append("¡el texto toca la cara!")
    return dict(final=final, fondo=fondo, med=med, notas=notas, cap=round(C), grande=gr, sub_l=round(asc),
                tam_cartel=s, tam_sub=ssz, caja_xy=caja_xy, cartel_ink_w=round(ink[2] - ink[0]),
                capas_cartel=capas_cartel, capas_sub=capas_sub, cara=c_box)


# --------------------------------------------------------------------------------------------------- lámina (UI)
PAPEL, TINTA, GRIS = (243, 241, 236), (22, 22, 22), (104, 104, 104)
ROJO_UI, VERDE_UI, BORDE = (196, 28, 28), (22, 122, 52), (200, 198, 192)
UI = {"b": "Inter/static/Inter_18pt-Bold.ttf", "sb": "Inter/static/Inter_18pt-SemiBold.ttf",
      "r": "Inter/static/Inter_18pt-Regular.ttf"}


def ui(peso: str, size: int):
    return fuente(F(UI[peso]), size)


def envolver(texto: str, f, ancho: int) -> list:
    out, cur = [], ""
    for wd in texto.split(" "):
        prueba = (cur + " " + wd).strip()
        if f.getlength(prueba) <= ancho or not cur:
            cur = prueba
        else:
            out.append(cur)
            cur = wd
    if cur:
        out.append(cur)
    return out


def mixta(d, x, y, partes):
    for txt, f, c in partes:
        d.text((x, y), txt, font=f, fill=c)
        x += f.getlength(txt)
    return x


def chip(d, x, y, w_, h_, color, rol):
    if color:
        d.rounded_rectangle([x, y, x + w_, y + h_], radius=9, fill=rgb(color), outline=BORDE, width=1)
        tc = (0, 0, 0) if lum(color) > 0.22 else (255, 255, 255)
        txt = color.upper()
    else:
        d.rounded_rectangle([x, y, x + w_, y + h_], radius=9, fill=(228, 226, 221), outline=BORDE, width=1)
        tc, txt = GRIS, "— (video)" if rol == "base" else "— no tiene"
    f = ui("sb", 17)
    d.text((x + w_ / 2, y + h_ / 2), txt, font=f, fill=tc, anchor="mm")
    d.text((x + w_ / 2, y + h_ + 6), rol, font=ui("r", 16), fill=GRIS, anchor="ma")


def etiqueta(d, x, y, cw, p, res) -> int:
    d.text((x, y), f"{p['n']} · {p['nombre']}", font=ui("b", 31), fill=TINTA)
    y += 46
    gap = 8
    chw = (cw - 3 * gap) / 4
    for i, (rol, c) in enumerate([("base", p["base"]), ("texto", p["texto"]), ("acento", p["acento"]),
                                  ("2.º acento", p["acento2"])]):
        chip(d, x + i * (chw + gap), y, chw, 42, c, rol)
    y += 42 + 34
    f_b, f_r = ui("sb", 20), ui("r", 20)
    for lab, val in (("Título  ", p["titulo"][1]), ("Texto  ", p["sub"][1]), ("Para  ", p["para"]),
                     ("Movimiento  ", p["mov"])):
        mixta(d, x, y, [(lab, f_b, TINTA), (val, f_r, TINTA)])
        y += 28
    if p.get("nota"):
        for ln in envolver(p["nota"], ui("r", 18), cw):
            d.text((x, y), ln, font=ui("r", 18), fill=GRIS)
            y += 25
    y += 10
    cab = (f"Contraste medido · cartel {res['cap']} px de mayúscula{' (GRANDE)' if res['grande'] else ''} · "
           f"sub {res['sub_l']} px de «l»")
    for ln in envolver(cab, ui("r", 17), cw):
        d.text((x, y), ln, font=ui("r", 17), fill=GRIS)
        y += 24
    y += 2
    for m in res["med"]:
        c = VERDE_UI if m["pasa"] else ROJO_UI
        d.ellipse([x, y + 7, x + 12, y + 19], fill=c)
        txt = f"{m['elemento']}  {coma(m['ratio'])}:1  (mín. {coma(m['umbral'], 1 if m['umbral'] % 1 else 0)})"
        d.text((x + 20, y), txt, font=ui("sb" if not m["pasa"] else "r", 20), fill=c if not m["pasa"] else TINTA)
        y += 28
        if not m["pasa"]:
            a = m["arreglo"]
            fx = (f"→ {a[0]} llega ({coma(a[1])}:1)" if a else "→ ningún tono de ese matiz llega: caja o sombreado")
            if m["metodo"] != "contra la caja":
                fx += " · o más nube"
            for ln in envolver(fx, ui("r", 18), cw - 20):
                d.text((x + 20, y), ln, font=ui("r", 18), fill=ROJO_UI)
                y += 25
    for n_ in res["notas"]:
        d.text((x, y), "! " + n_, font=ui("sb", 18), fill=ROJO_UI)
        y += 25
    return y


def lamina_banco(args):
    t0 = time.time()
    fondo = cuadro(Path(args.video), args.t)
    geo = geometria(Path(args.mv_cara), fondo)
    pals = [p for p in PALETAS if not args.solo or p["n"] == args.solo]
    res = []
    for p in pals:
        r = celda(p, fondo, geo)
        res.append(r)
        print(f"{p['n']} {p['nombre']}: cartel {r['tam_cartel']} px (mayúsc. {r['cap']} px, ancho tinta "
              f"{r['cartel_ink_w']}{', caja ' + str(round(r['caja_xy'][2] - r['caja_xy'][0])) if r['caja_xy'] else ''})"
              f" · sub {r['tam_sub']} px («l» {r['sub_l']})")
        for m in r["med"]:
            print(f"    {'OK ' if m['pasa'] else 'NO '} {m['elemento']:<28} {m['ratio']:5.2f}:1 (mín {m['umbral']})"
                  f"  fondo L={m['fondo_lum']:.4f} [{m['metodo']}]  {m['arreglo'] or ''}")
        for n_ in r["notas"]:
            print("    !", n_)
        if args.volcar:
            dv = Path(args.volcar) / f"p{p['n']}"
            dv.mkdir(parents=True, exist_ok=True)
            Image.fromarray(fondo).save(dv / "sin.png")
            Image.fromarray(componer(fondo, r["capas_cartel"])).save(dv / "con_cartel.png")
            Image.fromarray(componer(fondo, r["capas_sub"])).save(dv / "con_sub.png")
            Image.fromarray(r["final"]).save(dv / "con_todo.png")
    if args.solo:
        out = Path(args.salida or (DOWNLOADS / f"MUESTRA-PALETA-{args.solo}.png"))
        Image.fromarray(res[0]["final"]).save(out)
        print("→", out)
        return

    esc, cw, ch = 0.5, int(W * 0.5), int(H * 0.5)
    prueba = ImageDraw.Draw(Image.new("RGB", (cw, 2400)))
    alto_et = max(etiqueta(prueba, 0, 0, cw, p, r) for p, r in zip(pals, res)) + 24
    mx, gx, gy, top = 64, 44, 64, 250
    ancho = 2 * mx + 4 * cw + 3 * gx
    alto_total = top + 2 * (ch + 20 + alto_et) + gy + 200
    lam = Image.new("RGB", (ancho, alto_total), PAPEL)
    d = ImageDraw.Draw(lam)
    d.text((mx, 58), "MUESTRA 02-11 · BANCO DE PALETAS", font=ui("b", 56), fill=TINTA)
    sub = ("Propuesta para decidir si se arma el banco — no es regla vigente. El mismo cuadro real (FOUNDER H66-R4 "
           f"«Solo la edad», ad1, {coma(args.t, 2)} s) con cada paleta. Paleta = base · texto · acento dominante · "
           "2.º acento puntual (la onda bajo el cartel) · letra de título · letra de texto · movimiento. Una por video, "
           "sin repetir en la tanda, según el tono del guión.")
    y = 136
    for ln in envolver(sub, ui("r", 24), ancho - 2 * mx):
        d.text((mx, y), ln, font=ui("r", 24), fill=GRIS)
        y += 33
    y_fin = 0
    for i, (p, r) in enumerate(zip(pals, res)):
        fila, colu = divmod(i, 4)
        x = mx + colu * (cw + gx)
        yy = top + fila * (ch + 20 + alto_et + gy)
        im = Image.fromarray(r["final"]).resize((cw, ch), Image.LANCZOS)
        lam.paste(im, (x, yy))
        d.rectangle([x - 1, yy - 1, x + cw, yy + ch], outline=BORDE, width=1)
        y_fin = max(y_fin, etiqueta(d, x, yy + ch + 20, cw, p, r))
    pie = ("Cómo se midió: contraste WCAG sobre el render 1080×1920 de cada cuadro — la letra contra su caja, o contra el "
           "anillo de fondo alrededor de la letra con la nube incluida (peor caso: P90 si la letra es clara). Umbral: sub "
           "4,5:1 · cartel GRANDE (mayúscula ≥ 50 px) 3:1 · onda = gráfico 3:1. En rojo, lo que no llega y el tono más "
           "cercano del mismo matiz que sí llega. Puesta: cartel arriba, centrado en el hueco techo ↔ pelo (y 0–"
           f"{geo['pelo']}, {geo['fuente']}), renglón o caja al 75 % (810 px); sub GRANDE pegado al cuello del lado con más "
           f"aire ({geo['lado']}, {geo['gap']} px bajo y = {geo['cuello']}); nube = la del motor (master.ass), escalada al "
           "alto de letra. Sin zona segura. Hecho con scripts/componer/muestra_paletas.py (MUESTRA 02-11, no es regla "
           "vigente).")
    y = max(y_fin + 30, top + 2 * (ch + 20 + alto_et) + gy - 10)
    for ln in envolver(pie, ui("r", 21), ancho - 2 * mx):
        d.text((mx, y), ln, font=ui("r", 21), fill=GRIS)
        y += 29
    lam = lam.crop((0, 0, ancho, min(alto_total, y + 50)))
    out = Path(args.salida or (DOWNLOADS / "MUESTRA-PALETAS-BANCO.png"))
    lam.save(out, optimize=True)
    print(f"→ {out}  ({lam.size[0]}×{lam.size[1]}, {time.time() - t0:.1f} s)")


# --------------------------------------------------------------------------------------------------- lima-fondo
BANDA = 720       # alto del recorte de fondo (px a 1080)
PASO_SCAN = 0.5   # s entre cuadros medidos (un solo ffmpeg por video, a 54×96)


def escanear(carpeta: Path, rescan: bool) -> list:
    """Luminancia WCAG por banda de 720 px (paso 240 px) cada 0,5 s de cada mp4 de FINAL CLAUDE, sin los 3 s finales
    (endcard). Guarda sólo las bandas candidatas (media ≥ 0,45 claras · ≤ 0,10 oscuras). CPU; caché en el temp."""
    if CACHE_FONDOS.exists() and not rescan:
        c = json.loads(CACHE_FONDOS.read_text(encoding="utf-8"))
        if isinstance(c, dict) and c.get("paso") == PASO_SCAN:
            return c["filas"]
    vids = sorted(carpeta.rglob("*.mp4"))
    print(f"midiendo {len(vids)} videos de {carpeta} (un cuadro cada {coma(PASO_SCAN)} s a 54×96, CPU)…")
    bh = BANDA // 20

    def uno(v: Path):
        try:
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                        "default=nk=1:nw=1", str(v)], capture_output=True, text=True,
                                       timeout=30).stdout.strip())
        except Exception:
            return []
        if dur - 3.0 < 0.5:
            return []
        try:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-t", f"{dur - 3.0:.2f}", "-i", str(v),
                                  "-vf", f"fps={1 / PASO_SCAN:g},scale=54:96:flags=area", "-f", "rawvideo",
                                  "-pix_fmt", "rgb24", "-"], capture_output=True, timeout=600).stdout
        except Exception:
            return []
        n = len(raw) // (54 * 96 * 3)
        if not n:
            return []
        L = lum_img(np.frombuffer(raw[:n * 54 * 96 * 3], np.uint8).reshape(n, 96, 54, 3))
        filas = []
        for i in range(n):
            t = round(i * PASO_SCAN, 2)
            if t < 0.3:
                continue
            for y0 in range(0, 96 - bh + 1, 12):
                b = L[i, y0:y0 + bh]
                m = float(b.mean())
                if 0.10 < m < 0.45:
                    continue
                filas.append(dict(video=str(v), t=t, y0=y0 * 20, media=round(m, 4), desvio=round(float(b.std()), 4),
                                  negro=round(float((b < 0.004).mean()), 3), blanco=round(float((b > 0.97).mean()), 3)))
        return filas

    filas = []
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(uno, vids):
            filas += r
    CACHE_FONDOS.write_text(json.dumps(dict(paso=PASO_SCAN, videos=len(vids), filas=filas), ensure_ascii=False),
                            encoding="utf-8")
    return filas


def es_placa(video: str, t: float, y0: int) -> tuple:
    """¿Placa gráfica (card, captura, pantalla de texto) o cuadro de cámara? Sin modelo, a resolución completa:
    planos = fracción de la banda con vecindario 5×5 constante (máx−mín ≤ 1 en 8 bit) · moda = fracción a ±1 del gris
    más repetido · quieto = |Δ| medio contra el cuadro de 0,2 s antes y después (el menor de los dos: un corte afecta un
    solo lado). Placa = planos ≥ 0,95 o (quieto < 0,05 y moda ≥ 0,6). Medido 02-11 en FINAL CLAUDE: la placa
    H65-R10-ad3 dio planos 0,98 · moda 0,89 · quieto 0,00; los cuadros de cámara claros, planos ≤ 0,78 · moda ≤ 0,44.
    Devuelve también la luminancia de la banda medida en ESE cuadro a 1080 (el escaneo es a 54×96 y puede caer en otro)."""
    def banda(tt, rgb_tambien=False):
        try:
            b = cuadro(Path(video), tt)[y0:y0 + BANDA]
            return (cv2.cvtColor(b, cv2.COLOR_RGB2GRAY), b) if rgb_tambien else cv2.cvtColor(b, cv2.COLOR_RGB2GRAY)
        except Exception:
            return (None, None) if rgb_tambien else None

    g, b_rgb = banda(t, True)
    if g is None:
        return True, dict(planos=-1, moda=-1, quieto=-1, media_1080=-1, negro_1080=1, blanco_1080=1, p10_1080=0,
                          p90_1080=1)
    L = lum_img(b_rgb)
    lumin = dict(media_1080=round(float(L.mean()), 4), negro_1080=round(float((L < 0.004).mean()), 3),
                 blanco_1080=round(float((L > 0.97).mean()), 3), p10_1080=round(float(np.percentile(L, 10)), 4),
                 p90_1080=round(float(np.percentile(L, 90)), 4))
    k5 = np.ones((5, 5), np.uint8)
    planos = float(((cv2.dilate(g, k5).astype(int) - cv2.erode(g, k5).astype(int)) <= 1).mean())
    hist = np.bincount(g.ravel(), minlength=256)
    m = int(hist.argmax())
    moda = float(hist[max(0, m - 1):m + 2].sum() / g.size)
    difs = [float(np.abs(g.astype(int) - o.astype(int)).mean())
            for o in (banda(max(0.0, t - 0.2)), banda(t + 0.2)) if o is not None]
    quieto = min(difs) if difs else 0.0
    return planos >= 0.95 or (quieto < 0.05 and moda >= 0.6), dict(planos=round(planos, 3), moda=round(moda, 3),
                                                                    quieto=round(quieto, 2), **lumin)


def elegir(filas: list, modo: str, max_pruebas: int = 60) -> tuple:
    """El fondo más claro y parejo (o el más oscuro) que sea cuadro de CÁMARA: recorre las candidatas por luminancia
    medida, exige que la banda siga igual 0,5 s antes y después (fuera fundidos, flashes y cuadros de corte), la vuelve
    a medir a 1080 en el cuadro que se va a usar y descarta las placas (es_placa). Devuelve (elegida, descartadas)."""
    if modo == "claro":  # a 1080 además: sin manchas oscuras grandes donde va la letra (P10 ≥ 0,30)
        cumple = lambda media, negro, blanco: blanco < 0.25 and 0.45 <= media <= 0.93
        cumple_1080 = lambda m: cumple(m["media_1080"], m["negro_1080"], m["blanco_1080"]) and m["p10_1080"] >= 0.30
        clave = lambda f: f["media"] - 0.8 * f["desvio"]
    else:  # a 1080 además: sin detalles claros (P90 ≤ 0,08): letras, luces, producto o pantallas dentro de la banda
        cumple = lambda media, negro, blanco: negro < 0.25 and media <= 0.10
        cumple_1080 = lambda m: cumple(m["media_1080"], m["negro_1080"], m["blanco_1080"]) and m["p90_1080"] <= 0.08
        clave = lambda f: -f["media"] - 0.8 * f["desvio"]
    cand = [f for f in filas if cumple(f["media"], f["negro"], f["blanco"])]
    hay = {(f["video"], f["y0"], f["t"]) for f in cand}
    cand = [f for f in cand if all((f["video"], f["y0"], round(f["t"] + s, 2)) in hay for s in (-PASO_SCAN, PASO_SCAN))]
    cand.sort(key=clave, reverse=True)
    descartadas, vistos = [], set()
    for f in cand:
        tallo = re.sub(r"(-V\d+|-completo)+$", "", Path(f["video"]).stem)
        k = (tallo, f["t"], f["y0"])
        # la misma placa sigue en las bandas vecinas y en el cuadro de al lado: no se vuelve a probar
        if k in vistos or any(d["tallo"] == tallo and abs(d["t"] - f["t"]) <= 1.0 and abs(d["y0"] - f["y0"]) <= 240
                              for d in descartadas):
            continue
        vistos.add(k)
        placa, met = es_placa(f["video"], f["t"], f["y0"])
        igual = cumple_1080(met)
        if not placa and igual:
            return dict(f, **met), descartadas
        descartadas.append(dict(f, tallo=tallo, motivo="placa" if placa else "a 1080 no da", **met))
        if len(descartadas) >= max_pruebas:
            break
    raise SystemExit(f"fondo {modo}: ninguna de las {len(vistos)} candidatas es cuadro de cámara")


def bloque_lima(fondo, capas_nube) -> dict:
    """«¿ES LA EDAD?» todo lima (Bricolage 800, al 75 %) + sub DM Sans 700 blanco con «zumbido» lima, centrados."""
    h, w = fondo.shape[:2]
    lima, blanco = "#C6FF3D", "#FFFFFF"
    ft, fsp = F("BricolageGrotesque/BricolageGrotesque-ExtraBold.ttf"), F("DMSans/DMSans-Bold.ttf")
    runs_c = [("¿ES LA EDAD?", "c")]
    s = resolver(lambda z: (lambda ink: ink[2] - ink[0])(medir_linea(fuente(ft, z), runs_c)[1]), ANCHO_75)
    f = fuente(ft, s)
    rc, ink = medir_linea(f, runs_c)
    C = alto(f, "HE")
    ssz = resolver(lambda z: alto(fuente(fsp, z), "lhk"), SUB_L)
    fs = fuente(fsp, ssz)
    asc = alto(fs, "lhk")
    paso = INTERLINEA_SUB * asc
    total = C + 0.9 * C + asc + paso
    top = (h - total) / 2
    base_c = top + C
    base1 = base_c + 0.9 * C + asc
    mc, uc = pintar([(f, rc, w / 2 - (ink[0] + ink[2]) / 2, base_c)], w, h)
    lineas = []
    for i, ln in enumerate(SUB):
        rr, ik = medir_linea(fs, ln)
        lineas.append((fs, rr, w / 2 - (ik[0] + ik[2]) / 2, base1 + i * paso))
    ms, us = pintar(lineas, w, h)
    capas = []
    if capas_nube:
        capas.append((nube(np.maximum(uc, us), asc / L_REF, capas_nube), (0, 0, 0)))
    capas += [(mc["c"], rgb(lima)), (ms["t"], rgb(blanco)), (ms["p"], rgb(lima))]
    final = componer(fondo, capas)
    u_c = 3.0 if C >= GRANDE_PX else 4.5
    med = [medir(final, mc["c"], uc, lima, None, s, u_c, "Cartel lima"),
           medir(final, ms["t"], us, blanco, None, ssz, 4.5, "Sub blanco"),
           medir(final, ms["p"], us, lima, None, ssz, 4.5, "Sub «zumbido» lima")]
    zona = (np.maximum(uc, us) > 0.02)
    zona = cv2.dilate(zona.astype(np.uint8), np.ones((41, 41), np.uint8)).astype(bool)
    return dict(final=final, med=med, cap=round(C), fondo_med=float(np.median(lum_img(fondo[zona]))))


def lamina_lima(args):
    t0 = time.time()
    filas = escanear(FINAL_CLAUDE, args.rescan)
    if not filas:
        raise SystemExit(f"no encontré videos en {FINAL_CLAUDE}")
    fondos, placas = {}, []
    for modo in ("oscuro", "claro"):
        e, desc = elegir(filas, modo)
        placas += [p for p in desc if p["motivo"] == "placa"]
        fr = cuadro(Path(e["video"]), e["t"])
        fondos[modo] = (e, fr[e["y0"]:e["y0"] + BANDA].copy())
        print(f"fondo {modo}: {Path(e['video']).name} t={e['t']} s, y {e['y0']}–{e['y0'] + BANDA} (media L {e['media']} "
              f"a 54×96, {e['media_1080']} a 1080, P10 {e['p10_1080']} P90 {e['p90_1080']}; planos {e['planos']} · "
              f"moda {e['moda']} · quieto {e['quieto']})")
        for p in desc:
            print(f"   descartada ({p['motivo']}): {Path(p['video']).name} t={p['t']} y{p['y0']} L {p['media']} → "
                  f"{p['media_1080']} a 1080, P10 {p['p10_1080']} P90 {p['p90_1080']} (planos {p['planos']} · moda "
                  f"{p['moda']} · quieto {p['quieto']})")
    # sobre claro: el sombreado más suave que hace llegar las 3 letras (el del motor se mide igual, para la lectura)
    escalones = [("nube del motor", NUBE_MOTOR), ("sombreado fuerte", NUBE_MEDIA), ("sombreado máximo", NUBE_FUERTE)]
    pruebas = []
    for nom, capas_n in escalones:
        med_n = bloque_lima(fondos["claro"][1], capas_n)["med"]
        pruebas.append((nom, capas_n, med_n))
        print(f"claro + {nom}: " + " · ".join(f"{m['elemento']} {m['ratio']}:1 {'OK' if m['pasa'] else 'NO'}"
                                               for m in med_n))
    llegan = [p for p in pruebas[1:] if all(m["pasa"] for m in p[2])]
    nom_f, capas_f, _ = llegan[0] if llegan else pruebas[-1]
    casos = [("Fondo oscuro · sin sombra", "oscuro", None), ("Fondo oscuro · con la nube del motor", "oscuro", NUBE_MOTOR),
             ("Fondo claro · sin sombra", "claro", None), (f"Fondo claro · {nom_f}", "claro", capas_f)]
    esc = 0.6
    pw, ph = int(W * esc), int(BANDA * esc)
    mx, gx, gy, top, alto_et = 64, 48, 40, 250, 190
    ancho = 2 * mx + 2 * pw + gx
    lam = Image.new("RGB", (ancho, top + 2 * (ph + 16 + alto_et) + gy + 260), PAPEL)
    d = ImageDraw.Draw(lam)
    d.text((mx, 58), "MUESTRA 02-11 · LIMA SOBRE FONDO CLARO", font=ui("b", 50), fill=TINTA)
    tallos = list(dict.fromkeys(p["tallo"] for p in placas))
    intro = ("Lima #C6FF3D como letra (cartel y palabra clave del sub) sobre cuadros REALES de FINAL CLAUDE, elegidos por "
             "luminancia medida con script (sin modelo): el más oscuro y el más claro y parejo que sean cuadro de cámara"
             + (f" (descartadas {len(placas)} placas gráficas por planas o quietas, p. ej. {tallos[0]} con L "
                f"{coma(placas[0]['media'], 2)})" if placas else "") + ". Propuesta, no es regla vigente.")
    y = 128
    for ln in envolver(intro, ui("r", 23), ancho - 2 * mx):
        d.text((mx, y), ln, font=ui("r", 23), fill=GRIS)
        y += 31
    resumen = {}
    for i, (titulo, modo, capas) in enumerate(casos):
        e, fr = fondos[modo]
        r = bloque_lima(fr, capas)
        resumen[titulo] = r["med"]
        fila, colu = divmod(i, 2)
        x = mx + colu * (pw + gx)
        yy = top + fila * (ph + 16 + alto_et + gy)
        lam.paste(Image.fromarray(r["final"]).resize((pw, ph), Image.LANCZOS), (x, yy))
        d.rectangle([x - 1, yy - 1, x + pw, yy + ph], outline=BORDE, width=1)
        ye = yy + ph + 14
        d.text((x, ye), titulo, font=ui("b", 24), fill=TINTA)
        ye += 32
        d.text((x, ye), f"{Path(e['video']).stem} · {coma(e['t'], 2)} s · fondo L mediana {coma(r['fondo_med'], 2)}",
               font=ui("r", 15), fill=GRIS)
        ye += 24
        for m in r["med"]:
            c = VERDE_UI if m["pasa"] else ROJO_UI
            d.ellipse([x, ye + 6, x + 11, ye + 17], fill=c)
            txt = f"{m['elemento']}  {coma(m['ratio'])}:1  (mín. {coma(m['umbral'], 1 if m['umbral'] % 1 else 0)})"
            if not m["pasa"]:
                a = m["arreglo"]
                txt += f"  → {a[0]} llega" if a else "  → ningún tono de ese matiz llega: caja o sombreado"
            d.text((x + 19, ye), txt, font=ui("sb" if not m["pasa"] else "r", 18), fill=c if not m["pasa"] else TINTA)
            ye += 26
        print(f"{titulo}: " + " · ".join(f"{m['elemento']} {m['ratio']}:1 {'OK' if m['pasa'] else 'NO'}"
                                         for m in r["med"]))
    y = top + 2 * (ph + 16 + alto_et) + gy
    def rr(lista, el):
        return coma({m["elemento"]: m for m in lista}[el]["ratio"])

    osc_sin, cl_sin, cl_fu = (resumen[casos[i][0]] for i in (0, 2, 3))
    motor = pruebas[0][2]
    motor_ok = all(m["pasa"] for m in motor)
    caja_lima = ratio(lum("#101010"), lum("#C6FF3D"))
    concl = (f"Lectura: sobre fondo oscuro el lima se lee solo (cartel {rr(osc_sin, 'Cartel lima')}:1, «zumbido» "
             f"{rr(osc_sin, 'Sub «zumbido» lima')}:1). Sobre fondo claro no: {rr(cl_sin, 'Cartel lima')}:1 sin sombra; "
             f"con la nube normal del motor, cartel {rr(motor, 'Cartel lima')}:1 · sub blanco "
             f"{rr(motor, 'Sub blanco')}:1 · «zumbido» {rr(motor, 'Sub «zumbido» lima')}:1 "
             f"({'alcanza' if motor_ok else 'no alcanza'}); "
             + (f"recién el {nom_f} lo lleva a {rr(cl_fu, 'Cartel lima')}:1 y {rr(cl_fu, 'Sub «zumbido» lima')}:1, "
                "y a ese nivel la nube ya se lee como caja oscura. " if llegan else
                f"ni el {nom_f} llega. ")
             + f"En la paleta LIMA el cartel va en CAJA lima con letra negra ({coma(caja_lima)}:1 en cualquier fondo); "
             "el lima suelto (palabra del sub o eventual, que no llevan caja) sólo sobre fondos medios u oscuros.")
    for ln in envolver(concl, ui("sb", 21), ancho - 2 * mx):
        d.text((mx, y), ln, font=ui("sb", 21), fill=TINTA)
        y += 29
    y += 8
    pie = ("Cómo se midió: WCAG sobre el render a 1080 px — la letra contra el anillo de fondo alrededor de ella (peor "
           "caso P90), nube incluida. Umbral: sub 4,5:1 · cartel GRANDE (mayúscula ≥ 50 px) 3:1. Nube del motor = 3 "
           "capas negras de master.ass escaladas al alto de letra; sombreado fuerte = esas + un núcleo ceñido y la 1.ª "
           "capa opaca; máximo = todas opacas + una ceñida (se muestra el más suave que llega). Placa = banda plana "
           "(vecindario 5×5 constante ≥ 95 %) o quieta de un tono (0,2 s antes/después idéntica). Hecho con "
           "scripts/componer/muestra_paletas.py lima-fondo (MUESTRA 02-11, no es regla vigente).")
    for ln in envolver(pie, ui("r", 19), ancho - 2 * mx):
        d.text((mx, y), ln, font=ui("r", 19), fill=GRIS)
        y += 26
    lam = lam.crop((0, 0, ancho, y + 44))
    out = Path(args.salida or (DOWNLOADS / "MUESTRA-LIMA-FONDO-CLARO.png"))
    lam.save(out, optimize=True)
    print(f"→ {out}  ({lam.size[0]}×{lam.size[1]}, {time.time() - t0:.1f} s)")


def main():
    ap = argparse.ArgumentParser(description="MUESTRA 02-11 (no es regla vigente): banco de paletas sobre un cuadro real")
    ap.add_argument("modo", choices=["banco", "lima-fondo"])
    ap.add_argument("--salida")
    ap.add_argument("--video", default=str(VIDEO))
    ap.add_argument("--t", type=float, default=T_CUADRO)
    ap.add_argument("--mv-cara", default=str(MV_CARA))
    ap.add_argument("--solo", type=int, default=0)
    ap.add_argument("--volcar")
    ap.add_argument("--rescan", action="store_true")
    args = ap.parse_args()
    (lamina_banco if args.modo == "banco" else lamina_lima)(args)


if __name__ == "__main__":
    main()
