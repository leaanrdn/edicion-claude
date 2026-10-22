# -*- coding: utf-8 -*-
"""captura_resaltada.py — FONDO de un hook H25 (FOUNDER «escépticos con reseñas», 12-10): captura de reseña a pantalla
completa con MARCADOR AMARILLO (highlighter) detrás del texto de la frase que lee el founder.

    python scripts/componer/captura_resaltada.py --png <captura.png> --dur 20 --out <fondo.mp4> \
        --resaltar "126,101,388,65@1.0-5.5" --resaltar "x,y,w,h@t_ini-t_fin" [--caja-json cajas.json]
        [--margen-arriba 140] [--y-off N] [--alfa 0.8] [--barrido 0.35] [--pad 6] [--zoom 0.0]

Cajas `x,y,w,h` en PÍXELES DE LA PNG ORIGINAL. `--caja-json`: lista de {"caja":[x,y,w,h],"t0":s,"t1":s} (o "x,y,w,h@t0-t1").
Salida: mp4 1080x1920, 30 fps, sin audio (libx264 CPU: no usa la GPU).
Captura: escala = 1080/ancho (ocupa todo el ancho, SIN deformar), centrada con `--margen-arriba` px de aire extra arriba
para el titular (la captura baja margen/2); el resto se rellena con el color de FONDO medido en los bordes de la captura.
Resaltado: amarillo #FFE14D en MULTIPLY con alfa (default 0,8) sobre la captura ya compuesta → el texto negro queda
encima/intacto (multiply nunca aclara). Barrido izq→der de 0,35 s en t_ini (ease-out), queda hasta t_fin (fundido 0,12 s).
Imprime la geometría final (escala, offset y cada caja en 1080x1920) para que el editor ubique pip/sub sin tapar la frase;
`--geom-json <archivo>` la guarda también. Importable: `geometria(...)`, `render(...)`.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

W, H, FPS = 1080, 1920, 30
AMARILLO = (255, 225, 77)  # #FFE14D


def parse_caja(s):
    m = re.match(r"^\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*@\s*([\d.]+)\s*-\s*([\d.]+)\s*$", s)
    if not m:
        raise SystemExit(f"--resaltar mal formado: {s!r} (esperado «x,y,w,h@t_ini-t_fin»)")
    x, y, w, h, t0, t1 = map(float, m.groups())
    return dict(caja=[x, y, w, h], t0=t0, t1=t1)


def color_fondo(im):
    a = np.asarray(im.convert("RGB"))
    borde = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    return tuple(int(v) for v in np.median(borde, axis=0))


def geometria(png_w, png_h, margen_arriba=140, y_off=None):
    esc = W / png_w
    alto = png_h * esc
    y = int(round((H - alto) / 2 + margen_arriba / 2)) if y_off is None else int(y_off)
    return esc, y, int(round(alto))


def render(png, dur, out, resaltos, margen_arriba=140, y_off=None, alfa=0.8, barrido=0.35, pad=6, zoom=0.0,
           fade=0.12, geom_json=None):
    im = Image.open(png).convert("RGB")
    fondo = color_fondo(im)
    esc, yo, alto = geometria(im.width, im.height, margen_arriba, y_off)
    cap = im.resize((W, alto), Image.LANCZOS)
    base = np.empty((H, W, 3), np.uint8)
    base[:] = fondo
    y0c, y1c = max(0, yo), min(H, yo + alto)
    base[y0c:y1c] = np.asarray(cap)[y0c - yo:y1c - yo]
    # geometría de cada caja ya en 1080x1920 (con el pad)
    cajas = []
    for r in resaltos:
        x, y, w, h = r["caja"]
        bx0, by0 = max(0, int(round(x * esc - pad))), max(0, int(round(yo + y * esc - pad)))
        bx1, by1 = min(W, int(round((x + w) * esc + pad))), min(H, int(round(yo + (y + h) * esc + pad)))
        # máscara redondeada (supersampleada x3)
        bw, bh = bx1 - bx0, by1 - by0
        ss = 3
        m = Image.new("L", (bw * ss, bh * ss), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, bw * ss - 1, bh * ss - 1], radius=min(bh, 40) * ss * 0.28, fill=255)
        m = np.asarray(m.resize((bw, bh), Image.LANCZOS), np.float32) / 255.0
        cajas.append(dict(r, bx=(bx0, by0, bx1, by1), mask=m))
    geo = dict(escala=round(esc, 5), offset=[0, yo], captura_alto=alto, fondo_rgb=list(fondo),
               captura_y=[yo, yo + alto],
               cajas=[dict(png=r["caja"], px1080=[c["bx"][0], c["bx"][1], c["bx"][2], c["bx"][3]], t0=r["t0"], t1=r["t1"])
                      for r, c in zip(resaltos, cajas)])
    print(f"captura {im.width}x{im.height} → escala {esc:.4f} · {W}x{alto} · offset (0,{yo}) · fondo RGB{fondo}")
    for i, c in enumerate(geo["cajas"], 1):
        b = c["px1080"]
        print(f"  caja {i}: PNG {c['png']} → 1080x1920 x{b[0]}-{b[2]} y{b[1]}-{b[3]} ({b[2]-b[0]}x{b[3]-b[1]}) · {c['t0']}-{c['t1']} s")
    if geom_json:
        Path(geom_json).write_text(json.dumps(geo, ensure_ascii=False, indent=1), encoding="utf-8")

    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(round(dur * FPS))
    mul_full = np.array([1 - alfa + alfa * c / 255.0 for c in AMARILLO], np.float32)
    cache_base = {}
    for f in range(n):
        t = f / FPS
        fr = None
        if zoom:
            pass  # el zoom se aplica al final (ver abajo)
        fr = base.copy()
        for c in cajas:
            if not (c["t0"] <= t < c["t1"] + fade):
                continue
            prog = min(1.0, (t - c["t0"]) / barrido) if barrido > 0 else 1.0
            prog = 1 - (1 - prog) ** 3  # ease-out
            bx0, by0, bx1, by1 = c["bx"]
            bw = bx1 - bx0
            # barrido con borde suave de 18 px
            xs = np.arange(bw, dtype=np.float32)
            frente = prog * (bw + 18) - 18
            sw = np.clip((frente + 18 - xs) / 18.0, 0, 1)
            op = 1.0 if t <= c["t1"] else max(0.0, 1 - (t - c["t1"]) / fade)
            m = (c["mask"] * sw[None, :] * op)[..., None]
            reg = fr[by0:by1, bx0:bx1].astype(np.float32)
            fr[by0:by1, bx0:bx1] = np.clip(reg * (1 - m + m * mul_full), 0, 255).astype(np.uint8)
        if zoom:
            z = 1 + zoom * f / max(1, n - 1)
            zw, zh = int(W / z), int(H / z)
            x0, y0 = (W - zw) // 2, (H - zh) // 2
            fr = np.asarray(Image.fromarray(fr[y0:y0 + zh, x0:x0 + zw]).resize((W, H), Image.BILINEAR))
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit("ffmpeg falló")
    print(f"→ {out} ({n} cuadros, {dur:.2f} s, {FPS} fps)")
    return geo


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--png", required=True)
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--resaltar", action="append", default=[], help="«x,y,w,h@t_ini-t_fin» (px de la PNG original)")
    ap.add_argument("--caja-json", help="lista de {caja:[x,y,w,h],t0,t1} o strings «x,y,w,h@t0-t1»")
    ap.add_argument("--margen-arriba", type=int, default=140)
    ap.add_argument("--y-off", type=int, default=None, help="y de la captura (pisa el centrado)")
    ap.add_argument("--alfa", type=float, default=0.8)
    ap.add_argument("--barrido", type=float, default=0.35)
    ap.add_argument("--pad", type=int, default=6)
    ap.add_argument("--zoom", type=float, default=0.0, help="zoom suave final (0,06 = 6 %%)")
    ap.add_argument("--geom-json")
    a = ap.parse_args()
    res = [parse_caja(s) for s in a.resaltar]
    if a.caja_json:
        for it in json.loads(Path(a.caja_json).read_text(encoding="utf-8")):
            res.append(parse_caja(it) if isinstance(it, str) else it)
    if not res:
        print("aviso: sin --resaltar: fondo sin marcador", file=sys.stderr)
    render(a.png, a.dur, a.out, res, a.margen_arriba, a.y_off, a.alfa, a.barrido, a.pad, a.zoom, geom_json=a.geom_json)


if __name__ == "__main__":
    main()
