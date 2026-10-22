"""muestra_fuera_torso.py — MUESTRA del frasco con el criterio de Leandro (10-10): se ve el frasco CUANDO SALE DEL TORSO.
Elige por numeros los cuadros donde la caja de YOLO sobresale de la silueta de RVM solo (detector/fuera_torso.py), imprime la
cobertura de ESA parte (viejo MatAnyone / nuevo YOLO+SAM; RVM solo = 0 por definicion) y arma ANTES | AHORA | RVM SOLO
con zoom al frasco, SOLO esos cuadros (tandas pegadas, +-PAD), camara lenta x2 y el numero de cuadro en cada columna.

    .venv-matanyone/env/Scripts/python analisis/_comparar-rvm/muestra_fuera_torso.py <H4N|SUSC|H4D> <salida.mp4> [umbral=0.25]
Si el clip tiene < 3 cuadros con frasco afuera lo dice y NO arma muestra (ese clip no sirve de muestra)."""
import subprocess
import sys
import os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "detector"))
from fuera_torso import medir, resumen, DIR, CR, PW, PH, rvm_alfa  # noqa

k, out = sys.argv[1], sys.argv[2]
um = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
PAD, ZW, MIN_CUADROS = 4, 400, 3
filas = medir(k, um)
print(k, resumen(k, filas))
if len(filas) < MIN_CUADROS:
    sys.exit(f"{k}: el frasco casi no sale del torso ({len(filas)} cuadros): no sirve de muestra")
d = CR + "\\" + DIR[k]
# zoom: union de las cajas + margen, proporcion fija
x0 = max(0, min(f["caja"][0] for f in filas) - 50); y0 = max(0, min(f["caja"][1] for f in filas) - 50)
x1 = min(PW, max(f["caja"][2] for f in filas) + 50); y1 = min(PH, max(f["caja"][3] for f in filas) + 50)
w, h = (x1 - x0) // 2 * 2, (y1 - y0) // 2 * 2
ZH = int(ZW * h / w) // 2 * 2
# tandas de cuadros
ns = sorted(f["n"] for f in filas)
seg = []
for n in ns:
    if seg and n - seg[-1][1] <= 12:
        seg[-1][1] = n
    else:
        seg.append([n, n])
sel = "+".join(f"between(n\\,{max(0, a - PAD)}\\,{b + PAD})" for a, b in seg)
print("tandas:", [(max(0, a - PAD), b + PAD) for a, b in seg], "zoom", x0, y0, w, h)
# alfa de RVM solo -> mp4 (si falta)
rvm_mp4 = os.path.join(D, "detector", "_cache", f"{k}_rvm_alfa.mp4")
if not os.path.exists(rvm_mp4):
    al = rvm_alfa(k)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{PW}x{PH}", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", rvm_mp4], stdin=subprocess.PIPE)
    p.stdin.write(np.ascontiguousarray(al).tobytes()); p.stdin.close(); p.wait()
FONT = "C\\:/Windows/Fonts/arialbd.ttf"


def col(i_f, i_a, rot, color):
    return (f"[{i_a}:v]scale={PW}:{PH}:flags=area,format=gray[a{i_a}];[{i_f}:v]scale={PW}:{PH}:flags=area[f{i_f}];"
            f"[f{i_f}][a{i_a}]alphamerge[k{i_a}];"
            f"color=c=0x00B140:s={PW}x{PH}:r=30[g{i_a}];[g{i_a}][k{i_a}]overlay=shortest=1,"
            f"crop={w}:{h}:{x0}:{y0},scale={ZW}:{ZH}:flags=lanczos,"
            f"drawbox=x=0:y=0:w={ZW}:h=44:color=black@0.85:t=fill,"
            f"drawtext=fontfile='{FONT}':text='{rot}':fontcolor={color}:fontsize=22:x=(w-text_w)/2:y=11,"
            f"drawbox=x=0:y={ZH - 36}:w={ZW}:h=36:color=black@0.85:t=fill,"
            f"drawtext=fontfile='{FONT}':text='cuadro %{{eif\\:n\\:d}}':fontcolor=white:fontsize=22:x=(w-text_w)/2:y={ZH - 29}[c{i_a}]")


fc = (col(0, 1, "ANTES  MatAnyone (viejo)", "white") + ";" + col(2, 3, "AHORA  YOLO + SAM (nuevo)", "yellow") + ";" +
      col(4, 5, "RVM SOLO", "cyan") + f";[c1][c3][c5]hstack=3,select='{sel}',setpts=2*N/(30*TB)[v]")
cmd = ["ffmpeg", "-v", "error", "-y",
       "-i", d + r"\tramo_frente.mp4", "-i", d + r"\tramo_alfa.mp4",
       "-i", d + r"\rapido\tramo_frente.mp4", "-i", d + r"\rapido\tramo_alfa.mp4",
       "-i", d + r"\tramo.mp4", "-i", rvm_mp4,
       "-filter_complex", fc, "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", out]
r = subprocess.run(cmd, capture_output=True, text=True)
print("ok " + out if r.returncode == 0 else r.stderr[-800:])
