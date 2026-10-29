# -*- coding: utf-8 -*-
"""MEDIDAS de recortes de pantalla (carteles) que pasa Leandro, en LOCAL (29-10, refs de carteles). Sin Claude ni Gemini.
    .venv-voz/Scripts/python.exe medir_imagenes.py <carpeta con iN.png> --base <OUT de prep_refs> [--refs <refs.json>]
        -> <carpeta>/iN.json · <carpeta>/MEDIDAS.md · <carpeta>/recortes/iN_rK.png (un recorte por renglón, para mirar)
1) RENGLONES: OCR RapidOCR; si el detector junta varios renglones en UNA caja gigante (letra gruesa con sombra y renglones
   pegados), esa zona se parte por la proyección horizontal de la tinta y se vuelve a leer franja por franja. Dos cajas a la
   misma altura pero muy separadas (> 2,5 altos) o de alto muy distinto (> 25 %) = ELEMENTOS distintos (badges, etiquetas).
2) BUSCA el texto en el OCR de los videos (<OUT>/vNN/ocr.json): si ≥ 60 % de sus palabras (≥ 2) salen en un cuadro, mide
   sobre ESE cuadro llevado al LIENZO 1080x1920. Si no, mide en PROPORCIONES RELATIVAS (px del recorte):
   por renglón: alto de letra (alto_x = base→mediana de topes; alto_asc = base→topes altos: mayúscula/ascendente) y relativo
   al mayor · ancho de tinta · interlineado (base a base, sólo entre renglones APILADOS) / alto · hueco de tinta · color hex
   de la letra (los píxeles de más contraste: sirve con trazo fino) y de cada palabra · contorno INTERIOR (anillo dentro del
   trazo de otro color) · HALO exterior (anillo afuera de la letra con el contraste opuesto: alcance, desplazamiento que mejor
   calza la forma de la letra, borde duro/suave → «contorno» si es duro y centrado, si no «sombra») · CAJA por elemento
   (zona lisa conexa alrededor de la letra que no llega a 2 bordes: color, padding por lado en px y / alto, radio aprox.).
   La tinta de cada renglón = componentes conexos cuyo centro cae en el núcleo de SU caja OCR (no se mezcla con el vecino).
3) Candidatos de TIPOGRAFÍA: `scripts/verificar/fuente_texto.py --imagen` sobre el recorte de cada renglón (modelo local
   Storia; sólo Google Fonts; < 0,3 = parecido; «ZillaSlabHighlight ~1,0» = no concluyente). La familia la decide quien MIRA.
Mecánico: fondo movido o letras con degradé ensucian la máscara (se marca «fondo movido»)."""
import sys, os, json, re, glob, subprocess, unicodedata, statistics as st
import numpy as np, cv2

REPO = r"C:\Users\user\Downloads\EdicionClaude"
PYV = os.path.join(REPO, ".venv-voz", "Scripts", "python.exe")
LUM = np.array([0.114, 0.587, 0.299], np.float32)


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if c.isalnum())


def hexc(bgr):
    b, g, r = (int(round(v)) for v in bgr)
    return f"#{r:02X}{g:02X}{b:02X}"


def ocr_img(m, im, umbral=0.5):
    r, _ = m(im)
    out = []
    for box, txt, sc in (r or []):
        xs = [p[0] for p in box]; ys = [p[1] for p in box]
        if float(sc) >= umbral and txt.strip():
            out.append([int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys)), txt.strip(), round(float(sc), 2)])
    return out


def _dentro(o, l, tol=2):
    return o[0] >= l[0] - tol and o[2] <= l[2] + tol and o[1] >= l[1] - tol and o[3] <= l[3] + tol


def _frac_dentro(o, l):
    ix = max(0, min(o[2], l[2]) - max(o[0], l[0])); iy = max(0, min(o[3], l[3]) - max(o[1], l[1]))
    return ix * iy / max(1, (o[2] - o[0]) * (o[3] - o[1]))


def _partir(p, a, b, out):
    """corte recursivo en VALLES: el mínimo interior que es ≤ 1/2,5 del pico de cada lado (renglones pegados no llegan a 0)."""
    if b - a < 16:
        out.append((a, b)); return
    best = None
    for y in range(a + 4, b - 4):
        if p[a:y].max() >= 2.5 * p[y] and p[y:b].max() >= 2.5 * p[y] and (best is None or p[y] < p[best]):
            best = y
    if best is None:
        out.append((a, b)); return
    _partir(p, a, best, out); _partir(p, best, b, out)


def _bandas(im, g):
    """franjas horizontales de tinta dentro de la caja gigante g (proyección de los píxeles lejos del color mediano, 3
    umbrales; gana el que da MÁS franjas de ≥ 8 px)."""
    x0, y0, x1, y1 = g[:4]
    cr = im[y0:y1, x0:x1].astype(np.float32)
    d = np.linalg.norm(cr - np.median(cr.reshape(-1, 3), 0), axis=2)
    mejor = []
    for u in (70, 110, 150):
        p = np.convolve((d > u).mean(1), np.ones(3) / 3, "same") + 1e-3
        out = []
        _partir(p, 0, len(p), out)
        out = [(a, b) for a, b in out if b - a >= 8 and p[a:b].max() >= 0.1]
        rec = []
        for a, b in out:   # recorta la franja a las filas con ≥ 30 % de su pico (lo de arriba/abajo es fondo)
            ys = [y for y in range(a, b) if p[y] >= 0.3 * p[a:b].max()]
            rec.append((ys[0], ys[-1] + 1))
        if len(rec) > len(mejor):
            mejor = rec
    return [(y0 + a, y0 + b) for a, b in mejor]


