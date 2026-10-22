# -*- coding: utf-8 -*-
"""cabeza_en_fondo.py — ¿DÓNDE queda la cabeza de la persona de un clip de FONDO (pip sobre persona)?

    python scripts/banco/cabeza_en_fondo.py <clip.mp4> [<clip2> ...] --banda-y0 84 --banda-y1 420
    python scripts/banco/cabeza_en_fondo.py --lista clips.txt --banda-y1 445 [--cuadros 5 --paso 0.5 --t0 0]

⛔ POR QUÉ EXISTE (H21 ad5/ad9, H22 ad2 — IMPREVISTOS «H22 ad2 v2»): casi todo el banco `pitido/ugc` son primeros
planos con la cabeza en y 84-420, justo bajo el titular/card; `capa_vs_persona(cartel)` daba ROJO (−315 px) DESPUÉS de
componer. La elección de fondo no medía dónde está la cabeza. Se mide ANTES.

QUÉ HACE: n cuadros por clip (`leer_video`, round=up) a 1080x1920 → rembg isnet-general-use a media resolución →
componentes ≥15000 px → `cabeza_cuello()` (el MISMO detector de `capa_vs_persona.py`). y_cabeza = fila más alta de
la cabeza+cuello (px de 1920). Reporta el MÍN y el MÁX entre cuadros.
VEREDICTO contra la banda reservada [y0, y1] (titular/card): OK si y_cabeza_mín ≥ banda-y1 (la cabeza empieza debajo
de la banda) · ROJO si algún cuadro la mete dentro de la banda · SIN PERSONA si no detecta (fondo sin gente: sirve).
Salida: una línea por clip `OK|ROJO|SIN PERSONA  y_mín  y_máx  clip`. Código de salida 1 si algún ROJO.
Sin `--banda-y1` sólo informa las y. Tarda ~1-2 s por cuadro (CPU/GPU de rembg): cargá pocos clips por vez.
"""
import argparse
import os
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificar"))
from sub_vs_cabeza_pip import cabeza_cuello, leer_video  # noqa: E402

W, H = 1080, 1920


def resolver(c):
    """Acepta ruta o `carpeta/nombre` relativo al banco (con o sin .mp4)."""
    p = Path(c)
    if p.exists():
        return p
    banco = Path.home() / "Downloads" / "BANCO CLIPS MENTRA LABS"
    for cand in (banco / c, banco / (c + ".mp4")):
        if cand.exists():
            return cand
    return p


def ys_cabeza(clip, n, paso, t0, ses):
    import cv2
    from PIL import Image
    from rembg import remove
    fr = leer_video(clip, W, H, t0, paso, n)
    tops = []
    for i in range(len(fr)):
        a = np.array(remove(Image.fromarray(fr[i]).resize((W // 2, H // 2)), session=ses, only_mask=True))
        nl, lab, st, _ = cv2.connectedComponentsWithStats((a > 128).astype(np.uint8))
        mejor = None
        for c in range(1, nl):
            if st[c, cv2.CC_STAT_AREA] < 15000:
                continue
            cc = cabeza_cuello(np.where(lab == c, 255, 0).astype(np.uint8))
            if cc and (mejor is None or cc[1] < mejor):
                mejor = cc[1]
        if mejor is not None:
            tops.append(mejor * 2)
    return tops


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="*")
    ap.add_argument("--lista", help="txt con un clip por línea")
    ap.add_argument("--cuadros", type=int, default=5)
    ap.add_argument("--paso", type=float, default=0.5)
    ap.add_argument("--t0", type=float, default=0.0)
    ap.add_argument("--banda-y0", type=int, default=0)
    ap.add_argument("--banda-y1", type=int, default=None, help="fin (y) de la banda del titular/card")
    a = ap.parse_args()
    clips = list(a.clips)
    if a.lista:
        clips += [l.strip() for l in open(a.lista, encoding="utf-8") if l.strip() and not l.startswith("#")]
    if not clips:
        ap.error("pasá al menos un clip")
    from rembg import new_session
    ses = new_session("isnet-general-use")
    rojo = 0
    for c in clips:
        p = resolver(c)
        try:
            tops = ys_cabeza(p, a.cuadros, a.paso, a.t0, ses)
        except Exception as e:  # clip ilegible
            print(f"ERROR         {e!s:.60}  {c}")
            continue
        if not tops:
            print(f"SIN PERSONA   {'-':>5} {'-':>5}  {os.path.basename(str(p))}")
            continue
        lo, hi = min(tops), max(tops)
        if a.banda_y1 is None:
            v = "INFO"
        elif lo < a.banda_y1:   # la cabeza empieza dentro/arriba del fin de la banda (--banda-y0 queda de informe)
            v, rojo = "ROJO", rojo + 1
        else:
            v = "OK"
        print(f"{v:<13} {lo:>5} {hi:>5}  {os.path.basename(str(p))}", flush=True)
    return 1 if rojo else 0


if __name__ == "__main__":
    sys.exit(main())
