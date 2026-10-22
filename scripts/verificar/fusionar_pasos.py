#!/usr/bin/env python
"""fusionar_pasos.py - UNA sola fusion de los pasos del analisis de referencias sin Claude.

Uso (PYTHONUTF8=1):
    python scripts/verificar/fusionar_pasos.py [--base analisis/verdad-referencias] [--out _paso-ABC] [--solo R68-jj3]

Parte del piloto Gemini (`<base>/_piloto-gemini/<ref>.json`) y le pisa, campo a campo, lo que cada paso mide mejor
(cada paso ya escribio su JSON completo; de cada uno se toman SOLO sus campos):
    A  OCR            (_paso-A)   subtitulo, overlays
    B  transiciones   (_paso-B)   transiciones, cortes_falsos_scene
    C  medio/caja/... (_paso-C)   planos (medio, caja, costura), musica
Escribe `<base>/<out>/<ref>.json` + `<base>/<out>/_puntaje.json` (sistema_vs_auditoria contra la verdad de <base>).
Nada va por nombre de archivo, video o tiempo: la regla es por CAMPO.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sistema_vs_auditoria as sva  # noqa: E402

CAMPOS = [("_paso-A", ["subtitulo", "overlays"]),
          ("_paso-B", ["transiciones", "cortes_falsos_scene", "_meta_trans"]),
          ("_paso-C", ["planos", "musica"])]


def fusionar_dicts(sis, pasos):
    """`sis` = JSON del piloto · `pasos` = {carpeta: json_del_paso} (claves de CAMPOS). Pisa campo a campo.
    La usa también `scripts/verificar/analizar_referencias.py`."""
    usados = []
    for carpeta, campos in CAMPOS:
        d = pasos.get(carpeta)
        if d is None:
            continue
        for c in campos:
            if c in d:
                sis[c] = d[c]
        usados.append(carpeta)
    sis["_meta_fusion"] = {"pasos": usados, "por": "fusionar_pasos.py"}
    return sis


def fusionar(base_dir, ref):
    sis = json.loads((base_dir / "_piloto-gemini" / f"{ref}.json").read_text(encoding="utf8"))
    pasos = {}
    for carpeta, _ in CAMPOS:
        p = base_dir / carpeta / f"{ref}.json"
        if p.exists():
            pasos[carpeta] = json.loads(p.read_text(encoding="utf8"))
    return fusionar_dicts(sis, pasos)


def main(argv):
    a = list(argv)
    base = Path("analisis/verdad-referencias")
    out = "_paso-ABC"
    solo = None
    if "--base" in a:
        i = a.index("--base"); base = Path(a[i + 1]); del a[i:i + 2]
    if "--out" in a:
        i = a.index("--out"); out = a[i + 1]; del a[i:i + 2]
    if "--solo" in a:
        i = a.index("--solo"); solo = a[i + 1]; del a[i:i + 2]
    dest = base / out
    dest.mkdir(parents=True, exist_ok=True)
    res = {}
    for p in sorted((base / "_piloto-gemini").glob("*.json")):
        ref = p.stem
        if ref.startswith("_") or (solo and ref != solo):
            continue
        sis = fusionar(base, ref)
        (dest / f"{ref}.json").write_text(json.dumps(sis, ensure_ascii=False, indent=1), encoding="utf8")
        ver = base / f"{ref}.json"
        if ver.exists():
            res[ref] = sva.medir(sis, json.loads(ver.read_text(encoding="utf8")))
    if res:
        txt, tot = sva.tabla(res)
        print(txt)
        vol = {r: {k: {c: M[k][c] for c in ("num", "den", "nm", "fallos")} for k in sva.METRICAS} for r, M in res.items()}
        vol["TOTAL"] = {k: {c: tot[k][c] for c in ("num", "den", "nm")} for k in sva.METRICAS}
        (dest / "_puntaje.json").write_text(json.dumps(vol, ensure_ascii=False, indent=1), encoding="utf8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