def _coser(subs):
    """une las lecturas (ordenadas por x); si una caja PISA a la anterior, se saca el pedazo repetido («ENSE» + «ENO» →
    «ENSENO»); si no la pisa, va con espacio."""
    out, x1 = "", None
    for s in subs:
        t = s[4]
        k = 0
        if x1 is not None and s[0] < x1:
            k = max([k for k in range(1, min(len(out), len(t)) + 1) if out.endswith(t[:k])] or [0])
        out = (out + t[k:]) if k else (out + " " + t).strip()
        x1 = s[2] if x1 is None else max(x1, s[2])
    return out


def detectar(m, im):
    L = ocr_img(m, im)
    gig = [l for l in L if sum(1 for o in L if o is not l and _dentro(o, l)) >= 2]
    keep = [l for l in L if l not in gig]
    H, W = im.shape[:2]
    nuevos = []
    for g in gig:
        # cada FRANJA es un renglón (el detector falla con letra gruesa + sombra: lee pedazos o nada); su texto = las
        # lecturas cosidas; su ancho = el de las lecturas, o el de la tinta si no leyó nada
        for b0, b1 in _bandas(im, g):
            a0, a1 = max(0, b0 - 4), min(H, b1 + 4)
            sub = sorted(ocr_img(m, im[a0:a1, g[0]:g[2]], 0.3), key=lambda s: s[0])
            if sub:
                nuevos.append([g[0] + min(s[0] for s in sub), b0, g[0] + max(s[2] for s in sub), b1,
                               _coser(sub), min(s[5] for s in sub)])
            else:
                cr = im[b0:b1, g[0]:g[2]].astype(np.float32)
                d = np.linalg.norm(cr - np.median(cr.reshape(-1, 3), 0), axis=2) > 110
                xs = np.nonzero(d.sum(0) >= 2)[0]
                if len(xs):
                    nuevos.append([g[0] + int(xs[0]), b0, g[0] + int(xs[-1]) + 1, b1, "?", 0.0])
    if nuevos:
        keep = [l for l in keep if not any(_frac_dentro(l, n) >= 0.8 for n in nuevos)]
        keep += [n for n in nuevos if not any(_frac_dentro(n, l) >= 0.8 for l in keep)]
    return keep, bool(gig)


def renglones(lines):
    """junta cajas OCR del mismo renglón (solape vertical ≥ 50 % de la más baja), salvo que estén a > 2,5 altos de distancia
    o su alto difiera > 25 % (= elementos distintos a la misma altura)."""
    rows = []
    for l in sorted(lines, key=lambda l: (l[0], (l[1] + l[3]) / 2)):
        hl = l[3] - l[1]
        for r in rows:
            a0, a1 = max(r["y0"], l[1]), min(r["y1"], l[3])
            hr = st.median([c[3] - c[1] for c in r["cajas"]])
            gap = l[0] - max(c[2] for c in r["cajas"])
            if (a1 - a0 >= 0.5 * min(r["y1"] - r["y0"], hl) and gap <= 2.5 * max(hl, hr)
                    and abs(hl - hr) <= 0.25 * max(hl, hr)):
                r["cajas"].append(l)
                r["y0"], r["y1"] = min(r["y0"], l[1]), max(r["y1"], l[3])
                break
        else:
            rows.append({"y0": l[1], "y1": l[3], "cajas": [l]})
    for r in rows:
        r["cajas"].sort(key=lambda l: l[0])
        r["x0"], r["x1"] = min(l[0] for l in r["cajas"]), max(l[2] for l in r["cajas"])
        r["texto"] = " ".join(l[4] for l in r["cajas"])
    return sorted(rows, key=lambda r: (r["y0"], r["x0"]))


def _duenio(rows, cy, cx):
    """índice del renglón dueño de un componente con centro (cy, cx): el que tiene ese centro en el NÚCLEO de su caja (20 %
    adentro arriba y abajo); si ninguno, la caja (ampliada 25 %) con el centro más cerca."""
    cand = []
    for j, r in enumerate(rows):
        h = r["y1"] - r["y0"]
        if r["x0"] - 0.5 * h <= cx <= r["x1"] + 0.5 * h:
            if r["y0"] + 0.2 * h <= cy <= r["y1"] - 0.2 * h:
                cand.append((abs(cy - (r["y0"] + r["y1"]) / 2), 0, j))
            elif r["y0"] - 0.25 * h <= cy <= r["y1"] + 0.25 * h:
                cand.append((abs(cy - (r["y0"] + r["y1"]) / 2), 1, j))
    return min(cand, key=lambda c: (c[1], c[0]))[2] if cand else None


def _comp_duenio(rows, mk, x0, y0):
    """componentes de mk con su dueño (índice de renglón o None): centro en el núcleo de una caja OCR Y caja del componente
    dentro de esa caja OCR ampliada 0,4 alto (un fondo grande que pasa por debajo de la letra no es de nadie)."""
    n, lab, stats, cents = cv2.connectedComponentsWithStats(mk.astype(np.uint8), 8)
    out = []
    for k in range(1, n):
        sx, sy, sw, sh_, area = stats[k]
        if area < 4:
            continue
        j = _duenio(rows, cents[k][1] + y0, cents[k][0] + x0)
        if j is not None:
            r = rows[j]; e = 0.4 * (r["y1"] - r["y0"])
            if not (sx + x0 >= r["x0"] - e and sx + sw + x0 <= r["x1"] + e and sy + y0 >= r["y0"] - e
                    and sy + sh_ + y0 <= r["y1"] + e):
                j = None
        out.append((k, j, area))
    return lab, out


