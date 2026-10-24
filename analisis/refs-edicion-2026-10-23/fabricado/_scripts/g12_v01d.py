"""G10 (23-10) · v01d: + CÍRCULO ROJO A MANO ALZADA que se DIBUJA alrededor de «la estás mirando» (ref v01 3,40-4,57 s) y DUR hasta el fin de la frase
(«y dejarla prendida», silencio 5,46-5,60 -> termina en 5,58). Python: .venv-voz.
Medido en la ref v01 (720x1280, rojo puro por píxel, cuadros a 30 fps pero la ref actualiza a 10 fps): empieza 3,40 con un trazo corto arriba a la
derecha (x496-507, y984-988), 3,50 llega a x432, 3,60 a x372 y baja (y1015), 3,70-3,80 sigue bajando (y1037), 3,90 cierra por abajo hasta x544 (se pasa de
donde empezó = solape ≈ 37 px) -> SENTIDO ANTIHORARIO (arriba hacia la izquierda, baja por la izquierda, cierra por abajo hacia la derecha), se dibuja en 0,60 s
(3,40-4,00) y se QUEDA 0,57 s más (4,00-4,57), sale SECO en 4,60. Bbox final 172x53 px (óvalo 3,2:1, 24 % del ancho), color medio RGB (220,14,19), trazo ≈4 px
(≈6 px a 1080), óvalo ABIERTO con solape (espiral hacia afuera)."""
import sys
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from lote4 import *

NAME = 'v01d_PLACA-MANOS'
T0, DUR = 1.10, 7.0          # g12: hasta el fin de la ORACIÓN (clip A entero, 8,1 s)
T_PL_OUT = 5.02              # la placa de la ref vive 2,9 s fijos (2,10-5,0) y sale cortada
ROJO = (220, 14, 19)
T_C0, T_CDRAW, T_COUT = 3.35, 0.60, 4.58      # empieza con «la» (3,38) - 0,03; sale seco como la ref (0,57 s después de cerrar)


def ruta():
    """óvalo a mano alzada que arranca arriba a la derecha, sentido antihorario, solape final, deriva suave de radio + ondulación."""
    cx, cy, a, b = 424.0, 1222.0, 165.0, 47.0
    rng = np.random.RandomState(7)
    N = 360
    th = np.radians(np.linspace(55, 55 + 405, N))           # 405° = vuelta + 45° de solape
    k = np.linspace(0, 1, N)
    wob = np.convolve(rng.randn(N + 40), np.ones(40) / 40, 'same')[20:N + 20] * 7
    ra = 1 + 0.07 * k + 0.012 * wob
    pts = np.stack([cx + a * ra * np.cos(th), cy - b * (1 + 0.10 * k) * np.sin(th) + 0.4 * wob], 1)
    return pts.astype(np.float32)


def main():
    P, _ = hair_top(T0, DUR)
    chin = P + 560
    cx, ytop = W // 2, 1050
    T_IN = 2.07
    f_in = int(round((T_IN - T0) * FPS))
    f_row = int(round((3.14 - 2 / FPS - T0) * FPS))
    f_stack_out = int(round((1.84 - T0) * FPS))
    fsb = font(INTER, 62, 600)
    ws = [(t, a, b) for t, a, b in WD if 1.84 <= a < 8.2]
    f_pl_out = int(round((T_PL_OUT - T0) * FPS))
    sub = chunk_sub(ws, chin + 95, fsb, upper=False, shadow=(12, 0.6, 4), track=0)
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
    pts = ruta()
    print('P', P, 'placa', box, 'circulo bbox', pts[:, 0].min(), pts[:, 0].max(), pts[:, 1].min(), pts[:, 1].max())
    st = {'cover': []}

    def circulo(t):
        """máscara 0-1 del trazo dibujado hasta el instante t (avance por escalones de 0,1 s como la ref, que actualiza a 10 fps)."""
        if t < T_C0 or t >= T_COUT:
            return None
        u = min(1.0, (np.floor((t - T_C0) * 10 + 1e-6) + 1) / (T_CDRAW * 10))      # escalón de 0,1 s
        n = max(2, int(u * len(pts)))
        m = np.zeros((H, W), np.uint8)
        for i in range(1, n):
            w = int(round(5 + 2 * np.sin(np.pi * i / len(pts)) ))       # 5-7 px, más fino en las puntas
            cv2.line(m, tuple(np.round(pts[i - 1] * 1).astype(int)), tuple(np.round(pts[i]).astype(int)), 255, w, cv2.LINE_AA)
        return m.astype(np.float32) / 255

    def fn(n, t, x, mf):
        o = x.copy()
        if n < f_stack_out:
            o *= (1 - stsh)[..., None]
            o[:] = o * (1 - stack[..., 3:4]) + stack[..., :3] * 255 * stack[..., 3:4]
        if f_in <= n < f_pl_out:
            arr, sh = cards[1 if n >= f_row else 0]
            tb = x * (1 - sh[..., None])
            tb = tb * (1 - arr[..., 3:4]) + arr[..., :3] * 255 * arr[..., 3:4]
            cm = circulo(t)
            if cm is not None:
                tb = tb * (1 - cm[..., None]) + np.float32(ROJO) * cm[..., None]       # sobre la placa, DETRAS de las manos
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
