# -*- coding: utf-8 -*-
"""medir_karaoke_ref.py — UN comando para medir el karaoke/acento de subtítulos de un video de referencia.

    python scripts/analisis/medir_karaoke_ref.py "<video.mp4>" [--lang en] [--roi x0 x1 y0 y1] [--thr 25]

Hace, en orden (nació el 27-09 de la ficha analisis/KBOLD-REFERENCIA-LEVA.md, que costó 38 min y 18
scripts de prueba — 15 no servían):
  1. copia el video a un temporal ASCII si la ruta tiene emoji/unicode (ffmpeg/cv2 en Windows);
  2. Whisper `medium` con timestamps por palabra (cacheado al lado del temporal: `<temp>.words.json`);
  3. ROI AUTOMÁTICA de la banda de subtítulos: acumula la diferencia cuadro a cuadro JUSTO en el arranque
     de cada palabra y le resta la de mitad de palabra (el fondo se mueve siempre; el acento cambia SÓLO al
     arrancar la palabra) → la franja de filas/columnas con más señal sincronizada. Verificado contra la ROI
     medida a mano en Leva (x 40-680, y 850-935). Si falla, pasar `--roi` a mano;
  4. estadística de las transiciones (kbold_transitions_stats.py): onset vs. palabra, tiempo hasta asentar,
     alto/ancho del acento.
El COLOR del acento no se mide por umbral de color (miente: IMPREVISTOS §1); si hace falta, UNA lectura de
`scripts/verificar/leer_frames.py` en el tramo. No mira frames: todo sale como texto.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
sys.stdout.reconfigure(encoding="utf-8")


def ascii_copy(p):
    if re.fullmatch(r"[\x20-\x7e]+", str(p)):
        return p
    dst = Path(tempfile.gettempdir()) / ("karaoke_ref_" + re.sub(r"[^A-Za-z0-9]", "", p.stem)[:40] + p.suffix)
    if not dst.exists():
        shutil.copy2(p, dst)
    return dst


def transcribir(v, lang):
    out = v.with_suffix(".words.json")
    if not out.exists():
        subprocess.run([sys.executable, str(Path(__file__).parent / "kbold_transcribe.py"), str(v), str(out),
                        "--lang", lang], check=True, capture_output=True)
    return out


def gris(cap, f):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f)
    ok, fr = cap.read()
    return cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.int16) if ok else None


def roi_auto(v, words, thr):
    cap = cv2.VideoCapture(str(v))
    fps = cap.get(cv2.CAP_PROP_FPS)
    acc = None
    for w in words[1:]:
        fs = int(round(w["start"] * fps))
        fm = int(round(((w["start"] + w["end"]) / 2) * fps))
        if fm <= fs + 2:
            continue
        a0, a1, m0, m1 = gris(cap, fs - 1), gris(cap, fs + 1), gris(cap, fm - 1), gris(cap, fm + 1)
        if any(x is None for x in (a0, a1, m0, m1)):
            continue
        s = (np.abs(a1 - a0) > thr).astype(np.float32) - (np.abs(m1 - m0) > thr).astype(np.float32)
        acc = s if acc is None else acc + s
    cap.release()
    if acc is None:
        return None
    acc = np.clip(acc, 0, None)
    filas = acc.sum(1)
    y = int(np.argmax(filas))
    lim = 0.35 * filas[y]
    y0 = y
    while y0 > 0 and filas[y0 - 1] > lim:
        y0 -= 1
    y1 = y
    while y1 < len(filas) - 1 and filas[y1 + 1] > lim:
        y1 += 1
    pad = max(8, (y1 - y0) // 3)
    y0, y1 = max(0, y0 - pad), min(acc.shape[0], y1 + pad)
    cols = acc[y0:y1].sum(0)
    xs = np.where(cols > 0.05 * cols.max())[0]
    return int(xs.min()), int(xs.max()), y0, y1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--roi", nargs=4, type=int)
    ap.add_argument("--thr", type=int, default=25)
    ap.add_argument("--solo-roi", action="store_true", help="sólo imprime la ROI detectada")
    a = ap.parse_args()
    v = ascii_copy(Path(a.video))
    wj = transcribir(v, a.lang)
    words = json.load(open(wj, encoding="utf-8"))["words"]
    print(f"# {len(words)} palabras (Whisper medium) · {wj}")
    roi = tuple(a.roi) if a.roi else roi_auto(v, words, a.thr)
    if roi is None:
        sys.exit("!! no pude detectar la banda de subtítulos: pasar --roi x0 x1 y0 y1")
    print(f"# ROI {'manual' if a.roi else 'AUTO'}: x {roi[0]}-{roi[1]} · y {roi[2]}-{roi[3]}")
    if a.solo_roi:
        return 0
    subprocess.run([sys.executable, str(Path(__file__).parent / "kbold_transitions_stats.py"), str(v), str(wj),
                    "--roi", *map(str, roi), "--thr", str(a.thr)])
    return 0


if __name__ == "__main__":
    sys.exit(main())