def _tinta_kmeans(cr, bg, rows, i, x0, y0):
    """k-means 4 (Lab) y se queda con los grupos que son LETRA: ≥ 40 % de sus píxeles (sin contar lo que toca el borde del
    recorte) en componentes con dueño, ≥ 20 px del renglón i, color ≠ fondo (> 40) y que no son el HALO de otro grupo
    (≥ 35 % de su borde pegado a ese otro y trazo más fino: sombra, contorno, antialias). Varios colores de letra (blanco +
    amarillo) quedan juntos."""
    r = rows[i]
    area_caja = max(1, (r["x1"] - r["x0"]) * (r["y1"] - r["y0"]))
    lab8 = cv2.cvtColor(cr.astype(np.uint8), cv2.COLOR_BGR2Lab).reshape(-1, 3).astype(np.float32)
    _, km, cen = cv2.kmeans(lab8, 4, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 3,
                            cv2.KMEANS_PP_CENTERS)
    km = km.reshape(cr.shape[:2])
    # anillo AFUERA de la caja OCR (ampliada 0,2 alto): el grupo que lo domina (sin contar letras con dueño) es FONDO,
    # y con él se van los huecos de la letra (o, a, d) que tienen su color
    h = r["y1"] - r["y0"]; e = int(0.2 * h) + 1
    anillo = np.ones(km.shape, bool)
    anillo[max(0, r["y0"] - y0 - e):max(0, r["y1"] - y0 + e), max(0, r["x0"] - x0 - e):max(0, r["x1"] - x0 + e)] = False
    cand, fondo = {}, []
    for k in range(4):
        mk = (km == k)
        if mk.sum() < 20:
            continue
        col = np.median(cr[mk], 0)
        if np.linalg.norm(col - bg) <= 40:
            fondo.append(k); continue
        lab, comps = _comp_duenio(rows, mk, x0, y0)
        con_duenio = np.isin(lab, [kk for kk, j, a in comps if j is not None])
        if anillo.any() and (mk & anillo & ~con_duenio).sum() / anillo.sum() >= 0.15:
            fondo.append(k); continue
        borde_ids = set(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]).tolist())
        den = sum(a for kk, j, a in comps if kk not in borde_ids)
        con = sum(a for kk, j, a in comps if j is not None and kk not in borde_ids)
        mio = [kk for kk, j, a in comps if j == i]
        mio_px = sum(a for kk, j, a in comps if j == i)
        if den and con / den >= 0.4 and mio_px >= max(20, 0.004 * area_caja):
            pm = np.isin(lab, mio)
            dt = cv2.distanceTransform(pm.astype(np.uint8), cv2.DIST_L2, 3)
            cand[k] = {"propio": pm, "todo": con_duenio, "grosor": float(dt[pm].mean()), "col": col, "px": int(pm.sum())}
    # fondo LOCAL = el grupo de fondo que más ocupa DENTRO de la caja OCR (la pastilla, la caja), no el borde del recorte
    dentro = ~anillo
    bgl = bg
    if fondo:
        kf = max(fondo, key=lambda k: int(((km == k) & dentro).sum()))
        if ((km == kf) & dentro).any():
            bgl = np.median(cr[(km == kf) & dentro], 0)
    for k in cand:
        cand[k]["contraste"] = float(np.linalg.norm(cand[k]["col"] - bgl))
    fuera = set()
    for a in cand:
        pa = cand[a]["propio"].astype(np.uint8)
        borde_a = (pa > 0) & (cv2.erode(pa, np.ones((3, 3), np.uint8)) == 0)
        for b in cand:
            if a == b:
                continue
            pb = cv2.dilate(cand[b]["propio"].astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
            if not borde_a.any() or (borde_a & pb).sum() / borde_a.sum() < 0.35:
                continue
            ga, gb = cand[a]["grosor"], cand[b]["grosor"]
            if ga < 0.85 * gb or (ga <= 1.15 * gb and cand[a]["contraste"] < cand[b]["contraste"]):
                fuera.add(a)
    ok = [k for k in cand if k not in fuera]
    if not ok:
        return None, None, None
    propio = np.any([cand[k]["propio"] for k in ok], 0).astype(np.uint8)
    todo = np.any([cand[k]["todo"] for k in ok], 0).astype(np.uint8)
    return propio, todo, {"bg_local": bgl, "km": km, "grupos": sorted(ok, key=lambda k: -cand[k]["px"])}


def mascara(im, rows, i):
    """tinta del renglón i en un recorte ampliado 0,6 alto: primero k-means por grupos de LETRA (_tinta_kmeans); si no
    sale nada, la regla vieja (fondo = mediana del BORDE; liso → distancia > 55; movido → k-means 3) + dueño por núcleo.
    `todo` = toda la tinta con dueño del recorte (para no medir el halo sobre la letra de otro renglón)."""
    r = rows[i]
    H, W = im.shape[:2]
    h = r["y1"] - r["y0"]
    m = int(0.6 * h) + 4
    x0, y0, x1, y1 = max(0, r["x0"] - m), max(0, r["y0"] - m), min(W, r["x1"] + m), min(H, r["y1"] + m)
    cr = im[y0:y1, x0:x1].astype(np.float32)
    borde = np.concatenate([cr[0], cr[-1], cr[:, 0], cr[:, -1]])
    bg = np.median(borde, 0)
    sd = float(np.mean(np.std(borde, 0)))
    movido = sd >= 22
    propio, todo, info = _tinta_kmeans(cr, bg, rows, i, x0, y0)
    if propio is not None:
        return propio, todo, (x0, y0, x1, y1), bg, sd, movido, info
    if not movido:
        mk = np.linalg.norm(cr - bg, axis=2) > 55
    else:
        Z = cr.reshape(-1, 3)
        _, lab, cen = cv2.kmeans(Z, 3, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 3,
                                 cv2.KMEANS_PP_CENTERS)
        lab = lab.reshape(cr.shape[:2])
        bl = np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])
        best, bs = None, -1
        for k in range(3):
            if float((lab == k).mean()) < 0.03:
                continue
            sc = np.linalg.norm(cen[k] - bg) * (1 - float((bl == k).mean()))
            if sc > bs:
                best, bs = k, sc
        mk = lab == best
    todo = cv2.morphologyEx(mk.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, stats, cents = cv2.connectedComponentsWithStats(todo, 8)
    propio = np.zeros_like(todo)
    for k in range(1, n):
        if _duenio(rows, cents[k][1] + y0, cents[k][0] + x0) == i:
            propio[lab == k] = 1
    return propio, todo, (x0, y0, x1, y1), bg, sd, movido, None


def _color(crf, sel, bg, info=None):
    """color de letra. Con grupos k-means: el grupo de letra con más píxeles en `sel`, su INTERIOR (mitad más lejos del
    borde del trazo). Sin grupos: los píxeles con MÁS contraste contra el fondo (el 40 % más lejano)."""
    if not sel.any():
        return None
    if info:
        km = info["km"]
        k = max(info["grupos"], key=lambda k: int((sel & (km == k)).sum()))
        s = sel & (km == k)
        if s.any():
            dt = cv2.distanceTransform(s.astype(np.uint8), cv2.DIST_L2, 3)
            s2 = s & (dt >= np.percentile(dt[s], 50))
            return np.median(crf[s2 if s2.any() else s], 0)
    d = np.linalg.norm(crf - bg, axis=2)
    s2 = sel & (d >= np.percentile(d[sel], 60))
    return np.median(crf[s2 if s2.any() else sel], 0)


def _halo(crf, mk, todo, h, lbg_fijo=None):
    """anillos AFUERA de la letra con el contraste OPUESTO al de la letra contra el fondo local (sobre una CAJA, el fondo
    es el color de la caja: la caja no es sombra)."""
    fuera = (todo == 0)
    dto = cv2.distanceTransform((mk == 0).astype(np.uint8), cv2.DIST_L2, 3)
    lum = crf @ LUM
    lejos = fuera & (dto >= max(6, 0.3 * h)) & (dto <= max(10, 0.55 * h))
    if (lejos.sum() < 30 and lbg_fijo is None) or not mk.any():
        return None
    lbg = float(lbg_fijo) if lbg_fijo is not None else float(np.median(lum[lejos]))
    lle = float(np.median(lum[mk > 0]))
    sg = 1 if lle > lbg + 25 else (-1 if lle < lbg - 25 else 0)
    if sg == 0:
        return None
    K = int(max(8, 0.45 * h))
    lk, alc = [], 0
    for k in range(1, K + 1):
        ring = fuera & (dto > k - 1) & (dto <= k)
        lk.append(float(np.median(lum[ring])) if ring.sum() >= 15 else lbg)
    for k, v in enumerate(lk, 1):
        if (lbg - v) * sg > 15:
            alc = k
        else:
            break
    if alc < 1:
        return None
    zona = fuera & (dto <= alc)
    osc = zona & ((lbg - lum) * sg > 15)
    color = hexc(np.median(crf[osc], 0)) if osc.any() else None
    # desplazamiento: el corrimiento de la forma de la letra que mejor calza con el halo
    best, bsc = (0, 0), -1
    for dy in range(-alc - 1, alc + 2):
        for dx in range(-alc - 1, alc + 2):
            M = np.float32([[1, 0, dx], [0, 1, dy]])
            sh = cv2.warpAffine(mk, M, (mk.shape[1], mk.shape[0])) > 0
            cand = sh & (mk == 0) & fuera
            if cand.sum() < 10:
                continue
            sc = float(osc[cand].mean()) - 0.002 * (dx * dx + dy * dy)
            if sc > bsc:
                best, bsc = (dx, dy), sc
    sig = lk[alc] if alc < len(lk) else lbg
    duro = (lbg - sig) * sg <= 12 and (lbg - lk[0]) * sg >= 50
    tipo = "contorno" if duro and max(abs(best[0]), abs(best[1])) <= 1 else (
        "sombra desplazada" if max(abs(best[0]), abs(best[1])) >= 2 else "sombra difusa")
    return {"tipo": tipo, "alcance_px": alc, "corrimiento_px": list(best), "calce": round(bsc, 2),
            "intensidad": round((lbg - lk[0]) * sg), "color": color, "borde": "duro" if duro else "suave"}


def medir_renglon(im, rows, i):
    r = rows[i]
    mk, todo, (x0, y0, x1, y1), bg, sd, movido, info = mascara(im, rows, i)
    h = r["y1"] - r["y0"]
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mk, 8)
    comp = [stats[k] for k in range(1, n) if stats[k][3] >= 0.2 * h and stats[k][4] >= 6 and stats[k][2] >= 3]
    if not comp:
        return {"texto": r["texto"], "error": "sin tinta separable"}, None
    tops = [c[1] for c in comp]; bots = [c[1] + c[3] for c in comp]
    base = float(np.median(bots))
    alto_x = base - float(np.median(tops))
    # asc = el NIVEL alto que comparten ≥ 2 letras (≥ 12 %), sólo con letras que arrancan DENTRO de la caja OCR: una tilde
    # pegada a la mayúscula (Ñ, Ó) o algo que asoma arriba no cuenta
    ta = [v for v in tops if v + y0 >= r["y0"] - 0.1 * h] or tops
    alto_asc = alto_x
    for q in (10, 20, 30, 40):
        t = float(np.percentile(ta, q))
        if sum(1 for v in ta if abs(v - t) <= max(2, 0.08 * alto_x)) >= max(2, 0.12 * len(ta)):
            alto_asc = base - t
            break
    ink_x0 = min(c[0] for c in comp); ink_x1 = max(c[0] + c[2] for c in comp)
    ink_y0 = min(tops); ink_y1 = max(bots)
    cs = sorted(comp, key=lambda c: c[0])
    pal, cur = [], [cs[0]]
    for c in cs[1:]:
        if c[0] - max(p[0] + p[2] for p in cur) > 0.35 * max(alto_x, 1):
            pal.append(cur); cur = [c]
        else:
            cur.append(c)
    pal.append(cur)
    crf = im[y0:y1, x0:x1].astype(np.float32)
    sel = mk > 0
    relleno = _color(crf, sel, bg, info)
    colores = []
    for p in pal:
        a, b = min(c[0] for c in p), max(c[0] + c[2] for c in p)
        sub = np.zeros_like(sel); sub[:, a:b] = sel[:, a:b]
        cc = _color(crf, sub, bg, info)
        if cc is not None:
            colores.append(hexc(cc))
    # contorno INTERIOR: anillo de 1-2 px dentro del borde del trazo, de otro color que el núcleo (sólo con trazo grueso)
    dt = cv2.distanceTransform(mk, cv2.DIST_L2, 3)
    contorno = None
    if (dt >= 3).any():
        nucleo = np.median(crf[dt >= max(3, float(np.percentile(dt[sel], 70)))], 0)
        ca = np.median(crf[sel & (dt <= 1.5)], 0)
        if np.linalg.norm(ca - nucleo) > 70:
            g = 1
            for k in range(2, 12):
                rk = sel & (dt > k - 1) & (dt <= k)
                if not rk.any() or np.linalg.norm(np.median(crf[rk], 0) - ca) > 60:
                    break
                g = k
            contorno = {"color": hexc(ca), "grosor_px": g} if g >= 2 else None
    # el HALO se mide después de las cajas (sobre una caja, el fondo es la caja): medir() llama a _halo con G
    glob_mk = {"mk": mk, "todo": todo, "org": (x0, y0), "crf": crf, "h": h}
    bgl = info["bg_local"] if info else bg
    return ({"texto": r["texto"], "caja_ocr": [r["x0"], r["y0"], r["x1"], r["y1"]],
             "tinta": [int(ink_x0 + x0), int(ink_y0 + y0), int(ink_x1 + x0), int(ink_y1 + y0)],
             "base_y": round(base + y0, 1), "alto_x": round(alto_x, 1), "alto_asc": round(alto_asc, 1),
             "ancho_tinta": int(ink_x1 - ink_x0), "palabras": len(pal), "color_letra": hexc(relleno),
             "color_palabras": colores, "fondo_local": hexc(bgl), "fondo_movido": movido, "fondo_sd": round(sd, 1),
             "contorno_interior": contorno, "halo": None}, glob_mk)


