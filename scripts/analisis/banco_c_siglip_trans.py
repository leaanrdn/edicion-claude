# -*- coding: utf-8 -*-
"""BANCO C.4 - SigLIP para la SEGUNDA LECTURA: disolvencia por mezcla de embeddings y overlays por recorte.

    HF_HUB_OFFLINE=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_c_siglip_trans.py [--cortes]

DISOLVENCIA: de cada evento de `candidatos.json` se embeben los 8 cuadros sueltos de su ventana. A = primer cuadro, B = último,
f_k los intermedios. En un corte seco cada f_k se parece a A o a B (no a los dos); en una disolvencia los cuadros mezclados se
parecen a A Y a B. Puntaje = max_k min(cos(f_k,A), cos(f_k,B)) - cos(A,B), y sólo cuenta si A y B son planos DISTINTOS
(cos(A,B) < U_DISTINTO). Se reportan los puntajes por evento para elegir un umbral único (el mismo para todo video).
OVERLAYS: recorte de la caja (con margen) + cuadro entero; cero disparos entre tres textos (edición / parte de la imagen / subtítulo).
Salida: _banco/C/siglip_trans.json
"""
import json
import sys

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_c_comun import REFS, SALIDA, gpu, guardar  # noqa: E402
from banco_c_siglip import cargar, emb_imagenes, emb_textos  # noqa: E402

OV_TEXTOS = {
    "edicion": ["a video frame with a bold caption or title text added on top by the video editor",
                "a sticker, a speech bubble or a text label overlaid on a video"],
    "imagen": ["text printed on a product box or a bottle label",
               "a poster, a book page or a chart with its own labels and text"],
    "subtitulo": ["subtitles at the bottom of a video frame, short sentence of spoken words"],
}


def main(argv):
    fuente = "candidatos_cortes.json" if "--cortes" in argv else "candidatos.json"
    cand = json.loads((SALIDA / fuente).read_text(encoding="utf8"))
    from PIL import Image
    out = {"eventos": [], "overlays": []}
    with gpu("banco_c siglip trans/overlays"):
        torch, m, p = cargar()
        for ref in REFS:
            for i, e in enumerate(cand[ref]["eventos"]):
                E = emb_imagenes(torch, m, p, e["cuadros"], True)
                A, B = E[0], E[-1]
                sab = float(A @ B)
                mid = E[1:-1]
                sc = float(np.max(np.minimum(mid @ A, mid @ B)))
                out["eventos"].append({"ref": ref, "i": i, "t": e["t"], "origen": e["origen"], "verdad": e["verdad"],
                                       "tipo_detector": e.get("tipo_detector"), "cos_AB": round(sab, 4),
                                       "mezcla": round(sc, 4), "puntaje": round(sc - sab, 4)})
            if cand[ref]["grupos"]:
                T = emb_textos(torch, m, p, [s for k in OV_TEXTOS for s in OV_TEXTOS[k]])
                claves = [k for k in OV_TEXTOS for _ in OV_TEXTOS[k]]
                for i, g in enumerate(cand[ref]["grupos"]):
                    im = Image.open(g["cuadro"]).convert("RGB")
                    w, h = im.size
                    x0, y0, x1, y1 = g["caja"]
                    mx, my = 0.06 * w, 0.03 * h
                    rec = im.crop((int(max(x0 * w - mx, 0)), int(max(y0 * h - my, 0)), int(min(x1 * w + mx, w)),
                                   int(min(y1 * h + my, h))))
                    # emb_imagenes toma rutas: se guarda el recorte
                    ruta = SALIDA / "cache" / f"rec_{ref}_{i}.jpg"
                    rec.save(ruta, quality=92)
                    ei = emb_imagenes(torch, m, p, [str(ruta)], False)[0]
                    sim = T @ ei
                    pun = {k: float(max(s for kk, s in zip(claves, sim) if kk == k)) for k in OV_TEXTOS}
                    out["overlays"].append({"ref": ref, "i": i, "texto": g["texto"], "verdad": g["verdad"],
                                            "zs": max(pun, key=pun.get), "pun": {k: round(v, 3) for k, v in pun.items()}})
        del m
        torch.cuda.empty_cache()
    guardar("siglip_trans.json" if fuente == "candidatos.json" else "siglip_trans_cortes.json", out)
    pos = sorted(x["puntaje"] for x in out["eventos"] if x["verdad"] == "disolvencia")
    neg = sorted((x["puntaje"], x["ref"], x["t"], x["origen"]) for x in out["eventos"] if x["verdad"] == "ninguna")
    print("puntaje disolvencias verdad:", pos)
    print("peores negativos:", neg[-6:])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
