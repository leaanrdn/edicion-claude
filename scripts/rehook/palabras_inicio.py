# -*- coding: utf-8 -*-
"""Las palabras de los primeros N s de cada winner (hN), con sus tiempos, para armar el plan del rehook.

    python scripts/rehook/palabras_inicio.py R72 R73 [--hasta 10] [--max 2.5]

Lee `Downloads/<T>/_referencias/edit/transcripts/hN.json` (Whisper) e imprime `palabra@inicio-fin`.
Para cada palabra marca dónde se puede CORTAR antes de su ataque: `|` si hay un hueco ≥ 60 ms antes,
`¦` si va pegada a la anterior. Después lista los tramos candidatos desde 0 s que terminan en un fin de palabra
y duran ≤ --max s.

Los tiempos son de Whisper (±0,1 s): `rehook_broll.py` los afina contra el audio al renderizar.
Regla del rehook (05-10): 1-2 b-rolls seguidos desde 0 s, ≤ 2,5 s cada uno — `reglas/BROLL.md` § Rehook.
"""
import argparse
import glob
import json
import os

DL = os.path.join(os.path.expanduser("~"), "Downloads")


def palabras(p):
    j = json.load(open(p, encoding="utf8"))
    ws = j.get("words") or [w for s in j.get("segments", []) for w in s.get("words", [])]
    out = []
    for w in ws:
        s, e = w.get("start"), w.get("end")
        if s is None or e is None:
            continue
        out.append((str(w.get("word", w.get("text", ""))).strip(), float(s), float(e)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tandas", nargs="+")
    ap.add_argument("--hasta", type=float, default=10.0)
    ap.add_argument("--max", type=float, default=2.5)
    a = ap.parse_args()
    for t in a.tandas:
        for p in sorted(glob.glob(os.path.join(DL, t, "_referencias", "edit", "transcripts", "h*.json"))):
            ws = [w for w in palabras(p) if w[1] <= a.hasta]
            linea = []
            for i, (txt, s, e) in enumerate(ws):
                gap = s - ws[i - 1][2] if i else s
                linea.append(f"{'|' if gap >= 0.06 else '¦'}{txt}@{s:.2f}-{e:.2f}")
            print(f"\n== {t} {os.path.basename(p)[:-5]}\n" + " ".join(linea))
            cands = [f"0–{e:.2f} «{' '.join(w[0] for w in ws[:i + 1])}»"
                     for i, (_, _, e) in enumerate(ws) if e <= a.max and (i + 1 == len(ws) or ws[i + 1][1] - e >= 0.0)]
            print("   tramos desde 0 s ≤ %.1f s: " % a.max + (" · ".join(cands[-4:]) if cands else "ninguno"))


if __name__ == "__main__":
    main()
