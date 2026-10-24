"""LOTE 4 · DETRAS DE LA CABEZA con el clip A (ya recortado, sin GPU). Uso: lote4.py v08a|v08b|v11a|v01d|v13a [dyk]
Reusa prof_lib (capas texto -> persona recortada delante). NO toca scripts/ ni el motor. Python: .venv-voz."""
import sys, time, json
import numpy as np, cv2
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts')
from prof_lib import *

BASE = 'C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/'
A = DL + '_PRUEBA-SISTEMA-22-10/ad4/edit/_compose/'
FRENTE, ALFA, VOZ = A + 'video_concat.mp4', A + 'video_concat_alfa.mp4', A + 'voz.wav'
FD = 'C:/Users/user/Downloads/EdicionClaude/fonts/'
IS_REG, IS_IT = FD + 'InstrumentSerif/InstrumentSerif-Regular.ttf', FD + 'InstrumentSerif/InstrumentSerif-Italic.ttf'
ANTON = GF + 'Anton/Anton-Regular.ttf'
INTER = GF + 'Inter/Inter_opsz_wght.ttf'
CREMA, VERDE, VERDE_APAG = (243, 236, 224), (47, 110, 78), (124, 154, 136)
CORAL = (255, 92, 92)
# palabras del clip A (Whisper sobre voz.wav), segundos
WD = [("diferencia", .48, 1.08), ("enorme", 1.08, 1.48), ("entre", 1.48, 1.84), ("dejar", 1.84, 2.18), ("la", 2.18, 2.38),
      ("tele", 2.38, 2.62), ("prendida", 2.62, 3.14), ("porque", 3.14, 3.38), ("la", 3.38, 3.58), ("estás", 3.58, 3.76),
      ("mirando", 3.76, 4.26), ("y", 4.26, 4.46), ("dejarla", 4.46, 5.04), ("prendida", 5.04, 5.54), ("porque", 5.54, 5.96),
      ("no", 5.96, 6.24), ("paras", 6.24, 6.44), ("de", 6.44, 6.64), ("escuchar", 6.64, 7.08), ("el", 7.08, 7.26),
      ("pitido", 7.26, 7.58), ("en", 7.58, 7.7), ("el", 7.7, 7.82), ("oído", 7.82, 8.06)]


# ---------- utilidades ----------
def cap_h(f):
    return -f.getbbox('H', anchor='ls')[1]


def fit_size(path, txt, target_w, wght=None):
    sz = 200
    for _ in range(30):
        f = font(path, sz, wght)
        wt = f.getlength(txt)
        if abs(wt - target_w) < 2:
            break
        sz = max(8, int(round(sz * target_w / wt)))
    return sz


def hair_top(t0, dur):
    tops = [np.where((m > 128).sum(axis=1) > 6)[0].min() for m in read_frames(ALFA, t0, dur, gray=True)]
    return int(np.median(tops)), tops


def mask_mean(t0, dur):
    acc, n = None, 0
    for m in read_frames(ALFA, t0, dur, gray=True):
        acc = m.astype(np.float32) / 255 if acc is None else acc + m.astype(np.float32) / 255
        n += 1
    return acc / n


class Line:
    """Una linea de texto por letras, agrupada por color: groups = [(alfa, color)], sh = sombra, letras = [(ch, x0, x1)]"""

    def __init__(self, txt, f, cx, baseline, colors=None, shadow=(20, 0.5, 8), stroke=0, stroke_color=None, color=CREMA):
        self.txt, self.f, self.cx, self.base = txt, f, cx, baseline
        x0 = cx - f.getlength(txt) / 2
        self.letters = [(ch, x0 + f.getlength(txt[:i]), x0 + f.getlength(txt[:i + 1])) for i, ch in enumerate(txt)]
        colors = colors or {}
        cols = {}
        for i, (ch, xa, xb) in enumerate(self.letters):
            cols.setdefault(colors.get(i, None), []).append((ch, xa))
        self.groups = []
        tot = np.zeros((H, W), np.float32)
        if stroke:
            lay = Image.new('L', (W, H), 0)
            d = ImageDraw.Draw(lay)
            for ch, xa, xb in self.letters:
                d.text((xa, baseline), ch, font=f, fill=255, anchor='ls', stroke_width=stroke)
            a = np.asarray(lay, np.float32) / 255
            self.groups.append((a, stroke_color))
            tot = np.maximum(tot, a)
        for c, lst in cols.items():
            lay = Image.new('L', (W, H), 0)
            d = ImageDraw.Draw(lay)
            for ch, xa in lst:
                d.text((xa, baseline), ch, font=f, fill=255, anchor='ls')
            a = np.asarray(lay, np.float32) / 255
            self.groups.append((a, c if c is not None else color))
            tot = np.maximum(tot, a)
        self.alpha = tot
        bl, al, dy = shadow
        s = cv2.warpAffine(tot, np.float32([[1, 0, 0], [0, 1, dy]]), (W, H))
        self.sh = cv2.GaussianBlur(s, (0, 0), bl / 2.0) * al


