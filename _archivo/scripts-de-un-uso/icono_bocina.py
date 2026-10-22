# -*- coding: utf-8 -*-
"""icono_bocina.py — el ícono de bocina/parlante del estudio, como PNG con alfa.

    python icono_bocina.py salida.png [--px 420] [--color blanco|negro]

Nació para el **efecto pausa** de la tanda FRÍO (2026-08-20): en el congelado del hook la imagen
va a gris y entra este ícono centrado, mientras suena el pitido. El ícono es el referente visual
del sonido — sin él, el pitido es un golpe sin nada que mirar (§/ritmo: el sonido nunca va solo).

Se dibuja, no se descarga: un SVG de un banco trae licencia, peso y un estilo que no es el de la
casa. Trazo grueso y parejo para que lea a 1/3 de pantalla y sobreviva a la compresión.
"""
import argparse
from PIL import Image, ImageDraw

COLORES = {"blanco": (255, 255, 255, 255), "negro": (17, 17, 17, 255)}


def bocina(px=420, color=(255, 255, 255, 255), sombra=True):
    """Parlante de frente + tres ondas. Lienzo cuadrado de `px`, con alfa."""
    S = px * 4                                  # se dibuja 4x y se baja: antialias barato
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = S / 100.0                               # unidad = 1 % del lienzo

    def cuerpo(dx, dy, col):
        # bloque trasero del parlante
        d.rounded_rectangle([12 * u + dx, 38 * u + dy, 30 * u + dx, 62 * u + dy],
                            radius=3 * u, fill=col)
        # cono: trapecio que se abre hacia arriba y abajo
        d.polygon([(30 * u + dx, 40 * u + dy), (52 * u + dx, 20 * u + dy),
                   (52 * u + dx, 80 * u + dy), (30 * u + dx, 60 * u + dy)], fill=col)
        # las tres ondas, cada una más abierta
        for i, (r, gr) in enumerate(((16, 7), (26, 7), (36, 7))):
            caja = [(52 - r) * u + dx, (50 - r) * u + dy, (52 + r) * u + dx, (50 + r) * u + dy]
            d.arc(caja, start=-52, end=52, fill=col, width=int(gr * u * 0.62))

    if sombra:                                  # halo oscuro: el ícono no depende del fondo
        for off in (2.2, 1.4):
            cuerpo(off * u, off * u, (0, 0, 0, 110))
    cuerpo(0, 0, color)
    return im.resize((px, px), Image.LANCZOS)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("salida")
    ap.add_argument("--px", type=int, default=420)
    ap.add_argument("--color", default="blanco", choices=list(COLORES))
    a = ap.parse_args()
    bocina(a.px, COLORES[a.color]).save(a.salida)
    print(f"-> {a.salida}  ({a.px}x{a.px}, {a.color})")
