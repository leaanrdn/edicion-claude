# -*- coding: utf-8 -*-
"""remap_cuadros.py — lleva los tiempos de TODAS las capas de una pieza FOUNDER al timeline nuevo, con el mapa de
cuadros que imprime `matte_remap.py` (rangos viejo→nuevo por píxeles). Igual que `remap_tiempos.py` pero para el
split.json MODERNO (`costura_y` + `planos[]`; remap_tiempos espera `S["split"]` y revienta con KeyError) y además
mueve `job.ocultar_sub` / `_edicion.json` (cortes_forzados, mv_zonas, `--desde/--hasta` de cada cartel).

    python scripts/componer/remap_cuadros.py <proyecto> <adN> "0-544:0,558-873:545,..." [--aplicar] [--fin-nuevo S]

Mapa = `i0-i1:j0` (cuadros viejos i0..i1 pasan a j0..; lo que cae en un hueco colapsa al cuadro anterior).
Sin --aplicar sólo imprime antes→después. Con --aplicar guarda `*.pre_remap5` al lado (una vez) y reescribe:
  compose.json (inserts/pips t0,t1; pips con matte: src_t0 = t0) · split.json (planos) · split_modos.json ·
  job.json (cortes_forzados, mv_zonas, ocultar_sub) · <proy>/_edicion.json[adN] (cortes_forzados, mv_zonas, cartel).
Lo que sale del tiempo nuevo (>= fin viejo) se lleva a --fin-nuevo.
"""
import json
import re
import shutil
import sys
from pathlib import Path

FPS = 30.0
sys.stdout.reconfigure(encoding="utf-8")


def parse(s):
    rs = []
    for p in s.split(","):
        a, j0 = p.split(":")
        i0, i1 = a.split("-")
        rs.append((int(i0), int(i1), int(j0)))
    return rs


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    proy, ad, mapa = Path(a[0]), a[1], a[2]
    aplicar = "--aplicar" in sys.argv
    fin_nuevo = None
    if "--fin-nuevo" in sys.argv:
        fin_nuevo = float(sys.argv[sys.argv.index("--fin-nuevo") + 1])
    RS = parse(mapa)
    fin_viejo_cuadro = max(r[1] for r in RS)

    def f(t):
        i = round(float(t) * FPS)
        if i >= fin_viejo_cuadro and fin_nuevo is not None:
            return round(fin_nuevo, 3)
        last = None
        for i0, i1, j0 in RS:
            if i0 <= i <= i1 + 1:
                if j0 == i0:                      # tramo sin corrimiento: el tiempo queda EXACTO (sin re-redondear a cuadro)
                    return round(float(t), 3)
                return round((j0 + (i - i0)) / FPS, 3)
            if i > i1 + 1:
                last = j0 + (i1 + 1 - i0)
        if last is not None:
            return round(last / FPS, 3)
        return round(float(t), 3)

    edit = proy / ad / "edit"

    def jl(p):
        return json.loads(p.read_text(encoding="utf-8"))

    def js(p, o, ind=1):
        if not (p.parent / (p.name + ".pre_remap5")).exists():
            shutil.copy(p, p.parent / (p.name + ".pre_remap5"))
        p.write_text(json.dumps(o, ensure_ascii=False, indent=ind), encoding="utf-8")

    cambios = {}
    log = []

    def par(it, etq, k0="t0", k1="t1"):
        n0, n1 = f(it[k0]), f(it[k1])
        log.append(f"{etq} {it[k0]:.3f}-{it[k1]:.3f} → {n0:.3f}-{n1:.3f}")
        it[k0], it[k1] = n0, n1
        return it

    p = edit / "compose.json"
    if p.exists():
        C = jl(p)
        for sec in ("inserts", "pips"):
            for k, it in enumerate(C.get(sec, [])):
                par(it, f"compose.{sec}[{k}]")
                if sec == "pips" and Path(it["src"]).name.startswith("video_concat"):
                    it["src_t0"] = it["t0"]
        cambios[p] = (C, 2)
    p = edit / "split.json"
    if p.exists():
        S = jl(p)
        for k, it in enumerate(S.get("planos", [])):
            par(it, f"split.planos[{k}]")
        cambios[p] = (S, 1)
    p = edit / "split_modos.json"
    if p.exists():
        M = jl(p)
        for k, it in enumerate(M):
            par(it, f"split_modos[{k}]")
        cambios[p] = (M, 1)
    p = edit / "job.json"
    J = jl(p)
    J["cortes_forzados"] = [f(t) for t in J.get("cortes_forzados", [])]
    J["mv_zonas"] = [[f(z[0]), f(z[1])] + z[2:] for z in J.get("mv_zonas", [])]
    J["ocultar_sub"] = [[f(z[0]), f(z[1])] for z in J.get("ocultar_sub", [])]
    log.append(f"job.ocultar_sub → {J['ocultar_sub']}")
    cambios[p] = (J, 1)
    p = proy / "_edicion.json"
    if p.exists():
        E = jl(p)
        e = E[ad]
        if "cortes_forzados" in e:
            e["cortes_forzados"] = [f(t) for t in e["cortes_forzados"]]
        if "mv_zonas" in e:
            e["mv_zonas"] = [[f(z[0]), f(z[1])] + z[2:] for z in e["mv_zonas"]]
        for c in e.get("cartel", []):
            o = c["opts"]
            for flag in ("--desde", "--hasta"):
                o = re.sub(flag + r"\s+([\d.]+)", lambda m, fl=flag: f"{fl} {f(m.group(1)):g}", o)
            log.append(f"cartel {c['texto']!r}: {c['opts'][-120:]} → {o[-120:]}")
            c["opts"] = o
        cambios[p] = (E, 2)

    print("\n".join(log))
    if aplicar:
        for pth, (obj, ind) in cambios.items():
            js(pth, obj, ind)
        print("APLICADO (respaldos *.pre_remap5)")
    else:
        print("(sin --aplicar: nada se escribió)")


if __name__ == "__main__":
    main()