def xf(arr, sc=1.0, rot=0.0, dx=0.0, dy=0.0, cx=W / 2, cy=H / 2):
    if sc == 1.0 and rot == 0 and dx == 0 and dy == 0:
        return arr
    M = cv2.getRotationMatrix2D((cx, cy), rot, sc)
    M[0, 2] += dx
    M[1, 2] += dy
    return cv2.warpAffine(arr, M, (arr.shape[1], arr.shape[0]), flags=cv2.INTER_LINEAR)


def paint_line(base, ln, k=1.0, **kw):
    """pinta sombra + grupos de color con transformacion; devuelve alfa total transformada (para medir visibilidad)"""
    sh = xf(ln.sh, **kw)
    base *= (1 - sh * k)[..., None]
    tot = np.zeros((H, W), np.float32)
    for a, c in ln.groups:
        at = xf(a, **kw)
        ak = (at * k)[..., None]
        base[:] = base * (1 - ak) + np.float32(c) * ak
        tot = np.maximum(tot, at)
    return tot


def vis_of(alpha, mf, x0=0, x1=W):
    a = alpha[:, x0:x1]
    s = float(a.sum())
    return float((a * (1 - mf[:, x0:x1])).sum() / s) if s > 0 else 1.0


def chunk_sub(words, y, f, color=(255, 255, 255), shadow=(14, 0.7, 4), upper=False, track=0):
    """words = [(texto,t0,t1)] -> lista (t0,t1,alfa,sombra) con el sub SECO."""
    out = []
    for txt, a, b in words:
        txt = txt.upper() if upper else txt
        lay = Image.new('L', (W, H), 0)
        d = ImageDraw.Draw(lay)
        if track:
            tw = sum(f.getlength(c) + track for c in txt) - track
            x = W / 2 - tw / 2
            for c in txt:
                d.text((x, y), c, font=f, fill=255, anchor='lm')
                x += f.getlength(c) + track
        else:
            d.text((W / 2, y), txt, font=f, fill=255, anchor='mm')
        al = np.asarray(lay, np.float32) / 255
        s = cv2.GaussianBlur(cv2.warpAffine(al, np.float32([[1, 0, 0], [0, 1, shadow[2]]]), (W, H)), (0, 0), shadow[0] / 2) * shadow[1]
        out.append((a, b, al, s, color))
    return out


def paint_chunks(o, ch, t):
    for a, b, al, s, c in ch:
        if a <= t < b:
            o *= (1 - s)[..., None]
            ak = al[..., None]
            o[:] = o * (1 - ak) + np.float32(c) * ak
            return True
    return False


def kara_cache(phrases, y, f, box=(31, 64, 50, 238), c_on=CREMA, c_off=VERDE_APAG, padx=26, pady=14):
    """phrases = [[(txt,t0,t1),...]] -> {(i,nlit): rgba float (H,W,4)} y ventana de tiempo por frase"""
    cache = {}
    for i, ph in enumerate(phrases):
        txt = ' '.join(w[0] for w in ph)
        tw = f.getlength(txt)
        x0 = W / 2 - tw / 2
        asc, desc = f.getmetrics()
        for nl in range(len(ph) + 1):
            img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(img, 'RGBA')
            d.rounded_rectangle((x0 - padx, y - asc * 0.62 - pady, x0 + tw + padx, y + desc * 0.55 + pady), radius=7, fill=box)
            x = x0
            for j, (wt, _, _) in enumerate(ph):
                d.text((x, y), wt, font=f, fill=(c_on if j < nl else c_off) + (255,), anchor='ls')
                x += f.getlength(wt + ' ')
            cache[(i, nl)] = np.asarray(img, np.float32) / 255
    return cache


def paint_kara(o, cache, phrases, t, lead=0.15):
    for i, ph in enumerate(phrases):
        a = ph[0][1] - lead
        b = (phrases[i + 1][0][1] - lead) if i + 1 < len(phrases) else ph[-1][2] + 0.1
        if a <= t < b:
            nl = sum(1 for w in ph if w[1] <= t)
            r = cache[(i, nl)]
            ak = r[..., 3:4]
            o[:] = o * (1 - ak) + r[..., :3] * 255 * ak
            return True
    return False


def words_range(a, b):
    return [w for w in WD if w[1] >= a - 0.01 and w[1] < b]


