# -*- coding: utf-8 -*-
"""Deriva una fuente con el INTERLETRADO (tracking) ya metido en el archivo, con otro nombre de familia.

    python scripts/comun/fuente_apretada.py <entrada.ttf> <salida.ttf> --tracking -0.05 --familia "Montserrat Apretada"
        [--sin-espacios]

Por qué (11-10, estilo `mayuscula` de texto en pantalla): PIL, ASS y CapCut no tienen un tracking común; con el
espaciado dentro de la fuente, el mismo .ttf da el mismo texto en el motor, en el editor y a mano.
`--tracking` = fracción del em que se suma al avance de cada glifo (negativo = más apretado).
`--sin-espacios` (22-11, Inter −74 del texto dinámico): los glifos de ESPACIO (todo carácter blanco del cmap: espacio,
no-separable, finos…) conservan su avance — como `subs.py`, que apaga el `\\fsp` en la barra espaciadora («EL TRACKING NO SE
LE APLICA AL ESPACIO ENTRE PALABRAS»): sin esto, a −7,4 % «Te muestro» se lee «Temuestro». Sin el flag = como siempre.
API: `apretar(entrada, salida, tracking, familia, sin_espacios=False, etiqueta=None)` (la usa `eventual_tipografia.ttf_a`).
"""
import argparse

from fontTools.ttLib import TTFont


def glifos_espacio(f):
    """Nombres de glifo de todo carácter blanco del cmap (U+0020, U+00A0, U+2002…U+200A, U+202F…)."""
    cmap = f.getBestCmap() or {}
    return {g for cp, g in cmap.items() if chr(cp).isspace() or cp in (0x00A0, 0x202F, 0x2007)}


def apretar(entrada, salida, tracking, familia, sin_espacios=False, etiqueta=None):
    """Escribe `salida` = `entrada` con `tracking` (fracción del em) sumado al avance de cada glifo con avance > 0 (menos los
    espacios con `sin_espacios`) y la familia renombrada. `etiqueta` va al nameID 3 (id único) para reconocer la derivada.
    -> (unidades sumadas por glifo, nombre completo «familia peso»)."""
    f = TTFont(str(entrada))
    d = round(f["head"].unitsPerEm * tracking)
    fuera = glifos_espacio(f) if sin_espacios else set()
    hmtx = f["hmtx"].metrics
    for g, (adv, lsb) in hmtx.items():
        if adv > 0 and g not in fuera:
            hmtx[g] = (max(0, adv + d), lsb)
    sub = f["name"].getDebugName(17) or f["name"].getDebugName(2) or "Regular"   # 17 = peso tipográfico («ExtraBold»)
    for r in f["name"].names:
        if r.nameID == 1:                                    # familia «de menú» (RIBBI): el peso va en el nombre
            r.string = familia if sub in ("Regular", "Bold", "Italic", "Bold Italic") else f"{familia} {sub}"
        elif r.nameID == 16:
            r.string = familia
        elif r.nameID == 4:
            r.string = f"{familia} {sub}"
        elif r.nameID == 6:
            r.string = f"{familia}-{sub}".replace(" ", "")
        elif r.nameID == 3:
            r.string = etiqueta or f"{familia.replace(' ', '')}-{sub};tracking{tracking:+.3f}"
    f.save(str(salida))
    return d, f"{familia} {sub}"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("salida")
    ap.add_argument("--tracking", type=float, default=-0.05)
    ap.add_argument("--familia", required=True)
    ap.add_argument("--sin-espacios", action="store_true", help="los espacios conservan su avance (como subs.py)")
    a = ap.parse_args(argv)
    d, nombre = apretar(a.entrada, a.salida, a.tracking, a.familia, a.sin_espacios)
    print(f"ok {a.salida} · tracking {d} unidades ({a.tracking:+.1%} del em) · «{nombre}»"
          + (" · espacios sin tocar" if a.sin_espacios else ""))


if __name__ == "__main__":
    main()
