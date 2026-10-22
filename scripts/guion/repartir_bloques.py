# -*- coding: utf-8 -*-
"""Re-parte los bloques de UNA pieza del guión a otro largo de clip (con relleno), cortando SÓLO en punto.

    python scripts/guion/repartir_bloques.py <guión.md> <pieza> --clip 11 [--aplicar]

Por qué existe (07-10, R74-c1, Leandro: «solo r74 c1, bloques de 11 segundos (recuerda dividir el guión (en
puntos solo) en lo que corresponda 11 segundos cada bloque (puedes poner relleno)»): el guión ya estaba partido
a 8 s y `partir_10s.py` parte desde el docx, no una pieza ya escrita (ni sabe de turnos de dualcast).

Qué hace: toma las oraciones de la sección `## <pieza> ·` en orden (con su hablante: `VO:` / `A:` del dualcast) y
las empaqueta en bloques que TERMINAN EN PUNTO con todas las oraciones enteras que entren hasta el techo de
empaquetado del clip (`fonemas.rango_clip`: 11 s = 154-164; una oración sola de hasta 172 no se parte). Lo que
queda corto lo completa `rellenos.py --aplicar` (relleno hasta el piso, se corta en edición).
Etiquetas: los beats de las oraciones del bloque, en orden («DOLOR + SEMILLA DE CONSECUENCIA»), numeradas si se
repiten («PRODUCTO 2/4»). El texto no cambia ni una letra (lo mide `guion_vs_cliente.py`).
Sin `--aplicar` sólo imprime la propuesta. Después: spec (`clip_s`, `mapa`, `relleno` viejo afuera) →
`rellenos.py --aplicar --rehacer --piezas N` → `armar_bloques.py` → `qa_reno.py`.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fonemas import fonemas, rango_clip  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
# fin de oración: . ! ? … (con comilla de cierre pegada) seguido de mayúscula/apertura — el de partir_10s.py
FIN = re.compile(r"(?:(?<=[.!?…][\"'”’»])|(?<=[.!?…]))\s+(?=[¿¡\"'“‘«A-ZÁÉÍÓÚÑ0-9—])")
LINEA = re.compile(r"^`\[([^\]]+)\]`\s*(.+)$")


def turnos(tx):
    """[(quién, texto)] — mismas formas que armar_bloques._turnos."""
    partes = [p.strip() for p in re.split(r"\s/\s(?=(?:VO|A):\s)", tx)]
    out = []
    for i, p in enumerate(partes):
        m = re.match(r"^(VO|A):\s*", p)
        if m:
            out.append((m.group(1), p[m.end():]))
        else:
            out.append(("VO" if i == 0 and len(partes) > 1 else "A", p))
    return out


def beats(et):
    base = re.sub(r"\s+\d+/\d+$", "", et.strip())
    return [b.strip() for b in base.split("+") if b.strip()]


def texto(unid):
    """Bloque: turnos consecutivos del mismo hablante se juntan; con VO se marca cada turno; sólo A, sin marca."""
    tt = []
    for q, s, _ in unid:
        if tt and tt[-1][0] == q:
            tt[-1][1].append(s)
        else:
            tt.append((q, [s]))
    if not any(q == "VO" for q, _ in tt):
        return " ".join(" ".join(ss) for _, ss in tt)
    return " / ".join(f"{q}: {' '.join(ss)}" for q, ss in tt)


def main():
    a = sys.argv[1:]
    if len(a) < 2 or "--clip" not in a:
        print(__doc__)
        return 2
    md, pieza = Path(a[0]), a[1]
    clip = int(a[a.index("--clip") + 1])
    piso, techo, techo_or = rango_clip(clip)
    lineas = md.read_text(encoding="utf-8").splitlines()
    ini = next(i for i, l in enumerate(lineas) if re.match(rf"^## {pieza} ·", l))
    fin = next((i for i in range(ini + 1, len(lineas)) if lineas[i].startswith("## ")), len(lineas))
    idx = [i for i in range(ini, fin) if LINEA.match(lineas[i])]
    unid = []                                   # (hablante, oración, [beats])
    for i in idx:
        et, tx = LINEA.match(lineas[i]).groups()
        for q, t in turnos(tx.strip()):
            for s in FIN.split(t):
                if s.strip():
                    unid.append((q, s.strip(), beats(et)))
    f = lambda u: fonemas(re.sub(r"\b(A|VO):", " ", texto(u)))
    # Reparto ÓPTIMO, no avaro (07-10: el avaro dejó un bloque de 75 fonemas = casi 5 s de relleno): la MENOR
    # cantidad de bloques y, con esa cantidad, el menor relleno (suma de faltantes² bajo el piso).
    n = len(unid)
    INF = (10 ** 9, 10 ** 18)
    mejor, desde = [INF] * (n + 1), [0] * (n + 1)
    mejor[0] = (0, 0)
    for j in range(1, n + 1):
        for i in range(j - 1, -1, -1):
            x = f(unid[i:j])
            if x > techo and j - i > 1:
                break
            if j - i == 1 and x > techo_or:
                print(f"!! oración de {x} fonemas > {techo_or}: no entra sola en {clip} s — partirla a mano en su pausa")
            c = (mejor[i][0] + 1, mejor[i][1] + max(0, piso - x) ** 2)
            if c < mejor[j]:
                mejor[j], desde[j] = c, i
    bloques, j = [], n
    while j > 0:
        bloques.insert(0, unid[desde[j]:j])
        j = desde[j]
    nombres = []
    for b in bloques:
        bb = []
        for _, _, bs in b:
            bb += [x for x in bs if x not in bb]
        nombres.append(" + ".join(bb))
    total = {n: nombres.count(n) for n in nombres}
    visto, etq = {}, []
    for n in nombres:
        visto[n] = visto.get(n, 0) + 1
        etq.append(f"{n} {visto[n]}/{total[n]}" if total[n] > 1 else n)
    nuevas = [f"`[{e}]` {texto(b)}" for e, b in zip(etq, bloques)]
    print(f"c{pieza}: {len(idx)} bloques → {len(bloques)} de {clip} s (piso {piso} · techo {techo} · oración suelta {techo_or})")
    for e, b in zip(etq, bloques):
        x = f(b)
        print(f"   {x:>4} {'(relleno)' if x < piso else '         '} [{e}] {texto(b)[:90]}")
    if "--aplicar" in a:
        # lo que había DESPUÉS del último bloque (la línea en blanco antes de la sección siguiente) se conserva
        out = lineas[:idx[0]] + nuevas + lineas[idx[-1] + 1:fin] + lineas[fin:]
        md.write_text("\n".join(out) + "\n", encoding="utf-8")
        print(f"OK -> {md}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
