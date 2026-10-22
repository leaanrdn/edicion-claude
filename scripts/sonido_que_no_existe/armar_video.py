"""VIDEO de «EL SONIDO QUE NO EXISTE» (Mentra Labs · AI Motion) sobre la VO real — fiel al DOCUMENTO.

Documento escena por escena:
  01 HOOK: persona en habitación oscura, todo quieto, aparece una pequeña onda sonora flotando · «¿Y si el silencio no existiera?»
  02 FENÓMENO: zoom hacia el oído, ondas abstractas que se expanden y se transforman en frecuencias · «Un sonido sin fuente externa.»
  03 GIRO: transición del oído a un cerebro 3D, conexiones neuronales que se iluminan progresivamente · «Tu cerebro también escucha.»
  04 CIENCIA: papers reales, imágenes de investigación y gráficos científicos que se superponen hasta formar TINNITUS · «TINNITUS.»
  05 CIERRE: las conexiones neuronales se transforman en una onda sonora minimalista, aparece el logo · «The science of sound. Mentra Labs.»
  Sonido: silencio → pitido sutil y breve → paisaje sonoro (música). Master 1080×1920, subtítulos integrados, zonas seguras.

Correcciones de Leandro (08-10, sobre v2) — los SUBTÍTULOS NO se tocan:
  · títulos con DOS tipografías combinables (Red Hat Display 800 recta + Instrument Serif); todo serif → UNA palabra
    acentuada con color o con Red Hat en MAYÚSCULAS; cada renglón entra con su tiempo y desde otra dirección.
  · escena 04: cards EN ESPAÑOL, unas blancas y otras negras, cada una con otra entrada; TINNITUS con otro estilo y
    relacionado visualmente (relleno con el espectrograma real de la voz + forma de onda + etimología).

Uso:
  .venv-voz/Scripts/python.exe scripts/sonido_que_no_existe/armar_video.py <vo.mp3> <salida.mp4> [--portada <png>]
"""
import argparse
import math
import random
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import armar_muestra as A
import lamina_tipografia as L
import muestras_titulos as M

W, H, FPS, XF = A.W, A.H, A.FPS, A.XF
D = 1.2          # la VO entra acá (antes: silencio y el pitido en 0,5 s)
T_PITIDO = 0.5
TOTAL = 39.0      # 09-10: la endcard dura más (era 37,5)
T_LOGO_REL = 5.65  # el logo entra 0,15 s antes de que termine la VO (35,7 s); antes pisaba 0,3 s
T_ENDCARD = 29.9 + T_LOGO_REL
LOGO = A.DL / "LOGO MENTRA.png"
NEGRO_TXT = (14, 18, 26)

# segmentos de video: (fuente, desde_s, largo, velocidad, grade, zoom_final)
SEG = [
    (A.STOCK / "e01b" / "pexels_8862328.mp4", 20.0, 5.3, 0.8, A.FRIO + ",eq=brightness=-0.05", 1.0),        # 01  0–5,3
    (A.BANCO / "oido/circulacion/r35-OID6_oido-a-oscuras.mp4", 0.0, 4.0, 0.9, "", 1.22),                  # 02  zoom al oído
    (A.STOCK / "e03a" / "pexels_16629709.mp4", 1.0, 3.0, 0.6, "", 1.0),                                   # 02  ondas que se expanden
    (A.BANCO / "otros/varios/r65-ad1_nervio-pulso.mp4", 0.3, 3.0, 0.8, "", 1.0),                          # 03  oído → cerebro
    (A.BANCO / "oido/circulacion/r71-ad5_light-flowing-into-ear.mp4", 0.3, 5.8, 0.9, "", 1.0),            # 03  conexiones que se iluminan
    ("E04", 0.0, 8.8, 1.0, "", 1.0),                                                                      # 04  21,1–29,9
    ("E05", 0.0, 9.1, 1.0, "", 1.0),                                                                      # 05  29,9–39,0
]
FONDO_E04 = (A.STOCK / "e04b" / "pexels_26056271.mp4", 0.5, 0.8)

# subtítulos en tiempo de la VO (pausas REALES medidas con silencedetect −38 dB) — aprobados, NO se tocan
SUBS_VO = [
    (0.00, 2.93, "¿Y si te dijera que hay personas que nunca escuchan el silencio?"),
    (4.29, 6.00, "Aunque no haya ningún ruido alrededor,"),
    (6.60, 10.68, "pueden percibir un zumbido, un pitido o un sonido constante."),
    (11.36, 14.79, "Y lo más interesante es que no se trata solamente del oído."),
    (15.53, 19.38, "El cerebro también participa en cómo percibimos ese sonido."),
    (20.15, 21.78, "Se llama tinnitus."),
    (22.50, 25.40, "Y hace décadas que científicos de todo el mundo"),
    (25.80, 28.26, "investigan cómo entenderlo y abordarlo."),
    (29.29, 30.83, "Porque entender lo que escuchamos"),
    (31.39, 34.50, "es el primer paso para explorar nuevas posibilidades."),
]

