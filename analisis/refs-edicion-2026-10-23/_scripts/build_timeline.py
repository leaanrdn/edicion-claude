# -*- coding: utf-8 -*-
"""Línea de tiempo en TEXTO por referencia (sale de prep_refs.py). Todo en lienzo 1080x1920.
    python build_timeline.py <OUT> [v01,v02]   -> <OUT>/vNN/TIMELINE.md
    python build_timeline.py <OUT> --refs <refs.json> [--cuadros]
29-10: `--refs` = sólo los ids de esa lista · con OCR CADA cuadro (prep_refs --paso 1) o `--cuadros`, textos, inserts y cortes
llevan su N.º DE CUADRO exacto (c<n>) · si existe vNN/aperturas.json (aperturas.py) se resume al final. Importable (los
argumentos se leen en `_args`, no al importar)."""
import sys, os, json, re, unicodedata, statistics as st

OUT = None
ONLY = None
CUADROS = False    # 29-10: forzar n.º de cuadro aunque el OCR no sea cada cuadro
RAPIDO = False     # 29-10: juntar_aperturas sin reiniciar tras cada unión (OCR cada cuadro); lo prende --refs / --cuadros
K = 1.5            # ancho real -> 1080; main() lo recalcula POR VIDEO (H62 ya viene en 1080: con 1,5 fijo todo salía ×1,5, 23-10)
HARD = 0.35        # escena >= esto = corte seguro


def _args(argv):
    global OUT, ONLY, CUADROS, RAPIDO
    argv = list(argv)
    if "--cuadros" in argv:
        CUADROS = RAPIDO = True; argv.remove("--cuadros")
    refs = None
    if "--refs" in argv:
        i = argv.index("--refs"); refs = argv[i + 1]; del argv[i:i + 2]
        RAPIDO = True
    OUT = argv[0]
    ONLY = argv[1].split(",") if len(argv) > 1 and argv[1] else None
    if refs and not ONLY:
        ONLY = [r["id"] for r in json.load(open(refs, encoding="utf-8"))]


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if c.isalnum())


def toks(s):
    return [norm(w) for w in re.split(r"\s+", s) if len(norm(w)) >= 2]


def habla(words):
    segs, cur = [], []
    for w in words:
        if cur and (w["start"] - cur[-1]["end"] >= 0.35 or w["start"] - cur[0]["start"] > 6):
            segs.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.?!]$", w["text"]):
            segs.append(cur); cur = []
    if cur:
        segs.append(cur)
    return [f"[{s[0]['start']:.2f}–{s[-1]['end']:.2f}] " + " ".join(w["text"] for w in s) for s in segs]


def dicho(text, t0, t1, words):
    tt = toks(text)
    if not tt:
        return "—"
    near = [norm(w["text"]) for w in words if w["end"] >= t0 - 1.0 and w["start"] <= t1 + 1.0]
    near = [n for n in near if n]
    hit = sum(1 for a in tt if any(a == b or (len(a) >= 3 and len(b) >= 3 and (a.startswith(b) or b.startswith(a)))
                                   for b in near))
    r = hit / len(tt)
    return "DICHO" if r >= 0.6 else ("parcial" if r >= 0.3 else "no")


def pose_at(P, t):
    best = min(P, key=lambda p: abs(p[0] - t)) if P else None
    return best[1] if best else None


def zona(cy, cx, ps):
    if not ps:
        return "sin persona"
    k = ps["kp"]; bx = ps["box"]
    pelo = bx[1]
    ojos = st.mean([k[n][1] for n in ("ojoI", "ojoD") if n in k]) if any(n in k for n in ("ojoI", "ojoD")) else None
    nariz = k["nariz"][1] if "nariz" in k else None
    hom = st.mean([k[n][1] for n in ("hombroI", "hombroD") if n in k]) if any(n in k for n in ("hombroI", "hombroD")) else None
    menton = nariz + 2.2 * (nariz - ojos) if (nariz is not None and ojos is not None) else None
    # ancho de cabeza aprox: orejas u ojos
    xs = [k[n][0] for n in ("orejaI", "orejaD", "ojoI", "ojoD", "nariz") if n in k]
    hx0, hx1 = (min(xs) - 40, max(xs) + 40) if xs else (bx[0], bx[2])
    sobre_cabeza_x = hx0 <= cx <= hx1
    if cy < pelo:
        z = "ARRIBA del pelo"
    elif ojos is not None and cy < ojos - 15:
        z = "pelo/frente"
    elif menton is not None and cy <= menton:
        z = "CARA" if sobre_cabeza_x else "al lado de la cara"
    elif hom is not None and cy <= hom + 20:
        z = "mentón→hombros (cuello)"
    else:
        z = "debajo de hombros (torso)"
    return z


