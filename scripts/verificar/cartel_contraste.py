# -*- coding: utf-8 -*-
"""cartel_contraste.py — GATE (22-10 noche, Leandro: «los textos iniciales o los hiciste demasiados chicos o con poco
contraste con el fondo»): el CARTEL (todo texto de `_edicion.json[adN].cartel` / sidecar `final_txt*.json`) se lee contra
el fondo REAL del tramo. NO declarable.

    python scripts/verificar/cartel_contraste.py <proy> <adN> [--minimo 4.5] [--json] [--video <mp4>] [--no-guardar]
    (rc 0 verde · rc 1 ROJO · «sin medir: motivo» y los avisos de SOMBRA DE MÁS NO son rojo, se dicen. <proy> relativo a
    Downloads o absoluto)

CÓMO MIDE (la misma vara que `qa_contraste_render.medir` / `contraste_capa.py`):
  · tinta real = `edit/final_txt.mp4` − `edit/final.mp4` (el cartel es lo único que cambia entre los dos).
  · 3 instantes por cartel (15 %, 50 %, 85 % de su ventana; ventana de `cartel_caracteres.armar_items`, y si no trae
    t0/t1 se deduce del video). Núcleo del glifo (el texto ACLARA el cuadro > 25 de luma, erosionado 5 px) contra el
    anillo de 6 px alrededor YA con la sombra o la caja → WCAG ≥ 4,5.
  · CON CAJA sobre fondo claro (el texto blanco casi no aclara la pared, la caja la oscurece): el núcleo son los píxeles
    claros dentro de la caja y el anillo, la caja.
  · PANTALLA DIVIDIDA (instante dentro de un plano `split` de `edit/split.json`): cada mitad (arriba/abajo de
    `costura_y`) se mide por SEPARADO; las dos tienen que llegar (Leandro 22-10 noche: «en split, las dos mitades»).
  · Un instante sin tinta medible con la ventana sacada de la config = «NO SE VE» (el texto no se separa del fondo) → rojo.
  · 28-10 (H66 cuerpo «60 días de garantía», FALSO ROJO 1,4:1 que Leandro leyó perfecto): en los estilos SIN caja
    (sombra · contorno · mayuscula · renglon), cuando la letra NO aclara el cuadro (no hay «texto»), se ubica por su
    COLOR (el del estilo + los de `--palabras-estilo`; el DOMINANTE): píxel que cambió, cerca de ese color y que NO es el
    fondo oscurecido por la sombra. Núcleo = esa letra erosionada; anillo = 1-6 px alrededor en `final_txt` (la sombra/nube
    que tiene REALMENTE atrás) → WCAG con la luminancia de R,G,B (la letra es de color; el atajo gris subestima el dorado:
    4,4 vs 4,8). Modo «letra». Antes, una letra que OSCURECE el cuadro (dorado #C8941E sobre pared clara) caía en «caja»:
    tomaba la PARED entre letras (184) como letra y la letra dorada + sombra (153) como fondo. Si el color no aparece,
    sigue «caja» como siempre; estilos CON caja y letras que aclaran: sin cambios.
  · 16-11 (test_cartel_contraste_caja; H72-LEAN ad7 2,5:1 y H71-LEAN ad6 2,2:1 = FALSOS ROJOS): en los estilos CON caja, si la
    CAJA aclara la escena (naranja/roja/amarilla sobre fondo oscuro), «texto» agarraba la caja entera y medía caja contra escena
    (y al revés: caja amarilla + letra roja 3,8:1 salía verde). Ahora CON caja la letra se ubica por SU color (sidecar `colores`
    → `--letra-color` → el del estilo, `colores_caja`) y se mide contra lo que tiene atrás en el cuadro quemado, en RGB → modo
    «letra-caja»; adentro de la caja la letra no tiene que cambiar la escena píxel a píxel (H75 ad4: letra negra sobre escena
    oscura → medía sólo el acento rojo). Es la vara de la regla 28-10 de Leandro (blanco sobre caja verde = 3,3:1 → sólo cartel
    grande). Si no se encuentra la letra, sigue la vara de antes.
Salida del rojo (SUBS-CARTELES-OVERLAYS § CARTEL INICIAL): sombreado más fuerte (`--sombra fuerte`) o CARTEL CON FONDO.
  · 28-10 (H66 cuerpo): si el texto es EVENTUAL (misma vara que texto_pantalla: `--eventual`, o `--desde` > 0 sin `--cartel`) la
    caja está PROHIBIDA.
  · 28-10 tarde (ERRORES-EDICION #93: la salida vieja «subí `--sombra-ganancia` (p. ej. 1.5)» terminó en 3,5 copiado a H67/H68 y
    la nube se veía CAJA). Regla (Leandro 28-10): eventual en el lugar del sub = la sombra del sub; `--sombra-ganancia` > 1
    NUNCA es default ni se copia; el contraste se estandariza POR VIDEO y POR TERCIO (`contraste_zonas.py`, se mide una vez y
    queda en `edit/contraste_zonas.json`). Salida de un EVENTUAL en rojo (o con sombra de más), de esa tabla y en este orden:
    (1) el estándar de su tercio (`--sombra nube`, C) si usaba uno más suave · (2) moverlo al tercio donde ese color lee (el
    del sub primero) · (3) letra blanca o dorada en el mismo tercio. JAMÁS `--sombra-ganancia` > 1 ni caja.
  · 28-10 tarde: los `"eventual": true` de la lista `cartel` se MIDEN (antes `cartel_caracteres._config` los sacaba y nunca
    pasaban por acá: H68 V1 con 3,5 no lo vio nadie). La ventana se mide QUIETA: sin la entrada/salida animada
    (`--entrada`/`--salida` ≠ corte → `--entrada-ms`/`--salida-ms` + desfase por renglón + 1 cuadro; «SEGUNDOS» H68 ad4 daba
    3,3:1 en plena rampa de opacidad = falso rojo).
  · 28-10 tarde — AVISO (no rojo) «SOMBRA DE MÁS»: (a) `--sombra-ganancia` > 1 en `_edicion.json` → la línea exacta;
    (b) medido: a 6-15 px de la letra queda < 25 % del fondo (la nube estándar deja ~50 %; con 3,5 queda 0 % = CAJA).
    `--video <mp4>` mide un ENTREGABLE (p. ej. FINAL CLAUDE) contra `edit/final.mp4` sin tocar la pieza.
  · 28-10 (regla PERMANENTE de Leandro, H66 caja verde 3,3:1): MÍNIMO POR TEXTO. CARTEL (no eventual, con su línea en
    `_edicion.json`) con MAYÚSCULA ≥ 50 px → 3:1 (WCAG «texto grande»); todo lo demás 4,5. Tamaño = `cap_px` del sidecar de
    texto_pantalla, si no `fs` × alto de la «H» de la fuente; sin tamaño medible → 4,5. Valores en
    `scripts/comun/decisiones/cartel_contraste.json`. El encabezado de cada texto dice qué mínimo usó y por qué.
    Con la tabla por tercio (`contraste_zonas`): el mínimo por texto decide el ROJO de cada texto; la tabla da la SALIDA del
    eventual (que siempre va a 4,5, así que «lee» en la tabla y el rojo del eventual usan la misma vara).
NO CUBRE: subtítulos (los mide `qa_contraste_render.py`), textos eventuales de ugc-dinámico/remotion.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[1]))
sys.path.insert(0, str(AQUI.parents[1] / "scripts" / "comun"))
import cartel_caracteres as CC  # noqa: E402
from qa_contraste_render import contraste  # noqa: E402

DL = AQUI.parents[2]
UMBRAL = 25          # luma que el texto tiene que sumarle al cuadro para contar como tinta
MIN_PX = 400
# 28-10 (H66): color de la LETRA por estilo SIN caja (espejo de texto_pantalla.ESTILOS[estilo][2]) y nombres de
# `--palabras-estilo` (espejo de texto_pantalla._COL_NOM). Estilos CON caja → [] = modo «letra» apagado (sigue «caja»).
LETRA_SIN_CAJA = {"sombra": (255, 255, 255), "contorno": (255, 255, 255), "mayuscula": (255, 255, 255),
                  "renglon": (255, 255, 255)}
COL_NOM = {"amarillo": (255, 216, 0), "dorado": (224, 156, 36), "blanco": (255, 255, 255), "rojo": (230, 32, 40),
           "negro": (16, 16, 16)}
# 16-11 (test_cartel_contraste_caja): letra de los estilos CON caja (espejo de texto_pantalla.ESTILOS[estilo][2] y ACENTO) y la
# PALETA de `--letra-color`/`--acento-color` (espejo de texto_pantalla.PALETA_MENTRA). Con caja la letra se lee contra la CAJA.
LETRA_CON_CAJA = {"blanca": (16, 16, 16), "invertida": (255, 255, 255), "tintada": (16, 16, 16), "amarillo": (214, 22, 30),
                  "roja": (255, 255, 255), "verde": (255, 255, 255), "negra": (255, 255, 255), "amarilla": (16, 16, 16)}
ACENTO_CAJA = {"negra": (230, 32, 40)}
PALETA_MENTRA = {"blanco": (255, 255, 255), "negro": (26, 26, 26), "rojo": (229, 57, 53), "dorado": (200, 148, 30),
                 "verde": (67, 160, 71)}
TOL_COLOR = 40       # distancia máx. por canal entre el píxel quemado y el color de la letra (compresión)
TOL_SOMBRA = 14      # residuo RGB bajo el cual un píxel es «el fondo oscurecido» (sombra negra), no letra
# 28-10 tarde — SOMBRA DE MÁS (calibrado H68: V2 `--sombra nube` 1,0 deja 0,47-0,65 del fondo a 6-15 px de la letra;
# V1 con `--sombra-ganancia 3.5` deja 0,00 = CAJA). Bajo QUEDA_MIN = aviso; fondo < FONDO_MIN = no se distingue.
BANDA_NUBE = (6, 15)
QUEDA_MIN = 0.25
FONDO_MIN = 60
GANANCIA_SUAVE = 0.72   # espejo de texto_pantalla.NUBE_SUAVE_GANANCIA (`--sombra nube-suave`)


def _f(mask, k, maxf=True):
    m = Image.fromarray((mask * 255).astype("uint8"))
    return np.asarray(m.filter(ImageFilter.MaxFilter(k) if maxf else ImageFilter.MinFilter(k)), dtype=bool)


def _dil(m, r):
    """Dilatación cuadrada de radio r (separable, numpy: un MaxFilter de PIL de 31 px tarda segundos en 1080×1920)."""
    o = m.copy()
    for s in range(1, r + 1):
        o[s:, :] |= m[:-s, :]
        o[:-s, :] |= m[s:, :]
    p = o.copy()
    for s in range(1, r + 1):
        p[:, s:] |= o[:, :-s]
        p[:, :-s] |= o[:, s:]
    return p


def colores_letra(estilo, opts):
    """28-10: colores RGB con que se pintó la letra (estilo SIN caja + `--palabras-estilo`); [] si el estilo lleva caja."""
    import re
    base = LETRA_SIN_CAJA.get((estilo or "").strip())
    if base is None:
        return []
    return _con_palabras([base], opts)


def _con_palabras(cols, opts):
    """`cols` + los colores de `--palabras-estilo` que no estén (16-11: lo usan colores_letra y colores_caja)."""
    o = opts or ""
    i = o.find("--palabras-estilo")
    for c in (re.findall(r"color\W+([0-9A-Fa-f]{6}\b|[A-Za-z]+)", o[i:]) if i >= 0 else []):
        rgb = COL_NOM.get(c.lower())
        if rgb is None and re.fullmatch(r"[0-9A-Fa-f]{6}", c):
            rgb = (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16))
        if rgb and rgb not in cols:
            cols.append(rgb)
    return cols


def _color_opt(opts, flag):
    """RGB de `--letra-color X` / `--acento-color X` (nombre de la PALETA o #RRGGBB) o None."""
    m = re.search(rf"{flag}[ =]+#?([0-9A-Fa-f]{{6}}\b|[A-Za-z]+)", opts or "")
    if not m:
        return None
    c = m.group(1)
    if c.lower() in PALETA_MENTRA:
        return PALETA_MENTRA[c.lower()]
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) if re.fullmatch(r"[0-9A-Fa-f]{6}", c) else None


