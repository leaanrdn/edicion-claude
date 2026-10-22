"""muestra_lado_a_lado.py — MUESTRA para Leandro: recorte VIEJO (MatAnyone) vs NUEVO (RVM + SAM) sobre verde, zoom al frasco.

    python muestra_lado_a_lado.py <carpeta con tramo_frente.mp4/tramo_alfa.mp4 (viejo) y rapido/ (nuevo)> <salida.mp4> x y w h

(x y w h = caja del zoom en píxeles del tramo). Rótulo arriba de cada columna: ANTES / AHORA.
"""
import subprocess
import sys
from pathlib import Path

d, out = Path(sys.argv[1]), sys.argv[2]
x, y, w, h = (int(v) for v in sys.argv[3:7])
ZW = 480                      # ancho de cada columna
ZH = int(ZW * h / w) // 2 * 2  # alto con la proporción de la caja
FONT = "C\\:/Windows/Fonts/arialbd.ttf"


def col(i_f, i_a, rot, color):
    return (f"[{i_a}:v]format=gray[a{i_a}];[{i_f}:v][a{i_a}]alphamerge[k{i_a}];"
            f"color=c=0x00B140:s=720x1280:r=30[g{i_a}];[g{i_a}][k{i_a}]overlay=shortest=1,"
            f"crop={w}:{h}:{x}:{y},scale={ZW}:{ZH}:flags=lanczos,"
            f"drawbox=x=0:y=0:w={ZW}:h=44:color=black@0.85:t=fill,"
            f"drawtext=fontfile='{FONT}':text='{rot}':fontcolor={color}:fontsize=26:x=(w-text_w)/2:y=9[c{i_a}]")


fc = col(0, 1, "ANTES  MatAnyone (viejo)", "white") + ";" + col(2, 3, "AHORA  RVM + SAM (nuevo)", "yellow") + \
     ";[c1][c3]hstack=2[v]"
cmd = ["ffmpeg", "-v", "error", "-y",
       "-i", str(d / "tramo_frente.mp4"), "-i", str(d / "tramo_alfa.mp4"),
       "-i", str(d / "rapido" / "tramo_frente.mp4"), "-i", str(d / "rapido" / "tramo_alfa.mp4"),
       "-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-an", out]
r = subprocess.run(cmd, capture_output=True, text=True)
print(r.stderr[-800:] if r.returncode else f"ok {out}")
sys.exit(r.returncode)
