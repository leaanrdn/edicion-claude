# -*- coding: utf-8 -*-
"""test_editar_claves_xc.py — 17-11 consolidación XCEPTION: editar.py lleva al job las claves opt-in de P2b
(`colores_zonas`, `karaoke_escala`) y `reaplicar_mv_zonas` conserva la x de una zona de 4 [t0,t1,mv,x] (hallazgo P2b:
desempaquetaba 3 → ValueError). Uso: python -P scripts/verificar/test_editar_claves_xc.py (exit 0 = pasa)"""
import json
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
import editar  # noqa: E402

fallas = []


def chk(n, ok, d=""):
    print(("PASA " if ok else "FALLA"), n, d)
    if not ok:
        fallas.append(n)


for k in ("colores_zonas", "karaoke_escala"):
    chk(f"CLAVES_SUB_JOB incluye {k}", k in editar.CLAVES_SUB_JOB)


class Cfg:
    def __init__(self, ed):
        self.ed = ed


t = Path(tempfile.mkdtemp(prefix="test_xc_mv_"))
job = t / "job.json"
job.write_text(json.dumps({"mv_zonas": [[0.0, 10.0, 300]]}), encoding="utf-8")
try:
    editar.reaplicar_mv_zonas(job, Cfg({"ad1": {"mv_zonas": [[2.0, 4.0, 500, 640]]}}), "ad1")
    mz = json.loads(job.read_text(encoding="utf-8"))["mv_zonas"]
    chk("zona fija de 4 conserva la x", [2.0, 4.0, 500, 640] in mz, str(mz))
    chk("las del job fuera de la fija se conservan", [0.0, 2.0, 300] in mz and [4.0, 10.0, 300] in mz, str(mz))
except Exception as e:  # noqa: BLE001
    chk("zona fija de 4 no rompe", False, repr(e))
# zona del JOB de 4 (split_aroll no las hace, pero subs.py las acepta) también se conserva
job.write_text(json.dumps({"mv_zonas": [[0.0, 10.0, 300, 500]]}), encoding="utf-8")
try:
    editar.reaplicar_mv_zonas(job, Cfg({"ad1": {"mv_zonas": [[2.0, 4.0, 500]]}}), "ad1")
    mz = json.loads(job.read_text(encoding="utf-8"))["mv_zonas"]
    chk("zona del job de 4 conserva su x en los trozos", [0.0, 2.0, 300, 500] in mz, str(mz))
except Exception as e:  # noqa: BLE001
    chk("zona del job de 4 no rompe", False, repr(e))
# golden: zonas de 3 → mismo resultado que antes
job.write_text(json.dumps({"mv_zonas": [[0.0, 10.0, 300]]}), encoding="utf-8")
editar.reaplicar_mv_zonas(job, Cfg({"ad1": {"mv_zonas": [[2.0, 4.0, 500]]}}), "ad1")
mz = json.loads(job.read_text(encoding="utf-8"))["mv_zonas"]
chk("zonas de 3 igual que antes", mz == [[0.0, 2.0, 300], [2.0, 4.0, 500], [4.0, 10.0, 300]], str(mz))

print("\nRESULTADO:", "VERDE" if not fallas else f"ROJO ({len(fallas)})")
sys.exit(1 if fallas else 0)