def cajas(im, R, G):
    """CAJA por elemento (cada caja OCR): los píxeles NO tinta (ni halo) alrededor de la letra son lisos (≥ 70 % a < 32 del
    color) → se toma la zona conexa de ese color (tolerancia 32) que contiene la letra; si toca ≥ 2 bordes del recorte o pasa el 90 %
    del área es el FONDO, no una caja. Radio: diagonal desde cada esquina hasta el color de la caja."""
    H, W = im.shape[:2]
    imf = im.astype(np.float32)
    out = []
    # la tinta de TODOS los renglones (la letra de otro renglón dentro de la muestra no es la caja)
    tinta = np.zeros((H, W), np.uint8)
    for g in G:
        if g is not None:
            ox, oy = g["org"]; mk = g["mk"]
            tinta[oy:oy + mk.shape[0], ox:ox + mk.shape[1]] |= mk
    tinta = cv2.dilate(tinta, np.ones((5, 5), np.uint8))
    for i, r in enumerate(R):
        if "error" in r or G[i] is None:
            continue
        x0, y0, x1, y1 = r["caja_ocr"]
        hh = r["alto_asc"]
        e = int(0.3 * hh) + 2
        X0, Y0, X1, Y1 = max(0, x0 - e), max(0, y0 - e), min(W, x1 + e), min(H, y1 + e)
        reg = imf[Y0:Y1, X0:X1]; libre = tinta[Y0:Y1, X0:X1] == 0
        if libre.sum() < 30:
            continue
        C = np.median(reg[libre], 0)
        # liso = ≥ 70 % de lo libre a < 32 del color (la muestra puede asomar fuera de una caja ajustada: el sd crudo
        # mentía, i4 daba 41 con la caja negra al 78 %)
        cerca = np.linalg.norm(reg[libre] - C, axis=1) < 32
        if cerca.mean() < 0.7:
            continue
        sdC = float(np.mean(np.std(reg[libre][cerca], 0)))
        same = ((np.linalg.norm(imf - C, axis=2) < 32) | (tinta > 0)).astype(np.uint8)
        n, lab = cv2.connectedComponents(same, connectivity=4)
        ls = lab[Y0:Y1, X0:X1][libre]
        ls = ls[ls > 0]
        if not len(ls):
            continue
        k = int(np.bincount(ls).argmax())
        comp = lab == k
        ys, xs = np.nonzero(comp)
        bx0, by0, bx1, by1 = int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())
        toca = [nm for nm, v, lim in (("izq", bx0, 0), ("der", bx1, W - 1), ("arr", by0, 0), ("aba", by1, H - 1))
                if abs(v - lim) <= 1]
        # ≥ 2 bordes = franja de punta a punta o esquina del recorte = el FONDO (i1, i5); el área se afloja a 90 %
        # porque en un recorte ajustado la caja ocupa 65 % (i4)
        if len(toca) >= 2 or comp.mean() > 0.9:
            continue
        rad = []
        for (cx, cy, sx, sy), nm in (((bx0, by0, 1, 1), "izq arr"), ((bx1, by0, -1, 1), "der arr"),
                                     ((bx0, by1, 1, -1), "izq aba"), ((bx1, by1, -1, -1), "der aba")):
            if any(t in nm.split() for t in toca):
                continue
            d = 0
            while d < 80 and 0 <= cy + sy * d < H and 0 <= cx + sx * d < W and not comp[cy + sy * d, cx + sx * d]:
                d += 1
            if d < 80:   # 80 = no llegó a la caja: no es esquina redondeada medible
                rad.append(d / (1 - 1 / np.sqrt(2)))
        out.append({"color": hexc(C), "sd_interior": round(sdC, 1), "caja_px": [bx0, by0, bx1, by1],
                    "toca_borde_del_recorte": toca, "radio_aprox_px": round(float(np.median(rad)), 1) if rad else None})
    # una sola por caja física (mismo rectángulo ± 6 px)
    uni = []
    for c in out:
        if not any(all(abs(a - b) <= 6 for a, b in zip(c["caja_px"], u["caja_px"])) for u in uni):
            uni.append(c)
    for c in uni:
        bx0, by0, bx1, by1 = c["caja_px"]
        den = [r for r in R if "error" not in r and bx0 <= (r["tinta"][0] + r["tinta"][2]) / 2 <= bx1
               and by0 <= (r["tinta"][1] + r["tinta"][3]) / 2 <= by1]
        if not den:
            continue
        ix0 = min(r["tinta"][0] for r in den); iy0 = min(r["tinta"][1] for r in den)
        ix1 = max(r["tinta"][2] for r in den); iy1 = max(r["tinta"][3] for r in den)
        a = max(r["alto_asc"] for r in den)
        c["renglones"] = [r["texto"] for r in den]
        c["padding_px"] = {"izq": ix0 - bx0, "der": bx1 - ix1, "arr": iy0 - by0, "aba": by1 - iy1}
        c["padding_sobre_alto"] = {k: round(v / a, 2) for k, v in c["padding_px"].items()}
    return [c for c in uni if "renglones" in c]


