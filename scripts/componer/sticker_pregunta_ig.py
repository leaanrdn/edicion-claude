# -*- coding: utf-8 -*-
"""sticker_pregunta_ig.py — PNG transparente de un sticker de PREGUNTAS de Instagram (12-10, FOUNDER H25/H26).

    python scripts/componer/sticker_pregunta_ig.py --texto "Tengo 70 años, ¿a esta altura me sirve?" --ancho 900 --out sticker.png
        [--cabecera "Preguntas"] [--fs 56]

Caja blanca redondeada con sombra suave, franja superior con degradé (violeta → rosa → naranja, como el sticker real de IG)
con el rótulo en blanco, y la pregunta en negro (Montserrat Bold, la fuente de las cards de la casa: `make_cards_founder.FONT_BOLD`).
El texto hace wrap al ancho de la caja y NUNCA se achica: la caja crece en alto. Salida RGBA = ancho × (alto de la caja + aire
de la sombra); imprime el tamaño y dónde está la caja dentro del PNG. El overlay se pone con ffmpeg `overlay=x:y:enable=between(t,a,b)`.
Importable: `sticker(texto, ancho, out)`.
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import make_cards_founder as M  # fuentes de la casa

SOMBRA = 40  # aire alrededor de la caja para la sombra


def _wrap(d, texto, fuente, ancho_max):
    lineas, actual = [], ""
    for pal in texto.split():
        prueba = (actual + " " + pal).strip()
        if d.textlength(prueba, font=fuente) <= ancho_max or not actual:
            actual = prueba
        else:
            lineas.append(actual)
            actual = pal
    if actual:
        lineas.append(actual)
    return lineas


def sticker(texto, ancho, out, cabecera="Preguntas", fs=None):
    fs = fs or max(30, round(ancho * 0.062))
    fs_cab = round(fs * 0.62)
    pad_x = round(ancho * 0.06)
    alto_cab = round(fs * 1.35)
    f_txt = ImageFont.truetype(M.FONT_BOLD, fs)
    f_cab = ImageFont.truetype(M.FONT_BOLD, fs_cab)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    lineas = _wrap(tmp, texto, f_txt, ancho - 2 * pad_x)
    lh = round(fs * 1.28)
    pad_v = round(fs * 0.7)
    alto = alto_cab + 2 * pad_v + len(lineas) * lh
    rad = round(ancho * 0.045)
    W, H = ancho + 2 * SOMBRA, alto + 2 * SOMBRA
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # sombra suave
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([SOMBRA, SOMBRA + 10, SOMBRA + ancho, SOMBRA + alto + 10], radius=rad, fill=(0, 0, 0, 90))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    # caja blanca
    caja = Image.new("RGBA", (ancho, alto), (255, 255, 255, 255))
    # franja con degradé horizontal (violeta → rosa → naranja)
    stops = [(0.0, (115, 52, 215)), (0.55, (214, 41, 118)), (1.0, (250, 126, 30))]
    grad = Image.new("RGBA", (ancho, alto_cab))
    px = grad.load()
    for x in range(ancho):
        u = x / max(1, ancho - 1)
        for (u0, c0), (u1, c1) in zip(stops, stops[1:]):
            if u0 <= u <= u1:
                k = (u - u0) / (u1 - u0)
                col = tuple(round(a + (b - a) * k) for a, b in zip(c0, c1)) + (255,)
                break
        for y in range(alto_cab):
            px[x, y] = col
    caja.paste(grad, (0, 0))
    d = ImageDraw.Draw(caja)
    bb = d.textbbox((0, 0), cabecera, font=f_cab)
    d.text(((ancho - (bb[2] - bb[0])) / 2 - bb[0], (alto_cab - (bb[3] - bb[1])) / 2 - bb[1]), cabecera, font=f_cab, fill=(255, 255, 255, 255))
    ty = alto_cab + pad_v
    for i, ln in enumerate(lineas):
        w = d.textlength(ln, font=f_txt)
        d.text(((ancho - w) / 2, ty + i * lh), ln, font=f_txt, fill=(20, 20, 20, 255))
    mascara = Image.new("L", (ancho * 3, alto * 3), 0)
    ImageDraw.Draw(mascara).rounded_rectangle([0, 0, ancho * 3 - 1, alto * 3 - 1], radius=rad * 3, fill=255)
    caja.putalpha(mascara.resize((ancho, alto), Image.LANCZOS))
    img.alpha_composite(caja, (SOMBRA, SOMBRA))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    print(f"{out}: {W}x{H} RGBA · caja {ancho}x{alto} en ({SOMBRA},{SOMBRA}) · {len(lineas)} renglones · fs {fs}")
    return W, H


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--texto", required=True)
    ap.add_argument("--ancho", type=int, default=900)
    ap.add_argument("--out", required=True)
    ap.add_argument("--cabecera", default="Preguntas")
    ap.add_argument("--fs", type=int, default=None)
    a = ap.parse_args()
    sticker(a.texto, a.ancho, a.out, a.cabecera, a.fs)


if __name__ == "__main__":
    main()
