# -*- coding: utf-8 -*-
"""BANCO C.2 - candidatos de la SEGUNDA LECTURA, todos locales (sin Gemini): eventos de transición y grupos de overlay del OCR.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_c_cand.py

TRANSICIONES: `transiciones_video.candidatos(video, planos)` (umbrales bajos + cambios de plano sin impulso; los planos son los
CORTES DETECTADOS por el banco B: `_banco/B/sistema_cortes/<ref>.json`, no los de la verdad) + los eventos `normales` que ya
detecta el paso B. Por cada evento se guardan `NF` cuadros sueltos (ventana [t-0,2 ; t+dur+0,2]) para el modelo de visión.
Etiqueta de la verdad por evento (sólo para puntuar): tipo de la transición de la verdad a <= 0,8 s, o «ninguna».
OVERLAYS: los overlays con fuente OCR de `_paso-A/<ref>.json` agrupados como en segunda_lectura.agrupar; un cuadro del medio
del grupo con su caja. Etiqueta de la verdad: «edicion» si solapa en el tiempo (y la caja, si la verdad la trae) con un overlay
de la verdad, si no «no_edicion».
Salida: _banco/C/candidatos.json
"""
import json
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_c_comun import CACHE, RAIZ, REFS, VERDAD, cuadro, guardar, hasta_de, planos_verdad, video, verdad  # noqa: E402

import segunda_lectura as SL  # noqa: E402
import transiciones_video as TV  # noqa: E402

NF = 8
TOL_ET = 0.8


def etiqueta_trans(t, vt):
    for x in vt:
        if abs(x["t"] - t) <= TOL_ET:
            return x["tipo"]
    return "ninguna"


def eventos_de(ref, fuente="verdad"):
    v = verdad(ref)
    T = hasta_de(ref)
    if fuente == "cortes":
        pl = json.loads((VERDAD / "_banco" / "B" / "sistema_cortes" / f"{ref}.json").read_text(encoding="utf8"))["planos"]
    else:
        pl = planos_verdad(ref)
    c = TV.candidatos(str(video(ref)), pl)
    ev = []
    for x in c["normales"]:
        ev.append({"t": x["t"], "dur": x.get("dur") or 0.3, "origen": "normal", "tipo_detector": x["tipo"]})
    for x in c["candidatos"]:
        ev.append({"t": x["t"], "dur": x.get("dur") or 0.4, "origen": x["origen"], "tipo_detector": x.get("tipo_detector"),
                   "pico_luz": x.get("pico_luz")})
    ev = [e for e in sorted(ev, key=lambda e: e["t"]) if e["t"] < T]
    vt = [x for x in v["transiciones"] if x["t"] <= T]
    for i, e in enumerate(ev):
        e["verdad"] = etiqueta_trans(e["t"], vt)
        d = max(e["dur"], 0.1)
        a, b = max(e["t"] - 0.2, 0.0), e["t"] + d + 0.2
        e["tiempos"] = [round(a + (b - a) * k / (NF - 1), 3) for k in range(NF)]
        e["cuadros"] = [str(cuadro(ref, tt, ancho=360)) for tt in e["tiempos"]]
    return ev, vt


def grupos_de(ref):
    v = verdad(ref)
    a = json.loads((VERDAD / "_paso-A" / f"{ref}.json").read_text(encoding="utf8"))
    ov = [o for o in a["overlays"] if o.get("fuente") == "ocr" and o.get("caja")]
    gr = SL.agrupar(ov)
    T = hasta_de(ref)
    vo = [o for o in v["overlays"] if o["t0"] < T]
    out = []
    for g in gr:
        # el grupo es de edición si un overlay de la verdad CON TEXTO solapa en el tiempo y se parece (la verdad no lleva
        # como overlay el texto que viene dentro de la imagen, p. ej. el que queda dentro del círculo de jj6)
        sol = [o for o in vo if min(g["t1"], o["t1"]) - max(g["t0"], o["t0"]) > 0
               and o.get("texto") and parecido(g["texto"], o["texto"]) >= 0.5]
        tm = (g["t0"] + g["t1"]) / 2
        out.append({"t0": g["t0"], "t1": g["t1"], "caja": g["caja"], "texto": g["texto"], "tipo": g.get("tipo"),
                    "verdad": "edicion" if sol else "no_edicion", "tipos_verdad": [o["tipo"] for o in sol],
                    "cuadro": str(cuadro(ref, tm, ancho=540)), "t_cuadro": tm,
                    "miembros": [{k: m.get(k) for k in ("t0", "t1", "texto", "caja", "tipo", "contraste")} for m in g["miembros"]]})
    return out, vo


def _norm(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return "".join(c for c in s if c.isalnum())


def parecido(a, b):
    """Cuánto del texto verdadero `b` está en `a` (0-1): mayor bloque común / largo de b, sobre texto normalizado."""
    from difflib import SequenceMatcher
    a, b = _norm(a), _norm(b)
    if not a or not b:
        return 0.0
    m = SequenceMatcher(None, a, b).find_longest_match(0, len(a), 0, len(b))
    return m.size / len(b)


def caja_solapa(a, b):
    return min(a[2], b[2]) - max(a[0], b[0]) > 0 and min(a[3], b[3]) - max(a[1], b[1]) > 0


def main():
    fuente = "cortes" if "--cortes" in sys.argv else "verdad"
    res = {}
    for ref in REFS:
        ev, vt = eventos_de(ref, fuente)
        gr, vo = grupos_de(ref)
        res[ref] = {"eventos": ev, "trans_verdad": vt, "grupos": gr, "overlays_verdad": vo}
        print(ref, "eventos", len(ev), [e["verdad"] for e in ev if e["verdad"] != "ninguna"], "grupos", len(gr),
              sum(1 for g in gr if g["verdad"] == "edicion"), flush=True)
    guardar("candidatos.json" if fuente == "verdad" else "candidatos_cortes.json", res)


if __name__ == "__main__":
    main()
