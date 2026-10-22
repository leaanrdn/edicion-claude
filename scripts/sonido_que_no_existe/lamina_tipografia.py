"""Lámina de muestra de tipografía y color — «EL SONIDO QUE NO EXISTE» (Mentra, motion IA).

Pieza FUERA del sistema de ads (Leandro 08-10): todo sale del documento del cliente.
Toma las 5 imágenes del PDF, las lleva a 9:16 sobre negro y escribe encima título, subtítulo
y acentos con el sistema propuesto: Instrument Serif (títulos) · Poppins (TINNITUS, portada,
subtítulos) · IBM Plex Mono (rótulos de papers).

Uso:
  .venv-voz/Scripts/python.exe scripts/sonido_que_no_existe/lamina_tipografia.py <brief.pdf> <carpeta_salida>
"""
import io
import sys
from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
RAIZ = Path(__file__).resolve().parents[2]
F = RAIZ / "fonts"
SERIF = F / "InstrumentSerif" / "InstrumentSerif-Regular.ttf"
SERIF_IT = F / "InstrumentSerif" / "InstrumentSerif-Italic.ttf"
POP_B = F / "Poppins" / "Poppins-Bold.ttf"
POP_R = F / "Poppins" / "Poppins-Regular.ttf"
POP_M = F / "Poppins" / "Poppins-Medium.ttf"
MONO = F / "IBMPlexMono" / "IBMPlexMono-Regular.ttf"

BLANCO = (232, 237, 245)
ROJO = (198, 61, 89)
DORADO = (193, 145, 76)
CIAN = (67, 182, 225)

# Zonas (seguras IG/TikTok: arriba ≥ 220, abajo ≤ 1500)
TITULO_Y = 300
SUB_Y = 1400
MARGEN = 120

# escena: (índice de imagen en el PDF, título [(texto, color)], subtítulo, extra)
ESCENAS = [
    ("portada", 0, None, None, "portada"),
    ("01", 0, [("¿Y si el silencio", None), ("no existiera?", None)],
     "¿Y si te dijera que hay personas que nunca escuchan el silencio?", None),
    ("02", 1, [("Un sonido", None), ("sin fuente externa.", ROJO)],
     "Aunque no haya ningún ruido alrededor, pueden percibir un zumbido…", None),
    ("03", 2, [("Tu ", None), ("cerebro", DORADO), (" también escucha.", None)],
     "El cerebro también participa en cómo percibimos ese sonido.", None),
    ("04", 3, None, "Se llama tinnitus.", "tinnitus"),
    ("05", 4, [("The science of sound.", None)],
     "Porque entender lo que escuchamos es el primer paso…", "firma"),
]


def imagenes_del_pdf(pdf):
    d = fitz.open(pdf)
    out = []
    for p in d:
        for img in p.get_images(full=True):
            out.append(Image.open(io.BytesIO(d.extract_image(img[0])["image"])).convert("RGB"))
    return out


