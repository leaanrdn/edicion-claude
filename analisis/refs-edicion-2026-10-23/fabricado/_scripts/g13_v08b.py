"""G10 (23-10) · v08b: cifras 1 2 3 GIGANTES (cap 27,5 % del alto, como la ref v08), APRETADAS (casi se tocan) y DETRAS de la cabeza,
más DUR hasta el fin de la frase («porque la estás mirando», silencio 4,20-4,32). Python: .venv-voz.
Medido en la ref v08 (720x1280, t=6,2): cap «1» 340 px = 26,6 % del alto; tinta «1» x105-215, «2» x275-445, «3» x485-635 -> huecos 60 y 40 px
(≈ 0,18 y 0,12 de cap), centros a 200 px (= 0,59 cap); la gorra (y>450 = 35 %) tapa la base del «2» (≈35-40 %)."""
import sys
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from lote4 import *

NAME = 'v08b_CIFRAS-123'
T0, DUR = 0.90, 7.20         # g12: hasta el fin de la ORACIÓN (clip A entero, 8,1 s)
T_OUT = 4.40                 # las cifras + el eventual viven ~3 s (la ref los corta con su cambio de plano) y salen SECOS
VERDE_T = (8, 26, 17)        # g13: verde casi negro (antes (31,64,50): contraste 3,1-4,1 sobre la madera)
TECHO = 30                   # g13: >= 24 px al techo (con margen de tinta)


def _lin(c):
    c = np.asarray(c, np.float32) / 255
    return np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _L(rgb):
    l = _lin(rgb)
    return 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]


CT = []
CAP_PCT = 0.275            # ref medido
AVANCE = 0.59              # centro a centro, en caps (ref medido)
BAJA = int(sys.argv[1]) if len(sys.argv) > 1 else 150     # base de las cifras = pelo + BAJA


def main():
    P, _ = hair_top(T0, DUR)
    # g13: las cifras entran ENTERAS (>= 24 px al techo) y la cabeza tapa como mucho el TERCIO de abajo: base = pelo + cap/3, tope = base - cap >= 24
    capT = min(int(round(CAP_PCT * H)), int(1.5 * (P - TECHO)))
    sz = int(capT / (cap_h(ImageFont.truetype(IS_REG, 100)) / 100))
    f = ImageFont.truetype(IS_REG, sz)
    cap = cap_h(f)
    base = P + cap // 3
    adv = AVANCE * cap
    xs = [int(round(W / 2 - adv)), W // 2, int(round(W / 2 + adv))]
    dig = [Line(d, f, x, base) for d, x in zip('123', xs)]
    for d, x in zip(dig, xs):
        cols = np.where(d.alpha.max(axis=0) > 0.5)[0]
        d.ink = (cols.min(), cols.max())
    gaps = [dig[1].ink[0] - dig[0].ink[1], dig[2].ink[0] - dig[1].ink[1]]
    print('P', P, 'cap', cap, 'top', base - cap, 'base', base, 'xs', xs, 'tinta', [d.ink for d in dig], 'huecos', gaps)
    t_in = [1.40, 1.66, 1.83]
    f_in = [int(round((t - T0) * FPS)) for t in t_in]
    T_f = [4, 5, 4]
    rot0 = [0, -25, 22]
    fall = base + 80                                     # caen desde arriba del cuadro
    fl = font(INTER, 40, 600)
    words = ['LA', 'TELE', 'PRENDIDA']
    TR = 8
    wl = [sum(fl.getlength(c) + TR for c in w) - TR for w in words]
    gap = 16
    total = sum(wl) + gap * (len(words) - 1)
    x = W / 2 - total / 2
    lab = []
    ly = 1250      # las cifras gigantes ocupan el hueco de arriba: el eventual baja sobre el sub (g10)
    for w, wlen in zip(words, wl):
        lay = Image.new('L', (W, H), 0)
        d = ImageDraw.Draw(lay)
        xx = x
        for c in w:
            d.text((xx, ly), c, font=fl, fill=255, anchor='ls')
            xx += fl.getlength(c) + TR
        lab.append(np.asarray(lay, np.float32) / 255)
        x += wlen + gap
    t_lab = [2.18 - 0.07, 2.38 - 0.07, 2.62 - 0.08]
    f_lab = [int(round((t - T0) * FPS)) for t in t_lab]
    fs = ImageFont.truetype(FD + 'CrimsonPro/CrimsonPro[wght].ttf', 66)
    try:
        fs.set_variation_by_axes([400])
    except Exception:
        pass
    ph = [words_range(.48, 1.84)[:3], words_range(1.84, 2.62)[:3], words_range(2.62, 3.58)[:2], words_range(3.58, 4.4)[:2],
          words_range(4.2, 5.5)[:3], words_range(5.5, 6.4)[:3], words_range(6.4, 7.2)[:3], words_range(7.2, 8.2)[:4]]
    f_out = int(round((T_OUT - T0) * FPS))
    kc = kara_cache(ph, 1360, fs)
    st = [[], [], []]

    def fn(n, t, x_, mf):
        lum = cv2.GaussianBlur(cv2.cvtColor(np.clip(x_, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 14).astype(np.float32)
        claro = (lum > 128).astype(np.float32)[..., None]
        col = np.float32(CREMA) * (1 - claro) + np.float32(VERDE_T) * claro
        tb = x_.copy()
        anyd = False
        for i, d in enumerate(dig):
            if f_in[i] <= n < f_out:
                k = (n - f_in[i]) / T_f[i]
                p = out_back(k, 1.1)
                e = 1 - out_cubic(k)
                a = xf(d.alpha, rot=rot0[i] * e, dy=-fall * (1 - p), cx=xs[i], cy=base - cap / 2)
                tb[:] = tb * (1 - a[..., None]) + col * a[..., None]
                if k > 1.2:
                    st[i].append(vis_of(a, mf))
                    sel = (a > 0.9) & (mf < 0.5)       # tinta visible de la cifra sobre el fondo REAL
                    if sel.sum() > 50:
                        Lb = _L(x_[sel]); Lt = _L(col[0, 0] if col.shape[0] == 1 else col[sel])
                        c = np.where(Lb > Lt, (Lb + .05) / (Lt + .05), (Lt + .05) / (Lb + .05))
                        CT.append((float(np.percentile(c, 10)), float(np.median(c)), float(np.percentile(c, 1))))
                anyd = True
        o = comp_person(tb, x_, mf) if anyd else x_.copy()
        for j, a0 in enumerate(lab):             # el eventual va DELANTE de la persona (g10: abajo, sobre el torso)
            if f_lab[j] <= n < f_out:
                k = (n - f_lab[j]) / 4.0
                a = xf(a0, dy=-88 * (1 - out_cubic(k))) * clamp(k * 2)
                o[:] = o * (1 - a[..., None]) + np.float32(CREMA) * a[..., None]
        paint_kara(o, kc, ph, t + 0.03)
        return o

    run(NAME, T0, DUR, fn)
    print('visible cifras 1,2,3 (medio):', [round(float(np.mean(s)), 2) for s in st], 'min', [round(float(np.min(s)), 2) for s in st])
    if CT:
        print('CONTRASTE cifras (WCAG, fondo real): p10 min', round(min(c[0] for c in CT), 2), 'mediana min', round(min(c[1] for c in CT), 2), 'p1 min', round(min(c[2] for c in CT), 2))
    print('techo: tope de cifra', base - cap, 'px (tinta puede variar)')
    par(NAME, 'CIFRAS 1 2 3 detrás de la cabeza', 'v08', 4.9, 7.9, 'entre', 1.48 - T0)


if __name__ == '__main__':
    main()
