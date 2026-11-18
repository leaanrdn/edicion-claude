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

PASOS (18-11, HERRAMIENTA B «sin rojo»): `_gates.jsonl` es ciego a qa_build/qa_subs/cartel/cierre (sólo lo escriben las
etapas). La 2.ª tabla lee `<T>/_logs/_tiempos_pasos.jsonl` (un renglón por paso de editar.py, con rc y segundos) y, para
saber QUÉ control dio el rojo, los logs de `<T>/_logs/*.log` (`$ [ts rc= dur=] cmd` + salida, los escribe editar.correr):
 · cada paso fallido (rc ≠ 0) se clasifica contra la corrida ANTERIOR del mismo pieza×paso:
     «1.ª pasada» (no hubo antes) · «tras verde» (antes salió verde: la corrección rompió algo) ·
     «re-corrida igual» (antes rojo con el MISMO rojo y sin ningún paso que renderiza en el medio, o `firma` de entradas
     igual cuando editar.py la escribe: entradas iguales o un cambio que el gate no lee) · «sigue rojo» (lo demás).
 · «vueltas idénticas»: en qa_build, los rebuild ×2 de editar.py que dieron el MISMO rojo (build determinista).
 · ESTADO por control: `analisis/_controles/arreglos_gates.json` (gate · patrón del rojo · fecha · test) → «arreglado
   <fecha>» si el rojo es anterior al arreglo y su texto calza el patrón; si no, «abierto». «Quedaría abierto» = lo que
   no tiene arreglo y no es re-corrida/vuelta (editar.py ya no las repite).
"""
import argparse
import collections as C
import datetime as DT
import json
import os
import re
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


# ─────────────────────────────────────────────────────────────────── PASOS (18-11): _tiempos_pasos.jsonl + logs
PASOS_RENDER = {"job", "anclar", "build", "subs", "cartel", "fx"}      # = editar.PASOS_QUE_RENDERIZAN + job/anclar
NO_PASO = ("diagnostico_rojo", "test_cortes")
ARREGLOS = EDIC / "analisis" / "_controles" / "arreglos_gates.json"
_HDR = re.compile(r"^\$ \[(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) rc=(-?\d+) dur=([\d.]+)\] (.*)$", re.M)
_ROJO_TABLA = re.compile(r"^\s*!!\s+(\S+)\s+ROJO\b", re.M)


def _t(s):
    return DT.datetime.strptime(str(s)[:19], "%Y-%m-%d %H:%M:%S")


def corridas_log(logs):
    """[{ts, rc, dur, script, args, cuerpo}] de cada `$ [ts rc= dur=] cmd` que editar.correr escribe en <T>/_logs/*.log."""
    out = []
    for f in sorted(Path(logs).glob("*.log")):
        txt = f.read_text(encoding="utf-8", errors="replace")
        ms = list(_HDR.finditer(txt))
        for i, m in enumerate(ms):
            fin = ms[i + 1].start() if i + 1 < len(ms) else len(txt)
            out.append({"ts": _t(m.group(1)), "rc": int(m.group(2)), "dur": float(m.group(3)), "script": f.stem,
                        "args": m.group(4), "cuerpo": txt[m.end():fin]})
    return out


def _de_pieza(args, pieza):
    return re.search(rf"(^|[\s\\/\"]){re.escape(pieza)}(?=$|[\s\\/\"])", args) is not None


def rojos_de_corrida(r):
    """{gate: texto del rojo} de UNA corrida de log. Etapa/cierre: los controles en ROJO de su tabla (+ el detalle de
    «ROJO de verdad»); cualquier otro script con rc ≠ 0: el script es el gate y su texto, los renglones «!!»/ROJO."""
    c = r["cuerpo"]
    if r["script"] in ("etapa_pieza", "cierre_pieza"):
        res = {}
        for lab in _ROJO_TABLA.findall(c):
            m = re.search(rf"^\s*▶ {re.escape(lab)}\s*\n((?:\s{{4,}}\S.*\n?)+)", c, re.M)
            res[lab] = " | ".join(x.strip() for x in (m.group(1).splitlines() if m else []))
        if not res and r["rc"] != 0:
            res[r["script"]] = " | ".join(l.strip() for l in c.strip().splitlines()[-3:])
        return res
    if r["rc"] == 0:
        return {}
    ls = [l.strip() for l in c.splitlines() if l.strip()]
    sel = [l for l in ls if l.startswith("!!") or "ROJO" in l or "error:" in l or "Error" in l]
    return {r["script"]: " | ".join((sel or ls[-3:])[:6])}


def leer_pasos(tandas, desde):
    """{tanda: (filas de _tiempos_pasos, corridas de log)} — sin las tandas `_*`."""
    res = {}
    for f in sorted(DL.glob("*/_logs/_tiempos_pasos.jsonl")):
        t = f.parts[-3]
        if t.startswith("_") or (tandas and not any(t == x or t.startswith(x + "-") for x in tandas)):
            continue
        filas = []
        for ln in f.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                d = json.loads(ln)
            except Exception:
                continue
            if d.get("pieza") in ("-", "", None) or str(d.get("paso", "")).startswith(NO_PASO):
                continue
            if desde and str(d.get("ini", "")) < desde:
                continue
            filas.append(d)
        if filas:
            res[t] = (filas, corridas_log(f.parent))
    return res


