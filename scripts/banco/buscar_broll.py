# -*- coding: utf-8 -*-
"""Buscador de b-roll POR FRASE sobre los embeddings SigLIP del índice local (tarea 5 de la cola del banco).

    python scripts/banco/buscar_broll.py "a woman putting a dropper under her tongue"
    python scripts/banco/buscar_broll.py "red blood cells flowing" --carpeta pitido --n 15
    python scripts/banco/buscar_broll.py "an old man covering his ear" --todos      # incluye la cuarentena

⚠ SigLIP base es un modelo en INGLÉS: la frase va en inglés (en español el ranking se degrada).
Puntaje = coseno texto↔cuadro, el MEJOR de los 3 cuadros del clip (t = 15 %, 50 %, 85 %), y se imprime
el cuadro que ganó, para que se sepa en qué parte del clip está lo buscado.
Por default saca lo que `resumen_banco.py` propuso para cuarentena (texto · noche · exterior · quieto sin
tramo · boca que habla · duplicado) y lo lista aparte: una propuesta no es un descarte, pero tampoco se ofrece
primero. Suma la mejor ventana de retención de 2 s cuando existe.
"""
import argparse
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("HF_HUB_OFFLINE", "1")   # el modelo ya está en caché; online dio «client has been closed»
sys.path.insert(0, str(Path(__file__).parent))
import indexar_local as il  # noqa: E402
from resumen_banco import embeddings  # noqa: E402


def buscar(frases, n=10, carpeta=None, todos=False):
    """{frase: [(puntaje, clip relativo al banco, cuadro ganador s, mejor ventana {desde, hasta, score} | None)]} —
    el MISMO ranking que el comando, para varias frases cargando SigLIP una vez (03-10: lo usa
    scripts/crudo/cubrir_huecos.py, el b-roll automático de un crudo)."""
    import numpy as np
    import torch
    from transformers import AutoModel, AutoProcessor
    torch.set_num_threads(2)
    mod, proc = AutoModel.from_pretrained(il.SIGLIP).eval(), AutoProcessor.from_pretrained(il.SIGLIP)
    clips = {il.rel(p) for p in il.clips_del_banco()}
    emb = embeddings(clips)
    if carpeta: emb = {k: v for k, v in emb.items() if k.startswith(carpeta.strip("/"))}
    res_f = il.BANCO / "_RESUMEN_BANCO.json"
    motivos = json.loads(res_f.read_text(encoding="utf-8")).get("motivos", {}) if res_f.exists() else {}
    ret = {k: r["datos"] for k, r in il.hechos("retencion").items() if "datos" in r}
    sig_t = {k: r["datos"]["emb_t"] for k, r in il.hechos("siglip").items() if "datos" in r}
    out = {}
    for fr in frases:
        with torch.no_grad():
            te = mod.get_text_features(**proc(text=[fr], padding="max_length", return_tensors="pt"))
            te = getattr(te, "pooler_output", te)
            te = (te / te.norm(dim=-1, keepdim=True)).numpy()[0]
        filas = []
        for k, e in emb.items():
            if not todos and k in motivos: continue
            s = e @ te; i = int(np.argmax(s))
            filas.append((float(s[i]), k, sig_t.get(k, [None] * 3)[i], (ret.get(k) or {}).get("mejor_ventana")))
        filas.sort(key=lambda f: -f[0])
        out[fr] = filas[:n]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frase")
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--carpeta", help="filtra por prefijo de ruta (p. ej. «pitido» o «pitido/3d»)")
    ap.add_argument("--todos", action="store_true", help="no saca los propuestos para cuarentena")
    a = ap.parse_args()

    import numpy as np
    import torch
    from transformers import AutoModel, AutoProcessor
    torch.set_num_threads(2)
    mod, proc = AutoModel.from_pretrained(il.SIGLIP).eval(), AutoProcessor.from_pretrained(il.SIGLIP)
    with torch.no_grad():
        te = mod.get_text_features(**proc(text=[a.frase], padding="max_length", return_tensors="pt"))
        te = getattr(te, "pooler_output", te)
        te = (te / te.norm(dim=-1, keepdim=True)).numpy()[0]

    clips = {il.rel(p) for p in il.clips_del_banco()}
    emb = embeddings(clips)
    if a.carpeta:
        emb = {k: v for k, v in emb.items() if k.startswith(a.carpeta.strip("/"))}
    res_f = il.BANCO / "_RESUMEN_BANCO.json"
    motivos = json.loads(res_f.read_text(encoding="utf-8")).get("motivos", {}) if res_f.exists() else {}
    ret = {k: r["datos"] for k, r in il.hechos("retencion").items() if "datos" in r}
    sig_t = {k: r["datos"]["emb_t"] for k, r in il.hechos("siglip").items() if "datos" in r}

    filas = []
    for k, e in emb.items():
        s = e @ te
        i = int(np.argmax(s))
        filas.append((float(s[i]), k, sig_t.get(k, [None] * 3)[i]))
    filas.sort(reverse=True)
    print(f"«{a.frase}» — {len(emb)} clips con embedding" + (f" en {a.carpeta}" if a.carpeta else ""))
    arriba = [f for f in filas if a.todos or f[1] not in motivos][:a.n]
    for s, k, t in arriba:
        mv = (ret.get(k) or {}).get("mejor_ventana")
        v = f" · ventana {mv['desde']}–{mv['hasta']} s (ret {mv['score']:.2f})" if mv else ""
        print(f"  {s:.3f}  {k}  [cuadro {t} s]{v}")
    if not a.todos:
        fuera = [f for f in filas[:a.n * 2] if f[1] in motivos]
        if fuera:
            print("  — propuestos para cuarentena que también matchean:")
            for s, k, t in fuera:
                print(f"  {s:.3f}  {k}  ({', '.join(motivos[k])})")


if __name__ == "__main__":
    main()
