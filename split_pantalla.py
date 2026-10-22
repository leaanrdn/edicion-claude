# -*- coding: utf-8 -*-
r"""PANTALLA DIVIDIDA — el split 50/50 del hook, como herramienta (2026-08-28).

El formato estaba declarado en el sistema (R46 lo estrena, R50-c9 es el primero filmado) pero
se componía a mano en el script de cada pieza. Acá va una sola vez.

    python split_pantalla.py av_nosubs.mp4 salida.mp4 --hasta 3.77 \\
        --arriba silla.mp4 --arriba capilar.mp4 [--y 340]

Arriba, los clips que explican (MUDOS, en el orden en que se pasan); abajo, el a-roll recortado
a una ventana de 1080x960 centrada en la cara. Al llegar a `--hasta` **se abre a cuadro completo**
de un corte. El audio es el del a-roll, entero y sin tocar.

⛔ **EL SPLIT DURA SÓLO EL BLOQUE DEL HOOK** (Leandro, 2026-08-28) — `--hasta` es el fin del
take 0, no un número elegido. Estirarlo al segundo bloque le come un tercio de la pieza al
formato y el corte deja de caer donde la pieza cambia de idea.

⛔ **Y LOS CLIPS DE ARRIBA SE REPARTEN ESE TIEMPO EN PARTES IGUALES** (misma fecha): se pasan
sin duración y el tool divide. Declarar duraciones a mano es la excepción.

⛔ **Durante el split, el subtítulo va EN EL MEDIO**, sobre la juntura de las dos mitades — abajo
cae sobre la boca, porque la cara ocupa 780 de los 960 px de la mitad inferior. Se hace re-tipeando
el ASS que emite `subs.py` (`\an2\pos(540,1450)` → `\an5\pos(540,960)` en los eventos que empiezan
antes de `--hasta`) y re-quemando sobre la salida de este tool.

⛔ VA ANTES DE `subs.py`: los subtítulos se queman encima del compuesto, no al revés — si no,
el cartel del hook queda escalado adentro de la mitad de abajo.

⛔ El orden de los clips de arriba NO se invierte: primero el que frena el scroll, después el que
explica. «Nadie frena el scroll por una cóclea» (doc de producción R50).

GOTCHAS que esta receta ya resuelve:
  · las dos mitades se re-encodean con LOS MISMOS parámetros y recién ahí se concatenan; con
    encodings distintos el concat sale con un salto de color en el corte.
  · el audio NO pasa por el concat: se muxea del original al final, así no hay drift de frames.
  · si un clip de arriba dura menos de lo pedido, se congela su último frame en vez de dejar
    negro (el motor entrega 4-6 s y el tramo puede pedir más).
"""
import argparse, json, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W, H = 1080, 1920
MITAD = H // 2                      # 960
FPS = 30


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode:
        sys.exit("ffmpeg falló:\n" + " ".join(cmd) + "\n" + p.stderr[-1500:])


def dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip()
    return float(out)


ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("salida")
ap.add_argument("--hasta", type=float, required=True,
                help="segundo en el que el split se abre a cuadro completo")
ap.add_argument("--arriba", nargs="+", action="append", metavar="CLIP [DUR]",
                required=True, help="clip de la mitad de arriba (y, opcional, sus segundos)")
ap.add_argument("--y", type=int, default=180,
                help="borde superior de la ventana 1080x960 que se recorta del a-roll (la cara)")
a = ap.parse_args()

src, dst = Path(a.video), Path(a.salida)
tmp = dst.parent / "_split_tmp"
tmp.mkdir(exist_ok=True)

if a.y < 0 or a.y + MITAD > H:
    sys.exit("--y %d deja la ventana fuera del cuadro (0..%d)" % (a.y, H - MITAD))

