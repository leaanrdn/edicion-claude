# -*- coding: utf-8 -*-
"""ventana_gira.py — FONDO del croma con una VENTANA QUE GIRA (24-10, H65 ad5; prototipo g6_v11a.py sin chips ni zoom).
Renderiza SIN persona un mp4 1080x1920 30 fps: clip de fondo (3D) + tarjeta oscura redondeada que entra girando
(~70 a 0 grados, saliendo desde atras de donde va la cabeza), queda quieta con 2 lineas de texto y una linea dorada
que la subraya, y se va en SECO en --hasta. El croma pone a la persona DELANTE despues (editar.py / croma).

  python scripts/componer/ventana_gira.py --fondo F1.mp4 [--fondo2 F2.mp4 --corte 1.95] --entra 0.19 --giro 1.2 \
     --hasta 3.55 --linea1 "+5.000" --color1 "#C8941E" --linea2 "EN ARGENTINA" --color2 "#FFFFFF" \
     --lado der --y-centro 380 --alto-ventana 420 --dur 5.35 --out fondo.mp4

--y-centro/--alto-ventana en px del lienzo 1080x1920. Gonza (raw, escala 1): pelo y~505, orejas x310-745, mentón y~1215,
centro x~530 → la ventana (y 170-590) queda en el hueco de arriba y su borde de abajo toca el pelo (detras de la cabeza).
Imprime el contraste medido (WCAG, peor caso sobre el fondo real) de cada linea: debe ser >= 4,5.
"""
import argparse
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
W, H, FPS = 1080, 1920, 30
FONT = str(Path(__file__).resolve().parents[2] / "fonts/RedHatDisplay/static/RedHatDisplay-Bold.ttf")
FFMPEG = "ffmpeg"


