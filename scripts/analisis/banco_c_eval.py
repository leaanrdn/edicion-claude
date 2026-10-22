# -*- coding: utf-8 -*-
"""BANCO C - puntúa contra la verdad de R68 lo que dejaron banco_c_siglip.py, banco_c_siglip_trans.py y banco_c_gemma_tareas.py.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_c_eval.py [tipo trans overlays persona actividad] [--escribir]

  tipo       tipo_imagen (8 clases visuales y 10 clases con `quien` del banco B) y bn, por candidato
  trans      segunda lectura de transiciones: recall de las 7 de la verdad, falsos positivos y trans_P/R/tipo con sistema_vs_auditoria
  overlays   segunda lectura de overlays: clasificación de los grupos del OCR y overlays P/R con sistema_vs_auditoria
  persona    mirada / orientación / postura contra VERDAD_MD del banco B (ánimo: sin verdad, sólo distribución)
  actividad  texto libre: acierto por palabras clave de `desc` de la verdad
Con --escribir deja los JSON del sistema en _banco/C/sistema_<variante>/ para correr el comparador oficial.
"""
import json
import re
import sys
import unicodedata

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_c_comun import CLASES_V, REFS, SALIDA, VERDAD, leer, planos_verdad, verdad, visual_de  # noqa: E402

import sistema_vs_auditoria as SVA  # noqa: E402


def quien_b(ref):
    d = json.loads((VERDAD / "_banco" / "B" / "sistema" / f"{ref}.json").read_text(encoding="utf8"))
    return d["planos"]


def quien_de(ref, t0):
    for p in quien_b(ref):
        if abs(p["t0"] - t0) < 0.06:
            return p["quien"]
    return None


def a_tipo10(visual, quien, espejo=False):
    if visual == "persona":
        return "habla_a_camara" if quien == "aroll" else "persona_muda"
    if visual == "placa":
        return "endcard"
    if visual == "selfie" and espejo:
        return "selfie_espejo"
    return visual


# --------------------------------------------------------------------------------------------- tipo
G_A_VISUAL = {"3d": "3d", "2d": "2d", "selfie": "selfie", "selfie_espejo": "selfie", "pov": "pov", "producto": "producto",
              "endcard": "placa", "persona": "persona", "otro": "otro"}


def pred_gemma(f):
    j = f.get("json") or {}
    t = str(j.get("tipo", "")).strip().lower()
    return t if t in G_A_VISUAL else None


def pun_tipo(nombre, filas):
    """filas: [{ref,t0,tipo_pred(texto de la clase de Gemma o visual), bn_pred}]"""
    n = len(filas)
    ok8 = ok10 = nm = 0
    conf = {}
    fallos = []
    for f in filas:
        v = [p for p in planos_verdad(f["ref"]) if abs(p["t0"] - f["t0"]) < 1e-6][0]
        vis_v = visual_de(v["tipo_imagen"])
        pred = f["visual"]
        if pred is None:
            nm += 1
            continue
        conf[(vis_v, pred)] = conf.get((vis_v, pred), 0) + 1
        if pred == vis_v:
            ok8 += 1
        else:
            fallos.append(f"{f['ref']} {f['t0']:.1f} verdad={vis_v} pred={pred}")
        q = quien_de(f["ref"], f["t0"])
        if a_tipo10(pred, q, f.get("espejo")) == v["tipo_imagen"]:
            ok10 += 1
    bn_tp = bn_fp = bn_fn = bn_tn = 0
    for f in filas:
        v = [p for p in planos_verdad(f["ref"]) if abs(p["t0"] - f["t0"]) < 1e-6][0]
        if v["bn"] is None or f.get("bn") is None:
            continue
        if v["bn"] and f["bn"]:
            bn_tp += 1
        elif v["bn"]:
            bn_fn += 1
        elif f["bn"]:
            bn_fp += 1
        else:
            bn_tn += 1
    return {"candidato": nombre, "n": n, "visual8": f"{ok8}/{n}", "tipo10": f"{ok10}/{n}", "sin_respuesta": nm,
            "bn": f"{bn_tp + bn_tn}/{bn_tp + bn_tn + bn_fp + bn_fn} (tp{bn_tp} fp{bn_fp} fn{bn_fn})",
            "confusion": {f"{a}->{b}": c for (a, b), c in sorted(conf.items()) if a != b}, "fallos": fallos[:40]}


