# -*- coding: utf-8 -*-
"""zooms_alternados.py — punch-in SECO alternado 100 % ↔ f cada ≈0,7 s, en el arranque de una palabra, sólo sobre a-roll FULL
(P6a 17-11, técnica Z02 de _recursos-xception/CATALOGO-Y-PLAN.md: ref 41 «alterna 2 encuadres cada ≈0,7 s en toda la parte
hablada, 100 %↔112–120 %» · ref 23 «≈45 saltos en 30 s, coincide con el cambio de bloque del sub»).
⛔ OPT-IN, default OFF (choque D13: el seco es «experimental / a pedido»; Leandro decide tras la MUESTRA si pasa a default).

    python -P scripts/componer/zooms_alternados.py <edit/> [--f 1.12] [--cada-s 0.7] [--out <edit>/zooms.json] [--seco]
    después, como siempre:  python -P scripts/componer/zoom_tramos.py <edit/> <edit>/zooms.json --aplicar

SALIDA: tramos del esquema de `zoom_tramos.py` (docstring l.12, forma copiada de su `{"t0","t1","f","tipo":"seco"}` + "_por").
Cada tramo es el estado «f»; entre tramos queda el 100 %. Ancla = la del seco (cuello y=1300 fijo, la cabeza crece hacia arriba).
DÓNDE (sólo a-roll full; los mismos datos que ya leen zoom_tramos / huecos_broll, nada propio):
  · a-roll full = [0, fin del a-roll] (timeline.json `out_end` − `prefijo_s`: el sufijo/endcard nunca) MENOS
      - `huecos_broll.cobertura` (la que zoom_tramos rechaza: split · PIP · fondo · cutaway · insert full · placas),
      - INSERTS: compose.json `inserts` (aun chicos y el del CTA: van horneados en av_nosubs y el zoom los agrandaría),
        `inserts_detras.json`, y los de `huecos_broll.eventos` (cards · insert_oido · post_fx insert_*),
      - los ZOOMS que ya están en zooms.json (cualquier tipo; `mantener` hasta su `t_fin`),
    y se PARTE en cada corte (`cortes_aroll.cortes`: fin de toma / recorte interno) y en cada `cortes_forzados` (job.json y
    _edicion.json[adN]) → ningún tramo cruza un corte (`tramos_aroll_full` de huecos_broll arma los huecos).
  · cada segmento arranca Y termina al 100 % (saltos en cantidad PAR: los dos bordes de cada tramo caen en el arranque de una
    palabra, nunca en un corte — el cuadro de un recorte no cae en la grilla, t·30 = 320,1, y quedaría 1 cuadro intruso).
    Saltos en el ARRANQUE de una palabra (timeline.json `words`, a la grilla de cuadros), elegidos por programación dinámica:
    cada plano lo más cerca posible de `cada_s` (coste ((d − cada_s)/0,2)²), ninguno < max(0,3; cada_s − 0,2) s (gate
    micro_plano), con bono (= correrse 0,1 s) para un borde de BLOQUE del sub (tras «,» «.» «?» «:», pausa ≥ 0,12 s o cambio
    de toma: donde subs.py siempre abre cartel). Segmento < 3 × ese mínimo → queda al 100 %.
FUSIÓN: los zooms que ya estaban NO se tocan (se esquivan y se AVISA); los que generó ESTE script (`_por` «zooms_alternados…»)
se regeneran → re-correr con otros parámetros reemplaza los suyos y es idempotente.
f: 1,0 < f ≤ 1,2 (el rango del seco de zoom_tramos; nunca < 1,0 = gate `aroll_escala`). cada_s: 0,4-4,0.
Pedido propuesto para el cableado (coordinador): `_edicion.json[adN].zoom_alternado: {"f": 1.12, "cada_s": 0.7}`.
Test: scripts/verificar/test_zooms_alternados.py. Exit: 0 ok · 1 sin tramos posibles · 2 entrada inválida.
"""
import argparse
import contextlib
import io
import json
import math
import statistics
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
for _d in (AQUI.parent / "verificar", AQUI.parent / "comun"):
    if str(_d) not in sys.path:
        sys.path.insert(0, str(_d))
