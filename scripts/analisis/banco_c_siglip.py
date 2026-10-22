# -*- coding: utf-8 -*-
"""BANCO C.1 - tipo_imagen y bn por plano con SigLIP (cero disparos) + sonda lineal con validación cruzada por referencia.

    HF_HUB_OFFLINE=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_c_siglip.py [--n 3] [--pad]

Por cada plano de la verdad (frontera oráculo, como el banco B) toma `n` cuadros dentro del plano, saca el embedding de imagen de
google/siglip-base-patch16-224 (GPU, dentro de `with gpu`) y lo promedia. Candidatos:
  zs     = cero disparos: coseno contra textos de cada clase (varios textos por clase, el máximo)
  sonda  = regresión logística sobre el embedding, entrenada con las OTRAS referencias (leave-one-reference-out)
Mapa de clases: `banco_c_comun.A_VISUAL` (persona_muda y habla_a_camara salen de `quien`, no del cuadro). `bn`: dos textos.
Salida: _banco/C/siglip_tipo.json (por plano) y _banco/C/cache/emb_siglip_<n>[_pad].npz (reutilizable).
"""
import sys
import time

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_c_comun import (CACHE, CLASES_V, REFS, Reloj, cuadro, cuadros_plano, gpu, guardar, planos_verdad,  # noqa: E402
                           recorte, region_de, visual_de)

MODELO = "google/siglip-base-patch16-224"

TEXTOS = {
    "3d": ["a 3D render of the human body, ear and brain anatomy illustration, medical 3D animation",
           "a 3D rendered character, pixar style, smooth glossy plastic surfaces",
           "a 3D computer graphics render with glowing particles and translucent organs"],
    "2d": ["a flat 2D cartoon illustration, hand drawn animation",
           "a 2D animated drawing with outlines and flat colors"],
    "selfie": ["a selfie taken with a smartphone, a person looking straight at the camera, close face",
               "a mirror selfie of a person holding a phone in a gym",
               "a person filming themselves with a phone"],
    "pov": ["a first person point of view photo of a hand holding a small object over a table",
            "a close-up of hands holding a package or a phone screen"],
    "producto": ["a product close-up of a box or packet rotating on a gradient background",
                 "a packshot of a product package on a plain pastel background"],
    "placa": ["a graphic design advertisement end card with a headline, a button and a bulleted list over a background",
              "a flat graphic poster with text, a product and a call to action button"],
    "persona": ["a photograph of a person doing something, candid shot filmed by someone else",
                "a doctor in a white coat sitting and talking to the camera in an office",
                "a man or a woman at home, a realistic stock footage photograph"],
    "otro": ["an abstract painting or a collage, a surreal illustration mixing a photo and 3D",
             "a strange fantasy illustration"],
}
BN = {"bn": ["a black and white photograph, monochrome grayscale image", "a grayscale film still with no colors"],
      "color": ["a colorful photograph", "a full color image"]}


def cargar():
    import torch
    from transformers import AutoModel, AutoProcessor
    m = AutoModel.from_pretrained(MODELO, dtype=torch.float16).cuda().eval()
    p = AutoProcessor.from_pretrained(MODELO)
    return torch, m, p


