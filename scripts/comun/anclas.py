# -*- coding: utf-8 -*-
"""anclas.py — resolución COMPARTIDA de anclas textuales (`por`) contra timeline.json `words` (XC consolidación 17-11, fix 7).

Antes vivía copiada en zoom_palabra.resolver · emoji_sticker.partir_por/resolver · textos_renglones.partir_por/resolver_ancla
(y collage_bordes la usaba vía emoji_sticker). Ahora todos importan ESTO; los mensajes de error son los de siempre (golden de
cada test existente igual).

    partir_por("Mentra#2")            → ("Mentra", 2)     · «texto#n» = la ocurrencia n
    resolver(words, por, n)           → (i0, i1)          · índices de words de la ocurrencia elegida
        no está                → ErrorAncla «no está en timeline.json (words). Parecidas: …» (difflib, nunca adivina)
        más de una vez sin n   → ErrorAncla «está N veces: elegí con «por#n» …» con el contexto de cada una
        n fuera de rango       → ErrorAncla «#n: hay K ocurrencia(s)»
    ocurrencias(toks, objetivo)       → [(i_primera, i_ultima)] de la secuencia normalizada
    norm / limpio                     → minúscula, sin tildes ni puntuación (= keywords_auto P2a)

Énfasis = lo que se DICE (17-11): esto sólo encuentra palabras textuales; nunca elige ni reparte por reloj.
Test: scripts/verificar/test_cableado_xc.py (sección anclas) + los de cada herramienta.
"""
import difflib
import re
import unicodedata

PUNT = ".,¿?¡!:;\"“”«»…()[]'"                    # = keywords_auto.PUNT (P2a)


class ErrorAncla(Exception):
    pass


def limpio(t):                                   # copiada de keywords_auto.limpio (P2a)
    return str(t or "").strip().strip(PUNT).strip().lower()


def norm(t):                                     # = keywords_auto.norm (P2a): sin tildes ni puntuación
    s = unicodedata.normalize("NFD", limpio(t)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9%]", "", s)


def tokens(words):
    """[(i, norm)] de words, sin las vacías (puntuación suelta)."""
    toks = [(i, norm(w.get("text"))) for i, w in enumerate(words)]
    return [(i, t) for i, t in toks if t]


def objetivo(por):
    return [norm(x) for x in str(por or "").split() if norm(x)]


def ocurrencias(toks, objetivo):
    """[(i_primera, i_ultima)] (índices de words) donde aparece la secuencia normalizada `objetivo`."""
    k = len(objetivo)
    return [(toks[p][0], toks[p + k - 1][0]) for p in range(len(toks) - k + 1)
            if [t for _, t in toks[p:p + k]] == objetivo]


def contexto(words, i0, i1, ancho=4):
    a, b = max(0, i0 - ancho), min(len(words), i1 + ancho + 1)
    return " ".join(("«" if j == i0 else "") + str(words[j]["text"]) + ("»" if j == i1 else "") for j in range(a, b))


def partir_por(por, n=None):
    """«texto#n» → (texto, n)."""
    por = str(por or "").strip()
    m = re.fullmatch(r"(.*?)#(\d+)", por)
    if m:
        por, n = m.group(1).strip(), int(m.group(2))
    return por, (int(n) if n else None)


def resolver(words, por, n=None, toks=None, etiqueta=None):
    """(i0, i1) de words: la ocurrencia n de `por`. `toks` (de tokens(words)) para no recalcular; `etiqueta(i0)` → texto
    extra entre corchetes en cada candidata de «está N veces» (zoom_palabra: si cae en a-roll full)."""
    toks = tokens(words) if toks is None else toks
    obj = objetivo(por)
    if not obj:
        raise ErrorAncla("sin palabras")
    occ = ocurrencias(toks, obj)
    if not occ:
        frases = {" ".join(t for _, t in toks[p:p + len(obj)]): toks[p][0] for p in range(len(toks) - len(obj) + 1)}
        cerca = difflib.get_close_matches(" ".join(obj), list(frases), n=5, cutoff=0.6)
        raise ErrorAncla("no está en timeline.json (words). Parecidas: " + (" · ".join(
            f"«{c}» {float(words[frases[c]]['s']):.2f} s" for c in cerca) or "ninguna"))
    if n is None and len(occ) > 1:
        raise ErrorAncla(f"está {len(occ)} veces: elegí con «{por}#n» o \"n\": " + " · ".join(
            f"#{k + 1} {float(words[i0]['s']):.2f} s {contexto(words, i0, i1)}" + (f" [{etiqueta(i0)}]" if etiqueta else "")
            for k, (i0, i1) in enumerate(occ)))
    if n is not None and not 1 <= n <= len(occ):
        raise ErrorAncla(f"#{n}: hay {len(occ)} ocurrencia(s)")
    return occ[(n or 1) - 1]


def tiempo(words, por, n=None):
    """(s, e) en segundos de la ocurrencia: arranque de la 1.ª palabra y fin de la última (para el cableado de editar.py)."""
    i0, i1 = resolver(words, *partir_por(por, n))
    return float(words[i0]["s"]), float(words[i1]["e"])
