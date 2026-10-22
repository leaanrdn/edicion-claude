"""Hoja de candidatos: 3 cuadros (inicio · medio · final) por clip, con etiqueta, para elegir viendo.

Uso:
  python scripts/sonido_que_no_existe/hoja_candidatos.py <salida.jpg> <etiqueta>=<ruta.mp4> [...]
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

TW, TH = 150, 266  # miniatura 9:16
FUENTE = Path(__file__).resolve().parents[2] / "fonts" / "IBMPlexMono" / "IBMPlexMono-Regular.ttf"


def dur(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(p)],
                       capture_output=True, text=True).stdout
    return float(json.loads(o)["format"]["duration"])


def cuadro(p, t, tmp):
    out = Path(tmp) / f"f{abs(hash((str(p), t)))}.jpg"
    # cover-crop a 9:16 para ver cómo quedaría en vertical
    vf = f"scale={TW}:{TH}:force_original_aspect_ratio=increase,crop={TW}:{TH}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(p), "-frames:v", "1", "-vf", vf, str(out)])
    return Image.open(out).convert("RGB") if out.exists() else Image.new("RGB", (TW, TH))


def main():
    salida, items = sys.argv[1], [a.split("=", 1) for a in sys.argv[2:]]
    font = ImageFont.truetype(str(FUENTE), 13)
    cols = 3  # clips por fila
    cw, ch = 3 * TW + 2 * 2 + 12, TH + 40
    filas = (len(items) + cols - 1) // cols
    hoja = Image.new("RGB", (cols * cw + 10, filas * ch + 10), (16, 17, 21))
    d = ImageDraw.Draw(hoja)
    with tempfile.TemporaryDirectory() as tmp:
        for i, (et, ruta) in enumerate(items):
            x0, y0 = 10 + (i % cols) * cw, 10 + (i // cols) * ch
            try:
                D = dur(ruta)
            except Exception:
                d.text((x0, y0), f"{et}: ERROR", font=font, fill=(255, 80, 80))
                continue
            for j, t in enumerate([0.3, D / 2, max(0.3, D - 0.4)]):
                hoja.paste(cuadro(ruta, t, tmp), (x0 + j * (TW + 2), y0))
            d.text((x0, y0 + TH + 4), f"{et}  ({D:.1f}s)", font=font, fill=(220, 224, 232))
    hoja.save(salida, quality=88)
    print("ok", salida)


if __name__ == "__main__":
    main()
