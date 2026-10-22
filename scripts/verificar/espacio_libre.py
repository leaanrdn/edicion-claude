# -*- coding: utf-8 -*-
"""espacio_libre.py — ¿DÓNDE entra un cartel en un tramo? Bandas verticales libres de cabeza+cuello (de TODAS
las personas en cuadro) y de las capas ya quemadas (subtítulo, insert), medidas cuadro a cuadro, en números.

    python scripts/verificar/espacio_libre.py <video_sin_cartel.mp4> --desde 0 --hasta 3 \
        [--sin-capas <video_sin_subs.mp4>] [--x 54,1026] [--margen 30] [--paso 0.25] [--sin-caja x0,y0,x1,y1]

- Personas: `rembg` (isnet-general-use) sobre el cuadro, componente conexo, cabeza+cuello como `sub_vs_cabeza_pip`
  (del tope del alfa a la fila de los hombros). Cuenta si su caja x solapa con la franja `--x` (± margen).
- Capas: con `--sin-capas`, la diferencia de píxeles entre los dos videos (p. ej. `final.mp4` vs `av_nosubs.mp4`
  = el subtítulo) se reserva entera.
- Zona de lectura: y 0-1920 (cuadro entero; zona segura FUERA, T1 22-10). Devuelve, por cuadro y para TODO el tramo (intersección), las bandas
  libres con su alto: el cartel tiene que entrar en UNA de las del tramo (o partirse en tramos más cortos).

Nació el 04-10 (R68 ad1/ad3/ad5, carteles del hook agrandados al tamaño de su referencia): el espacio se medía a
mano con capa_vs_persona por prueba y error (render → gate → mover). Esto da el hueco ANTES de renderizar.
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from sub_vs_cabeza_pip import cabeza_cuello, leer_video  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
W, H = 1080, 1920
Y0, Y1 = 0, 1920            # 22-10 noche (T1): zona segura FUERA; era 230-1460


def libres(ocup, y0=Y0, y1=Y1):
    """complemento de los intervalos `ocup` dentro de [y0, y1]."""
    out, cur = [], y0
    for a, b in sorted(ocup):
        if b <= cur:
            continue
        if a > cur:
            out.append((cur, min(a, y1)))
        cur = max(cur, b)
        if cur >= y1:
            break
    if cur < y1:
        out.append((cur, y1))
    return [(a, b) for a, b in out if b - a > 0]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--sin-capas", help="mismo video SIN las capas a reservar (subtítulo): la diferencia se reserva")
    ap.add_argument("--desde", type=float, default=0.0)
    ap.add_argument("--hasta", type=float, default=3.0)
    ap.add_argument("--paso", type=float, default=0.25)
    ap.add_argument("--x", default="54,1026", help="franja horizontal del cartel (default 90 %% centrado)")
    ap.add_argument("--margen", type=int, default=30)
    ap.add_argument("--min-area", type=int, default=15000, help="px² mínimos de una persona (en 540×960)")
    ap.add_argument("--sin-caja", action="append", default=[], help="x0,y0,x1,y1 que se borra del alfa (PIP)")
    a = ap.parse_args()
    from rembg import new_session, remove
    from PIL import Image
    ses = new_session("isnet-general-use")
    fx0, fx1 = (int(v) for v in a.x.split(","))
    n = max(1, int(round((a.hasta - a.desde) / a.paso)))
    V = leer_video(a.video, W, H, a.desde, a.paso, n)
    S = leer_video(a.sin_capas, W, H, a.desde, a.paso, n) if a.sin_capas else None
    total = None
    print(f"===== {Path(a.video).parent.parent.name}/{Path(a.video).name} {a.desde:.2f}-{a.hasta:.2f}s · x {fx0}-{fx1}"
          f" · margen {a.margen}")
    for i in range(len(V)):
        t = a.desde + i * a.paso
        ocup, desc = [], []
        base = S[i] if S is not None and i < len(S) else V[i]
        if S is not None and i < len(S):
            d = np.abs(V[i].astype(np.int16) - S[i].astype(np.int16)).max(2) > 60
            d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
            ys, xs = np.where(d)
            if len(ys) > 300 and xs.max() >= fx0 and xs.min() <= fx1:
                ocup.append((ys.min() - 10, ys.max() + 10))
                desc.append(f"capa {ys.min()}-{ys.max()}")
        alfa = np.array(remove(Image.fromarray(base).resize((540, 960)), session=ses, only_mask=True))
        for cj in a.sin_caja:
            x0, y0, x1, y1 = (int(v) // 2 for v in cj.split(","))
            alfa[y0:y1, x0:x1] = 0
        nlab, lab, st, _ = cv2.connectedComponentsWithStats((alfa > 128).astype(np.uint8))
        for c in range(1, nlab):
            if st[c, cv2.CC_STAT_AREA] < a.min_area:
                continue
            cc = cabeza_cuello(np.where(lab == c, 255, 0).astype(np.uint8))
            if cc is None:
                continue
            x0, y0, x1, y1 = (int(v) * 2 for v in cc)
            if x1 + a.margen < fx0 or x0 - a.margen > fx1:
                continue
            ocup.append((y0 - a.margen, y1 + a.margen))
            desc.append(f"cabeza+cuello y {y0}-{y1} x {x0}-{x1}")
        lib = libres(ocup)
        total = lib if total is None else [(max(p, q), min(r, s)) for p, r in total for q, s in lib
                                           if min(r, s) > max(p, q)]
        print(f"  {t:5.2f}s  " + (" · ".join(desc) or "nada") + "  → libre " +
              ", ".join(f"{p}-{q} ({q - p})" for p, q in lib))
    print("TRAMO ENTERO libre: " + (", ".join(f"y {p}-{q} ({q - p} px)" for p, q in total) if total else "NINGUNA banda"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
