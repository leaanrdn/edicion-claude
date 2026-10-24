"""g12 (23-10) PLACA_LLENA + CAPITULO. .venv-voz. Uso: g12_placas.py PLACA_LLENA|CAPITULO|todos
- PLACA_LLENA: tabla SOLO con las celdas que se usan (3 columnas x [encabezado + 1 fila]), caja <= 75 % del ancho (810 px), texto Poppins Medium
  54 px («l» de 40 px = piso de la casa; Poppins es mas ancha que Inter -> queda en 40), partido en 2 renglones DENTRO de su celda, nada se sale;
  fondo blanco + texto neutro (paleta blanco + 1 acento = el celeste del sub). Sin puntuacion final en el sub.
- CAPITULO: sub sin «.» final; el blanco de la placa sale neutro: el mp4 se codifica con la matriz BT.709 etiquetada (antes BT.601 sin etiqueta
  -> el blanco 255 salia 251,253,250, verdoso)."""
import sys
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
import g3_replica as G
from g3_replica import *


def exportar12(frames_gen, src, t0, t1, cortes, out):
    tmp = out + ".silent.mp4"
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709",
                          "-color_trc", "bt709", "-color_range", "tv",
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
    xfd = 0.008
    parts, labs = [], []
    for j, (a, b) in enumerate(segs):
        f = f"[1:a]atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS"
        if j > 0:
            f += f",afade=t=in:d={xfd}"
        if j < len(segs) - 1:
            f += f",afade=t=out:st={b - a - xfd:.4f}:d={xfd}"
        parts.append(f + f"[a{j}]")
        labs.append(f"[a{j}]")
    fc = ";".join(parts) + ";" + "".join(labs) + f"concat=n={len(segs)}:v=0:a=1,apad[a]"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", tmp, "-i", src, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", f"{dur:.3f}", out], check=True)
    os.remove(tmp)
    return dur


G.exportar3 = exportar12


YSUB = 366
HALO_A = 0.9


def placa_llena12():
    T0, T1 = 0.0, 10.05
    CUT = [(115, 118), (182, 185)]
    cr = [(a / FPS, b / FPS) for a, b in CUT]
    tn = mk_tn(cr)
    pxs = fit_px(lambda p: font(POP_SB, p), "la gente", 240)
    fs = font(POP_SB, pxs)
    ob = [("a las dos", 0.0, 0.52, 0), ("semanas", 0.52, 0.92, 1), ("lo primero", 0.92, 1.42, 0), ("que notás", 1.42, 2.16, 0),
          ("es que", 2.16, 2.54, 0), ("descansás", 2.54, 3.06, 0), ("mucho mejor", 3.06, 4.28, 0), ("al mes", 4.28, 4.56, 1),
          ("afloja", 4.56, 5.26, 0), ("la molestia", 5.26, 6.04, 0), ("y al", 6.04, 6.5, 0), ("tercer mes", 6.5, 7.28, 1),
          ("la mayoría", 7.28, 7.92, 0), ("convive", 7.92, 8.42, 0), ("con mucho", 8.42, 9.06, 0), ("menos zumbido", 9.06, 11.0, 0)]
    blocks = [(tx, tn(a), tn(b), ac) for tx, a, b, ac in ob]
    # tabla 3 x 2, caja 795 x 288 (<= 810 = 75 % del ancho), columnas segun la palabra mas larga de cada una
    fT = font(FONTS + "Poppins/Poppins-Medium.ttf", 54)           # «l» = 40 px (piso de la casa)
    # g13: TODAS las celdas con 2 renglones (encabezado «2 / semanas», «1 / mes», «3 / meses»), texto CENTRADO en su celda (horizontal y vertical),
    # aire interno >= 14 px por lado, cada fila con el texto alineado igual
    PADX, LEAD, PADY = 14, 64, 20
    TRK = -1.5      # interletra apretada 1,5 px para que la tabla quepa en 810 px (75 %) con la «l» en 40 px

    def tw(ln):
        return sum(fT.getlength(ch) for ch in ln) + TRK * (len(ln) - 1)

    def draw_c(dc, cx, cy, ln, fill):
        x = cx - tw(ln) / 2
        for ch in ln:
            dc.text((x, cy), ch, font=fT, fill=fill, anchor="lm")
            x += fT.getlength(ch) + TRK
    celdas = {(0, 0): (["2", "semanas"], 0.52), (0, 1): (["1", "mes"], 4.32), (0, 2): (["3", "meses"], 7.0),
              (1, 0): (["mejor", "descanso"], 2.54), (1, 1): (["menos", "molestia"], 4.56), (1, 2): (["menos", "zumbido"], 7.92)}
    cols_w = [int(round(max(tw(ln) for (r_, c_), (ls, _) in celdas.items() if c_ == c for ln in ls))) + 2 * PADX for c in range(3)]
    rows_h = [2 * LEAD + 2 * PADY, 2 * LEAD + 2 * PADY]
    TW, TH = sum(cols_w), sum(rows_h)
    assert TW <= 810, TW
    TX0 = (W - TW) // 2
    TY0 = 1390
    print("columnas", cols_w, "tabla", TW, "x", TH)
    celdas = {k: (ls, tn(t) + FRs) for k, (ls, t) in celdas.items()}
    tabla = Image.new("RGBA", (TW + 40, TH + 40), (0, 0, 0, 0))
    td = ImageDraw.Draw(tabla)
    td.rectangle((20, 20, 20 + TW, 20 + TH), fill=(255, 255, 255, 240))
    yy = 20
    for r in range(3):
        td.line([(20, yy), (20 + TW, yy)], fill=(120, 120, 126, 255), width=2)
        if r < 2:
            yy += rows_h[r]
    xx = 20
    for c in range(4):
        td.line([(xx, 20), (xx, 20 + TH)], fill=(120, 120, 126, 255), width=2)
        if c < 3:
            xx += cols_w[c]
    xs0 = [20 + sum(cols_w[:c]) for c in range(3)]
    ys0 = [20 + sum(rows_h[:r]) for r in range(2)]

    def f(i, t, cab, lay, ctx):
        ysub = YSUB   # g13: entre la lampara (mueble hasta y~300 + 30) y el pelo; fijo, no cruza el brillo
        subr = None
        for txt, a, b, ac in blocks:
            if a <= t < b:
                L, w = capa(txt, fs, CELESTE if ac else BLANCO, ysub, track=0, sombra=(6, 150, 3))
                al_ = np.array(L.getchannel("A"))
                m_ = cv2.dilate((al_ > 120).astype(np.uint8) * 255, np.ones((17, 17), np.uint8))
                m_ = cv2.GaussianBlur(m_, (0, 0), 13).astype(np.float32) / 255
                halo = np.zeros((H, W, 4), np.uint8)
                halo[..., 3] = np.clip(m_ * HALO_A * 255, 0, 255).astype(np.uint8)
                lay.alpha_composite(Image.fromarray(halo))   # g13: sombreado suave oscuro bajo el sub (contraste >= 4,5 sobre la madera iluminada)
                lay.alpha_composite(L)
                subr = (540 - w / 2, ysub - pxs / 2, 540 + w / 2, ysub + pxs / 2)
                break
        T = tabla.copy()
        for (r, c), (ls, tw) in celdas.items():
            al = clamp((t - tw) / (3 * FRs))
            if al > 0:
                Lc = Image.new("RGBA", T.size, (0, 0, 0, 0))
                dc = ImageDraw.Draw(Lc)
                for j, ln in enumerate(ls):
                    draw_c(dc, xs0[c] + cols_w[c] / 2, ys0[r] + rows_h[r] / 2 + (j - 0.5) * LEAD, ln, (28, 28, 32, int(255 * al)))
                T.alpha_composite(Lc)
        lay.alpha_composite(T, (TX0 - 20, TY0 - 20))
        return [(TX0, TY0, TX0 + TW, TY0 + TH)], subr

    render3("PLACA_LLENA", CLIP_B, T0, T1, f,
            {"px_sub": pxs, "tabla_px": [TX0, TY0, TX0 + TW, TY0 + TH], "rejilla": [3, 2], "px_celda": 54, "l_alto_px": 40,
             "celdas_s": {f"{k[0]}-{k[1]}": round(v[1], 3) for k, v in celdas.items()}}, cortes_rel=cr)
    dur = json.load(open(SAL + "PLACA_LLENA/medidas.json"))["duracion_s"]
    json.dump({"nombre": "PLACA_LLENA", "ref": "v04", "t0": 3.0, "t1": round(3.0 + dur, 2), "palabra": "semanas / mes / tercer mes", "t_palabra_nuestro": 0.52},
              open(SAL + "PLACA_LLENA/par.json", "w"), ensure_ascii=False)


