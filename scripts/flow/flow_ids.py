# -*- coding: utf-8 -*-
"""flow_ids.py — UNA sola definición de los ids de la cola de Flow (`cola.py`) y del match «nombre = id».

    from flow_ids import id_aroll, id_faceless, id_imagen, es_id, buscar_por_id

Quien genera (`generar.py`) baja cada clip como `<id>.mp4` (a-roll: en `<pieza>/a-roll/`); quien edita
(`mapear_pieza.py`, `armar_storyboard.py`) lo asigna DIRECTO a su bloque/plano si el nombre es EXACTAMENTE
`<id>` o `<id>__vK` (variante K), antes de cualquier heurístico por texto/nombre de Flow. Los archivos
viejos (`Man_discussing_…_2026….mp4`) no cumplen y siguen por el camino de siempre.

Ids:
  · a-roll            `c<N>-<ETIQUETA-EN-MAYÚSCULAS>`   «DOLOR 1/2» -> `c3-DOLOR-1-2` · «HOOK + DOLOR» -> `c4-HOOK-DOLOR`
  · plano faceless    `c<N>-<NN>`                       `c1-03` · `c1-10b` (el NN del plan `### ▸ Clip **10b · …**`)
  · b-roll de doc     el `id` de `_raw/broll-planos.json` (`c5-P03-OIDO-ONDAS-ROJAS`)
  · imagen de a-roll  `c<N>-IMG-<Nombre>`               `c3-IMG-MedicaPip`
"""
import re
import unicodedata

_VARIANTE = re.compile(r"^(?P<id>.+?)__v(?P<k>\d+)$")


def _sin_tildes(s):
    s = unicodedata.normalize("NFD", s or "")
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def slug(texto, mayus=True):
    """«DOLOR 1/2» -> `DOLOR-1-2` · «Mujer del dormitorio» (mayus=False) -> `Mujer-del-dormitorio`."""
    t = re.sub(r"[^A-Za-z0-9]+", "-", _sin_tildes(texto)).strip("-")
    return t.upper() if mayus else t


def id_aroll(n, etiqueta):
    return f"c{int(n)}-{slug(etiqueta)}"


def id_faceless(n, num):
    return f"c{int(n)}-{str(num).strip()}"


def id_imagen(n, nombre):
    return f"c{int(n)}-IMG-{slug(nombre, mayus=False)}"


def separar_variante(stem):
    """`c3-HOOK__v2` -> (`c3-HOOK`, 2) · `c3-HOOK` -> (`c3-HOOK`, None)."""
    m = _VARIANTE.match(stem)
    return (m.group("id"), int(m.group("k"))) if m else (stem, None)


def es_id(stem, id_):
    """El nombre (sin extensión) es EXACTAMENTE `<id>` o `<id>__vK`."""
    return separar_variante(stem)[0] == id_


def buscar_por_id(archivos, id_):
    """De una lista de Path, los que se llaman `<id>` o `<id>__vK`: primero el exacto, luego las variantes por K."""
    hits = [f for f in archivos if es_id(f.stem, id_)]
    return sorted(hits, key=lambda f: (separar_variante(f.stem)[1] is not None, separar_variante(f.stem)[1] or 0))
