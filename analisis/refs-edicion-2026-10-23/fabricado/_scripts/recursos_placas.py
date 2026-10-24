"""Grupo PLACAS (refs-fabricar 23-10): STICKER_MARCA · CONSTELACION · CHIPS · PLACA_LLENA · CAPITULO.
Uso (desde la raíz): .venv-voz\\Scripts\\python.exe analisis\\refs-edicion-2026-10-23\\fabricado\\_scripts\\recursos_placas.py <NOMBRE|todos>
Cada recurso: render cuadro a cuadro con PIL sobre el cuadro de OpenCV; salida nuestro.mp4 + par.json + medidas.json."""
import sys, time, json
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
from placas_lib import *

D = "C:/Users/user/Downloads/"
SAL = ROOT + "analisis/refs-edicion-2026-10-23/fabricado/"
CLIP_C = D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/02.mp4"
CLIP_B = D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/04.mp4"
CLIP_E = D + "FOUNDER/FOUNDER-H46-TRES-RAZONES/ad2/01.mp4"
PRODUCTO = D + "AVATARS/productoMentra.png"
OSC = (27, 36, 48, 255)
ACE = (245, 165, 36, 255)  # UN solo acento por muestra
FR = 1 / FPS


# ------------------------------------------------------------------ util
def cajas_cabeza(frames):
    """Caja de cabeza (pelo+cara+mentón) por cuadro: x0,y0,x1,y1 (Haar, suavizada)."""
    c = tracking_cara(frames)  # ya trae pelo/mentón con margen; se afina:
    out = []
    for x0, y0, x1, y1 in c:
        h = (y1 - y0) / 1.6
        out.append((x0, y0 + 0.2 * h, x1, y1 - 0.15 * h))  # recorta el exceso de la libreria (pelo 0,45->0,25 / mentón +0,15->0)
    return out


def sub2(layer, bloques, t, cx, y_top, px=SUB_PX):
    """bloques: (l1, l2|None, t1, t2, t_fin). Sub blanco estándar, entra con REVELA (blur+sube) por renglón."""
    interlin = int(px * 1.22)
    for l1, l2, a, b, fin in bloques:
        if not (a <= t < fin):
            continue
        dibujar_sub(layer, l1, cx, y_top, t - a, px=px)
        if l2 and t >= b:
            dibujar_sub(layer, l2, cx, y_top + interlin, t - b, px=px)
        return


def rect_sub(bloques, t, cx, y_top, px=SUB_PX):
    f = font(POP_B, px)
    for l1, l2, a, b, fin in bloques:
        if a <= t < fin:
            ws = [f.getlength(l1)] + ([f.getlength(l2)] if l2 and t >= b else [])
            w = max(ws)
            hh = int(px * 1.22) * (len(ws) - 1) + px
            return (cx - w / 2, y_top, cx + w / 2, y_top + hh + 10)
    return None


def inter(a, b):
    if not a or not b:
        return 0
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    return max(0, w) * max(0, h)


def render(nombre, src, t0, t1, fn_frame, reporte):
    """fn_frame(i, t, cabeza, layer) -> dict rects del recurso (para medir contra cabeza y sub)."""
    inicio = time.time()
    frames = leer_tramo(src, t0, t1)
    cab = cajas_cabeza(frames)
    med = {"solape_cabeza_px2": 0, "solape_sub_px2": 0, "cuadros": len(frames)}
    ctx = {"cab_med": np.median(np.array(cab), 0)}

    def gen():
        for i, f in enumerate(frames):
            t = i * FR
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            rects, subr = fn_frame(i, t, cab[i], lay, ctx)
            for r in rects:
                med["solape_cabeza_px2"] += inter(r, cab[i])
                med["solape_sub_px2"] += inter(r, subr)
            yield compuesto(f, lay)

    carpeta = SAL + nombre + "/"
    os.makedirs(carpeta, exist_ok=True)
    dur = exportar(gen(), len(frames), src, t0, t1, carpeta + "nuestro.mp4")
    med["segundos_cpu"] = round(time.time() - inicio, 1)
    med["duracion_s"] = round(dur, 3)
    med["cabeza_mediana"] = [int(v) for v in ctx["cab_med"]]
    med.update(reporte)
    json.dump(med, open(carpeta + "medidas.json", "w", encoding="utf8"), indent=1, ensure_ascii=False)
    print(nombre, med)


