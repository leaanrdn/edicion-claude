# -*- coding: utf-8 -*-
"""Qué DICE la referencia en cada plano — para mapear sus planos a NUESTRO guión por contenido, en texto.

    python scripts/verificar/frase_por_plano.py <TANDA> <ref> [--hasta 70] [--guion]

Cruza `Downloads/<TANDA>/_referencias/_preflight/<ref>.planos.txt` (planos con sus segundos, del preflight)
con `…/_referencias/edit/transcripts/<ref>.json` (Whisper con tiempos por palabra) y lista, por plano:
tiempos · HABLA/mudo · qué se ve · «lo que la voz dice en ese tramo».
`--guion` imprime además la transcripción entera de la referencia, corrida (para pegarla o compararla
contra el guión del cliente: son textos DISTINTOS aunque compartan el ángulo — R68-c1, 01-10).
Nació el 01-10: el mapa frase→clip de R68-ad1 se armó a mano leyendo las «notas» del spec, sin saber que
la transcripción de jj1 ya estaba en disco desde el 29-09. Devuelve texto; no se miran frames.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
DL = Path(__file__).resolve().parents[3]


def main():
    a = sys.argv[1:]
    con_guion = "--guion" in a
    if con_guion:
        a.remove("--guion")
    hasta = None
    if "--hasta" in a:
        i = a.index("--hasta")
        hasta = float(a[i + 1])
        del a[i:i + 2]
    if len(a) < 2:
        print(__doc__)
        return 2
    tanda, ref = a[0], Path(a[1]).stem
    _t = Path(tanda) if Path(tanda).exists() else DL / tanda
    if not _t.exists():                           # 16-10: carpeta con el TIPO (H29-REF)
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
        import tanda_nombre as _TN
        _t = _TN.dl_dir(tanda)
    base = _t / "_referencias"
    pl, tr = base / "_preflight" / f"{ref}.planos.txt", base / "edit" / "transcripts" / f"{ref}.json"
    if not tr.exists():
        print(f"FALTA la transcripción `{tr}` → `python transcribir.py` sobre `_referencias/` (Whisper medium).")
        return 1
    j = json.loads(tr.read_text(encoding="utf-8"))
    w = [x for x in j.get("words", []) if x.get("type", "word") == "word"]
    if con_guion:
        print(f"== {ref}: transcripción completa ({w[-1]['end']:.0f} s)\n{j.get('text', '').strip()}\n")
    if not pl.exists():
        print(f"FALTA `{pl}` → `python scripts/verificar/preflight_referencias.py Downloads/{tanda} --solo {ref}`.")
        return 1
    filas = re.findall(r"^\s*(\d+)\.\s+([\d.]+)-\s*([\d.]+)\s+(\S+)\s+(.*)$", pl.read_text(encoding="utf-8"), re.M)
    print(f"== {ref}: {len(filas)} planos · lo que la voz dice en cada uno")
    for num, t0, t1, modo, resto in filas:
        t0, t1 = float(t0), float(t1)
        if hasta and t0 >= hasta:
            break
        dicho = " ".join(x["text"].strip() for x in w if t0 <= (x["start"] + x["end"]) / 2 < t1)
        if len(dicho) > 260:
            dicho = dicho[:170] + " […] " + dicho[-70:]
        print(f"{int(num):3d}. {t0:6.1f}-{t1:6.1f}  {modo:6s} {resto.strip()[:110]}\n       «{dicho}»")
    return 0


if __name__ == "__main__":
    sys.exit(main())
