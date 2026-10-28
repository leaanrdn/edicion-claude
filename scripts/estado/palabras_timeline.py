#!/usr/bin/env python
"""palabras_timeline.py - las PALABRAS de edit/timeline.json con su tiempo EN LA PIEZA (s/e), sin abrir el json.

    python scripts/estado/palabras_timeline.py <TANDA> <pieza> [--desde S] [--hasta S] [--buscar REGEX] [--crudo]

Para pasar un plan hecho con tiempos del CRUDO a tiempos del ARMADO (las pausas se recortan: entrada/salida valen
por la PALABRA). Cada linea: n.o, s, e, texto (+ pausa de aire hasta la palabra siguiente). Con --crudo agrega el
tiempo del crudo (take clip + remociones) cuando el timeline lo permite. Solo LEE (28-10, FOUNDER-CUERPO-H67-SI).
"""
import argparse
import json
import re
import sys
from pathlib import Path


def _proy(t):
    p = Path(t)
    if p.exists():
        return p
    for base in (Path.home() / "Downloads", Path("C:/Users/user/Downloads")):
        q = base / t
        if q.exists():
            return q
    sys.exit("no encuentro el proyecto " + t)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--desde", type=float, default=None)
    ap.add_argument("--hasta", type=float, default=None)
    ap.add_argument("--buscar", default=None, help="regex sobre el texto de la palabra")
    ap.add_argument("--crudo", action="store_true", help="agrega el tiempo en el crudo de su clip")
    a = ap.parse_args()
    proy = _proy(a.tanda)
    tl = json.loads((proy / a.pieza / "edit" / "timeline.json").read_text(encoding="utf-8"))
    words = tl.get("words", [])
    takes = tl.get("takes", [])
    rx = re.compile(a.buscar, re.I) if a.buscar else None
    for i, w in enumerate(words):
        s, e = float(w["s"]), float(w["e"])
        if a.desde is not None and e < a.desde:
            continue
        if a.hasta is not None and s > a.hasta:
            continue
        if rx and not rx.search(str(w.get("text", ""))):
            continue
        gap = ""
        if i + 1 < len(words):
            g = float(words[i + 1]["s"]) - e
            if g > 0.04:
                gap = "  (aire %.2f)" % g
        extra = ""
        if a.crudo:
            tk = takes[w.get("take", 0)] if takes else None
            if tk:
                off = s - float(tk.get("out0", 0.0))
                rem = 0.0
                # tiempo del crudo = off + lo removido antes (aprox., para ubicarse; las remociones vienen en tiempo del clip)
                for r0, r1 in tk.get("removed", []):
                    rem += max(0.0, float(r1) - float(r0)) if (float(r0) - rem) <= off else 0.0
                extra = "  [clip %s ~%.2f]" % (tk.get("file", "?"), off + rem)
        print("%3d  %7.3f  %7.3f  %s%s%s" % (i, s, e, w.get("text", ""), gap, extra))


if __name__ == "__main__":
    main()
