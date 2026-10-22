"""Muestras de títulos en el estilo de la referencia «Puede afectar» (negrita fuerte, tracking cerrado,
blanco + palabra de acento en el color de la escena) para varias fuentes, sobre las 6 láminas.

Uso:
  .venv-voz/Scripts/python.exe scripts/sonido_que_no_existe/muestras_titulos.py <brief.pdf> <carpeta_salida>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import lamina_tipografia as L

C2 = L.F / "_candidatas2"
FUENTES = [
    ("RedHatDisplay-800", C2 / "RedHatDisplay[wght].ttf", 800),
    ("WorkSans-700", C2 / "WorkSans[wght].ttf", 700),
    ("Inter-900", L.F / "_candidatas" / "Inter%5Bopsz%2Cwght%5D.ttf.ttf", 900),
]
TRACK = -0.015  # tracking cerrado, como la referencia (fracción del cuerpo)

# (nombre, imagen, renglones [[(texto, color)]], subtítulo, extra)
ESCENAS = [
    ("portada", 0, [[("EL SONIDO", None)], [("QUE NO EXISTE.", None)]], None, "portada"),
    ("01", 0, [[("¿Y si el silencio", None)], [("no existiera?", None)]],
     "¿Y si te dijera que hay personas que nunca escuchan el silencio?", None),
    ("02", 1, [[("Un sonido", None)], [("sin fuente externa.", L.ROJO)]],
     "Aunque no haya ningún ruido alrededor, pueden percibir un zumbido…", None),
    ("03", 2, [[("Tu ", None), ("cerebro", L.DORADO)], [("también escucha.", None)]],
     "El cerebro también participa en cómo percibimos ese sonido.", None),
    ("04", 3, [[("TINNITUS.", None)]], "Se llama tinnitus.", "tinnitus"),
    ("05", 4, [[("The science", None)], [("of sound.", None)]],
     "Porque entender lo que escuchamos es el primer paso…", "firma"),
]


def cargar(path, size, peso):
    f = ImageFont.truetype(str(path), size)
    vals = []
    for ax in f.get_variation_axes():
        nom = ax.get("name")
        nom = nom.decode() if isinstance(nom, bytes) else str(nom)
        v = peso if nom.lower() == "weight" else ax.get("default")
        vals.append(min(max(v, ax.get("minimum")), ax.get("maximum")))
    f.set_variation_by_axes(vals)
    return f


def ancho(font, txt):
    return sum(font.getlength(c) for c in txt) + TRACK * font.size * max(0, len(txt) - 1)


def escribir_renglon(dr, partes, font, y_base, color_glow=None):
    total = sum(ancho(font, t) for t, _ in partes)
    x = (L.W - total) / 2
    for t, col in partes:
        for c in t:
            dr.text((x, y_base), c, font=font, fill=(col or L.BLANCO) + (255,), anchor="ls")
            x += font.getlength(c) + TRACK * font.size


def titulo(dr, renglones, path, peso, size, y=L.TITULO_Y):
    font = cargar(path, size, peso)
    while max(sum(ancho(font, t) for t, _ in r) for r in renglones) > L.W - 2 * 90:
        font = cargar(path, font.size - 4, peso)
    inter = int(font.size * 1.02)
    for k, r in enumerate(renglones):
        escribir_renglon(dr, r, font, y + font.size + k * inter)
    return font


def panel(imgs, esc, path, peso):
    nombre, idx, renglones, sub, extra = esc
    base = L.fondo(imgs[idx], {"03": 0.36}.get(nombre, 0.5)).convert("RGBA")
    capa = Image.new("RGBA", (L.W, L.H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(capa)
    glow = None
    if extra == "tinnitus":
        glow = Image.new("RGBA", (L.W, L.H), (0, 0, 0, 0))
        f = titulo(ImageDraw.Draw(glow), renglones, path, peso, 190, y=760)
        titulo(dr, renglones, path, peso, f.size, y=760)
        fm = ImageFont.truetype(str(L.MONO), 28)
        r = "PAPER REAL  ·  revista  ·  año"
        L.escribir(dr, ((L.W - L.ancho(fm, r, 1)) / 2, 300), r, fm, L.BLANCO, 1, alpha=170)
    else:
        f = titulo(dr, renglones, path, peso, 120 if extra == "portada" else 104)
        if extra == "firma":
            fm = cargar(path, 44, 600)
            t, tr = "MENTRA LABS", 44 * 0.30
            L.escribir(dr, ((L.W - L.ancho(fm, t, tr)) / 2, L.TITULO_Y + 2.7 * f.size), t, fm, L.CIAN, tr)
        if extra == "portada":
            fm = cargar(path, 30, 600)
            t, tr = "MENTRA LABS", 30 * 0.4
            L.escribir(dr, ((L.W - L.ancho(fm, t, tr)) / 2, 1460), t, fm, L.BLANCO, tr, alpha=200)
    if sub:
        L.subtitulo(capa, sub)
    base = L.sombra_suave(base, capa)
    if glow is not None:
        base = L.brillo(base, glow, L.CIAN, 30)
        base = L.brillo(base, glow, L.CIAN, 10)
    return Image.alpha_composite(base, capa).convert("RGB")


def main():
    imgs = L.imagenes_del_pdf(sys.argv[1])
    out = Path(sys.argv[2])
    tw, th, pad, rot = 240, 427, 16, 40
    hoja = Image.new("RGB", (len(ESCENAS) * (tw + pad) + pad, len(FUENTES) * (th + rot + pad) + pad), (14, 15, 18))
    dr = ImageDraw.Draw(hoja)
    fm = ImageFont.truetype(str(L.MONO), 20)
    for fi, (fnom, path, peso) in enumerate(FUENTES):
        d = out / fnom
        d.mkdir(parents=True, exist_ok=True)
        y = pad + fi * (th + rot + pad)
        dr.text((pad, y + 6), fnom, font=fm, fill=(210, 214, 222))
        for ei, esc in enumerate(ESCENAS):
            im = panel(imgs, esc, path, peso)
            im.save(d / f"{esc[0]}.png")
            hoja.paste(im.resize((tw, th), Image.LANCZOS), (pad + ei * (tw + pad), y + rot))
    hoja.save(out / "_HOJA-TITULOS.jpg", quality=92)
    print("ok", out)


if __name__ == "__main__":
    main()
