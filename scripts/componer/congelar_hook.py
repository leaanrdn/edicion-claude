# -*- coding: utf-8 -*-
"""congelar_hook.py — CONGELADOS con barra de volumen dentro de un hook ya hecho (H60 ad4 v2, 20-10, Leandro 22:10).

  python scripts/componer/congelar_hook.py <base.mp4> <av_nosubs.mp4> <cartel.png> <salida.mp4>
      --cartel-xy X Y --corte A_FIN B_INI DUR MODO [--corte ...] [--barra-xy 940 1010]

Cada `--corte` = reemplaza el tramo [A_FIN, B_INI] de la base por un CONGELADO de DUR s:
el cuadro de `av_nosubs` (a-roll SIN subtítulo) en A_FIN + el cartel (PNG RGBA) + la BARRA (5 bloques de 70x40 px, hueco 10,
como `Downloads/MUESTRA-BARRA-H60-ad4.mp4`). Audio del congelado = silencio (el tono se pone aparte con `tono_seco.py`).
MODO de la barra: `rojo` (5 bloques rojos) · `rojo-amarillo-verde` (2 bloques; degradé CONTINUO rojo→amarillo→verde en DUR).
A_FIN y B_INI en múltiplos de 1/30 s (cuadro exacto). Todo lo demás (cartel, insert, pip, sub) corre por la nueva duración.
La base NO se toca. Imprime los tiempos de cada congelado en la salida.
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

FPS = 30
# BARRA = la de `barra_muestra.py` (20-10, Leandro «como la muestra»): 10 segmentos 70x40, hueco 10, x 940, el de arriba en
# Y0=760 (i=0 abajo); apagados blanco@0.25; encendidos @0.95 por altura (i>=7 rojo E53935, i>=4 amarillo FDD835, resto verde
# 43A047); al entrar suben 0,025 s por segmento. `alta` = 9 encendidos fijos; `baja` = arranca en 9 y BAJA continuo hasta 2
# (el segmento i=8..2 se apaga a dur*(9-i)/8). (viejos nombres: rojo=alta, rojo-amarillo-verde=baja)
BX, BW, BY0, BH, BGAP, BN = 940, 70, 760, 40, 10, 10


def COL(i):
    return (0xE5, 0x39, 0x35) if i >= 7 else ((0xFD, 0xD8, 0x35) if i >= 4 else (0x43, 0xA0, 0x47))


def barra(img, modo, t, dur):
    modo = {"rojo": "alta", "rojo-amarillo-verde": "baja"}.get(modo, modo)
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    for i in range(BN):
        y = BY0 + (BN - 1 - i) * (BH + BGAP)
        d.rectangle([BX, y, BX + BW - 1, y + BH - 1], fill=(255, 255, 255, int(255 * 0.25)))
        if i < 9:
            t_on = i * 0.025
            t_off = dur * (9 - i) / 8 if (modo == "baja" and i >= 2) else 1e9
            if t_on <= t < t_off:
                d.rectangle([BX, y, BX + BW - 1, y + BH - 1], fill=COL(i) + (int(255 * 0.95),))
    img.alpha_composite(capa)


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-1500:]); sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base"); ap.add_argument("nosubs"); ap.add_argument("cartel"); ap.add_argument("salida")
    ap.add_argument("--cartel-xy", nargs=2, type=int, required=True)
    ap.add_argument("--corte", nargs=4, action="append", required=True, metavar=("A_FIN", "B_INI", "DUR", "MODO"))
    ap.add_argument("--cuadro-t", nargs=2, action="append", type=float, default=[], metavar=("IDX", "T"),
                    help="congelar el cuadro de av_nosubs en T (s) en vez del último antes del corte (IDX = n.º de --corte, 0=1.º)")
    ap.add_argument("--solo-cartel-hasta", type=float, default=None)
    a = ap.parse_args()
    cortes = sorted((float(c[0]), float(c[1]), float(c[2]), c[3]) for c in a.corte)
    tmp = Path(tempfile.mkdtemp(prefix="congelar_"))
    cart = Image.open(a.cartel).convert("RGBA")
    clips = []
    for n, (af, bi, dur, modo) in enumerate(cortes):
        still = tmp / f"s{n}.png"
        tc = dict((int(x[0]), x[1]) for x in a.cuadro_t).get(n, af - 1 / FPS)
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{tc:.4f}", "-i", a.nosubs, "-frames:v", "1", still])
        base = Image.open(still).convert("RGBA")
        base.alpha_composite(cart, tuple(a.cartel_xy))
        nf = int(round(dur * FPS))
        d = tmp / f"f{n}"; d.mkdir()
        for i in range(nf):
            fr = base.copy()
            barra(fr, modo, i / FPS, dur)
            fr.convert("RGB").save(d / f"{i:03d}.png")
        clip = tmp / f"c{n}.mp4"
        run(["ffmpeg", "-v", "error", "-y", "-framerate", FPS, "-i", d / "%03d.png", "-c:v", "libx264", "-crf", 14,
             "-pix_fmt", "yuv420p", "-r", FPS, clip])
        clips.append(clip)
    # grafo: segmentos de la base + congelados
    segs, t = [], 0.0
    for (af, bi, dur, modo) in cortes:
        segs.append((t, af)); t = bi
    segs.append((t, None))
    inputs = ["-i", a.base] + sum([["-i", str(c)] for c in clips], [])
    fg, v, au, pos = [], [], [], 0.0
    k = 0
    for i, (s0, s1) in enumerate(segs):
        rng = f"start={s0:.4f}" + (f":end={s1:.4f}" if s1 is not None else "")
        fg.append(f"[0:v]trim={rng},setpts=PTS-STARTPTS,fps={FPS}[v{k}]")
        fg.append(f"[0:a]atrim={rng},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[a{k}]")
        v.append(f"[v{k}]"); au.append(f"[a{k}]"); k += 1
        if i < len(cortes):
            dur = cortes[i][2]
            fg.append(f"[{i + 1}:v]setpts=PTS-STARTPTS[v{k}]")
            fg.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={dur},asetpts=PTS-STARTPTS[a{k}]")
            v.append(f"[v{k}]"); au.append(f"[a{k}]"); k += 1
    fg.append("".join(x for p in zip(v, au) for x in p) + f"concat=n={k}:v=1:a=1[vo][ao]")
    run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(fg), "-map", "[vo]", "-map", "[ao]",
         "-c:v", "libx264", "-crf", 14, "-preset", "medium", "-pix_fmt", "yuv420p", "-r", FPS,
         "-c:a", "aac", "-b:a", "192k", a.salida])
    # tiempos nuevos
    t0 = 0.0
    off = 0.0
    for (af, bi, dur, modo) in cortes:
        ini = af + off
        print(f"   congelado {modo}: {ini:.3f}-{ini + dur:.3f} s (reemplaza {af:.3f}-{bi:.3f} de la base)")
        off += dur - (bi - af)
    print(f"   OK → {a.salida}")


if __name__ == "__main__":
    sys.exit(main())
