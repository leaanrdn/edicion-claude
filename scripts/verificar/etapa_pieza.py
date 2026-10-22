# -*- coding: utf-8 -*-
"""etapa_pieza.py — los controles del CIERRE que ya se pueden medir, ANTES del render siguiente.

    python scripts/verificar/etapa_pieza.py <TANDA> <pieza> av       (antes de `subs`: sobre edit/av_nosubs.mp4)
    python scripts/verificar/etapa_pieza.py <TANDA> <pieza> texto    (antes de `fx`: sobre final_txt.mp4 / final.mp4)

Lo llama `editar.py` solo (11-10, Leandro: «en el mientras haces cada tarea, lo identifiques y lo hagas bien al
tiro»). Es `cierre_pieza.py --etapa <x>`: MISMOS scripts, umbrales y declarados que el cierre, sobre el intermedio.
Rojo = la pieza no sigue al render (se arregla ahí). Huella en `edit/_etapas.json`: si nada cambió desde la última
corrida verde no se repite. Archivo aparte para que su log (`_logs/etapa_pieza.log`, `_logs/<pieza>_etapa_<x>/`)
no se mezcle con el del cierre (`estado_reno` lee el cierre como verdad).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cierre_pieza  # noqa: E402

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 3 or a[2] not in cierre_pieza.ETAPAS:
        print(__doc__)
        sys.exit(2)
    sys.exit(cierre_pieza.main([a[0], a[1], "--etapa", a[2]] + a[3:]))
