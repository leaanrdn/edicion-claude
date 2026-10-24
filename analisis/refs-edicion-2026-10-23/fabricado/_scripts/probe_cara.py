import sys
sys.path.insert(0, "C:/Users/user/Downloads/EdicionClaude/analisis/refs-edicion-2026-10-23/fabricado/_scripts")
from placas_lib import *
D = "C:/Users/user/Downloads/"
segs = {"C": (D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/02.mp4", 20.3, 27.0),
        "B": (D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/04.mp4", 0.0, 8.0),
        "E": (D + "FOUNDER/FOUNDER-H46-TRES-RAZONES/ad2/01.mp4", 3.8, 6.88),
        "B2": (D + "FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1/04.mp4", 9.6, 13.2)}
for k, (s, a, b) in segs.items():
    fr = leer_tramo(s, a, b)
    c = np.array(tracking_cara(fr))
    print(k, len(fr), "min", c.min(0).astype(int), "max", c.max(0).astype(int), "medio", np.median(c, 0).astype(int))
