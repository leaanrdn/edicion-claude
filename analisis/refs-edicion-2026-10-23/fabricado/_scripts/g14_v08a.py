"""G6 (23-10) · v08a rehecha capa por capa (ref v08 0,0-2,7): cartel 2 renglones con color por luminancia + reflow a 1 renglon,
asentado de camara 1,04->1,0, sub karaoke en caja, 3 TARJETAS-VIDEO reales del founder. Uso: g6_v08a.py. Python: .venv-voz."""
import sys
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from lote4 import *
from g6_cards import *

VERDE_T = (8, 26, 17)        # g13: SOLO el titulo «ESCUCHAR» (las tarjetas usan su copia en g6_cards): contraste >= 4,5 sobre la madera


def _lin(c):
    c = np.asarray(c, np.float32) / 255
    return np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _L(rgb):
    l = _lin(rgb)
    return 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]


CT = []
NAME = 'v08a_CARTEL-DETRAS'
T0, DUR = 5.10, 3.00        # g10: fin de «...en el oído» (silencio 8,00-8,12; la voz termina en 8,00)
SETTLE = [1.040, 1.033, 1.027, 1.022, 1.017, 1.012, 1.008, 1.006, 1.004, 1.002, 1.001]   # ORB sobre la ref (escala vs cuadro 2,0 s)


def zoom_img(a, s):
    if abs(s - 1) < 1e-4:
        return a
    M = np.float32([[s, 0, W / 2 * (1 - s)], [0, s, H / 2 * (1 - s)]])
    return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR)