def run(name, t0, dur, fn):
    t_start = time.time()
    os.makedirs(BASE + name, exist_ok=True)
    wr = Writer(BASE + name + '/nuestro.mp4', VOZ, t0, dur)
    n = 0
    for fr, m in zip(read_frames(FRENTE, t0, dur), read_frames(ALFA, t0, dur, gray=True)):
        x = fr.astype(np.float32)
        mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (0, 0), 0.8)
        o = fn(n, t0 + n / FPS, x, mf)
        if not np.isfinite(o).all():
            print('NaN en cuadro', n)
            o = np.nan_to_num(o, nan=0.0, posinf=255.0, neginf=0.0)
        wr.write(np.clip(o, 0, 255))
        n += 1
    wr.close()
    print(name, 'cuadros', n, 'seg', round(time.time() - t_start, 1))
    return n


def par(name, nombre, ref, t0, t1, palabra, tp):
    json.dump({'nombre': nombre, 'ref': ref, 't0': t0, 't1': t1, 'palabra': palabra, 't_palabra_nuestro': round(tp, 2)},
              open(BASE + name + '/par.json', 'w'), ensure_ascii=False)


# =====================================================================================
def v08a(dyk=40):
    name = 'v08a_CARTEL-DETRAS'
    t0, dur = 5.10, 2.96
    P, _ = hair_top(t0, dur)
    mm = mask_mean(t0, dur)
    L1, L2, L12 = 'EL PITIDO', 'EN EL OÍDO', 'EL PITIDO EN EL OÍDO'
    sz = fit_size(IS_REG, L2, 0.85 * W)   # ref medida: «CLAUDE» ocupa 83 % del ancho (la regla de la casa es 75 %: choque declarado)
    f = ImageFont.truetype(IS_REG, sz)
    cap = cap_h(f)
    top2 = P - dyk
    b2 = top2 + cap
    b1 = top2 - int(0.30 * cap)
    # letras de la 2.a linea: las 2 con tapado parcial (15-90 %) mas alto -> acento verde (como las 2 letras verdes de la ref)
    probe = Line(L2, f, W / 2, b2)
    hid = []
    for i, (ch, xa, xb) in enumerate(probe.letters):
        if ch == ' ':
            continue
        reg = np.zeros((H, W), np.float32)
        reg[:, int(xa):int(xb)] = 1
        aa = probe.alpha * reg
        hid.append((i, float((aa * mm).sum() / max(aa.sum(), 1))))
    part = sorted([h for h in hid if 0.12 < h[1] < 0.92], key=lambda z: -z[1])[:2]
    acc = {i: VERDE for i, _ in part}
    l2 = Line(L2, f, W / 2, b2, colors=acc)
    l1 = Line(L1, f, W / 2, b1)
    sz1 = fit_size(IS_REG, L12, 0.89 * W)
    f1 = ImageFont.truetype(IS_REG, sz1)
    c1 = cap_h(f1)
    base1 = 150
    lin = Line(L12, f1, W / 2, base1, shadow=(14, 0.45, 5))
    print('P', P, 'sz', sz, 'cap', cap, 'cap/H %.1f%%' % (100 * cap / H), 'top1', b1 - cap, 'top2', top2, 'acento letras', [(l2.letters[i][0], round(h, 2)) for i, h in part])
    # sub karaoke caja verde, serif crema, y=1360, 3-4 palabras
    fs = ImageFont.truetype(FD + 'CrimsonPro/CrimsonPro[wght].ttf', 66)
    try:
        fs.set_variation_by_axes([400])
    except Exception:
        pass
    ph = [words_range(5.04, 5.96 + 0.3)[:3], words_range(6.24, 6.64 + 0.3)[:3], words_range(7.08, 7.7)[:3], words_range(7.7, 9)[:2]]
    ph = [p for p in ph if p]
    kc = kara_cache(ph, 1360, fs)
    T_IN = 6.70
    f_in = int(round((T_IN - t0) * FPS))
    f_sh = f_in + int(round(0.76 * FPS))
    st = {'v1': [], 'v2': [], 'pL': []}

    def fn(n, t, x, mf):
        o = x.copy()
        if n >= f_in:
            u = (n - f_in) / FPS
            k = smooth(u / 0.07)
            dy = -70 * (1 - out_cubic(u / 0.10))
            tb = x.copy()
            if n < f_sh + 4:
                k2 = 1 - (smooth((n - f_sh) / 4.0) if n >= f_sh else 0)
                a1 = paint_line(tb, l1, k=k * k2, dy=dy)
                a2 = paint_line(tb, l2, k=k * k2, dy=dy)
                if n < f_sh:
                    st['v1'].append(vis_of(a1, mf))
                    st['v2'].append(vis_of(a2, mf))
                    st['pL'].append([vis_of(a2, mf, int(xa), int(xb)) for ch, xa, xb in l2.letters if ch != ' '])
            if n >= f_sh:
                u2 = (n - f_sh) / FPS
                kk = smooth(u2 / 0.10)
                paint_line(tb, lin, k=kk, sc=1.0 + 0.5 * (1 - out_back(u2 / 0.20)), cy=base1 - c1 / 2)
            o = comp_person(tb, x, mf)
        paint_kara(o, kc, ph, t)
        return o

    run(name, t0, dur, fn)
    print('visible L1 (palabra clave EL PITIDO) min %.2f medio %.2f | L2 medio %.2f min %.2f' % (min(st['v1']), np.mean(st['v1']), np.mean(st['v2']), min(st['v2'])))
    pl = np.mean(np.array(st['pL']), axis=0)
    print('visible por letra L2', [(c, round(float(v), 2)) for c, v in zip([c for c in L2 if c != ' '], pl)])
    par(name, 'CARTEL gigante detrás (2 renglones)', 'v08', 0.0, 2.7, 'pitido', 7.26 - t0)


