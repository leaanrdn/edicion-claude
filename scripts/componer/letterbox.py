# -*- coding: utf-8 -*-
"""letterbox.py — formato LETTERBOX por tramo (25-10, de analisis/refs-edicion-2026-10-23/fabricado/_scripts/g2_letterbox.py).

    python scripts/componer/letterbox.py <edit/> [--tramo T0 T1] [--ventana-y 430] [--ventana-alto 1100] [--crop-y N]
        [--difuminado 130|0] --cita "TEXTO" --fuente <ttf> [--cita-renglones auto|1|2|3] [--cita-pct 75]
        [--zoom T0 T1 F [seco|mantener]] ... [--ancla-y 0.70] [--barras blancas|negras]
        [--formato 1x1] [--fondo negro|blanco|desenfocado]

RECUADRO 1:1 (17-11 tarde, Leandro: «se ve feo el letter box, que sea 1x1 el recuadro sin barras» · «Las tres. Cada una es una
variante»; reglas/FOUNDER-GRABACION-REAL.md § Formato LETTERBOX): `--formato 1x1` = ventana 1080×1080 al centro (y 420–1500),
borde RECTO (difuminado 0); fija esas tres medidas (si se pasan otras → ERROR). `--crop-y` sin dar = se MIDE: el recuadro
arranca `AIRE_1X1` px arriba del pelo más alto del tramo (`pelo_aroll.pelo_tramo`, sobre el a-roll; sin cara → 330 y lo dice).
Las columnas NEGRAS que trae el material a los costados (H75: 4 por lado) se tapan escalando apenas la ventana (×1080/(1080−2(k+1)),
la persona se AGRANDA <1 %, nunca se achica → `aroll_escala`). Titular SIN comillas: «…», "…", “…” que lo envuelvan se sacan.
`--fondo` (variantes A/B/C): negro = barras negras + titular blanco con nube · blanco = barras blancas + titular #1A1A1A ·
desenfocado = SIN barras: el MISMO cuadro a cover 1080×1920, gaussiano ~40 px y oscurecido ×0,55 (baja de a 0,05 hasta que el
titular blanco con nube mida ≥ 4,5 con `cartel_contraste.medir`). `--barras blancas|negras` = ALIAS de `--fondo blanco|negro`
(contradecirlos → ERROR). Sin `--formato`/`--fondo`, todo sale byte-igual a antes. `_letterbox.json` suma formato, fondo,
crop_y_fuente, lados_negros_px, escala_base (y fondo_brillo, contraste_medido) y `barras` = blancas|negras|desenfocadas
(sub_apilado/leyenda_legal ponen el texto negro SÓLO con «blancas»).

El cuadro YA COMPUESTO de `edit/av_nosubs.mp4` (a-roll + b-roll puestos) se recorta/encuadra en una VENTANA 1080×<alto> al centro
(`--ventana-y` = su borde de arriba en el video 1080x1920; `--crop-y` = de qué y del cuadro original sale la ventana, default 330:
cabeza con aire arriba; a escala 1,0, nunca se achica a la persona → `aroll_escala`), BARRAS arriba y abajo y el borde de la
ventana DIFUMINADO al color de la barra (`--difuminado` px, rampa^1,5). `--difuminado 0` = BARRAS LISAS: borde recto ventana↔barra,
sin degradé (17-11, Leandro D10 / XCEPTION 26: SÓLO el letterbox; el split 50/50 y el collage siguen con degradé obligatorio,
gate `costura_degrade`). La CITA queda FIJA en la barra de ARRIBA durante todo el tramo
(centro del hueco y=0↔ventana; el renglón más largo al `--cita-pct` % del ancho). `--cita-renglones auto` elige 1-3 renglones para que
el bloque entre en 60 % de la barra.
BARRAS (27-10, Leandro, reglas/FOUNDER-GRABACION-REAL.md § Formato LETTERBOX — PISA el «bordes negros» del 23-10): default
`--barras blancas` = barras BLANCAS + cita en letra NEGRA #1A1A1A, sin caja ni nube (contraste 17,4:1). `--barras negras` = lo de
antes, cuadro a cuadro: barras negras + cita blanca con sombreado nube (21:1). `_letterbox.json` guarda `barras` (lo leen
`sub_apilado.py` y `leyenda_legal.py` para poner en negro el texto que cae sobre una barra blanca).
ZOOM DENTRO DE LA VENTANA (`--zoom`, repetible): progresivo (ease coseno 1,00→F, vuelve SECO al final salvo `mantener`) o `seco`;
ancla = `--ancla-y` (fracción de la altura de la ventana, default 0,70: la cabeza crece hacia arriba) → las barras y la cita NO se
agrandan. Por eso el zoom del letterbox va AQUÍ y NO en `zoom_tramos.py` (que agrandaría el cuadro entero).
Orden (RECURSOS-EDICION § H2): después de build/b-roll/cards, ANTES de subs y textos eventuales. Base que ya trae el zoom de
`zoom_tramos` (`av_nosubs_sin_zoom.mp4`, editar.py lo aplica antes): letterbox de TODA la pieza → ERROR (va con --zoom); por
`--tramo` → sigue si ningún zoom de `edit/zooms.json` cae dentro del tramo (17-11 XC: fuera del tramo el cuadro pasa tal cual;
uno adentro se agrandaría 2 veces → ERROR). `choque_zoom()`. Copia previa
`edit/av_nosubs_preletterbox.mp4` (re-correr parte siempre de ella; un rebuild pisa av_nosubs → re-correr). Audio copiado, cuadros
iguales. Escribe `edit/_letterbox.json` (ventana, barras, centro de la barra de abajo).
SUBTÍTULO en el tramo: `mv_sub(info)` = pegado ARRIBA del borde de abajo de la ventana, nunca en el piso de la barra
(FOUNDER § LETTERBOX 25-10); con la clave `letterbox` editar.py lo suma solo como mv_zona del tramo (claves_xc.mv_letterbox).
"""
import argparse
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
W, H = 1080, 1920


