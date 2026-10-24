"""card_comentario.py — card de comentario FOUNDER con caja y tipografía PARAMETRIZABLES (06-10, R4-MADRE ad3).

`make_cards_founder.make()` fija la caja en (40,260)-(1040,514) y la letra en 50 px: sirve cuando hay
>= 520 px libres sobre la cabeza. Cuando el espacio libre es menor (ad3: cabeza desde y=428, libre
230-398) la card tiene que ENTRAR en el hueco: este script la dibuja con la caja que se le pida y
achica avatar/letra solo (letra = 40 px si la caja < 200 px de alto, si no 50).

    python scripts/componer/card_comentario.py <out.png> "<mensaje>" [--nombre Lucía] [--caja x0 y0 x1 y1]

Salida: PNG 1080x1920 RGBA transparente (el overlay se hace con ffmpeg `overlay=0:0:enable=between(t,a,b)`).
Importable: `from card_comentario import card`.
"""
import sys
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import make_cards_founder as M  # fuentes + wrap

W, H = 1080, 1920


def card(out, msg, nombre="Lucía", caja=(40, 232, 1040, 396), color=(108, 99, 255)):
    x0, y0, x1, y1 = caja
    alto = y1 - y0
    chico = alto < 200
    pad = 24 if chico else M.PAD
    av = 90 if chico else M.AV_D
    fs_msg, fs_name, lh = (40, 26, 46) if chico else (50, 32, 58)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y0, x1, y1], radius=M.RADIUS if not chico else 34, fill=(255, 255, 255, 255))
    ax0, ay0 = x0 + pad, y0 + (alto - av) // 2
    d.ellipse([ax0, ay0, ax0 + av, ay0 + av], fill=color + (255,))
    fi = ImageFont.truetype(M.FONT_BOLD, 40 if chico else 56)
    ini = nombre[0].upper()
    bb = d.textbbox((0, 0), ini, font=fi)
    d.text((ax0 + av / 2 - (bb[2] - bb[0]) / 2 - bb[0], ay0 + av / 2 - (bb[3] - bb[1]) / 2 - bb[1]), ini, font=fi, fill=(255, 255, 255, 255))
    tx = ax0 + av + 20
    tw = x1 - pad - tx
    fmsg = ImageFont.truetype(M.FONT_BOLD, fs_msg)
    fname = ImageFont.truetype(M.FONT_MED, fs_name)
    lines = M.wrap(d, msg, fmsg, tw)
    gap, hn = 8, fs_name + 6
    total = len(lines) * lh + gap + hn
    if total > alto - 16:
        raise SystemExit(f"la card no entra: {len(lines)} renglones = {total} px > caja {alto} px")
    ty = y0 + (alto - total) // 2
    for i, ln in enumerate(lines):
        d.text((tx, ty + i * lh), ln, font=fmsg, fill=(20, 20, 20, 255))
    d.text((tx, ty + len(lines) * lh + gap), nombre, font=fname, fill=(130, 130, 130, 255))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    print(f"OK {out} · {len(lines)} renglones · caja {caja}")
    return caja


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("msg")
    ap.add_argument("--nombre", default="Lucía")
    ap.add_argument("--caja", nargs=4, type=int, default=[40, 232, 1040, 396])
    ap.add_argument("--pedido-por-leandro", action="store_true",
                    help="sólo si Leandro pidió ESTA card armada (24-10: las cards las hace él)")
    a = ap.parse_args()
    if not a.pedido_por_leandro:
        # 24-10 (Leandro): «los comentarios NO QUIERO QUE LOS CREES TU. dame los comentarios en textual
        # limpios (y tambien si se menciona el nombre) para que los haga yo». Pisa el «la arma Claude» del 19-10.
        sys.exit("⛔ 24-10 Leandro: las cards de comentario NO las arma Claude. Real de Downloads/comments/ "
                 "o, si no hay, pasale el TEXTO verbatim + el NOMBRE y las hace él "
                 "(reglas/FOUNDER-GRABACION-REAL.md § Interactivos).")
    card(a.out, a.msg, a.nombre, tuple(a.caja))
