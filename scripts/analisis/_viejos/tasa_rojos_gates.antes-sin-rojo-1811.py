# -*- coding: utf-8 -*-
"""tasa_rojos_gates.py — cuánto sale MAL cada herramienta, medido por sus controles (gates), de entrada y al recontrolar.

    python -P scripts/analisis/tasa_rojos_gates.py                 # todas las tandas con <T>/_logs/_gates.jsonl
    python -P scripts/analisis/tasa_rojos_gates.py H74 H75 H77     # sólo esas
    python -P scripts/analisis/tasa_rojos_gates.py --desde 2026-11-16   # sólo corridas desde esa fecha (medir un arreglo)
    python -P scripts/analisis/tasa_rojos_gates.py --json          # + analisis/_controles/tasa-rojos.json

Leandro 16-11: «es obligatorio fixear las herramientas/funciones de los que salen mal con un +10%. REVISALOS A FULL.»
(venía de preguntar 15-11 23:4x «cuál es el promedio de que los controles encuentran algo que se hizo mal» y «de las veces
que corriges y haces recontrol, cuántas se identifica algo que se corrige»: 83 % de las piezas con algún rojo; 61 % de los
recontroles vuelve con rojo → la cuenta se hizo dos veces a mano → script.)

CÓMO MIDE (0 tokens, sólo `<T>/_logs/_gates.jsonl`, que escriben las ETAPAS de editar.py: «etapa av» / «etapa texto»):
 · PRIMERA PASADA: la 1.ª vez que corre cada gate en cada pieza×etapa. % rojo = la herramienta lo hizo mal DE ENTRADA.
 · RECONTROL: dos corridas seguidas de la misma pieza×etapa donde la 1.ª tuvo algún rojo (= hubo algo que corregir).
     - «sigue»: el gate estaba rojo y sigue rojo → el ARREGLO no alcanzó (o se volvió a correr sin tocar nada: «idéntica»).
     - «nuevo»: el gate estaba verde y pasa a rojo → la corrección ROMPIÓ o destapó algo.
 · declarado = veredicto «declarado» (aceptado con nota; suele ser falso positivo del gate).
 · OBLIGATORIO (≥ 10 %): primera pasada, «sigue» o «nuevo» ≥ 10 % → se arregla la HERRAMIENTA que hace la cosa (bien de
   entrada, reglas/SISTEMA-Y-PROTOCOLO.md § Controles bien de entrada), o el GATE si el rojo es falso.
 · Las tandas `_*` (sombras/pruebas) no cuentan. El cierre (`--solo cierre`) no escribe _gates.jsonl: no entra.
Forma copiada de costo_clips_tropiezos.py (docstring con uso + CÓMO MIDE, tabla en texto, --json a analisis/_<tema>/).
"""
import argparse
import collections as C
import json
import os
import sys
from pathlib import Path

DL = Path(os.environ.get("USERPROFILE", str(Path.home()))) / "Downloads"
EDIC = Path(__file__).resolve().parents[2]
UMBRAL = 10.0


def etapa(motivo):
    m = str(motivo or "")
    return "texto" if "texto" in m else "av" if "av" in m else m or "?"


def leer(tandas, desde):
    rows = []
    for f in sorted(DL.glob("*/_logs/_gates.jsonl")):
        t = f.parts[-3]
        if t.startswith("_") or (tandas and not any(t == x or t.startswith(x + "-") for x in tandas)):
            continue
        for ln in f.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                d = json.loads(ln)
            except Exception:
                continue
            if d.get("pieza") in ("-", "", None) or (desde and str(d.get("ts", "")) < desde):
                continue
            d["tanda"] = t
            rows.append(d)
    return rows


def medir(rows):
    corr = C.defaultdict(dict)   # (t, p, etapa) -> ts -> {gate: veredicto}
    for r in rows:
        corr[(r["tanda"], r["pieza"], etapa(r.get("motivo")))].setdefault(r["ts"], {})[r["gate"]] = r.get("veredicto")
    G = C.defaultdict(lambda: C.Counter())
    piezas, piezas_rojo = set(), set()
    rec = C.Counter()
    for k, serie in corr.items():
        ts = sorted(serie)
        piezas.add(k[:2])
        vistos = set()
        for t in ts:
            for g, v in serie[t].items():
                G[g]["pasadas"] += 1
                G[g]["rojo"] += v == "rojo"
                G[g]["declarado"] += v == "declarado"
                if v == "rojo":
                    piezas_rojo.add(k[:2])
                if g not in vistos:
                    vistos.add(g)
                    G[g]["p1"] += 1
                    G[g]["p1_rojo"] += v == "rojo"
        for a, b in zip(ts, ts[1:]):
            ra = {g for g, v in serie[a].items() if v == "rojo"}
            if not ra:
                continue
            rb = {g for g, v in serie[b].items() if v == "rojo"}
            ident = serie[a] == serie[b]
            rec["n"] += 1
            rec["con_rojo"] += bool(rb)
            rec["sigue"] += bool(ra & rb)
            rec["nuevo"] += bool(rb - ra)
            rec["identica"] += ident
            for g in serie[b]:
                if g in ra:
                    G[g]["rc_rojo_antes"] += 1
                    G[g]["sigue"] += g in rb
                    G[g]["sigue_identica"] += g in rb and ident
                elif serie[a].get(g) is not None:
                    G[g]["rc_verde_antes"] += 1
                    G[g]["nuevo"] += g in rb
    return G, rec, piezas, piezas_rojo


