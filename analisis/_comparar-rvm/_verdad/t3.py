"""sesion 5: frasco H4-D (verdad Gemini) del recorte REAL de hoy (rapido/tramo_alfa.mp4 del default YOLO+SAM)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ev
from ev import V_, R, evaluar

for nom, f in (("VIEJO MatAnyone", R + r"\tramo_alfa.mp4"), ("DEFAULT YOLO+SAM sesion5", R + r"\rapido\tramo_alfa.mp4")):
    fil = evaluar(nom, ev.alfa_mp4(f), V_)
    print("   por cuadro:", [(a, round(100 * b)) for a, b, c in fil])