def colores_caja(estilo, opts, colores=None):
    """16-11: colores RGB de la LETRA de un estilo CON caja (letra, acento, `--palabras-estilo`; se mide el DOMINANTE); [] sin caja.
    Manda lo quemado: sidecar `colores` (texto_pantalla, 29-10) → `--letra-color`/`--acento-color` → el del estilo."""
    e = (estilo or "").strip()
    if e not in LETRA_CON_CAJA:
        return []
    sc = colores if isinstance(colores, dict) else {}
    letra = tuple(sc["letra"][:3]) if sc.get("letra") else (_color_opt(opts, "--letra-color") or LETRA_CON_CAJA[e])
    acento = tuple(sc["acento"][:3]) if sc.get("acento") else (_color_opt(opts, "--acento-color") or ACENTO_CAJA.get(e))
    out = [tuple(int(x) for x in letra)]
    if acento and tuple(int(x) for x in acento) != out[0]:
        out.append(tuple(int(x) for x in acento))
    return _con_palabras(out, opts)


def _lum(rgb):
    """Luminancia relativa WCAG de un color sRGB 0-255 (por canal, no del gris)."""
    c = np.asarray(rgb, dtype=float) / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return float(0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2])


def _gris(rgb):
    return float(0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2])


def letras_color(c0, c1, colores, en_caja=False):
    """28-10: (letra del color DOMINANTE, todas las letras, rgb dominante) o None, sobre dos cuadros RGB float.
    Letra = píxel que cambió, a ≤ TOL_COLOR de un color de la letra y que NO es el fondo oscurecido (c1 ≈ s·c0, s ≤ 1:
    eso es la sombra negra). 16-11 `en_caja`: adentro de la caja la letra es letra aunque la escena tuviera su color (letra
    negra sobre escena oscura: H75 ad4 medía sólo el acento rojo, 4,2:1) → «cambió» = la zona que cambió con los huecos
    de las letras rellenos (cierre de 12 px)."""
    dif = np.abs(c1 - c0).max(axis=2) > UMBRAL
    if dif.sum() < MIN_PX:
        return None
    if en_caja:
        dif = ~_dil(~_dil(dif, 12), 12)
    n0 = (c0 * c0).sum(axis=2)
    s = (c1 * c0).sum(axis=2) / np.maximum(n0, 1.0)
    resid = np.sqrt(((c1 - s[..., None] * c0) ** 2).sum(axis=2))
    sombra = (n0 > 900) & (s <= 1.0) & (resid < TOL_SOMBRA)
    capas = []
    for col in colores:
        cerca = np.abs(c1 - np.asarray(col, dtype=float)).max(axis=2) <= TOL_COLOR
        g = cerca & dif & (~sombra if _gris(col) > 60 else True)  # letra negra = color de sombra: no se descarta
        capas.append(_f(_f(g, 3, maxf=False), 3))                 # apertura: fuera píxeles sueltos
    todas = np.logical_or.reduce(capas)
    i = max(range(len(capas)), key=lambda j: int(capas[j].sum()))  # el color DOMINANTE (no el promedio blanco+acento)
    if capas[i].sum() < MIN_PX:
        return None
    return capas[i], todas, tuple(colores[i])


