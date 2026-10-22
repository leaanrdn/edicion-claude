# -*- coding: utf-8 -*-
"""qa_subs_chunk_pos.py — gate: ningún chunk de subtítulo queda con la silueta (layer 0) en una
posición y el karaoke (layer 1) en otra.

Nació 2026-09-25 (FOUNDER ALEJO, «la mancha»): `aplicar_zonas_pip.py`/`subs_zona.py` reposicionan
subtítulos por VENTANA DE TIEMPO. Si decidían la zona mirando el `start` de CADA línea .ass por
separado, un límite de ventana que cae entre el start del CHUNK (silueta, layer 0) y el start de
una de sus palabras (karaoke, layer 1) partía el chunk en dos posiciones: la silueta (negra,
difusa, con la forma del texto) quedaba en la posición VIEJA y el relleno de color en la NUEVA —
la «franja negra difusa con el texto borroso» que reportó Leandro sobre los ojos de Alejo, con el
subtítulo correcto más abajo. Arreglado en los dos scripts (agrupan por chunk); este gate lo
verifica sobre el `.ass` ya quemado, para que no vuelva a pasar en silencio.

    python scripts/verificar/qa_subs_chunk_pos.py <carpeta con master.ass> [<otra> ...]
    python scripts/verificar/qa_subs_chunk_pos.py <FOUNDER/ALEJO-EDIT>/adh*/pip

Sale 1 si algún chunk tiene layer 0 y layer 1 solapados con `\\pos` distinto.
"""
import re
import sys
from pathlib import Path


def parse(path):
    out = []
    for l in Path(path).read_text(encoding="utf-8").splitlines():
        if not l.startswith("Dialogue:") or ",renglon_extra," in l:   # V21: el renglón extra va a otra altura a propósito
            continue
        parts = l.split(",", 9)
        layer = int(parts[0].split(":")[1].strip())

        def sec(s):
            h, m, x = s.split(":")
            return int(h) * 3600 + int(m) * 60 + float(x)

        st, en = sec(parts[1]), sec(parts[2])
        m = re.search(r"\\pos\((\d+),(\d+)\)", l)
        y = int(m.group(2)) if m else None
        out.append((layer, st, en, y))
    return out


def check(ass_path):
    ev = parse(ass_path)
    l0 = [e for e in ev if e[0] == 0]
    l1 = [e for e in ev if e[0] == 1]
    mism = []
    for (layer, st, en, y) in l0:
        for (layer2, st2, en2, y2) in l1:
            if st2 < en and en2 > st and y2 != y:
                mism.append((st, en, y, st2, en2, y2))
    return mism


def main():
    if len(sys.argv) < 2:
        sys.exit("uso: qa_subs_chunk_pos.py <carpeta con master.ass o su padre> [...]")
    targets = []
    for arg in sys.argv[1:]:
        p = Path(arg)
        if p.is_file():
            targets.append(p)
        else:
            targets += sorted(p.glob("**/master.ass"))
    if not targets:
        sys.exit("sin master.ass para revisar")
    ok = True
    for ass in targets:
        mism = check(ass)
        if mism:
            ok = False
            print(f"ROJO  {ass}: {len(mism)} líneas con silueta y karaoke en posiciones distintas")
            for m in mism[:5]:
                print(f"      silueta[{m[0]:.2f}-{m[1]:.2f}]y={m[2]}  vs  karaoke[{m[3]:.2f}-{m[4]:.2f}]y={m[5]}")
        else:
            print(f"OK    {ass}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
