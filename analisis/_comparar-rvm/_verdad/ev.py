"""Verdad independiente del frasco H4-D: caja de Gemini (flash) por cuadro  ∩  «no es fondo» (placa). Evalua alfas."""
import sys, json, os, pickle, subprocess, numpy as np, glob
sys.path.insert(0, r"C:\Users\user\Downloads\EdicionClaude\scripts\componer")
import matte_matanyone as mm
S = os.path.dirname(os.path.abspath(__file__))
R = r"C:\Users\user\Downloads\EdicionClaude\analisis\_comparar-rvm\capas-H4-D"
PW, PH = 720, 1280


def leer_cuadros(mp4, idx, gray):
    out = {}
    for n in idx:
        b = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"select=eq(n\\,{n}),scale={PW}:{PH}:flags=area", "-vsync", "0",
                            "-vframes", "1", "-f", "rawvideo", "-pix_fmt", "gray" if gray else "rgb24", "-"], capture_output=True).stdout
        k = 1 if gray else 3
        if len(b) == PW * PH * k:
            out[n] = np.frombuffer(b, np.uint8).reshape(PH, PW) if gray else np.frombuffer(b, np.uint8).reshape(PH, PW, 3)
    return out


def verdad():
    cajas = {}
    for f in glob.glob(S + r"\gemini_boxes_*.json") + [S + r"\gemini_boxes_a.json"]:
        if os.path.exists(f):
            for k, v in json.load(open(f)).items():
                cajas[int(k[1:4])] = v
    fondo, _ = pickle.load(open(S + r"\det_h4d.pkl", "rb"))
    placa, ok, _ = fondo
    from scipy import ndimage
    fr = leer_cuadros(R + r"\tramo.mp4", sorted(cajas), False)
    V = {}
    for n, c in cajas.items():
        if n not in fr:
            continue
        if not c.get("visible") or not c.get("box_2d"):
            V[n] = None
            continue
        y0, x0, y1, x1 = c["box_2d"]
        y0, y1, x0, x1 = int(y0 * PH / 1000), int(y1 * PH / 1000), int(x0 * PW / 1000), int(x1 * PW / 1000)
        caja = np.zeros((PH, PW), bool); caja[y0:y1, x0:x1] = True
        suave = ndimage.uniform_filter(fr[n].astype(np.float32), size=(5, 5, 1))
        igual = np.abs(suave - placa).max(axis=2) < mm.UMBRAL_PLACA
        fg = caja & ~(ok & igual)
        fg = ndimage.binary_opening(fg, iterations=2)
        V[n] = (caja, fg)
    return V


def evaluar(nombre, alfa_de, V):
    """alfa_de(n) -> bool (PH,PW) o None. Imprime frasco por cuadro y resumen."""
    fil = []
    for n in sorted(V):
        if V[n] is None:
            continue
        a = alfa_de(n)
        if a is None:
            continue
        caja, fg = V[n]
        fil.append((n, float((a & fg).sum() / max(fg.sum(), 1)), float((a & caja).sum() / caja.sum())))
    fr = [f[1] for f in fil]
    print(f"{nombre:28s} frasco medio {100 * np.mean(fr):5.1f} % · peor {100 * min(fr):5.1f} % (cuadro {min(fil, key=lambda f: f[1])[0]}) · <90 %: {sum(1 for x in fr if x < .9)}/{len(fr)}")
    return fil


def vacios(V, alfa_de):
    """cuadros donde Gemini dice que NO hay frasco: % de alfa de más en la zona del frasco (no se usa para el frasco)."""
    pass


def alfa_mp4(mp4):
    idx = sorted(n for n in V_.keys() if V_[n] is not None)
    g = leer_cuadros(mp4, idx, True)
    return lambda n: (g[n] > 127) if n in g else None


V_ = verdad()
if __name__ == "__main__":
    print("cuadros con frasco visible (Gemini):", sorted(n for n in V_ if V_[n] is not None), "· sin frasco:", sorted(n for n in V_ if V_[n] is None))
    print("fg medio % de la caja:", round(100 * np.mean([V_[n][1].sum() / V_[n][0].sum() for n in V_ if V_[n] is not None]), 1))
    for nom, f in (("VIEJO (MatAnyone)", R + r"\tramo_alfa.mp4"), ("RAPIDO previo (SAM2 sin atras)", R + r"\rapido\tramo_alfa.mp4"),
                   ("RVM solo", R + r"\tramo_rvm_alfa.mp4")):
        evaluar(nom, alfa_mp4(f), V_)