def medir(im, rows):
    RG = [medir_renglon(im, rows, i) for i in range(len(rows))]
    R = [x[0] for x in RG]; G = [x[1] for x in RG]
    ok = [r for r in R if "error" not in r]
    if not ok:
        return {"renglones": R}
    hmax = max(r["alto_x"] for r in ok); amax = max(r["alto_asc"] for r in ok); wmax = max(r["ancho_tinta"] for r in ok)
    for r in ok:
        r["rel_alto_x"] = round(r["alto_x"] / hmax, 2)
        r["rel_alto_asc"] = round(r["alto_asc"] / amax, 2)
        r["rel_ancho"] = round(r["ancho_tinta"] / wmax, 2)
    # interlineado sólo contra el renglón APILADO justo arriba (se solapan en x)
    bloques = {id(r): {id(r)} for r in ok}
    for b in ok:
        enc = [a for a in ok if a is not b and a["base_y"] < b["base_y"] - 0.5 * b["alto_asc"]
               and min(a["tinta"][2], b["tinta"][2]) - max(a["tinta"][0], b["tinta"][0]) > 0
               and b["tinta"][1] - a["tinta"][3] < 1.5 * max(a["alto_asc"], b["alto_asc"])]
        if not enc:
            continue
        a = max(enc, key=lambda a: a["base_y"])
        mx = max(a["alto_asc"], b["alto_asc"])
        b["arriba"] = a["texto"]
        b["interlineado_px"] = round(b["base_y"] - a["base_y"], 1)
        b["interlineado_sobre_alto"] = round((b["base_y"] - a["base_y"]) / mx, 2)
        b["hueco_tinta_px"] = b["tinta"][1] - a["tinta"][3]
        b["hueco_sobre_alto"] = round((b["tinta"][1] - a["tinta"][3]) / mx, 2)
        u = bloques[id(a)] | bloques[id(b)]
        for k in u:
            bloques[k] = u
    CJ = cajas(im, R, G)
    for i, r in enumerate(R):
        if "error" in r or G[i] is None:
            continue
        cx, cy = (r["tinta"][0] + r["tinta"][2]) / 2, (r["tinta"][1] + r["tinta"][3]) / 2
        dueña = [c for c in CJ if c["caja_px"][0] <= cx <= c["caja_px"][2] and c["caja_px"][1] <= cy <= c["caja_px"][3]]
        lf = None
        if dueña:
            hx = dueña[0]["color"]
            lf = float(np.dot([int(hx[5:7], 16), int(hx[3:5], 16), int(hx[1:3], 16)], LUM))
        g = G[i]
        r["halo"] = _halo(g["crf"], g["mk"], g["todo"], g["h"], lf)
    al = []
    for blq in {frozenset(v) for v in bloques.values()}:
        rr = [r for r in ok if id(r) in blq]
        if len(rr) < 2:
            continue
        w = max(r["ancho_tinta"] for r in rr)
        cx = [(r["tinta"][0] + r["tinta"][2]) / 2 for r in rr]
        a = ("centrada" if max(cx) - min(cx) <= 0.06 * w else
             "izquierda" if max(r["tinta"][0] for r in rr) - min(r["tinta"][0] for r in rr) <= 0.04 * w else
             "derecha" if max(r["tinta"][2] for r in rr) - min(r["tinta"][2] for r in rr) <= 0.04 * w else "libre")
        al.append({"renglones": [r["texto"] for r in sorted(rr, key=lambda r: r["base_y"])], "alineacion": a})
    return {"renglones": R, "bloques": al, "cajas": CJ}


