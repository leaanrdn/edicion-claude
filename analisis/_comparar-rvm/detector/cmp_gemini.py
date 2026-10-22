"""Compara, en los cuadros con caja de Gemini (H4D, H4N, SUSC y los 'sin producto'), al detector de hoy (denso) y a cada variante YOLO.
uso: python cmp_gemini.py [thr=0.25] [variantes,coma]"""
import sys, os, json, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *

THR = float(sys.argv[1]) if len(sys.argv) > 1 else 0.25
VARS = sys.argv[2].split(",") if len(sys.argv) > 2 else ["yolov8n_full640", "yolov8n_crop640", "yolov8s_crop640", "yolov8s_full1280", "yolov8m_crop960", "yolov8s-worldv2_crop640"]
OK = {39, 41, 67, 75}


def gem():
    G = {}  # (clip, cuadro) -> caja px o None
    for k, v in json.load(open(CR + r"\_verdad\gemini_boxes_a.json")).items():
        n = int(k[1:4])
        G[("H4D", n)] = tuple(int(q * s / 1000) for q, s in zip(v["box_2d"], (PH, PW, PH, PW))) if v.get("visible") and v.get("box_2d") else None
    for f in ("gemini_extra.json", "gemini_extra2.json"):
        p = os.path.join(CACHE, f)
        if os.path.exists(p):
            for k, v in json.load(open(p)).items():
                c, n = k.split("_")
                G[(c, int(n))] = tuple(int(q * s / 1000) for q, s in zip(v["box_2d"], (PH, PW, PH, PW))) if v.get("visible") and v.get("box_2d") else None
    return G


def iou(a, b):  # a,b = (y0,x0,y1,x1)
    y0, x0, y1, x1 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    i = max(0, y1 - y0) * max(0, x1 - x0)
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0.0


if __name__ == "__main__":
    G = gem()
    hoy = json.load(open(os.path.join(CACHE, "hoy.json")))
    claves = sorted(G)
    print("cuadros con caja Gemini:", {c: [n for (cc, n) in claves if cc == c and G[(cc, n)]] for c in sorted({c for c, _ in claves})})
    print("sin frasco (Gemini):", {c: [n for (cc, n) in claves if cc == c and not G[(cc, n)]] for c in sorted({c for c, _ in claves})})
    print(f"\n{'':26s} " + " ".join(f"{c}:{n}" for c, n in claves))
    fila = ["hoy-denso (isnet)".ljust(26)]
    for c, n in claves:
        fila.append(("X" if hoy[c]["hay"][n] else ".").center(len(f"{c}:{n}")))
    print(" ".join(fila))
    for v in VARS:
        p = os.path.join(CACHE, f"yolo_{v}.pkl")
        if not os.path.exists(p):
            continue
        R = pickle.load(open(p, "rb"))
        fila, ious = [v.ljust(26)], []
        for c, n in claves:
            best, bi = 0.0, 0.0
            for cl, s, x0, y0, x1, y1 in R[c]["det"][n]:
                if cl in OK and s >= THR:
                    ii = iou(G[(c, n)] or (0, 0, 0, 0), (y0, x0, y1, x1))
                    best = max(best, s)
                    bi = max(bi, ii)
            g = G[(c, n)]
            sym = ("X" if best else ".")
            if g and best:
                ious.append(bi)
                sym = f"{int(100 * bi):d}"
            fila.append(sym.center(len(f"{c}:{n}")))
        print(" ".join(fila), f"| IoU medio con Gemini en aciertos: {100 * np.mean(ious):.0f} % ({len(ious)} cuadros)" if ious else "")
