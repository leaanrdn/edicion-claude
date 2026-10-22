# -*- coding: utf-8 -*-
"""GATE del plan de rehook ANTES de renderizar (regla vigente, Leandro 05-10).

    python scripts/rehook/validar_plan.py [Downloads/R72/_REHOOK-PLAN.json] [--origenes r67 r68 r69]

Corta (sale 1) si alguna pieza:
  · tiene más de 2 b-rolls o ninguno;
  · no arranca en 0 s, o tiene un hueco o se pisa entre sus b-rolls (van SEGUIDOS);
  · tiene un b-roll de más de 2,5 s;
  · usa un clip del banco que no existe, o cuyo origen no está en --origenes (si se pasa);
  · repite un video de origen dentro de la misma pieza.
Y en todo el plan: ningún clip se repite entre piezas («los clips que se añaden no se deben repetir»).
Un b-roll con `"clip": "IMPACTO"` (generado) se valida por `generar` en `impacto_dir`; si falta, avisa.
Por qué existe: la 3.ª versión del plan (4 clips de 0 a ~9,5 s, el mismo impacto en los 7) se renderizó entera
y se entregó a FINAL CLAUDE sin que nada la frenara.
"""
import argparse
import json
import os
import re
import sys

DL = os.path.join(os.path.expanduser("~"), "Downloads")
MAX_S, TOL = 2.5, 0.02


def origen(clip):
    m = re.match(r"(r\d+-[a-z]+\d+)", os.path.basename(clip).lower())
    return m.group(1) if m else os.path.basename(clip)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan", nargs="?", default=os.path.join(DL, "R72", "_REHOOK-PLAN.json"))
    ap.add_argument("--origenes", nargs="*", default=[])
    a = ap.parse_args()
    plan = json.load(open(a.plan, encoding="utf8"))
    banco = plan.get("banco", os.path.join(DL, "BANCO CLIPS MENTRA LABS"))
    imp_dir = plan.get("impacto_dir", "")
    rojos, avisos, usados = [], [], {}
    for p in plan["piezas"]:
        k = f"{p['T']} {p['h']}"
        b = p.get("broll", [])
        if not 1 <= len(b) <= 2:
            rojos.append(f"{k}: {len(b)} b-rolls (van 1 o 2)")
        if b and abs(b[0]["desde"]) > TOL:
            rojos.append(f"{k}: el 1.er b-roll arranca en {b[0]['desde']} s (va desde 0)")
        for i, x in enumerate(b):
            d = x["hasta"] - x["desde"]
            if d > MAX_S + TOL:
                rojos.append(f"{k}: b-roll {i + 1} dura {d:.2f} s (máx. {MAX_S})")
            if i and abs(x["desde"] - b[i - 1]["hasta"]) > TOL:
                rojos.append(f"{k}: b-roll {i + 1} no va pegado al anterior ({b[i - 1]['hasta']} → {x['desde']})")
        orig_pieza = []
        for x in b:
            c = x["clip"]
            if c == "IMPACTO":
                f = os.path.join(imp_dir, x.get("generar", ""))
                if not os.path.exists(f):
                    avisos.append(f"{k}: falta el clip de IMPACTO {x.get('generar')} (generarlo)")
                continue
            if not os.path.exists(os.path.join(banco, c)):
                rojos.append(f"{k}: no existe {c}")
            o = origen(c)
            generado = os.path.isabs(c)  # clip de IMPACTO ya generado: ruta absoluta, no sale del banco
            if a.origenes and not generado and not any(o.startswith(z.lower()) for z in a.origenes):
                rojos.append(f"{k}: {c} es de origen {o} (permitidos: {' '.join(a.origenes)})")
            if o in orig_pieza:
                rojos.append(f"{k}: dos clips del mismo video de origen ({o})")
            orig_pieza.append(o)
            if c in usados:
                rojos.append(f"{k}: {c} ya va en {usados[c]} (no se repiten entre videos)")
            usados.setdefault(c, k)
    for m in avisos:
        print("⚠", m)
    for m in rojos:
        print("✗", m)
    print(f"{'ROJO' if rojos else 'OK'} · {len(plan['piezas'])} piezas · {len(usados)} clips del banco distintos")
    sys.exit(1 if rojos else 0)


if __name__ == "__main__":
    main()
