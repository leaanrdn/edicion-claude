"""clip_info.py — ficha corta de clips del banco para ELEGIR b-roll sin leer los JSON:
duración, t mínimo de entrada en un video de origen (regla «lo que entró < 9 s nunca se presta»),
videos de origen y descripción (Gemini) / título del prompt de origen.

uso:
  python scripts/banco/clip_info.py <trozo-de-ruta> [<trozo> ...]       ficha de cada clip que lo contenga
  python scripts/banco/clip_info.py --buscar palabra1 palabra2 ...      clips cuya descripción/prompt contiene TODAS
        --carpeta oido  (prefijo de ruta)   --max N   --solo-elegibles (t_origen None o ≥ 9 s)
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import banco_para_doc as b  # noqa: E402

BANCO = Path(r"C:/Users/user/Downloads/BANCO CLIPS MENTRA LABS")


def _norm(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buscar", action="store_true")
    ap.add_argument("--carpeta", default="")
    ap.add_argument("--max", type=int, default=25)
    ap.add_argument("--solo-elegibles", action="store_true")
    ap.add_argument("--desc", type=int, default=110)
    ap.add_argument("args", nargs="+")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    idx = json.loads((BANCO / "_INDICE_LOCAL.json").read_text(encoding="utf-8"))
    gem = json.loads((BANCO / "_INDICE_GEMINI.json").read_text(encoding="utf-8"))
    por = json.loads((BANCO / "_PROMPT_ORIGEN.json").read_text(encoding="utf-8"))
    quien = b.quien_usa()

    def texto(k):
        g = gem.get(k) or {}
        p = por.get(k) or {}
        return (g.get("descripcion") or "") + " | " + (p.get("plano_titulo") or "") + " " + (p.get("prompt_imagen") or "")

    if a.buscar:
        ws = [_norm(w) for w in a.args]
        ks = [k for k in idx if k.startswith(a.carpeta) and all(w in _norm(k + " " + texto(k)) for w in ws)]
    else:
        ks = []
        for r in a.args:
            m = [k for k in idx if r == k] or [k for k in idx if r in k]
            if not m:
                print(f"NO EN INDICE: {r}")
            ks += m[:3]
    n = 0
    for k in ks:
        try:
            to = b.t_origen(k)
        except Exception as ex:  # noqa: BLE001
            to = (None, f"err {str(ex)[:30]}")
        elegible = to[0] is None or to[0] >= 9
        if a.solo_elegibles and not elegible:
            continue
        try:
            og = sorted(b.origenes(k, quien))
        except Exception as ex:  # noqa: BLE001
            og = [f"err {str(ex)[:30]}"]
        t0 = "-" if to[0] is None else f"{to[0]:.1f}"
        print(f"{'OK ' if elegible else 'NO '}{k} | {idx[k]['meta']['dur']}s | t_origen={t0} ({to[1]}) | org={','.join(og)} | {texto(k)[:a.desc]}")
        n += 1
        if n >= a.max:
            break


if __name__ == "__main__":
    main()
