#!/usr/bin/env python3
"""font_match.py — identifica la fuente MAS PARECIDA a una captura, offline, sin uploads.

Renderiza la MISMA palabra en cada fuente de un directorio (tu banco + Google Fonts) y
puntua la similitud de forma contra el recorte. Devuelve un ranking chico (barato en tokens).

Uso:
  python font_match.py --sample recorte.png --text "Palabra" [--fonts DIR ...] [--top 12]

- --sample: recorte PNG/JPG de UNA palabra (o pocas), texto claro sobre fondo plano.
- --text:  qué dice el recorte, EXACTO (respeta mayúsculas/minúsculas). Es lo que se renderiza.
- --fonts: uno o más directorios con .ttf/.otf (por defecto el banco del estudio + gfonts si existe).
Sale un ranking por score (1.0 = idéntico) + escribe font_match.json al lado del sample.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

BANK = r"C:/Users/user/Downloads/EdicionClaude/fonts"
GFONTS = r"C:/Users/user/Downloads/EdicionClaude/fonts-tools/gfonts"

def load_mask(img):
    """gris -> mascara binaria de TINTA (ink=1), autodetecta polaridad por el borde."""
    g = np.asarray(img.convert("L"), dtype=np.uint8)
    # Otsu
    hist = np.bincount(g.ravel(), minlength=256).astype(float)
    tot = g.size; sumT = np.dot(np.arange(256), hist)
    wB=0.0; sumB=0.0; best=-1; thr=127
    for t in range(256):
        wB+=hist[t];
        if wB==0: continue
        wF=tot-wB
        if wF==0: break
        sumB+=t*hist[t]
        mB=sumB/wB; mF=(sumT-sumB)/wF
        v=wB*wF*(mB-mF)**2
        if v>best: best=v; thr=t
    binr = g>thr  # True = mas claro
    # el fondo = mayoria en el borde
    border = np.concatenate([binr[0,:],binr[-1,:],binr[:,0],binr[:,-1]])
    bg_is_light = border.mean()>0.5
    ink = (~binr) if bg_is_light else binr   # ink=1
    return ink.astype(np.uint8)

def crop_ink(m):
    ys,xs=np.where(m>0)
    if len(xs)==0: return m
    return m[ys.min():ys.max()+1, xs.min():xs.max()+1]

def norm_height(m, H=120):
    m=crop_ink(m)
    h,w=m.shape
    if h==0 or w==0: return np.zeros((H,H),np.uint8)
    nw=max(1,int(round(w*H/h)))
    im=Image.fromarray((m*255).astype(np.uint8)).resize((nw,H), Image.LANCZOS)
    return (np.asarray(im)>110).astype(np.uint8)

def score(a, b):
    """similitud entre dos mascaras normalizadas por altura: IoU alineado + ratio de ancho."""
    Wa=a.shape[1]; Wb=b.shape[1]
    W=max(Wa,Wb)
    pa=np.zeros((a.shape[0],W),np.uint8); pa[:,:Wa]=a
    pb=np.zeros((b.shape[0],W),np.uint8); pb[:,:Wb]=b
    inter=np.logical_and(pa,pb).sum(); union=np.logical_or(pa,pb).sum()
    iou=inter/union if union else 0.0
    wr=min(Wa,Wb)/max(Wa,Wb) if max(Wa,Wb) else 0.0   # penaliza ancho/tracking distinto
    return 0.75*iou + 0.25*wr, iou, wr

def render(text, font_path, H=120):
    try: f=ImageFont.truetype(font_path, size=H)
    except Exception: return None
    tmp=Image.new("L",(10,10)); d=ImageDraw.Draw(tmp)
    try: bb=d.textbbox((0,0),text,font=f)
    except Exception: return None
    w=bb[2]-bb[0]; h=bb[3]-bb[1]
    if w<=0 or h<=0: return None
    im=Image.new("L",(w+20,h+20),0); d=ImageDraw.Draw(im)
    d.text((10-bb[0],10-bb[1]),text,fill=255,font=f)
    return (np.asarray(im)>110).astype(np.uint8)

def find_fonts(dirs):
    out=[]
    for d in dirs:
        p=Path(d)
        if not p.exists(): continue
        for ext in ("*.ttf","*.otf","*.TTF","*.OTF"):
            out+=list(p.rglob(ext))
    # dedup por nombre de archivo
    seen={};
    for f in out: seen.setdefault(f.name.lower(), f)
    return list(seen.values())

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--sample",required=True); ap.add_argument("--text",required=True)
    ap.add_argument("--fonts",nargs="*",default=None); ap.add_argument("--top",type=int,default=12)
    a=ap.parse_args()
    dirs=a.fonts or [BANK, GFONTS]
    sample=load_mask(Image.open(a.sample))
    sref=norm_height(sample)
    fonts=find_fonts(dirs)
    if not fonts: print("no encontre fuentes en:", dirs); return
    rows=[]
    for fp in fonts:
        r=render(a.text, str(fp))
        if r is None: continue
        rref=norm_height(r)
        s,iou,wr=score(sref,rref)
        rows.append({"font":fp.name,"path":str(fp),"score":round(s,4),"iou":round(iou,4),"wratio":round(wr,4)})
    rows.sort(key=lambda x:-x["score"])
    out=Path(a.sample).with_name("font_match.json")
    json.dump({"text":a.text,"n_fonts":len(rows),"ranking":rows},open(out,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print(f"\n# MATCH «{a.text}» — {len(rows)} fuentes evaluadas -> {out.name}")
    for r in rows[:a.top]:
        print(f"  {r['score']:.3f}  (iou {r['iou']:.2f} / w {r['wratio']:.2f})  {r['font']}")

if __name__=="__main__":
    main()