# =====================================================================================
def v08b():
    name = 'v08b_CIFRAS-123'
    t0, dur = 0.90, 3.0
    P, _ = hair_top(t0, dur)
    mm = mask_mean(t0, dur)
    capT = 290
    sz = int(capT / (cap_h(ImageFont.truetype(IS_REG, 100)) / 100))
    f = ImageFont.truetype(IS_REG, sz)
    cap = cap_h(f)
    base = P + 80
    xs = [200, 540, 880]
    dig = [Line(d, f, x, base, colors={0: (VERDE if d == '2' else None)}, shadow=(22, 0.5, 8)) for d, x in zip('123', xs)]
    for d in dig:
        d.groups = [(a, c if c is not None else CREMA) for a, c in d.groups]
    print('P', P, 'sz', sz, 'cap', cap, 'cap/H %.1f%%' % (100 * cap / H), 'top', base - cap, 'base', base)
    # etiqueta eventual (versalitas chicas, interletra +15 %, palabra por palabra)
    fl = font(INTER, 44, 700)
    lab = [Line('TELE', fl, W / 2, 62, shadow=(10, 0.4, 3)), Line('TELE PRENDIDA', fl, W / 2, 62, shadow=(10, 0.4, 3))]
    for l in lab:
        l.groups = [(a, CREMA) for a, c in l.groups]
    t_d = 1.48
    f_d = [int(round((t_d + 0.15 * i - 2 / FPS - t0) * FPS)) for i in range(3)]
    f_end = int(round(3.5 - t0 + 0.0) * FPS) if False else int(round((3.55 - t0) * FPS))
    f_lab = [int(round((2.38 - 2 / FPS - t0) * FPS)), int(round((2.62 - 2 / FPS - t0) * FPS))]
    fs = ImageFont.truetype(FD + 'CrimsonPro/CrimsonPro[wght].ttf', 66)
    try:
        fs.set_variation_by_axes([400])
    except Exception:
        pass
    ph = [words_range(.48, 1.84)[:3], words_range(1.84, 2.62)[:3], words_range(2.62, 3.58)[:2], words_range(3.58, 4.4)[:3]]
    kc = kara_cache(ph, 1360, fs)
    st = [[], [], []]

    def fn(n, t, x, mf):
        o = x.copy()
        tb = x.copy()
        anyd = False
        for i, d in enumerate(dig):
            if n >= f_d[i]:
                u = (n - f_d[i]) / FPS
                k = smooth(u / 0.10)
                if n >= f_end:
                    k *= 1 - smooth((n - f_end) / 4.0)
                if k <= 0:
                    continue
                p = out_back(u / 0.23, 1.2)
                a = paint_line(tb, d, k=k, sc=0.85 + 0.15 * p, rot=-28 * (1 - out_cubic(u / 0.23)), dx=70 * (1 - p), dy=-260 * (1 - p),
                               cx=xs[i], cy=base - cap / 2)
                if n < f_end and u > 0.25:
                    st[i].append(vis_of(a, mf))
                anyd = True
        if anyd:
            # etiqueta: palabra por palabra mientras viven las cifras
            for j in (1, 0):
                if n >= f_lab[j] and n < f_end:
                    paint_line(tb, lab[j], k=1.0)
                    break
            o = comp_person(tb, x, mf)
        paint_kara(o, kc, ph, t)
        return o

    run(name, t0, dur, fn)
    print('visible cifras 1,2,3 (medio):', [round(float(np.mean(s)), 2) for s in st], 'min', [round(float(np.min(s)), 2) for s in st])
    par(name, 'CIFRAS 1 2 3 detrás de la cabeza', 'v08', 4.9, 7.9, 'entre', 1.48 - t0)