def clasificar_pasos(filas, corridas):
    """Cada paso fallido → {pieza, paso, ini, seg, rojos {gate: texto}, clase, vueltas}. Ver docstring § PASOS."""
    filas = sorted(filas, key=lambda d: (d["ini"], d["fin"]))
    out, ult = [], {}
    for d in filas:
        p, paso, rc = d["pieza"], d["paso"], d.get("rc", 0)
        t0, t1 = _t(d["ini"]) - DT.timedelta(seconds=1), _t(d["fin"]) + DT.timedelta(seconds=1)
        mias = [r for r in corridas if t0 <= r["ts"] <= t1 and _de_pieza(r["args"], p)]
        if paso.startswith("etapa_"):
            et = paso.split("_", 1)[1]
            mias = [r for r in mias if r["script"] == "etapa_pieza" and r["args"].rstrip().endswith(" " + et)]
        elif paso == "cierre":
            mias = [r for r in mias if r["script"] == "cierre_pieza"]
        else:
            mias = [r for r in mias if r["script"] not in ("etapa_pieza", "cierre_pieza")]
        primera, vueltas, vistos = {}, [], {}
        for r in sorted(mias, key=lambda r: r["ts"]):
            rj = rojos_de_corrida(r)
            if r["script"] in vistos:                     # 2.ª/3.ª corrida del mismo script en el paso = vuelta (rebuild ×2)
                vueltas.append({"script": r["script"], "dur": r["dur"], "igual": rj == vistos[r["script"]]})
                continue
            vistos[r["script"]] = rj
            primera.update(rj)
        prev = ult.get((p, paso))
        ult[(p, paso)] = {"rc": rc, "fin": d["fin"], "rojos": primera, "firma": d.get("firma")}
        if rc == 0 or d.get("repetido"):
            if d.get("repetido"):                         # editar.py ya no lo corrió: imprimió el rojo anterior
                out.append({"pieza": p, "paso": paso, "ini": d["ini"], "seg": d.get("seg", 0), "rojos": primera,
                            "clase": "no re-corrida (editar.py)", "vueltas": []})
            continue
        if prev is None:
            clase = "1.ª pasada"
        elif prev["rc"] == 0:
            clase = "tras verde"
        else:
            render = any(f["pieza"] == p and f["paso"] in PASOS_RENDER and prev["fin"] <= f["ini"] <= d["ini"]
                         for f in filas)
            if d.get("firma") and prev.get("firma"):
                igual = d["firma"] == prev["firma"]
            else:
                igual = not render and primera == prev["rojos"]
            clase = "re-corrida igual" if igual else "sigue rojo"
        out.append({"pieza": p, "paso": paso, "ini": d["ini"], "seg": d.get("seg", 0), "rojos": primera or {paso: ""},
                    "clase": clase, "vueltas": vueltas})
    return out


def leer_arreglos():
    try:
        return json.loads(ARREGLOS.read_text(encoding="utf-8")).get("arreglos") or []
    except Exception:  # noqa: BLE001
        return []


def estado_rojo(gate, texto, ini, arreglos):
    """«arreglado <fecha>» si un arreglo registrado cubre este rojo (mismo gate, patrón calza) y el rojo es ANTERIOR;
    «ROJO tras el arreglo <fecha>» si es posterior; «abierto» si ninguno lo cubre."""
    for a in arreglos:
        if a.get("gate") != gate:
            continue
        if a.get("patron") and not re.search(a["patron"], texto or "", re.I):
            continue
        tipo = a.get("tipo", "arreglo")
        if tipo != "arreglo":                             # real (el gate acertó: material) · entorno · sin repro
            return {"real": "real (material)", "entorno": "entorno"}.get(tipo, tipo), a
        return (f"arreglado {a['fecha'][:10]}" if str(ini) < a["fecha"] else f"ROJO tras el arreglo {a['fecha'][:10]}"), a
    return "abierto", None


