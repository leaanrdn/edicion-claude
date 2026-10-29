# -*- coding: utf-8 -*-
"""APERTURAS cuadro a cuadro de cada texto en pantalla de una referencia (29-10, Leandro: «análisis FRAME POR FRAME»).
    python aperturas.py <OUT> [v17,v18] [--refs <refs.json>]   -> <OUT>/vNN/aperturas.json  (después: build_timeline)
Necesita prep_refs con OCR CADA cuadro (`--paso 1`): ocr.json · cuts.json · words.json · index.json · <OUT>/vNN.mp4.
Textos = los eventos de build_timeline (OCR juntado + lecturas a medio armar), con caja OCR ≥ ALTO_MIN px de lienzo.
Por texto, en la ENTRADA y en la SALIDA, cuadro por cuadro (coordenadas en lienzo 1080x1920):
  · ocr   = caja OCR de ESE cuadro (unión de los renglones leídos sobre el lugar del texto) o null (aún no legible)
  · tinta = caja de los píxeles que CAMBIARON contra el fondo SIN el texto (cuadro de antes de entrar / de después de salir)
  · alfa  = COBERTURA aprox. (0 = no está · 1 = entero): proyección del cambio del cuadro sobre el cambio «texto entero vs
            fondo», mediana sobre los píxeles del texto entero (una escala chica también da alfa baja)
  · opac  = INTENSIDAD aprox.: p97 del cambio en la región vs el del texto entero (un fundido la baja; una escala opaca no).
            Aprox. las dos: si la persona se mueve detrás (`fondo_mueve`) o el texto reemplaza a otro en el mismo lugar
            (`reemplaza`), ensucia.
`resumen`: cuadros de la entrada (alfa 0,1 → 0,9) y de la salida (0,9 → 0,1) · tipo (CORTE · FUNDIDO · ESCALA · SUBE/BAJA ·
DESLIZA · SE ARMA) medido en el 1.er cuadro visible contra la caja estable · rebote. Mecánico: un Opus lo interpreta."""
import sys, os, json, subprocess, statistics as st
import numpy as np, cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_timeline as bt  # noqa: E402

ALTO_MIN = 40      # px de lienzo (caja OCR): debajo es UI / letra chica de una captura
MAX_EV = 400       # por video, los más altos
PRE = 8            # cuadros antes del 1.er cuadro LEÍDO donde se busca el arranque (un fundido arranca antes de ser legible)
POST = 3           # cuadros después de «entero» que entran en la ventana de entrada
SAL_PRE, SAL_POST = 4, 8
UMB = 30           # cambio por canal (0-255) que cuenta como «cambió»


def _args(argv):
    argv = list(argv)
    refs = None
    if "--refs" in argv:
        i = argv.index("--refs"); refs = argv[i + 1]; del argv[i:i + 2]
    out = argv[0]
    only = argv[1].split(",") if len(argv) > 1 and argv[1] else None
    if refs and not only:
        only = [r["id"] for r in json.load(open(refs, encoding="utf-8"))]
    return out, only


def _caja_ocr(lines, box, h):
    """unión de los renglones OCR de un cuadro que caen sobre el lugar del texto (centro y a ≤ 0,5 alto, solapa en x)."""
    cy0 = (box[1] + box[3]) / 2
    sel = [l for l in lines if abs((l[1] + l[3]) / 2 - cy0) <= 0.5 * h and l[2] >= box[0] - 0.1 * (box[2] - box[0])
           and l[0] <= box[2] + 0.1 * (box[2] - box[0])]
    if not sel:
        return None, ""
    return [min(l[0] for l in sel), min(l[1] for l in sel), max(l[2] for l in sel), max(l[3] for l in sel)], \
        " ".join(l[4] for l in sorted(sel, key=lambda l: l[0]))