def medir_letra(c0, c1, colores, en_caja=False):
    """28-10: (contraste, gris núcleo, gris anillo, "letra") o None, sobre dos cuadros RGB float del MISMO recorte.
    Letra = `letras_color`. Anillo = 1-6 px alrededor de la letra en el cuadro quemado (lo que tiene atrás de verdad)."""
    r = letras_color(c0, c1, colores, en_caja)
    if r is None:
        return None
    letra, todas, _ = r
    nuc = _f(letra, 5, maxf=False)
    anillo = _f(letra, 13) & ~_f(todas, 3)
    if nuc.sum() < 200 or anillo.sum() < 200:
        return None
    cn, ca = c1[nuc].mean(axis=0), c1[anillo].mean(axis=0)
    ln, la = _lum(cn), _lum(ca)
    return (max(ln, la) + 0.05) / (min(ln, la) + 0.05), _gris(cn), _gris(ca), "letra"


_RGB = {}


def _cuadro_rgb(ruta, t):
    """Cuadro RGB (H×W×3 uint8) o None; mismo ffmpeg que cartel_caracteres._cuadro pero rgb24."""
    import subprocess
    k = (str(ruta), round(t, 3))
    if k not in _RGB:
        cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t):.3f}", "-i", str(ruta), "-frames:v", "1",
               "-vf", f"scale={CC.W}:{CC.H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        raw = subprocess.run(cmd, capture_output=True, creationflags=getattr(CC, "NO_WINDOW", 0)).stdout
        _RGB[k] = np.frombuffer(raw, np.uint8).reshape(CC.H, CC.W, 3) if len(raw) == CC.W * CC.H * 3 else None
    return _RGB[k]


def medir(a0, a1, c0=None, c1=None, colores=None):
    """(contraste, luma núcleo, luma anillo, modo) o None, sobre dos cuadros gris float del MISMO recorte.
    Orden: «texto» (la letra ACLARA el cuadro) → 28-10 «letra» (estilo sin caja: `colores` + cuadros RGB `c0`/`c1`; la
    letra NO aclara, p. ej. dorado sobre pared clara) → «caja»."""
    sube = (a1 - a0) > UMBRAL
    if sube.sum() >= MIN_PX:
        nuc = _f(sube, 5, maxf=False)
        anillo = _f(sube, 13) & ~_f(sube, 3)
        if nuc.sum() >= 200 and anillo.sum() >= 200:
            ln, la = float(a1[nuc].mean()), float(a1[anillo].mean())
            return contraste(ln, la), ln, la, "texto"
    if colores and c0 is not None and c1 is not None:
        m = medir_letra(c0, c1, colores)
        if m is not None:
            return m
    baja = (a0 - a1) > UMBRAL                       # caja (o sombra) que oscurece: el texto vive adentro
    if baja.sum() >= 5000:
        zona = _f(baja, 9)
        lc = float(a1[baja].mean())
        claro = zona & (a1 > lc + 60)
        nuc = _f(claro, 5, maxf=False)
        anillo = _f(claro, 13) & ~_f(claro, 3) & baja
        if nuc.sum() >= 200 and anillo.sum() >= 200:
            ln, la = float(a1[nuc].mean()), float(a1[anillo].mean())
            return contraste(ln, la), ln, la, "caja"
    return None


