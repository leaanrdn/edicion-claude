"""hojas.py — hojas de cuadros con tiempo para extraer recursos visuales de edición.

Por video:  hojas/<NN>_<handle>/A_apertura.jpg  (0–4 s cada 0,25 s, 4×4)
            hojas/<NN>_<handle>/B_01.jpg …       (resto cada 1 s, 5×4 = 20 s por hoja)
Uso: python -P hojas.py <carpeta con videos/> <carpeta salida hojas/>
"""
import os, sys, subprocess, tempfile, glob, json
from PIL import Image, ImageDraw, ImageFont

W = 360  # ancho de cada celda
FONT = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 22)


def cuadros(video, fps, desde, hasta, tmp):
    for f in glob.glob(os.path.join(tmp, "*.jpg")):
        os.remove(f)
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(desde), "-to", str(hasta), "-i", video,
                    "-vf", f"fps={fps},scale={W}:-2", "-q:v", "3", os.path.join(tmp, "%04d.jpg")], check=True)
    fs = sorted(glob.glob(os.path.join(tmp, "*.jpg")))
    return [(desde + i / fps, f) for i, f in enumerate(fs)]


def hoja(lista, cols, salida):
    ims = [Image.open(f).convert("RGB") for _, f in lista]
    h = max(i.height for i in ims)
    rows = (len(ims) + cols - 1) // cols
    out = Image.new("RGB", (cols * W, rows * h), "black")
    for k, ((t, _), im) in enumerate(zip(lista, ims)):
        x, y = (k % cols) * W, (k // cols) * h
        out.paste(im, (x, y))
        d = ImageDraw.Draw(out)
        lab = f"{t:.2f}s"
        d.rectangle([x, y, x + 92, y + 28], fill="black")
        d.text((x + 4, y + 2), lab, fill="yellow", font=FONT)
        d.rectangle([x, y, x + W - 1, y + h - 1], outline="#444")
    out.save(salida, quality=85)


def main(vdir, odir):
    os.makedirs(odir, exist_ok=True)
    tmp = tempfile.mkdtemp()
    for v in sorted(glob.glob(os.path.join(vdir, "*.mp4"))):
        name = os.path.splitext(os.path.basename(v))[0]
        d = os.path.join(odir, name)
        if os.path.exists(os.path.join(d, "A_apertura.jpg")):
            continue
        os.makedirs(d, exist_ok=True)
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                             "-of", "csv=p=0", v]).decode().strip())
        hoja(cuadros(v, 4, 0, min(4, dur), tmp), 4, os.path.join(d, "A_apertura.jpg"))
        resto = cuadros(v, 1, 4, dur, tmp) if dur > 4.5 else []
        for i in range(0, len(resto), 20):
            hoja(resto[i:i + 20], 5, os.path.join(d, f"B_{i // 20 + 1:02d}.jpg"))
        json.dump({"video": v, "duracion": round(dur, 2), "hojas_B": (len(resto) + 19) // 20},
                  open(os.path.join(d, "info.json"), "w"))
        print(name, round(dur), "s", (len(resto) + 19) // 20, "hojas")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
