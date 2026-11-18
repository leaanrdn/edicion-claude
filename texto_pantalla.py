# -*- coding: utf-8 -*-
"""TEXTO EN PANTALLA — el cartel de la casa, como herramienta (2026-08-14).

Renderiza el cartel de headline según la ficha de `TEXTO-EN-PANTALLA.md`: caja redondeada +
Poppins Bold, en los rellenos del catálogo. Nace del badge del tier list de R42-c4
(`ad4/edit/overlay_tierlist.py`), que se escribió a mano dentro del proyecto — un estilo que se
va a repetir no puede vivir en el script de una pieza.

    python texto_pantalla.py "PARA EL ZUMBIDO" --out cartel.png
    python texto_pantalla.py "«¿Y si a mí no me funciona?»" --bajada "(la duda de todos)" \\
        --fs 96 --out cartel.png
    python texto_pantalla.py "EL OÍDO 101" --video in.mp4 --y 300 --desde 0 --hasta 3.2 \\
        --out-video out.mp4
    python texto_pantalla.py "¿También te pasa?" --video in.mp4 --estilo sombra --sombra nube --lado abajo \\
        --desde 0 --hasta 3.15 --caja-seleccion pasa --caja-seleccion-desde 1.2 --out-video out.mp4   # (01-11) CAJA DE SELECCIÓN

Estilos (relleno × letra, del catálogo de la ficha):
    blanca     caja BLANCA, letra NEGRA bold          <- default (pedido de Leandro, 14-08)
    invertida  caja casi negra + borde blanco finito, letra blanca (el badge del c4)
    tintada    caja lavanda pálido, letra negra
    amarillo   caja amarilla, letra roja (ref UGC)
    roja       caja roja, letra blanca (banda fija de referencia, R66-c2/n2)

Reglas que este tool hace cumplir solo:
  · SIEMPRE en edición, nunca prompteado (el motor deforma letras) [[texto-en-pantalla-ficha-medida]]
  · estático, y NO TAPA LA CABEZA: la mide y se sienta arriba, achicando la letra si hace falta
  · (22-10 T1) SIN zona segura: los bordes son y=0 / y=1920 y x=0 / x=1080
  · Poppins Bold del banco; SF Pro no existe acá (licencia) — su reemplazo es Inter
  · (21-10) POSICIÓN = centro-centro del HUECO (y=0 → pelo medido en el a-roll) y CARTEL EN FASES de ≤ 2 renglones cuando con la letra
    ≥ sub pasa de 2 o no entra (la letra no se achica; si ni así entra: «NO ENTRA»). Ver el bloque «CARTEL EN FASES» y `--help`
  · la BAJADA va más chica (0,55x), como la ficha de A09
  · (01-11) CAJA DE SELECCIÓN (`--caja-seleccion PALABRA`): marco fino con manijas, SIN relleno (la muestra CAJA-SELECCION), alrededor
    de UNA palabra de un CARTEL estático SIN FONDO, medido sobre la TINTA REAL de esa palabra en el render (pad 18, trazo 4, manijas 18,
    #1FB5FF; `scripts/comun/decisiones/caja_seleccion.json`). Entra con un pop de 2 cuadros y queda FIJA mientras el cartel está quieto
    (`--caja-seleccion-desde/-hasta` la acotan, p. ej. desde el corte de plano). ROJO si la palabra no está o está 2+ veces, si el
    cartel es eventual / con caja / renglón / en fases, si el marco sale del cuadro o pisa una letra. Sidecar `final_txt*.json` →
    `caja_seleccion`; gate NO declarable `scripts/verificar/caja_seleccion.py` (contraste del trazo ≥ 3:1, cuadro, cara, cortes).
    A la palabra se le abre aire (29 px de tinta a cada vecina; el fs baja lo justo para que el renglón siga al 75 %). Si el gate da
    el cian sin contraste (fondo de tono medio: ~1,3:1) → `--caja-seleccion-sombra si` (halo negro detrás del marco). Sin el flag,
    el cartel sale IDÉNTICO al de antes (medido píxel a píxel 01-11).
"""
import argparse, math, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/skills/edicion-aroll"))
from venc import venc   # ⛔ 28-09: NVENC si hay GPU (CQ=CRF+4), si no libx264
from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
FONTS = Path(__file__).parent / "fonts"
W, H = 1080, 1920                      # el lienzo de referencia del estudio
SAFE_Y = (0, H)        # 22-10 (T1): SIN zona segura; los bordes del cuadro son 0 / 1920 (y laterales 0 / 1080)
MARGEN_CABEZA = 28     # aire entre el borde de abajo del cartel y donde empieza el pelo
SUBS_TOP = H           # 22-10 (T1): sin master.ass no se asume banda de subs (antes 1180); con master.ass lo da `subs_reales`
PISO_ARRIBA = 0       # 22-10 (T1): sin piso; el techo es el borde del cuadro
ULTIMOS_RENGLONES = None
ULTIMA_GEOM = None   # 22-10: geometría del último render por palabra (bases, letra base, paso) -> gate de interlineado
ULTIMAS_LINEAS = None   # 21-10: texto de cada renglón REAL del último render (el sidecar guarda estos, no los del plan)
ANCHO_MAX = round(W * 0.80)   # ⛔ el cartel va al 80 % del ancho (Leandro, 30-08)
FS_MIN   = 44          # más chico que esto no se lee en un vertical a un brazo de distancia
sys.path.insert(0, str(Path(__file__).parent / "scripts" / "comun"))
from texto_estandar import ANCHO_MAX as ANCHO_STD, INTERLINEA, fs_para  # 07-10: estándar fijo de texto en pantalla
from texto_estandar import asc_px, fs_para_asc, sub_tinta_px   # 21-10: PISO = SUB (cartel ≥ letra del subtítulo)
from texto_estandar import info_cartel, ANCHO_PCT_CARTEL, CAP_MAX_CARTEL   # 22-10 (T2): tamaño por el renglón más largo
sys.path.append(str(Path(__file__).parent / "scripts"))   # XCEPTION 17-11 (P1): `comun.entradas` (al FINAL: no tapa nada)
from comun import entradas as _EN  # noqa: E402  curvas de ENTRADA medidas (scripts/comun/decisiones/entradas.json)
TIPOS_CURVA = _EN.tipos("texto")   # P1: blur · blur_lento · sube_borde · asienta · desliza_blur (`--entrada`, opt-in)

ESTILOS = {
    #            caja                 borde (color, px)        letra
    "blanca":    ((250, 250, 250, 255), None,                 (16, 16, 16, 255)),
    "invertida": ((16, 16, 16, 235),   ((245, 245, 245, 255), 4), (255, 255, 255, 255)),
    "tintada":   ((225, 222, 245, 255), None,                 (16, 16, 16, 255)),
    "amarillo":  ((255, 216, 0, 255),   None,                 (214, 22, 30, 255)),   # caja amarilla, letra ROJA (ref UGC)
    "roja":      ((214, 22, 30, 255),   None,                 (255, 255, 255, 255)), # caja ROJA, letra blanca (banda fija, ref n2 — R66-c2)
    "verde":     ((22, 163, 74, 255),   None,                 (255, 255, 255, 255)), # caja VERDE, letra blanca (carteles de nota 10/10, R74-ad1; par de `roja`)
    # ⛔ LOS DOS ESTILOS VIGENTES DEL TEXTO EN PANTALLA (Leandro, 2026-09-27: «variar entre videos:
    # fondo negro y oración mayormente blanca con ~20 % en rojo, y otros con fondo amarillo y oración
    # en negro»). Se ALTERNAN entre piezas de una tanda. En `negra` las palabras rojas se marcan con
    # *asteriscos*; sin marcas, se eligen solas (~20 % de las palabras, las de más contenido).
    "negra":     ((16, 16, 16, 255),    None,                 (255, 255, 255, 255)),
    "amarilla":  ((255, 216, 0, 255),   None,                 (16, 16, 16, 255)),
    # RÉPLICA (05-10, R70 G4/G5): letra BLANCA con CONTORNO negro y SIN caja — el estilo de cartel más común en las
    # referencias. Antes no existía y los agentes caían a `blanca` (caja blanca, letra oscura), que no es el de la ref.
    "contorno":  (None,                 None,                 (255, 255, 255, 255)),
    # (Leandro 11-10, captura «SI PENSAS QUE TESTEAR ES "PERDER TIEMPO"…»): MAYÚSCULAS blancas, Montserrat ExtraBold
    # APRETADA (-5 % de interletrado, metido en el .ttf con `scripts/comun/fuente_apretada.py`), borde negro FINO y
    # sombra suave. Sin caja.
    "mayuscula": (None,                 None,                 (255, 255, 255, 255)),
    # (Leandro 15-10, cuerpo EVALUACIÓN, «como el ad6 de URGENTE»): letra BLANCA con SOMBRA negra difusa, SIN contorno y SIN
    # caja. Usar con `--fuente fonts/Poppins/Poppins-ExtraBold.ttf --ancho-pct 65`.
    "sombra":    (None,                 None,                 (255, 255, 255, 255)),
    # (Leandro 15-10, H35, elegido sobre MUESTRA-RENGLONES-H35) UN RENGLÓN de un texto de 2 renglones (o el único): Poppins
    # ExtraBold blanca, sin caja, sombra de 3 capas; entra con `--entrada pop|sube` POR CUADROS (curva de la muestra) y sale
    # de golpe. Lo arma `scripts/componer/textos_renglones.py` (tamaño, posición, tiempos); ver `main_renglon`.
    "renglon":   (None,                 None,                 (255, 255, 255, 255)),
}
ACENTO = {"negra": (230, 32, 40, 255)}   # color de las *palabras marcadas*
CONTORNO = {"contorno": ((0, 0, 0, 255), 0.09),   # estilo -> (color, grosor como fracción del fs)
            "mayuscula": ((0, 0, 0, 255), 0.035)}
FUENTE_ESTILO = {"mayuscula": "Montserrat/static/MontserratApretada-ExtraBold.ttf"}   # estilo -> .ttf (bajo fonts/)
MAYUSCULAS = {"mayuscula"}                                                            # el texto se pasa a mayúsculas
SOMBRA = {"mayuscula": ((0, 0, 0, 150), 0.04, 0.05),
          "sombra": ((0, 0, 0, 235), 0.03, 0.07)}   # estilo -> (color, desplazamiento y desenfoque como fracción del fs)
# Emoji a color (05-10: el 💧👂 del hook de G5 salía como cuadrados): los caracteres emoji se dibujan con la fuente de
# emoji de Windows (COLR, `embedded_color`), el resto con la fuente del cartel.
EMOJI_FONT = "C:/Windows/Fonts/seguiemj.ttf"


def _es_emoji(ch):
    o = ord(ch)
    return o >= 0x1F000 or 0x2600 <= o <= 0x27BF or o in (0xFE0F, 0x200D)


def _runs(linea):
    """[(texto, es_emoji)] consecutivos."""
    out = []
    for ch in linea:
        e = _es_emoji(ch)
        if out and out[-1][1] == e:
            out[-1] = (out[-1][0] + ch, e)
        else:
            out.append((ch, e))
    return out


def _fuente_emoji(fs):
    try:
        return ImageFont.truetype(EMOJI_FONT, fs)
    except OSError:
        return None


def _largo(f, fe, linea):
    """Ancho de una línea mezclando texto y emoji. (01-11) Con la CAJA DE SELECCIÓN pedida, suma el AIRE que se le abre a la palabra."""
    if not fe or not any(_es_emoji(c) for c in linea):
        p = _sel_partes(f, linea)
        return f.getbbox(linea)[2] + (p[5] + p[6] if p else 0.0)
    return sum((fe if e else f).getlength(t) for t, e in _runs(linea))


CAJA_SEL_ESP = None   # (01-11) (palabra normalizada, hueco de TINTA en px) — la palabra de la caja se separa de sus vecinas


def _sel_partes(f, linea):
    """(01-11) Si la línea tiene LA palabra de la caja de selección: (pre, palabra, post, x_palabra, x_post, aire_izq, aire_der).
    El aire lleva el hueco de tinta a cada vecina a `CAJA_SEL_ESP[1]` (= pad + media manija + 2: el de la muestra, 0,27 × px),
    así el marco y las manijas no pisan la palabra de al lado (italic: el hueco natural es ~0,07 × fs). Sin la caja: None."""
    if not CAJA_SEL_ESP or not linea:
        return None
    obj, hueco = CAJA_SEL_ESP
    toks = linea.split(" ")
    idx = [j for j, t in enumerate(toks) if t and _norm_pal(t) == obj]
    if len(idx) != 1:
        return None
    j = idx[0]
    pre, tk, post = " ".join(toks[:j]), toks[j], " ".join(toks[j + 1:])
    xw = f.getlength(pre + " ") if pre else 0.0
    bw = f.getbbox(tk)
    xp = xw + f.getlength(tk + " ")
    ai = max(0.0, hueco - ((xw + bw[0]) - f.getbbox(pre)[2])) if pre.strip() else 0.0
    ad = max(0.0, hueco - ((xp + f.getbbox(post)[0]) - (xw + bw[2]))) if post.strip() else 0.0
    return pre, tk, post, xw, xp, ai, ad
SIN_ACENTO_AUTO = False   # 21-10 (cartel en FASES): True = el acento (rojo) SÓLO en las palabras elegidas (palabras_rojas), nunca el ~20 % automático
_VACIAS = set("a al como con de del el en es la las lo los me mi no para por que se sin su te tu un una y ya".split())


def _marcar(texto, estilo):
    """[(palabra, es_acento)] — `*así*` marca; si el estilo tiene acento y no hay marcas, ~20 %."""
    # ⛔ `.strip("*")` sólo pela los bordes: en `*necesita*.` el cierre queda pegado a la puntuación
    # y NO es el último carácter, así que el asterisco sobrevivía literal en el cartel (medido
    # R66-c3, 27-09). `w.replace("*","")` saca TODOS los asteriscos estén donde estén.
    toks = [(w.replace("*", ""), "*" in w) for w in texto.split()]
    if estilo in ACENTO and not any(r for _, r in toks) and not SIN_ACENTO_AUTO:
        n = max(1, round(len(toks) * 0.2))
        cand = sorted((i for i, (w, _) in enumerate(toks)
                       if w.strip(".,:;¿?¡!\"«»").lower() not in _VACIAS),
                      key=lambda i: -len(toks[i][0]))[:n]
        toks = [(w, i in cand) for i, (w, _) in enumerate(toks)]
    return toks
RADIO = 28                             # el r de la ficha (subs.py usa el mismo)
RADIO_PCT = None                       # XCEPTION 17-11 (P7, C01/C02): `--radio-pct N` = r = N % del alto de UN renglón con su caja (15-35)


def _radio(alto_linea):
    """r de la caja del cartel: RADIO fijo o, con `--radio-pct`, ese % del alto de UN renglón con su caja (`alto_linea`), así el
    redondeo es el mismo con 1 o con 3 renglones (C01/C02: «radio 15-35 % del alto de línea»)."""
    return RADIO if RADIO_PCT is None else max(1, round(RADIO_PCT / 100 * alto_linea))


FUENTE_TTF = None                      # --fuente <ruta.ttf> (05-10 R70-ad5): None = Poppins de la casa
FUENTE_SCRIPT = None                   # XCEPTION 17-11 (P13 DINÁMICO-SCRIPT): `--fuente-script` = renglón en SCRIPT del banco


def _fuente(fs, peso="Bold", estilo=None):
    if FUENTE_TTF:
        return ImageFont.truetype(str(FUENTE_TTF), fs)
    if estilo in FUENTE_ESTILO:
        return ImageFont.truetype(str(FONTS / FUENTE_ESTILO[estilo]), fs)
    return ImageFont.truetype(str(FONTS / "Poppins" / f"Poppins-{peso}.ttf"), fs)


NUBE = False            # (17-10) `--sombra nube` (estilo sombra): halo negro difuso en 4 capas; agranda el lienzo (NUBE_MARGEN px por lado)
NUBE_MARGEN = 0
# (25-10, Leandro) NUBE = la de la REFERENCIA (analisis/sombreado-nube-2026-10-25, receta (e)): alfa = A × gauss(σ)(máscara DILATADA r, corrida
# (dx, dy)), negro puro, SIN contorno. Todo en fracciones de fs. 2 capas (ancha + angosta, 1-(1-a)(1-b)) para llegar al pico 0,84-0,855.
# Sustituye las 4 capas viejas (pico 0,996, alcance 0,62 fs; la ref llega a 0,34 H). Copia previa: _backup-motor/2026-10-25-nube-ref/.
NUBE_REF = ((0.150, 0.105, 0.74), (0.027, 0.040, 0.45))   # (dilatación, σ, A) × fs
NUBE_DX, NUBE_DY = 0.047, 0.046                           # offset abajo-derecha × fs
NUBE_MARGEN_FS = 0.65


def _nube(im, fs):
    """Nube de la referencia (25-10) sobre el alfa del cartel, en un lienzo agrandado M px por lado (la letra no se mueve:
    el overlay compensa x/y). Devuelve la imagen agrandada."""
    global NUBE_MARGEN
    import numpy as np
    from scipy.ndimage import distance_transform_edt, gaussian_filter, shift as _shift
    m = round(fs * NUBE_MARGEN_FS)
    NUBE_MARGEN = m
    big = Image.new("RGBA", (im.size[0] + 2 * m, im.size[1] + 2 * m), (0, 0, 0, 0))
    big.paste(im, (m, m))
    al = np.asarray(big.split()[3], np.float32) / 255.0
    dist = distance_transform_edt(al < 0.5)           # distancia euclídea al glifo (disco, sin esquinas)
    sh = np.zeros_like(al)
    for dil, sig, A in NUBE_REF:
        mk = np.clip(dil * fs + 0.5 - dist, 0, 1)
        mk = _shift(mk, (NUBE_DY * fs, NUBE_DX * fs), order=1, mode="constant")
        a = np.clip(gaussian_filter(mk, sig * fs) * A, 0, 1)
        sh = 1 - (1 - sh) * (1 - a)
    sh = np.clip(sh * SOMBRA_GANANCIA, 0, 1)     # 23-10: `--sombra-ganancia` < 1 = nube menos negra (opción D)
    lay = Image.new("RGBA", big.size, (0, 0, 0, 0))
    lay.putalpha(Image.fromarray(np.clip(sh * 255, 0, 255).astype(np.uint8)))
    return Image.alpha_composite(lay, big)


SIN_SOMBRA = False      # (29-10) True = render SÓLO de la letra (sin sombra ni nube): capa base de la apertura por renglón con nube
NUBE_LETRAS = None      # (29-10) PNG de la letra sola del cartel con nube en curso (lo arma el main si hay `--clave` / `--aperturas`)
NUBE_FS = None          # (29-10) fs de ese cartel (la nube se recalcula cuadro a cuadro con el mismo fs)
INTERL_PAL = None       # (29-10) interlínea de `_render_pal` (× fs). None = la de siempre (sombra 0,42 conector+clave; resto 0,22).
                        # `--fuente-renglon/--fuente-palabra` la ponen en 0,22 = la del cartel normal (`render`)


def _con_sombra(im, estilo, fs):
    """Sombra suave abajo-derecha (estilos de SOMBRA), hecha con el alfa del cartel. Entra en el padding del lienzo."""
    if SIN_SOMBRA or estilo not in SOMBRA:
        return im
    if NUBE and estilo == "sombra":
        return _nube(im, fs)
    from PIL import ImageFilter
    col, dfr, bfr = SOMBRA[estilo]
    d = max(1, round(fs * dfr))
    a = im.split()[3].point(lambda v: v * col[3] // 255).filter(ImageFilter.GaussianBlur(max(1, fs * bfr)))
    if estilo == "sombra" and SOMBRA_GANANCIA != 1.0:    # 23-10 (Leandro): sombreado más negro, mismo difuso
        a = a.point(lambda v: min(255, round(v * SOMBRA_GANANCIA)))
    sh = Image.new("RGBA", im.size, col[:3] + (0,))
    sh.putalpha(a)
    base = Image.new("RGBA", im.size, (0, 0, 0, 0))
    base.paste(sh, (d, d))
    return Image.alpha_composite(base, im)


SOMBRA_GANANCIA = 1.0   # (23-10) `--sombra-ganancia G` (estilo sombra): alfa de la sombra difusa × G (más negra)
NUBE_SUAVE_GANANCIA = 0.72   # (23-10, Leandro, muestra v4) opción D: `--sombra nube-suave`


PALABRAS = None    # (11-10, editor de retoques V6) `--palabras-estilo`: {n.º de palabra: {"color","escala","font"}}; None = como siempre
_COL_NOM = {"amarillo": (255, 216, 0, 255), "dorado": (224, 156, 36, 255), "blanco": (255, 255, 255, 255),
            "rojo": (230, 32, 40, 255), "negro": (16, 16, 16, 255)}


def _color_pal(c):
    if not c:
        return None
    c = str(c).strip()
    if c.lower() in _COL_NOM:
        return _COL_NOM[c.lower()]
    c = c.lstrip("#")
    if len(c) == 6:
        try:
            return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), 255)
        except ValueError:
            return None
    return None


# (29-10, menú de TIPOS de cartel) PALETA MENTRA EXACTA (reglas/SUBS-CARTELES-OVERLAYS § PALETA, 25-10) para los flags opt-in
# `--caja-color` / `--letra-color` / `--acento-color`. Los ESTILOS de siempre NO cambian (negra 16,16,16 · roja 214,22,30 · acento
# 230,32,40 · _COL_NOM: quedan FUERA de paleta por compatibilidad; IMPREVISTOS 29-10).
PALETA_MENTRA = {"blanco": (255, 255, 255, 255), "negro": (26, 26, 26, 255), "rojo": (229, 57, 53, 255),
                 "dorado": (200, 148, 30, 255), "verde": (67, 160, 71, 255)}


def _color_paleta(c):
    """Nombre de la PALETA MENTRA (blanco · negro #1A1A1A · rojo #E53935 · dorado #C8941E · verde #43A047) o #RRGGBB -> RGBA.
    None si no se entiende. Un hex fuera de paleta se acepta con aviso (réplica)."""
    if not c:
        return None
    k = str(c).strip().lower()
    if k in PALETA_MENTRA:
        return PALETA_MENTRA[k]
    rgba = _color_pal("#" + k.lstrip("#"))
    if rgba and rgba not in PALETA_MENTRA.values():
        print(f"   ⚠ color {c} FUERA de la PALETA MENTRA (blanco · negro · rojo · dorado · verde): sólo réplica / pedido de Leandro")
    return rgba


def _fuente_pal(nombre, fs):
    """`nombre` = archivo .ttf (p. ej. «Anton-Regular.ttf») que se busca en fonts/**; sin él, la fuente del cartel."""
    if nombre:
        hit = next(iter(FONTS.rglob(Path(str(nombre)).name)), None)
        if hit:
            return ImageFont.truetype(str(hit), fs)
    return _fuente(fs, estilo=_ESTILO_PAL)


_ESTILO_PAL = None   # estilo del cartel en curso, para la fuente por defecto de `_fuente_pal`