def refs_cabeza(ps):
    if not ps:
        return None
    k = ps["kp"]; bx = ps["box"]
    ojos = st.mean([k[n][1] for n in ("ojoI", "ojoD") if n in k]) if any(n in k for n in ("ojoI", "ojoD")) else None
    nariz = k["nariz"][1] if "nariz" in k else None
    hom = st.mean([k[n][1] for n in ("hombroI", "hombroD") if n in k]) if any(n in k for n in ("hombroI", "hombroD")) else None
    menton = nariz + 2.2 * (nariz - ojos) if (nariz is not None and ojos is not None) else None
    return {"pelo": bx[1], "ojos": ojos, "menton": menton, "hombros": hom, "x0": bx[0], "x1": bx[2], "y1": bx[3],
            "cx": k["nariz"][0] if "nariz" in k else (bx[0] + bx[2]) / 2, "n": ps["n"]}


def eventos_texto(O):
    ev, open_ = [], []
    for t, lines in O:
        seen = set()
        for x0, y0, x1, y1, txt, sc in lines:
            n = norm(txt)
            if not n:
                continue
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            m = None
            for e in open_:
                if id(e) in seen:
                    continue
                if e["n"] == n and abs(e["cy"] - cy) < 30 and abs(e["cx"] - cx) < 80:
                    m = e; break
            if m is None:
                m = {"n": n, "txt": txt, "t0": t, "t1": t, "cx": cx, "cy": cy, "h": [], "w": [], "box0": (x0, y0, x1, y1)}
                open_.append(m); ev.append(m)
            m["t1"] = t; m["cx"], m["cy"] = cx, cy
            m["h"].append(y1 - y0); m["w"].append(x1 - x0)
            if len(txt) > len(m["txt"]):
                m["txt"] = txt
            seen.add(id(m))
        open_ = [e for e in open_ if t - e["t1"] <= 0.7]
    return ev


def _vsolapa(a, b):
    """fracción de solape vertical de las cajas (sobre la más baja)."""
    a0, a1 = a["cy"] - st.median(a["h"]) / 2, a["cy"] + st.median(a["h"]) / 2
    b0, b1 = b["cy"] - st.median(b["h"]) / 2, b["cy"] + st.median(b["h"]) / 2
    return max(0, min(a1, b1) - max(a0, b0)) / max(1, min(a1 - a0, b1 - b0))


