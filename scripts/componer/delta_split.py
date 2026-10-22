"""delta_split.py — cuánto SUBIR al founder en un tramo de pantalla dividida (el `delta` de split.json).

Leandro 29-09 (FOUNDER GON): «el encuadre superior la tenés mal encuadrada (la cabeza en el centro, y si aún así
queda poco espacio para los subtítulos, subir la cabeza un poco más arriba del centro del encuadre)».
Antes el delta se medía como «centro de CARA − 420»: la cara quedaba centrada pero el MENTÓN caía cerca de la
costura, justo donde va la base GDR 1 del ugc-dinámico (en split, SIEMPRE centrada en la costura).

Regla (sobre el video a PANTALLA COMPLETA, antes del split):
  · cabeza = pelo→mentón (mediapipe: óvalo de la cara; el pelo ≈ 0,35 del alto de la cara por encima de la frente)
  · delta_centro = centro de la cabeza − costura/2          (la cabeza centrada en el encuadre de arriba)
  · delta_texto  = mentón + margen − (costura − alto_texto/2)  (el mentón por encima del bloque de texto)
  · delta = max(delta_centro, delta_texto)   — mentón p90 y pelo p10 del tramo (el gesto suelto no manda)

    python scripts/componer/delta_split.py <video_full.mp4> <t0> <t1> [--costura 840] [--alto-texto 300] [--margen 30]

Imprime el delta y los números. No escribe nada: el delta va a mano al split.json de ese tramo.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parent.parent
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
from sub_vs_cabeza_pip import leer_video  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("t0", type=float); ap.add_argument("t1", type=float)
ap.add_argument("--costura", type=int, default=840)
ap.add_argument("--alto-texto", type=int, default=300, help="alto del bloque de la base GDR 1 (px 1080×1920)")
ap.add_argument("--margen", type=int, default=30)
ap.add_argument("--paso", type=float, default=0.25)
a = ap.parse_args()

import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=mpt.BaseOptions(model_asset_path=str(EDIC / "scripts" / "banco" / "face_landmarker.task")),
    running_mode=vision.RunningMode.IMAGE, num_faces=1, min_face_detection_confidence=0.5))
n = int((a.t1 - a.t0) / a.paso)
fr = leer_video(Path(a.video), 540, 960, a.t0, a.paso, n)
pelo, menton, centro = [], [], []
for f in fr:
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f)))
    if not r.face_landmarks: continue
    ys = [p.y * 1920 for p in r.face_landmarks[0]]
    y0, y1 = min(ys), max(ys)
    top = y0 - 0.35 * (y1 - y0)
    pelo.append(top); menton.append(y1); centro.append((top + y1) / 2)
if len(menton) < max(3, n // 4):
    sys.exit(f"!! cara vista en {len(menton)}/{n} cuadros: no alcanza para medir")
p10, p90 = float(np.percentile(pelo, 10)), float(np.percentile(menton, 90))
c = (p10 + p90) / 2
d_centro = c - a.costura / 2
d_texto = p90 + a.margen - (a.costura - a.alto_texto / 2)
delta = int(round(max(d_centro, d_texto)))
print(f"cara vista {len(menton)}/{n} · pelo p10 y{p10:.0f} · mentón p90 y{p90:.0f} · centro cabeza y{c:.0f}")
print(f"delta centro {d_centro:.0f} · delta texto {d_texto:.0f} → DELTA {delta}"
      f"  (en el split: pelo y{p10 - delta:.0f} · mentón y{p90 - delta:.0f} · texto desde y{a.costura - a.alto_texto / 2:.0f})")
if p10 - delta < 0:
    print(f"  aviso: el pelo queda {-(p10 - delta):.0f} px fuera del cuadro (Leandro: «subir un poco más arriba del centro»)")
