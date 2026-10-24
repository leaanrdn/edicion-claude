"""G6 (23-10) · v11a rehecha capa por capa (ref v11 1,0-4,4): ventana que gira saliendo de DETRÁS de la cabeza, línea roja que cruza todo el cuadro,
ventana que se desatura y sale con desenfoque, eventual dorado que SUBE con desenfoque, zoom-in x1,128, 3 chips (emoji real) que entran con desenfoque. .venv-voz."""
import sys
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from lote4 import *

NAME = 'v11a_VENTANA-GIRA'
T0, DUR = 1.60, 6.5        # g10: hasta el fin de «...en el oído» (voz termina 8,00; silencio hasta 8,12)
EMOJI = 'C:/Windows/Fonts/seguiemj.ttf'
ANCLA = (540.0, 1040.0)     # ancla del zoom (la cabeza sube ~82 px como en la ref: pelo 398 -> 316)


def persp2(tile, p, cx, cy, hw, hh):
    """ventana saliendo de detras de la cabeza por la derecha: giro (yaw) de ~70 a 0 grados; borde derecho casi fijo"""
    Ht, Wt = tile.shape[:2]
    yaw = 1 - p
    wdt = 2 * hw * (0.30 + 0.70 * p)
    xr = cx + hw * (0.96 - 0.10 * yaw)
    xl = xr - wdt
    hl = hh * (1 - 0.40 * yaw)
    hr = hh * (1 - 0.05 * yaw)
    ytop = cy - 0.25 * yaw * hh
    pts = np.float32([[xl, ytop - hl], [xr, ytop - hr], [xr, ytop + hr], [xl, ytop + hl]])
    src = np.float32([[0, 0], [Wt, 0], [Wt, Ht], [0, Ht]])
    return cv2.warpPerspective(tile, cv2.getPerspectiveTransform(src, pts), (W, H), flags=cv2.INTER_LINEAR)