# ⛔ LOS CLIPS DE ARRIBA SE REPARTEN EL TIEMPO EN PARTES IGUALES (Leandro, 2026-08-28).
# Es el default y no hace falta declarar duraciones: se divide `--hasta` por la cantidad de
# clips. Pasarle una duración a mano es la excepción, y entonces tienen que sumar el largo
# del split.
if all(len(x) == 1 for x in a.arriba):
    n = len(a.arriba)
    tramos = [(Path(x[0]), a.hasta / n) for x in a.arriba]
    print("reparto equitativo: %d clips × %.2f s" % (n, a.hasta / n))
else:
    if any(len(x) != 2 for x in a.arriba):
        sys.exit("o TODOS los --arriba llevan duración, o ninguno (reparto equitativo)")
    tramos = [(Path(c), float(d)) for c, d in a.arriba]
    total = sum(d for _, d in tramos)
    if abs(total - a.hasta) > 0.05:
        print("⚠ los clips de arriba suman %.2f s y el split dura %.2f s — se ajusta el último"
              % (total, a.hasta))
        c, d = tramos[-1]
        tramos[-1] = (c, d + (a.hasta - total))

VCODEC = ["-c:v", "libx264", "-preset", "medium", "-crf", "17",
          "-pix_fmt", "yuv420p", "-r", str(FPS)]

# --- 1. la tira de arriba: cada clip a 1080x960, congelando el último frame si falta ---
partes = []
for i, (clip, d) in enumerate(tramos):
    if not clip.exists():
        sys.exit("no existe %s" % clip)
    disp = dur(clip)
    out = tmp / ("top_%02d.mp4" % i)
    vf = ("scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,setsar=1"
          % (W, MITAD, W, MITAD))
    if disp < d - 0.02:
        print("   %s dura %.2f s y el tramo pide %.2f — se congela el último frame"
              % (clip.name, disp, d))
        vf += ",tpad=stop_mode=clone:stop_duration=%.3f" % (d - disp)
    run(["ffmpeg", "-y", "-i", str(clip), "-t", "%.3f" % d, "-an", "-vf", vf] + VCODEC + [str(out)])
    partes.append(out)

lista = tmp / "top.txt"
lista.write_text("".join("file '%s'\n" % p.as_posix() for p in partes), encoding="utf-8")
tira = tmp / "tira.mp4"
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(tira)])

# --- 2. el tramo con split: arriba la tira, abajo el a-roll recortado ---
split = tmp / "split.mp4"
run(["ffmpeg", "-y", "-i", str(tira), "-i", str(src), "-t", "%.3f" % a.hasta, "-an",
     "-filter_complex",
     "[1:v]crop=%d:%d:0:%d,setsar=1[abajo];[0:v][abajo]vstack=inputs=2[v]" % (W, MITAD, a.y),
     "-map", "[v]"] + VCODEC + [str(split)])

# --- 3. el resto, a cuadro completo ---
resto = tmp / "resto.mp4"
run(["ffmpeg", "-y", "-ss", "%.3f" % a.hasta, "-i", str(src), "-an",
     "-vf", "setsar=1"] + VCODEC + [str(resto)])

# --- 4. concat de video + el audio original entero ---
lista2 = tmp / "todo.txt"
lista2.write_text("file '%s'\nfile '%s'\n" % (split.as_posix(), resto.as_posix()), encoding="utf-8")
mudo = tmp / "mudo.mp4"
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lista2), "-c", "copy", str(mudo)])
run(["ffmpeg", "-y", "-i", str(mudo), "-i", str(src),
     "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
     "-shortest", str(dst)])

d0, d1 = dur(src), dur(dst)
print("%s: %.2f s -> %.2f s · split 0-%.2f s (%s) · abre a full en %.2f"
      % (dst.name, d0, d1, a.hasta, " + ".join("%s %.1fs" % (c.name[:18], d) for c, d in tramos),
         a.hasta))
if abs(d0 - d1) > 0.08:
    sys.exit("⛔ la duración cambió %.2f s — el concat truncó algo, NO entregar" % (d1 - d0))
