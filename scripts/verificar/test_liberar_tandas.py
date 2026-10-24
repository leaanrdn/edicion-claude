# -*- coding: utf-8 -*-
"""test_liberar_tandas.py — §32 (24-10): `liberar_disco --aplicar tandas` sobre una COPIA de texto en scratch (nunca borra nada real).
Downloads falso via LIBERAR_DL. La huella real de broll_reuso_founder se usa tal cual (lee el FOUNDER real, sólo lectura)."""
import os
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
DLF = Path(tempfile.mkdtemp(prefix="test_liberar_"))
os.environ["LIBERAR_DL"] = str(DLF)
sys.path.insert(0, str(EDIC / "scripts" / "sistema"))
import liberar_tandas as L  # noqa: E402

fallas = []


def chk(n, ok):
    print(("PASA " if ok else "FALLA"), n)
    if not ok:
        fallas.append(n)


def armar():
    t = DLF / "H99"
    for rel, n in (("ad1/edit/final.mp4", 1000), ("ad1/edit/voz.wav", 500), ("ad1/edit/a.npy", 10), ("ad1/img/x.png", 20), ("ad2/m.mov", 30),
                   ("ad1/edit/job.json", 5), ("ad1/guion.md", 5), ("ad1/edit/_INFORME.json", 5), ("_edicion.json", 5),
                   ("FINAL CLAUDE/keep.mp4", 100)):
        f = t / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(b"x" * n)
    return t


t = armar()
m = L.medios(t)
chk("medios = mp4/mov/wav/npy/png (5), sin FINAL CLAUDE", len(m) == 5 and not any("FINAL CLAUDE" in p for p, _ in m))
chk("--seco no borra", L.aplicar(["--aplicar", "tandas", "--seco", "--tanda", str(t)]) == 0 and len(L.medios(t)) == 5)
chk("sin --ok-leandro no borra", L.aplicar(["--aplicar", "tandas", "--tanda", str(t)]) == 0 and len(L.medios(t)) == 5)
rc = L.aplicar(["--aplicar", "tandas", "--tanda", str(t), "--ok-leandro"])
quedan = sorted(p.name for p in t.rglob("*") if p.is_file())
chk("con OK: rc 0 y no quedan medios", rc == 0 and L.medios(t) == [])
chk("queda el texto y FINAL CLAUDE", {"job.json", "guion.md", "_INFORME.json", "_edicion.json", "keep.mp4"} <= set(quedan))
# freno: la huella cambia tras la primera subcarpeta
t2 = DLF / "H98"
for rel in ("ad1/a.mp4", "ad2/b.mp4", "ad3/c.mp4"):
    (t2 / rel).parent.mkdir(parents=True, exist_ok=True)
    (t2 / rel).write_bytes(b"x" * 10)
real = L.huella
llamadas = {"n": 0}


def huella_falsa():
    llamadas["n"] += 1
    return {"hash": "a" if llamadas["n"] == 1 else "b"}


L.huella = huella_falsa
rc2 = L.aplicar(["--aplicar", "tandas", "--tanda", str(t2), "--ok-leandro"])
L.huella = real
chk("huella distinta: FRENA (rc 3) tras la 1.ª subcarpeta", rc2 == 3 and len(L.medios(t2)) == 2)
# seguridad de rutas
try:
    L.resolver_tanda(str(EDIC))
    chk("fuera de Downloads: rechaza", False)
except SystemExit:
    chk("fuera de Downloads: rechaza", True)
h = real()
chk("huella real calculable", "hash" in h and h["clips"] > 0)
sys.exit(1 if fallas else 0)
