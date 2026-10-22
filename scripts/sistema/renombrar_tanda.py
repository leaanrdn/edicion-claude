# -*- coding: utf-8 -*-
"""renombrar_tanda.py — renombra la carpeta de trabajo de una tanda (le agrega el TIPO de renovada, 16-10, Leandro)
y reescribe las RUTAS escritas dentro de los archivos de texto.

    python scripts/sistema/renombrar_tanda.py H29 H29-REF                 # en SECO: muestra el plan
    python scripts/sistema/renombrar_tanda.py H29 H29-REF --aplicar       # renombra y reescribe
    python scripts/sistema/renombrar_tanda.py FOUNDER-H39 FOUNDER-H39-FIN-DE-ANIO --aplicar

Qué hace (nombres con GUIONES, sin espacios: `tanda_nombre._buscar` matchea `^<canon>(-|$)`):
  (a) renombra Downloads/<viejo> (o Downloads/FOUNDER/<viejo>), su `<viejo>-CRUDOS` y EdicionClaude/guiones/<viejo>
      si existen. Con `-CRUDOS` el nombre nuevo es `<nuevo>-CRUDOS` (los scripts arman `proy.name + "-CRUDOS"`).
  (b) reescribe las RUTAS (nunca la prosa) en archivos de texto de: las carpetas renombradas, EdicionClaude/guiones/,
      EdicionClaude/analisis/_pdf-*.json y EdicionClaude/analisis/_cache-referencias (ref_cache). Una RUTA =
      `Downloads/<viejo>`, `FOUNDER/<viejo>`, `guiones/<viejo>` con `/`, `\\` o `\\\\`, o `"<viejo>/...` al comienzo de
      un string. «FOUNDER-H39» suelto en un texto NO se toca (el resolvedor lo encuentra igual).
Todo ASCII en el nombre nuevo («ANIO», no «AÑO»): Python acá corre con utf8_mode 0 / cp1252 y ffmpeg lee UTF-8.
Se escribe SIEMPRE con encoding="utf-8" y se conserva el fin de línea (newline="").
"""
import os
import re
import sys
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
GUIONES = EDIC / "guiones"
EXT = {".json", ".md", ".txt", ".srt", ".ass", ".py", ".jsonl", ".csv", ".yaml", ".yml", ".html"}
SKIP_DIRS = {"node_modules", ".git", "__pycache__", ".venv", "fonts"}
MAX_BYTES = 20_000_000


def _dirs_a_renombrar(viejo, nuevo):
    """-> lista (origen, destino) de carpetas existentes."""
    out = []
    cands = [DL / viejo, DL / "FOUNDER" / viejo, GUIONES / viejo]
    for c in list(cands[:2]):
        cands.append(c.parent / (c.name + "-CRUDOS"))
    for c in cands:
        if c.is_dir():
            nm = nuevo + "-CRUDOS" if c.name.endswith("-CRUDOS") else nuevo
            out.append((c, c.parent / nm))
    return out


def _regex_bare(viejo):
    """`"<viejo>/ad1/...` al comienzo de un string (ruta relativa); exige separador despues."""
    v = re.escape(viejo)
    return re.compile(rf"(?<=[\"'`])(?P<n>{v})(?P<crudos>-CRUDOS)?(?=[/\\])")


def _regex_con_padre(viejo):
    v = re.escape(viejo)
    return re.compile(rf"(?P<pre>(?<![A-Za-z0-9_-])(?:Downloads|guiones|FOUNDER)[/\\]+)(?P<n>{v})(?P<crudos>-CRUDOS)?"
                      rf"(?![A-Za-z0-9_]|-[A-Za-z0-9]|\.[A-Za-z0-9])")


def _raices(destinos):
    r = [d for _, d in destinos]
    r.append(GUIONES)
    r += sorted((EDIC / "analisis").glob("_pdf-*.json"))
    cr = EDIC / "analisis" / "_cache-referencias"
    if cr.is_dir():
        r.append(cr)
    return r


def _archivos(raiz):
    if raiz.is_file():
        yield raiz
        return
    for dp, dns, fns in os.walk(raiz):
        dns[:] = [d for d in dns if d not in SKIP_DIRS and "-CRUDOS" not in d]
        for fn in fns:
            p = Path(dp) / fn
            if p.suffix.lower() in EXT:
                try:
                    if p.stat().st_size <= MAX_BYTES:
                        yield p
                except OSError:
                    pass


def reescribir(texto, viejo, nuevo):
    n = 0

    def rep(m):
        nonlocal n
        n += 1
        pre = m.groupdict().get("pre") or ""
        return pre + nuevo + (m.group("crudos") or "")
    t = _regex_con_padre(viejo).sub(rep, texto)
    t = _regex_bare(viejo).sub(rep, t)
    return t, n


def main(argv):
    aplicar = "--aplicar" in argv
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    viejo, nuevo = args
    if not re.fullmatch(r"[A-Za-z0-9-]+", nuevo):
        sys.exit("!! el nombre nuevo debe ser ASCII sin espacios (letras, numeros, guiones)")
    dirs = _dirs_a_renombrar(viejo, nuevo)
    if not dirs:
        sys.exit(f"!! no hay carpetas llamadas {viejo} (ya renombrada?)")
    print("CARPETAS")
    for o, d in dirs:
        print(f"  {o}  ->  {d.name}" + ("   !! DESTINO EXISTE" if d.exists() else ""))
        if d.exists():
            sys.exit("!! destino existente: frenado")
    # (b) archivos: se reescriben ANTES de renombrar (rutas de las raices viejas) y se leen en su lugar actual
    tot_arch, tot_oc = 0, 0
    detalle = []
    vistos = set()
    for raiz in _raices([(o, o) for o, _ in dirs]):
        for f in _archivos(raiz):
            if f in vistos:
                continue
            vistos.add(f)
            try:
                with open(f, "r", encoding="utf-8", newline="") as fh:
                    txt = fh.read()
            except (UnicodeDecodeError, OSError):
                continue
            if viejo not in txt:
                continue
            nt, n = reescribir(txt, viejo, nuevo)
            if n:
                tot_arch += 1
                tot_oc += n
                detalle.append((f, n))
                if aplicar:
                    with open(f, "w", encoding="utf-8", newline="") as fh:
                        fh.write(nt)
    print(f"\nRUTAS: {tot_oc} ocurrencias en {tot_arch} archivos")
    for f, n in detalle:
        print(f"  {n:3d}  {f}")
    if not aplicar:
        print("\n(en seco: nada cambio; --aplicar para ejecutar)")
        return
    for o, d in dirs:
        os.rename(o, d)
        print(f"renombrada: {o.name} -> {d.name}")
    print("OK")


if __name__ == "__main__":
    main(sys.argv[1:])
