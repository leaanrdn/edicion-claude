# -*- coding: utf-8 -*-
"""test_sub_chico_capa_densa.py — §15b (24-10): sub CHICO en palabra por encuadre sólo con capa gráfica densa DECLARADA."""
import json
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import auditar_reglas_tanda as A  # noqa: E402

fallas = []


def chk(n, ok):
    print(("PASA " if ok else "FALLA"), n)
    if not ok:
        fallas.append(n)


def caso(ed_pieza, tamano="chico", estilo="palabra", con_cards=False, font=""):
    t = Path(tempfile.mkdtemp(prefix="test_chico_"))
    (t / "ad1" / "edit").mkdir(parents=True)
    (t / "ad1" / "edit" / "job.json").write_text(json.dumps({"estilo": estilo, "sub_tamano": tamano, "font": font}), encoding="utf-8")
    (t / "_edicion.json").write_text(json.dumps({"ad1": ed_pieza}), encoding="utf-8")
    if con_cards:
        (t / "ad1" / "cards").mkdir()
        (t / "ad1" / "cards" / "cards.json").write_text("[]", encoding="utf-8")
    return [x for x in A.config(t, "ad1") if "CHICO" in x]


dens = {"capas": ["cartel", "card"], "motivo": "cartel + card del comentario a la vez"}
chk("sin declarar: rojo", len(caso({"cartel": "HOLA"})) == 1)
chk("GRANDE: nada", caso({"cartel": "HOLA"}, tamano="grande") == [])
chk("declarado cartel+card (existen): verde", caso({"cartel": "HOLA", "sub_chico_capa_densa": dens}, con_cards=True) == [])
chk("declara card pero no hay cards.json: rojo", len(caso({"cartel": "HOLA", "sub_chico_capa_densa": dens})) == 1)
chk("declara cartel pero no lleva: rojo", len(caso({"sub_chico_capa_densa": dens}, con_cards=True)) == 1)
chk("una sola capa: rojo", len(caso({"cartel": "HOLA", "sub_chico_capa_densa": {"capas": ["cartel"], "motivo": "x"}})) == 1)
chk("sin motivo: rojo", len(caso({"cartel": "HOLA", "sub_chico_capa_densa": {"capas": ["placa", "inserts"]}})) == 1)
chk("placa+inserts con motivo: verde", caso({"sub_chico_capa_densa": {"capas": ["placa", "inserts"], "motivo": "placa e inserts juntos"}}) == [])
chk("Instrument Serif CHICO sigue rojo aunque haya capa densa",
    len(caso({"cartel": "HOLA", "sub_chico_capa_densa": dens}, estilo="otro", con_cards=True, font="Instrument Serif")) == 1)
sys.exit(1 if fallas else 0)
