"""Compara tipografías de TÍTULO sobre las escenas 02 y 03 de «EL SONIDO QUE NO EXISTE».

Uso:
  .venv-voz/Scripts/python.exe scripts/sonido_que_no_existe/comparar_titulos.py <brief.pdf> <salida.jpg>
"""
import sys

from PIL import Image, ImageDraw, ImageFont

import lamina_tipografia as L

OPCIONES = [
    ("A · Poppins (documento)", L.F / "Poppins" / "Poppins-Medium.ttf", 84),
    ("B · Poppins cursiva", L.F / "Poppins" / "Poppins-LightItalic.ttf", 84),
    ("C · Serif cursiva", L.SERIF_IT, 104),
    ("D · Serif (lámina)", L.SERIF, 104),
]
ESC = [("02", 1, [("Un sonido", None), ("sin fuente externa.", L.ROJO)], "Aunque no haya ningún ruido alrededor, pueden percibir un zumbido…"),
       ("03", 2, [("Tu ", None), ("cerebro", L.DORADO), (" también escucha.", None)], "El cerebro también participa en cómo percibimos ese sonido.")]


def render(im, nombre, partes, sub, fuente, size):
    base = L.fondo(im, {"03": 0.36}.get(nombre, 0.5)).convert("RGBA")
    capa = Image.new("RGBA", (L.W, L.H), (0, 0, 0, 0))
    L.titulo_serif(capa, partes, size=size, fuente=fuente)
    L.subtitulo(capa, sub)
    base = L.sombra_suave(base, capa)
    return Image.alpha_composite(base, capa).convert("RGB")


def main():
    imgs = L.imagenes_del_pdf(sys.argv[1])
    tw, th, pad, rot = 300, 533, 20, 70
    hoja = Image.new("RGB", (len(OPCIONES) * (tw + pad) + pad, len(ESC) * (th + pad) + pad + rot), (14, 15, 18))
    dr = ImageDraw.Draw(hoja)
    fm = ImageFont.truetype(str(L.MONO), 19)
    for c, (rot_txt, fuente, size) in enumerate(OPCIONES):
        x = pad + c * (tw + pad)
        dr.text((x, 22), rot_txt, font=fm, fill=(200, 205, 215))
        for f, (nombre, idx, partes, sub) in enumerate(ESC):
            hoja.paste(render(imgs[idx], nombre, partes, sub, fuente, size).resize((tw, th), Image.LANCZOS),
                       (x, rot + f * (th + pad)))
    hoja.save(sys.argv[2], quality=92)
    print("ok", sys.argv[2])


if __name__ == "__main__":
    main()
