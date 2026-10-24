"""g2_tira.py <video> <t0> <t1> <fps> <prefijo> [ancho=270] [cols=4] [filas=3] [crop=y0:y1 del lienzo 1080x1920]
Hojas de cuadros con tiempo. Salida: scratchpad/g2/<prefijo>_NN.jpg."""
import sys, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
SP = Path("C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad/g2")
SP.mkdir(exist_ok=True)
v, t0, t1, fps, pre = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
cw = int(sys.argv[6]) if len(sys.argv) > 6 else 270
cols = int(sys.argv[7]) if len(sys.argv) > 7 else 4
rows = int(sys.argv[8]) if len(sys.argv) > 8 else 3
crop = sys.argv[9] if len(sys.argv) > 9 else None
y0, y1 = (0, 1920) if not crop else map(int, crop.split(":"))
tmp = Path(tempfile.mkdtemp(dir=SP))
subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", v, "-vf",
                f"fps={fps},scale=1080:1920:flags=lanczos", "-q:v", "2", str(tmp / "f_%05d.jpg")], check=True)
fr = sorted(tmp.glob("f_*.jpg"))
ch = int(cw * (y1 - y0) / 1080)
font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 18)
per = cols * rows
for s in range(0, len(fr), per):
    sheet = Image.new("RGB", (cols * cw, rows * ch), (30, 30, 30))
    for k, f in enumerate(fr[s:s + per]):
        im = Image.open(f).crop((0, y0, 1080, y1)).resize((cw, ch))
        d = ImageDraw.Draw(im)
        t = t0 + (s + k) / fps
        d.rectangle([0, 0, 78, 22], fill=(0, 0, 0))
        d.text((3, 1), f"{t:.2f}", fill=(255, 255, 0), font=font)
        sheet.paste(im, ((k % cols) * cw, (k // cols) * ch))
    sheet.save(SP / f"{pre}_{s // per:02d}.jpg", quality=85)
print(len(fr), "cuadros ->", len(range(0, len(fr), per)), "hojas")
for f in fr:
    f.unlink()
tmp.rmdir()
