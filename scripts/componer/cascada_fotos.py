# -*- coding: utf-8 -*-
"""cascada_fotos.py — CASCADA DE FOTOS-CARD para el panel de arriba de un split (24-10, H65 ad6).
`cards_escalonadas.py` NO sirve para esto (pega capturas sobre un entregable ya hecho, sin fondo ni caida, y no genera clip).
Cada foto-card CAE en su tiempo (seco con --caida 0, o caida corta <= 0,15 s) y queda apilada, tapando en parte a la anterior.
Esquinas redondeadas, sombra nube, SIN borde blanco.

  python scripts/componer/cascada_fotos.py --fotos a.png b.png c.png d.png --tiempos 0.06 0.74 1.78 2.16 \
      --fondo "#0E1016" --ancho 1080 --alto 960 --dur 2.8 --out cascada.mp4

Opciones: --fondo (color #hex o clip.mp4, se recorta al panel) · --card-ancho 470 --card-alto 640 · --caida 0.10 (s; 0 = seco)
--foco "0.45,0.5 0.62,0.5 0.45,0.5 0.5,0.55" (centro del recorte por foto) · --rot 3 (grados, alterna +/-) · --radio 34 · --fps 30. Las fotos salen de cuadros: ffmpeg -ss <t> -i clip.mp4 -frames:v 1 foto.png
Las posiciones se reparten solas en abanico escalonado (x creciente, y alterna); --pos "x,y x,y ..." para fijarlas.
"""
import argparse
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.stdout.reconfigure(encoding="utf-8")
FPS = 30


def card_rgba(path, w, h, radio, rot, foco=(0.5, 0.5)):
    im = Image.open(path).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l = int(min(max(0, foco[0] * im.width - w / 2), im.width - w))
    t = int(min(max(0, foco[1] * im.height - h / 2), im.height - h))
    im = im.crop((l, t, l + w, t + h))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radio, fill=255)
    pad = 60
    can = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", can.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 170), (pad, pad + 10), m)
    can = Image.alpha_composite(can, sh.filter(ImageFilter.GaussianBlur(16)))
    can.paste(im, (pad, pad), m)
    if rot:
        can = can.rotate(rot, resample=Image.BICUBIC, expand=True)
    return np.asarray(can, np.float32) / 255


def paste(fr, rgba, cx, cy):
    h, w = rgba.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    H, W = fr.shape[:2]
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb:
        return
    sub = rgba[ya - y0:yb - y0, xa - x0:xb - x0]
    a = sub[..., 3:4]
    fr[ya:yb, xa:xb] = fr[ya:yb, xa:xb] * (1 - a) + sub[..., :3][..., ::-1] * 255 * a


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fotos", nargs="+", required=True)
    ap.add_argument("--tiempos", nargs="+", type=float, required=True)
    ap.add_argument("--fondo", default="#0E1016")
    ap.add_argument("--ancho", type=int, default=1080)
    ap.add_argument("--alto", type=int, default=960)
    ap.add_argument("--card-ancho", type=int, default=470)
    ap.add_argument("--card-alto", type=int, default=640)
    ap.add_argument("--caida", type=float, default=0.10)
    ap.add_argument("--rot", type=float, default=3.0)
    ap.add_argument("--radio", type=int, default=34)
    ap.add_argument("--pos", help='centros "x,y x,y ..." (uno por foto)')
    ap.add_argument("--foco", help='centro del recorte por foto, fracciones "fx,fy fx,fy ..." (default 0.5,0.5)')
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if len(a.fotos) != len(a.tiempos):
        sys.exit("--fotos y --tiempos deben tener el mismo largo")
    if a.caida > 0.15:
        sys.exit("--caida maxima 0,15 s")
    W, H = a.ancho, a.alto
    n = len(a.fotos)
    if a.pos:
        pos = [tuple(float(v) for v in p.split(",")) for p in a.pos.split()]
    else:
        # abanico: cada card corre a la derecha, y alterna arriba/abajo; la ultima queda mas al centro-derecha
        x0 = a.card_ancho / 2 + 30
        x1 = W - a.card_ancho / 2 - 30
        ys = [H * 0.46, H * 0.56, H * 0.43, H * 0.54]
        pos = [(x0 + (x1 - x0) * i / max(1, n - 1), ys[i % 4]) for i in range(n)]
    fo = [tuple(float(v) for v in q.split(",")) for q in a.foco.split()] if a.foco else [(0.5, 0.5)] * n
    cards = [card_rgba(f, a.card_ancho, a.card_alto, a.radio, a.rot * (1 if i % 2 == 0 else -1), fo[i]) for i, f in enumerate(a.fotos)]
    f = a.fondo
    if f.startswith("#"):
        rd = None
        r, g, b = (int(f[i:i + 2], 16) for i in (1, 3, 5))
        bg = np.zeros((H, W, 3), np.float32)
        bg[..., 0], bg[..., 1], bg[..., 2] = b, g, r
        # viñeta suave para que no sea plano
        yy, xx = np.mgrid[0:H, 0:W]
        v = 1 - 0.25 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        bg = bg * np.clip(v, 0.5, 1)[..., None] + 6
    else:
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},eq=brightness=-0.15,setsar=1"
        rd = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", f, "-vf", vf, "-t", str(a.dur),
                               "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    wr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-an", a.out],
                          stdin=subprocess.PIPE)
    for k in range(int(round(a.dur * FPS))):
        t = k / FPS
        if rd:
            raw = rd.stdout.read(W * H * 3)
            if len(raw) < W * H * 3:
                break
            fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)
        else:
            fr = bg.copy()
        for i in range(n):
            if t < a.tiempos[i]:
                continue
            cx, cy = pos[i]
            u = (t - a.tiempos[i]) / a.caida if a.caida > 0 else 1.0
            if u < 1:  # caida: desde arriba del panel, ease-in (acelera)
                cy = cy - (cy + a.card_alto) * (1 - u * u)
            paste(fr, cards[i], cx, cy)
        wr.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    wr.stdin.close()
    wr.wait()
    if rd:
        rd.stdout.close()
        rd.terminate()
    print("OK", a.out)


if __name__ == "__main__":
    main()
