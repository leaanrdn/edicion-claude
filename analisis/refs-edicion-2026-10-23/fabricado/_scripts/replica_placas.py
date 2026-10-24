"""RÉPLICA FIEL capa por capa (corrección 23-10) del grupo PLACAS. Estilos MEDIDOS de la referencia, no de la casa.
Uso: .venv-voz\\Scripts\\python.exe analisis\\refs-edicion-2026-10-23\\fabricado\\_scripts\\replica_placas.py <NOMBRE|todos>
Medidas de la ref (720x1280 -> x1,5 al lienzo 1080x1920) en cada ESPEC.md."""
import sys, time, json
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
from placas_lib import *
from recursos_placas import cajas_cabeza, inter, ACE, icono, OSC

D = "C:/Users/user/Downloads/"
SAL = ROOT + "analisis/refs-edicion-2026-10-23/fabricado/"
CLIP_C = D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/02.mp4"
CLIP_B = D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/04.mp4"
CLIP_E = D + "FOUNDER/FOUNDER-H46-TRES-RAZONES/ad2/01.mp4"
CLIP_AD8 = D + "FOUNDER/FOUNDER-H46-TRES-RAZONES/ad8/01.mp4"
PRODUCTO = D + "AVATARS/productoMentra.png"
FR = 1 / FPS
AMARILLO = (255, 210, 26, 255)   # v16 2.º renglón
CREMA = (255, 241, 184, 255)     # v02
CELESTE = (159, 227, 240, 255)   # v04 acento
BLANCO = (255, 255, 255, 255)