def eval_tipo():
    res = []
    # SigLIP
    for et in ("3", "3_pad", "3_r", "3_pad_r"):
        p = SALIDA / f"siglip_tipo_{et}.json"
        if not p.exists():
            continue
        d = json.loads(p.read_text(encoding="utf8"))
        for cand in ("zs", "sonda"):
            filas = [{"ref": r["ref"], "t0": r["t0"], "visual": r[cand], "bn": r["bn_dif"] > 0.02} for r in d["planos"]]
            res.append(pun_tipo(f"siglip {cand} n={et}", filas))
    for t in ("tipo1", "tipo3"):
        p = SALIDA / f"gemma_{t}.json"
        if not p.exists():
            continue
        d = json.loads(p.read_text(encoding="utf8"))
        filas = []
        for f in d["filas"]:
            tp = pred_gemma(f)
            j = f.get("json") or {}
            filas.append({"ref": f["ref"], "t0": f["t0"], "visual": G_A_VISUAL.get(tp) if tp else None,
                          "espejo": tp == "selfie_espejo", "bn": j.get("bn") if isinstance(j.get("bn"), bool) else None})
        segs = {}
        for f in d["filas"]:
            segs[f["ref"]] = segs.get(f["ref"], 0) + f["s"]
        r = pun_tipo(f"gemma-E4B {t}", filas)
        r["segundos_por_ref"] = {k[-3:]: round(v, 1) for k, v in segs.items()}
        res.append(r)
    return res


# ---------------------------------------------------------------------------------------- transiciones
T_A_VERDAD = {"disolvencia": "disolvencia", "luz": "luz", "desenfoque": "apertura", "zoom": "zoom"}


def sistema_trans(variante, decidir):
    """JSON del sistema por referencia: transiciones del paso B (deterministas) + lo que `decidir(evento)` agregue."""
    cand = leer("candidatos.json")
    out = {}
    for ref in REFS:
        v = verdad(ref)
        b = json.loads((VERDAD / "_paso-B" / f"{ref}.json").read_text(encoding="utf8"))
        trans = list(b["transiciones"])
        for e in cand[ref]["eventos"]:
            tp = decidir(ref, e)
            if tp and not any(abs(e["t"] - x["t"]) <= 0.4 for x in trans):
                trans.append({"t": e["t"], "tipo": tp, "dur": e["dur"], "fuente": variante})
        out[ref] = {"ref": ref, "transiciones": sorted(trans, key=lambda x: x["t"]), "planos": None}
    return out


def puntaje_sistema(sis_por_ref, metricas):
    tot = {m: {"num": 0, "den": 0} for m in metricas}
    for ref, sis in sis_por_ref.items():
        M = SVA.medir(sis, verdad(ref))
        for m in metricas:
            tot[m]["num"] += M[m]["num"]
            tot[m]["den"] += M[m]["den"]
    return {m: f"{t['num']}/{t['den']}" for m, t in tot.items()}


