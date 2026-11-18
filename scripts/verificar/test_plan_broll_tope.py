# -*- coding: utf-8 -*-
"""test_plan_broll_tope.py — el plan de b-roll usa la regla de `comun/tope_broll.py` igual que el gate.

17-11 (Leandro «si, pasalo», ritmo Magic Clean v6; reemplaza el tope 2,2 / 2,6 s del 10-10 y la tolerancia de estirado del 12-11):
  el cutaway dura lo que se tarda en decir sus palabras ancla (−0,04 / +0,10 s, `TB.ventana_ancla`), sin tope fijo; el techo es
  el FIN DE FRASE (`TB.cruza_frase` → rojo CRUZA_FRASE, no declarable); persona caminando sigue con 2,0 s; ACCIÓN tiene piso
  2,2 s recortado por el fin de frase; huecos de cara < 0,45 s entre cutaways se cubren (`TB.cubrir_destellos`).
Corre plan_broll EN SECO (`--plan <copia temporal>` sin `--aplicar`) sobre H70-LEAN ad4 con cutaways alargados a propósito.
No toca la pieza.

    python -P scripts/verificar/test_plan_broll_tope.py
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
DL = EDIC.parent
PB = EDIC / "scripts" / "banco" / "plan_broll.py"

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


# ---------------------------------------------------------------- 1 · la fuente es tope_broll
from comun import tope_broll as TB  # noqa: E402
src = PB.read_text(encoding="utf-8")
chk("plan_broll arma la ventana con `TB.ventana_ancla` y cubre destellos con `TB.cubrir_destellos`",
    "TB.ventana_ancla(" in src and "TB.cubrir_destellos(" in src)
chk("plan_broll ya no usa el tope fijo (`TB.evaluar_estirado` / TOPE_3S / TOPE_BROLL_S)",
    "TB.evaluar_estirado(" not in src and "TOPE_3S" not in src and "TOPE_BROLL_S" not in src)
chk("plan_broll mide el fin de frase con `TB.cruza_frase` (código CRUZA_FRASE)", "TB.cruza_frase(" in src and '"CRUZA_FRASE"' in src)


# ---------------------------------------------------------------- 2 · plan_broll en seco con cutaways alargados
def plan_con(proy, pieza, textos, extra=None):
    """salida de plan_broll con el _PLAN-BROLL.json real de la pieza y los `texto` de los cutaways {n: texto} cambiados."""
    plan = json.loads((DL / proy / pieza / "_PLAN-BROLL.json").read_text(encoding="utf-8"))
    for n, t in textos.items():
        plan["cutaways"][n - 1]["texto"] = t
    for n, kv in (extra or {}).items():
        plan["cutaways"][n - 1].update(kv)
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "_PLAN-BROLL.json"
        f.write_text(json.dumps(plan, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([sys.executable, "-P", str(PB), proy, pieza, "--plan", str(f)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", cwd=str(EDIC), timeout=600)
    return r.stdout + r.stderr


def lineas(out, pat):
    return [ln.strip()[:170] for ln in out.splitlines() if re.search(pat, ln)]


LARGO_7 = "dormís mucho mejor, al mes el zumbido te afloja muchísimo"  # #7 ≈ 3,2 s (24,9-28,1) en UNA oración
if (DL / "H70-LEAN" / "ad4" / "_PLAN-BROLL.json").exists():
    out = plan_con("H70-LEAN", "ad4", {7: LARGO_7})
    chk("H70 ad4 · un cutaway de ~3,2 s dentro de una oración: NI rojo NI tolerancia (no hay tope fijo)",
        not lineas(out, r"TOPE_3S|tolerancia|CRUZA_FRASE"), f"→ {lineas(out, 'TOPE_3S|tolerancia|CRUZA_FRASE')}")
    out = plan_con("H70-LEAN", "ad4", {2: "cuando nada te sirvió. Y te hago", 3: "creer que es para siempre."})
    chk("H70 ad4 · un cutaway que tapa el fin de una oración y el arranque de la otra → ROJO CRUZA_FRASE",
        bool(lineas(out, r"^\s*!! CRUZA_FRASE.*#2 ")), f"→ {lineas(out, 'CRUZA_FRASE')}")
    out = plan_con("H70-LEAN", "ad4", {})
    chk("H70 ad4 · el plan real: ni TOPE_3S ni tolerancia ni CRUZA_FRASE",
        not lineas(out, r"TOPE_3S|tolerancia|CRUZA_FRASE"), f"→ {lineas(out, 'TOPE_3S|tolerancia|CRUZA_FRASE')}")
    out = plan_con("H70-LEAN", "ad4", {7: "al mes"}, {7: {"accion": True}})
    chk("H70 ad4 · ACCIÓN anclada a «al mes» (0,34 s): el piso 2,2 s la lleva dentro de la frase (sin CRUZA_FRASE)",
        not lineas(out, r"CRUZA_FRASE") and bool(lineas(out, r"#7 .*acción|ACCION")), f"→ {lineas(out, 'acción|ACCION|CRUZA')}")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
