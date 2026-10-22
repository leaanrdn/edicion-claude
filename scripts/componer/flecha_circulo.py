# -*- coding: utf-8 -*-
"""flecha_circulo.py — FLECHA que se dibuja + CÍRCULO DOBLE de marcador alrededor de una CAJA del cuadro
(una parte de una lámina, un objeto), animados, como overlay de edición sobre un video 1080x1920.

    python scripts/componer/flecha_circulo.py <entrada.mp4> <salida.mp4> --desde 24.0 --dur 2.8 \
        --caja 864,323,1037,499 [--caja1000 800,168,960,260] [--desde-flecha x,y] [--hacia arriba]

Nació en R68-ad6 (04-10, réplica jj6): sobre «nervio» la ref dibuja una flecha verde y después un círculo
rojo doble alrededor de la cóclea y el nervio auditivo de la lámina de fondo (~2,8 s). No había herramienta.

  --caja       x0,y0,x1,y1 en PÍXELES del cuadro (lo que se encierra). Se MIDE, no se adivina: sin mirar
               cuadros, con `leer_frames.py <cuadro.jpg> --pregunta "…caja [x0,y0,x1,y1]…"` (Gemini devuelve
               coordenadas en escala 0-1000: pasarlas con --caja1000, que las convierte a 1080x1920).
  --desde/--dur  segundos de SALIDA donde aparece / cuánto queda (la flecha se dibuja en 0,35 s, el círculo
               arranca a los 0,45 s y se dibuja en 0,5 s; el 2º trazo 0,15 s después; al final sale en 0,15 s).
  --desde-flecha x,y  punto donde nace la flecha (default: abajo de la caja, corrido hacia el borde más cercano).
  --verde/--rojo  colores (hex) · --grosor  px del trazo (default 11).
Audio: copia. Encima de todo lo que ya tiene el video (va ANTES de los subs si se quiere el sub encima).
⛔ No mide cabezas: después correr `scripts/verificar/capa_vs_persona.py <salida> <entrada> --desde D --hasta D+dur`.
"""
import argparse
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8")
W, H, FPS = 1080, 1920, 30


def hexrgb(h, a=255):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def flecha(d, p0, p1, prog, col, g):
    if prog <= 0:
        return
    x = p0[0] + (p1[0] - p0[0]) * prog
    y = p0[1] + (p1[1] - p0[1]) * prog
    d.line([p0, (x, y)], fill=col, width=g)
    d.ellipse([p0[0] - g / 2, p0[1] - g / 2, p0[0] + g / 2, p0[1] + g / 2], fill=col)
    if prog >= 0.98:  # cabeza
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); L = g * 3.2
        for s in (+1, -1):
            a = ang + math.pi - s * 0.5
            d.line([(x, y), (x + L * math.cos(a), y + L * math.sin(a))], fill=col, width=g)
        d.ellipse([x - g / 2, y - g / 2, x + g / 2, y + g / 2], fill=col)


def arco(d, c, rx, ry, rot, prog, col, g, a0=-100):
    """elipse dibujada a mano: polilínea de a0 a a0+360*prog (grados), con leve rotación"""
    if prog <= 0:
        return
    n = max(2, int(120 * prog))
    pts = []
    for i in range(n + 1):
        t = math.radians(a0 + 360 * prog * i / n)
        px, py = rx * math.cos(t), ry * math.sin(t)
        r = math.radians(rot)
        pts.append((c[0] + px * math.cos(r) - py * math.sin(r), c[1] + px * math.sin(r) + py * math.cos(r)))
    d.line(pts, fill=col, width=g, joint="curve")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("salida")
    ap.add_argument("--desde", type=float, required=True)
    ap.add_argument("--dur", type=float, default=2.8)
    ap.add_argument("--caja"); ap.add_argument("--caja1000")
    ap.add_argument("--desde-flecha")
    ap.add_argument("--verde", default="#2BD44A"); ap.add_argument("--rojo", default="#E5221C")
    ap.add_argument("--grosor", type=int, default=11)
    a = ap.parse_args()
    if a.caja1000:
        v = [float(x) for x in a.caja1000.split(",")]
        x0, y0, x1, y1 = v[0] * W / 1000, v[1] * H / 1000, v[2] * W / 1000, v[3] * H / 1000
    elif a.caja:
        x0, y0, x1, y1 = (float(x) for x in a.caja.split(","))
    else:
        sys.exit("falta --caja o --caja1000")
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2 + 28, (y1 - y0) / 2 + 28
    rx = min(rx, W - 8 - cx, cx - 8)  # que no salga del cuadro
    if a.desde_flecha:
        p0 = tuple(float(x) for x in a.desde_flecha.split(","))
    else:  # abajo de la caja, corrida hacia el borde más cercano (lejos del centro, donde suele estar la cara)
        lado = 1 if cx > W / 2 else -1
        p0 = (min(W - 30, max(30, cx + lado * 70)), min(H - 30, y1 + 260))
    # la punta queda justo afuera del círculo, sobre la recta p0→centro
    ang = math.atan2(cy - p0[1], cx - p0[0])
    rr = (rx * ry) / math.hypot(ry * math.cos(ang), rx * math.sin(ang))
    p1 = (cx - (rr + 22) * math.cos(ang), cy - (rr + 22) * math.sin(ang))
    verde, rojo = hexrgb(a.verde), hexrgb(a.rojo)
    n = round(a.dur * FPS)
    tmp = Path(tempfile.mkdtemp(prefix="flecha_"))
    try:
        for i in range(n):
            t = i / FPS
            al = 1.0 if t < a.dur - 0.15 else max(0.0, (a.dur - t) / 0.15)
            im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            flecha(d, p0, p1, ease(t / 0.35), verde, a.grosor)
            arco(d, (cx, cy), rx, ry, -6, ease((t - 0.45) / 0.5), rojo, a.grosor)
            arco(d, (cx + 3, cy - 2), rx + 9, ry + 7, 4, ease((t - 0.60) / 0.5), rojo, max(4, a.grosor - 4), a0=-80)
            if al < 1:
                im.putalpha(im.getchannel("A").point(lambda v: int(v * al)))
            im.save(tmp / f"f{i:04d}.png")
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", a.entrada,
               "-framerate", str(FPS), "-i", str(tmp / "f%04d.png"),
               "-filter_complex", f"[1:v]setpts=PTS+{a.desde}/TB[o];[0:v][o]overlay=0:0:eof_action=pass:format=auto[v]",
               "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
               "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "copy", a.salida]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode:
            sys.exit("ffmpeg falló:\n" + r.stderr[-1500:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"flecha {tuple(round(v) for v in p0)}→{tuple(round(v) for v in p1)} · círculo centro ({cx:.0f},{cy:.0f}) "
          f"radios {rx:.0f}x{ry:.0f} (caja x {cx-rx-9:.0f}-{cx+rx+9:.0f} y {cy-ry-7:.0f}-{cy+ry+7:.0f}) · "
          f"{a.desde:.2f}-{a.desde+a.dur:.2f}s -> {a.salida}")


if __name__ == "__main__":
    main()
