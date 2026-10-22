"""Comun a los prototipos de detector del PRIMER tramo con producto (09-10, sesion 4). Sólo lectura de scripts/componer."""
import sys, os, pickle, subprocess, time, json
import numpy as np
RAIZ = r"C:\Users\user\Downloads\EdicionClaude"
D = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(D, "_cache")
os.makedirs(CACHE, exist_ok=True)
sys.path.insert(0, RAIZ + r"\scripts\componer")
import torch
import matte_matanyone as mm  # noqa
CR = RAIZ + r"\analisis\_comparar-rvm"
PW, PH = 720, 1280
CLIPS = {  # nombre: (video, tiene producto)
    "H4D": (CR + r"\capas-H4-D\tramo.mp4", True),
    "H4N": (CR + r"\capas-H4-N\tramo.mp4", True),
    "F4": (CR + r"\capas-F4\tramo.mp4", False),
    "LEJO": (CR + r"\LEJO-F4\tramo.mp4", False),
    "SUSC": (CR + r"\SUSC-F3\tramo.mp4", False),
    "GOTAS": (CR + r"\capas-GOTAS-F1\tramo.mp4", False),
}


def frames(video, n=None):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={PW}:{PH}:flags=area", "-vsync", "0",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    a = np.frombuffer(b, np.uint8)
    k = len(a) // (PW * PH * 3)
    return a[:k * PW * PH * 3].reshape(k, PH, PW, 3)


def rvm_alfa(nombre):
    p = os.path.join(CACHE, nombre + "_rvm.npy")
    if os.path.exists(p):
        return np.load(p)
    fr = frames(CLIPS[nombre][0])
    m = mm.modelo_rvm("cuda")
    out, rec = np.zeros((len(fr), PH, PW), np.uint8), [None] * 4
    with torch.no_grad():
        for n, f in enumerate(fr):
            x = torch.from_numpy(f.copy()).cuda().permute(2, 0, 1)[None].float() / 255
            for _ in range(10 if n == 0 else 1):
                _, pha, *rec = m(x, *rec, downsample_ratio=0.4)
            out[n] = (pha[0, 0].clamp(0, 1) * 255).round().byte().cpu().numpy()
    np.save(p, out)
    return out


def fondo(nombre):
    p = os.path.join(CACHE, nombre + "_fondo.pkl")
    if os.path.exists(p):
        return pickle.load(open(p, "rb"))
    if nombre == "H4D":
        fo = pickle.load(open(CR + r"\_verdad\det_h4d.pkl", "rb"))[0]
    else:
        _, fo, _, _ = mm.analizar(CLIPS[nombre][0], 0, PW, PH, False)
    pickle.dump(fo, open(p, "wb"))
    return fo


def sync():
    torch.cuda.synchronize()


def detector_hoy(f, h, fo):
    """EXACTAMENTE lo de pasada_rvm: candidatos(isnet+pose) + acepta + OBJ_NUEVO_PCT. Devuelve (hay, pct_max, objs)."""
    from scipy import ndimage
    _, objs = mm.candidatos(f, False, h)
    sv = ndimage.uniform_filter(f.astype(np.float32), size=(5, 5, 1)) if fo is not None else None
    pct = [o["pct"] for o in objs if mm.acepta(o, fo, sv)[0] and o["pct"] >= mm.OBJ_NUEVO_PCT]
    return (len(pct) > 0), (max(pct) if pct else 0.0), objs
