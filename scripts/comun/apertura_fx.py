# -*- coding: utf-8 -*-
"""Apertura POR PIEZA (§26, Leandro 24-10): traduce `_edicion.json[<pieza>].apertura` a flags de `fx_pass.py`.

Los TIPOS, sus flags, los alias y los formatos de arranque que anulan la apertura viven en DATOS:
`scripts/comun/decisiones/aperturas.json` (fuente: reglas/TRANSICIONES-RITMO-SONIDO.md 24-10). Sumar un tipo = agregar una entrada ahí
(y, si necesita un modo nuevo de fx_pass, su adaptador en el motor); este módulo no se toca.

Declaración (en `_edicion.json[adN]`):
  "apertura": "<tipo del json>"      (o {"tipo": "…"})
  "arranque_formato": "<uno de arranques_propios>"      (opcional: fuerza el tipo `tipo_para_arranque_propio`, «sin»)
SIN la clave `apertura` NO se agrega ningún flag: queda el comportamiento de HOY (fx_pass --apertura agresiva + whoosh).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import decisiones as _D  # noqa: E402


def _cfg():
    return _D.leer("aperturas")


def tipos():
    return tuple(_cfg()["tipos"])


def tipo_de(valor, arranque_formato=None):
    """-> (tipo|None, aviso|None). None = no declarada (comportamiento de hoy)."""
    c = _cfg()
    if isinstance(valor, dict):
        valor = valor.get("tipo")
    t = None
    if valor not in (None, "", False):
        k = str(valor).strip().lower().replace(" ", "_")
        t = c.get("alias", {}).get(k, k)
        if t not in c["tipos"]:
            raise ValueError("apertura «%s» no existe; válidas: %s" % (valor, ", ".join(c["tipos"])))
    if arranque_formato and str(arranque_formato).strip().lower() in c["arranques_propios"]:
        sin = c["tipo_para_arranque_propio"]
        if t and t != sin:
            return sin, "apertura «%s» ignorada: el arranque trae su propio formato (%s) -> %s" % (t, arranque_formato, sin)
        return sin, None
    return t, None


def flags_apertura(valor, arranque_formato=None):
    """-> (lista de flags para fx_pass, aviso|None). Lista vacía = no declarada (nada cambia)."""
    t, aviso = tipo_de(valor, arranque_formato)
    return (list(_cfg()["tipos"][t]["flags"]) if t else []), aviso