def _split(edit):
    try:
        d = json.loads((edit / "split.json").read_text(encoding="utf-8"))
        return int(d.get("costura_y", 960)), [(p["t0"], p["t1"]) for p in d.get("planos", []) if p.get("modo") == "split"]
    except Exception:  # noqa: BLE001
        return None, []


def es_eventual(opts):
    """28-10: la MISMA vara que texto_pantalla.py (`eventual = --eventual o (--desde > 0 y sin --cartel)`): ahí la caja está prohibida."""
    import re
    o = opts or ""
    if re.search(r"--eventual\b", o):
        return True
    m = re.search(r"--desde\s+(-?[\d.]+)", o)
    return bool(m) and float(m.group(1)) > 0 and not re.search(r"--cartel\b", o)


SALIDA_CARTEL = "sombreado fuerte o cartel con fondo"
NO_GANANCIA = "`--sombra-ganancia` > 1 NO (la nube se ve CAJA)"
# 28-10 tarde: la salida GENÉRICA de un eventual (sin tabla de zonas). Con tabla, `salida_eventual` la da con números.
SALIDA_EVENTUAL = (f"texto EVENTUAL (caja prohibida; {NO_GANANCIA}): el estándar de su tercio (`--sombra nube`), moverlo "
                   "al tercio donde lee (el del sub primero) o letra blanca/dorada — la tabla: "
                   "`python scripts/verificar/contraste_zonas.py <proy> <adN>`")


def ganancia(opts):
    """Ganancia REAL de la nube como la arma texto_pantalla: `--sombra-ganancia G` (default 1,0); `--sombra nube-suave`
    sin ganancia explícita = 0,72 (opción D)."""
    o = opts or ""
    g = CC._num(o, "--sombra-ganancia")
    if g is not None:
        return g
    return GANANCIA_SUAVE if CC._opt(o, "--sombra") == "nube-suave" else 1.0


def ventana_quieta(t0, t1, opts, texto=""):
    """28-10 tarde: el tramo QUIETO del texto, sin la entrada ni la salida animadas (rampa de opacidad, desplazamiento,
    pop): `--entrada`/`--salida` ≠ corte → se recortan `--entrada-ms`/`--salida-ms` (default 250) + el desfase entre
    renglones (`--desfase-ms`, 120) + 1 cuadro. Si no queda tramo, el punto medio."""
    o = opts or ""
    ent, sal = CC._opt(o, "--entrada"), CC._opt(o, "--salida")
    ren = max(1, str(texto or "").count("\n") + 1)
    a, b = t0, t1
    if ent and ent != "corte":
        a += (CC._num(o, "--entrada-ms") or 250) / 1000 + (ren - 1) * (CC._num(o, "--desfase-ms") or 120) / 1000 + 1 / 30
    if sal and sal != "corte":
        b -= (CC._num(o, "--salida-ms") or 250) / 1000 + 1 / 30
    if b - a < 0.1:
        a = b = min(max((a + b) / 2, t0), t1)
    return a, b


def eventuales_lista(tdir, pieza):
    """28-10 tarde: los `"eventual": true` de la lista `_edicion.json[pieza].cartel`, como ítems de `armar_items`
    (`cartel_caracteres._config` los saca a propósito: no son carteles para los CARACTERES, pero el CONTRASTE sí se mide)."""
    try:
        cv = (json.loads((Path(tdir) / "_edicion.json").read_text(encoding="utf-8")).get(pieza) or {}).get("cartel")
    except Exception:  # noqa: BLE001
        return []
    if not isinstance(cv, list):
        return []
    edit = Path(tdir) / pieza / "edit"
    out = []
    for k, c in enumerate(cv):
        if not (isinstance(c, dict) and c.get("eventual")):
            continue
        o, tx = str(c.get("opts", "")), str(c.get("texto", ""))
        out.append({"nombre": f"eventual[{k}]", "texto": tx, "estilo": CC._opt(o, "--estilo") or "sombra", "opts": o,
                    "fases": [{"texto": tx, "renglones": None, "t0": CC._num(o, "--desde"), "t1": CC._num(o, "--hasta")}],
                    "fs": CC._num(o, "--fs"), "video": edit / "final_txt.mp4", "previo": edit / "final.mp4",
                    "eventual_lista": True})
    return out


def avisos_ganancia(tdir, pieza):
    """28-10 tarde: `--sombra-ganancia` > 1 en el bloque de la pieza de `_edicion.json` → [(línea, ganancia, texto,
    fragmento)] con la LÍNEA EXACTA del archivo (Leandro 28-10: nunca default ni se copia; la nube se ve CAJA)."""
    ruta = Path(tdir) / "_edicion.json"
    try:
        crudo = ruta.read_text(encoding="utf-8")
        pc = json.loads(crudo).get(pieza)
    except Exception:  # noqa: BLE001
        return []
    if not isinstance(pc, dict):
        return []
    # sólo los valores de una clave `*opts` (un flag de verdad; una NOTA que cita «3,5» no cuenta: H68 ad6)
    pat = re.compile(r"--sombra-ganancia\s+(-?\d+(?:\.\d+)?)(?![\d,])")
    malos = []                                  # [(texto, raw)] en el orden del archivo

    def _rec(d, tx_padre=""):
        if isinstance(d, dict):
            tx = d.get("texto") if isinstance(d.get("texto"), str) else (d.get("cartel") if isinstance(d.get("cartel"), str) else tx_padre)
            for kk, v in d.items():
                if isinstance(v, str) and kk.endswith("opts"):
                    malos.extend((tx, m.group(1)) for m in pat.finditer(v) if float(m.group(1)) > 1.0)
                elif isinstance(v, (dict, list)):
                    _rec(v, tx)
        elif isinstance(d, list):
            for v in d:
                _rec(v, tx_padre)
    _rec(pc)
    if not malos:
        return []
    lineas = crudo.splitlines()
    cands = [(len(m.group(1)), i) for i, l in enumerate(lineas)
             for m in [re.match(r'^(\s*)"' + re.escape(pieza) + r'"\s*:', l)] if m]
    ini = min(cands)[1] if cands else 0
    out, usados = [], {}
    for tx, raw in malos:
        pl = re.compile(r'"\w*opts"\s*:\s*"[^\n]*?--sombra-ganancia\s+' + re.escape(raw) + r"(?![\d,])")
        fl = re.compile(r"--sombra-ganancia\s+" + re.escape(raw) + r"(?![\d,])")
        hit = None
        for j in range(ini, len(lineas)):
            if pl.search(lineas[j]):
                ms = list(fl.finditer(lineas[j]))
                if len(ms) > usados.get(j, 0):
                    hit = (j, ms[usados.get(j, 0)])
                    usados[j] = usados.get(j, 0) + 1
                    break
        if hit is None:
            out.append((None, float(raw), str(tx).replace("\n", " / "), f"--sombra-ganancia {raw}"))
            continue
        j, m = hit
        a = max(0, m.start() - 40)
        frag = ("…" if a else "") + lineas[j][a:m.end() + 25].strip() + ("…" if m.end() + 25 < len(lineas[j]) else "")
        out.append((j + 1, float(raw), str(tx).replace("\n", " / "), frag))
    return out


