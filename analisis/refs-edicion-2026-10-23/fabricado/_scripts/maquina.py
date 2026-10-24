import sys, time, json
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
from lib_texto import *

SRC = D + "FOUNDER/FOUNDER-H46-TRES-RAZONES/ad2/01.mp4"
OUT = D + "EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/MAQUINA/nuestro.mp4"
T0, DUR = 0.0, 6.9
GAP = 50  # px entre el borde inferior del último renglón y el pelo (medido por cuadro)
SIZE = 84
PAL = [("Si", 0.0, 0.3), ("te", 0.3, 0.5), ("despertás", 0.5, 1.18), ("y", 1.18, 1.32), ("lo", 1.32, 1.5),
       ("primero", 1.5, 1.78), ("que", 1.78, 1.94), ("escuchás", 1.94, 2.42)]
L1, L2 = "Si te despertás y lo", "primero que escuchás"
SECO = [(2.58, 3.30, "es ese pitido"), (3.30, 4.40, "en el oído,"), (4.48, 5.42, "estas son tres razones"),
        (5.42, 6.06, "para probar"), (6.06, 6.90, "algo distinto")]
F = font(SIZE)
LH = int(SIZE * 1.2)
assert max(F.getlength(s) for s in [L1, L2] + [x[2] for x in SECO]) <= 0.9 * W

ap = []
for i, (w, a, b) in enumerate(PAL):
    n = len(w)
    for k in range(n):
        ap.append(a + (b - a) * 0.88 * k / max(n - 1, 1) if n > 1 else a)
    if i < len(PAL) - 1:
        ap.append(b)
del ap[len(L1)]  # el espacio entre renglones no es un carácter
assert len(ap) == len(L1) + len(L2)
T_FIN = max(ap)

# pelo por cuadro (pelo_frames.py, yolov8n-pose + luma), mediana móvil de 9 cuadros
pe = json.load(open("C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts/pelo_E.json"))
raw = [(r or {}).get("pelo") for r in pe]
last = next(v for v in raw if v)
for i, v in enumerate(raw):
    if v:
        last = v
    raw[i] = last
PELO = [int(np.median(raw[max(0, i - 4):i + 5])) for i in range(len(raw))]


def layer_for(i, t):
    pelo = PELO[min(i, len(PELO) - 1)]
    base = pelo - GAP  # baseline del último renglón
    if t < 2.58:
        n = sum(1 for a in ap if a <= t)
        typing = n < len(ap)
        # cursor pegado a la última letra; titila (8 cuadros) tipeando y los 0,5 s siguientes
        blink = (i // 8) % 2 == 0
        cur = blink and (typing or t < T_FIN + 0.5)
        img = render_lines([[(L1, F, BLANCO)], [(L2, F, ACENTO)]], LH, visible=n, cursor=cur, align="left",
                           cursor_color=ACENTO if n > len(L1) else BLANCO)
        asc = F.getmetrics()[0]
        return img, (W - img.width) // 2, base - (40 + asc + LH)
    for a, b, txt in SECO:
        if a <= t < b:
            img = render_lines([[(txt, F, BLANCO)]], LH)
            return img, (W - img.width) // 2, base - (40 + F.getmetrics()[0])
    return None, 0, 0


def frames():
    for i, fr in enumerate(read_frames(SRC, T0, DUR)):
        img, x, y = layer_for(i, i / FPS)
        if img is not None:
            fr = comp(fr, img, x, y)
        yield fr


t = time.time()
write_video(frames(), OUT, SRC, T0, DUR)
print("render s", round(time.time() - t, 1), "pelo min/med/max", min(PELO), int(np.median(PELO)), max(PELO))
json.dump({"nombre": "MAQUINA", "ref": "v04", "t0": 0.0, "t1": 3.5, "palabra": "despertás/escuchás (tipeo letra a letra)",
           "t_palabra_nuestro": 0.5}, open(OUT.replace("nuestro.mp4", "par.json"), "w"), ensure_ascii=False)
contact(OUT, OUT.replace("nuestro.mp4", "_hoja.png"), fps=3, cols=4, rows=4)