def juntar_aperturas(ev, words, dt):
    """25-10 (Leandro: «es claramente como DESPUÉS»): cada 2 cuadros el OCR lee un texto ANIMADO a medio armar
    (B · BB · BRO · BROI · BRONC · BRANCA · BRONCA) y salía un renglón por lectura. Se junta en UN evento con su apertura:
    lectura corta (≤ 0,25 s) en el mismo lugar que termina justo cuando arranca uno más largo cuyo comienzo se le parece,
    o una variante del mismo texto en el mismo lugar y al mismo tiempo. No se junta lo que es una palabra dicha entera
    (el subtítulo palabra por palabra: «a» → «a las»)."""
    from difflib import SequenceMatcher as SM

    def palabra_dicha(e):
        return any(norm(w["text"]) == e["n"] for w in words if w["end"] >= e["t0"] - 0.3 and w["start"] <= e["t1"] + 0.3)

    ev = sorted(ev, key=lambda e: e["t0"])
    for e in ev:
        e.setdefault("partes", [])      # lecturas a medio armar ANTES de que aparezca entero (= la apertura)
        e.setdefault("variantes", 0)    # lecturas distintas del mismo texto al mismo tiempo (ruido del OCR: no es animación)
        e.setdefault("t0o", e["t0"])
    def junta(p, e):
        """¿p se junta en e? (y lo junta). Igual que siempre; sólo se sacó del bucle para la ruta RAPIDO."""
        if _vsolapa(p, e) < 0.5:
            return False
        corto = p["t1"] - p["t0"] <= 0.25 + 1e-6
        pegado = -dt * 0.5 <= e["t0"] - p["t1"] <= 2.5 * dt
        # misma 1.ª letra: «B» → «BRONCA» sí; «que es» → «el que» (dos subtítulos seguidos) no
        prefijo = (len(p["n"]) <= len(e["n"]) and p["n"][:1] == e["n"][:1] and
                   SM(None, p["n"], e["n"][:len(p["n"])]).ratio() >= 0.5)
        variante = (min(p["t1"], e["t1"]) - max(p["t0"], e["t0"]) >= 0.5 * (p["t1"] - p["t0"])
                    and SM(None, p["n"], e["n"]).ratio() >= 0.7 and len(e["h"]) >= len(p["h"]))
        apertura = corto and pegado and prefijo and p["t0o"] < e["t0o"]
        if (apertura or variante) and not (corto and palabra_dicha(p)):
            if apertura:
                e["partes"] += [(p["t0o"], p["txt"])] + p["partes"]
            else:
                e["variantes"] += 1 + p["variantes"]
                e["partes"] += p["partes"]
                e["t0o"] = min(e["t0o"], p["t0o"])     # la variante que apareció antes marca cuándo está entero
            e["t0"] = min(e["t0"], p["t0"])
            return True
        return False

    vivos = list(ev)
    cambio = True
    if RAPIDO:
        # 29-10: con OCR CADA cuadro (v20: 1059 lecturas, 748 cortas) volver a empezar tras cada unión es O(n³) y no
        # termina. Acá: pasadas completas sin reiniciar + descarte previo por tiempo (apertura y variante exigen que e
        # empiece ≤ 2,5 cuadros después del fin de p y no termine antes de que p empiece). Resultado = el mismo criterio
        # de unión; puede cambiar el ORDEN en que se juntan las cadenas largas.
        while cambio:
            cambio = False
            muertos = set()
            for p in list(vivos):
                if id(p) in muertos:
                    continue
                for e in vivos:
                    if (e is p or id(e) in muertos or e["t0"] > p["t1"] + 2.5 * dt + 1e-6
                            or e["t1"] < p["t0"] - 0.5 * dt - 1e-6):
                        continue
                    if junta(p, e):
                        muertos.add(id(p))
                        cambio = True
                        break
            vivos = [e for e in vivos if id(e) not in muertos]
    while cambio and not RAPIDO:
        cambio = False
        for p in vivos:
            for e in vivos:
                if e is p:
                    continue
                if junta(p, e):
                    vivos.remove(p)
                    cambio = True
                    break
            if cambio:
                break
    for e in vivos:
        ps = sorted(set(x for x in e["partes"] if x[0] < e["t0o"]))
        # 1 sola lectura parcial = el OCR agarró un cuadro de transición (ruido), y la letra chica (< 40 px en 1080,
        # p. ej. la caja del producto en el b-roll) no es texto de edición: se juntan igual, pero sin «apertura»
        if len(ps) >= 2 and st.median(e["h"]) * K >= 40:
            arma = [x for x in ps if len(norm(x[1])) < len(e["n"])]
            e["apertura"] = (f"entra {'armándose (letra por letra / por partes)' if arma else 'animado'} en "
                             f"{e['t0o'] - e['t0']:.2f} s (entero desde {e['t0o']:.2f}) · lecturas a medio armar: "
                             + " · ".join(x for _, x in ps))
    return vivos