def eval_trans():
    res = []
    cand = leer("candidatos.json")
    base = sistema_trans("base", lambda r, e: None)
    res.append({"candidato": "base (paso B determinista, sin segunda lectura)",
                **puntaje_sistema(base, ["trans_P", "trans_R", "trans_tipo"])})
    # gemma
    p = SALIDA / "gemma_trans.json"
    if p.exists():
        d = json.loads(p.read_text(encoding="utf8"))
        mapa = {(f["ref"], f["i"]): ((f.get("json") or {}).get("tipo") or "").strip().lower() for f in d["filas"]}
        idx = {ref: {i: e for i, e in enumerate(cand[ref]["eventos"])} for ref in REFS}

        def dec(ref, e):
            i = cand[ref]["eventos"].index(e)
            return T_A_VERDAD.get(mapa.get((ref, i)))
        sis = sistema_trans("gemma", lambda r, e: dec(r, e) if e["origen"] != "normal" else None)
        r = {"candidato": "paso B + gemma-E4B (8 cuadros sueltos)", **puntaje_sistema(sis, ["trans_P", "trans_R", "trans_tipo"])}
        ok = tot = 0
        det = []
        for f in d["filas"]:
            pr = T_A_VERDAD.get((f.get("json") or {}).get("tipo", "").strip().lower(), "ninguna")
            ve = {"barra_luz": "luz"}.get(f["verdad"], f["verdad"])
            tot += 1
            ok += pr == ve
            if pr != ve:
                det.append(f"{f['ref']} {f['t']} {f['origen']} verdad={ve} pred={pr} crudo={f['crudo'][:40]!r}")
        r["clasif_eventos"] = f"{ok}/{tot}"
        r["segundos_por_ref"] = {}
        for f in d["filas"]:
            r["segundos_por_ref"][f["ref"][-3:]] = round(r["segundos_por_ref"].get(f["ref"][-3:], 0) + f["s"], 1)
        r["fallos"] = det
        res.append(r)
    # gemma trans2 (a_y_b_distintos + hay_mezcla + hay_destello) y mezcla por cuadro
    for nombre, fn in (("trans2", "gemma_trans2.json"), ("mezcla", "gemma_mezcla.json")):
        p = SALIDA / fn
        if not p.exists():
            continue
        d = json.loads(p.read_text(encoding="utf8"))
        for regla in (("distintos+mezcla", "cualquiera") if nombre == "trans2" else ("alguno", "dos_seguidos")):
            mapa = {}
            for f in d["filas"]:
                if nombre == "trans2":
                    j = f.get("json") or {}
                    if regla == "distintos+mezcla":
                        dis = bool(j.get("a_y_b_distintos")) and bool(j.get("hay_mezcla"))
                    else:
                        dis = bool(j.get("hay_mezcla"))
                    mapa[(f["ref"], f["i"])] = "disolvencia" if dis else (("luz" if j.get("hay_destello") else None))
                else:
                    m = f["mezcla"]
                    if regla == "alguno":
                        dis = any(x is True for x in m)
                    else:
                        dis = any(a is True and b is True for a, b in zip(m, m[1:]))
                    mapa[(f["ref"], f["i"])] = "disolvencia" if dis else None

            def dec(ref, e, mapa=mapa):
                return mapa.get((ref, cand[ref]["eventos"].index(e)))
            sis = sistema_trans(nombre, lambda r, e: dec(r, e) if e["origen"] != "normal" else None)
            tpd = fpd = fnd = 0
            for ref in REFS:
                for i, e in enumerate(cand[ref]["eventos"]):
                    if e["origen"] == "normal":
                        continue
                    pr = mapa.get((ref, i)) == "disolvencia"
                    ve = e["verdad"] == "disolvencia"
                    tpd += pr and ve
                    fpd += pr and not ve
                    fnd += (not pr) and ve
            res.append({"candidato": f"paso B + gemma {nombre} [{regla}]", "disolvencia": f"tp{tpd} fp{fpd} fn{fnd}",
                        **puntaje_sistema(sis, ["trans_P", "trans_R", "trans_tipo"])})
    # siglip mezcla
    p = SALIDA / "siglip_trans.json"
    if p.exists():
        d = json.loads(p.read_text(encoding="utf8"))
        pos = [x["puntaje"] for x in d["eventos"] if x["verdad"] == "disolvencia"]
        neg = [x["puntaje"] for x in d["eventos"] if x["verdad"] == "ninguna"]
        res.append({"candidato": "siglip mezcla de embeddings (puntaje)", "disolvencias": sorted(pos),
                    "negativos_top6": sorted(neg)[-6:], "n_neg": len(neg)})
    return res


# ------------------------------------------------------------------------------------------- overlays
def eval_overlays():
    res = []
    cand = leer("candidatos.json")
    for nombre, fn in (("gemma-E4B clase", "gemma_overlays.json"), ("gemma-E4B soporte", "gemma_overlays2.json"),
                       ("siglip zs", "siglip_trans.json")):
        p = SALIDA / fn
        if not p.exists():
            continue
        d = json.loads(p.read_text(encoding="utf8"))
        filas = d["filas"] if "filas" in d else d["overlays"]
        ok = tp = fp = fn_ = 0
        det = []
        pred_ed = {}
        for f in filas:
            if "json" in f:
                j = f.get("json") or {}
                cl = (j.get("clase") or {"flotante": "edicion"}.get(str(j.get("soporte")).lower(), j.get("soporte")) or "")
                cl = str(cl).strip().lower()
            else:
                cl = f["zs"]
            es = cl == "edicion"
            pred_ed[(f["ref"], f["i"])] = es
            ve = f["verdad"] == "edicion"
            ok += es == ve
            tp += es and ve
            fp += es and not ve
            fn_ += (not es) and ve
            if es != ve:
                det.append(f"{f['ref']} {f['i']} «{f['texto'][:25]}» verdad={f['verdad']} pred={cl}")
        sis = {}
        for ref in REFS:
            ov = []
            for i, g in enumerate(cand[ref]["grupos"]):
                if pred_ed.get((ref, i)):
                    for m in g["miembros"]:
                        ov.append({"t0": g["t0"], "t1": g["t1"], "tipo": m.get("tipo"), "texto": g["texto"], "caja": g["caja"]})
                    ov = ov[:0] + ov if False else ov
            sis[ref] = {"ref": ref, "overlays": _dedup(ov), "planos": None}
        res.append({"candidato": nombre, "grupos": f"{ok}/{len(filas)}", "tp": tp, "fp": fp, "fn": fn_,
                    **puntaje_sistema(sis, ["overlays", "overlays_P"]), "fallos": det})
    return res


