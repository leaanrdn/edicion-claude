# -*- coding: utf-8 -*-
"""Escribe en el spec `_bloques-rNN.json` el `raw` de una pieza (desde un .md) y/o suma b-roll (desde un .json).

    python scripts/guion/spec_desde_md.py <spec.json> --raw <N> <raw.md> [--raw <M> <otro.md>] [--broll <nuevos.json>]

Por qué (R68, 01-10): el `raw` de las piezas faceless (VO sobre b-roll) es markdown largo guardado como
UN string JSON con `\\n` escapados; editarlo a mano con Edit es frágil (una comilla o un salto mal
escapado rompe el spec entero) y desde el shell está prohibido. Ahora el raw vive en un .md legible
(`guiones/RNN/_raw/cN.md`) y este script lo vuelca al spec. `--broll` agrega o REEMPLAZA (por `id`)
entradas de la lista top-level `"broll"` (id · titulo · para · org · estilo · nanobanana · veo · nota).
Después: `armar_bloques.py <guión>` y `qa_reno.py`.
"""
import json
import sys
from pathlib import Path


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    spec_p = Path(a.pop(0))
    spec = json.loads(spec_p.read_text(encoding="utf-8"))
    while a:
        flag = a.pop(0)
        if flag == "--raw":
            n, md = a.pop(0), Path(a.pop(0))
            if n not in spec["creativos"]:
                sys.exit(f"el spec no tiene el creativo {n}")
            spec["creativos"][n]["raw"] = md.read_text(encoding="utf-8").strip()
            print(f"c{n}: raw ← {md.name} ({len(spec['creativos'][n]['raw'])} car.)")
        elif flag == "--broll":
            nuevos = json.loads(Path(a.pop(0)).read_text(encoding="utf-8"))
            lista = spec.setdefault("broll", [])
            ids = {b["id"]: i for i, b in enumerate(lista)}
            for b in nuevos:
                faltan = [k for k in ("id", "titulo", "para", "estilo", "nanobanana", "veo") if not b.get(k)]
                if faltan:
                    sys.exit(f"b-roll {b.get('id', '?')}: faltan {faltan}")
                if b["id"] in ids:
                    lista[ids[b["id"]]] = b
                else:
                    lista.append(b)
            print(f"broll: {len(nuevos)} entradas · total {len(lista)}")
        else:
            sys.exit(f"opción desconocida: {flag}")
    spec_p.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
