# -*- coding: utf-8 -*-
"""test_autocorregir.py — pruebas SIN video de las piezas puras de autocorregir.py (08-10): fonética, edición textual de
`_edicion.json`, zonas de mv, parseo de las líneas rojas reales de los gates.   python scripts/verificar/test_autocorregir.py
exit 0 = todo pasa."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import autocorregir as A  # noqa: E402

fallos = []


def ok(cond, msg):
    if not cond:
        fallos.append(msg)
        print("FALLA:", msg)


# 1. fonética: casi-homófonos (≥ umbral) y palabras distintas (< umbral)
for a, b in [("sin igual", "sublingual"), ("pierde", "pierda"), ("prueba", "probá"), ("están", "está"), ("me entra", "Mentra"),
             ("en dera", "entera"), ("vos", "bos"), ("zumbido", "sumbido"), ("tinitus", "tinnitus")]:
    ok(A.sim_fonetica(a, b) >= A.UMBRAL_FON, f"«{a}»/«{b}» deberían ser casi-homófonos ({A.sim_fonetica(a, b)})")
for a, b in [("haces", "casi"), ("tierra", "gotas"), ("igual", "sublingual"), ("pared", "oído")]:
    ok(A.sim_fonetica(a, b) < A.UMBRAL_FON, f"«{a}»/«{b}» deberían ser palabras distintas ({A.sim_fonetica(a, b)})")

# 2. edición textual de _edicion.json: no reformatea, agrega y reemplaza claves de la pieza
txt = '{\n  "_default": {"mv": 470},\n  "ad5": {"n": 5, "pieza": "ad5-single",\n          "mv_zonas": [[1, 2, 360]]},\n  "ad6": {"n": 6}\n}\n'
with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "_edicion.json"
    p.write_text(txt, encoding="utf-8")
    A.edicion_set(p, "ad5", "mv_zonas", [[38.2, 39.7, 360], [40, 41, 400]])
    A.edicion_set(p, "ad5", "silueta_fuerza", 1.0)
    A.edicion_set(p, "ad6", "_declaraciones", "ad6 x aceptado: «ñ»")
    j = json.loads(p.read_text(encoding="utf-8"))
    ok(j["ad5"]["mv_zonas"] == [[38.2, 39.7, 360], [40, 41, 400]], "mv_zonas reemplazadas")
    ok(j["ad5"]["silueta_fuerza"] == 1.0 and j["ad5"]["pieza"] == "ad5-single", "clave nueva sin perder las otras")
    ok(j["ad6"]["_declaraciones"] == "ad6 x aceptado: «ñ»" and j["_default"]["mv"] == 470, "otra pieza y _default intactos")
    ok(p.read_text(encoding="utf-8").startswith('{\n  "_default": {"mv": 470},'), "el formato a mano se conserva")
    try:
        A.edicion_set(p, "ad9", "x", 1)
        ok(False, "pieza inexistente debe fallar")
    except KeyError:
        pass

# 3. zonas de mv: fusionar parte las que cruzan y mv_en lee la primera que contiene t
f = A.fusionar_zona([[10.0, 20.0, 400]], 14.0, 15.0, 360)
ok(f == [[10.0, 14.0, 400], [14.0, 15.0, 360], [15.0, 20.0, 400]], f"fusionar_zona {f}")
ok(A.mv_en([[1, 2, 300]], 470, 1.5) == 300 and A.mv_en([[1, 2, 300]], 470, 3) == 470, "mv_en")

# 4. parseo de las líneas reales de los gates (copiadas de logs de 08-10)
ln = "!! t=38.4-38.8 s  TEXTO SOBRE CARA  [aroll] subtítulo(ASS) «Si no» x332-748 y1303-1450  vs cabeza x360-1078 y1322-1358 (holgura -55px)"
m = A.RE_TVC.search(ln)
ok(bool(m) and m.group("tipo") == "TEXTO SOBRE CARA", "RE_TVC")
c = A.RE_CARA.search(m.group("resto"))
ok(bool(c) and c.group("nom") == "cabeza" and float(c.group("fy1")) == 1358 and float(c.group("by0")) == 1303, "RE_CARA")
v = "   !! broll «Camera_pulling_back_to_glass_20260» [full] entra en 13.80 s EN PLENA VOZ (borde más cercano a 1461 ms)"
ok(bool(A.RE_TM.search(v)) and A.RE_TM.search(v).group("v") == "entra", "RE_TM")
s = "   !!   12.34s  [CUERPO 1/3]  SUSTITUCIÓN  sub «sin igual»  ·  guión «sublingual»"
ok(bool(A.RE_SVG.search(s)) and A.RE_SVG.search(s).group("gw") == "sublingual", "RE_SVG")
cs = "⚠ palabra cortada / que no existe (~27.5 s): se oye «igual» donde el guión dice «sublingual»"
ok(bool(A.RE_COH_SUST.search(cs)), "RE_COH_SUST")

print("test_autocorregir: " + ("OK" if not fallos else f"{len(fallos)} falla(s)"))
sys.exit(1 if fallos else 0)
