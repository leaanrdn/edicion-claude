# -*- coding: utf-8 -*-
"""desempacar_aroll.py — los zips «Descargar lote» de Flow (Claude in Chrome, 10-11) → a-roll con NOMBRE = ID.

    python -P scripts/flow/desempacar_aroll.py <T> <N>            # informa: qué zip va a qué id (no toca nada)
    python -P scripts/flow/desempacar_aroll.py <T> <N> --aplicar  # extrae a <T>/adN/<id>__vK.mp4

El agente que maneja Flow baja cada envío (un bloque ×2) con «Descargar lote» y renombra el zip a
`<T>/_flow/bajadas-*/zips/ad<N>-b<K>.zip` (K = n.º de bloque). Acá el bloque K se lee de la tabla «## A-roll» de
`<T>/ad<N>/_CLIPS.md` (`| K · ETIQUETA | dice | clip |`) → id = `flow_ids.id_aroll(N, ETIQUETA)` (`c6-HOOK-DOLOR`).
Cada mp4 del zip va a la raíz del ad como `<id>__v1.mp4`, `__v2`… (K libre: nunca pisa). Después
`mapear_pieza.py <T> <N>` asigna directo por nombre = id, elige la mejor toma (score/cadencia, FINAL CORTADO) y
lista la sobrante. Los zips quedan donde están (no se borra nada).
"""
import re
import sys
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from flow_ids import id_aroll  # noqa: E402

DL = Path.home() / "Downloads"
FILA = re.compile(r"^\|\s*(\d+)\s*·\s*([^|]+?)\s*\|")


def bloques(T, N):
    md = DL / f"{T}-LEAN" / f"ad{N}" / "_CLIPS.md"
    if not md.exists():
        md = DL / T / f"ad{N}" / "_CLIPS.md"
    out, en = {}, False
    for ln in md.read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            en = ln.strip() == "## A-roll"
            continue
        m = FILA.match(ln) if en else None
        if m:
            out[int(m.group(1))] = id_aroll(N, m.group(2))
    return md.parent, out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    T, N, aplicar = argv[0].upper(), int(str(argv[1]).lower().lstrip("ad").lstrip("c")), "--aplicar" in argv
    ad, ids = bloques(T, N)
    zips = sorted(ad.parent.glob(f"_flow/bajadas-*/zips/ad{N}-b*.zip"))
    if not ids:
        print(f"✗ sin tabla «## A-roll» en {ad / '_CLIPS.md'}")
        return 1
    hechos, usados = set(), set()
    for z in zips:
        k = int(re.search(r"-b(\d+)\.zip$", z.name).group(1))
        if k not in ids:
            print(f"⚠ {z.name}: el bloque {k} no está en _CLIPS.md — no se toca")
            continue
        hechos.add(k)
        with zipfile.ZipFile(z) as zf:
            mp4s = [i for i in zf.infolist() if i.filename.lower().endswith(".mp4")]
            for i in mp4s:
                # 11-11: re-correrlo con zips nuevos duplicaba los ya extraídos como __v3/__v4 → idéntico = se saltea
                datos = zf.read(i)
                igual = next((p for p in ad.glob(f"{ids[k]}__v*.mp4")
                              if p.stat().st_size == len(datos) and p.read_bytes() == datos), None)
                if igual:
                    print(f"= {z.name} · {i.filename} ya está como {igual.name}")
                    continue
                v = 1
                while (ad / f"{ids[k]}__v{v}.mp4").exists() or f"{ids[k]}__v{v}" in usados:
                    v += 1
                dest = ad / f"{ids[k]}__v{v}.mp4"
                usados.add(dest.stem)
                print(f"{'→' if aplicar else '·'} {z.name} · {i.filename} → {dest.name}")
                if aplicar:
                    dest.write_bytes(datos)
            if len(mp4s) != 2:
                print(f"  ⚠ {z.name}: {len(mp4s)} mp4 (a-roll se pide ×2)")
    faltan = [f"{k} · {ids[k]}" for k in sorted(ids) if k not in hechos]
    print(f"\n{T} ad{N}: {len(hechos)}/{len(ids)} bloques con zip" + (f" · falta: {', '.join(faltan)}" if faltan else ""))
    if not aplicar:
        print("(seco: nada se escribió; --aplicar para extraer)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
