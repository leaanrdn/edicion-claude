"""g3 (23-10) REVISION A FONDO de CONSTELACION · CHIPS · PLACA_LLENA · CAPITULO. Corre con .venv-voz\\Scripts\\python.exe.
Agrega a lo de replica_placas: JUMP CUTS reales (se sacan cuadros y audio en una pausa), vineta, zoom puntual, aperturas medidas a 30 fps
(REVELA con desenfoque, SECO, chips fantasma->solido), fundido a blanco de 3 cuadros, placa que se achica, split con panel oscuro.
Uso: g3_replica.py <NOMBRE|todos>"""
import sys, time, json, os, subprocess
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
import numpy as np, cv2
from replica_placas import *   # placas_lib + recursos_placas + helpers (zoom_frame, icono_color, CLIP_*, colores)

CREMA2 = (253, 247, 200, 255)  # medido en v02 (3 % mas brillante: 253,251,208) con compresion -> crema
FRs = 1 / FPS


# ------------------------------------------------------------------ motor con jump cuts
def exportar3(frames_gen, src, t0, t1, cortes, out):
    tmp = out + ".silent.mp4"
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    k = 0
    for fr in frames_gen:
        p.stdin.write(np.ascontiguousarray(fr).tobytes())
        k += 1
    p.stdin.close()
    p.wait()
    dur = k / FPS
    pts = [t0] + [x for c in sorted(cortes) for x in c] + [t1]
    segs = [(pts[i], pts[i + 1]) for i in range(0, len(pts), 2)]
    xf = 0.008
    parts, labs = [], []
    for j, (a, b) in enumerate(segs):
        f = f"[1:a]atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS"
        if j > 0:
            f += f",afade=t=in:d={xf}"
        if j < len(segs) - 1:
            f += f",afade=t=out:st={b - a - xf:.4f}:d={xf}"
        parts.append(f + f"[a{j}]")
        labs.append(f"[a{j}]")
    fc = ";".join(parts) + ";" + "".join(labs) + f"concat=n={len(segs)}:v=0:a=1,apad[a]"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", tmp, "-i", src, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", f"{dur:.3f}", out], check=True)
    os.remove(tmp)
    return dur


def render3(nombre, src, t0, t1, fn, extra, cortes_rel=(), zoom=None, base=None):
    """cortes_rel = [(a,b)] en segundos RELATIVOS a t0 (multiplos de 1/30). fn(i, t_nuevo, cab, lay, ctx) -> (rects, subr).
    zoom(t_nuevo) -> z >= 1,0. base(i, t, frame_bgr) -> frame_bgr (vineta, split...)."""
    ini = time.time()
    raw = leer_tramo(src, t0, t1)
    cut_idx = set()
    for a, b in cortes_rel:
        cut_idx.update(range(int(round(a * FPS)), int(round(b * FPS))))
    frames = [f for i, f in enumerate(raw) if i not in cut_idx]
    if zoom:
        frames = [zoom_frame(f, zoom(i * FRs)) for i, f in enumerate(frames)]
    cab = cajas_cabeza(frames)
    med = {"solape_cabeza_px2": 0.0, "solape_sub_px2": 0.0, "cuadros": len(frames), "cortes_s": [[round(a, 3), round(b, 3)] for a, b in cortes_rel]}
    ctx = {"cab_med": np.median(np.array(cab), 0), "cab": cab, "n": len(frames)}

    def gen():
        for i, f in enumerate(frames):
            t = i * FRs
            if base:
                f = base(i, t, f)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            rects, subr = fn(i, t, cab[i], lay, ctx)
            for r in rects:
                if inter(r, cab[i]) > 0:
                    med.setdefault("solape_por_rect", {}).setdefault(str([int(v) for v in r]), []).append([i, [int(v) for v in cab[i]]])
                med["solape_cabeza_px2"] += inter(r, cab[i])
                med["solape_sub_px2"] += inter(r, subr)
            yield compuesto(f, lay)

    carpeta = SAL + nombre + "/"
    os.makedirs(carpeta, exist_ok=True)
    dur = exportar3(gen(), src, t0, t1, [(t0 + a, t0 + b) for a, b in cortes_rel], carpeta + "nuestro.mp4")
    med.update({"segundos_cpu": round(time.time() - ini, 1), "duracion_s": round(dur, 3), "cabeza_mediana": [int(v) for v in ctx["cab_med"]]})
    med.update(extra)
    json.dump(med, open(carpeta + "medidas.json", "w", encoding="utf8"), indent=1, ensure_ascii=False, default=float)
    print(nombre, {k: med[k] for k in ("solape_cabeza_px2", "solape_sub_px2", "segundos_cpu", "duracion_s")})