def sonda(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate,nb_frames",
                        "-of", "json", str(v)], capture_output=True, text=True).stdout
    s = json.loads(r)["streams"][0]
    a, b = s["r_frame_rate"].split("/")
    return float(a) / float(b)


TINTA_NEGRA = (26, 26, 26, 255)   # #1A1A1A (paleta Mentra: negro = letra)


def cita_capa(texto, fuente, pct, barra_h, renglones, negra=False):
    """Devuelve RGBA con la cita y la altura de tinta. Renglones: 'auto' o N. `negra` = letra #1A1A1A sin nube (barra
    blanca); si no, letra blanca con sombreado nube (barra negra, lo de antes)."""
    objetivo = W * pct / 100.0
    pal = texto.split()

    def partir(n):
        if n == 1:
            return [texto]
        # reparto por palabras buscando equilibrar el largo en caracteres
        mejor, mejor_d = None, 1e9
        import itertools
        for cortes in itertools.combinations(range(1, len(pal)), n - 1):
            idx = (0,) + cortes + (len(pal),)
            ls = [" ".join(pal[idx[i]:idx[i + 1]]) for i in range(n)]
            d = max(len(x) for x in ls) - min(len(x) for x in ls)
            if d < mejor_d:
                mejor, mejor_d = ls, d
        return mejor or [texto]

    def armar(n):
        ls = partir(min(n, len(pal)))
        tam = 400
        while tam > 20:
            f = ImageFont.truetype(fuente, tam)
            if max(f.getlength(x) for x in ls) <= objetivo:
                break
            tam -= 1
        # el renglón más largo al pct % exacto: ajuste fino hacia arriba
        while True:
            f2 = ImageFont.truetype(fuente, tam + 1)
            if max(f2.getlength(x) for x in ls) <= objetivo:
                tam += 1
            else:
                break
        f = ImageFont.truetype(fuente, tam)
        return ls, f, tam

    if renglones == "auto":
        for n in (1, 2, 3):
            ls, f, tam = armar(n)
            alto = n * tam * 0.95
            if alto <= barra_h * 0.60 or n == 3:
                break
    else:
        ls, f, tam = armar(int(renglones))
    n = len(ls)
    inter = int(tam * 1.0)
    pad = int(tam * 0.5)
    ancho = int(max(f.getlength(x) for x in ls)) + 2 * pad
    alto = inter * n + 2 * pad
    base = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    sh = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    ds, db = ImageDraw.Draw(sh), ImageDraw.Draw(base)
    centros = []
    for i, x in enumerate(ls):
        bb = f.getbbox(x, anchor="ls")
        y_base = pad + i * inter + int(tam * 0.8)
        xx = (ancho - f.getlength(x)) / 2
        if not negra:
            ds.text((xx, y_base + 3), x, font=f, fill=(0, 0, 0, 230), anchor="ls", stroke_width=3, stroke_fill=(0, 0, 0, 230))
        db.text((xx, y_base), x, font=f, fill=TINTA_NEGRA if negra else (255, 255, 255, 255), anchor="ls")
        centros.append(y_base + (bb[1] + bb[3]) / 2)
    if negra:
        out = base
    else:
        nube = sh.filter(ImageFilter.GaussianBlur(max(3, tam // 14)))
        out = Image.alpha_composite(nube, base)
    # centro de la tinta (entre el tope del primer renglón y la base del último)
    tope = min(c for c in centros) - tam * 0.35
    fondo = max(c for c in centros) + tam * 0.35
    return np.array(out), (tope + fondo) / 2.0, tam, ls


def pegar(dst, capa, x, y):
    h, w = capa.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0:
        return
    c = capa[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = c[:, :, 3:4] / 255.0
    d = dst[y0:y1, x0:x1].astype(np.float32)
    dst[y0:y1, x0:x1] = (d * (1 - a) + c[:, :, :3] * a).astype(np.uint8)


def escala_en(t, zooms):
    for z in zooms:
        t0, t1, f, modo = z
        if t0 <= t < t1:
            if modo == "seco":
                return f
            p = (t - t0) / (t1 - t0)
            return 1.0 + (f - 1.0) * (0.5 - 0.5 * math.cos(math.pi * p))
    # 2.ª pasada: un progresivo `mantener` se queda en F hasta que otro tramo lo reemplace (el último que ya terminó)
    ult = None
    for z in zooms:
        if z[3] == "mantener" and t >= z[1]:
            ult = z
    return ult[2] if ult else 1.0


def degrade_ventana(alto, g):
    """Columna (alto, 1) float32 = opacidad de la ventana: rampa^1,5 de `g` px arriba y abajo hacia el color de la barra.
    `g` = 0 → todo 1 = borde RECTO (barras lisas). 17-11: antes, con 0, `grad[-0:]` era la columna ENTERA y se le asignaba
    una rampa vacía → ValueError. Consumidores: letterbox.py y letterbox_sin_cita.py (lo importa). Con g > 0, idéntico a antes."""
    grad = np.ones((alto, 1), np.float32)
    if g > 0:
        ramp = np.linspace(0, 1, g) ** 1.5
        grad[:g, 0] = ramp
        grad[-g:, 0] = ramp[::-1]
    return grad


# ── 17-11 tarde: RECUADRO 1:1 + `--fondo`. Todo lo de acá lo usan letterbox.py Y letterbox_sin_cita.py (lo importa): la
# geometría, el fondo y el cuadro compuesto son UNO. Sin --formato/--fondo, cada valor resuelve al de siempre.
CLASICO = {"ventana_y": 430, "ventana_alto": 1100, "difuminado": 130, "crop_y": 330}
FORMATOS = {"1x1": {"ventana_y": (H - W) // 2, "ventana_alto": W, "difuminado": 0}}   # 420 / 1080 / borde recto
FONDO_DE_BARRAS = {"blancas": "blanco", "negras": "negro"}
BARRAS_DE_FONDO = {"blanco": "blancas", "negro": "negras", "desenfocado": "desenfocadas"}
AIRE_1X1 = 108        # px del borde de arriba del recuadro al pelo MEDIDO (pelo_aroll ≈ nacimiento del pelo): calibrado sobre
#                       H75 ad1 contra la MUESTRA-XC-PLB-1x1 aprobada (pelo real ≈ 50 px arriba del medido → ≈ 55 px de aire)
FONDO_SIGMA = 40      # px de gaussiano a 1080 (se hace a 1/4: sigma 10 sobre 270×480, mismo resultado y 16× menos cuenta)
FONDO_BRILLO = 0.55   # brillo del desenfocado; baja de a 0,05 hasta FONDO_BRILLO_MIN si el titular no llega a 4,5
FONDO_BRILLO_MIN = 0.30
PARES = {"«": "»", "“": "”", "„": "“", "‘": "’", "‹": "›", '"': '"', "'": "'"}


def args_ventana(ap):
    """Flags de geometría y fondo, IGUALES en los dos letterbox. Defaults en None → los resuelve `resolver_formato`."""
    ap.add_argument("--ventana-y", type=int, default=None, help="borde de arriba de la ventana (default 430; 1x1 → 420)")
    ap.add_argument("--ventana-alto", type=int, default=None, help="alto de la ventana (default 1100; 1x1 → 1080)")
    ap.add_argument("--crop-y", type=int, default=None,
                    help="y del cuadro original donde arranca la ventana (default 330; 1x1 → medido sobre el pelo)")
    ap.add_argument("--difuminado", type=int, default=None,
                    help="px del degradé ventana→barra (rampa^1,5; default 130) · 0 = barras LISAS, borde recto (17-11, D10: sólo letterbox)")
    ap.add_argument("--barras", choices=("blancas", "negras"), default=None,
                    help="ALIAS de --fondo blanco|negro (default blancas, 27-10: barras blancas + cita negra #1A1A1A sin caja)")
    ap.add_argument("--formato", choices=tuple(FORMATOS),
                    help="1x1 = RECUADRO 1080×1080 al centro (y 420–1500), borde recto (17-11)")
    ap.add_argument("--fondo", choices=tuple(BARRAS_DE_FONDO),
                    help="negro | blanco | desenfocado (el mismo video desenfocado y oscurecido, titular blanco) — 17-11")


def resolver_formato(a):
    """Deja en `a` ventana_y/ventana_alto/difuminado/fondo/barras finales (crop_y queda None si hay que medirlo) y
    `a.nuevo` = se pidió --formato o --fondo (sólo entonces el json suma claves). Choques → ERROR."""
    a.nuevo = bool(a.formato or a.fondo)
    if a.fondo and a.barras and FONDO_DE_BARRAS[a.barras] != a.fondo:
        sys.exit(f"ERROR: --barras {a.barras} y --fondo {a.fondo} se contradicen (--barras es alias de --fondo blanco|negro): dejá uno")
    a.fondo = a.fondo or FONDO_DE_BARRAS[a.barras or "blancas"]
    a.barras = BARRAS_DE_FONDO[a.fondo]
    for k, v in FORMATOS.get(a.formato, {}).items():
        dado = getattr(a, k)
        if dado is not None and dado != v:
            sys.exit(f"ERROR: --formato {a.formato} fija --{k.replace('_', '-')} {v} (recuadro {W}×{W} al centro, borde recto): "
                     f"sacá --{k.replace('_', '-')} {dado}")
        setattr(a, k, v)
    for k in ("ventana_y", "ventana_alto", "difuminado"):
        if getattr(a, k) is None:
            setattr(a, k, CLASICO[k])
    if a.crop_y is None and not a.formato:
        a.crop_y = CLASICO["crop_y"]
    return a


def sin_comillas(texto):
    """Titular SIN comillas (17-11, nota XCEPTION 26): saca las que ENVUELVEN el texto («…», "…", “…»…); las de adentro quedan
    («Me dijo "no"» → Me dijo "no"; «A» y «B» queda igual)."""
    t = texto.strip()
    while len(t) >= 2 and PARES.get(t[0]) == t[-1]:
        ab, ce, dentro = t[0], t[-1], t[1:-1]
        if ab == ce:
            if ab in dentro:
                break
        else:
            d = 0
            for ch in dentro:
                d += (ch == ab) - (ch == ce)
                if d < 0:
                    break
            if d != 0:
                break
        t = dentro.strip()
    return t


def crop_1x1(edit, t0, t1):
    """-> (crop_y, de dónde salió): el recuadro arranca AIRE_1X1 px arriba del pelo MÁS ALTO del tramo, medido sobre el a-roll
    con `pelo_aroll.pelo_tramo` (el mismo medidor de los carteles); sin cara medible → 330 de siempre, y lo dice."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
    from pelo_aroll import pelo_tramo
    m = pelo_tramo(edit, t0, t1)
    if not m:
        return CLASICO["crop_y"], f"default {CLASICO['crop_y']} (sin cara medible en el a-roll)"
    return (int(min(max(0, m["pelo"] - AIRE_1X1), H - W)),
            f"medido: pelo y={m['pelo']} ({m['fuente']}, {m['n']} muestras) − aire {AIRE_1X1}")


def lados_negros(video, t0, t1, n=5, tope=16):
    """-> k = columnas NEGRAS (p99 < 24 en TODOS los cuadros muestreados) a los costados del material (H75 trae 4 por lado):
    en el recuadro 1:1 se verían como un filete. 0 si no hay, o si son más de `tope` (eso ya no es un filete)."""
    cap = cv2.VideoCapture(str(video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    nt = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    i0 = int(t0 * fps)
    i1 = max(i0, min(nt, int(t1 * fps)) - 1)
    ks = []
    for j in np.linspace(i0, i1, n).astype(int):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(j))
        ok, fr = cap.read()
        if not ok:
            continue
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
        kk = []
        for col in (np.percentile(g[:, :tope + 1], 99, axis=0), np.percentile(g[:, ::-1][:, :tope + 1], 99, axis=0)):
            k = 0
            while k <= tope and col[k] < 24:
                k += 1
            kk.append(k)
        ks.append(max(kk))
    cap.release()
    k = min(ks) if ks else 0
    return 0 if k > tope else k


def preparar_cuadro(a, edit, pre, t0, t1):
    """Lo que el 1:1 / desenfocado mide ANTES de componer: crop_y (si no vino), columnas negras y escala base.
    -> (recorte, escala_base, claves extra del json). recorte = columnas negras + 1 de TRANSICIÓN (el borde antialiaseado del
    filete: en H75 la col 4 mide 107 y la 1075, 81 → sin ella queda una línea gris de 1 px). Sin --formato ni desenfocado:
    (0, 1.0, {}) = lo de siempre."""
    extra, lados, s0 = {}, 0, 1.0
    if a.formato:
        if a.crop_y is None:
            a.crop_y, fuente = crop_1x1(edit, t0, t1)
        else:
            fuente = "explícito (--crop-y)"
        extra["crop_y_fuente"] = fuente
        print(f"recuadro {a.formato}: crop-y {a.crop_y} · {fuente}")
    if a.formato or a.fondo == "desenfocado":
        negras = lados_negros(pre, t0, t1)
        lados = negras + 1 if negras else 0
        s0 = W / (W - 2 * lados) if lados else 1.0
        extra.update({"lados_negros_px": negras, "recorte_lados_px": lados, "escala_base": round(s0, 5)})
        if lados:
            print(f"columnas negras a los costados: {negras} px por lado (+1 de transición) → ventana ×{s0:.4f} (se agranda, "
                  f"no se achica) y fondo recortado")
    return lados, s0, extra


def ventana(fr, s, crop_y, ay, wh):
    """La ventana 1080×wh del cuadro: escala s (zoom × escala base) anclada en `ay`, arrancando en crop_y."""
    M = np.float32([[s, 0, W / 2 - s * W / 2], [0, s, ay - s * (crop_y + ay)]])
    return cv2.warpAffine(fr, M, (W, wh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def fondo_desenfocado(fr, brillo, lados=0):
    """El MISMO cuadro sin las `lados` columnas de cada costado, a cover 1080×1920, gaussiano ~FONDO_SIGMA px y ×brillo."""
    src = fr
    if lados:
        hh = int(round(H * (W - 2 * lados) / W))
        y0 = (H - hh) // 2
        src = fr[y0:y0 + hh, lados:W - lados]
    peq = cv2.resize(src, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    peq = cv2.GaussianBlur(peq, (0, 0), FONDO_SIGMA / 4)
    return cv2.convertScaleAbs(cv2.resize(peq, (W, H), interpolation=cv2.INTER_LINEAR), alpha=brillo)


def componer(fr, win, WY, WH, grad, fondo, brillo=FONDO_BRILLO, lados=0):
    """Cuadro 1080×1920 sin titular: el fondo (blanco | negro | desenfocado) y la ventana encima, con su borde `grad`."""
    g3 = grad[:, :, None]
    if fondo == "blanco":      # barra blanca y el borde de la ventana difuminado a BLANCO
        out = np.full((H, W, 3), 255, np.uint8)
        out[WY:WY + WH] = (win.astype(np.float32) * g3 + 255.0 * (1 - g3)).astype(np.uint8)
    elif fondo == "negro":     # lo de antes, cuadro a cuadro
        out = np.zeros((H, W, 3), np.uint8)
        out[WY:WY + WH] = (win.astype(np.float32) * g3).astype(np.uint8)
    else:                      # desenfocado: el mismo video, sin barras
        out = fondo_desenfocado(fr, brillo, lados)
        out[WY:WY + WH] = (win.astype(np.float32) * g3 + out[WY:WY + WH].astype(np.float32) * (1 - g3)).astype(np.uint8)
    return out


def brillo_con_contraste(pre, t0, t1, capa, cx, cy, WY, WH, grad, ay, crop_y, s0, lados, minimo=4.5, n=5):
    """Desenfocado: -> (brillo, contraste mínimo | None). Compone n cuadros del tramo y mide el titular (blanco con nube) con
    `cartel_contraste.medir` (el medidor del gate); baja el brillo de a 0,05 desde FONDO_BRILLO hasta llegar a `minimo`.
    Ni con FONDO_BRILLO_MIN → ERROR (nunca un rojo callado)."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
    from cartel_contraste import medir
    cap = cv2.VideoCapture(str(pre))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    nt = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    i0 = int(t0 * fps)
    frs = []
    for j in np.linspace(i0, max(i0, min(nt, int(t1 * fps)) - 1), n).astype(int):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(j))
        ok, fr = cap.read()
        if ok:
            frs.append(fr)
    cap.release()
    h, w = capa.shape[:2]
    y0, y1, x0, x1 = max(0, cy), min(H, cy + h), max(0, cx), min(W, cx + w)
    b = FONDO_BRILLO
    while True:
        cs = []
        for fr in frs:
            o0 = componer(fr, ventana(fr, s0, crop_y, ay, WH), WY, WH, grad, "desenfocado", b, lados)
            o1 = o0.copy()
            pegar(o1, capa, cx, cy)
            m = medir(cv2.cvtColor(o0[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32),
                      cv2.cvtColor(o1[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32))
            if m:
                cs.append(m[0])
        c = min(cs) if cs else None
        if c is None or c >= minimo:
            return b, c
        if b - 0.05 < FONDO_BRILLO_MIN - 1e-9:
            sys.exit(f"ERROR: el titular sobre el fondo desenfocado mide {c:.1f}:1 aun con brillo {b:.2f} (< {minimo}): "
                     f"usá --fondo negro")
        b = round(b - 0.05, 2)


AIRE_SUB = 10   # px entre el ancla del sub (\an2: base de su caja) y el borde de abajo de la ventana (o de su difuminado)


def mv_sub(info, aire=AIRE_SUB):
    """MarginV del SUBTÍTULO del video (subs.py: `\\an2\\pos(x, 1920 − mv)`) mientras dura el letterbox, sobre la geometría de
    `_letterbox.json`: PEGADO arriba del borde de abajo de la ventana, adentro y por encima del difuminado; NUNCA en el piso de la
    barra (FOUNDER-GRABACION-REAL § Formato LETTERBOX, Leandro 25-10). 17-11 XC: lo usa claves_xc.mv_letterbox → editar (mv_zona)."""
    fondo = int(info["ventana_y"]) + int(info["ventana_alto"]) - int(info.get("difuminado") or 0)
    return int(H - fondo + aire)


def choque_zoom(edit, tramo, hay_pre):
    """-> motivo de ERROR o None: ¿el zoom de zoom_tramos YA aplicado en av_nosubs.mp4 choca con este letterbox?
    Sin `av_nosubs_sin_zoom.mp4` no hay zoom → None. Letterbox de TODA la pieza: ERROR en la 1.ª corrida (como siempre: su zoom va
    con --zoom, dentro de la ventana); re-corrida (ya hay preletterbox) → None, como antes. Por TRAMO (17-11, XC consolidación,
    hallado en la prueba integral H77 ad1): fuera del tramo el cuadro pasa tal cual → sólo choca un zoom de `edit/zooms.json` que
    cae DENTRO (ese cuadro se agrandaría 2 veces: el zoom y la ventana); `mantener` sin `t_fin` dura hasta el final; un zoom sin
    t0/t1 resueltos o un zooms.json que no es lista → choca (no se adivina dónde cae)."""
    edit = Path(edit)
    if not (edit / "av_nosubs_sin_zoom.mp4").exists():
        return None
    if not tramo:
        if hay_pre:
            return None
        return ("av_nosubs.mp4 ya tiene el zoom_tramos aplicado (av_nosubs_sin_zoom.mp4): el zoom de este formato va con --zoom "
                "(dentro de la ventana). Restaurá sin_zoom -> av_nosubs, borrá sin_zoom y re-corré.")
    T0, T1 = float(tramo[0]), float(tramo[1])
    zf = edit / "zooms.json"
    try:
        zs = json.loads(zf.read_text(encoding="utf-8")) if zf.exists() else []
    except Exception as e:  # noqa: BLE001
        return f"no puedo leer {zf.name} ({e}) y la base ya trae zoom: no sé si alguno cae dentro del tramo {T0:g}-{T1:g}"
    if not isinstance(zs, list):
        return f"{zf.name} no es una lista de tramos: no sé si algún zoom cae dentro del tramo letterbox {T0:g}-{T1:g}"
    for z in zs:
        t0, t1 = (z.get("t0"), z.get("t1")) if isinstance(z, dict) else (None, None)
        nota = f" «{z.get('por')}»" if isinstance(z, dict) and z.get("por") else ""
        if not isinstance(t0, (int, float)) or not isinstance(t1, (int, float)):
            return (f"un zoom de {zf.name}{nota} no trae t0/t1 resueltos: no sé si cae dentro del tramo letterbox {T0:g}-{T1:g} "
                    "(resolvelo con zoom_palabra.py / zoom_tramos.py --aplicar o sacalo)")
        fin = (float(z.get("t_fin", 1e9)) if z.get("mantener") else float(t1))
        if float(t0) < T1 and fin > T0:
            return (f"el zoom {float(t0):g}-{fin:g}{nota} cae DENTRO del tramo letterbox {T0:g}-{T1:g}: se agrandaría 2 veces → "
                    "dentro del tramo el zoom va con --zoom (letterbox.py); anclalo fuera o pasalo a --zoom")
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit")
    ap.add_argument("--tramo", nargs=2, type=float, metavar=("T0", "T1"))
    args_ventana(ap)
    ap.add_argument("--cita", required=True)
    ap.add_argument("--fuente", required=True)
    ap.add_argument("--cita-renglones", default="auto")
    ap.add_argument("--cita-pct", type=float, default=75.0)
    ap.add_argument("--zoom", nargs="+", action="append", metavar="T0 T1 F [seco|mantener]")
    ap.add_argument("--ancla-y", type=float, default=0.70)
    a = resolver_formato(ap.parse_args())
    blancas = a.fondo == "blanco"
    if a.formato:
        limpia = sin_comillas(a.cita)
        if limpia != a.cita:
            print(f"titular sin comillas (17-11): «{a.cita}» → {limpia}")
        a.cita = limpia
    edit = Path(a.edit).resolve()
    av, pre = edit / "av_nosubs.mp4", edit / "av_nosubs_preletterbox.mp4"
    choque = choque_zoom(edit, a.tramo, pre.exists())   # 17-11 XC: por tramo, sólo un zoom DENTRO del tramo frena
    if choque:
        sys.exit("ERROR: " + choque)
    meta = edit / "_letterbox.json"
    mio = False  # ¿av_nosubs.mp4 es el que escribí yo la última vez (y no un rebuild)?
    if meta.exists() and pre.exists():
        try:
            mio = json.loads(meta.read_text(encoding="utf-8")).get("av_mtime_ns") == av.stat().st_mtime_ns
        except Exception:
            mio = False
    if not pre.exists() or not mio:
        if pre.exists():
            print("av_nosubs.mp4 cambió desde la última corrida (rebuild) -> copia previa renovada")
        shutil.copy2(av, pre)
        print("copia previa:", pre)
    WY, WH, G = a.ventana_y, a.ventana_alto, a.difuminado
    if WY + WH > H:
        sys.exit("ERROR: la ventana se sale del cuadro")
    if G < 0:
        sys.exit("ERROR: --difuminado va de 0 (barras lisas, borde recto) para arriba")
    zooms = []
    for z in a.zoom or []:
        modo = z[3] if len(z) > 3 else "prog"
        zooms.append((float(z[0]), float(z[1]), float(z[2]), modo))
    fps = sonda(pre)
    cap = cv2.VideoCapture(str(pre))
    n_tot = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    t0, t1 = (a.tramo if a.tramo else (0.0, 1e9))
    # 1:1 / desenfocado: crop-y medido, columnas negras, escala base (sin flags nuevos: 0, 1.0, {})
    lados, s0, extra = preparar_cuadro(a, edit, pre, t0, min(t1, n_tot / fps))
    # cita
    capa, cen_tinta, tam, lineas = cita_capa(a.cita, a.fuente, a.cita_pct, WY, a.cita_renglones, negra=blancas)
    cx = (W - capa.shape[1]) // 2
    cy = int(round(WY / 2.0 - cen_tinta))  # centro de la tinta = centro del hueco 0 <-> ventana
    # degradé de la ventana (G = 0 → barras lisas)
    grad = degrade_ventana(WH, G)
    ay = WH * a.ancla_y
    brillo = FONDO_BRILLO
    if a.fondo == "desenfocado":
        brillo, c_med = brillo_con_contraste(pre, t0, min(t1, n_tot / fps), capa, cx, cy, WY, WH, grad, ay, a.crop_y, s0, lados)
        extra.update({"fondo_sigma_px": FONDO_SIGMA, "fondo_brillo": brillo,
                      "contraste_medido": round(c_med, 2) if c_med is not None else None})
        print(f"fondo desenfocado: gaussiano {FONDO_SIGMA} px · brillo ×{brillo} · titular "
              + (f"{c_med:.1f}:1" if c_med is not None else "contraste NO medible (revisar a ojo)"))
    tmp = av.with_suffix(".tmp_lb.mp4")
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", f"{fps}", "-i", "-",
                            "-i", str(pre), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "14", "-preset", "medium",
                            "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", str(tmp)], stdin=subprocess.PIPE)
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        t = i / fps
        if t0 <= t < t1:
            win = ventana(fr, escala_en(t, zooms) * s0, a.crop_y, ay, WH)
            out = componer(fr, win, WY, WH, grad, a.fondo, brillo, lados)
            pegar(out, capa, cx, cy)
        else:
            out = fr
        enc.stdin.write(out.tobytes())
        i += 1
    cap.release()
    enc.stdin.close()
    if enc.wait() != 0:
        sys.exit("ERROR: ffmpeg falló")
    shutil.move(str(tmp), str(av))
    info = {"av_mtime_ns": av.stat().st_mtime_ns,"tramo": [t0, min(t1, i / fps)], "ventana_y": WY, "ventana_alto": WH, "crop_y": a.crop_y, "difuminado": G,
            "barra_arriba": [0, WY], "barra_abajo": [WY + WH, H], "centro_barra_abajo": (WY + WH + H) / 2,
            "cita": a.cita, "cita_lineas": lineas, "cita_px": tam, "cita_y_centro": WY / 2, "cita_ancho_pct": round(100 * max(
                ImageFont.truetype(a.fuente, tam).getlength(x) for x in lineas) / W, 1), "zooms": zooms,
            "barras": a.barras, "cita_color": "#1A1A1A" if blancas else "#FFFFFF",
            "contraste": "17,4:1 (#1A1A1A/blanco)" if blancas else "21:1 (blanco/negro)"}
    if a.nuevo:   # 17-11: sólo con --formato/--fondo (sin ellos el json queda idéntico a antes)
        info.update({"formato": a.formato, "fondo": a.fondo, **extra})
        if a.fondo == "desenfocado":
            c_med = extra.get("contraste_medido")
            info["contraste"] = (f"{c_med:.1f}:1 medido (blanco con nube / desenfocado ×{brillo})".replace(".", ",", 1)
                                 if c_med is not None else "no medible")
    (edit / "_letterbox.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK -> {av} · {i} cuadros · barras {a.barras} · cita {tam}px {info['cita_color']} {len(lineas)} renglón(es) al "
          f"{info['cita_ancho_pct']} % · centro barra abajo y={info['centro_barra_abajo']}"
          + (f" · formato {a.formato or 'clásico'} · fondo {a.fondo}" if a.nuevo else ""))


if __name__ == "__main__":
    main()
