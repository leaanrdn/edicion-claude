# -*- coding: utf-8 -*-
"""test_cartel_ancho.py — §15c (24-10): cartel 75 % default; hasta 94 % SÓLO con 1 renglón (cartel_caracteres + auditar_reglas_tanda)."""
import json
import sys
import tempfile
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import cartel_caracteres as C  # noqa: E402
import auditar_reglas_tanda as A  # noqa: E402

fallas = []


def chk(n, ok):
    print(("PASA " if ok else "FALLA"), n)
    if not ok:
        fallas.append(n)


def veredicto(pct, ren):
    lo, hi = C.rango_ancho(ren)
    return "rojo_alto" if pct > hi else ("rojo_bajo" if pct < lo else "ok")


chk("1 renglón 90 %: ok", veredicto(90, 1) == "ok")
chk("1 renglón 94 %: ok", veredicto(94, 1) == "ok")
chk("1 renglón 95 %: rojo", veredicto(95, 1) == "rojo_alto")
chk("2 renglones 90 %: rojo", veredicto(90, 2) == "rojo_alto")
chk("3 renglones 77 %: ok (75 ± 2)", veredicto(77, 3) == "ok")
chk("renglones sin medir 90 %: rojo (default 75)", veredicto(90, None) == "rojo_alto")
chk("1 renglón 70 %: sigue rojo por bajo", veredicto(70, 1) == "rojo_bajo")


def cfg(texto, opts):
    t = Path(tempfile.mkdtemp(prefix="test_cartel_"))
    (t / "ad1" / "edit").mkdir(parents=True)
    (t / "_edicion.json").write_text(json.dumps({"ad1": {"cartel": [{"texto": texto, "opts": opts}]}}), encoding="utf-8")
    return [x for x in A.config(t, "ad1") if "--ancho-pct" in x and "LEGADO" in x]


# 28-10 (H66 #71): `--ancho-pct` = camino LEGADO (apaga el tamaño por renglón): cualquier valor > 0 se marca UNA vez; 0 = default
chk("auditoría: 1 renglón --ancho-pct 90 → LEGADO", len(cfg("ENVÍO GRATIS", "--ancho-pct 90")) == 1)
chk("auditoría: 1 renglón --ancho-pct 96 → LEGADO", len(cfg("ENVÍO GRATIS", "--ancho-pct 96")) == 1)
chk("auditoría: 2 renglones --ancho-pct 90 → LEGADO", len(cfg("ENVÍO\nGRATIS", "--ancho-pct 90")) == 1)
chk("auditoría: --ancho-pct 75 también LEGADO", len(cfg("ENVÍO\nGRATIS", "--ancho-pct 75")) == 1)
chk("auditoría: --ancho-pct 0 (default) no se marca", cfg("ENVÍO\nGRATIS", "--ancho-pct 0 --fs 70") == [])
chk("auditoría: sin --ancho-pct no se marca", cfg("ENVÍO GRATIS", "--estilo negra") == [])
chk("auditoría: --ancho-pct-renglon NO es legado", cfg("ENVÍO GRATIS", "--ancho-pct-renglon 94") == [])
sys.exit(1 if fallas else 0)