# =====================================================================================
def ventana_tile(prog):
    """textura RGBA premultiplicada 920x340 de la ventana (mock UI 'Tele.app'); prog = 0..1 avance de la linea roja"""
    Wt, Ht = 920, 340
    img = Image.new('RGBA', (Wt, Ht), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, 'RGBA')
    d.rounded_rectangle((0, 0, Wt - 1, Ht - 1), radius=16, fill=(22, 25, 32, 255))
    d.rounded_rectangle((0, 0, Wt - 1, 40), radius=16, fill=(38, 42, 52, 255))
    d.rectangle((0, 24, Wt - 1, 40), fill=(38, 42, 52, 255))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((16 + i * 24, 13, 28 + i * 24, 25), fill=c + (255,))
    ft = font(INTER, 20, 600)
    d.text((Wt / 2, 20), 'Tele — nueva sesión', font=ft, fill=(190, 196, 208, 255), anchor='mm')
    # panel izquierdo
    for i, tx in enumerate(['Tele prendida', 'Ruido de fondo', 'Silencio']):
        d.rounded_rectangle((18, 58 + i * 46, 220, 98 + i * 46), radius=8, fill=(52, 58, 72, 255) if i == 0 else (32, 36, 46, 255))
        d.text((34, 78 + i * 46), tx, font=font(INTER, 20, 600), fill=(235, 238, 245, 255), anchor='lm')
    # TV
    d.rounded_rectangle((300, 62, 640, 252), radius=14, outline=(120, 128, 146, 255), width=5, fill=(10, 12, 16, 255))
    rng = np.random.RandomState(3)
    for yy in range(74, 240, 6):
        v = int(rng.randint(40, 110))
        d.line((312, yy, 628, yy), fill=(v, v, v + 12, 255), width=3)
    d.rectangle((440, 252, 500, 272), fill=(120, 128, 146, 255))
    d.rectangle((410, 272, 530, 280), fill=(120, 128, 146, 255))
    # barras de sonido
    for i in range(16):
        hh = 18 + int(60 * abs(np.sin(i * 0.9)))
        d.rounded_rectangle((676 + i * 14, 252 - hh, 686 + i * 14, 252), radius=3, fill=(88, 176, 255, 255))
    # linea de tiempo
    d.rounded_rectangle((18, 292, Wt - 18, 326), radius=8, fill=(34, 38, 48, 255))
    for (a, b, c) in [(24, 220, (88, 176, 255)), (230, 420, (255, 183, 77)), (430, 700, (120, 220, 160)), (710, 880, (200, 140, 255))]:
        d.rounded_rectangle((a, 297, b, 321), radius=6, fill=c + (255,))
    # linea roja (playhead que se dibuja): y = mitad de la ventana
    if prog > 0:
        d.line((0, 176, int(Wt * prog), 176), fill=(255, 40, 40, 255), width=6)
    arr = np.asarray(img, np.float32) / 255
    arr[..., :3] *= arr[..., 3:4]
    return arr


def persp(tile, cx, cy, hw, hh, p, up=0):
    """warp perspectivo del tile a un lienzo; p=0 chica y torcida, 1 recta"""
    Ht, Wt = tile.shape[:2]
    s = 0.45 + 0.55 * p
    yaw = (1 - p)
    roll = np.deg2rad(9 * (1 - p))
    wl, wr = hh * s * (1 - 0.30 * yaw), hh * s * (1 + 0.30 * yaw)
    wx = hw * s * (1 - 0.12 * yaw)
    pts = np.float32([[-wx, -wl], [wx, -wr], [wx, wr], [-wx, wl]])
    R = np.float32([[np.cos(roll), -np.sin(roll)], [np.sin(roll), np.cos(roll)]])
    pts = pts @ R.T + np.float32([cx, cy + up * (1 - p)])
    src = np.float32([[0, 0], [Wt, 0], [Wt, Ht], [0, Ht]])
    M = cv2.getPerspectiveTransform(src, pts)
    return cv2.warpPerspective(tile, M, (W, H), flags=cv2.INTER_LINEAR)


