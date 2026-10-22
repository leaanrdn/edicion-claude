"""render_subs_muestra.py — catálogo de recursos (13-10): quema subs.py REAL sobre un tramo corto de muestra
y saca frames sueltos (o una tira) a JPG 540x960.

Uso:
  python render_subs_muestra.py NOMBRE '{"estilo":"4"}' T1[,T2,T3] [--salida img/subtitulos] [--tira]
  - NOMBRE: nombre del archivo (sin .jpg) y de la carpeta de trabajo.
  - JSON: overrides sobre el job base (estilo, karaoke_caja, revela, colores, mv, sub...).
  - T: segundos dentro del tramo (0-3 s) de los frames. Con --tira se juntan lado a lado (360x640 c/u) con «1 · 2 · 3».
Base: trabajo/texto/base.mp4 (R70/ad2 av_nosubs 23.27-26.27 s) + timeline recortado. Nada del entregable se toca.
"""
import json, subprocess, sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import os
os.environ["PYTHONIOENCODING"] = "utf-8"   # subs.py imprime «→» y revienta con cp1252 si hay un preset (13-10)

ROOT = Path(r"C:\Users\user\Downloads\_CATALOGO-RECURSOS")
TRAB = ROOT / "trabajo" / "texto"
SRC = Path(r"C:\Users\user\Downloads\R70\ad2\edit")
SUBS = Path.home() / ".claude" / "skills" / "edicion-aroll" / "subs.py"
DUR = 3.0


def preparar(nombre, over):
    d = TRAB / "subs" / nombre
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    shutil.copy(TRAB / "base.mp4", d / "av_nosubs.mp4")
    tl = json.load(open(SRC / "timeline.json", encoding="utf-8"))
    words = [w for w in tl["words"] if w["e"] <= DUR + 0.01 and w["take"] == 0]
    t0 = dict(tl["takes"][0]); t0["out0"] = 0.0; t0["out1"] = DUR
    tl2 = {"out_end": DUR, "out_total": DUR, "takes": [t0], "words": words}
    json.dump(tl2, open(d / "timeline.json", "w", encoding="utf-8"), ensure_ascii=False)
    job = json.load(open(SRC / "job.json", encoding="utf-8"))
    for k in ("music", "takes", "broll_dir", "root"):
        job.pop(k, None)
    job["takes"] = [{"m": t0["m"], "g": "", "seccion": "x"}]
    job["estilo"] = "montserrat2"
    job.update(over)
    json.dump(job, open(d / "job.json", "w", encoding="utf-8"), ensure_ascii=False)
    return d


def frame(mp4, t, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", str(out)], check=True)


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    nombre, over, ts = a[0], json.loads(a[1]), [float(x) for x in a[2].split(",")]
    sal = ROOT / "img" / (sys.argv[sys.argv.index("--salida") + 1] if "--salida" in sys.argv else "subtitulos")
    tira = "--tira" in sys.argv
    d = preparar(nombre, over)
    r = subprocess.run([sys.executable, str(SUBS), str(d / "job.json")], capture_output=True, text=True, encoding="utf-8", errors="replace")
    fin = d / "final.mp4"
    if not fin.exists():
        print("ERROR subs.py", r.stdout[-800:], r.stderr[-800:]); sys.exit(1)
    sal.mkdir(parents=True, exist_ok=True)
    ims = []
    for i, t in enumerate(ts):
        p = d / f"f{i}.png"; frame(fin, t, p); ims.append(Image.open(p).convert("RGB"))
    if tira:
        W, H = 360, 640
        canvas = Image.new("RGB", (W * len(ims), H), "#111")
        dr = ImageDraw.Draw(canvas)
        f = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 26)
        for i, im in enumerate(ims):
            canvas.paste(im.resize((W, H), Image.LANCZOS), (i * W, 0))
            dr.rectangle([i * W + 8, 8, i * W + 44, 44], fill="#000a")
            dr.text((i * W + 18, 10), str(i + 1), fill="white", font=f)
        canvas.save(sal / f"{nombre}.jpg", quality=85)
    else:
        ims[0].resize((540, 960), Image.LANCZOS).save(sal / f"{nombre}.jpg", quality=85)
    print("OK", sal / f"{nombre}.jpg")


if __name__ == "__main__":
    main()