def info_letra(a0, a1, c0=None, c1=None, colores=None):
    """28-10 tarde: dónde está la letra y qué sombra tiene, sobre el cuadro ENTERO (gris float a0/a1; RGB c0/c1 si la
    letra es de color). -> {y (centro de la tinta), color (rgb dominante), queda (fondo que deja la nube a 6-15 px de
    la letra; estándar ≈ 0,5 · CAJA ≈ 0; None si el fondo es oscuro), fondo} o None."""
    sube = _f(_f((a1 - a0) > UMBRAL, 3, maxf=False), 3)
    letra = todas = None
    col = tuple(colores[0]) if colores else (255, 255, 255)
    if colores and (len(colores) > 1 or sube.sum() < MIN_PX) and c0 is not None and c1 is not None:
        r = letras_color(c0, c1, colores)
        if r is not None:
            letra, todas, col = r
            todas = todas | sube
    if letra is None:
        if sube.sum() < MIN_PX:
            return None
        letra = todas = sube
    ys = np.nonzero(letra)[0]
    out = {"y": int(np.median(ys)), "color": col, "queda": None, "fondo": None}
    banda = _dil(letra, BANDA_NUBE[1]) & ~_dil(todas, BANDA_NUBE[0])
    if banda.sum() >= 2000:
        fondo = float(a0[banda].mean())
        out["fondo"] = round(fondo)
        if fondo >= FONDO_MIN:
            out["queda"] = round(float(a1[banda].mean()) / fondo, 2)
    return out


_ZONAS = {}


def zonas(tdir, pieza, guardar=True):
    """La tabla de `contraste_zonas.py` de la pieza (una vez por pieza; queda en `edit/contraste_zonas.json`)."""
    k = (str(tdir), pieza)
    if k not in _ZONAS:
        try:
            import contraste_zonas as CZ
            _ZONAS[k] = CZ.cargar(tdir, pieza, guardar=guardar)
        except Exception as e:  # noqa: BLE001
            _ZONAS[k] = None
            print(f"   ~ contraste_zonas no se pudo medir: {e}", file=sys.stderr)
    return _ZONAS[k]


def salida_eventual(z, tercio, color, g, de_mas=False, rojo=True):
    """28-10 tarde: la salida de un EVENTUAL en rojo (o con sombra de más), SIN caja y SIN nube de más, sacada de la tabla
    `z` de contraste_zonas. Orden: (1) el estándar del tercio si usaba uno más suave, o sacar la sombra de más si con el
    estándar ya lee · (2) moverlo al tercio donde ese color lee (el del sub primero) · (3) letra blanca/dorada en el mismo
    tercio · (4) blanco en otro tercio. Si nada lee con la nube estándar: MUESTRA a Leandro (rojo no declarable).
    `color` = nombre de la paleta; `g` = ganancia de la config; `de_mas` = el render tiene sombra de más (medido);
    `rojo` = el texto quedó en rojo."""
    import contraste_zonas as CZ
    if not z or tercio not in (z.get("tercios") or {}) or color not in CZ.COLORES:
        return SALIDA_EVENTUAL
    T = z["tercios"]
    sub = (z.get("sub") or {}).get("tercio")

    def lee(t, c):
        return "C" in T[t]["lee"][c]

    def k(t, c):
        return f"{T[t]['contraste']['C'][c]:.1f}:1"

    fin = f". {NO_GANANCIA}; caja prohibida"
    if g < 1.0 and lee(tercio, color):          # (1) alcanza con el estándar: no se ofrece nada más
        return (f"texto EVENTUAL: el estándar de su tercio: `--sombra nube` (C, sin `--sombra-ganancia`) — {color} lee "
                f"{k(tercio, color)} en el tercio {tercio}" + fin)
    if (g > 1.0 or de_mas) and not rojo and lee(tercio, color):
        return (f"texto EVENTUAL: sacá la sombra de más (sin `--sombra-ganancia`, queda `--sombra nube`, C): {color} ya lee "
                f"{k(tercio, color)} en el tercio {tercio}" + fin)
    ops = []
    for t2 in CZ.orden_tercios(z):
        if t2 != tercio and lee(t2, color):
            ops.append(f"movelo al tercio {t2}{' (el del sub: misma sombra que el sub)' if t2 == sub else ''}: {color} lee "
                       f"{k(t2, color)} con `--sombra nube`")
            break
    for c2, fem in (("blanco", "blanca"), ("dorado", "dorada #C8941E")):
        if c2 != color and lee(tercio, c2):
            ops.append(f"letra {fem} en el mismo tercio ({tercio}): lee {k(tercio, c2)} con `--sombra nube`")
            break
    if not ops:
        for t2 in CZ.orden_tercios(z):
            if t2 != tercio and lee(t2, "blanco"):
                ops.append(f"letra blanca en el tercio {t2}: lee {k(t2, 'blanco')} con `--sombra nube`")
                break
    if not ops:
        return (f"texto EVENTUAL: en este video NINGÚN tercio lee con la nube estándar ({NO_GANANCIA}; caja prohibida) → "
                "MUESTRA a Leandro (rojo no declarable)")
    aca = f" (acá, tercio {tercio}: {color} da {k(tercio, color)} con C)"
    return "texto EVENTUAL" + aca + ": " + " · o ".join(ops) + fin


