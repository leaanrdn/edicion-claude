# -*- coding: utf-8 -*-
"""pelo_aroll.py — TOPE DEL PELO de quien habla, medido sobre el A-ROLL (sin b-roll, split ni cartel) — 21-10.

    .venv-voz/Scripts/python.exe scripts/verificar/pelo_aroll.py <proy> <adN> --desde 0 --hasta 2.1 [--paso 0.25]
    (desde código: `from pelo_aroll import pelo_tramo; pelo_tramo(edit_dir, t0, t1)`)

POR QUÉ: el hueco del cartel (centro-centro entre y=0 y el pelo) se mide en el material de la persona, no en `final.mp4`, donde
el b-roll y el split mueven o tapan la cabeza. La capa que usa el motor antes de componer es `edit/av_nosubs_prebroll.mp4`
(a-roll ya con zoom, sin b-roll/split ni subs; la misma que mide `bajar_aroll_titular`); sin ella, `edit/video_concat.mp4`.
Ambas están en el cuadro 1080×1920 final. Si el tramo tiene un split/insert/b-roll que MUEVE a la persona, el hueco que vale es el
del a-roll (Leandro 21-10: «medilo sobre el a-roll de Gonza»).

MIDE igual que `cartel_centro_hueco` (CPU, YuNet): cara de más de 8 % del ancho en la mitad de arriba; pelo ≈ cara.y − 0,10·alto de
cara; devuelve el MÁS ALTO (mínimo y) del tramo. Sin cara medible → None (el cartel queda como estaba).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
DL = Path.home() / "Downloads"
W, H = 540, 960
MODELO = EDIC / "modelos" / "face_detection_yunet_2023mar.onnx"
FUENTES = ("av_nosubs_prebroll.mp4", "video_concat.mp4")


def _cuadros(video, t0, paso, n):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(video), "-vf",
           f"fps={1 / paso:.4f}:round=up,scale={W}:{H}", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    sz, out = W * H * 3, []
    for _ in range(n):
        raw = p.stdout.read(sz)
        if len(raw) < sz:
            break
        out.append(np.frombuffer(raw, np.uint8).reshape(H, W, 3))
    p.stdout.close(); p.wait()
    return out


def fuente_aroll(edit):
    for n in FUENTES:
        if (Path(edit) / n).exists():
            return Path(edit) / n
    return None


def pelo_tramo(edit, t0, t1, paso=0.25):
    """-> dict(pelo=y en px de 1920 (el más alto del tramo), fuente=nombre, n=muestras con cara, pelos=[...]) o None."""
    import cv2
    src = fuente_aroll(edit)
    if src is None or not MODELO.exists():
        return None
    yn = cv2.FaceDetectorYN.create(str(MODELO), "", (W, H), 0.7, 0.3, 5000)
    n = max(1, int(round((t1 - t0) / paso)) + 1)
    pelos = []
    for fr in _cuadros(src, max(0.0, t0), paso, n):
        _, caras = yn.detect(fr)
        if caras is None:
            continue
        for r in caras:
            x, y, w, h = [float(v) for v in r[:4]]
            if w >= 0.08 * W and (y + h / 2) < H * 0.6:
                pelos.append((y - 0.10 * h) * 2)
    if not pelos:
        return None
    return {"pelo": int(round(min(pelos))), "fuente": src.name, "n": len(pelos),
            "mediana": int(round(float(np.median(pelos))))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda"); ap.add_argument("pieza")
    ap.add_argument("--desde", type=float, default=0.0); ap.add_argument("--hasta", type=float, default=3.0)
    ap.add_argument("--paso", type=float, default=0.25)
    a = ap.parse_args()
    t = Path(a.tanda)
    tdir = t if t.is_absolute() else DL / a.tanda
    if not tdir.is_dir():
        sys.path.insert(0, str(EDIC / "scripts" / "comun"))
        import tanda_nombre as _TN
        tdir = _TN.dl_dir(a.tanda)
    r = pelo_tramo(tdir / a.pieza / "edit", a.desde, a.hasta, a.paso)
    print(json.dumps(r, ensure_ascii=False) if r else "sin cara medible (o falta el a-roll)")
    return 0 if r else 1


if __name__ == "__main__":
    sys.exit(main())
