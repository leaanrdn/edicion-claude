"""limites_eval.py - mide `limites_plano` contra la verdad de R68 (analisis/verdad-referencias/R68-jjN.json): recall y precision de limites
de plano por candidato y combinado, separados en secos / graduales / parciales, a +-0,25 s y +-0,1 s.
Uso: python scripts/verificar/limites_eval.py <carpeta_cache> <carpeta_verdad> [--diag]
"""
import json
import pickle
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import limites_plano as lp  # noqa: E402

TOL_TRANS = 0.4


def verdad(path):
    """-> (limites[{t, tipo}], auditado_hasta). tipo: gradual (hay una transicion de la verdad a <= 0,4 s) > parcial (algun lado no es a
    pantalla completa) > seco."""
    v = json.loads(Path(path).read_text(encoding="utf-8"))
    T = v.get("auditado_hasta_s") or 1e9
    tr = [x["t"] for x in v.get("transiciones") or []]
    out = []
    pl = v["planos"]
    for a, b in zip(pl, pl[1:]):
        t = b["t0"]
        if t > T:
            continue
        if any(abs(t - x) <= TOL_TRANS for x in tr):
            tipo = "gradual"
        elif a["composicion"] != "full" or b["composicion"] != "full":
            tipo = "parcial"
        else:
            tipo = "seco"
        out.append({"t": t, "tipo": tipo, "de": a["composicion"], "a": b["composicion"]})
    return out, T


def senales(R):
    """Serie por cuadro de cada senal (todas en 'mayor = mas probable limite'), alineadas: el limite en el cuadro i = primer cuadro del plano nuevo."""
    n, fps = R["n"], R["fps"]
    from scipy.ndimage import median_filter
    d = R["d"]
    base = np.maximum(median_filter(d, size=int(fps * 3), mode="nearest"), 0.5)
    S = {"imp": np.maximum(d, np.r_[d[1:], 0]) / base}
    for j, k in enumerate((3, 6, 10, 16)):
        S[f"gem{k}"] = R["gem"][j]
        S[f"gemg{k}"] = R["gemg"][j]
    for k in (3, 6, 10):
        S[f"ecr{k}"] = R["ecr"][k]
    S["par"] = np.where(R["par"][:, 1] >= 0.6, R["par"][:, 0], 0)
    if "tn_s" in R:
        s = np.r_[0, R["tn_s"][:-1]]            # TransNet: prediccion entre i e i+1 -> limite en i+1
        S["tn_s"] = s
        S["tn_a"] = R["tn_a"]
    return S


def diagnostico(cache, vdir, salida=None):
    """Tabla por limite de la verdad: maximo de cada senal en +-0,25 s y el p99 / p99,9 de fondo (a mas de 0,5 s de todo limite)."""
    filas = []
    fondo = {}
    for pk in sorted(Path(cache).glob("R68-jj*.pkl")):
        R = pickle.loads(pk.read_bytes())
        ver, T = verdad(Path(vdir) / (pk.stem + ".json"))
        S = senales(R)
        fps, n = R["fps"], R["n"]
        mask = np.ones(n, bool)
        mask[int(T * fps):] = False
        for x in ver:
            mask[max(int((x["t"] - 0.5) * fps), 0):int((x["t"] + 0.5) * fps) + 1] = False
        for k, s in S.items():
            fondo.setdefault(k, []).append(s[mask])
        for x in ver:
            i0, i1 = max(int((x["t"] - 0.25) * fps), 0), min(int((x["t"] + 0.25) * fps) + 1, n)
            filas.append({"ref": pk.stem[-3:], **x, **{k: float(s[i0:i1].max()) for k, s in S.items()}})
    F = {k: np.concatenate(v) for k, v in fondo.items()}
    return filas, {k: (float(np.percentile(v, 99)), float(np.percentile(v, 99.9)), float(v.max())) for k, v in F.items()}


def emparejar(ver, cand, tol):
    """Asignacion voraz por distancia. -> (set indices de ver encontrados, set indices de cand verdaderos)"""
    pares = sorted((abs(v - c), i, j) for i, v in enumerate(ver) for j, c in enumerate(cand) if abs(v - c) <= tol)
    iv, ic = set(), set()
    for _, i, j in pares:
        if i in iv or j in ic:
            continue
        iv.add(i)
        ic.add(j)
    return iv, ic


