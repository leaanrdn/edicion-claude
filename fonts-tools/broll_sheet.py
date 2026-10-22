# -*- coding: utf-8 -*-
"""Contact-sheet de b-roll con 3 frames por clip (inicio/medio/fin) para identificar
contexto+identidad+remate sin perder cambios internos. DEFAULT para catalogar b-roll.
Uso: python broll_sheet.py <sheet.png> <clip1> <clip2> ...   (o un dir con --dir)"""
import subprocess, sys, os
from pathlib import Path
from PIL import Image, ImageDraw

def dur(p):
    s = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)],
                       capture_output=True, text=True).stdout.strip()
    try: return float(s)
    except: return 6.0

def frames3(clip, tmp, idx):
    d = dur(clip); outs = []
    for k, frac in enumerate((0.12, 0.5, 0.88)):
        o = tmp / f"{idx:02d}_{k}.png"
        subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{d*frac:.2f}","-i",str(clip),
                        "-frames:v","1", str(o)], capture_output=True)
        outs.append(o if o.exists() else None)
    return outs

def build(sheet_path, clips):
    tmp = Path(sheet_path).parent / "_bs_tmp"; tmp.mkdir(parents=True, exist_ok=True)
    cw, ch = 200, 356; rows = len(clips); labelw = 150
    sh = Image.new("RGB", (labelw + 3*cw, rows*ch), "gray"); d = ImageDraw.Draw(sh)
    for i, clip in enumerate(clips):
        y = i*ch
        d.rectangle([0, y, labelw, y+ch], fill=(30,30,30))
        d.text((6, y+8), str(i), fill="yellow")
        d.text((6, y+30), Path(clip).stem[:22], fill="white")
        d.text((6, y+48), Path(clip).stem[22:44], fill="white")
        for k, f in enumerate(frames3(clip, tmp, i)):
            x = labelw + k*cw
            if f: sh.paste(Image.open(f).convert("RGB").resize((cw, ch)), (x, y))
            d.text((x+4, y+4), "IMF"[k], fill="cyan")
    sh.save(sheet_path)
    for f in tmp.glob("*.png"): f.unlink()
    try: tmp.rmdir()
    except OSError: pass
    print(f"OK sheet {sheet_path} | {len(clips)} clips x 3 frames (Inicio/Medio/Fin)")

if __name__ == "__main__":
    args = sys.argv[1:]
    sheet = args[0]; rest = args[1:]
    if rest and rest[0] == "--dir":
        clips = sorted(str(p) for p in Path(rest[1]).glob("*.mp4"))
    else:
        clips = rest
    build(sheet, clips)