def hexrgb(s):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def lum(c):
    def f(v):
        v = v / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def out_cubic(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def fit(txt, width, maxsize):
    sz = maxsize
    while sz > 10 and ImageFont.truetype(FONT, sz).getlength(txt) > width:
        sz -= 2
    return ImageFont.truetype(FONT, sz)


class Tile:
    """textura RGBA de la ventana (sin giro); la linea dorada crece con `prog`"""

    def __init__(self, wt, ht, l1, c1, l2, c2, alpha):
        self.wt, self.ht, self.l1, self.c1, self.l2, self.c2, self.alpha = wt, ht, l1, c1, l2, c2, alpha
        self.f1 = fit(l1, wt * 0.80, int(ht * 0.52))
        self.f2 = fit(l2, wt * 0.80, int(ht * 0.20))
        self.cache = {}

    def get(self, prog):
        k = int(round(prog * 24))
        if k in self.cache:
            return self.cache[k]
        wt, ht = self.wt, self.ht
        img = Image.new("RGBA", (wt, ht), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((0, 0, wt - 1, ht - 1), radius=34, fill=(14, 16, 22, int(255 * self.alpha)))
        y1 = int(ht * 0.40)
        d.text((wt / 2, y1), self.l1, font=self.f1, fill=self.c1 + (255,), anchor="mm")
        y2 = int(ht * 0.80)
        d.text((wt / 2, y2), self.l2, font=self.f2, fill=self.c2 + (255,), anchor="mm")
        # linea dorada que subraya la linea 1 (crece de izquierda a derecha)
        ww = self.f1.getlength(self.l1)
        yl = int(ht * 0.40 + self.f1.size * 0.50) + 6
        yl = min(yl, int(ht * 0.66))
        xa = wt / 2 - ww / 2
        xb = xa + ww * (k / 24)
        if k > 0:
            d.rounded_rectangle((xa, yl, xb, yl + 9), radius=4, fill=(200, 148, 30, 255))
        a = np.asarray(img, np.float32) / 255
        self.cache[k] = a
        return a


def warp(tile, p, cx, cy, hw, hh, lado):
    """p 0..1: yaw de ~70 a 0 grados. Borde pegado a la cabeza (cx) casi fijo, el otro se abre."""
    Ht, Wt = tile.shape[:2]
    yaw = 1 - p
    wdt = 2 * hw * (0.30 + 0.70 * p)
    xr = cx + hw * (0.96 - 0.10 * yaw)
    xl = xr - wdt
    hl = hh * (1 - 0.40 * yaw)
    hr = hh * (1 - 0.05 * yaw)
    ytop = cy - 0.25 * yaw * hh
    if lado == "izq":  # espejo en x respecto de cx
        pts = np.float32([[2 * cx - xr, ytop - hr], [2 * cx - xl, ytop - hl], [2 * cx - xl, ytop + hl], [2 * cx - xr, ytop + hr]])
    else:
        pts = np.float32([[xl, ytop - hl], [xr, ytop - hr], [xr, ytop + hr], [xl, ytop + hl]])
    src = np.float32([[0, 0], [Wt, 0], [Wt, Ht], [0, Ht]])
    return cv2.warpPerspective(tile, cv2.getPerspectiveTransform(src, pts), (W, H), flags=cv2.INTER_LINEAR)


def bg_cmd(f1, f2, corte, dur):
    vf = "scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={f},setsar=1".format(w=W, h=H, f=FPS)
    cmd = [FFMPEG, "-v", "error"]
    if f2:
        cmd += ["-stream_loop", "-1", "-i", f1, "-stream_loop", "-1", "-i", f2, "-filter_complex",
                f"[0:v]{vf},trim=0:{corte},setpts=PTS-STARTPTS[a];[1:v]{vf},trim=0:{dur - corte + 0.1},setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1[o]",
                "-map", "[o]"]
    else:
        cmd += ["-stream_loop", "-1", "-i", f1, "-vf", vf]
    return cmd + ["-t", f"{dur}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fondo", required=True)
    ap.add_argument("--fondo2")
    ap.add_argument("--corte", type=float, help="segundo del cambio fondo -> fondo2")
    ap.add_argument("--entra", type=float, default=0.2)
    ap.add_argument("--giro", type=float, default=1.2, help="duracion del giro (s)")
    ap.add_argument("--hasta", type=float, help="segundo en que se va (seco); default = dur")
    ap.add_argument("--lado", choices=["der", "izq"], default="der")
    ap.add_argument("--linea1", default="+5.000")
    ap.add_argument("--color1", default="#C8941E")
    ap.add_argument("--linea2", default="EN ARGENTINA")
    ap.add_argument("--color2", default="#FFFFFF")
    ap.add_argument("--ancho-ventana", type=int, default=880)
    ap.add_argument("--alto-ventana", type=int, default=420)
    ap.add_argument("--y-centro", type=int, default=380)
    ap.add_argument("--x-centro", type=int, default=540)
    ap.add_argument("--opacidad", type=float, default=0.88, help="opacidad de la tarjeta oscura")
    ap.add_argument("--linea-dorada-t", type=float, default=0.45, help="retraso tras el giro y duracion de la linea dorada (s)")
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.fondo2 and a.corte is None:
        sys.exit("--fondo2 pide --corte")
    hasta = a.hasta if a.hasta is not None else a.dur
    c1, c2 = hexrgb(a.color1), hexrgb(a.color2)
    tile = Tile(a.ancho_ventana, a.alto_ventana, a.linea1, c1, a.linea2, c2, a.opacidad)
    hw, hh = a.ancho_ventana / 2, a.alto_ventana / 2
    n_tot = int(round(a.dur * FPS))
    t_fin_giro = a.entra + a.giro
    rd = subprocess.Popen(bg_cmd(a.fondo, a.fondo2, a.corte, a.dur), stdout=subprocess.PIPE)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    wr = subprocess.Popen([FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-an", a.out],
                          stdin=subprocess.PIPE)
    peor = {1: 99.0, 2: 99.0}
    for n in range(n_tot):
        raw = rd.stdout.read(W * H * 3)
        if len(raw) < W * H * 3:
            print("fondo termino antes de dur en el cuadro", n)
            break
        fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)
        t = n / FPS
        if a.entra <= t < hasta:
            p = out_cubic((t - a.entra) / a.giro)
            prog = min(1.0, max(0.0, (t - t_fin_giro - 0.15) / a.linea_dorada_t))
            lay = warp(tile.get(prog), p, a.x_centro, a.y_centro, hw, hh, a.lado)
            al = lay[..., 3]
            sh = cv2.GaussianBlur(cv2.warpAffine(al, np.float32([[1, 0, 0], [0, 1, 16]]), (W, H)), (0, 0), 18) * 0.55
            fr = fr * (1 - sh)[..., None]
            rgb = lay[..., :3][..., ::-1] * 255  # tile en RGB -> bgr
            fr = fr * (1 - al[..., None]) + rgb * al[..., None]
            if abs(p - 1) < 1e-6 or t >= t_fin_giro:
                # contraste peor caso: fondo mas claro bajo la tarjeta ya mezclado con la tarjeta
                y0, y1 = int(a.y_centro - hh), int(a.y_centro + hh)
                bgp = np.frombuffer(raw, np.uint8).reshape(H, W, 3)[max(0, y0):y1, int(a.x_centro - hw):int(a.x_centro + hw)]
                bmax = bgp[..., ::-1].reshape(-1, 3).max(0) if bgp.size else np.array([0, 0, 0])
                card = (int(14 * a.opacidad + bmax[0] * (1 - a.opacidad)), int(16 * a.opacidad + bmax[1] * (1 - a.opacidad)), int(22 * a.opacidad + bmax[2] * (1 - a.opacidad)))
                peor[1] = min(peor[1], ratio(c1, card))
                peor[2] = min(peor[2], ratio(c2, card))
        wr.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    wr.stdin.close()
    wr.wait()
    rd.stdout.close()
    rd.terminate()
    print("OK", a.out)
    print("contraste peor caso (WCAG, sobre el fondo mas claro bajo la tarjeta): linea1 %.1f · linea2 %.1f  (minimo 4,5)" % (peor[1], peor[2]))
    if min(peor.values()) < 4.5:
        print("ROJO: contraste < 4,5 -> subir --opacidad o usar otro fondo")
        sys.exit(2)


if __name__ == "__main__":
    main()
