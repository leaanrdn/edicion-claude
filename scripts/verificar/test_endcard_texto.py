# -*- coding: utf-8 -*-
"""test_endcard_texto.py — la capa de la endcard NUEVA (H74, 12-11) se arma con lo de la casa y la MUESTRA = el clip.

Copia la forma de test_aroll_escala.py (chk + lista de fallas + exit 1). Mide la capa DIBUJADA, no el código:
  1. titular: el renglón más largo mide lo que pide `texto_estandar.fs_cartel()` (el 75 % de cartel_ancho.json + tope de
     mayúscula), no un tamaño propio  ·  2. tilde: el verde de la casa (`placa_png.TEMA["ok"]`)  ·
  3. MUESTRA = clip: `cubrir()` (PIL) y `filtro_ffmpeg()` recortan el mismo cuadro  ·  4. nada pisa la barra blanca.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts"))
sys.path.insert(0, str(EDIC / "scripts" / "componer"))
from comun import texto_estandar as T  # noqa: E402
import endcard_texto as E  # noqa: E402
import placa_png  # noqa: E402

fallas = []


def chk(n, ok, det=""):
    print(("PASA " if ok else "FALLA"), n, det)
    if not ok:
        fallas.append(n)


TIT = ["Bajale el volumen", "al pitido."]
capa = E.capa_endcard("|".join(TIT), "60 días de garantía|Envío gratis|3 cuotas sin interés")
a = np.asarray(capa).astype(int)

# 1. ancho de tinta dorada del renglón 1 (dorado = R alto, B bajo; la sombra es negra)
oro = (a[..., 3] > 0) & (a[..., 0] - a[..., 2] > 40)
fs = T.fs_cartel(TIT, E.SERIF)
alto1 = round(fs * 1.02)
cols = np.where(oro[150:150 + alto1].any(0))[0]
ref = Image.new("L", (E.W, 400), 0)   # tinta DIBUJADA al tamaño de fs_cartel (getbbox de esta serif da +7 px de más)
ImageDraw.Draw(ref).text((20, 20), TIT[0], font=ImageFont.truetype(str(E.SERIF), fs), fill=255)
c_ref = np.where((np.asarray(ref) > 0).any(0))[0]
esperado = int(c_ref[-1] - c_ref[0] + 1)
medido = int(cols[-1] - cols[0] + 1) if len(cols) else 0
chk("titular largo: ancho de fs_cartel", abs(medido - esperado) <= 4, f"(medido {medido} px · fs_cartel {esperado} px)")

# 1b. titular CORTO: el tope de mayúscula de la casa (CAP_MAX_CARTEL, 140 px). Un tamaño propio «al 75 %» sin tope
#     hacía crecer «Ya.» hasta salirse del cuadro: es lo que RESTAR evita al usar fs_cartel.
c2 = np.asarray(E.capa_endcard("Ya.", "Envío gratis")).astype(int)
m2 = (c2[..., 3] > 0) & (c2[..., 0] - c2[..., 2] > 40)
f2 = np.where(m2[:1240].any(1))[0]
cap_y = int(f2[-1] - f2[0] + 1) if len(f2) else 9999
chk("titular corto: respeta el tope de mayúscula", cap_y <= T.CAP_MAX_CARTEL * 1.15, f"(alto de tinta de «Ya.» {cap_y} px · tope de mayúscula {T.CAP_MAX_CARTEL} px)")

# 2. el verde del tilde
verde = tuple(int(placa_png.TEMA["ok"][i:i + 2], 16) for i in (1, 3, 5))
n = int(((a[..., 0] == verde[0]) & (a[..., 1] == verde[1]) & (a[..., 2] == verde[2]) & (a[..., 3] == 255)).sum())
chk("tilde con el verde de la casa", n > 500, f"({n} px {placa_png.TEMA['ok']})")

# 3. MUESTRA = clip: el mismo recorte en PIL y en ffmpeg (fondo sintético 720×1280, como sale Veo 9:16)
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    yy, xx = np.mgrid[0:1280, 0:720]
    src = np.stack([(xx * 255 // 719), (yy * 255 // 1279), ((xx // 40 + yy // 40) % 2) * 255], -1).astype(np.uint8)
    Image.fromarray(src).save(td / "fondo.png")
    Image.new("RGBA", (E.W, E.H), (0, 0, 0, 0)).save(td / "vacia.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(td / "fondo.png"), "-i", str(td / "vacia.png"),
                    "-filter_complex", E.filtro_ffmpeg(120), "-frames:v", "1", str(td / "ff.png")], check=True)
    pil = np.asarray(E.cubrir(Image.open(td / "fondo.png").convert("RGB"), subir=120)).astype(int)
    ff = np.asarray(Image.open(td / "ff.png").convert("RGB")).astype(int)
    dif = float(np.abs(pil - ff)[..., :2].mean())   # R/G = degradés (posición); B = damero (bordes, re-muestreo distinto)
    chk("MUESTRA (PIL) = clip (ffmpeg): mismo recorte", pil.shape == ff.shape and dif < 2.0, f"(dif media R/G {dif:.2f})")

# 4. las tildes terminan antes de la barra blanca
filas_txt = np.where(((a[..., 3] > 200) & (a[..., 0] > 200) & (a[..., 1] > 200) & (a[..., 2] > 200))[:E.H - 104].any(1))[0]
chk("las tildes no pisan la barra", len(filas_txt) and filas_txt[-1] < E.H - 104 - 20, f"(última fila de texto {filas_txt[-1] if len(filas_txt) else '-'})")

print("\n" + ("OK" if not fallas else f"{len(fallas)} FALLA(S): " + " · ".join(fallas)))
sys.exit(1 if fallas else 0)
