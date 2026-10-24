# -*- coding: utf-8 -*-
"""decisiones.py — loader ÚNICO de las decisiones de Leandro que viven como DATOS (24-10).

Cada tema = `scripts/comun/decisiones/<tema>.json` con `_fuente` (regla y fecha). Listas de tipos y umbrales NO van sueltos en un .py:
el código llama `leer("cartel_ancho")["pct_max_un_renglon"]`. Lo que dice el json es la ÚLTIMA decisión de Leandro = el default.
Sumar un tipo nuevo = agregar una entrada al json (+ su adaptador si hace falta), sin reescribir gates.
Pisar por pieza/tanda: `pisar(tema, override)` mezcla un dict de `_edicion.json` (SÓLO si la regla lo permite; el gate decide).
Cambiar un json lo hace sólo el coordinador con OK de Leandro (el hook proteger_sistema.py lo protege de los editores).

    from comun import decisiones
    d = decisiones.leer("aperturas")           # dict (caché); DecisionError si falta el archivo
    decisiones.valor("cartel_ancho", "pct_max_un_renglon")   # DecisionError con mensaje claro si falta la clave
"""
import json
from pathlib import Path

DIR = Path(__file__).resolve().parent / "decisiones"
_CACHE = {}


class DecisionError(RuntimeError):
    pass


def leer(tema):
    if tema in _CACHE:
        return _CACHE[tema]
    f = DIR / f"{tema}.json"
    if not f.exists():
        raise DecisionError(f"falta la decisión «{tema}»: no existe {f}")
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except ValueError as e:
        raise DecisionError(f"{f.name} no es JSON válido: {e}")
    _CACHE[tema] = d
    return d


def valor(tema, *claves):
    d = leer(tema)
    for k in claves:
        if not isinstance(d, dict) or k not in d:
            raise DecisionError(f"decisión «{tema}»: falta la clave «{'.'.join(map(str, claves))}» (se rompió en «{k}») — ver {DIR / (tema + '.json')}")
        d = d[k]
    return d


def pisar(tema, override=None):
    """Copia de la decisión con `override` (dict de _edicion.json) encima, a un nivel de profundidad."""
    base = json.loads(json.dumps(leer(tema)))
    for k, v in (override or {}).items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            base[k].update(v)
        else:
            base[k] = v
    return base


def recargar():
    _CACHE.clear()