def rampas_zoom(serie, secos=(), minimo=0.06, dura=0.25):
    """25-10: tramos PROGRESIVOS (la escala va siempre para el mismo lado ≥ `minimo` en más de `dura` s). v16 hace rampas
    ×1,00→×1,20 en ~0,8 s y vuelve de golpe: el neto del plano da ×1,00 y sin esto no se veían. El salto SECO que cae
    dentro de una rampa se le descuenta (H62 7,92 ×1,11 salía también como «progresivo 7,98→8,92 ×1,12»)."""
    if len(serie) < 5:
        return []
    v = [st.median([x[1] for x in serie[max(0, k - 2):k + 3]]) for k in range(len(serie))]
    out, i = [], 0
    while i < len(v) - 1:
        sg = 1 if v[i + 1] > v[i] else -1
        j = i
        while j + 1 < len(v) and (v[j + 1] - v[j]) * sg > -0.002 * v[j]:
            j += 1
        r = v[j] / v[i]
        for e in secos:
            if e["hasta"] >= serie[i][0] - 0.1 and e["t"] <= serie[j][0] + 0.1 and (e["escala"] - 1) * (r - 1) > 0:
                r /= e["escala"]
        if abs(r - 1) >= minimo and serie[j][0] - serie[i][0] > dura:
            out.append((serie[i][0], serie[j][0], r))
        i = max(j, i + 1)
    return out


def zoom_fondo_txt(zf, a, b):
    """25-10: el zoom del tramo sale de `zoom_fondo.json` (prep_refs paso «zoomfondo»): FONDO sin persona ni textos;
    si el fondo no tiene puntos, la CABEZA (y lo que la cabeza marca sin que crezcan los hombros = la persona se mueve)."""
    if zf["metodo"] == "—":
        return f"zoom ? (sin fondo ni cabeza medibles: {zf['puntos']} puntos)"
    if "neto" not in zf:      # 25-10: plano de 1-2 cuadros (p. ej. la luz de la unión hook→cuerpo): no hay escala
        return f"zoom ? (plano de {zf['t1'] - zf['t0']:.3f} s, sin medida; método {zf['metodo']})"
    n = zf["neto"]
    ex = max(zf["max"] - 1, 1 - zf["min"])
    zt = (f"zoom [{zf['metodo']}{', respaldo: fondo con ' + str(zf['puntos']) + ' puntos' if zf['metodo'] == 'cabeza' else ''}] "
          f"neto ×{n:.2f}" + (f" ({(n - 1) * 100 / max(b - a, 0.1):+.1f} %/s)" if abs(n - 1) >= 0.02 else " (quieto)")
          + (f" · min ×{zf['min']:.2f} máx ×{zf['max']:.2f}" if ex >= 0.03 else ""))
    if zf.get("eventos"):
        zt += " · SALTOS " + " ".join(f"{e['t']:.2f}→{e['hasta']:.2f} ×{e['escala']:.2f} {e['tipo']}" for e in zf["eventos"])
    rampas = rampas_zoom(zf.get("serie") or [], zf.get("eventos") or [])
    if rampas:
        zt += " · PROGRESIVO " + " ".join(f"{t0:.2f}→{t1:.2f} ×{r:.2f} ({(r - 1) * 100 / (t1 - t0):+.0f} %/s)"
                                          for t0, t1, r in rampas)
    if zf.get("se_mueve"):
        zt += " · NO zoom (la cabeza cambia y los hombros no: la persona se mueve) " + " ".join(
            f"{e['t']:.2f} ×{e['escala']:.2f}" for e in zf["se_mueve"])
    return zt


