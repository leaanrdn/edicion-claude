# -*- coding: utf-8 -*-
"""Miniaturas representativas de cada anuncio analizado, para el PDF de competencia."""
import subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")

SRC = Path(r"C:\Users\user\Downloads\ANALISIS DRIVE 0208\VIDEOS PARA VER FORMATOSS")
OUT = Path(r"C:\Users\user\Downloads\EdicionClaude\analisis\_img-competencia-2026-08-02")
OUT.mkdir(parents=True, exist_ok=True)

# tiempos elegidos a mano: hook · dispositivo · mecanismo/prueba · cierre
T = {
 "A01": [0.6, 8.9, 12.4, 49.6],
 "A02": [0.6, 4.6, 12.2, 24.9],
 "A03": [0.6, 13.2, 19.8, 30.0],
 "A04": [1.4, 3.1, 13.9, 28.6],
 "A05": [0.8, 8.4, 21.6, 57.4],
 "A06": [0.8, 9.8, 14.2, 21.6],
 "A07": [0.8, 6.6, 18.0, 38.4],
 "A08": [0.8, 10.4, 16.0, 26.0],
 "A09": [1.0, 15.0, 40.0, 60.0],
 "A10": [1.2, 17.6, 29.8, 48.3],
 "A11": [1.3, 12.6, 23.9, 45.2],
}
for vid, ts in T.items():
    for i, t in enumerate(ts, 1):
        dst = OUT / f"{vid}_{i}.jpg"
        subprocess.run(["ffmpeg", "-y", "-ss", f"{t}", "-i", str(SRC / f"{vid}.mp4"),
                        "-frames:v", "1", "-vf", "scale=300:-2", "-q:v", "4", str(dst)],
                       capture_output=True)
    print(f"{vid}: {len(ts)} frames")
print("->", OUT)
