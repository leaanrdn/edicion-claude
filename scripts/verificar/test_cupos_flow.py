# -*- coding: utf-8 -*-
"""test_cupos_flow.py — UN cupos_flow.py para todas las tandas (12-11, regla restar·alinear·demostrar).

Hasta H29 el cupo por pestaña vivía en copias por tanda en el scratchpad (cupos_flow.py = H72, _h73, _h29), que sólo
cambiaban en T, la carpeta, los json de estado, las pestañas y (H29) un filtro por clase. Copia la forma de
test_aroll_escala.py (chk + fallas + exit 1).
  1. PARIDAD: sobre las bitácoras REALES de H72/H73/H29 (11-11), cada 15 min, el `estado()` nuevo da lo mismo que la
     copia vieja (guardadas tal cual en scripts/flow/_viejos/) con la config equivalente en `_pestanas.json`.
  2. reglas: clave_video, topes ×2/×1, pausa a los 21, `cerrar` de una pieza ajena, tanda sin `_pestanas.json`.
  3. el estado vive en la carpeta de la tanda (`<T>/_flow/`), no en el scratchpad de una sesión.
"""
import csv
import importlib.util
import json
import sys
import tempfile
import types
from datetime import datetime, timedelta
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
VIEJOS = EDIC / "scripts" / "flow" / "_viejos"
DL = Path.home() / "Downloads"
sys.path.insert(0, str(EDIC / "scripts" / "flow"))

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


try:
    import cupos_flow as C  # noqa: E402
except ImportError as e:
    chk("existe scripts/flow/cupos_flow.py", False, f"({e})")
    print(f"\n{len(fallas)} FALLA(S): " + " · ".join(fallas))
    sys.exit(1)

# la config que cada copia vieja tenía escrita en el código, ahora como `_pestanas.json`
CFG = {
    "H72": {"pestanas": {"p1": ["ad4", "ad5", "ad6", "ad1"], "p2": ["ad7", "ad2", "ad3"]}, "desde": "2026-11-11T03:20"},
    "H73": {"pestanas": {"p1": ["ad2", "ad4"], "p2": ["ad1", "ad3", "ad5"]}, "desde": "2026-11-11T07:20"},
    "H29": {"pestanas": {"p1": {"aroll": ["ad1", "ad7", "ad5"], "broll": ["ad5"]},
                         "p2": {"aroll": [], "broll": ["ad6", "ad3", "ad7"]}}, "desde": "2026-11-11T12:50"},
}


