#!/usr/bin/env python
"""MUESTRA 02-11, no es regla vigente.

particulas_detras.py — TEXTO DINÁMICO CORRIDO (palabra por palabra, rebote corto) + una PALABRA GIGANTE DETRÁS
de la persona (la silueta tapa parte de las letras) con un ESTALLIDO DE PARTÍCULAS que también va detrás de la
persona. Paleta «Lima eléctrica»: texto #FFFFFF · acento #C6FF3D · secundario #5B5BFF · nube #101010 ·
Bricolage Grotesque 800.

Pedido del coordinador 02-11 ([TAREA: HERRAMIENTA · MUESTRA-LIMA-PARTICULAS-DETRAS]) sobre la pieza
FOUNDER-H66-R4-SOLO-LA-EDAD ad1. NO toca originales: trabaja sobre una carpeta con COPIAS.

Carpeta de trabajo <T>:
  base.mp4                          a-roll con audio (copia de edit/av_nosubs_prebroll.mp4)
  timeline.json                     palabras {text, s, e} en el tiempo de salida
  _compose/video_concat_alfa.mp4    recorte (matte_matanyone.py --sin-verde: RVM + detector)
  _compose/video_concat_frente.mp4  el mismo video con el borde descontaminado (va CON la alfa)

Uso:
  python scripts/componer/particulas_detras.py <T>                   → <T>/final.mp4 · sin_texto.mp4 · _composicion.json
  python scripts/componer/particulas_detras.py <T> --cuadros 48,118  → <T>/_prueba/c048.png … (sin codificar)
  python scripts/componer/particulas_detras.py <T> --verificar       → base vs final fuera de las capas · audio
  python scripts/componer/particulas_detras.py <T> --tira OUT.png --tiempos 0.5,1.7,3.95
  --sin-sfx (sin el whoosh) · --crf 15

Composición DETRÁS (α = persona, F = frente, A/P = capa detrás y su color premultiplicado, G = emisión aditiva):
  final = base·(1−A) + A·α·F + (1−α)·(P + G)   → donde A = G = 0 el cuadro es la base EXACTA.
Encima: el corrido con su nube (#101010, 0,85, alcance ≈0,34 × alto de letra, corrida abajo-derecha).
Partículas: arrastre lineal + gravedad en forma CERRADA (sin estado: cualquier cuadro se arma solo). Chispa =
trazo con desenfoque de movimiento (obturador 180°) que se enfría de blanco a su color; brasas que flotan y
titilan; pocos bokeh. Sin destello ni anillo.
"""
import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path.home() / ".claude" / "skills" / "edicion-aroll"))
from venc import venc  # noqa: E402  (NVENC p5 si hay; si no, libx264)

NO_VENTANA = 0x08000000 if sys.platform == "win32" else 0
FUENTE = RAIZ / "fonts" / "EventualA" / "44-bricolage_grotesque.ttf"   # estática, ExtraBold 800
FUENTE_CHICA = RAIZ / "fonts" / "EventualA" / "41-dm_sans.ttf"          # sólo rótulos de la tira
SFX = RAIZ / "SONIDOS" / "Fast Whoosh 10.WAV"

W, H = 1080, 1920
BLANCO = np.array([1.0, 1.0, 1.0], np.float32)
LIMA = np.array([0xC6, 0xFF, 0x3D], np.float32) / 255
AZUL = np.array([0x5B, 0x5B, 0xFF], np.float32) / 255
NUBE = np.float32(0x10 / 255)
CALIENTE = {"lima": np.array([1.0, 1.0, 0.93], np.float32), "blanco": BLANCO,
            "azul": np.array([0.86, 0.88, 1.0], np.float32)}
Y_PART = 1320        # debajo de esto la persona ocupa todo el ancho: ninguna capa detrás se ve

# El guion CON tildes (job.json `g` de la pieza); timeline.json trae las palabras sin tildes.
GUION = ("Es la edad. Si tenés más de 45, seguro te dijeron eso del zumbido en el oído. "
         "La edad tiene que ver, pero no como te lo contaron.")

PLAN = {
    "S": 108,                  # cuerpo del renglón 1 (px de fuente); cada bloque se ajusta a ancho_max
    "ancho_max": 0.85,         # renglón más largo ≤ 85 % del ancho
    "piramide": 1.14,          # renglón 2 = +14 %, lima, más grueso (trazo del mismo color: 800 es el tope)
    "trazo_piramide": 0.024,
    "sobre_hombros": 26,       # tope de la mayúscula del renglón 1 = línea de hombros más baja + 26 px
    "bloques": [               # índices de palabra de timeline.json
        {"lineas": [[0, 1, 2]], "fin": "corte"},
        {"lineas": [[3, 4, 5, 6], [7]]},                 # SI TENÉS MÁS DE / 45
        {"lineas": [[8, 9, 10]]},
        {"lineas": [[11, 12]], "fin": "detras"},
        {"lineas": [[17, 18, 19, 20, 21]], "S": 86},     # la concesión, más chica
        {"lineas": [[22, 23, 24], [25, 26, 27]]},        # PERO NO COMO / TE LO CONTARON.
    ],
    # hundir: línea de base = pelo más alto del tramo + hundir × cap. texto_detras.py usa 1/3; acá con 1/3 la
    # coronilla (una cúpula angosta) tapaba ~6 % de las letras y no se leía «detrás» (Gemma + 1 cuadro mirado).
    "detras": {"palabra": 13, "texto": "ZUMBIDO", "ancho": 0.86, "fin": "corte", "hundir": 0.55},
    "estallidos": [{"palabra": 7, "tipo": "menor"}, {"palabra": 13, "tipo": "mayor"}],
    "sfx": {"palabra": 13, "db": -12.0, "pico_tras_entrada": 0.08},
}

EST = {
    # colores = (lima, blanco, azul). El azul #5B5BFF sobre el techo de madera se ve VIOLETA: fuera de las chispas.
    # k bajo + g alto = la chispa sigue rápida (estela larga) y hace ARCO al caer, como la de metal; con k 3,5-5 a
    # los 0,2 s ya era un punto (Gemma: «puntos sueltos»).
    # vida_brasa: las brasas llevan la cola del estallido (0,5-0,8 s); las chispas mueren antes (en 128 = 0,43 s,
    # con vida 0,45-0,78 quedaban guiones por todo el techo = purpurina).
    "mayor": dict(chispas=260, brasas=28, bokeh=10, vida=(0.30, 0.62), vida_brasa=(0.55, 0.85), vel=(700.0, 2800.0),
                  k=(2.0, 3.2), g=1100.0, frente=0.30, emision=0.06, colores=(0.62, 0.38, 0.0)),
    "menor": dict(chispas=46, brasas=8, bokeh=0, vida=(0.25, 0.48), vida_brasa=(0.40, 0.60), vel=(700.0, 1800.0),
                  k=(3.0, 4.5), g=1100.0, frente=0.0, emision=0.04, colores=(0.65, 0.35, 0.0)),
}
# brillo de las chispas: σ≈8 px y σ≈20 px, en VECES la energía del núcleo (aditivo). Medido 02-11: con 9/14 el
# hueco sobre la cabeza subía +52 niveles de media en el pico = destello; una chispa real es núcleo quemado + halo chico.
K_GLOW1, K_GLOW2 = 2.0, 1.0
ESTELA = 1.0                    # largo de la estela de la chispa en cuadros (obturador 360°: se lee como chispa)
SIGMA_CHISPA, SIGMA_GRUESA, SIGMA_BRASA = 1.2, 2.1, 2.6
GRUESAS = 0.30                  # chispas «cerca de cámara»: más gruesas → profundidad (todas iguales = abanico plano)


