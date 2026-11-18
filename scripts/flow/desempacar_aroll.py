# -*- coding: utf-8 -*-
"""desempacar_aroll.py — los zips «Descargar lote» de Flow (Claude in Chrome, 10-11) → a-roll con NOMBRE = ID.

    python -P scripts/flow/desempacar_aroll.py <T> <N>            # informa: qué zip va a qué id (no toca nada)
    python -P scripts/flow/desempacar_aroll.py <T> <N> --aplicar  # extrae a <T>/adN/<id>__vK.mp4

El agente que maneja Flow baja cada envío (un bloque ×2) con «Descargar lote» y renombra el zip a
`<T>/_flow/bajadas-*/zips/ad<N>-b<K>.zip` (K = la etiqueta bK de Flow = orden del DOC, NO del video: 11-11, H72 ad7).
bK → bloque por el AUDIOLINE del doc de Flow (`<T>/_flow/<t>.md`, o `--doc`) contra «lo que dice» de la tabla
«## A-roll» de `<T>/ad<N>/_CLIPS.md` (`| K · ETIQUETA | dice | clip |`) → id = `flow_ids.id_aroll(N, ETIQUETA)`.
Si una etiqueta no coincide con ningún bloque, NO extrae nada (✗). Un bloque de UNA palabra («Todo.») coincide si
el audioline arranca con esa palabra entera (12-11, H74 ad4). Audioline de DUALCAST (`Audioline: hombre … (no-lipsync):
"¿…?" …`) = desde su 1.ª comilla (12-11, H74 ad3).
Zip con sufijo (`ad6-b1-descarga (2).zip`, «Descargar lote» repetido, 12-11 H74 p2) = el mismo bK. El zip y los
sueltos `aroll/ad<N>-b<K>-<j>.mp4` con los MISMOS bytes se extraen UNA vez (también en seco: no lista `__v3`/`__v4`).
Test: `scripts/verificar/test_bajadas_a_pieza.py`.
Cada mp4 del zip va a la raíz del ad como `<id>__v1.mp4`, `__v2`… (K libre: nunca pisa). Después
`mapear_pieza.py <T> <N>` asigna directo por nombre = id, elige la mejor toma (score/cadencia, FINAL CORTADO) y
lista la sobrante. Los zips quedan donde están (no se borra nada).
"""
import re
import sys
import unicodedata
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from flow_ids import ids_bloques  # noqa: E402

DL = Path.home() / "Downloads"
FILA = re.compile(r"^\|\s*(\d+)\s*·\s*([^|]+?)\s*\|")


def bloques(T, N):
    md = DL / f"{T}-LEAN" / f"ad{N}" / "_CLIPS.md"
    if not md.exists():
        md = DL / T / f"ad{N}" / "_CLIPS.md"
    filas, en = [], False
    for ln in md.read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            en = ln.strip() == "## A-roll"
            continue
        m = FILA.match(ln) if en else None
        if m:
            filas.append((int(m.group(1)), m.group(2)))
    # etiqueta repetida (4 testimonios «PRUEBA SOCIAL») → id distinto por bloque, igual que mapear_pieza
    return md.parent, dict(zip([k for k, _ in filas], ids_bloques(N, [e for _, e in filas])))


def _norm(t):
    """Texto comparable: sin «VO:»/«A:», sin tildes ni signos, minúsculas, espacios simples."""
    t = re.sub(r"\b[A-Z]{1,3}:\s", " ", t).replace("/", " ")
    t = "".join(c for c in unicodedata.normalize("NFKD", t) if not unicodedata.combining(c)).lower()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", t).split())


def dice_bloques(ad):
    """{K: lo que dice} de la tabla «## A-roll» de _CLIPS.md."""
    out, en = {}, False
    for ln in (ad / "_CLIPS.md").read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            en = ln.strip() == "## A-roll"
            continue
        m = re.match(r"^\|\s*(\d+)\s*·[^|]*\|\s*([^|]*)\|", ln) if en else None
        if m:
            out[int(m.group(1))] = _norm(m.group(2))
    return out