def vieja(T):
    spec = importlib.util.spec_from_file_location(f"cupos_viejo_{T}", VIEJOS / f"cupos_flow_{T.lower()}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def congelar(m, ahora):
    """La copia vieja lee la hora del reloj: se la fija en `ahora`."""
    class Fija(datetime):
        @classmethod
        def now(cls, tz=None):
            return ahora
    m.datetime = Fija
    m.time = types.SimpleNamespace(time=lambda: ahora.timestamp())


# 1. PARIDAD con las copias viejas
for T, cfg in CFG.items():
    bit = C.carpeta_flow(T) / "bitacora.csv"
    if not bit.exists():
        chk(f"{T}: paridad", False, f"(no está {bit})")
        continue
    m = vieja(T)
    cfg_n = C.normalizar(cfg)
    filas = C.leer_filas(bit)
    horas = sorted(r[0][:16] for r in filas if r[0].startswith("2026-11-11") and r[1] == "PEGAR")
    t, fin = datetime.fromisoformat(horas[0]), datetime.fromisoformat(horas[-1]) + timedelta(minutes=30)
    cerr = {tuple(x) for x in m._json(m.CERRADOS, [])}
    pausas = m._json(m.PAUSAS, {})
    n_inst, distintos, con_algo = 0, [], 0
    while t <= fin:
        for q in ("p1", "p2"):
            congelar(m, t)
            esperado = m.estado(q)
            nuevo = C.estado(cfg_n, q, filas, cerr, pausas.get(q, cfg_n["desde"]), t)
            n_inst += 1
            con_algo += bool(esperado[0] or esperado[1] or esperado[2])
            if nuevo != esperado:
                distintos.append(f"{t:%H:%M} {q}")
        t += timedelta(minutes=15)
    chk(f"{T}: estado() = la copia vieja", not distintos and con_algo > 0,
        f"({n_inst} cortes · {con_algo} con videos · distintos: {', '.join(distintos[:5]) or 'ninguno'})")
    if T == "H29":   # la paridad ve diferencias: sin el filtro por clase (comparten ad7) H29 NO da lo mismo
        plano = C.normalizar({"pestanas": {"p1": ["ad1", "ad7", "ad5"], "p2": ["ad6", "ad3", "ad7"]}, "desde": cfg["desde"]})
        congelar(m, fin)
        chk("H29 sin filtro por clase: la paridad lo detecta",
            any(C.estado(plano, q, filas, cerr, pausas.get(q, plano["desde"]), fin) != m.estado(q) for q in ("p1", "p2")))

# 2. reglas
chk("clave_video: a-roll ×2, b-roll ×1, imágenes fuera",
    (C.clave_video("b3"), C.clave_video("B5-video"), C.clave_video("img1"), C.clave_video("B5-imagen"))
    == (("b3", 2), ("B5", 1), None, None))
d = [C.decidir(n, 0) for n in (14, 15, 16)]
chk("tope: ×2 hasta 14 en curso, ×1 hasta 15", [(x["x2"], x["x1"]) for x in d] == [(True, True), (False, True), (False, False)])
chk("pausa a los 21 videos desde la última", (C.decidir(0, 20)["pausa"], C.decidir(0, 21)["pausa"]) == (False, True))

hoy = datetime(2026, 11, 12, 15, 0)
F = [["2026-11-12T14:50:00.000-03:00", "PEGAR", "ad2", "b1", ""],
     ["2026-11-12T14:51:00.000-03:00", "PEGAR", "ad2", "B4-video", ""],
     ["2026-11-12T14:52:00.000-03:00", "PEGAR", "ad2", "B4-imagen", ""],
     ["2026-11-12T14:53:00.000-03:00", "LISTO", "ad2", "B4", ""],
     ["2026-11-12T14:54:00.000-03:00", "PEGAR", "ad3", "b2", ""],
     ["2026-11-11T23:59:00.000-03:00", "PEGAR", "ad2", "b9", ""]]   # de ayer: no cuenta
cfg_s = C.normalizar({"pestanas": {"p1": ["ad2"], "p2": ["ad3"]}, "desde": "2026-11-12T00:00"})
e = C.estado(cfg_s, "p1", F, set(), cfg_s["desde"], hoy)
chk("en curso = pegado sin LISTO, sólo de su pestaña y de hoy", e == ({("ad2", "b1"): 2}, 3, 2), f"({e})")
e = C.estado(cfg_s, "p1", F, {("ad2", "b1")}, cfg_s["desde"], hoy)
chk("cerrado sale de la cuenta", e[0] == {}, f"({e[0]})")

with tempfile.TemporaryDirectory() as td:
    fl = Path(td) / "_flow"
    fl.mkdir()
    try:
        C.cargar_config(fl)
        chk("tanda sin _pestanas.json: frena con el nombre del archivo", False, "(no frenó)")
    except SystemExit as x:
        chk("tanda sin _pestanas.json: frena con el nombre del archivo", "_pestanas.json" in str(x.code))
    (fl / "_pestanas.json").write_text(json.dumps({"pestanas": {"p1": ["ad1"]}, "desde": "x"}), encoding="utf-8")
    try:
        C.cerrar_en(fl, C.cargar_config(fl), "p1", "ad9", "b1", "prueba", anotar=False)
        chk("cerrar una pieza de otra pestaña: frena", False, "(no frenó)")
    except SystemExit:
        chk("cerrar una pieza de otra pestaña: frena", True)
    C.cerrar_en(fl, C.cargar_config(fl), "p1", "ad1", "B3-video", "prueba", anotar=False)
    chk("cerrar anota sin «-video» en <T>/_flow/_cupos_cerrados.json",
        json.loads((fl / "_cupos_cerrados.json").read_text(encoding="utf-8")) == [["ad1", "B3"]])

# 3. el estado vive en la tanda
chk("estado en <T>/_flow/ (no en el scratchpad)", C.carpeta_flow("H74") == DL / "H74" / "_flow"
    and C.carpeta_flow("H73") == DL / "H73-LEAN" / "_flow", f"({C.carpeta_flow('H74')})")

print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
sys.exit(1 if fallas else 0)