def buscar_en_videos(rows, base, ids):
    toks = [norm(w) for r in rows for w in r["texto"].split() if len(norm(w)) >= 3]
    if len(toks) < 2:
        return None, []
    from difflib import SequenceMatcher as SM
    cands = []
    for vid in ids:
        f = os.path.join(base, vid, "ocr.json")
        if not os.path.exists(f):
            continue
        O = json.load(open(f, encoding="utf-8"))
        best = (0, None, None)
        for t, lines in O:
            ft = {norm(w) for l in lines for w in l[4].split() if len(norm(w)) >= 3}
            if not ft:
                continue
            hit = [a for a in toks if a in ft or any(SM(None, a, b).ratio() >= 0.8 for b in ft)]
            sc = len(hit) / len(toks)
            if sc > best[0]:
                best = (sc, t, len(hit))
        if best[1] is not None:
            cands.append({"video": vid, "t": best[1], "score": round(best[0], 2), "palabras": best[2]})
    cands.sort(key=lambda c: -c["score"])
    top = cands[0] if cands and cands[0]["score"] >= 0.6 and cands[0]["palabras"] >= 2 else None
    return top, cands[:3]


def cuadro_lienzo(base, vid, t):
    idx = json.load(open(os.path.join(base, "index.json"), encoding="utf-8"))[vid]
    fps = idx["fps"]
    src = os.path.join(base, f"{vid}.mp4")
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t - 0.5 / fps):.4f}", "-i", src, "-frames:v", "1",
                        "-vf", "scale=1080:1920:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                       capture_output=True)
    fr = np.frombuffer(p.stdout, np.uint8).reshape(1920, 1080, 3) if len(p.stdout) == 1080 * 1920 * 3 else None
    return fr, round(t * fps), fps


