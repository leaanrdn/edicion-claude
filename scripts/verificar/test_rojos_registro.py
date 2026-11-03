# -*- coding: utf-8 -*-
"""test_rojos_registro.py — F0 (02-11): el registro de rojos del cierre (`cierre_pieza.registrar_rojos`) y su contador
(`scripts/estado/rojos_por_gate.py`).
  1. una tanda fuera de Downloads/ sin ROJOS_REGISTRO NO escribe (los tests no ensucian el registro real)
  2. con ROJOS_REGISTRO=<ruta>: 1 fila `_corrida` + 1 por ROJO/ACEPTADO, con «como» rojo|entrega|declarado|aviso
  3. ROJOS_REGISTRO=0 apaga · una ruta imposible NO tira excepción (el registro jamás rompe el cierre)
  4. rojos_por_gate: ROJO, ROJO, OK = 1 rojo «arreglado» de 2 vueltas · entrega · declarado · aviso aparte · abierto
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_rojos_registro.py"""
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC / "scripts" / "estado"))
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_rojos_"))

import cierre_pieza as cp  # noqa: E402
import rojos_por_gate as rg  # noqa: E402

tanda = T / "H98"
(tanda / "ad1").mkdir(parents=True)
res = [cp.R("bordes_broll", "ROJO", "2 b-roll corridos"), cp.R("qa_cortes", "OK", "0 muerde"),
       cp.R("cartel_contraste", "ACEPTADO", "rojo aceptado en la entrega (Leandro 02-11 vio MUESTRA-x)"),
       cp.R("aire_bloques", "ACEPTADO", "declarado en _SIGUIENTE-SESION.md: «costura ad1 ACEPTADA»"),
       cp.R("tramos_minipausa", "ACEPTADO", "AVISO (hasta probarlo…)"), cp.R("pausas_audio(pip)", "SIN DATOS", "no aplica")]

# 1) fuera de Downloads/ y sin env → no escribe en el registro real
real = EDIC / "analisis" / "_gates" / "rojos.jsonl"
antes = real.stat().st_size if real.exists() else -1
os.environ.pop("ROJOS_REGISTRO", None)
cp.registrar_rojos(tanda, "ad1", "ad1", None, res, 1)
chk("tanda en %TEMP% sin env: el registro real no cambia", (real.stat().st_size if real.exists() else -1) == antes)

# 2) con env → filas
reg = T / "reg" / "rojos.jsonl"
os.environ["ROJOS_REGISTRO"] = str(reg)
cp.registrar_rojos(tanda, "ad1", "ad1", "texto", res, 1)
filas = [json.loads(l) for l in reg.read_text(encoding="utf-8").splitlines()] if reg.exists() else []
por = {f["control"]: f for f in filas}
chk("con env: 1 _corrida + 4 ROJO/ACEPTADO", len(filas) == 5, f"{len(filas)} filas")
c0 = por.get("_corrida", {})
chk("_corrida: rc, ok y sin_datos", c0.get("rc") == 1 and c0.get("ok") == ["qa_cortes"]
    and c0.get("sin_datos") == ["pausas_audio(pip)"] and c0.get("etapa") == "texto", str(c0))
chk("como: rojo · entrega · declarado · aviso",
    [por.get(k, {}).get("como") for k in ("bordes_broll", "cartel_contraste", "aire_bloques", "tramos_minipausa")]
    == ["rojo", "entrega", "declarado", "aviso"], str([por.get(k, {}).get("como") for k in por]))
chk("nd marca los no declarables", por.get("bordes_broll", {}).get("nd") is True and por.get("aire_bloques", {}).get("nd") is False)

# 3) apagado y ruta imposible
n0 = len(reg.read_text(encoding="utf-8").splitlines())
os.environ["ROJOS_REGISTRO"] = "0"
cp.registrar_rojos(tanda, "ad1", "ad1", None, res, 1)
chk("ROJOS_REGISTRO=0 apaga", len(reg.read_text(encoding="utf-8").splitlines()) == n0)
os.environ["ROJOS_REGISTRO"] = str(T)            # una CARPETA: os.open falla → se traga
try:
    cp.registrar_rojos(tanda, "ad1", "ad1", None, res, 1)
    chk("ruta imposible: no tira excepción", True)
except Exception as e:  # noqa: BLE001
    chk("ruta imposible: no tira excepción", False, repr(e))

# 4) contador sobre un registro armado a mano
reg2 = T / "reg2.jsonl"


def fila(ts, pieza, control, estado=None, como=None, ok=None):
    b = {"ts": f"2026-11-0{ts}", "tanda": "H98", "dir": "H98", "pieza": pieza, "etapa": "cierre"}
    if control == "_corrida":
        return {**b, "control": "_corrida", "ok": ok or [], "sin_datos": []}
    return {**b, "control": control, "estado": estado, "como": como}


L = [fila("3 10:00:00", "ad1", "bordes_broll", "ROJO", "rojo"), fila("3 10:00:00", "ad1", "_corrida"),
     fila("3 11:00:00", "ad1", "bordes_broll", "ROJO", "rojo"), fila("3 11:00:00", "ad1", "_corrida"),
     fila("3 12:00:00", "ad1", "_corrida", ok=["bordes_broll"]),
     fila("3 10:00:00", "ad2", "cartel_contraste", "ROJO", "rojo"), fila("3 10:00:00", "ad2", "_corrida"),
     fila("3 11:00:00", "ad2", "cartel_contraste", "ACEPTADO", "entrega"), fila("3 11:00:00", "ad2", "_corrida"),
     fila("3 10:00:00", "ad3", "aire_bloques", "ACEPTADO", "declarado"), fila("3 10:00:00", "ad3", "_corrida"),
     fila("3 10:00:00", "ad3", "tramos_minipausa", "ACEPTADO", "aviso"),
     fila("3 10:00:00", "ad4", "cuadro_intruso", "ROJO", "rojo"), fila("3 10:00:00", "ad4", "_corrida")]
reg2.write_text("".join(json.dumps(f) + "\n" for f in L), encoding="utf-8")
rg.REGISTRO = reg2
lect = rg.Lectura(incluir_pruebas=True)
lect.leer_registro()
eps, _ = rg.episodios(lect)
fin = {(e["pieza"], e["control"]): (e["fin"], e["vueltas"]) for e in eps}
chk("ROJO, ROJO, OK = arreglado de 2 vueltas", fin.get(("ad1", "bordes_broll")) == ("arreglado", 2), str(fin))
chk("ROJO → aceptado en la entrega = entrega", fin.get(("ad2", "cartel_contraste"), ("",))[0] == "entrega")
chk("sólo declarado = declarado (0 vueltas)", fin.get(("ad3", "aire_bloques")) == ("declarado", 0))
chk("AVISO = aviso (no es rojo)", fin.get(("ad3", "tramos_minipausa"), ("",))[0] == "aviso")
chk("último ROJO = abierto", fin.get(("ad4", "cuadro_intruso"), ("",))[0] == "abierto")
por = rg.resumen(eps)
chk("resumen: tramos_minipausa 0 rojos 1 aviso", por["tramos_minipausa"]["rojos"] == 0 and por["tramos_minipausa"]["aviso"] == 1)
chk("filtro --desde deja afuera lo anterior", not rg.episodios(lect, desde=rg.parse_fecha("2026-11-04"))[0])

os.environ.pop("ROJOS_REGISTRO", None)
for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
