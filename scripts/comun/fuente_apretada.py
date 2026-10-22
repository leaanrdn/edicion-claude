# -*- coding: utf-8 -*-
"""Deriva una fuente con el INTERLETRADO (tracking) ya metido en el archivo, con otro nombre de familia.

    python scripts/comun/fuente_apretada.py <entrada.ttf> <salida.ttf> --tracking -0.05 --familia "Montserrat Apretada"

Por qué (11-10, estilo `mayuscula` de texto en pantalla): PIL, ASS y CapCut no tienen un tracking común; con el
espaciado dentro de la fuente, el mismo .ttf da el mismo texto en el motor, en el editor y a mano.
`--tracking` = fracción del em que se suma al avance de cada glifo (negativo = más apretado).
"""
import argparse
from fontTools.ttLib import TTFont

ap = argparse.ArgumentParser()
ap.add_argument("entrada"); ap.add_argument("salida")
ap.add_argument("--tracking", type=float, default=-0.05)
ap.add_argument("--familia", required=True)
a = ap.parse_args()

f = TTFont(a.entrada)
d = round(f["head"].unitsPerEm * a.tracking)
hmtx = f["hmtx"].metrics
for g, (adv, lsb) in hmtx.items():
    if adv > 0:
        hmtx[g] = (max(0, adv + d), lsb)
sub = f["name"].getDebugName(17) or f["name"].getDebugName(2) or "Regular"   # 17 = peso tipográfico («ExtraBold»)
for r in f["name"].names:
    if r.nameID == 1:                                    # familia «de menú» (RIBBI): el peso va en el nombre
        r.string = a.familia if sub in ("Regular", "Bold", "Italic", "Bold Italic") else f"{a.familia} {sub}"
    elif r.nameID == 16:
        r.string = a.familia
    elif r.nameID == 4:
        r.string = f"{a.familia} {sub}"
    elif r.nameID == 6:
        r.string = f"{a.familia}-{sub}".replace(" ", "")
    elif r.nameID == 3:
        r.string = f"{a.familia.replace(' ', '')}-{sub};tracking{a.tracking:+.3f}"
f.save(a.salida)
print(f"ok {a.salida} · tracking {d} unidades ({a.tracking:+.1%} del em) · «{a.familia} {sub}»")
