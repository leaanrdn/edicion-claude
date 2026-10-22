"""Tabla de la sesión 3: ms/cuadro SÓLO recorte (RVM+detector + objeto) desde la línea «etapas:» de _log_rapido.txt, y medidas de _rapido.json."""
import json, re
from pathlib import Path

B = Path(r"C:\Users\user\Downloads\EdicionClaude\analisis\_comparar-rvm")
for d in ("F4", "capas-H4-D", "LEJO-F4", "SUSC-F3", "capas-GOTAS-F1", "capas-H4-N"):
    j = json.load(open(B / d / "_rapido.json", encoding="utf-8"))
    log = (B / d / "_log_rapido.txt").read_text(encoding="utf-8", errors="replace")
    et = {}
    for ln in log.splitlines():
        if ln.strip().startswith("etapas:"):
            for it in ln.split("etapas:")[1].split(" · "):
                m = re.match(r"(.+?) ([\d.]+) s$", it.strip())
                if m:
                    et[m.group(1)] = float(m.group(2))
    n = j["cuadros"]
    rec = sum(v for k, v in et.items() if k.startswith("RVM+detector") or k.startswith("objeto tramo"))
    obj = sum(v for k, v in et.items() if k.startswith("objeto tramo"))
    nob = j["cuadros_con_objeto"]
    print(f"{d}: cuadros {n} · tramos {j['tramos']} · recorte {rec:.1f} s = {1000 * rec / n:.0f} ms/cuad (RVM+det {et.get('RVM+detector', 0):.1f} s; objeto {obj:.1f} s"
          + (f" = {1000 * obj / nob:.0f} ms/cuad con objeto" if nob else "") + f") · total mat {et.get('recorte(rapido)', 0):.0f} s · analisis {et.get('analisis(placa+control)', 0):.0f} s"
          f" · IoU sin obj {j['iou_sin_objeto_medio']}/{j['iou_sin_objeto_peor']} · IoU con obj {j['iou_con_objeto_medio']} · alertas {j['cubierto_alertas']} · gate {j['gate_rapido'][:60]}")
    print("   SAM sólo 1.º:", [ln.strip()[:120] for ln in log.splitlines() if "SAM sólo" in ln])
