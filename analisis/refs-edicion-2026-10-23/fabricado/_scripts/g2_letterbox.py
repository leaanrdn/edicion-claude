"""g2_letterbox.py: LETTERBOX (réplica de v14 41-46 s) sobre B (ad1/04.mp4). Rehecho en la revisión G2 (23-10):
cartel = Tahoma regular (la ref NO usa serif), sub apilado 4 estilos con contorno, todo SECO."""
import sys, time, json
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
from lib_texto import *

BASE = D + "EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/"
SRC = D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/04.mp4"
T0, DUR = 3.7, 6.4
WY0, WH, CROP_Y, G = 430, 1100, 330, 130
AMA = (255, 196, 0)
MONT = GF + "Montserrat/Montserrat_wght.ttf"
TAHOMA = "C:/Windows/Fonts/tahoma.ttf"
TIMES_BI = "C:/Windows/Fonts/timesbi.ttf"
ANTON = GF + "Anton/Anton-Regular.ttf"


def mont(sz, w=600):
    f = ImageFont.truetype(MONT, sz)
    f.set_variation_by_axes([w])
    return f


# estilos: (fuente, color, stroke, x_izq, sombra dura)
ST = {
    "A": (mont(74), BLANCO, 3, 168, False),
    "B": (ImageFont.truetype(GF + "Poppins/Poppins-Regular.ttf", 58), AMA, 2, 303, False),
    "C": (ImageFont.truetype(TIMES_BI, 80), BLANCO, 3, 156, False),
    "D": (ImageFont.truetype(ANTON, 116), AMA, 4, 108, True),
}
SLOT_Y = [1133, 1213, 1298, 1403]
# bloques: (t_ini, t_fin, [(slot, estilo, texto, t_entra)])
BLOQ = [
    (4.28, 6.30, [("A", "al mes", 4.28), ("B", "afloja", 4.46), ("C", "la molestia", 5.34)]),
    (6.30, 10.1, [("A", "y al tercer mes", 6.30), ("C", "la mayoría", 7.44), ("B", "convive con mucho", 7.80),
                  ("D", "MENOS ZUMBIDO", 8.86)]),
]


def capa(txt, est):
    f, col, sw, x, dura = ST[est]
    pad = 20
    bb = f.getbbox(txt, anchor="ls")
    w, h = bb[2] - bb[0] + 2 * pad + 12, f.getmetrics()[0] + f.getmetrics()[1] + 2 * pad
    base = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)
    by = pad + f.getmetrics()[0]
    if dura:
        d.text((pad + 5, by + 5), txt, font=f, fill=(0, 0, 0, 255), stroke_width=sw, stroke_fill=(0, 0, 0, 255), anchor="ls")
    else:  # sombra suave
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((pad, by + 3), txt, font=f, fill=(0, 0, 0, 200), stroke_width=sw + 1, stroke_fill=(0, 0, 0, 200), anchor="ls")
        base = Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(3)))
        d = ImageDraw.Draw(base)
    d.text((pad, by), txt, font=f, fill=col + (255,), stroke_width=sw, stroke_fill=(0, 0, 0, 255), anchor="ls")
    return base, pad, by + (bb[1] + bb[3]) / 2  # 3.º = distancia del tope de la capa al centro de la tinta


def main():
    grad = np.ones((WH, 1), np.float32)
    ramp = np.linspace(0, 1, G) ** 1.5
    grad[:G, 0] = ramp
    grad[-G:, 0] = ramp[::-1]
    L1, L2 = "“20 años tengo con esto,", "ya me resigné la verdad”"
    size = 90
    while size > 30 and max(font(size, TAHOMA).getlength(t) for t in (L1, L2)) > 810:
        size -= 1
    ft = font(size, TAHOMA)
    sp = int(size * 1.25)
    cart = render_lines([[(L1, ft, BLANCO)], [(L2, ft, BLANCO)]], sp, shadow=False)
    cy = 343  # centro del cartel en la barra (ref: renglones en y 313/374)
    print("cartel Tahoma", size, "px; ancho", int(max(ft.getlength(L1), ft.getlength(L2))), "px")
    cache = {}

    def fr():
        for i, f in enumerate(read_frames(SRC, T0, DUR)):
            t = i / FPS + T0
            out = np.zeros((H, W, 3), np.uint8)
            out[WY0:WY0 + WH] = (f[CROP_Y:CROP_Y + WH].astype(np.float32) * grad[:, :, None]).astype(np.uint8)
            out = comp(out, cart, (W - cart.width) // 2, cy - cart.height // 2)
            for a, b, items in BLOQ:
                if not (a <= t < b):
                    continue
                n = 0
                for est, txt, te in items:
                    if t >= te:
                        k = (est, txt)
                        if k not in cache:
                            cache[k] = capa(txt, est)
                        im, pad, by = cache[k]
                        f_, col, sw, x, dura = ST[est]
                        # slot por orden de aparición en el bloque
                        out = comp(out, im, x - pad, SLOT_Y[n] - by)
                    n += 1
            yield out
    out = BASE + "LETTERBOX/nuestro.mp4"
    write_video(fr(), out, SRC, T0, DUR)


if __name__ == "__main__":
    t = time.time()
    main()
    print("s", round(time.time() - t, 1))
