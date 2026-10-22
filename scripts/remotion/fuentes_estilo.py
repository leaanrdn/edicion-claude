# -*- coding: utf-8 -*-
"""fuentes_estilo.py — instancias ESTÁTICAS (un peso por archivo, familia con nombre propio) de las fuentes variables del
estilo de texto «robles» (ugc-dinámico con Remotion, 02-10: tipografía MEDIDA de la referencia con
`scripts/verificar/tipografia_referencia.py`: la GRANDE es Roboto 800 — 81-94 % de la forma, proporción ±0,03-0,06).

    "/c/Program Files/Python312/python.exe" scripts/remotion/fuentes_estilo.py

Por qué estáticas: PIL (anchos de `presets_texto`), libass (master.ass) y Chrome (Remotion) tienen que elegir EXACTAMENTE
la misma letra; con una variable, PIL y libass toman el peso por defecto (400). Familia propia por peso («Roboto
ExtraBold»), como «Montserrat SemiBold» en el banco: libass la encuentra por nombre con \\b0.
Idempotente: no rehace un archivo que ya existe.
"""
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONTS = Path(__file__).resolve().parents[2] / "fonts"
SALIDAS = [  # (variable, ejes, familia, archivo)
    ("Roboto/Roboto-VF.ttf", {"wght": 600, "wdth": 100}, "Roboto SemiBold", "Roboto/static/Roboto-SemiBold.ttf"),
    ("Roboto/Roboto-VF.ttf", {"wght": 800, "wdth": 100}, "Roboto ExtraBold", "Roboto/static/Roboto-ExtraBold.ttf"),
    ("Roboto/Roboto-VF.ttf", {"wght": 900, "wdth": 100}, "Roboto Black", "Roboto/static/Roboto-Black.ttf"),
    ("RobotoMono/RobotoMono-VF.ttf", {"wght": 500}, "Roboto Mono Medium", "RobotoMono/static/RobotoMono-Medium.ttf"),
]


def nombrar(f, familia):
    ps = familia.replace(" ", "-")
    nt = f["name"]
    for rec in list(nt.names):
        if rec.nameID in (16, 17, 21, 22, 25): nt.removeNames(nameID=rec.nameID)
    for pid, eid, lid in ((3, 1, 0x409), (1, 0, 0)):
        nt.setName(familia, 1, pid, eid, lid); nt.setName("Regular", 2, pid, eid, lid)
        nt.setName(familia, 4, pid, eid, lid); nt.setName(ps, 6, pid, eid, lid)
        nt.setName(f"{ps};estatica", 3, pid, eid, lid)
    f["OS/2"].fsSelection = (f["OS/2"].fsSelection & ~0b1100001) | 0b1000000   # REGULAR, ni bold ni italic
    f["head"].macStyle = 0


def main():
    for src, ejes, fam, dst in SALIDAS:
        d = FONTS / dst
        if d.exists(): print(f"ya está {dst}"); continue
        f = TTFont(FONTS / src)
        ejes = {k: v for k, v in ejes.items() if k in {a.axisTag for a in f["fvar"].axes}}
        g = instantiateVariableFont(f, ejes, updateFontNames=False)
        nombrar(g, fam)
        d.parent.mkdir(parents=True, exist_ok=True); g.save(d)
        os2, hd = g["OS/2"], g["head"]
        print(f"{dst}: {fam} · UPM {hd.unitsPerEm} · cap {os2.sCapHeight} · x {os2.sxHeight} · win {os2.usWinAscent}/{os2.usWinDescent}")


if __name__ == "__main__":
    main()
