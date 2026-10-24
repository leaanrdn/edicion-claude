"""card_comentario_grande.py — card de comentario FOUNDER LEGIBLE en celular (H63-V2, 24-10).

Las cards reales de `Downloads/comments/` salen con letra de ~25-45 px al 80 % del ancho (el juez de la V1 no las leyó).
Esta arma el PNG RECORTADO a la card (sin lienzo 1080x1920), de 864 px de ancho, con la letra del mensaje a `--fs`
(default 62 px) y el nombre; el motor de overlay (`aplicar_cards_reales`, `cards.json`: `crop: null`, `ancho: 864`)
la pega donde se diga. Fuentes de `make_cards_founder`.

    python scripts/componer/card_comentario_grande.py <out.png> "<mensaje>" [--nombre Lucía] [--fs 62] [--ancho 864]
"""
import sys
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import make_cards_founder as M


def card(out, msg, nombre="Lucía", fs=62, ancho=864, color=(108, 99, 255)):
    pad, av, rad = 30, 110, 44
    fmsg = ImageFont.truetype(M.FONT_BOLD, fs)
    fname = ImageFont.truetype(M.FONT_MED, int(fs * 0.58))
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    tx = pad + av + 22
    tw = ancho - pad - tx
    lines = M.wrap(tmp, msg, fmsg, tw)
    lh = int(fs * 1.16)
    gap, hn = 10, int(fs * 0.58) + 8
    alto = max(2 * pad + len(lines) * lh + gap + hn, 2 * pad + av)
    img = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, ancho - 1, alto - 1], radius=rad, fill=(255, 255, 255, 255))
    ay0 = (alto - av) // 2
    d.ellipse([pad, ay0, pad + av, ay0 + av], fill=color + (255,))
    fi = ImageFont.truetype(M.FONT_BOLD, 52)
    ini = nombre[0].upper()
    bb = d.textbbox((0, 0), ini, font=fi)
    d.text((pad + av / 2 - (bb[2] - bb[0]) / 2 - bb[0], ay0 + av / 2 - (bb[3] - bb[1]) / 2 - bb[1]), ini, font=fi, fill=(255, 255, 255, 255))
    total = len(lines) * lh + gap + hn
    ty = (alto - total) // 2
    for i, ln in enumerate(lines):
        d.text((tx, ty + i * lh), ln, font=fmsg, fill=(20, 20, 20, 255))
    d.text((tx, ty + len(lines) * lh + gap), nombre, font=fname, fill=(130, 130, 130, 255))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    print(f"OK {out} · {len(lines)} renglones · {ancho}x{alto} · letra {fs} px")
    return ancho, alto


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("msg")
    ap.add_argument("--nombre", default="Lucía")
    ap.add_argument("--fs", type=int, default=62)
    ap.add_argument("--ancho", type=int, default=864)
    a = ap.parse_args()
    card(a.out, a.msg, a.nombre, a.fs, a.ancho)
