# -*- coding: utf-8 -*-
"""test_gemini_estado.py (24-10) — sin llamar a la API: (1) deducción de la tanda de un pedido a Gemini desde rutas,
(2) claves muertas del día con un 429 «PerDay» simulado, (3) la tanda llega al registro de uso.
    python scripts/verificar/test_gemini_estado.py        -> rc 0 si pasa todo
"""
import json
import os
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
TMP = Path(tempfile.mkdtemp(prefix="test_gemini_estado_"))
os.environ["GEMINI_USO_DIR"] = str(TMP)          # el estado y el registro de la prueba NO tocan ~/.gemini_uso
os.environ.pop("MENTRA_TANDA", None)

from interprete import asegurar  # noqa: E402  (relanza con el Python que tiene truststore/google-genai)
asegurar("truststore", "google.genai")
import tanda_nombre as TN  # noqa: E402
import gemini  # noqa: E402

fallas = []


def chequea(nombre, obtenido, esperado):
    ok = obtenido == esperado
    print(("PASA  " if ok else "FALLA ") + nombre + ("" if ok else f"  -> {obtenido!r} (esperado {esperado!r})"))
    if not ok:
        fallas.append(nombre)


# 1) deducción de tanda desde rutas
T = TN.tanda_de_rutas
chequea("founder renovada", T(["C:/Users/user/Downloads/FOUNDER/FOUNDER-H61-RENOVADA-5/ad1/edit/f.jpg"]), "FOUNDER-H61-RENOVADA-5")
chequea("founder crudos", T(["C:/Users/user/Downloads/FOUNDER-H61-RENOVADA-5-CRUDOS/x.jpg"]), "FOUNDER-H61-RENOVADA-5")
chequea("guiones/H19", T(["guiones/H19/ad3/f.png"]), "H19")
chequea("R76 -> H29", T(["Downloads/R76/ad1/f.jpg"]), "H29")
chequea("R75-H19 vieja", T(["Downloads/R75-H19/ad1/f.jpg"]), "R75")
chequea("sin tanda", T(["C:/Users/user/AppData/Local/Temp/eb_ver_h12ab/x.jpg"]), None)
chequea("sin rutas", T([]), None)
chequea("backslash", T(["C:\\Users\\user\\Downloads\\H40\\ad2\\f.jpg"]), "H40")

# 1b) fijar_tanda_pedido: flag > entorno > deducida > SIN-TANDA
chequea("fijar: sin tanda", TN.fijar_tanda_pedido(None, ["/tmp/x.jpg"]), "SIN-TANDA")
os.environ.pop("MENTRA_TANDA")
chequea("fijar: deducida", TN.fijar_tanda_pedido(None, ["guiones/H19/a.jpg"]), "H19")
chequea("fijar: el entorno del padre manda sobre las rutas", TN.fijar_tanda_pedido(None, ["guiones/H20/a.jpg"]), "H19")
chequea("fijar: --tanda manda", TN.fijar_tanda_pedido("H33", ["guiones/H20/a.jpg"]), "H33")

# 2) claves muertas con un 429 PerDay simulado
K1, K2 = "clave-falsa-AAAA", "clave-falsa-BBBB"
e429 = Exception("429 RESOURCE_EXHAUSTED. quota exceeded for metric ... PerDay ...")
chequea("clasifica 429 PerDay", gemini.clasificar(e429), "cuota_dia")
chequea("antes: viva", gemini.clave_muerta(K1, "m-flash"), False)
gemini.marcar_muerta(K1, "m-flash")
chequea("muerta para ese modelo", gemini.clave_muerta(K1, "m-flash"), True)
chequea("viva para otro modelo", gemini.clave_muerta(K1, "gemma"), False)
chequea("otra clave viva", gemini.clave_muerta(K2, "m-flash"), False)
txt = next(TMP.glob("claves_muertas_*.json")).read_text(encoding="utf-8")
chequea("el archivo no guarda la clave en claro", "clave-falsa" in txt, False)
gemini.marcar_muerta(K1, "m-flash")                # idempotente
chequea("idempotente", json.loads(txt) == gemini.claves_muertas(), True)

# 2b) el envoltorio de generate_content marca la clave y registra la tanda (cliente falso, sin red)
from google.genai import models as _gm  # noqa: E402


class _Cli:
    api_key = K2


class _FalsoModels:
    _api_client = _Cli()


gemini.claves = lambda: [K1, K2]                    # la clave de la prueba, sin leer ~/.gemini_keys
_gm.Models.generate_content = lambda self, *a, **kw: (_ for _ in ()).throw(e429)
_gm.Models.generate_content._uso = False
gemini.instrumentar()
os.environ["MENTRA_TANDA"] = "FOUNDER-H61-RENOVADA-5"
try:
    _gm.Models.generate_content(_FalsoModels(), model="m-pro", contents=["hola"])
except Exception:
    pass
chequea("el 429 simulado deja la clave muerta", gemini.clave_muerta(K2, "m-pro"), True)
fila = json.loads(next(TMP.glob("2*.jsonl")).read_text(encoding="utf-8").splitlines()[-1])
chequea("registro: res", fila["res"], "cuota_dia")
chequea("registro: tanda", fila["tanda"], "FOUNDER-H61-RENOVADA-5")
chequea("registro: clave = índice", fila["clave"], 2)

print(f"\n{'TODO PASA' if not fallas else 'FALLAN: ' + ', '.join(fallas)}")
sys.exit(1 if fallas else 0)