# ───────────────────────────── utilidades ─────────────────────────────
def lum_rel(rgb):
    """Luminancia relativa WCAG de sRGB 0..1 (…,3)."""
    c = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def luma709(rgb):
    return 255.0 * (0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2])


def contraste(Lt, Lf):
    a, b = max(Lt, Lf), min(Lt, Lf)
    return (a + 0.05) / (b + 0.05)


def resorte(u, zeta, t_pico):
    """0 → 1 con rebote corto: sobreoscila e^(−ζπ/√(1−ζ²)) en t_pico y se asienta. u en s."""
    if u <= 0:
        return 0.0
    wd = math.pi / t_pico
    wn = wd / math.sqrt(1 - zeta * zeta)
    s = zeta * wn
    return 1 - math.exp(-s * u) * (math.cos(wd * u) + (s / wd) * math.sin(wd * u))


def suave(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


_FUENTES = {}


def fuente(S, ruta=FUENTE):
    S = int(round(S))
    k = (str(ruta), S)
    if k not in _FUENTES:
        _FUENTES[k] = ImageFont.truetype(str(ruta), S)
    return _FUENTES[k]


def cap_de(S):
    return -fuente(S).getbbox("H", anchor="ls")[1]


def render_texto(txt, S, trazo=0):
    """Máscara float 0..1 del texto y el ORIGEN (pluma, línea de base) dentro de la máscara."""
    f = fuente(S)
    l, t, r, b = f.getbbox(txt, anchor="ls", stroke_width=trazo)
    pad = 4 + trazo
    img = Image.new("L", (r - l + 2 * pad, b - t + 2 * pad), 0)
    ImageDraw.Draw(img).text((pad - l, pad - t), txt, font=f, fill=255, anchor="ls",
                             stroke_width=trazo, stroke_fill=255)
    return np.asarray(img, np.float32) / 255.0, (pad - l, pad - t)


def colocar(mask, org, pluma, centro, escala, dx, dy, y0, alto):
    """La máscara (origen `org`) con su pluma en `pluma`, escalada `escala` alrededor de `centro`, corrida
    (dx, dy), dentro de una franja de filas [y0, y0+alto) de ancho completo."""
    cx, cy = centro[0], centro[1] - y0
    px, py = pluma[0], pluma[1] - y0
    tx = cx + escala * (px - org[0] - cx) + dx
    ty = cy + escala * (py - org[1] - cy) + dy
    M = np.float32([[escala, 0, tx], [0, escala, ty]])
    return cv2.warpAffine(mask, M, (W, alto), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def decodificador(path, fmt, escala=None):
    ch = 3 if fmt == "rgb24" else 1
    w, h = (W, H) if escala is None else escala
    cmd = ["ffmpeg", "-v", "error", "-i", str(path)]
    if escala is not None:
        cmd += ["-vf", f"scale={w}:{h}:flags=area"]
    cmd += ["-f", "rawvideo", "-pix_fmt", fmt, "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, creationflags=NO_VENTANA, bufsize=w * h * ch * 2)
    n = w * h * ch
    try:
        while True:
            buf = p.stdout.read(n)
            if len(buf) < n:
                break
            a = np.frombuffer(buf, np.uint8)
            yield a.reshape(h, w, 3) if ch == 3 else a.reshape(h, w)
    finally:
        p.stdout.close()
        p.wait()


def probar(path):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=r_frame_rate,nb_frames,width,height", "-of", "json", str(path)],
                       capture_output=True, text=True, creationflags=NO_VENTANA).stdout
    s = json.loads(o)["streams"][0]
    n, d = s["r_frame_rate"].split("/")
    return float(n) / float(d), int(s["nb_frames"]), int(s["width"]), int(s["height"])


# ───────────────────────────── geometría de la persona ─────────────────────────────
def geometria(alfa_mp4, base_mp4, n):
    """Por cuadro: tope del pelo, centro de la cabeza, cuello, hombros (de la alfa) + cortes de salto (de la base)."""
    geo = []
    for a in decodificador(alfa_mp4, "gray"):
        m = a > 127
        filas = np.flatnonzero(m.any(1))
        top = int(filas[0])
        ys, xs = np.nonzero(m[top:top + 150])
        cx = float(xs.mean())
        anch = m.sum(1)
        seg = anch[top + 200:top + 800]
        ny = int(np.argmin(seg)) + top + 200
        hw = float(np.median(anch[top + 150:top + 350]))
        hy = next((y for y in range(top + 450, H) if anch[y] > 1.7 * hw), H)
        ye = ny - 70
        cols = np.flatnonzero(m[ye])
        geo.append(dict(top=top, cx=cx, neck_y=ny, hombros=hy, ye=ye, xl=int(cols[0]), xr=int(cols[-1])))
    dif, prev = [], None
    for g in decodificador(base_mp4, "gray", escala=(270, 480)):
        g = g.astype(np.float32)
        dif.append(0.0 if prev is None else float(np.abs(g - prev).mean()))
        prev = g
    dif = np.array(dif)
    med = float(np.median(dif[1:]))
    cortes = []
    for i in range(1, len(dif)):     # corte de salto = pico AISLADO de diferencia entre cuadros (≥3× la mediana y ≥1,8× sus vecinos)
        vec = np.concatenate([dif[max(1, i - 2):i], dif[i + 1:i + 3]])
        if dif[i] >= 3 * med and (len(vec) == 0 or dif[i] >= 1.8 * vec.max()):
            cortes.append(i)
    return geo[:n], cortes


# ───────────────────────────── texto corrido ─────────────────────────────
def textos_desde_guion(n):
    tok = GUION.split()
    if len(tok) != n:
        raise SystemExit(f"el guion tiene {len(tok)} palabras y timeline.json {n}: revisar GUION")
    return [t.upper().replace(",", "") for t in tok]


def armar_corrido(palabras, textos, cortes_t, t_detras, y1, fps):
    bloques = []
    lim = PLAN["ancho_max"] * W
    for b in PLAN["bloques"]:
        lineas = b["lineas"]
        S = float(b.get("S", PLAN["S"]))

        def medidas(S):
            out = []
            for li, ids in enumerate(lineas):
                Sl = int(round(S * (PLAN["piramide"] if li else 1.0)))
                st = int(round(PLAN["trazo_piramide"] * Sl)) if li else 0
                txt = " ".join(textos[i] for i in ids)
                out.append((Sl, st, txt, fuente(Sl).getlength(txt) + 2 * st))
            return out

        m = medidas(S)
        wmax = max(x[3] for x in m)
        if wmax > lim:
            S = S * lim / wmax
            m = medidas(S)
            while max(x[3] for x in m) > lim:
                S -= 1
                m = medidas(S)
        cap1 = cap_de(m[0][0])
        base1 = y1 + cap1
        pal = []
        bases = []
        for li, (Sl, st, txt, wl) in enumerate(m):
            yb = base1 if li == 0 else base1 + round(0.30 * cap1) + cap_de(Sl)
            bases.append(yb)
            f = fuente(Sl)
            x0 = W / 2 - wl / 2 + st
            ids = lineas[li]
            for j, i in enumerate(ids):
                pref = " ".join(textos[k] for k in ids[:j]) + (" " if j else "")
                xp = x0 + f.getlength(pref)
                mask, org = render_texto(textos[i], Sl, st)
                ww = f.getlength(textos[i]) + 2 * st
                capl = cap_de(Sl)
                pal.append(dict(i=i, txt=textos[i], S=Sl, trazo=st, mask=mask, org=org, pluma=(xp, yb),
                                centro=(xp - st + ww / 2, yb - capl / 2), cap=capl, linea=li,
                                color=(LIMA if li else BLANCO), t_in=palabras[i]["s"] - 1 / fps))
        t_ini = pal[0]["t_in"]
        y0 = int(y1 - round(0.55 * m[0][0]) - 30)
        y1b = int(bases[-1] + round(0.35 * m[-1][0]) + 40)
        bloques.append(dict(pal=pal, t_ini=t_ini, fin=b.get("fin"), lineas=[x[2] for x in m],
                            S=[x[0] for x in m], trazo=[x[1] for x in m], ancho=[round(x[3]) for x in m],
                            bases=bases, y0=y0, alto=y1b - y0, cap1=cap1))
    for k, bl in enumerate(bloques):
        if bl["fin"] == "corte":
            bl["t_fin"] = next(c for c in cortes_t if c > bl["t_ini"])
        elif bl["fin"] == "detras":
            bl["t_fin"] = t_detras
        else:
            bl["t_fin"] = bloques[k + 1]["t_ini"] if k + 1 < len(bloques) else 1e9
    return bloques


def anim_palabra(u):
    p = resorte(u, 0.40, 0.09)
    return 0.6 + 0.4 * p, 18.0 * (1 - p), float(np.clip(u * FPS_G / 2 + 0.5, 0, 1)) if u >= 0 else 0.0


def capa_corrido(bl, t, medir=False):
    """(alfa del texto, color premultiplicado, alfa de la nube, máscaras asentadas por palabra) en la franja."""
    alto = bl["alto"]
    Ta = np.zeros((alto, W), np.float32)
    Tc = np.zeros((alto, W, 3), np.float32)
    U = np.zeros((alto, W), np.float32)
    asentadas = []
    for p in bl["pal"]:
        u = t - p["t_in"]
        if u < -0.25 / FPS_G:
            continue
        subs = (-0.25, 0.0, 0.25) if u < 0.25 else (0.0,)
        acc = None
        for o in subs:
            uu = u + o / FPS_G
            if uu < 0:
                mm = np.zeros((alto, W), np.float32)
            else:
                s, dy, op = anim_palabra(uu)
                mm = colocar(p["mask"], p["org"], p["pluma"], p["centro"], s, 0.0, dy, bl["y0"], alto) * op
            acc = mm if acc is None else acc + mm
        a = acc / len(subs)
        if not a.any():
            continue
        Tc = Tc * (1 - a[..., None]) + p["color"] * a[..., None]
        Ta = a + Ta * (1 - a)
        U = np.maximum(U, a)
        if medir and u >= 0.3:
            asentadas.append((p, a))
    if not Ta.any():
        return None
    h = float(bl["cap1"])
    k = U.copy()
    sh = np.float32([[1, 0, 0.04 * h], [0, 1, 0.06 * h]])
    k = cv2.warpAffine(k, sh, (W, alto), flags=cv2.INTER_LINEAR, borderValue=0)
    r = max(1, int(round(0.12 * h)))
    k = cv2.dilate(np.maximum(k, U), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    k = cv2.GaussianBlur(k, (0, 0), 0.11 * h)
    Ca = np.clip(k * 1.6, 0, 1) * 0.85
    return Ta, Tc, Ca, asentadas


# ───────────────────────────── palabra detrás ─────────────────────────────
def armar_detras(palabras, geo, cortes_t, fps):
    d = PLAN["detras"]
    t_in = palabras[d["palabra"]]["s"] - 1 / fps
    t_fin = next(c for c in cortes_t if c > t_in)
    f0, f1 = int(math.ceil(t_in * fps - 1e-6)), int(math.ceil(t_fin * fps - 1e-6)) - 1
    top_min = min(geo[f]["top"] for f in range(f0, f1 + 1))
    txt = d["texto"]
    lim = d["ancho"] * W
    S = int(lim / (fuente(100).getlength(txt) / 100))
    while fuente(S).getlength(txt) > lim:
        S -= 1
    cap = cap_de(S)
    base = top_min + d.get("hundir", 1 / 3) * cap
    w = fuente(S).getlength(txt)
    mask, org = render_texto(txt, S)
    y0 = max(0, int(base - cap - 0.45 * S - 60))
    alto = int(base + 0.3 * S + 90) - y0
    return dict(txt=txt, S=S, cap=cap, base=base, pluma=(W / 2 - w / 2, base), centro=(W / 2, base - cap / 2),
                mask=mask, org=org, t_in=t_in, t_fin=t_fin, f0=f0, f1=f1, top_min=top_min, ancho=round(w),
                y0=y0, alto=alto)


def capa_detras(z, t):
    u = t - z["t_in"]
    if u < -0.25 / FPS_G or t >= z["t_fin"]:
        return None, 0.0
    dur = z["t_fin"] - z["t_in"]
    subs = np.linspace(-0.25, 0.25, 6) if u < 0.35 else (0.0,)
    acc = None
    op_c = 0.0
    for o in subs:
        uu = u + o / FPS_G
        if uu < 0:
            mm = np.zeros((z["alto"], W), np.float32)
        else:
            p = resorte(uu, 0.45, 0.12)
            empuje = 1 + 0.03 * float(np.clip((uu - 0.2) / max(dur - 0.2, 1e-3), 0, 1))
            s = (0.9 + 0.1 * p) * empuje
            op = float(np.clip(uu * FPS_G / 2 + 0.5, 0, 1))
            op_c = max(op_c, op)
            mm = colocar(z["mask"], z["org"], z["pluma"], z["centro"], s, 0.0, 45.0 * (1 - p), z["y0"], z["alto"]) * op
        acc = mm if acc is None else acc + mm
    return acc / len(subs), op_c


# ───────────────────────────── partículas ─────────────────────────────
def generar(rng, tipo, t0, emisores, t_muerte):
    c = EST[tipo]
    lotes = []
    for clase, n in ((0, c["chispas"]), (1, c["brasas"]), (2, c["bokeh"])):
        if n <= 0:
            continue
        pe = np.array([e["peso"] for e in emisores], np.float64)
        ei = rng.choice(len(emisores), size=n, p=pe / pe.sum())
        ex = np.array([emisores[j]["x"] for j in ei]); ey = np.array([emisores[j]["y"] for j in ei])
        er = np.array([emisores[j]["r"] for j in ei])
        ang_m = np.array([emisores[j]["ang"] for j in ei]); ang_s = np.array([emisores[j]["sd"] for j in ei])
        ancho = rng.random(n) < np.array([emisores[j]["frac_ancho"] for j in ei])
        ang = ang_m + rng.normal(0, 1, n) * np.where(ancho, ang_s * 1.9, ang_s)
        ang = np.radians(np.clip(ang, -100, 100))
        rr = er * np.sqrt(rng.random(n)); th = rng.random(n) * 2 * np.pi
        x0 = ex + rr * np.cos(th); y0 = ey + rr * np.sin(th) * 0.7
        u = rng.random(n)
        v = c["vel"][0] + (c["vel"][1] - c["vel"][0]) * u ** 1.6
        k = rng.uniform(*c["k"], n)
        g = np.full(n, c["g"])
        vida = rng.uniform(*c["vida"], n)
        I = 6.0 + 3.0 * u       # densidad por px de estela: la rápida (estela larga) no sale más tenue
        if clase == 1:
            v *= rng.uniform(0.25, 0.5, n); k = rng.uniform(3.0, 4.0, n); g = np.full(n, 260.0)
            vida = rng.uniform(*c["vida_brasa"], n); I = rng.uniform(0.6, 1.15, n)
        elif clase == 2:
            v = rng.uniform(250, 750, n); k = np.full(n, 2.5); g = np.full(n, 40.0)
            vida = rng.uniform(0.6, 0.85, n); I = rng.uniform(0.16, 0.32, n)
        nac = t0 + np.minimum(rng.exponential(c["emision"] / 3, n), c["emision"])
        vida = np.minimum(vida, t_muerte - nac)
        fr = c["colores"]
        q = rng.random(n)
        col_id = np.where(q < fr[0], 0, np.where(q < fr[0] + fr[1], 1, 2))
        frente = rng.random(n) < c["frente"]
        if clase == 2:
            frente[:] = False
        grueso = (rng.random(n) < GRUESAS) & (clase == 0)
        I = np.where(grueso, I * SIGMA_GRUESA / SIGMA_CHISPA, I)    # mismo pico de núcleo con σ mayor
        lotes.append(dict(clase=np.full(n, clase), x0=x0, y0=y0, vx=v * np.sin(ang), vy=-v * np.cos(ang), k=k, g=g,
                          nac=nac, vida=vida, I=I, col=col_id, frente=frente, grueso=grueso,
                          fl_f=rng.uniform(9, 17, n), fl_ph=rng.random(n) * 6.283,
                          sw_a=rng.uniform(5, 16, n) * (clase == 1), sw_f=rng.uniform(1.2, 2.6, n),
                          sw_ph=rng.random(n) * 6.283, rad=rng.uniform(7, 18, n)))
    return {key: np.concatenate([lt[key] for lt in lotes]) for key in lotes[0]}


def juntar(grupos):
    return {key: np.concatenate([g[key] for g in grupos]) for key in grupos[0]}


def posicion(P, sel, a):
    """a: edades (n,) o (n, M). Arrastre lineal k + gravedad g, forma cerrada."""
    k = P["k"][sel]; g = P["g"][sel]
    sh = (slice(None),) + (None,) * (a.ndim - 1)
    k = k[sh]; g = g[sh]
    vt = g / k
    e = (1 - np.exp(-k * a)) / k
    x = P["x0"][sel][sh] + P["vx"][sel][sh] * e
    y = P["y0"][sel][sh] + vt * a + (P["vy"][sel][sh] - vt) * e
    sw = P["sw_a"][sel][sh]
    if np.any(sw):
        x = x + sw * np.sin(6.283 * P["sw_f"][sel][sh] * a + P["sw_ph"][sel][sh]) * (1 - np.exp(-3 * a))
    return x, y


def splat(buf, x, y, val):
    x = x.ravel(); y = y.ravel(); val = val.reshape(-1, 3)
    x0 = np.floor(x).astype(np.int64); y0 = np.floor(y).astype(np.int64)
    fx = (x - x0).astype(np.float32); fy = (y - y0).astype(np.float32)
    hb, wb = buf.shape[:2]
    for dx, dy, w in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
        xx = x0 + dx; yy = y0 + dy
        ok = (xx >= 0) & (xx < wb) & (yy >= 0) & (yy < hb)
        if ok.any():
            np.add.at(buf, (yy[ok], xx[ok]), val[ok] * w[ok, None])


PALETA = np.stack([LIMA, BLANCO, AZUL])
CAL = np.stack([CALIENTE["lima"], CALIENTE["blanco"], CALIENTE["azul"]])


def emision(P, t):
    """(detrás_de_la_palabra, delante_de_la_palabra), cada una (núcleo+bokeh, fuente_de_brillo) en filas
    [0, Y_PART), o None."""
    a = t - P["nac"]
    vivo = (a > 0) & (a < P["vida"])
    if not vivo.any():
        return None, None
    SH = ESTELA / FPS_G
    out = []
    for frente in (False, True):
        sel = vivo & (P["frente"] == frente)
        if not sel.any():
            out.append(None)
            continue
        bl = np.zeros((Y_PART, W, 3), np.float32)
        blg = np.zeros((Y_PART, W, 3), np.float32)
        bp = np.zeros((Y_PART, W, 3), np.float32)
        bk = np.zeros((Y_PART, W, 3), np.float32)
        s = sel & (P["clase"] == 0)
        if s.any():
            ai = a[s]; a0 = np.maximum(ai - SH, 0)
            Ms = 40
            fr = np.linspace(0, 1, Ms)
            aa = a0[:, None] + (ai - a0)[:, None] * fr[None, :]
            X, Y = posicion(P, s, aa)
            L = np.hypot(X[:, -1] - X[:, 0], Y[:, -1] - Y[:, 0])
            tau = ai / P["vida"][s]
            # se ENFRÍA al frenar: la lenta (estela corta = punto) se apaga antes de quedar como «punto suelto»
            env = np.clip(ai * FPS_G * 2, 0, 1) * (1 - tau) ** 2.0 * np.exp(-P["k"][s] * ai) ** 0.8
            mez = suave(0.05, 0.55, tau)[:, None]
            col = CAL[P["col"][s]] * (1 - mez) + PALETA[P["col"][s]] * mez
            w = (L + 1.0) / Ms
            val = (P["I"][s] * env * w)[:, None] * (0.25 + 0.75 * fr ** 2)[None, :]
            gr = P["grueso"][s]
            for buf, m in ((bl, ~gr), (blg, gr)):
                if m.any():
                    splat(buf, X[m], Y[m], val[m][..., None] * col[m][:, None, :])
        e = sel & (P["clase"] == 1)
        if e.any():
            ai = e_a = a[e]
            a0 = np.maximum(ai - SH, 0)
            Ms = 6
            fr = np.linspace(0, 1, Ms)
            aa = a0[:, None] + (ai - a0)[:, None] * fr[None, :]
            X, Y = posicion(P, e, aa)
            tau = e_a / P["vida"][e]
            env = np.clip(e_a * FPS_G, 0, 1) * (1 - tau ** 2) * (0.75 + 0.25 * np.sin(6.283 * P["fl_f"][e] * e_a + P["fl_ph"][e]))
            mez = suave(0.0, 0.3, tau)[:, None]
            col = CAL[P["col"][e]] * (1 - mez) + PALETA[P["col"][e]] * mez
            val = np.repeat((2 * np.pi * SIGMA_BRASA ** 2 * P["I"][e] * env / Ms)[:, None], Ms, 1)
            splat(bp, X, Y, val[..., None] * col[:, None, :])
        kb = sel & (P["clase"] == 2)
        if kb.any():
            ai = a[kb]
            X, Y = posicion(P, kb, ai)
            tau = ai / P["vida"][kb]
            env = np.sin(np.pi * tau) ** 0.8 * P["I"][kb]
            for x, y, R, en, ci in zip(X, Y, P["rad"][kb], env, P["col"][kb]):
                xa, xb = int(max(0, x - R - 4)), int(min(W, x + R + 5))
                ya, yb = int(max(0, y - R - 4)), int(min(Y_PART, y + R + 5))
                if xa >= xb or ya >= yb:
                    continue
                gy, gx = np.mgrid[ya:yb, xa:xb]
                dd = np.hypot(gx - x, gy - y)
                disco = np.clip((R - dd) / 2.5 + 0.5, 0, 1) * (0.85 + 0.15 * np.clip(dd / R, 0, 1))
                bk[ya:yb, xa:xb] += disco[..., None].astype(np.float32) * (PALETA[ci] * en)
            bk = cv2.GaussianBlur(bk, (0, 0), 1.2)
        core = (cv2.GaussianBlur(bl, (0, 0), SIGMA_CHISPA) + cv2.GaussianBlur(blg, (0, 0), SIGMA_GRUESA)
                + cv2.GaussianBlur(bp, (0, 0), SIGMA_BRASA))
        # (núcleo + bokeh, fuente del brillo). El brillo NO se arma acá: sale sólo de lo que la cámara VE (tras
        # persona y letras), si no, las chispas que nacen tapadas detrás de la cabeza dibujan un halo en la silueta.
        out.append((core + bk, bl + blg + bp))
    return out[0], out[1]


def brillo(src):
    """Brillo de lente (σ≈8 y σ≈20 px) de la luz VISIBLE; va encima de todo (pisa el borde del pelo como luz real)."""
    g1 = cv2.resize(cv2.GaussianBlur(cv2.resize(src, (W // 2, Y_PART // 2), interpolation=cv2.INTER_AREA), (0, 0), 4.0),
                    (W, Y_PART), interpolation=cv2.INTER_LINEAR)
    g2 = cv2.resize(cv2.GaussianBlur(cv2.resize(src, (W // 4, Y_PART // 4), interpolation=cv2.INTER_AREA), (0, 0), 5.0),
                    (W, Y_PART), interpolation=cv2.INTER_LINEAR)
    return K_GLOW1 * g1 + K_GLOW2 * g2


# ───────────────────────────── armado ─────────────────────────────
FPS_G = 30.0


def preparar(T):
    global FPS_G
    base = T / "base.mp4"
    alfa = T / "_compose" / "video_concat_alfa.mp4"
    frente = T / "_compose" / "video_concat_frente.mp4"
    fps, n, w, h = probar(base)
    if (w, h) != (W, H):
        raise SystemExit(f"base {w}x{h}: se espera {W}x{H}")
    FPS_G = fps
    tl = json.loads((T / "timeline.json").read_text(encoding="utf-8"))
    palabras = tl["words"]
    textos = textos_desde_guion(len(palabras))
    geo, cortes = geometria(alfa, base, n)
    cortes_t = [c / fps for c in cortes] + [n / fps + 1]
    y1 = max(g["hombros"] for g in geo) + PLAN["sobre_hombros"]
    z = armar_detras(palabras, geo, cortes_t, fps)
    bloques = armar_corrido(palabras, textos, cortes_t, z["t_in"], y1, fps)
    rng = np.random.default_rng(20261102)
    grupos = []
    estall = []
    for e in PLAN["estallidos"]:
        t0 = palabras[e["palabra"]]["s"] - 1 / fps
        f0 = int(math.ceil(t0 * fps - 1e-6))
        t_muerte = next(c for c in cortes_t if c > t0) - 1.0 / fps
        g0 = geo[f0]
        if e["tipo"] == "mayor":
            # nace repartida DETRÁS de la coronilla (r 90 cae dentro de la silueta): asoma por todo el contorno
            emis = [dict(x=g0["cx"], y=g0["top"] + 95, r=90, ang=0.0, sd=52.0, frac_ancho=0.30, peso=1.0)]
        else:
            emis = [dict(x=g0["xl"] + 18, y=g0["ye"], r=16, ang=-62.0, sd=18.0, frac_ancho=0.15, peso=0.5),
                    dict(x=g0["xr"] - 18, y=g0["ye"], r=16, ang=62.0, sd=18.0, frac_ancho=0.15, peso=0.5)]
        grupos.append(generar(rng, e["tipo"], t0, emis, t_muerte))
        estall.append(dict(tipo=e["tipo"], t0=round(t0, 3), cuadro=f0, emisores=[{k: round(float(v), 1) for k, v in em.items()} for em in emis],
                           t_muerte=round(t_muerte, 3), **{k: EST[e["tipo"]][k] for k in ("chispas", "brasas", "bokeh")}))
    P = juntar(grupos)
    return dict(base=base, alfa=alfa, frente=frente, fps=fps, n=n, palabras=palabras, textos=textos, geo=geo,
                cortes=cortes, y1=y1, z=z, bloques=bloques, P=P, estall=estall)


def cuadro(C, i, orig, F, alfa_u8, med):
    """Arma el cuadro i. Devuelve (final uint8, sin_texto uint8)."""
    t = i / FPS_G
    R = orig.astype(np.float32) / 255
    z = C["z"]
    La_c, op_z = capa_detras(z, t)
    Eb, Ef = emision(C["P"], t)
    tocado = np.zeros((H, W), bool)
    if La_c is not None or Eb is not None or Ef is not None:
        r1 = Y_PART
        A = np.zeros((r1, W), np.float32)
        if La_c is not None:
            ya = z["y0"]; yb = min(r1, ya + z["alto"])
            A[ya:yb] = La_c[:yb - ya]
        al = (alfa_u8[:r1].astype(np.float32) / 255 if alfa_u8.dtype == np.uint8 else alfa_u8[:r1])[..., None]
        Fr = F[:r1].astype(np.float32) / 255
        o = R[:r1].copy()
        A3 = A[..., None]
        P = LIMA * A3
        Gc = np.zeros((r1, W, 3), np.float32)       # núcleos + bokeh (detrás de la persona)
        src = np.zeros((r1, W, 3), np.float32)      # luz VISIBLE → brillo
        if Eb is not None:
            Gc += Eb[0] * (1 - A3)
            src += Eb[1] * ((1 - A3) * (1 - al))
        if Ef is not None:
            Gc += Ef[0]
            src += Ef[1] * (1 - al)
        Gg = brillo(src) if src.any() else 0.0
        R[:r1] = o * (1 - A3) + A3 * al * Fr + (1 - al) * (P + Gc) + Gg
        G = (1 - al) * Gc + Gg                      # toda la luz agregada
        tocado[:r1] = (A > 0) | (G.max(2) > 1 / 1024)
        if med is not None:
            medir_detras(C, i, t, R, o, A, G, al[..., 0], Fr, op_z, med)
    sin = R.copy()
    for bl in C["bloques"]:
        if bl["t_ini"] - 0.25 / FPS_G <= t < bl["t_fin"]:
            capa = capa_corrido(bl, t, medir=med is not None)
            if capa is None:
                continue
            Ta, Tc, Ca, asent = capa
            ya, yb = bl["y0"], bl["y0"] + bl["alto"]
            sub = R[ya:yb]
            sub = sub * (1 - Ca[..., None]) + NUBE * Ca[..., None]
            sub = sub * (1 - Ta[..., None]) + Tc
            R[ya:yb] = sub
            tocado[ya:yb] |= (Ca > 0) | (Ta > 0)
            if med is not None and asent:
                medir_corrido(bl, i, sub, asent, med)
    rng = np.random.default_rng(i)
    for img in (R, sin):
        if tocado.any():
            ruido = (rng.random((H, W), np.float32) - rng.random((H, W), np.float32)) / 255
            img += np.where(tocado, ruido, 0)[..., None]
    fin = np.clip(R * 255 + 0.5, 0, 255).astype(np.uint8)
    fin[~tocado] = orig[~tocado]
    s8 = np.clip(sin * 255 + 0.5, 0, 255).astype(np.uint8)
    return fin, s8


def medir_corrido(bl, i, sub, asent, med):
    Y = lum_rel(sub)
    U = np.zeros(Y.shape, np.float32)
    for p, a in asent:
        U = np.maximum(U, a)
    fuera = U <= 0.02
    for p, a in asent:
        core = cv2.erode((a >= 0.98).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        dil = cv2.dilate((a > 0.02).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
        ring = dil & fuera
        if core.sum() < 20 or ring.sum() < 20:
            continue
        c_med = contraste(float(np.median(Y[core])), float(np.median(Y[ring])))
        c_peor = contraste(float(np.percentile(Y[core], 10)), float(np.percentile(Y[ring], 90)))
        k = f"{p['txt']}#{p['i']}"
        d = med["corrido"].setdefault(k, dict(med=99.0, peor=99.0, cuadro_peor=None, linea=p["linea"]))
        if c_peor < d["peor"]:
            d["peor"], d["cuadro_peor"] = round(c_peor, 2), i
        d["med"] = round(min(d["med"], c_med), 2)


def medir_detras(C, i, t, R, o, A, G, al, Fr, op_z, med):
    z = C["z"]
    ya, yb = 0, int(z["base"] + 160)
    if A.any() and op_z >= 1:
        # parte TAPADA de las letras por la persona (pelo/cabeza): sin esto «detrás» no se lee (objetivo ~10-20 %)
        sA = float(A[ya:yb].sum())
        if sA > 0:
            med["tapado"].append(float((A[ya:yb] * al[ya:yb]).sum()) / sA)
        vis = A[ya:yb] * (1 - al[ya:yb])
        Y = lum_rel(R[ya:yb])
        core = cv2.erode((vis >= 0.98).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        Am = (A[ya:yb] > 0.02).astype(np.uint8)
        ring = (cv2.dilate(Am, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0) & (Am == 0) & (al[ya:yb] < 0.5)
        if core.sum() > 50 and ring.sum() > 50:
            c_med = contraste(float(np.median(Y[core])), float(np.median(Y[ring])))
            c_peor = contraste(float(np.percentile(Y[core], 10)), float(np.percentile(Y[ring], 90)))
            d = med["detras"]
            if c_peor < d["peor"]:
                d["peor"], d["cuadro_peor"] = round(c_peor, 2), i
            d["med"] = round(min(d["med"], c_med), 2)
            # contra el FONDO (anillo sin chispa encima): el peor de arriba incluye la chispa blanca pegada a la letra
            ring_f = ring & (G[ya:yb].max(2) < 0.02)
            if ring_f.sum() > 50:
                c_f = contraste(float(np.percentile(Y[core], 10)), float(np.percentile(Y[ring_f], 90)))
                if c_f < d.get("peor_fondo", 99.0):
                    d["peor_fondo"], d["cuadro_peor_fondo"] = round(c_f, 2), i
        # borde (pelo sobre la palabra): R vs mezcla limpia con el interior cercano de la persona
        band = (A[ya:yb] > 0.98) & (al[ya:yb] > 0.04) & (al[ya:yb] < 0.96) & (G[ya:yb].max(2) < 0.01)
        if band.sum() > 30:
            m_in = (al[ya:yb] > 0.98).astype(np.float32)
            num = cv2.GaussianBlur(Fr[ya:yb] * m_in[..., None], (0, 0), 4.0)
            den = np.maximum(cv2.GaussianBlur(m_in, (0, 0), 4.0), 1e-3)[..., None]
            Fi = num / den
            esp = al[ya:yb, :, None] * Fi + (1 - al[ya:yb, :, None]) * LIMA
            dY = (luma709(R[ya:yb]) - luma709(esp))[band]
            med["borde"].append(dict(cuadro=i, n=int(band.sum()), media=round(float(dY.mean()), 2),
                                     p5=round(float(np.percentile(dY, 5)), 2), p95=round(float(np.percentile(dY, 95)), 2)))
        prev = med.get("_prev")
        corte_entre = i in C["cortes"]
        if prev is not None and prev[0] == i - 1 and not corte_entre:
            ap, bp = prev[1], prev[2]
            bb = band | bp
            if bb.sum() > 30:
                med["parpadeo"].append(dict(cuadro=i, d=round(float(np.abs(al[ya:yb] - ap)[bb].mean()), 4)))
        med["_prev"] = (i, al[ya:yb].copy(), band)
        # TEMBLOR del recorte: 2.ª diferencia |α(t) − 2α(t−1) + α(t−2)|/2 en el borde. El cambio de arriba incluye el
        # movimiento de la cabeza al hablar; con velocidad pareja la 2.ª diferencia se anula y queda sólo el temblor.
        hh = med.setdefault("_hist", [])
        hh.append((i, al[ya:yb].copy(), band))
        del hh[:-3]
        if (len(hh) == 3 and hh[0][0] == i - 2 and hh[1][0] == i - 1
                and (i - 1) not in C["cortes"] and i not in C["cortes"]):
            bb = hh[0][2] | hh[1][2] | hh[2][2]
            if bb.sum() > 30:
                d2 = np.abs(hh[2][1] - 2 * hh[1][1] + hh[0][1])[bb] / 2
                med["temblor"].append(dict(cuadro=i, media=float(d2.mean()), p95=float(np.percentile(d2, 95))))
    # brillo del hueco (fondo sobre la cabeza, fuera de la palabra): ¿el estallido es un destello?
    top = C["geo"][i]["top"]
    m = (al[:max(1, top - 20)] < 0.02) & (A[:max(1, top - 20)] < 0.02)
    if m.sum() > 1000:
        dY = luma709(R[:top - 20]) - luma709(o[:top - 20])
        dYm = dY[m]
        d = med["hueco"]
        cand = dict(cuadro=i, dY_media=round(float(dYm.mean()), 2), frac_mas60=round(float((dYm > 60).mean()), 4),
                    frac_saturado=round(float((R[:top - 20].max(2)[m] >= 0.995).mean()), 4))
        if cand["dY_media"] > d.get("dY_media", -1):
            med["hueco"] = cand


# ───────────── recorte: estabilización temporal del borde ─────────────
# Medido 02-11 (pelo sobre ZUMBIDO, cuadros 115-141): 2.ª diferencia de α en el borde 0,050 cruda y 0,043 YA
# compensada por flujo → el temblor es del recorte (RVM en pelo fino), no del habla: ~8 niveles de titileo sobre lima.
_DIS, _MALLA = None, None


def con_vecinos(gen):
    """(anterior, actual, siguiente) por cuadro; None en las puntas."""
    prev, cur = None, next(gen, None)
    for nxt in gen:
        yield prev, cur, nxt
        prev, cur = cur, nxt
    if cur is not None:
        yield prev, cur, None


def activo(C, i):
    """¿Hay algo DETRÁS de la persona en este cuadro (letras o chispas)? Si no, el α ni se usa."""
    z = C["z"]
    if z["f0"] <= i <= z["f1"]:
        return True
    a = i / FPS_G - C["P"]["nac"]
    return bool(((a > 0) & (a < C["P"]["vida"])).any())


def flujo(g_dst, g_src):
    """Flujo óptico dst→src (DIS a media resolución, devuelto a resolución completa)."""
    global _DIS
    if _DIS is None:
        _DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    a = cv2.resize(g_dst, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    b = cv2.resize(g_src, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    fl = _DIS.calc(a, b, None)
    return cv2.resize(fl, (g_dst.shape[1], g_dst.shape[0]), interpolation=cv2.INTER_LINEAR) * 2.0


def estabilizar(cur, prev, nxt, usar_prev, usar_nxt):
    """α(t) del BORDE semitransparente promediado 1-2-1 con α(t±1) llevados a t por flujo óptico. Un vecino que no
    coincide (|Δα| > 0,3: oclusión o flujo malo) no entra → sin fantasma. Nunca cruza un corte. Filas [0, Y_PART)."""
    global _MALLA
    a = cur[2][:Y_PART].astype(np.float32) / 255
    borde = (a > 0.02) & (a < 0.98)
    vecinos = [v for v, u in ((prev, usar_prev), (nxt, usar_nxt)) if u and v is not None]
    if not borde.any() or not vecinos:
        return None
    if _MALLA is None or _MALLA[0].shape != a.shape:
        _MALLA = np.meshgrid(np.arange(a.shape[1], dtype=np.float32), np.arange(a.shape[0], dtype=np.float32))
    gx, gy = _MALLA
    g = cv2.cvtColor(cur[0][:Y_PART], cv2.COLOR_RGB2GRAY)
    num = 2 * a
    den = np.full(a.shape, 2.0, np.float32)
    for v in vecinos:
        fl = flujo(g, cv2.cvtColor(v[0][:Y_PART], cv2.COLOR_RGB2GRAY))
        av = cv2.remap(v[2][:Y_PART].astype(np.float32) / 255, gx + fl[..., 0], gy + fl[..., 1], cv2.INTER_LINEAR,
                       borderMode=cv2.BORDER_REPLICATE)
        ok = borde & (np.abs(av - a) < 0.3)
        num += np.where(ok, av, 0)
        den += ok
    full = cur[2].astype(np.float32) / 255
    full[:Y_PART][borde] = (num / den)[borde]
    return full


def render(T, out_dir, sin_sfx, crf, solo_cuadros=None):
    t_ini = time.time()
    C = preparar(T)
    fps, n = C["fps"], C["n"]
    print(f"base {n} cuadros a {fps:g} fps · cortes {C['cortes']} · renglón 1 (tope mayúscula) y={C['y1']}")
    z = C["z"]
    print(f"detrás «{z['txt']}» S={z['S']} cap={z['cap']} ancho={z['ancho']} base={z['base']:.0f} (pelo más alto {z['top_min']}) "
          f"cuadros {z['f0']}-{z['f1']}")
    for bl in C["bloques"]:
        print(f"  {bl['t_ini']:.3f}-{min(bl['t_fin'], n / fps):.3f}  {' / '.join(bl['lineas'])}  S={bl['S']} ancho={bl['ancho']}")
    med = dict(corrido={}, detras=dict(med=99.0, peor=99.0, cuadro_peor=None), borde=[], parpadeo=[], hueco={},
               tapado=[], temblor=[])
    out_dir.mkdir(parents=True, exist_ok=True)
    encs = None
    sfx_info = None
    if solo_cuadros is None:
        sfx_info = None if sin_sfx else preparar_sfx(C)
        encs = [abrir_encoder(out_dir / "final.mp4", C["base"], sfx_info, crf),
                abrir_encoder(out_dir / "sin_texto.mp4", None, None, crf)]
    else:
        (out_dir / "_prueba").mkdir(exist_ok=True)
    gen = zip(decodificador(C["base"], "rgb24"), decodificador(C["frente"], "rgb24"), decodificador(C["alfa"], "gray"))
    k = 0
    for i, (prev, cur, nxt) in enumerate(con_vecinos(gen)):
        if solo_cuadros is not None and i not in solo_cuadros:
            continue
        orig, F, al = cur
        if activo(C, i):
            al_s = estabilizar(cur, prev, nxt, usar_prev=i not in C["cortes"], usar_nxt=(i + 1) not in C["cortes"])
            if al_s is not None:
                al = al_s
        fin, sin = cuadro(C, i, orig, F, al, med)
        if encs:
            encs[0].stdin.write(fin.tobytes())
            encs[1].stdin.write(sin.tobytes())
        else:
            cv2.imwrite(str(out_dir / "_prueba" / f"c{i:03d}.png"), cv2.cvtColor(fin, cv2.COLOR_RGB2BGR))
        k += 1
    if encs:
        for e in encs:
            e.stdin.close()
            e.wait()
            if e.returncode:
                raise SystemExit(f"ffmpeg salió {e.returncode}")
    med.pop("_prev", None)
    med.pop("_hist", None)
    res = dict(muestra="MUESTRA 02-11, no es regla vigente", cuadros=k, fps=fps, segundos=round(time.time() - t_ini, 1),
               cortes=C["cortes"], renglon1_tope=C["y1"],
               detras={kk: (round(v, 3) if isinstance(v, float) else v) for kk, v in z.items() if kk not in ("mask", "org")},
               bloques=[dict(t=[round(b["t_ini"], 3), round(min(b["t_fin"], n / fps), 3)], lineas=b["lineas"], S=b["S"],
                             trazo=b["trazo"], ancho=b["ancho"], bases=b["bases"]) for b in C["bloques"]],
               estallidos=C["estall"], sfx=sfx_info, medidas=resumen_medidas(med))
    nombre = "_composicion.json" if solo_cuadros is None else "_prueba/_medidas.json"
    (out_dir / nombre).write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res["medidas"], ensure_ascii=False))
    print(f"{k} cuadros en {res['segundos']} s → {out_dir}")


def resumen_medidas(med):
    cor = med["corrido"]
    peor = min(cor.items(), key=lambda kv: kv[1]["peor"]) if cor else None
    b = med["borde"]
    pp = [x["d"] for x in med["parpadeo"]]
    tp = med["tapado"]
    return dict(
        tapado=(dict(cuadros=len(tp), min=round(min(tp), 3), mediana=round(float(np.median(tp)), 3),
                     max=round(max(tp), 3)) if tp else None),
        corrido_peor=(dict(palabra=peor[0], **peor[1]) if peor else None),
        corrido_min_mediana=(min(v["med"] for v in cor.values()) if cor else None),
        corrido=cor,
        detras=med["detras"],
        borde=(dict(cuadros=len(b), media=round(float(np.mean([x["media"] for x in b])), 2),
                    p5_peor=min(x["p5"] for x in b), p95_peor=max(x["p95"] for x in b)) if b else None),
        cambio_borde_con_movimiento=(dict(pares=len(pp), media=round(float(np.mean(pp)), 4),
                                          max=round(float(np.max(pp)), 4)) if pp else None),
        temblor_recorte=(dict(ternas=len(med["temblor"]),
                              media=round(float(np.mean([x["media"] for x in med["temblor"]])), 4),
                              peor_media=round(max(x["media"] for x in med["temblor"]), 4),
                              p95_peor=round(max(x["p95"] for x in med["temblor"]), 4)) if med["temblor"] else None),
        hueco_pico=med["hueco"])


# ───────────────────────────── audio ─────────────────────────────
def preparar_sfx(C):
    s = PLAN["sfx"]
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SFX), "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                       capture_output=True, creationflags=NO_VENTANA)
    x = np.frombuffer(p.stdout, np.float32)
    win = 480
    rms = np.sqrt(np.convolve(x.astype(np.float64) ** 2, np.ones(win) / win, mode="same"))
    t_pico = float(np.argmax(rms)) / 48000
    t_obj = C["palabras"][s["palabra"]]["s"] - 1 / C["fps"] + s["pico_tras_entrada"]
    ms = max(0, int(round((t_obj - t_pico) * 1000)))
    return dict(archivo=str(SFX.relative_to(RAIZ)), db=s["db"], retardo_ms=ms, pico_en_archivo=round(t_pico, 3),
                pico_en_video=round(ms / 1000 + t_pico, 3), dur=round(len(x) / 48000, 3))


def abrir_encoder(out, base, sfx, crf):
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-framerate", f"{FPS_G:g}", "-i", "-"]
    vf = "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
    if base is not None:
        cmd += ["-i", str(base)]
        if sfx:
            cmd += ["-i", str(RAIZ / sfx["archivo"])]
            fc = (f"[0:v]{vf}[v];[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={sfx['db']}dB,"
                  f"adelay=delays={sfx['retardo_ms']}:all=1[s];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[b];"
                  f"[b][s]amix=inputs=2:normalize=0:duration=first[a]")
            cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:a", "aac", "-b:a", "256k"]
        else:
            cmd += ["-vf", vf, "-map", "0:v", "-map", "1:a", "-c:a", "copy"]
    else:
        cmd += ["-vf", vf, "-map", "0:v"]
    cmd += venc(crf) + ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                        "-color_range", "tv", "-movflags", "+faststart", str(out)]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=NO_VENTANA)


def ebur(path):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0", "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True, creationflags=NO_VENTANA)
    txt = p.stderr
    out = {}
    for line in txt.splitlines()[::-1]:
        line = line.strip()
        if line.startswith("I:") and "I" not in out:
            out["I"] = float(line.split()[1])
        if line.startswith("Peak:") and "TP" not in out:
            out["TP"] = float(line.split()[1])
    return out


# ───────────────────────────── verificación y tira ─────────────────────────────
def verificar(T, out_dir):
    fps, n, _, _ = probar(T / "base.mp4")
    fps2, n2, w2, h2 = probar(out_dir / "final.mp4")
    comp = json.loads((out_dir / "_composicion.json").read_text(encoding="utf-8"))
    f_part = min(e["cuadro"] for e in comp["estallidos"])
    piso = max(b["bases"][-1] for b in comp["bloques"]) + 60
    dif_abajo, dif_arriba = [], []
    for i, (a, b) in enumerate(zip(decodificador(T / "base.mp4", "rgb24"), decodificador(out_dir / "final.mp4", "rgb24"))):
        d = b[piso:].astype(np.int16) - a[piso:].astype(np.int16)
        dif_abajo.append((d.reshape(-1, 3).mean(0), np.abs(d).mean(), np.percentile(np.abs(d), 99)))
        if i < f_part:
            ytop = comp["renglon1_tope"] - 120
            d2 = b[:ytop].astype(np.int16) - a[:ytop].astype(np.int16)
            dif_arriba.append((d2.reshape(-1, 3).mean(0), np.abs(d2).mean(), np.percentile(np.abs(d2), 99)))

    def res(lst):
        m = np.array([x[0] for x in lst])
        return dict(cuadros=len(lst), sesgo_rgb=[round(float(v), 3) for v in m.mean(0)],
                    abs_medio=round(float(np.mean([x[1] for x in lst])), 3), p99_peor=float(max(x[2] for x in lst)))

    v = dict(cuadros=[n, n2], fps=[fps, fps2], tam=[w2, h2],
             sin_tocar_abajo=dict(filas=f"{piso}-{H}", **res(dif_abajo)),
             sin_tocar_arriba=dict(filas=f"0-{comp['renglon1_tope'] - 120}", **res(dif_arriba)),
             audio_base=ebur(T / "base.mp4"), audio_final=ebur(out_dir / "final.mp4"))
    (out_dir / "_verificacion.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(v, ensure_ascii=False))


def tira(video, out_png, tiempos):
    fps, n, _, _ = probar(video)
    idx = [min(n - 1, int(round(t * fps))) for t in tiempos]
    tw, th = 360, 640
    imgs = {}
    for i, fr in enumerate(decodificador(video, "rgb24", escala=(tw, th))):
        if i in idx:
            imgs[i] = fr.copy()
    lab = 44
    hoja = Image.new("RGB", (tw * len(idx) + 8 * (len(idx) - 1), th + lab), (16, 16, 16))
    d = ImageDraw.Draw(hoja)
    f = fuente(24, FUENTE_CHICA)
    for k, i in enumerate(idx):
        x = k * (tw + 8)
        hoja.paste(Image.fromarray(imgs[i]), (x, lab))
        d.text((x + 10, 10), f"cuadro {i} · {i / fps:.3f} s".replace(".", ","), font=f, fill=(198, 255, 61))
    hoja.save(out_png)
    print(f"tira → {out_png} ({len(idx)} cuadros: {idx})")


def main():
    ap = argparse.ArgumentParser(description="MUESTRA 02-11 (no es regla vigente): corrido + palabra detrás + partículas")
    ap.add_argument("carpeta")
    ap.add_argument("--out-dir")
    ap.add_argument("--sin-sfx", action="store_true")
    ap.add_argument("--crf", type=int, default=15)
    ap.add_argument("--cuadros", help="sólo estos cuadros a PNG (prueba), sin codificar")
    ap.add_argument("--verificar", action="store_true")
    ap.add_argument("--tira")
    ap.add_argument("--tiempos")
    a = ap.parse_args()
    T = Path(a.carpeta).resolve()
    out = Path(a.out_dir).resolve() if a.out_dir else T
    if a.tira:
        tira(out / "final.mp4", Path(a.tira), [float(x) for x in a.tiempos.split(",")])
        return
    if a.verificar:
        verificar(T, out)
        return
    sel = set(int(x) for x in a.cuadros.split(",")) if a.cuadros else None
    render(T, out, a.sin_sfx, a.crf, sel)


if __name__ == "__main__":
    main()
