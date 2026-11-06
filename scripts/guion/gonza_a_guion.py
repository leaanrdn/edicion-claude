# -*- coding: utf-8 -*-
"""gonza_a_guion.py — pasa guiones de Gonza («Videos de Lean», formato `### N · Tramo`) al guión de TRABAJO de una tanda.

    python scripts/guion/gonza_a_guion.py <TANDA> <CODE,CODE,...> [--dia viernes]

Por qué (06-11, Leandro: «analizá cada video con su guión para Mentra y hacé los docs para replicar los 26 videos»):
los guiones de Gonza vienen como `guiones/REPLICAS-LEAN/<CODE>-<slug>.md` (Hook original · Qué copiar · Guión A con
`### N · Hook / Lo que ya probaste / … / Oferta y botón` y diálogos «Entrevistador: … Señora: …» dentro del párrafo).
El sistema (repartir_bloques → rellenos → armar_bloques → qa_reno) espera `## K · …` con renglones `` `[ETIQUETA]` texto ``
y turnos `A:` / `VO:`. Este script hace SÓLO esa traducción (el texto no cambia ni una letra):
  - cada `### N · <tramo>` → un renglón `` `[<BEAT>]` `` (beat Lalanne por el nombre del tramo; ver BEATS);
  - diálogo: el hablante con MÁS palabras = `A` (avatar en cuadro); los demás = `VO` (se dice en `> DIÁLOGO:`);
  - `*Toma:*` → `> TOMA (cliente, <tramo>): …` · `Placa: …` / `Burbuja: …` → `> EN PANTALLA (cliente): …`;
  - escribe también `Downloads/<T>-LEAN/_referencias/GUIONES-GONZA-<T>.docx.md` (el texto del cliente, lo lee
    `guion_vs_cliente.py`).
Después: `python scripts/guion/repartir_bloques.py <guión> <K> --clip 8 --aplicar` por pieza (bloques de 8 s en punto).
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = EDIC.parent
SRC = EDIC / "guiones" / "REPLICAS-LEAN"

BEATS = [  # (regex sobre el nombre del tramo, beat) — el primero que calza
    (r"hook", "HOOK"),
    (r"prueba social|mensajes|otros ya lo lograron", "PRUEBA SOCIAL"),
    (r"oferta|bot[oó]n|garant[ií]a|pack", "OFERTA"),
    (r"si sigue igual|si segu[ií]s igual", "SEMILLA DE CONSECUENCIA"),
    (r"d[ií]a a d[ií]a|antes|ya prob|te dijeron|errores|objeci[oó]n|pregunta uno", "DOLOR"),
    (r"soluci[oó]n|qu[eé] es|respuesta|giro|revertir|notar|noté|vivir|semana|preguntas dos", "PRODUCTO"),
]
SPK = re.compile(r"(?:(?<=^)|(?<=\s))([A-ZÁÉÍÓÚÑ][a-záéíóúñ]+(?: [a-záéíóúñ]+)?):\s")


def beat(tramo):
    t = tramo.lower()
    for pat, b in BEATS:
        if re.search(pat, t):
            return b
    return "PRODUCTO"


def leer(code):
    f = next(SRC.glob(f"{code}-*.md"))
    tx = f.read_text(encoding="utf-8")
    cab = tx.split("\n## ", 1)[0]
    titulo = cab.splitlines()[0].lstrip("# ").split("·", 1)[-1].strip()
    meta = dict(re.findall(r"^- ([^:]+): (.+)$", cab, re.M))
    gA = tx[tx.index("## Guión"):]
    nivel = re.search(r"· nivel (\w+)", gA.splitlines()[0])
    titular = re.search(r"^\*\*Titular:\*\*\s*(.+)$", gA, re.M)
    tramos = []
    for m in re.finditer(r"^### \d+ · (.+?)\n(.*?)(?=^### |^Palabras:|\Z)", gA, re.M | re.S):
        nom, cuerpo = m.group(1).strip(), m.group(2)
        habla, tomas = [], []
        for p in [x.strip() for x in cuerpo.split("\n\n") if x.strip()]:
            if p.startswith("*Toma:*"):
                tomas.append(p[len("*Toma:*"):].strip())
            else:
                habla.append(p)
        tramos.append((nom, " ".join(habla), tomas))
    return dict(code=code, file=f, titulo=titulo, meta=meta, nivel=(nivel.group(1) if nivel else ""),
                titular=(titular.group(1).strip() if titular else ""), tramos=tramos)


def hablantes(g):
    """{nombre: palabras} — sólo los que abren un párrafo/tramo (evita «Mirá: …» en el medio)."""
    cuenta = {}
    abren = {m.group(1) for _, t, _ in g["tramos"] for m in [SPK.match(t)] if m}
    if not abren:
        return {}
    for _, t, _ in g["tramos"]:
        partes = re.split(r"(?:(?<=^)|(?<=\s))(" + "|".join(map(re.escape, abren)) + r"):\s", t)
        quien = None
        for x in partes:
            if x in abren:
                quien = x
            elif quien and x.strip():
                cuenta[quien] = cuenta.get(quien, 0) + len(x.split())
    return cuenta


def a_turnos(t, A, abren):
    if not abren:
        return t.strip()
    partes = re.split(r"(?:(?<=^)|(?<=\s))(" + "|".join(map(re.escape, abren)) + r"):\s", t)
    out, quien = [], None
    for x in partes:
        if x in abren:
            quien = x
        elif x.strip():
            out.append(f"{'A' if (quien or A) == A else 'VO'}: {x.strip()}")
    return " / ".join(out)


def seccion(k, g):
    cnt = hablantes(g)
    A = max(cnt, key=cnt.get) if cnt else None
    otros = [h for h in cnt if h != A]
    L = [f"## {k} · de {g['code']} — {g['titulo']} · NIVEL {g['nivel'].upper()} ({g['meta'].get('Formato', '')})", ""]
    L += [f"REFERENCIA: {g['code']}",
          f"**Formato (de la referencia):** {g['meta'].get('Formato', '')} · marca original: {g['meta'].get('Marca original', '')}.",
          f"TEXTO DEL CLIENTE: guión de Gonza (`guiones/REPLICAS-LEAN/{g['file'].name}`), verbatim.", ""]
    if cnt:
        L.append(f"> DIÁLOGO: A = {A.upper()} · VO = {' + '.join(o.upper() for o in otros)} (turnos `VO: … / A: …`)")
    for nom, _, tomas in g["tramos"]:
        for tm in tomas:
            if re.search(r"placa|burbuja|cartel|texto|comentario|chat|mensaje|«", tm, re.I):
                L.append(f"> EN PANTALLA (cliente, {nom}): {tm}")
            else:
                L.append(f"> TOMA (cliente, {nom}): {tm}")
    L.append("")
    if g["titular"] and not g["titular"].lower().startswith("no lleva"):
        L += [f"TEXTO HOOK (cliente, verbatim): {g['titular']}", ""]
    elif g["titular"]:
        L += [f"> TITULAR (cliente): {g['titular']}", ""]
    for nom, t, _ in g["tramos"]:
        L.append(f"`[{beat(nom)}]` {a_turnos(t, A, set(cnt))}")
    L.append("")
    return "\n".join(L)


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    T, codes = a[0].upper(), [c.strip() for c in a[1].split(",") if c.strip()]
    dia = a[a.index("--dia") + 1] if "--dia" in a else "viernes"
    gs = [leer(c) for c in codes]
    gdir = EDIC / "guiones" / T
    gdir.mkdir(parents=True, exist_ok=True)
    out = gdir / f"mentra-{T.lower()}-{dia}-{len(gs)}.md"
    cab = [f"# MENTRA LABS — {T} · guión de TRABAJO (RÉPLICAS «Videos de Lean» de Gonza · {', '.join(codes)})", "",
           f"> Texto **VERBATIM** de los guiones de Gonza (`guiones/REPLICAS-LEAN/<código>-*.md`, artifact «Videos de Lean»,",
           "> 06-11). Lo único que se decidió acá es dónde se corta la voz (bloques de **8 s** en fin de oración; relleno",
           "> SÓLO hasta el piso, va en el spec y se corta en edición) y sobre qué plano cae cada cosa.",
           ">",
           "> ⚠ Las referencias son winners de OTRAS marcas (tinnitus, EE. UU. en su mayoría, en inglés): de la referencia se",
           "> copia la FORMA (planos, estilo, encuadre, ritmo, cortes, carteles, música); el contenido de cada plano es lo que",
           "> dice NUESTRO guión ahí (cada b-roll por su FUNCIÓN en el guión, nunca objeto → objeto, 03-11). Su producto pasa",
           "> a **frasco de gotero Mentra**. La noche vale (08-10); la calle no: puertas adentro o lugar público techado.",
           "> Planos: análisis LOCAL del 06-11 (sin Gemini) + un cuadro por plano mirado por un agente, UNA vez.", "",
           "# PARTE 1 — LOS GUIONES", "",
           "EXCEPCIÓN DECLARADA: bases · dinámica · gemelos · largo · registro — réplica de winners de otras marcas pedida por el cliente: el texto es verbatim y el formato lo dan sus videos.",
           "TEXTO DEL CLIENTE: guiones escritos por el cliente (Gonza, artifact «Videos de Lean»), verbatim; repiten «se puede revertir», «más de cinco mil personas», la oferta y la garantía entre piezas a propósito.",
           "ARCO DECLARADO: el arco es el de Gonza (Hook · lo que ya probaste · la solución · qué vas a notar · prueba social · oferta y botón), no el Lalanne de 6 bloques; las etiquetas Lalanne se asignan por tramo.", "",
           "## Matriz del día", "",
           "| # | formato (de la referencia) | nivel | referencia |", "|---|---|---|---|"]
    for k, g in enumerate(gs, 1):
        cab.append(f"| {k} | {g['meta'].get('Formato', '')} | {g['nivel']} | {g['code']} |")
    cab.append("")
    secs = [seccion(k, g) for k, g in enumerate(gs, 1)]
    out.write_text("\n".join(cab) + "\n" + "\n".join(secs), encoding="utf-8")
    print(f"OK -> {out.relative_to(EDIC)}")
    # texto del cliente para guion_vs_cliente.py
    refs = DL / f"{T}-LEAN" / "_referencias"
    refs.mkdir(parents=True, exist_ok=True)
    doc = [f"# Guiones de Gonza — {T} (verbatim, artifact «Videos de Lean»)", ""]
    for k, g in enumerate(gs, 1):
        doc += [f"GUION {k} · de {g['code']} — {g['titulo']}", ""]
        if g["titular"]:
            doc += [f"Texto para hook en el video: {g['titular']}", ""]
        for nom, t, _ in g["tramos"]:
            doc += [f"[{nom}] {t}", ""]
    dm = refs / f"GUIONES-GONZA-{T}.docx.md"
    dm.write_text("\n".join(doc), encoding="utf-8")
    print(f"OK -> {dm}")
    for k, g in enumerate(gs, 1):
        cnt = hablantes(g)
        print(f"  c{k} = {g['code']} · {len(g['tramos'])} tramos · hablantes {cnt or '-'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