# ------------------------------------------------------------------ 1. STICKER_MARCA (clip C)
def sticker():
    T0, T1 = 17.9, 21.6
    t_pal = 18.72 - T0  # «Mentra»
    t_in = t_pal + 2 * FR  # +2 cuadros después de la palabra
    t_hold = 0.7  # visible plena
    t_out = 0.20  # fundido de salida
    prod = Image.open(PRODUCTO).convert("RGBA")
    h_px = 380
    prod = prod.resize((int(prod.width * h_px / prod.height), h_px), Image.LANCZOS)
    # sticker: contorno blanco grueso + sombra suave (look de sticker)
    pad = 36
    al = Image.new("L", (prod.width + 2 * pad, prod.height + 2 * pad), 0)
    al.paste(prod.getchannel("A"), (pad, pad))
    borde = al.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: 255 if v > 90 else 0)
    stk = Image.new("RGBA", al.size, (0, 0, 0, 0))
    stk.paste((255, 255, 255, 255), (0, 0), borde)
    sh = borde.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 100 // 255)
    sombra = Image.new("RGBA", al.size, (0, 0, 0, 0))
    sombra.putalpha(sh)
    base = Image.new("RGBA", al.size, (0, 0, 0, 0))
    base.alpha_composite(sombra, (0, 12))
    base.alpha_composite(stk)
    base.alpha_composite(prod, (pad, pad))
    sub_b = [("Mentra es un", "gotero sublingual", 18.72 - T0, 19.66 - T0, 20.4 - T0),
             ("con 7", "activos", 20.4 - T0, 20.88 - T0, 21.7 - T0)]
    CX, CY = 780, 1450
    state = {}

    def f(i, t, cab, lay, ctx):
        ytop = ctx["cab_med"][3] + 28
        sub_b_ = sub_b
        sub2(lay, sub_b_, t, 540, ytop)
        subr = rect_sub(sub_b_, t, 540, ytop)
        d = t - t_in
        rects = []
        if d >= 0:
            if d < 5 * FR:
                esc = 0.8 + 0.2 * back_out(d / (5 * FR), 2.4)
                a = clamp(d / (3 * FR))
            elif d < t_hold:
                esc, a = 1.0, 1.0
            else:
                esc = 1.0 + 0.04 * ease_out((d - t_hold) / t_out)
                a = 1 - ease_in_out((d - t_hold) / t_out)
            if a > 0:
                pegar(lay, base, CX, CY, esc, a, rot=-6)
                rects.append((CX - 120, CY - 220, CX + 120, CY + 220))
        return rects, subr

    render("STICKER_MARCA", CLIP_C, T0, T1, f,
           {"palabra": "Mentra", "t_palabra_nuestro": round(t_pal, 3), "entrada_cuadros_tras_palabra": 2,
            "pop_cuadros": 5, "vida_s": round(t_hold + 5 * FR, 2), "salida_cuadros": 6, "centro_px": [CX, CY], "alto_px": h_px})
    json.dump({"nombre": "STICKER_MARCA", "ref": "v16", "t0": 3.0, "t1": 6.7, "palabra": "Mentra", "t_palabra_nuestro": round(t_pal, 3)},
              open(SAL + "STICKER_MARCA/par.json", "w"), ensure_ascii=False)


# ------------------------------------------------------------------ 2. CONSTELACION (clip C)
def constelacion():
    T0, T1 = 20.3, 27.0
    activos = [("melisa", 21.54, (270, 175), -2.5), ("ginkgo biloba", 22.12, (770, 330), 2.0),
               ("B6", 23.14, (96, 650), -3.0), ("B9", 23.92, (968, 560), 3.0),
               ("B12", 24.54, (98, 905), 2.5), ("vitamina C", 25.14, (305, 1470), -2.0),
               ("selenio", 26.24, (790, 1560), 2.5)]
    T_LIMPIA = 26.82 - T0
    ft = font(POP_B, 58)
    cards = []
    for txt, tw, pos, rot in activos:
        w = int(ft.getlength(txt)) + 108
        im, pad = card_img(w, 116, fill=(255, 255, 255, 246), radius=38)
        d = ImageDraw.Draw(im)
        d.ellipse((pad + 30, pad + 46, pad + 56, pad + 72), fill=ACE)  # viñeta (único acento)
        d.text((pad + 76, pad + 58), txt, font=ft, fill=OSC, anchor="lm")
        cards.append((im, tw - T0, pos, rot, w))
    sub_b = [("Mentra es un", "gotero sublingual", 18.72 - T0, 19.66 - T0, 20.4 - T0),
             ("con 7", "activos", 20.4 - T0, 20.88 - T0, 21.54 - T0)]

    def f(i, t, cab, lay, ctx):
        ytop = ctx["cab_med"][3] + 28
        # UNA lectura por tramo: el sub se apaga cuando entra la 1.a card (las cards son la lectura)
        sub2(lay, sub_b, t, 540, ytop)
        subr = rect_sub(sub_b, t, 540, ytop)
        rects = []
        if t < T_LIMPIA:  # al corte se limpian juntas
            for im, tw, pos, rot, w in cards:
                d = t - tw
                if d < 0:
                    continue
                esc = 0.55 + 0.45 * back_out(d / (6 * FR), 2.2)
                a = clamp(d / (3 * FR))
                pegar(lay, im, pos[0], pos[1], esc, a, rot=rot)
                rects.append((pos[0] - w / 2, pos[1] - 58, pos[0] + w / 2, pos[1] + 58))
        return rects, subr

    render("CONSTELACION", CLIP_C, T0, T1, f,
           {"activos": [(a[0], round(a[1] - T0, 2)) for a in activos], "limpia_t": round(T_LIMPIA, 2),
            "sub_apagado_desde_s": round(21.54 - T0, 2)})
    json.dump({"nombre": "CONSTELACION", "ref": "v02", "t0": 56.2, "t1": 62.9, "palabra": "melisa (1.ª card) … selenio",
               "t_palabra_nuestro": round(21.54 - T0, 3)}, open(SAL + "CONSTELACION/par.json", "w"), ensure_ascii=False)


