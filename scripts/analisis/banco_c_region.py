# -*- coding: utf-8 -*-
"""BANCO C.5 - región del B-ROLL dentro del cuadro, para que el modelo de visión clasifique el b-roll y no al a-roll que lo acompaña.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_c_region.py

En una pantalla dividida o un insert el cuadro trae la doctora (a-roll) Y el b-roll: el modelo ve «persona» aunque el b-roll sea un 3D
(en R68, 8 de los 22 errores de tipo_imagen). Con la geometría del banco B (`_banco/B/sistema/<ref>.json`: composición, costura, caja):
  split_h / split_v  -> la MITAD que más cambia contra el a-roll limpio (caja_sobre_aroll.mascara) es el b-roll; si la referencia no
                        trae a-roll limpio, no se puede decidir y se queda el cuadro entero
  insert             -> la caja del recuadro
  pip / apilado / full -> cuadro entero (el PIP deja la imagen de fondo a pantalla completa)
Salida: _banco/C/region.json  {ref: [{t0,t1,modo:'full'|'recorte',caja:[x0,y0,x1,y1]|null,razon}]}. Regla general, sin nombres ni tiempos.
"""
import json
import sys

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_c_comun import REFS, VERDAD, guardar, hasta_de, video  # noqa: E402

from caja_sobre_aroll import decodificar, mascara, refs_limpios  # noqa: E402

FPS = 5
MARGEN_MITAD = 0.04     # la mitad b-roll debe cambiar al menos esto más que la otra (fracción de píxeles)


def region_ref(ref):
    pl = json.loads((VERDAD / "_banco" / "B" / "sistema" / f"{ref}.json").read_text(encoding="utf8"))["planos"]
    return region_planos(video(ref), pl, hasta_de(ref))


def region_planos(video_path, pl, hasta):
    """pl = planos del banco B (t0,t1,quien,composicion,costura,caja). -> [{t0,t1,modo,caja,razon}] (ver cabecera)."""
    fr = decodificar(video_path, FPS, hasta)
    out = []
    for p in pl:
        r = {"t0": p["t0"], "t1": p["t1"], "modo": "full", "caja": None, "razon": p["composicion"]}
        comp = p["composicion"]
        if comp == "insert" and p.get("caja"):
            r.update(modo="recorte", caja=p["caja"], razon="insert: caja del recuadro")
        elif comp in ("split_h", "split_v") and p.get("costura"):
            refs = refs_limpios(pl, fr, FPS, (p["t0"] + p["t1"]) / 2)
            if refs:
                a = int((p["t0"] + 0.25 * (p["t1"] - p["t0"])) * FPS)
                b = max(a + 1, int(p["t1"] * FPS))
                m = np.array([mascara(fr[i], refs) for i in range(a, min(b, len(fr)))]).mean(0)   # (h, w) fracción de cambio
                c = p["costura"]
                if comp == "split_h":
                    k = int(round(c * m.shape[0]))
                    s1, s2 = float(m[:k].mean()), float(m[k:].mean())
                    caja1, caja2 = [0.0, 0.0, 1.0, c], [0.0, c, 1.0, 1.0]
                else:
                    k = int(round(c * m.shape[1]))
                    s1, s2 = float(m[:, :k].mean()), float(m[:, k:].mean())
                    caja1, caja2 = [0.0, 0.0, c, 1.0], [c, 0.0, 1.0, 1.0]
                if abs(s1 - s2) >= MARGEN_MITAD:
                    r.update(modo="recorte", caja=caja1 if s1 > s2 else caja2,
                             razon=f"{comp}: cambio {s1:.2f} / {s2:.2f} contra el a-roll limpio")
                else:
                    r["razon"] = f"{comp}: las dos mitades cambian igual ({s1:.2f} / {s2:.2f}), cuadro entero"
            else:
                r["razon"] = f"{comp}: sin a-roll limpio de referencia, cuadro entero"
        out.append(r)
    return out


def main():
    res = {}
    for ref in REFS:
        res[ref] = region_ref(ref)
        n = sum(1 for r in res[ref] if r["modo"] == "recorte")
        print(ref, "planos", len(res[ref]), "recortes", n, flush=True)
    guardar("region.json", res)


if __name__ == "__main__":
    main()
