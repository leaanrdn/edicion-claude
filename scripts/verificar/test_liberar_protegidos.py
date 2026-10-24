# -*- coding: utf-8 -*-
"""test_liberar_protegidos.py — §32 (24-10, 2.ª vuelta): medios citados desde otro lado NO se borran. Copia en scratch (Downloads falso)."""
import os
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DLF = Path(tempfile.mkdtemp(prefix="test_prot_"))
os.environ["LIBERAR_DL"] = str(DLF)
sys.path.insert(0, str(EDIC / "scripts" / "sistema"))
import liberar_tandas as L  # noqa: E402

fallas = []


def chk(n, ok):
    print(("PASA " if ok else "FALLA"), n)
    if not ok:
        fallas.append(n)


def f(rel, txt="x"):
    p = DLF / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt, encoding="utf-8")
    return p


f("R68/ad7/animar_endcard_01.mp4")          # endcard reciclada: la cita un .py/regla (se simula con protegidos_extra del json real? no: con un doc)
f("R68/ad7/otro.mp4")
f("R68/ad4/musica_cita.wav")                 # la cita el _edicion.json de OTRA tanda
f("R68/ad1/libre.mp4")
f("R68/_edicion.json", "{}")
f("R70/_edicion.json", '{"ad1": {"music": "R68/ad4/musica_cita.wav"}}')
f("R70/ad1/propio.mp4")
c = DLF / "R68"
b, pr = L.partir(c)
nb = sorted(Path(p).name for p, _ in b)
npr = {Path(p).name: why for p, _, why in pr}
chk("endcard citada por protegidos_extra (json): protegida", "animar_endcard_01.mp4" in npr)
chk("medio citado por el _edicion.json de otra tanda: protegido", "musica_cita.wav" in npr and "R70" in npr["musica_cita.wav"])
chk("lo no citado se borra", nb == ["libre.mp4", "otro.mp4"])
L.aplicar(["--aplicar", "tandas", "--tanda", str(c), "--ok-leandro"])
quedan = sorted(p.name for p in c.rglob("*.*") if p.suffix in (".mp4", ".wav"))
chk("tras borrar quedan sólo los protegidos", quedan == ["animar_endcard_01.mp4", "musica_cita.wav"])
chk("la otra tanda queda entera (se borra UNA por corrida)", (DLF / "R70/ad1/propio.mp4").exists())
sys.exit(1 if fallas else 0)
