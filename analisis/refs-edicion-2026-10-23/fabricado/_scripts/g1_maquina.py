"""MAQUINA v2 (G1, 23-10): replica capa por capa v04 0-3,5 s sobre clip E (FOUNDER-H46 ad2/01.mp4).
Medido en la ref (30 fps, coords 1080): Poppins Bold 55 px, blanco (255,255,249) y celeste (212,246,244); lh 53; sombra suave.
Bloque A cae (-60 px en 8 cuadros, ease-out, dx +20->0) · B sube 45 px lineal y se corre 30 px a la derecha · 2 renglones tipeados
(centrados, layout del texto completo, cursor blanco 4x69 sin parpadeo) · bloques SECO · corte con reencuadre."""
import sys, time, json
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
from g1_lib import *

SRC = D + "FOUNDER/FOUNDER-H46-TRES-RAZONES/ad2/01.mp4"
OUT = D + "EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/MAQUINA/nuestro.mp4"
T0, DUR = 0.0, 6.9
SIZE, LH = 55, 53
BL = (255, 255, 249)
CE = (212, 246, 244)
F = font(SIZE)

# ---- pelo por cuadro (pelo_frames.py), mediana 15 ----
pe = json.load(open("C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts/pelo_E.json"))
raw = [(r or {}).get("pelo") for r in pe]
last = next(v for v in raw if v)
for i, v in enumerate(raw):
    if v:
        last = v
    raw[i] = last
_med = [int(np.median(raw[max(0, i - 7):i + 8])) for i in range(len(raw))]
PELO = [min(_med[max(0, i - 9):i + 10]) for i in range(len(_med))]  # envolvente: la cabeza más alta de ±0,3 s (el sub no la pisa)

# ---- curva de tipeo de la REF (x1 medido a 30 fps; incluye cursor 12 px). n(t) por frecuencia de la ref ----
REF_L1 = "es imposible que tu vídeo"
REF_L2 = "no se haga viral"
S1 = [(1.1, 211), (1.133, 243), (1.167, 259), (1.267, 274), (1.3, 367), (1.333, 402), (1.433, 451), (1.467, 505), (1.5, 585),
      (1.533, 622), (1.567, 675), (1.7, 727), (1.733, 777), (1.833, 829), (1.867, 888 + 12)]
S2 = [(1.9, 391), (1.933, 409), (1.967, 435), (2.0, 469), (2.1, 486), (2.133, 553), (2.167, 591), (2.267, 646), (2.3, 696), (2.333, 759 + 12)]


def curva(samples, text, x0):
    out = []
    for t, x1 in samples:
        w = x1 - 12 - x0
        n = max((k for k in range(1, len(text) + 1) if F.getlength(text[:k]) <= w + 4), default=1) if w > 0 else 1
        out.append((t, n))
    ts0, ts1 = out[0][0], out[-1][0]
    return [((t - ts0) / (ts1 - ts0), n / len(text)) for t, n in out]


C1 = curva(S1, REF_L1, 174)
C2 = curva(S2, REF_L2, 318)


def n_de(curv, tau, L):
    f = 0.0
    for a, b in curv:
        if tau >= a:
            f = b
    return max(1, min(L, int(round(f * L + 0.49))))


# ---- guion nuestro ----
A_TXT, A_T = "Si te despertás", (0.0, 1.18)
B_TXT, B_T = "y lo primero", (1.18, 1.85)
TL1, TL2 = "que escuchás es ese pitido", "en el oído,"
L1_T, L2_T, CUR_FIN, TY_FIN = (1.88, 2.65), (2.68, 3.11), 3.28, 124 / 30
SECO = [(4.48, 5.42, "estas son tres razones", BL), (5.42, 6.06, "para probar", BL), (6.06, 6.90, "algo distinto", CE)]
CORTES = [(124 / 30, 133 / 30)]  # JUMP CUT real en la pausa «oído,»(4,04) -> «estas»(4,48): se saca 0,30 s de video y audio (ref: 2,87-2,90, plano fijo, escala 1,001)

# movimiento medido de A (top - 390) y dx de centro, cada 0,067 s
A_Y = [-60, -45, -29, -14, -8, -8, -3, 0]
A_X = [20, 14, 9, 4, 1, 0, 0, 0]


def interp(vals, k):
    k = min(max(k, 0), len(vals) - 1)
    a = int(k)
    b = min(a + 1, len(vals) - 1)
    return vals[a] + (vals[b] - vals[a]) * (k - a)


