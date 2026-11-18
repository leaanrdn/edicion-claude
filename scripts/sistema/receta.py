# -*- coding: utf-8 -*-
"""receta.py — imprime SÓLO la sección de `scripts/_RECETAS.md` que nombra un script o una palabra (18-11).

    python -P scripts/sistema/receta.py prefijo_sufijo       # «### prefijo_sufijo.py» y su cuerpo (con o sin .py)
    python -P scripts/sistema/receta.py "corrección por ventana"   # palabra: las secciones cuyo TÍTULO la nombra
    python -P scripts/sistema/receta.py editar --max 120     # más renglones (default 60)

Por qué: en H77 los `editor` gastaron el 19 % de su costo leyendo docs; `_RECETAS.md` (~240 k caracteres, CRLF) se
abría entero o con Read sin offset. El `grep -A6 '### x.py'` de la cabecera cubre sólo lo generado por `recetas.py`,
no las recetas escritas a mano que se pegan al final (flujos, gates, claves XC).
Sección = su título (`##`…`####`; el `#` del archivo no cuenta) hasta el próximo título del MISMO nivel o más alto.
Primero el título exacto `### <script>.py`; después los demás títulos que nombran el término (palabra entera, sin
mayúsculas), salvo los que ya quedaron adentro de otro. Si ningún título lo nombra: los renglones que lo nombran con
su título (≤ 15). Tope `--max` renglones en total, con aviso de lo que queda (número de renglón → `Read` con offset).
Sin nada → rc 1. Lo usa el agente `editor` (`.claude/agents/editor.md`).
Forma copiada de `recetas.py` (de ahí sale la ruta `OUT`: una sola). Test: scripts/verificar/test_ficha_sola.py.
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recetas import OUT  # noqa: E402

TITULO = re.compile(r"^(#{2,4})\s+(.*\S)")


def secciones(lineas):
    """-> [(i0, i1, título)] con i1 exclusivo: cada título hasta el próximo de nivel igual o más alto."""
    ts = [(i, len(m.group(1)), m.group(2)) for i, l in enumerate(lineas) if (m := TITULO.match(l))]
    return [(i, next((j for j, n2, _ in ts[k + 1:] if n2 <= nv), len(lineas)), t) for k, (i, nv, t) in enumerate(ts)]


def buscar(lineas, termino):
    """-> (secciones [(i0, i1, título)], renglones sueltos [(i, título)]) para el término."""
    t = termino.strip()
    pal = re.compile(r"(?<![\w-])" + re.escape(t) + r"(?![\w-])", re.I)
    exacto = (t if t.lower().endswith(".py") else t + ".py").lower()
    secs = secciones(lineas)
    dan = [s for s in secs if pal.search(s[2])]
    dan.sort(key=lambda s: (s[2].strip("` ").lower() != exacto, s[0]))
    elegidas = []
    for s in dan:
        if not any(e[0] <= s[0] and s[1] <= e[1] for e in elegidas):
            elegidas.append(s)
    if elegidas:
        return elegidas, []
    sueltos = []
    for i, l in enumerate(lineas):
        if pal.search(l):
            tit = next((s[2] for s in reversed(secs) if s[0] <= i < s[1]), "—")
            sueltos.append((i, tit))
    return [], sueltos


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("termino", help="nombre del script (con o sin .py) o una palabra")
    ap.add_argument("--max", type=int, default=60, help="tope de renglones impresos (default 60)")
    ap.add_argument("--archivo", default=str(OUT), help="otro _RECETAS (prueba)")
    a = ap.parse_args(argv)
    arch = Path(a.archivo)
    lineas = arch.read_text(encoding="utf-8", errors="replace").splitlines()   # CRLF y LF sueltos por igual
    secs, sueltos = buscar(lineas, a.termino)
    if not secs and not sueltos:
        print(f"sin receta para «{a.termino}» en {arch.name} (ni en títulos ni en el texto)")
        return 1
    out = []
    if secs:
        for i0, i1, _ in secs:
            out += [f"{arch.name} L{i0 + 1}-{i1}"] + [l.rstrip() for l in lineas[i0:i1]] + [""]
    else:
        out.append(f"{arch.name}: ningún título nombra «{a.termino}»; renglones que lo nombran:")
        out += [f"L{i + 1} [{tit[:70]}] {lineas[i].strip()[:200]}" for i, tit in sueltos[:15]]
        if len(sueltos) > 15:
            out.append(f"… {len(sueltos) - 15} renglones más")
    while out and not out[-1]:
        out.pop()
    if len(out) > a.max:
        resto = len(out) - (a.max - 1)
        out = out[:a.max - 1] + [f"… {resto} renglones más (seguí con `--max {len(out)}` o Read con offset en el L de arriba)"]
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    sys.exit(main())
