# -*- coding: utf-8 -*-
"""test_expresiones.py — la LÍNEA FIJA de `Expresiones:` (BLOQUES-Y-GENERACION 19-08) y sus dos excepciones por pieza
(12-11): una sola fuente, `scripts/comun/expresiones.py`, para quien la escribe (armar_bloques) y quien la revisa
(qa_prompts_imagen). HERRAMIENTA 12-11, choque 2 decidido por Leandro: `direccion_voz` va SÓLO en una RÉPLICA cuya
referencia habla en otro registro; fuera de eso, «tono tranquilo» sin excepción.
Copia la forma de test_off_screen.py (chk + fallas + exit 1) y reusa `test_doc_flow_adjuntos.armar` y
`test_off_screen.declarar`. TODO corre sobre COPIAS en un temporal: `guiones/H74/` y `Downloads/` no se tocan.
  1. armar_bloques: `direccion_voz` en una pieza sin `winner` (no es réplica) → CORTA nombrando la réplica; como dict
     por imagen → CORTA; con `winner` → «susurra tranquilo» en los 7 bloques de c4 y en ningún otro (una por pieza).
  2. qa_prompts_imagen lee las Expresiones del bloque (`**[ET]** `… Expresiones: … ACCENT …``), no sólo el renglón
     propio: ROJO con un registro no declarado, con `direccion_voz` en una pieza sin `winner`, con «sin manos en cuadro»
     sin `off_screen` que corte las manos y con cualquier otra variación; verde con la línea fija.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_doc_flow_adjuntos as TA  # noqa: E402  (armar)
import test_off_screen as TO  # noqa: E402  (declarar · correr · piezas · qa · ENV)

FIJA = "tono tranquilo, gesticula activamente con manos."
fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


def c4(G, **campos):
    """Cambia campos de c4 en el spec copiado (None = sacarlo)."""
    sp = G / "_bloques-h74.json"
    d = json.loads(sp.read_text(encoding="utf-8"))
    for k, v in campos.items():
        if v is None:
            d["creativos"]["4"].pop(k, None)
        else:
            d["creativos"]["4"][k] = v
    sp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def rojo_expr(out):
    """Cuántas Expresiones marca el gate como malas (0 si no hay rojo de Expresiones)."""
    m = re.search(r"^!! (\d+) .*Expresiones", out, re.M)
    return int(m.group(1)) if m else 0


def doc(td, nombre, lineas, spec=None):
    """Doc mínimo con la forma de armar_bloques (`## N ·` · `▸ **a-roll:**` · `**[ET]** `…``) en su propia carpeta,
    con su spec al lado si se pasa."""
    d = Path(td) / nombre
    d.mkdir()
    t = "# prueba\n\n## 1 · Pieza\n"
    for i, x in enumerate(lineas, 1):
        t += (f"\n▸ **a-roll: Avatar**\n**[B{i}]** `[UGC, MALE, 45, ARGENTINIAN.] Audioline: \"Hola, te cuento.\" "
              f"Expresiones: {x} ACCENT: Argentinian Spanish (Rioplatense). encuadre fijo.`\n")
    (d / "x-avatar-bloques.md").write_text(t, encoding="utf-8")
    if spec is not None:
        (d / "_bloques-x.json").write_text(json.dumps({"creativos": {"1": spec}}, ensure_ascii=False), encoding="utf-8")
    return d / "x-avatar-bloques.md"


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        r0, bmd = TA.armar(td)
        chk("base: armar_bloques corre con el spec migrado", r0.returncode == 0, r0.stdout[-300:] + r0.stderr[-300:])
        if r0.returncode:
            sys.exit(1)
        G = td / "H74"
        TO.declarar(G, sacar_mirada=True)                        # c4: off_screen + direccion_voz «susurra»

        # 1. armar_bloques
        c4(G, winner=None)
        r = TO.correr(G)
        chk("armar_bloques CORTA: `direccion_voz` en una pieza sin `winner` (no es réplica)",
            r.returncode == 1 and "direccion_voz" in r.stdout and "RÉPLICA" in r.stdout and "winner" in r.stdout,
            f"(rc {r.returncode}) " + " | ".join(x for x in r.stdout.splitlines() if "direccion_voz" in x)[:300])
        c4(G, winner="keWQXADKt2augKYk", direccion_voz={"BocaVentilador": "susurra"})
        r = TO.correr(G)
        chk("armar_bloques CORTA: `direccion_voz` por imagen (dict) — una por pieza, nunca por bloque",
            r.returncode == 1 and "direccion_voz" in r.stdout, f"(rc {r.returncode})")
        c4(G, direccion_voz="susurra")
        r = TO.correr(G)
        chk("armar_bloques corre con `winner` + `direccion_voz` + `off_screen`", r.returncode == 0,
            r.stdout[-300:] + r.stderr[-300:])
        P = TO.piezas(bmd)
        b4 = [bl for _, _, bl in P[4]["bloques"]]
        otros = [bl for n in P if n != 4 for _, _, bl in P[n]["bloques"]]
        chk("c4: «susurra tranquilo» en los 7 bloques y en ningún bloque de otra pieza",
            len(b4) == 7 and all("Expresiones: susurra tranquilo," in bl for bl in b4)
            and otros and not any("susurra tranquilo" in bl for bl in otros), f"({len(b4)} · {len(otros)} otros)")

        # 2. qa_prompts_imagen
        out = TO.qa(bmd)
        tot = re.search(r"^Expresiones: (\d+)/\1", out, re.M)
        nexp = sum(bl.count("Expresiones:") for n in P for _, _, bl in P[n]["bloques"])
        chk(f"qa: el doc generado (réplica declarada en el spec de al lado) sale sin rojo de Expresiones, {nexp} leídas",
            rojo_expr(out) == 0 and tot and int(tot.group(1)) == nexp,
            (tot.group(0) if tot else "") + " | " + " | ".join(x for x in out.splitlines() if "Expresiones" in x)[:300])
        sin = doc(td, "sin_spec", [f"susurra tranquilo, {TO.FRASE}."])
        chk("qa ROJO: «susurra…» dentro del bloque sin `direccion_voz` declarada", rojo_expr(TO.qa(sin)) == 1)
        nore = doc(td, "no_replica", ["susurra tranquilo, gesticula activamente con manos."],
                   {"direccion_voz": "susurra"})
        chk("qa ROJO: `direccion_voz` declarada en una pieza sin `winner`", rojo_expr(TO.qa(nore)) == 1)
        rep = doc(td, "replica", ["susurra tranquilo, gesticula activamente con manos.", "susurra tranquilo.", FIJA],
                  {"winner": "v01", "direccion_voz": "susurra"})
        o = TO.qa(rep)
        chk("qa: réplica declarada → «susurra tranquilo…» verde; un bloque que dice «tono» en esa pieza, ROJO (va en "
            "todos)", rojo_expr(o) == 1, " | ".join(x for x in o.splitlines() if "Expresiones" in x or "tono" in x)[:300])
        manos = doc(td, "manos", ["tono tranquilo, sin manos en cuadro."])
        chk("qa ROJO: «sin manos en cuadro» sin `off_screen` que corte las manos", rojo_expr(TO.qa(manos)) == 1)
        oc = doc(td, "oc_ojos", [f"tono tranquilo, {TO.FRASE}."],
                 {"off_screen": {"Avatar": {"ve": "la boca", "corta": ["ojos"]}}})
        chk("qa ROJO: «sin manos en cuadro» con un `off_screen` que corta sólo los ojos", rojo_expr(TO.qa(oc)) == 1)
        oc2 = doc(td, "oc_manos", [f"tono tranquilo, {TO.FRASE}."], {"off_screen": {"Avatar": TO.OC}})
        chk("qa: «sin manos en cuadro» con `off_screen` que corta las manos → verde", rojo_expr(TO.qa(oc2)) == 0)
        hon = doc(td, "honesto", ["tono tranquilo y honesto.", "tono tranquilo, gesticula y sonríe."])
        chk("qa ROJO: otra variación dentro del bloque («tono tranquilo y honesto.»)", rojo_expr(TO.qa(hon)) == 2)
        bien = doc(td, "fija", [FIJA, "tono tranquilo."])
        o = TO.qa(bien)
        chk("qa: la línea fija y «tono tranquilo.» (selfie / pizarra que señala) → verde, 2/2 leídas",
            rojo_expr(o) == 0 and re.search(r"^Expresiones: 2/2", o, re.M), " | ".join(
                x for x in o.splitlines() if "Expresiones" in x)[:200])
        propio = td / "propio.md"
        propio.write_text("## 1 · a mano\n\nExpresiones: tono tranquilo y honesto, sonríe al final.\n\n"
                          f"Expresiones: {FIJA}\n\nExpresiones: tono informativo, cierre corto.\n", encoding="utf-8")
        chk("qa ROJO en renglón propio: «tono tranquilo y honesto…» y «tono informativo…» (la fija, verde)",
            rojo_expr(TO.qa(propio)) == 2)
        glos = td / "glosario.md"
        glos.write_text("| **Expresiones** | la línea `Expresiones:` es fija |\n", encoding="utf-8")
        chk("qa: la prosa «`Expresiones:`» (glosario) no es un bloque", rojo_expr(TO.qa(glos)) == 0)

    print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
    sys.exit(1 if fallas else 0)
