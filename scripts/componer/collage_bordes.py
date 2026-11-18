# -*- coding: utf-8 -*-
"""collage_bordes.py — COLLAGE POLAROID AGRUPADO: imágenes chicas con marco blanco que se ACUMULAN en UN grupo pegado a la
cabeza/sub, en TRIÁNGULO INVERTIDO como la ref 37, cada una EN la palabra que la nombra (XCEPTION 17-11, P9 + P9b: I02 + giro 1-2° de
I01; fichas 37 R5/R8 · 33 R3/R12; reglas/BROLL.md § COLLAGE / VARIOS INSERTS A LA VEZ = agrupados ALREDEDOR DE ALGO). Regla 17-11
(Leandro): entra POR LO QUE SE DICE, nunca por cadencia ni cantidad: cada imagen lleva `por` = las palabras TEXTUALES del guión que
la nombran. No hay «una imagen cada N s» ni «N imágenes»: el que lee el guión elige qué palabras piden foto.

    python -P scripts/componer/collage_bordes.py <edit/> [--img IMG "PALABRAS[#n]"]... [--ancho 22] [--entrada pop|resorte|sube|seco]
        [--cerca cabeza|producto|sub] [--dura frase|corte|<s>] [--video <edit>/final.mp4] [--sin-medir] [--probar] [--out <edit>/stickers.json]
    python -P scripts/componer/collage_bordes.py <edit/> --aplicar --video IN.mp4 --out-video OUT.mp4 [--forzar]

Sin --img lee `_edicion.json[adN].collage`: [{"img": "oreja", "por": "oído sensible", "n"?, "ancho"?, "rot"?, "cerca"?}] = UN collage;
[[…], […]] = varios. IMG = nombre de `recursos/emoji3d/` o la ruta de una imagen (.png/.jpg/.webp). --img pisa _edicion.json.

Qué hace: resuelve cada ancla contra timeline.json (no está → ERROR con parecidas · repetida → ERROR con candidatas, «texto#n»); cada
imagen entra a la grilla EN su palabra y se queda; salen TODAS juntas, seco, al fin de la oración de la última ancla (`--dura frase`,
default) o cuando se corta el a-roll full (`corte`: b-roll/insert = «se limpian en cada cambio de escena», 33 R3), y nunca pasan del
a-roll full: un ancla bajo b-roll/insert → ERROR · un collage que cruza un b-roll → ERROR «partilo en dos».
AGRUPADO (Leandro 17-11 «alrededor de algo para no estirar la mirada… orden»): las imágenes de un collage van JUNTAS en la forma de
la ref 37 (`decisiones/collage.json`, medida con su ficha): zigzag arriba · abajo · arriba… = con 3, TRIÁNGULO INVERTIDO (la 2.ª abajo
ENTRE las otras dos); cada una se monta APENAS sobre la anterior por el lado (`solape`), la de abajo baja `baja` × el alto, y en cada
fila la de la IZQUIERDA va un poco MÁS ALTA (`desnivel`: «no es perfecto»); las más nuevas encima. CENTRADO EN X (Leandro 17-11
«el collage va centrado en X», `centrado_x`): la caja del GRUPO entero va con su centro en x = W/2; sólo se elige la Y. DÓNDE (Leandro
17-11 P9d «preferible que estén cerca sin dejar espacios muy grandes… lo más viable es ponerlos justo debajo del subtítulo aunque
tape por un momento el frasco»): `cerca` cabeza (default = la PILA de lectura cabeza+cuello medida y sub/texto quemado, BROLL.md
§ Insert PEGADO) o sub → el grupo va JUSTO DEBAJO del último de la pila (el sub, si va debajo de la cabeza), pegado a
`pegado_aire_px` (≈35 px); producto → pegado al frasco. TAMAÑO: `ancho_pct` 22 % por defecto; si no entra debajo, todas de a 1 % más
chicas hasta `ancho_min` 17 % = el MÍNIMO (Leandro: «ese sí que es el mínimo»; AVISO achicada), nunca menos; si ni al 17 % entra
debajo, recién ahí la alternativa más cercana: pegado en otro lado de la pila (AVISO no entra debajo) o el de menor hueco (AVISO
hueco); NUNCA se corre de costado; si no entra en ningún lado → ERROR. Libre = no toca la CABEZA+CUELLO
(espacio_insert.medir_persona: rembg + YuNet, cache `<edit>/_cabeza_cuello.json`), la cara (YuNet), el texto quemado ni otro
elemento de stickers.json, con los márgenes de emoji_sticker.ubicar (la misma regla, para un grupo). El PRODUCTO/frasco (YOLO) y las
manos NO son obstáculo (P9d: «ese gotero Mentra ya se ve en la mayor parte del video»), salvo con `cerca` producto. Las 4 esquinas
dispersas (ref 33) quedan FUERA. Sin video → AVISO «no medí» y va a `zona_sin_medir` (37 R8).
Cuerpo = polaroid: card_redonda.tarjeta (marco blanco) + card_redonda.rotar (± `rot_grados` alternado); un PNG con transparencia
(emoji 3D) se arma como foto sobre `fondo_alfa`. Entrada pop 4 cuadros desde 0 (overlay_pop de entradas.json) DESDE SU ESQUINA (37 R8:
la 1.ª desde la que mira a la cabeza/elemento, cada siguiente desde la que mira a la anterior); sombra de stickers.json.
Escribe `<edit>/stickers/collage….mov` (ProRes 4444 con alfa) y FUSIONA `<edit>/stickers.json` (regenera sólo sus entradas `_por`
collage_bordes; las de emoji_sticker y chip_pildora quedan), cada una con `post_fx` (paso `overlay_card`) para el coordinador.
AVISOS: dos anclas del collage a < `pegadas_s` (0,5 s) · un elemento de OTRA herramienta a < 2 s (anti_spam_s, como P3).
`--aplicar` = emoji_sticker.aplicar (overlay_alfa.py con TODAS las entradas de stickers.json). Exit 0 ok · 2 error (no escribe nada).

Forma copiada de: `cards_escalonadas.py` (lista de imágenes con su lugar y su t0: entran escalonadas y quedan hasta un t1 común) ·
`emoji_sticker.py` (tiempos a la grilla, Medidor, lienzo/cuadros ProRes, fusión por `_por`, --aplicar: TODO
importado, no copiado; el recorrido `correr` es el suyo con tiempos de collage; `lugar_grupo` = la regla de choque de ES.ubicar
—holgura < margen— llevada a un grupo) · `card_redonda.py` (tarjeta con marco + rotar) · `comun/anclas.py` (anclas `por`/#n compartidas, fix 7 XC 17-11) · `zoom_palabra.py` (a-roll full =
huecos_broll.cobertura + ventanas_insert). Medidas: decisiones/collage.json (ref 37) + stickers.json.
"""
import argparse
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