def sombra(txt):
    a = txt.split()[3]
    sh = Image.new("RGBA", txt.size, (0, 0, 0, 0))
    sh.putalpha(a.point(lambda v: int(v * 0.75)))
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    s2 = Image.new("RGBA", txt.size, (0, 0, 0, 0))
    s2.paste(sh, (0, 5))
    return Image.alpha_composite(s2, txt)


PAD = 40


def bloque(lines, vis=None, cursor_line=None):
    """lines=[(texto,color)]; centrado; layout con texto completo; vis=[n por renglón]. Devuelve (img, baseline_ultimo_renglon_en_img)."""
    ws = [F.getlength(t) for t, _ in lines]
    asc, desc = F.getmetrics()
    ww, hh = int(max(ws) + 2 * PAD + 40), int(LH * (len(lines) - 1) + asc + desc + 2 * PAD + 20)
    im = Image.new("RGBA", (ww, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for li, (t, c) in enumerate(lines):
        n = len(t) if vis is None else vis[li]
        x = (ww - ws[li]) / 2
        by = PAD + asc + li * LH
        if n > 0:
            d.text((x, by), t[:n], font=F, fill=c + (255,), anchor="ls")
        if cursor_line == li:
            cx = x + F.getlength(t[:n]) + 7.5
            d.rectangle([cx, by - 57, cx + 4, by + 12], fill=BL + (255,))
    base = PAD + asc + LH * (len(lines) - 1)
    return sombra(im), base


LOG = []


def put(fr, img, base_img, cx, baseline):
    x, y = cx - img.width / 2, baseline - base_img
    bb = img.split()[3].point(lambda v: 255 if v > 200 else 0).getbbox()
    if bb:
        LOG.append((int(x + bb[0]), int(x + bb[2]), int(y + bb[1]), int(y + bb[3])))
    return comp(fr, img, x, y)


def frames():
    for t, fr in frames_con_cortes(SRC, T0, DUR, CORTES):
        i = int(round(t * FPS))
        pelo = PELO[min(i, len(PELO) - 1)]
        _m = len(LOG)
        if A_T[0] <= t < A_T[1]:
            k = t * FPS / 2
            img, b = bloque([(A_TXT, CE)])
            fr = put(fr, img, b, 540 + interp(A_X, k), PELO[15] - 63 + interp(A_Y, k))
        elif B_T[0] <= t < B_T[1]:
            tau = (t - B_T[0]) / (0.6)  # ref: 15 cuadros de subida
            img, b = bloque([(B_TXT, CE)])
            fr = put(fr, img, b, 540 - 24 + 30 * min(tau, 1), PELO[int(B_T[0] * FPS)] - 34 - 45 * min(tau, 1))
        elif L1_T[0] <= t < TY_FIN:
            if t < L2_T[0]:
                n1 = n_de(C1, (t - L1_T[0]) / (L1_T[1] - L1_T[0]), len(TL1))
                n2, cl = 0, 0
            else:
                n1 = len(TL1)
                n2 = n_de(C2, (t - L2_T[0]) / (L2_T[1] - L2_T[0]), len(TL2))
                cl = 1
            cur = 0 if t < L2_T[0] else (1 if t < CUR_FIN else None)
            img, b = bloque([(TL1, BL), (TL2, CE)], vis=[n1, n2], cursor_line=cur)
            fr = put(fr, img, b, 532 + 8, pelo - 46)
        else:
            for a, bb, txt, c in SECO:
                if a <= t < bb:
                    img, b = bloque([(txt, c)])
                    fr = put(fr, img, b, 540, pelo - 76)
        if len(LOG) == _m:
            LOG.append(None)
        yield fr


if __name__ == "__main__":
    t = time.time()
    write_cortes(frames(), OUT, SRC, T0, DUR, CORTES)
    print("render s", round(time.time() - t, 1))
    json.dump({"pelo": PELO, "bbox": LOG}, open(OUT.replace("nuestro.mp4", "g1_log.json"), "w"))
    json.dump({"nombre": "MAQUINA", "ref": "v04", "t0": 0.0, "t1": 4.0, "palabra": "tipeo letra a letra",
               "t_palabra_nuestro": 1.88}, open(OUT.replace("nuestro.mp4", "par.json"), "w"), ensure_ascii=False)