def fuentes(paths):
    if not paths:
        return {}
    args = [PYV, os.path.join(REPO, "scripts", "verificar", "fuente_texto.py")]
    for p in paths:
        args += ["--imagen", p]
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="ignore", cwd=REPO)
    res = {}
    for ln in r.stdout.splitlines():
        m = re.match(r"(.+?\.png) · tal cual: (.*) · tinta: (.*)", ln)
        if m:
            top = lambda s: ", ".join(s.split(", ")[:3])
            res[os.path.normpath(m.group(1))] = {"tal_cual": top(m.group(2)), "tinta": top(m.group(3))}
    return res


def main(argv):
    argv = list(argv)
    base = refs = None
    if "--base" in argv:
        i = argv.index("--base"); base = argv[i + 1]; del argv[i:i + 2]
    if "--refs" in argv:
        i = argv.index("--refs"); refs = argv[i + 1]; del argv[i:i + 2]
    carpeta = argv[0]
    ids = [r["id"] for r in json.load(open(refs, encoding="utf-8"))] if refs else (
        sorted(json.load(open(os.path.join(base, "index.json"), encoding="utf-8"))) if base else [])
    from rapidocr_onnxruntime import RapidOCR
    m = RapidOCR()
    rd = os.path.join(carpeta, "recortes"); os.makedirs(rd, exist_ok=True)
    for f in glob.glob(os.path.join(rd, "i*_r*.png")):
        os.remove(f)
    todo, crops = [], []
    for p in sorted(glob.glob(os.path.join(carpeta, "i*.png"))):
        nom = os.path.splitext(os.path.basename(p))[0]
        im = cv2.imread(p)
        L, partida = detectar(m, im)
        rows = renglones(L)
        top, cands = buscar_en_videos(rows, base, ids) if base else (None, [])
        J = {"imagen": os.path.basename(p), "tam_px": [im.shape[1], im.shape[0]],
             "ocr": [r["texto"] for r in rows], "busqueda_en_videos": cands}
        if partida:
            J["aviso_ocr"] = "el detector juntó renglones en una caja gigante: se partió por franjas y se releyó"
        if top:
            fr, c, fps = cuadro_lienzo(base, top["video"], top["t"])
            if fr is not None:
                rf, _ = detectar(m, fr)
                rf = renglones(rf)
                toks = {norm(w) for r in rows for w in r["texto"].split() if len(norm(w)) >= 3}
                from difflib import SequenceMatcher as SM
                rf = [r for r in rf if any(norm(w) in toks or any(SM(None, norm(w), a).ratio() >= 0.8 for a in toks)
                                           for w in r["texto"].split() if len(norm(w)) >= 3)]
                J["fuente"] = {"video": top["video"], "t": top["t"], "cuadro": c, "fps": fps,
                               "medido_en": "cuadro del video llevado al lienzo 1080x1920 (px de lienzo)"}
                J.update(medir(fr, rf) if rf else {"renglones": [], "aviso": "no se encontraron los renglones en el cuadro"})
                im_med = fr
            else:
                top = None
        if not top:
            J["medido_en"] = "el recorte (px del recorte; usar las proporciones relativas)"
            J.update(medir(im, rows))
            im_med = im
        for k, r in enumerate(J.get("renglones", [])):
            if "error" in r:
                continue
            x0, y0, x1, y1 = r["tinta"]
            mg = int(0.2 * r["alto_asc"]) + 2
            cp = os.path.join(rd, f"{nom}_r{k + 1}.png")
            cv2.imwrite(cp, im_med[max(0, y0 - mg):y1 + mg, max(0, x0 - mg):x1 + mg])
            r["recorte"] = os.path.relpath(cp, carpeta).replace("\\", "/")
            crops.append((J, r, os.path.normpath(cp)))
        todo.append((nom, J))
    F = fuentes([c[2] for c in crops])
    for J, r, cp in crops:
        if cp in F:
            r["tipografia_modelo"] = F[cp]
    for nom, J in todo:
        json.dump(J, open(os.path.join(carpeta, f"{nom}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    escribir_md(carpeta, todo)


def escribir_md(carpeta, todo):
    L = ["# MEDIDAS de las imágenes i1-i5 (medir_imagenes.py, local, 29-10)",
         "Medido por script (OCR RapidOCR + píxeles), sin interpretar. asc = base→topes altos (mayúscula/ascendente) · x = "
         "base→mediana de topes. rel = / renglón mayor. interl = base a base / alto asc (sólo renglones apilados) · hueco = "
         "tinta a tinta / alto (negativo = descendentes y ascendentes se cruzan). halo = anillo afuera de la letra con el "
         "contraste opuesto (contorno = duro y centrado; sombra = corrida o suave; →(dx,dy) px). Detalle: `iN.json`; recorte "
         "por renglón: `recortes/iN_rK.png`. Tipografía = modelo local (parecido, no identificación; ZillaSlabHighlight ≈1 = "
         "no concluyente): la decide quien mira el recorte.", ""]
    for nom, J in todo:
        f = J.get("fuente")
        L.append(f"## {nom} · {J['tam_px'][0]}x{J['tam_px'][1]} · "
                 + (f"SALE DE {f['video']} t={f['t']:.2f} s (c{f['cuadro']}) → px de LIENZO" if f
                    else "no está en v17-v23 (mejor: " + (", ".join(f"{c['video']} {c['score']:.2f}" for c in J["busqueda_en_videos"]) or "—")
                    + ") → px del recorte") + (" · OCR partido por franjas" if J.get("aviso_ocr") else ""))
        L.append("| renglón | asc · x px | rel asc | ancho px (rel) | interl · hueco | letra · por palabra | halo · contorno int. | tipografía (modelo) |")
        L.append("|---|---|---|---|---|---|---|---|")
        for r in J.get("renglones", []):
            if "error" in r:
                L.append(f"| «{r['texto']}» | {r['error']} |||||||"); continue
            hl = r.get("halo")
            ho = (f"{hl['tipo']} {hl['alcance_px']} px →({hl['corrimiento_px'][0]:+d},{hl['corrimiento_px'][1]:+d}) {hl['color']} {hl['borde']}"
                  if hl else "—")
            ci = r.get("contorno_interior")
            ho += f" · {ci['color']} {ci['grosor_px']} px" if ci else " · —"
            il = (f"{r['interlineado_sobre_alto']:.2f} · {r['hueco_sobre_alto']:+.2f}" if "interlineado_px" in r else "—")
            pal = " ".join(dict.fromkeys(r["color_palabras"]))
            tp = (r.get("tipografia_modelo") or {}).get("tal_cual", "?").split(",")[0]
            L.append(f"| «{r['texto'][:30]}» | {r['alto_asc']:.0f} · {r['alto_x']:.0f} | {r['rel_alto_asc']:.2f} | "
                     f"{r['ancho_tinta']} ({r['rel_ancho']:.2f}) | {il} | {r['color_letra']} · {pal} | {ho} | {tp} |")
        cj = J.get("cajas") or []
        if cj:
            L.append("cajas: " + " · ".join(
                f"«{' / '.join(t[:16] for t in c['renglones'])}» {c['color']} (sd {c['sd_interior']}) padding/alto "
                f"izq {c['padding_sobre_alto']['izq']} der {c['padding_sobre_alto']['der']} arr {c['padding_sobre_alto']['arr']} "
                f"aba {c['padding_sobre_alto']['aba']} · radio≈{c['radio_aprox_px']} px" for c in cj))
        else:
            L.append("cajas: ninguna medible (texto sobre imagen movida o el fondo liso llega a 2 bordes del recorte)")
        bl = J.get("bloques") or []
        if bl:
            L.append("alineación: " + " · ".join(f"«{b['renglones'][0][:16]}…» {b['alineacion']}" for b in bl))
        L.append("")
    open(os.path.join(carpeta, "MEDIDAS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("MEDIDAS.md", len(L), "renglones")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