AQUI = Path(__file__).resolve().parent
for _d in (AQUI, AQUI.parent, AQUI.parent / "comun"):
    if str(_d) not in sys.path:
        sys.path.insert(0, str(_d))
import card_redonda as CR  # noqa: E402
import emoji_sticker as ES  # noqa: E402  (tiempos · Medidor · ubicar · lienzo · cuadros · plan · aplicar)
import anclas as AN  # noqa: E402  (fix 7 XC 17-11: anclas compartidas — partir_por · resolver · ErrorAncla; el MISMO módulo que zoom_palabra)
from comun import decisiones as D  # noqa: E402
from comun import entradas as EN  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

POR = "collage_bordes"
CFG = D.leer("collage")
ZP, HB = ES.ZP, ES.ZP.HB
W, H, EPS = ES.W, ES.H, ES.EPS
ErrorAncla = AN.ErrorAncla
IMAGENES = (".png", ".jpg", ".jpeg", ".webp")


def tag(el):
    return f"«{el['por']}{'#' + str(el['n']) if el['n'] else ''}»"


def imagen(nombre):
    p = Path(str(nombre))
    if p.suffix.lower() in IMAGENES and p.exists():
        return p
    return ES.emoji_png(nombre)          # nombre de recursos/emoji3d (o ERROR con la lista)


# ---------------------------------------------------------------- pedido
def collages_de(a, ed):
    """[[imagen…]…]: cada lista = UN collage. --img pisa _edicion.json[adN].collage."""
    if a.img:
        crudos = [[{"img": im, "por": por} for im, por in a.img]]
    else:
        c = ed.get("collage") or []
        if isinstance(c, dict):
            c = [c]
        crudos = c if c and all(isinstance(x, list) for x in c) else ([c] if c else [])
    out = []
    for kc, items in enumerate(crudos, 1):
        nom = f"collage {kc}" if len(crudos) > 1 else "collage"
        if len(items) > CFG["max"]:
            raise ErrorAncla(f"{nom}: {len(items)} imágenes (I02: hasta {CFG['max']} a la vez): partilo en dos collages")
        els = []
        for k, c in enumerate(items, 1):
            c = dict(c) if isinstance(c, dict) else {}
            por, n = AN.partir_por(c.get("por"), c.get("n"))
            if not por:
                raise ErrorAncla(f"{nom}, imagen {k}: sin `por` (cada imagen lleva las palabras que la nombran; sin palabra = sin imagen)"
                                 + (" — la clave es `por`, no `en`" if c.get("en") else ""))
            if not c.get("img"):
                raise ErrorAncla(f"«{por}»: sin `img` (nombre de {ES.CFG['sticker']['carpeta']}/ o la ruta de una imagen)")
            png = imagen(c["img"])
            try:
                ancho = float(c.get("ancho", a.ancho if a.ancho is not None else CFG["ancho_pct"]))
                rot = None if c.get("rot") is None else float(c["rot"])
            except (TypeError, ValueError):
                raise ErrorAncla(f"«{por}»: ancho/rot no son números")
            if not CFG["ancho_min"] - EPS <= ancho <= CFG["ancho_max"] + EPS:
                raise ErrorAncla(f"«{por}»: ancho {ancho:g} % fuera de {CFG['ancho_min']}-{CFG['ancho_max']} % (Leandro 17-11: "
                                 f"{CFG['ancho_min']} % es el MÍNIMO; ref 37 hasta {CFG['ancho_max']} %)")
            cerca = validar_cerca(a.cerca or c.get("cerca"))
            els.append({"por": por, "n": n, "png": png, "img": str(c["img"]), "ancho": ancho, "rot": rot, "cerca": cerca})
        out.append(els)
    return out