# Títulos: «rh» = Red Hat Display 800 (recta) · «serif» = Instrument Serif (la de _HOJA.jpg) · «RH» = Red Hat en
# MAYÚSCULAS como acento. Texto todo serif → UNA palabra acentuada con color o con «RH».
# (desde, hasta, [renglón: ([(texto, color, fuente)], dirección, retardo)])
# (09-10, Leandro sobre v4) B = Crimson Pro Italic 400 (reemplaza a Instrument Serif) · 2.º renglón de la 02 palabra por
# palabra y el título NO sigue sobre el 3.er plano (anillos, desde 9,3 s) · «Tu cerebro también escucha» +25 % ·
# «The science of sound» flota muy sutil mientras está. Una parte con 5 campos (texto, color, fuente, dirección, retardo)
# entra sola, en su lugar del renglón. Cuarto campo del título opcional = {"escala": x, "flota": True}.
TITULOS = [
    (1.6, 5.1, [([("¿Y si el silencio", None, "rh")], "izq", 0.0),
                ([("no existiera?", None, "serif")], "abajo", 0.45)]),
    (6.0, 9.05, [([("Un sonido", None, "serif")], "arriba", 0.0),
                 ([("sin ", None, "serif", "der", 0.45), ("fuente ", None, "serif", "der", 0.75),
                   ("EXTERNA.", L.ROJO, "RH", "abajo", 1.1)], "der", 0.45)]),
    (16.5, 20.9, [([("Tu ", None, "serif"), ("cerebro", L.DORADO, "serif")], "der", 0.0),
                  ([("también escucha.", None, "serif")], "izq", 0.4)], {"escala": 1.25}),
    (30.6, 39.0, [([("The science", None, "rh")], "arriba", 0.0),
                  ([("of sound.", L.CIAN, "serif")], "abajo", 0.5)], {"push": True}),
]
SERIF_B = L.F / "CrimsonPro" / "CrimsonPro-Italic[wght].ttf"
# 09-10 (Leandro, después de ver la v6): «devolvé la tipografía B anterior» → B vuelve a Instrument Serif (118 px).
# Crimson Pro queda probada y DESCARTADA para esta pieza (SERIF_B se conserva sólo como referencia).
TAM = {"rh": 92, "RH": 84, "serif": 118, "serifN": 118, "serifR": 118}
# 09-10 (Leandro): las curvas se VARÍAN por escena según el tempo del plano (con --curvas). n.º de título → (curva, s)
CURVAS_ESCENA = {0: ("expo", 0.9),    # 01 silueta quieta, plano de 5 s → expo larga y calma
                 1: ("quint", 0.5),   # 02 zoom al oído, 4 s, 3 palabras repartidas → quint corta
                 2: ("expo", 0.8),    # 03 conexiones que se encienden de a poco → expo
                 3: ("expo", 1.2)}    # 05 cierre largo con push-in → la entrada más lenta del video
# «serifN» = Instrument Serif ENGROSADA (la familia no trae Bold: trazo del mismo color, 2,5 % del cuerpo) — 09-10, «sound»
TRAZO_N = 0.025
HUESO = (238, 231, 216)                    # blanco hueso para «TINNITUS.»
DESPLAZ = {"izq": (-160, 0), "der": (160, 0), "arriba": (0, -110), "abajo": (0, 110)}
T_ENTRADA = 0.65
BASE1, INTERLINEA = 400, 120   # línea de base del 1.er renglón y separación

# Papers REALES (PubMed, `_PAPERS-REALES.md`), título traducido al español; revista, año y autores tal cual.
PAPERS_ES = [
    ("TRENDS IN NEUROSCIENCES · 2004", "La neurociencia del tinnitus", "Eggermont JJ, Roberts LE"),
    ("J SPEECH LANG HEAR RES · 2005", "Revisión general del tinnitus: prevalencia, mecanismos, efectos y manejo", "Henry JA, Dennis KC, Schechter MA"),
    ("THE JOURNAL OF NEUROSCIENCE · 2010", "Oídos que suenan: la neurociencia del tinnitus", "Roberts LE, Eggermont JJ, Caspary DM et al."),
    ("THE LANCET · 2013", "Tinnitus", "Baguley D, McFerran D, Hall D"),
    ("THE LANCET NEUROLOGY · 2013", "Tinnitus: causas y manejo clínico", "Langguth B, Kreuzer PM, Kleinjung T et al."),
    ("NEUROSCI BIOBEHAV REV · 2014", "Un modelo integrador de la percepción auditiva fantasma", "De Ridder D, Vanneste S, Weisz N et al."),
    ("NATURE REVIEWS NEUROLOGY · 2016", "Plasticidad maladaptativa en el tinnitus", "Shore SE, Roberts LE, Langguth B"),
]


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def con_alfa(im, f):
    if f >= 0.999:
        return im
    im = im.copy()
    im.putalpha(im.getchannel("A").point(lambda v: int(v * f)))
    return im


def encoder(ruta, dur):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
                             "-i", "-", "-t", f"{dur:.3f}", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(ruta)],
                            stdin=subprocess.PIPE)


def fuente(clave, size=None):
    size = size or TAM[clave]
    # 09-10 (Leandro): B = Instrument Serif ITALIC (la cursiva real) · alternativa de B = Instrument Serif Regular («serifR»)
    if clave in ("serif", "serifN"):
        return ImageFont.truetype(str(L.SERIF_IT), size)
    if clave == "serifR":
        return ImageFont.truetype(str(L.SERIF), size)
    return M.cargar(A.RH[0], size, 800)


