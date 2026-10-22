"""placas_color.py — PLACAS de color (caja redondeada rellena + texto) sobre el `av_nosubs.mp4` de una pieza que
compone con `marco_pip` (R69 ad3, 04-10: «SEMANA 1» naranja/blanco · «SEMANA 4» amarilla/negro · «SEMANA 8» verde/blanco).
`marco_pip` sólo dibuja carteles blancos o texto con contorno; esto agrega el color que pide la referencia.

    python scripts/componer/placas_color.py <carpeta edit/>

Config `<edit>/placas.json`:
  {"placas": [{"texto": "SEMANA 1", "t0": 5.47, "t1": 7.55, "bg": "#FF7A00", "fg": "#FFFFFF",
               "x": 97, "y": 576, "alto": 173, "fs": 100, "padx": 48, "radio": 36}]}
  x, y = esquina sup. izq. de la caja en 1080×1920 (ref f3: x 9 %, y 30-39 % → 97, 576, alto 173).
Capa entre `marco_pip` y `subs`: el sub queda ENCIMA. IDEMPOTENTE: guarda el `av_nosubs` de marco_pip en
`_compose/av_nosubs_marco.mp4` y siempre parte de él; el audio se copia sin re-codificar. ⛔ Un `marco_pip` nuevo
pisa `av_nosubs.mp4` → volver a correr esto (detecta que el av_nosubs es nuevo por la fecha y lo re-toma).
"""
import json, os, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

EDIT = Path(sys.argv[1]).resolve()
FONT = Path(__file__).resolve().parents[2] / "fonts" / "Montserrat" / "static" / "Montserrat-ExtraBold.ttf"
FPS = 30
cfg = json.load(open(EDIT / "placas.json", encoding="utf-8"))["placas"]
AV, BASE, TMP = EDIT / "av_nosubs.mp4", EDIT / "_compose" / "av_nosubs_marco.mp4", EDIT / "_compose"
TMP.mkdir(exist_ok=True)
if not BASE.exists() or AV.stat().st_mtime_ns != BASE.stat().st_mtime_ns:
    shutil.copy2(AV, BASE)          # salida nueva de marco_pip (o primera vez): es la base
    print("base = av_nosubs de marco_pip (copiada)")

def hexrgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

ins, fc, cur, n = ["-i", str(BASE)], [], "0:v", 1
for k, p in enumerate(cfg):
    # ⛔ 07-10 ESTÁNDAR FIJO (scripts/comun/texto_estandar.py): sin `fs` en la placa = ascendente 49 px; `fs` explícito lo pisa
    # sólo si Leandro lo pide (antes default 100). La placa es de UN renglón: si el texto pasa 784 px, partirla en dos placas.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
    from texto_estandar import fs_para, ANCHO_MAX as ANCHO_STD
    fs = p.get("fs") or fs_para(FONT, 1080)
    padx, alto, rad = p.get("padx", 48), p.get("alto", 173), p.get("radio", 36)
    f = ImageFont.truetype(str(FONT), fs)
    if f.getlength(p["texto"]) > ANCHO_STD:
        print(f"!! placa {k} «{p['texto']}»: {f.getlength(p['texto']):.0f} px > {ANCHO_STD} (estándar): partirla en dos placas")
    tw = f.getlength(p["texto"]); bw = int(tw + 2 * padx)
    im = Image.new("RGBA", (bw, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, bw - 1, alto - 1], radius=rad, fill=hexrgb(p["bg"]) + (255,))
    bb = d.textbbox((0, 0), p["texto"], font=f)
    d.text(((bw - (bb[2] - bb[0])) / 2 - bb[0], (alto - (bb[3] - bb[1])) / 2 - bb[1]), p["texto"], font=f, fill=hexrgb(p["fg"]) + (255,))
    png = TMP / f"placa{k}.png"; im.save(png)
    f0, f1 = round(p["t0"] * FPS), round(p["t1"] * FPS)
    en = f"between(t,{(f0 - 0.5) / FPS:.4f},{(f1 - 0.5) / FPS:.4f})"
    ins += ["-i", str(png)]
    fc.append(f"[{cur}][{n}:v]overlay={p['x']}:{p['y']}:enable='{en}'[pl{k}]"); cur = f"pl{k}"
    print(f"placa {k}: «{p['texto']}» {bw}x{alto} en ({p['x']},{p['y']}) · {p['t0']:.2f}-{p['t1']:.2f} s")
    n += 1
OUT = TMP / "av_placas_tmp.mp4"
r = subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", ";".join(fc), "-map", f"[{cur}]", "-map", "0:a?",
                    "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "copy", str(OUT)],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
if r.returncode: sys.exit("ffmpeg falló:\n" + r.stderr[-2500:])
shutil.move(OUT, AV)
t = BASE.stat().st_mtime_ns; os.utime(AV, ns=(t, t))       # misma fecha = «es mío» en la próxima corrida
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)
print(f"OK -> {AV}  ({dur(AV):.3f} s, base {dur(BASE):.3f} s)")
