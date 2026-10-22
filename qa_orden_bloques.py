# -*- coding: utf-8 -*-
"""¿Cada take está en SU bloque, o hay dos que se pueden haber dado vuelta?

Es el control que faltaba entre `qa_clips_generados` y `build.py`, y mide algo que ninguno de los
dos mide:

· `qa_clips_generados` mira **la CUENTA** — guiones distintos contra bloques. Si coinciden, la
  pieza está completa… pero completa no es lo mismo que **en orden**.
· `armar_job` imprime **el score** del bloque que eligió para cada take. Un score alto dice que
  ese take se parece a ese bloque; no dice si se parece **todavía más a otro**.

Lo que se rompe cuando falta: en la pieza 4 de R48 el guión se había reescrito al generar
(talking-head en 1ª persona → QA-comentario en 3ª), los scores colapsaron a 0,32-0,37 y el cierre
viejo terminó en el bloque del comentario. **Seis bloques mal ordenados cuentan la historia al
revés**, y los dos gates anteriores pasaban en verde.

Por cada take imprime el bloque que le tocó, su score y **cuánto le saca al segundo mejor**:
· `!!` el mejor candidato NO es el bloque que le tocó → casi seguro están intercambiados;
· margen **< 0,12** → dos bloques que dicen casi lo mismo; se mira a mano antes de buildear.
En una tanda sana el margen anda por +0,50 (medido sobre las 10 piezas de R49).

    python qa_orden_bloques.py "<proyecto>" <guion.md> [adN…]

⚠ Se corre DESPUÉS del build (necesita el `timeline.json`) y **antes de subs**: reordenar takes
obliga a rehacer el build, no los subtítulos.
"""
import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MARGEN_MIN = 0.12


def pelar(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return " ".join(re.findall(r"[a-zñ0-9]+", s))


def bloques(guion, n):
    t = Path(guion).read_text(encoding="utf-8")
    ms = list(re.finditer(r"^## (\d+)\s*·", t, re.M))
    try:
        i = next(k for k, m in enumerate(ms) if m.group(1) == str(n))
    except StopIteration:
        return None
    sec = t[ms[i].start(): ms[i + 1].start() if i + 1 < len(ms) else len(t)]
    out = []
    for l in sec.splitlines():
        if l.startswith("`["):
            e = re.match(r"`\[(.+?)\]`(.*)", l)
            # los rótulos de hablante de un dualcast van INLINE, no sólo al principio
            out.append((e.group(1), pelar(re.sub(r"\b(VO|A|B):", " ", e.group(2)))))
    return out


def main():
    if len(sys.argv) < 3:
        raise SystemExit('uso: qa_orden_bloques.py "<proyecto>" <guion.md> [adN…]')
    P, G = Path(sys.argv[1]), sys.argv[2]
    # `adN` y `cN` (2026-09-22): la carpeta puede llamarse como la pieza del doc. Se saca el
    # número con regex y no con `replace("ad","")`, que sobre `c1` reventaba con ValueError.
    ns = [int(re.search(r"\d+", a).group()) for a in sys.argv[3:] if re.search(r"\d+", a)]
    if not ns:
        ns = sorted(int(re.search(r"\d+", d.name).group())
                    for d in P.iterdir()
                    if d.is_dir() and re.fullmatch(r"(ad|c)\d+", d.name, re.I)
                    and (d / "edit" / "timeline.json").exists())
    problemas = 0
    for n in ns:
        # la carpeta puede ser `adN` o `cN`: se prueban las dos
        E = next((P / f"{p}{n}" / "edit" for p in ("ad", "c")
                  if (P / f"{p}{n}" / "edit" / "job.json").exists()), P / f"ad{n}" / "edit")
        bl = bloques(G, n)
        if bl is None:
            print(f"== {E.parent.name}: el guión no tiene una pieza {n} — ¿numeración distinta?\n")
            problemas += 1
            continue
        # 12-10: `"bloques_omitidos": [5]` (posiciones 1-based, en `_edicion.json[<pieza>]`) = bloques que la pieza NO lleva
        # por pedido; ni se esperan ni compiten como candidatos (antes corrían todos los takes siguientes un lugar).
        try:
            omit = set(json.loads((P / "_edicion.json").read_text(encoding="utf-8"))
                       .get(E.parent.name, {}).get("bloques_omitidos") or [])
        except Exception:
            omit = set()
        if omit:
            bl = [x for i, x in enumerate(bl, 1) if i not in omit]
            print(f"   (bloques omitidos por pedido: {sorted(omit)})")
        j = json.loads((E / "job.json").read_text(encoding="utf-8"))
        tl = json.loads((E / "timeline.json").read_text(encoding="utf-8"))
        dicho = {}
        for w in tl["words"]:
            dicho.setdefault(w["take"], []).append(w["text"])
        print(f"== {E.parent.name}  ({len(j['takes'])} takes / {len(bl)} bloques)")
        malos = 0
        for k, _take in enumerate(j["takes"]):
            txt = pelar(" ".join(dicho.get(k, [])))
            sc = sorted(((SequenceMatcher(None, txt, b).ratio(), e) for e, b in bl), reverse=True)
            esperado = bl[k][0] if k < len(bl) else "—"
            mejor, seg = sc[0], (sc[1] if len(sc) > 1 else (0.0, ""))
            margen = mejor[0] - seg[0]
            mal = mejor[1] != esperado or margen < MARGEN_MIN
            malos += mal
            print(f"  {'!!' if mal else '  '} {k+1:2}. {esperado[:26]:26} score {mejor[0]:.2f} "
                  f"(2º {seg[1][:20]:20} {seg[0]:.2f} · margen {margen:+.2f})"
                  + ("" if mejor[1] == esperado else f"   → el mejor es «{mejor[1]}»"))
        problemas += malos
        print(f"   {'⚠ ' + str(malos) + ' a revisar A MANO' if malos else '✓ orden confirmado'}\n")
    print("TODO EN ORDEN" if not problemas else
          f"{problemas} take(s) a revisar — reordenar en el job y REHACER EL BUILD")
    sys.exit(1 if problemas else 0)


main()