def pct(a, b):
    return 100.0 * a / b if b else 0.0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("tandas", nargs="*")
    ap.add_argument("--desde", default="", help="AAAA-MM-DD[ hh:mm]: sólo corridas desde ahí")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    rows = leer(a.tandas, a.desde)
    if not rows:
        print("sin datos (_gates.jsonl)")
        return 1
    G, rec, piezas, piezas_rojo = medir(rows)
    tandas = sorted({r["tanda"] for r in rows})
    print(f"tandas: {' '.join(tandas)} · piezas {len(piezas)} · con algún rojo {len(piezas_rojo)} ({pct(len(piezas_rojo), len(piezas)):.0f} %)")
    print(f"recontroles tras un rojo: {rec['n']} · vuelven con rojo {rec['con_rojo']} ({pct(rec['con_rojo'], rec['n']):.0f} %) · "
          f"el mismo sigue {rec['sigue']} ({pct(rec['sigue'], rec['n']):.0f} %) · rojo nuevo {rec['nuevo']} ({pct(rec['nuevo'], rec['n']):.0f} %) · "
          f"corrida idéntica a la anterior {rec['identica']}")
    filas = []
    for g, c in G.items():
        f = {"gate": g, "pasadas": c["pasadas"], "p1": c["p1"], "p1_rojo_pct": round(pct(c["p1_rojo"], c["p1"]), 1),
             "rojo_pct": round(pct(c["rojo"], c["pasadas"]), 1), "declarado_pct": round(pct(c["declarado"], c["pasadas"]), 1),
             "rc_rojo_antes": c["rc_rojo_antes"], "sigue_pct": round(pct(c["sigue"], c["rc_rojo_antes"]), 1),
             "sigue_identica": c["sigue_identica"], "rc_verde_antes": c["rc_verde_antes"],
             "nuevo_pct": round(pct(c["nuevo"], c["rc_verde_antes"]), 1), "nuevo": c["nuevo"]}
        motivos = []
        if f["p1_rojo_pct"] >= UMBRAL:
            motivos.append(f"de entrada {f['p1_rojo_pct']:.0f} %")
        if c["rc_rojo_antes"] >= 3 and f["sigue_pct"] >= UMBRAL:
            motivos.append(f"el arreglo no alcanza {f['sigue_pct']:.0f} %")
        if f["nuevo_pct"] >= UMBRAL and c["nuevo"] >= 2:
            motivos.append(f"rompe al corregir {f['nuevo_pct']:.0f} %")
        f["obligatorio"] = motivos
        filas.append(f)
    filas.sort(key=lambda f: (-len(f["obligatorio"]), -f["p1_rojo_pct"], -f["sigue_pct"]))
    print(f"\n{'gate':28} {'1.ª pas.':>8} {'rojo 1.ª':>8} {'declar.':>7} {'recontr.':>8} {'sigue':>6} {'(idént.)':>8} {'nuevo':>6}   OBLIGATORIO (≥{UMBRAL:.0f} %)")
    for f in filas:
        if not (f["p1_rojo_pct"] or f["sigue_pct"] or f["nuevo"] or f["declarado_pct"]):
            continue
        print(f"{f['gate'][:28]:28} {f['p1']:8} {f['p1_rojo_pct']:7.0f}% {f['declarado_pct']:6.0f}% {f['rc_rojo_antes']:8} {f['sigue_pct']:5.0f}% "
              f"{f['sigue_identica']:8} {f['nuevo_pct']:5.0f}%   {' · '.join(f['obligatorio'])}")
    ob = [f["gate"] for f in filas if f["obligatorio"]]
    print(f"\nOBLIGATORIO arreglar ({len(ob)}): {', '.join(ob) or 'ninguno'}")
    if a.json:
        out = EDIC / "analisis" / "_controles" / "tasa-rojos.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"tandas": tandas, "desde": a.desde, "umbral": UMBRAL, "recontrol": dict(rec),
                                   "piezas": len(piezas), "piezas_con_rojo": len(piezas_rojo), "gates": filas},
                                  ensure_ascii=False, indent=1), encoding="utf-8")
        print("→", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