def _render_pal(texto, estilo, fs, bajada, max_w):
    """(V6) Cartel con estilo POR PALABRA (color / escala / fuente). Misma geometría que `render` (caja, padding, interlínea,
    estándar de ancho); sólo se usa si hay `--palabras-estilo`. Sin emoji (con emoji `render` ignora el estilo por palabra)."""
    global _ESTILO_PAL
    _ESTILO_PAL = estilo
    if estilo in MAYUSCULAS:
        texto = texto.upper()
    caja, borde, letra = ESTILOS[estilo]
    sw = round(fs * CONTORNO[estilo][1]) if estilo in CONTORNO else 0
    sf = CONTORNO[estilo][0] if estilo in CONTORNO else None
    pad_x, pad_y = round(fs * 0.55), round(fs * 0.34)
    max_w = max_w or (ANCHO_STD + 2 * pad_x)
    interl = round(fs * (INTERL_PAL if INTERL_PAL is not None else
                         (0.42 if estilo == "sombra" else 0.22)))   # sombra (15-10): aire entre conector y clave (gate texto_vs_cara ≥20 px)
    fb = _fuente(max(28, round(fs * 0.55)), estilo=estilo)
    acento = ACENTO.get(estilo)
    base = _fuente(fs, estilo=estilo)
    gap = base.getlength(" ")
    pals, k = [], 0                                   # [(texto, fuente, color)] por párrafo
    for parr in texto.split("\n"):
        fila = []
        for w_, marca in _marcar(parr, estilo):
            st = PALABRAS.get(k) or {}
            esc = min(2.5, max(0.4, float(st.get("escala") or 1)))
            f = _fuente_pal(st.get("font"), max(10, round(fs * esc))) if (st.get("font") or abs(esc - 1) > 1e-6) else base
            col = _color_pal(st.get("color")) or (acento if (acento and marca) else letra)
            fila.append((w_, f, col))
            k += 1
        pals.append(fila)
    lineas = []
    for fila in pals:
        actual, aw = [], 0.0
        for it in fila:
            wl = it[1].getlength(it[0])
            if not actual or aw + gap + wl + 2 * sw <= max_w - 2 * pad_x:
                aw = wl if not actual else aw + gap + wl
                actual.append(it)
            else:
                lineas.append((actual, aw)); actual, aw = [it], wl
        lineas.append((actual, aw))
    global ULTIMOS_RENGLONES
    ULTIMOS_RENGLONES = len(lineas)    # 21-10: también en el camino por palabra (antes el sidecar quedaba sin `renglones`)
    global ULTIMAS_LINEAS
    ULTIMAS_LINEAS = [" ".join(it[0] for it in l) for l, _ in lineas]
    # 22-10 (Leandro: «los renglones siempre deben estar juntos»): el interlineado sale de la letra BASE (palabras sin
    # escala); una palabra agrandada sobresale hacia ARRIBA (misma línea de base) y NO empuja el renglón siguiente.
    def _asc(it): return -it[1].getbbox(it[0], anchor="ls")[1]
    def _des(it): return it[1].getbbox(it[0], anchor="ls")[3]
    _bas = [it for l, _ in lineas for it in l if it[1] is base] or [it for l, _ in lineas for it in l]
    Ab, Db = max(_asc(i) for i in _bas), max(_des(i) for i in _bas)
    # 22-10 (regla precisada): lo agrandado crece HACIA EL ESPACIO LIBRE. 1.er renglón: hacia ARRIBA (misma base).
    # Renglón de más abajo (hay renglón encima): hacia ABAJO, alineado al TOPE del renglón (baja su base `_off`).
    def _off(k, it): return 0 if (k == 0 or it[1] is base) else max(0, _asc(it) - Ab)
    A_l = [max([Ab] + ([_asc(i) for i in l] if k == 0 else [])) for k, (l, _) in enumerate(lineas)]
    D_l = [max([Db] + [_off(k, i) + _des(i) for i in l]) for k, (l, _) in enumerate(lineas)]
    h = Ab + Db + 2 * sw
    bw = round(max(aw for _, aw in lineas)) + 2 * sw
    paso = max(INTERLINEA, h + interl)
    bases = [sw + A_l[0]]
    for i in range(1, len(lineas)):
        bases.append(max(bases[-1] + paso, bases[-1] + D_l[i - 1] + A_l[i] + 2 * sw + interl))
    bh = bases[-1] + D_l[-1] + sw
    global ULTIMA_GEOM
    ULTIMA_GEOM = dict(fs=fs, letra_base=Ab, bases=list(bases), asc=A_l, desc=D_l, interl=interl, paso=paso)
    if bajada:
        bb = fb.getbbox(bajada)
        bw = max(bw, bb[2] - bb[0])
        bh += round(fs * 0.30) + (bb[3] - bb[1])
    im = Image.new("RGBA", (bw + 2 * pad_x, bh + 2 * pad_y), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    if caja is not None:
        if borde:
            dr.rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], radius=_radio(h + 2 * pad_y), fill=caja, outline=borde[0],
                                 width=borde[1])
        else:
            dr.rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], radius=_radio(h + 2 * pad_y), fill=caja)
    for k, ((l, aw), bl) in enumerate(zip(lineas, bases)):
        x = (im.size[0] - aw) / 2
        for (w_, f, col) in l:
            dr.text((x, pad_y + bl + _off(k, (w_, f, col))), w_, font=f, fill=col, anchor="ls", stroke_width=sw, stroke_fill=sf)
            x += f.getlength(w_) + gap
    if bajada:
        y = pad_y + bases[-1] + D_l[-1] + sw + round(fs * 0.30)
        bb = fb.getbbox(bajada)
        dr.text(((im.size[0] - (bb[2] - bb[0])) // 2 - bb[0], y - bb[1]), bajada, font=fb, fill=letra)
    return _con_sombra(im, estilo, fs)


def render(texto, estilo="blanca", fs=140, bajada=None, max_w=None, out=None):
    """El cartel como PNG con alfa. Devuelve (Image, path|None).

    `max_w` (default 90 % de 1080): si el texto no entra, se parte en líneas por palabra.
    """
    if PALABRAS and not any(_es_emoji(c) for c in texto):      # (V6) estilo por palabra: otro camino; sin la clave, el de siempre
        im = _render_pal(texto, estilo, fs, bajada, max_w)
        if out:
            im.save(out)
        return im, out
    if estilo in MAYUSCULAS:
        texto = texto.upper()
    caja, borde, letra = ESTILOS[estilo]
    f = _fuente(fs, estilo=estilo)
    fb = _fuente(max(28, round(fs * 0.55)), estilo=estilo)
    fe = _fuente_emoji(fs) if any(_es_emoji(c) for c in texto) else None
    sw = round(fs * CONTORNO[estilo][1]) if estilo in CONTORNO else 0
    sf = CONTORNO[estilo][0] if estilo in CONTORNO else None
    pad_x, pad_y = round(fs * 0.55), round(fs * 0.34)
    # ⛔ 07-10 ESTÁNDAR FIJO (Leandro): el TEXTO ocupa como mucho ANCHO_STD (784 px a 1080; margen 148 por lado); la caja
    # suma su padding afuera. Sin `max_w` explícito (--ancho-pct) = estándar.
    max_w = max_w or (ANCHO_STD + 2 * pad_x)
    interl = round(fs * 0.22)

    # palabras de ACENTO (estilo `negra`): se recuerdan por posición y se sacan los asteriscos
    acento = ACENTO.get(estilo)
    marcas = [r for parr in texto.split("\n") for _, r in _marcar(parr, estilo)]
    texto = "\n".join(" ".join(w for w, _ in _marcar(parr, estilo)) for parr in texto.split("\n"))

    # wrap por palabra contra el ancho útil
    lineas = []
    for parr in texto.split("\n"):
        actual = ""
        for w_ in parr.split():
            cand = (actual + " " + w_).strip()
            if _largo(f, fe, cand) + 2 * sw <= max_w - 2 * pad_x or not actual:
                actual = cand
            else:
                lineas.append(actual); actual = w_
        lineas.append(actual)
    global ULTIMOS_RENGLONES
    ULTIMOS_RENGLONES = len(lineas)    # 21-10: renglones REALES tras el wrap (sidecar -> gate cartel_max_renglones)
    global ULTIMAS_LINEAS
    ULTIMAS_LINEAS = list(lineas)

    sin_emoji = lambda l: "".join(c for c in l if not _es_emoji(c)) or "M"
    anchos = [round(_largo(f, fe, l)) - f.getbbox(sin_emoji(l))[0] + 2 * sw for l in lineas]
    altos = [f.getbbox(sin_emoji(l))[3] - f.getbbox(sin_emoji(l))[1] + 2 * sw for l in lineas]
    bw = max(anchos)
    # 07-10: interlínea estándar = 85 px (renglón a renglón) como PISO; con letra grande manda la natural
    paso = max(INTERLINEA, max(altos) + interl)
    bh = max(altos) + paso * (len(lineas) - 1)
    interl = paso - max(altos)       # el bucle de dibujo avanza `h + interl` por renglón: lo igualamos al paso
    altos = [max(altos)] * len(lineas)
    if bajada:
        bb = fb.getbbox(bajada)
        bw = max(bw, bb[2] - bb[0])
        bh += round(fs * 0.30) + (bb[3] - bb[1])

    im = Image.new("RGBA", (bw + 2 * pad_x, bh + 2 * pad_y), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    if caja is None:
        pass                                 # `contorno`: sin caja, sólo la letra con su contorno
    elif borde:
        dr.rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], radius=_radio(altos[0] + 2 * pad_y),
                             fill=caja, outline=borde[0], width=borde[1])
    else:
        dr.rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], radius=_radio(altos[0] + 2 * pad_y), fill=caja)
    y = pad_y
    k = 0                                    # índice de palabra (para las marcas de acento)
    for l, a, h in zip(lineas, anchos, altos):
        bx = f.getbbox(sin_emoji(l))
        x0 = (im.size[0] - a) // 2 - bx[0] + sw
        if fe and any(_es_emoji(c) for c in l):   # línea con emoji: tramo por tramo, cada uno con su fuente
            x = x0
            for t, e in _runs(l):
                if e:
                    dr.text((x, y - bx[1] + sw), t, font=fe, embedded_color=True)
                else:
                    dr.text((x, y - bx[1] + sw), t, font=f, fill=letra, stroke_width=sw, stroke_fill=sf)
                x += (fe if e else f).getlength(t)
        elif not acento:
            _sp = _sel_partes(f, l)
            if _sp:                          # (01-11) caja de selección: pre · PALABRA · post, con el aire abierto a cada lado
                _pre, _tk, _post, _xw, _xp, _ai, _ad = _sp
                if _pre:
                    dr.text((x0, y - bx[1] + sw), _pre, font=f, fill=letra, stroke_width=sw, stroke_fill=sf)
                dr.text((x0 + _xw + _ai, y - bx[1] + sw), _tk, font=f, fill=letra, stroke_width=sw, stroke_fill=sf)
                if _post:
                    dr.text((x0 + _xp + _ai + _ad, y - bx[1] + sw), _post, font=f, fill=letra, stroke_width=sw, stroke_fill=sf)
            else:
                dr.text((x0, y - bx[1] + sw), l, font=f, fill=letra, stroke_width=sw, stroke_fill=sf)
        else:                                # palabra por palabra, en su color
            x = x0
            _sp = _sel_partes(f, l)
            for w_ in l.split():
                col = acento if k < len(marcas) and marcas[k] else letra
                _es_sel = bool(_sp) and w_ == _sp[1]
                x += _sp[5] if _es_sel else 0.0
                dr.text((x, y - bx[1]), w_, font=f, fill=col)
                x += f.getlength(w_ + " ") + (_sp[6] if _es_sel else 0.0)
                k += 1
        y += h + interl
    if bajada:
        y += round(fs * 0.30) - interl
        bb = fb.getbbox(bajada)
        dr.text(((im.size[0] - (bb[2] - bb[0])) // 2 - bb[0], y - bb[1]),
                bajada, font=fb, fill=letra)
    im = _con_sombra(im, estilo, fs)
    if out:
        im.save(out)
    return im, out


# ═══ 29-10 (menú de TIPOS de cartel, tipos i/j): FUENTE POR RENGLÓN / POR PALABRA CLAVE, con tamaño por el RENDER REAL ═══
# `info_cartel` mide el 75 % con UNA fuente (la base); con otra fuente en un renglón o en una palabra el renglón más largo real
# puede pasarse o quedar corto. `--fuente-renglon` / `--fuente-palabra` (opt-in) arman `PALABRAS` y buscan el fs midiendo el
# render de verdad (sin caja: la TINTA; con caja: la caja entera), con el tope de mayúscula de la fuente base.
def _palabras_por_fuente(texto, por_renglon=None, por_palabra=None):
    """-> {i: {"i", "font", ["escala"]}} para `PALABRAS`. `por_renglon` = {renglón 0-based: (font, escala|None)} sobre los «\\n»
    del texto; `por_palabra` = {palabra normalizada: (font, escala|None)} (todas sus apariciones). i = n.º de palabra del texto."""
    norm = lambda w: w.replace("*", "").strip(".,;:¿?¡!\"«»()…").casefold()
    out, k = {}, 0
    for r, ln in enumerate(texto.split("\n")):
        for w in ln.split():
            hit = (por_renglon or {}).get(r) or (por_palabra or {}).get(norm(w))
            if hit:
                e = {"i": k, "font": hit[0]}
                if hit[1]:
                    e["escala"] = hit[1]
                out[k] = e
            k += 1
    return out


def _ancho_mixto(texto, estilo, fs):
    """(29-10) Ancho del renglón más largo del render REAL con `PALABRAS` (sin caja: tinta; con caja: la caja), sin partir renglones."""
    global SIN_SOMBRA
    _prev, SIN_SOMBRA = SIN_SOMBRA, True
    try:
        im = _render_pal(texto, estilo, fs, None, 10 ** 5)
    finally:
        SIN_SOMBRA = _prev
    if ESTILOS[estilo][0] is not None:
        return im.size[0]
    x0, x1 = tinta_x(im)
    return x1 - x0


def _avance_mixto(texto, estilo, fs):
    """(29-10) Ancho de AVANCE máximo de los renglones «\\n» con `PALABRAS` (la cuenta con que `_render_pal` decide partir)."""
    global _ESTILO_PAL
    _ESTILO_PAL = estilo
    base = _fuente(fs, estilo=estilo)
    gap = base.getlength(" ")
    mx, k = 0.0, 0
    for parr in (texto.upper() if estilo in MAYUSCULAS else texto).split("\n"):
        aw = 0.0
        for j, (w_, _m) in enumerate(_marcar(parr, estilo)):
            st = (PALABRAS or {}).get(k) or {}
            esc = min(2.5, max(0.4, float(st.get("escala") or 1)))
            f = _fuente_pal(st.get("font"), max(10, round(fs * esc))) if (st.get("font") or abs(esc - 1) > 1e-6) else base
            aw += (gap if j else 0.0) + f.getlength(w_)
            k += 1
        mx = max(mx, aw)
    return mx


def fs_mixto(texto, estilo, objetivo_px, cap_max, ttf_base):
    """(29-10) fs con que el renglón más largo del render REAL (fuentes por palabra) mide ≤ `objetivo_px`, tope de mayúscula
    `cap_max` px con la fuente base. Bisección sobre `_ancho_mixto`. -> (fs, ancho_px)."""
    from texto_estandar import cap_ratio
    lo, hi = 8, 400
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if _ancho_mixto(texto, estilo, mid) <= objetivo_px:
            lo = mid
        else:
            hi = mid - 1
    fs = min(lo, int(cap_max / cap_ratio(ttf_base)))
    return fs, _ancho_mixto(texto, estilo, fs)


def banda_cabeza(video, desde=0.0, hasta=3.0):
    """(y0, y1) de la CABEZA en el tramo visible, en píxeles de 1920. None si no la encuentra.

    El haar devuelve la caja de la CARA, y la cabeza sigue bastante más arriba (pelo, frente).
    Se sube un 45 % del alto de la caja, medido sobre los cinco avatares de la tanda FRÍO.
    Solo cuenta lo que aparece en >=50 % de los frames muestreados: sobre texturas el haar ve
    caras fantasma (manos, cajas, una lámina anatómica).
    """
    try:
        import cv2
    except ImportError:
        return None
    cap = cv2.VideoCapture(str(video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    alto = cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 1920
    det = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    cajas, vistos = [], 0
    for k in range(int(desde * fps), int(hasta * fps), max(1, int(fps // 4))):
        cap.set(cv2.CAP_PROP_POS_FRAMES, k)
        ok, fr = cap.read()
        if not ok:
            break
        vistos += 1
        e = alto / 1920.0
        for (x, yy, w, h) in det.detectMultiScale(
                cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), 1.12, 6, minSize=(70, 70)):
            # ⛔ 2026-08-21: descartar las caras del TERCIO DE ABAJO. Ahí no hay cabezas en un UGC
            # vertical —el encuadre siempre pone la cara en los dos tercios de arriba— y sí hay
            # objetos que el haar lee como cara: en la c8 tomó el frasco y la notebook del
            # escritorio (pelo «en y=1096»), concluyó que no había banda y tiró el cartel a
            # y=1252, ENCIMA de los subtítulos. El filtro de fantasmas por frecuencia no lo
            # atrapó porque el objeto está quieto y aparece en TODOS los frames.
            if yy / e > 1150:
                continue
            cajas.append((int(yy / e), int((yy + h) / e)))
    cap.release()
    if not cajas or not vistos:
        return None
    from collections import Counter
    c = Counter(b for a, z in cajas for b in range(a // 100, z // 100 + 1))
    solidas = [b for b, n in c.items() if n >= max(2, vistos * 0.5)]
    if not solidas:
        return None
    # ⚠ los buckets de 100 px sirven para descartar fantasmas, NO para dar la coordenada: redondean
    # hacia abajo y en la tanda FRÍO ponían el pelo 100-200 px más arriba de lo real, o sea que el
    # cartel se achicaba de gusto. La cifra sale de la MEDIANA de las cajas que caen en la banda
    # sólida (mediana y no promedio: un frame con la cabeza girada corre el promedio).
    lo, hi = min(solidas) * 100, (max(solidas) + 1) * 100
    dentro = [c for c in cajas if lo <= c[0] <= hi]
    if not dentro:
        return None
    ys = sorted(c[0] for c in dentro)
    y1s = sorted(c[1] for c in dentro)
    y0, y1 = ys[len(ys) // 2], y1s[len(y1s) // 2]
    return max(0, int(y0 - (y1 - y0) * 0.45)), y1


# ═══════════════════════════════════════════════════════════════════════════════════════════════════════════════════
# (21-10, Leandro) CARTEL EN FASES + POSICIÓN CENTRO-CENTRO DEL HUECO (reglas/SUBS-CARTELES-OVERLAYS.md: «NINGÚN CARTEL de 4
# renglones», «POSICIÓN DEL CARTEL = CENTRO-CENTRO del HUECO», PISO = SUB, CRITERIO DE PALABRAS EN ROJO).
# Si con la letra ≥ sub el cartel pasa de `--reng-fase` renglones (default 2) se parte en FASES que se REEMPLAZAN a la misma
# altura (mismo centro), cada una con su lectura mínima. La letra NUNCA se achica. El hueco = y=0 → tope del pelo MEDIDO en el
# a-roll (scripts/verificar/pelo_aroll.py), no en el final con b-roll/split.
# ═══════════════════════════════════════════════════════════════════════════════════════════════════════════════════
def tinta(im, thr=128):
    """(22-10) Caja de TINTA real de un cartel RGBA: (top, bottom_excl) en filas del PNG con alpha>thr (>=12 px por fila), el mismo
    criterio con que `cartel_centro_hueco` mide final_txt-final. La caja nominal incluye el alto reservado a acentos y un margen propio."""
    import numpy as np
    a = np.array(im.convert("RGBA"))[..., 3]
    f = np.where((a > thr).sum(1) >= 12)[0]
    return (int(f[0]), int(f[-1]) + 1) if len(f) else (0, a.shape[0])


def tinta_x(im, thr=128):
    """(x0, x1_excl) de la tinta (alfa > thr) del PNG."""
    import numpy as np
    a = np.array(im.convert("RGBA"))[..., 3]
    c = np.where((a > thr).sum(0) >= 1)[0]
    return (int(c[0]), int(c[-1]) + 1) if len(c) else (0, a.shape[1])


def cap_px(fs, estilo):
    """Altura de la mayúscula «H» (px) con la fuente del cartel a tamaño `fs`."""
    return -_fuente(fs, estilo=estilo).getbbox("H", anchor="ls")[1]


def centro_cap(im, fs, estilo, nreng=None):
    """(22-10 T3) Fila del PNG que se hace coincidir con el centro del espacio elegido: UN renglón = el centro de la ALTURA DE MAYÚSCULA
    (línea base − cap/2; sin acentos ni colas); DOS renglones = el centro del INTERLINEADO (entre la línea base del 1.º y el tope de la
    mayúscula del 2.º); TRES = el centro del bloque de mayúsculas. Las líneas base se miden en el PNG (fila donde cae la densidad de
    tinta de cada renglón: las colas g/p/y y los acentos son pocos píxeles). Si no se puede medir → centro de la tinta."""
    import numpy as np
    a = np.array(im.convert("RGBA"))[..., 3]
    ink = (a > 128)
    dens = ink.sum(1)
    filas = np.where(dens >= 12)[0]
    if not len(filas):
        return im.size[1] / 2.0
    grupos = []
    for f in filas:
        if grupos and f - grupos[-1][1] <= 2:
            grupos[-1][1] = int(f)
        else:
            grupos.append([int(f), int(f)])
    n = nreng or ULTIMOS_RENGLONES or len(grupos)
    f = _fuente(fs, estilo=estilo)
    cap = -f.getbbox("H", anchor="ls")[1]
    # con ink de caja (estilos con fondo) la densidad de la caja entera tapa los renglones: se usa el contraste con la caja
    caja = ESTILOS.get(estilo, (None,))[0]
    if caja is not None or len(grupos) != n:
        if caja is not None:
            rgb = np.array(im.convert("RGBA"))[..., :3].astype(int)
            dif = np.abs(rgb - np.array(caja[:3])).sum(2) > 60
            dif[:, :12] = False
            dif[:, -12:] = False
            dens = (dif & (a > 250)).sum(1)
            filas = np.where(dens >= 6)[0]
            grupos = []
            for f_ in filas:
                if grupos and f_ - grupos[-1][1] <= 2:
                    grupos[-1][1] = int(f_)
                else:
                    grupos.append([int(f_), int(f_)])
    if len(grupos) != n or n > 3:
        t0, t1 = tinta(im)
        return (t0 + t1) / 2.0
    bases = []
    for g0, g1 in grupos:
        mx = dens[g0:g1 + 1].max()
        sel = np.where(dens[g0:g1 + 1] >= 0.35 * mx)[0]
        bases.append(g0 + int(sel[-1]) + 1)        # borde inferior (exclusivo) de la línea base
    if n == 1:
        return bases[0] - cap / 2.0
    if n == 2:
        return (bases[0] + (bases[1] - cap)) / 2.0
    return ((bases[0] - cap) + bases[-1]) / 2.0


def _es_rojo(c):
    """¿El color de un `--palabras-estilo` es ROJO? (nombre «rojo» o #RRGGBB con R alto y G/B bajos)."""
    if not c:
        return False
    c = str(c).strip().lower()
    if c in ("rojo", "red"):
        return True
    if c.startswith("#") and len(c) == 7:
        try:
            r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
            return r >= 190 and g <= 90 and b <= 90
        except ValueError:
            return False
    return False


def _rojas_mayuscula(texto, palabras=None):
    """(22-10 T2) La palabra en ROJO va SIEMPRE en MAYÚSCULA: las marcadas con *asteriscos* y las de `--palabras-estilo` con color rojo."""
    import re
    t = re.sub(r"\*([^*]+)\*", lambda m: "*" + m.group(1).upper() + "*", texto)
    if palabras:
        reng = []
        k = 0
        for ln in t.split("\n"):
            ps = ln.split()
            for j, w in enumerate(ps):
                e = palabras.get(k)
                if e and _es_rojo(e.get("color")):
                    ps[j] = w.upper()
                k += 1
            reng.append(" ".join(ps))
        t = "\n".join(reng)
    return t


AIRE_MIN = 24            # aire mínimo (px) arriba y abajo del cartel dentro del hueco; sin él → «NO ENTRA»
# 03-11 (F1-b, OK de Leandro 03-11): con el espacio MEDIDO, --y-manual cede al centro-centro del lado elegido (cartel_centro_hueco no
# es declarable). False = vuelve lo de antes (--y-manual manda si no tapa la cabeza).
Y_MANUAL_CEDE_AL_CENTRO = True
RENG_FASE = 2            # renglones máximos por fase
ROJO_FASE = "#FF2D2D"
ESTILOS_ROJAS = ("negra", "blanca")      # estilos de texto LARGO donde se reparten las rojas solas (palabras_rojas)
_DEBILES = set("el la los las un una unos unas lo al del de en a con por para sin sobre entre hasta desde hacia ante bajo tras "
               "segun según y e o u ni que como se su sus mi mis tu tus me te le les mas más muy no si cuando donde porque pero "
               "aunque pues".split())


_ARTICULOS = set("el la los las un una unos unas lo".split())   # abren un sintagma nuevo; la preposición («en el oído») se pega al anterior
_CLAUSULA = set("porque pero aunque cuando mientras y e o ni que si sino pues entonces después luego además".split())


def _lectura_fase(texto):
    """Segundos MÍNIMOS de lectura de un cartel (la de la casa, presets_texto.json: max(piso_cartel_s, letras / letras_por_s))."""
    import json as _j
    try:
        L = _j.loads((Path(__file__).parent / "scripts" / "presets" / "presets_texto.json").read_text(encoding="utf-8"))["frecuencia"]["lectura"]
        piso, lps = float(L["piso_cartel_s"]), float(L["letras_por_s"])
    except Exception:
        piso, lps = 0.8, 20.0
    return max(piso, sum(c.isalnum() for c in texto) / lps)


def partir_al_ancho(lineas, estilo, fs, max_w):
    """(21-10) Parte cada renglón EXPLÍCITO de una fase con la MISMA medida que `planear_fases` (la más estricta de las dos que usa
    `render`: largo de la línea entera y suma de palabras + espacios), así plan = render. Devuelve (lineas_nuevas, [(original, partes)])."""
    if estilo in MAYUSCULAS:
        lineas = [l.upper() for l in lineas]
    f = _fuente(fs, estilo=estilo)
    sw = round(fs * CONTORNO[estilo][1]) if estilo in CONTORNO else 0
    util = max_w - 2 * round(fs * 0.55)
    gap = f.getlength(" ")

    def ancho(pals):
        ln = " ".join(pals)
        fe = _fuente_emoji(fs) if any(_es_emoji(c) for c in ln) else None
        return max(_largo(f, fe, ln), sum(f.getlength(w) for w in pals) + gap * (len(pals) - 1)) + 2 * sw
    out, cambios = [], []
    for ln in lineas:
        actual, partes = [], []
        for w in ln.split():
            if actual and ancho(actual + [w]) > util:
                partes.append(" ".join(actual)); actual = [w]
            else:
                actual.append(w)
        partes.append(" ".join(actual))
        if len(partes) > 1:
            cambios.append((ln, partes))
        out += partes
    return out, cambios


def planear_fases(texto, estilo, fs, max_w, max_reng=RENG_FASE):
    """Parte `texto` en FASES de ≤ `max_reng` renglones a la letra `fs` (nunca la achica). Devuelve [[renglón, …], …].
    Criterio (DP, costo mínimo): pocas fases · el corte de fase cae en puntuación (frase/coma) · ningún renglón termina en
    artículo/preposición/conjunción suelta («EN EL», «DE LA») · renglones parejos · fases de ≥ 2 palabras · las fases de igual
    cantidad de renglones (una sola altura de caja). Cada renglón cabe en el ancho (mismas dos medidas que usa `render`)."""
    if estilo in MAYUSCULAS:
        texto = texto.upper()
    pal = texto.split()
    n = len(pal)
    f = _fuente(fs, estilo=estilo)
    fe = _fuente_emoji(fs) if any(_es_emoji(c) for c in texto) else None
    sw = round(fs * CONTORNO[estilo][1]) if estilo in CONTORNO else 0
    util = max_w - 2 * round(fs * 0.55)
    gap = f.getlength(" ")
    cache = {}

    def ancho(i, j):
        if (i, j) not in cache:
            ln = " ".join(pal[i:j])
            cache[(i, j)] = max(_largo(f, fe, ln), sum(f.getlength(w) for w in pal[i:j]) + gap * (j - i - 1)) + 2 * sw
        return cache[(i, j)]
    maxj = []
    for i in range(n):
        j = i + 1
        while j < n and ancho(i, j + 1) <= util:
            j += 1
        maxj.append(j)            # una palabra sola más ancha que el ancho útil igual cuenta como renglón (j = i+1)

    def pun(j):
        return pal[j - 1].rstrip("\"»”)").endswith((".", ",", ";", ":", "?", "!", "…"))

    def fin_debil(j):
        w = pal[j - 1].strip(".,;:¿?¡!\"«»()…").lower()
        return (not pun(j)) and w in _DEBILES

    autor, c_ = set(), 0                     # cortes que el autor marcó con «\n» (valen como corte de frase si no dejan una palabra débil al final)
    for par in texto.split("\n")[:-1]:
        c_ += len(par.split())
        autor.add(c_)

    def corte(j):
        """Costo de cortar la FASE después de la palabra j-1: 0 frase/coma/salto del autor · 10 la siguiente abre cláusula
        («porque», «pero») · 40 abre sintagma (artículo/preposición) · 200 parte un sintagma."""
        if j >= n or pun(j) or (j in autor and not fin_debil(j)):
            return 0
        nxt = pal[j].strip(".,;:¿?¡!\"«»()…").lower()
        return 10 if nxt in _CLAUSULA else (40 if nxt in _ARTICULOS else (320 if nxt in _DEBILES else 260))

    INF = float("inf")
    best = [(INF, None)] * (n + 1)
    best[0] = (0.0, None)
    for i in range(n):
        if best[i][0] == INF:
            continue
        opciones = []
        for j in range(i + 1, maxj[i] + 1):                       # fase de 1 renglón
            c = 100 + (500 if fin_debil(j) else 0) + (80 if j - i < 2 else 0) + (45 if max_reng >= 2 else 0)
            opciones.append((j, c, [(i, j)]))
        if max_reng >= 2:
            for m in range(i + 1, min(maxj[i], n - 1) + 1):        # fase de 2 renglones
                for j in range(m + 1, maxj[m] + 1):
                    c = (100 + (500 if fin_debil(m) else 0) + (500 if fin_debil(j) else 0) + (70 if m - i < 2 else 0) + (70 if j - m < 2 else 0)
                         + abs(ancho(i, m) - ancho(m, j)) / 20.0 - (20 if pun(m) else 0))
                    opciones.append((j, c, [(i, m), (m, j)]))
        for j, c, lns in opciones:
            c += corte(j)
            tot = best[i][0] + c
            if tot < best[j][0]:
                best[j] = (tot, (i, lns))
    if best[n][1] is None:
        return [[" ".join(pal)]]
    fases, j = [], n
    while j > 0:
        i, lns = best[j][1]
        fases.append([" ".join(pal[a:b]) for a, b in lns])
        j = i
    return fases[::-1]


# ═══════════════════════════════════════════════════════════════════════════════════════════════════════════════════
# (22-10, T4) ENTRADAS / SALIDAS DEL TEXTO SIN FUNDIDO DE ALFA, NUNCA. La apertura es POR RENGLÓN (desfase STAG_MS entre renglón
# y renglón): sube / baja / derecha (llega desde la derecha: der→izq) / izquierda (llega desde la izquierda: izq→der).
#   modo «recorte» (DEFAULT): el renglón se desliza desde DETRÁS de un borde invisible (su propia banda; sólo se ve lo que ya
#                              salió), opaco al 100 % en todo momento.
#   modo «solo»:               el renglón se mueve entero, sin recorte (también opaco).
# `fundido` pedido → se cambia por el default (entrada «sube», salida seca) y se AVISA. Las salidas: movimiento o seco.
# Los cuadros los arma PIL (alfa del PNG intacto: ningún cuadro con alfa intermedio que no venga del borde antialias de la letra)
# y ffmpeg los lee con el demuxer concat (`overlay`, sin `fade`).
# ═══════════════════════════════════════════════════════════════════════════════════════════════════════════════════
STAG_MS = 120                      # desfase entre renglones
ANIM_FPS = 30
POP_NUBE = False                   # (25-10) `--entrada pop` con `--sombra nube` (POP de la referencia, ver `_anim_nube`)
POP_ESCALA = 0.94                  # escala del 1.er cuadro; el siguiente va a 1,00 (sin rebote ni fundido)
DIRS_ANIM = ("sube", "baja", "derecha", "izquierda")
MODO_ANIM = "recorte"              # `--entrada-modo` (recorte | solo)
ESTILO_ANIM = None                 # estilo del cartel actual (para separar la caja de la letra)
RENGLON_CLAVE = None               # `--clave` (22-10 noche, regla (6)): {índice de renglón 0-based: (segundos desde `desde`, dirección)}
                                   # — ese renglón queda INVISIBLE hasta que se dice su palabra clave y entra con SU apertura
TIPEO_CPS = None                   # XCEPTION 17-11 (P12): `--tipeo-cps` (None = el MEDIDO de entradas.json «tipeo»: 15 car/s)
TIPEO_LINEAS = None                # (P12) renglones del PNG que se tipea: los pone el main (render final / 1.ª fase) antes del overlay
TIPEO_FS, TIPEO_ESTILO = None, None  # (P12) fs y estilo de ese render (la fuente con que se mide dónde termina cada letra)


def _norm_anim(valor, que):
    """Entrada/salida pedida → dirección válida o None (= seco). `fundido` (y `pop` fuera del estilo renglon) → default + aviso."""
    if valor in (None, "corte"):
        return None
    if valor in TIPOS_CURVA + ("tipeo",):   # P1/P12: curvas y tipeo van por el PNG entero; acá llegan sólo con --clave/--aperturas
        print(f"   ⚠ --{que} {valor}: con --clave/--aperturas la apertura es POR RENGLÓN (direcciones) — la curva no aplica, entra seco")
        return None
    if valor == "fundido":
        d = "sube" if que == "entrada" else None
        print(f"   ⚠ --{que} fundido ELIMINADO (22-10 T4: nada de fundido de alfa): se usa el default «{d or 'corte (seco)'}»")
        return d
    if valor == "pop" and que == "entrada" and POP_NUBE:
        return "pop"
    return valor if valor in DIRS_ANIM else None


def _preparar_renglones(png, estilo):
    """(base RGBA np, [(capa de texto RGBA np, y0, y1)] por renglón, w, h). `base` = la caja sola (vacía si el estilo no tiene caja);
    cada capa = la letra (con su sombra) de ese renglón, para animarla aparte dentro de su banda [y0, y1)."""
    import numpy as np
    A = np.asarray(Image.open(png).convert("RGBA")).astype(np.int16)
    h, w = A.shape[:2]
    caja = ESTILOS.get(estilo, (None,))[0] if estilo else None
    borde = ESTILOS.get(estilo, (None, None))[1] if estilo else None
    if caja is not None:
        rgb = np.array(caja[:3], np.int16)
        dif = np.abs(A[..., :3] - rgb).sum(2)
        txt = (A[..., 3] >= 250) & (dif > 6)
        ins = (borde[1] + 3 if borde else 0) + 3
        txt[:ins], txt[-ins:], txt[:, :ins], txt[:, -ins:] = False, False, False, False
        ink = txt
    else:
        txt = A[..., 3] > 0
        ink = A[..., 3] > 128
    filas = np.where(ink.sum(1) >= 2)[0]
    grupos = []
    for f in filas:
        if grupos and f - grupos[-1][1] <= 2:
            grupos[-1][1] = int(f)
        else:
            grupos.append([int(f), int(f)])
    if not grupos:
        grupos = [[0, h - 1]]
    lim = [0] + [(grupos[i][1] + grupos[i + 1][0]) // 2 + 1 for i in range(len(grupos) - 1)] + [h]
    if caja is not None:
        d = txt.copy()                                   # dilatar 1 px: el antialias de la letra va con la letra
        for dy_, dx_ in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            d |= np.roll(txt, (dy_, dx_), (0, 1))
        base = A.copy()
        base[d] = np.append(rgb, 255)
        capa_mask = d
    else:
        base = np.zeros_like(A)
        capa_mask = np.ones((h, w), bool)
    capas = []
    for i in range(len(lim) - 1):
        c = np.zeros_like(A)
        sl = slice(lim[i], lim[i + 1])
        m = capa_mask[sl]
        c[sl][m] = A[sl][m]
        capas.append((c.astype(np.uint8), lim[i], lim[i + 1]))
    return base.astype(np.uint8), capas, w, h


def _frame_anim(base, capas, w, h, tau, dur_in, ent, dur_out, sal, T, modo, padx, pady, stag, claves=None):
    """Un cuadro (RGBA PIL) en el instante `tau` (s desde que arranca el cartel). T = duración total de la ventana (None = sin salida).
    `claves` = {renglón: (retardo s, dirección)}: ese renglón no se dibuja antes de su retardo y entra con su dirección."""
    import numpy as np
    eo = lambda p: 1 - (1 - min(max(p, 0.0), 1.0)) ** 3
    Hh, Ww = h + 2 * pady, w + 2 * padx
    out = np.zeros((Hh, Ww, 4), np.uint8)
    out[pady:pady + h, padx:padx + w] = base
    n = len(capas)
    claves = claves or {}
    for i, (capa, y0, y1) in enumerate(capas):
        dx = dy = 0
        ent_i, ret_i = (claves[i][1], claves[i][0]) if i in claves else (ent, i * stag)
        if i in claves and tau < ret_i:
            continue                            # renglón clave: todavía no se dijo su palabra
        if ent_i:
            p = eo((tau - ret_i) / dur_in)
            bh = y1 - y0
            dy += {"sube": bh * (1 - p), "baja": -bh * (1 - p)}.get(ent_i, 0)
            dx += {"derecha": w * (1 - p), "izquierda": -w * (1 - p)}.get(ent_i, 0)
        if sal and T is not None:
            p = min(max((tau - (T - dur_out - (n - 1) * stag + i * stag)) / dur_out, 0.0), 1.0) ** 2     # salida: ease-in
            bh = y1 - y0
            dy += {"sube": -bh * p, "baja": bh * p}.get(sal, 0)
            dx += {"derecha": w * p, "izquierda": -w * p}.get(sal, 0)
        dy, dx = int(round(dy)), int(round(dx))
        if dy == 0 and dx == 0:
            src, oy0, ox0 = capa[y0:y1], y0, 0
        else:
            src = np.zeros((y1 - y0, w, 4), np.uint8)
            if modo == "recorte":               # sólo se ve lo que cae dentro de la banda del renglón
                ys0, ys1 = max(0, -dy), min(y1 - y0, y1 - y0 - dy)
                xs0, xs1 = max(0, -dx), min(w, w - dx)
                if ys1 > ys0 and xs1 > xs0:
                    src[ys0 + dy:ys1 + dy, xs0 + dx:xs1 + dx] = capa[y0 + ys0:y0 + ys1, xs0:xs1]
                oy0, ox0 = y0, 0
            else:                               # «solo»: la letra entera, sin recorte (lienzo con margen)
                src = capa[y0:y1]
                oy0, ox0 = y0 + dy, dx
        ys, xs = pady + oy0, padx + ox0
        a0, a1 = max(0, ys), min(Hh, ys + src.shape[0])
        b0, b1 = max(0, xs), min(Ww, xs + src.shape[1])
        if a1 > a0 and b1 > b0:
            s = src[a0 - ys:a1 - ys, b0 - xs:b1 - xs].astype(np.float32)
            d = out[a0:a1, b0:b1].astype(np.float32)
            sa = s[..., 3:4] / 255.0
            da = d[..., 3:4] / 255.0
            oa = sa + da * (1 - sa)
            oc = np.where(oa > 0, (s[..., :3] * sa + d[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6), 0)
            out[a0:a1, b0:b1] = np.clip(np.dstack([oc, oa * 255]), 0, 255).astype(np.uint8)
    return Image.fromarray(out)


def _anim_secuencia(png, ent, ms_in, sal, ms_out, dur_ventana, modo, estilo, tag, stag_ms=None, retardos=None, post=None):
    """Arma los cuadros PNG y la lista del demuxer concat. -> (lista.txt, padx, pady) o None si no hay animación.
    `dur_ventana` = segundos que está el cartel (None = hasta el final del video: sin salida).
    `post` (29-10, opt-in) = función Image -> Image aplicada a cada cuadro antes de guardarlo (la NUBE recalculada sobre la letra
    que se ve en ese cuadro: `png` es entonces la letra SOLA y el cuadro quieto final = el PNG con nube de siempre)."""
    stag = (STAG_MS if stag_ms is None else stag_ms) / 1000.0
    base, capas, w, h = _preparar_renglones(png, estilo)
    n = len(capas)
    claves = dict(retardos or {})
    malos = [i for i in claves if not 0 <= i < n]
    if malos:
        sys.exit(f"!! ROJO --clave: el cartel tiene {n} renglón(es) y se pidió el renglón {', '.join(str(i + 1) for i in malos)}")
    din = max(0.03, min(1.5, float(ms_in) / 1000.0))
    dout = max(0.03, min(1.5, float(ms_out) / 1000.0))
    Te = (din + (n - 1) * stag) if ent else 0.0
    Tx = (dout + (n - 1) * stag) if (sal and dur_ventana) else 0.0
    if claves:      # el renglón clave entra a SU tiempo (el de la palabra): no se comprime
        Te = max(Te, max(r + din for r, _ in claves.values()))
        if dur_ventana is not None and Te + Tx > dur_ventana:
            sys.exit(f"!! ROJO --clave: el renglón clave termina de entrar a {Te:.2f}s del cartel y la ventana dura {dur_ventana:.2f}s "
                     f"(con salida {Tx:.2f}s) — la palabra clave se dice demasiado tarde para este cartel")
    elif dur_ventana is not None and Te + Tx > dur_ventana:      # ventana corta: las dos mitades se comprimen
        k = dur_ventana / (Te + Tx)
        din, dout, stag = din * k, dout * k, stag * k
        Te, Tx = Te * k, Tx * k
    padx = pady = 0
    if modo == "solo":
        bmax = max(c[2] - c[1] for c in capas)
        dirs = {ent, sal} | {d for _, d in claves.values()}
        if dirs & {"sube", "baja"}:
            pady = bmax
        if dirs & {"derecha", "izquierda"}:
            padx = w
    d_ = Path(png).parent / "_anim"
    d_.mkdir(exist_ok=True)
    pref = d_ / f"{Path(png).stem}_{tag}"
    fr = 1.0 / ANIM_FPS
    lineas = []

    def guardar(tau, nombre):
        cu = _frame_anim(base, capas, w, h, tau, din, ent, dout, sal, dur_ventana, modo, padx, pady, stag, claves)
        (post(cu) if post else cu).save(nombre)
        return nombre
    t = 0.0
    k = 0
    while (ent or claves) and t < Te - 1e-9:
        f = guardar(t, f"{pref}_e{k:03d}.png")
        lineas.append((f, fr)); t += fr; k += 1
    hold = ((dur_ventana - Te - Tx) if dur_ventana is not None else 3600.0)
    est = guardar(Te + 1.0 if not sal else Te + 1e-6, f"{pref}_est.png") if hold > 1e-6 else None
    if est:
        lineas.append((est, max(hold, fr)))
    if sal and Tx > 0:
        t0 = dur_ventana - Tx
        t = t0
        k = 0
        while t < dur_ventana - 1e-9:
            f = guardar(t, f"{pref}_s{k:03d}.png")
            lineas.append((f, fr)); t += fr; k += 1
    if not lineas:
        return None
    lst = Path(f"{pref}_lista.txt")
    txt = ""
    for f, dd in lineas:
        txt += f"file '{Path(f).as_posix()}'\nduration {dd:.5f}\n"
    txt += f"file '{Path(lineas[-1][0]).as_posix()}'\n"
    lst.write_text(txt, encoding="utf-8")
    return lst, padx, pady


LADO_NUBE_PX = 160                 # (25-10) recorrido de la apertura con nube (receta V11a)
ENTRADA_OPACIDAD = False           # `--entrada-opacidad` (opt-in): el alfa sube 0->1 durante la entrada


def _anim_nube(png, ent, ms_in, sal, ms_out, dur_ventana, tag):
    """(25-10) Apertura de un cartel con `--sombra nube`: se mueve el PNG ENTERO (letra + nube juntas, sin recorte) LADO_NUBE_PX px,
    ease-out; con ENTRADA_OPACIDAD el alfa sube 0->1. -> (lista.txt, padx, pady) o None si no hay nada que animar."""
    if not ent and not sal:
        return None
    im = Image.open(png).convert("RGBA")
    w, h = im.size
    L = LADO_NUBE_PX
    padx = L if (ent in ("derecha", "izquierda") or sal in ("derecha", "izquierda")) else 0
    pady = L if (ent in ("sube", "baja") or sal in ("sube", "baja")) else 0
    din = max(0.03, min(1.5, float(ms_in) / 1000.0))
    dout = max(0.03, min(1.5, float(ms_out) / 1000.0))
    Te = din if ent else 0.0
    if ent == "pop":                   # (25-10) POP de la ref: UN cuadro a 94 %, el siguiente a 100 % (en cuadros, no en ms)
        din = Te = 1.0 / ANIM_FPS
    Tx = dout if (sal and dur_ventana) else 0.0
    if dur_ventana is not None and Te + Tx > dur_ventana:
        k = dur_ventana / (Te + Tx)
        din, dout, Te, Tx = din * k, dout * k, Te * k, Tx * k
    eo = lambda p: 1 - (1 - min(max(p, 0.0), 1.0)) ** 3
    vec = {"sube": (0, 1), "baja": (0, -1), "derecha": (1, 0), "izquierda": (-1, 0)}

    def cuadro(tau):
        dx = dy = 0.0
        al = 1.0
        esc = 1.0
        if ent == "pop":
            esc = POP_ESCALA if tau < din - 1e-9 else 1.0
        elif ent:
            p = eo(tau / din)
            vx, vy = vec[ent]
            dx += vx * L * (1 - p)
            dy += vy * L * (1 - p)
            if ENTRADA_OPACIDAD:
                al = p
        if sal and dur_ventana:
            p = min(max((tau - (dur_ventana - dout)) / dout, 0.0), 1.0) ** 2
            vx, vy = vec[sal]
            dx -= vx * L * p
            dy -= vy * L * p
        lienzo = Image.new("RGBA", (w + 2 * padx, h + 2 * pady), (0, 0, 0, 0))
        src = im
        if esc < 0.999:                # PNG ENTERO (letra + nube) escalado desde su centro
            nw, nh = round(w * esc), round(h * esc)
            src = im.resize((nw, nh), Image.LANCZOS)
            dx += (w - nw) / 2.0
            dy += (h - nh) / 2.0
        if al < 0.999:
            src = src.copy()
            src.putalpha(src.getchannel("A").point(lambda v: int(round(v * al))))
        lienzo.paste(src, (padx + int(round(dx)), pady + int(round(dy))), src)
        return lienzo

    d_ = Path(png).resolve().parent / "_anim"
    d_.mkdir(exist_ok=True)
    pref = d_ / f"{Path(png).stem}_{tag}_nube"
    fr = 1.0 / ANIM_FPS
    lineas = []
    t, k = 0.0, 0
    while ent and t < Te - 1e-9:
        f = f"{pref}_e{k:03d}.png"
        cuadro(t).save(f)
        lineas.append((f, fr))
        t += fr
        k += 1
    hold = ((dur_ventana - Te - Tx) if dur_ventana is not None else 3600.0)
    if hold > 1e-6:
        f = f"{pref}_est.png"
        cuadro(Te + 1.0 if not sal else Te + 1e-6).save(f)
        lineas.append((f, max(hold, fr)))
    if sal and Tx > 0:
        t = dur_ventana - Tx
        k = 0
        while t < dur_ventana - 1e-9:
            f = f"{pref}_s{k:03d}.png"
            cuadro(t).save(f)
            lineas.append((f, fr))
            t += fr
            k += 1
    if not lineas:
        return None
    lst = Path(f"{pref}_lista.txt")
    lst.write_text("".join(f"file '{Path(f).as_posix()}'\nduration {dd:.5f}\n" for f, dd in lineas)
                   + f"file '{Path(lineas[-1][0]).as_posix()}'\n", encoding="utf-8")
    return lst, padx, pady


def _blur_glifo(im, sigma):
    """P1: desenfoque gaussiano del PNG (sigma px 1080, la unidad de entradas.json) en alfa PREMULTIPLICADO (sin halo oscuro en
    los bordes), con lienzo agrandado 3·sigma para que no se corte: -> (imagen, px agregados por lado)."""
    if sigma < 0.05:
        return im, 0
    from PIL import ImageFilter
    b = int(math.ceil(3 * sigma))
    lz = Image.new("RGBA", (im.size[0] + 2 * b, im.size[1] + 2 * b), (0, 0, 0, 0))
    lz.paste(im, (b, b))
    return lz.convert("RGBa").filter(ImageFilter.GaussianBlur(sigma)).convert("RGBA"), b


def _anim_png_curva(png, curva, sal, ms_out, dur_ventana, tag, y_png=None):
    """XCEPTION 17-11 (P1 ENTRADAS-TEXTO): entrada con una CURVA MEDIDA (`curva` = `_EN.curva(tipo, ms)`: blur, blur_lento,
    sube_borde, asienta, desliza_blur) del PNG ENTERO del cartel (letra + caja/nube juntas). Forma copiada de `_anim_nube`
    (lienzo con padx/pady simétricos, cuadros _eNNN a ANIM_FPS + `_est` quieto + salida `_sNNN` de LADO_NUBE_PX con p², lista
    concat); el estado de cada cuadro sale de `_EN.estado` (los números viven en entradas.json, no acá):
      blur_px → `_blur_glifo` · escala → desde el centro · sube_px → px más abajo · desde_borde → arranca ENTERO fuera del
      cuadro (`y_png` = fila del borde de arriba del PNG en el cuadro; abajo: H − y_png, arriba: y_png + alto) y entra con el ease.
    Alfa: op0 → 1 SÓLO con ENTRADA_OPACIDAD (regla 22-10 T4: los carteles no se funden). El cuadro quieto = el PNG tal cual
    (pegado sin mezclar: idéntico al cartel seco). -> (lista.txt, padx, pady)."""
    im = Image.open(png).convert("RGBA")
    w, h = im.size
    L = LADO_NUBE_PX
    yp = float(y_png) if y_png is not None else 0.0
    borde = curva.get("desde_borde")
    D = (H - yp) if borde == "abajo" else (yp + h) if borde == "arriba" else 0.0   # recorrido desde el borde del cuadro
    b0 = int(math.ceil(3 * float(curva["blur_px"])))
    crece = max(0.0, float(curva["escala0"]) - 1.0) / 2
    padx = b0 + int(math.ceil(crece * w)) + int(math.ceil(abs(float(curva["lado_px"])))) + (L if sal in ("derecha", "izquierda") else 0)
    pady = (b0 + int(math.ceil(crece * h)) + int(math.ceil(abs(float(curva["sube_px"])))) + int(math.ceil(D))
            + (L if sal in ("sube", "baja") else 0))
    din = max(0.03, min(1.5, float(curva["ms"]) / 1000.0))
    dout = max(0.03, min(1.5, float(ms_out) / 1000.0))
    Te, Tx = din, (dout if (sal and dur_ventana) else 0.0)
    if dur_ventana is not None and Te + Tx > dur_ventana:
        k = dur_ventana / (Te + Tx)
        din, dout, Te, Tx = din * k, dout * k, Te * k, Tx * k
    cv = _EN.curva(curva, ms=din * 1000.0) if abs(din * 1000.0 - float(curva["ms"])) > 0.5 else curva
    vec = {"sube": (0, 1), "baja": (0, -1), "derecha": (1, 0), "izquierda": (-1, 0)}

    def cuadro(tau):
        es = _EN.estado(cv, tau * 1000.0)
        dx, dy = es["dx"], es["dy"] + (1.0 - es["avance"]) * D * (1 if borde == "abajo" else -1)
        if sal and dur_ventana:
            p = min(max((tau - (dur_ventana - dout)) / dout, 0.0), 1.0) ** 2
            vx, vy = vec[sal]
            dx -= vx * L * p
            dy -= vy * L * p
        src = im
        if abs(es["escala"] - 1.0) > 1e-3:          # escala desde el centro del PNG (asienta 1,17 → 1)
            nw, nh = max(1, round(w * es["escala"])), max(1, round(h * es["escala"]))
            src = im.resize((nw, nh), Image.LANCZOS)
            dx += (w - nw) / 2.0
            dy += (h - nh) / 2.0
        src, b = _blur_glifo(src, es["blur_px"])
        if ENTRADA_OPACIDAD and es["alfa"] < 0.999:
            src = src.copy()
            src.putalpha(src.getchannel("A").point(lambda v: int(round(v * es["alfa"]))))
        lienzo = Image.new("RGBA", (w + 2 * padx, h + 2 * pady), (0, 0, 0, 0))
        lienzo.paste(src, (padx - b + int(round(dx)), pady - b + int(round(dy))))
        return lienzo

    d_ = Path(png).resolve().parent / "_anim"
    d_.mkdir(exist_ok=True)
    pref = d_ / f"{Path(png).stem}_{tag}_{curva['tipo']}"
    fr = 1.0 / ANIM_FPS
    lineas = []
    k = 0
    while k * fr < Te - 1e-9:
        f = f"{pref}_e{k:03d}.png"
        cuadro(k * fr).save(f)
        lineas.append((f, fr))
        k += 1
    hold = ((dur_ventana - Te - Tx) if dur_ventana is not None else 3600.0)
    if hold > 1e-6:
        f = f"{pref}_est.png"
        cuadro(Te + 1.0 if not sal else Te + 1e-6).save(f)
        lineas.append((f, max(hold, fr)))
    if sal and Tx > 0:
        t, k = dur_ventana - Tx, 0
        while t < dur_ventana - 1e-9:
            f = f"{pref}_s{k:03d}.png"
            cuadro(t).save(f)
            lineas.append((f, fr))
            t += fr
            k += 1
    lst = Path(f"{pref}_lista.txt")
    lst.write_text("".join(f"file '{Path(f).as_posix()}'\nduration {dd:.5f}\n" for f, dd in lineas)
                   + f"file '{Path(lineas[-1][0]).as_posix()}'\n", encoding="utf-8")
    return lst, padx, pady


def _anim_png_tipeo(png, dur_ventana, tag, mg=0):
    """XCEPTION 17-11 (P12 TEXTO-LAYOUT, S09): `--entrada tipeo` = TIPEO CON CURSOR, letra por letra, al cps MEDIDO (entradas.json
    «tipeo»: 2 cuadros por letra = 15 car/s; `--tipeo-cps` lo pisa dentro de `cps_rango`). Es el cartel SIN voz: el tipeo que sigue
    al AUDIO (cada palabra cuando se dice) es el de presets_texto. Forma copiada de `_anim_png_curva` (cuadros a ANIM_FPS + `_est`
    quieto + lista concat, prefijo `<png>_<tag>_tipeo`); las bandas de renglón salen de `_preparar_renglones`; el cursor = la barra
    de presets_texto (`cursor_ancho_cap`, `cursor_alto_cap`, `cursor_px_min`, color de la letra), quieta hasta el fin del cartel.
    Cada cuadro = el PNG RECORTADO (la letra no se mueve): los renglones ya tipeados enteros, el actual hasta la columna más libre
    después de su última letra, los siguientes vacíos; el salto de renglón cuenta como el espacio que se tipeó. Con caja, la caja
    crece con lo tipeado. Con nube (`mg`): la letra sola (NUBE_LETRAS) recortada y la nube recalculada cuadro a cuadro (`_nube`, como
    la apertura por renglón 29-10). Ventana corta: se comprime a max(dur − 0,3 s, 60 % dur), como presets_texto. -> (lista, 0, 0)."""
    import numpy as np
    c = _EN.curva("tipeo")
    lo, hi = (float(v) for v in c["cps_rango"])
    cps = max(lo, min(hi, float(TIPEO_CPS) if TIPEO_CPS else float(c["fps"]) / float(c["cuadros"])))
    nube = bool(mg)
    if nube and not (NUBE_LETRAS and NUBE_FS and Path(NUBE_LETRAS).exists()):
        sys.exit("!! ROJO --entrada tipeo con nube: falta la letra sola (NUBE_LETRAS) — la nube no podría seguir a lo tipeado")
    src = NUBE_LETRAS if nube else png
    lineas = [l for l in (TIPEO_LINEAS or ULTIMAS_LINEAS or []) if l.strip()]
    if not lineas or not TIPEO_FS:
        sys.exit("!! ROJO --entrada tipeo: no sé qué renglones / fs tiene el cartel (TIPEO_LINEAS / TIPEO_FS)")
    _, capas, w, h = _preparar_renglones(src, "sombra" if nube else TIPEO_ESTILO)
    S = np.asarray(Image.open(src).convert("RGBA"))
    ink = np.zeros((h, w), bool)
    for cp, _, _ in capas:
        ink |= cp[..., 3] > 128
    g = []
    for fi in np.where(ink.sum(1) >= 2)[0]:
        if g and fi - g[-1][1] <= 2:
            g[-1][1] = int(fi)
        else:
            g.append([int(fi), int(fi)])
    while len(g) > len(lineas):              # tilde suelta (Í, Ñ) o bajada = grupo aparte: se junta con el vecino más cercano
        i = min(range(len(g) - 1), key=lambda i: g[i + 1][0] - g[i][1])
        g[i:i + 2] = [[g[i][0], g[i + 1][1]]]
    if len(g) != len(lineas):
        sys.exit(f"!! ROJO --entrada tipeo: el PNG tiene {len(g)} renglones de tinta y el render {len(lineas)} — no se tipea a ciegas")
    lim = [0] + [(g[i][1] + g[i + 1][0]) // 2 + 1 for i in range(len(g) - 1)] + [h]
    f = _fuente(TIPEO_FS, estilo=TIPEO_ESTILO)
    hb = f.getbbox("H")
    hcap, asc = hb[3] - hb[1], f.getmetrics()[0]
    cw = max(int(c["cursor_px_min"]), round(float(c["cursor_ancho_cap"]) * hcap))
    aire = max(2, round(0.05 * hcap))
    letra = tuple(ESTILOS[TIPEO_ESTILO][2][:3]) + (255,)
    geo = []                                 # por renglón: (suma de tinta por columna, x0, x1, base, bbox, escala)
    for i, ln in enumerate(lineas):
        cs = ink[lim[i]:lim[i + 1]].sum(0)
        xs = np.where(cs)[0]
        bb = f.getbbox(ln)
        x0, x1 = (int(xs[0]), int(xs[-1])) if len(xs) else (0, w - 1)
        geo.append((cs, x0, x1, g[i][0] - bb[1] + asc, bb, (x1 + 1 - x0) / max(1, bb[2] - bb[0])))

    def corte(i, k):
        """-> (columnas reveladas del renglón i con k letras, x del cursor)."""
        cs, x0, x1, base, bb, esc = geo[i]
        if k >= len(lineas[i]):
            return w, x1 + 1 + aire
        if k == 0:
            return x0, x0
        raw = x0 + (f.getlength(lineas[i][:k]) - bb[0]) * esc
        r = max(2, round(0.12 * hcap))
        cand = range(max(x0, round(raw) - r), min(x1, round(raw) + r) + 1)
        x = min(cand, key=lambda x: (int(cs[x]), abs(x - raw))) if len(cand) else round(raw)
        return x, x + aire

    def cuadro(i, k):
        M = np.zeros((h, w), bool)
        M[:lim[i]] = True
        xr, xc = corte(i, k)
        M[lim[i]:lim[i + 1], :xr] = True
        F = np.zeros_like(S)
        F[M] = S[M]
        im = Image.fromarray(F)
        base = geo[i][3]
        y0 = max(0, round(base - float(c["cursor_alto_cap"][0]) * hcap))
        y1 = min(h - 1, round(base + float(c["cursor_alto_cap"][1]) * hcap))
        xc = min(int(xc), w - cw)
        ImageDraw.Draw(im).rectangle([xc, y0, xc + cw - 1, y1], fill=letra)
        return _nube(im, NUBE_FS) if nube else im

    est = []                                 # (renglón, letras visibles): un estado por tecla; el salto de renglón = el espacio
    for i, ln in enumerate(lineas):
        if i:
            est.append((i, 0))
        est += [(i, k) for k in range(1, len(ln) + 1)]
    n = len(est)
    if dur_ventana is not None and n > 1:
        tope = max(dur_ventana - 0.3, 0.6 * dur_ventana)
        if (n - 1) / cps > tope:
            print(f"   ~ tipeo: {n} teclas a {cps:g} car/s no entran en {dur_ventana:.2f} s → se comprime a {(n - 1) / tope:.1f} car/s")
            cps = (n - 1) / tope
    fr = 1.0 / ANIM_FPS
    tq = [round(k / cps * ANIM_FPS) * fr for k in range(n)]
    d_ = Path(png).resolve().parent / "_anim"
    d_.mkdir(exist_ok=True)
    pref = d_ / f"{Path(png).stem}_{tag}_tipeo"
    lst_ = []
    for k in range(n - 1):
        if tq[k + 1] - tq[k] > 1e-9:
            fk = f"{pref}_t{k:03d}.png"
            cuadro(*est[k]).save(fk)
            lst_.append((fk, tq[k + 1] - tq[k]))
    fk = f"{pref}_est.png"
    cuadro(*est[-1]).save(fk)
    lst_.append((fk, max((dur_ventana - tq[-1]) if dur_ventana is not None else 3600.0, fr)))
    if nube and NUBE_MARGEN != mg:
        sys.exit(f"!! ROJO tipeo con nube: el margen de la nube animada ({NUBE_MARGEN}) ≠ el del PNG ({mg}) — la letra se correría")
    lst = Path(f"{pref}_lista.txt")
    lst.write_text("".join(f"file '{Path(p).as_posix()}'\nduration {dd:.5f}\n" for p, dd in lst_)
                   + f"file '{Path(lst_[-1][0]).as_posix()}'\n", encoding="utf-8")
    print(f"   apertura «tipeo» (P12, entradas.json): {n} teclas a {cps:g} car/s ({tq[-1]:.2f} s) · {len(lineas)} renglón(es) · "
          f"cursor {cw} px · {'nube recalculada cuadro a cuadro' if nube else 'PNG recortado'} · sale seco")
    return lst, 0, 0


def _entrada_overlay(png, desde, hasta, entrada, ms, salida, ms_salida, tag, mg=0, claves=None, y_png=None):
    """-> dict(args_ffmpeg, padx, pady, anim) para una capa de cartel. Sin entrada ni salida: el PNG estático de siempre.
    `claves` = RENGLON_CLAVE (sólo el cartel de una fase: `sobre_video`). `y_png` (P1) = fila del borde de arriba del PNG en el
    cuadro (sólo la usan las curvas que salen del borde: sube_borde / desliza_blur)."""
    if entrada in TIPOS_CURVA and not claves:   # XCEPTION 17-11 (P1): curva medida, PNG entero (con o sin nube)
        sal = _norm_anim(salida, "salida") if hasta is not None else None
        c = _EN.curva(entrada, int(max(30, min(1500, ms))))
        lst, padx, pady = _anim_png_curva(png, c, sal, ms_salida,
                                          (float(hasta) - float(desde or 0.0)) if hasta is not None else None, tag, y_png)
        print(f"   apertura «{entrada}» (P1, entradas.json): PNG entero · {c['ms']} ms ({_EN.cuadros(c)} cuadros) · ease {c['ease']}"
              + (f" · blur {c['blur_px']:g} px" if c["blur_px"] else "") + (f" · escala {c['escala0']:g}→1" if c["escala0"] != 1 else "")
              + (f" · desde el borde de {c['desde_borde']}" if c.get("desde_borde") else "") + (f" · sube {c['sube_px']:g} px" if c["sube_px"] else "")
              + f" · salida {sal or 'seca'} · " + ("CON opacidad (--entrada-opacidad)" if ENTRADA_OPACIDAD else "SIN fundido (T4)"))
        return {"args": ["-f", "concat", "-safe", "0", "-i", str(lst)], "padx": padx, "pady": pady, "anim": True}
    if entrada == "tipeo" and not claves:       # XCEPTION 17-11 (P12): tipeo con cursor del PNG entero (con o sin nube)
        if salida not in (None, "corte"):
            print(f"   ⚠ --salida {salida} con --entrada tipeo: el tipeo sale SECO (la salida animada no se hace)")
        lst, padx, pady = _anim_png_tipeo(png, (float(hasta) - float(desde or 0.0)) if hasta is not None else None, tag, mg)
        return {"args": ["-f", "concat", "-safe", "0", "-i", str(lst)], "padx": padx, "pady": pady, "anim": True}
    ent = _norm_anim(entrada, "entrada")
    sal = _norm_anim(salida, "salida") if hasta is not None else None
    if not ent and not sal and not claves:
        return {"args": ["-i", str(png)], "padx": 0, "pady": 0, "anim": False}
    if mg:
        if claves:
            # 29-10 (menú de tipos, tipo h): apertura POR RENGLÓN con nube = la letra sola animada por renglón (`_frame_anim`) y la
            # NUBE recalculada en cada cuadro sobre lo que se ve (`_nube`, mismo fs): el halo acompaña a cada renglón y el cuadro
            # quieto final es idéntico al PNG con nube. Sin la letra sola (llamada desde otro lado) sigue el ROJO de antes.
            if not (NUBE_LETRAS and NUBE_FS and Path(NUBE_LETRAS).exists()):
                sys.exit("!! ROJO --clave: con --sombra nube no hay apertura por renglón (el renglón clave no podría entrar a su tiempo)")
            dur = (float(hasta) - float(desde or 0.0)) if hasta is not None else None
            r = _anim_secuencia(NUBE_LETRAS, ent, ms, sal, ms_salida, dur, MODO_ANIM, "sombra", tag + "_nube",
                                retardos=claves, post=lambda cu: _nube(cu, NUBE_FS))
            if not r:
                sys.exit("!! ROJO --sombra nube: apertura por renglón pedida y no se pudo animar (no se descarta en silencio)")
            lst, padx, pady = r
            if NUBE_MARGEN != mg:
                sys.exit(f"!! ROJO apertura con nube: el margen de la nube animada ({NUBE_MARGEN}) ≠ el del PNG ({mg}) — la letra se correría")
            print(f"   apertura por renglón CON NUBE (29-10): nube recalculada cuadro a cuadro · modo {MODO_ANIM} · SIN fundido")
            for i, (rt, d) in sorted(claves.items()):
                print(f"   renglón {i + 1}: entra «{d}» a {rt:.2f}s del cartel ({float(desde or 0) + rt:.2f}s del video)")
            return {"args": ["-f", "concat", "-safe", "0", "-i", str(lst)], "padx": padx, "pady": pady, "anim": True}
        r = _anim_nube(png, ent, ms, sal, ms_salida, (float(hasta) - float(desde or 0.0)) if hasta is not None else None, tag)
        if not r:
            sys.exit("!! ROJO --sombra nube: se pidió entrada/salida y no se pudo animar el PNG entero (un pedido de apertura no se descarta en silencio)")
        lst, padx, pady = r
        print(f"   apertura con nube (25-10): PNG entero (letra+nube) · entrada {ent or 'seca'} · salida {sal or 'seca'} · "
              f"{LADO_NUBE_PX} px · {'CON opacidad 0->1 (--entrada-opacidad)' if ENTRADA_OPACIDAD else 'sin fundido'}")
        return {"args": ["-f", "concat", "-safe", "0", "-i", str(lst)], "padx": padx, "pady": pady, "anim": True}
    dur = (float(hasta) - float(desde or 0.0)) if hasta is not None else None
    r = _anim_secuencia(png, ent, ms, sal, ms_salida, dur, MODO_ANIM, ESTILO_ANIM, tag, retardos=claves)
    if not r:
        return {"args": ["-i", str(png)], "padx": 0, "pady": 0, "anim": False}
    lst, padx, pady = r
    print(f"   apertura por renglón (22-10 T4): entrada {ent or 'seca'} · salida {sal or 'seca'} · modo {MODO_ANIM} · desfase {STAG_MS} ms · SIN fundido")
    for i, (rt, d) in sorted((claves or {}).items()):
        print(f"   renglón clave {i + 1}: entra «{d}» a {rt:.2f}s del cartel ({float(desde or 0) + rt:.2f}s del video)")
    return {"args": ["-f", "concat", "-safe", "0", "-i", str(lst)], "padx": padx, "pady": pady, "anim": True}


def sobre_video_fases(fases, video, out_video, x_centro=None, entrada=None, ms=250, salida=None, ms_salida=250):
    """Cadena de overlays: cada fase = {png, y, t0, t1, mg} en su ventana [t0, t1); a la MISMA altura (centro), en seco.
    La 1.ª fase entra con `entrada` y la última sale con `salida` (sube/baja/lados, por renglón, SIN fundido: 22-10 T4); las del
    medio entran y salen de golpe (reemplazo seco)."""
    entradas, partes, prev = [], [], "0:v"
    for k, fz in enumerate(fases):
        im = Image.open(fz["png"])
        mg = fz.get("mg", 0)
        ancho = im.size[0] - 2 * mg
        t0, t1 = fz["t0"], fz["t1"]
        ov = _entrada_overlay(fz["png"], t0, t1, entrada if k == 0 else None, ms, salida if k == len(fases) - 1 else None,
                              ms_salida, f"f{k}", mg, y_png=fz["y"] - mg)
        x = "(W-w)/2"
        if x_centro is not None:
            x = str(max(0, min(W - ancho, int(x_centro) - ancho // 2)) - mg - ov["padx"])
        py = fz["y"] - mg - ov["pady"]
        en = f":enable='gte(t,{t0:.3f})*lt(t,{t1:.3f})'"
        entradas += ov["args"]
        cad = "format=rgba" + (f",setpts=PTS+{float(t0):.3f}/TB" if ov["anim"] else "")
        partes.append(f"[{k + 1}:v]{cad}[c{k}]")
        partes.append(f"[{prev}][c{k}]overlay={x}:{py}{en}[v{k}]")
        prev = f"v{k}"
    r = subprocess.run(["ffmpeg", "-y", "-i", video, *entradas, "-filter_complex", ";".join(partes),
                        "-map", f"[{prev}]", "-map", "0:a?", *venc(18), "-pix_fmt", "yuv420p", "-c:a", "copy", out_video],
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-800:]); sys.exit(1)
    print(f"OK -> {out_video} ({len(fases)} fases)")


LADO_PX = 160   # (legado 11-10) ya no se usa: el recorrido lateral es el ancho del cartel


def sobre_video(png, video, out_video, y, desde=None, hasta=None, x_centro=None, entrada=None, ms=250, salida=None, ms_salida=250, margen=0,
                capas=None):
    """Overlay ESTÁTICO, centrado en X (o con el centro en `x_centro` px de 1080, 11-10 V5). Avisa si sale del safe zone.
    `margen` (17-10, `--sombra nube`): el PNG trae `margen` px de nube por lado; `y` y las cuentas son de la caja SIN margen,
    el overlay se corre `margen` px para que la letra quede en el mismo píxel.
    `capas` (01-11, `--caja-seleccion`): [{png, x, y, enable}] que se pegan ENCIMA del cartel, en la misma pasada de ffmpeg."""
    im = Image.open(png)
    if margen:
        _big = im
        im = Image.new("RGBA", (_big.size[0] - 2 * margen, _big.size[1] - 2 * margen))   # sólo el tamaño de la caja
        png_y = y - margen
    else:
        png_y = y
    # ⛔ EL CARTEL NO TAPA LA CABEZA (Leandro, 2026-08-20: *«LOS TEXTOS NO DEBEN TAPAR LA CABEZA
    # DE LA PERSONA»*). El `--y 300` fijo funcionaba con un plano medio y apoyaba justo sobre el
    # pelo en los planos más cerrados: en la tanda FRÍO tapó 3 de 5 piezas. La posición se MIDE
    # sobre el material, no se elige de memoria — es la misma regla que ya valía para la tarjeta
    # de comentario ([[overlay-cara-se-detecta]]) y que este script no tenía.
    if y < SAFE_Y[0] or y + im.size[1] > SAFE_Y[1]:
        print(f"⚠ el cartel ocupa y {y}-{y + im.size[1]} y se sale del cuadro ({SAFE_Y[0]}-{SAFE_Y[1]}; 22-10 T1: sin zona segura).")
    if desde is None:
        en = ""
    elif hasta is None:
        en = f":enable='gte(t,{desde})'"
    else:
        en = f":enable='between(t,{desde},{hasta})'"
    x = f"(W-w)/2"
    if x_centro is not None:      # (11-10 V5) `--x-manual`: el recuadro entero queda adentro del cuadro
        x = str(max(0, min(W - im.size[0], int(x_centro) - im.size[0] // 2)) - margen)
        print(f"   --x-manual: cartel centrado en x={int(x_centro)} (borde izquierdo {x})")
    # (22-10 T4) ENTRADA / SALIDA por renglón, SIN fundido de alfa (ver `_entrada_overlay`). Sin --entrada ni --salida: el PNG estático de siempre.
    ov = _entrada_overlay(png, desde, hasta, entrada, ms, salida, ms_salida, "u", margen, RENGLON_CLAVE, y_png=png_y)
    if ov["padx"] or ov["pady"]:
        x = f"(W-w)/2" if x_centro is None else str(int(x) - ov["padx"])
        png_y = png_y - ov["pady"]
    cad = "format=rgba" + (f",setpts=PTS+{float(desde or 0):.3f}/TB" if ov["anim"] else "")
    fc = f"[1:v]{cad}[c];[0:v][c]overlay={x}:{png_y}{en}[v]"
    entrada_in = ov["args"][:-2] if ov["anim"] else []     # antes del -i del cartel (concat: -f concat -safe 0)
    png = ov["args"][-1] if ov["anim"] else png
    capas_in, ult = [], "v"
    for k, cp in enumerate(capas or []):                    # 01-11: la caja de selección, encima del cartel
        capas_in += ["-i", str(cp["png"])]
        fc += f";[{k + 2}:v]format=rgba[k{k}];[{ult}][k{k}]overlay={int(cp['x'])}:{int(cp['y'])}:enable='{cp['enable']}'[w{k}]"
        ult = f"w{k}"
    r = subprocess.run(["ffmpeg", "-y", "-i", video, *entrada_in, "-i", str(png), *capas_in,
                        "-filter_complex", fc,
                        "-map", f"[{ult}]", "-map", "0:a?", *venc(18),
                        "-pix_fmt", "yuv420p", "-c:a", "copy", out_video],
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-800:]); sys.exit(1)
    print(f"OK -> {out_video}")


def subs_reales(video, out_video=None, desde=None, hasta=None, estilo=None, mitad_abajo=True):
    """(top, bottom) en px de 1920 de la banda REAL del subtítulo, leída de `edit/master.ass` (junto al video o al
    out-video); None si no hay ASS o el subtítulo no está en la mitad de abajo.

    ⛔ 07-10 (Leandro: «NO SUPERPONER TEXTO-SUBTÍTULO»; R71-ad2: «DÍA 30» encima del subtítulo kbold): `SUBS_TOP = 1180`
    era fijo, pero el subtítulo real va donde diga su `\\pos` / MarginV y tamaño (kbold fs 134 en y 1450 ocupa
    1296-1450, o 1156 con dos renglones). Se toma el tope MÁS ALTO de los eventos del tramo [desde, hasta].
    `mitad_abajo=False` (17-11, XC prueba integral): devuelve la banda aunque el sub esté PEGADO a la cabeza con el tope sobre la
    mitad (pos 540,951 = banda 803-951); lo usa `espacio_insert.sub_en_tramo` para que un insert/burbuja no quede debajo del sub."""
    import re
    ass = None
    for v in (video, out_video):
        if v and (Path(v).parent / "master.ass").exists():
            ass = Path(v).parent / "master.ass"
            break
    if ass is None:
        return None

    def seg(s):
        h, m, sec = s.split(":")
        return int(h) * 3600 + int(m) * 60 + float(sec)
    estilos, tops, bots = {}, [], []
    for ln in ass.read_text(encoding="utf-8", errors="ignore").splitlines():
        if ln.startswith("Style:"):
            p = ln[6:].strip().split(",")
            try:
                estilos[p[0]] = (float(p[2]), int(p[21]) if len(p) > 21 else 400)   # fontsize, MarginV
            except (ValueError, IndexError):
                pass
        elif ln.startswith("Dialogue:"):
            p = ln[9:].split(",", 8)
            if len(p) < 9 or "Caja" in p[3]:
                continue
            t0, t1 = seg(p[1]), seg(p[2])
            # 28-10: el lado `desde` se compara por CUADRO. El texto entra en ⌈desde·30⌉; un sub cuyo último cuadro es el
            # anterior (⌈t1·30⌉ ≤ ⌈desde·30⌉) no convive con él aunque su t1 caiga unas centésimas después de `desde`
            # (pasa con la ventana de `ocultar_sub` «por cuadro», editar._inicio_oculto: p. ej. desde 25,901 → sub hasta 25,91).
            # `renglon` entra cuadro-exacto en round(desde·30). Se suma a la condición vieja (t1 < desde): sólo excluye MÁS.
            import math
            if desde is not None:
                k0 = round(desde * 30) if estilo == "renglon" else math.ceil(desde * 30 - 1e-6)
                if t1 < desde or math.ceil(t1 * 30 - 1e-6) <= k0:
                    continue
            if hasta is not None and t0 > hasta:
                continue
            txt = p[8]
            limpio = re.sub(r"\{[^}]*\}", "", txt).strip()
            if not limpio:
                continue
            fs0, mv = estilos.get(p[3], (100.0, 400))
            m = re.search(r"\\pos\((-?[\d.]+),(-?[\d.]+)\)", txt)
            yb = float(m.group(2)) if m else H - mv
            m2 = re.search(r"\\fs(\d+(?:\.\d+)?)", txt)
            fs = float(m2.group(1)) if m2 else fs0
            nl = 1 if len(limpio) < 22 else 2
            tops.append(yb - fs * 1.1 * nl)
            bots.append(yb)
    if not tops and ass is not None and (desde is not None or hasta is not None):
        return H, H       # (15-10) subtítulo OCULTO en este tramo (job.ocultar_sub): no hay banda de sub que esquivar
    if not tops or (mitad_abajo and min(tops) < H / 2):
        return None
    return int(min(tops)), int(max(bots))


SUBS_BOT = H           # se actualiza con `subs_reales`


# ═══════════════════════════════════════════════════════════════════════════════════════════════════════════════════
# (15-10, Leandro, H35 — elegido sobre MUESTRA-RENGLONES-H35) ESTILO `renglon`: UN renglón de un texto de 2 renglones.
# Las funciones son las de `analisis/muestra-renglones-h35.py` (build/xf/pop/eo), la muestra que Leandro aprobó:
# misma sombra, misma interlínea, mismas curvas POR CUADROS a 30 fps. `textos_renglones.py` las importa para calcular
# el layout; el CLI (`--estilo renglon`) dibuja el renglón y lo pone sobre el video, cuadro-exacto, con salida de corte.
# ═══════════════════════════════════════════════════════════════════════════════════════════════════════════════════
RG_ANCHO = round(ANCHO_PCT_CARTEL / 100 * W)    # 810: ancho del bloque (75 % de 1080; cartel_ancho.json; Leandro 15-10, antes 85 %)
RG_RATIO = 0.6                # renglón 1 = 0,6 × el 2
RG_GAP = 0.16                 # base del 1 → tope de mayúscula del 2 = 0,16 · fs2
RG_TOPE = 200                 # tope de letra del renglón 2 (palabras cortas: más angostas que el 75 %, nunca gigantes)
RG_FPS = 30
RG_SOMBRA = {                 # nivel -> [(radio/fs_ref, desplazamiento y/fs_ref, ganancia)], todo en fracción de fs_ref (la del BLOQUE)
    "normal": [(0.05, 0.035, 2.2)],
    "fuerte": [(0.025, 0.02, 2.6), (0.06, 0.035, 2.6), (0.14, 0.05, 2.2)],
}
RG_SOMBRA_OPACIDAD = 0.92
RG_FONT = FONTS / "Poppins" / "Poppins-ExtraBold.ttf"


def _rg_f(sz, font=None):
    return ImageFont.truetype(str(font or FUENTE_TTF or RG_FONT), sz)


def rg_eo(p):
    return 1 - (1 - min(max(p, 0), 1)) ** 3


def rg_pop(j, N=6):
    """Escala del POP en el cuadro j (0,80 → 1,06 → 1,00 en N cuadros; N=6 es la curva de la muestra)."""
    if N != 6:
        j = j * 5.0 / (N - 1)
    if j >= 5:
        return 1.0
    if j <= 3:
        return 0.80 + 0.26 * rg_eo(j / 3)
    return 1.06 - 0.06 * rg_eo((j - 3) / 2)


def rg_layout(l1, l2, cy, font=None, tope=RG_TOPE, ancho=RG_ANCHO):
    """Tamaños y líneas base del bloque centrado en `cy`: max(ancho(r2,fs2), ancho(r1,0,6·fs2)) ≤ `ancho`, fs2 ≤ `tope`.
    Un solo renglón (l1 vacío): sólo r2, centrado en cy por su mayúscula. Devuelve un dict (px de 1080×1920)."""
    bb = lambda t, s: _rg_f(s, font).getbbox(t, anchor="ls")
    aw = lambda t, s: bb(t, s)[2] - bb(t, s)[0]
    cabe = lambda m: max(aw(l2, m), aw(l1, m * RG_RATIO) if l1 else 0) <= ancho
    lo, hi = 10.0, float(tope)
    if cabe(hi):
        lo = hi
    else:
        for _ in range(40):
            m = (lo + hi) / 2
            if cabe(m):
                lo = m
            else:
                hi = m
    fs2 = lo
    fs1 = fs2 * RG_RATIO if l1 else 0.0
    cap2 = -bb("H", fs2)[1]
    gap = RG_GAP * fs2
    if l1:
        asc1 = -bb(l1, fs1)[1]
        top = cy - (asc1 + gap + cap2) / 2
        base1 = top + asc1
        base2 = base1 + gap + cap2
    else:
        asc1, base1 = 0.0, None
        top = cy - cap2 / 2
        base2 = top + cap2
    w1 = aw(l1, fs1) if l1 else 0
    w2 = aw(l2, fs2)
    ink_top = (base1 - asc1) if l1 else base2 + bb(l2, fs2)[1]
    ink_bot = base2 + bb(l2, fs2)[3]
    return dict(fs1=fs1, fs2=fs2, cap2=cap2, asc1=asc1, base1=base1, base2=base2, w1=w1, w2=w2,
                ancho=max(w1, w2), interlinea=(base2 - base1) if l1 else 0.0, ink_top=ink_top, ink_bot=ink_bot,
                ink_top2=base2 + bb(l2, fs2)[1], ink_bot1=(base1 + bb(l1, fs1)[3]) if l1 else None)


def rg_capa(txt, fs, fs_ref, base, nivel="fuerte", font=None):
    """RGBA 1080×1920 con UN renglón (blanco, centrado en x, línea base en `base`) y su sombra negra de `nivel`
    (radios/desplazamientos en fracción de `fs_ref` = la letra del BLOQUE, también para el renglón 1)."""
    import numpy as np
    from PIL import ImageFilter
    F = _rg_f(fs, font)
    b = F.getbbox(txt, anchor="ls")
    M = Image.new("L", (W, H), 0)
    ImageDraw.Draw(M).text(((W - (b[2] - b[0])) / 2 - b[0], base), txt, font=F, fill=255, anchor="ls")
    La = np.asarray(M, np.float32) / 255
    sh = np.zeros((H, W), np.float32)
    for r, dy, g in RG_SOMBRA[nivel]:
        o = M.transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, -dy * fs_ref)).filter(ImageFilter.GaussianBlur(r * fs_ref))
        a = np.clip(np.asarray(o, np.float32) / 255 * g, 0, 1)
        sh = 1 - (1 - sh) * (1 - a * RG_SOMBRA_OPACIDAD)
    ao = La + sh * (1 - La)
    c = np.where(ao > 0, 255 * La / np.maximum(ao, 1e-6), 0)
    return Image.fromarray(np.clip(np.dstack([c, c, c, ao * 255]), 0, 255).astype(np.uint8))


def rg_xf(ly, s, dy, al, c):
    """`ly` escalada `s` sobre el centro `c`, bajada `dy` px, con alfa × `al`."""
    cx, cy = c
    im = ly.convert("RGBa").transform((W, H), Image.AFFINE, (1 / s, 0, cx - cx / s, 0, 1 / s, cy - cy / s - dy),
                                      Image.BICUBIC).convert("RGBA")
    if al < 0.999:
        im.putalpha(im.getchannel("A").point(lambda v: int(v * al)))
    return im


def rg_frames(capa, entrada, n, centro):
    """Capas por cuadro de la ENTRADA (la última = estado quieto, que se repite hasta la salida).
    sube: p = min((k+1)/n, 1), baja `40·(1−eo(p))` px → 0, alfa = p · pop: escala `rg_pop(j, n)` sobre `centro`."""
    if entrada in ("sube", "baja", "derecha", "izquierda"):
        # (22-10 T4) SIN fundido: el renglón se desliza OPACO (alfa 1) desde detrás de un borde invisible (modo «recorte», default) o
        # entero sin recorte (modo «solo»). Recorrido = la altura de su propia tinta (vertical) / el ancho del cuadro (lateral).
        import numpy as np
        A = np.asarray(capa.getchannel("A"))
        filas = np.where((A > 0).any(1))[0]
        y0, y1 = (int(filas[0]), int(filas[-1]) + 1) if len(filas) else (0, H)
        rec = (MODO_ANIM == "recorte")
        out = []
        for k in range(n):
            p = rg_eo(min((k + 1) / n, 1))
            dy = {"sube": (y1 - y0) * (1 - p), "baja": -(y1 - y0) * (1 - p)}.get(entrada, 0)
            dx = {"derecha": W * (1 - p), "izquierda": -W * (1 - p)}.get(entrada, 0)
            f = capa.transform((W, H), Image.AFFINE, (1, 0, -dx, 0, 1, -dy))
            if rec:
                m = Image.new("L", (W, H), 0)
                m.paste(255, (0, max(0, y0), W, min(H, y1)))
                a = Image.composite(f.getchannel("A"), Image.new("L", (W, H), 0), m)
                f.putalpha(a)
            out.append(f)
        return out
    if entrada == "pop":
        return [rg_xf(capa, rg_pop(j, n), 0, 1, centro) for j in range(n)]
    if isinstance(entrada, dict) or entrada in TIPOS_CURVA:
        return rg_frames_curva(capa, entrada, centro)
    return [rg_xf(capa, 1, 0, 1, centro)]


def rg_frames_curva(capa, curva, centro):
    """XCEPTION 17-11 (P1): cuadros de una CURVA MEDIDA (`curva` = nombre o `_EN.curva(...)`) para el estilo renglon. Forma copiada
    de la rama `pop` de `rg_frames` (rg_xf: escala sobre `centro`, dy, alfa) + `_blur_glifo`: N cuadros de entrada (`_EN.por_cuadro`)
    y el último = el quieto. desde_borde: recorrido = de la tinta al borde del cuadro (abajo: H − tope; arriba: −pie).
    Alfa op0 → 1 sólo con ENTRADA_OPACIDAD (T4)."""
    import numpy as np
    c = _EN.curva(curva) if isinstance(curva, str) else curva
    D = 0.0
    if c.get("desde_borde"):
        filas = np.where((np.asarray(capa.getchannel("A")) > 0).any(1))[0]
        y0, y1 = (int(filas[0]), int(filas[-1]) + 1) if len(filas) else (0, H)
        D = (H - y0) if c["desde_borde"] == "abajo" else -y1
    out = []
    for es in _EN.por_cuadro(c):
        f = rg_xf(capa, es["escala"], es["dy"] + D * (1.0 - es["avance"]), es["alfa"] if ENTRADA_OPACIDAD else 1, centro)
        if es["blur_px"] >= 0.05:
            from PIL import ImageFilter
            f = f.convert("RGBa").filter(ImageFilter.GaussianBlur(es["blur_px"])).convert("RGBA")
        out.append(f)
    return out


def main_renglon(a):
    """CLI del estilo `renglon`: `texto` = UN renglón. Cuadro-exacto: entra en el cuadro round(desde·30) y sale (corte) en
    round(hasta·30). La posición NO se decide acá (la calcula textos_renglones.py): `--base-y` = línea base en px."""
    fs = float(a.fs_px if a.fs_px else (a.fs or 0))
    if not fs or a.base_y is None or a.desde is None or a.hasta is None:
        sys.exit("estilo renglon: hacen falta --fs (o --fs-px), --base-y, --desde y --hasta")
    fs_ref = float(a.fs_ref or fs)
    n_in, n_out = round(a.desde * RG_FPS), round(a.hasta * RG_FPS)
    if a.entrada == "tipeo":
        sys.exit("!! ROJO estilo renglon: --entrada tipeo no está en este camino (P12: va por el cartel o por presets_texto)")
    ent = a.entrada if a.entrada in ("pop", "sube", "baja", "derecha", "izquierda") + TIPOS_CURVA else "corte"
    if a.entrada == "fundido":
        print("   ⚠ --entrada fundido ELIMINADO (22-10 T4): entra «sube»")
        ent = "sube"
    n = int(a.entrada_cuadros or (6 if ent == "pop" else 5))
    if ent in TIPOS_CURVA:   # P1: curva medida; --entrada-cuadros N = N cuadros de entrada (si no, los ms de --entrada-ms / medidos)
        ent = _EN.curva(ent, a.entrada_cuadros * 1000.0 / RG_FPS if a.entrada_cuadros else a.entrada_ms)
        n = _EN.cuadros(ent)
    if n_out <= n_in:
        sys.exit(f"estilo renglon: la salida (cuadro {n_out}) no es posterior a la entrada (cuadro {n_in})")
    capa = rg_capa(a.texto, fs, fs_ref, a.base_y, a.sombra)
    cap = -_rg_f(fs).getbbox("H", anchor="ls")[1]
    frames = rg_frames(capa, ent, n, (W / 2, a.base_y - cap / 2))
    ent = ent["tipo"] if isinstance(ent, dict) else ent
    base = Path(a.out_video).with_suffix("") if a.out_video else Path(a.out or "renglon").with_suffix("")
    base.parent.mkdir(parents=True, exist_ok=True)
    for i, f in enumerate(frames):
        f.save(f"{base}_f{i:02d}.png")
    try:   # 21-10: sidecar para el gate `texto_min_vs_sub` (tinta del ascendente «lhk» real de este renglón)
        import json as _j
        Path(f"{base}.json").write_text(_j.dumps(
            {"fs": round(fs, 1), "asc_px": round(-_rg_f(fs).getbbox("lhk", anchor="ls")[1], 1), "estilo": "renglon",
             "texto": a.texto, **({"tipografia_ab": _AB_SC} if _AB_SC else {}),
             **({"fuente_script": Path(FUENTE_SCRIPT).name} if FUENTE_SCRIPT else {})}, ensure_ascii=False), encoding="utf-8")
    except Exception as _ex:
        print(f"   ~ sidecar del renglón no escrito: {_ex}")
    print(f"renglón «{a.texto}» fs {fs:.1f} (sombra {a.sombra} sobre fs-ref {fs_ref:.1f}) base y={a.base_y:.1f} · "
          f"entrada {ent} {len(frames)} cuadros desde el {n_in} ({n_in / RG_FPS:.3f} s) · salida de corte en el {n_out} "
          f"({n_out / RG_FPS:.3f} s) · {len(frames)} png {base.name}_fNN.png")
    if not a.video:
        return 0
    fc = (f"[1:v]format=rgba,setpts=PTS+{n_in}/({RG_FPS}*TB)[c];"
          f"[0:v][c]overlay=0:0:enable='between(t,{(n_in - 0.5) / RG_FPS:.5f},{(n_out - 0.5) / RG_FPS:.5f})'[v]")
    r = subprocess.run(["ffmpeg", "-y", "-i", a.video, "-framerate", str(RG_FPS), "-i", f"{base}_f%02d.png",
                        "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", *venc(18),
                        "-pix_fmt", "yuv420p", "-c:a", "copy", a.out_video or "con_cartel.mp4"],
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-800:])
        return 1
    print(f"OK -> {a.out_video or 'con_cartel.mp4'}")
    return 0


# ═══ 01-11 CAJA DE SELECCIÓN (Leandro 29-10 21:0x: marco fino con manijas, SIN relleno, como Canva, SÓLO en el CARTEL estático
# SIN fondo y en UNA palabra; OK 01-11 19:0x al choque 4 de H67-R3). Geometría y entrada = la MUESTRA `CAJA-SELECCION`
# (scripts/componer/fab_recetas_a.py · `marco_seleccion` de fab_motor.py): pad 18 alrededor de la TINTA real (alfa > 0,4), trazo 4
# hacia adentro, manijas 18×18 blancas con borde 3 del color, centradas en las esquinas; pop de 2 cuadros (op 0,67 escala 1,015 →
# op 1 escala 1,002) y después FIJA. Valores en scripts/comun/decisiones/caja_seleccion.json (los lee también el gate).
CAJA_SEL = {"pad": 18, "grosor": 4, "manija": 18, "manija_radio": 3, "manija_borde": 3, "color": "#1FB5FF",
            "sombra": False, "sombra_alfa": 0.75, "sombra_px": 6}
_EO = lambda x: 1 - (1 - x) ** 3                                                  # ease_out de fab_motor
CAJA_SEL_POP = tuple((min(1.0, k * 2), 1.05 - 0.05 * _EO(k)) for k in (1 / 3, 2 / 3))   # (opacidad, escala) de los cuadros 1 y 2


def _caja_sel_cfg():
    d = dict(CAJA_SEL)
    try:
        import json as _j
        x = _j.loads((Path(__file__).parent / "scripts" / "comun" / "decisiones" / "caja_seleccion.json").read_text(encoding="utf-8"))
        d.update({k: x[k] for k in CAJA_SEL if k in x})
    except Exception:
        pass
    return d


def _norm_pal(s):
    """Palabra comparable: sin asteriscos ni puntuación de borde, sin mayúsculas ni tildes («¿También» = «tambien»)."""
    import unicodedata as _ud
    s = str(s).replace("*", "").strip(".,;:¿?¡!\"«»()…'`“”").casefold()
    return "".join(ch for ch in _ud.normalize("NFD", s) if not _ud.combining(ch))


def medir_palabra(texto, estilo, fs, bajada, max_w, palabra):
    """(01-11) Caja de TINTA REAL de UNA palabra del cartel. Se renderiza el cartel con la letra sola (sin sombra ni nube),
    grabando cada `ImageDraw.text`; la llamada que tiene la palabra se redibuja con el texto HASTA la palabra incluida y con el
    texto ANTERIOR: la resta son los píxeles que pone esa palabra (mismo layout, kerning y anclaje que el cartel). La palabra es
    el TOKEN entero con su puntuación pegada («pasa?»: el marco no cruza el signo). Devuelve dict(token, ink=(x0, y0, x1, y1) en
    px del PNG SIN nube, mascara (bool) de la palabra, letras (RGBA de la letra sola), size). ROJO (sys.exit) si la palabra no
    está o está 2+ veces."""
    import numpy as np
    global SIN_SOMBRA, NUBE
    llamadas, _orig = [], ImageDraw.ImageDraw.text

    def _espia(self, xy, text, *args, **kw):
        llamadas.append((xy, text, args, kw))
        return _orig(self, xy, text, *args, **kw)
    _prev = (SIN_SOMBRA, NUBE)
    SIN_SOMBRA, NUBE = True, False
    ImageDraw.ImageDraw.text = _espia
    try:
        im, _ = render(texto, estilo, fs, bajada, max_w=max_w)
    finally:
        ImageDraw.ImageDraw.text = _orig
        SIN_SOMBRA, NUBE = _prev
    obj = _norm_pal(palabra)
    if not obj:
        sys.exit(f"!! ROJO --caja-seleccion «{palabra}»: no es una palabra")
    hits = []
    for xy, text, args, kw in llamadas:
        toks = str(text).split(" ")
        for j, tk in enumerate(toks):
            if tk and _norm_pal(tk) == obj:
                hits.append((xy, args, kw, " ".join(toks[:j]) + (" " if j else ""), tk))
    reng = " / ".join(ULTIMAS_LINEAS or [texto])
    if not hits:
        sys.exit(f"!! ROJO --caja-seleccion «{palabra}»: no está en el cartel ({reng}) — una palabra tal cual se lee, sin espacios")
    if len(hits) > 1:
        sys.exit(f"!! ROJO --caja-seleccion «{palabra}»: está {len(hits)} veces en el cartel ({reng}) — el marco va en UNA sola "
                 f"palabra (Leandro 29-10 21:1x)")
    xy, args, kw, pre, tk = hits[0]

    def _alfa(s):
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        if s:
            _orig(ImageDraw.Draw(lay), xy, s, *args, **kw)
        return np.asarray(lay.split()[3], np.int16)
    m = (_alfa(pre + tk) - _alfa(pre)) > 102                     # alfa > 0,4 = el umbral de tinta de fab_motor
    if not m.any():
        sys.exit(f"!! ROJO --caja-seleccion «{palabra}»: la palabra no deja tinta medible en el render")
    ys, xs = np.nonzero(m)
    return {"token": tk, "ink": (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1), "mascara": m,
            "letras": im, "size": im.size}


def _caja_pil(w, h, r, color, alfa=1.0, borde=0, borde_color=None, sup=3):
    """Copia PIL de `fab_motor.caja` (caja redondeada antialias por supersample ×3; sin relleno = alfa 0 + borde)."""
    w2, h2 = max(1, int(w)) * sup, max(1, int(h)) * sup
    im = Image.new("RGBA", (w2, h2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if alfa > 0:
        d.rounded_rectangle([0, 0, w2 - 1, h2 - 1], radius=int(r * sup), fill=tuple(color[:3]) + (int(255 * alfa),))
    if borde > 0:
        bc = tuple((borde_color or color)[:3]) + (255,)
        if alfa > 0:
            lay = Image.new("RGBA", (w2, h2), (0, 0, 0, 0))
            ImageDraw.Draw(lay).rounded_rectangle([0, 0, w2 - 1, h2 - 1], radius=int(r * sup), outline=bc, width=int(borde * sup))
            im = Image.alpha_composite(im, lay)
        else:
            d.rounded_rectangle([0, 0, w2 - 1, h2 - 1], radius=int(r * sup), outline=bc, width=int(borde * sup))
    return im.resize((max(1, int(w)), max(1, int(h))), Image.LANCZOS)


def capas_caja_seleccion(ink, cfg, t0, t1, fps, stem):
    """(01-11) Las capas PNG de la caja de selección sobre la tinta `ink` = (x0, y0, x1, y1) en px del CUADRO: 2 cuadros de
    entrada (CAJA_SEL_POP) + la fija hasta `t1`. Cada PNG en un lienzo con origen PAR (el overlay de ffmpeg sobre yuv420 trunca
    x/y a par: así la capa cae en el píxel exacto). → (capas [{png, x, y, enable}], info para el sidecar)."""
    import math
    pad, gro, man = float(cfg["pad"]), float(cfg["grosor"]), float(cfg["manija"])
    col = _color_pal(cfg["color"])[:3]
    x0, y0, x1, y1 = ink
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    esc_max = max([1.0] + [e for _, e in CAJA_SEL_POP])
    wm, hm = (x1 - x0 + 2 * pad) * esc_max, (y1 - y0 + 2 * pad) * esc_max
    spx = int(cfg.get("sombra_px", 6)) if cfg.get("sombra") else 0
    ext = man / 2 + 3 + (spx + 6 if spx else 0)
    ox, oy = int(math.floor(cx - wm / 2 - ext)) & ~1, int(math.floor(cy - hm / 2 - ext)) & ~1
    cw, ch = int(math.ceil(cx + wm / 2 + ext)) - ox, int(math.ceil(cy + hm / 2 + ext)) - oy
    cw, ch = cw + (cw & 1), ch + (ch & 1)
    manija = _caja_pil(man, man, cfg["manija_radio"], (255, 255, 255), alfa=1, borde=cfg["manija_borde"], borde_color=col)
    n0 = math.ceil(float(t0) * fps - 1e-6)
    ta = n0 / fps
    pasos = list(CAJA_SEL_POP) + [(1.0, 1.0)]
    capas, marco_fijo = [], None
    for k, (op, esc) in enumerate(pasos):
        w, h = (x1 - x0 + 2 * pad) * esc, (y1 - y0 + 2 * pad) * esc
        X0, Y0 = cx - w / 2, cy - h / 2
        lz = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        lz.alpha_composite(_caja_pil(w, h, 0, col, alfa=0, borde=gro, borde_color=col), (int(round(X0)) - ox, int(round(Y0)) - oy))
        for hx, hy in ((X0, Y0), (X0 + w, Y0), (X0, Y0 + h), (X0 + w, Y0 + h)):
            lz.alpha_composite(manija, (int(round(hx - man / 2)) - ox, int(round(hy - man / 2)) - oy))
        if spx:     # opcional (APAGADO por default = la muestra): halo negro DEBAJO del trazo y las manijas, `sombra_px` de ancho
            from PIL import ImageFilter
            _m = (lz.split()[3].point(lambda v: 255 if v > 32 else 0).filter(ImageFilter.MaxFilter(2 * spx + 1))
                  .filter(ImageFilter.GaussianBlur(1.5)))
            _sh = Image.new("RGBA", lz.size, (0, 0, 0, 0))
            _sh.putalpha(_m.point(lambda v: int(v * float(cfg.get("sombra_alfa", 0.75)))))
            lz = Image.alpha_composite(_sh, lz)
        if op < 0.999:
            lz.putalpha(lz.split()[3].point(lambda v, o=op: int(round(v * o))))
        png = f"{stem}_{k}.png"
        lz.save(png)
        if k < len(pasos) - 1:
            en = f"gte(t,{ta + (k - 0.5) / fps:.4f})*lt(t,{ta + (k + 0.5) / fps:.4f})"
        else:
            en = f"gte(t,{ta + (k - 0.5) / fps:.4f})" + (f"*lte(t,{float(t1):.4f})" if t1 is not None else "")
            marco_fijo = (X0, Y0, X0 + w, Y0 + h)
        capas.append({"png": png, "x": ox, "y": oy, "enable": en})
    X0, Y0, X1, Y1 = marco_fijo
    info = {"pad": pad, "grosor": gro, "manija": man, "color": "#%02X%02X%02X" % tuple(col), "sombra": bool(cfg.get("sombra")),
            "tinta": [round(v, 1) for v in ink], "marco": [round(v, 1) for v in marco_fijo],
            "exterior": [round(X0 - man / 2, 1), round(Y0 - man / 2, 1), round(X1 + man / 2, 1), round(Y1 + man / 2, 1)],
            "exterior_max": [round(cx - wm / 2 - man / 2, 1), round(cy - hm / 2 - man / 2, 1), round(cx + wm / 2 + man / 2, 1),
                             round(cy + hm / 2 + man / 2, 1)], "desde": round(ta, 4), "hasta": (round(float(t1), 4) if t1 is not None else None),
            "fps": fps, "pngs": [c["png"] for c in capas], "png_xy": [ox, oy], "cuadros_pop": len(CAJA_SEL_POP)}
    return capas, info


def _fps_video(video, default=30.0):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                            "-of", "csv=p=0", str(video)], capture_output=True, text=True, timeout=30,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        n, _, d = r.stdout.strip().partition("/")
        f = float(n) / float(d or 1)
        return f if 1 <= f <= 240 else default
    except Exception:
        return default


_AB_SC = None    # (02-11) letra A/B del texto dinámico en curso → sidecar (también el de `main_renglon`)


def _tipografia_ab(a, palabras=None):
    """⛔⛔ 02-11 (Leandro): TEXTO DINÁMICO (= eventual) BIEN DE ENTRADA — letra A del video / B sólo en 2+ renglones REALES.
    La A sale de `--eventual-a` o de `"eventual_a"` de la pieza dueña del video (`_edicion.json`); sin A = LEGADO (la salida es
    idéntica a la de antes: piezas editadas/entregadas). Con A: `--fuente` / `--fuente-renglon` / `--fuente-palabra` /
    `"font"` de `--palabras-estilo` que no sean la B marcada → IGNORADOS con 1 línea; la B se marca con «_…_» en el texto.
    -> None (legado) | dict(a=entrada, ttf, origen, texto, b, ib, iam, escala_b, avisos, palabras, renglon)."""
    sys.path.insert(0, str(Path(__file__).parent / "scripts" / "comun"))
    import eventual_tipografia as ET
    e, origen = None, None
    if getattr(a, "eventual_a", None):
        e = ET.resolver_a(a.eventual_a)
        if not e:
            sys.exit(f"!! --eventual-a «{a.eventual_a}»: no es de la lista A (fonts/EventualA/: n.º 1-64, archivo o nombre)")
        origen = "--eventual-a"
    else:
        r = ET.a_de_video(a.out_video or a.video or a.out)
        if r:
            e, origen = r[0], f"`eventual_a` de {r[1].name}/{r[2]}"
    if not e:
        print("   ~ texto dinámico SIN letra A asignada (pieza anterior al 02-11 o fuera de una tanda): letra como venía · pieza "
              "nueva → `python scripts/comun/eventual_tipografia.py <T> --asignar --piezas <p>`")
        return None
    av = []
    nom_a = Path(e["archivo"]).name.casefold()
    _por = lambda f: ("DM Serif: nunca" if ET.es_dm_serif(f) else "la B se marca con _…_ en el texto" if ET.es_b(f)
                      else "otra A: UNA A por video" if ET.resolver_a(f) else "fuera de la lista A")
    if a.fuente and Path(str(a.fuente)).name.casefold() != nom_a:
        av.append(f"--fuente {Path(str(a.fuente)).name} IGNORADO ({_por(a.fuente)}) → la A del video")
    a.fuente = None
    ren_b, pal_b, idx_b = [], [], []
    for x in (a.fuente_renglon or []):
        n_, _, resto = x.partition(":")
        if n_.strip().isdigit() and ET.es_b(resto.split(":")[0]):
            ren_b.append(int(n_) - 1)
        else:
            av.append(f"--fuente-renglon {x} IGNORADO ({_por(resto.split(':')[0])}): sólo la B se mezcla con la A")
    for x in (a.fuente_palabra or []):
        w_, _, resto = x.partition(":")
        if w_.strip() and ET.es_b(resto.split(":")[0]):
            pal_b.append(w_.strip())
        else:
            av.append(f"--fuente-palabra {x} IGNORADO ({_por(resto.split(':')[0])}): sólo la B se mezcla con la A")
    a.fuente_renglon, a.fuente_palabra = [], []
    pal = {}
    for k, st in (palabras or {}).items():
        st = dict(st)
        f = st.pop("font", None)
        if f and ET.es_b(f):
            idx_b.append(int(k))
        elif f:
            av.append(f"--palabras-estilo palabra {k} «font» {Path(str(f)).name} IGNORADO ({_por(f)}); color/escala quedan")
        if len(st) > 1:                 # queda algo además de "i"
            pal[int(k)] = st
    renglon = a.estilo == "renglon"
    if renglon:                         # RENGLÓN: cada renglón es un elemento aparte → sólo la A; mayúsculas de su diseño
        tx = a.texto.replace("_", "")
        if tx != a.texto or ren_b or pal_b or idx_b:
            av.append("estilo renglon: sin B (cada renglón es un elemento aparte) → la A del video")
        ab = dict(texto=tx, b=False, ib=[], iam=[], escala_b=None, avisos=[])
    else:
        lineas, av0 = ET.parsear_marcas(a.texto)
        if idx_b:                       # índices de --palabras-estilo = cuenta de palabras del texto tal cual
            k, nuevas = 0, []
            for fila in lineas:
                nf = []
                for w, b in fila:
                    nf.append((w, b or k in idx_b))
                    k += 1
                nuevas.append(nf)
            lineas = nuevas
        if ren_b or pal_b:
            lineas = ET.marcar_b(ET.partir(lineas) if ren_b else lineas, ren_b, pal_b)
        if ET.hay_b(lineas) and (a.fases == "si" or a.fases_texto):
            lineas = ET.sin_b(lineas)
            av0.append("--fases si / --fases-texto: una fase puede quedar en 1 renglón → sin B")
        if ET.hay_b(lineas) and any(_es_emoji(c) for c in a.texto):
            lineas = ET.sin_b(lineas)
            av0.append("texto con emoji: el render por palabra (la B) no corre con emoji → sin B")
        if ET.hay_b(lineas):
            lineas = ET.partir(lineas)
        lineas, av1 = ET.decidir(lineas)
        lineas = ET.mayusculas(lineas)
        if any(b and "*" in w for f in lineas for w, b in f):     # *acento* = MAYÚS (T2): la B va en oración, nunca en MAYÚS
            lineas = [[(w.replace("*", "") if b else w, b) for w, b in f] for f in lineas]
            av1.append("*acento* sobre una palabra B: sacado (la B va en oración; el acento va en la A)")
        ib, iam = ET.indices(lineas)
        ab = dict(texto=ET.texto_de(lineas), b=bool(ib), ib=ib, iam=iam,
                  escala_b=ET.escala_b(e["archivo"]) if ib else None, avisos=av0 + av1)
    for k in ab["ib"]:
        pal[k] = {"i": k, "font": ET.ARCH_B, "escala": ab["escala_b"], **{c: v for c, v in pal.get(k, {}).items() if c != "i"}}
    for k in ab["iam"]:
        pal[k] = {"i": k, "escala": ET.ESC_A_MAYUS_EN_B, **{c: v for c, v in pal.get(k, {}).items() if c != "i"}}
    ab.update(a=e, ttf=str(ET.ruta(e["archivo"])), origen=origen, avisos=av + ab["avisos"], palabras=pal or None,
              renglon=renglon, texto_pedido=a.texto, arch_b=ET.ARCH_B)
    return ab


def _flag_dado(flag, argv=None):
    """28-10: ¿el flag vino EXPLÍCITO en la línea de comandos? (`--fs` no confunde con `--fs-px`/`--fs-min-sub`)."""
    return any(x == flag or x.startswith(flag + "=") for x in (sys.argv[1:] if argv is None else argv))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("texto")
    ap.add_argument("--estilo", choices=list(ESTILOS), default="blanca")
    ap.add_argument("--fs", type=int, default=None,
                    help="tamaño de fuente. Default (07-10) = ESTÁNDAR FIJO: el que da 49 px de ascendente con la fuente "
                         "(texto_estandar.fs_para), texto ≤ 784 px, más renglones si no entra. Pisarlo sólo si Leandro lo pide")
    ap.add_argument("--bajada", help="segunda línea chica, p.ej. «(edición 55+)»")
    # ✅ 04-10 (R68 ad1+ad3: el final de una pieza salió con el CARTEL DE OTRA): el default era `cartel.png` en el
    # CWD, el mismo para todas las piezas → dos `editar.py --desde cartel` en paralelo se pisaban el PNG. Ahora,
    # con `--video`, el PNG va al lado del `--out-video` (`<edit>/final_txt.png`, `final_txt_1.png`…): uno por salida.
    ap.add_argument("--out", default=None,
                    help="PNG del cartel (default: junto al --out-video; sin --video, cartel.png)")
    ap.add_argument("--video"); ap.add_argument("--out-video")
    ap.add_argument("--y", type=int, default=300)
    ap.add_argument("--y-manual", type=int, default=None,
                    help="(11-10, editor de retoques) y elegida A MANO por Leandro: se respeta si NO tapa la cabeza "
                         "(si la tapa, queda la ubicación automática). El choque con el subtítulo se sigue cuidando")
    ap.add_argument("--x-manual", type=int, default=None,
                    help="(11-10, editor de retoques V5) centro X (px de 1080) elegido A MANO por Leandro; default = centrado. "
                         "Se recorta para que el cartel no se salga del cuadro. Sin el flag la salida es idéntica")
    ap.add_argument("--desde", type=float); ap.add_argument("--hasta", type=float)
    ap.add_argument("--banda", choices=("auto", "arriba", "menton"), default="auto",
                    help="dónde sentar el cartel: auto (arriba si entra, si no mentón) · "
                         "arriba · menton (la banda entre el mentón y los subs)")
    ap.add_argument("--tapar-cabeza", action="store_true",
                    help="desactiva SÓLO la guarda de la cabeza (deja el --y aunque pise el pelo). El choque con el "
                         "SUBTÍTULO se sigue cuidando siempre (07-10: antes esto lo desactivaba también)")
    # ⛔ EL CARTEL VA AL 80 % DEL ANCHO (Leandro, 2026-08-30: *«el texto que vaya por encima de la
    # cabeza y mas grande (80 % de width 9:16)»*). Antes el cuerpo se fijaba a ojo (`--fs`) y el
    # ancho salía de lo que midiera el texto: dos carteles con la misma letra quedaban de anchos
    # muy distintos según cuántas palabras tuvieran, y ninguno llenaba el cuadro. Ahora el ancho
    # es el objetivo y **el cuerpo se calcula para llegar a él**.
    ap.add_argument("--ancho-pct", type=float, default=0.0,
                    help="LEGADO: llenar este %% de los 1080 px buscando el cuerpo (default 0 = estándar fijo 07-10; "
                         "sólo si Leandro pide un ancho distinto)")
    # ⛔ Y UN TOPE DE ALTO (2026-08-31). El ancho objetivo hace crecer la letra hasta llenarlo, y
    # con un texto corto eso da una letra enorme: «MAREO, ESTUDIOS NORMALES» llegaba a fs 126 y un
    # cartel de **427 px de alto**, que en la banda del mentón tapaba la maqueta del oído — el
    # prop que argumenta la pieza. El ancho es el objetivo, pero el alto es el límite.
    ap.add_argument("--alto-max", type=int, default=240,
                    help="alto máximo de la caja en px (default 240 ≈ dos líneas)")
    ap.add_argument("--fuente", default=None,
                    help="ruta a un .ttf (p.ej. fonts-tools/gfonts/Almarai/Almarai-Light.ttf); default Poppins Bold. "
                         "En un TEXTO DINÁMICO (eventual) con letra A asignada se IGNORA (02-11): manda la A del video")
    ap.add_argument("--eventual-a", default=None,
                    help="(02-11) letra A del TEXTO DINÁMICO: n.º, archivo o nombre de fonts/EventualA/. Sin el flag la lee de "
                         "`eventual_a` de la pieza (_edicion.json); sin A asignada = letra como venía. B = marcar con _…_ en el texto")
    ap.add_argument("--palabras-estilo", default=None,
                    help="(11-10, editor de retoques V6) JSON SIN espacios: [{\"i\":2,\"color\":\"#E09C24\",\"escala\":1.3,\"font\":\"Anton-Regular.ttf\"}] "
                         "= estilo de la palabra n.º i (0 = la primera del texto, sin asteriscos). Sin el flag la salida es idéntica")
    # (15-10, estilo `renglon`) tamaño/posición/curvas exactas por cuadros; los calcula `scripts/componer/textos_renglones.py`
    ap.add_argument("--fs-min-sub", type=float, default=None,
                    help="(21-10) tinta del subtítulo en px (ascendente a 1080): el cartel nunca baja de esa letra. Sin esto lo lee del "
                         "master.ass junto al --video; 0 = sin piso")
    ap.add_argument("--fases", choices=("auto", "si", "no"), default="auto",
                    help="(21-10) CARTEL EN FASES: auto (default) = se parte en fases de ≤ --reng-fase renglones cuando con la letra ≥ sub pasa de "
                         "ese tope o no entra en el hueco · si = fuerza el plan de fases · no = nunca (un solo cartel, como antes)")
    ap.add_argument("--reng-fase", type=int, default=RENG_FASE, help="(21-10) renglones máximos por fase (default 2; 1 fuerza fases de un renglón)")
    ap.add_argument("--rojas", choices=("auto", "no"), default="auto",
                    help="(21-10) con fases y estilo negra/blanca: las rojas se reparten solas con palabras_rojas.py sobre el texto ENTERO "
                         "(≤1 por renglón, ≤3 en total). `--palabras-estilo` explícito manda. no = ninguna roja automática "
                         "(29-10: también en el cartel de UNA fase; con *marca* en un solo renglón, sin «no» el otro renglón suma "
                         "su roja automática)")
    ap.add_argument("--sin-hueco", action="store_true",
                    help="(21-10) apaga la posición CENTRO-CENTRO del hueco (y=0 → pelo del a-roll): vuelve a la ubicación de antes (--y / guarda de cabeza)")
    ap.add_argument("--lado", choices=("auto", "arriba", "abajo"), default="auto",
                    help="(22-10, Leandro CLAVE) lado de la cabeza donde va el cartel: auto (default) = el de MÁS aire (arriba = y 0 → pelo; abajo = mentón → 1460), "
                         "centrado en ese espacio · arriba/abajo = fuerza. --y-manual / --pelo / --sin-hueco / sin cara = como antes")
    ap.add_argument("--pelo", type=int, default=None, help="(21-10) tope del pelo en px de 1920 a mano (default: lo mide pelo_aroll.py sobre edit/av_nosubs_prebroll.mp4)")
    ap.add_argument("--fases-texto", default=None,
                    help="(21-10) fases EXPLÍCITAS del autor: 'a|b|c' (una fase por tramo; '/' = salto de renglón dentro de la fase). "
                         "Ej.: 'Asentís en la mesa|porque el zumbido/en el oído|no te deja/escuchar.' («_» = espacio, para _edicion.json). Manda sobre el plan automático")
    ap.add_argument("--extender", action="store_true",
                    help="(21-10) con fases: si la ventana --desde/--hasta no alcanza para la lectura mínima de todas, se extiende --hasta hasta lo necesario (sin él sólo avisa)")
    ap.add_argument("--solo-plan", action="store_true",
                    help="(21-10) dry-run: mide el hueco, planea fases/rojas/posición, escribe los PNG y el sidecar (--out) y NO renderiza video")
    ap.add_argument("--fs-px", type=float, default=None, help="(estilo renglon) letra EXACTA en px (float); --fs queda como su redondeo para los gates")
    ap.add_argument("--fs-ref", type=float, default=None, help="(estilo renglon) letra del BLOQUE (fs2): escala de la sombra, también para el renglón 1")
    ap.add_argument("--sombra", choices=("normal", "fuerte", "nube", "nube-suave"), default="fuerte", help="(estilo renglon) nivel de sombra; default fuerte (contraste garantizado). `nube` (17-10): sólo estilo sombra, halo difuso de 4 capas (lienzo agrandado, la letra no se mueve)")
    ap.add_argument("--sombra-ganancia", type=float, default=1.0, help="(23-10, estilo sombra) alfa de la sombra difusa × G: >1 = más negra")
    ap.add_argument("--eventual", action="store_true", help="(23-10) es TEXTO EVENTUAL: prohíbe estilos con borde; sombra → B más negra")
    ap.add_argument("--cartel", action="store_true", help="(23-10) es CARTEL aunque --desde > 0 (no aplica la regla de eventual)")
    ap.add_argument("--base-y", type=float, default=None, help="(estilo renglon) línea base del renglón en px de 1920")
    ap.add_argument("--entrada-cuadros", type=int, default=None, help="(estilo renglon) cuadros de la entrada pop (6) / sube (5), a 30 fps")
    ap.add_argument("--entrada", choices=("corte", "fundido", "sube", "baja", "derecha", "izquierda", "pop") + TIPOS_CURVA + ("tipeo",), default=None,
                    help="(11-10, editor de retoques V9c) cómo ENTRA el cartel: fundido (alfa) · sube (fundido + 56 px desde abajo). "
                         "Sin el flag (o `corte`) = de golpe, el comando de siempre. XCEPTION 17-11 (P1): %s = curvas MEDIDAS de "
                         "scripts/comun/decisiones/entradas.json, el PNG entero (blur de glifo / escala / desde el borde del cuadro); "
                         "opacidad sólo con --entrada-opacidad (T4). XCEPTION 17-11 (P12): tipeo = letra por letra con cursor "
                         "al cps medido (cartel SIN voz; --tipeo-cps)" % " · ".join(TIPOS_CURVA))
    ap.add_argument("--tipeo-cps", type=float, default=None,
                    help="(P12) letras por segundo de --entrada tipeo (sin el flag = la MEDIDA de entradas.json: 15; rango 12-30)")
    ap.add_argument("--entrada-ms", type=int, default=250,
                    help="duración de la entrada en ms (30-1500; default 250; con una curva de P1, sin el flag = la MEDIDA: blur 150 · "
                         "sube_borde 200 · asienta 433 · blur_lento 500 · desliza_blur 567)")
    ap.add_argument("--salida", choices=("corte", "fundido", "baja", "sube", "derecha", "izquierda"), default=None,
                    help="(11-10, editor de retoques V10a) cómo SALE el cartel: fundido (alfa) · baja (fundido + 56 px hacia abajo). "
                         "Sin el flag (o `corte`) = de golpe, el comando de siempre")
    ap.add_argument("--salida-ms", type=int, default=250, help="duración de la salida en ms (30-1500; default 250)")
    # ── 22-10 (T2-T4) ──
    ap.add_argument("--tamano-por-renglon", action=argparse.BooleanOptionalAction, default=True,
                    help="(22-10 T2, default PRENDIDO) tamaño de letra por el renglón MÁS LARGO al 75 %% del ancho (CON FONDO: la caja entera al 75 %%), "
                         "tope 140 px de mayúscula, mínimo por tipografía, ≤3 renglones (MAYÚS ≤15 car. / oración ≤22). Con --fs / --ancho-pct / emoji no actúa. "
                         "--no-tamano-por-renglon = el estándar 07-10 (ascendente 49 px)")
    ap.add_argument("--ancho-pct-renglon", type=float, default=float(ANCHO_PCT_CARTEL), help="con --tamano-por-renglon: %% del ancho del renglón más largo (default 75)")
    ap.add_argument("--cap-max", type=int, default=CAP_MAX_CARTEL, help="con --tamano-por-renglon: tope de altura de mayúscula en px de 1920 (default 140)")
    ap.add_argument("--entrada-modo", choices=("recorte", "solo"), default="recorte",
                    help="(22-10 T4) cómo se abre cada renglón: recorte (DEFAULT) = se desliza desde detrás de un borde invisible, opaco · "
                         "solo = se mueve entero sin recorte. SIEMPRE por renglón con %d ms de desfase; NUNCA fundido de alfa" % STAG_MS)
    ap.add_argument("--entrada-opacidad", action="store_true",
                    help="(25-10, opt-in) la entrada sube tambien el alfa 0->1 (movimiento + opacidad). Hoy solo con --sombra nube (PNG entero, 160 px, ease-out)")
    ap.add_argument("--desfase-ms", type=int, default=STAG_MS, help="(22-10 T4) desfase entre renglón y renglón de la apertura (default 120)")
    ap.add_argument("--split", nargs="?", const=H // 2, type=int, default=None, metavar="Y",
                    help="(22-10 T3) PANTALLA DIVIDIDA: el cartel va al centro de la INTERSECCIÓN de las dos mitades (x=540, y=Y; default %d, el "
                         "corte 50-50) y el sidecar lleva `split: true` + desde/hasta (el sub se oculta mientras está el cartel)" % (H // 2))
    ap.add_argument("--palabra-hook", action="store_true",
                    help="(22-10 T5) estilo HOOK palabra a palabra: imprime el tamaño (PIL) con que la palabra MÁS LARGA ocupa el 55 %% del ancho "
                         "(el resto usa ESE mismo tamaño) y lo aplica como --fs")
    ap.add_argument("--clave", action="append", default=[], metavar="RENGLON:CUANDO[:DIRECCION]",
                    help="(22-10 noche, regla (6) de la apertura por renglón) el renglón RENGLON (1 = el de arriba) lleva la PALABRA CLAVE: "
                         "queda invisible hasta CUANDO y entra con OTRA apertura. CUANDO = segundo del VIDEO (p. ej. 2.35) o la PALABRA "
                         "(se busca en edit/timeline.json, la 1.ª dentro de [--desde, --hasta]). DIRECCION = sube|baja|derecha|izquierda "
                         "(default: una distinta de --entrada). Repetible. Sólo cartel de una fase (texto inicial sin fases)")
    # ── 29-10 (menú de TIPOS de cartel, regla «CARTEL DEL DOC = SIEMPRE»): todos opt-in; sin ellos la salida es idéntica ──
    ap.add_argument("--caja-color", default=None, metavar="COLOR",
                    help="(29-10) color de la CAJA (estilos con fondo) de la PALETA MENTRA: negro (#1A1A1A) · rojo (#E53935) · blanco · "
                         "dorado · verde, o #RRGGBB. Sin el flag = el del estilo (negra 16,16,16 · roja 214,22,30: fuera de paleta)")
    ap.add_argument("--letra-color", default=None, metavar="COLOR",
                    help="(29-10) color de la LETRA (mismos nombres / #RRGGBB). Ej. --estilo blanca --letra-color negro = #1A1A1A")
    ap.add_argument("--acento-color", default=None, metavar="COLOR",
                    help="(29-10) color de las *palabras marcadas* (rojo = #E53935); también habilita el acento en estilos sin acento "
                         "(blanca, roja…): marcar con *asteriscos* (sin marcas: ~20 %% automático, salvo --rojas no)")
    ap.add_argument("--aperturas", default=None, metavar="D1,D2[,D3]",
                    help="(29-10) apertura DISTINTA por renglón y A DESTIEMPO: el renglón i (0 = el de arriba) entra con Di a i × --desfase-ms "
                         "(sube|baja|derecha|izquierda; nunca fundido) y después queda fijo. Vale con --sombra nube (la nube se recalcula "
                         "cuadro a cuadro). Una fase sola. Ej.: --aperturas sube,derecha --desfase-ms 400 --entrada-ms 300")
    ap.add_argument("--fuente-renglon", action="append", default=[], metavar="N:FUENTE.ttf[:ESCALA]",
                    help="(29-10) el renglón N (1 = el de arriba) en OTRA tipografía (archivo bajo fonts/**, p. ej. "
                         "2:InstrumentSerif-Italic.ttf). Repetible. El tamaño se busca midiendo el render REAL (renglón más largo al "
                         "75 %%, tope de mayúscula --cap-max con la fuente base)")
    ap.add_argument("--fuente-palabra", action="append", default=[], metavar="PALABRA:FUENTE.ttf[:ESCALA]",
                    help="(29-10) la palabra clave en OTRA tipografía (todas sus apariciones; p. ej. PITIDO:InstrumentSerif-Italic.ttf:1.1). "
                         "Repetible. Tamaño por el render REAL, como --fuente-renglon")
    ap.add_argument("--fuente-script", default=None, metavar="FUENTE.ttf",
                    help="(XCEPTION 17-11, P13 DINÁMICO-SCRIPT) SÓLO --estilo renglon: el renglón en esta fuente SCRIPT del BANCO "
                         "(fonts/Allura, fonts/PinyonScript; nunca EventualA) aunque el video tenga letra A (el 2.º renglón del "
                         "texto dinámico corrido; lo escribe textos_renglones.py --script). Sin el flag = como siempre")
    # ── 01-11 CAJA DE SELECCIÓN (Leandro 29-10 21:0x; OK 01-11 19:0x): opt-in; sin el flag la salida es idéntica ──
    ap.add_argument("--caja-seleccion", default=None, metavar="PALABRA",
                    help="(01-11) CAJA DE SELECCIÓN estilo Canva (marco fino 4 px con manijas en las esquinas, SIN relleno; la muestra "
                         "CAJA-SELECCION) alrededor de UNA palabra del cartel, medida sobre su tinta REAL + 18 px (con la puntuación "
                         "pegada: «pasa?»). Sólo CARTEL estático SIN fondo, de una fase, no eventual, sin --clave/--aperturas. Entra con "
                         "pop de 2 cuadros y queda fija hasta el final del cartel. Ej. (H67-R3 ad4): \"¿También te pasa?\" --estilo sombra "
                         "--sombra nube … --caja-seleccion pasa. Gate NO declarable: scripts/verificar/caja_seleccion.py (contraste del "
                         "marco, dentro del cuadro, sin tapar la cara, sin cruzar un corte, una por renovada)")
    ap.add_argument("--caja-seleccion-desde", type=float, default=None, metavar="SEG",
                    help="(01-11) segundo del VIDEO en que aparece la caja (default: cuando el cartel queda quieto = --desde + "
                         "--entrada-ms). Para que no cruce un corte: el segundo del corte")
    ap.add_argument("--caja-seleccion-hasta", type=float, default=None, metavar="SEG",
                    help="(01-11) segundo del VIDEO en que se va la caja (default: el --hasta del cartel, o antes de la --salida)")
    ap.add_argument("--caja-seleccion-color", default=None, metavar="COLOR",
                    help="(01-11) color del marco y del borde de las manijas (#RRGGBB o nombre; default cian #1FB5FF de la muestra)")
    ap.add_argument("--caja-seleccion-pad", type=int, default=None, metavar="PX",
                    help="(01-11) aire entre la tinta de la palabra y el marco (default 18 = la muestra). Sólo si el marco pisa otra palabra")
    ap.add_argument("--caja-seleccion-sombra", choices=("no", "si"), default=None,
                    help="(01-11) halo negro difuso (75 %%) DETRÁS del marco y las manijas, para que el cian se lea sobre fondos de "
                         "tono medio (el gate caja_seleccion mide el contraste contra lo que tiene al lado: sin halo, cian sobre "
                         "piel/pared clara da ~1,3:1). Default no (la muestra no lo tiene)")
    ap.add_argument("--radio-pct", type=float, default=None, metavar="PCT",
                    help="(XCEPTION 17-11, P7 · C01/C02) radio de la caja = PCT %% del alto de UN renglón con su caja (15-35; el mismo "
                         "con 1 o 3 renglones). Sin el flag, r = 28 px fijo como siempre. Sólo estilos CON caja")
    a = ap.parse_args()
    if a.fuente_script is not None:     # XCEPTION 17-11 (P13): opt-in; sin el flag nada de esto corre
        if a.estilo != "renglon":
            sys.exit("!! ROJO --fuente-script sólo vale con --estilo renglon (2.º renglón del dinámico-script, textos_renglones.py --script)")
        _fs = Path(a.fuente_script) if Path(a.fuente_script).is_absolute() else Path(__file__).parent / a.fuente_script
        if not _fs.exists():
            _fs = next(iter(FONTS.rglob(Path(a.fuente_script).name)), _fs)
        if not _fs.exists() or "eventuala" in str(_fs).replace("\\", "/").lower():
            sys.exit(f"!! ROJO --fuente-script {a.fuente_script}: tiene que ser una fuente del BANCO fonts/** (no EventualA)")
        FUENTE_SCRIPT = str(_fs)
    if a.sombra == "nube-suave":     # 23-10: opción D = la nube (C) al 72 % de negro
        a.sombra = "nube"
        if a.sombra_ganancia == 1.0:
            a.sombra_ganancia = NUBE_SUAVE_GANANCIA
    MODO_ANIM, STAG_MS, ESTILO_ANIM = a.entrada_modo, a.desfase_ms, a.estilo
    ENTRADA_OPACIDAD = a.entrada_opacidad
    TIPEO_CPS = a.tipeo_cps
    if a.entrada in TIPOS_CURVA and not _flag_dado("--entrada-ms"):
        a.entrada_ms = _EN.curva(a.entrada)["ms"]     # P1: sin --entrada-ms explícito, la duración MEDIDA (no los 250 genéricos)
    if a.clave:
        _ent0 = _norm_anim(a.entrada, "entrada")
        _d0 = float(a.desde or 0.0)
        _tl_words = None
        RENGLON_CLAVE = {}
        for _c in a.clave:
            _p = _c.split(":")
            if len(_p) < 2 or not _p[0].strip().isdigit():
                sys.exit(f"!! --clave «{_c}»: el formato es RENGLON:CUANDO[:DIRECCION] (p. ej. 2:2.35 o 2:pitido:izquierda)")
            _r, _cu = int(_p[0]) - 1, _p[1].strip()
            _dir = _p[2].strip() if len(_p) > 2 and _p[2].strip() else ("izquierda" if _ent0 in ("sube", "baja") else "sube")
            if _dir not in DIRS_ANIM:
                sys.exit(f"!! --clave «{_c}»: dirección «{_dir}» no vale ({' | '.join(DIRS_ANIM)}; nunca fundido)")
            try:
                _t = float(_cu.replace(",", "."))
            except ValueError:
                if _tl_words is None:
                    import json as _jc, unicodedata as _ud
                    _tlp = next((Path(v).parent / "timeline.json" for v in (a.video, a.out_video) if v
                                 and (Path(v).parent / "timeline.json").exists()), None)
                    if not _tlp:
                        sys.exit(f"!! --clave «{_c}»: CUANDO es una palabra y no hay timeline.json junto a --video — pasá el segundo")
                    _tl_words = _jc.loads(_tlp.read_text(encoding="utf-8")).get("words") or []
                    _nrm = lambda s: "".join(ch for ch in _ud.normalize("NFD", s.lower()) if ch.isalnum() and not _ud.combining(ch))
                _hit = next((w for w in _tl_words if _nrm(w.get("text", "")).startswith(_nrm(_cu)) and _nrm(_cu)
                             and w["s"] >= _d0 - 0.05 and (a.hasta is None or w["s"] < a.hasta)), None)
                if not _hit:
                    sys.exit(f"!! ROJO --clave «{_c}»: «{_cu}» no se dice entre {_d0:.2f}s y "
                             f"{'el final' if a.hasta is None else f'{a.hasta:.2f}s'} (timeline.json) — pasá el segundo a mano")
                _t = float(_hit["s"])
                print(f"   --clave: «{_cu}» se dice a {_t:.2f}s (timeline.json)")
            if _t < _d0:
                sys.exit(f"!! ROJO --clave «{_c}»: {_t:.2f}s es antes de que aparezca el cartel (--desde {_d0:.2f})")
            RENGLON_CLAVE[_r] = (_t - _d0, _dir)
    # ── 29-10 (menú de TIPOS de cartel): colores de PALETA, rojas automáticas apagadas, aperturas por renglón ──
    _extra_sc = {}                       # claves EXTRA del sidecar (sólo si se usó un flag nuevo: sin ellos el JSON es idéntico)
    if a.radio_pct is not None:          # XCEPTION 17-11 (P7, C01/C02): radio proporcional al alto de línea
        if not 15 <= a.radio_pct <= 35:
            sys.exit(f"!! --radio-pct {a.radio_pct:g}: va de 15 a 35 (% del alto de un renglón con su caja; refs C01/C02)")
        if ESTILOS[a.estilo][0] is None:
            sys.exit(f"!! --radio-pct con --estilo {a.estilo} (sin caja): no hay esquinas que redondear")
        RADIO_PCT = a.radio_pct
        _extra_sc["radio_pct"] = int(a.radio_pct) if a.radio_pct == int(a.radio_pct) else a.radio_pct
    if a.caja_color or a.letra_color or a.acento_color:
        _caja0, _borde0, _letra0 = ESTILOS[a.estilo]
        _cc_ = _color_paleta(a.caja_color) if a.caja_color else _caja0
        _lc_ = _color_paleta(a.letra_color) if a.letra_color else _letra0
        if (a.caja_color and not _cc_) or (a.letra_color and not _lc_) or (a.acento_color and not _color_paleta(a.acento_color)):
            sys.exit("!! color no entendido: --caja-color / --letra-color / --acento-color = negro · rojo · blanco · dorado · verde o #RRGGBB")
        if a.caja_color and _caja0 is None:
            sys.exit(f"!! --caja-color con --estilo {a.estilo} (sin caja): elegí un estilo con fondo (negra · blanca · roja · verde…)")
        ESTILOS[a.estilo] = (_cc_, _borde0, _lc_)
        if a.acento_color:
            ACENTO[a.estilo] = _color_paleta(a.acento_color)
        _extra_sc["colores"] = {"caja": list(_cc_[:3]) if _cc_ else None, "letra": list(_lc_[:3]),
                                "acento": list(ACENTO[a.estilo][:3]) if a.estilo in ACENTO else None}
        print(f"   COLORES (29-10): caja {_cc_[:3] if _cc_ else '—'} · letra {_lc_[:3]}"
              + (f" · acento {ACENTO[a.estilo][:3]}" if a.estilo in ACENTO else ""))
    if a.rojas == "no":
        SIN_ACENTO_AUTO = True           # 29-10: también en el cartel de UNA fase (antes sólo con fases): ninguna roja automática
    if a.aperturas:
        _dirs = [d.strip() for d in a.aperturas.split(",") if d.strip()]
        _malas = [d for d in _dirs if d not in DIRS_ANIM]
        if _malas or not _dirs:
            sys.exit(f"!! --aperturas «{a.aperturas}»: cada una = {' | '.join(DIRS_ANIM)} (nunca fundido), separadas por coma")
        RENGLON_CLAVE = dict(RENGLON_CLAVE or {})
        for _i, _d in enumerate(_dirs):
            RENGLON_CLAVE.setdefault(_i, (_i * a.desfase_ms / 1000.0, _d))     # --clave explícita manda sobre su renglón
        _extra_sc["aperturas"] = {"direcciones": _dirs, "desfase_ms": a.desfase_ms, "entrada_ms": a.entrada_ms}
        print(f"   APERTURAS (29-10): {' / '.join(f'renglón {i + 1} «{d}» a {i * a.desfase_ms} ms' for i, d in enumerate(_dirs))}")
    if a.sombra == "nube" and a.estilo not in SOMBRA:
        sys.exit("--sombra nube sólo vale con --estilo sombra")
    if a.palabras_estilo:
        import json as _json
        PALABRAS = {int(e["i"]): e for e in _json.loads(a.palabras_estilo) if isinstance(e, dict) and "i" in e} or None
    if a.fuente:
        FUENTE_TTF = a.fuente
    SOMBRA_GANANCIA = a.sombra_ganancia
    # 23-10 (Leandro, REGLA DURA): TEXTO EVENTUAL = SIN BORDE, con sombreado NUBE detrás: C = `--sombra nube` ·
    # D = `--sombra nube-suave` (72 %); uno u otro, se mezclan en el video. El cartel arranca en 0 s → `--desde` > 0 = eventual
    # (o `--eventual`). Estilo sombra sin nube → pasa a C solo.
    eventual = a.eventual or (a.desde is not None and a.desde > 0 and not a.cartel)
    if eventual and a.estilo not in ("sombra", "renglon"):     # renglon = eventual con su propia sombra, sin borde
        sys.exit(f"!! ROJO texto eventual con --estilo {a.estilo}: eventuales SIN borde ni caja, con sombreado NUBE → --estilo sombra "
                 f"--sombra nube (C) o --sombra nube-suave (D) · cartel que no arranca en 0 s → --cartel")
    if eventual and a.estilo == "sombra" and a.sombra != "nube":
        a.sombra = "nube"
        print("   eventual: sombreado NUBE (C) — D = --sombra nube-suave")
    # ⛔⛔ 02-11 (Leandro): TEXTO DINÁMICO BIEN DE ENTRADA — letra A del video · B (Instrument Serif Italic) SÓLO mezclada en
    # 2+ renglones · una sola letra → A en MAYÚS · mayúsculas como el video. Sin A asignada = como venía (lo editado no cambia).
    _AB = _tipografia_ab(a, PALABRAS) if eventual else None
    _AB_B = bool(_AB and _AB["ib"])
    if _AB:
        FUENTE_TTF = _AB["ttf"]
        a.texto = _AB["texto"]
        PALABRAS = _AB["palabras"]
        if _AB_B and a.fases == "auto":
            a.fases = "no"          # la B va con su renglón A al lado: nunca partida en fases
        _ea, _ws = _AB["a"], _AB["texto"].split()
        print(f"   TEXTO DINÁMICO (02-11): A = {_ea['n']:02d} {_ea['nombre']} {_ea['peso']} ({_AB['origen']})"
              + (" · RENGLÓN: sólo la A, mayúsculas de su diseño" if _AB["renglon"] else
                 f" · B en «{' '.join(_ws[i] for i in _AB['ib'])}»" if _AB_B else " · una sola letra → MAYÚS"))
        for _x in _AB["avisos"]:
            print(f"   ⚠ TEXTO DINÁMICO: {_x}")
        _AB_SC = {"a": _ea["archivo"], "a_n": _ea["n"], "a_nombre": _ea["nombre"], "origen": _AB["origen"],
                  "b": _AB["arch_b"] if _AB_B else None, "b_palabras": [_ws[i] for i in _AB["ib"]], "escala_b": _AB["escala_b"],
                  "renglones": None, "avisos": _AB["avisos"], "renglon": _AB["renglon"]}
        _extra_sc["tipografia_ab"] = _AB_SC
        _extra_sc["texto_pedido"] = _AB["texto_pedido"]
    # 01-11: CAJA DE SELECCIÓN — sólo donde la regla la deja (CARTEL estático SIN fondo, UNA palabra); lo demás = ROJO con el motivo
    CAJA_SEL_PEDIDA = None
    if a.caja_seleccion is not None or any(_flag_dado(f) for f in ("--caja-seleccion-desde", "--caja-seleccion-hasta",
                                                                   "--caja-seleccion-color", "--caja-seleccion-pad",
                                                                   "--caja-seleccion-sombra")):
        _por = ("falta la palabra (--caja-seleccion PALABRA)" if not (a.caja_seleccion or "").strip() else
                "falta --video (la caja se mide y se pega en el cuadro)" if not a.video else
                "es TEXTO EVENTUAL (la caja va SÓLO en el cartel estático; el eventual JAMÁS lleva caja ni marco, Leandro 29-10 21:0x)"
                if eventual else
                f"--estilo {a.estilo} tiene FONDO (la caja va sólo en un cartel SIN fondo: sombra · contorno · mayuscula)"
                if ESTILOS[a.estilo][0] is not None else
                "--estilo renglon (cuadro-exacto, otro camino)" if a.estilo == "renglon" else
                "--clave / --aperturas (la caja va sobre el cartel quieto, sin aperturas por renglón)" if RENGLON_CLAVE else
                "el cartel tiene emoji" if any(_es_emoji(c) for c in a.texto) else
                "--fases si / --fases-texto (la caja va en un cartel de UNA fase)" if (a.fases == "si" or a.fases_texto) else None)
        if _por:
            sys.exit(f"!! ROJO --caja-seleccion NO SOPORTADO: {_por}")
        if a.caja_seleccion_color and not _color_pal(a.caja_seleccion_color):
            sys.exit("!! --caja-seleccion-color no entendido (#RRGGBB o amarillo · dorado · blanco · rojo · negro)")
        CAJA_SEL_PEDIDA = a.caja_seleccion.strip()
    if a.estilo == "renglon":
        if RENGLON_CLAVE:
            sys.exit("!! --clave no aplica a --estilo renglon (cuadro-exacto, un solo renglón por capa)")
        if FUENTE_SCRIPT:   # P13: el script del banco gana a la A del video (la A ya quedó en el renglón 1)
            FUENTE_TTF = FUENTE_SCRIPT
            print(f"   DINÁMICO-SCRIPT (P13): renglón en {Path(FUENTE_SCRIPT).name} (banco; la A del video va en el renglón 1)")
        sys.exit(main_renglon(a))
    if a.entrada == "pop" and a.sombra == "nube" and a.estilo == "sombra":
        POP_NUBE = True          # (25-10) POP de la ref: PNG entero (letra+nube) a 94 % un cuadro, luego 100 %
    elif a.entrada == "pop":
        sys.exit("--entrada pop sólo vale con --estilo renglon (cuadro-exacto) o con --estilo sombra --sombra nube")
    if a.out is None:
        a.out = str(Path(a.out_video or "con_cartel.mp4").with_suffix(".png")) if a.video else "cartel.png"
    estandar = a.fs is None and not a.ancho_pct
    if a.fs is None:
        _ttf = FUENTE_TTF or (FONTS / FUENTE_ESTILO[a.estilo] if a.estilo in FUENTE_ESTILO else FONTS / "Poppins" / "Poppins-Bold.ttf")
        a.fs = fs_para(_ttf, W) if not a.ancho_pct else 140
        if estandar:
            print(f"   ESTÁNDAR 07-10: fs {a.fs} (ascendente 49 px) · texto ≤ {ANCHO_STD} px")
    # ⛔⛔ 21-10 (Leandro: «jamás textos menores al tamaño del subtítulo»): PISO = SUB. La letra del cartel = la MAYOR entre la
    # elegida (estándar fs 70 / --fs) y la que iguala la TINTA del subtítulo de la pieza (master.ass junto al video, o
    # `--fs-min-sub PX` a mano; 0 = apagado). Si no entra → más renglones (el wrap ya lo hace), nunca letra menor ni --ancho-pct.
    _ttf_p = FUENTE_TTF or (FONTS / FUENTE_ESTILO[a.estilo] if a.estilo in FUENTE_ESTILO else FONTS / "Poppins" / "Poppins-Bold.ttf")
    sub_px = a.fs_min_sub
    if sub_px is None and a.video:
        for _v in (a.video, a.out_video):
            if _v and (Path(_v).parent / "master.ass").exists():
                sub_px = sub_tinta_px(Path(_v).parent / "master.ass")
                break
    if sub_px and not a.ancho_pct:
        _fs_sub = fs_para_asc(_ttf_p, sub_px, W)
        if _fs_sub > a.fs:
            print(f"   PISO = SUB (21-10): subtítulo {sub_px:.0f} px de tinta → cartel fs {a.fs}->{_fs_sub} "
                  f"({asc_px(_ttf_p, a.fs):.0f}->{asc_px(_ttf_p, _fs_sub):.0f} px)")
            a.fs = _fs_sub
    # ⛔⛔ 22-10 (T2): TAMAÑO POR EL RENGLÓN MÁS LARGO (portado del PLAYGROUND). El renglón más largo al 75 % del ancho (CON FONDO: la caja
    # entera), tope 140 px de mayúscula, nunca bajo el mínimo de la tipografía (si no entra: aviso «reescribir más corto»), ≤3 renglones.
    # Es un cartel ESTÁTICO de un solo encuadre: sin fases automáticas (sólo con --fases si / --fases-texto).
    a.texto = _rojas_mayuscula(a.texto, PALABRAS)       # T2: la palabra en ROJO siempre va en MAYÚSCULA
    ancho_renglon_px = None
    _reng_fijos = False        # 16-11: True = info_cartel ya partió y midió los renglones (entran) → el render no los vuelve a partir
    if a.palabra_hook and estandar:
        from texto_estandar import fs_palabra_hook
        _pals = [w.strip("*.,;:¿?¡!") for w in a.texto.split()]
        a.fs = fs_palabra_hook(_pals, _ttf_p, mayusculas=a.estilo in MAYUSCULAS)
        estandar = False
        print(f"   HOOK palabra a palabra (T5): fs {a.fs} = la palabra más larga («{max(_pals, key=len)}») al 55 % del ancho; todas con ese tamaño")
    elif estandar and a.tamano_por_renglon and not any(_es_emoji(c) for c in a.texto) and a.estilo != "renglon":
        _caja = ESTILOS[a.estilo][0] is not None
        _inf = info_cartel(a.texto, _ttf_p, mayusculas=a.estilo in MAYUSCULAS, con_fondo=_caja,
                           ancho_pct=a.ancho_pct_renglon, cap_max=a.cap_max)
        a.fs = _inf["fs"]       # T2: manda el 75 % (tope 140 px) y el mínimo de la tipografía; el piso = sub de 21-10 ya no fuerza más ancho
        _pre = [" ".join(l.split()) for l in a.texto.split("\n") if l.strip()]
        if "\n" not in a.texto.strip() or _inf["renglones"] != _pre:   # 16-11: los «\n» que no entraban vienen re-partidos (mismas palabras)
            if "\n" in a.texto.strip():
                print(f"   RE-PARTIDO (16-11): «{' / '.join(_pre)}» no entraba → «{' / '.join(_inf['renglones'])}» (mismas palabras)")
            a.texto = "\n".join(_inf["renglones"])
        _reng_fijos = not _inf["aviso"]
        ancho_renglon_px = round(W * a.ancho_pct_renglon / 100)
        print(f"   TAMAÑO POR RENGLÓN (22-10 T2): {len(_inf['renglones'])} renglón(es) {' / '.join(_inf['renglones'])} · fs {a.fs} · mayúscula {_inf['cap']} px · "
              f"{'caja' if _caja else 'texto'} {_inf['pct']} % del ancho (mínimo de la tipografía: fs {_inf['minimo_fs']})")
        if _inf["aviso"]:
            print(f"⚠ REESCRIBIR MÁS CORTO (T2): el texto no entra en ≤3 renglones (MAYÚS ≤15 / oración ≤22 car.) al 75 % con el mínimo de la tipografía. No se achica.")
        if a.fases == "auto" and not a.fases_texto:
            a.fases = "no"
    # 28-10 (H66 cuerpo, #71): `--cap-max` / `--ancho-pct-renglon` sólo actúan con el TAMAÑO POR RENGLÓN; antes se ignoraban EN SILENCIO
    # cuando lo apagaba otro flag (el editor pasaba `--ancho-pct 91 --cap-max 140` y el tope no existía).
    _ign = [f for f in ("--cap-max", "--ancho-pct-renglon") if _flag_dado(f)] if ancho_renglon_px is None else []
    if _ign:
        _por = ("--fs" if _flag_dado("--fs") else "--ancho-pct (LEGADO)" if a.ancho_pct else "--palabra-hook" if a.palabra_hook
                else "--no-tamano-por-renglon" if not a.tamano_por_renglon else "un emoji en el texto")
        print(f"⚠ {' / '.join(_ign)} IGNORADO: sólo actúa con el TAMAÑO POR RENGLÓN (default), y acá lo apaga {_por}. "
              f"Cartel estándar = sin --fs ni --ancho-pct.")
    # ── 29-10 (menú de TIPOS, i/j): otra tipografía en un RENGLÓN o en la PALABRA CLAVE → PALABRAS + tamaño por el render real ──
    _mixto = False
    if a.fuente_renglon or a.fuente_palabra or _AB_B:      # 02-11: A + B del texto dinámico = el mismo camino (render real)
        def _fte_esc(resto, flag):
            _f, _e = resto, None
            if ":" in resto:
                _pre, _ult = resto.rsplit(":", 1)
                try:
                    _e = float(_ult.replace(",", "."))
                    _f = _pre
                except ValueError:
                    pass
            if not next(iter(FONTS.rglob(Path(_f).name)), None):
                sys.exit(f"!! {flag}: no encuentro «{Path(_f).name}» bajo fonts/ (nombre del .ttf, p. ej. InstrumentSerif-Italic.ttf)")
            return Path(_f).name, _e
        _por_r, _por_p = {}, {}
        for _x in a.fuente_renglon:
            _n, _, _resto = _x.partition(":")
            if not _n.strip().isdigit() or not _resto:
                sys.exit(f"!! --fuente-renglon «{_x}»: el formato es N:FUENTE.ttf[:ESCALA] (N = 1 el renglón de arriba)")
            _por_r[int(_n) - 1] = _fte_esc(_resto, "--fuente-renglon")
        for _x in a.fuente_palabra:
            _w, _, _resto = _x.partition(":")
            if not _w.strip() or not _resto:
                sys.exit(f"!! --fuente-palabra «{_x}»: el formato es PALABRA:FUENTE.ttf[:ESCALA]")
            _por_p[_w.strip().replace("*", "").strip(".,;:¿?¡!\"«»()…").casefold()] = _fte_esc(_resto, "--fuente-palabra")
        if "\n" not in a.texto.strip() and _por_r:
            from texto_estandar import partir_renglones as _partir
            _lns0, _ = _partir(a.texto, a.estilo in MAYUSCULAS)
            a.texto = "\n".join(_lns0)
        _nreng = len([l for l in a.texto.split("\n") if l.strip()])
        _fuera = [r + 1 for r in _por_r if r >= _nreng]
        if _fuera:
            sys.exit(f"!! --fuente-renglon: el cartel tiene {_nreng} renglón(es) ({' / '.join(a.texto.split(chr(10)))}) y se pidió el {_fuera}")
        _norm_w = {w.replace("*", "").strip(".,;:¿?¡!\"«»()…").casefold() for w in a.texto.split()}
        _sin = [p for p in _por_p if p not in _norm_w]
        if _sin:
            sys.exit(f"!! --fuente-palabra: «{', '.join(_sin)}» no está en el texto del cartel")
        _nuevas = _palabras_por_fuente(a.texto, _por_r, _por_p) if (_por_r or _por_p) else {}   # 02-11: la B ya está en PALABRAS
        PALABRAS = dict(PALABRAS or {})
        for _k, _e in _nuevas.items():                      # `--palabras-estilo` explícito manda en lo que define
            PALABRAS[_k] = {**_e, **PALABRAS.get(_k, {})}
        _mixto = True
        INTERL_PAL = 0.22          # el interlineado del cartel normal (sin esto, sombra salía a 0,42 = el doble de aire, medido 29-10)
        _extra_sc["fuentes_mixtas"] = {"base": Path(str(_ttf_p)).name, "interlinea_fs": INTERL_PAL,
                                       "por_renglon": {str(r + 1): list(v) for r, v in _por_r.items()},
                                       "por_palabra": {p: list(v) for p, v in _por_p.items()}}
        if ancho_renglon_px:                                # tamaño por renglón activo → el fs se mide con el render real
            _con_caja = ESTILOS[a.estilo][0] is not None
            _fs0 = a.fs
            a.fs, _wreal = fs_mixto(a.texto, a.estilo, ancho_renglon_px, a.cap_max, _ttf_p)
            _mn = None
            try:
                from texto_estandar import fs_minimo_tipografia as _fsmin
                _mn = _fsmin(_ttf_p)
            except Exception:
                pass
            print(f"   FUENTES MIXTAS (29-10): fs {_fs0}->{a.fs} medido con el render REAL · renglón más largo {_wreal} px "
                  f"({100 * _wreal / W:.1f} % del ancho; {'caja' if _con_caja else 'tinta'})")
            if _mn and a.fs < _mn:
                print(f"⚠ REESCRIBIR MÁS CORTO (29-10): con las fuentes mixtas el fs ({a.fs}) queda bajo el mínimo de la tipografía ({_mn})")
            _extra_sc["fuentes_mixtas"]["ancho_real_px"] = _wreal
    elif PALABRAS and any((e.get("font") or abs(float(e.get("escala") or 1) - 1) > 1e-6) for e in PALABRAS.values()) and ancho_renglon_px:
        print("   ~ --palabras-estilo con fuente/escala: el 75 % se midió con la fuente BASE (el renglón real puede pasarse o quedar corto). "
              "Para medir el render real: --fuente-palabra / --fuente-renglon (29-10)")
    fs, y = a.fs, a.y
    if CAJA_SEL_PEDIDA:      # 01-11: AIRE de la caja de selección (la palabra se separa de sus vecinas, como en la muestra)
        _csc = _caja_sel_cfg()
        if a.caja_seleccion_pad is not None:
            _csc["pad"] = int(a.caja_seleccion_pad)
        if a.caja_seleccion_sombra is not None:
            _csc["sombra"] = a.caja_seleccion_sombra == "si"
        _hueco_sel = (float(_csc["pad"]) + float(_csc["manija"]) / 2 + 2
                      + ((float(_csc["sombra_px"]) + 2) if _csc.get("sombra") else 0))   # el halo tampoco toca a la vecina
        _lins = [" ".join(w for w, _ in _marcar(p_, a.estilo)) for p_ in a.texto.split("\n")]
        _lins = [l_.upper() if a.estilo in MAYUSCULAS else l_ for l_ in _lins if l_.strip()]
        _w_l = lambda _f: max(_largo(_f, None, l_) - _f.getbbox(l_)[0] for l_ in _lins)
        _wobj = _w_l(_fuente(fs, estilo=a.estilo))                  # el renglón más largo SIN el aire (lo que midió el 75 %)
        CAJA_SEL_ESP = None if PALABRAS else (_norm_pal(CAJA_SEL_PEDIDA), _hueco_sel)
        _fs_sel = fs
        if ancho_renglon_px and not _mixto and not PALABRAS:       # el 75 % se conserva: con el aire, la letra baja lo justo
            while _fs_sel > 24 and _w_l(_fuente(_fs_sel, estilo=a.estilo)) > _wobj + 0.5:
                _fs_sel -= 1
        elif PALABRAS:
            print("   ~ caja de selección con --palabras-estilo: el aire a las vecinas no se abre en ese camino (si el marco pisa una letra: ROJO)")
        if _fs_sel != fs:
            print(f"   CAJA DE SELECCIÓN (01-11): aire de {_hueco_sel:.0f} px de tinta a cada vecina de «{CAJA_SEL_PEDIDA}» → fs {fs}->{_fs_sel} "
                  f"para que el renglón siga al mismo ancho ({_wobj:.0f} px)")
            _extra_sc["caja_seleccion_fs"] = {"sin_caja": fs, "con_caja": _fs_sel, "hueco_tinta_px": _hueco_sel}
            fs = a.fs = _fs_sel
    if a.video:
        _sr = subs_reales(a.video, a.out_video, a.desde, a.hasta, a.estilo)
        if _sr:
            SUBS_TOP, SUBS_BOT = _sr
            print(f"   subtítulo real (master.ass): y {SUBS_TOP}-{SUBS_BOT} (antes fijo 1180)")
        elif a.y_manual is not None and (Path(a.video).parent / "master.ass").exists():
            # 20-10 (H59 ad1): hay master.ass pero el sub NO está en la mitad de abajo (sub arriba de la cabeza / en el b-roll):
            # el 1180 fijo empujaba el cartel --y-manual hacia arriba, sobre las caras. Sin banda abajo → no se empuja.
            SUBS_TOP = H
            print("   subtítulo real: no está en la mitad de abajo → el cartel --y-manual no se empuja")
    # ✅ 04-10: el ancho del wrap FINAL = el ancho objetivo (`--ancho-pct`). Antes el fs se buscaba envolviendo a
    # `objetivo` pero el render final (y la guarda de cabeza) envolvía a ANCHO_MAX (80 %): `--ancho-pct 90` no daba
    # 90 % y podía partir en más renglones que los medidos (más alto que `--alto-max`). Con 80 (default) es idéntico.
    max_w_final = round(W * a.ancho_pct / 100) if a.ancho_pct else ANCHO_STD + 2 * round(fs * 0.55)
    if ancho_renglon_px:       # 22-10 T2: sin fondo el 75 % es de la TINTA (el padding transparente va afuera); CON FONDO la caja entera = 75 %
        max_w_final = ancho_renglon_px + (0 if ESTILOS[a.estilo][0] is not None else 2 * round(fs * 0.55)) + 6
    if _mixto:                 # 29-10: los renglones ya vienen partidos y medidos con el render real → el wrap NO los vuelve a partir
        _sw_m = round(fs * CONTORNO[a.estilo][1]) if a.estilo in CONTORNO else 0
        max_w_final = max(max_w_final, round(_avance_mixto(a.texto, a.estilo, fs)) + 2 * round(fs * 0.55) + 2 * _sw_m + 4)
    elif ancho_renglon_px and _reng_fijos:   # 16-11 (test_cartel_reflow_caja): IDEM con los renglones de info_cartel; el trazo del
        _sw_r = round(fs * CONTORNO[a.estilo][1]) if a.estilo in CONTORNO else 0   # CONTORNO no estaba en la cuenta → partía 4 (H71-LEAN ad1)
        max_w_final = max(max_w_final, round(_avance_mixto(a.texto, a.estilo, fs)) + 2 * round(fs * 0.55) + 2 * _sw_r + 4)

    # el cuerpo se BUSCA para que la caja mida el ancho pedido (no al revés). Se prueba de a 2 px
    # y se toma el mayor que no se pase; el wrap por palabra ya está adentro de `render`.
    if a.ancho_pct:
        objetivo = round(W * a.ancho_pct / 100)
        mejor = None
        for _fs in range(28, 201, 2):
            _im, _ = render(a.texto, a.estilo, _fs, a.bajada, max_w=objetivo, out=None)
            if _im.width <= objetivo and _im.height <= a.alto_max:
                mejor = _fs
            else:
                break
        if mejor:
            if _flag_dado("--fs") and mejor != a.fs:     # 28-10 (H66 cuerpo, #71): antes se ignoraba EN SILENCIO
                print(f"⚠ --fs {a.fs} IGNORADO: con --ancho-pct (LEGADO) el cuerpo se BUSCA para llenar el ancho (fs {mejor}). "
                      f"Letra fija = sin --ancho-pct · cartel estándar = sin --fs ni --ancho-pct (tamaño por renglón).")
            fs = mejor
            print(f"   ancho objetivo {objetivo} px ({a.ancho_pct:.0f} %) -> cuerpo fs {fs}")

    # ⛔ EL CARTEL NO TAPA LA CABEZA (Leandro, 2026-08-20: *«LOS TEXTOS NO DEBEN TAPAR LA CABEZA
    # DE LA PERSONA»* · *«NO IMPORTA EL SAFE ZONE EN ESTE CASO»*). Un `--y` fijo funciona con un
    # plano medio y apoya sobre el pelo en los cerrados: en la tanda FRÍO tapó 3 de 5 piezas.
    # Se MIDE la cabeza y el cartel se sienta arriba de ella; si a ese cuerpo no entra, **se
    # achica la letra** hasta que entre —antes que bajarlo sobre la cara—, y puede subir por
    # encima del safe zone, que acá no manda. Misma regla que la tarjeta de comentario
    # ([[overlay-cara-se-detecta]]), que este script no tenía.
    # ⛔⛔ 21-10 (Leandro, SIEMPRE): POSICIÓN = CENTRO-CENTRO del HUECO entre y=0 y el PELO de quien habla, medido en el A-ROLL
    # (edit/av_nosubs_prebroll.mp4: sin b-roll ni split, que confunden). Reemplaza la guarda de cabeza de antes; `--sin-hueco` la vuelve.
    hueco = None
    if a.video and not a.sin_hueco and a.banda != "menton" and a.split is None:
        if a.pelo is not None:
            hueco = {"pelo": int(a.pelo), "fuente": "--pelo", "n": 0}
        else:
            try:
                sys.path.insert(0, str(Path(__file__).parent / "scripts" / "verificar"))
                import pelo_aroll as _PA
                if _PA.fuente_aroll(Path(a.video).parent) is None:
                    raise FileNotFoundError("falta edit/av_nosubs_prebroll.mp4 o video_concat.mp4")
                # 03-11 (F1): la cabeza que SE VE con la MISMA geometría que los controles (scripts/comun/zonas.py): PIP/croma con
                # matte -> YuNet sobre el frente × alfa; PIP sin matte -> a-roll en coords de salida; a-roll entero -> pelo_aroll
                sys.path.insert(0, str(Path(__file__).parent / "scripts" / "comun"))
                import zonas as _Z
                import json as _jz
                _ed = Path(a.video).parent
                try:
                    _cj = _jz.loads((_ed / "compose.json").read_text(encoding="utf-8")) if (_ed / "compose.json").exists() else {}
                except Exception:
                    _cj = {}
                _t0z, _t1z = a.desde or 0.0, (a.hasta if a.hasta is not None else 3.0)
                _gv = _Z.cabeza_visible(_ed, _cj, {}, _t0z, _t1z, con_split=False)
                if _gv and "sin_datos" in _gv:
                    raise FileNotFoundError(_gv["sin_datos"])
                if _gv and "pelo" in _gv:
                    hueco = {"pelo": _gv["pelo"], "fuente": f"cabeza visible ({_gv['etq']}, zonas)", "n": 1, "menton_vis": _gv["menton"],
                             "cuello_vis": _gv.get("cuello")}
                elif _gv and "noap" in _gv:
                    print(f"   ~ zonas: {_gv['noap']} → pelo del a-roll")
                    hueco = _PA.pelo_tramo(_ed, _t0z, _t1z)
                else:
                    hueco = _PA.pelo_tramo(_ed, _t0z, _t1z)
            except Exception as _ex:
                # 21-10 (imprevisto H36 ad3): sin cv2 (python por defecto) caía EN SILENCIO a la ubicación vieja -> ahora error claro
                sys.exit(f"ERROR: no pude medir el pelo del a-roll ({type(_ex).__name__}: {_ex}). Corre con .venv-voz/Scripts/python.exe "
                         f"(tiene cv2), o pasa --pelo Y (px de 1920) o --sin-hueco.")
        if hueco:
            print(f"   HUECO (21-10): pelo del a-roll en y={hueco['pelo']} ({hueco['fuente']}, {hueco['n']} muestras) → cartel centro-centro")
            # ⛔⛔ 22-10 (Leandro, CLAVE): el cartel va del LADO DE LA CABEZA CON MÁS AIRE (arriba: 0 → pelo · abajo: mentón → 1460)
            hueco["z0"], hueco["z1"], hueco["lado"] = 0, hueco["pelo"], "arriba"
            hueco["menton"] = None
            if Y_MANUAL_CEDE_AL_CENTRO and a.y_manual is not None and a.pelo is None:
                # 03-11 (F1, «la regla vive en la herramienta»): con el espacio MEDIDO el cartel va centro-centro (lo mide
                # cartel_centro_hueco, NO declarable); una altura a mano lo sacaba del centro y el control daba rojo.
                print(f"   ~ --y-manual {a.y_manual} IGNORADO: hay espacio medido → el cartel va centro-centro del lado elegido (zonas)")
                a.y_manual = None
            if a.y_manual is None and a.pelo is None:       # 22-10 T3: el mentón se mide siempre (fallback «otro lado» si el elegido no entra)
                _m = None
                try:
                    import cartel_centro_hueco as _CC
                    _t0, _t1 = a.desde or 0.0, (a.hasta if a.hasta is not None else 3.0)
                    _m = hueco.get("menton_vis") if hueco.get("menton_vis") is not None else _CC.menton_tramo(Path(a.video).parent, _t0, _t1)
                    _mc = _CC.menton_comun(Path(a.video).parent)
                    if _m is not None and _mc is not None:
                        _m = max(_m, _mc)
                except Exception as _ex:
                    print(f"   ~ lado: no pude medir el mentón ({type(_ex).__name__}: {_ex}) → arriba como antes")
                if _m is not None:
                    hueco["menton"] = int(_m)
                    _aa, _ab = hueco["pelo"], H - _m          # 22-10 T1: el borde de abajo es 1920 (no 1460)
                    print(f"   LADO (22-10): aire ARRIBA {_aa} px (0 → pelo) · ABAJO {_ab} px (mentón {_m} → {H})")
                    if _Z.lado_cartel(hueco["pelo"], _m, a.lado) == "abajo":   # 03-11 (F1): zonas.lado_cartel = el umbral del gate cartel_lado_aire
                        hueco["z0"], hueco["z1"], hueco["lado"] = int(_m), H, "abajo"
                        print(f"   → cartel ABAJO de la cabeza (el lado con más aire), centrado en y {_m}-{H}")
        else:
            print("   ~ hueco: sin pelo medible en el a-roll → ubicación de antes (--y / guarda de cabeza)")
    cab = None
    if a.video and not a.tapar_cabeza and not hueco:
        cab = banda_cabeza(a.video, a.desde or 0.0, a.hasta if a.hasta is not None else 3.0)
        if cab:
            pelo, menton = cab
            alto_de = lambda f: render(a.texto, a.estilo, f, a.bajada, max_w=max_w_final)[0].size[1]
            # ⚠ la escala arranca en el fs que da el ANCHO PEDIDO, no en `--fs`: si arranca en 140
            # la guarda baja desde ahí y el ancho objetivo queda ignorado (el cartel salía a 760
            # px con 864 pedidos).
            # estándar (07-10): nunca letra más chica → una sola opción de cuerpo
            escala = [fs] if not a.ancho_pct else list(range(fs, FS_MIN - 1, -4))
            arriba = [] if a.banda == 'menton' else escala   # 'menton' saltea la banda de arriba

            # 1º ARRIBA DE LA CABEZA, dentro del safe zone. Se achica la letra hasta que entre
            #    (Leandro, 2026-08-20: *«sí importa el safezone, entonces achicá el tamaño»*).
            # ⛔ EL ANCHO PEDIDO MANDA SOBRE EL SAFE ZONE SUPERIOR (Leandro, 2026-08-30: el
            # cartel va «por encima de la cabeza y más grande, 80 % del ancho»). Sobre una cabeza
            # que arranca en y≈400 el safe zone deja 149 px de alto, y un cartel de 864 px de
            # ancho no entra ahí: achicarlo hasta que entre devuelve un cartel del 70 %, que es
            # justo lo que se pidió cambiar. Se permite subir hasta PISO_ARRIBA — sigue lejos del
            # borde y del header de Reels—, y sólo si ni así entra se achica la letra.
            for cand in arriba:
                if pelo - MARGEN_CABEZA - alto_de(cand) >= PISO_ARRIBA:
                    fs, y = cand, pelo - MARGEN_CABEZA - alto_de(cand)
                    print(f"   pelo en y={pelo} · fs {a.fs}->{fs} · cartel en y={y} "
                          f"(arriba de la cabeza, dentro del safe zone)")
                    break
            else:
                # 2º Si la cabeza arranca ARRIBA del safe zone, ningún cuerpo de letra alcanza:
                #    entre y=230 y el pelo no hay lugar físico. Va a la banda mentón↔subtítulos,
                #    que sigue sin tapar la cabeza y sigue dentro del safe zone.
                for cand in escala:
                    if menton + MARGEN_CABEZA + alto_de(cand) <= SUBS_TOP:
                        # ⛔ 2026-08-21 (Leandro): el cartel va **en el MEDIO de la banda**, no
                        # pegado al mentón. Pegado deja todo el aire de un lado y el cartel se lee
                        # como si colgara de la barbilla; centrado reparte el aire y queda claro
                        # que es una capa aparte, ni de la cara ni de los subtítulos.
                        libre = SUBS_TOP - menton - alto_de(cand)
                        y = int(menton + max(MARGEN_CABEZA, libre / 2))
                        fs, y = cand, max(y, SAFE_Y[0])
                        if a.banda == "menton":
                            print(f"   banda mentón · cartel CENTRADO en y={y} con fs {fs} "
                                  f"(mentón {menton} · subs {SUBS_TOP} · aire {libre // 2} px "
                                  f"de cada lado)")
                        else:
                            print(f"⚠ el pelo arranca en y={pelo}, por ENCIMA del borde del "
                                  f"cuadro ({SAFE_Y[0]}): entre el borde y la cabeza no entra "
                                  f"un cartel de ningún cuerpo. Va a la banda mentón↔subs, en "
                                  f"y={y} con fs {fs}.")
                        break
                else:
                    fs, y = (FS_MIN if a.ancho_pct else fs), max(menton + MARGEN_CABEZA, SAFE_Y[0])
                    print(f"⚠ no entra en ninguna banda a fs {fs} (estándar: no se achica): hace falta menos texto.")
        else:
            print("   ~ no encontré cabeza en el tramo: dejo el --y pedido y hay que mirarlo")

    # (11-10) `--y-manual`: la altura que Leandro arrastró en el editor de retoques manda SI no tapa la cabeza
    if a.y_manual is not None:
        _h = render(a.texto, a.estilo, fs, a.bajada, max_w=max_w_final)[0].size[1]
        _ym = int(a.y_manual)
        if cab and _ym < cab[1] + MARGEN_CABEZA and _ym + _h > cab[0] - MARGEN_CABEZA:
            print(f"   ~ --y-manual {_ym} taparía la cabeza (pelo {cab[0]} · mentón {cab[1]}): queda la ubicación automática y={y}")
        else:
            print(f"   --y-manual: cartel en y={_ym} (elegido en el editor; no tapa la cabeza)")
            y = _ym

    # ═══ 21-10 CARTEL EN FASES ═══
    pelo_h = (hueco["z1"] - hueco["z0"]) if hueco else None     # alto del ESPACIO elegido (22-10: arriba 0→pelo · abajo mentón→1460)
    z0_h = hueco["z0"] if hueco else 0
    _im0, _ = render(a.texto, a.estilo, fs, a.bajada, max_w=max_w_final)
    nreng0, alto0 = ULTIMOS_RENGLONES, _im0.size[1]
    no_cabe0 = pelo_h is not None and alto0 + 2 * AIRE_MIN > pelo_h
    if a.fases != "no" and not a.bajada and (a.fases_texto or a.fases == "si" or nreng0 > a.reng_fase or no_cabe0):
        if a.fases_texto:
            _tx = a.fases_texto.replace("_", " ")      # «_» = espacio (cartel_opts de _edicion.json se parte por espacios)
            _tx = _tx.upper() if a.estilo in MAYUSCULAS else _tx
            fl = [[ln.strip() for ln in fz.split("/") if ln.strip()] for fz in _tx.split("|") if fz.strip()]
            for _k, _fz in enumerate(fl):      # plan = render: la fase explícita se parte con la misma medida de ancho
                fl[_k], _cb = partir_al_ancho(_fz, a.estilo, fs, max_w_final)
                for _o, _p in _cb:
                    print(f"   ⚠ fase {_k + 1} explícita «{_o}» NO entra en 1 renglón al ancho útil: partida como el render en {' / '.join(_p)}")
            print(f"   --fases-texto: {len(fl)} fases explícitas del autor")
        else:
            fl = planear_fases(a.texto, a.estilo, fs, max_w_final, max(1, a.reng_fase))
        if len(fl) == 1 and a.fases != "si" and not a.fases_texto:
            if nreng0 > a.reng_fase:       # los saltos del autor daban de más: el mismo texto re-acomodado entra en un solo bloque
                a.texto = "\n".join(fl[0])
                print(f"   FASES (21-10): {nreng0} renglones → re-acomodado en {len(fl[0])} (una sola fase)")
        else:
            if CAJA_SEL_PEDIDA:
                sys.exit(f"!! ROJO --caja-seleccion NO SOPORTADO: el cartel sale en {len(fl)} FASES (la caja va en un cartel de UNA fase): "
                         f"reescribir más corto o --fases no")
            todas = [ln for fz in fl for ln in fz]
            rengl_pal, k_ = [], 0
            for ln in todas:
                rengl_pal += [k_] * len(ln.split()); k_ += 1
            texto_flat = " ".join(todas)
            rojas_aplicadas, sugeridas = {}, []
            try:
                sys.path.insert(0, str(Path(__file__).parent / "scripts" / "guion"))
                import palabras_rojas as _PR
                _el, _limp = _PR.elegir(texto_flat, None, 3, rengl=rengl_pal)
                sugeridas = [{"i": i, "palabra": _limp[i]} for i in _el]
            except Exception as _ex:
                print(f"   ~ palabras_rojas no corrió: {_ex}")
                _el = []
            if PALABRAS:
                rojas_aplicadas = dict(PALABRAS)
            elif a.estilo in ESTILOS_ROJAS and a.rojas == "auto":
                rojas_aplicadas = {i: {"color": ROJO_FASE} for i in _el}
            _PAL0 = PALABRAS
            SIN_ACENTO_AUTO = True
            stem = Path(a.out).with_suffix("")
            fases_info, off = [], 0
            for idx, fz in enumerate(fl):
                texto_f = "\n".join(fz)
                nw = len(texto_f.split())
                PALABRAS = {i - off: v for i, v in rojas_aplicadas.items() if off <= i < off + nw} or None
                texto_f = _rojas_mayuscula(texto_f, PALABRAS)     # T2: la roja va en MAYÚSCULA
                png = a.out if idx == 0 else f"{stem}_f{idx}.png"
                imf, _ = render(texto_f, a.estilo, fs, None, max_w=max_w_final, out=png)
                real = list(ULTIMAS_LINEAS or fz)
                desf = ULTIMOS_RENGLONES != len(fz)
                if desf:
                    print(f"⚠ ROJO fase {idx + 1}: el render dio {ULTIMOS_RENGLONES} renglones ({' / '.join(real)}) y el plan {len(fz)} ({' / '.join(fz)}) "
                          f"(medida de wrap distinta). El sidecar guarda lo RENDERIZADO y los gates cartel_max_renglones/cartel_centro_hueco dan ROJO: "
                          f"reescribir la fase con los renglones que entran")
                palabras_f = texto_f.split()
                fases_info.append({"texto": " ".join(fz), "renglones": real, "renglones_plan": list(fz), "desfasaje": bool(desf),
                                   "n_renglones": ULTIMOS_RENGLONES,
                                   "rojas": [palabras_f[i - off].strip(".,;:¿?¡!\"«»()…") for i in sorted(rojas_aplicadas) if off <= i < off + nw],
                                   "png": png, "alto": imf.size[1], "ancho": imf.size[0],
                                   "tinta_top": tinta(imf)[0], "tinta_bot": tinta(imf)[1], "lectura_min_s": round(_lectura_fase(texto_f), 2),
                                   # 22-10 noche: fila del PNG = centro de MAYÚSCULA / del interlineado (lo que miden cartel_centro_hueco y lado_aire)
                                   "centro_cap": round(centro_cap(imf, fs, a.estilo, ULTIMOS_RENGLONES), 1)})
                off += nw
            PALABRAS, SIN_ACENTO_AUTO = _PAL0, False
            # posición: MISMO CENTRO para todas las fases (centro-centro del hueco); NO ENTRA = arriba con el aire mínimo
            alto_max = max(f_["tinta_bot"] - f_["tinta_top"] for f_ in fases_info)    # 22-10: alto de TINTA, no de caja
            no_entra = False
            if a.y_manual is not None:
                for f_ in fases_info: f_["y"] = int(a.y_manual)
                print(f"   --y-manual: fases con el tope en y={int(a.y_manual)}")
            elif pelo_h is not None:
                if alto_max + 2 * AIRE_MIN <= pelo_h:
                    # 22-10 noche: centro de MAYÚSCULA (2 renglones: del interlineado) = centro del espacio (antes: centro de la TINTA)
                    for f_ in fases_info: f_["y"] = int(round(z0_h + pelo_h / 2.0 - f_["centro_cap"]))
                else:
                    no_entra = True
                    for f_ in fases_info: f_["y"] = z0_h + AIRE_MIN - f_["tinta_top"]
                    print(f"⚠ NO ENTRA: la fase más alta ({alto_max} px, {max(f_['n_renglones'] for f_ in fases_info)} renglones) no cabe en el hueco "
                          f"({pelo_h} px; mínimo {alto_max + 2 * AIRE_MIN}). No se achica la letra: cartel arriba con aire {AIRE_MIN} px — decisión de Leandro (pregunta 33)")
            else:
                for f_ in fases_info: f_["y"] = int(y)
            # tiempos: lectura mínima de la casa por fase, repartiendo lo que sobra en la ventana en proporción a las letras
            d0 = float(a.desde or 0.0)
            mins = [f_["lectura_min_s"] for f_ in fases_info]
            d1 = float(a.hasta) if a.hasta is not None else d0 + sum(mins)
            lectura_ok = (d1 - d0) + 1e-6 >= sum(mins)
            if not lectura_ok and a.extender:
                d1, lectura_ok = d0 + sum(mins), True
                print(f"   --extender: ventana ampliada a {d0:g}-{d1:.2f} s (suma de las lecturas mínimas)")
            elif not lectura_ok:
                print(f"⚠ LECTURA CORTA: la ventana {d0:g}-{d1:g} s ({d1 - d0:.2f} s) no alcanza para leer {len(fases_info)} fases (mínimo {sum(mins):.2f} s): "
                      f"ampliar --hasta a {d0 + sum(mins):.2f} (o --extender)")
            tot_l = sum(sum(c.isalnum() for c in f_["texto"]) for f_ in fases_info) or 1
            peso = [(sum(c.isalnum() for c in f_["texto"]) / tot_l) for f_ in fases_info]
            ventana = d1 - d0
            durs = ([m + (ventana - sum(mins)) * p for m, p in zip(mins, peso)] if lectura_ok else [ventana * m / sum(mins) for m in mins])
            t = d0
            for f_, dur_ in zip(fases_info, durs):
                f_["t0"], f_["t1"] = round(t, 3), round(t + dur_, 3)
                t += dur_
            fases_info[-1]["t1"] = round(d1, 3)
            for f_ in fases_info:
                f_["aire_arriba"] = f_["y"] + f_["tinta_top"] - z0_h        # 22-10: aires de TINTA dentro del espacio elegido
                f_["aire_abajo"] = (z0_h + pelo_h - f_["y"] - f_["tinta_bot"]) if pelo_h is not None else None
                print(f"   fase {f_['t0']:.2f}-{f_['t1']:.2f} s ({f_['n_renglones']} reng, y={f_['y']}, alto {f_['alto']}, aire {f_['aire_arriba']}/{f_['aire_abajo']}): "
                      f"{' / '.join(f_['renglones'])}" + (f"  · rojas: {', '.join(f_['rojas'])}" if f_["rojas"] else ""))
            print(f"cartel en {len(fases_info)} FASES ({a.estilo}, fs {fs}) -> {a.out}")
            try:
                import json as _j
                Path(a.out).with_suffix(".json").write_text(_j.dumps(
                    {"fs": fs, "asc_px": round(asc_px(_ttf_p, fs), 1), "sub_px": round(sub_px, 1) if sub_px else None,
                     "estilo": a.estilo, "texto": a.texto, "renglones": max(f_["n_renglones"] for f_ in fases_info),
                     "fases": [{k_: v_ for k_, v_ in f_.items() if k_ != "png"} for f_ in fases_info],
                     "hueco": ({"pelo": hueco["pelo"], "lado": hueco["lado"], "z0": hueco["z0"], "z1": hueco["z1"], "fuente": hueco["fuente"], "muestras": hueco["n"]} if hueco else None),
                     "no_entra": no_entra, "lectura_ok": lectura_ok, "hasta_necesario": round(d0 + sum(mins), 2),
                     "rojas_sugeridas": sugeridas, "rojas_aplicadas": bool(rojas_aplicadas),
                     **({"radio_pct": _extra_sc["radio_pct"]} if "radio_pct" in _extra_sc else {})}, ensure_ascii=False, indent=1),
                    encoding="utf-8")
            except Exception as _ex:
                print(f"   ~ sidecar del cartel no escrito: {_ex}")
            if a.video and not a.solo_plan:
                if RENGLON_CLAVE:
                    sys.exit("!! ROJO --clave: el cartel salió en FASES y el renglón clave sólo vale en un cartel de una fase "
                             "(texto inicial sin fases: --fases no o reescribir más corto)")
                TIPEO_LINEAS, TIPEO_FS, TIPEO_ESTILO = list(fases_info[0]["renglones"]), fs, a.estilo   # P12: tipea la 1.ª fase
                sobre_video_fases(fases_info, a.video, a.out_video or "con_cartel.mp4", a.x_manual, a.entrada, a.entrada_ms, a.salida, a.salida_ms)
            sys.exit(0)

    im, _ = render(a.texto, a.estilo, fs, a.bajada, max_w=max_w_final, out=a.out)   # caja SIN nube: todas las cuentas
    mg = 0
    no_entra1 = False
    if a.split is not None and a.y_manual is None:     # 22-10 T3: PANTALLA DIVIDIDA = centro de la intersección de las dos mitades
        _cc = centro_cap(im, fs, a.estilo)
        y = int(round(a.split - _cc))
        print(f"   SPLIT (22-10 T3): cartel centrado en la intersección de las mitades (x=540, y={a.split}); sin sub mientras está el cartel")
    elif hueco and a.y_manual is None:      # 21-10: centro-centro del hueco (un solo cartel); 22-10 T3: centro sobre la mayúscula / el interlineado
        _tt, _tb = tinta(im)
        _cc = centro_cap(im, fs, a.estilo)
        # lado elegido primero; si no entra, el OTRO lado; si tampoco, ARRIBA pisando el pelo (nunca frente a la cara)
        _zonas = [(hueco["lado"], hueco["z0"], hueco["z1"])]
        _otra = ("abajo", hueco.get("menton"), H) if hueco["lado"] == "arriba" else ("arriba", 0, hueco["pelo"])
        if _otra[1] is not None:
            _zonas.append(_otra)
        # 03-11 (Leandro, F1-b): las CARAS del FONDO/B-ROLL son obstáculo (H69-R3 ad5: centrado en el hueco tapaba la cara de la mujer
        # del b-roll y se ponía --y-manual a mano). zonas.caras_fondo + zonas.hueco_libre = la MISMA cuenta que cartel_centro_hueco:
        # el cartel se centra en el sub-hueco libre (30 px de aire a la cara) que contiene el centro, o en el más grande donde entra.
        sys.path.insert(0, str(Path(__file__).parent / "scripts" / "comun"))
        import zonas as _Z2
        _sin = Path(a.video).parent / "final.mp4" if a.video else None
        _sin = _sin if (_sin is not None and _sin.exists()) else (Path(a.video) if a.video else None)
        _xc_ = float(a.x_manual) if a.x_manual is not None else W / 2
        _cf = _Z2.caras_fondo(Path(a.video).parent, _sin, a.desde or 0.0, (a.hasta if a.hasta is not None else 3.0)) if _sin else []
        # 16-11 (HERRAMIENTA A1): la BANDA DEL SUB (master.ass, ventana del cartel) también es obstáculo. Antes el lado ABAJO
        # (mentón→1920) la ignoraba y la guarda «nunca pisa el subtítulo» lo salteaba: H71-LEAN ad6 cartel 1296-1579 sobre el sub
        # 1362-1510 (texto_vs_cara_final TEXTO SOBRE TEXTO, 13 choques). zonas.hueco_sin_sub = la MISMA cuenta que cartel_centro_hueco.
        _banda = (SUBS_TOP, SUBS_BOT) if (a.video and SUBS_TOP < H) else None
        _sub_corta = False
        _cu_pre = None
        for _lado, _z0, _z1 in _zonas:
            _piso = None
            if _lado == "abajo" and _sin is not None and _Z2.hueco_sin_sub(int(_z0), int(_z1), _tb - _tt, _banda) not in (None, (int(_z0), int(_z1))):
                # 16-11 (2.ª vuelta): el sub corta el hueco → el CUELLO decide si el cartel va arriba o abajo del sub (capa_vs_persona
                # pide MARGEN_CAPA_CUELLO; arriba del sub quedaba sobre el cuello: H70-LEAN ad6 8 px, H73-LEAN ad1 −146). Mismo cuello abajo.
                _cu_pre = _Z2.cuello_persona(_sin, a.desde or 0.0, (a.hasta if a.hasta is not None else 3.0),
                                             cuello_matte=hueco.get("cuello_vis"), techo=int(_z0))
                _piso = _cu_pre[0] + _Z2.MARGEN_CAPA_CUELLO + _tt if _cu_pre[0] is not None else None
            _hs = _Z2.hueco_sin_sub(int(_z0), int(_z1), _tb - _tt, _banda, piso=_piso)
            if _hs is None:
                print(f"   ~ el subtítulo (y {SUBS_TOP}-{SUBS_BOT}) corta el hueco {_lado} ({_z0}-{_z1}) y el cartel no entra en ningún pedazo")
                continue
            _sub_corta = _hs != (int(_z0), int(_z1))
            if _sub_corta:
                print(f"   ~ subtítulo en y {SUBS_TOP}-{SUBS_BOT} dentro del hueco {_lado} ({_z0}-{_z1}): el cartel se centra en {_hs[0]}-{_hs[1]} "
                      f"(aire {_Z2.MARGEN_TEXTO} px al sub; zonas.hueco_sin_sub)")
                _z0, _z1 = _hs
            _l0, _l1 = _Z2.hueco_libre(int(_z0), int(_z1), _tb - _tt, _cf, _xc_ - im.size[0] / 2, _xc_ + im.size[0] / 2)
            _aire = 0 if _sub_corta else 2 * AIRE_MIN
            if (_l0, _l1) != (int(_z0), int(_z1)):
                print(f"   ~ caras del FONDO en el hueco {_lado} ({_z0}-{_z1}): el cartel se centra en el sub-hueco libre {_l0}-{_l1} "
                      f"(aire {_Z2.MARGEN_CARA} px a la cara incluido; zonas.hueco_libre)")
                _z0, _z1, _aire = _l0, _l1, 0
            if _tb - _tt + _aire <= _z1 - _z0:
                y = int(round((_z0 + _z1) / 2.0 - _cc))
                if _lado == "abajo" and _sin is not None:
                    # 03-11 (F1-b): capa_vs_persona pide 20 px al cuello (14-11 Dec 1 B; zonas.margen_capa). El cuello sale de UNA fuente (zonas.cuello_persona = max de
                    # rembg sobre el video SIN la capa —el que mide el control— y el matte); se corre ≤ tol/2 (centro sigue verde)
                    _cu, _fu = _cu_pre or _Z2.cuello_persona(_sin, a.desde or 0.0, (a.hasta if a.hasta is not None else 3.0),
                                                             cuello_matte=hueco.get("cuello_vis"), techo=int(_z0))
                    _sh = _Z2.ajuste_cuello(y, _cu)
                    if _sh:
                        y += _sh
                        print(f"   ~ cuello ({_fu}) en {_cu}: cartel {_sh} px más abajo (aire ≥ {_Z2.MARGEN_CAPA_CUELLO} px, Δ ≤ {_Z2.TOL_CENTRO})")
                    if _cu is not None and y - _cu < _Z2.MARGEN_CAPA_CUELLO:
                        print(f"   !! cuello ({_fu}) en {_cu}: el cartel centrado queda a {y - _cu} px (< {_Z2.MARGEN_CAPA_CUELLO}) y correrlo más lo saca "
                              f"del centro → capa_vs_persona va a avisar (achicar el cartel es F4, legibilidad)")
                if _sub_corta and not (int(_z0) - _tt <= y <= int(_z1) - _tb):     # 16-11: el corrimiento al cuello no lo mete en el aire del sub
                    y = max(int(_z0) - _tt, min(y, int(_z1) - _tb))
                    print(f"   ~ el cartel queda dentro de {_z0}-{_z1} (no pisa el aire del subtítulo): y={y}")
                if _lado != hueco["lado"]:
                    print(f"   ~ no entra {hueco['lado']}: el cartel va al OTRO lado ({_lado}, {_z0}-{_z1})")
                hueco["lado"], hueco["z0"], hueco["z1"] = _lado, int(_z0), int(_z1)
                break
        else:
            _zh = hueco["z1"] - hueco["z0"]
            _z0 = 0
            y, no_entra1 = _z0 + AIRE_MIN - _tt, True
            hueco["lado"], hueco["z0"], hueco["z1"] = "arriba", 0, hueco["pelo"]
            print(f"⚠ NO ENTRA ni arriba ni abajo: el cartel ({im.size[1]} px, {ULTIMOS_RENGLONES} renglones) va ARRIBA pisando el pelo (nunca frente a la cara). "
                  f"No se achica la letra: REESCRIBIR MÁS CORTO")
    if a.sombra == "nube" and a.estilo == "sombra":
        NUBE = True
        render(a.texto, a.estilo, fs, a.bajada, max_w=max_w_final, out=a.out)        # PNG final con nube (lienzo +2·mg)
        NUBE = False
        mg = NUBE_MARGEN
        if RENGLON_CLAVE or a.entrada == "tipeo":      # 29-10 (+P12 tipeo): capa de LETRA SOLA; la nube se recalcula cuadro a cuadro
            SIN_SOMBRA = True
            NUBE_LETRAS = str(Path(a.out).with_name(Path(a.out).stem + "_letras.png"))
            render(a.texto, a.estilo, fs, a.bajada, max_w=max_w_final, out=NUBE_LETRAS)
            SIN_SOMBRA = False
            NUBE_FS = fs
    # ⛔ 07-10: el cartel NUNCA pisa el subtítulo, también con --tapar-cabeza (esa bandera saltea sólo la cabeza).
    # Si la caja [y, y+alto] cruza la banda del subtítulo se SUBE hasta quedar 20 px arriba; si no entra (< 0) se avisa.
    if a.video and a.split is None and not (hueco and hueco.get("lado") == "abajo") and y < SUBS_BOT and y + im.size[1] > SUBS_TOP - 20 and SUBS_TOP < H:
        ny = SUBS_TOP - 20 - im.size[1]
        if ny >= 0:
            print(f"   ⚠ el cartel (y {y}-{y + im.size[1]}) pisaba el subtítulo (y {SUBS_TOP}-{SUBS_BOT}): sube a y={ny}")
            y = ny
        else:
            print(f"⚠ el cartel (alto {im.size[1]}) no entra arriba del subtítulo (y {SUBS_TOP}): achicá la letra o el texto")
    print(f"cartel {im.size[0]}x{im.size[1]} ({a.estilo}, fs {fs}) en y={y} -> {a.out}")
    capas_sel = None
    if CAJA_SEL_PEDIDA:      # ═══ 01-11 CAJA DE SELECCIÓN: tinta REAL de la palabra → marco + manijas en capas aparte ═══
        import numpy as np
        from scipy.ndimage import binary_dilation as _dil
        _cfg = _caja_sel_cfg()
        if a.caja_seleccion_color:
            _cfg["color"] = "#%02X%02X%02X" % _color_pal(a.caja_seleccion_color)[:3]
        if a.caja_seleccion_pad is not None:
            _cfg["pad"] = int(a.caja_seleccion_pad)
        if a.caja_seleccion_sombra is not None:
            _cfg["sombra"] = a.caja_seleccion_sombra == "si"
        _mp = medir_palabra(a.texto, a.estilo, fs, a.bajada, max_w_final, CAJA_SEL_PEDIDA)
        if tuple(_mp["size"]) != tuple(im.size):
            sys.exit(f"!! ROJO --caja-seleccion: el render de la letra sola ({_mp['size']}) no mide como el cartel ({im.size})")
        _png = Image.open(a.out).convert("RGBA")
        _wb = _png.size[0] - 2 * mg
        if a.x_manual is None:
            _xc = int((W - _png.size[0]) / 2) & ~1                 # = overlay (W-w)/2 de ffmpeg (trunca a par sobre yuv420)
        else:
            _xc = (max(0, min(W - _wb, int(a.x_manual) - _wb // 2)) - mg) & ~1
        _yc = int(y - mg) & ~1
        # verificación: los píxeles de la palabra en el PNG FINAL (con nube) son los de la letra sola
        _fin = np.asarray(_png, np.int16)[mg:mg + im.size[1], mg:mg + im.size[0], :3]
        _let = np.asarray(_mp["letras"].convert("RGBA"), np.int16)
        _nuc = _mp["mascara"] & (_let[..., 3] > 230)
        _ok = float((np.abs(_fin - _let[..., :3]).max(axis=2)[_nuc] <= 40).mean()) if _nuc.any() else 0.0
        if _ok < 0.95:
            sys.exit(f"!! ROJO --caja-seleccion «{CAJA_SEL_PEDIDA}»: la palabra medida no coincide con el cartel renderizado "
                     f"({100 * _ok:.0f} % de su tinta; mínimo 95 %) — no se pega un marco a ciegas")
        ix0, iy0, ix1, iy1 = _mp["ink"]
        _ink = (_xc + mg + ix0, _yc + mg + iy0, _xc + mg + ix1, _yc + mg + iy1)
        # ventana: el cartel QUIETO (sin la entrada/salida animada) — la caja no se pega sobre una letra en movimiento
        _fps = _fps_video(a.video)
        _nr = max(1, ULTIMOS_RENGLONES or 1)
        _d0 = float(a.desde or 0.0)
        _q0 = _d0 + ((a.entrada_ms + (0 if mg else (_nr - 1) * STAG_MS)) / 1000.0 + 1.0 / _fps
                     if a.entrada not in (None, "corte") else 0.0)
        _q1 = None if a.hasta is None else float(a.hasta) - ((a.salida_ms + (0 if mg else (_nr - 1) * STAG_MS)) / 1000.0 + 1.0 / _fps
                                                             if a.salida not in (None, "corte") else 0.0)
        _t0 = _q0 if a.caja_seleccion_desde is None else float(a.caja_seleccion_desde)
        _t1 = _q1 if a.caja_seleccion_hasta is None else float(a.caja_seleccion_hasta)
        if _t0 < _q0 - 1e-6 or (_q1 is not None and (_t1 is None or _t1 > _q1 + 1e-6)):
            sys.exit(f"!! ROJO --caja-seleccion: la ventana pedida {_t0:.2f}-{_t1 if _t1 is not None else 'fin'} s sale del cartel quieto "
                     f"({_q0:.2f}-{_q1 if _q1 is not None else 'fin'} s: sin la entrada/salida animada)")
        if _t1 is not None and (_t1 - _t0) * _fps < len(CAJA_SEL_POP) + 1:
            sys.exit(f"!! ROJO --caja-seleccion: ventana {_t0:.2f}-{_t1:.2f} s demasiado corta (mínimo {len(CAJA_SEL_POP) + 1} cuadros)")
        _stem = str(Path(a.out).resolve().with_name("caja_sel_" + Path(a.out).stem))     # NO matchea final_txt*.png (lo cuentan otros gates)
        capas_sel, _info = capas_caja_seleccion(_ink, _cfg, _t0, _t1, _fps, _stem)
        # dentro del cuadro (manijas y pop incluidos) y sin pisar ninguna letra del cartel (2 px de aire)
        ex = _info["exterior_max"]
        _dentro = ex[0] >= 0 and ex[1] >= 0 and ex[2] <= W and ex[3] <= H
        _box = np.zeros((H, W), bool)
        _hu = lambda p_: (lambda r_: ((r_[..., 3] > 32) & (r_[..., :3].max(axis=2) > 40)) | (r_[..., 3] > 96))(
            np.asarray(Image.open(p_).convert("RGBA")))
        _bal = _hu(capas_sel[0]["png"])                 # huella del TRAZO, las manijas y el núcleo del halo opcional (no su cola difusa)
        for _cp in capas_sel[1:]:
            _bal = _bal | _hu(_cp["png"])
        _ox, _oy = capas_sel[0]["x"], capas_sel[0]["y"]
        _ys, _xs = slice(max(0, _oy), min(H, _oy + _bal.shape[0])), slice(max(0, _ox), min(W, _ox + _bal.shape[1]))
        _box[_ys, _xs] = _bal[_ys.start - _oy:_ys.stop - _oy, _xs.start - _ox:_xs.stop - _ox]
        _lt = np.zeros((H, W), bool)
        _la = _dil(_let[..., 3] > 64, iterations=2)
        _lx, _ly = _xc + mg, _yc + mg
        _ys, _xs = slice(max(0, _ly), min(H, _ly + _la.shape[0])), slice(max(0, _lx), min(W, _lx + _la.shape[1]))
        _lt[_ys, _xs] = _la[_ys.start - _ly:_ys.stop - _ly, _xs.start - _lx:_xs.stop - _lx]
        _pisa = int((_box & _lt).sum())
        _letras_png = _stem + "_letras.png"              # alfa de la LETRA SOLA del cartel: el gate la saca de los anillos del contraste
        _mp["letras"].split()[3].save(_letras_png)
        _extra_sc["caja_seleccion"] = {"palabra": CAJA_SEL_PEDIDA, "token": _mp["token"], **_info, "cartel_xy": [_xc, _yc],
                                       "nube_margen": mg, "verificada": round(_ok, 4), "dentro_cuadro": _dentro, "pisa_letras_px": _pisa,
                                       "letras_png": _letras_png, "letras_xy": [_lx, _ly]}
        print(f"   CAJA DE SELECCIÓN (01-11): «{_mp['token']}» tinta {[round(v) for v in _ink]} · marco {_info['marco']} · "
              f"{_info['desde']:.2f}-{_info['hasta'] if _info['hasta'] is not None else 'fin'} s · {_cfg['color']} · pad {_cfg['pad']}")
        if not _dentro:
            sys.exit(f"!! ROJO --caja-seleccion: el marco (con manijas) sale del cuadro: {ex} (cuadro 0-{W} × 0-{H}; sin zona segura)")
        if _pisa:
            sys.exit(f"!! ROJO --caja-seleccion: el marco pisa la letra del cartel ({_pisa} px a < 2 px de una letra) — "
                     f"--caja-seleccion-pad más chico (hoy {_cfg['pad']}) o reescribir el cartel")
        try:     # aviso temprano (el gate caja_seleccion decide): ¿la caja cruza un corte (a-roll o borde de b-roll)?
            sys.path.insert(0, str(Path(__file__).parent / "scripts" / "verificar"))
            import caja_seleccion as _GCS
            _cr = _GCS.cortes_dentro(Path(a.video).parent, _info["desde"], _info["hasta"], _fps)
            if _cr:
                print(f"⚠ CAJA DE SELECCIÓN cruza {len(_cr)} corte(s) en {', '.join(f'{c:.2f}' for c in _cr)} s (regla 29-10: «no cruza un "
                      f"corte») → el gate caja_seleccion da ROJO; salida: --caja-seleccion-desde {_cr[-1]:.2f} (aparece en el corte)")
        except Exception as _ex:
            print(f"   ~ caja: no pude mirar los cortes acá ({type(_ex).__name__}: {_ex}); los mide el gate caja_seleccion")
    if _AB_SC is not None:    # 02-11: renglones REALES del render final (la alarma eventual_serif_un_renglon los lee)
        _AB_SC["renglones"] = ULTIMOS_RENGLONES
        if _AB_B and (ULTIMOS_RENGLONES or 0) < 2:
            print(f"⚠ ROJO TEXTO DINÁMICO: la B quedó en {ULTIMOS_RENGLONES} renglón (debía ir en 2+); avisar — no debería pasar")
    try:   # 21-10: sidecar para el gate `texto_min_vs_sub` (tinta real del cartel vs la del subtítulo)
        import json as _j
        Path(a.out).with_suffix(".json").write_text(_j.dumps(
            {"fs": fs, "asc_px": round(asc_px(_ttf_p, fs), 1), "sub_px": round(sub_px, 1) if sub_px else None,
             "estilo": a.estilo, "texto": a.texto, "renglones": ULTIMOS_RENGLONES,
             # 22-10 noche: los renglones RENDERIZADOS (cartel_caracteres los cuenta; sin esto los deducía del video y fallaba)
             "renglones_texto": list(ULTIMAS_LINEAS) if ULTIMAS_LINEAS else None,
             "y": y, "alto": im.size[1], "tinta_top": tinta(im)[0], "tinta_bot": tinta(im)[1],
             "hueco": ({"pelo": hueco["pelo"], "fuente": hueco["fuente"], "muestras": hueco["n"],
                        "lado": hueco["lado"], "z0": hueco["z0"], "z1": hueco["z1"],
                        "aire_arriba": y + tinta(im)[0] - hueco["z0"], "aire_abajo": hueco["z1"] - y - tinta(im)[1]} if hueco else None),
             "no_entra": no_entra1,
             "split": a.split is not None, "split_y": a.split, "desde": a.desde, "hasta": a.hasta,     # T3: el sub se oculta mientras está el cartel
             "ancho_pct": round(100 * (im.size[0] if ESTILOS[a.estilo][0] is not None else (tinta_x(im)[1] - tinta_x(im)[0])) / W, 1),
             "cap_px": round(cap_px(fs, a.estilo), 1),
             # 22-10 noche: fila del PNG = centro de MAYÚSCULA / del interlineado (lo que miden cartel_centro_hueco y lado_aire)
             "centro_cap": round(centro_cap(im, fs, a.estilo), 1), **_extra_sc}, ensure_ascii=False), encoding="utf-8")
    except Exception as _ex:
        print(f"   ~ sidecar del cartel no escrito: {_ex}")
    if a.video and not a.solo_plan:
        TIPEO_LINEAS, TIPEO_FS, TIPEO_ESTILO = list(ULTIMAS_LINEAS or []), fs, a.estilo     # P12: lo que tipea `--entrada tipeo`
        sobre_video(a.out, a.video, a.out_video or "con_cartel.mp4", y, a.desde, a.hasta, a.x_manual, a.entrada, a.entrada_ms, a.salida, a.salida_ms, mg,
                    capas=capas_sel)
