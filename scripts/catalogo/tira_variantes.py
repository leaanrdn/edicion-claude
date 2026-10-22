"""tira_variantes.py — catálogo de recursos (13-10): una TIRA lado a lado de N variantes del mismo subtítulo
(mismo frame, distinto override del job). Reusa render_subs_muestra.preparar.
Uso: python tira_variantes.py NOMBRE T '[{"etq":"baja","job":{...}}, {"etq":"alta","job":{...}}]' [--salida img/retoques]
Cada panel: 360x640 con la etiqueta chica abajo-izquierda.
"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_subs_muestra as R


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    nombre, t, vs = a[0], float(a[1]), json.loads(a[2])
    sal = R.ROOT / "img" / (sys.argv[sys.argv.index("--salida") + 1] if "--salida" in sys.argv else "retoques")
    sal.mkdir(parents=True, exist_ok=True)
    W, H = 360, 640
    canvas = Image.new("RGB", (W * len(vs), H), "#111"); dr = ImageDraw.Draw(canvas)
    f = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 24)
    for i, v in enumerate(vs):
        d = R.preparar(f"{nombre}_{i}", v["job"])
        r = subprocess.run([sys.executable, str(R.SUBS), str(d / "job.json")], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if not (d / "final.mp4").exists():
            print("ERROR", r.stdout[-500:], r.stderr[-500:]); sys.exit(1)
        p = d / "f.png"; R.frame(d / "final.mp4", t, p)
        canvas.paste(Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS), (i * W, 0))
        dr.rectangle([i * W + 6, H - 40, i * W + 6 + 12 * len(v["etq"]) + 14, H - 8], fill="#000c")
        dr.text((i * W + 12, H - 38), v["etq"], fill="white", font=f)
    canvas.save(sal / f"{nombre}.jpg", quality=85)
    print("OK", sal / f"{nombre}.jpg")


if __name__ == "__main__":
    main()
