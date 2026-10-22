# -*- coding: utf-8 -*-
"""placas_auto.py — las PLACAS de ugc-dinámico elegidas SOLAS a partir de lo que se dice (Leandro 03-10: «quiero que lo
hagas vos sin que yo tenga que decirte dónde y cómo» · «darte un video en crudo y lo editas como te parezca»).

    from placas_auto import sugerir; specs = sugerir(words)      # words = [{text, s, e}] del timeline

Lo usa `ugc_dinamico.py` cuando la pieza NO trae `"placas"` en `_edicion.json` (o trae `"placas": "auto"`): escribe
`<pieza>/_placas_auto.json` y `render_ugc.py` lo lee. Cada placa sale de un MOMENTO del habla y con sus palabras
(nada inventado; `/marcas`):
  comparacion   «curarlo no se puede, pero bajarlo sí» → a «Curarlo / no se puede» · b «Bajarlo / sí»
  linea_tiempo  ≥ 2 tiempos en una oración («a las 2 semanas lo notan, al mes afloja») → hitos con su verbo
  lista         la OFERTA dicha (≥ 2 de 2x1 · envío gratis · N días de garantía · descuento)
  contador      un número con su sustantivo («más de 5000 personas») — nunca la dosis (gotas: regla de copy)
  titulo        la MARCA nombrada («Mentra, un gotero sublingual … de 7 activos») → chico «gotero sublingual»,
                grande «Mentra», cápsula «7 activos»
Prioridad en ese orden; UNA por oración; nunca en el HOOK (las primeras oraciones hasta ~7 s: la cara arma
confianza; tampoco va b-roll ahí); ≤ 34 letras (lo garantiza el gate de `render_ugc`); las que se pisan las saca
`render_ugc.tiempos` con el criterio de lectura (gana la de más prioridad).
"""
import re
import unicodedata

NUM = {"un": 1, "una": 1, "uno": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6, "siete": 7, "ocho": 8,
       "nueve": 9, "diez": 10, "quince": 15, "veinte": 20, "treinta": 30, "sesenta": 60, "noventa": 90, "cien": 100}
UNIDAD = {"dia": "día", "dias": "días", "semana": "semana", "semanas": "semanas", "mes": "mes", "meses": "meses",
          "ano": "año", "anos": "años"}
NO_CONTAR = {"gotas", "gotitas", "gota", "x1", "por"}   # la dosis no se destaca (copy); 2x1 va en la oferta
ARTIC = {"el", "la", "los", "las", "un", "una", "de", "del", "y", "que", "lo", "le", "se"}
HOOK_S = 7.0