def evaluar(fuentes, cache, vdir, tols=(0.25, 0.1)):
    """fuentes: {nombre: f(R, S) -> [t]}. -> {nombre: {tol: {total/seco/gradual/parcial: R x/y, P x/y, por_ref}}}"""
    res = {}
    for pk in sorted(Path(cache).glob("R68-jj*.pkl")):
        R = pickle.loads(pk.read_bytes())
        ver, T = verdad(Path(vdir) / (pk.stem + ".json"))
        S = senales(R)
        vt = [x["t"] for x in ver]
        for nm, f in fuentes.items():
            c = sorted(t for t in f(R, S) if t <= T)
            for tol in tols:
                iv, ic = emparejar(vt, c, tol)
                r = res.setdefault(nm, {}).setdefault(tol, {"R": {}, "P": [0, 0], "por_ref": {}, "falsos": [], "perdidos": []})
                for i, x in enumerate(ver):
                    a = r["R"].setdefault(x["tipo"], [0, 0])
                    a[1] += 1
                    a[0] += i in iv
                    if i not in iv:
                        r["perdidos"].append((pk.stem[-3:], x["t"], x["tipo"]))
                r["P"][0] += len(ic)
                r["P"][1] += len(c)
                for j, t in enumerate(c):
                    if j not in ic:
                        r["falsos"].append((pk.stem[-3:], round(t, 2)))
                pr = r["por_ref"].setdefault(pk.stem[-3:], [0, 0, 0, 0])
                pr[0] += len(iv); pr[1] += len(ver); pr[2] += len(ic); pr[3] += len(c)
    return res


def linea(nm, r):
    tot = [sum(v[0] for v in r["R"].values()), sum(v[1] for v in r["R"].values())]
    s = " ".join(f"{k[:3]} {v[0]}/{v[1]}" for k, v in sorted(r["R"].items()))
    return f"{nm:22s} R {tot[0]}/{tot[1]} ({s})  P {r['P'][0]}/{r['P'][1]}"


def _pk(nm, thr, sep=3):
    return lambda R, S: [i / R["fps"] for i in lp._picos(S[nm], thr, sep)]


def _fus(modo, quitar=()):
    def f(R, S):
        R2 = {k: v for k, v in R.items() if k not in quitar}
        return [x["t"] for x in lp.detectar(None, R=R2, modo=modo)]
    return f


FUENTES = {
    "tv (transiciones_video)": lambda R, S: list(R["tv"]["cortes"]),
    "imp>=12": _pk("imp", 12),
    "gem3>=4 (ventana gemela)": _pk("gem3", 4),
    "gem10>=3": _pk("gem10", 3, 6),
    "ecr6>=0.5 (bordes)": _pk("ecr6", 0.5, 4),
    "par>=0.3 (grilla)": _pk("par", 0.3),
    "TransNetV2 s>=0.3": _pk("tn_s", 0.3),
    "TransNetV2 s>=0.15": _pk("tn_s", 0.15),
    "FUSION confirmado": _fus("confirmado"),
    "FUSION amplio": _fus("amplio"),
    "FUSION confirmado sin TN": _fus("confirmado", ("tn_s", "tn_a")),
}


