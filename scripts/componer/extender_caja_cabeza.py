"""extender_caja_cabeza.py — baja el borde de abajo de la caja cabeza+cuello (`edit/_cabeza_cuello.json`, la que mide
`ugc_dinamico.py`) en un tramo, para que el planificador de texto NO use «abajo del cuello» donde ahí pasa la acción
(demostración con vaso/pipeta/manos en el tercio de abajo: FOUNDER-R3-GOTAS ad1, 02-10). Sin esa banda libre, el texto
(base GDR 1, carteles y subtítulo) cae ARRIBA de la cabeza.

    python scripts/componer/extender_caja_cabeza.py <edit/> <t0> <t1> [--y1 1920]

Guarda `_cabeza_cuello.json` → `_cabeza_cuello_medida.json` (una vez). Re-correr `ugc_dinamico --cabeza` re-mide y lo pierde.
"""
import json, sys, shutil
from pathlib import Path

E = Path(sys.argv[1]); t0, t1 = float(sys.argv[2]), float(sys.argv[3])
y1 = int(sys.argv[sys.argv.index("--y1") + 1]) if "--y1" in sys.argv else 1920   # 22-10 (T1): borde de abajo y=1920 (antes 1460 = zona segura)
f =E / "_cabeza_cuello.json"; bk = E / "_cabeza_cuello_medida.json"
if not bk.exists(): shutil.copy2(f, bk)
d = json.loads(f.read_text(encoding="utf-8"))   # acumula: varias llamadas = varios tramos
p = d["paso_s"]; n = 0
for k, cs in enumerate(d["cajas"]):
    if cs and t0 <= k * p <= t1:
        for c in cs: c[3] = max(c[3], y1)
        n += 1
f.write_text(json.dumps(d), encoding="utf-8")
print(f"{n} cuadros con y1={y1} entre {t0} y {t1} s")