def _dedup(ov):
    out, vistos = [], set()
    for o in ov:
        k = (round(o["t0"], 2), round(o["t1"], 2), o["texto"], o.get("tipo"))
        if k in vistos:
            continue
        vistos.add(k)
        out.append(o)
    return out


# --------------------------------------------------------------------------------------------- persona
def eval_persona():
    from banco_b_persona import VERDAD_MD
    p = SALIDA / "gemma_persona.json"
    if not p.exists():
        return []
    d = json.loads(p.read_text(encoding="utf8"))
    por = {(f["ref"], f["k"]): f for f in d["filas"]}
    n = {"mirada": [0, 0], "orient": [0, 0], "postura": [0, 0]}
    fallos = []
    for ref, k, campo, val in VERDAD_MD:
        f = por.get((ref, k))
        j = (f or {}).get("json") or {}
        if campo == "mirada":
            pr = j.get("mirada_a_camara")
        elif campo == "orient":
            pr = {"frente": "frente", "diagonal": "diagonal", "perfil": "perfil"}.get(j.get("orientacion"))
        else:
            pr = {"sentado": "sentado", "de_pie": "de_pie"}.get(j.get("postura"))
        n[campo][1] += 1
        if pr == val:
            n[campo][0] += 1
        else:
            fallos.append(f"{ref} k{k} {campo} verdad={val} gemma={pr}")
    animo = {}
    for f in d["filas"]:
        a = (f.get("json") or {}).get("animo")
        animo[a] = animo.get(a, 0) + 1
    segs = {}
    for f in d["filas"]:
        segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
    return [{"candidato": "gemma-E4B persona", **{c: f"{a}/{b}" for c, (a, b) in n.items()}, "animo_distribucion": animo,
             "segundos_por_ref": segs, "fallos": fallos}]


# ------------------------------------------------------------------------------------------- actividad
STOP = set("""con sin una uno unos unas del los las que por para como mas muy desde hasta entre sobre sus este esta esto
ese esa son esta estan tiene tienen hace hacen plano planos cuadro imagen video foto fondo parte dos tres cada otro otra
mismo misma solo sola luego abajo arriba izq der izquierda derecha casi tipo""".split())


def claves(desc):
    s = unicodedata.normalize("NFKD", desc.lower()).encode("ascii", "ignore").decode()
    pal = re.findall(r"[a-z]{4,}", s)
    return [w[:6] for w in pal if w not in STOP]


def eval_actividad():
    p = SALIDA / "gemma_actividad.json"
    if not p.exists():
        return []
    d = json.loads(p.read_text(encoding="utf8"))
    hit1 = hit2 = n = 0
    segs = {}
    fr = []
    for f in d["filas"]:
        v = [q for q in planos_verdad(f["ref"]) if abs(q["t0"] - f["t0"]) < 1e-6][0]
        ks = list(dict.fromkeys(claves(v["desc"])))
        txt = unicodedata.normalize("NFKD", f["texto"].lower()).encode("ascii", "ignore").decode()
        h = sum(1 for k in ks if k in txt)
        n += 1
        hit1 += h >= 1
        hit2 += h >= 2
        segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
        if h == 0:
            fr.append(f"{f['ref']} {f['t0']:.1f} verdad=«{v['desc'][:60]}» gemma=«{f['texto'][:70]}»")
    return [{"candidato": "gemma-E4B actividad (palabras clave de desc)", "n": n, ">=1 clave": f"{hit1}/{n}", ">=2 claves": f"{hit2}/{n}",
             "segundos_por_ref": segs, "sin_ninguna": fr[:25]}]


