# -*- coding: utf-8 -*-
"""BANCO C - puntúa lo de banco_c_gemma_v2.py (preguntas cerradas por logits) contra la verdad de R68.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_c_eval2.py [tipo persona overlays mezcla formas actividad combo]

Reusa banco_c_eval (mismo puntaje oficial: sistema_vs_auditoria.medir). Umbrales = UN valor único por tarea (declarado abajo).
"""
import json
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
import banco_c_eval as E  # noqa: E402
from banco_c_comun import REFS, SALIDA, leer, planos_verdad, verdad, visual_de  # noqa: E402

U_MEZCLA = 0.5      # probabilidad de «dos escenas superpuestas» por cuadro (cuadro suelto)
U_MEZCLA3 = 0.7     # idem con A y B de referencia (la probabilidad base es más alta: se usa un umbral más alto)
U_FORMA = 0.5
RACHA_FORMA = 2     # segundos seguidos


def ev_tipo():
    res = []
    for t in ("tipo1", "tipo3", "tipo1r", "tipo3r"):
        p = SALIDA / f"gemma2_{t}.json"
        if not p.exists():
            continue
        d = leer(f"gemma2_{t}.json")
        filas = [{"ref": f["ref"], "t0": f["t0"], "visual": E.G_A_VISUAL.get(f["tipo"]),
                  "espejo": f["tipo"] == "selfie_espejo", "bn": None} for f in d["filas"]]
        r = E.pun_tipo(f"gemma-E4B v2 letra {t}", filas)
        segs = {}
        for f in d["filas"]:
            segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
        r["segundos_por_ref"] = segs
        res.append(r)
    return res


def ev_persona():
    from banco_b_persona import VERDAD_MD
    p = SALIDA / "gemma2_persona.json"
    if not p.exists():
        return []
    d = leer("gemma2_persona.json")
    por = {(f["ref"], f["k"]): f for f in d["filas"]}
    n = {"mirada": [0, 0], "orient": [0, 0], "postura": [0, 0]}
    fallos = []
    for ref, k, campo, val in VERDAD_MD:
        pr = por[(ref, k)][campo]
        if campo == "orient" and pr == "espalda":
            pr = None
        n[campo][1] += 1
        if pr == val:
            n[campo][0] += 1
        else:
            fallos.append(f"{ref} k{k} {campo} verdad={val} gemma={pr}")
    animo = {}
    for f in d["filas"]:
        animo[f["animo"]] = animo.get(f["animo"], 0) + 1
    segs = {}
    for f in d["filas"]:
        segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
    return [{"candidato": "gemma-E4B v2 persona (4 preguntas, logits)", **{c: f"{a}/{b}" for c, (a, b) in n.items()},
             "animo_distribucion": animo, "segundos_por_ref": segs, "fallos": fallos}]


def ev_overlays():
    p = SALIDA / "gemma2_overlays.json"
    if not p.exists():
        return []
    d = leer("gemma2_overlays.json")
    cand = leer("candidatos.json")
    res = []
    for nombre, regla in (("argmax (A=edicion)", lambda f: f["op"] == "A"), ("pA>=0,5", lambda f: f["pr"]["A"] >= 0.5),
                          ("pA>=0,8", lambda f: f["pr"]["A"] >= 0.8)):
        ok = tp = fp = fn = 0
        pred = {}
        det = []
        for f in d["filas"]:
            es = regla(f)
            ve = f["verdad"] == "edicion"
            pred[(f["ref"], f["i"])] = es
            ok += es == ve
            tp += es and ve
            fp += es and not ve
            fn += (not es) and ve
            if es != ve:
                det.append(f"{f['ref']} {f['i']} «{f['texto'][:25]}» verdad={f['verdad']} pr={f['pr']}")
        sis = {}
        for ref in REFS:
            ov = []
            for i, g in enumerate(cand[ref]["grupos"]):
                if pred.get((ref, i)):
                    for m in g["miembros"]:
                        ov.append({"t0": g["t0"], "t1": g["t1"], "tipo": m.get("tipo"), "texto": g["texto"], "caja": g["caja"]})
            sis[ref] = {"ref": ref, "overlays": E._dedup(ov), "planos": None}
        res.append({"candidato": f"gemma-E4B v2 overlays [{nombre}]", "grupos": f"{ok}/{len(d['filas'])}", "tp": tp, "fp": fp, "fn": fn,
                    **E.puntaje_sistema(sis, ["overlays", "overlays_P"]), "fallos": det[:14]})
    segs = {}
    for f in d["filas"]:
        segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
    res[0]["segundos_por_ref"] = segs
    return res


def puntaje_mezcla(pA, regla):
    x = [v for v in pA if v is not None]
    if len(x) == len(pA):          # mezcla por cuadro suelto: los extremos (A y B puros) no cuentan
        x = x[1:-1]
    if regla == "alguno":
        return max(x)
    return max(min(a, b) for a, b in zip(x, x[1:]))      # dos cuadros seguidos (el menor de los dos)


