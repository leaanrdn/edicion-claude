"""verificar_subs.py — cuenta subtítulos que el OCR todavía lee en un clip (ANTES vs DESPUÉS), cada 4 cuadros.
Uso: python verificar_subs.py <clip.mp4> [<clip.mp4> ...]"""
import json, re, subprocess, sys
import numpy as np
from rapidocr_onnxruntime import RapidOCR

ETIQUETA = re.compile(r"MENTR|NENTR|HENTR|60 ?ML|DESCAN|EQUILI|EOUILI|INDUSTR|ARGENTIN|ALIMENT|SUPLEMENT|LABS")
ocr = RapidOCR()
for src in sys.argv[1:]:
    i = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height", "-of", "json", src]))["streams"][0]
    W, H = i["width"], i["height"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    con, etiq, txts = 0, 0, set()
    muestras = range(0, len(fr), 4)
    for k in muestras:
        r, _ = ocr(fr[k])
        etiq += any(ETIQUETA.search(t.upper()) for _, t, _ in (r or []))
        hay = False
        for caja, txt, sc in (r or []):
            ys = [p[1] for p in caja]; xs = [p[0] for p in caja]
            alto, cx = (max(ys) - min(ys)) / H, (max(xs) + min(xs)) / 2 / W
            ancho = (max(xs) - min(xs)) / W
            if sc >= 0.5 and 0.015 <= alto <= 0.09 and abs(cx - 0.5) <= 0.15 and min(ys) >= H * 0.35 \
                    and ancho >= 0.25 and not ETIQUETA.search(txt.upper()):
                hay = True; txts.add(txt)
        con += hay
    print(f"{src}: subtítulo en {con}/{len(muestras)} cuadros · etiqueta del frasco leída en {etiq} · "
          f"{sorted(txts)[:6]}")