def eval_formas():
    p = SALIDA / "gemma_formas.json"
    if not p.exists():
        return []
    d = json.loads(p.read_text(encoding="utf8"))
    res = []
    for minimo in (1, 2):
        tp = fn_ = 0
        runs_fp = []
        reales = 0
        for ref in REFS:
            v = verdad(ref)
            ventanas = [(o["t0"], o["t1"]) for o in v["overlays"] if o["tipo"] in ("flecha", "circulo")]
            ventanas = sorted(set(ventanas))
            pos = sorted(f["t"] for f in d["filas"] if f["ref"] == ref and (f.get("json") or {}).get("forma") not in (None, "ninguna"))
            # rachas de segundos consecutivos
            rachas, cur = [], []
            for t in pos:
                if cur and t - cur[-1] > 1.01:
                    rachas.append(cur)
                    cur = []
                cur.append(t)
            if cur:
                rachas.append(cur)
            rachas = [r for r in rachas if len(r) >= minimo]
            for a, b in ventanas:
                reales += 1
                hit = any(r[-1] >= a - 0.5 and r[0] <= b + 0.5 for r in rachas)
                tp += hit
                fn_ += not hit
            for r in rachas:
                if not any(r[-1] >= a - 0.5 and r[0] <= b + 0.5 for a, b in ventanas):
                    runs_fp.append(f"{ref} {r[0]}-{r[-1]} s")
        res.append({"candidato": f"gemma-E4B formas 1 fps (racha >= {minimo} s)", "ventanas_verdad": reales, "detectadas": tp,
                    "falsas_rachas": len(runs_fp), "falsas": runs_fp[:30]})
    segs = {}
    for f in d["filas"]:
        segs[f["ref"][-3:]] = round(segs.get(f["ref"][-3:], 0) + f["s"], 1)
    res[0]["segundos_por_ref"] = segs
    return res


def eval_sistema(carpeta=None):
    """Puntúa lo que dejó banco_c_aplicar.py (JSON por referencia en el esquema de la verdad): tipo_imagen, bn, persona."""
    from pathlib import Path
    carpeta = Path(carpeta) if carpeta else SALIDA / "sistema"
    from banco_b_persona import VERDAD_MD
    n = ok10 = ok8 = bn_ok = bn_n = 0
    pers = {"mirada": [0, 0], "orient": [0, 0], "postura": [0, 0]}
    seg = {}
    for ref in REFS:
        p = carpeta / f"{ref}.json"
        if not p.exists():
            continue
        s = json.loads(p.read_text(encoding="utf8"))
        seg[ref[-3:]] = s["_meta_banco_c"]["segundos_total_ref"]
        vp = planos_verdad(ref)
        for k, (v, q) in enumerate(zip(vp, s["planos"])):
            n += 1
            ok10 += q.get("tipo_imagen") == v["tipo_imagen"]
            ok8 += visual_de(q.get("tipo_imagen")) == visual_de(v["tipo_imagen"])
            if v["bn"] is not None and q.get("bn") is not None:
                bn_n += 1
                bn_ok += q["bn"] == v["bn"]
        for r, k, campo, val in VERDAD_MD:
            if r == ref and k < len(s["planos"]) and s["planos"][k].get("persona"):
                pr = s["planos"][k]["persona"].get(campo)
                pers[campo][1] += 1
                pers[campo][0] += pr == val
    return [{"candidato": f"banco_c_aplicar ({carpeta.name})", "tipo10": f"{ok10}/{n}", "visual8": f"{ok8}/{n}", "bn": f"{bn_ok}/{bn_n}",
             **{c: f"{a}/{b}" for c, (a, b) in pers.items()}, "segundos_total_por_ref": seg}]


def main(argv):
    quiero = [a for a in argv if not a.startswith("--")] or ["tipo", "trans", "overlays", "formas", "persona", "actividad"]
    if "sistema" in quiero:
        for r in eval_sistema():
            print(json.dumps(r, ensure_ascii=False))
        return 0
    fn = {"tipo": eval_tipo, "trans": eval_trans, "overlays": eval_overlays, "persona": eval_persona, "actividad": eval_actividad,
          "formas": eval_formas}
    for q in quiero:
        print(f"===== {q}")
        for r in fn[q]():
            print(json.dumps(r, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
