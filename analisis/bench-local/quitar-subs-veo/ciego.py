"""ciego.py — arma la prueba a ciegas para Gemma: 6 recortes DESPUÉS + 2 controles (misma zona, cuadro sin subtítulo
nunca tocado), con nombres neutros y orden mezclado. Además mide TEXTURA (varianza del laplaciano) dentro de la franja
rellenada vs la misma franja en cuadros sin subtítulo: si el relleno quedó liso, la textura cae.
Uso: python ciego.py <dir_salida>"""
import json, random, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

import cv2

S = Path(__file__).parent
base = Path(r"C:\Users\user\Downloads\MUESTRA-QUITAR-SUBS-VEO")
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
# (clip, cuadros con subtítulo, cuadros control sin subtítulo, zona del recorte, franja del texto)
CLIPS = [("clip1_R74-ad3", [132, 160, 188], [40, 80], (976, 1280), (1179, 1251)),
         ("clip2_R68-ad6", [76, 104, 128], [12, 170], (653, 1137), (857, 934))]


def cuadro(src, k):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vf", f"select=eq(n\\,{k})", "-vframes", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw[:720 * 1280 * 3], np.uint8).reshape(1280, 720, 3)


def textura(img):
    return float(cv2.Laplacian(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY), cv2.CV_64F).var())


items, clave = [], {}
for clip, con, sin, (c0, c1), (t0, t1) in CLIPS:
    d = base / f"{clip}_DESPUES.mp4"; a = base / f"{clip}_ANTES.mp4"
    tx_rell = [textura(cuadro(d, k)[t0:t1, 60:660]) for k in con]
    tx_ctrl = [textura(cuadro(a, k)[t0:t1, 60:660]) for k in sin]
    print(f"{clip}: textura franja rellenada {np.mean(tx_rell):.0f} · misma franja sin subtítulo nunca tocada "
          f"{np.mean(tx_ctrl):.0f} (ratio {np.mean(tx_rell) / np.mean(tx_ctrl):.2f})")
    for k in con:
        items.append((cuadro(d, k)[c0:c1], f"{clip} c{k} RELLENADO"))
    for k in sin[:1]:
        items.append((cuadro(a, k)[c0:c1], f"{clip} c{k} CONTROL"))
random.seed(7); random.shuffle(items)
for n, (img, lab) in enumerate(items):
    nom = f"img_{chr(97 + n)}.png"
    Image.fromarray(img).save(out / nom); clave[nom] = lab
(S / "ciego_clave.json").write_text(json.dumps(clave, indent=1), encoding="utf-8")
print("clave:", clave)
