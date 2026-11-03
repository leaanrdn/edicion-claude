# -*- coding: utf-8 -*-
"""test_x12_qa_final.py — X12 (auditoría 24-10): «sin music» = NO APLICA (rc 0); el AVISO de cortes_al_compas (rc 3) no tumba
qa_final; un rojo REAL (otro gate rc 1, o cortes_al_compas con rc 1 = crash) sigue dando rc != 0; diagnostico_rojo no culpa al aviso.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_x12_qa_final.py"""
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC))
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_x12_"))

# 1) cortes_al_compas sin music -> rc 0 + «NO APLICA»
tanda = T / "H99"
(tanda / "ad1" / "edit").mkdir(parents=True)
(tanda / "ad1" / "edit" / "job.json").write_text(json.dumps({"music": ""}), encoding="utf-8")
(tanda / "_edicion.json").write_text("{}", encoding="utf-8")
r = subprocess.run([sys.executable, str(EDIC / "scripts" / "musica" / "cortes_al_compas.py"), str(tanda), "ad1"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
chk("cortes_al_compas sin music: rc 0 y NO APLICA", r.returncode == 0 and "NO APLICA" in r.stdout, f"rc={r.returncode} {r.stdout[-200:]} {r.stderr[-200:]}")

# 2) correr_gate: aviso rc 3 de cortes_al_compas -> 0; rojo real sigue != 0
import editar  # noqa: E402
editar.LOGDIR = None
editar.VERBOSE = True


def falso(nombre, rc):
    p = T / nombre
    p.write_text(f"import sys; sys.exit({rc})\n", encoding="utf-8")
    return [sys.executable, str(p)]


chk("correr_gate: cortes_al_compas rc 3 (aviso) -> 0", editar.correr_gate(falso("cortes_al_compas.py", 3), False) == 0)
chk("correr_gate: cortes_al_compas rc 1 (crash) sigue rojo", editar.correr_gate(falso("cortes_al_compas.py", 1), False) == 1)
chk("correr_gate: qa_final_video rc 1 sigue rojo", editar.correr_gate(falso("qa_final_video.py", 1), False) == 1)
chk("correr_gate: qa_final_video rc 3 NO es aviso (rojo)", editar.correr_gate(falso("qa_final_video.py", 3), False) == 3)
chk("correr_gate: rc 0 -> 0", editar.correr_gate(falso("cortes_al_compas.py", 0), False) == 0)
# un paso con aviso + rojo real: el rojo manda
rc = 0
for c in (falso("cortes_al_compas.py", 3), falso("qa_final_video.py", 1)):
    rc = editar.correr_gate(c, False) or rc
chk("paso qa_final: aviso + rojo real -> rc != 0", rc == 1)
rc = 0
for c in (falso("cortes_al_compas.py", 3), falso("qa_final_video.py", 0)):
    rc = editar.correr_gate(c, False) or rc
chk("paso qa_final: aviso + verde -> rc 0", rc == 0)

# 3) diagnostico_rojo: el aviso / NO APLICA no es rojo; un gate real con «!!» sí
import diagnostico_rojo as d  # noqa: E402
now = time.time()
chk("diagnostico: cortes_al_compas con ⛔ no es rojo", not d.Bloque("cortes_al_compas", "  ⛔ FUERA DEL BEAT\n!! x", now, T, "").es_rojo())
chk("diagnostico: NO APLICA no es rojo", not d.Bloque("otro", "ad1: NO APLICA — sin `music`\n!! viejo", now, T, "").es_rojo())
chk("diagnostico: qa_final_video con !! es rojo", d.Bloque("qa_final_video", "!! corte duplicado", now, T, "").es_rojo())
chk("diagnostico: Traceback en cortes_al_compas SÍ es rojo", d.Bloque("cortes_al_compas", "Traceback (most recent call last):\nKeyError", now, T, "").es_rojo())

# 4) 02-11 (F0, OK Leandro): cortes_al_compas SALIÓ del cierre (el script queda suelto; el guard de arriba sigue por logs viejos)
import cierre_pieza as cp  # noqa: E402
chk("cierre: cortes_al_compas fuera de KEYWORDS", "cortes_al_compas" not in cp.KEYWORDS)
src_cp = (EDIC / "scripts" / "verificar" / "cierre_pieza.py").read_text(encoding="utf-8")
chk("cierre: el bucle qa_final saltea cortes_al_compas",
    'if label == "cortes_al_compas":   # 02-11' in src_cp and "fijo_aceptado=lambda t: True" not in src_cp)
chk("diagnostico: qa_final ya no lista cortes_al_compas", "cortes_al_compas" not in d.PASO_LOGS["qa_final"])
src_er = (EDIC / "scripts" / "estado" / "estado_reno.py").read_text(encoding="utf-8")
chk("estado_reno: PASO_DE sin cortes_al_compas", '"cortes_al_compas": "qa_final"' not in src_er)

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
