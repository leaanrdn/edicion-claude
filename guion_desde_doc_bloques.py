"""
guion_desde_doc_bloques.py — DE UN DOC DE BLOQUES AL GUIÓN CANÓNICO

    python guion_desde_doc_bloques.py <doc-de-bloques.md> <salida-guion.md>

⛔ POR QUÉ EXISTE (2026-08-19, tanda FRÍO-INCONSCIENTE).
Cuando una tanda NO nace de `/renovacion` —llega escrita como doc de PRODUCCIÓN, con los
bloques ya en formato de prompt— **ningún script de la casa la puede leer**. `armar_job.py`,
`qa_clips_generados.py`, `build.py` y los gates buscan todos el mismo formato:

    # PARTE 1
    ## <N> · <título>
    `[ETIQUETA]` <lo que se dice>

y el doc de producción trae, en cambio:

    ### <N> · <título>
    **[ETIQUETA]** `[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "<lo que se dice> Corte. <relleno>"

Es el mismo modo de falla de [[parser-de-gate-muere-cuando-cambia-el-metodo]]: cambió el
método de entrada y el parser quedó midiendo un formato que ya no llega. La respuesta NO es
escribir el job a mano (hay que repetirlo por cada pieza y cada re-render): es **traducir una
vez, con una herramienta**, y que todo el pipeline siga andando.

QUÉ EXTRAE
- El **guión real** = el audioline HASTA el ancla `Corte.`. Lo que va después es el relleno
  ([[hook-y-cta-con-relleno-en-el-audioline]]), que el motor dice y el trim se come: no está
  en el video, así que no puede estar en el guión — si entrara, el mapeo por diálogo y el
  recorte de `build.py` medirían contra texto que nadie ve.
- La estructura `VO: … / A: …` de los dualcast se conserva literal: el transcript trae las dos
  voces y el score las necesita.
"""
import re
import sys
from pathlib import Path

# El bloque abre con **[ETIQUETA]** y su texto vive entre `Audioline: "` y la comilla final.
BLOQUE = re.compile(r'^\*\*\[([^\]]+)\]\*\*.*?Audioline:\s*"(.*)"', re.M)

# ⛔ 2026-08-20: un bloque de DUALCAST no empieza con comilla. Su audioline es una secuencia de
# rótulos que describen a la persona —`hombre argentino de 55 años(no-lipsync) DICE: "…"`— y el
# regex de arriba, anclado en `Audioline: "`, no lo veía: la pieza 10 de la tanda FRÍO perdió
# **9 de sus 11 bloques** y el script imprimió «2 bloques» sin error. Verde por no mirar.
#
# El rótulo vive en el BLOQUE (es lo que se le pega al motor); el GUIÓN usa el alias `VO:` / `A:`,
# que es lo que leen `armar_job.py` y los gates. Son dos artefactos distintos y acá se traduce
# de uno al otro.
BLOQUE_DUAL = re.compile(r'^\*\*\[([^\]]+)\]\*\*.*?Audioline:\s*((?:[^"\n]*?\((?:no-|perfect )'
                         r'lipsync\)[^"\n]*?"[^"]*"\s*)+)', re.M)
TURNO = re.compile(r'([^"]*?)\((no-|perfect )lipsync\)[^"]*?"([^"]*)"')


def turnos_a_guion(bruto: str) -> str:
    """`<rótulo>(no-lipsync) DICE: "…" <rótulo>(perfect lipsync): "…"` -> `VO: … / A: …`."""
    partes = [("VO" if tipo.strip() == "no-" else "A", txt.strip())
              for _, tipo, txt in TURNO.findall(bruto)]
    return " / ".join(f"{quien}: {txt}" for quien, txt in partes)
