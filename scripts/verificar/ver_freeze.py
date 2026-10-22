# -*- coding: utf-8 -*-
"""Cuánto dura DE VERDAD un freeze en el ENTREGABLE, y qué palabras caen adentro.

    python scripts/verificar/ver_freeze.py R64 c1

⛔ SE MIDE SOBRE EL ENTREGABLE. Medirlo sobre `av_nosubs` da verde y miente: ahí el freeze dura lo
declarado, y lo que lo estira es el re-encode de `subs.py` cuando el concat trae timestamps no
monótonos. En R64·c1 el freeze medía 1,00 s en `av_nosubs` y **1,87 s en el entregable**, y se
comía «Molesto, no?». Tres vueltas de arreglo terminaron con el gate en verde por medir el archivo
equivocado ([[freeze-se-mide-sobre-el-entregable]] · `IMPREVISTOS.md` §1).

⛔ Y los frames se sacan en UNA pasada con `select`: `-ss` —antes Y después de `-i`, y
`cv2.CAP_PROP_POS_MSEC` igual— devuelve el MISMO cuadro para tiempos distintos en algunos mp4.
Mirar un freeze así es medir el bug del instrumento.
"""
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from _ruta import edit, entregable  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
QUIETO = 0.30            # dif media por píxel: por debajo, el cuadro no cambió

if len(sys.argv) < 3:
    sys.exit(__doc__)
TANDA, PIEZA = sys.argv[1], sys.argv[2]
V = Path(sys.argv[3]) if len(sys.argv) > 3 else entregable(TANDA, PIEZA)
E = edit(TANDA, PIEZA)
if not V.exists():
    sys.exit(f"!! no existe el entregable {V}\n   pasalo como 3er argumento si tiene otro nombre")

tl = json.loads((E / "timeline.json").read_text(encoding="utf-8"))
p = tl.get("pausa") or {}
if not p:
    sys.exit(f"(el timeline de {TANDA}/{PIEZA} no declara ninguna pausa — nada que verificar)")
t0, esperado = float(p.get("t", 0)), float(p.get("dur", 0))
A, B = max(0.0, t0 - 0.6), t0 + esperado + 2.0

out = E / "_verif_freeze"
out.mkdir(exist_ok=True)
for f in out.glob("*.png"):
    f.unlink()
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(V),
                "-vf", f"select='between(t,{A},{B})'", "-vsync", "0",
                str(out / "f%03d.png")], check=True)

fs = sorted(out.glob("*.png"))
if not fs:
    sys.exit("!! no salió ningún frame — ¿el rango cae fuera del video?")
fps = len(fs) / (B - A)
prev, quietos = None, []
for k, f in enumerate(fs):
    g = cv2.cvtColor(cv2.resize(cv2.imread(str(f)), (128, 228)), cv2.COLOR_BGR2GRAY).astype(int)
    if prev is not None:
        quietos.append((A + k / fps, float(np.abs(g - prev).mean()) < QUIETO))
    prev = g

# la RACHA contigua más larga: los duplicados sueltos del encoder no son un freeze
mejor, ini, cur, cini = 0, None, 0, None
for t, q in quietos:
    if q:
        cur += 1
        cini = t if cini is None else cini
    else:
        if cur > mejor:
            mejor, ini = cur, cini
        cur, cini = 0, None
if cur > mejor:
    mejor, ini = cur, cini
dur = mejor / fps
fin = (ini or 0) + dur

print(f"{V.name}")
print(f"  pausa declarada : {esperado:.2f}s desde {t0:.2f}s")
print(f"  freeze MEDIDO   : {dur:.2f}s  ({ini:.2f} -> {fin:.2f})")
dentro = [w["text"] for w in tl["words"] if ini and ini - 0.05 < w["s"] < fin - 0.05]
print(f"  palabras adentro: {dentro if dentro else '— ninguna'}")
mal = abs(dur - esperado) > 0.25 or dentro
print("\n" + ("!! EL FREEZE NO ES EL DECLARADO — revisar el concat/CFR (IMPREVISTOS.md §2)"
              if mal else "OK: dura lo declarado y no se come ninguna palabra"))
sys.exit(1 if mal else 0)