def n(t):
    t = unicodedata.normalize("NFD", (t or "").lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn" and (c.isalnum()))


def limpio(t):
    return re.sub(r"^[¿¡\"“«]+|[.,;:!?…\"”»]+$", "", (t or "").strip())


def num(tok):
    t = n(tok)
    if t.isdigit(): return int(t)
    return NUM.get(t)


def oraciones(words):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if re.search(r"[.?!…]$", w["text"].strip()) or i == len(words) - 1:
            out.append(cur); cur = []
    return out


def _cap(s):
    return s[:1].upper() + s[1:]


def comparacion(ws, idx):
    """«X no se puede, pero Y sí» (y variantes «no sirve / no funciona … pero … sí»)."""
    T = [n(ws[i]["text"]) for i in idx]
    for k in range(1, len(T) - 3):
        if T[k] == "no" and T[k + 1] in ("se", "sirve", "funciona", "alcanza") and (T[k + 1] != "se" or T[k + 2] == "puede"):
            fin_a = k + (2 if T[k + 1] == "se" else 1)
            j = next((j for j in range(fin_a + 1, min(len(T) - 1, fin_a + 6)) if T[j] == "pero"), None)
            if j is None or j + 2 >= len(T) or T[j + 2] != "si": continue
            wa, wb = limpio(ws[idx[k - 1]]["text"]), limpio(ws[idx[j + 1]]["text"])
            return {"tipo": "comparacion",
                    "datos": {"a": {"titulo": _cap(wa), "linea": " ".join(limpio(ws[idx[x]]["text"]) for x in range(k, fin_a + 1))},
                              "b": {"titulo": _cap(wb), "linea": "sí"}}, "_por": "contraste «no … pero … sí»",
                    "_i": (idx[k - 1], idx[j + 2])}
    return None


def linea_tiempo(ws, idx):
    """≥ 2 tiempos en la oración: «a las dos semanas lo notan, al mes afloja»."""
    T = [n(ws[i]["text"]) for i in idx]; hitos = []
    k = 0
    while k < len(T):
        cant, uni, fin = None, None, None
        if T[k] == "al" and k + 1 < len(T) and T[k + 1] in UNIDAD:                      # «al mes»
            cant, uni, fin = 1, T[k + 1], k + 1
        elif num(ws[idx[k]]["text"]) and k + 1 < len(T) and T[k + 1] in UNIDAD:          # «dos semanas» / «2 semanas»
            cant, uni, fin = num(ws[idx[k]]["text"]), T[k + 1], k + 1
        if cant:
            sub = []
            for x in range(fin + 1, min(len(T), fin + 4)):
                w = limpio(ws[idx[x]]["text"])
                if T[x] in ("y", "pero") or not w: break
                sub.append(w)
                if re.search(r"[,.;]$", ws[idx[x]]["text"]): break
            sub = [w for w in sub if n(w) not in ("a", "las", "los")][:2]
            ini = k - (1 if k > 0 and T[k - 1] in ("las", "los") else 0) - (1 if k > 1 and T[k - 2] == "a" else 0)
            hitos.append({"rotulo": f"{cant} {UNIDAD[uni] if cant != 1 else UNIDAD[uni].rstrip('s') if uni != 'mes' else 'mes'}",
                          "sub": " ".join(sub), "_i": (idx[max(0, ini)], idx[min(len(idx) - 1, fin + len(sub))])})
            k = fin + 1; continue
        k += 1
    if len(hitos) < 2: return None
    hitos = hitos[:3]
    d = {"hitos": [{"rotulo": h["rotulo"], **({"sub": h["sub"]} if h["sub"] else {})} for h in hitos]}
    return {"tipo": "linea_tiempo", "desde": ws[hitos[0]["_i"][0]]["text"], "hasta": ws[hitos[-1]["_i"][1]]["text"],
            "datos": d, "_por": "≥ 2 tiempos en la oración", "_i": (hitos[0]["_i"][0], hitos[-1]["_i"][1])}


def oferta(ws, idx):
    T = [n(ws[i]["text"]) for i in idx]; txt = " ".join(T)
    items, pos = [], []
    m2 = next((k for k, t in enumerate(T) if t in ("2x1",) or (t == "2" and k + 1 < len(T) and T[k + 1] in ("x1", "x"))), None)
    if m2 is not None: items.append("2x1"); pos.append(m2)
    me = next((k for k in range(len(T) - 1) if T[k] == "envio" and T[k + 1] == "gratis"), None)
    if me is not None: items.append("Envío gratis"); pos.append(me + 1)
    mg = next((k for k, t in enumerate(T) if t == "garantia"), None)
    if mg is not None:
        d = next((num(ws[idx[x]]["text"]) for x in range(max(0, mg - 4), mg) if num(ws[idx[x]]["text"])), None)
        items.append(f"{d} días de garantía" if d else "Garantía"); pos.append(mg)
    if "descuento" in txt and len(items) < 3: items.append("Descuento"); pos.append(T.index("descuento"))
    if len(items) < 2: return None
    a, b = min(pos), max(pos)
    return {"tipo": "lista", "desde": ws[idx[a]]["text"], "hasta": ws[idx[b]]["text"], "datos": {"items": items},
            "_por": "oferta dicha", "_i": (idx[a], idx[b])}


def contador(ws, idx):
    T = [n(ws[i]["text"]) for i in idx]
    for k, t in enumerate(T):
        v = int(t) if t.isdigit() else None
        if v is None or v < 3 or k + 1 >= len(T) or T[k + 1] in NO_CONTAR or not T[k + 1].isalpha(): continue
        if 1900 <= v <= 2100: continue                                       # un año
        rot = []
        for x in range(k + 1, min(len(T), k + 4)):
            w = limpio(ws[idx[x]]["text"])
            if not w or T[x] in ("y", "que", "pero"): break
            rot.append(w)
            if re.search(r"[,.;]$", ws[idx[x]]["text"]) or len(" ".join(rot)) >= 18: break
        while rot and n(rot[-1]) in ARTIC: rot.pop()
        mas = k >= 2 and T[k - 2] == "mas" and T[k - 1] == "de"
        a = idx[k - 2] if mas else idx[k]
        return {"tipo": "contador", "desde": ws[a]["text"], "hasta": ws[idx[k + len(rot)]]["text"],
                "datos": {"numero": v, "prefijo": "+" if mas else "", "rotulo": " ".join(rot)},
                "_por": "número dicho con su sustantivo", "_i": (a, idx[k + len(rot)])}
    return None


def marca(ws, idx, nombre="mentra"):
    T = [n(ws[i]["text"]) for i in idx]
    if nombre not in T: return None
    k = T.index(nombre)
    desc = []
    for x in range(k + 1, min(len(T), k + 6)):
        if T[x] in ("es", "un", "una", "el"): continue
        if T[x] in ("con", "que", "para", "de") and desc: break
        desc.append(limpio(ws[idx[x]]["text"]))
        if len(desc) == 2: break
    act = next((f"{T[x]} {limpio(ws[idx[x + 1]]['text'])}" for x in range(k, len(T) - 1)
                if T[x].isdigit() and T[x + 1] in ("activos", "nutrientes", "ingredientes")), None)
    d = {"grande": limpio(ws[idx[k]]["text"]).capitalize()}
    if desc: d["chico"] = " ".join(desc)
    if act: d["pildora"] = act
    fin = idx[min(len(idx) - 1, k + 1 + len(desc))]
    return {"tipo": "titulo", "desde": ws[idx[k]]["text"], "hasta": ws[fin]["text"], "datos": d,
            "_por": "la marca nombrada", "_i": (idx[k], fin)}


def sugerir(words, marca_nombre="mentra"):
    ws = [{"text": w.get("text", ""), "s": w["s"], "e": w["e"]} for w in words if w.get("text")]
    if not ws: return []
    t_hook = ws[0]["s"] + HOOK_S
    out = []
    for idx in oraciones(ws):
        if ws[idx[-1]]["e"] <= t_hook or ws[idx[0]]["s"] < ws[0]["s"] + 2.0: continue   # nunca en el hook
        for f in (comparacion, linea_tiempo, oferta, contador, lambda w, i: marca(w, i, marca_nombre)):
            p = f(ws, idx)
            if p:
                # desde/hasta = 3 y 2 palabras DICHAS (render_ugc.buscar las busca en orden: una sola se repite)
                a, b = p.pop("_i")
                p["desde"] = " ".join(limpio(w["text"]) for w in ws[a:a + 3])
                p["hasta"] = " ".join(limpio(w["text"]) for w in ws[max(a, b - 1):b + 1])
                p["_t"] = ws[a]["s"]; out.append(p); break
    return out