import cortes_aroll as CA  # noqa: E402
import huecos_broll as HB  # noqa: E402

POR = "zooms_alternados"
TOL = 0.2              # s: ± alrededor de cada_s (ref 41: ≈0,7 s)
PLANO_MIN = 0.3        # s: gate micro_plano
PAUSA_BLOQUE = 0.12    # s: una pausa así ya es borde de bloque del sub
BONO_BLOQUE = 0.25     # salto en borde de bloque: vale correrse 0,1 s del ritmo ((0,1/TOL)² = 0,25)
INS = ("insert", "card", "post_fx insert_")      # etiquetas de huecos_broll.eventos que son inserts (pares «X» / «X fin»)
ENTREGABLE = ("insert oído", "post_fx")          # ésas están en tiempo del entregable (se les resta el prefijo)
EPS = 1e-6


def lee(p, default):
    p = Path(p)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def ventanas_insert(E, pre):
    """[(t0, t1, qué)] de todo insert de la pieza, en tiempo del a-roll."""
    out = [(float(i["t0"]), float(i["t1"]), "insert compose") for i in lee(E / "compose.json", {}).get("inserts") or []]
    out += [(float(i["t0"]), float(i["t1"]), "insert detrás") for i in lee(E / "inserts_detras.json", {}).get("inserts") or []]
    with contextlib.redirect_stdout(io.StringIO()):          # sus avisos (presets sin resolver) no son de acá
        ev, _anim = HB.eventos(E)
    abiertos = {}
    for t, q in ev:
        base = q[:-4] if q.endswith(" fin") else None
        if base is not None and base in abiertos:
            t0 = abiertos.pop(base)
            d = pre if base.startswith(ENTREGABLE) else 0.0
            out.append((t0 - d, float(t) - d, base))
        elif base is None and q.startswith(INS):
            abiertos[q] = float(t)
    return out


def cortes_forzados(E):
    cf = [float(x) for x in lee(E / "job.json", {}).get("cortes_forzados") or []]
    ed = lee(E.parent.parent / "_edicion.json", {}).get(E.parent.name) or {}
    return sorted(set(cf + [float(x) for x in ed.get("cortes_forzados") or []]))


def candidatos(words, fps):
    """[(t, bloque)] = arranque de cada palabra (desde la 2.ª) a la grilla de cuadros; bloque = ahí el sub abre cartel nuevo."""
    out = {}
    for a, b in zip(words, words[1:]):
        t = round(round(float(b["s"]) * fps) / fps, 4)
        bloque = (str(a.get("text", "")).strip().rstrip('"”\'').endswith((",", ";", ".", "?", "!", ":", "…"))
                  or float(b["s"]) - float(a["e"]) >= PAUSA_BLOQUE or a.get("take") != b.get("take"))
        out[t] = out.get(t, False) or bloque
    return sorted(out.items())


def coste(d, cada, lo, alto=math.inf):
    """Un plano (estado 100 % o f) de `d` s: prohibido < lo (micro_plano) o > alto; si no, ((d − cada)/TOL)²."""
    return math.inf if d < lo - EPS or d > alto + EPS else ((d - cada) / TOL) ** 2


