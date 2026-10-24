"""G6 (23-10) · v08b rehecha capa por capa (ref v08 4,9-7,9): cifras 1 2 3 que CAEN desde arriba (1 recta, 2 y 3 girando), color por luminancia
del fondo, detrás de la cabeza; texto eventual de 3 palabras que caen y se asientan (anclado a la izquierda); sub karaoke caja. Python: .venv-voz."""
import sys
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from lote4 import *

NAME = 'v08b_CIFRAS-123'
T0, DUR = 0.90, 3.0
VERDE_T = (31, 64, 50)


def main():
    P, _ = hair_top(T0, DUR)
    capT = 290
    sz = int(capT / (cap_h(ImageFont.truetype(IS_REG, 100)) / 100))
    f = ImageFont.truetype(IS_REG, sz)
    cap = cap_h(f)
    base = P + 80
    xs = [200, 540, 880]
    dig = [Line(d, f, x, base) for d, x in zip('123', xs)]
    print('P', P, 'cap', cap, 'top', base - cap, 'base', base)
    # entrada medida en la ref (cuadros a 30 fps): «1» 5,04 (recta, 4 cuadros), «2» 5,30 (gira -25°, 5), «3» 5,47 (gira +22°, 4); cada cifra 2-3 cuadros antes de la palabra
    # («three» 5,12 / «main» 5,36 / «reasons» 5,56) -> en A: «entre» 1,48 / «dejar» 1,84 y el tercero entre ambos
    t_in = [1.40, 1.66, 1.83]
    f_in = [int(round((t - T0) * FPS)) for t in t_in]
    T_f = [4, 5, 4]
    rot0 = [0, -25, 22]
    # etiqueta eventual: «LA TELE PRENDIDA», cada palabra cae 88 px y se asienta (ref «SO DAMN GOOD»: 6,67 / 6,93 / 7,13, 2-5 cuadros antes de la palabra)
    fl = font(INTER, 40, 600)
    words = ['LA', 'TELE', 'PRENDIDA']
    TR = 8                                              # interletra +20 %
    wl = [sum(fl.getlength(c) + TR for c in w) - TR for w in words]
    gap = 16
    total = sum(wl) + gap * (len(words) - 1)
    x = W / 2 - total / 2
    lab = []
    ly = 62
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
    ph = [words_range(.48, 1.84)[:3], words_range(1.84, 2.62)[:3], words_range(2.62, 3.58)[:2], words_range(3.58, 4.4)[:3]]
    kc = kara_cache(ph, 1360, fs)
    st = [[], [], []]

    def fn(n, t, x_, mf):
        lum = cv2.GaussianBlur(cv2.cvtColor(np.clip(x_, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), (0, 0), 14).astype(np.float32)
        claro = (lum > 128).astype(np.float32)[..., None]
        col = np.float32(CREMA) * (1 - claro) + np.float32(VERDE_T) * claro
        tb = x_.copy()
        anyd = False
        for i, d in enumerate(dig):
            if n >= f_in[i]:
                k = (n - f_in[i]) / T_f[i]
                p = out_back(k, 1.1)
                e = 1 - out_cubic(k)
                a = xf(d.alpha, rot=rot0[i] * e, dy=-420 * (1 - p), cx=xs[i], cy=base - cap / 2)
                tb[:] = tb * (1 - a[..., None]) + col * a[..., None]
                if k > 1.2:
                    st[i].append(vis_of(a, mf))
                anyd = True
        for j, a0 in enumerate(lab):
            if n >= f_lab[j]:
                k = (n - f_lab[j]) / 4.0
                a = xf(a0, dy=-88 * (1 - out_cubic(k))) * clamp(k * 2)
                tb[:] = tb * (1 - a[..., None]) + col * a[..., None]
        o = comp_person(tb, x_, mf) if anyd else x_.copy()
        paint_kara(o, kc, ph, t + 0.03)
        return o

    run(NAME, T0, DUR, fn)
    print('visible cifras 1,2,3 (medio):', [round(float(np.mean(s)), 2) for s in st], 'min', [round(float(np.min(s)), 2) for s in st])
    par(NAME, 'CIFRAS 1 2 3 detrás de la cabeza', 'v08', 4.9, 7.9, 'entre', 1.48 - T0)


if __name__ == '__main__':
    main()