def flow_a_bloque(T, N, ad, doc):
    """11-11 (H72 ad7): la etiqueta bK de Flow sigue el orden del DOC (agrupado por avatar: Ricardo b1–b7 y
    después los 4 testimonios b8–b11), que NO es el orden del video. Se mapea bK → bloque por el AUDIOLINE contra
    «lo que dice» de _CLIPS.md; textos iguales (testimonios) → el primer bloque libre, en orden.
    Devuelve ({K_flow: bloque}, [errores])."""
    from asistido_flow import seccion, unidades
    if not doc or not doc.exists():
        return None, [f"sin doc de Flow ({doc})"]
    sec = seccion(doc, T, N)
    if not sec:
        return None, [f"sin «## {T} · c{N}» en {doc.name}"]
    dice = dice_bloques(ad)
    mapa, libres, errores = {}, list(sorted(dice)), []
    for clase, lab, txt in unidades(sec):
        if clase != "aroll":
            continue
        # 12-11 (H74 ad3, DUALCAST): `Audioline: hombre … (no-lipsync): "¿…?" hombre … (perfect lipsync): "…"` → desde
        # la 1.ª comilla (antes sólo `Audioline: "…"`, y el dualcast se comparaba con el prompt entero)
        m = re.search(r'Audioline:[^"]*"(.*)', txt, re.S)
        audio = _norm(m.group(1) if m else txt)
        hit = None
        for b in libres:
            n = min(30, len(dice[b]))
            # 12-11 (H74 ad4 «Todo.»): < 8 letras vale sólo como palabra ENTERA al arranque («todo pensalo…»)
            if n and audio[:n] == dice[b][:n] and (n >= 8 or audio[n:n + 1] in ("", " ")):
                hit = b
                break
        if hit is None:
            errores.append(f"{lab}: su audioline («{audio[:40]}…») no coincide con ningún bloque libre de _CLIPS.md")
            continue
        libres.remove(hit)
        mapa[int(lab[1:])] = hit
    return mapa, errores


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
    doc = Path(argv[argv.index("--doc") + 1]) if "--doc" in argv else ad.parent / "_flow" / f"{T.lower()}.md"
    mapa, errores = flow_a_bloque(T, N, ad, doc)
    if errores:
        for e in errores:
            print(f"✗ {e}")
        if mapa is None:
            print("  (sin doc no hay mapeo por texto: NO se extrae; pasá --doc <T>-LEAN/_flow/<t>.md)")
        return 1
    for kf, b in sorted(mapa.items()):
        if kf != b:
            print(f"  Flow b{kf} → bloque {b} · {ids[b]}")
    # 11-11 ~09:00 (H73): Flow ya no tiene filas con «Descargar lote» → cada tarjeta se baja SUELTA desde su editor
    # («720p · Tamaño original») como `_flow/bajadas-*/aroll/ad<N>-b<K>-<j>.mp4`. Se agrupan por K y se tratan
    # como un zip más (mismo mapeo bK → bloque, mismo «idéntico = se saltea»).
    fuentes = []
    for z in zips:
        # 12-11 (H74 p2): «Descargar lote» repetido → `ad6-b1-descarga (2).zip`; el bK es lo que sigue a `ad<N>-b`
        mz = re.match(rf"ad{N}-b(\d+)(?!\d)", z.name, re.I)
        if not mz:
            print(f"⚠ {z.name}: no se lee el bK del nombre — no se toca")
            continue
        with zipfile.ZipFile(z) as zf:
            mp4s = [(i.filename, zf.read(i)) for i in zf.infolist() if i.filename.lower().endswith(".mp4")]
        fuentes.append((int(mz.group(1)), z.name, mp4s))
    sueltos = {}
    for p in sorted(ad.parent.glob(f"_flow/bajadas-*/aroll/ad{N}-b*-*.mp4")):
        m = re.search(rf"ad{N}-b(\d+)-\d+\.mp4$", p.name)
        if m:
            sueltos.setdefault(int(m.group(1)), []).append(p)
    for kf, ps in sorted(sueltos.items()):
        fuentes.append((kf, f"aroll/ad{N}-b{kf}-*.mp4", [(p.name, p.read_bytes()) for p in ps]))
    hechos, usados, vistos = set(), set(), {}     # vistos: (bloque, bytes) → destino ya planeado en ESTA corrida
    for kf, nombre, mp4s in fuentes:
        k = mapa.get(kf)
        if k not in ids:
            print(f"⚠ {nombre}: la etiqueta b{kf} no está en el doc de Flow — no se toca")
            continue
        hechos.add(k)
        if True:  # (antes: with zipfile.ZipFile(z))
            for fname, datos in mp4s:
                # 11-11: re-correrlo con zips nuevos duplicaba los ya extraídos como __v3/__v4 → idéntico = se saltea
                igual = next((p for p in ad.glob(f"{ids[k]}__v*.mp4")
                              if p.stat().st_size == len(datos) and p.read_bytes() == datos), None)
                if igual:
                    print(f"= {nombre} · {fname} ya está como {igual.name}")
                    continue
                # 12-11 (H74 p2): el zip y los sueltos traen los MISMOS bytes → una sola vez, también en seco
                if (k, datos) in vistos:
                    print(f"= {nombre} · {fname} es el mismo que {vistos[(k, datos)]} (zip = suelto)")
                    continue
                v = 1
                while (ad / f"{ids[k]}__v{v}.mp4").exists() or f"{ids[k]}__v{v}" in usados:
                    v += 1
                dest = ad / f"{ids[k]}__v{v}.mp4"
                usados.add(dest.stem)
                vistos[(k, datos)] = dest.name
                print(f"{'→' if aplicar else '·'} {nombre} · {fname} → {dest.name}")
                if aplicar:
                    dest.write_bytes(datos)
            if len(mp4s) != 2:
                print(f"  ⚠ {nombre}: {len(mp4s)} mp4 (a-roll se pide ×2)")
    faltan = [f"{k} · {ids[k]}" for k in sorted(ids) if k not in hechos]
    print(f"\n{T} ad{N}: {len(hechos)}/{len(ids)} bloques con zip/sueltos" + (f" · falta: {', '.join(faltan)}" if faltan else ""))
    if not aplicar:
        print("(seco: nada se escribió; --aplicar para extraer)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