def aperturas_txt(A):
    """29-10: resumen de vNN/aperturas.json (aperturas.py): entrada y salida de cada texto en CUADROS."""
    T = [o for o in (A.get("textos") or []) if o]
    L = [f"## Aperturas cuadro a cuadro (aperturas.py; {len(T)} textos con caja OCR ≥ {A.get('alto_min')} px)"
         + (f" {A['aviso']}" if A.get("aviso") else ""),
         "c<1.er leído>–c<último leído> | «texto» | centro y · alto caja OCR | ENTRA tipo · cuadros (c→c) · alfa y opac por "
         "cuadro · 1.er cuadro visible vs la caja estable (alto ×, ancho ×, dy/dx en altos/anchos) | SALE ídem",
         "(alfa = COBERTURA de los píxeles del texto entero · opac = INTENSIDAD; 1 = entero. Aprox.: «fondo se mueve» ≥ 0,25 o "
         "«reemplaza» = ensuciado. Cada cuadro con su caja OCR y su caja de tinta: vNN/aperturas.json)"]

    def fmt(x):
        r = x.get("resumen") or {}
        s = r.get("tipo", "?")
        if r.get("cuadros", 0) >= 2:
            s += (f" · {r['cuadros']} cuadros (c{r['desde_c']}→c{r['hasta_c']}) · alfa "
                  + "·".join(f"{v:.2f}" for v in r.get("alfa", [])[:12]) + " · opac "
                  + "·".join(f"{v:.2f}" for v in r.get("opac", [])[:12]))
        if "escala_alto" in r and r.get("cuadros", 0) >= 2:
            s += (f" · 1.er visible alto ×{r['escala_alto']:.2f} ancho ×{r['escala_ancho']:.2f}"
                  f" dy {r['dy_altos']:+.2f} dx {r['dx_anchos']:+.2f}")
        av = []
        if r.get("piso"):
            av.append(f"piso {r['piso']:.2f} sin el texto")
        if (x.get("fondo_mueve") or 0) >= 0.25:
            av.append(f"fondo se mueve {x['fondo_mueve']:.2f}")
        if x.get("reemplaza"):
            av.append(f"reemplaza a «{x['reemplaza'][:24]}»")
        if x.get("lo_reemplaza"):
            av.append(f"lo reemplaza «{x['lo_reemplaza'][:24]}»")
        return s + (f" [{'; '.join(av)}]" if av else "")

    secos = []
    for o in T:
        if o.get("error"):
            L.append(f"c{o.get('c_in')}–c{o.get('c_out')} | «{o.get('texto')}» | {o['error']}")
            continue
        en, sa = o.get("entrada") or {}, o.get("salida") or {}
        ne, ns = (en.get("resumen") or {}).get("cuadros", 0), (sa.get("resumen") or {}).get("cuadros", 0)
        if ne <= 1 and ns <= 1:
            secos.append(f"c{o['c_in']}–c{o['c_out']} «{o['texto'][:22]}» ({(en.get('resumen') or {}).get('tipo', '?')}"
                         f" / {(sa.get('resumen') or {}).get('tipo', '?')})")
            continue
        c = o["caja_ocr"]
        col = en.get("color_letra") or sa.get("color_letra")
        L.append(f"c{o['c_in']}–c{o['c_out']} | «{o['texto']}» | y {(c[1] + c[3]) / 2 / 19.2:.0f} % · {o['alto_ocr']} px"
                 + (f" · letra {col}" if col else "") + f" | ENTRA {fmt(en)} | SALE {fmt(sa)}")
    if secos:
        L.append(f"Entran y salen en ≤ 1 cuadro ({len(secos)}): " + " · ".join(secos))
    return L