def v11a():
    name = 'v11a_VENTANA-GIRA'
    t0, dur = 1.60, 3.4
    P, _ = hair_top(t0, dur)
    cx, cy, hw, hh = 540, P - 32, 460, 170
    T_IN = 2.28
    f_in = int(round((T_IN - t0) * FPS))
    f_out = f_in + int(round(1.85 * FPS))
    f_line0 = f_in + int(round(0.40 * FPS))
    n_line = int(round(1.4 * FPS))
    chin = P + 560
    f = font(INTER, 63, 700)
    ysub = chin + 170
    ws = [("entre", 1.48, 1.84), ("dejar la", 1.84, 2.38), ("tele", 2.38, 2.62), ("prendida", 2.62, 3.14), ("porque la", 3.14, 3.76),
          ("estás mirando", 3.76, 4.46), ("dejarla", 4.46, 5.04)]
    ws = [(t, a + 2 / FPS, b + 2 / FPS) for t, a, b in ws if t != 'prendida']      # «prendida» lo reemplaza el eventual dorado (una sola lectura por tramo)
    sub = chunk_sub(ws, ysub, f, shadow=(16, 0.6, 5))
    # EVENTUAL script dorado (como «Capcut» en la ref a 2,9 s): nombre de la cosa nombrada, otra tipografia, inclinado
    fg = ImageFont.truetype(IS_IT, fit_size(IS_IT, 'tele prendida', 0.62 * W))
    EV = Line('tele prendida', fg, W / 2, chin + 250, shadow=(18, 0.65, 6), color=(255, 196, 40))
    f_ev0, f_ev1 = int(round((2.62 + 2 / FPS - t0) * FPS)), int(round((3.14 + 2 / FPS - t0) * FPS))
    print('P', P, 'ventana y', cy - hh, '-', cy + hh, 'chin~', chin, 'ysub', ysub)
    st = []
    tiles = {}

    def tile_for(prog):
        k = int(round(prog * 40))
        if k not in tiles:
            tiles[k] = ventana_tile(k / 40)
        return tiles[k]

    def fn(n, t, x, mf):
        o = x.copy()
        if f_in <= n < f_out + 6:
            u = (n - f_in) / FPS
            p = out_cubic(u / (10 / FPS))
            prog = clamp((n - f_line0) / n_line)
            tile = tile_for(prog)
            lay = persp(tile, cx, cy, hw, hh, p, up=60)
            if n >= f_out:
                q = (n - f_out) / 5.0
                lay = cv2.GaussianBlur(lay, (0, 0), 1 + 12 * smooth(q)) * (1 - smooth(q))
            a = lay[..., 3]
            sh = cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, 0], [0, 1, 14]]), (W, H)), (0, 0), 14) * 0.5
            tb = x * (1 - sh)[..., None]
            tb = tb * (1 - a[..., None]) + lay[..., :3] * 255
            o = comp_person(tb, x, mf)
            if n < f_out and u > 0.35:
                st.append(vis_of(a, mf))
        paint_chunks(o, sub, t)
        if f_ev0 <= n < f_ev1 + 3:
            u = (n - f_ev0) / FPS
            k = smooth(u / 0.07) * (1 - (smooth((n - f_ev1) / 3.0) if n >= f_ev1 else 0))
            paint_line(o, EV, k=k, sc=0.9 + 0.1 * out_back(u / 0.2), rot=4.0, cx=W / 2, cy=chin + 215)
        return o

    run(name, t0, dur, fn)
    print('visible ventana medio %.2f min %.2f' % (np.mean(st), np.min(st)))
    par(name, 'VENTANA gira, detrás del pelo', 'v11', 1.0, 4.4, 'tele', T_IN + 0.1 - t0)


# =====================================================================================
def skin_mask(fr_u8):
    ycc = cv2.cvtColor(fr_u8, cv2.COLOR_RGB2YCrCb)
    Cr, Cb = ycc[..., 1], ycc[..., 2]
    s = ((Cr > 135) & (Cr < 175) & (Cb > 80) & (Cb < 128)).astype(np.uint8)
    s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    s = cv2.erode(s, np.ones((3, 3), np.uint8))      # sin dilatar: el borde oscuro del dedo no debe asomar sobre la placa
    return cv2.GaussianBlur(s.astype(np.float32), (0, 0), 1.0)