# ⛔ 2026-08-22: el nivel del encabezado NO es dato. Un doc escrito a mano usa `## 1 · …` y otro
# `### 1 · …`, y anclado a tres almohadillas el script moría con «¿es un doc de bloques?» sobre un
# doc perfectamente legible. Lo que identifica una pieza es **el número seguido del punto medio**,
# no cuántos `#` le pusieron delante ([[parser-de-gate-muere-cuando-cambia-el-metodo]]).
PIEZA = re.compile(r"^#{2,4}\s+(\d+)\s*·\s*(.+?)\s*$", re.M)


def guion_de(audioline: str) -> str:
    """El guión es lo que queda EN el video: todo lo anterior al ancla."""
    corte = re.search(r"\s*\bCorte\.", audioline)
    return (audioline[:corte.start()] if corte else audioline).strip()


def main(doc: str, salida: str) -> int:
    md = Path(doc).read_text(encoding="utf-8")

    cortes = [(m.start(), int(m.group(1)), m.group(2)) for m in PIEZA.finditer(md)]
    if not cortes:
        sys.exit(f"!! {doc} no tiene encabezados «### N · …» — ¿es un doc de bloques?")

    out = ["# " + Path(doc).stem, "", "# PARTE 1 — LOS GUIONES", ""]
    total = 0
    for i, (ini, n, titulo) in enumerate(cortes):
        fin = cortes[i + 1][0] if i + 1 < len(cortes) else len(md)
        # los dos formatos conviven en la misma pieza: un dualcast tiene bloques de dos voces y
        # bloques donde habla sólo el avatar. Se juntan y se ordenan por su posición en el doc.
        sec = md[ini:fin]
        bloques = [(m.start(), m.group(1), m.group(2)) for m in BLOQUE.finditer(sec)]
        # ⛔ 2026-08-21: una pieza de VO SOBRE B-ROLL no tiene `Audioline:` —la voz es una lectura
        # continua de ElevenLabs, no un clip por bloque—, así que escribe el beat ya en formato de
        # guión. Sin este patrón la pieza 9 desaparecía entera y el doc bajaba de 91 a 82 bloques.
        bloques += [(m.start(), m.group(1), m.group(2))
                    for m in re.finditer(r"^`\[([^\]]+)\]` (.+)$", sec, re.M)]
        bloques += [(m.start(), m.group(1), turnos_a_guion(m.group(2)))
                    for m in BLOQUE_DUAL.finditer(sec)]
        vistos, unicos = set(), []
        for pos, et, txt in sorted(bloques):
            if pos in vistos:
                continue
            vistos.add(pos)
            unicos.append((et, txt))
        bloques = unicos
        if not bloques:
            print(f"  ~ pieza {n} sin bloques legibles — se saltea")
            continue
        out += [f"## {n} · {titulo}", ""]
        for etiqueta, audioline in bloques:
            out.append(f"`[{etiqueta}]` {guion_de(audioline)}")
        out += ["", "---", ""]
        total += len(bloques)
        # ⛔ LA GUARDA DEL DENOMINADOR (2026-08-20). El doc marca cada bloque con `**[ETIQUETA]**`;
        # si el parser devuelve menos, hay un formato de audioline que no está contemplado y los
        # bloques faltantes desaparecen SIN error. Pasó con el dualcast: 2 de 11, e imprimía «2».
        marcados = (len(re.findall(r"^\*\*\[[^\]]+\]\*\*", sec, re.M))
                    + len(re.findall(r"^`\[[^\]]+\]` ", sec, re.M)))
        aviso = "" if marcados == len(bloques) else f"   !! el doc marca {marcados} bloques"
        print(f"  pieza {n:>2} · {len(bloques)} bloques · {titulo}{aviso}")

    Path(salida).write_text("\n".join(out), encoding="utf-8")
    # ⛔ El denominador se imprime siempre: un «listo» sobre 0 bloques es el gate ciego
    # de [[gates-ciegos-y-gates-que-mienten]].
    print(f"\n-> {salida}  ·  {len(cortes)} piezas · {total} bloques")
    return 0 if total else 1


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
