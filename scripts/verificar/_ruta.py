# -*- coding: utf-8 -*-
"""Resolución de rutas compartida por los verificadores.

⛔ POR QUÉ EXISTE ESTA CARPETA. Durante meses los verificadores se escribieron en el scratchpad de
la sesión, con la ruta de UNA pieza adentro. Dos consecuencias, las dos medidas el 2026-09-23:
  · **Desaparecen.** `CLAUDE.md` documentaba la regla del leak al inicio diciendo «hecho en
    `asmr61.py::head_sin_leak`» y ese archivo ya no existe: se fue con su scratchpad. La regla
    quedó apuntando al vacío.
  · **No se reusan.** 45 de 128 scripts del scratchpad tenían `R64\\c1` escrito adentro y ningún
    argumento: ante otra pieza no se invocan, **se reescriben**. Eso fue el **36 %** del costo de
    corregir un defecto — el rubro más grande.

Un verificador que no se puede invocar con otro argumento no es una herramienta: es un apunte.
"""
from pathlib import Path

RAIZ = Path.home() / "Downloads"


def tanda(nombre):
    """`R64` -> C:/Users/user/Downloads/R64 · una ruta absoluta se respeta tal cual."""
    p = Path(nombre)
    return p if p.is_absolute() else RAIZ / nombre


def edit(nom_tanda, pieza):
    """La carpeta `edit/` de una pieza: donde viven job, timeline, transcripts y segs."""
    return tanda(nom_tanda) / pieza / "edit"


def entregable(nom_tanda, pieza, pieza_nom=None):
    """⛔ El entregable, que es sobre lo que se verifica — NUNCA sobre `av_nosubs`.
    Medirlo sobre el intermedio da verde y miente [[freeze-se-mide-sobre-el-entregable]]."""
    f = RAIZ / "FINAL CLAUDE" / f"{pieza_nom or (Path(nom_tanda).name + '-' + pieza)}.mp4"
    return f


def entregable_proy(proy, ad):
    """(07-10) `FINAL CLAUDE/<proy>-<pieza>.mp4` con `<pieza>` = `"pieza"` de `<proy>/_edicion.json` (p. ej. «ad3-single»),
    como `editar.entregable`; sin esa clave, `adN`. Antes 5 gates armaban `<proy>-adN.mp4` fijo y con una pieza
    renombrada no encontraban el video (bordes_broll daba VERDE)."""
    import json
    proy = Path(proy)
    ent = None
    try:
        _c = json.loads((proy / "_edicion.json").read_text(encoding="utf-8")).get(ad, {})
        pz = _c.get("pieza") or ad
        ent = _c.get("entrega")      # 23-10: «entrega» (carpeta propia, p. ej. FINAL CLAUDE/<T>/) como editar.entregable
    except Exception:
        pz = ad
    if ent:
        return Path(ent) / f"{proy.name}-{pz}.mp4"
    return RAIZ / "FINAL CLAUDE" / f"{proy.name}-{pz}.mp4"
