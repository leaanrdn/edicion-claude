# -*- coding: utf-8 -*-
"""test_zonas.py — 03-11 (F1 «controles bien de entrada»): scripts/comun/zonas.py = UNA geometría para herramienta y control.

    python scripts/verificar/test_zonas.py      (rc 0 = todo verde)

Sin video ni cv2: reglas puras + la regresión de a_salida_pip (cartel_lado_aire usaba H = 960 y un croma a escala 1 daba pelo
513 → 256 y mentón 1180 → 590: el falso rojo Δ590 / Δ803 de H67-R3 ad3 y H69-R3 ad4) + SIN DATOS sin el modelo YuNet.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "comun"))
import zonas as Z  # noqa: E402

FALLAS = []


def chk(nombre, ok, info=""):
    print(("ok   " if ok else "FALLA ") + nombre + ("" if ok else f"  ({info})"))
    if not ok:
        FALLAS.append(nombre)


# lado (mismo umbral que el gate)
chk("lado auto: abajo gana por ≥1,3× y ≥80 px", Z.lado_cartel(400, 1000, "auto") == "abajo")
chk("lado auto: diferencia chica = arriba", Z.lado_cartel(700, 1150, "auto") == "arriba")
chk("lado pedido manda", Z.lado_cartel(400, 1000, "arriba") == "arriba")
chk("lado_es_rojo arriba con poco aire", Z.lado_es_rojo("arriba", 400, 1000) and not Z.lado_es_rojo("abajo", 400, 1000))
# centro
z0, z1 = Z.espacio_cartel("abajo", 500, 1183)
chk("espacio abajo = mentón→1920", (z0, z1) == (1183, 1920))
chk("delta_centro 0 en el centro", Z.delta_centro(1551.5, z0, z1) == 0)
chk("y_centrado + centro_cap cae en el centro", abs(Z.y_centrado(495, z0, z1, 248) + 248 - (z0 + z1) / 2) <= 1)
chk("ajuste_cuello ≤ tol/2 (aire al cuello = MARGEN_CAPA_CUELLO)", Z.ajuste_cuello(1290, 1278) == Z.TOL_CENTRO // 2
    and Z.ajuste_cuello(1295, 1278) == 3 and Z.ajuste_cuello(1304, 1300) == Z.TOL_CENTRO // 2 and Z.ajuste_cuello(1400, 1278) == 0)
# 14-11 (Leandro, Dec 1 B): capa ENTERA debajo de cabeza+cuello → 20 px al cuello; cabeza (arriba/costado) y cara del b-roll = 30
chk("MARGEN_CAPA_CUELLO = 20 · MARGEN_CAPA sigue 30", Z.MARGEN_CAPA_CUELLO == 20 and Z.MARGEN_CAPA == 30)
_cab = (6, 294, 1020, 1024)                                  # H74 ad4 1,00 s: cabeza+cuello y 294-1024
chk("margen_capa: cartel debajo del cuello (H74 ad4) → 20", Z.margen_capa((144, 1050, 932, 1319), _cab, "cabeza+cuello") == 20)
chk("margen_capa: cartel arriba de la cabeza → 30", Z.margen_capa((144, 100, 932, 280), _cab, "cabeza+cuello") == 30)
chk("margen_capa: cartel al costado (se solapan en y) → 30", Z.margen_capa((0, 900, 2, 1100), _cab, "cabeza+cuello") == 30)
chk("margen_capa: CARA del b-roll debajo → 30", Z.margen_capa((144, 1050, 932, 1319), _cab, "CARA del b-roll") == 30)
chk("margen_capa: --margen menor manda (10 → 10)", Z.margen_capa((144, 1050, 932, 1319), _cab, "cabeza+cuello", 10) == 10)
chk("H74 ad4: 22 px al cuello ya no es choque; H75 ad2 4,00 s (6 px) sí", 22 >= Z.margen_capa((134, 1046, 942, 1323), _cab, "cabeza+cuello")
    and 6 < Z.margen_capa((141, 328, 940, 417), (546, 48, 814, 322), "cabeza+cuello"))
_src = (REPO / "scripts" / "verificar" / "capa_vs_persona.py").read_text(encoding="utf-8")
chk("capa_vs_persona mide con zonas.margen_capa (una regla)", "Z.margen_capa(cb, ob, et, a.margen)" in _src and "if hol < a.margen:" not in _src)
_tp = (REPO / "texto_pantalla.py").read_text(encoding="utf-8")
chk("texto_pantalla avisa con MARGEN_CAPA_CUELLO", "y - _cu < _Z2.MARGEN_CAPA_CUELLO" in _tp and "y - _cu < _Z2.MARGEN_CAPA:" not in _tp)
# PIP a escala 1 (croma CENTRO): identidad, en px de 1920
q = {"crop": [0, 0, 1080, 1920], "alto": 1.0, "y": 0}
chk("a_salida_pip croma escala 1 = identidad (no la mitad)", Z.a_salida_pip(q, 513) == 513 and Z.a_salida_pip(q, 1180) == 1180,
    (Z.a_salida_pip(q, 513), Z.a_salida_pip(q, 1180)))
q2 = {"crop": [0, 400, 1080, 1520], "alto": 0.45, "y": 1056}
chk("a_salida_pip esquina 0,45", Z.a_salida_pip(q2, 400) == 1056 and Z.a_salida_pip(q2, 1520) == 1056 + round(0.45 * 1920))
sys.path.insert(0, str(REPO / "scripts" / "verificar"))
import cartel_lado_aire as LA  # noqa: E402
chk("cartel_lado_aire usa la geometría de zonas", LA.a_salida_pip is Z.a_salida_pip and LA.subtramos is Z.subtramos)
# sub pegado
chk("zona_sub abajo pegado al cuello", Z.zona_sub(500, 1200, 110) == ("abajo", 1232, 1342))
chk("zona_sub arriba si abajo no entra", Z.zona_sub(700, 1850, 110) == ("arriba", 558, 668))
# insert pegado = lo que mide insert_cerca
y, inf = Z.insert_pegado(500, 1200, 410, sub=(1266, 1376))
k, hueco = Z.insert_hueco(y, 410, {"cabeza+cuello": (500, 1200), "sub": (1266, 1376)})
chk("insert pegado debajo del sub, hueco ≤ 80", y == 1411 and k == "sub" and hueco <= Z.INSERT_HUECO_MAX, (y, k, hueco))
chk("insert y fija 1480 lejos = alarma", Z.insert_hueco(1480, 300, {"cabeza+cuello": (300, 1000)})[1] > Z.INSERT_HUECO_MAX)
# 03-11 (Leandro): INTENCIÓN DEL RECURSO — espacio (no pisa cabeza+cuello) / superpuesto (la pisa) / pantalla (fullscreen)
_cab = (300, 300, 780, 1000)
chk("intención: insert pegado debajo del cuello = espacio", Z.intencion_recurso((335, 1035, 745, 1445), _cab) == ("espacio", 0))
chk("intención: insert sobre la cara = superpuesto", Z.intencion_recurso((335, 700, 745, 1110), _cab) == ("superpuesto", 300))
chk("intención: al costado de la cabeza (sin solape en X) = espacio", Z.intencion_recurso((800, 400, 1060, 800), _cab)[0] == "espacio")
chk("intención: pisa en UN instante de la lista = superpuesto",
    Z.intencion_recurso((335, 1035, 745, 1445), [_cab, (300, 300, 780, 1100)]) == ("superpuesto", 65))
chk("intención: fullscreen = pantalla", Z.intencion_recurso((0, 0, 1080, 1920), _cab)[0] == "pantalla")
chk("intención: sin persona = espacio", Z.intencion_recurso((335, 700, 745, 1110), [])[0] == "espacio")
# insert_cerca de punta a punta (caché de cabeza+cuello, sin video ni rembg): pegado rc 0 · hueco rc 1 · sobre la cara rc 2
with tempfile.TemporaryDirectory() as td:
    ed = Path(td) / "P" / "ad1" / "edit"
    ed.mkdir(parents=True)
    (ed / "_insert_oido.json").write_text(json.dumps({"desde": 5.0, "hasta": 7.0, "ancho_pct": 38}), encoding="utf-8")
    (ed / "_cabeza_cuello.json").write_text(json.dumps({"tramos": [{"desde": 5.0, "hasta": 7.0, "top": 300, "cuello": 1000,
                                                                    "x0": 300, "x1": 780, "muestras": 8}]}), encoding="utf-8")
    for y_, rc_, txt in ((1035, 0, "verde"), (1480, 1, "ROJO (declarable)"),
                         (700, 2, "superpuesto a la cara: modo foco, lo mide el tope de foco (pendiente)")):
        (ed / "_insert_oido_pos.json").write_text(json.dumps({"y": y_, "alto": 410, "ancho": 410}), encoding="utf-8")
        r = subprocess.run([sys.executable, str(REPO / "scripts" / "verificar" / "insert_cerca.py"), str(Path(td) / "P"), "ad1"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        chk(f"insert_cerca y {y_} = rc {rc_} «{txt[:30]}»", r.returncode == rc_ and txt in r.stdout,
            (r.returncode, r.stdout[-300:], r.stderr[-300:]))
# una lectura por tramo
chk("sub convive con cartel con fondo", Z.sub_convive("negra") and not Z.sub_convive("sombra") and not Z.sub_convive("negra", eventual=True))
# subtramos: croma con mask = 'pip'
comp = {"pips": [{"src": "a.mp4", "mask": "m.mp4", "crop": [0, 0, 1080, 1920], "t0": 0, "t1": 6.9, "alto": 1.0, "x": 0, "y": 0}]}
st = Z.subtramos(comp, 0, 4.64)
chk("subtramos croma = un 'pip' con su mask", len(st) == 1 and st[0][2] == "pip" and st[0][3].get("mask"), st)

# F1-b (03-11): UNA fuente de cabeza+cuello y las constantes de los controles (mismos valores que antes: nada se afloja)
import numpy as np  # noqa: E402
import sub_vs_cabeza_pip as SP  # noqa: E402
chk("sub_vs_cabeza_pip.cabeza_cuello ES zonas.cabeza_cuello", SP.cabeza_cuello is Z.cabeza_cuello)
alfa = np.zeros((960, 540), np.uint8)
alfa[300:420, 230:310] = 255                     # cabeza 80 px
alfa[420:470, 250:290] = 255                     # cuello
alfa[470:960, 120:420] = 255                     # hombros/torso (300 px > 1,7 × 80)
cz = Z.cabezas_de_alfa(alfa)
chk("cabezas_de_alfa: cabeza+cuello hasta los hombros, ×2", len(cz) == 1 and cz[0][1] == 600 and 930 <= cz[0][3] <= 950, cz)
chk("cuello_persona sin video = el del matte", Z.cuello_persona(REPO / "no-existe.mp4", 0, 1, cuello_matte=1200) == (1200, "matte"))
chk("cuello_persona: gana la fuente que ocupa más", max([(1200, "matte"), (1278, "rembg")]) == (1278, "rembg"))
chk("ajuste_cuello H69-R3 ad4: rembg 1278, cartel en 1304 = 26 px ≥ 20 → no se corre (con 30 era +4; 14-11 Dec 1 B)",
    Z.ajuste_cuello(1304, 1278) == 0)
chk("ajuste_cuello H74 ad4: cuello 1024, cartel 1046 = 22 px → no se corre", Z.ajuste_cuello(1046, 1024) == 0)
chk("a_salida_pip_x croma escala 1 = identidad", Z.a_salida_pip_x(q, 120) == 120)
viejo = {"MARGEN_CARA": 30, "MARGEN_CUELLO": 5, "MARGEN_TEXTO": 20, "CARA_MIN_ANCHO": 0.08, "CARA_MIN_CONF": 0.5, "TOL_HOOK_Y": 24,
         "TOL_HOOK_X": 60, "CAPTION_DIF": 28, "CAPTION_TOL_MENTON": 8, "CAPTION_PERSISTE": 0.3, "PERSONA_MIN_AREA": 15000,
         "PERSONA_PASO": 0.25, "MARGEN_CAPA": 30, "MARGEN_PIP": 30, "GAP_SUB": 32, "TOL_CENTRO": 12}
chk("constantes de los controles = los valores de antes", all(getattr(Z, k) == v for k, v in viejo.items()),
    {k: getattr(Z, k) for k, v in viejo.items() if getattr(Z, k) != v})
chk("CON_FONDO = el de sub_vs_texto/editar de antes", set(Z.CON_FONDO) == {"blanca", "invertida", "tintada", "amarillo", "roja", "verde", "negra", "amarilla"})


def _lado_mv_viejo(top, cue, hmax, lado, gap):   # mv_cara.py de main, textual
    aire_ab, aire_ar = 1920 - cue - gap, top - gap
    cabe_ab, cabe_ar = aire_ab >= hmax, aire_ar >= hmax
    if lado == "auto":
        return "abajo" if (aire_ab >= aire_ar and cabe_ab) or (cabe_ab and not cabe_ar) else ("arriba" if cabe_ar else None)
    return None if (lado == "abajo" and not cabe_ab) or (lado == "arriba" and not cabe_ar) else lado


dif = [(t, c, h, l) for t in range(0, 1300, 97) for c in range(t + 200, 1920, 113) for h in (90, 160, 400) for l in ("auto", "abajo", "arriba")
       if Z.zona_sub(t, c, h, l, 32)[0] != _lado_mv_viejo(t, c, h, l, 32)]
chk("mv_cara: zonas.zona_sub decide el MISMO lado que la lógica vieja", not dif, dif[:3])
# una lectura por tramo (editar.ocultar_sub_carteles + subs.py)
chk("sub_oculto: sin fondo / eventual / split apagan el sub", Z.sub_oculto("sombra") and Z.sub_oculto("negra", eventual=True)
    and Z.sub_oculto("negra", split=True) and Z.sub_oculto("sombra", con_sub=True, split=True))
chk("sub_oculto: con fondo, con_sub y renglón NO", not Z.sub_oculto("negra") and not Z.sub_oculto("sombra", con_sub=True)
    and not Z.sub_oculto("renglon"))
# cartel_auto: ARRIBA = centro del hueco 0→pelo
sys.path.insert(0, str(REPO / "scripts" / "componer"))
import cartel_auto as CA  # noqa: E402
u = CA.ubicar(800, 200, [(200, 600, 880, 1300)], [], 30)
chk("cartel_auto arriba = centro 0→pelo (y 200, no pegado 370)", u is not None and u[0] == 200, u)
# 03-11 (Leandro): caras del FONDO = obstáculo. H69-R3 ad5 medido: pelo 1134, cara del b-roll y 470-1066 x 263-811, cartel 414 px
chk("hueco_libre sin caras = el hueco entero", Z.hueco_libre(0, 1134, 414, []) == (0, 1134))
chk("hueco_libre H69 ad5: cara del fondo 470-1066 → sub-hueco 0-440", Z.hueco_libre(0, 1134, 414, [(263, 470, 811, 1066)], 136, 944) == (0, 440))
chk("hueco_libre: cara fuera de la X del cartel no cuenta", Z.hueco_libre(0, 1134, 414, [(900, 470, 1070, 1066)], 136, 880) == (0, 1134))
chk("hueco_libre: no entra en ningún sub-hueco → el hueco entero (avisa el control)",
    Z.hueco_libre(0, 1134, 600, [(263, 470, 811, 1066)], 136, 944) == (0, 1134))
chk("caja_pip H69 ad5 (crop 0,400,1080,1520 · alto 0,45 · y 1056) = 0,1056,833,1920",
    Z.caja_pip({"crop": [0, 400, 1080, 1520], "alto": 0.45, "x": 0, "y": 1056}) == (0, 1056, 833, 1920),
    Z.caja_pip({"crop": [0, 400, 1080, 1520], "alto": 0.45, "x": 0, "y": 1056}))
sys.path.insert(0, str(REPO / "scripts" / "verificar"))
import capa_vs_persona as _CP  # noqa: E402
chk("capa_vs_persona: umbrales de cara del fondo = zonas", (_CP.CARA_SCORE, _CP.CARA_SEGURA, _CP.CARA_MIN_PX)
    == (Z.CARA_FONDO_SCORE, Z.CARA_FONDO_SEGURA, Z.CARA_FONDO_MIN_PX) == (0.6, 0.85, 40))

# SIN DATOS sin el modelo: los dos gates salen rc 2 (nunca OK «sin cara medible»)
modelo = REPO / "modelos" / "face_detection_yunet_2023mar.onnx"
if not modelo.exists():
    with tempfile.TemporaryDirectory() as td:
        t = Path(td) / "T"
        (t / "ad1" / "edit").mkdir(parents=True)
        (t / "_edicion.json").write_text(json.dumps({"ad1": {"cartel": "HOLA", "cartel_opts": "--desde 0 --hasta 2"}}), encoding="utf-8")
        for n in ("final_txt.mp4", "final.mp4"):
            (t / "ad1" / "edit" / n).write_bytes(b"")
        for g in ("cartel_centro_hueco.py", "cartel_lado_aire.py"):
            r = subprocess.run([sys.executable, str(REPO / "scripts" / "verificar" / g), str(t), "ad1"], capture_output=True,
                               text=True, encoding="utf-8", errors="replace")
            chk(f"{g} sin modelo = SIN DATOS rc 2", r.returncode == 2 and "SIN DATOS" in r.stdout, (r.returncode, r.stdout[-200:], r.stderr[-200:]))
else:
    print("(SIN DATOS: se prueba sólo sin modelos/ — en el repo limpio el modelo no está)")

print(f"\n{'VERDE' if not FALLAS else 'ROJO'} — {len(FALLAS)} falla(s)")
sys.exit(1 if FALLAS else 0)
