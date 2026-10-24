"""Barre clips crudos de Veo y marca los que traen texto quemado en la mitad de abajo (subtítulos inventados).
Uso: python barrer_subs.py <carpeta> [<carpeta> ...]"""
import subprocess, sys, json
from pathlib import Path
import numpy as np
from rapidocr_onnxruntime import RapidOCR

import re
ocr = RapidOCR()
ETIQUETA = re.compile(r"MENTR|NENTR|HENTR|60 ?ML|DESCAN|EQUILI|EOUILI|INDUSTR|ARGENTIN|ALIMENT|SUPLEMENT|LABS")
SALTEAR = ("edit", "_conmarca", "final", "_old", "_logs", "FINAL", "_PREVIEW", "_sinmarca", "MUESTRA")


def cuadro(p, t, W, H):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(p), "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    if len(raw) < W * H * 3:
        return None
    return np.frombuffer(raw[:W * H * 3], np.uint8).reshape(H, W, 3)


res = []
for carpeta in sys.argv[1:]:
    for p in sorted(Path(carpeta).rglob("*.mp4")):
        if any(s in part for part in p.parts for s in SALTEAR) or "sinmarca" in p.name:
            continue
        try:
            info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
                "-show_entries", "stream=width,height:format=duration", "-of", "json", str(p)]))
            W, H = info["streams"][0]["width"], info["streams"][0]["height"]
            dur = float(info["format"]["duration"])
        except Exception:
            continue
        if dur > 12 or H < W:  # clips de Veo: verticales, <= 10 s
            continue
        hallado = []
        for frac in (0.3, 0.6, 0.85):
            f = cuadro(p, dur * frac, W, H)
            if f is None:
                continue
            r, _ = ocr(f[int(H * 0.35):])
            for caja, txt, sc in (r or []):
                xs = [q[0] for q in caja]
                ancho, cx = (max(xs) - min(xs)) / W, (max(xs) + min(xs)) / 2 / W
                t = txt.strip()
                # forma de subtítulo: ancho, centrado, y no es la etiqueta del frasco
                if sc >= 0.6 and len(t) >= 4 and ancho >= 0.25 and abs(cx - 0.5) <= 0.15 \
                        and not ETIQUETA.search(t.upper()):
                    hallado.append(f"{t} [{ancho:.2f}]")
        if hallado:
            res.append((str(p), sorted(set(hallado))[:4]))
            print(f"{p} | {' / '.join(sorted(set(hallado))[:4])}", flush=True)
print(f"== {len(res)} clips con texto abajo")
