# -*- coding: utf-8 -*-
"""test_aroll_escala.py — §35-C (24-10): a-roll ENTERO en ventana/PIP declarado pasa; titular_bajo y lo no declarado siguen ROJO."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import aroll_escala as G  # noqa: E402

fallas = []


def chk(n, ok):
    print(("PASA " if ok else "FALLA"), n)
    if not ok:
        fallas.append(n)


D = [(5.0, 9.0)]
S = lambda *pl: {"planos": list(pl)}   # noqa: E731
chk("sin declarar: escala<1 ROJO", len(G.rojos_de(S({"t0": 5, "t1": 8, "escala": 0.6}))) == 1)
chk("declarado + uniforme: verde", G.rojos_de(S({"t0": 5, "t1": 8, "escala": 0.6}), D) == [])
chk("declarado + varias claves iguales: verde", G.rojos_de(S({"t0": 5, "t1": 8, "escala": 0.6, "scale": 0.6}), D) == [])
chk("declarado pero claves distintas: ROJO", len(G.rojos_de(S({"t0": 5, "t1": 8, "escala": 0.6, "scale": 0.7}), D)) >= 1)
chk("declarado pero ejes distintos: ROJO", len(G.rojos_de(S({"t0": 5, "t1": 8, "escala": 0.6, "escala_x": 0.6, "escala_y": 0.8}), D)) >= 1)
chk("declarado pero con crop: ROJO", len(G.rojos_de(S({"t0": 5, "t1": 8, "escala": 0.6, "crop": [0, 0, 1, 1]}), D)) >= 1)
chk("fuera del tramo declarado: ROJO", len(G.rojos_de(S({"t0": 9.5, "t1": 11, "escala": 0.6}), D)) == 1)
chk("titular_bajo SIGUE rojo aunque esté declarado", len(G.rojos_de(S({"t0": 5, "t1": 8, "escala": 0.6, "titular_bajo": True}), D)) >= 1)
chk("clip titular_bajo SIGUE rojo", len(G.rojos_de(S({"t0": 5, "t1": 8, "escala": 0.6, "clip": "x/titular_bajo_1.mp4"}), D)) >= 1)
chk("escala 1,0 / punch-in sin cambio", G.rojos_de(S({"t0": 5, "t1": 8, "escala": 1.3})) == [])

tmp = Path(tempfile.mkdtemp(prefix="test_arolles_"))
(tmp / "ad1" / "edit").mkdir(parents=True)
(tmp / "ad1" / "edit" / "split.json").write_text(json.dumps(S({"t0": 5, "t1": 8, "escala": 0.6})), encoding="utf-8")


def correr(ed):
    (tmp / "_edicion.json").write_text(json.dumps(ed), encoding="utf-8")
    return subprocess.run([sys.executable, str(EDIC / "scripts" / "verificar" / "aroll_escala.py"), str(tmp), "ad1"],
                          capture_output=True, text=True).returncode


chk("CLI sin declaración: rc 1", correr({}) == 1)
chk("CLI con declaración y motivo: rc 0", correr({"ad1": {"aroll_ventana": [{"t0": 4.5, "t1": 9, "formato": "pip", "motivo": "cambio de formato"}]}}) == 0)
chk("CLI declaración SIN motivo: rc 1", correr({"ad1": {"aroll_ventana": [{"t0": 4.5, "t1": 9, "formato": "pip"}]}}) == 1)
sys.exit(1 if fallas else 0)