def build():
    P, _ = hair_top(T0, DUR)
    mm = mask_mean(T0, DUR)
    # G10 (regla Leandro 23-10, texto DETRAS de la cabeza): <= 8 caracteres por renglón, palabras que se DICEN y entran cuando se dicen:
    # «PRENDIDA» (8, dicha 5,04 = cuadro 0) y «PORQUE» (6, dicha 5,54 = u 0,41)
    # G12: UN renglón con la palabra CLAVE «ESCUCHAR» (8 car.), que entra cuando se dice (6,64 -> 2 cuadros antes), con la cabeza
    # tapando como máximo el tercio de abajo de las letras (baseline = pelo + cap/3).
    L1 = 'ESCUCHAR'
    sz = fit_size(IS_REG, L1, 0.85 * W)
    f = ImageFont.truetype(IS_REG, sz)
    cap = cap_h(f)
    if cap > 160:
        sz = int(sz * 160 / cap)
        f = ImageFont.truetype(IS_REG, sz)
        cap = cap_h(f)
    b1 = P + int(cap / 3)
    l1 = Line(L1, f, W / 2, b1)
    cy1 = b1 - cap / 2
    sf = 1.0
    U_IN = (6.64 - 0.08 - T0) - 2 / FPS
    print('P', P, 'sz', sz, 'cap', cap, 'b1', b1, 'U_IN', U_IN)

    # sub karaoke caja (igual que antes: Crimson Pro 66, caja #1F4032, y=1360)
    # G14: SUB GRANDE nuestro = 85 px de tinta del ascendente «lhk» (texto_estandar.fs_para_asc), ancho de frase <= 784 px
    import importlib.util
    sp = importlib.util.spec_from_file_location('texto_estandar', 'C:/Users/user/Downloads/EdicionClaude/scripts/comun/texto_estandar.py')
    te = importlib.util.module_from_spec(sp); sp.loader.exec_module(te)
    TTF = FD + 'CrimsonPro/CrimsonPro[wght].ttf'
    FS = te.fs_para_asc(TTF, 85)
    fs = ImageFont.truetype(TTF, FS)
    try:
        fs.set_variation_by_axes([400])
    except Exception:
        pass
    ph = [words_range(5.04, 5.96 + 0.3)[:3], words_range(6.24, 6.64 + 0.3)[:3], words_range(7.08, 7.7)[:3], words_range(7.7, 9)[:2]]
    ph = [p for p in ph if p]
    for i, p in enumerate(ph):                      # menos palabras por frase, nunca letra mas chica
        while len(p) > 1 and fs.getlength(' '.join(w[0] for w in p)) > 784:
            p = p[:-1]
        ph[i] = p
    print('SUB fs', FS, 'asc lhk px', round(te.asc_px(TTF, FS), 1), 'frases', [' '.join(w[0] for w in p) for p in ph],
          'anchos', [round(fs.getlength(' '.join(w[0] for w in p))) for p in ph])
    kk = 85 / te.asc_px(TTF, 66)                     # padding proporcional al tamano viejo (26 / 14 a fs 66)
    padx, pady = int(round(26 * kk)), int(round(14 * kk))
    ASC_, DESC_ = fs.getmetrics()
    Y_SUB = int(round(1327 + 32 + ASC_ * 0.62 + pady))   # tope de la caja = fondo de tarjetas (1327) + 32 px de aire
    print('padx', padx, 'pady', pady, 'y base', Y_SUB, 'caja', Y_SUB - ASC_ * 0.62 - pady, '->', Y_SUB + DESC_ * 0.55 + pady)
    kc = kara_cache(ph, Y_SUB, fs, padx=padx, pady=pady)

    # material de las tarjetas (real: clips B, C, D del founder)
    n = int(DUR * 30) + 2
    v1 = clip_frames(FOUNDER + '04.mp4', 4.0, 3.2, CW, 250, 'crop=1080:1216:0:230')
    v2 = clip_frames(FOUNDER + '02.mp4', 6.0, 3.2, CW, CH, 'crop=1080:1897:0:0')
    v2b = clip_frames(FOUNDER + '02.mp4', 6.0, 3.2, 194, 190, 'crop=1080:1103:0:150')
    v3 = clip_frames(FOUNDER + '03.mp4', 3.0, 3.2, CW, CH, 'crop=1080:1897:0:0')
    fh_s, fh_b = ImageFont.truetype(IS_REG, 44), inter(30, 900)
    f_ser, f_big = ImageFont.truetype(IS_REG, 40), inter(34, 900)
    st = {'v1': [], 'v2': []}

    def head1(u):
        """encabezado de la tarjeta 1 (zona y 12..132): lineas con mascara de zona; devuelve RGB uint8 + alfa"""
        lay = Image.new('RGBA', (CW, 130), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)

        def line(txt, f, cy, op=1.0, fill=CREMA):
            if op <= 0:
                return
            d.text((CW / 2, cy), txt, font=f, fill=fill + (int(255 * clamp(op)),), anchor='mm')
        if u < 1.03:                                  # serif 2 renglones «NO / PARAS» (como «I DIDN'T / EDIT»)
            line('NO', f_ser, 42); line('PARAS', f_ser, 84)
        elif u < 1.57:
            k = clamp((u - 1.03) * 30 / 5.0)          # serif sale (fundido 5 cuadros, sube 8 px) y entra sans «NO PARAS»
            if k < 1:
                line('NO', f_ser, 42 - 8 * k, 1 - k); line('PARAS', f_ser, 84 - 8 * k, 1 - k)
            line('NO PARAS', fh_b, 44 + 6 * (1 - out_cubic((u - 1.07) * 30 / 4.0)), clamp((u - 1.07) * 30 / 4.0))
        else:
            r2 = clamp((u - 1.57) * 30 / 5.0)         # 2.º renglon sube con mascara (cortina de renglon)
            roll = out_cubic((u - 2.13) * 30 / 5.0)   # a 2,13 la columna sube un renglon
            y1 = 44 - 46 * roll
            y2 = 44 + 46 - 46 * roll + 22 * (1 - out_cubic(r2)) * (1 - roll)
            line('NO PARAS', fh_b, y1, 1 - roll)
            line('DE ESCUCHAR', inter(26, 900), y2)
            if roll > 0:
                line('EL PITIDO.', fh_b, 44 + 46 + 24 * (1 - roll) - 0, clamp(roll * 1.4))
        # mascara: la zona del encabezado va de y=12 a y=130 de la tarjeta
        a = np.asarray(lay, np.float32)
        a[:8] = 0
        return a

    def card1(u):
        c = card_rgb(v1[min(int(u * 30), len(v1) - 1)], 140, 250)
        hd = head1(u)
        a = hd[..., 3:4] / 255
        c[:130] = c[:130] * (1 - a) + hd[..., :3] * a
        im = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
        k = clamp((u - 1.17) * 30 / 3.0)               # el chip entra con fundido de 3 cuadros a 1,17 (ref: cuadro 35)
        if k > 0:
            im2 = im.copy()
            chip(im2, 10, 390 - 38)
            im = Image.blend(im, im2, k)
        return finish(np.asarray(im, np.float32))

    def card2(u):
        if u < 2.13:
            c = v2[min(int(u * 30), len(v2) - 1)].astype(np.float32)
        else:
            c = np.empty((CH, CW, 3), np.float32); c[:] = np.float32(CREMA)
            c[130:320, 14:208] = v2b[min(int(u * 30), len(v2b) - 1)]
            k = clamp((u - 2.40) * 30 / 5.0)          # a 2,40 entra «ESCUCHAR» serif oscuro desde abajo
            im = Image.new('RGBA', (CW, 130), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((CW / 2, 70 + 14 * (1 - out_cubic(k))), 'ESCUCHAR', font=ImageFont.truetype(IS_REG, 42), fill=(31, 64, 50, int(255 * k)), anchor='mm')
            a = np.asarray(im, np.float32); al = a[..., 3:4] / 255
            c[:130] = c[:130] * (1 - al) + a[..., :3] * al
        return finish(c)

    def card3(u):
        c = v3[min(int(u * 30), len(v3) - 1)].astype(np.float32)
        k = clamp((u - 2.30) * 30 / 5.0)              # a 2,30 «EL PITIDO» pop (escala 0,8 -> 1 out-back, fundido 2 cuadros)
        if k > 0:
            im = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((CW / 2, 200), 'EL\nPITIDO', font=inter(40, 900), fill=(255, 255, 255, 255), anchor='mm', align='center', stroke_width=3, stroke_fill=(20, 40, 30, 255))
            a = np.asarray(im, np.float32)
            sc = 0.8 + 0.2 * out_back(k, 1.8)
            M = np.float32([[sc, 0, CW / 2 * (1 - sc)], [0, sc, 200 * (1 - sc)]])
            a = cv2.warpAffine(a, M, (CW, CH))
            al = a[..., 3:4] / 255 * clamp(k * 2.5)
            c = c * (1 - al) + a[..., :3] * al
        return finish(c)

    # el founder se ACERCA a camara (menton 910 -> 1030 px segun Haar): las tarjetas van bajo el menton a escala 0,75 (166x292), pegadas al sub
    CS = 0.75
    # G14: grupo centrado en X del cuadro (W/2 = 540), misma separacion 182 y misma y
    slots = [(358, 1181, 0.86, 63, 147, card1), (540, 1181, 1.52, 36, 123, card2), (722, 1181, 2.12, 0, 118, card3)]

    def fn(n_, t, x, mf):
        u = n_ / FPS
        s = SETTLE[n_] if n_ < len(SETTLE) else 1.0
        xw, mw = zoom_img(x, s), zoom_img(mf, s)
        # color del cartel por luminancia del fondo (ref: crema sobre pared oscura, verde oscuro sobre el cielorraso claro)
        lum = cv2.GaussianBlur(cv2.cvtColor(np.clip(xw, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 14).astype(np.float32)
        claro = (lum > 128).astype(np.float32)[..., None]
        tb = xw.copy()

        def pintar(ln, cx0, cy0, ex, ey_, e, rise, base_row):
            sc = 1 + (sf - 1) * e
            a = xf(ln.alpha, sc=sc, dx=(ex - cx0) * e, dy=(ey_ - cy0) * e + rise, cx=cx0, cy=cy0)
            if rise > 0:                                  # entrada: el renglon sube y queda cortado por su propia linea de base
                a = a.copy(); a[int(base_row + 3):] = 0
            col = np.float32(CREMA) * (1 - claro) + np.float32(VERDE_T) * claro
            sel = (a > 0.9) & (mw < 0.5)
            if sel.sum() > 50 and rise == 0:
                Lb = _L(xw[sel]); Lt = _L(col[sel] if col.shape[0] > 1 else col[0, 0])
                c = np.where(Lb > Lt, (Lb + .05) / (Lt + .05), (Lt + .05) / (Lb + .05))
                CT.append((float(np.percentile(c, 10)), float(np.median(c))))
            tb[:] = tb * (1 - a[..., None]) + col * a[..., None]
            return a
        r1 = 45 * (1 - out_cubic((u - U_IN) * 30 / 4.0)) if u >= U_IN else 5000    # antes de decirse: fuera de su máscara
        a1 = pintar(l1, W / 2, cy1, W / 2, cy1, 0.0, r1 if u < U_IN + 0.25 else 0, b1)
        if u > U_IN + 0.25:
            st['v1'].append(vis_of(a1, mw)); st['v2'].append(1.0)
        o = comp_person(tb, xw, mw)
        for cx, cy, tin, dx, dy, fcard in slots:
            if u >= tin:
                ox, oy, sc = entrada_tarjeta(u - tin, dx, dy)
                place(o, fcard(u), cx + ox * CS, cy + oy * CS, sc * CS)
        paint_kara(o, kc, ph, t + 0.03)
        return o

    run(NAME, T0, DUR, fn)
    print('visible L1 (clave) min %.2f medio %.2f | L2 medio %.2f min %.2f' % (min(st['v1']), np.mean(st['v1']), np.mean(st['v2']), min(st['v2'])))
    if CT:
        print('CONTRASTE ESCUCHAR (WCAG, fondo real): p10 min', round(min(c[0] for c in CT), 2), 'mediana min', round(min(c[1] for c in CT), 2))
    par(NAME, 'CARTEL gigante detrás (2 renglones) + 3 tarjetas-video', 'v08', 0.0, 2.7, 'pitido', 7.26 - T0)


if __name__ == '__main__':
    build()