def zoom_frame(f, z, ox=540, oy=800):
    """g2 (23-10): zoom del a-roll alrededor de (ox,oy). z >= 1,0 siempre (regla: el a-roll nunca baja de escala 1,0)."""
    import cv2
    if z <= 1.0005:
        return f
    M = np.float32([[z, 0, ox * (1 - z)], [0, z, oy * (1 - z)]])
    return cv2.warpAffine(np.ascontiguousarray(f), M, (f.shape[1], f.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def render2(nombre, src, t0, t1, fn, extra, hold=0.0, zoom=None):
    ini = time.time()
    frames = leer_tramo(src, t0, t1)
    nh = int(round(hold * FPS))
    frames = frames + [frames[-1]] * nh  # cola congelada (declarada en la FICHA)
    if zoom:
        frames = [zoom_frame(f, zoom(i * FR)) for i, f in enumerate(frames)]
    cab = cajas_cabeza(frames)
    med = {"solape_cabeza_px2": 0.0, "solape_sub_px2": 0.0, "cuadros": len(frames), "cola_congelada_s": hold}
    ctx = {"cab_med": np.median(np.array(cab), 0), "t_voz_fin": t1 - t0}

    def gen():
        for i, f in enumerate(frames):
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            rects, subr = fn(i, i * FR, cab[i], lay, ctx)
            for r in rects:
                med["solape_cabeza_px2"] += inter(r, cab[i])
                med["solape_sub_px2"] += inter(r, subr)
            yield compuesto(f, lay)

    carpeta = SAL + nombre + "/"
    os.makedirs(carpeta, exist_ok=True)
    dur = exportar(gen(), len(frames), src, t0, t1, carpeta + "nuestro.mp4")
    med.update({"segundos_cpu": round(time.time() - ini, 1), "duracion_s": round(dur, 3),
                "cabeza_mediana": [int(v) for v in ctx["cab_med"]]})
    med.update(extra)
    json.dump(med, open(carpeta + "medidas.json", "w", encoding="utf8"), indent=1, ensure_ascii=False, default=float)
    print(nombre, {k: med[k] for k in ("solape_cabeza_px2", "solape_sub_px2", "segundos_cpu", "duracion_s")})


def blur_in(layer_txt, d_t, frames=5):
    """REVELA: desenfoque->nítido en N cuadros (ref v16)."""
    a = clamp(d_t / (frames * FR))
    if a >= 1:
        return layer_txt
    out = layer_txt.filter(ImageFilter.GaussianBlur((1 - a) * 7))
    out.putalpha(out.getchannel("A").point(lambda v: int(v * ease_out(a))))
    return out


# ============================================================ STICKER_MARCA  (réplica v16 3,0-4,6 s)
def sticker():
    T0, T1, HOLD = 3.3, 6.43, 0.0   # g11: SIN cola congelada; la pastilla vive acotada al material real
    # medidas v16 (lienzo 1080): l1 «la primera es» 462 px de ancho Montserrat SemiBold blanco; l2 «CleanPNG» 435 px Montserrat ExtraBold #FFD21A
    px1 = fit_px(lambda p: vfont(MONT, p, 600), "la primera es", 462)
    px2 = fit_px(lambda p: vfont(MONT, p, 800), "CleanPNG", 435)
    f1, f2 = vfont(MONT, px1, 600), vfont(MONT, px2, 800)
    # pastilla (ref 548x150 px, blanca, radio ~40, sombra suave): frasco + «Mentra» (nombre de la marca, dicho)
    PW, PH = 548, 150
    pill, pad = card_img(PW, PH, fill=(255, 255, 255, 255), radius=42)
    prod = Image.open(PRODUCTO).convert("RGBA")
    ph = 132
    prod = prod.resize((int(prod.width * ph / prod.height), ph), Image.LANCZOS)
    pill.alpha_composite(prod, (pad + 22, pad + (PH - ph) // 2))
    fp = vfont(MONT, 78, 800)
    dp = ImageDraw.Draw(pill)
    dp.text((pad + 22 + prod.width + 24, pad + PH // 2 + 2), "Mentra", font=fp, fill=(24, 24, 28, 255), anchor="lm")
    blocks = [("estas son tres", "razones", 3.70 - T0, 4.20 - T0, 4.96 - T0),
              ("para probar", "Mentra.", 4.96 - T0, 5.82 - T0, 99)]
    t_men = 5.82 - T0
    t_pill = t_men + 3 * FR  # 3 cuadros después del 2.º renglón (ref: 1-3)
    VIDA = 0.30   # g11: sólida 0,1 s tras entrar 6 cuadros (ref 0,87 s no cabe: el clip termina 0,5 s después de la pastilla)
    NSAL = 5      # cuadros de salida (ref 7)

    def f(i, t, cab, lay, ctx):
        chin = ctx["cab_med"][3]
        y1 = chin + 205
        y2 = y1 + 82
        subr = None
        for l1, l2, a, b, fin in blocks:
            if a <= t < fin:
                L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                texto_track(L, (540, y1), l1, f1, BLANCO, track=-1.0, sombra=(5, 150, 3))
                lay.alpha_composite(blur_in(L, t - a))
                w1 = f1.getlength(l1)
                subr = (540 - w1 / 2, y1 - px1 / 2, 540 + w1 / 2, y1 + px1 / 2)
                if t >= b:
                    L2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                    texto_track(L2, (540, y2), l2, f2, AMARILLO, track=-1.0, sombra=(5, 150, 3))
                    lay.alpha_composite(blur_in(L2, t - b))
                    w2 = f2.getlength(l2)
                    subr = (min(subr[0], 540 - w2 / 2), subr[1], max(subr[2], 540 + w2 / 2), y2 + px2 / 2)
                break
        rects = []
        d = t - t_pill
        if d >= 0 and d < VIDA + NSAL * FR:
            if d < 6 * FR:  # entra fantasma -> sólida (fundido + leve escala)
                a, esc = ease_out(d / (6 * FR)), 0.93 + 0.07 * ease_out(d / (6 * FR))
            elif d < VIDA:
                a, esc = 1.0, 1.0
            else:
                a, esc = 1 - ease_in_out((d - VIDA) / (NSAL * FR)), 1.0
            cy = y2 + 190
            pegar(lay, pill, 540, cy, esc, a)
            rects.append((540 - PW / 2, cy - PH / 2, 540 + PW / 2, cy + PH / 2))
        return rects, subr

    # g2: zoom respirando de v16 (medido 30 fps con ORB sobre el fondo: 1,00 -> 1,185 en ~1,1 s, vuelve a 0,99 en ~0,65 s, 2.º empuje 1,00 -> 1,16 en 1,35 s;
    # suave ease-in-out, sin cortes). Acá se recorta en 1,00 (el a-roll nunca baja de 1,0) y los picos caen en el cambio de frase.
    def sstep(x):
        x = min(max(x, 0.0), 1.0)
        return x * x * (3 - 2 * x)
    TB = 3.70 - T0 + 0.0   # frase 1 («estas son tres»)
    TC = 4.96 - T0         # cambio a la frase 2 («para probar»)

    def zoom(t):
        z = 0.185 * sstep((t - (TB - 0.10)) / (TC - TB + 0.10))              # empuje 1 hasta el cambio de frase
        z -= 0.185 * sstep((t - TC) / 0.65)                                  # vuelve a 1,0
        z += 0.16 * sstep((t - (TC + 0.9)) / 1.35)                           # empuje 2 (palabra «Mentra.»)
        z -= 0.16 * sstep((t - (TC + 2.25 + 0.0)) / 0.7)
        return 1.0 + max(z, 0.0)
    render2("STICKER_MARCA", CLIP_AD8, T0, T1, f,
            {"px_l1": px1, "px_l2": px2, "pastilla_px": [PW, PH], "t_pastilla_s": round(t_pill, 3), "t_Mentra_s": round(t_men, 3),
             "vida_pastilla_s": VIDA + NSAL * FR, "zoom_pico": [1.185, 1.16]}, hold=HOLD, zoom=zoom)
    json.dump({"nombre": "STICKER_MARCA", "ref": "v16", "t0": 2.9, "t1": 6.5, "palabra": "Mentra", "t_palabra_nuestro": round(t_men, 3)},
              open(SAL + "STICKER_MARCA/par.json", "w"), ensure_ascii=False)


# ============================================================ CONSTELACION  (réplica v02 56,2-62,9 s)
def constelacion():
    T0, T1 = 20.3, 27.0
    FOT = SAL + "CONSTELACION/_fotos/"
    # (texto, t_palabra, caja x0,y0,x1,y1 en 1080, foto|None)
    cartas = [("melisa", 21.54, (40, 40, 300, 380), None),
              ("ginkgo biloba", 22.12, (330, 20, 640, 380), "ginkgo.png"),
              ("B6", 23.14, (680, 70, 980, 400), "b6.png"),
              ("B9", 23.92, (868, 470, 1070, 830), "b9.png"),
              ("B12", 24.54, (8, 470, 210, 830), "b12.png"),
              ("vitamina C", 25.14, (30, 1160, 400, 1640), "vitc.png"),
              ("selenio", 26.24, (640, 1250, 1020, 1700), None)]
    DELAY = 0.20  # ref: la card entra +0,23 s tras la palabra, seco
    imgs = []
    for txt, tw, (x0, y0, x1, y1), foto in cartas:
        w, h = x1 - x0, y1 - y0
        if foto:
            im = Image.open(FOT + foto).convert("RGB")
            s = max(w / im.width, h / im.height)
            im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
            l, t_ = (im.width - w) // 2, (im.height - h) // 2
            im = im.crop((l, t_, l + w, t_ + h)).convert("RGBA")
        else:  # sin imagen real: card de texto, declarada
            im = Image.new("RGBA", (w, h), (36, 42, 52, 255))
            ft = vfont(MONT, 58, 800)
            ImageDraw.Draw(im).text((w / 2, h / 2), txt, font=ft, fill=CREMA, anchor="mm")
        imgs.append(im)
    # sub v02: crema, Montserrat bold, palabra por palabra con fundido 0,25 s, sobre la frente, sin caja, sombra tenue
    pxs = fit_px(lambda p: vfont(MONT, p, 700), "hacer", 135)
    fs = vfont(MONT, pxs, 700)
    W_ = lambda a: [(w, s) for w, s in a]
    lineas = [  # (líneas del bloque, t_ini, t_fin) ; cada palabra = (texto, t_ini)
        ([[("con", 20.40), ("7", 20.62), ("activos:", 20.88)]], 20.4, 21.5),
        ([[("melisa,", 21.54), ("ginkgo", 22.12), ("biloba,", 22.64)]], 21.54, 23.12),
        ([[("B6,", 23.14), ("B9,", 23.92), ("B12,", 24.54)]], 23.14, 25.10),
        ([[("vitamina", 25.14), ("C", 25.70)], [("y", 26.00), ("selenio", 26.24)]], 25.14, 26.8)]
    T_LIMPIA = 26.82 - T0
    FADE = 0.25

    def f(i, t, cab, lay, ctx):
        yc = ctx["cab_med"][1] + 80
        subr = None
        for lns, a, b in lineas:
            if a - T0 <= t < b - T0:
                yy = yc - (len(lns) - 1) * pxs * 0.62
                for k, ln in enumerate(lns):
                    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                    full = " ".join(w for w, _ in ln)
                    wtot = fs.getlength(full)
                    x = 540 - wtot / 2
                    for w, tw in ln:
                        al = clamp((t - (tw - T0)) / FADE)
                        if al > 0:
                            Lw = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                            d = ImageDraw.Draw(Lw)
                            sh = Image.new("L", (W, H), 0)
                            ImageDraw.Draw(sh).text((x, yy + k * pxs * 1.25 + 3), w, font=fs, fill=255, anchor="lm")
                            sh = sh.filter(ImageFilter.GaussianBlur(5)).point(lambda v: v * 110 // 255)
                            S = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                            S.putalpha(sh)
                            Lw.alpha_composite(S)
                            ImageDraw.Draw(Lw).text((x, yy + k * pxs * 1.25), w, font=fs, fill=CREMA, anchor="lm")
                            Lw.putalpha(Lw.getchannel("A").point(lambda v: int(v * al)))
                            L.alpha_composite(Lw)
                        x += fs.getlength(w + " ")
                    lay.alpha_composite(L)
                wmax = max(fs.getlength(" ".join(w for w, _ in ln)) for ln in lns)
                subr = (540 - wmax / 2, yy - pxs / 2, 540 + wmax / 2, yy + pxs * 1.25 * (len(lns) - 1) + pxs / 2)
                break
        rects = []
        if t < T_LIMPIA:
            for im, (txt, tw, bx, foto) in zip(imgs, cartas):
                if t >= tw - T0 + DELAY:
                    lay.alpha_composite(im, (bx[0], bx[1]))
                    rects.append(bx)
        return rects, subr

    render2("CONSTELACION", CLIP_C, T0, T1, f,
            {"px_sub": pxs, "cards": [(c[0], round(c[1] - T0 + DELAY, 2), "FOTO" if c[3] else "TEXTO (sin imagen real)") for c in cartas],
             "limpia_t": round(T_LIMPIA, 2)})
    json.dump({"nombre": "CONSTELACION", "ref": "v02", "t0": 56.2, "t1": 62.9, "palabra": "melisa (1.ª card) … selenio",
               "t_palabra_nuestro": round(21.54 - T0, 3)}, open(SAL + "CONSTELACION/par.json", "w"), ensure_ascii=False)


# ============================================================ CHIPS  (réplica v11 3,0-5,0 s)
def icono_color(nombre, px=120):
    """Íconos a color estilo emoji (la ref usa emojis de sistema): oído, gota, luna."""
    S = 4
    c = 400
    im = Image.new("RGBA", (c * S, c * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = lambda *v: [x * S for x in v]
    wd = 34 * S
    if nombre == "oido":
        col = (222, 148, 96, 255)
        d.arc(s(95, 40, 305, 290), 165, 450, fill=col, width=wd)
        d.arc(s(160, 120, 245, 215), 180, 400, fill=(176, 104, 62, 255), width=wd)
        for a, b in (((200, 290), (192, 330)), ((192, 330), (160, 362)), ((160, 362), (118, 352))):
            d.line([a[0] * S, a[1] * S, b[0] * S, b[1] * S], fill=col, width=wd)
            d.ellipse([b[0] * S - wd / 2, b[1] * S - wd / 2, b[0] * S + wd / 2, b[1] * S + wd / 2], fill=col)
    elif nombre == "gota":
        d.ellipse(s(95, 150, 305, 360), fill=(47, 140, 255, 255))
        d.polygon(s(200, 30, 112, 215, 288, 215), fill=(47, 140, 255, 255))
        d.arc(s(135, 215, 250, 330), 100, 190, fill=(255, 255, 255, 220), width=22 * S)
    else:
        d.ellipse(s(60, 60, 340, 340), fill=(255, 194, 26, 255))
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).ellipse(s(140, 20, 400, 280), fill=255)
        a = im.getchannel("A")
        a.paste(0, (0, 0), m)
        im.putalpha(a)
        for (cx, cy, r) in ((300, 330, 14), (340, 260, 9)):
            d.ellipse(s(cx - r, cy - r, cx + r, cy + r), fill=(255, 224, 120, 255))
    return im.resize((px, px), Image.LANCZOS)


def chips():
    T0, T1 = 3.6, 6.88
    # v11: sub 1 renglón Inter ExtraBold, interletra apretada, blanco; «estas tres» mide 330 px; y≈1180. Chips 192 px, gap 36, y≈1327
    pxs = fit_px(lambda p: vfont(INTER, p, 800), "estas tres", 330)
    fs = vfont(INTER, pxs, 800)
    TRK = -0.03 * pxs
    blocks = [("oído,", 3.58, 4.40), ("estas son", 4.48, 4.76), ("tres razones", 4.76, 5.42), ("para probar", 5.42, 6.06), ("algo distinto", 6.06, 7.0)]
    t_tres = 4.76 - T0
    CH, gap, cy = 192, 36, 1327
    xs = [540 - (CH + gap), 540, 540 + (CH + gap)]
    base, pad = card_img(CH, CH, fill=(255, 255, 255, 252), radius=44)
    ic = [icono_color(n, 116) for n in ("oido", "gota", "luna")]
    chip_ims = []
    for k in range(3):
        im = base.copy()
        im.alpha_composite(ic[k], (pad + (CH - 116) // 2, pad + (CH - 116) // 2))
        chip_ims.append(im)
    t_in = [t_tres - 2 * FR + 0.33 * k for k in range(3)]

    def f(i, t, cab, lay, ctx):
        subr = None
        for txt, a, b in blocks:
            if a - T0 <= t < b - T0:
                L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                w = texto_track(L, (540, 1180), txt, fs, BLANCO, track=TRK, sombra=(6, 160, 4))
                al = ease_out((t - (a - T0)) / (3 * FR))
                L.putalpha(L.getchannel("A").point(lambda v: int(v * al)))
                lay.alpha_composite(L)
                subr = (540 - w / 2, 1180 - pxs / 2, 540 + w / 2, 1180 + pxs / 2)
                break
        rects = []
        for k in range(3):
            d = t - t_in[k]
            if d < 0:
                continue
            a = ease_out(d / (5 * FR))  # fantasma -> sólido
            esc = 0.9 + 0.1 * ease_out(d / (6 * FR))
            pegar(lay, chip_ims[k], xs[k], cy, esc, a)
            rects.append((xs[k] - CH / 2, cy - CH / 2, xs[k] + CH / 2, cy + CH / 2))
        return rects, subr

    render2("CHIPS", CLIP_E, T0, T1, f,
            {"px_sub": pxs, "chip_px": CH, "gap": gap, "centro_y": cy, "entradas_s": [round(x, 3) for x in t_in], "t_tres": round(t_tres, 3)})
    json.dump({"nombre": "CHIPS", "ref": "v11", "t0": 2.9, "t1": 6.2, "palabra": "tres", "t_palabra_nuestro": round(t_tres, 3)},
              open(SAL + "CHIPS/par.json", "w"), ensure_ascii=False)


# ============================================================ PLACA_LLENA  (réplica v04 3,0-11,0 s)
def placa_llena():
    T0, T1 = 0.0, 8.0
    # v04: sub 1 renglón, Poppins SemiBold minúsculas, seco, blanco con sombra suave; «la gente» = 240 px; ~100 px SOBRE el pelo
    pxs = fit_px(lambda p: font(POP_SB, p), "la gente", 240)
    fs = font(POP_SB, pxs)
    blocks = [("a las dos", 0.0, 0.52, 0), ("semanas", 0.52, 0.92, 1), ("lo primero", 0.92, 1.42, 0), ("que notás", 1.42, 2.16, 0),
              ("es que", 2.16, 2.54, 0), ("descansás", 2.54, 3.06, 0), ("mucho mejor", 3.06, 4.28, 0), ("al mes", 4.28, 4.56, 1),
              ("afloja", 4.56, 5.26, 0), ("la molestia", 5.26, 6.04, 0), ("y al", 6.04, 6.5, 0), ("tercer mes", 6.5, 7.28, 1),
              ("la mayoría", 7.28, 7.92, 0), ("convive", 7.92, 8.1, 0)]
    # tabla (ref: gris-lavanda, rejilla negra fina, texto negro chico, ya puesta desde el cuadro 0; abajo, delante del torso)
    TX0, TY0, TX1, TY1 = 215, 1370, 865, 1720
    cols = 3
    cw = (TX1 - TX0) / cols
    rh = (TY1 - TY0) / 3
    ftab = font(POP_SB, 30)
    celdas = {(0, 0): ("2 semanas", 0.52), (0, 1): ("1 mes", 4.32), (0, 2): ("3 meses", 7.0),
              (1, 0): ("descansás\nmejor", 2.54), (1, 1): ("afloja la\nmolestia", 4.56), (1, 2): ("convive con\nmenos zumbido", 7.92)}
    tabla = Image.new("RGBA", (TX1 - TX0 + 40, TY1 - TY0 + 40), (0, 0, 0, 0))
    td = ImageDraw.Draw(tabla)
    td.rectangle((20, 20, 20 + TX1 - TX0, 20 + TY1 - TY0), fill=(200, 197, 211, 235))
    for r in range(4):
        td.line([(20, 20 + r * rh), (20 + TX1 - TX0, 20 + r * rh)], fill=(20, 20, 24, 255), width=3)
    for c in range(cols + 1):
        td.line([(20 + c * cw, 20), (20 + c * cw, 20 + TY1 - TY0)], fill=(20, 20, 24, 255), width=3)

    def f(i, t, cab, lay, ctx):
        ysub = ctx["cab_med"][1] - 100
        subr = None
        for txt, a, b, ac in blocks:
            if a <= t < b:
                L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                w = texto_track(L, (540, ysub), txt, fs, CELESTE if ac else BLANCO, track=0, sombra=(6, 150, 3))
                lay.alpha_composite(L)  # SECO: sin apertura
                subr = (540 - w / 2, ysub - pxs / 2, 540 + w / 2, ysub + pxs / 2)
                break
        T = tabla.copy()
        d = ImageDraw.Draw(T)
        for (r, c), (txt, tw) in celdas.items():
            al = clamp((t - tw) / (5 * FR))
            if al > 0:
                Lc = Image.new("RGBA", T.size, (0, 0, 0, 0))
                dc = ImageDraw.Draw(Lc)
                for j, ln in enumerate(txt.split("\n")):
                    ny = 20 + r * rh + rh / 2 + (j - (len(txt.split("\n")) - 1) / 2) * 38
                    dc.text((20 + c * cw + cw / 2, ny), ln, font=ftab, fill=(10, 10, 14, int(255 * al)), anchor="mm")
                T.alpha_composite(Lc)
        lay.alpha_composite(T, (TX0 - 20, TY0 - 20))
        return [(TX0, TY0, TX1, TY1)], subr

    render2("PLACA_LLENA", CLIP_B, T0, T1, f,
            {"px_sub": pxs, "tabla_px": [TX0, TY0, TX1, TY1], "celdas_s": {f"{k[0]}-{k[1]}": v[1] for k, v in celdas.items()}})
    json.dump({"nombre": "PLACA_LLENA", "ref": "v04", "t0": 3.0, "t1": 11.0, "palabra": "semanas / mes / tercer mes", "t_palabra_nuestro": 0.52},
              open(SAL + "PLACA_LLENA/par.json", "w"), ensure_ascii=False)


# ============================================================ CAPITULO  (réplica v11 4,4-7,9 s)
def capitulo():
    T0, T1 = 9.6, 13.2
    pxs = fit_px(lambda p: vfont(INTER, p, 800), "estas tres", 330)
    fs = vfont(INTER, pxs, 800)
    TRK = -0.03 * pxs
    blocks = [("zumbido.", 9.32, 10.15), ("completo", 11.43, 12.0), ("son 3 meses.", 12.0, 13.3)]
    t_fade0 = 10.20 - T0
    t_placa0 = t_fade0 + 10 * FR  # ref: fundido ≈ 10 cuadros (0,33 s)
    t_placa1 = t_placa0 + 0.90   # ref: placa 0,83-1,37 s
    txt = "1. Tratamiento"
    # ref: «1. Frame» Inter ExtraBold/Black, interletra apretada, #0B0B0B; 36 % del ancho; la placa larga («2. Adobe Podcast») = 63 % -> mismo criterio
    fp_px = fit_px(lambda p: vfont(INTER, p, 800), txt, int(0.63 * W))
    fp = vfont(INTER, fp_px, 800)

    def f(i, t, cab, lay, ctx):
        subr = None
        if t < t_fade0 or t >= t_placa1:
            for s_, a, b in blocks:
                if a - T0 <= t < b - T0:
                    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                    w = texto_track(L, (540, 1180), s_, fs, BLANCO, track=TRK, sombra=(6, 160, 4))
                    al = ease_out((t - (a - T0)) / (3 * FR))
                    L.putalpha(L.getchannel("A").point(lambda v: int(v * al)))
                    lay.alpha_composite(L)
                    subr = (540 - w / 2, 1180 - pxs / 2, 540 + w / 2, 1180 + pxs / 2)
                    break
        if t_fade0 <= t < t_placa0:
            a = ease_in_out((t - t_fade0) / (t_placa0 - t_fade0))
            lay.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(255 * a))))
        elif t_placa0 <= t < t_placa1:
            lay.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 255)))
            d = t - t_placa0
            dy = (1 - ease_out(d / (5 * FR))) * 14  # «sube» sutil, ya puesta
            T = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            texto_track(T, (540, 960 + dy), txt, fp, (11, 11, 11, 255), track=-0.04 * fp_px, sombra=(0, 0, 0))
            lay.alpha_composite(T)
        return [], subr

    render2("CAPITULO", CLIP_B, T0, T1, f,
            {"px_sub": pxs, "px_placa": fp_px, "ancho_placa_pct": round(100 * (fp.getlength(txt) - 0.04 * fp_px * len(txt)) / W, 1),
             "fundido_cuadros": 10, "placa_t": [round(t_placa0, 2), round(t_placa1, 2)]})
    json.dump({"nombre": "CAPITULO", "ref": "v11", "t0": 4.4, "t1": 8.0, "palabra": "tratamiento", "t_palabra_nuestro": round(10.86 - T0, 3)},
              open(SAL + "CAPITULO/par.json", "w"), ensure_ascii=False)


TODOS = {"STICKER_MARCA": sticker, "CONSTELACION": constelacion, "CHIPS": chips, "PLACA_LLENA": placa_llena, "CAPITULO": capitulo}
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "todos"
    for k, fn in TODOS.items():
        if a in ("todos", k):
            fn()
