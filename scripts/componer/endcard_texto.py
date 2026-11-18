# -*- coding: utf-8 -*-
"""endcard_texto.py — el TEXTO de una endcard NUEVA (H74: Leandro 12-11 «crea tu la endcard, no recicles esta vez»).

Arma una capa RGBA 1080×1920 con la forma de la endcard reciclada de siempre (titular serif arriba · frasco al
centro, que lo pone la imagen · tildes verdes abajo · barra blanca «Tocá el botón de MÁS INFORMACIÓN»), y con
`--fondo` compone la MUESTRA sobre la imagen de Flow. La misma capa se quema después sobre el clip animado
(ffmpeg overlay), así la MUESTRA y el video final no se pueden separar.

    python -P scripts/componer/endcard_texto.py --out ../H74/endcard/capa.png \
        [--fondo ../H74/endcard/H74-ENDCARD.png --muestra ../MUESTRA-H74-endcard.png] \
        [--titular "Bajale el volumen|al pitido."] [--tildes "60 días de garantía|Envío gratis|3 cuotas sin interés"]

`|` separa renglones / tildes. Sin datos de oferta inventados: los textos vienen del guión (§ ENDCARD NUEVA).
Lo de la casa, no una 2.ª convención (12-11, regla restar·alinear·demostrar): tamaño del titular = `texto_estandar.fs_cartel()`
(75 % de cartel_ancho.json + tope de mayúscula) · verde del tilde = `placa_png.TEMA["ok"]`. Test:
`scripts/verificar/test_endcard_texto.py` (también prueba que la MUESTRA y el clip se recortan igual).
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import texto_estandar as T  # noqa: E402
from placa_png import TEMA as _TEMA_PLACA  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
F = RAIZ / "fonts"
SERIF = F / "DMSerifDisplay" / "DMSerifDisplay-Regular.ttf"
SANS = F / "Montserrat" / "static" / "Montserrat-SemiBold.ttf"
SANS_MED = F / "Montserrat" / "static" / "Montserrat-Medium.ttf"
SANS_XB = F / "Montserrat" / "static" / "Montserrat-ExtraBold.ttf"
W, H = 1080, 1920
ORO_ARRIBA, ORO_ABAJO = (247, 222, 160), (205, 152, 70)
VERDE = tuple(int(_TEMA_PLACA["ok"][i:i + 2], 16) for i in (1, 3, 5))   # #43A047, el tilde de placa_png / checklist_placa


def cubrir(img, w=W, h=H, subir=0):
    """Escala para CUBRIR w×(h+subir) y recorta al centro, corrido `subir` px hacia arriba (sube el frasco para que
    las tildes no le pisen la etiqueta). El clip animado se recorta IGUAL al quemarle la capa: `filtro_ffmpeg()`."""
    k = max(w / img.width, (h + subir) / img.height)
    img = img.resize((round(img.width * k), round(img.height * k)), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h - subir) // 2 + subir
    return img.crop((x, y, x + w, y + h))


def filtro_ffmpeg(subir):
    """El mismo encuadre que `cubrir` para el clip de Veo (entrada [0:v], capa [1:v])."""
    return (f"[0:v]scale={W}:{H + subir}:force_original_aspect_ratio=increase,"
            f"crop={W}:{H}:(iw-{W})/2:(ih-{H + subir})/2+{subir},setsar=1[f];[f][1:v]overlay=0:0")


def degrade(capa, y0, y1, a0, a1):
    """Velo negro vertical de alfa a0→a1 entre y0 e y1 (contraste del texto sobre el fondo real)."""
    d = ImageDraw.Draw(capa)
    for y in range(y0, y1):
        a = round(a0 + (a1 - a0) * (y - y0) / max(1, y1 - y0 - 1))
        d.line([(0, y), (W, y)], fill=(0, 0, 0, a))


def ancho(font, txt):
    l, _, r, _ = font.getbbox(txt)
    return r - l


def titular(capa, renglones, y_top):
    fs = T.fs_cartel(renglones, SERIF)
    f = ImageFont.truetype(str(SERIF), fs)
    paso = round(fs * 1.02)
    # máscara del texto → sombra + relleno en degradé dorado
    mask = Image.new("L", (W, H), 0)
    dm = ImageDraw.Draw(mask)
    for i, t in enumerate(renglones):
        dm.text(((W - ancho(f, t)) // 2 - f.getbbox(t)[0], y_top + i * paso), t, font=f, fill=255)
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sombra.putalpha(mask.filter(ImageFilter.GaussianBlur(10)).point(lambda v: min(255, int(v * 0.9))))
    capa.alpha_composite(sombra, (0, 6))
    oro = Image.new("RGBA", (W, H))
    do = ImageDraw.Draw(oro)
    alto = paso * len(renglones)
    for y in range(H):
        k = min(1, max(0, (y - y_top) / max(1, alto)))
        do.line([(0, y), (W, y)], fill=tuple(round(a + (b - a) * k) for a, b in zip(ORO_ARRIBA, ORO_ABAJO)) + (255,))
    oro.putalpha(mask)
    capa.alpha_composite(oro)
    return y_top + alto


def tilde(d, x, y, lado):
    r = round(lado * 0.22)
    d.rounded_rectangle([x, y, x + lado, y + lado], radius=r, fill=VERDE + (255,))
    pts = [(x + lado * 0.24, y + lado * 0.52), (x + lado * 0.43, y + lado * 0.71), (x + lado * 0.78, y + lado * 0.30)]
    d.line(pts, fill=(255, 255, 255, 255), width=max(4, round(lado * 0.13)), joint="curve")


def tildes(capa, items, y_top, fs=54):
    f = ImageFont.truetype(str(SANS), fs)
    lado = round(fs * 0.95)
    gap = round(fs * 0.4)
    ancho_max = max(ancho(f, t) for t in items) + lado + gap
    x0 = (W - ancho_max) // 2
    paso = round(fs * 1.55)
    mask = Image.new("L", (W, H), 0)
    dm = ImageDraw.Draw(mask)
    for i, t in enumerate(items):
        dm.text((x0 + lado + gap, y_top + i * paso), t, font=f, fill=255)
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sombra.putalpha(mask.filter(ImageFilter.GaussianBlur(7)))
    capa.alpha_composite(sombra, (0, 4))
    d = ImageDraw.Draw(capa)
    asc = f.getbbox("Hg")
    for i, t in enumerate(items):
        y = y_top + i * paso
        tilde(d, x0, y + (asc[1] + asc[3]) // 2 - lado // 2, lado)
        d.text((x0 + lado + gap, y), t, font=f, fill=(255, 255, 255, 255))


def barra(capa, alto=104):
    d = ImageDraw.Draw(capa)
    d.rectangle([0, H - alto, W, H], fill=(255, 255, 255, 255))
    a, b = "Tocá el botón de ", "MÁS INFORMACIÓN"
    fa = ImageFont.truetype(str(SANS_MED), 38)
    fb = ImageFont.truetype(str(SANS_XB), 38)
    total = ancho(fa, a) + ancho(fb, b)
    x = (W - total) // 2
    y = H - alto + (alto - (fa.getbbox("Hg")[3] - fa.getbbox("Hg")[1])) // 2 - fa.getbbox("Hg")[1]
    d.text((x, y), a, font=fa, fill=(30, 30, 30, 255))
    d.text((x + ancho(fa, a), y), b, font=fb, fill=(30, 30, 30, 255))


def capa_endcard(titular_txt, tildes_txt, tildes_y=1490, tildes_fs=54):
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    degrade(capa, 0, 560, 150, 0)
    degrade(capa, 1240, H - 104, 0, 170)
    titular(capa, titular_txt.split("|"), y_top=150)
    tildes(capa, tildes_txt.split("|"), y_top=tildes_y, fs=tildes_fs)
    barra(capa)
    return capa


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="capa RGBA 1080×1920 (png)")
    ap.add_argument("--fondo", help="imagen de Flow (se ajusta tipo cover)")
    ap.add_argument("--muestra", help="png compuesto fondo + capa")
    ap.add_argument("--titular", default="Bajale el volumen|al pitido.")
    ap.add_argument("--tildes", default="60 días de garantía|Envío gratis|3 cuotas sin interés")
    ap.add_argument("--subir", type=int, default=120, help="px que sube el fondo (H74: frasco arriba de las tildes)")
    ap.add_argument("--tildes-y", type=int, default=1490)
    ap.add_argument("--tildes-fs", type=int, default=54)
    a = ap.parse_args()
    capa = capa_endcard(a.titular, a.tildes, a.tildes_y, a.tildes_fs)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    capa.save(a.out)
    print("capa →", a.out)
    if a.fondo:
        fondo = cubrir(Image.open(a.fondo).convert("RGBA"), subir=a.subir)
        fondo.alpha_composite(capa)
        dest = a.muestra or str(Path(a.out).with_name("MUESTRA-endcard.png"))
        fondo.convert("RGB").save(dest, quality=92)
        print("muestra →", dest)
    print("clip animado: ffmpeg -i <veo.mp4> -i", a.out, f'-filter_complex "{filtro_ffmpeg(a.subir)}" …')


if __name__ == "__main__":
    main()