# ------------------------------------------------------------------ 3. CHIPS (clip E)
def icono(nombre, px=120):
    S = 4
    c = 400
    im = Image.new("RGBA", (c * S, c * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = lambda *v: [x * S for x in v]
    wd = 30 * S

    def trazo(pts):
        for a, b in zip(pts, pts[1:]):
            d.line([a[0] * S, a[1] * S, b[0] * S, b[1] * S], fill=OSC, width=wd)
        for p in pts:
            d.ellipse([p[0] * S - wd / 2, p[1] * S - wd / 2, p[0] * S + wd / 2, p[1] * S + wd / 2], fill=OSC)

    if nombre == "oido":
        d.arc(s(95, 40, 305, 290), 165, 450, fill=OSC, width=wd)  # contorno del pabellón
        d.arc(s(160, 120, 245, 215), 180, 400, fill=OSC, width=wd)  # pliegue interno
        trazo([(200, 290), (192, 330), (160, 362), (118, 352)])  # lóbulo
        for r, a in ((60, 0.0),):
            pass
    elif nombre == "gota":
        d.ellipse(s(95, 150, 305, 360), fill=ACE)
        d.polygon(s(200, 30, 112, 215, 288, 215), fill=ACE)
        d.arc(s(135, 215, 250, 330), 100, 190, fill=(255, 255, 255, 235), width=22 * S)
    else:  # luna
        d.ellipse(s(60, 60, 340, 340), fill=OSC)
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).ellipse(s(140, 20, 400, 280), fill=255)
        a = im.getchannel("A")
        a.paste(0, (0, 0), m)
        im.putalpha(a)
    return im.resize((px, px), Image.LANCZOS)


def chips():
    T0, T1 = 3.8, 6.88
    t_tres = 4.76 - T0
    CH = 196
    gap = 38
    cy = 1405
    xs = [540 - (CH + gap), 540, 540 + (CH + gap)]
    base, pad = card_img(CH, CH, fill=(255, 255, 255, 247), radius=48)
    ft = font(POP_B, 34)
    ic = [icono("oido", 128), icono("gota", 128), icono("luna", 128)]
    chip_ims = []
    for k in range(3):
        im = base.copy()
        im.alpha_composite(ic[k], (pad + (CH - 128) // 2, pad + (CH - 128) // 2 + 4))
        d = ImageDraw.Draw(im)
        d.ellipse((pad + CH - 50, pad - 10, pad + CH + 10, pad + 50), fill=ACE)  # insignia del número
        d.text((pad + CH - 20, pad + 20), str(k + 1), font=ft, fill=OSC, anchor="mm")
        chip_ims.append(im)
    t_in = [t_tres - 2 * FR + 0.3 * k for k in range(3)]  # el 1.º entra 2 cuadros ANTES de «tres»
    sub_b = [("ese pitido", "en el oído,", 2.84 - T0, 3.30 - T0, 4.30 - T0),
             ("estas son tres", "razones", 4.48 - T0, 4.94 - T0, 5.42 - T0),
             ("para probar", "algo distinto", 5.42 - T0, 6.06 - T0, 7.0 - T0)]

    def f(i, t, cab, lay, ctx):
        ytop = ctx["cab_med"][3] + 28
        sub2(lay, sub_b, t, 540, ytop)
        subr = rect_sub(sub_b, t, 540, ytop)
        rects = []
        for k in range(3):
            d = t - t_in[k]
            if d < 0:
                continue
            e = ease_out(d / (7 * FR))
            esc = 0.55 + 0.45 * back_out(d / (7 * FR), 2.0)
            a = clamp(d / (3 * FR))
            pegar(lay, chip_ims[k], xs[k], cy + (1 - e) * 46, esc, a)
            rects.append((xs[k] - CH / 2, cy - CH / 2, xs[k] + CH / 2, cy + CH / 2))
        return rects, subr

    render("CHIPS", CLIP_E, T0, T1, f,
           {"palabra": "tres", "t_palabra_nuestro": round(t_tres, 3), "entradas_s": [round(x, 3) for x in t_in],
            "chip_px": CH, "centros_x": xs, "centro_y": cy})
    json.dump({"nombre": "CHIPS", "ref": "v11", "t0": 2.6, "t1": 5.7, "palabra": "tres", "t_palabra_nuestro": round(t_tres, 3)},
              open(SAL + "CHIPS/par.json", "w"), ensure_ascii=False)


# ------------------------------------------------------------------ 4. PLACA_LLENA (clip B)
def placa_llena():
    T0, T1 = 0.0, 8.0
    hitos = [("2 SEMANAS", "descansás\nmejor", 0.52), ("1 MES", "afloja la\nmolestia", 4.32), ("3 MESES", "convive con\nmenos zumbido", 7.0)]
    PX0, PX1, PY0, PY1 = 50, 1030, 60, 320
    t_placa = 0.20
    Wc = (PX1 - PX0) / 3
    fl = font(POP_B, 46)
    fd = font(POP_B, 32)
    base, pad = card_img(PX1 - PX0, PY1 - PY0, fill=(255, 255, 255, 244), radius=44)
    sub_b = [("a las dos", "semanas", 0.0, 0.52, 0.92), ("lo primero", "que notás", 0.92, 1.6, 2.16),
             ("es que", "descansás mucho mejor", 2.16, 2.54, 4.2), ("al mes", "afloja la molestia", 4.28, 4.56, 6.2),
             ("y al tercer mes", "la mayoría convive", 6.36, 7.28, 8.1)]

    def disco(d, cx, cy, r, lleno, k):
        if lleno <= 0:
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(200, 205, 212, 255), width=5)
            return
        rr = r * (0.55 + 0.45 * back_out(lleno, 2.4))
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=ACE)
        if lleno > 0.35:
            q = clamp((lleno - 0.35) / 0.5)
            p1 = (cx - 0.42 * r, cy + 0.02 * r)
            p2 = (cx - 0.12 * r, cy + 0.34 * r)
            p3 = (cx + 0.46 * r, cy - 0.3 * r)
            if q < 0.5:
                e = (p1[0] + (p2[0] - p1[0]) * q * 2, p1[1] + (p2[1] - p1[1]) * q * 2)
                d.line([p1, e], fill=OSC, width=9)
            else:
                e = (p2[0] + (p3[0] - p2[0]) * (q - 0.5) * 2, p2[1] + (p3[1] - p2[1]) * (q - 0.5) * 2)
                d.line([p1, p2, e], fill=OSC, width=9, joint="curve")

    def f(i, t, cab, lay, ctx):
        ytop = ctx["cab_med"][3] + 28
        sub2(lay, sub_b, t, 540, ytop)
        subr = rect_sub(sub_b, t, 540, ytop)
        d0 = t - t_placa
        if d0 < 0:
            return [], subr
        e = ease_out(d0 / (8 * FR))
        esc = 0.9 + 0.1 * e
        im = base.copy()
        d = ImageDraw.Draw(im)
        cy = pad + 62
        # línea de tiempo: pista gris + tramo lleno hasta el último hito completo
        x_ini = pad + Wc / 2
        x_fin = pad + 2.5 * Wc
        d.line([(x_ini, cy), (x_fin, cy)], fill=(222, 226, 232, 255), width=8)
        prog = 0.0
        for k, (lab, desc, tw) in enumerate(hitos):
            dd = t - tw
            if dd >= 0:
                prog = max(prog, k + ease_out(dd / (10 * FR)))
        if prog > 0:
            d.line([(x_ini, cy), (x_ini + (x_fin - x_ini) * min(prog, 2) / 2, cy)], fill=ACE, width=8)
        for k, (lab, desc, tw) in enumerate(hitos):
            cx = pad + Wc * (k + 0.5)
            dd = t - tw
            lleno = clamp(dd / (8 * FR)) if dd >= 0 else 0
            if lleno > 0:  # celda que se completa (pastilla suave, mezclada de verdad sobre la placa)
                tint = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(tint).rounded_rectangle((pad + Wc * k + 14, pad + 112, pad + Wc * (k + 1) - 14, pad + (PY1 - PY0) - 18), 26,
                                                       fill=(245, 165, 36, int(70 * lleno)))
                im.alpha_composite(tint)
                d = ImageDraw.Draw(im)
            disco(d, cx, cy, 30, lleno, k)
            d.text((cx, pad + 142), lab, font=fl, fill=OSC if lleno > 0 else (140, 146, 156, 255), anchor="mm")
            for j, ln in enumerate(desc.split("\n")):
                d.text((cx, pad + 188 + j * 36), ln, font=fd, fill=OSC if lleno > 0 else (160, 166, 176, 255), anchor="mm")
        pegar(lay, im, (PX0 + PX1) / 2, (PY0 + PY1) / 2, esc, e)
        return [(PX0, PY0, PX1, PY1)], subr

    render("PLACA_LLENA", CLIP_B, T0, T1, f,
           {"placa_px": [PX0, PY0, PX1, PY1], "hitos": [(h[0], h[2]) for h in hitos], "entra_s": t_placa})
    json.dump({"nombre": "PLACA_LLENA", "ref": "v04", "t0": 3.0, "t1": 8.0, "palabra": "semanas / mes / tercer mes", "t_palabra_nuestro": 0.52},
              open(SAL + "PLACA_LLENA/par.json", "w"), ensure_ascii=False)


# ------------------------------------------------------------------ 5. CAPITULO (clip B, tramo 10,54 «Por eso el tratamiento…»)
def capitulo():
    T0, T1 = 9.6, 13.2
    t_fade, t_placa0, t_placa1 = 10.45 - T0, 10.58 - T0, 11.65 - T0
    sub_b = [("menos", "zumbido.", 9.06 - T0, 9.32 - T0, 10.1 - T0),
             ("completo son", "3 meses.", 11.65 - T0, 12.0 - T0, 13.3 - T0)]
    f1 = font(POP_B, 230)
    f2 = font(POP_B, 111)

    def f(i, t, cab, lay, ctx):
        ytop = ctx["cab_med"][3] + 28
        subr = None
        if t < t_placa0 - 0.001 or t >= t_placa1:
            sub2(lay, sub_b, t, 540, ytop)
            subr = rect_sub(sub_b, t, 540, ytop)
        if t_fade <= t < t_placa0:  # fundido a blanco 4 cuadros
            a = ease_in_out((t - t_fade) / (t_placa0 - t_fade))
            lay.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(255 * a))))
        elif t_placa0 <= t < t_placa1:
            lay.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 255)))
            d = t - t_placa0
            e = ease_out(d / (7 * FR))
            a = clamp(d / (4 * FR))
            txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            dy = (1 - e) * 26
            ImageDraw.Draw(txt).text((540, 840 + dy), "1", font=f1, fill=ACE, anchor="mm")
            ImageDraw.Draw(txt).text((540, 1040 + dy), "TRATAMIENTO", font=f2, fill=OSC, anchor="mm")
            if a < 1:
                txt.putalpha(txt.getchannel("A").point(lambda v: int(v * a)))
            lay.alpha_composite(txt)
        return [], subr

    render("CAPITULO", CLIP_B, T0, T1, f,
           {"fundido_cuadros": 4, "placa_s": round(t_placa1 - t_placa0, 2), "placa_t": [round(t_placa0, 2), round(t_placa1, 2)],
            "linea_mas_larga_px": int(f2.getlength("TRATAMIENTO")), "ancho_pct": round(100 * f2.getlength("TRATAMIENTO") / W, 1)})
    json.dump({"nombre": "CAPITULO", "ref": "v11", "t0": 4.4, "t1": 7.9, "palabra": "tratamiento", "t_palabra_nuestro": round(10.86 - T0, 3)},
              open(SAL + "CAPITULO/par.json", "w"), ensure_ascii=False)


TODOS = {"STICKER_MARCA": sticker, "CONSTELACION": constelacion, "CHIPS": chips, "PLACA_LLENA": placa_llena, "CAPITULO": capitulo}
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "todos"
    for k, fn in TODOS.items():
        if a in ("todos", k):
            fn()