def fondo(im, foco_x=0.5):
    """Lleva la imagen a 9:16: escala para cubrir ~60 % del alto, la centra y funde arriba/abajo a negro."""
    lienzo = Image.new("RGB", (W, H), (0, 0, 0))
    w, h = im.size
    alto = 1920 if h / w >= 1.6 else 1250
    esc = alto / h
    nw, nh = int(w * esc), int(h * esc)
    if nw < W:
        esc = W / w
        nw, nh = W, int(h * esc)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0 = int(max(0, min(nw - W, nw * foco_x - W / 2)))
    im = im.crop((x0, 0, x0 + W, nh))
    y0 = (H - nh) // 2
    # máscara con degradé en los bordes superior e inferior
    m = Image.new("L", (W, nh), 255)
    dm = ImageDraw.Draw(m)
    borde = min(260, nh // 4) if nh < H else 0
    for i in range(borde):
        a = int(255 * (i / borde) ** 1.6)
        dm.line([(0, i), (W, i)], fill=a)
        dm.line([(0, nh - 1 - i), (W, nh - 1 - i)], fill=a)
    lienzo.paste(im, (0, y0), m)
    return lienzo


def ancho(font, txt, track):
    return sum(font.getlength(c) for c in txt) + track * max(0, len(txt) - 1)


def escribir(dr, xy, txt, font, color, track=0.0, alpha=255):
    x, y = xy
    for c in txt:
        dr.text((x, y), c, font=font, fill=color + (alpha,))
        x += font.getlength(c) + track


def lineas_mixtas(partes, font, max_w):
    """Parte una lista [(texto, color)] en renglones de palabras con su color."""
    palabras = []
    for txt, col in partes:
        for i, p in enumerate(txt.split(" ")):
            if p:
                palabras.append((p, col, txt.startswith(" ") or i > 0))
    renglones, actual = [], []
    for p in palabras:
        prueba = " ".join(w for w, _, _ in actual + [p])
        if actual and font.getlength(prueba) > max_w:
            renglones.append(actual)
            actual = []
        actual.append(p)
    if actual:
        renglones.append(actual)
    return renglones


def titulo_serif(capa, partes, size=104, y=TITULO_Y, fuente=SERIF, acento=None):
    """acento = (ruta, tamaño): las palabras con color van en ESA fuente (p. ej. serif cursiva)."""
    dr = ImageDraw.Draw(capa)
    font = ImageFont.truetype(str(fuente), size)
    if acento:
        return titulo_mixto(dr, partes, font, ImageFont.truetype(str(acento[0]), acento[1]), y)
    # cada parte del título original es su propio renglón si así vino escrito
    if all(not t.startswith(" ") for t, _ in partes) and len(partes) > 1:
        renglones = [[(w, col, True) for w in t.split(" ")] for t, col in partes]
    else:
        renglones = lineas_mixtas(partes, font, W - 2 * MARGEN)
    inter = int(size * 1.08)
    for k, ren in enumerate(renglones):
        txt = " ".join(w for w, _, _ in ren)
        x = (W - font.getlength(txt)) / 2
        for w, col, _ in ren:
            dr.text((x, y + k * inter), w, font=font, fill=(col or BLANCO) + (255,))
            x += font.getlength(w + " ")
    return y + len(renglones) * inter


def titulo_mixto(dr, partes, font, font_ac, y):
    """Palabras base en `font`, las de color en `font_ac`, todas sobre la misma línea de base."""
    if all(not t.startswith(" ") for t, _ in partes) and len(partes) > 1:
        renglones = [[(w, col, True) for w in t.split(" ")] for t, col in partes]
    else:
        renglones = lineas_mixtas(partes, font, W - 2 * MARGEN)
    f_de = lambda col: font_ac if col else font
    esp = font.getlength(" ")
    inter = int(font.size * 1.25)
    for k, ren in enumerate(renglones):
        ancho_ren = sum(f_de(c).getlength(w) for w, c, _ in ren) + esp * (len(ren) - 1)
        x = (W - ancho_ren) / 2
        base = y + font.size + k * inter
        for w, col, _ in ren:
            dr.text((x, base), w, font=f_de(col), fill=(col or BLANCO) + (255,), anchor="ls")
            x += f_de(col).getlength(w) + esp
    return y + len(renglones) * inter


def subtitulo(capa, txt, y=SUB_Y):
    dr = ImageDraw.Draw(capa)
    font = ImageFont.truetype(str(POP_R), 40)
    renglones = lineas_mixtas([(txt, None)], font, W - 2 * 150)
    for k, ren in enumerate(renglones):
        t = " ".join(w for w, _, _ in ren)
        escribir(dr, ((W - font.getlength(t)) / 2, y + k * 58), t, font, BLANCO, alpha=225)


def sombra_suave(base, capa, radio=18, fuerza=150):
    """Sombra oscura difusa detrás del texto (sin caja)."""
    a = capa.split()[3].filter(ImageFilter.GaussianBlur(radio)).point(lambda v: min(255, v * fuerza // 100))
    negro = Image.new("RGBA", base.size, (0, 0, 0, 0))
    negro.putalpha(a)
    return Image.alpha_composite(base, negro)


def brillo(base, capa, color, radio=26):
    a = capa.split()[3].filter(ImageFilter.GaussianBlur(radio))
    g = Image.new("RGBA", base.size, color + (0,))
    g.putalpha(a)
    return Image.alpha_composite(base, g)


def panel(nombre, im, titulo, sub, extra):
    foco = {"03": 0.36}.get(nombre, 0.5)
    base = fondo(im, foco).convert("RGBA")
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(capa)
    glow = None

    if extra == "portada":
        font = ImageFont.truetype(str(POP_B), 96)
        for k, t in enumerate(["EL SONIDO", "QUE NO", "EXISTE."]):
            tr = 96 * 0.10
            escribir(dr, ((W - ancho(font, t, tr)) / 2, 300 + k * 112), t, font, BLANCO, tr)
        fm = ImageFont.truetype(str(POP_M), 30)
        t = "MENTRA LABS"
        escribir(dr, ((W - ancho(fm, t, 30 * 0.4)) / 2, 1460), t, fm, BLANCO, 30 * 0.4, alpha=200)
    elif extra == "tinnitus":
        font = ImageFont.truetype(str(POP_B), 150)
        t, tr = "TINNITUS.", 150 * 0.20
        # ajusta el tamaño si no entra en el ancho útil
        while ancho(font, t, tr) > W - 2 * 70:
            font = ImageFont.truetype(str(POP_B), font.size - 4)
            tr = font.size * 0.20
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        y = 860
        escribir(ImageDraw.Draw(glow), ((W - ancho(font, t, tr)) / 2, y), t, font, CIAN, tr)
        escribir(dr, ((W - ancho(font, t, tr)) / 2, y), t, font, BLANCO, tr)
        fm = ImageFont.truetype(str(MONO), 28)
        for k, r in enumerate(["PAPER REAL  ·  revista  ·  año", "(rótulo de cada paper, sin inventar datos)"]):
            escribir(dr, ((W - ancho(fm, r, 1)) / 2, 300 + k * 44), r, fm, BLANCO, 1, alpha=170 if k == 0 else 110)
    else:
        titulo_serif(capa, titulo)
        if extra == "firma":
            fm = ImageFont.truetype(str(POP_M), 46)
            t, tr = "MENTRA LABS", 46 * 0.35
            # firma pegada al lema (la onda ocupa el centro del cuadro)
            escribir(dr, ((W - ancho(fm, t, tr)) / 2, 450), t, fm, CIAN, tr)

    if sub:
        subtitulo(capa, sub)
    base = sombra_suave(base, capa)
    if glow is not None:
        base = brillo(base, glow, CIAN, 30)
        base = brillo(base, glow, CIAN, 10)
    return Image.alpha_composite(base, capa).convert("RGB")


def hoja(paneles, salida):
    tw, th, pad, rot = 360, 640, 24, 54
    cols = 3
    filas = (len(paneles) + cols - 1) // cols
    hoja = Image.new("RGB", (cols * tw + (cols + 1) * pad, filas * (th + rot) + (filas + 1) * pad), (14, 15, 18))
    dr = ImageDraw.Draw(hoja)
    fm = ImageFont.truetype(str(MONO), 22)
    for i, (nombre, im) in enumerate(paneles):
        c, f = i % cols, i // cols
        x = pad + c * (tw + pad)
        y = pad + f * (th + rot + pad)
        hoja.paste(im.resize((tw, th), Image.LANCZOS), (x, y))
        etiqueta = "PORTADA" if nombre == "portada" else f"ESCENA {nombre}"
        dr.text((x, y + th + 14), etiqueta, font=fm, fill=(170, 176, 188))
    hoja.save(salida, quality=92)


def main():
    pdf, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    imgs = imagenes_del_pdf(pdf)
    paneles = []
    for nombre, idx, titulo, sub, extra in ESCENAS:
        im = panel(nombre, imgs[idx], titulo, sub, extra)
        im.save(out / f"{nombre}.png")
        paneles.append((nombre, im))
    hoja(paneles, out / "_HOJA.jpg")
    print("ok", out)


if __name__ == "__main__":
    main()
