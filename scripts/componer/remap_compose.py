"""remap_compose.py — re-ubica los tiempos de compose.json cuando el BUILD cambió el largo de los takes.

Los inserts/PIPs/carteles de `marco_pip.py` están en tiempo de SALIDA. Si se re-corre `build.py` y
algún take cambia de largo (p. ej. el fix de «cola muda» del 2026-09-23), todo lo posterior queda
corrido. Esto los lleva al timeline nuevo por interpolación sobre puntos de anclaje: los bordes de
take (out0/out1, que es donde caen casi todos los cortes) y el inicio de cada palabra.

    cp edit/timeline.json edit/_compose/timeline_prev.json      # ANTES del build
    ... build ...
    python scripts/componer/remap_compose.py <carpeta edit/>

Reescribe `<edit>/compose.json` (deja la versión anterior en `_compose/compose_prev_remap.json`).
Un PIP de la persona que habla (`src` = video_concat) re-sincroniza `src_t0 = t0`.
"""
import json, shutil, sys
from pathlib import Path
import numpy as np

EDIT = Path(sys.argv[1]).resolve()
A = json.load(open(EDIT / "_compose" / "timeline_prev.json", encoding="utf-8"))
B = json.load(open(EDIT / "timeline.json", encoding="utf-8"))
if len(A["takes"]) != len(B["takes"]):
    sys.exit("!! cambió la CANTIDAD de takes: no se puede re-ubicar solo, hay que revisar compose.json a mano")
pts = [(0.0, 0.0), (A["out_end"], B["out_end"])]
for ta, tb in zip(A["takes"], B["takes"]):
    pts += [(ta["out0"], tb["out0"]), (ta["out1"], tb["out1"])]
por_take = lambda tl: {k["i"]: [w for w in tl["words"] if w["take"] == k["i"]] for k in tl["takes"]}
wa, wb = por_take(A), por_take(B)
for i in wa:
    if len(wa[i]) == len(wb[i]):
        pts += [(x["s"], y["s"]) for x, y in zip(wa[i], wb[i])]
pts = sorted(set(pts)); xa = np.array([p[0] for p in pts]); xb = np.array([p[1] for p in pts])
f = lambda t: round(float(np.interp(t, xa, xb)), 3)

C = json.load(open(EDIT / "compose.json", encoding="utf-8"))
shutil.copy(EDIT / "compose.json", EDIT / "_compose" / "compose_prev_remap.json")
n = 0
for sec in ("inserts", "pips", "carteles", "voz_reemplazo"):
    for it in C.get(sec, []):
        a, b = it["t0"], it["t1"]; it["t0"], it["t1"] = f(a), f(b); n += 1
        if sec == "pips" and Path(it["src"]).name == "video_concat.mp4":
            it["src_t0"] = it["t0"]
        if abs(it["t0"] - a) > 0.001 or abs(it["t1"] - b) > 0.001:
            print(f"  {sec:8s} {a:7.3f}-{b:7.3f} -> {it['t0']:7.3f}-{it['t1']:7.3f}")
json.dump(C, open(EDIT / "compose.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"OK: {n} tramos re-ubicados · largo {A['out_end']:.3f} -> {B['out_end']:.3f}")
