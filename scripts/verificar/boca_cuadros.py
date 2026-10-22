# -*- coding: utf-8 -*-
"""boca_cuadros.py — apertura de boca por cuadro con mediapipe (sin Gemma, sin mirar frames).

  .venv-voz/Scripts/python.exe scripts/verificar/boca_cuadros.py <video> <t0> <t1> [--crop X Y W H]

Imprime por cuadro (30 fps): t, jawOpen (blendshape 0-1), apertura labial (labio inf - sup / alto de cara),
caja de la boca en píxeles del cuadro entero y, con --crop, si la boca cae DENTRO del recorte.
Cerrada = jawOpen < 0,05 y apertura < 0,02 (umbral de H60 ad4, 20-10).
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision

RAIZ = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("t0", type=float); ap.add_argument("t1", type=float)
ap.add_argument("--crop", nargs=4, type=int)
a = ap.parse_args()
lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=mpt.BaseOptions(model_asset_path=str(RAIZ / "scripts" / "banco" / "face_landmarker.task")),
    output_face_blendshapes=True, num_faces=1))
tmp = Path(tempfile.mkdtemp(prefix="boca_"))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a.t0), "-t", str(a.t1 - a.t0), "-i", a.video,
                "-vf", "fps=30", str(tmp / "%04d.png")], check=True)
for i, p in enumerate(sorted(tmp.glob("*.png"))):
    t = a.t0 + i / 30
    im = cv2.imread(str(p)); H, W = im.shape[:2]
    r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(im, cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks:
        print(f"{t:.3f} sin cara"); continue
    L = r.face_landmarks[0]
    jaw = next(b.score for b in r.face_blendshapes[0] if b.category_name == "jawOpen")
    ys = [l.y for l in L]; hcara = (max(ys) - min(ys)) * H
    ap_ = (L[14].y - L[13].y) * H / hcara
    xs = [L[k].x * W for k in (61, 291)]; yy = [L[k].y * H for k in (0, 17)]
    box = (int(min(xs)), int(min(yy)), int(max(xs)), int(max(yy)))
    dentro = ""
    if a.crop:
        x, y, w, h = a.crop
        dentro = " DENTRO" if box[0] >= x and box[2] <= x + w and box[1] >= y and box[3] <= y + h else " FUERA"
    print(f"{t:.3f} jaw={jaw:.3f} ap={ap_:.3f} boca={box}{dentro} {'CERRADA' if jaw < 0.05 and ap_ < 0.02 else 'abierta'}")
