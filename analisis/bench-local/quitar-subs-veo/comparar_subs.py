"""comparar_subs.py — en 3 cuadros donde el ANTES tiene subtítulo, guarda la zona ANTES | DESPUÉS lado a lado
(PNG para Leandro) y el recorte DESPUÉS solo (para que Gemma juzgue si quedó mancha).
Uso: python comparar_subs.py <antes.mp4> <despues.mp4> <prefijo_salida> <dir_gemma>"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from rapidocr_onnxruntime import RapidOCR

ETIQUETA = re.compile(r"MENTR|NENTR|HENTR|60 ?ML|DESCAN|EQUILI|EOUILI|INDUSTR|ARGENTIN|ALIMENT|SUPLEMENT|LABS")
antes, despues, pref, dg = sys.argv[1:5]
Path(dg).mkdir(parents=True, exist_ok=True)
i = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
    "-show_entries", "stream=width,height", "-of", "json", antes]))["streams"][0]
W, H = i["width"], i["height"]


def leer(src):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)


A, D = leer(antes), leer(despues)
ocr = RapidOCR()
con = []
for k in range(0, len(A), 4):
    r, _ = ocr(A[k][:, :, ::-1])
    for caja, txt, sc in (r or []):
        ys = [p[1] for p in caja]; xs = [p[0] for p in caja]
        if sc >= 0.5 and (max(xs) - min(xs)) / W >= 0.25 and min(ys) >= H * 0.35 and not ETIQUETA.search(txt.upper()):
            con.append((k, int(min(ys)), int(max(ys)))); break
elegidos = [con[0], con[len(con) // 2], con[-1]]
for n, (k, y0, y1) in enumerate(elegidos, 1):
    c0, c1 = max(0, y0 - 220), min(H, y1 + 220)
    a, d = A[k][c0:c1], D[k][c0:c1]
    lado = Image.new("RGB", (W * 2 + 12, c1 - c0 + 40), "white")
    lado.paste(Image.fromarray(a), (0, 40)); lado.paste(Image.fromarray(d), (W + 12, 40))
    dr = ImageDraw.Draw(lado)
    dr.text((10, 10), f"ANTES  (t {k / 24:.1f} s)", fill="black"); dr.text((W + 22, 10), "DESPUES", fill="black")
    lado.save(f"{pref}_{n}.png")
    Image.fromarray(d).save(Path(dg) / f"{Path(pref).name}_{n}_despues.png")
    print(f"{pref}_{n}.png  t={k / 24:.2f}s  zona y{c0}-{c1}")