def mk_tn(cortes_rel):
    def tn(ts):
        return ts - sum(min(b, ts) - a for a, b in cortes_rel if ts > a)
    return tn


def capa(txt, fnt, color, y, track=0.0, sombra=(6, 150, 4), x=540):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    w = texto_track(L, (x, y), txt, fnt, color, track=track, sombra=sombra)
    return L, w


def alpha_blur(L, a, blur=0.0):
    if blur > 0.2:
        L = L.filter(ImageFilter.GaussianBlur(blur))
    if a < 1:
        L = L.copy()
        L.putalpha(L.getchannel("A").point(lambda v: int(v * clamp(a))))
    return L


def vineta(f, y0=1150, amax=0.72):
    """oscurece de abajo (estimado de la tira v11: bajo el pecho casi negro)."""
    ys = np.arange(H, dtype=np.float32)
    s = np.clip((ys - y0) / (H - y0), 0, 1)
    a = amax * (s * s * (3 - 2 * s))
    return (f.astype(np.float32) * (1 - a)[:, None, None]).astype(np.uint8)


def sstep(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


# ============================================================ CONSTELACION (ref v02 56,2-62,9)
def constelacion3():
    T0, T1 = 20.3, 27.0
    CUT = [(32, 35), (55, 58), (84, 86), (106, 108), (125, 127), (147, 149), (169, 172)]  # cuadros relativos; todas en pausas (RMS < 46 dB)
    cr = [(a / FPS, b / FPS) for a, b in CUT]
    tn = mk_tn(cr)
    FOT = SAL + "CONSTELACION/_fotos/"
    # (texto, caja, foto, t_card nuevo)  -- v02: cada card entra SECA en el cuadro del jump cut (+1 cuadro); selenio: en su palabra
    t_cut = [tn(a) + FRs for a, b in cr[:6]]
    cartas = [("melisa", (30, 30, 235, 410), None, t_cut[0]),
              ("ginkgo biloba", (320, 20, 590, 365), "ginkgo.png", t_cut[1]),
              ("B6", (700, 20, 970, 365), "b6.png", t_cut[2]),
              ("B9", (862, 470, 1072, 830), "b9.png", t_cut[3]),
              ("B12", (8, 470, 205, 830), "b12.png", t_cut[4]),
              ("vitamina C", (30, 1160, 400, 1640), "vitc.png", t_cut[5]),
              ("selenio", (640, 1250, 1020, 1700), None, tn(5.95))]
    imgs = []
    for txt, (x0, y0, x1, y1), foto, _ in cartas:
        w, h = x1 - x0, y1 - y0
        if foto:
            im = Image.open(FOT + foto).convert("RGB")
            s = max(w / im.width, h / im.height)
            im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
            l, t_ = (im.width - w) // 2, (im.height - h) // 2
            im = im.crop((l, t_, l + w, t_ + h)).convert("RGBA")
        else:
            im = Image.new("RGBA", (w, h), (36, 42, 52, 255))
            ImageDraw.Draw(im).text((w / 2, h / 2), txt, font=vfont(MONT, 52, 800), fill=CREMA2, anchor="mm")
        imgs.append(im)
    pxs = fit_px(lambda p: vfont(MONT, p, 700), "hacer", 146)
    fs = vfont(MONT, pxs, 700)
    # bloques: (renglones [[(palabra, t_onset_orig)]], t_ini_orig, t_fin_orig) ; el bloque sale SECO en el jump cut y el siguiente entra 1-2 cuadros despues
    bloques = [([[("con", .10), ("7", .32), ("activos:", .58)]], .10, CUT[0][0] / FPS),
               ([[("melisa,", 1.24), ("ginkgo", 1.947), ("biloba,", 2.34)]], 1.24, CUT[2][0] / FPS),
               ([[("B6,", 2.89), ("B9,", 3.614), ("B12,", 4.284)]], 2.89, CUT[5][0] / FPS),
               ([[("vitamina", 4.97), ("C", 5.40)], [("y", 5.722), ("selenio", 5.95)]], 4.97, 7.0)]
    B = [(([[(w, tn(t)) for w, t in ln] for ln in lns]), tn(a), tn(b)) for lns, a, b in bloques]
    FADE = 0.25   # v02: 8 cuadros, alfa lineal, SIN desenfoque ni desplazamiento (medido a 30 fps)
    ystart = {}

    def f(i, t, cab, lay, ctx):
        subr = None
        for k, (lns, a, b) in enumerate(B):
            if a <= t < b:
                if k not in ystart:
                    ystart[k] = cab[1] + 80          # v02: el sub sigue a la cabeza de CADA bloque
                yy = ystart[k] - (len(lns) - 1) * pxs * 0.62
                for r, ln in enumerate(lns):
                    full = " ".join(w for w, _ in ln)
                    x = 540 - fs.getlength(full) / 2
                    for w, tw in ln:
                        al = clamp((t - tw) / FADE)
                        if al > 0:
                            y_ = yy + r * pxs * 1.25
                            Lw = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                            sh = Image.new("L", (W, H), 0)
                            ImageDraw.Draw(sh).text((x, y_ + 3), w, font=fs, fill=255, anchor="lm")
                            sh = sh.filter(ImageFilter.GaussianBlur(5)).point(lambda v: v * 110 // 255)
                            S = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                            S.putalpha(sh)
                            Lw.alpha_composite(S)
                            ImageDraw.Draw(Lw).text((x, y_), w, font=fs, fill=CREMA2, anchor="lm")
                            lay.alpha_composite(alpha_blur(Lw, al))
                        x += fs.getlength(w + " ")
                wmax = max(fs.getlength(" ".join(w for w, _ in ln)) for ln in lns)
                subr = (540 - wmax / 2, yy - pxs / 2, 540 + wmax / 2, yy + pxs * 1.25 * (len(lns) - 1) + pxs / 2)
                break
        rects = []
        for im, (txt, bx, foto, tc) in zip(imgs, cartas):
            if t >= tc:   # SECA, nadie sale
                lay.alpha_composite(im, (bx[0], bx[1]))
                rects.append(bx)
        return rects, subr

    z1 = tn(cr[0][0]) + 0.0   # v02: el 1.er jump cut trae un reencuadre x1,0228 (ORB sobre el fondo), el resto son saltos de posicion
    render3("CONSTELACION", CLIP_C, T0, T1, f,
            {"px_sub": pxs, "cards": [(c[0], round(c[3], 3), "FOTO" if c[2] else "TEXTO (sin imagen real)") for c in cartas], "zoom_1er_corte": 1.0228},
            cortes_rel=cr, zoom=lambda t: 1.0228 if t >= z1 else 1.0)
    dur = json.load(open(SAL + "CONSTELACION/medidas.json"))["duracion_s"]
    json.dump({"nombre": "CONSTELACION", "ref": "v02", "t0": 56.2, "t1": round(56.2 + dur, 2), "palabra": "melisa (1.ª card) … selenio",
               "t_palabra_nuestro": round(tn(1.24), 3)}, open(SAL + "CONSTELACION/par.json", "w"), ensure_ascii=False)


# ============================================================ CHIPS (ref v11 3,13-4,77)
def chips3():
    T0, T1 = 4.10, 6.95   # termina en el silencio del fin de la frase (23-10)
    pxs = fit_px(lambda p: vfont(INTER, p, 800), "estas tres", 330)
    fs = vfont(INTER, pxs, 800)
    TRK = -0.03 * pxs
    # v11: 1.er bloque de la frase = REVELA con desenfoque (5 cuadros); los demas bloques = SECO
    blocks = [("oído,", 3.58, 4.40, 0), ("estas son", 4.48, 4.76, 1), ("tres razones", 4.76, 5.42, 0), ("para probar", 5.42, 6.06, 0), ("algo distinto", 6.06, 7.0, 0)]
    t_z = 4.48 - T0           # arranca la frase = punch-in x1,085 en 10 cuadros ease-out (v11 3,13-3,43, ORB)
    t_in = [t_z + 0.14, t_z + 0.14 + 0.37, t_z + 0.14 + 0.77]
    CH, gap, cy = 192, 36, 1327
    xs = [540 - (CH + gap), 540, 540 + (CH + gap)]
    base_, pad = card_img(CH, CH, fill=(255, 255, 255, 252), radius=44)
    ic = [icono_color(n, 116) for n in ("oido", "gota", "luna")]
    chip_ims = []
    for k in range(3):
        im = base_.copy()
        im.alpha_composite(ic[k], (pad + (CH - 116) // 2, pad + (CH - 116) // 2))
        chip_ims.append(im)

    def f(i, t, cab, lay, ctx):
        subr = None
        for txt, a, b, first in blocks:
            if a - T0 <= t < b - T0:
                L, w = capa(txt, fs, BLANCO, 1180, track=TRK, sombra=(6, 160, 4))
                if first:
                    d = (t - (a - T0)) / (5 * FRs)
                    L = alpha_blur(L, clamp(d), (1 - clamp(d)) * 6)
                lay.alpha_composite(L)
                subr = (540 - w / 2, 1180 - pxs / 2, 540 + w / 2, 1180 + pxs / 2)
                break
        rects = []
        for k in range(3):
            d = t - t_in[k]
            if d < 0:
                continue
            a = clamp(d / (6 * FRs))                     # v11: alfa 0 -> 1 en 6 cuadros
            bl = (1 - clamp(d / (8 * FRs))) * 8           # desenfoque 8 px -> 0 en 8 cuadros
            esc = 0.88 + 0.12 * ease_out(d / (8 * FRs))   # escala 0,88 -> 1,0
            S = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            pegar(S, chip_ims[k], xs[k], cy, esc, 1.0)
            lay.alpha_composite(alpha_blur(S, a, bl))
            rects.append((xs[k] - CH / 2, cy - CH / 2, xs[k] + CH / 2, cy + CH / 2))
        return rects, subr

    def zoom(t):
        return 1.0 + 0.085 * ease_out((t - t_z) / (10 * FRs)) if t >= t_z else 1.0

    render3("CHIPS", CLIP_E, T0, T1, f,
            {"px_sub": pxs, "chip_px": CH, "gap": gap, "centro_y": cy, "entradas_s": [round(x, 3) for x in t_in], "t_tres": round(4.76 - T0, 3),
             "zoom_pico": 1.085, "vineta_amax": 0.72},
            zoom=zoom, base=lambda i, t, fr: vineta(fr))
    dur = json.load(open(SAL + "CHIPS/medidas.json"))["duracion_s"]
    json.dump({"nombre": "CHIPS", "ref": "v11", "t0": 3.13, "t1": round(3.13 + dur, 2), "palabra": "tres", "t_palabra_nuestro": round(4.76 - T0, 3)},
              open(SAL + "CHIPS/par.json", "w"), ensure_ascii=False)


# ============================================================ PLACA_LLENA (ref v04 3,0-11,0)
def placa_llena3():
    T0, T1 = 0.0, 10.05   # fin de la frase «…menos zumbido.» (silencio 10,03)
    CUT = [(115, 118), (182, 185)]    # 3,83-3,93 y 6,07-6,17 s: pausas (silencedetect 3,77-4,12 y 6,00-6,19); ref: jump cuts en 6,9 y 9,4 (plano fijo)
    cr = [(a / FPS, b / FPS) for a, b in CUT]
    tn = mk_tn(cr)
    pxs = fit_px(lambda p: font(POP_SB, p), "la gente", 240)
    fs = vfont(POP_SB, pxs, 600) if False else font(POP_SB, pxs)
    ob = [("a las dos", 0.0, 0.52, 0), ("semanas", 0.52, 0.92, 1), ("lo primero", 0.92, 1.42, 0), ("que notás", 1.42, 2.16, 0),
          ("es que", 2.16, 2.54, 0), ("descansás", 2.54, 3.06, 0), ("mucho mejor", 3.06, 4.28, 0), ("al mes", 4.28, 4.56, 1),
          ("afloja", 4.56, 5.26, 0), ("la molestia", 5.26, 6.04, 0), ("y al", 6.04, 6.5, 0), ("tercer mes", 6.5, 7.28, 1),
          ("la mayoría", 7.28, 7.92, 0), ("convive", 7.92, 8.42, 0), ("con mucho", 8.42, 9.06, 0), ("menos zumbido.", 9.06, 11.0, 0)]
    blocks = [(tx, tn(a), tn(b), ac) for tx, a, b, ac in ob]
    # v04: rejilla 4 col x 4 filas sobre la pantalla; el texto de cada celda (tiny, Poppins Medium oscuro, arriba-izquierda) entra 1 cuadro despues del sub
    # con fundido de 3 cuadros, sin movimiento ni desenfoque.
    TX0, TY0, TX1, TY1 = 150, 1330, 930, 1730
    cols, filas = 4, 4
    cw, rh = (TX1 - TX0) / cols, (TY1 - TY0) / filas
    ftab = font(FONTS + "Poppins/Poppins-Medium.ttf", 27) if os.path.exists(FONTS + "Poppins/Poppins-Medium.ttf") else font(POP_SB, 26)
    celdas = {(0, 0): ("2 semanas", 0.52), (0, 1): ("1 mes", 4.32), (0, 2): ("3 meses", 7.0),
              (1, 0): ("descansás mejor", 2.54), (1, 1): ("afloja la molestia", 4.56), (1, 2): ("convive con menos zumbido", 7.92)}
    celdas = {k: (tx, tn(t) + FRs) for k, (tx, t) in celdas.items()}
    tabla = Image.new("RGBA", (TX1 - TX0 + 40, TY1 - TY0 + 40), (0, 0, 0, 0))
    td = ImageDraw.Draw(tabla)
    td.rectangle((20, 20, 20 + TX1 - TX0, 20 + TY1 - TY0), fill=(200, 197, 211, 235))
    for r in range(filas + 1):
        td.line([(20, 20 + r * rh), (20 + TX1 - TX0, 20 + r * rh)], fill=(20, 20, 24, 255), width=2)
    for c in range(cols + 1):
        td.line([(20 + c * cw, 20), (20 + c * cw, 20 + TY1 - TY0)], fill=(20, 20, 24, 255), width=2)

    def f(i, t, cab, lay, ctx):
        ysub = ctx["cab_med"][1] - 100
        subr = None
        for txt, a, b, ac in blocks:
            if a <= t < b:
                L, w = capa(txt, fs, CELESTE if ac else BLANCO, ysub, track=0, sombra=(6, 150, 3))
                lay.alpha_composite(L)   # SECO (v04, medido a 30 fps: «dices» -> «"te cuento"» en 1 cuadro)
                subr = (540 - w / 2, ysub - pxs / 2, 540 + w / 2, ysub + pxs / 2)
                break
        T = tabla.copy()
        for (r, c), (txt, tw) in celdas.items():
            al = clamp((t - tw) / (3 * FRs))
            if al > 0:
                Lc = Image.new("RGBA", T.size, (0, 0, 0, 0))
                dc = ImageDraw.Draw(Lc)
                words = txt.split(" ")
                lines = [txt] if len(txt) <= 13 else [" ".join(words[:len(words) // 2 + len(words) % 2]), " ".join(words[len(words) // 2 + len(words) % 2:])]
                for j, ln in enumerate(lines):
                    dc.text((20 + c * cw + 16, 20 + r * rh + 12 + j * 30), ln, font=ftab, fill=(40, 40, 48, int(255 * al)), anchor="lt")
                T.alpha_composite(Lc)
        lay.alpha_composite(T, (TX0 - 20, TY0 - 20))
        return [(TX0, TY0, TX1, TY1)], subr

    render3("PLACA_LLENA", CLIP_B, T0, T1, f,
            {"px_sub": pxs, "tabla_px": [TX0, TY0, TX1, TY1], "rejilla": [cols, filas], "celdas_s": {f"{k[0]}-{k[1]}": round(v[1], 3) for k, v in celdas.items()}},
            cortes_rel=cr)
    dur = json.load(open(SAL + "PLACA_LLENA/medidas.json"))["duracion_s"]
    json.dump({"nombre": "PLACA_LLENA", "ref": "v04", "t0": 3.0, "t1": round(3.0 + dur, 2), "palabra": "semanas / mes / tercer mes", "t_palabra_nuestro": 0.52},
              open(SAL + "PLACA_LLENA/par.json", "w"), ensure_ascii=False)


# ============================================================ CAPITULO (ref v11 4,4-7,9)
def capitulo3():
    T0, T1 = 9.6, 13.1
    pxs = fit_px(lambda p: vfont(INTER, p, 800), "estas tres", 330)
    fs = vfont(INTER, pxs, 800)
    TRK = -0.03 * pxs
    t_f0 = 10.20 - T0                      # v11: la placa entra al terminar la frase, ANTES de decir el nombre
    t_p0 = t_f0 + 3 * FRs                  # fundido a blanco = 3 cuadros (4,767-4,833), lavado mas fuerte abajo
    t_p1 = t_p0 + 29 * FRs                 # placa 0,97 s (4,867-5,80)
    txt = "1. Tratamiento"
    px_fin = fit_px(lambda p: vfont(INTER, p, 800), txt, int(0.60 * W))
    fp_fin = px_fin
    prod = Image.open(PRODUCTO).convert("RGBA")
    ph = 480
    prod = prod.resize((int(prod.width * ph / prod.height), ph), Image.LANCZOS)
    PANEL = 740
    # v11 split: panel oscuro arriba (0-740), a-roll debajo a escala 1,0 con la cabeza empezando ~y 850, sub justo arriba del pelo (y ≈ 773)
    sub_pre = [("zumbido.", 9.0, 10.15)]
    sub_post = [("tratamiento completo", t_p1 + T0, 11.70), ("son 3 meses.", 11.70, 14.0)]

    def base(i, t, fr):
        if t < t_p1:
            return vineta(fr)
        dy = int(850 - base.cm)
        out = np.full_like(fr, 0)
        out[:, :] = (28, 16, 13)   # BGR de (13,16,28)
        src = fr
        if dy > 0:
            out[dy:, :] = src[:H - dy, :]
        else:
            out[:dy if dy else H, :] = src[-dy:, :][:H + dy]
        out[:PANEL, :] = (28, 16, 13)
        po = Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB)).convert("RGBA")
        po.alpha_composite(prod, ((W - prod.width) // 2, (PANEL - prod.height) // 2))
        return cv2.cvtColor(np.array(po.convert("RGB")), cv2.COLOR_RGB2BGR)

    def f(i, t, cab, lay, ctx):
        base.cm = ctx["cab_med"][1]
        subr = None
        if t < t_f0 or t >= t_p1:
            lista = sub_pre if t < t_f0 else sub_post
            for s_, a, b in lista:
                if a - T0 <= t < b - T0:
                    y = 1180 if t < t_f0 else 773
                    L, w = capa(s_, fs, BLANCO, y, track=TRK, sombra=(6, 160, 4))
                    lay.alpha_composite(L)     # SECO (v11: los bloques tras el 1.o entran en 1 cuadro)
                    subr = (540 - w / 2, y - pxs / 2, 540 + w / 2, y + pxs / 2)
                    break
        if t_f0 <= t < t_p0:                   # lavado: 3 cuadros, alfa 0,32 / 0,7 / 1,0 y mas fuerte abajo
            k = int((t - t_f0) / FRs + 1e-6)
            a0 = [0.32, 0.7, 1.0][min(k, 2)]
            g = np.clip(a0 * (0.6 + 0.8 * np.arange(H) / H), 0, 1)
            veil = np.zeros((H, W, 4), np.uint8)
            veil[..., :3] = 255
            veil[..., 3] = (g * 255).astype(np.uint8)[:, None]
            lay.alpha_composite(Image.fromarray(veil))
        elif t_p0 <= t < t_p1:
            lay.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 255)))
            d = t - t_p0
            esc = 1 / 0.84 - (1 / 0.84 - 1) * (1 - (1 - clamp(d / 0.93)) ** 2.5)   # v11: texto 450 -> 377 px (x1,19 -> 1,0), ease-out
            fpx = vfont(INTER, int(round(px_fin * esc)), 800)
            al = clamp(0.5 + 0.5 * d / (2 * FRs))   # gris -> negro en 2 cuadros
            T = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            texto_track(T, (540, 960), txt, fpx, (17, 17, 17, 255), track=-0.04 * fpx.size, sombra=(0, 0, 0))
            lay.alpha_composite(alpha_blur(T, al))
        return [], subr

    render3("CAPITULO", CLIP_B, T0, T1, f,
            {"px_sub": pxs, "px_placa_final": px_fin, "ancho_placa_final_pct": 60, "fundido_cuadros": 3, "placa_t": [round(t_p0, 3), round(t_p1, 3)],
             "panel_px": PANEL, "vineta_amax": 0.72}, base=base)
    json.dump({"nombre": "CAPITULO", "ref": "v11", "t0": 4.4, "t1": 7.9, "palabra": "tratamiento", "t_palabra_nuestro": round(10.86 - T0, 3)},
              open(SAL + "CAPITULO/par.json", "w"), ensure_ascii=False)


TODOS3 = {"CONSTELACION": constelacion3, "CHIPS": chips3, "PLACA_LLENA": placa_llena3, "CAPITULO": capitulo3}
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "todos"
    for k, fn in TODOS3.items():
        if a in ("todos", k):
            fn()
