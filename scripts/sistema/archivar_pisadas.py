# -*- coding: utf-8 -*-
"""Saca de reglas/*.md los párrafos/viñetas marcados PISADO → reglas/_archivo/<ARCHIVO>-pisadas.md.

    python scripts/sistema/archivar_pisadas.py            (seco: qué y cuánto)
    python scripts/sistema/archivar_pisadas.py --aplicar

Por qué (24-11, auditoría de reglas, Fase 4): las reglas pisadas quedaban VIVAS al lado de la nueva (≈284 «pisa»,
sólo 152 con la vieja marcada) y un modelo nuevo las obedecía. `asentar_regla.py --pisa` marca la vieja; este
script la saca del archivo que se lee. Sólo mueve unidades cuyo texto EMPIEZA con la marca (después de viñeta,
negritas y emojis): «(PISADO …», «PISADO …», «⚠ (PISADO …», «(⚠ PISADO …». Una línea que dice «pisa X» (la nueva)
o que lleva «PISADO» en el medio NO se toca. Títulos `#` nunca se mueven.
"""
import argparse
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
RE_MARCA = re.compile(r"^[\s\-\*>⛔⚠🔒🔓✅❌~]*\(?\s*⚠?\s*\(?(PISAD[OA])\b", re.I)


def unidades(lineas):
    """Bloques: viñeta + sus continuaciones con sangría, o párrafo hasta línea vacía/título/viñeta."""
    out, i = [], 0
    while i < len(lineas):
        ln = lineas[i]
        if not ln.strip() or ln.startswith("#"):
            out.append((i, i + 1))
            i += 1
            continue
        j = i + 1
        if ln.lstrip().startswith(("- ", "* ")):
            while j < len(lineas) and lineas[j].strip() and lineas[j][:1] in " \t" \
                    and not lineas[j].lstrip().startswith(("- ", "* ")):
                j += 1
        else:
            while j < len(lineas) and lineas[j].strip() and not lineas[j].startswith("#") \
                    and not lineas[j].lstrip().startswith(("- ", "* ")):
                j += 1
        out.append((i, j))
        i = j
    return out


def procesar(p, aplicar):
    raw = p.read_bytes().decode("utf-8")
    eol = "\r\n" if "\r\n" in raw else "\n"
    lineas = raw.split(eol)
    seccion, quedan, movidas = "", [], []
    for a, b in unidades(lineas):
        bloque = lineas[a:b]
        if bloque[0].startswith("#"):
            seccion = bloque[0].lstrip("#").strip()
        if not bloque[0].startswith("#") and RE_MARCA.match(bloque[0]):
            movidas.append((a + 1, seccion, bloque))
        else:
            quedan.extend(bloque)
    if not movidas:
        return 0, 0
    nuevo = re.sub(r"(\n\s*){3,}", "\n\n", eol.join(quedan).replace(eol, "\n")).replace("\n", eol)
    if aplicar:
        dest = p.parent / "_archivo" / f"{p.stem}-pisadas.md"
        dest.parent.mkdir(exist_ok=True)
        previo = dest.read_text(encoding="utf-8") if dest.exists() else \
            f"# {p.stem} — reglas PISADAS (archivo)\n\nSacadas por `scripts/sistema/archivar_pisadas.py`. " \
            f"NO son vigentes: la vigente está en `reglas/{p.name}`.\n"
        partes = [previo.rstrip("\n")]
        for n, sec, bl in movidas:
            partes.append(f"\n### {sec or '(sin sección)'} — era la línea {n}\n\n" + "\n".join(bl))
        with open(dest, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(partes) + "\n")
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(nuevo)
    return len(movidas), len(raw.encode("utf-8")) - len(nuevo.encode("utf-8"))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--base", default=str(RAIZ))
    a = ap.parse_args()
    total_n = total_b = 0
    for p in sorted((Path(a.base) / "reglas").glob("*.md")):
        n, b = procesar(p, a.aplicar)
        if n:
            total_n += n
            total_b += b
            print(f"{'+' if a.aplicar else '~'} {p.name}: {n} unidades · {b / 1024:.1f} KB")
    print(f"{'archivado' if a.aplicar else 'SECO, se archivaría'}: {total_n} unidades · {total_b / 1024:.1f} KB")


if __name__ == "__main__":
    main()
