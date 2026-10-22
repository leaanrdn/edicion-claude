"""10-10: cuadros donde el frasco SALE DEL TORSO (caja YOLO ∖ silueta RVM sin capa de objeto) y cobertura de la alfa SOLO ahi.
uso: python fuera_torso.py H4N SUSC H4D [umbral=0.25]
area_fuera = caja de YOLO fuera de la alfa de RVM solo; 'frasco afuera' = area_fuera >= umbral de la caja.
cobertura = % de area_fuera tapado por la alfa (viejo MatAnyone / nuevo YOLO+SAM). RVM solo vale 0 por definicion (la caja
incluye dedos y algo de fondo: sirve para COMPARAR). Devuelve tambien la lista de cuadros para la muestra (importable)."""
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


def medir(k, umbral=0.25):
    d = CR + "\\" + DIR[k]
    rv = rvm_alfa(k)
    A = {"viejo": leer(d + r"\tramo_alfa.mp4"), "nuevo": leer(d + r"\rapido\tramo_alfa.mp4")}
    filas = []
    for n, s, caja in aciertos(R, k, rv, 0.25, 3):
        x0, y0, x1, y1 = [int(round(q)) for q in caja]
        fuera = ~(rv[n][y0:y1, x0:x1] > 127)
        frac = fuera.mean()
        if frac < umbral or fuera.sum() < 800:
            continue
        fila = {"n": n, "caja": [x0, y0, x1, y1], "fuera_px": int(fuera.sum()), "frac": round(float(frac), 2)}
        for nom, al in A.items():
            fila[nom] = float(((al[n][y0:y1, x0:x1] > 127) & fuera).sum() / fuera.sum())
        filas.append(fila)
    return filas


def resumen(k, filas):
    out = {"cuadros_con_frasco_afuera": len(filas), "cuadros": [f["n"] for f in filas]}
    for nom in ("viejo", "nuevo"):
        v = [f[nom] for f in filas]
        if v:
            out[nom] = (round(100 * float(np.mean(v)), 1), round(100 * float(np.min(v)), 1), sum(1 for x in v if x < 0.9))
    return out


if __name__ == "__main__":
    um = float(sys.argv[-1]) if sys.argv[-1].replace(".", "").isdigit() and "." in sys.argv[-1] else 0.25
    for k in [a for a in sys.argv[1:] if a in DIR]:
        print(k, resumen(k, medir(k, um)))