def card_rgba(rows_on):
    """placa tipo UI card (indigo + blanco), 600x(alto) -> RGBA float premultiplicada en lienzo."""
    cw, ch = 640, 232
    rows_on = max(rows_on, 1)
    img = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, 'RGBA')
    d.rounded_rectangle((0, 0, cw - 1, ch - 1), radius=14, fill=(255, 255, 255, 255))
    d.rounded_rectangle((0, 0, cw - 1, 84), radius=14, fill=(75, 79, 232, 255))
    d.rectangle((0, 60, cw - 1, 84), fill=(75, 79, 232, 255))
    d.text((28, 42), 'DEJAR LA TELE PRENDIDA', font=font(INTER, 29, 800), fill=(255, 255, 255, 255), anchor='lm')
    d.text((28, 116), 'porque…', font=font(INTER, 22, 600), fill=(110, 114, 140, 255), anchor='lm')
    if rows_on >= 1:
        d.rounded_rectangle((24, 136, cw - 24, 208), radius=36, fill=(236, 237, 252, 255))
        d.ellipse((38, 152, 66, 180), fill=(75, 79, 232, 255))
        d.text((84, 172), 'la estás mirando', font=font(INTER, 30, 700), fill=(30, 33, 70, 255), anchor='lm')
    if rows_on >= 2:
        d.rounded_rectangle((24, 232, cw - 24, 322), radius=36, fill=(255, 235, 235, 255))
        d.ellipse((38, 262, 66, 290), fill=(255, 92, 92, 255))
        d.text((84, 277), 'no parás de escuchar el pitido', font=font(INTER, 27, 700), fill=(110, 30, 30, 255), anchor='lm')
    return img, cw, ch


