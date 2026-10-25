# -*- coding: utf-8 -*-
"""Línea de tiempo en TEXTO por referencia (sale de prep_refs.py). Todo en lienzo 1080x1920.
    python build_timeline.py <OUT> [v01,v02]   -> <OUT>/vNN/TIMELINE.md"""
import sys, os, json, re, unicodedata, statistics as st

OUT = sys.argv[1]
ONLY = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else None
K = 1.5            # ancho real -> 1080; main() lo recalcula POR VIDEO (H62 ya viene en 1080: con 1,5 fijo todo salía ×1,5, 23-10)
HARD = 0.35        # escena >= esto = corte seguro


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
        W = json.load(open(os.path.join(d, "words.json"), encoding="utf-8")) if os.path.exists(os.path.join(d, "words.json")) else {"words": [], "text": "(sin transcribir)"}
        words = W["words"]
        dur = info["dur"]
        # 24-10: el paso del OCR/zoom sale de los DATOS (cada 2 cuadros = 0,067 s; el 23-10 era 1/3 s fijo)
        dt = st.median([b[0] - a[0] for a, b in zip(O, O[1:])]) if len(O) > 1 else 1 / 3
        denso = dt <= 0.1
        cada = f"cada {round(dt * info['fps'])} cuadros ({dt:.3f} s)"
        L = [f"# {vid} — {info['archivo']}", f"{dur:.1f} s · {info['w']}x{info['h']} · {info['fps']} fps · idioma {info['lang']}",
             "Coordenadas en LIENZO 1080x1920, PRIMERO respecto del ENCUADRE: techo y=0 · piso y=1920 · laterales x=0 y x=1080 "
             "(Leandro 23-10); la zona respecto de la cabeza/cuerpo también vale, de complemento. Mecánico: interpretar, no creer a ciegas.", ""]
        L.append("## Habla (Whisper medium; tramos por pausa ≥0,35 s)")
        L += habla(words) if words else ["(sin habla detectada)"]
        L.append("")
        hard = [c for c in C if c[1] >= HARD]
        soft = [c for c in C if c[1] < HARD]
        L.append(f"## Cortes de plano (escena ffmpeg) — {len(hard)} seguros (≥{HARD}) · {len(soft)} dudosos 0,15-0,35 (zoom seco, flash, movimiento o corte suave)")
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
                 + (f" o en 2 pasos seguidos del mismo lado (≤ {2 * dt:.2f} s: zoom SECO; más lento = progresivo)" if denso else f" ({dt:.2f} s)"))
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
            L.append(f"[{a:.2f}–{b:.2f}] {per} · {zt}")
        L.append("")
        ev = eventos_texto(O)
        L.append(f"## Textos en pantalla (OCR {cada}; {len(ev)} eventos) — t0–t1 | texto | px de la caja al techo · piso · lateral izq · lateral der | centro y % del alto | alto renglón (caja OCR) | ancho % | zona vs cabeza | ¿lo dice la voz?")
        L.append("(alto caja OCR ≈ 1,3-1,4 × altura de MAYÚSCULA; texto de pantallas/UI/afiches también aparece acá)")
        rows = []
        for e in sorted(ev, key=lambda e: (e["t0"], e["cy"])):
            hh = st.median(e["h"]) * K; ww = st.median(e["w"]) * K
            ps = pose_at(P, (e["t0"] + e["t1"]) / 2)
            z = zona(e["cy"], e["cx"], ps)
            dd = dicho(e["txt"], e["t0"], e["t1"] + dt, words)
            rows.append((e, hh, ww, z, dd))
            cx, cy = e["cx"] * K, e["cy"] * K
            bordes = (f"techo {cy - hh / 2:.0f} · piso {1920 - cy - hh / 2:.0f} · izq {cx - ww / 2:.0f} · der {1080 - cx - ww / 2:.0f}")
            L.append(f"{e['t0']:.2f}–{e['t1'] + dt:.2f} | {e['txt']} | {bordes} | y {cy / 19.2:.0f} % | {hh:.0f} | {ww / 1080 * 100:.0f} % | {z} | {dd}")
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
                L.append(f"{e['tipo']} | {e['t0']:.2f}–{e['t1']:.2f} | {e['t1'] - e['t0']:.2f} s | {cj} | "
                         f"{ap.get('tipo') or ap.get('motivo') or 'con el corte'} | {sa.get('tipo') or sa.get('motivo') or 'con el corte'}")
        fu = os.path.join(d, "FUENTES.md")
        if os.path.exists(fu):
            L += ["", open(fu, encoding="utf-8").read().rstrip()]
        open(os.path.join(d, "TIMELINE.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
        print(vid, "TIMELINE", len(L), "líneas")


if __name__ == "__main__":
    main()
