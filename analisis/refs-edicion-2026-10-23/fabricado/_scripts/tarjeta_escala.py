"""TARJETA (sub en caja blanca) y ESCALA (palabra más grande dentro del sub) sobre el clip D (03.mp4)."""
import sys, time, json
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
from lib_texto import *

SRC = D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/03.mp4"
BASE = D + "EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/"


def rounded(w, h, r, fill=(255, 255, 255, 255)):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=fill)
    return im


def tarjeta():
    T0, DUR = 6.6, 6.4
    B = [(7.28, 8.45, "y se toma muy fácil,"), (8.50, 9.70, "son 15 gotas a la mañana"),
         (9.70, 11.60, "y 15 gotas a la noche,"), (11.68, 13.0, "debajo de la lengua.")]
    S = 56
    F = font(S)
    CY = 1090  # centro vertical FIJO (mentón ~900, tope de la caja de 2 renglones ~ 1000)
    LH = int(S * 1.28)
    cache = {}

    def card(txt):
        if txt in cache:
            return cache[txt]
        if F.getlength(txt) <= 760:
            lines = [txt]
        else:  # 2 renglones, cortado por la mitad de palabras
            ws = txt.split()
            best = min(range(1, len(ws)), key=lambda k: abs(F.getlength(" ".join(ws[:k])) - F.getlength(" ".join(ws[k:]))))
            lines = [" ".join(ws[:best]), " ".join(ws[best:])]
        tw = max(F.getlength(l) for l in lines)
        bw, bh = int(tw + 64), int(LH * (len(lines) - 1) + S * 1.0 + 44)
        box = rounded(bw, bh, 30)
        sh = Image.new("RGBA", (bw + 80, bh + 80), (0, 0, 0, 0))
        sh.paste((0, 0, 0, 90), (40, 48, 40 + bw, 48 + bh), box.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        sh.alpha_composite(box, (40, 40))
        d = ImageDraw.Draw(sh)
        cy = 40 + bh / 2
        for i, l in enumerate(lines):
            y = cy + (i - (len(lines) - 1) / 2) * LH
            d.text((40 + bw / 2, y), l, font=F, fill=(15, 15, 15, 255), anchor="mm")
        cache[txt] = sh
        return sh

    def fr():
        for i, f in enumerate(read_frames(SRC, T0, DUR)):
            t = i / FPS + T0
            for a, b, txt in B:
                if a <= t < b:
                    im = card(txt)
                    f = comp(f, im, (W - im.width) // 2, CY - im.height // 2)
            yield f
    out = BASE + "TARJETA/nuestro.mp4"
    write_video(fr(), out, SRC, T0, DUR)
    json.dump({"nombre": "TARJETA", "ref": "v06", "t0": 0.0, "t1": 5.0, "palabra": "15", "t_palabra_nuestro": 8.58 - T0}, open(BASE + "TARJETA/par.json", "w"), ensure_ascii=False)
    contact(out, BASE + "TARJETA/_hoja.png", cols=4, rows=6)


def escala():
    T0, DUR = 7.1, 4.8
    B = [(7.28, 8.30, [("y se toma muy fácil,", 0)]), (8.50, 9.22, [("son ", 0), ("15 GOTAS", 1)]),
         (9.22, 10.02, [("a la mañana", 0)]), (10.04, 10.72, [("y ", 0), ("15 GOTAS", 1)]),
         (10.72, 11.5, [("a la noche,", 0)])]
    S = 64
    BIG = int(S * 1.4)
    Y = 1010  # pegado bajo mentón (~900)
    cache = {}

    def lay(runs, k):
        r = [(t, font(BIG if e else S), ACENTO if e else BLANCO) for t, e in runs]
        # pop del énfasis: escala 1.0 -> 1.4 en 6 cuadros con back
        if any(e for _, e in runs):
            p = ease_back(min(k / 6.0, 1.0), 1.7)
            sz = int(S + (BIG - S) * p)
            r = [(t, font(sz if e else S), ACENTO if e else BLANCO) for t, e in runs]
        key = (tuple(runs), r[-1][1].size if True else 0, k < 6)
        if key not in cache:
            cache[key] = render_lines([r], 80)
        return cache[key]

    def fr():
        for i, f in enumerate(read_frames(SRC, T0, DUR)):
            t = i / FPS + T0
            for a, b, runs in B:
                if a <= t < b:
                    k = int((t - a) * FPS)
                    im = lay(runs, k)
                    f = comp(f, im, (W - im.width) // 2, Y - im.height // 2)
            yield f
    out = BASE + "ESCALA/nuestro.mp4"
    write_video(fr(), out, SRC, T0, DUR)
    json.dump({"nombre": "ESCALA", "ref": "v04", "t0": 29.5, "t1": 32.6, "palabra": "15 GOTAS / atención", "t_palabra_nuestro": 8.58 - T0}, open(BASE + "ESCALA/par.json", "w"), ensure_ascii=False)
    contact(out, BASE + "ESCALA/_hoja.png", cols=4, rows=5)


if __name__ == "__main__":
    t = time.time()
    (tarjeta if sys.argv[1] == "t" else escala)()
    print("s", round(time.time() - t, 1))
