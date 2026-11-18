# -*- coding: utf-8 -*-
"""Vigila las bajadas por tarjeta de H73 y TERMINA (para que avise) cuando una pieza nueva queda completa.
    python -P vigilar_bajadas_h73.py [--estado]      # --estado: imprime y sale
Completa = cada bloque a-roll con 2 mp4 (ad<N>-b<K>-1/-2) + todos sus b-roll generados (ad<N>-B<K>.mp4).
Las piezas ya avisadas se guardan en _avisadas.txt (al lado) y no se vuelven a avisar."""
import sys, time
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
B = Path(r"C:\Users\user\Downloads\H73-LEAN\_flow\bajadas-1111")
AV = Path(__file__).with_name("_avisadas_h73.txt")
BLOQ = {1: 8, 2: 7, 3: 9, 4: 9, 5: 6}
BROLL = {1: [1, 2, 3, 4], 2: list(range(1, 9)), 3: list(range(1, 9)), 4: [1, 2, 3, 5, 6], 5: []}

def faltan(n):
    f = [f"b{k}-{j}" for k in range(1, BLOQ[n] + 1) for j in (1, 2) if not (B / "aroll" / f"ad{n}-b{k}-{j}.mp4").exists()]
    f += [f"B{k}" for k in BROLL[n] if not (B / "broll" / f"ad{n}-B{k}.mp4").exists()]
    return f

def estado():
    for n in BLOQ:
        f = faltan(n)
        tot = BLOQ[n] * 2 + len(BROLL[n])
        print(f"ad{n}: {tot - len(f)}/{tot}" + (f" · faltan {', '.join(f)}" if f else " · COMPLETA"))

if "--estado" in sys.argv:
    estado(); sys.exit(0)
avisadas = set(AV.read_text().split()) if AV.exists() else set()
while True:
    nuevas = [f"ad{n}" for n in BLOQ if f"ad{n}" not in avisadas and not faltan(n)]
    if nuevas:
        AV.write_text(" ".join(sorted(avisadas | set(nuevas))))
        print("COMPLETA:", " ".join(nuevas)); estado(); sys.exit(0)
    if len(avisadas) == len(BLOQ):
        print("todas avisadas"); sys.exit(0)
    time.sleep(20)