def saltos(a, b, cands, cada, lo, alto):
    """Saltos del segmento [a, b] (arranca Y termina al 100 % → cantidad PAR), elegidos entre los arranques de palabra `cands`:
    el camino de menor Σ coste(plano) − BONO por salto en borde de bloque (programación dinámica; ~200 candidatos máx.).
    Salto a salto: SIEMPRE en [lo, alto] (alto = cada + TOL a la grilla); los planos del borde (100 % contra el corte o el
    b-roll) sólo ≥ lo: ahí el cambio ya lo da el corte."""
    c = [x for x in cands if a + lo - EPS <= x[0] <= b - lo + EPS]
    bono = [BONO_BLOQUE if bl else 0.0 for _, bl in c]
    best = [[(math.inf, None), (math.inf, None)] for _ in c]     # best[j][p]: salto en c[j] con p = paridad de saltos hechos
    for j, (t, _) in enumerate(c):
        best[j][1] = (coste(t - a, cada, lo) - bono[j], None)
        for i in range(j):
            k = coste(t - c[i][0], cada, lo, alto)
            if k == math.inf:
                continue
            for p in (0, 1):
                v = best[i][p][0] + k - bono[j]
                if v < best[j][1 - p][0]:
                    best[j][1 - p] = (v, (i, p))
    fin = (coste(max(b - a, lo), cada, lo), None)                  # sin saltos (segmento corto)
    for j, (t, _) in enumerate(c):
        v = best[j][0][0] + coste(b - t, cada, lo)
        if v < fin[0]:
            fin = (v, (j, 0))
    res, nodo = [], fin[1]
    while nodo is not None:
        res.append(c[nodo[0]][0])
        nodo = best[nodo[0]][nodo[1]][1]
    return res[::-1]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("edit")
    ap.add_argument("--f", type=float, default=1.12, help="escala del punch-in (1,0 < f ≤ 1,2; default 1,12)")
    ap.add_argument("--cada-s", type=float, default=0.7, help="segundos entre saltos (± 0,2; default 0,7)")
    ap.add_argument("--out", help="default: <edit>/zooms.json (se FUSIONA con lo que ya tenga)")
    ap.add_argument("--seco", action="store_true", help="sólo informa; no escribe nada")
    a = ap.parse_args()
    E = Path(a.edit)
    if E.name != "edit" and (E / "edit").exists():
        E = E / "edit"
    if not 1.0 < a.f <= 1.2:
        sys.exit(f"!! --f {a.f}: el seco va en 1,0 < f ≤ 1,2 (zoom_tramos); nunca < 1,0 (gate aroll_escala)")
    if not 0.4 <= a.cada_s <= 4.0:
        sys.exit(f"!! --cada-s {a.cada_s} fuera de 0,4-4,0 s")
    tl = lee(E / "timeline.json", None)
    if not tl or not tl.get("words"):
        print(f"!! {E}: sin timeline.json con `words` (hace falta el build)")
        sys.exit(2)
    if (E / "_letterbox.json").exists():
        print("!! pieza LETTERBOX: su zoom va adentro de la ventana (letterbox.py --zoom), no con zoom_tramos")
        sys.exit(2)
    OUT = Path(a.out) if a.out else E / "zooms.json"
    fps = CA.fps_de(E)
    pre = float(tl.get("prefijo_s") or 0.0)
    fin = float(tl.get("out_end") or 0.0) - pre
    lo = max(PLANO_MIN, a.cada_s - TOL)
    alto = a.cada_s + TOL + 0.5 / fps          # salto a salto nunca > cada + 0,2 (a la grilla de cuadros)

    Z0 = lee(E / "zooms.json", [])
    Z0 = Z0 if isinstance(Z0, list) else (Z0.get("zooms") or [])
    propios = [z for z in Z0 if str(z.get("_por", "")).startswith(POR)]
    ajenos = [z for z in Z0 if not str(z.get("_por", "")).startswith(POR)]
    if ajenos:
        print(f"   ⚠ ya hay {len(ajenos)} zoom(s) en zooms.json: se FUSIONA sin pisarlos (los alternados los esquivan): "
              + " · ".join(f"{z['t0']}-{z.get('t_fin', z['t1']) if z.get('mantener') else z['t1']} {z.get('tipo', 'progresivo')}"
                           for z in ajenos))
    if propios:
        print(f"   (reemplazo {len(propios)} tramo(s) alternados de una corrida anterior)")

    cub = HB.cobertura(E)
    ins = ventanas_insert(E, pre)
    zv = [(float(z["t0"]), float(z.get("t_fin", fin)) if z.get("mantener") else float(z["t1"]), f"zoom {z.get('tipo', '')}")
          for z in ajenos]
    full = HB.tramos_aroll_full(cub + ins + zv, fin)
    corte = sorted({round(c["t"], 6) for c in CA.cortes(E)} | set(cortes_forzados(E)))
    segs = []
    for s0, s1 in full:
        lim = [s0] + [c for c in corte if s0 + EPS < c < s1 - EPS] + [s1]
        segs += [(x, y) for x, y in zip(lim, lim[1:]) if y - x > EPS]
    cands = candidatos(tl["words"], fps)

    nuevos, todos = [], []
    por = f"{POR} f={a.f:g} cada_s={a.cada_s:g}"
    for s0, s1 in segs:
        js = saltos(s0, s1, cands, a.cada_s, lo, alto)
        js = js[:len(js) // 2 * 2]      # cantidad PAR: el segmento también TERMINA al 100 % (el cuadro de un recorte no cae en la
        todos.append(js)                # grilla —t·30 = 320,1— y un tramo que terminara ahí dejaría 1 cuadro intruso de un lado)
        nuevos += [{"t0": t0, "t1": t1, "f": a.f, "tipo": "seco", "_por": por} for t0, t1 in zip(js[0::2], js[1::2])]
    if not nuevos:
        print(f"!! ningún tramo de a-roll full alcanza 2 × {lo:.2f} s entre cortes / b-roll / inserts: no hay dónde alternar")
        sys.exit(1)
    Z = sorted(ajenos + nuevos, key=lambda z: z["t0"])
    for x, y in zip(Z, Z[1:]):                                       # control: nada se pisa (zoom_tramos lo exigiría igual)
        fx = float(x.get("t_fin", fin)) if x.get("mantener") else x["t1"]
        if y["t0"] < fx - EPS:
            sys.exit(f"!! se pisan {x['t0']}-{fx} / {y['t0']}-{y['t1']} (bug: avisar)")

    difs = [y - x for js in todos for x, y in zip(js, js[1:])]
    n_s = sum(len(js) for js in todos)
    a_full = sum(y - x for x, y in full)
    print(f"== zooms alternados · {E.parent.name} · a-roll {fin:.2f} s (full {a_full:.1f} s en {len(segs)} segmento(s) entre cortes) · "
          f"f {a.f:g} · cada {a.cada_s:g} ± {TOL:g} s")
    print(f"   {n_s} salto(s) → {len(nuevos)} tramo(s) seco · salto a salto mediana {statistics.median(difs) if difs else 0:.2f} s "
          f"(mín {min(difs) if difs else 0:.2f} · máx {max(difs) if difs else 0:.2f}) · "
          f"{sum(t['t1'] - t['t0'] for t in nuevos):.1f} s en f · b-roll/inserts/zooms esquivados: {len(cub)}/{len(ins)}/{len(zv)}")
    if len(Z) > 25:
        print(f"   ~ {len(Z)} tramos: zoom_tramos arma una rama de recorte por tramo (render más lento que un zoom suelto)")
    if a.seco:
        for z in nuevos:
            print(f"   {z['t0']:7.3f}-{z['t1']:7.3f}")
        return
    txt = json.dumps(Z, ensure_ascii=False, indent=1) + "\n"
    nl = "\r\n" if OUT.exists() and b"\r\n" in OUT.read_bytes() else ("\n" if OUT.exists() else None)
    with open(OUT, "w", encoding="utf-8", newline=nl) as fh:          # conserva el fin de línea que tenía (nuevo: el de write_text)
        fh.write(txt)
    print(f"   → {OUT}  (aplicar: zoom_tramos.py {E} {OUT} --aplicar; después borrar _cabeza_cuello.json/_rasgos_cara.json)")


if __name__ == "__main__":
    main()
