# -*- coding: utf-8 -*-
"""test_x10_entregable.py — X10 (auditoría 24-10): un solo resolvedor del entregable (`_ruta.entregable_proy` -> `editar.entregable`)
y costura_degrade sin entregable = NO VERIFICADO (rc 1). Sin renders: carpetas y json sintéticos.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_x10_entregable.py"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_x10_"))
import editar  # noqa: E402
import _ruta  # noqa: E402

tanda = T / "H98"
(tanda / "ad1" / "edit").mkdir(parents=True)
(tanda / "ad2" / "edit").mkdir(parents=True)
ent = T / "entrega"
(tanda / "_edicion.json").write_text(json.dumps({"ad1": {"pieza": "ad1-single", "entrega": str(ent)}, "ad2": {"pieza": "ad2-x"}}), encoding="utf-8")

for ad in ("ad1", "ad2"):
    esperado, _, _ = editar.entregable(tanda, ad, editar.Cfg(tanda))
    chk(f"{ad}: entregable_proy == editar.entregable", _ruta.entregable_proy(tanda, ad) == esperado, f"{_ruta.entregable_proy(tanda, ad)} vs {esperado}")
chk("ad1: respeta «entrega» y «pieza»", _ruta.entregable_proy(tanda, "ad1") == ent / "H98-ad1-single.mp4")
chk("ad2: sin «entrega» va a FINAL CLAUDE con «pieza»", _ruta.entregable_proy(tanda, "ad2").name == "H98-ad2-x.mp4"
    and _ruta.entregable_proy(tanda, "ad2").parent.name == "FINAL CLAUDE")
# ya entregado en FINAL CLAUDE/<T>/ (como cards_presentes)
sub = ent / "H98"
sub.mkdir(parents=True)
(sub / "H98-ad1-single.mp4").write_bytes(b"x")
chk("ad1: ya entregado en <entrega>/<T>/ se encuentra", _ruta.entregable_proy(tanda, "ad1") == sub / "H98-ad1-single.mp4")
# los 3 consumidores usan el resolvedor único
for f in ("coherencia.py", "texto_vs_cara_final.py"):
    src = (EDIC / "scripts" / "verificar" / f).read_text(encoding="utf-8")
    chk(f"{f} delega en entregable_proy", "entregable_proy(" in src)
# costura_degrade: split sin entregable -> rc 1 NO VERIFICADO
(tanda / "ad2" / "edit" / "split.json").write_text(json.dumps({"costura_y": 1056, "planos": [{"t0": 1.0, "t1": 3.0, "modo": "split"}]}), encoding="utf-8")
r = subprocess.run([sys.executable, str(EDIC / "scripts" / "verificar" / "costura_degrade.py"), str(tanda), "ad2"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
chk("costura_degrade sin entregable: rc 1 y NO VERIFICADO", r.returncode == 1 and "NO VERIFICADO" in r.stdout, f"rc={r.returncode} {r.stdout[-300:]} {r.stderr[-300:]}")
# sin pantalla dividida y sin entregable: sigue verde (no hay nada que medir)
r = subprocess.run([sys.executable, str(EDIC / "scripts" / "verificar" / "costura_degrade.py"), str(tanda), "ad1"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
chk("costura_degrade sin split: rc 0", r.returncode == 0, f"rc={r.returncode} {r.stdout[-200:]}")

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
