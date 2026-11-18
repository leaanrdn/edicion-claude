# -*- coding: utf-8 -*-
"""test_analizar_ref_entorno.py — (15-11 H77) analizar_referencias se relanza con .venv-voz si al Python actual le falta
ALGO que el pipeline importa tarde (transnetv2_pytorch en limites_plano). Antes chequeaba sólo cv2/truststore/whisper:
Python312 los tiene, no se relanzaba y las 6 refs caían en «cortes» (IMPREVISTOS 24-10, se repitió en H77).

    python -P scripts/verificar/test_analizar_ref_entorno.py      (con el Python del sistema, el que NO tiene transnetv2)
"""
import importlib.util, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
spec = importlib.util.spec_from_file_location("ar", Path(__file__).resolve().parent / "analizar_referencias.py")
src = Path(spec.origin).read_text(encoding="utf-8")
ok = True
if "transnetv2_pytorch" not in src.split("def _reejecutar_si_falta")[1].split("\ndef ")[0] and "REQUISITOS" not in src:
    print("✗ _reejecutar_si_falta no chequea transnetv2_pytorch"); ok = False
else:
    import re
    m = re.search(r"REQUISITOS\s*=\s*\(([^)]*)\)", src)
    req = [x.strip().strip("\"'") for x in m.group(1).split(",") if x.strip()] if m else []
    for mod in ("cv2", "truststore", "whisper", "transnetv2_pytorch"):
        if mod not in req:
            print(f"✗ REQUISITOS sin {mod}"); ok = False
    faltan = [x for x in req if importlib.util.find_spec(x) is None]
    print(f"Python actual {sys.executable}: faltan {faltan or 'nada'} → {'se relanza' if faltan else 'corre acá'}")
print("OK" if ok else "FALLA"); sys.exit(0 if ok else 1)