def reporte_pasos(datos, as_json=False):
    arreglos = leer_arreglos()
    todos, vueltas = [], []
    for t, (filas, corr) in datos.items():
        for f in clasificar_pasos(filas, corr):
            f["tanda"] = t
            todos.append(f)
            vueltas += f["vueltas"]
    if not todos:
        print("\n(sin pasos fallidos en _tiempos_pasos.jsonl)")
        return {}
    reales = [f for f in todos if f["clase"] != "no re-corrida (editar.py)"]
    seg = sum(f["seg"] for f in reales)
    print(f"\n── PASOS de editar.py (_tiempos_pasos.jsonl + logs) · {len(reales)} comandos fallidos · {seg / 60:.0f} min")
    vi = [v for v in vueltas if v["igual"]]
    if vueltas:
        vb = [v for v in vi if v["script"] == "build"]
        print(f"   vueltas de rebuild (--vueltas de editar.py) dentro de qa_build: {len(vueltas)} corridas repetidas · {len(vi)} "
              f"con la MISMA salida: {len(vb)} build ({sum(v['dur'] for v in vb) / 60:.1f} min) + {len(vi) - len(vb)} controles "
              f"({sum(v['dur'] for v in vi if v['script'] != 'build') / 60:.1f} min)")
    clases = ["1.ª pasada", "sigue rojo", "re-corrida igual", "tras verde", "no re-corrida (editar.py)"]
    P = C.defaultdict(C.Counter)
    for f in todos:
        P[f["paso"]][f["clase"]] += 1
        P[f["paso"]]["seg"] += f["seg"]
    print(f"\n{'paso':14} {'fallas':>6} {'min':>5}  " + "  ".join(f"{c[:12]:>12}" for c in clases))
    for paso, c in sorted(P.items(), key=lambda kv: -sum(kv[1][x] for x in clases[:4])):
        n = sum(c[x] for x in clases[:4])
        print(f"{paso:14} {n:6} {c['seg'] / 60:5.1f}  " + "  ".join(f"{c[x]:12}" for x in clases))
    G = C.defaultdict(lambda: {"n": 0, "seg": 0.0, "clases": C.Counter(), "estado": C.Counter(), "pasos": C.Counter(),
                               "ejemplo": "", "arreglo": {}})
    abiertos, reales_f = 0, set()
    for f in reales:
        k = len(f["rojos"]) or 1
        quedaria = False
        for g, txt in f["rojos"].items():
            e, a = estado_rojo(g, txt, f["ini"], arreglos)
            G[g]["n"] += 1
            G[g]["seg"] += f["seg"] / k
            G[g]["clases"][f["clase"]] += 1
            G[g]["estado"][e] += 1
            G[g]["pasos"][f["paso"]] += 1
            G[g]["ejemplo"] = G[g]["ejemplo"] or f"{f['tanda']} {f['pieza']}: {txt[:110]}"
            if a:
                G[g]["arreglo"][e] = f"{a.get('que', '')} ({a.get('test', '')})"
            if e in ("real (material)", "entorno"):
                reales_f.add(id(f))
            elif not e.startswith("arreglado") and f["clase"] not in ("re-corrida igual",):
                quedaria = True
        abiertos += quedaria
    print(f"\n{'gate (control en rojo)':28} {'fallas':>6} {'min':>5}  {'1.ª':>4} {'sigue':>5} {'igual':>5} {'t.verde':>7}   estado")
    for g, c in sorted(G.items(), key=lambda kv: -kv[1]["n"]):
        cl = c["clases"]
        est = " · ".join(f"{k} ×{v}" for k, v in c["estado"].most_common())
        print(f"{g[:28]:28} {c['n']:6} {c['seg'] / 60:5.1f}  {cl['1.ª pasada']:4} {cl['sigue rojo']:5} "
              f"{cl['re-corrida igual']:5} {cl['tras verde']:7}   {est}")
    print(f"\nQUEDARÍA ABIERTO: {abiertos} de {len(reales)} comandos fallidos (rojo de HERRAMIENTA sin arreglo registrado, que "
          f"no es re-corrida igual) + {len(reales_f)} con rojo del MATERIAL/entorno (el gate acierta). Las vueltas idénticas no "
          f"se repiten. Arreglos: {ARREGLOS.relative_to(EDIC)}")
    return {"fallidos": len(reales), "min": round(seg / 60, 1), "vueltas": len(vueltas), "vueltas_iguales": len(vi),
            "quedaria_abierto": abiertos, "material_o_entorno": len(reales_f),
            "pasos": {k: dict(v) for k, v in P.items()},
            "gates": {g: {"n": c["n"], "min": round(c["seg"] / 60, 1), "clases": dict(c["clases"]),
                          "estado": dict(c["estado"]), "pasos": dict(c["pasos"]), "ejemplo": c["ejemplo"],
                          "arreglo": c["arreglo"]} for g, c in G.items()}}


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
    pasos = reporte_pasos(leer_pasos(a.tandas, a.desde))
    if a.json:
        out = EDIC / "analisis" / "_controles" / "tasa-rojos.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"tandas": tandas, "desde": a.desde, "umbral": UMBRAL, "recontrol": dict(rec),
                                   "piezas": len(piezas), "piezas_con_rojo": len(piezas_rojo), "gates": filas,
                                   "pasos": pasos},
                                  ensure_ascii=False, indent=1, default=str), encoding="utf-8")
        print("→", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