def main():
    global K
    idx = json.load(open(os.path.join(OUT, "index.json"), encoding="utf-8"))
    for vid, info in idx.items():
        if ONLY and vid not in ONLY:
            continue
        K = 1080 / info["w"]
        d = os.path.join(OUT, vid)
        need = ["ocr.json", "pose.json", "zoom.json", "cuts.json"]
        if not all(os.path.exists(os.path.join(d, x)) for x in need):
            print(vid, "falta prep"); continue
        O = json.load(open(os.path.join(d, "ocr.json"), encoding="utf-8"))
        P = json.load(open(os.path.join(d, "pose.json")))
        Z = json.load(open(os.path.join(d, "zoom.json")))
        C = json.load(open(os.path.join(d, "cuts.json")))
        fz = os.path.join(d, "zoom_fondo.json")
        ZF = json.load(open(fz))["planos"] if os.path.exists(fz) else []
        W = json.load(open(os.path.join(d, "words.json"), encoding="utf-8")) if os.path.exists(os.path.join(d, "words.json")) else {"words": [], "text": "(sin transcribir)"}
        words = W["words"]
        dur = info["dur"]
        # 24-10: el paso del OCR/zoom sale de los DATOS (cada 2 cuadros = 0,067 s; el 23-10 era 1/3 s fijo)
        dt = st.median([b[0] - a[0] for a, b in zip(O, O[1:])]) if len(O) > 1 else 1 / 3
        denso = dt <= 0.1
        cada = f"cada {round(dt * info['fps'])} cuadros ({dt:.3f} s)"
        fps = info["fps"]
        cuad = CUADROS or round(dt * fps) <= 1        # 29-10: OCR cada cuadro -> n.º de cuadro exacto
        fc = (lambda t: f"c{round(t * fps)}") if cuad else (lambda t: "")
        L = [f"# {vid} — {info['archivo']}", f"{dur:.1f} s · {info['w']}x{info['h']} · {info['fps']} fps · idioma {info['lang']}",
             "Coordenadas en LIENZO 1080x1920, PRIMERO respecto del ENCUADRE: techo y=0 · piso y=1920 · laterales x=0 y x=1080 "
             "(Leandro 23-10); la zona respecto de la cabeza/cuerpo también vale, de complemento. Mecánico: interpretar, no creer a ciegas.", ""]
        # 25-10 (Leandro): todo recurso de edición se mide CADA 2 CUADROS; si no, este TIMELINE no sirve para un estilo
        falta = ([f"textos/zoom {cada}"] if round(dt * info["fps"]) > 2 else []) + \
                ([] if os.path.exists(os.path.join(d, "eventos.json")) else ["sin eventos.json (inserts)"])
        if falta:
            L[1:1] = [f"⛔ NO MEDIDO CADA 2 CUADROS ({' · '.join(falta)}): NO usar para un estilo ni para replicar → "
                      "`prep_refs.py <OUT> <id> frames,eventos --paso 2` con .venv-voz"]
            print(vid, "NO CADA 2 CUADROS:", " | ".join(falta).encode("ascii", "replace").decode())
        L.append("## Habla (Whisper medium; tramos por pausa ≥0,35 s)")
        L += habla(words) if words else ["(sin habla detectada)"]
        L.append("")
        hard = [c for c in C if c[1] >= HARD]
        soft = [c for c in C if c[1] < HARD]
        L.append(f"## Cortes de plano (escena ffmpeg) — {len(hard)} seguros (≥{HARD}) · {len(soft)} dudosos 0,15-0,35 (zoom seco, flash, movimiento o corte suave)")
        if cuad:
            L.append(f"(c<n> = n.º de cuadro del video a {fps:g} fps, desde c0; el corte cae en el 1.er cuadro del plano nuevo)")
            L.append("seguros: " + " · ".join(f"{t:.2f} {fc(t)}" for t, s in hard))
            L.append("dudosos: " + " · ".join(f"{t:.2f} {fc(t)}({s:.2f})" for t, s in soft))
        else:
            L.append("seguros: " + " · ".join(f"{t:.2f}" for t, s in hard))
            L.append("dudosos: " + " · ".join(f"{t:.2f}({s:.2f})" for t, s in soft))
        if hard:
            planos = [b - a for a, b in zip([0] + [c[0] for c in hard], [c[0] for c in hard] + [dur])]
            L.append(f"duración de plano: mediana {st.median(planos):.2f} s · min {min(planos):.2f} · max {max(planos):.2f} · {len(planos)} planos")
        L.append("")
        # tramos entre cortes seguros
        bounds = [0.0] + [c[0] for c in hard] + [dur]
        L.append("## Por tramo entre cortes: persona (YOLO pose) + zoom (escala ORB acumulada)")
        L.append("persona: techo→pelo / ojos / mentón≈ / hombros = y en px desde el techo · mentón→piso px · lateral→cuerpo px (izq y der) · ancho caja persona % · n = personas · zoom: escala acumulada en el tramo (medida " + cada + "); salto = ≥4 % en un paso"
                 + (f" o en 2 pasos seguidos del mismo lado (≤ {2 * dt:.2f} s: zoom SECO; más lento = progresivo)" if denso else f" ({dt:.2f} s)")
                 + (" · 25-10: ZOOM medido en el FONDO (persona y textos tapados) contra el 1.er cuadro del plano; salto = ≥6 % en"
                    " ~0,1 s (SECO ≤ 0,2 s)" if ZF else ""))
        for a, b in zip(bounds[:-1], bounds[1:]):
            if b - a < 0.05:
                continue
            ps = [p for p in P if a + 0.05 <= p[0] < b - 0.05]
            con = [refs_cabeza(p[1]) for p in ps if p[1]]
            frac = len(con) / len(ps) if ps else 0
            if con and frac >= 0.5:
                def med(k):
                    v = [c[k] for c in con if c[k] is not None]
                    return st.median(v) * K if v else None
                f = lambda v: f"{v:.0f}" if v is not None else "?"
                anch = st.median([(c["x1"] - c["x0"]) / info["w"] * 100 for c in con])      # antes /720 fijo
                mt, x0, x1 = med("menton"), med("x0"), med("x1")
                per = (f"techo→pelo {f(med('pelo'))} · ojos {f(med('ojos'))} · mentón≈{f(mt)}"
                       f" (→piso {f(1920 - mt if mt is not None else None)}) · hombros {f(med('hombros'))}"
                       f" · lateral izq→cuerpo {f(x0)} · cuerpo→lateral der {f(1080 - x1 if x1 is not None else None)}"
                       f" · cara x≈{f(med('cx'))} · ancho {anch:.0f} % · n={max(c['n'] for c in con)}")
            else:
                per = f"SIN PERSONA en {100 - frac * 100:.0f} % de los cuadros (b-roll / placa / pantalla / mano?)"
            zs = [z for z in Z if a + 0.2 < z[0] < b - 0.01 and z[1] is not None and z[4] >= 30]
            acc, saltos, k = 1.0, [], 0
            while k < len(zs):
                z = zs[k]
                acc *= z[1]
                if abs(z[1] - 1) >= 0.04:
                    saltos.append(f"{z[0]:.2f}×{z[1]:.2f}")
                elif denso and k + 1 < len(zs):
                    # cada 2 cuadros, un zoom seco con 1-2 cuadros de rampa se reparte en 2 pasos: se cuentan juntos
                    z2 = zs[k + 1]
                    s2 = z[1] * z2[1]
                    if (abs(s2 - 1) >= 0.04 and min(abs(z[1] - 1), abs(z2[1] - 1)) >= 0.015
                            and (z[1] - 1) * (z2[1] - 1) > 0 and z2[0] - z[0] <= 2.5 * dt):
                        acc *= z2[1]
                        saltos.append(f"{z[0]:.2f}×{s2:.2f}")
                        k += 2
                        continue
                k += 1
            zt = f"zoom {acc:.2f}" + (f" ({(acc - 1) * 100 / max(b - a, 0.1):+.1f} %/s)" if abs(acc - 1) >= 0.02 else " (quieto)")
            if saltos:
                zt += " · SALTOS " + " ".join(saltos)
            zf = next((p for p in ZF if abs(p["t0"] - a) < 0.02), None)
            if zf:
                zt = zoom_fondo_txt(zf, a, b)
            L.append(f"[{a:.2f}–{b:.2f}] {per} · {zt}")
        L.append("")
        ev = juntar_aperturas(eventos_texto(O), words, dt)
        L.append(f"## Textos en pantalla (OCR {cada}; {len(ev)} eventos) — t0–t1 | texto | px de la caja al techo · piso · lateral izq · lateral der | centro y % del alto | alto renglón (caja OCR) | ancho % | zona vs cabeza | ¿lo dice la voz?")
        L.append("(alto caja OCR ≈ 1,3-1,4 × altura de MAYÚSCULA; texto de pantallas/UI/afiches también aparece acá)")
        if cuad:
            L.append("(29-10: cada renglón arranca con c<1.er cuadro leído>–c<último cuadro leído>; el OCR lee un texto cuando ya es "
                     "LEGIBLE: un fundido o una escala pueden empezar 1-4 cuadros antes → `aperturas.json` / sección Aperturas)")
        rows = []
        for e in sorted(ev, key=lambda e: (e["t0"], e["cy"])):
            hh = st.median(e["h"]) * K; ww = st.median(e["w"]) * K
            ps = pose_at(P, (e["t0"] + e["t1"]) / 2)
            z = zona(e["cy"], e["cx"], ps)
            dd = dicho(e["txt"], e["t0"], e["t1"] + dt, words)
            rows.append((e, hh, ww, z, dd))
            cx, cy = e["cx"] * K, e["cy"] * K
            bordes = (f"techo {cy - hh / 2:.0f} · piso {1920 - cy - hh / 2:.0f} · izq {cx - ww / 2:.0f} · der {1080 - cx - ww / 2:.0f}")
            L.append((f"{fc(e['t0'])}–{fc(e['t1'])} " if cuad else "") + f"{e['t0']:.2f}–{e['t1'] + dt:.2f} | {e['txt']} | {bordes} | y {cy / 19.2:.0f} % | {hh:.0f} | {ww / 1080 * 100:.0f} % | {z} | {dd}"
                     + (f" | {e['apertura']}" if e.get("apertura") else ""))
        L.append("")
        # resumen de la zona de subtítulo probable
        dichos = [r for r in rows if r[4] == "DICHO" and r[1] >= 25]
        if dichos:
            buck = {}
            for e, hh, ww, z, dd in dichos:
                buck.setdefault(round(e["cy"] * K / 80), []).append((e, hh, ww, z))
            L.append("## Zonas donde aparece texto DICHO (candidato a subtítulo / eventual), por franja de 80 px")
            for b_, it in sorted(buck.items(), key=lambda x: -len(x[1]))[:6]:
                durs = [e["t1"] + dt - e["t0"] for e, *_ in it]
                nw = [len(e["txt"].split()) for e, *_ in it]
                zs = {}
                for *_, z in it:
                    zs[z] = zs.get(z, 0) + 1
                L.append(f"y≈{b_ * 80} px desde el techo ({b_ * 80 / 19.2:.0f} %; {1920 - b_ * 80} px al piso): {len(it)} eventos · alto mediano {st.median([h for _, h, _, _ in it]):.0f} px · "
                         f"palabras/evento mediana {st.median(nw):.0f} (max {max(nw)}) · dura mediana {st.median(durs):.2f} s · "
                         f"zonas {', '.join(f'{k} {v}' for k, v in sorted(zs.items(), key=lambda x: -x[1]))}")
        # 24-10 (Leandro): INSERTS / pip / carteles de `eventos_video.py` (prep_refs paso «eventos»)
        fe = os.path.join(d, "eventos.json")
        if os.path.exists(fe):
            E = json.load(open(fe, encoding="utf-8"))
            els = sorted(E.get("elementos") or [], key=lambda e: e["t0"])
            L.append("")
            L.append(f"## Inserts / pip / carteles (eventos_video: lee TODOS los cuadros en chico; {len(els)} elementos) — "
                     "tipo | t0–t1 | dura | caja px (izq, techo, der, piso) | cómo entra | cómo sale")
            for e in els:
                c = e.get("caja") or []
                cj = f"{c[0] * 1080:.0f}, {c[1] * 1920:.0f}, {c[2] * 1080:.0f}, {c[3] * 1920:.0f}" if len(c) == 4 else "?"
                ap, sa = e.get("apertura") or {}, e.get("salida") or {}
                L.append(f"{e['tipo']} | " + (f"{fc(e['t0'])}–{fc(e['t1'])} " if cuad else "")
                         + f"{e['t0']:.2f}–{e['t1']:.2f} | {e['t1'] - e['t0']:.2f} s | {cj} | "
                         f"{ap.get('tipo') or ap.get('motivo') or 'con el corte'} | {sa.get('tipo') or sa.get('motivo') or 'con el corte'}")
        fa = os.path.join(d, "aperturas.json")
        if os.path.exists(fa):
            L += [""] + aperturas_txt(json.load(open(fa, encoding="utf-8")))
        fu = os.path.join(d, "FUENTES.md")
        if os.path.exists(fu):
            L += ["", open(fu, encoding="utf-8").read().rstrip()]
        open(os.path.join(d, "TIMELINE.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
        print(vid, "TIMELINE", len(L), "líneas")


if __name__ == "__main__":
    _args(sys.argv[1:])
    main()
