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
chk("ajuste_cuello ≤ tol/2", Z.ajuste_cuello(1304, 1278) == 4 and Z.ajuste_cuello(1304, 1300) == Z.TOL_CENTRO // 2
    and Z.ajuste_cuello(1400, 1278) == 0)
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
# una lectura por tramo
chk("sub convive con cartel con fondo", Z.sub_convive("negra") and not Z.sub_convive("sombra") and not Z.sub_convive("negra", eventual=True))
# subtramos: croma con mask = 'pip'
comp = {"pips": [{"src": "a.mp4", "mask": "m.mp4", "crop": [0, 0, 1080, 1920], "t0": 0, "t1": 6.9, "alto": 1.0, "x": 0, "y": 0}]}
st = Z.subtramos(comp, 0, 4.64)
chk("subtramos croma = un 'pip' con su mask", len(st) == 1 and st[0][2] == "pip" and st[0][3].get("mask"), st)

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