# ---------------- títulos: un PNG por renglón (con sombra), para animar cada renglón aparte ----------------
def png_renglon(partes, base_y, ruta, escala=1.0, solo=None):
    """Dibuja el renglón entero en su lugar; con `solo=i` dibuja sólo la parte i (en la misma posición)."""
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    for _ in range(2):                                             # si no entra en el ancho útil, achica todo
        piezas = []
        for txt, col, cl, *_x in partes:
            f = fuente(cl, int(TAM[cl] * escala))
            sw = max(1, round(TRAZO_N * f.size)) if cl == "serifN" else 0
            tr = -0.015 * f.size if cl in ("rh", "RH") else (sw * 0.8 if sw else 0.0)
            ancho = sum(f.getlength(c) for c in txt) + tr * max(0, len(txt) - 1)
            piezas.append((txt, col, f, tr, ancho, sw))
        total = sum(p[4] for p in piezas)
        if total <= W - 2 * 70:
            break
        escala *= (W - 2 * 70) / total
    x = (W - total) / 2
    for i, (txt, col, f, tr, ancho, sw) in enumerate(piezas):
        if solo is None or solo == i:
            xx = x
            for c in txt:
                rgba = (col or L.BLANCO) + (255,)
                d.text((xx, base_y), c, font=f, fill=rgba, anchor="ls", stroke_width=sw, stroke_fill=rgba)
                xx += f.getlength(c) + tr
        x += ancho
    A.con_sombra(capa).save(ruta)


# ---------------- escena 04: cards en español (blancas/negras, entradas distintas) → TINNITUS ----------------
def tarjeta_paper(meta, titulo, autores, blanca):
    cw, pad = 660, 32
    fm = ImageFont.truetype(str(L.MONO), 20)
    ft = ImageFont.truetype(str(L.SERIF_IT), 46) if blanca else M.cargar(A.RH[0], 36, 700)
    lh = 50 if blanca else 44
    fa = ImageFont.truetype(str(L.POP_R), 20)
    ren, act = [], ""
    for p in titulo.split():
        if ft.getlength((act + " " + p).strip()) > cw - 2 * pad:
            ren.append(act)
            act = p
        else:
            act = (act + " " + p).strip()
    ren.append(act)
    ch = pad + 32 + len(ren) * lh + 14 + 26 + pad
    c = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    if blanca:
        d.rounded_rectangle([0, 0, cw - 1, ch - 1], radius=16, fill=(242, 244, 247, 248))
        cm, ct, ca = (10, 92, 140, 255), NEGRO_TXT + (255,), (60, 66, 78, 255)
    else:
        d.rounded_rectangle([0, 0, cw - 1, ch - 1], radius=16, fill=(10, 14, 22, 240), outline=(67, 182, 225, 90), width=2)
        cm, ct, ca = (67, 182, 225, 240), L.BLANCO + (255,), (232, 237, 245, 170)
    d.text((pad, pad), meta, font=fm, fill=cm)
    for k, r in enumerate(ren):
        d.text((pad, pad + 32 + k * lh), r, font=ft, fill=ct)
    d.text((pad, pad + 32 + len(ren) * lh + 12), autores, font=fa, fill=ca)
    return c


def audio_np(ruta, sr=16000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32), sr


def espectrograma(y, sr, n=512, hop=160):
    win = np.hanning(n)
    fr = [np.abs(np.fft.rfft(y[i:i + n] * win)) for i in range(0, len(y) - n, hop)]
    S = 20 * np.log10(np.array(fr).T + 1e-6)
    return np.clip((S - S.max() + 70) / 70, 0, 1)[::-1]          # 0..1, graves abajo


