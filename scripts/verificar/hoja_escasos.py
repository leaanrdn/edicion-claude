# -*- coding: utf-8 -*-
"""Hoja de contacto de los clips LIBRES de una carpeta del banco. Para APROBARLOS, no para buscar.

    python scripts/verificar/hoja_escasos.py medico/ugc pitido/3d sublingual/3d

⛔ CUÁNDO: en toda carpeta con **menos de ~7 libres**. Ahí un pick malo no tiene reemplazo, y el
nombre del archivo alcanza para *encontrar* un clip pero no para *aprobarlo*. Medido el
2026-09-23, mirando los libres de cinco carpetas escasas:

  · `medico/ugc`          3 libres → **0 usables** (dos son un escritorio VACÍO, el otro un render pixar)
  · `pastillas/genericas` 6 → 3  («70 %» y «0 % / 2 % ABSORPTION» quemados)
  · `sublingual/3d`       4 → 3  (uno es una cápsula en agua, no la vía)
  · `pitido/3d`           4 → 3  (uno muestra un AUDÍFONO: la solución de la competencia)

⭐ **Y el descarte también se sostiene con el frame**: yo tenía anotado que `pitido/3d NEW24` traía
«LOUD» quemado. Mirado, **no tiene ningún texto** — y era de los mejores que quedaban.

⚠ Miralos UNA vez y **escribí el veredicto en el doc**: una imagen cuesta sus tokens × las requests
que falten (~175k eq). Esa hoja no se vuelve a abrir. `IMPREVISTOS.md` §5 y §6.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
B = Path.home() / "Downloads" / "BANCO CLIPS MENTRA LABS"
LED = Path.home() / "Downloads" / "EdicionClaude" / "MENTRALABS B-ROLL" / "_LEDGER.json"

if len(sys.argv) < 2:
    sys.exit(__doc__)
led = json.loads(LED.read_text(encoding="utf-8")) if LED.exists() else {}
usados = {Path(str(r)).name for v in (led.get("videos") or {}).values()
          for r in (v.get("clips") or [])}

filas = []
for c in sys.argv[1:]:
    d = B / c
    if not d.exists():
        print(f"!! no existe {c}"); continue
    for p in sorted((x for x in d.glob("*.mp4") if x.name not in usados),
                    key=lambda x: x.name.lower()):
        cap = cv2.VideoCapture(str(p))
        n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        tiles = []
        for fr in (int(n * .15), int(n * .5), int(n * .85)):
            cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, fr))
            ok, im = cap.read()
            if ok:
                tiles.append(cv2.resize(im, (108, int(108 * im.shape[0] / im.shape[1]))))
        cap.release()
        if not tiles:
            continue
        band = np.hstack(tiles)
        et = np.zeros((26, band.shape[1], 3), np.uint8)
        cv2.putText(et, f"{c}/{p.name[:44]}", (3, 17), cv2.FONT_HERSHEY_SIMPLEX, .36,
                    (255, 255, 255), 1, cv2.LINE_AA)
        filas.append(np.vstack([et, band]))
        print(f"   {c}/{p.name}")

if not filas:
    sys.exit("\n(no quedaron clips libres en esas carpetas)")
anc = max(f.shape[1] for f in filas)
filas = [cv2.copyMakeBorder(f, 0, 0, 0, anc - f.shape[1], cv2.BORDER_CONSTANT, value=0)
         for f in filas]
mit = (len(filas) + 1) // 2
A = np.vstack(filas[:mit])
Bx = np.vstack(filas[mit:]) if filas[mit:] else np.zeros((1, anc, 3), np.uint8)
if Bx.shape[0] < A.shape[0]:
    Bx = cv2.copyMakeBorder(Bx, 0, A.shape[0] - Bx.shape[0], 0, 0, cv2.BORDER_CONSTANT, value=0)
out = Path.home() / "Downloads" / "ESCASOS.png"
cv2.imwrite(str(out), np.hstack([A, Bx[:A.shape[0]]]))
print(f"\n{len(filas)} clips -> {out}")
print("⚠ Buscá: TEXTO QUEMADO · el mecanismo o el producto del competidor · lo que el nombre "
      "promete y el clip no muestra. Y anotá el veredicto para no volver a abrirla.")
