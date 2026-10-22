"""render_lumina_hookpop.py — catálogo de recursos (13-10): muestras de LUMINA (skill /subtitulos-lumina) y HOOKPOP
(skill /ugc-broll-ad build_subs.py hook_anim) sobre el tramo base.mp4 de trabajo/texto. No toca entregados.
Uso: python render_lumina_hookpop.py
"""
import json, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\Users\user\Downloads\_CATALOGO-RECURSOS")
TRAB = ROOT / "trabajo" / "texto"
SK = Path.home() / ".claude" / "skills"
SRC = Path(r"C:\Users\user\Downloads\R70\ad2\edit")


def frame(mp4, t, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", str(out)], check=True)


def lumina():
    sys.path.insert(0, str(SK / "subtitulos-lumina"))
    import subs_lumina as L
    d = TRAB / "lumina"; d.mkdir(exist_ok=True)
    cues = [{"u": "block", "a": 0.6, "b": 2.4, "y": 1250, "lines": [("ESE", "small"), ("ZUMBIDO", "key")]}]
    out = d / "lumina.mp4"
    L.render({"mode": "seco", "cues": cues, "dur": 3.0, "background": str(TRAB / "base.mp4")}, out)
    frame(out, 1.5, d / "f.png")
    Image.open(d / "f.png").convert("RGB").resize((540, 960), Image.LANCZOS).save(ROOT / "img" / "subtitulos" / "LUMINA.jpg", quality=85)


def hookpop():
    d = TRAB / "hookpop"
    if d.exists():
        shutil.rmtree(d)
    (d / "edit").mkdir(parents=True)
    shutil.copy(TRAB / "base.mp4", d / "edit" / "av_nosubs.mp4")
    shutil.copytree(TRAB / "subs" / "ESTANDAR" / "fonts", d / "edit" / "fonts")
    tl = json.load(open(SRC / "timeline.json", encoding="utf-8"))
    words = [dict(w, os=w["s"], oe=w["e"]) for w in tl["words"] if w["e"] <= 3.01 and w["take"] == 0]
    json.dump({"out_end": 3.0, "words": words}, open(d / "edit" / "timeline.json", "w", encoding="utf-8"), ensure_ascii=False)
    cfg = {"root": str(d), "hook_end_time": 3.8, "hook_anim": True}
    json.dump(cfg, open(d / "cfg.json", "w"))
    r = subprocess.run([sys.executable, str(SK / "ugc-broll-ad" / "build_subs.py"), str(d / "cfg.json")], capture_output=True, text=True)
    fin = d / "edit" / "final.mp4"
    if not fin.exists():
        print("ERROR hookpop", r.stdout[-500:], r.stderr[-800:]); return
    ims = []
    for i, t in enumerate((0.89, 0.93, 1.1)):
        p = d / f"f{i}.png"; frame(fin, t, p); ims.append(Image.open(p).convert("RGB"))
    W, H = 360, 640
    canvas = Image.new("RGB", (W * 3, H), "#111"); dr = ImageDraw.Draw(canvas)
    f = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 26)
    for i, im in enumerate(ims):
        canvas.paste(im.resize((W, H), Image.LANCZOS), (i * W, 0))
        dr.rectangle([i * W + 8, 8, i * W + 44, 44], fill="#000a"); dr.text((i * W + 18, 10), str(i + 1), fill="white", font=f)
    canvas.save(ROOT / "img" / "subtitulos" / "HOOKPOP.jpg", quality=85)
    print("OK hookpop")


if __name__ == "__main__":
    for fn in (lumina, hookpop):
        try:
            fn()
        except Exception as e:
            print("FALLA", fn.__name__, repr(e))
