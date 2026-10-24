"""G6 (23-10) · v01d rehecha capa por capa (ref v01 1,6-5,1): eventual de 3 renglones con la palabra clave en caja índigo (antes del sub),
sub palabra por palabra en MINÚSCULA (la ref NO es mayúscula), placa que entra SECA (no sube), manos delante. Python: .venv-voz."""
import sys
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from lote4 import *

NAME = 'v01d_PLACA-MANOS'
T0, DUR = 1.10, 3.6


def main():
    P, _ = hair_top(T0, DUR)
    chin = P + 560
    cx, ytop = W // 2, 1050
    T_IN = 2.07                                   # ref: la placa entra 0,23 s despues de que arranca el sub palabra por palabra
    f_in = int(round((T_IN - T0) * FPS))
    f_row = int(round((3.14 - 2 / FPS - T0) * FPS))
    f_stack_out = int(round((1.84 - T0) * FPS))   # el eventual sale SECO en el mismo cuadro que entra la 1.ª palabra del sub (ref cuadro 56)
    fsb = font(INTER, 62, 600)
    ws = [(t, a, b) for t, a, b in WD if 1.84 <= a < 4.8]
    sub = chunk_sub(ws, chin + 95, fsb, upper=False, shadow=(12, 0.6, 4), track=0)
    # EVENTUAL 3 renglones (ref: «No puedo creer / los [RESULTADOS] / de esta marca»): sans medio blanco, caja indigo redondeada en la palabra clave
    f1, f2 = font(INTER, 62, 600), font(INTER, 62, 800)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ys = [1010, 1085, 1160]
    d.text((W / 2, ys[0]), 'Hay una', font=f1, fill=(255, 255, 255, 255), anchor='mm')
    kw = 'DIFERENCIA'
    wk = f2.getlength(kw)
    d.rounded_rectangle((W / 2 - wk / 2 - 14, ys[1] - 44, W / 2 + wk / 2 + 14, ys[1] + 40), radius=10, fill=(88, 76, 196, 255))
    d.text((W / 2, ys[1]), kw, font=f2, fill=(255, 255, 255, 255), anchor='mm')
    d.text((W / 2, ys[2]), 'enorme entre', font=f1, fill=(255, 255, 255, 255), anchor='mm')
    stack = np.asarray(lay, np.float32) / 255
    stsh = cv2.GaussianBlur(stack[..., 3], (0, 0), 5) * 0.45
    cards = {}
    for r in (0, 1):
        im, cw, ch = card_rgba(r)
        full = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        full.paste(im, (cx - cw // 2, ytop))
        arr = np.asarray(full, np.float32) / 255
        sh = cv2.GaussianBlur(cv2.warpAffine(arr[..., 3], np.float32([[1, 0, 0], [0, 1, 16]]), (W, H)), (0, 0), 14) * 0.35
        cards[r] = (arr, sh)
    box = (cx - 320, ytop, cx + 320, ytop + 232)
    print('P', P, 'chin~', chin, 'placa', box, 'f_in', f_in, 'f_stack_out', f_stack_out)
    st = {'cover': []}

    def fn(n, t, x, mf):
        o = x.copy()
        if n < f_stack_out:
            o *= (1 - stsh)[..., None]
            o[:] = o * (1 - stack[..., 3:4]) + stack[..., :3] * 255 * stack[..., 3:4]
        if n >= f_in:
            arr, sh = cards[1 if n >= f_row else 0]
            tb = x * (1 - sh[..., None])               # entra SECA: opacidad 100 % desde el primer cuadro, sin desplazamiento (ref 2,10)
            tb = tb * (1 - arr[..., 3:4]) + arr[..., :3] * 255 * arr[..., 3:4]
            sk = skin_mask(np.clip(x, 0, 255).astype(np.uint8)) * mf
            reg = np.zeros((H, W), np.float32)
            reg[box[1] - 40:box[3] + 40, box[0]:box[2]] = 1
            fm = sk * reg
            o = tb * (1 - fm[..., None]) + x * fm[..., None]
            if n > f_in + 6:
                st['cover'].append(float(fm[box[1]:box[3], box[0]:box[2]].mean()))
        paint_chunks(o, sub, t)
        return o

    run(NAME, T0, DUR, fn)
    print('manos tapan la placa: medio %.1f%% max %.1f%%' % (100 * np.mean(st['cover']), 100 * np.max(st['cover'])))
    par(NAME, 'PLACAS detrás de las manos', 'v01', 1.6, 5.1, 'dejar', T_IN - T0)


if __name__ == '__main__':
    main()
