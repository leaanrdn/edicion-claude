# -*- coding: utf-8 -*-
"""Busca CUADROS INTRUSOS en un entregable: 1-2 cuadros sueltos que no se parecen ni al anterior
ni al siguiente (la persona que desaparece, el b-roll que entra un cuadro antes, el flash de la
capa de abajo).

    python scripts/verificar/cuadro_intruso.py <video.mp4> [<video2.mp4> …]
    python scripts/verificar/cuadro_intruso.py "<carpeta>"          (todos los .mp4 de adentro)

Nació de FOUNDER lejo1 (2026-09-27): en 4,300 s Alejo desaparecía 1 cuadro (queda el b-roll solo)
y TODOS los gates daban verde — transcripción, subs y contraste no miran un cuadro. `IMPREVISTOS.md` §1.

Cómo mide (en texto, sin mirar frames): una pasada de ffmpeg a 54×96 en gris, grilla 3×3, luma
media por celda. Un cuadro i (o un par i,i+1) es intruso si en alguna celda se aleja de AMBOS
vecinos (antes y después del hueco) más de SALTO, y en ESA celda los vecinos se parecen (< SALTO/2).
Un corte de plano normal es un escalón (cambia y se queda): no dispara. La luz de transición es
una rampa de varios cuadros: tampoco. (16-11) La celda marcada se confirma POR PÍXEL: si el tramo se
parece a uno de sus vecinos más que los vecinos entre sí (/PARECIDO), las medias coincidían por
casualidad (gesto antes de una costura a otra escena, b-roll y sub que cambian a 1 cuadro) → no
dispara. `test_cuadro_intruso_fp.py`.

⚠ La LUZ RÁPIDA (`fx_pass`, leak a 2,4×) parpadea SOLA: el asset medido con este mismo script da
2 «intrusos» en 0,27-0,40 s. Por eso `--luz t1,t2,…` (los tiempos de corte donde `fx_pass` puso
luz) ignora [t−0,3 ; t+0,8]. En FOUNDER hay una sola luz: la duración del hook (`adhN/pip/final.mp4`).

    python scripts/verificar/cuadro_intruso.py <video.mp4> --luz 10.153

Sale con código 1 si encuentra alguno: `!! CUADRO INTRUSO t=… celda … (antes/cuadro/después)`.
Qué hacer con uno: ver el compositor de ese tramo (`hook_pip_founder.py`, `marco_pip.py::grilla`)
y el `t1` más cercano de su `compose.json`.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
W, H, FPS = 54, 96, 30
SALTO = 15.0          # luma 0-255 en la celda; el caso real de lejo1 saltaba ~23-27
ESTABLE = SALTO * 0.4  # (17-10) máx. cambio entre los 2 cuadros de cada lado para que el desvío sea «de golpe» (si no, es movimiento)
CORTE = 40.0           # escalón de luma entre cuadros vecinos que ya es un corte de plano (no rampa de movimiento)
MAX_LARGO = 2     # cuadros sueltos que cuentan como intruso (más largo ya es un plano)
# (16-11, HERRAMIENTA B) la media de la celda puede coincidir por casualidad (H72-LEAN ad7: hombre 102 / cocina 105).
# POR PÍXEL: si el tramo se parece a UNO de sus vecinos más que los vecinos entre sí / PARECIDO → movimiento o dos
# pasos legítimos pegados, no un intruso. Medido: falsos 1,81 y 3,26 · intrusos reales y fabricados ≤ 1,09.
PARECIDO = 1.4


def grises(video):
    """(n, H, W) gris float32 a 54×96."""
    cmd = ["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"fps={FPS},scale={W}:{H},format=gray",
           "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)


def celdas(f):
    """3×3 celdas → (n, 9) luma media."""
    return f.reshape(-1, 3, f.shape[1] // 3, 3, f.shape[2] // 3).mean(axis=(2, 4)).reshape(len(f), 9)


def cuadros(video):
    return celdas(grises(video))


def _movimiento(px, i, largo, k):
    """Celda k por píxel: ¿el tramo i…i+largo-1 se parece a un vecino más que los vecinos entre sí / PARECIDO?"""
    alto, ancho = px.shape[1] // 3, px.shape[2] // 3
    f, col = divmod(k, 3)
    cel = lambda j: np.asarray(px[j][f * alto:(f + 1) * alto, col * ancho:(col + 1) * ancho], np.float32)  # noqa: E731
    a, d = cel(i - 1), cel(i + largo)
    ta = max(float(np.abs(cel(j) - a).mean()) for j in range(i, i + largo))
    td = max(float(np.abs(cel(j) - d).mean()) for j in range(i, i + largo))
    return float(np.abs(a - d).mean()) >= PARECIDO * min(ta, td)


def intrusos(c, px=None):
    """c = (n, 9) de `celdas`; px = los cuadros (n, H, W) para confirmar POR PÍXEL (sin px: criterio viejo, sólo medias)."""
    hall = []
    n = len(c)
    for largo in range(1, MAX_LARGO + 1):
        for i in range(1, n - largo):
            antes, despues = c[i - 1], c[i + largo]
            tramo = c[i:i + largo]
            d = np.minimum(np.abs(tramo - antes), np.abs(tramo - despues)).min(axis=0)
            # por CELDA: en un cambio de plano (orig → full en lejo1) el resto del cuadro cambia,
            # pero donde está la persona antes y después se parecen y el intruso no
            d[np.abs(antes - despues) >= SALTO / 2] = 0
            # (HF, piloto 17-10) GESTO ≠ CORTE BUG: una mano/brazo que se mueve SUBE y BAJA en rampa (≥3 cuadros:
            # los vecinos a ±1/±2 NO se parecen entre sí). Un intruso real (foto de otra toma, negro, matte que falla)
            # entra y sale de golpe: el cuadro de antes y el anterior a ése son casi iguales, e igual del lado de después.
            # (un escalón ≥ CORTE entre esos vecinos es un corte de plano, no una rampa: ahí el vecino ya cambió de
            # base y el desvío sigue contando — así un parpadeo pegado a un corte no se pierde)
            if i >= 2:
                s = np.abs(antes - c[i - 2])
                d[(s > ESTABLE) & (s < CORTE)] = 0
            if i + largo + 1 < n:
                s = np.abs(despues - c[i + largo + 1])
                d[(s > ESTABLE) & (s < CORTE)] = 0
            if px is not None:
                for kk in np.flatnonzero(d > SALTO):
                    if _movimiento(px, i, largo, int(kk)):
                        d[kk] = 0
            k = int(np.argmax(d))
            if d[k] > SALTO:
                hall.append((i, largo, k, antes[k], tramo[0][k], despues[k]))
    # un intruso de 1 cuadro también aparece dentro de uno de 2: quedarse con el primero por posición
    vistos, out = set(), []
    for h in sorted(hall):
        if not ({h[0], h[0] + h[1] - 1} & vistos):
            out.append(h); vistos |= set(range(h[0], h[0] + h[1]))
    return out


def main():
    argv, luz = sys.argv[1:], []
    if "--luz" in argv:
        k = argv.index("--luz")
        luz = [float(x) for x in argv[k + 1].split(",")]
        del argv[k:k + 2]
    args = [Path(a) for a in argv]
    if not args:
        print(__doc__); sys.exit(2)
    videos = [v for a in args for v in (sorted(a.glob("*.mp4")) if a.is_dir() else [a])]
    malos = 0
    for v in videos:
        px = grises(v)
        hs = [h for h in intrusos(celdas(px), px)
              if not any(t - 0.3 <= h[0] / FPS <= t + 0.8 for t in luz)]
        print(f"{'!!' if hs else 'OK'} {v.name}: {len(hs)} intruso(s)")
        for i, largo, k, a, x, d in hs:
            print(f"   !! CUADRO INTRUSO t={i / FPS:.3f}s ({largo} cuadro/s) celda {k // 3},{k % 3} "
                  f"luma {a:.0f} → {x:.0f} → {d:.0f}")
        malos += bool(hs)
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