def v01d():
    name = 'v01d_PLACA-MANOS'
    t0, dur = 1.20, 3.5
    P, _ = hair_top(t0, dur)
    chin = P + 560
    cx, ytop = W // 2, 1050
    T_IN = 1.84 - 2 / FPS
    f_in = int(round((T_IN - t0) * FPS))
    f_row = int(round((3.14 - 2 / FPS - t0) * FPS))
    fsb = font(INTER, 43, 800)
    ws = [(t, a + 2 / FPS, b + 2 / FPS) for t, a, b in WD if 1.4 < a < 4.8]
    sub = chunk_sub(ws, chin + 95, fsb, upper=True, shadow=(12, 0.6, 4), track=2)
    cards = {}
    for r in (0, 1):
        im, cw, ch = card_rgba(r)
        full = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        full.paste(im, (cx - cw // 2, ytop))
        arr = np.asarray(full, np.float32) / 255
        sh = cv2.GaussianBlur(cv2.warpAffine(arr[..., 3], np.float32([[1, 0, 0], [0, 1, 16]]), (W, H)), (0, 0), 14) * 0.35
        cards[r] = (arr, sh)
    box = (cx - 320, ytop, cx + 320, ytop + 232)
    print('P', P, 'chin~', chin, 'placa', box)
    st = {'hand': [], 'cover': []}

    def fn(n, t, x, mf):
        o = x.copy()
        if n >= f_in:
            arr, sh = cards[1 if n >= f_row else 0]
            u = (n - f_in) / FPS
            k = smooth(u / 0.07)
            ay = int((1 - out_cubic(u / 0.2)) * 40)
            a_, s_ = (xf(arr[..., 3], dy=ay), xf(sh, dy=ay)) if ay else (arr[..., 3], sh)
            rgb = xf(arr[..., :3], dy=ay) if ay else arr[..., :3]
            tb = x * (1 - (s_ * k)[..., None])
            tb = tb * (1 - (a_ * k)[..., None]) + rgb * 255 * (a_ * k)[..., None]
            # manos delante: piel dentro del recorte y dentro de la caja de la placa
            sk = skin_mask(np.clip(x, 0, 255).astype(np.uint8)) * mf
            reg = np.zeros((H, W), np.float32)
            reg[box[1] - 40:box[3] + 40, box[0]:box[2]] = 1
            fm = sk * reg
            o = tb * (1 - fm[..., None]) + x * fm[..., None]
            if n > f_in + 6:
                st['cover'].append(float(fm[box[1]:box[3], box[0]:box[2]].mean()))
        paint_chunks(o, sub, t)
        return o

    run(name, t0, dur, fn)
    print('mano delante de la placa: %% del area de la placa tapada por manos medio %.1f max %.1f' % (100 * np.mean(st['cover']), 100 * np.max(st['cover'])))
    par(name, 'PLACAS detrás de las manos', 'v01', 1.6, 5.1, 'dejar', T_IN + 2 / FPS - t0)


# =====================================================================================
def v13a():
    name = 'v13a_HOOK-DETRAS'
    t0, dur = 0.0, 4.4
    P, _ = hair_top(t0, 0.7)
    s1 = font(IS_IT, 96)
    l1_txt, l2_txt, l3_txt = '¿Dejás la tele prendida', 'POR EL PITIDO', 'EN EL OÍDO?'
    # tamanos: script ~74 % del ancho; coral 85 %; blanca 76 % (medidos en la ref)
    sz1 = fit_size(IS_IT, l1_txt, 0.62 * W)     # nuestro pelo esta mas alto que el de la ref: los 3 renglones se achican para que la clave quede SOBRE el pelo
    f1 = ImageFont.truetype(IS_IT, sz1)
    sz2 = fit_size(ANTON, l2_txt, 0.70 * W)
    f2 = ImageFont.truetype(ANTON, sz2)
    sz3 = fit_size(ANTON, l3_txt, 0.62 * W)
    f3 = ImageFont.truetype(ANTON, sz3)
    c2, c3 = cap_h(f2), cap_h(f3)
    # alturas: la palabra clave (coral) queda SOBRE el pelo; el 3.er renglon entra detras de la frente
    HAIR_MIN = 262
    base2 = int(HAIR_MIN - 18)
    base3 = base2 + int(0.22 * c3) + c3
    base1 = base2 - c2 - int(0.28 * c2)
    print('P(0-0.7s)', P, 'sz', sz1, sz2, sz3, 'cap coral', c2, 'cap blanca', c3, 'bases', base1, base2, base3, 'top1', base1 - cap_h(f1))
    WH = (255, 255, 255)
    L1 = Line(l1_txt, f1, W / 2, base1, shadow=(14, 0.6, 5), color=WH)
    L2 = Line(l2_txt, f2, W / 2, base2, shadow=(16, 0.6, 6), stroke=3, stroke_color=WH, color=CORAL)
    L3 = Line(l3_txt, f3, W / 2, base3, shadow=(16, 0.6, 6), color=WH)
    # eventual: 2 renglones fundido 5 cuadros, coral grande con resplandor
    e1_t, e2_t = 'PORQUE LA ESTÁS', 'MIRANDO'
    fe1 = ImageFont.truetype(ANTON, fit_size(ANTON, e1_t, 0.62 * W))
    fe2 = ImageFont.truetype(ANTON, fit_size(ANTON, e2_t, 0.92 * W))
    E1 = Line(e1_t, fe1, W / 2, 1245, shadow=(18, 0.6, 5), color=WH)
    E2 = Line(e2_t, fe2, W / 2, 1245 + 36 + cap_h(fe2), shadow=(18, 0.6, 5), color=CORAL)
    glow = cv2.GaussianBlur(E2.alpha, (0, 0), 20) * 0.9
    f_e = int(round((3.14 + 3 / FPS) * FPS))
    f_eo = int(round(4.26 * FPS))
    f_co = int(round(2.90 * FPS))
    st = {'l1': [], 'l2': [], 'l3': [], 'l3w': []}
    NAPP = int(0.7 * FPS)

    def fn(n, t, x, mf):
        xx, mm = x, mf
        if n < NAPP:      # la persona llega desenfocada y grande (como la ref)
            q = 1 - smooth(n / NAPP)
            sc = 1 + 0.12 * q
            sg = 11 * q
            xx = cv2.GaussianBlur(xf(x, sc=sc, cx=W / 2, cy=H * 0.55), (0, 0), max(sg, 0.01))
            mm = cv2.GaussianBlur(xf(mf, sc=sc, cx=W / 2, cy=H * 0.55), (0, 0), max(sg, 0.01))
        tb = xx.copy()
        kc = 1.0 if n < f_co else 1 - smooth((n - f_co) / 6.0)
        if kc > 0:
            a1 = paint_line(tb, L1, k=kc)
            a2 = paint_line(tb, L2, k=kc)
            a3 = paint_line(tb, L3, k=kc)
            if n < f_co:
                st['l1'].append(vis_of(a1, mm))
                st['l2'].append(vis_of(a2, mm))
                st['l3'].append(vis_of(a3, mm))
        o = comp_person(tb, xx, mm)
        if f_e <= n < f_eo + 4:
            u = (n - f_e) / FPS
            k = smooth(u / (5 / FPS))
            if n >= f_eo:
                k *= 1 - smooth((n - f_eo) / 4.0)
            o *= 1 - 0.0
            paint_line(o, E1, k=k)
            g = (glow * k * 0.8)[..., None]
            o = o * (1 - g) + np.float32(CORAL) * g
            paint_line(o, E2, k=k, sc=0.94 + 0.06 * out_back(u / 0.18))
        return o

    run(name, t0, dur, fn)
    print('LEGIBILIDAD (visible): L1 script min %.2f | L2 coral CLAVE min %.2f medio %.2f | L3 blanca min %.2f medio %.2f' %
          (min(st['l1']), min(st['l2']), np.mean(st['l2']), min(st['l3']), np.mean(st['l3'])))
    par(name, 'HOOK 3 renglones detrás cabeza', 'v13', 0.0, 4.0, 'pitido', 0.0)


if __name__ == '__main__':
    import os
    m = sys.argv[1]
    if m == 'v08a':
        v08a(int(sys.argv[2]) if len(sys.argv) > 2 else 40)
    else:
        globals()[m]()