def a_cuadrado(img):
    from PIL import Image
    w, h = img.size
    s = max(w, h)
    lienzo = Image.new("RGB", (s, s), (127, 127, 127))
    lienzo.paste(img, ((s - w) // 2, (s - h) // 2))
    return lienzo


def emb_imagenes(torch, m, p, rutas, pad):
    from PIL import Image
    ims = [Image.open(r).convert("RGB") for r in rutas]
    if pad:
        ims = [a_cuadrado(i) for i in ims]
    x = p(images=ims, return_tensors="pt")["pixel_values"].cuda().half()
    with torch.no_grad():
        e = m.get_image_features(pixel_values=x)
    e = e.pooler_output if hasattr(e, "pooler_output") else e
    e = e / e.norm(dim=-1, keepdim=True)
    return e.float().cpu().numpy()


def emb_textos(torch, m, p, textos):
    t = p(text=textos, padding="max_length", max_length=64, return_tensors="pt").to("cuda")
    with torch.no_grad():
        e = m.get_text_features(input_ids=t["input_ids"])
    e = e.pooler_output if hasattr(e, "pooler_output") else e
    e = e / e.norm(dim=-1, keepdim=True)
    return e.float().cpu().numpy()


def main(argv):
    n = int(argv[argv.index("--n") + 1]) if "--n" in argv else 3
    pad = "--pad" in argv
    region = "--region" in argv      # clasifica el recorte del b-roll (banco_c_region.py), no el cuadro entero
    etiqueta = f"{n}{'_pad' if pad else ''}{'_r' if region else ''}"
    filas, reloj = [], {}
    with gpu("banco_c siglip tipo_imagen"):
        torch, m, p = cargar()
        t0 = time.perf_counter()
        # textos
        claves, tx = [], []
        for c in CLASES_V:
            for s in TEXTOS[c]:
                claves.append(c)
                tx.append(s)
        T = emb_textos(torch, m, p, tx)
        for k in ("bn", "color"):
            for s in BN[k]:
                claves.append("BN_" + k)
                tx.append(s)
        T = emb_textos(torch, m, p, tx)
        reloj["textos_s"] = time.perf_counter() - t0
        t_img = 0.0
        for ref in REFS:
            for pl in planos_verdad(ref):
                ts = cuadros_plano(ref, pl, n)
                rutas = [cuadro(ref, t) for t in ts]
                if region:
                    caja = region_de(ref, pl["t0"])
                    if caja:
                        rutas = [str(recorte(r, caja)) for r in rutas]
                t1 = time.perf_counter()
                e = emb_imagenes(torch, m, p, rutas, pad)
                t_img += time.perf_counter() - t1
                filas.append({"ref": ref, "t0": pl["t0"], "t1": pl["t1"], "tipo": pl.get("tipo_imagen"), "bn": pl.get("bn"),
                              "quien": pl.get("quien"), "emb": e})
        reloj["imagenes_s"] = t_img
        reloj["n_planos"] = len(filas)
        del m
        torch.cuda.empty_cache()
    E = np.stack([f["emb"].mean(0) for f in filas])
    E /= np.linalg.norm(E, axis=1, keepdims=True)
    Ef = np.stack([f["emb"] for f in filas])        # (planos, n, d)
    CACHE.mkdir(parents=True, exist_ok=True)
    np.savez(CACHE / f"emb_siglip_{etiqueta}.npz", E=E, Ef=Ef, T=T, claves=np.array(claves),
             ref=np.array([f["ref"] for f in filas]), t0=np.array([f["t0"] for f in filas]))
    # --- cero disparos
    clases = CLASES_V
    sim = E @ T.T
    cl = np.array(claves)
    zs = []
    for i in range(len(filas)):
        pun = {c: float(sim[i][cl == c].max()) for c in clases}
        zs.append(max(pun, key=pun.get))
    bn_zs = [(float(sim[i][cl == "BN_bn"].max()) - float(sim[i][cl == "BN_color"].max())) for i in range(len(filas))]
    # --- sonda lineal LOO por referencia
    from sklearn.linear_model import LogisticRegression
    y = np.array([visual_de(f["tipo"]) for f in filas])
    refs = np.array([f["ref"] for f in filas])
    sonda = np.empty(len(filas), dtype=object)
    for r in REFS:
        te = refs == r
        tr = ~te
        if len(set(y[tr])) < 2:
            continue
        clf = LogisticRegression(C=10.0, max_iter=2000, class_weight="balanced").fit(E[tr], y[tr])
        sonda[te] = clf.predict(E[te])
    res = {"etiqueta": etiqueta, "reloj": reloj, "planos": []}
    for i, f in enumerate(filas):
        res["planos"].append({"ref": f["ref"], "t0": f["t0"], "t1": f["t1"], "tipo_verdad": f["tipo"], "visual_verdad": y[i],
                              "zs": zs[i], "sonda": sonda[i], "bn_verdad": f["bn"], "bn_dif": round(bn_zs[i], 4)})
    ok_zs = sum(1 for r in res["planos"] if r["zs"] == r["visual_verdad"])
    ok_sd = sum(1 for r in res["planos"] if r["sonda"] == r["visual_verdad"])
    print(f"[{etiqueta}] planos={len(filas)} zs {ok_zs}/{len(filas)}  sonda LOO {ok_sd}/{len(filas)}  imagenes {t_img:.1f}s")
    guardar(f"siglip_tipo_{etiqueta}.json", res)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
