#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""iconos_blancos.py — ÍCONOS BLANCOS (glifo blanco + nube negra, SIN tarjeta) con un TACHÓN que se dibuja. 28-10 (H67 ad5).

Hermano de `iconos_tachados.py` (tarjeta blanca + ícono de color + X roja): acá el ícono es un GLIFO BLANCO plano sobre una
nube negra suave (el mismo lenguaje que el texto eventual: blanco + nube negra, sin caja) y el tachón es UNA diagonal `\\` que
se dibuja con el trazo (ease-out) abriendo un HUECO oscuro en el glifo, así se lee blanco sobre blanco. Paleta Mentra: glifo y
tachón BLANCOS (negro #1A1A1A = la nube); el tachón sólo va ROJO #E53935 si lo tachado es dolor/problema (`--cruz-color`).

Lo usa `iconos_tachados.py` para los nombres de BLANCOS (hoy: `cama`). Suelto sirve para VER el cuadro o EXPORTAR el overlay:

  python scripts/componer/iconos_blancos.py cama --size 380 --p 1 --png cama.png [--fondo cuadro.png --y 30]
  python scripts/componer/iconos_blancos.py cama --size 380 --y 30 --t0 3.16 --tacha 3.46 3.90 --hasta 4.08 --overlay cama.mov

Ítem de `iconos_tachados.py --items` (y de `edit/iconos_tachados.json` → `items`): `cama@ENTRA[:TACHA_DESDE[:TACHA_HASTA]]`,
p. ej. `cama@3.16:3.46:3.90` = entra (pop) en 3,16 · el tachón se dibuja de 3,46 a 3,90 · se va en `--hasta` (con 0,10 s de salida).
Sin TACHA_DESDE: ENTRA + `--cruz-delay`; sin TACHA_HASTA: 0,30 s de trazo.
"""
import argparse
import json
import math
import subprocess
import sys
from functools import lru_cache

from PIL import Image, ImageChops, ImageDraw, ImageFilter

SS = 4                           # supersampling del dibujo
PQ = 600                         # el progreso del tachón se cuantiza en 1/PQ (cache de cuadros)
BLANCOS = ("cama",)
BLANCO = (255, 255, 255)
NEGRO = (26, 26, 26)             # #1A1A1A (paleta Mentra): la nube
PAD_FRAC = 0.17                  # margen del cuadro (nube + rebote del pop) como fracción del lado
W_TACHON, GAP_TACHON = 68, 26    # grosor del tachón y hueco oscuro a cada lado (en 1/1000 del lado)
SALIDA = 0.10                    # s de fundido/encogido antes de `--hasta`
# Formas del glifo en 1/1000 del lado del cuadrado (x0, y0, x1, y1, radio). Hueco uniforme entre piezas = 36 (36 la almohada).
FORMAS = {
    "cama": [
        (80, 190, 168, 810, 44),     # cabecera (poste alto)
        (832, 440, 920, 810, 44),    # pie (poste bajo)
        (80, 646, 920, 724, 39),     # larguero (une los dos postes)
        (204, 478, 796, 610, 44),    # colchón
        (236, 300, 486, 442, 70),    # almohada (grande: el tachón no la deja en astillas)
    ],
}
# Diagonal `\` del tachón por ícono (x0, y0, x1, y1): pasa por el centro del glifo y sobresale ~5 % de cada lado.
TACHON = {"cama": (28, 112, 972, 888)}


def pad(S):
    return int(round(S * PAD_FRAC))


def ease_pop(p):   # 0..1 -> escala con rebote corto (misma curva que iconos_tachados.py)
    if p <= 0:
        return 0.0
    if p >= 1:
        return 1.0
    return 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2


@lru_cache(maxsize=8)
def _mascara_glifo(nombre, N):
    m = Image.new("L", (N, N), 0)
    d = ImageDraw.Draw(m)
    u = N / 1000.0
    for x0, y0, x1, y1, r in FORMAS[nombre]:
        d.rounded_rectangle([x0 * u, y0 * u, x1 * u, y1 * u], radius=r * u, fill=255)
    return m


def _mascara_trazo(nombre, N, p, ancho):
    """Trazo redondeado de la diagonal desde su inicio hasta el progreso `p` (0..1)."""
    m = Image.new("L", (N, N), 0)
    if p <= 0:
        return m
    x0, y0, x1, y1 = TACHON[nombre]
    u = N / 1000.0
    xe, ye = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    d = ImageDraw.Draw(m)
    d.line([x0 * u, y0 * u, xe * u, ye * u], fill=255, width=max(1, int(round(ancho * u))))
    r = ancho / 2.0
    for cx, cy in ((x0, y0), (xe, ye)):
        d.ellipse([(cx - r) * u, (cy - r) * u, (cx + r) * u, (cy + r) * u], fill=255)
    return m


@lru_cache(maxsize=96)
def pieza(nombre, S, pq, color=None):
    """Cuadro RGBA (S+2·pad)² con el glifo blanco + la nube negra; `pq` = progreso del tachón en 1/PQ (0 = sin tachar).
    `color` = (r,g,b) del tachón (default blanco). Cacheado: NO mutar lo que devuelve."""
    p = pq / float(PQ)
    N, pd = S * SS, pad(S)
    glifo = _mascara_glifo(nombre, N)
    tach = None
    if p > 0:
        glifo = ImageChops.subtract(glifo, _mascara_trazo(nombre, N, p, W_TACHON + 2 * GAP_TACHON))   # el hueco
        tach = _mascara_trazo(nombre, N, p, W_TACHON)
    g = glifo.resize((S, S), Image.LANCZOS)
    t = tach.resize((S, S), Image.LANCZOS) if tach is not None else None
    union = g if t is None else ImageChops.lighter(g, t)
    T = S + 2 * pd
    base = Image.new("L", (T, T), 0)
    base.paste(union, (pd, pd))
    # NUBE ancha (satura cerca del glifo, hasta 60 % de negro) + SOMBRA corta hacia abajo
    nube = base.filter(ImageFilter.GaussianBlur(0.030 * S)).point(lambda v: int(min(255, v * 1.9) * 0.60))
    sombra = (ImageChops.offset(base, 0, int(round(0.018 * S))).filter(ImageFilter.GaussianBlur(0.012 * S))
              .point(lambda v: int(v * 0.50)))
    out = Image.new("RGBA", (T, T), NEGRO + (0,))
    out.putalpha(ImageChops.screen(nube, sombra))
    cg = Image.new("RGBA", (S, S), BLANCO + (0,))
    cg.putalpha(g)
    out.alpha_composite(cg, (pd, pd))
    if t is not None:
        ct = Image.new("RGBA", (S, S), tuple(color or BLANCO) + (0,))
        ct.putalpha(t)
        out.alpha_composite(ct, (pd, pd))
    return out


def progreso_tachon(t, tacha0, tacha1):
    """0..1 con ease-out (trazo rápido que termina firme): 0 antes de `tacha0`, 1 desde `tacha1`."""
    if t < tacha0:
        return 0.0
    f = 1.0 if tacha1 <= tacha0 else min(1.0, (t - tacha0) / (tacha1 - tacha0))
    return 1.0 - (1.0 - f) ** 2


def cuadro(nombre, S, t, t0, tacha0, tacha1, hasta=None, pop=0.2, salida=SALIDA, color=None):
    """Imagen RGBA del ícono en el instante `t` (escalada por el pop / la salida y con fundido), centrada en su cuadro
    (S+2·pad)²; None si en `t` no se ve (antes de `t0` o desde `hasta`)."""
    if t < t0 or (hasta is not None and t >= hasta):
        return None
    sc = ease_pop((t - t0) / pop) if pop > 0 else 1.0
    if sc <= 0.02:
        return None
    al = 1.0
    if hasta is not None and salida > 0 and t > hasta - salida:
        f = min(1.0, (t - (hasta - salida)) / salida)
        sc *= 1.0 - 0.22 * f * f          # se encoge y se funde «hacia adentro» (ease-in: no queda un fantasma translúcido)
        al = 1.0 - f * f
    pq = int(round(progreso_tachon(t, tacha0, tacha1) * PQ))
    T = pieza(nombre, S, pq, tuple(color) if color else None)
    if abs(sc - 1) > 1e-3:
        T = T.resize((max(2, int(T.width * sc)), max(2, int(T.height * sc))), Image.BICUBIC)
    if al < 0.999:
        T = T.copy()
        T.putalpha(T.getchannel("A").point(lambda v: int(v * al)))
    return T


def region(S, x0, y, W=1080):
    """(rx, ry, rw, rh): recuadro (par) del overlay en el cuadro de video; mismo cálculo que `iconos_tachados.py` para 1 ícono."""
    pd = pad(S)
    rx, ry = x0 - pd - 20, y - pd - 20
    rw, rh = S + 2 * pd + 40, S + 2 * pd + 40
    return rx, ry, rw + rw % 2, rh + rh % 2


def exportar_overlay(nombre, S, x0, y, t0, tacha0, tacha1, hasta, fps, color, out_mov, pop=0.2, salida=SALIDA):
    """Overlay con ALFA (ProRes 4444) del recuadro del ícono, de `t0` (1.er cuadro del video a o después de t0) a `hasta`.
    -> dict con x, y, t_ini, dur (para `-itsoffset` + `overlay=x:y`)."""
    rx, ry, rw, rh = region(S, x0, y)
    pd = pad(S)
    f0 = int(math.ceil(t0 * fps - 1e-6))
    f1 = int(math.ceil(hasta * fps - 1e-6))      # primer cuadro que YA no se ve
    n = f1 - f0
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{rw}x{rh}", "-r", f"{fps}",
           "-i", "-", "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-vendor", "apl0", str(out_mov)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        t = (f0 + i) / fps
        fr = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
        T = cuadro(nombre, S, t, t0, tacha0, tacha1, hasta, pop, salida, color)
        if T is not None:
            ex = x0 - pd - rx
            ey = y - pd - ry
            Tw = S + 2 * pd
            fr.alpha_composite(T, (ex + (Tw - T.width) // 2, ey + (Tw - T.height) // 2))
        pr.stdin.write(fr.tobytes())
    pr.stdin.close()
    rc = pr.wait()
    if rc:
        sys.exit(rc)
    return {"overlay": str(out_mov), "x": rx, "y": ry, "w": rw, "h": rh, "fps": fps, "t_ini": round(f0 / fps, 4),
            "cuadros": n, "dur": round(n / fps, 4)}


def _rgb(hexa):
    h = hexa.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def main():
    for s in (sys.stdout, sys.stderr):      # el `--help` con tildes/flechas reventaba con cp1252 (Git Bash)
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:   # noqa: BLE001
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("nombre", choices=BLANCOS)
    ap.add_argument("--size", type=int, default=380, help="lado del cuadrado del ícono en px (default 380)")
    ap.add_argument("--x0", type=int, default=None, help="x de la izquierda del cuadrado (default centrado en 1080)")
    ap.add_argument("--y", type=int, default=30, help="y de la parte de ARRIBA del cuadrado")
    ap.add_argument("--p", type=float, default=1.0, help="progreso del tachón para --png (0..1)")
    ap.add_argument("--png", help="escribe el cuadro (o, con --fondo, el fondo con el ícono encima)")
    ap.add_argument("--fondo", help="imagen 1080×1920 sobre la que se pega el cuadro de --png")
    ap.add_argument("--t0", type=float, default=3.16)
    ap.add_argument("--tacha", type=float, nargs=2, default=None, metavar=("DESDE", "HASTA"))
    ap.add_argument("--hasta", type=float, default=None)
    ap.add_argument("--pop", type=float, default=0.2)
    ap.add_argument("--salida", type=float, default=SALIDA)
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--cruz-color", default=None, help="hex del tachón (default blanco), p. ej. #E53935")
    ap.add_argument("--overlay", help="exporta el overlay con alfa (.mov ProRes 4444) y un .json con su posición/tiempos")
    a = ap.parse_args()
    S = a.size
    x0 = a.x0 if a.x0 is not None else (1080 - S) // 2
    col = _rgb(a.cruz_color) if a.cruz_color else None
    if a.png:
        T = pieza(a.nombre, S, int(round(a.p * PQ)), col)
        pd = pad(S)
        if a.fondo:
            bg = Image.open(a.fondo).convert("RGBA")
            bg.alpha_composite(T, (x0 - pd, a.y - pd))
            bg.convert("RGB").save(a.png)
        else:
            T.save(a.png)
        print(f"   {a.png}  ({T.width}×{T.height}; cuadrado del ícono en x {x0}-{x0 + S}, y {a.y}-{a.y + S})")
    if a.overlay:
        if a.hasta is None:
            sys.exit("--overlay pide --hasta")
        td, th = a.tacha if a.tacha else (a.t0 + 0.30, a.t0 + 0.60)
        info = exportar_overlay(a.nombre, S, x0, a.y, a.t0, td, th, a.hasta, a.fps, col, a.overlay, a.pop, a.salida)
        side = str(a.overlay).rsplit(".", 1)[0] + ".json"
        with open(side, "w", encoding="utf-8") as f:
            json.dump(dict(info, nombre=a.nombre, size=S, tacha=[td, th], hasta=a.hasta,
                           comando=("ffmpeg -y -i <base.mp4> -itsoffset {t} -i {o} -filter_complex "
                                    "\"[0:v][1:v]overlay={x}:{y}:format=auto:eof_action=pass[v]\" -map \"[v]\" -map 0:a? "
                                    "-c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -c:a copy -movflags +faststart <salida.mp4>"
                                    ).format(t=info["t_ini"], o=a.overlay, x=info["x"], y=info["y"])),
                      f, ensure_ascii=False, indent=1)
        print(f"   {a.overlay}  {info}")


if __name__ == "__main__":
    main()
