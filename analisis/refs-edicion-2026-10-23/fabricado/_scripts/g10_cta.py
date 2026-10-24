"""CTA_ACTUADO (card de comentario que se tipea) sobre F03 y LETTERBOX sobre B (04.mp4)."""
import sys, time, json
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
from lib_texto import *

BASE = D + "EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/"


def cta():
    SRC = D + "FOUNDER/FOUNDER-R4-JOACO/ad6/03.mp4"
    T0, DUR = 16.3, 3.32       # g10: voz termina en 19,42 -> corta en 19,62 (antes 19,5: sólo 0,08 s de silencio al final)
    COM = D + "comments/Mi mamá durmió del tirón, gracias.png"
    L1, L2 = "Mi mamá durmió del", "tirón, gracias"
    full = L1 + L2
    TYPE0, TYPE1 = 17.85, 19.40  # tipeo en sync con «te lo dicen estos comentarios»
    ENTRA = 17.45  # entrada de la card (5 cuadros)
    CW, CH, CY = 940, 340, 1300
    av = Image.open(COM).convert("RGBA").crop((90, 228, 258, 396)).resize((150, 150), Image.LANCZOS)
    m = Image.new("L", (150, 150), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 149, 149], fill=255)
    F = font(52, POP_R)
    FS = font(34, POP_R)
    ac = [TYPE0 + (TYPE1 - TYPE0) * k / (len(full) - 1) for k in range(len(full))]

    def card(n, cursor):
        im = Image.new("RGBA", (CW + 80, CH + 80), (0, 0, 0, 0))
        box = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
        ImageDraw.Draw(box).rounded_rectangle([0, 0, CW - 1, CH - 1], 38, fill=(255, 255, 255, 255))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sh.paste((0, 0, 0, 100), (40, 50, 40 + CW, 50 + CH), box.split()[3])
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(16)))
        im.alpha_composite(box, (40, 40))
        im.paste(av, (40 + 40, 40 + 62), m)
        t = render_lines([[(L1, F, (10, 10, 10))], [(L2, F, (10, 10, 10))]], 66, visible=n, cursor=cursor, shadow=False,
                         align="left", pad=0, cursor_color=(10, 10, 10))
        im.alpha_composite(t, (40 + 230, 40 + 56))
        ImageDraw.Draw(im).text((40 + 230, 40 + 56 + 66 * 2 + 84), "Replying to carlos.consultor", font=FS, fill=(128, 128, 128, 255), anchor="ls")
        return im

    # sub de v15 (réplica fiel): Poppins REGULAR fina + UNA palabra Bold; «and I will go ahead» mide 260 px en 720 = 390 px en 1080
    SZ = max(s for s in range(20, 90) if font(s, POP_R).getlength("and I will go ahead") <= 390)
    # g2: la 3.ª frase salta pegada al borde sup. de la card (como «just comment» en v15 9,67); seco
    SUBS = [(17.12, 18.05, [("y no te lo digo yo,", 0)], 1010), (18.08, 18.58, [("te lo dicen", 0)], 1010), (18.58, 19.64, [("estos ", 0), ("comentarios", 1)], 1068)]
    cache = {}

    def fr():
        for i, f in enumerate(read_frames(SRC, T0, DUR)):
            t = i / FPS + T0
            for a, b, s, sy in SUBS:
                if a <= t < b:
                    k = tuple(s)
                    if k not in cache:
                        cache[k] = render_lines([[(tx, font(SZ, POP_B if e else POP_R), BLANCO) for tx, e in s]], 80)
                    im = cache[k]
                    f = comp(f, im, (W - im.width) // 2, sy - im.height // 2)
            if t >= ENTRA:
                n = sum(1 for a in ac if a <= t)
                cur = n < len(full) or (int(t * 30) // 8) % 2 == 0
                im = card(n, cur)
                p = ease_out((t - ENTRA) / (5 / 30))
                if p < 1:
                    im = im.filter(ImageFilter.GaussianBlur(18 * (1 - p)))
                    im.putalpha(im.split()[3].point(lambda v: int(v * p)))
                dy = int(120 * (1 - p))
                f = comp(f, im, (W - im.width) // 2, CY - im.height // 2 + dy)
            yield f
    out = BASE + "CTA_ACTUADO/nuestro.mp4"
    write_video(fr(), out, SRC, T0, DUR)
    json.dump({"nombre": "CTA_ACTUADO", "ref": "v15", "t0": 9.5, "t1": 12.7, "palabra": "comentarios", "t_palabra_nuestro": 18.84 - T0},
              open(BASE + "CTA_ACTUADO/par.json", "w"), ensure_ascii=False)
    contact(out, BASE + "CTA_ACTUADO/_hoja.png", fps=6, cols=4, rows=5)


def letterbox():
    SRC = D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/04.mp4"
    T0, DUR = 3.7, 6.4
    WY0, WH = 430, 1100  # ventana
    CROP_Y = 330  # fila del cuadro que cae en el borde sup. de la ventana (cabeza entera, escala 1,0)
    grad = np.ones((WH, 1), np.float32)
    G = 130
    ramp = np.linspace(0, 1, G) ** 1.5
    grad[:G, 0] = ramp
    grad[-G:, 0] = ramp[::-1]
    CART = "MENOS ZUMBIDO"
    fc = font(fit_size([CART], 810, 120))
    cart = render_lines([[(CART, fc, BLANCO)]], 100)
    B = [(4.28, 5.26, "al mes afloja"), (5.26, 6.30, "la molestia"), (6.36, 7.28, "y al tercer mes"),
         (7.28, 8.74, "la mayoría convive"), (8.76, 10.1, "con mucho menos zumbido")]
    fs = fit_size([b[2] for b in B], 784, 64)
    cache = {}

    def fr():
        for i, f in enumerate(read_frames(SRC, T0, DUR)):
            t = i / FPS + T0
            out = np.zeros((H, W, 3), np.uint8)
            win = f[CROP_Y:CROP_Y + WH].astype(np.float32) * grad[:, :, None]
            out[WY0:WY0 + WH] = win.astype(np.uint8)
            out = comp(out, cart, (W - cart.width) // 2, WY0 // 2 - cart.height // 2)
            for a, b, s in B:
                if a <= t < b:
                    if s not in cache:
                        cache[s] = render_lines([[(s, font(fs), BLANCO)]], 80)
                    im = cache[s]
                    out = comp(out, im, (W - im.width) // 2, 1390 - im.height // 2)
            yield out
    out = BASE + "LETTERBOX/nuestro.mp4"
    write_video(fr(), out, SRC, T0, DUR)
    json.dump({"nombre": "LETTERBOX", "ref": "v14", "t0": 41.0, "t1": 46.0, "palabra": "zumbido", "t_palabra_nuestro": 9.32 - T0},
              open(BASE + "LETTERBOX/par.json", "w"), ensure_ascii=False)
    contact(out, BASE + "LETTERBOX/_hoja.png", fps=3, cols=4, rows=5)


if __name__ == "__main__":
    t = time.time()
    (cta if sys.argv[1] == "c" else letterbox)()
    print("s", round(time.time() - t, 1))
