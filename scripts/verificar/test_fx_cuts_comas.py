# -*- coding: utf-8 -*-
"""El `fx` de `_edicion.json` con la lista de cortes separada por COMAS (16-11, HERRAMIENTA B).

    python -P scripts/verificar/test_fx_cuts_comas.py      (exit 0 = todo pasa)

⛔ POR QUÉ EXISTE. H70-LEAN ad4 (`--cuts 5.267,10.033,16.233,23.9`) y H72-LEAN ad7 (`--cuts 9.6,33.867`, antes
`10.33,27.07,41.30`): un editor escribió el `fx` a mano con comas. Se cayeron TRES consumidores del mismo texto:
`fx_pass` («invalid float value»), `cierre_pieza.luces_reales` («no pude leer el fx») y el gate NO declarable
`bordes_broll` (ValueError → rojo de gate, no del video). La regla vive en UNA función compartida
(`scripts/comun/fx_default.py::fx_args`) y la usan todos los que leen el `fx`.

Copié la forma de `scripts/verificar/test_variedad_tanda.py:10-27` (tanda temporal + importar el módulo, sin renders).
"""
import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "comun"))
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(EDIC / "scripts" / "componer"))

ok = True


def chequeo(bien, nom, detalle):
    global ok
    ok &= bool(bien)
    print(f"  {'✅' if bien else '⛔'} {nom}\n       {detalle}")


FX_COMAS = "--every 1 --solo-apertura --cuts 5.267,10.033,16.233,23.9"
ESPERADO = ["--every", "1", "--solo-apertura", "--cuts", "5.267", "10.033", "16.233", "23.9"]

print("=== 1. la función compartida\n")
from comun import fx_default as FXD  # noqa: E402
fa = getattr(FXD, "fx_args", None)
r = fa(FX_COMAS) if fa else None
chequeo(r == ESPERADO, "fx_args: «--cuts a,b,c» = «--cuts a b c»", f"{r}")
r2 = fa("--every 0 --solo-apertura --apertura off") if fa else None
chequeo(r2 == ["--every", "0", "--solo-apertura", "--apertura", "off"], "fx_args: sin comas no cambia nada", f"{r2}")

print("\n=== 2. los consumidores (H70-LEAN ad4 reconstruido en una tanda temporal)\n")
T = Path(tempfile.mkdtemp()) / "FX-COMAS-TEST"
(T / "ad4" / "edit").mkdir(parents=True)
(T / "_edicion.json").write_text(json.dumps({"_default": {"fx": "--every 0 --solo-apertura"},
                                             "ad4": {"fx": FX_COMAS}}), encoding="utf-8")

import editar  # noqa: E402
v = editar.Cfg(T).get("ad4", "fx")
chequeo(str(v).split() == ESPERADO, "editar.Cfg.get(fx) → editar.py (paso fx) y cierre_pieza.luces_reales", f"{v!r}")

import bordes_broll as BB  # noqa: E402
try:
    with contextlib.redirect_stdout(io.StringIO()):
        luces, _ = BB.luces_fx(T, "ad4", T / "ad4" / "edit")
    err = None
except Exception as ex:  # noqa: BLE001
    luces, err = None, f"{type(ex).__name__}: {ex}"
chequeo(luces == [158, 301, 487, 717], "bordes_broll.luces_fx (gate NO declarable) no se cae",
        f"cuadros {luces}" + (f"  ← {err}" if err else ""))

try:
    import parche_ventana as PV  # noqa: E402
    pv = PV.parse_fx("--every 1 --cuts 9.6,33.867")["cuts"]
    err = None
except Exception as ex:  # noqa: BLE001
    pv, err = None, f"{type(ex).__name__}: {ex}"
chequeo(pv == [9.6, 33.867], "parche_ventana.parse_fx (H72-LEAN ad7)", f"{pv}" + (f"  ← {err}" if err else ""))

print("\n" + ("✅ PASA" if ok else "⛔ FALLA"))
sys.exit(0 if ok else 1)
