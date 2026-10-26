#!/usr/bin/env python
"""checklist_placa.py — PLACA CHECKLIST como VIDEO (la mitad de arriba de un SPLIT; H49 ad5, 26-10).
Fondo oscuro #1A1A1A, filas «☐ texto» que entran de a una (pop) y a los ~0,85 s se TILDAN (círculo verde + ✓ que se
dibuja, pop). Pillow + ffmpeg, sin audio. Se usa como `clip` de los planos de `edit/split.json` (continuo: cada plano
con su `in`).

  python scripts/componer/checklist_placa.py --out edit/_compose/checklist.mp4 --dur 10.16 \
      --items "7 activos naturales@0.08@0.93,Sin estimulantes@1.43@2.28,Consulta a tu medico@6.33@7.63" \
      [--w 1080 --h 1056 --fs 76 --fuente <ttf> --fps 30]

items = texto@t_aparece@t_tilde (segundos desde el inicio del clip). Verde = paleta Mentra #43A047 (natural).
"""
import argparse, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

BG = (26, 26, 26); VERDE = (67, 160, 71); BLANCO = (255, 255, 255); GRIS = (90, 90, 90)
SS = 2


def pop(p):
    if p <= 0: return 0.0
    if p >= 1: return 1.0
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True); ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--items", required=True)
    ap.add_argument("--w", type=int, default=1080); ap.add_argument("--h", type=int, default=1056)
    ap.add_argument("--fs", type=int, default=76); ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--fuente", default="C:/Users/user/Downloads/EdicionClaude/fonts/Roboto/static/Roboto-ExtraBold.ttf")
    a = ap.parse_args()
    items = []
    for it in a.items.split(","):
        t, ta, tt = it.rsplit("@", 2); items.append((t.strip(), float(ta), float(tt)))
    W, H, fs = a.w, a.h, a.fs
    font = ImageFont.truetype(a.fuente, fs)
    n = len(items); paso = int(fs * 3.0)
    y0 = H / 2 - paso * (n - 1) / 2
    box = int(fs * 1.35)
    anchos = [font.getlength(t) for t, _, _ in items]
    bloque = box + 40 + max(anchos)
    x0 = (W - bloque) / 2
    nf = int(round(a.dur * a.fps))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(a.fps), "-i", "-", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                           "-r", str(a.fps), a.out], stdin=subprocess.PIPE)
    for f in range(nf):
        t = f / a.fps
        im = Image.new("RGB", (W, H), BG)
        for i, (txt, ta, tt) in enumerate(items):
            if t < ta: continue
            k = pop((t - ta) / 0.25)
            cy = y0 + paso * i
            # capa de la fila a SS× y escalada por k (pop)
            lw, lh = int(bloque + 60), int(box + 40)
            L = Image.new("RGBA", (lw * SS, lh * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
            bx, by = 30 * SS, 20 * SS; b = box * SS
            tild = t >= tt
            if tild:
                kt = pop((t - tt) / 0.22)
                r = b / 2 * (0.6 + 0.4 * min(1.0, kt))
                cx, cyy = bx + b / 2, by + b / 2
                d.ellipse([cx - r, cyy - r, cx + r, cyy + r], fill=VERDE + (255,))
                pr = min(1.0, (t - tt) / 0.18)
                p1 = (bx + b * 0.26, by + b * 0.52); p2 = (bx + b * 0.43, by + b * 0.70); p3 = (bx + b * 0.76, by + b * 0.32)
                if pr < 0.5:
                    q = pr / 0.5; pts = [p1, (p1[0] + (p2[0] - p1[0]) * q, p1[1] + (p2[1] - p1[1]) * q)]
                else:
                    q = (pr - 0.5) / 0.5; pts = [p1, p2, (p2[0] + (p3[0] - p2[0]) * q, p2[1] + (p3[1] - p2[1]) * q)]
                d.line(pts, fill=BLANCO + (255,), width=int(b * 0.12), joint="curve")
            else:
                d.rounded_rectangle([bx, by, bx + b, by + b], radius=int(b * 0.22), outline=GRIS + (255,), width=int(b * 0.06))
            tf = ImageFont.truetype(a.fuente, fs * SS)
            d.text((bx + b + 40 * SS, by + b / 2), txt, font=tf, fill=BLANCO + (255,), anchor="lm")
            L = L.resize((int(lw * k) or 1, int(lh * k) or 1), Image.LANCZOS) if k != 1 else L.resize((lw, lh), Image.LANCZOS)
            im.paste(L, (int(x0 - 30 + (lw - L.width) / 2), int(cy - lh / 2 + (lh - L.height) / 2)), L)
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
    print(f"OK {a.out} {nf} cuadros {W}x{H}")


if __name__ == "__main__":
    sys.exit(main())
