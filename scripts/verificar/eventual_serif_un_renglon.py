"""Gate NO declarable (31-10, Leandro: «texto eventual de un unico renglón NUNCA CON TIPOGRAFÍA B (cursiva)»).
Uso: python scripts/verificar/eventual_serif_un_renglon.py <tanda> <pieza>
rc 1 = rojo: un TEXTO EVENTUAL que se VE en 1 renglón usa Instrument Serif cursiva (`InstrumentSerif-Italic`), entera o en
una palabra (`--fuente`, `--palabras-estilo`, `--fuente-renglon`). La B sólo vale como 2.º renglón de un texto de 2.
Renglones: los REALES del sidecar `edit/final_txt*.json` de `texto_pantalla.py` (mismo texto); sin sidecar, los `\\n` del texto.
Regla: reglas/SUBS-CARTELES-OVERLAYS.md § TEXTO EVENTUAL SIN BORDE (31-10).
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "banco"))
FUENTE_B = "instrumentserif-italic"


def _norm(t):
    return re.sub(r"\s+", " ", str(t or "")).strip().lower()


def _eventuales(o):
    """Todo dict con `opts` que sea texto eventual (`"eventual": true` o `--eventual`), a cualquier profundidad."""
    if isinstance(o, dict):
        op = o.get("opts")
        if isinstance(op, str) and (o.get("eventual") or "--eventual" in op):
            yield o
        for v in o.values():
            yield from _eventuales(v)
    elif isinstance(o, list):
        for v in o:
            yield from _eventuales(v)


def _renglones_reales(edir):
    """{texto normalizado: renglones} de los sidecars de texto_pantalla."""
    out = {}
    for f in sorted(edir.glob("final_txt*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(d, dict) and d.get("texto") and isinstance(d.get("renglones"), int):
            out[_norm(d["texto"])] = d["renglones"]
    return out


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    import broll_reuso_founder as B
    d = B.dir_proyecto(a[0])
    pieza, nombre = a[1], f"{d.name} {a[1]}"
    ed = d / "_edicion.json"
    if not ed.exists():
        print(f"OK {nombre}: sin _edicion.json (nada que medir)")
        return 0
    cfg = json.loads(ed.read_text(encoding="utf-8")).get(pieza)
    reales = _renglones_reales(d / pieza / "edit")
    mal, n = [], 0
    for c in _eventuales(cfg):
        n += 1
        if FUENTE_B not in c["opts"].lower().replace(" ", ""):
            continue
        texto = str(c.get("texto", ""))
        ren = reales.get(_norm(texto))
        fuente = "medido" if ren is not None else "por \\n"
        if ren is None:
            ren = texto.count("\n") + 1
        if ren == 1:
            mm = re.search(r"--desde ([\d.]+)", c["opts"])
            mal.append(f"«{texto.strip()}» ({mm.group(1) if mm else '?'} s, 1 renglón {fuente})")
    if mal:
        print(f"!! {nombre}: texto EVENTUAL de 1 renglón en tipografía B (Instrument Serif cursiva): " + " · ".join(mal)
              + " — cambiar la letra de ese eventual (otra del pool, no la B) o pasarlo a 2 renglones con la B sólo en el 2.º")
        return 1
    print(f"OK {nombre}: {n} eventual(es), ninguno de 1 renglón en tipografía B")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
