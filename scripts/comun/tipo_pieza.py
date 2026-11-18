# -*- coding: utf-8 -*-
"""tipo_pieza.py — ¿el proyecto FOUNDER es un CUERPO suelto, un HOOK suelto o una pieza entera? (28-10, H66 errores A1)

    sys.path.insert(0, "<EdicionClaude>/scripts"); from comun.tipo_pieza import tipo_founder
    tipo_founder(".../FOUNDER/FOUNDER-CUERPO-H66-FR")   -> "cuerpo"
    tipo_founder("FOUNDER-H66-R1-SUPLEMENTO")            -> "hook"
    tipo_founder("FOUNDER-H65-RENOVADA-10") · "R68"      -> None   (editado entero como una pieza / no FOUNDER: sin cambio)
    sin_voz(ed, "ad2")                                   -> True/False   (ed = el dict de `<T>/_edicion.json`)
    es_founder(".../Downloads/FOUNDER/FOUNDER-H66-R1")   -> True   · es_founder(".../Downloads/H74") -> False
    python scripts/comun/tipo_pieza.py <proyecto> [...]  # imprime el tipo de cada uno

UNA sola fuente (antes suelta en `broll_reuso_founder.py`, que ahora la importa): CUERPO = el nombre empieza con
`hooks_sin_banco.prefijo_cuerpo` (`FOUNDER-CUERPO-`) · HOOK = FOUNDER (no cuerpo) con número H dentro de
`h_desde`..`h_hasta` (decisión `scripts/comun/decisiones/exenciones_reuso.json`: H66 en adelante) · `-CRUDOS` = None.
La usan: `editar.py` (`Cfg`: cuerpo/hook suelto = `music: ""`, regla Leandro 28-10), el gate `musica` de `cierre_pieza.py`,
`hook_mas_cuerpo.py` (música del completo sólo con `--musica`) y `ficha_pieza.py`.

SIN VOZ (12-11, H74 ad2 `!! no existe master.ass` en subs_vs_guion): `sin_voz(ed, pieza)` = UNA condición para «la pieza
no tiene voz ni subtítulo» → `"sin_voz"` declarado en la pieza (o en `_default`) manda; si no está, la regla del guión
`scripts/guion/prellenar_edicion.es_sin_voz` (título «(sin voz»/«MUDO» y ningún bloque hablado) sobre `guion`/`n` de la
pieza. La usan: `editar.py` (`Cfg.sin_voz` → `_cmds_pieza` no arma qa_build/qa_subs ni qa_final_video, y el cierre los
reusa), `ficha_pieza.py`, `coherencia.py`, `voz_escondida.py` y `estado_reno.py`. Test: scripts/verificar/test_sin_voz_cierre.py.

FOUNDER (12-11, H74: plan_broll daba ROJO `GONZA_5S` en renovadas): `es_founder(tanda)` = la carpeta de la tanda vive bajo
`Downloads/FOUNDER/` (la condición que ya usaba el cierre). Las reglas FOUNDER «cada 3 s pasa algo» (huecos_broll) y el reuso
de b-roll entre FOUNDER (broll_reuso_founder) corren sólo ahí. La usan: `cierre_pieza.py` (qué gates FOUNDER suma) y
`scripts/banco/plan_broll.py` (GONZA_5S/HUECO rojo sólo en FOUNDER; fuera, aviso). Pasar la carpeta RESUELTA (o relativa a
Downloads «FOUNDER/<proy>»): un nombre suelto «FOUNDER-H66-R1» da False. (`broll_reuso_founder.es_founder` es otra cosa: la
FAMILIA de reuso, que suma `GON/*`.) Test: scripts/verificar/test_plan_broll_founder.py.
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


def es_founder(tanda):
    """¿La tanda es FOUNDER? = `Downloads/FOUNDER/` está en su ruta (misma condición que tenía el cierre)."""
    return "FOUNDER" in Path(str(tanda)).parts


def _guion_md(ed, pieza):
    """(texto del guión, n) de la pieza según `_edicion.json` (guion de la pieza o de `_default`; n o el número de la carpeta)."""
    pe = ed.get(pieza) if isinstance(ed.get(pieza), dict) else {}
    g = pe.get("guion") or (ed.get("_default") or {}).get("guion") or ed.get("guion")
    n = pe.get("n")
    if n is None:
        m = re.search(r"(\d+)$", str(pieza))
        n = m.group(1) if m else None
    if not g or n is None:
        return None, None
    p = Path(g)
    p = p if p.is_absolute() else _SCRIPTS.parent / p
    try:
        return p.read_text(encoding="utf-8"), int(n)
    except (OSError, ValueError):
        return None, None


def sin_voz(ed, pieza):
    """¿La pieza va SIN VOZ (slideshow / text-stack mudo)? `ed` = dict de `<T>/_edicion.json`, `pieza` = carpeta (adN)."""
    ed = ed or {}
    for d in (ed.get(pieza), ed.get("_default")):
        if isinstance(d, dict) and isinstance(d.get("sin_voz"), bool):
            return d["sin_voz"]
    md, n = _guion_md(ed, pieza)
    if md is None:
        return False
    _g = str(_SCRIPTS / "guion")
    if _g not in sys.path:
        sys.path.append(_g)
    from prellenar_edicion import es_sin_voz   # la regla del guión vive ahí (test_prellenar_sin_voz.py)
    return bool(es_sin_voz(md, n))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in sys.argv[1:]:
        print(f"{_nombre(x)}: {tipo_founder(x)}")