def main(a):
    cache, vdir = a[0], a[1]
    out = Path(a[2]) if len(a) > 2 else Path(cache).parent
    res = evaluar(FUENTES, cache, vdir)
    resumen = {}
    md = ["| candidato | tol | recall total | secos | graduales | parciales | precision | falsos |", "|---|---|---|---|---|---|---|---|"]
    for nm in FUENTES:
        for tol in (0.25, 0.1):
            r = res[nm][tol]
            tot = [sum(v[0] for v in r["R"].values()), sum(v[1] for v in r["R"].values())]
            g = lambda k: f"{r['R'][k][0]}/{r['R'][k][1]}"
            md.append(f"| {nm} | ±{tol} | {tot[0]}/{tot[1]} | {g('seco')} | {g('gradual')} | {g('parcial')} | {r['P'][0]}/{r['P'][1]} | {r['P'][1] - r['P'][0]} |")
            resumen.setdefault(nm, {})[str(tol)] = {"recall": tot, "por_tipo": r["R"], "precision": r["P"], "por_ref": r["por_ref"],
                                                       "perdidos": r["perdidos"], "falsos": r["falsos"]}
    (out / "_puntaje.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "_puntaje.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    # limites por referencia + tipos
    conf = {}
    for pk in sorted(Path(cache).glob("R68-jj*.pkl")):
        R = pickle.loads(pk.read_bytes())
        ver, T = verdad(Path(vdir) / (pk.stem + ".json"))
        L = lp.detectar(None, R=R, modo="amplio")
        (out / (pk.stem + ".json")).write_text(json.dumps({"ref": pk.stem, "fps": R["fps"], "n": R["n"], "auditado_hasta_s": None if T > 1e8 else T,
                                                           "segundos": {k: v for k, v in R.items() if k.startswith("t_")}, "limites": L},
                                                          ensure_ascii=False, indent=1), encoding="utf-8")
        for x in ver:
            c = min((c for c in L if c["puntos"] >= lp.PUNTOS_MIN), key=lambda c: abs(c["t"] - x["t"]), default=None)
            if c and abs(c["t"] - x["t"]) <= 0.25:
                conf[(x["tipo"], c["tipo"])] = conf.get((x["tipo"], c["tipo"]), 0) + 1
    print("tipo verdad -> tipo detectado:", {f"{k[0]}->{k[1]}": v for k, v in sorted(conf.items())})
    print("segundos por ref:", {Path(p).stem[-3:]: pickle.loads(Path(p).read_bytes()).get("t_total") for p in sorted(Path(cache).glob("R68-jj*.pkl"))})


def diagnostico_md(cache, vdir, destino):
    """Tabla por limite de la verdad (+-0,25 s) con lo que detecto la fusion y las senales, y lista de limites de MAS."""
    filas = ["| ref | t verdad | tipo verdad | de>a | detectado (offset s) | tipo det. | puntos | fuentes | imp | gem3 | gem10 | ecr6 | par | tn_s | tn_a |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    fps_ = []
    for pk in sorted(Path(cache).glob("R68-jj*.pkl")):
        R = pickle.loads(pk.read_bytes())
        ver, T = verdad(Path(vdir) / (pk.stem + ".json"))
        L = [x for x in lp.detectar(None, R=R, modo="amplio") if x["t"] <= T]
        S = lp.series(R)
        n, fps = R["n"], R["fps"]
        for x in ver:
            c = min(L, key=lambda c: abs(c["t"] - x["t"]), default=None)
            i0, i1 = max(int((x["t"] - 0.25) * fps), 0), min(int((x["t"] + 0.25) * fps) + 1, n)
            sg = {k: float(S[k][i0:i1].max()) for k in ("imp", "gem3", "gem10", "ecr6", "par", "tn_s", "tn_a")}
            if c and abs(c["t"] - x["t"]) <= 0.25:
                det = f"{c['t']} ({c['t'] - x['t']:+.2f})"
                tp, pts, fu = c["tipo"], c["puntos"], "+".join(c["fuentes"])
            else:
                det, tp, pts, fu = "**PERDIDO**", "-", "-", "-"
            filas.append(f"| {pk.stem[-3:]} | {x['t']} | {x['tipo']} | {x['de']}>{x['a']} | {det} | {tp} | {pts} | {fu} | " +
                         " | ".join(f"{sg[k]:.2f}" for k in ("imp", "gem3", "gem10", "ecr6", "par", "tn_s", "tn_a")) + " |")
    fa = ["", "## Limites de MAS (candidatos con puntos >= 2 que no estan en la verdad a +-0,25 s)", "",
          "| ref | t | tipo | puntos | fuentes | imp | gem3 | gem10 | ecr6 | par | tn_s |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for pk in sorted(Path(cache).glob("R68-jj*.pkl")):
        R = pickle.loads(pk.read_bytes())
        ver, T = verdad(Path(vdir) / (pk.stem + ".json"))
        for c in lp.detectar(None, R=R, modo="confirmado"):
            if c["t"] <= T and all(abs(c["t"] - x["t"]) > 0.25 for x in ver):
                s = c["senales"]
                fa.append(f"| {pk.stem[-3:]} | {c['t']} | {c['tipo']} | {c['puntos']} | {'+'.join(c['fuentes'])} | " +
                          " | ".join(f"{s.get(k, 0):.2f}" for k in ("imp", "gem3", "gem10", "ecr6", "par", "tn_s")) + " |")
    Path(destino).write_text("# Diagnostico de limites de plano (R68), generado por limites_eval.py --diag\n\nSenales: maximo en +-0,25 s del limite de la verdad.\n\n" +
                             "\n".join(filas + fa) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1] == "--diag":
        diagnostico_md(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        main(sys.argv[1:])
