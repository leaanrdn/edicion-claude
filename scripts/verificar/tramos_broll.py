# -*- coding: utf-8 -*-
"""Los tramos de B-ROLL de un video de referencia, por CONTENIDO — no por pares de cortes.

    python scripts/verificar/tramos_broll.py "<ruta>/tinn1.mp4"
    python scripts/verificar/tramos_broll.py "<ruta>/tinn6.mp4" --puro   # si NO hay a-roll

⛔ POR QUÉ NO SE CUENTAN CORTES. Emparejarlos de a dos (entrada → salida) presupone que la
referencia alterna a-roll → b-roll → a-roll. **No alterna**: también tiene jump-cuts de a-roll
contra a-roll. Con ese método el conteo **se mueve al mover el umbral** —30 cortes pasaron a 43 al
bajarlo— y daba por insert un tramo que era el doctor con un paciente. Conté el mismo video tres
veces (3, 14 y —el bueno— 13).

⭐ EL MÉTODO: el a-roll de un talking-head es siempre el mismo plano (mismo fondo, luz y ropa), así
que se compara el histograma HSV de cada 0,25 s contra la **MEDIANA de todo el video** —el plano
que más se repite en un talking-head **es** el talking-head, así que la referencia no se elige a
ojo— y el b-roll se despega solo.

⚠ `--puro` para una referencia que es **b-roll puro** (VO sobre b-roll): ahí todo es b-roll y este
método no aplica; se detectan cortes con DOS umbrales y se imprime la diferencia para mirarla.
"""
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
PASO, MIN_TRAMO = 0.25, 0.6

if len(sys.argv) < 2:
    sys.exit(__doc__)
V = Path(sys.argv[1])
PURO = "--puro" in sys.argv
if not V.exists():
    sys.exit(f"!! no existe {V}")
OUT = V.parent / f"TRAMOS_{V.stem}.png"


def hist(im):
    h = cv2.calcHist([cv2.cvtColor(cv2.resize(im, (96, 171)), cv2.COLOR_BGR2HSV)],
                     [0, 1, 2], None, [12, 8, 8], [0, 180, 0, 256, 0, 256])
    return cv2.normalize(h, h).flatten()


cap = cv2.VideoCapture(str(V))
fps = cap.get(cv2.CAP_PROP_FPS) or 25
dur = (cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0) / fps
hs, ts, ims, difs, prev_g = [], [], {}, [], None
t, i = 0.0, 0
if PURO:                                        # b-roll puro: hace falta el detalle por frame
    while True:
        ok, im = cap.read()
        if not ok:
            break
        g = cv2.cvtColor(cv2.resize(im, (128, 228)), cv2.COLOR_BGR2GRAY).astype(np.int16)
        if prev_g is not None:
            difs.append((i / fps, float(np.abs(g - prev_g).mean())))
        prev_g = g
        ims[round(i / fps, 2)] = im
        i += 1
    dur = i / fps
else:
    while t < dur:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, im = cap.read()
        if ok:
            hs.append(hist(im)); ts.append(t); ims[round(t, 2)] = im
        t += PASO
cap.release()

tramos = []
if PURO:
    vals = np.array([d for _, d in difs])
    UA = max(18.0, float(np.percentile(vals, 99)) * 0.55)
    UB = UA * 0.55

    def cortes(um):
        out, ult = [0.0], -9.0
        for tt, d in difs:
            if d > um and tt - ult > 0.7:
                out.append(round(tt, 2)); ult = tt
        return out

    ca, cb = cortes(UA), cortes(UB)
    extra = [x for x in cb if all(abs(x - y) > 0.7 for y in ca)]
    print(f"{V.stem}: {dur:.1f}s · umbral {UA:.1f} -> {len(ca)} planos · {UB:.1f} -> {len(cb)}")
    if extra:
        print(f"  ⚠ el umbral bajo parte {len(extra)} plano(s) más: {extra}")
        print("    (mirar en la hoja: si los dos lados son la misma cosa, es UN plano)")
    b = ca + [dur]
    tramos = list(zip(ca, b[1:]))
else:
    H = np.array(hs)
    ref = np.median(H, axis=0).astype("float32")
    sim = np.array([cv2.compareHist(ref, h.astype("float32"), cv2.HISTCMP_CORREL) for h in H])
    um = float(np.percentile(sim, 55)) * 0.72
    ini = None
    for k, b in enumerate(sim < um):
        if b and ini is None:
            ini = ts[k]
        elif not b and ini is not None:
            if ts[k] - ini >= MIN_TRAMO:
                tramos.append((ini, ts[k]))
            ini = None
    if ini is not None:
        tramos.append((ini, dur))
    print(f"{V.stem}: {dur:.1f}s · {len(ts)} muestras cada {PASO}s · umbral {um:.2f}")

tot = sum(b - a for a, b in tramos)
print(f"\n{'PLANOS' if PURO else 'TRAMOS DE B-ROLL'}: {len(tramos)} · {tot:.1f}s "
      f"({tot/dur*100:.0f} % del video · {len(tramos)/dur*60:.1f}/min)")
tiles = []
for a, b in tramos:
    print(f"   {int(a//60)}:{a%60:05.2f} -> {int(b//60)}:{b%60:05.2f}   {b-a:4.2f}s")
    k = min(ims, key=lambda x: abs(x - (a + b) / 2))
    im = ims[k]
    tt = cv2.resize(im, (120, int(120 * im.shape[0] / im.shape[1])))
    cv2.rectangle(tt, (0, 0), (78, 15), (0, 0, 0), -1)
    cv2.putText(tt, f"{a:.1f}-{b:.1f}", (2, 11), cv2.FONT_HERSHEY_SIMPLEX, 0.32,
                (255, 255, 255), 1, cv2.LINE_AA)
    tiles.append(tt)

if tiles:
    h = max(x.shape[0] for x in tiles)
    tiles = [cv2.copyMakeBorder(x, 0, h - x.shape[0], 0, 0, cv2.BORDER_CONSTANT, value=0)
             for x in tiles]
    filas = [np.hstack(tiles[k:k+8]) for k in range(0, len(tiles), 8)]
    anc = max(f.shape[1] for f in filas)
    filas = [cv2.copyMakeBorder(f, 0, 0, 0, anc - f.shape[1], cv2.BORDER_CONSTANT, value=0)
             for f in filas]
    cv2.imwrite(str(OUT), np.vstack(filas))
    print(f"\n{OUT.name} — el medio de cada tramo")
    print("⚠ Miralo UNA vez y anotá el resultado: una imagen cuesta sus tokens × las requests "
          "que falten (~175k eq). IMPREVISTOS.md §6")
