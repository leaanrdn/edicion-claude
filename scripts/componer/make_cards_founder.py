"""make_cards_founder.py — genera las cards de mensajes/comentarios del hook FOUNDER ALEJO lejo1.

Recreado el 2026-09-25: el generador original vivía en el scratchpad de la sesión que las hizo
("cards lejo1", 2026-09-25) y se perdió al cerrar esa sesión — mismo modo de falla que `asmr61.py`
(`IMPREVISTOS.md` §7). Este SÍ va al repo para que no vuelva a pasar. Specs documentados en
`FOUNDER/ALEJO-EDIT/_HISTORIAL.md` 2026-09-25 "cards lejo1": card blanca redondeada, avatar
circular con inicial sobre color (nunca una foto — evita fabricar la cara de alguien que no
existe), mensaje bold negro + nombre chico gris debajo, sin timestamp ni contador de likes. Caja
1000x254 en (40,260) — 92,6% de ancho, top en y=260 (22-10, T1: ya NO hay safe zone de IG; el borde es y=0), bottom por encima
del nacimiento del pelo (~y=690-780 medido) y muy por debajo del piso del subtítulo (y=1400 desde
la auditoría 2026-09-25, ver `aplicar_zonas_pip.py`).

    python scripts/componer/make_cards_founder.py <out_dir>

Escribe card1.png/card2.png (1080x1920 RGBA transparente) en <out_dir>. Después se overlayean con
ffmpeg sobre el hook ya con subs (`overlay=0:0:enable='between(t,t0,t1)'`, corte seco sin fade —
igual que la referencia que se replicó).
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
BOX = (40, 260, 1040, 514)  # x0,y0,x1,y1
RADIUS = 44
PAD = 28
AV_D = 130

FONT_BOLD = r"C:\Users\user\Downloads\FOUNDER\ALEJO-EDIT\adh1\pip\fonts\Montserrat-Bold.ttf"
FONT_MED = r"C:\Users\user\Downloads\EdicionClaude\fonts\gotham-similar-fonts\Montserrat\static\Montserrat-Medium.ttf"

# Contenido real (guiones/MENTRA_RENOVADA_ANGULOS_LUN-DOM.md), adaptado/acortado, sin apellido,
# sin cura, sin precio, sin inglés (regla de privacidad y de copy de la casa).
CARDS = [
    {"msg": "Fui a 10 otorrinos y todos me dijeron lo mismo.", "name": "Norma", "color": (108, 99, 255), "out": "card1.png"},
    {"msg": "El otorrino me dijo que este ruido no se va más.", "name": "Haydeé", "color": (255, 122, 89), "out": "card2.png"},
]


def wrap(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def make(outdir, cards=CARDS):
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    for c in cards:
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        x0, y0, x1, y1 = BOX
        d.rounded_rectangle([x0, y0, x1, y1], radius=RADIUS, fill=(255, 255, 255, 255))
        ax0, ay0 = x0 + PAD, y0 + (y1 - y0 - AV_D) // 2
        d.ellipse([ax0, ay0, ax0 + AV_D, ay0 + AV_D], fill=c["color"] + (255,))
        fi = ImageFont.truetype(FONT_BOLD, 56)
        initial = c["name"][0].upper()
        bb = d.textbbox((0, 0), initial, font=fi)
        iw, ih = bb[2] - bb[0], bb[3] - bb[1]
        d.text((ax0 + AV_D / 2 - iw / 2 - bb[0], ay0 + AV_D / 2 - ih / 2 - bb[1]), initial, font=fi, fill=(255, 255, 255, 255))
        tx = ax0 + AV_D + 24
        tw = x1 - PAD - tx
        fmsg = ImageFont.truetype(FONT_BOLD, 50)
        fname = ImageFont.truetype(FONT_MED, 32)
        lines = wrap(d, c["msg"], fmsg, tw)[:3]
        lh = 58
        total_h = len(lines) * lh + 10 + 38
        ty = y0 + (y1 - y0 - total_h) // 2
        for i, ln in enumerate(lines):
            d.text((tx, ty + i * lh), ln, font=fmsg, fill=(20, 20, 20, 255))
        d.text((tx, ty + len(lines) * lh + 10), c["name"], font=fname, fill=(130, 130, 130, 255))
        img.save(outdir / c["out"])
        print(f"OK {c['out']} ({len(lines)} lineas)")


if __name__ == "__main__":
    make(sys.argv[1] if len(sys.argv) > 1 else ".")
