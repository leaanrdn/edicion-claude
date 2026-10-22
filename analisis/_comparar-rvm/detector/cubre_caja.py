"""sesion 5: en los cuadros donde YOLO ve el frasco, % de la CAJA cubierto por la alfa: RVM solo | MatAnyone viejo | default nuevo.
(la caja incluye dedos: sirve para COMPARAR, no es verdad absoluta)  uso: python cubre_caja.py H4N SUSC"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
from yolo_tramo import aciertos
R = pickle.load(open(os.path.join(CACHE, "yolo_yolov8s_crop640.pkl"), "rb"))
DIR = {"H4N": "capas-H4-N", "SUSC": "SUSC-F3", "H4D": "capas-H4-D"}


def leer(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"scale={PW}:{PH}:flags=area", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                       capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, PH, PW)


for k in sys.argv[1:]:
    d = CR + "\\" + DIR[k]
    rv = rvm_alfa(k)
    A = {"RVM": rv, "viejo": leer(d + r"\tramo_alfa.mp4"), "nuevo": leer(d + r"\rapido\tramo_alfa.mp4")}
    ac = aciertos(R, k, rv, 0.25, 3)
    out = {}
    for nom, al in A.items():
        v = []
        for n, s, (x0, y0, x1, y1) in ac:
            x0, y0, x1, y1 = [int(round(q)) for q in (x0, y0, x1, y1)]
            v.append((al[n][y0:y1, x0:x1] > 127).mean())
        out[nom] = v
    print(k, len(ac), "cuadros: medio/peor % de la caja cubierto:",
          {n: (round(100 * float(np.mean(v)), 1), round(100 * float(np.min(v)), 1)) for n, v in out.items()})