def ev_mezcla():
    res = []
    cand = leer("candidatos.json")
    for fn, umbral, titulo in (("gemma2_mezcla.json", U_MEZCLA, "cuadro suelto"),
                               ("gemma2_mezcla3.json", U_MEZCLA3, "cuadro + A y B de referencia (140 tok)"),
                               ("gemma2_mezcla3_280.json", U_MEZCLA3, "cuadro + A y B de referencia (280 tok)"),
                               ("gemma2_mezcla3_70.json", U_MEZCLA3, "cuadro + A y B de referencia (70 tok)")):
        if not (SALIDA / fn).exists():
            continue
        d = leer(fn)
        for regla in ("alguno", "dos_seguidos"):
            puntos = [(puntaje_mezcla(f["pA"], regla), f) for f in d["filas"] if f["origen"] != "normal"]
            pos = sorted(round(s, 3) for s, f in puntos if f["verdad"] == "disolvencia")
            neg = sorted((round(s, 3), f["ref"][-3:], f["t"]) for s, f in puntos if f["verdad"] == "ninguna")
            mapa = {(f["ref"], f["i"]): ("disolvencia" if s >= umbral else None) for s, f in puntos}

            def dec(ref, e, mapa=mapa):
                return mapa.get((ref, cand[ref]["eventos"].index(e)))
            sis = E.sistema_trans("gemma2", lambda r, e: dec(r, e) if e["origen"] != "normal" else None)
            tpd = sum(1 for s, f in puntos if s >= umbral and f["verdad"] == "disolvencia")
            fpd = [(f["ref"][-3:], f["t"]) for s, f in puntos if s >= umbral and f["verdad"] != "disolvencia"]
            r = {"candidato": f"paso B + gemma v2 mezcla {titulo} [{regla}, umbral {umbral}]",
                 "disolvencia": f"tp{tpd} fp{len(fpd)} fn{len(pos) - tpd}", "falsos": fpd, "puntaje_disolvencias": pos,
                 "negativos_top5": neg[-5:], **E.puntaje_sistema(sis, ["trans_P", "trans_R", "trans_tipo"])}
            segs = {}
            for f in d["filas"]:
                segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
            r["segundos_por_ref"] = segs
            res.append(r)
    return res


def ev_formas():
    p = SALIDA / "gemma2_formas.json"
    if not p.exists():
        return []
    d = leer("gemma2_formas.json")
    res = []
    for minimo in (1, 2, 3):
        tp = reales = 0
        fps = []
        for ref in REFS:
            v = verdad(ref)
            vent = sorted(set((o["t0"], o["t1"]) for o in v["overlays"] if o["tipo"] in ("flecha", "circulo")))
            pos = sorted(f["t"] for f in d["filas"] if f["ref"] == ref and f["pA"] >= U_FORMA)
            rachas, cur = [], []
            for t in pos:
                if cur and t - cur[-1] > 1.01:
                    rachas.append(cur)
                    cur = []
                cur.append(t)
            if cur:
                rachas.append(cur)
            rachas = [r for r in rachas if len(r) >= minimo]
            for a, b in vent:
                reales += 1
                tp += any(r[-1] >= a - 0.5 and r[0] <= b + 0.5 for r in rachas)
            for r in rachas:
                if not any(r[-1] >= a - 0.5 and r[0] <= b + 0.5 for a, b in vent):
                    fps.append(f"{ref} {r[0]}-{r[-1]}")
        res.append({"candidato": f"gemma-E4B v2 formas 1 fps [racha>={minimo}, umbral {U_FORMA}]", "ventanas_verdad": reales,
                    "detectadas": tp, "falsas_rachas": len(fps), "falsas": fps[:25]})
    segs = {}
    for f in d["filas"]:
        segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
    res[0]["segundos_por_ref"] = segs
    return res


def rachas_de(pos, minimo):
    rachas, cur = [], []
    for t in sorted(pos):
        if cur and t - cur[-1] > 1.01:
            rachas.append(cur)
            cur = []
        cur.append(t)
    if cur:
        rachas.append(cur)
    return [r for r in rachas if len(r) >= minimo]


