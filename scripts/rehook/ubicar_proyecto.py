"""Ubica el PROYECTO original (Downloads/<T>/<pieza>) de cada winner de un rehook, por lo que DICE.

Uso:  python scripts/rehook/ubicar_proyecto.py R72 [R73 ...]

Compara el transcript de cada `hN` (`Downloads/<T>/_referencias/edit/transcripts/hN.json`)
contra los transcripts de edición de todas las tandas (`Downloads/*/*/edit/transcripts/*.json`)
por 4-gramas de palabras. Imprime los 3 proyectos con más coincidencias por winner.
Regla: reglas/BROLL.md § Rehook («el winner se rehookea desde SU PROYECTO»).
"""
import glob
import json
import os
import re
import sys

DL = os.path.join(os.path.expanduser("~"), "Downloads")


def texto(p):
    try:
        j = json.load(open(p, encoding="utf8"))
    except Exception:
        return ""
    if isinstance(j, dict):
        if isinstance(j.get("text"), str):
            return j["text"]
        if "segments" in j:
            return " ".join(str(s.get("text", "")) for s in j["segments"])
        if "words" in j:
            return " ".join(str(w.get("word", w.get("text", ""))) for w in j["words"])
    if isinstance(j, list):
        return " ".join(str(w.get("word") or w.get("text") or "") for w in j if isinstance(w, dict))
    return ""


def gramas(s, n=4):
    w = re.sub(r"[^a-záéíóúñü ]", "", s.lower()).split()
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def main(tandas):
    winners = {}
    for t in tandas:
        for p in sorted(glob.glob(os.path.join(DL, t, "_referencias", "edit", "transcripts", "h*.json"))):
            winners[f"{t}/{os.path.basename(p)[:-5]}"] = texto(p)
    cands = glob.glob(os.path.join(DL, "*", "*", "edit", "transcripts", "*.json"))
    cands = [p for p in cands if "_referencias" not in p and os.path.getsize(p) < 3_000_000]
    idx = {p: gramas(texto(p)) for p in cands}
    for k, t in winners.items():
        g = gramas(t)
        print(f"\n== {k} ({len(g)} 4-gramas) | {t[:110].strip()}")
        por = {}
        for p, cg in idx.items():
            i = len(g & cg)
            if i:
                d = os.path.relpath(p, DL).replace("\\", "/").split("/edit/")[0]
                por[d] = por.get(d, 0) + i
        for d, s in sorted(por.items(), key=lambda x: -x[1])[:3]:
            print(f"   {s:4d}  {d}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["R72", "R73"])