def tarjeta_grafico(kind, vo, blanca):
    """Gráfico REAL de la propia VO («Se llama tinnitus»): espectrograma o forma de onda."""
    y, sr = audio_np(vo)
    seg = y[int(20.1 * sr):int(21.9 * sr)]
    cw, chh, pad = 600, 280, 28
    c = Image.new("RGBA", (cw, chh + 2 * pad + 34), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    fondo = (242, 244, 247, 248) if blanca else (8, 13, 22, 238)
    d.rounded_rectangle([0, 0, c.width - 1, c.height - 1], radius=16, fill=fondo,
                        outline=None if blanca else (67, 182, 225, 90), width=2)
    fm = ImageFont.truetype(str(L.MONO), 19)
    cm = (10, 92, 140, 255) if blanca else (67, 182, 225, 235)
    gw = cw - 2 * pad
    if kind == "espectro":
        d.text((pad, pad), "ESPECTROGRAMA DE LA VOZ · 0–8 kHz", font=fm, fill=cm)
        S = espectrograma(seg, sr, hop=128)
        img = np.zeros(S.shape + (4,), dtype=np.uint8)
        img[..., 0] = (10 + 57 * S).astype(np.uint8)
        img[..., 1] = (40 + 142 * S).astype(np.uint8)
        img[..., 2] = (80 + 145 * S).astype(np.uint8)
        img[..., 3] = (255 * S ** 0.8).astype(np.uint8)
        c.alpha_composite(Image.fromarray(img, "RGBA").resize((gw, chh), Image.BICUBIC), (pad, pad + 34))
    else:
        d.text((pad, pad), "FORMA DE ONDA · «SE LLAMA TINNITUS»", font=fm, fill=cm)
        env = np.abs(seg)
        cy = pad + 34 + chh // 2
        col = (10, 92, 140, 255) if blanca else (67, 182, 225, 220)
        for i, b in enumerate(np.array_split(env, gw // 4)):
            a = float(b.max()) / (env.max() + 1e-9) * (chh / 2 - 8)
            d.line([(pad + i * 4, cy - a), (pad + i * 4, cy + a)], fill=col, width=2)
    return c


def entrada(tipo, a, im, x, y):
    """Devuelve (imagen, x, y) en la entrada `a` 0..1 (ease-out): cada card entra distinto."""
    k = 1 - a
    if tipo == "izq":
        return im, x - 380 * k, y
    if tipo == "der":
        return im, x + 380 * k, y
    if tipo == "arriba":
        return im, x, y - 300 * k
    if tipo == "abajo":
        return im, x, y + 300 * k
    if tipo == "escala":
        e = 0.55 + 0.45 * a
        im2 = im.resize((max(1, int(im.width * e)), max(1, int(im.height * e))), Image.BILINEAR)
        return im2, x + (im.width - im2.width) / 2, y + (im.height - im2.height) / 2
    if tipo == "giro":
        im2 = im.rotate(18 * k, expand=True, resample=Image.BICUBIC)
        return im2, x + (im.width - im2.width) / 2, y + (im.height - im2.height) / 2
    return im, x, y


def palabra_tinnitus(vo):
    """«TINNITUS.» relleno con el espectrograma REAL de toda la VO (se desplaza como si sonara) + máscara + brillo."""
    f = M.cargar(A.RH[0], 200, 800)
    txt = "TINNITUS."
    tr = -0.01 * 200
    while sum(f.getlength(c) for c in txt) + tr * 8 > W - 2 * 80:
        f = M.cargar(A.RH[0], f.size - 6, 800)
        tr = -0.01 * f.size
    ancho = int(sum(f.getlength(c) for c in txt) + tr * 8)
    mask = Image.new("L", (W, H), 0)
    dm = ImageDraw.Draw(mask)
    x, base = (W - ancho) / 2, 960
    for c in txt:
        dm.text((x, base), c, font=f, fill=255, anchor="ls")
        x += f.getlength(c) + tr
    bb = mask.getbbox()
    y, sr = audio_np(vo)
    S = espectrograma(y, sr)
    # 09-10 (Leandro): «TINNITUS» en BLANCO HUESO, liso (antes: relleno con el espectrograma de la voz)
    tex = Image.new("RGB", (S.shape[1] * 3, bb[3] - bb[1]), HUESO)
    return mask, bb, tex, (W - ancho) / 2, ancho


def render_e04(ruta, dur, vo):
    datos = [(PAPERS_ES[0], True), (PAPERS_ES[2], False), ("espectro", False), (PAPERS_ES[3], True), (PAPERS_ES[1], False),
             ("onda", True), (PAPERS_ES[4], False), (PAPERS_ES[5], True), (PAPERS_ES[6], False)]
    cards = []
    for dt, blanca in datos:
        cards.append(tarjeta_grafico(dt, vo, blanca) if isinstance(dt, str) else tarjeta_paper(*dt, blanca))
    pos = [(60, 320), (360, 450), (80, 610), (380, 760), (50, 900), (420, 1010), (130, 500), (330, 860), (200, 680)]
    ang = [-5, 4, -3, 5, -4, 3, -2, 2, -1]
    tipos = ["izq", "arriba", "der", "escala", "abajo", "giro", "der", "izq", "escala"]
    elems = [(c.rotate(a, expand=True, resample=Image.BICUBIC), p) for c, p, a in zip(cards, pos, ang)]
    t_in = [0.35 + 0.6 * i for i in range(len(elems))]           # aparecen con «Se llama tinnitus…»
    T_CONV, T_CONV_FIN = 5.8, 6.7                                  # convergen al centro y forman la palabra
    mask, bb, tex, x_txt, ancho_txt = palabra_tinnitus(vo)
    glow_base = mask.filter(ImageFilter.GaussianBlur(26))
    borde = Image.fromarray(np.clip(np.array(mask, dtype=np.int16) - np.array(mask.filter(ImageFilter.MinFilter(5)), dtype=np.int16), 0, 255).astype(np.uint8))
    y_vo, sr = audio_np(vo)
    env = np.abs(y_vo)
    fm = ImageFont.truetype(str(L.MONO), 26)
    etimo = "DEL LATÍN «TINNIRE»: TINTINEAR"
    src, desde, vel = FONDO_E04
    n = int((dur + XF) * FPS)
    lector = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(desde), "-i", str(src), "-an", "-vf",
                               f"setpts=PTS/{vel},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},eq=brightness=-0.07",
                               "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE)
    enc = encoder(ruta, dur + XF)
    cx, cy = W / 2, (bb[1] + bb[3]) / 2
    ultimo = None
    for fno in range(n):
        t = fno / FPS
        buf = lector.stdout.read(W * H * 4)
        if len(buf) == W * H * 4:
            ultimo = buf
        fr = Image.frombytes("RGBA", (W, H), ultimo)
        capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        m = ease((t - T_CONV) / (T_CONV_FIN - T_CONV))
        for (im, (x, y)), ti, tipo in zip(elems, t_in, tipos):
            a = ease_out((t - ti) / 0.55)
            if a <= 0:
                continue
            im2, px, py = entrada(tipo, a, im, x, y)
            esc = 1 - 0.8 * m
            if esc < 0.999:
                w2, h2 = max(1, int(im2.width * esc)), max(1, int(im2.height * esc))
                im2 = im2.resize((w2, h2), Image.BILINEAR)
            px = px + (cx - im2.width / 2 - px) * m
            py = py + (cy - im2.height / 2 - py) * m
            capa.alpha_composite(con_alfa(im2, min(1.0, a * 1.6) * (1 - m)), (int(px), int(py)))
        # la palabra se revela de izquierda a derecha cuando las cards llegan al centro
        rv = ease((t - 6.2) / 0.8)
        if rv > 0:
            corte = int(x_txt - 20 + (ancho_txt + 40) * rv)
            mk = mask.crop((0, 0, corte, H))
            m_rev = Image.new("L", (W, H), 0)
            m_rev.paste(mk, (0, 0))
            off = int((t - 6.2) * 140) % max(1, tex.width - W)
            relleno = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            relleno.paste(tex.crop((off, 0, off + W, tex.height)).convert("RGBA"), (0, bb[1]))
            relleno.putalpha(m_rev)
            gl = Image.new("RGBA", (W, H), HUESO + (0,))
            gl.putalpha(glow_base.point(lambda v: int(v * 0.45 * rv)))
            capa.alpha_composite(gl)
            capa.alpha_composite(relleno)
            b_rev = Image.new("L", (W, H), 0)
            b_rev.paste(borde.crop((0, 0, corte, H)), (0, 0))
            contorno = Image.new("RGBA", (W, H), L.BLANCO + (0,))
            contorno.putalpha(b_rev.point(lambda v: int(v * 0.9)))
            capa.alpha_composite(contorno)
            # forma de onda REAL de la VO debajo de la palabra, avanzando con la voz
            de = ImageDraw.Draw(capa)
            y0 = bb[3] + 60
            t_vo = 21.1 - D + t                                     # segundo de la VO que suena ahora
            ini = int(max(0, (t_vo - 2.5)) * sr)
            ventana = env[ini:ini + int(5 * sr)]
            if len(ventana) > 10:
                for i, b in enumerate(np.array_split(ventana, 150)):
                    amp = float(b.max()) / (env.max() + 1e-9) * 46
                    xx = x_txt + i * ancho_txt / 150
                    de.line([(xx, y0 - amp), (xx, y0 + amp)], fill=L.CIAN + (int(200 * rv),), width=3)
            # etimología arriba (dato real: tinnitus, del latín «tinnire», tintinear)
            fe = ease((t - 6.9) / 0.5)
            if fe > 0:
                wtxt = sum(fm.getlength(c) for c in etimo) + 3 * (len(etimo) - 1)
                L.escribir(de, ((W - wtxt) / 2, bb[1] - 90 + 20 * (1 - fe)), etimo, fm, L.BLANCO, 3, alpha=int(210 * fe))
        out = Image.alpha_composite(fr, capa)
        # 09-10 (Leandro): el plano de TINNITUS también con slow push-in — desde que se revela, crece 8 % hasta el corte
        s = 1 + 0.08 * min(1.0, max(0.0, (t - 6.2) / (dur + XF - 6.2)))
        if s > 1.0005:
            w2, h2 = int(W * s), int(H * s)
            cy0 = int((cy / H) * (h2 - H))                          # centrado en la palabra, no en el cuadro
            out = out.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, cy0, (w2 - W) // 2 + W, cy0 + H))
        enc.stdin.write(out.tobytes())
    enc.stdin.close()
    enc.wait()
    lector.kill()


# ---------------- escena 05: conexiones neuronales → onda minimalista → logo ----------------
def logo_blanco(ancho):
    im = Image.open(LOGO).convert("RGBA")
    im = im.crop(im.getbbox())
    a = np.array(im).astype(np.int32)
    lum = a[..., :3].mean(axis=2)
    oscuro = (lum < 90) & (a[..., 3] > 0)
    a[oscuro, 0:3] = 236                       # «MENTRA» negro → blanco (sobre fondo negro); el dorado queda
    im = Image.fromarray(a.astype(np.uint8), "RGBA")
    return im.resize((ancho, int(im.height * ancho / im.width)), Image.LANCZOS)


def render_e05(ruta, dur):
    rnd = random.Random(11)
    N = 46
    ini = [(rnd.uniform(160, 920), rnd.uniform(560, 1360)) for _ in range(N)]
    pares = [(i, j) for i in range(N) for j in range(i + 1, N) if math.dist(ini[i], ini[j]) < 230]
    xs_t = [(j + 0.5) / N for j in range(N)]
    orden = sorted(range(N), key=lambda i: ini[i][0])            # el nodo más a la izquierda va al inicio de la onda
    destino_x = {i: xs_t[k] for k, i in enumerate(orden)}
    logo = logo_blanco(640)   # 09-10: un poco más grande (era 520)
    LY = 1020
    ondas = A.onda_frames(int(dur * FPS) + 2, W, H, 260, 18, False, 0.35)
    enc = encoder(ruta, dur)
    for f in range(int(dur * FPS)):
        t = f / FPS
        onda = next(ondas)
        m = ease((t - 1.3) / 1.9)                                # red → onda (1,3–3,2 s)
        fase = t * 0.35 * 2 * math.pi + 9 * 0.35
        fr = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        red = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(red)
        pts = []
        for i, (x0, y0) in enumerate(ini):
            xd = destino_x[i]
            env = math.sin(math.pi * xd) ** 1.4
            yd = H / 2 + 260 * env * (0.65 * math.sin(2 * math.pi * 1.6 * xd + fase) + 0.35 * math.sin(2 * math.pi * 3.1 * xd - fase * 0.7))
            x0 += 14 * math.sin(t * 0.7 + i)
            y0 += 14 * math.cos(t * 0.6 + i * 1.3)
            pts.append((x0 + (xd * W - x0) * m, y0 + (yd - y0) * m))
        al = int(150 * (1 - m) * ease(t / 0.6))
        for i, j in pares:
            d.line([pts[i], pts[j]], fill=(193, 145, 76, al), width=2)
        for k, (x, y) in enumerate(pts):
            col = tuple(int(a + (b - a) * m) for a, b in zip((214, 168, 96), (67, 182, 225)))
            r = 6
            d.ellipse([x - r, y - r, x + r, y + r], fill=col + (int(255 * (1 - 0.6 * ease((t - 3.0) / 0.8)) * ease(t / 0.6)),))
        glow = red.filter(ImageFilter.GaussianBlur(10))
        fr.alpha_composite(glow)
        fr.alpha_composite(red)
        fo = ease((t - 2.4) / 1.2) * (1 - 0.8 * ease((t - T_LOGO_REL) / 1.2))   # la onda pierde opacidad con la endcard
        if fo > 0:
            fr.alpha_composite(con_alfa(onda, fo))
        # 09-10 (Leandro): desde que aparece la onda azul, slow push-in — crece 12 % parejo hasta el final (el logo no)
        s = 1 + 0.12 * min(1.0, max(0.0, (t - 2.4) / (dur - 2.4)))
        if s > 1.0005:
            w2, h2 = int(W * s), int(H * s)
            fr = fr.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))
        fl = ease((t - T_LOGO_REL) / 0.8) * (1 - ease((t - (dur - 0.5)) / 0.5))
        if fl > 0:
            fr.alpha_composite(con_alfa(logo, fl), ((W - logo.width) // 2, LY - logo.height // 2))
        enc.stdin.write(fr.tobytes())
    enc.stdin.close()
    enc.wait()


# ---------------- sonido: tinnitus que pasa (0:09–0:12) y efectos sutiles (copia con --sfx) ----------------
SFX = A.DL / "SONIDO-QUE-NO-EXISTE" / "sfx"       # Mixkit (gratis, sin atribución)
PITIDO_TINNITUS = Path(__file__).resolve().parents[2] / "SONIDOS" / "pitido-tinnitus-2s-norm.wav"   # 8 kHz
T_TINNITUS, DUR_TINNITUS = 9.2, 2.8               # sobre los anillos, con «un pitido o un sonido constante»


def render_tinnitus_pasa(ruta, sr=48000):
    """El pitido (8 kHz) cruza de izquierda a derecha: sube, pasa y se va. Pico −27 dBFS (sin agudos intensos)."""
    y, _ = audio_np(PITIDO_TINNITUS, sr)
    xf = int(0.3 * sr)
    rampa = np.linspace(0, 1, xf)
    doble = np.concatenate([y[:-xf], y[-xf:] * (1 - rampa) + y[:xf] * rampa, y[xf:]])   # 2 muestras empalmadas
    n = int(DUR_TINNITUS * sr)
    s = doble[:n] / (np.abs(doble[:n]).max() + 1e-9)
    t = np.arange(n) / n
    env = np.sin(np.pi * t) ** 2                                   # sube, pasa, se va
    pan = np.pi / 2 * t                                            # izquierda → derecha
    est = np.stack([s * env * np.cos(pan), s * env * np.sin(pan)], axis=1) * 10 ** (-27 / 20) * 1.41
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "2", "-i", "-", str(ruta)],
                   input=est.astype(np.float32).tobytes(), check=True)


def eventos_sfx():
    """(archivo, segundo del video, pico dBFS). Sutiles: siempre por debajo de la voz."""
    ev = []
    aire = ["aire-corto-1461.mp3", "aire-sweep-168.mp3"]
    k = 0
    for tit in TITULOS:                                            # cada renglón entra con un aire suave
        t0, renglones = tit[0], tit[2]
        for _, _, ret in renglones:
            ev.append((SFX / aire[k % 2], t0 + ret - 0.15, -26))
            k += 1
    for t in (5.3, 12.3, 21.1, 29.9):                              # cambios de escena
        ev.append((SFX / "aire-woosh-1489.mp3", t - 0.7, -25))
    papeles = ["papel-slide-1530.mp3", "papel-pagina-1104.mp3", "papel-rapido-2380.mp3", "papel-hojas-2386.mp3",
               "papel-pagina-grande-1105.mp3", "papel-scroll-2383.mp3"]
    # niveles medidos 08-10: a −24 de pico los papeles quedaban 25-40 dB RMS bajo la voz (inaudibles) → −16
    for i in range(9):                                             # escena 04: cada card entra con su papel
        ev.append((SFX / papeles[i % len(papeles)], 21.1 + 0.35 + 0.6 * i - 0.05, -16))
    ev.append((SFX / "aire-cine-1468.mp3", 21.1 + 5.8, -21))       # las cards convergen
    ev.append((SFX / "tech-sweep-2634.mp3", 21.1 + 6.15, -21))     # se revela TINNITUS
    ev.append((SFX / "tech-hum-2133.mp3", 29.9 + 0.2, -27))        # la red neuronal se vuelve onda
    ev.append((SFX / "tech-afirm-3116.mp3", T_ENDCARD - 0.05, -20))  # aparece el logo
    return ev


def pico_db(ruta):
    y, _ = audio_np(ruta, 48000)
    return 20 * math.log10(float(np.abs(y).max()) + 1e-9)


def portada(ruta, frame_fondo):
    base = Image.open(frame_fondo).convert("RGBA")
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    M.titulo(ImageDraw.Draw(capa), [[("EL SONIDO", None)], [("QUE NO", None)], [("EXISTE.", None)]], *A.RH, 150, y=330)
    lg = logo_blanco(300)
    capa.alpha_composite(lg, ((W - lg.width) // 2, 1440))
    Image.alpha_composite(base, A.con_sombra(capa, 18, 1.4)).convert("RGB").save(ruta)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vo")
    ap.add_argument("salida")
    ap.add_argument("--portada")
    ap.add_argument("--tinnitus", action="store_true", help="el pitido de tinnitus pasa sobre los anillos (0:09–0:12)")
    ap.add_argument("--sfx", action="store_true", help="efectos sutiles: papel en las cards, aire en títulos y cortes, tech")
    ap.add_argument("--curvas", action="store_true", help="curvas de entrada VARIADAS por escena (CURVAS_ESCENA)")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        segs = []
        for i, (src, desde, largo, vel, grade, zoom) in enumerate(SEG):
            dur = largo + (XF if i < len(SEG) - 1 else 0)
            out = tmp / f"s{i}.mp4"
            if src == "E04":
                render_e04(out, largo, a.vo)
            elif src == "E05":
                render_e05(out, dur)
            else:
                vf = f"setpts=PTS/{vel},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
                if zoom != 1.0:   # zoom progresivo hacia el oído
                    vf += (f",scale=w='trunc({W}*(1+{zoom - 1}*t/{dur})/2)*2':h='trunc({H}*(1+{zoom - 1}*t/{dur})/2)*2':eval=frame"
                           f",crop={W}:{H}")
                vf += (f",{grade}" if grade else "") + f",trim=duration={dur},setpts=PTS-STARTPTS,format=yuv420p"
                A.ff("-ss", desde, "-i", src, "-an", "-vf", vf, "-c:v", "libx264", "-crf", "18", out)
            segs.append((out, largo))
        args, fc, prev, t = [], [], "0:v", 0.0
        for p, _ in segs:
            args += ["-i", p]
        for i in range(1, len(segs)):
            t += segs[i - 1][1]
            fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={t - XF / 2:.3f}[x{i}]")
            prev = f"x{i}"
        fc.append(f"[{prev}]tpad=stop_mode=clone:stop_duration=1[xb]")
        base = tmp / "base.mp4"
        A.ff(*args, "-filter_complex", ";".join(fc), "-map", "[xb]", "-t", TOTAL, "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", base)

        # capas: (png, desde, hasta, fundido, dx, dy) — dx/dy = desplazamiento inicial de la entrada (0 = sólo fundido)
        grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dg = ImageDraw.Draw(grad)
        for y in range(1150, H):
            dg.line([(0, y), (W, y)], fill=(0, 0, 0, int(170 * min(1, (y - 1150) / 300))))
        pg = tmp / "grad.png"
        grad.save(pg)
        capas = [(pg, 0.0, TOTAL, 0.01, 0, 0, None, None)]     # (png, desde, hasta, fundido, dx, dy, push, n.º de título)
        for k, tit in enumerate(TITULOS):
            t0, t1, renglones = tit[:3]
            opc = tit[3] if len(tit) > 3 else {}
            esc = opc.get("escala", 1.0)
            for r, (partes, direc, ret) in enumerate(renglones):
                base_y = BASE1 + int(r * INTERLINEA * esc) + int((esc - 1) * 60)
                fase = t0 if opc.get("push") else None             # push-in: inicio del bloque (escala común)
                if any(len(pt) == 5 for pt in partes):              # palabra por palabra, cada una a su tempo
                    # 09-10 (Leandro, regla también a futuro): las palabras se REPARTEN en lo que dura su plano —
                    # la 1.ª con el renglón, la última deja 1,1 s de lectura antes del final del título
                    n_p = len(partes)
                    # 09-10: + 0,8 s adicional de lectura (Leandro) → la última palabra queda ≥ 1,9 s antes de salir
                    fin = max(ret + 0.3 * (n_p - 1), (t1 - t0) - 1.9)
                    for j, pt in enumerate(partes):
                        p = tmp / f"t{k}_{r}_{j}.png"
                        png_renglon(partes, base_y, p, esc, solo=j)
                        d_j = pt[3] if len(pt) == 5 else direc
                        r_j = ret + (fin - ret) * j / max(1, n_p - 1)
                        capas.append((p, round(t0 + r_j, 2), t1, 0.4, *DESPLAZ[d_j], fase, k))
                else:
                    p = tmp / f"t{k}_{r}.png"
                    png_renglon(partes, base_y, p, esc)
                    capas.append((p, round(t0 + ret, 2), t1, 0.45, *DESPLAZ[direc], fase, k))
        for k, (s0, s1, txt) in enumerate(SUBS_VO):
            p = tmp / f"u{k}.png"
            A.png_sub(txt, p)
            sig = SUBS_VO[k + 1][0] + D - 0.05 if k + 1 < len(SUBS_VO) else TOTAL
            capas.append((p, round(s0 + D - 0.08, 2), round(min(s1 + D + 0.3, sig), 2), 0.15, 0, 0, None, None))
        ondita = tmp / "ondita.mov"
        A.render_ondita(ondita, 5.0)
        args = ["-i", base]
        fc, prev = [], "0:v"
        for k, (p, t0, t1, fd, dx, dy, fase, kt) in enumerate(capas):
            args += ["-loop", "1", "-t", f"{t1 + 0.1:.2f}", "-i", p]
            curva, t_ent = "cubica", T_ENTRADA
            if a.curvas and kt is not None:                          # curva por escena (§ 14.bis del PROCESO)
                curva, t_ent = CURVAS_ESCENA[kt]
                fd = 0.3                                             # opacidad más rápida que el movimiento
            esc_f = ""
            if fase is not None:   # 09-10 (Leandro): push-in MUY lento — el bloque crece 7 % de forma continua hasta el final
                S = f"(1+0.07*clip((t-{fase})/{t1 - fase:.2f},0,1))"
                esc_f = f",scale=w='trunc(iw*{S}/2)*2':h='trunc(ih*{S}/2)*2':eval=frame"
            # título del cierre: con la endcard PIERDE opacidad de a poco (≈25 % al final), no desaparece de golpe
            salida = (f"fade=t=out:st={T_ENDCARD:.2f}:d={TOTAL - T_ENDCARD + 1.2:.2f}:alpha=1" if fase is not None
                      else f"fade=t=out:st={t1 - fd:.2f}:d={fd}:alpha=1")
            fc.append(f"[{k + 1}:v]format=rgba{esc_f},fade=t=in:st={t0}:d={fd}:alpha=1,{salida}[c{k}]")
            pp = f"clip((t-{t0})/{t_ent},0,1)"                      # lo que FALTA recorrer, según la curva
            mov = {"cubica": f"pow(1-{pp},3)", "quint": f"pow(1-{pp},5)", "expo": f"pow(2,-10*{pp})"}[curva]
            x = f"{dx}*{mov}" if dx else "0"
            y = f"{dy}*{mov}" if dy else "0"
            if fase is not None:   # escala alrededor del centro del título (x 540, y ≈ entre los dos renglones)
                x = f"{x}+{W / 2}*(1-{S})"
                y = f"{y}+{BASE1 + 20}*(1-{S})"
            fc.append(f"[{prev}][c{k}]overlay=x='{x}':y='{y}':enable='between(t,{t0},{t1})'[o{k}]")
            prev = f"o{k}"
        n = len(capas) + 1
        args += ["-itsoffset", str(T_PITIDO), "-i", ondita]
        fc.append(f"[{n}:v]format=rgba,fade=t=in:st={T_PITIDO}:d=0.6:alpha=1,fade=t=out:st=4.6:d=0.7:alpha=1[ow]")
        fc.append(f"[{prev}][ow]overlay=600:620:enable='between(t,{T_PITIDO},5.3)',fade=t=out:st={TOTAL - 0.5}:d=0.5[v]")
        video = tmp / "video.mp4"
        A.ff(*args, "-filter_complex", ";".join(fc), "-map", "[v]", "-t", TOTAL, "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", video)

        # audio: silencio → pitido → VO (protagonista, −16 LUFS) + música de fondo (−31 LUFS) que crece al cierre
        bip = tmp / "bip.wav"
        A.pitido(bip)
        ms = int(D * 1000)
        extra = []                                                  # (archivo, segundo, ganancia dB)
        if a.tinnitus:
            tw = tmp / "tinnitus.wav"
            render_tinnitus_pasa(tw)
            extra.append((tw, T_TINNITUS, 0.0))
        if a.sfx:
            for f, t, pico in eventos_sfx():
                extra.append((f, t, pico - pico_db(f)))
        args = ["-i", video, "-i", a.vo, "-i", A.MUSICA, "-i", bip]
        fc = [f"[1:a]loudnorm=I=-16:TP=-1.5,adelay={ms}|{ms}[vo]",
              f"[2:a]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-31:TP=-6,"
              f"volume='if(gt(t,{34.6 + D - 1.2}),1+min(1,(t-{34.6 + D - 1.2})/1.0)*1.5,1)':eval=frame,"
              f"afade=t=out:st={TOTAL - 1.6}:d=1.6[m]",
              f"[3:a]adelay={int(T_PITIDO * 1000)}|{int(T_PITIDO * 1000)}[b]"]
        etiquetas = ["[vo]", "[m]", "[b]"]
        for k, (f, t, g) in enumerate(extra):
            args += ["-i", f]
            d_ms = max(0, int(t * 1000))
            fc.append(f"[{4 + k}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g:.2f}dB,adelay={d_ms}|{d_ms}[e{k}]")
            etiquetas.append(f"[e{k}]")
        fc.append("".join(etiquetas) + f"amix=inputs={len(etiquetas)}:normalize=0,alimiter=limit=0.95[a]")
        A.ff(*args, "-filter_complex", ";".join(fc),
             "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", TOTAL, a.salida)
        if a.portada:
            fr = tmp / "fr.png"
            A.ff("-ss", "3.0", "-i", segs[0][0], "-frames:v", "1", fr)
            portada(a.portada, fr)
    print("ok", a.salida)


if __name__ == "__main__":
    main()