def ev_formas2():
    p = SALIDA / "gemma2_formas2.json"
    if not p.exists():
        return []
    d = leer("gemma2_formas2.json")
    ov = leer("gemma2_overlays.json") if (SALIDA / "gemma2_overlays.json").exists() else None
    cand = leer("candidatos.json")
    res = []
    for minimo in (2, 3):
        tp = fn = 0
        fps = []
        formas_sis = {r: [] for r in REFS}
        for ref in REFS:
            v = verdad(ref)
            for tipo, clave in (("flecha", "pF"), ("circulo", "pC")):
                vent = sorted(set((o["t0"], o["t1"]) for o in v["overlays"] if o["tipo"] == tipo))
                rs = rachas_de([f["t"] for f in d["filas"] if f["ref"] == ref and f[clave] >= U_FORMA], minimo)
                for a, b in vent:
                    hit = any(r[-1] >= a - 0.5 and r[0] <= b + 0.5 for r in rs)
                    tp += hit
                    fn += not hit
                for r in rs:
                    formas_sis[ref].append({"t0": r[0], "t1": r[-1] + 1.0, "tipo": tipo, "texto": None, "caja": None})
                    if not any(r[-1] >= a - 0.5 and r[0] <= b + 0.5 for a, b in vent):
                        fps.append(f"{ref[-3:]} {tipo} {r[0]}-{r[-1]}")
        # integrado con los rótulos de texto que Gemma marca como edición
        sis = {}
        for ref in REFS:
            lst = list(formas_sis[ref])
            if ov:
                for f in ov["filas"]:
                    if f["ref"] == ref and f["op"] == "A":
                        g = cand[ref]["grupos"][f["i"]]
                        for m in g["miembros"]:
                            lst.append({"t0": g["t0"], "t1": g["t1"], "tipo": m.get("tipo"), "texto": g["texto"], "caja": g["caja"]})
            sis[ref] = {"ref": ref, "overlays": E._dedup([dict(x, texto=x["texto"] or "") for x in lst]), "planos": None}
        res.append({"candidato": f"gemma-E4B v2 flecha/círculo por 1 fps [racha>={minimo}, umbral {U_FORMA}] + texto de edición",
                    "ventanas_flecha_circulo": f"{tp}/{tp + fn}", "falsas_rachas": len(fps), "falsas": fps[:20],
                    **E.puntaje_sistema(sis, ["overlays", "overlays_P"])})
    segs = {}
    for f in d["filas"]:
        segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
    res[0]["segundos_por_ref"] = segs
    return res


def ev_sexo():
    """Sexo de la persona principal contra las palabras de `desc` de la verdad (sólo planos cuya desc nombra UN sexo)."""
    import re
    import unicodedata
    p = SALIDA / "gemma2_sexo.json"
    if not p.exists():
        return []
    d = leer("gemma2_sexo.json")
    Mh = re.compile(r"\b(hombre|medico|doctor|anciano|abuelo|obrero|chico|joven|senor|varon)\b")
    Fm = re.compile(r"\b(mujer|medica|doctora|abuela|chica|senora)\b")
    n = ok = 0
    mal = []
    for f in d["filas"]:
        v = [q for q in planos_verdad(f["ref"]) if abs(q["t0"] - f["t0"]) < 1e-6][0]
        s = unicodedata.normalize("NFKD", v["desc"].lower()).encode("ascii", "ignore").decode()
        a, b = bool(Mh.search(s)), bool(Fm.search(s))
        if a == b:
            continue
        n += 1
        pr = f["sexo"]
        if (a and pr == "hombre") or (b and pr == "mujer"):
            ok += 1
        else:
            mal.append(f"{f['ref'][-3:]} {f['t0']:.1f} verdad={'hombre' if a else 'mujer'} gemma={pr} | {v['desc'][:50]}")
    segs = {}
    for f in d["filas"]:
        segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
    return [{"candidato": "gemma-E4B v2 sexo (recorte del b-roll, 1 cuadro)", "sexo_explicito_en_desc": f"{ok}/{n}", "segundos_por_ref": segs,
             "fallos": mal[:20]}]


def ev_actividad():
    p = SALIDA / "gemma2_actividad.json"
    if not p.exists():
        return []
    d = leer("gemma2_actividad.json")
    hit1 = hit2 = n = 0
    segs = {}
    for f in d["filas"]:
        v = [q for q in planos_verdad(f["ref"]) if abs(q["t0"] - f["t0"]) < 1e-6][0]
        ks = list(dict.fromkeys(E.claves(v["desc"])))
        import unicodedata
        txt = unicodedata.normalize("NFKD", f["texto"].lower()).encode("ascii", "ignore").decode()
        h = sum(1 for k in ks if k in txt)
        n += 1
        hit1 += h >= 1
        hit2 += h >= 2
        segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
    return [{"candidato": "gemma-E4B v2 actividad (<=10 palabras, 3 cuadros a 70 tokens)", "n": n, ">=1 clave": f"{hit1}/{n}",
             ">=2 claves": f"{hit2}/{n}", "segundos_por_ref": segs}]


def main(argv):
    quiero = [a for a in argv if not a.startswith("--")] or ["tipo", "persona", "overlays", "mezcla", "formas", "actividad"]
    fn = {"tipo": ev_tipo, "persona": ev_persona, "overlays": ev_overlays, "mezcla": ev_mezcla, "formas": ev_formas,
          "formas2": ev_formas2, "actividad": ev_actividad, "sexo": ev_sexo}
    for q in quiero:
        print(f"===== {q}")
        for r in fn[q]():
            print(json.dumps(r, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