def capitulo12():
    T0, T1 = 9.6, 13.1
    pxs = fit_px(lambda p: vfont(INTER, p, 800), "estas tres", 330)
    fs = vfont(INTER, pxs, 800)
    TRK = -0.03 * pxs
    t_f0 = 10.20 - T0
    t_p0 = t_f0 + 3 * FRs
    t_p1 = t_p0 + 29 * FRs
    txt = "1. Tratamiento"
    px_fin = fit_px(lambda p: vfont(INTER, p, 800), txt, int(0.60 * W))
    prod = Image.open(PRODUCTO).convert("RGBA")
    ph = 480
    prod = prod.resize((int(prod.width * ph / prod.height), ph), Image.LANCZOS)
    PANEL = 740
    sub_pre = [("zumbido", 9.0, 10.15)]
    sub_post = [("tratamiento completo", t_p1 + T0, 11.70), ("son 3 meses", 11.70, 14.0)]

    def base(i, t, fr):
        if t < t_p1:
            return vineta(fr)
        dy = int(850 - base.cm)
        out = np.full_like(fr, 0)
        out[:, :] = (28, 16, 13)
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
                    lay.alpha_composite(L)
                    subr = (540 - w / 2, y - pxs / 2, 540 + w / 2, y + pxs / 2)
                    break
        if t_f0 <= t < t_p0:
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
            esc = 1 / 0.84 - (1 / 0.84 - 1) * (1 - (1 - clamp(d / 0.93)) ** 2.5)
            fpx = vfont(INTER, int(round(px_fin * esc)), 800)
            al = clamp(0.5 + 0.5 * d / (2 * FRs))
            T = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            texto_track(T, (540, 960), txt, fpx, (17, 17, 17, 255), track=-0.04 * fpx.size, sombra=(0, 0, 0))
            lay.alpha_composite(alpha_blur(T, al))
        return [], subr

    render3("CAPITULO", CLIP_B, T0, T1, f,
            {"px_sub": pxs, "px_placa_final": px_fin, "ancho_placa_final_pct": 60, "fundido_cuadros": 3, "placa_t": [round(t_p0, 3), round(t_p1, 3)],
             "panel_px": PANEL, "vineta_amax": 0.72}, base=base)
    json.dump({"nombre": "CAPITULO", "ref": "v11", "t0": 4.4, "t1": 7.9, "palabra": "tratamiento", "t_palabra_nuestro": round(10.86 - T0, 3)},
              open(SAL + "CAPITULO/par.json", "w"), ensure_ascii=False)


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "todos"
    if a in ("todos", "PLACA_LLENA"):
        placa_llena12()
    if a in ("todos", "CAPITULO"):
        capitulo12()
