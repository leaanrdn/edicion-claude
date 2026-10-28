# -*- coding: utf-8 -*-
"""tipo_pieza.py — ¿el proyecto FOUNDER es un CUERPO suelto, un HOOK suelto o una pieza entera? (28-10, H66 errores A1)

    sys.path.insert(0, "<EdicionClaude>/scripts"); from comun.tipo_pieza import tipo_founder
    tipo_founder(".../FOUNDER/FOUNDER-CUERPO-H66-FR")   -> "cuerpo"
    tipo_founder("FOUNDER-H66-R1-SUPLEMENTO")            -> "hook"
    tipo_founder("FOUNDER-H65-RENOVADA-10") · "R68"      -> None   (editado entero como una pieza / no FOUNDER: sin cambio)
    python scripts/comun/tipo_pieza.py <proyecto> [...]  # imprime el tipo de cada uno

UNA sola fuente (antes suelta en `broll_reuso_founder.py`, que ahora la importa): CUERPO = el nombre empieza con
`hooks_sin_banco.prefijo_cuerpo` (`FOUNDER-CUERPO-`) · HOOK = FOUNDER (no cuerpo) con número H dentro de
`h_desde`..`h_hasta` (decisión `scripts/comun/decisiones/exenciones_reuso.json`: H66 en adelante) · `-CRUDOS` = None.
La usan: `editar.py` (`Cfg`: cuerpo/hook suelto = `music: ""`, regla Leandro 28-10), el gate `musica` de `cierre_pieza.py`,
`hook_mas_cuerpo.py` (música del completo sólo con `--musica`) y `ficha_pieza.py`.
"""
import re
import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
from comun import decisiones  # noqa: E402


def regla_hooks():
    return decisiones.valor("exenciones_reuso", "hooks_sin_banco")


def numero_h(nombre):
    m = re.search(r"(?:^|[-_ /])H(\d{2,3})(?=$|[-_ /])", str(nombre), re.I)
    return int(m.group(1)) if m else None


def _nombre(proy):
    return Path(str(proy)).name


def es_cuerpo(proy_dir):
    return _nombre(proy_dir).upper().startswith(regla_hooks()["prefijo_cuerpo"].upper())


def tipo_founder(proy):
    """-> "cuerpo" | "hook" | None. `proy` = carpeta (Path/str) o nombre del proyecto."""
    nom = _nombre(proy).upper()
    if not nom.startswith("FOUNDER") or nom.endswith("CRUDOS"):
        return None
    if es_cuerpo(nom):
        return "cuerpo"
    h, r = numero_h(nom), regla_hooks()
    if h is not None and r["h_desde"] <= h <= r["h_hasta"]:
        return "hook"
    return None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in sys.argv[1:]:
        print(f"{_nombre(x)}: {tipo_founder(x)}")
