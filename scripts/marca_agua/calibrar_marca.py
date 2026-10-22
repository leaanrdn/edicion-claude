"""calibrar_marca.py — busca offx/offy/scale/gain de la estrellita ✦ para UN lote de clips.

    python scripts/marca_agua/calibrar_marca.py <clip.mp4> [<clip2.mp4> …] [--tiempos 2,5,8]

Por qué existe (2026-09-24, R65-c1): con el default (offx/offy −24, scale 1, gain 0,6) el
tapado quedó ~15 px abajo a la derecha de la marca real — la estrella seguía y encima
aparecía su sombra invertida. La posición cambia según de dónde salga el clip, y ajustarla a
ojo cuesta una imagen por intento. Esto la mide: para cada candidato invierte la mezcla sobre
varios frames y se queda con el que deja el parche más LISO (menor variación total dentro de
la caja, relativa al mismo borde sin tocar). Un tapado bien puesto no deja borde; uno corrido
deja la estrella de un lado y su negativo del otro, que es mucho borde.

Imprime la mejor combinación y el comando listo. Después se MIRA el recorte con --muestra.
"""
import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from quitar_marca_gemini import BG, caja  # noqa: E402


def frame(clip, t):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(clip),
                                   "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    info = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
                                    "-show_entries", "stream=width,height", "-of", "csv=p=0",
                                    str(clip)]).decode().strip().split(",")
    W, H = int(info[0]), int(info[1])
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32), W, H


def tv(img):
    g = img.mean(axis=2)
    return np.abs(np.diff(g, axis=0)).sum() + np.abs(np.diff(g, axis=1)).sum()


def puntaje(frames, offx, offy, scale, gain):
    # ⛔ LA VENTANA DE MEDICIÓN ES FIJA — la misma esquina para todos los candidatos. La primera
    # versión medía alrededor de la caja de CADA candidato, y así no eran comparables: ganaba el
    # que se iba contra el borde (offy +3) sin tocar la estrella, con un 34 % que parecía un éxito.
    tot = 0.0
    for f, W, H in frames:
        x, y, size = caja(W, H, offx, offy, scale)
        a = np.asarray(Image.open(BG).convert("RGB").resize((size, size), Image.LANCZOS),
                       dtype=np.float32).max(axis=2) / 255.0 * gain
        a = np.minimum(a, 0.99)[..., None]
        base = min(W, H)
        vx0, vy0 = W - base * 2 // 5, H - base * 2 // 5          # esquina fija abajo-derecha
        g = f.copy()
        sub = g[y:y + size, x:x + size]
        g[y:y + size, x:x + size] = np.clip((sub - a * 255.0) / (1.0 - a), 0, 255)
        tot += tv(g[vy0:, vx0:])
    return tot


def _pasa_altos(img, r=6):
    from PIL import ImageFilter
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return img - np.asarray(im.filter(ImageFilter.BoxBlur(r)), dtype=np.float32)


def ubicar(frames, scale=1.0):
    """⭐ El instrumento que SÍ ve la estrella (2026-09-24): la marca suma a·(255−fondo), así que en
    el pasa-altos del frame aparece la forma de la plantilla. Se correlaciona el pasa-altos del
    promedio de los frames (la estrella es fija, el fondo cambia entre clips) contra el de la
    plantilla y se devuelve la caja (x, y, size) de máxima correlación. La métrica de «parche
    liso» de abajo no discriminaba: la textura de los cajones pesaba más que la estrella."""
    f0, W, H = frames[0]
    base = min(W, H)
    size = max(8, round(max(24, round(base / 15)) * scale))
    vx0, vy0 = W - base * 2 // 5, H - base * 2 // 5
    prom = np.mean([f[vy0:, vx0:].mean(axis=2) for f, _, _ in frames], axis=0)
    hp = _pasa_altos(prom)
    t = np.asarray(Image.open(BG).convert("L").resize((size, size), Image.LANCZOS),
                   dtype=np.float32)
    t = _pasa_altos(t, 3)
    t = (t - t.mean()) / (t.std() + 1e-6)
    best = (-1e9, 0, 0)
    for yy in range(0, hp.shape[0] - size):
        for xx in range(0, hp.shape[1] - size):
            p = hp[yy:yy + size, xx:xx + size]
            c = float((p * t).sum() / (p.std() * size * size + 1e-6))
            if c > best[0]:
                best = (c, xx + vx0, yy + vy0)
    return best[1], best[2], size, best[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="+")
    ap.add_argument("--tiempos", default="2,5,8")
    a = ap.parse_args()
    frames = [frame(c, t) for c in a.clips for t in a.tiempos.split(",")]
    f0, W, H = frames[0]
    print("posición por correlación con la plantilla:")
    for sc in (0.92, 1.0, 1.08):
        x, y, size, c = ubicar(frames, sc)
        dx, dy, _ = caja(W, H, 0, 0, sc)
        print(f"  scale {sc}: caja x={x} y={y} size={size} · corr {c:.2f} · "
              f"--offx {x - dx} --offy {y - dy} --scale {sc}")
    print("La de mayor corr es la buena (en R65-c1: 0,60 contra 0,23 de los vecinos). El GAIN se "
          "ajusta mirando el recorte con --muestra: contorno claro → subir, sombra oscura → bajar.")
    # ⚠ `puntaje` (la lisura del parche) quedó sin usar A PROPÓSITO: no discrimina —la textura del
    # fondo pesa más que la estrella— y en su primera versión devolvió un óptimo falso. Se deja
    # como registro del instrumento que mintió [[medir-mal-antes-de-arreglar]].


if __name__ == "__main__":
    main()