def chip_img(ch):
    S = 190
    im = Image.new('RGBA', (S + 40, S + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    sh = Image.new('L', (S + 40, S + 40), 0)
    ImageDraw.Draw(sh).rounded_rectangle((20, 28, 20 + S, 28 + S), radius=40, fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    im.paste((0, 0, 0, 255), (0, 0), sh)
    d.rounded_rectangle((20, 20, 20 + S, 20 + S), radius=40, fill=(246, 246, 246, 255))
    ft = ImageFont.truetype(EMOJI, 109)
    ic = Image.new('RGBA', (140, 140), (0, 0, 0, 0))
    ImageDraw.Draw(ic).text((70, 70), ch, font=ft, embedded_color=True, anchor='mm')
    ic = ic.resize((124, 124), Image.LANCZOS)
    im.alpha_composite(ic, (20 + (S - 124) // 2, 20 + (S - 124) // 2))
    a = np.asarray(im, np.float32) / 255
    return a


def main():
    P, _ = hair_top(T0, DUR)
    cx, cy, hw, hh = 540, P - 32, 442, 165
    T_W = 2.28 - 0.03                      # ventana: 1 cuadro antes de «tele» (ref: 1,37 vs «a iniciar» 1,40)
    f_in = int(round((T_W - T0) * FPS))
    f_line0 = f_in + 15                    # ref: linea 0,50 s despues de la ventana
    n_line = 30                            # ref: 1,0 s de izquierda a derecha, lineal
    f_des0, f_des1 = f_in + int(1.04 * FPS), f_in + int(1.67 * FPS)    # desaturacion (ref 2,37 -> 3,0)
    f_out = f_in + int(1.67 * FPS)         # salida: 9 cuadros con desenfoque + fundido + gris
    f_zoom = f_out + 3                     # ref: zoom a 3,15 (ventana sale 3,0-3,3)
    chin = 943
    f = font(INTER, 63, 700)
    ysub = 1010
    # sub: frases de 1-2 palabras, seco, 2 cuadros tras la palabra; «prendida» (1.ª vez) lo lleva el eventual
    ws = [("entre", 1.48, 1.84), ("dejar la", 1.84, 2.38), ("tele", 2.38, 2.62), ("porque la", 3.14, 3.76), ("estás mirando", 3.76, 4.46),
          ("dejarla", 4.46, 5.04), ("prendida porque", 5.04, 5.96), ("no paras", 5.96, 6.44), ("de escuchar", 6.44, 7.08), ("el pitido", 7.08, 7.7), ("en el oído", 7.7, 8.1)]
    ws = [(t, a + 2 / FPS, b + 2 / FPS) for t, a, b in ws]
    sub = chunk_sub(ws, ysub, f, shadow=(16, 0.6, 5))
    fg = ImageFont.truetype(IS_IT, fit_size(IS_IT, 'tele prendida', 0.62 * W))
    f_ev0 = int(round((2.62 - 0.03 - T0) * FPS)); f_ev1 = f_ev0 + int(0.5 * FPS)
    # chips: emoji reales de lo que se dice: «mirando» 👀, «prendida» 🔌, «escuchar» 👂 (cada uno ~0,1 s antes de la palabra)
    chips = [(chip_img('\U0001F440'), 3.66, 208), (chip_img('\U0001F50C'), 4.36, 440), (chip_img('\U0001F442'), 6.54, 672)]
    tiles = {}

    def tile_for(prog):
        k = int(round(prog * 40))
        if k not in tiles:
            tiles[k] = ventana_tile(0)
        return tiles[k]

    base_tile = ventana_tile(0)
    gy = (base_tile[..., 0] * 0.299 + base_tile[..., 1] * 0.587 + base_tile[..., 2] * 0.114)[..., None]
    gtile = np.concatenate([np.repeat(gy, 3, axis=2), base_tile[..., 3:4]], axis=2)
    st = []
    print('P', P, 'ventana y', cy - hh, cy + hh, 'f_in', f_in, 'f_out', f_out, 'f_zoom', f_zoom)

    def fn(n, t, x, mf):
        # zoom-in x1,128 con ease-out en 10 cuadros desde f_zoom
        s = 1 + 0.128 * out_cubic((n - f_zoom) / 10.0) if n >= f_zoom else 1.0
        if s != 1.0:
            M = np.float32([[s, 0, ANCLA[0] * (1 - s)], [0, s, ANCLA[1] * (1 - s)]])
            x = cv2.warpAffine(x, M, (W, H), flags=cv2.INTER_LINEAR)
            mf = cv2.warpAffine(mf, M, (W, H), flags=cv2.INTER_LINEAR)
        o = x.copy()
        if f_in <= n < f_out + 10:
            u = (n - f_in) / FPS
            p = out_cubic(u / (8 / FPS))
            des = clamp((n - f_des0) / max(1, f_des1 - f_des0))
            tile = base_tile * (1 - des) + gtile * des
            lay = persp2(tile, p, cx, cy, hw, hh)
            # linea roja: cruza TODO el cuadro (y = mitad de la ventana), 10 px, lineal 1,0 s
            line = np.zeros((H, W), np.float32)
            if n >= f_line0:
                xe = int(-20 + (W + 40) * clamp((n - f_line0) / n_line))
                cv2.line(line, (0, int(cy)), (xe, int(cy)), 1.0, 10, cv2.LINE_AA)
            fade = 1.0
            if n >= f_out:
                q = clamp((n - f_out) / 9.0)
                sg = 1 + 9 * smooth(q)
                lay = cv2.GaussianBlur(lay, (0, 0), sg)
                line = cv2.GaussianBlur(line, (0, 0), sg)
                fade = 1 - smooth(q)
            a = lay[..., 3] * fade
            sh = cv2.GaussianBlur(cv2.warpAffine(lay[..., 3], np.float32([[1, 0, 0], [0, 1, 14]]), (W, H)), (0, 0), 14) * 0.45 * fade
            tb = x * (1 - sh)[..., None]
            tb = tb * (1 - (lay[..., 3:4] * fade)) + lay[..., :3] * 255 * fade
            la = (line * fade)[..., None]
            tb = tb * (1 - la) + np.float32((235, 25, 25)) * la
            o = comp_person(tb, x, mf)
            if u > 0.30 and n < f_out:
                st.append(vis_of(a, mf))
        paint_chunks(o, sub, t)
        # eventual dorado: SUBE 55 px con desenfoque 10 -> 0 y opacidad 0,7 -> 1 en 5 cuadros; sale SECO; no tapa el sub (queda debajo-izq.)
        if f_ev0 <= n < f_ev1:
            k = clamp((n - f_ev0) / 5.0)
            lay = Image.new('L', (W, H), 0)
            ImageDraw.Draw(lay).text((W / 2 - 40, ysub + 95 + 55 * (1 - out_cubic(k))), 'tele prendida', font=fg, fill=255, anchor='mm')
            a = np.asarray(lay, np.float32) / 255
            M = cv2.getRotationMatrix2D((W / 2, ysub + 95), 4.0, 1.0)
            a = cv2.warpAffine(a, M, (W, H))
            a = cv2.GaussianBlur(a, (0, 0), 0.1 + 10 * (1 - k)) * (0.7 + 0.3 * k)
            sh = cv2.GaussianBlur(a, (0, 0), 8) * 0.5
            o *= (1 - sh)[..., None]
            o[:] = o * (1 - a[..., None]) + np.float32((255, 196, 40)) * a[..., None]
        # chips: blur 6 -> 0 + fundido + escala 0,92 -> 1 en 5 cuadros (ref 3,20-3,37)
        for rgba, tt, xl in chips:
            fi = int(round((tt - T0) * FPS))
            if n >= fi:
                k = clamp((n - fi) / 5.0)
                sc = 0.92 + 0.08 * out_cubic(k)
                im = rgba
                if k < 1:
                    im = cv2.GaussianBlur(rgba, (0, 0), 0.1 + 6 * (1 - k))
                w2 = int(im.shape[1] * sc)
                im = cv2.resize(im, (w2, w2))
                x0 = int(xl - 20 + (rgba.shape[1] - w2) / 2); y0 = int(1085 - 20 + (rgba.shape[0] - w2) / 2)
                a = im[..., 3:4] * k
                o[y0:y0 + w2, x0:x0 + w2] = o[y0:y0 + w2, x0:x0 + w2] * (1 - a) + im[..., :3] * 255 * a
        return o

    run(NAME, T0, DUR, fn)
    print('visible ventana medio %.2f min %.2f' % (np.mean(st), np.min(st)))
    par(NAME, 'VENTANA gira, detrás del pelo', 'v11', 1.0, 4.4, 'tele', T_W - T0)


if __name__ == '__main__':
    main()