def _tinta(D):
    ch = (np.abs(D).max(2) > UMB).astype(np.uint8)
    ch = cv2.morphologyEx(ch, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    ys, xs = np.nonzero(ch)
    if len(xs) < 30:
        return None
    return [float(np.percentile(xs, 1)), float(np.percentile(ys, 1)), float(np.percentile(xs, 99)),
            float(np.percentile(ys, 99))]


def _color_texto(F, cand):
    """color de la LETRA: el más frecuente (cuantizado a 32) entre los píxeles que cambiaron dentro de la caja del texto."""
    px = F[cand]
    if len(px) < 20:
        return None
    q = (px // 32).astype(np.int32)
    k = q[:, 0] * 64 + q[:, 1] * 8 + q[:, 2]
    moda = np.bincount(k).argmax()
    return np.median(px[k == moda], 0).astype(np.float32)


def _mezcla(I, B, c, valido):
    """modelo de MEZCLA: I = a·c + (1-a)·B. a por píxel (proyección sobre la dirección fondo→letra) y residuo (lo que NO va
    en esa dirección: la persona que se mueve, la sombra, el contorno). Texto = a > 0,2 con residuo chico."""
    d = (c[None, None, :] - B)
    n2 = (d * d).sum(2)
    D = I - B
    a = np.where(valido, (D * d).sum(2) / np.maximum(n2, 1), 0)
    res = np.linalg.norm(D - a[..., None] * d, axis=2)
    return a, (a > 0.2) & (res < 30) & valido


def _analiza(crops, ref, full, win, R, box, K, fps, ocr_f, h):
    """ref = cuadro SIN el texto · full = cuadro con el texto entero · win = cuadros a medir."""
    B = crops[ref].astype(np.float32)
    F = crops[full].astype(np.float32)
    x0, y0 = R[0], R[1]
    mb = np.zeros(B.shape[:2], bool)
    my = int(0.15 * h)
    mb[max(0, int(box[1]) - y0 - my):int(box[3]) - y0 + my, max(0, int(box[0]) - x0):int(box[2]) - x0] = True
    cambio = np.abs(F - B).max(2) > UMB
    fondo = float((cambio & ~mb).sum() / max(1, (~mb).sum()))       # cuánto se mueve lo de alrededor (persona, cámara)
    c = _color_texto(F, cambio & mb)
    if c is None:
        return None, None, round(fondo, 2), None
    valido = np.linalg.norm(c[None, None, :] - B, axis=2) > UMB * 1.5   # ahí la letra se distingue del fondo
    aF, PF = _mezcla(F, B, c, valido)
    M = PF & mb & (aF > 0.75)                                        # píxeles del texto ENTERO
    if M.sum() < 40:
        return None, None, round(fondo, 2), None

    def caja_px(P):
        ys, xs = np.nonzero(P)
        if len(xs) < 30:
            return None
        return [round((float(np.percentile(xs, 1)) + x0) * K), round((float(np.percentile(ys, 1)) + y0) * K),
                round((float(np.percentile(xs, 99)) + x0) * K), round((float(np.percentile(ys, 99)) + y0) * K)]

    limpio = lambda P: cv2.morphologyEx(P.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)) > 0
    estable = caja_px(limpio(PF & (aF > 0.75)))
    fr = []
    for f in win:
        a, P = _mezcla(crops[f].astype(np.float32), B, c, valido)
        P = limpio(P)
        alfa = float(np.median(np.clip(a[M], -0.5, 1.5)))           # cobertura × opacidad sobre el texto entero
        dentro = P & M
        op = float(np.median(a[P])) if P.sum() >= 30 else 0.0          # INTENSIDAD donde la letra ya está
        cob = float(dentro.sum() / M.sum())                              # qué parte del texto entero ya está
        ob, otx = _caja_ocr(ocr_f.get(f, []), box, h)
        # pres = cuántos píxeles «de letra» hay en la región (estén donde estén) vs los del texto entero: ve el texto que
        # entra DESPLAZADO o chico (no pisa los píxeles del entero y su alfa da ~0) · lo ensucia la persona con ropa del color
        pres = float(P.sum() / M.sum())
        fr.append({"c": f, "t": round(f / fps, 3), "alfa": round(alfa, 2), "opac": round(min(1.5, op), 2),
                   "cob": round(cob, 2), "pres": round(min(2.0, pres), 2), "tinta": caja_px(P),
                   "ocr": [round(v * K) for v in ob] if ob else None, **({"lee": otx} if otx else {})})
    return fr, estable, round(fondo, 2), hexc(c)


def hexc(bgr):
    b, g, r = (int(round(float(v))) for v in bgr)
    return f"#{r:02X}{g:02X}{b:02X}"


def _dedup(ev, K):
    """variantes de lectura del MISMO texto (proleina / proteina, cl / el impacto) en el mismo lugar y a la vez → uno."""
    from difflib import SequenceMatcher
    ev = sorted(ev, key=lambda e: e["t0"])
    out = []
    for e in ev:
        h = st.median(e["h"])
        for o in out:
            ho = st.median(o["h"])
            if (abs(o["cy"] - e["cy"]) <= 0.8 * max(h, ho) and abs(o["cx"] - e["cx"]) <= 0.5 * max(st.median(e["w"]), st.median(o["w"]))
                    and e["t0"] <= o["t1"] + 0.15 and o["t0"] <= e["t1"] + 0.15
                    and SequenceMatcher(None, o["txt"].lower(), e["txt"].lower()).ratio() >= 0.6):
                base = o if (o["t1"] - o["t0"]) >= (e["t1"] - e["t0"]) else e
                o.update({"txt": base["txt"], "cx": base["cx"], "cy": base["cy"],
                          "lecturas": sorted(set(o.get("lecturas", [o["txt"]]) + e.get("lecturas", [e["txt"]])))})
                o["t0o"] = min(o.get("t0o", o["t0"]), e.get("t0o", e["t0"]))
                o["t0"], o["t1"] = min(o["t0"], e["t0"]), max(o["t1"], e["t1"])
                o["h"], o["w"] = list(o["h"]) + list(e["h"]), list(o["w"]) + list(e["w"])
                break
        else:
            out.append(dict(e))
    return out


def _racha(v, j, paso, minimo, ok=None, tope=40):
    """desde j, se aleja (paso ±1) mientras el valor sea ≥ minimo y BAJE (≥ 0,02 por cuadro; un empate vale si el
    siguiente baja). Devuelve el último índice de la racha (j si no avanza). `ok` = cuadros utilizables · `tope` = máx."""
    n = 0
    while n < tope:
        k = j + paso
        if not (0 <= k < len(v)) or v[k] < minimo or (ok and not ok[k]):
            break
        if v[k] <= v[j] - 0.02:
            j, n = k, n + 1
            continue
        k2 = k + paso
        if (abs(v[k] - v[j]) <= 0.02 and 0 <= k2 < len(v) and v[k2] >= minimo and v[k2] <= v[k] - 0.02
                and not (ok and not ok[k2])):
            j, n = k2, n + 2
            continue
        break
    return j


def _resumen(fr, est, entrada):
    if not fr or not est:
        return {"tipo": "sin medida (el texto no se separa del fondo)"}
    al = [x["alfa"] for x in fr]
    # u = alfa desde el que el texto «se ve»: 0,1 sobre el PISO (alfa de los cuadros sin el texto: el resto de otro texto
    # en el mismo lugar o la persona moviéndose dan 0,1-0,3 aunque el texto no esté)
    lejos = al[:3] if entrada else al[-3:]
    piso = max(0.0, st.median(lejos)) if len(al) >= 6 else 0.0
    u = round(min(0.5, piso + 0.1), 2)
    # «entero» = alfa ≥ 0,85 (con la persona moviéndose detrás la meseta queda en ~0,9) · la transición es la racha
    # CONTIGUA pegada al entero que BAJA al alejarse de él (una meseta de alfa parcial es resto de otro texto / la
    # persona, no el texto a medias) · un 1.er (último) cuadro visible que ya está ≥ 0,6 = CORTE: aparece (se va) de golpe
    paso = -1 if entrada else 1
    if entrada:
        ib = next((i for i, a in enumerate(al) if a >= 0.85), None)
    else:
        ib = next((i for i in range(len(al) - 1, -1, -1) if al[i] >= 0.85), None)     # último entero
    if ib is None:
        return {"tipo": "sin medida (alfa no llega a 0,85)"}
    ia = _racha(al, ib, paso, u)
    vecino = ib - 1 if entrada else ib + 1
    if 0 <= vecino < len(al) and al[ib] - al[vecino] >= 0.8:
        ia = ib                     # de golpe (lo que queda ≤ 0,2 al lado es fondo/persona, no el texto a medias)
    else:
        # el texto que entra DESPLAZADO (sube desde abajo) o tenue no pisa los píxeles del entero: alfa ~0 aunque se vea.
        # Se extiende con `pres` (píxeles de letra en la región) mientras el OCR no lea OTRO texto ahí en ese cuadro
        pr = [x.get("pres", 0) for x in fr]
        pp = st.median(pr[:3] if entrada else pr[-3:]) if len(pr) >= 6 else 0.0
        limpio = [not x.get("otro") for x in fr]
        ext = _racha(pr, ia, paso, pp + 0.15, ok=limpio, tope=6)
        if ext == ia and al[ia] >= 0.6:
            ib = ia                 # el 1.er (último) cuadro visible ya está casi entero
        ia = ext
    n = abs(ib - ia) + 1          # cuadros a medio estar + 1 (el entero en la entrada · el ya ido en la salida); 1 = CORTE
    vis = fr[ia]                                     # 1.er cuadro visible (entrada) / último visible (salida)
    hs, ws = est[3] - est[1], est[2] - est[0]
    r = {"cuadros": n, "desde_c": fr[min(ia, ib)]["c"], "hasta_c": fr[max(ia, ib)]["c"],
         "alfa": [x["alfa"] for x in fr[min(ia, ib):max(ia, ib) + 1]][:20], **({"piso": round(piso, 2)} if piso >= 0.05 else {})}
    tipos = []
    t = vis["tinta"]
    if n <= 1:
        tipos.append("CORTE")       # de golpe: escala/desplazamiento del cuadro visible no dicen nada (es el entero)
    elif t and hs > 0 and ws > 0:
        eh, ew = (t[3] - t[1]) / hs, (t[2] - t[0]) / ws
        dy = ((t[1] + t[3]) / 2 - (est[1] + est[3]) / 2) / hs
        dx = ((t[0] + t[2]) / 2 - (est[0] + est[2]) / 2) / ws
        r.update({"escala_alto": round(eh, 2), "escala_ancho": round(ew, 2), "dy_altos": round(dy, 2), "dx_anchos": round(dx, 2)})
        if eh < 0.85 and ew < 0.85:
            tipos.append(f"ESCALA ×{min(eh, ew):.2f}→1")
        elif eh > 1.15 and ew > 1.15:
            tipos.append(f"ESCALA ×{max(eh, ew):.2f}→1 (achica)")
        elif ew < 0.8 and eh >= 0.85:
            tipos.append("SE ARMA (crece a lo ancho: letra/palabra)")
        if abs(dy) >= 0.3:
            tipos.append(("SUBE" if dy > 0 else "BAJA") if entrada else ("SE VA ABAJO" if dy > 0 else "SE VA ARRIBA"))
        if abs(dx) >= 0.15:
            tipos.append("DESLIZA " + ("←" if (dx > 0) == entrada else "→"))
        hh = [(x["tinta"][3] - x["tinta"][1]) / hs for x in fr if x["tinta"]]
        if entrada and hh and max(hh) > 1.06 and abs(hh[-1] - 1) < 0.04:
            tipos.append(f"REBOTE ×{max(hh):.2f}")
    r["opac"] = [x["opac"] for x in fr[min(ia, ib):max(ia, ib) + 1]][:20]
    if n >= 2 and vis["opac"] < 0.7:
        tipos.append("FUNDIDO")
    elif n >= 2 and not tipos:
        tipos.append("GRADUAL (opaco, sin escala ni desplazamiento medibles)")
    r["tipo"] = " + ".join(dict.fromkeys(tipos)) or "?"
    return r


def run(out, vid, info):
    d = os.path.join(out, vid)
    src = os.path.join(out, f"{vid}.mp4")
    W, H, fps = info["w"], info["h"], info["fps"]
    K = 1080 / W
    bt.K = K
    bt.RAPIDO = True      # OCR cada cuadro: juntar_aperturas sin reiniciar (si no, O(n³): v20 no terminaba)
    O = json.load(open(os.path.join(d, "ocr.json"), encoding="utf-8"))
    dt = st.median([b[0] - a[0] for a, b in zip(O, O[1:])]) if len(O) > 1 else 1
    aviso = "" if round(dt * fps) <= 1 else f"⚠ OCR cada {round(dt * fps)} cuadros: entre lecturas no hay caja OCR"
    fw = os.path.join(d, "words.json")
    words = json.load(open(fw, encoding="utf-8"))["words"] if os.path.exists(fw) else []
    cortes = sorted(round(t * fps) for t, s in json.load(open(os.path.join(d, "cuts.json"))) if s >= bt.HARD)
    nfr = int(round(info["dur"] * fps))
    ocr_f = {round(t * fps): lines for t, lines in O}
    ev = bt.juntar_aperturas(bt.eventos_texto(O), words, dt)
    sel = _dedup([e for e in ev if st.median(e["h"]) * K >= ALTO_MIN], K)
    sel = [e for e in sel if e["t1"] - e["t0"] >= 1.5 / fps]
    sel = sorted(sorted(sel, key=lambda e: -st.median(e["h"]))[:MAX_EV], key=lambda e: e["t0"])
    specs, need = [], {}
    for k, e in enumerate(sel):
        h, w = st.median(e["h"]), st.median(e["w"])
        box = (e["cx"] - w / 2, e["cy"] - h / 2, e["cx"] + w / 2, e["cy"] + h / 2)
        mx, my = max(10, 0.25 * w), max(8, 0.5 * h)
        R = (max(0, int(box[0] - mx)), max(0, int(box[1] - my)), min(W, int(box[2] + mx)), min(H, int(box[3] + my)))
        f_in, f_full, f_out = round(e["t0"] * fps), round(e.get("t0o", e["t0"]) * fps), round(e["t1"] * fps)
        c_prev = max([c for c in cortes if c <= f_in], default=0)
        c_next = min([c for c in cortes if c > f_out], default=nfr)
        s = {"k": k, "e": e, "h": h, "box": box, "R": R, "f_in": f_in, "f_full": f_full, "f_out": f_out,
             "c_prev": c_prev, "c_next": c_next}
        if f_in - c_prev >= 3:
            s["ent"] = (max(c_prev, f_in - PRE - 2), min(f_full + POST, f_out),
                        list(range(max(c_prev, f_in - PRE - 2) + 1, min(f_full + POST, f_out) + 1))[:45])
        if c_next - f_out >= 3:
            after = min(c_next - 1, f_out + SAL_POST + 2, nfr - 1)
            fo = max(f_full, f_out - SAL_PRE)
            if after > f_out:
                s["sal"] = (after, fo, list(range(fo, after + 1))[:30])
        fs = set()
        for key in ("ent", "sal"):
            if key in s:
                fs |= {s[key][0], s[key][1], *s[key][2]}
        s["last"] = max(fs) if fs else -1
        for f in fs:
            need.setdefault(f, []).append(k)
        s["crops"] = {}
        specs.append(s)
    res = [None] * len(specs)

    def cerrar(s):
        e = s["e"]
        o = {"texto": e["txt"], "t0": round(e["t0"], 3), "t1": round(e["t1"], 3), "c_in": s["f_in"],
             "c_entero": s["f_full"], "c_out": s["f_out"], "caja_ocr": [round(v * K) for v in s["box"]],
             "alto_ocr": round(s["h"] * K), **({"lecturas": e["lecturas"]} if e.get("lecturas") else {})}
        for key, entrada in (("ent", True), ("sal", False)):
            nom = "entrada" if entrada else "salida"
            if key not in s:
                c = s["c_prev"] if entrada else s["c_next"]
                o[nom] = {"resumen": {"tipo": f"CON EL CORTE (c{c})" if 0 < c < nfr else ("desde el inicio" if entrada else "hasta el final"),
                                      "cuadros": 0}}
                continue
            ref, full, win = s[key]
            fr, est, fondo, col = _analiza(s["crops"], ref, full, win, s["R"], s["box"], K, fps, ocr_f, s["h"])
            # ¿había / hay otro texto en el mismo lugar? (subtítulo que reemplaza a otro: el alfa se ensucia)
            rng = range(ref, s["f_in"]) if entrada else range(s["f_out"] + 1, ref + 1)
            propias = {v.lower() for v in e.get("lecturas", [e["txt"]])}
            otros = {_caja_ocr(ocr_f.get(f, []), s["box"], s["h"])[1] for f in rng} - {""}
            from difflib import SequenceMatcher as SM
            ajeno = lambda x: not any(SM(None, x.lower(), p).ratio() >= 0.6 or x.lower() in p or p in x.lower() for p in propias)
            otros = {x for x in otros if ajeno(x)}
            for x in fr or []:
                if x.get("lee") and ajeno(x["lee"]):
                    x["otro"] = True       # el OCR lee OTRO texto en el lugar en ese cuadro (ensucia alfa/pres)
            o[nom] = {"ref_sin_texto": ref, "ref_entero": full, "fondo_mueve": fondo, "color_letra": col,
                      "tinta_estable": est, "resumen": _resumen(fr, est, entrada), "cuadros": fr}
            if otros:
                o[nom]["reemplaza" if entrada else "lo_reemplaza"] = sorted(otros, key=len)[-1]
        res[s["k"]] = o
        s["crops"] = None

    if specs:
        proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                                stdout=subprocess.PIPE)
        por_ultimo = {}
        for s in specs:
            por_ultimo.setdefault(s["last"], []).append(s)
        i = 0
        while True:
            buf = proc.stdout.read(W * H * 3)
            if len(buf) < W * H * 3:
                break
            if i in need:
                fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
                for k in need[i]:
                    R = specs[k]["R"]
                    specs[k]["crops"][i] = fr[R[1]:R[3], R[0]:R[2]].copy()
            for s in por_ultimo.get(i, []):
                cerrar(s)
            i += 1
        proc.wait()
        for s in specs:
            if res[s["k"]] is None:
                # el video decodifica MENOS cuadros que dur×fps (el último pedido no llegó): se mide con los que hay
                hay = set(s["crops"] or {})
                for key in ("ent", "sal"):
                    if key not in s:
                        continue
                    ref, full, win = s[key]
                    full = full if full in hay else max((f for f in hay if f <= full and f != ref), default=None)
                    if ref not in hay or full is None:
                        del s[key]
                    else:
                        s[key] = (ref, full, [f for f in win if f in hay])
                if s["crops"] is not None:
                    cerrar(s)
                else:
                    res[s["k"]] = {"texto": s["e"]["txt"], "c_in": s["f_in"], "c_out": s["f_out"], "error": "faltan cuadros"}
    json.dump({"fps": fps, "lienzo": [1080, 1920], "alto_min": ALTO_MIN, "aviso": aviso, "textos": res},
              open(os.path.join(d, "aperturas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    no_corte = sum(1 for r in res if any((r.get(x) or {}).get("resumen", {}).get("cuadros", 0) >= 2 for x in ("entrada", "salida")))
    print(vid, "APERTURAS", len(res), "textos ·", no_corte, "con entrada o salida de ≥ 2 cuadros", aviso)


def main(argv):
    out, only = _args(argv)
    idx = json.load(open(os.path.join(out, "index.json"), encoding="utf-8"))
    for vid, info in idx.items():
        if only and vid not in only:
            continue
        if not os.path.exists(os.path.join(out, vid, "ocr.json")):
            print(vid, "falta ocr.json (prep_refs frames)"); continue
        run(out, vid, info)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
