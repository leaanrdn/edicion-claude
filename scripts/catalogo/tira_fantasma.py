"""tira_fantasma.py — tira «ANTES · MOVIMIENTO · DESPUÉS» de un efecto de video (catálogo visual de recursos, 13-10).

    python scripts/catalogo/tira_fantasma.py <video> <t_ini> <t_fin> <salida.jpg> [--n 6]
        [--medio fantasma|pico] [--solo-extremos] [--antes-t S] [--despues-t S]
        [--video-antes SIN_EFECTO.mp4] [--ultimo-peso 0.45] [--rotulo-medio MOVIMIENTO] [--ancho 360]

Tres paneles 9:16 (360x640 c/u) con rótulo arriba, JPG ~85:
  1. ANTES      = cuadro en t_ini (o --antes-t): justo antes de que empiece el efecto.
  2. MOVIMIENTO = FANTASMA: superposición (onion-skin) de N cuadros entre t_ini y t_fin; los primeros más
                  transparentes y el último el más fuerte (--ultimo-peso = peso del último, 0,45 por defecto;
                  en 1.0 sería opaco y taparía el rastro). Con --medio pico el panel es el cuadro PICO del efecto:
                  el que más se aparta de ANTES y DESPUÉS a la vez (destello de una luz, momento más borroso).
  3. DESPUÉS    = cuadro en t_fin (o --despues-t): el efecto ya asentado.
--solo-extremos → 2 paneles (ANTES | DESPUÉS), para efectos sin movimiento (CORTE, SINLUZ).
Imprime un JSON con los tiempos usados y el modo del panel medio (para el catálogo).
Sólo lee el video (ffmpeg), nunca lo modifica. Python con PIL + numpy (el del venv de video-use los trae).
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
FUENTES = [RAIZ / "fonts" / "Montserrat" / "static" / "Montserrat-Bold.ttf",
           RAIZ / "fonts" / "Montserrat" / "Montserrat-VariableFont_wght.ttf",
           Path("C:/Windows/Fonts/arialbd.ttf")]


def fuente(px):
    for f in FUENTES:
        if f.exists():
            try:
                return ImageFont.truetype(str(f), px)
            except OSError:
                pass
    return ImageFont.load_default()


def cuadro(video, t, ancho, alto, tmp, k):
    """Un cuadro del video en t (s) escalado a ancho x alto (relleno con recorte centrado)."""
    out = Path(tmp) / f"f{k}.png"
    vf = f"scale={ancho}:{alto}:force_original_aspect_ratio=increase,crop={ancho}:{alto}"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(t, 0):.4f}", "-i", str(video), "-frames:v", "1",
                        "-vf", vf, str(out)], capture_output=True, text=True)
    if r.returncode or not out.exists():
        sys.exit(f"!! ffmpeg no sacó el cuadro t={t:.3f}: {r.stderr[-300:]}")
    return np.asarray(Image.open(out).convert("RGB"), dtype=np.float32)


def fantasma(frames, ultimo_peso):
    """Promedio ponderado: pesos crecientes; el último vale `ultimo_peso` del total."""
    n = len(frames)
    if n == 1:
        return frames[0]
    # los n-1 primeros crecen linealmente (0,35 → 1) y se reparten (1-ultimo_peso)
    base = np.linspace(0.35, 1.0, n - 1)
    pesos = list(base / base.sum() * (1 - ultimo_peso)) + [ultimo_peso]
    acc = sum(p * f for p, f in zip(pesos, frames))
    return acc


def main():
    ap = argparse.ArgumentParser(description="Tira ANTES · MOVIMIENTO · DESPUÉS")
    ap.add_argument("video")
    ap.add_argument("t_ini", type=float)
    ap.add_argument("t_fin", type=float)
    ap.add_argument("salida")
    ap.add_argument("--n", type=int, default=6, help="cuadros del fantasma (5-8)")
    ap.add_argument("--medio", choices=["fantasma", "pico"], default="fantasma")
    ap.add_argument("--solo-extremos", action="store_true", help="2 paneles: ANTES | DESPUÉS")
    ap.add_argument("--antes-t", type=float)
    ap.add_argument("--video-antes", help="otro video para el panel ANTES (el material sin efecto; útil en aperturas)")
    ap.add_argument("--despues-t", type=float)
    ap.add_argument("--ultimo-peso", type=float, default=0.45)
    ap.add_argument("--rotulo-medio", default=None)
    ap.add_argument("--ancho", type=int, default=360)
    ap.add_argument("--muestras-pico", type=int, default=16)
    a = ap.parse_args()
    W, H = a.ancho, round(a.ancho * 16 / 9)
    if not a.t_ini < a.t_fin:
        sys.exit("!! t_ini debe ser < t_fin")
    ta = a.antes_t if a.antes_t is not None else a.t_ini
    td = a.despues_t if a.despues_t is not None else a.t_fin
    info = {"t_ini": a.t_ini, "t_fin": a.t_fin, "antes_t": ta, "despues_t": td}
    with tempfile.TemporaryDirectory() as tmp:
        antes = cuadro(a.video_antes or a.video, ta, W, H, tmp, "a")
        despues = cuadro(a.video, td, W, H, tmp, "d")
        paneles = [("ANTES", antes)]
        if not a.solo_extremos:
            if a.medio == "fantasma":
                ts = np.linspace(a.t_ini, a.t_fin, a.n)
                fr = [cuadro(a.video, float(t), W, H, tmp, i) for i, t in enumerate(ts)]
                info["medio"] = "fantasma"
                info["tiempos_fantasma"] = [round(float(t), 3) for t in ts]
                paneles.append((a.rotulo_medio or "MOVIMIENTO", fantasma(fr, a.ultimo_peso)))
            else:
                ts = np.linspace(a.t_ini, a.t_fin, a.muestras_pico)
                mejor, tm = None, None
                for i, t in enumerate(ts):
                    f = cuadro(a.video, float(t), W, H, tmp, f"p{i}")
                    # distancia a la recta entre antes y después: lo que el efecto agrega
                    p = (t - a.t_ini) / (a.t_fin - a.t_ini)
                    ref = antes * (1 - p) + despues * p
                    sc = float(np.abs(f - ref).mean())
                    if mejor is None or sc > mejor[0]:
                        mejor, tm = (sc, f), float(t)
                info["medio"] = "pico"
                info["t_pico"] = round(tm, 3)
                paneles.append((a.rotulo_medio or "PICO", mejor[1]))
        paneles.append(("DESPUÉS", despues))
    rot_h, sep = 30, 6
    n = len(paneles)
    lienzo = Image.new("RGB", (W * n + sep * (n - 1), H + rot_h), (18, 18, 18))
    d = ImageDraw.Draw(lienzo)
    fnt = fuente(17)
    for i, (rot, arr) in enumerate(paneles):
        x = i * (W + sep)
        lienzo.paste(Image.fromarray(np.clip(arr, 0, 255).astype("uint8")), (x, rot_h))
        tw = d.textlength(rot, font=fnt)
        d.text((x + (W - tw) / 2, 5), rot, font=fnt, fill=(235, 235, 235))
    Path(a.salida).parent.mkdir(parents=True, exist_ok=True)
    lienzo.save(a.salida, "JPEG", quality=85)
    info["salida"] = str(a.salida)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