def _decision():
    """28-10: mínimos de `scripts/comun/decisiones/cartel_contraste.json` (regla 28-10: cartel grande 3:1, el resto 4,5)."""
    try:
        d = json.loads((AQUI.parents[1] / "scripts" / "comun" / "decisiones" / "cartel_contraste.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        d = {}
    return float(d.get("minimo_grande", 3.0)), float(d.get("cap_grande_px", 50))


MINIMO_GRANDE, CAP_GRANDE = _decision()


def tamano_cap(edit, it):
    """28-10: (alto de MAYÚSCULA en px de 1920, de dónde) o (None, por qué no). Primero el `cap_px` que texto_pantalla escribió en
    el sidecar del cartel; si no está, `fs` × alto de la «H» de la fuente del estilo."""
    sc = edit / f"{it.get('nombre')}.json"
    if sc.exists():
        try:
            cap = json.loads(sc.read_text(encoding="utf-8")).get("cap_px")
            if cap:
                return float(cap), f"sidecar {sc.name}"
        except Exception:  # noqa: BLE001
            pass
    if it.get("estilo") == "renglon":
        return None, "estilo renglon: cada renglón con su tamaño"
    fs = it.get("fs") or CC._num(it.get("opts") or "", "--fs")
    fuente = CC._resolver_fuente(it.get("opts") or "", it.get("estilo"))
    if fs and fuente:
        try:
            import texto_estandar as TE   # scripts/comun (ya en sys.path)
            return float(fs) * TE.cap_ratio(fuente), f"fs {float(fs):.0f} × {fuente.name}"
        except Exception as ex:  # noqa: BLE001
            return None, f"no pude medir la fuente ({type(ex).__name__})"
    return None, "sin sidecar con cap_px ni fs"


def umbral(edit, it, ev, minimo=4.5):
    """28-10 (regla PERMANENTE de Leandro): (mínimo, motivo) de UN texto. 3:1 sólo para el CARTEL (no eventual, con su línea en
    `_edicion.json`) con mayúscula ≥ CAP_GRANDE px; todo lo demás, y todo lo que no se puede medir, queda en `minimo` (4,5).
    El EVENTUAL (también los `"eventual": true` de la lista) queda en 4,5: es la misma vara con que `contraste_zonas` dice
    si un color «lee» en un tercio, así el rojo y la salida sacada de la tabla no se contradicen."""
    if ev:
        return minimo, "texto eventual"
    if not (it.get("opts") or "").strip():
        return minimo, "sidecar sin cartel en _edicion.json"
    cap, de = tamano_cap(edit, it)
    if cap is None:
        return minimo, f"tamaño sin medir ({de})"
    if cap >= CAP_GRANDE:
        return min(minimo, MINIMO_GRANDE), f"cartel grande: mayúscula {cap:.0f} px ≥ {CAP_GRANDE:.0f} ({de})"
    return minimo, f"cartel chico: mayúscula {cap:.0f} px < {CAP_GRANDE:.0f} ({de})"


def ventanas(tdir, pieza, minimo=4.5):
    """[(nombre, texto, t0, t1, de_config, eventual, colores_letra, opts, (mínimo, motivo), colores_caja)]; sin t0/t1 en la config, los
    tramos donde final_txt difiere de final. 28-10 tarde: suma los `"eventual": true` de la lista (`eventuales_lista`).
    28-10: v[8] = el mínimo de ESE texto (`umbral`: 3:1 cartel grande · 4,5 el resto). 16-11: v[9] = letra del estilo CON caja."""
    items, avisos = CC.armar_items(tdir, pieza)
    items = list(items) + eventuales_lista(tdir, pieza)
    edit = Path(tdir) / pieza / "edit"
    out, sin_v = [], []
    for it in items:
        ev = bool(it.get("eventual_lista")) or es_eventual(it.get("opts"))
        cols = colores_letra(it.get("estilo"), it.get("opts"))
        o = it.get("opts") or ""
        um = umbral(edit, it, ev, minimo)
        lc = colores_caja(it.get("estilo"), o, it.get("colores"))
        for k, f in enumerate(it["fases"]):
            nom = it["nombre"] + (f" fase {k + 1}" if len(it["fases"]) > 1 else "")
            if f.get("t0") is not None and f.get("t1") is not None and f["t1"] > f["t0"]:
                out.append((nom, f.get("texto") or it["texto"], float(f["t0"]), float(f["t1"]), True, ev, cols, o, um, lc))
            else:
                sin_v.append((nom, f.get("texto") or it["texto"], ev, cols, o, um, lc))
    if sin_v and items:
        segs = CC.detectar_segmentos(items[0]["previo"], items[0]["video"])
        usados = {(round(v[2], 1), round(v[3], 1)) for v in out}
        libres = [s for s in segs if not any(abs(s[0] - u[0]) < 0.5 for u in usados)]
        for i, (nom, tx, ev, cols, o, um, lc) in enumerate(sin_v):
            if i < len(libres):
                out.append((nom, tx, libres[i][0], libres[i][1], False, ev, cols, o, um, lc))
            else:
                avisos.append(f"{nom}: sin ventana (ni en la config ni en el video)")
    return out, avisos


FRACS = (0.15, 0.5, 0.85)


def _restar(iv, cortes):
    """Intervalo iv menos la unión de `cortes` → lista de sub-intervalos libres."""
    libres = [iv]
    for a, b in cortes:
        nuevos = []
        for x, y in libres:
            if b <= x or a >= y:
                nuevos.append((x, y))
                continue
            if a > x:
                nuevos.append((x, a))
            if b < y:
                nuevos.append((b, y))
        libres = nuevos
    return libres


def tramos_quietos(vs):
    """28-10 tarde: por texto, el tramo a medir = su ventana QUIETA (`ventana_quieta`) menos los tramos en que OTRO texto
    de la pieza está entrando o saliendo (H68 ad4: «30» medido a 6,28 s daba 3,3:1 porque «SEGUNDOS» estaba en plena
    rampa de opacidad en el mismo cuadro). Se queda el pedazo libre más largo; si no queda ≥ 0,05 s, la ventana quieta."""
    qs = [ventana_quieta(v[2], v[3], v[7], v[1]) for v in vs]
    anim = [(i, a, b) for i, (v, (q0, q1)) in enumerate(zip(vs, qs)) for a, b in ((v[2], q0), (q1, v[3])) if b - a > 1e-3]
    out = []
    for i, (q0, q1) in enumerate(qs):
        libres = _restar((q0, q1), [(a, b) for j, a, b in anim if j != i]) if q1 > q0 else []
        mejor = max(libres, key=lambda x: x[1] - x[0]) if libres else None
        out.append(mejor if mejor and mejor[1] - mejor[0] >= 0.05 else (q0, q1))
    return out


def _precargar(base, video, vs, quietas):
    """28-10 tarde: trae en PARALELO todos los cuadros que se van a medir (gris; RGB si la letra es de color) — el gate
    pasó de medir 1 texto por pieza a medir también los eventuales, y en serie eran ~0,3 s por cuadro."""
    from concurrent.futures import ThreadPoolExecutor
    trabajos = []
    for v, (q0, q1) in zip(vs, quietas):
        color = any(c != (255, 255, 255) for c in (v[6] or [])) or bool(v[9] if len(v) > 9 else None)   # 16-11: con caja, RGB
        for fr in FRACS:
            t = q0 + fr * (q1 - q0)
            trabajos += [(CC._cuadro, base, t), (CC._cuadro, video, t)]
            if color:
                trabajos += [(_cuadro_rgb, base, t), (_cuadro_rgb, video, t)]
    if len(trabajos) > 2:
        with ThreadPoolExecutor(max_workers=6) as ex:
            list(ex.map(lambda j: j[0](j[1], j[2]), trabajos))


def medir_pieza(tdir, pieza, minimo=4.5, video=None, guardar=True):
    """`video` (28-10 tarde) = otro mp4 a medir contra `edit/final.mp4` (un ENTREGABLE); `guardar=False` no escribe
    `edit/contraste_zonas.json`. -> {textos, avisos, avisos_sombra, rojo}; los avisos de sombra NO son rojo."""
    tdir = Path(tdir)
    edit = tdir / pieza / "edit"
    base = edit / "final.mp4"
    externo = video is not None
    video = Path(video) if externo else edit / "final_txt.mp4"
    res = {"textos": [], "avisos": [], "avisos_sombra": [], "rojo": False}
    for ln, g, tx, frag in avisos_ganancia(tdir, pieza):
        res["avisos_sombra"].append(f"SOMBRA DE MÁS (config) _edicion.json:{ln or '?'} «{tx}» `--sombra-ganancia {g:g}` → la nube "
                                    f"se ve CAJA; va sin el flag (`--sombra nube`) o la salida de su tercio · {frag}")
    if not CC._config(tdir, pieza) and not list(edit.glob("final_txt*.json")) and not eventuales_lista(tdir, pieza):
        return res
    if not (base.exists() and video.exists()):
        res["avisos"].append(f"sin medir: falta final.mp4 o {video.name}")
        return res
    if not externo and base.stat().st_mtime > video.stat().st_mtime + 1:
        res["avisos"].append("sin medir: final.mp4 más nuevo que final_txt.mp4 (la diferencia ya no es el cartel)")
        return res
    cy, tramos_split = _split(edit)
    vs, av = ventanas(tdir, pieza, minimo)
    res["avisos"] += av
    quietas = tramos_quietos(vs)
    _precargar(base, video, vs, quietas)
    for (nom, tx, t0, t1, de_cfg, ev, cols, o, (um, um_por), lcaja), (q0, q1) in zip(vs, quietas):
        filas, malos = [], 0
        info = None
        for fr in FRACS:
            t = q0 + fr * (q1 - q0)
            a0, a1 = CC._cuadro(base, t), CC._cuadro(video, t)
            if a0 is None or a1 is None:
                filas.append(f"{t:6.2f}s  sin cuadro")
                continue
            a0, a1 = a0.astype(float), a1.astype(float)
            rgb = []                                  # 28-10: cuadros RGB sólo si hacen falta (modo «letra»)

            def _rgb():
                if not rgb:
                    r0, r1 = _cuadro_rgb(base, t), _cuadro_rgb(video, t)
                    rgb.extend([r0.astype(float), r1.astype(float)] if r0 is not None and r1 is not None else [None, None])
                return rgb
            en_split = cy is not None and any(a <= t < b for a, b in tramos_split)
            partes = [("arriba", slice(0, cy)), ("abajo", slice(cy, CC.H))] if en_split else [("", slice(0, CC.H))]
            medidas = []
            for lado, sl in partes:
                d = np.abs(a1[sl] - a0[sl]) > UMBRAL
                if en_split and d.sum() < MIN_PX:
                    continue                      # el cartel no toca esta mitad
                m = medir(a0[sl], a1[sl])
                if cols and (m is None or m[3] != "texto"):   # 28-10: la letra no aclara → se ubica por su color
                    c0, c1 = _rgb()
                    if c0 is not None:
                        m = medir(a0[sl], a1[sl], c0[sl], c1[sl], cols)
                if lcaja:    # 16-11 (test_cartel_contraste_caja): CON caja la letra se lee contra la CAJA, no la caja contra la
                    c0, c1 = _rgb()   # escena («texto» agarraba la caja naranja/roja entera: H72-LEAN ad7 2,5:1 · H71-LEAN ad6 2,2:1)
                    mc = medir_letra(c0[sl], c1[sl], lcaja, en_caja=True) if c0 is not None else None
                    if mc is not None:
                        m = mc[:3] + ("letra-caja",)
                medidas.append((lado, m))
            if not medidas:
                medidas = [("", None)]
            if fr == 0.5 and cols:                   # 28-10 tarde: dónde está, de qué color y cuánta nube (sin caja)
                c0, c1 = _rgb() if (len(cols) > 1 or cols[0] != (255, 255, 255)) else (None, None)
                info = info_letra(a0, a1, c0, c1, cols)
                if info is None and c0 is None:
                    c0, c1 = _rgb()
                    info = info_letra(a0, a1, c0, c1, cols)
            for lado, m in medidas:
                etq = f" {lado}" if lado else ""
                if m is None:
                    if de_cfg:
                        malos += 1
                        filas.append(f"!! {t:6.2f}s{etq}  NO SE VE: el texto no se separa del fondo")
                    else:
                        filas.append(f"   {t:6.2f}s{etq}  sin tinta medible (ventana deducida)")
                    continue
                k, ln, la, modo = m
                mal = k < um        # 28-10: el mínimo de ESTE texto (3:1 cartel grande · 4,5 el resto)
                malos += mal
                # ⛔ formato de la fila «!!» SIN CAMBIOS: `rojos_entrega.json` las compara textual (±1 cuadro)
                filas.append(f"{'!!' if mal else '  '} {t:6.2f}s{etq}  {k:5.1f}:1  ({modo}: núcleo {ln:.0f} · anillo {la:.0f})")
        g = ganancia(o)
        r = {"nombre": nom, "texto": tx, "t0": t0, "t1": t1, "medido": [round(q0, 2), round(q1, 2)], "filas": filas,
             "rojo": malos > 0, "eventual": ev, "minimo": um, "minimo_por": um_por, "ganancia": g, "tercio": None,
             "color": None, "queda": None,
             "salida": (SALIDA_EVENTUAL if ev else SALIDA_CARTEL) if malos else None}
        if info:
            import contraste_zonas as CZ
            r.update(tercio=CZ.tercio_de(info["y"]), color=CZ.color_nombre(info["color"]), queda=info["queda"])
            if _gris(info["color"]) < 60:
                r["color"] = "negro"
        de_mas = r["queda"] is not None and r["queda"] < QUEDA_MIN
        if de_mas:
            res["avisos_sombra"].append(
                f"SOMBRA DE MÁS (medido) {nom} «{str(tx)[:30].replace(chr(10), ' / ')}»: a {BANDA_NUBE[0]}-{BANDA_NUBE[1]} px de la letra queda "
                f"{r['queda']:.0%} del fondo (la nube estándar deja ~50 %) → se ve CAJA")
        if ev and (malos or de_mas or g > 1.0) and r["tercio"] and r["color"]:
            r["salida"] = salida_eventual(zonas(tdir, pieza, guardar), r["tercio"], r["color"], g, de_mas, bool(malos))
            if not malos:
                r["salida_sombra"] = r.pop("salida")
                r["salida"] = None
        res["textos"].append(r)
        res["rojo"] |= malos > 0
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--minimo", type=float, default=4.5)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--video", default=None,
                    help="(28-10) medir ESTE mp4 (p. ej. el entregable de FINAL CLAUDE) contra edit/final.mp4, sin tocar la pieza")
    ap.add_argument("--no-guardar", action="store_true",
                    help="(28-10) no escribir edit/contraste_zonas.json (medir algo ajeno sin dejar archivos)")
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():
        try:
            import tanda_nombre as _TN
            tdir = _TN.dl_dir(a.tanda)
        except Exception:  # noqa: BLE001
            pass
    if not tdir.is_dir():
        print(f"cartel_contraste {a.tanda} {a.pieza}: ROJO - no encuentro la carpeta de la tanda ({tdir})")
        return 1
    kw = {}
    if a.video or a.no_guardar:              # (el test simula medir_pieza con la firma vieja)
        kw = {"video": a.video, "guardar": not a.no_guardar}
    res = medir_pieza(tdir, a.pieza, a.minimo, **kw)
    sombra = res.get("avisos_sombra") or []
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
        return 1 if res["rojo"] else 0
    if not res["textos"]:
        msg = "; ".join(res["avisos"]) or "sin cartel (no aplica)"
        for av in sombra:
            print(f"   ~ {av}")
        print(f"cartel_contraste {tdir.name} {a.pieza}: OK - {msg}" + (f" · {len(sombra)} aviso(s) de SOMBRA DE MÁS" if sombra else ""))
        return 0
    for r in res["textos"]:
        donde = f" · tercio {r['tercio']} · {r['color']}" if r.get("tercio") else ""
        print(f"{'ROJO' if r['rojo'] else 'ok  '} {r['nombre']} {r['t0']:.2f}-{r['t1']:.2f}s «{r['texto'][:40].replace(chr(10), ' / ')}»"
              + (" [eventual]" if r.get("eventual") else "") + donde
              + (f" · mínimo {r['minimo']:g}:1 ({r.get('minimo_por')})" if r.get("minimo") is not None else ""))
        for f in r["filas"]:
            print(f"     {f}")
        if r.get("salida"):
            print(f"     → salida: {r['salida']}")
        if r.get("salida_sombra"):
            print(f"     → sin la sombra de más: {r['salida_sombra']}")
    for av in res["avisos"]:
        print(f"   ~ {av}")
    for av in sombra:
        print(f"   ~ {av}")
    n_r = sum(r["rojo"] for r in res["textos"])
    rojos = [r for r in res["textos"] if r["rojo"]]
    salida = (SALIDA_EVENTUAL if all(r.get("eventual") for r in rojos) else
              SALIDA_CARTEL if not any(r.get("eventual") for r in rojos) else
              f"cartel: {SALIDA_CARTEL} · {SALIDA_EVENTUAL}") if rojos else (
        SALIDA_CARTEL if not res["textos"] or any(not r.get("eventual") for r in res["textos"])
        else "eventual: la nube estándar de su tercio, sin caja")       # verde y todo eventual: no sugerir caja
    print(f"cartel_contraste {tdir.name} {a.pieza}: {'ROJO' if n_r else 'OK'} ({len(res['textos'])} texto(s), {n_r} en rojo; "
          f"mínimo {a.minimo:g}:1, cartel grande (mayúscula ≥ {CAP_GRANDE:.0f} px) {min(a.minimo, MINIMO_GRANDE):g}:1; "
          f"salida: {salida})" + (f" · {len(sombra)} aviso(s) de SOMBRA DE MÁS (no es rojo)" if sombra else ""))
    return 1 if n_r else 0


if __name__ == "__main__":
    sys.exit(main())