CERCAS = ("cabeza", "producto", "sub", "cuerpo")


def validar_cerca(c):
    if c is None:
        return None
    if c not in CERCAS:
        raise ErrorAncla(f"cerca {c!r}: {' | '.join(CERCAS)}")
    return c


def validar_dura(d):
    if d in ("frase", "corte"):
        return d
    try:
        x = float(d)
    except (TypeError, ValueError):
        raise ErrorAncla(f"dura {d!r}: frase | corte | segundos")
    if x <= 0:
        raise ErrorAncla(f"dura {x:g} ≤ 0")
    return x


# ---------------------------------------------------------------- tiempos: en la palabra, salen juntas, sólo sobre a-roll full
def a_roll_full(E, fin, pre):
    """(tramos de a-roll full, lo tapado) en tiempo del a-roll: lo mismo que mira zoom_palabra (b-roll, split, PIP, inserts)."""
    tapado = HB.cobertura(E) + ZP.ventanas_insert(E, pre)
    return HB.tramos_aroll_full(tapado, fin), tapado


def que_tapa(tapado, t):
    return next((q for a0, b0, q in tapado if a0 - EPS <= t <= b0 + EPS), "b-roll/insert")


def plan(els, P, tramos, tapado, dura, errores):
    """([(t0, el)] por orden de entrada, t1 común) en tiempo del a-roll, a la grilla; None si hubo errores (anotados)."""
    words, fps, fin = P["words"], P["fps"], P["fin"]
    res = []
    for el in els:
        try:
            i0, i1 = AN.resolver(words, el["por"], el["n"])
        except ErrorAncla as e:
            errores.append(f"{tag(el)}: {e}")
            continue
        t0 = ES.grilla(float(words[i0]["s"]), fps)
        tr = next(((s0, s1) for s0, s1 in tramos if s0 - EPS <= t0 < s1 - EPS), None)
        if tr is None:
            errores.append(f"{tag(el)} ({t0:.2f} s) cae bajo {que_tapa(tapado, t0)}: el collage va sobre a-roll full")
            continue
        res.append((t0, i0, i1, tr, el))
    if len(res) < len(els):
        return None
    res.sort(key=lambda r: r[0])
    otro = next((r for r in res if r[3] != res[0][3]), None)
    if otro:
        corte = res[0][3][1]
        errores.append(f"{tag(res[0][4])} ({res[0][0]:.2f} s) y {tag(otro[4])} ({otro[0]:.2f} s): entre las dos se corta el a-roll a "
                       f"{corte:.2f} s ({que_tapa(tapado, corte)}): partilo en dos collages")
        return None
    t_ult, i0, i1, (_s0, s1), el_ult = res[-1]
    corte = math.floor(min(s1, fin) * fps + EPS) / fps
    try:
        if dura == "corte":
            t1 = corte
        elif dura == "frase":
            t1 = ES.tiempos(words, i0, i1, {"retraso": 0.0, "dura": "frase"}, fps, fin)[1]
        else:
            t1 = t_ult + float(dura)
    except ErrorAncla as e:
        errores.append(f"{tag(el_ult)}: {e}")
        return None
    t1 = min(ES.grilla(t1, fps), corte)
    if t1 - t_ult < 0.3 - EPS:
        errores.append(f"{tag(el_ult)}: entra a {t_ult:.2f} s y el a-roll full se corta a {corte:.2f} s: queda < 0,3 s en pantalla")
        return None
    return [(r[0], r[4]) for r in res], t1


# ---------------------------------------------------------------- medir la cabeza+cuello (centro libre)
def cabeza(P, a, desde, hasta):
    """((x0, top, x1, cuello), aviso) en px de 1080x1920, medida con espacio_insert.medir_persona en [desde, hasta] del video
    (rembg + YuNet; cache <edit>/_cabeza_cuello.json, la misma de los inserts); (None, aviso) si no se pudo."""
    if a.sin_medir:
        return None, "cabeza+cuello sin medir (--sin-medir): revisá la MUESTRA"
    v = Path(a.video) if a.video else P["E"] / "final.mp4"
    if not v.exists():
        return None, f"cabeza+cuello sin medir (no existe {v})"
    antes = list(sys.path)
    try:
        import espacio_insert as EI
        r = EI.medir_persona(v, desde, hasta, edit=P["E"])
    except Exception as e:  # noqa: BLE001
        return None, f"cabeza+cuello sin medir ({str(e)[:90]})"
    finally:
        sys.path[:] = antes
    if not r:
        return None, f"cabeza+cuello sin medir: no se ve una persona entre {desde:.2f} y {hasta:.2f} s"
    return (int(r["x0"]), int(r["top"]), int(r["x1"]), int(r["cuello"])), ""


# ---------------------------------------------------------------- cuerpo: polaroid
def foto(png):
    """La imagen como FOTO opaca: con transparencia (emoji 3D) → centrada sobre `fondo_alfa` con `aire` por lado; opaca → tal cual."""
    im = Image.open(png).convert("RGBA")
    al = im.getchannel("A")
    if al.getextrema()[0] >= 250:
        return im.convert("RGB")
    im = im.crop(al.getbbox())
    lado = int(round(max(im.size) / (1.0 - 2.0 * float(CFG["aire"]))))
    f = Image.new("RGBA", (lado, lado), tuple(CFG["fondo_alfa"]) + (255,))
    f.alpha_composite(im, ((lado - im.width) // 2, (lado - im.height) // 2))
    return f.convert("RGB")


def polaroid(el, rot, ancho):
    ft = foto(el["png"])
    px = int(round(ancho / 100.0 * W))
    adentro = px - 2 * int(CFG["marco_px"])
    avisos = [f"la imagen mide {ft.width} px y va a {adentro} px (×{adentro / ft.width:.1f}): se ve blanda"] if adentro > 1.3 * ft.width else []
    card, _ = CR.tarjeta(ft, px, int(CFG["radio_px"]), None, int(CFG["marco_px"]))
    return (CR.rotar(card, rot) if rot else card), avisos


# ---------------------------------------------------------------- AGRUPADO: la forma de la ref 37 y dónde va el grupo
def forma(sizes, espejo=False):
    """[(x, y)] de cada cuerpo (w, h), por orden de entrada, relativas a la caja del grupo: zigzag arriba · abajo · arriba… (con 3 =
    TRIÁNGULO INVERTIDO de la ref 37). Cada una se monta `solape` × la más angosta sobre la anterior; la fila de abajo baja `baja` × el
    alto de la 1.ª; en cada fila la de la IZQUIERDA va `desnivel` × ese alto MÁS ALTA que la de su derecha (Leandro 17-11: «este
    triángulo no es perfecto, la de la izquierda está un poco más elevada»). espejo = crece hacia la izquierda (la 1.ª a la derecha):
    el desnivel sigue siendo por la izquierda."""
    sol, hb = float(CFG["solape"]), sizes[0][1]
    xs = [0]
    for (w0, _), (w1, _) in zip(sizes, sizes[1:]):
        xs.append(xs[-1] + w0 - int(round(sol * min(w0, w1))))
    if espejo:
        total = xs[-1] + sizes[-1][0]
        xs = [total - x - w for x, (w, _) in zip(xs, sizes)]
    ys = [0] * len(sizes)
    for fila in (0, 1):
        for j, k in enumerate(sorted((k for k in range(len(sizes)) if k % 2 == fila), key=lambda k: xs[k])):
            ys[k] = int(round((fila * float(CFG["baja"]) + j * float(CFG["desnivel"])) * hb))
    return [(x - min(xs), y - min(ys)) for x, y in zip(xs, ys)]


def lugar_grupo(sizes, rel, obst_k, anclas, centro, paso, centrado=True, debajo=True):
    """El mejor origen (gx, gy) del grupo en una grilla de `paso` px, o None. obst_k[k] = [(qué, caja, margen)] que la imagen k no
    puede tocar: la regla de ES.ubicar (holgura < margen = toca) → cada obstáculo prohíbe un rectángulo abierto de orígenes.
    `centrado` (Leandro 17-11 «el collage va centrado en X»): una sola columna, gx = (W − GW)/2 → sólo se elige la Y.
    Nivel 0 = libre, pegado (hueco a la ancla más cercana ≤ pegado_px) y, con `debajo`, DEBAJO del último de la pila (Leandro P9d
    «justo debajo del subtítulo») · 1 = pegado en otro lado · 2 = suelto. En 0 y 1 manda el hueco más cerca de `pegado_aire_px`
    (≈35 px, § Insert PEGADO) y después la distancia a `centro`; en 2, el menor hueco.
    → {"gx", "gy", "hueco", "pegado", "nivel", "clave", "caja", "estorban": [qué estorba en la zona ideal], "libre": bool}"""
    mb = int(ES.CFG["margen_borde"])
    GW = max(x + w for (x, _), (w, _) in zip(rel, sizes))
    GH = max(y + h for (_, y), (_, h) in zip(rel, sizes))
    if GW > W - 2 * mb or GH > H - 2 * mb:
        return None
    gxs = np.array([int(round((W - GW) / 2.0))]) if centrado else np.arange(mb, W - mb - GW + 1, paso)
    gys = np.arange(mb, H - mb - GH + 1, paso)
    GX, GY = np.meshgrid(gxs, gys)
    if anclas:
        hu = np.full(GX.shape, np.inf)
        for c in anclas:
            dx = np.maximum(np.maximum(c[0] - (GX + GW), GX - c[2]), 0)
            dy = np.maximum(np.maximum(c[1] - (GY + GH), GY - c[3]), 0)
            hu = np.minimum(hu, np.hypot(dx, dy))
    else:
        hu = np.zeros(GX.shape)
    cerca = hu <= float(CFG["pegado_px"]) + EPS
    bajo = GY >= max(c[3] for c in anclas) - EPS if (debajo and anclas) else np.ones(GX.shape, bool)
    ideal = cerca & bajo
    libre = np.ones(GX.shape, bool)
    estorban = set()
    for k, ((rx, ry), (w, h)) in enumerate(zip(rel, sizes)):
        for que, c, m in obst_k[k]:
            i0 = int(np.searchsorted(gxs, c[0] - m - rx - w + EPS, "right"))
            i1 = int(np.searchsorted(gxs, c[2] + m - rx - EPS, "left"))
            j0 = int(np.searchsorted(gys, c[1] - m - ry - h + EPS, "right"))
            j1 = int(np.searchsorted(gys, c[3] + m - ry - EPS, "left"))
            if i0 < i1 and j0 < j1:
                libre[j0:j1, i0:i1] = False
                if ideal[j0:j1, i0:i1].any():
                    estorban.add(que)
    if not libre.any():
        return {"libre": False, "estorban": sorted(estorban)}
    d = np.hypot(GX + GW / 2.0 - centro[0], GY + GH / 2.0 - centro[1])
    nivel = np.where(ideal, 0, np.where(cerca, 1, 2))
    clave = np.where(nivel < 2, np.abs(hu - float(CFG["pegado_aire_px"])), hu)
    j, i = np.unravel_index(int(np.argmin(np.where(libre, nivel * 1e9 + clave * 1e4 + d, np.inf))), d.shape)
    gx, gy = int(gxs[i]), int(gys[j])
    return {"libre": True, "gx": gx, "gy": gy, "hueco": float(hu[j, i]), "pegado": bool(cerca[j, i]), "nivel": int(nivel[j, i]),
            "clave": float(clave[j, i]), "dist": float(d[j, i]), "caja": [gx, gy, gx + GW, gy + GH], "estorban": sorted(estorban)}


def union(cajas):
    return (min(c[0] for c in cajas), min(c[1] for c in cajas), max(c[2] for c in cajas), max(c[3] for c in cajas))


def centro_caja(c):
    return ((c[0] + c[2]) / 2.0, (c[1] + c[3]) / 2.0)


def anclas_de(cerca, med, cab, desde, hasta):
    """(anclas [caja], centro (x, y), nombre, aviso) del elemento alrededor del cual va el grupo."""
    vistos = med.obstaculos(desde, hasta)[0] if med else []

    def de(*q):
        return [tuple(c) for _t, n, c, _m in vistos if n in q]
    aviso = ""
    if cerca == "cuerpo":
        aviso, cerca = "cerca «cuerpo»: el cuerpo no está medido (sólo cabeza+cuello) → va pegado a la cabeza", "cabeza"
    if cerca in ("producto", "sub"):
        an = de("el producto") if cerca == "producto" else de("el texto quemado")
        if an:
            return an, centro_caja(union(an)), f"el {cerca}", aviso
        aviso, cerca = f"cerca «{cerca}»: no medí {'el producto' if cerca == 'producto' else 'texto quemado'} → va pegado a la cabeza", "cabeza"
    cabez = [tuple(cab)] if cab else de("la cara", "el cuello")
    texto = de("el texto quemado")
    an = cabez + texto
    if cabez:
        return an, centro_caja(union(cabez)), "la cabeza+cuello" + (" / el sub" if texto else ""), aviso
    if texto:
        return an, centro_caja(union(texto)), "el sub", aviso
    z = CFG["zona_sin_medir"]
    return [], (W * (z[0] + z[2]) / 2.0, H * (z[1] + z[3]) / 2.0), "la zona 37 R8 (sin medir)", aviso


ESQUINAS = {(0, 0): "sup-izq", (1, 0): "sup-der", (0, 1): "inf-izq", (1, 1): "inf-der"}


def esquina(caja, hacia):
    """(nombre, (x, y)): la esquina de `caja` más cerca del punto `hacia` (por ahí ENTRA: 37 R8 «pop desde su esquina»)."""
    i = 1 if hacia[0] > (caja[0] + caja[2]) / 2.0 else 0
    j = 1 if hacia[1] > (caja[1] + caja[3]) / 2.0 else 0
    return ESQUINAS[(i, j)], (caja[2] if i else caja[0], caja[3] if j else caja[1])


def ubicar_grupo(items, med, cab, desde_c, hasta, otros, cerca, pre, fps):
    """Ubica el collage ENTERO (forma de la ref 37) → (imgs [{cuerpo, bx, by, ancho, rot, desde, fila, esquina, av}], grupo, avisos).
    Centrado en X (`centrado_x`), JUSTO DEBAJO del último de la pila (cabeza/sub). Todas al ancho pedido (22 %); si el grupo no entra
    ahí, todas de a 1 % más chicas hasta ancho_min = 17 % (el MÍNIMO, AVISO achicada); ni así → la alternativa más cercana: pegado en
    otro lado (AVISO no entra debajo) o el menor hueco, al ancho más grande (AVISO hueco); nunca de costado; no entra en ningún lado →
    ErrorAncla con lo que tapa. El producto NO es obstáculo (P9d), salvo con cerca «producto»."""
    N = len(items)
    desdes = [ES.grilla(t0 + pre, fps) for t0, _ in items]
    rots = [el["rot"] if el["rot"] is not None else float(CFG["rot_grados"]) * (-1 if k % 2 == 0 else 1) for k, (_, el) in enumerate(items)]
    mg_el = float(ES.CFG["obstaculos"]["elemento_margen"])
    obst_k = []
    con_prod = cerca == "producto"     # P9d: el frasco NO es obstáculo («aunque tape por un momento el frasco»)
    for d in desdes:
        o = [(q, tuple(c), float(m)) for _t, q, c, m in (med.obstaculos(d, hasta)[0] if med else []) if con_prod or q != "el producto"]
        o += [("la cabeza+cuello", tuple(cab), mg_el)] if cab else []
        o += [(f"el elemento «{x.get('por')}» ({x.get('emoji') or x.get('tipo')})", tuple(x["caja"]), mg_el)
              for x in otros if x.get("caja") and x["desde"] < hasta - EPS and d < x["hasta"] - EPS]
        obst_k.append(o)
    anclas, centro, nombre, aviso = anclas_de(cerca, med, cab, desde_c, hasta)
    avisos = [aviso] if aviso else []
    pedido = [el["ancho"] for _, el in items]
    amin = float(CFG["ancho_min"])
    centrado = bool(CFG.get("centrado_x", True))
    debajo = cerca != "producto"       # la pila de lectura (cabeza+cuello → sub → collage): JUSTO DEBAJO de su último
    elegido, alt, estorban = None, None, None
    s = 0
    while True:
        anchos = [max(amin, a - s) for a in pedido]
        cuerpos = [polaroid(el, r, a) for (_, el), r, a in zip(items, rots, anchos)]
        sizes = [c.size for c, _ in cuerpos]
        vistos = []
        for espejo in (False, True):
            rel = forma(sizes, espejo)
            r = lugar_grupo(sizes, rel, obst_k, anclas, centro, int(CFG["paso_px"]), centrado, debajo)
            if r is not None:
                r.update(espejo=espejo, rel=rel, anchos=anchos, cuerpos=cuerpos)
                vistos.append(r)
        if estorban is None:            # lo que no deja ponerlo en su lugar AL ANCHO PEDIDO (para el AVISO / ERROR)
            estorban = " + ".join(sorted({q for r in vistos for q in r["estorban"]})) or "el borde del cuadro"
        libres = sorted((r for r in vistos if r["libre"]), key=lambda r: (r["nivel"], r["clave"], r["dist"]))
        if libres and libres[0]["nivel"] == 0:
            elegido = libres[0]
            break
        if libres and (alt is None or (libres[0]["nivel"], libres[0]["clave"]) < (alt["nivel"], alt["clave"] - EPS)):
            alt = libres[0]             # la alternativa más cercana; a igual nivel y hueco, la más grande (la de antes)
        if all(a <= amin + EPS for a in anchos):
            break
        s += 1
    cx = " centrado en X" if centrado else ""
    lugar = f"justo debajo de {nombre}" if debajo else f"pegado a {nombre}"
    if elegido is None:
        if alt is None:
            raise ErrorAncla(f"ni al {amin:g} % (el mínimo) entra el grupo de {N}{cx} sin tapar {estorban}")
        elegido = alt
        chico = (f" (achicada a {'/'.join(f'{a:g}' for a in elegido['anchos'])} %, pedido {'/'.join(f'{a:g}' for a in pedido)} %)"
                 if elegido["anchos"] != pedido else "")
        if elegido["nivel"] == 1:
            avisos.append(f"AVISO no entra {lugar}: el grupo{cx} queda pegado a {elegido['hueco']:.0f} px pero no debajo{chico}: "
                          f"ni al {amin:g} % entra ahí sin tapar {estorban}")
        else:
            avisos.append(f"AVISO hueco: el grupo{cx} queda a {elegido['hueco']:.0f} px de {nombre}{chico} (> {CFG['pegado_px']} px, "
                          f"insert_cerca): ni al {amin:g} % entra {lugar} sin tapar {estorban}")
    elif elegido["anchos"] != pedido:
        avisos.append(f"AVISO achicada a {'/'.join(f'{a:g}' for a in elegido['anchos'])} % (pedido {'/'.join(f'{a:g}' for a in pedido)} %, "
                      f"mínimo {amin:g} %): al pedido el grupo{cx} no entra {lugar} sin tapar {estorban}")
    gx, gy = elegido["gx"], elegido["gy"]
    imgs, previo = [], centro
    for k, ((cuerpo, av), (rx, ry), a, r, d) in enumerate(zip(elegido["cuerpos"], elegido["rel"], elegido["anchos"], rots, desdes)):
        bx, by = gx + rx, gy + ry
        caja = (bx, by, bx + cuerpo.width, by + cuerpo.height)
        nom, punto = esquina(caja, previo)
        imgs.append({"cuerpo": cuerpo, "bx": bx, "by": by, "ancho": a, "rot": r, "desde": d, "fila": "abajo" if k % 2 else "arriba",
                     "esquina": nom, "punto": punto, "av": av})
        previo = centro_caja(caja)
    grupo = {"forma": CFG["forma"], "espejo": elegido["espejo"], "caja": elegido["caja"], "cerca": nombre, "centrado_x": centrado,
             "hueco_px": int(round(elegido["hueco"])) if anclas else None}
    return imgs, grupo, avisos


def desde_esquina(gen, sts, punto, centro):
    """Los cuadros de ES.cuadros (que escalan desde el CENTRO) corridos para que el pop CREZCA DESDE `punto` (una esquina del cuerpo
    en reposo, px del cuadro): con escala s el centro va a punto + s·(centro − punto) = se corre (1 − s)·(punto − centro)."""
    for img, st in zip(gen, sts):
        s = float(st["escala"])
        dx, dy = int(round((1 - s) * (punto[0] - centro[0]))), int(round((1 - s) * (punto[1] - centro[1])))
        if dx or dy:
            nuevo = Image.new("RGBA", img.size, (0, 0, 0, 0))
            nuevo.paste(img, (dx, dy))
            img = nuevo
        yield img


# ---------------------------------------------------------------- el recorrido (forma de emoji_sticker.correr)
def correr(P, collages, a):
    E, fps, pre, fin, OUT = P["E"], P["fps"], P["pre"], P["fin"], P["OUT"]
    try:
        dura = validar_dura(a.dura or CFG["dura"])
        entrada = ES.tipo_entrada(a.entrada or CFG["entrada"], "overlay")
    except ErrorAncla as e:
        print(f"!! ERROR {e}")
        return 2
    P0 = ES.leer_plan(OUT)
    propios = [e for e in P0 if e.get("_por") == POR]
    ajenos = [e for e in P0 if e.get("_por") != POR]
    tramos, tapado = a_roll_full(E, fin, pre)
    errores, planes = [], []
    for els in collages:
        pl = plan(els, P, tramos, tapado, dura, errores)
        if pl:
            planes.append(pl)
    if errores:
        print("!! ERROR (no escribo nada):\n" + "\n".join(f"   {x}" for x in errores))
        return 2
    try:
        med, aviso_med = ES.medidor_de(P, a)
    except ErrorAncla as e:
        print(f"!! ERROR {e}")
        return 2
    sombra = ES.CFG["sticker"]["sombra"]
    curva = EN.curva(entrada) if entrada else None
    nuevos, render, avisos = [], [], []
    for kc, (items, t1) in enumerate(planes, 1):
        desde_c, hasta = ES.grilla(items[0][0] + pre, fps), ES.grilla(t1 + pre, fps)
        cab, aviso_cab = cabeza(P, a, desde_c, hasta)
        avisos += [aviso_cab] if aviso_cab else []
        for (ta, ea), (tb, eb) in zip(items, items[1:]):
            if tb - ta < float(CFG["pegadas_s"]) - EPS:
                avisos.append(f"AVISO pegadas: {tag(ea)} y {tag(eb)} entran a {tb - ta:.2f} s (< {CFG['pegadas_s']:g} s, lo más rápido "
                              "medido): se pisan al leerlas; ¿las dos palabras piden foto?")
        cerca = next((el["cerca"] for _, el in items if el.get("cerca")), None) or CFG["cerca"]
        try:
            imgs, grupo, av_g = ubicar_grupo(items, med, cab, desde_c, hasta, ajenos + nuevos, cerca, pre, fps)
        except ErrorAncla as e:
            errores.append(f"collage {kc} ({' · '.join(tag(el) for _, el in items)}): {e}")
            continue
        avisos += av_g
        N = len(items)
        for k, ((t0, el), im) in enumerate(zip(items, imgs)):
            desde, cuerpo, bx, by = im["desde"], im["cuerpo"], im["bx"], im["by"]
            n = int(round((hasta - desde) * fps))
            lz = ES.lienzo(cuerpo.size, bx, by, curva, n, fps, sombra)
            mov = f"collage{kc}-{k + 1}-{Path(el['png']).stem}-{int(round(desde * 1000)):06d}.mov"
            medido = (med.resumen(desde, hasta) if med else aviso_med) + (f" · cabeza+cuello {list(cab)}" if cab else "")
            nota = f"achicada de {el['ancho']:g} a {im['ancho']:g} %" if im["ancho"] != el["ancho"] else ""
            e = {"por": el["por"], **({"n": el["n"]} if el["n"] else {}), "tipo": "collage", "collage": kc, "img": el["img"],
                 "ancho": im["ancho"], **({"ancho_pedido": el["ancho"]} if nota else {}), "rot": im["rot"],
                 "desde": round(desde, 3), "hasta": round(hasta, 3), "pos": f"grupo {k + 1}/{N} {im['fila']}", "grupo": grupo,
                 "caja": [bx, by, bx + cuerpo.width, by + cuerpo.height], "x": lz[0], "y": lz[1], "entrada": entrada or "seco",
                 "esquina": im["esquina"], "cuadros": n, "mov": f"stickers/{mov}", "medido": medido, **({"pos_nota": nota} if nota else {}),
                 "post_fx": {"paso": "overlay_card", "imagen": str((E / "stickers" / mov).resolve()), "desde": round(desde, 3),
                             "hasta": round(hasta, 3), "x": lz[0], "y": lz[1]},
                 "_por": POR}
            nuevos.append(e)
            render.append((e, cuerpo, bx, by, n, lz, im["punto"], im["av"]))
    if errores:
        print("!! ERROR de posición (no escribo nada):\n" + "\n".join(f"   {x}" for x in errores))
        return 2
    sp = float(ES.CFG["anti_spam_s"])
    for o in ajenos:
        cerca = [e for e in nuevos if abs(e["desde"] - o["desde"]) < sp - EPS]
        if cerca:
            avisos.append(f"AVISO spam: «{o.get('por')}» ({o.get('emoji') or o.get('tipo')}) y «{cerca[0]['por']}» (collage) entran a "
                          f"{abs(cerca[0]['desde'] - o['desde']):.2f} s (< {sp:g} s): ¿las dos ideas piden un elemento? (pocos y con motivo)")
    print(f"== {POR} · {E.parent.name} · {len(planes)} collage(s), {len(nuevos)} imagen(es)" + (f"  (⚠ {aviso_med})" if aviso_med else ""))
    for e, *_r, av in render:
        g = e["grupo"]
        print(f"   {e['desde']:7.3f}-{e['hasta']:7.3f}  collage {e['collage']}  {Path(e['img']).stem:<14} {e['pos']:<16} caja {e['caja']}  "
              f"rot {e['rot']:+g}  desde {e['esquina']}  «{e['por']}»  [{e['medido']}]" + (f"  ({e['pos_nota']})" if e.get("pos_nota") else "")
              + (f"\n      grupo {g['caja']} junto a {g['cerca']}" + (f" (hueco {g['hueco_px']} px)" if g["hueco_px"] is not None else "")
                 + (" · centrado en X" if g.get("centrado_x") else "") + (" · espejado" if g["espejo"] else "")
                 if e["pos"].startswith("grupo 1/") else "")
              + "".join(f"\n      ⚠ {x}" for x in av))
    for x in (med.avisos if med else []) + avisos:
        print(f"   ⚠ {x}")
    if a.probar:
        return 0
    (E / "stickers").mkdir(exist_ok=True)
    fade = int(CFG["salida_fade"])
    for e, cuerpo, bx, by, n, lz, punto, _ in render:
        centro = (bx + cuerpo.width / 2.0, by + cuerpo.height / 2.0)
        CR.escribir_mov(desde_esquina(ES.cuadros(cuerpo, bx, by, curva, n, fps, fade, sombra, lz), ES.estados(curva, n, fps), punto, centro),
                        (lz[2], lz[3]), fps, E / e["mov"])
    vivos = {e["mov"] for e in nuevos}
    for e in propios:
        m = E / str(e.get("mov") or "")
        if e.get("mov") and e["mov"] not in vivos and m.parent == E / "stickers" and m.exists():
            m.unlink()
    ES.escribir_plan(OUT, sorted(ajenos + nuevos, key=lambda z: (z["desde"], z.get("_por", ""), str(z.get("por")))))
    print(f"   → {OUT}  (aplicar: collage_bordes.py {E} --aplicar --video IN --out-video OUT · o post_fx `overlay_card` por entrada)")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("edit")
    ap.add_argument("--img", nargs=2, action="append", metavar=("IMG", "POR"),
                    help="imagen (recursos/emoji3d o ruta) + palabras TEXTUALES del guión («texto#n» = n-ésima vez); repetible = UN collage")
    ap.add_argument("--ancho", type=float, help=f"% del ancho del cuadro ({CFG['ancho_min']}-{CFG['ancho_max']}, default {CFG['ancho_pct']})")
    ap.add_argument("--entrada", help="pop (default) | resorte | sube | sube_blur | seco (curvas de entradas.json)")
    ap.add_argument("--cerca", help=f"alrededor de qué va el grupo: {' | '.join(CERCAS)} (default {CFG['cerca']}: cabeza+cuello y sub); "
                                    "pisa la clave `cerca` de _edicion.json")
    ap.add_argument("--dura", help="frase (default: fin de la oración de la última ancla) | corte (hasta el b-roll/insert) | segundos")
    ap.add_argument("--video", help="video a MEDIR (default <edit>/final.mp4, 1080x1920) · con --aplicar: el de entrada")
    ap.add_argument("--sin-medir", action="store_true", help="no mide cabeza/cara/producto/texto (AVISO)")
    ap.add_argument("--out", help="default <edit>/stickers.json (se FUSIONA)")
    ap.add_argument("--probar", action="store_true", help="imprime; no escribe nada (sí puede dejar el cache _cabeza_cuello.json)")
    ap.add_argument("--aplicar", action="store_true", help="pega TODO stickers.json sobre --video → --out-video (overlay_alfa.py)")
    ap.add_argument("--out-video")
    ap.add_argument("--forzar", action="store_true", help="con --aplicar: pisa --out-video si existe")
    a = ap.parse_args()
    try:
        P = ES.cargar(a.edit, a.out)
    except ErrorAncla as e:
        print(f"!! {e}")
        return 2
    if a.aplicar:
        return ES.aplicar(P, a)
    try:
        collages = [c for c in collages_de(a, P["ed"]) if c]
    except ErrorAncla as e:
        print(f"!! ERROR {e}")
        return 2
    if not collages:
        propios = [e for e in ES.leer_plan(P["OUT"]) if e.get("_por") == POR]
        print(f"   sin anclas (ni --img ni _edicion.json[{P['E'].parent.name}].collage) = sin collage: no escribo nada"
              + (f" (⚠ quedan {len(propios)} de antes en stickers.json)" if propios else ""))
        return 0
    if a.img and P["ed"].get("collage"):
        print(f"   (--img pisa a _edicion.json[{P['E'].parent.name}].collage)")
    return correr(P, collages, a)


if __name__ == "__main__":
    sys.exit(main())
