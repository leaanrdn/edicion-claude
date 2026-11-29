# -*- coding: utf-8 -*-
"""vigilar_bajadas.py — vigila lo que se baja de Flow y TERMINA (para que avise) cuando una pieza queda completa.

12-11: UNA herramienta para todas las tandas. Hasta H29 era una copia por tanda en el scratchpad
(`vigilar_bajadas_h73.py`, `_h29.py`, guardadas en `scripts/flow/_viejos/`) con la tabla de bloques y b-roll escrita
A MANO; en H73 la tabla se olvidó ad4 B4 y la pieza se habría dado por completa sin él. Ahora lo que hace falta sale
del DOC con el mismo parser que pega los prompts (`asistido_flow.unidades`): cada `bK` es un a-roll, cada `B<K>-video`
un b-roll. Es lo que dispara «editar a medida que baja» (cada pieza va a edición apenas se completa).

    python -P scripts/flow/vigilar_bajadas.py <T> --doc <md> [--x1 ad1,ad4] [--estado]
        --doc    el doc de producción (el mismo de `asistido_flow.py --doc`); se puede repetir
        --x1     piezas cuyo a-roll se genera ×1 (pizarra faceless = Omni 10 s ×1): basta `ad<N>-b<K>-1.mp4`
        --estado imprime cuánto hay de cada pieza y sale

Completa = cada bloque a-roll con sus mp4 (`ad<N>-b<K>-1/-2`) + todos sus b-roll (`ad<N>-B<K>.mp4`), en cualquier
`<T>/_flow/bajadas-*/` (el mismo glob de `desempacar_aroll.py`). Las piezas ya avisadas quedan en
`<T>/_flow/_avisadas.txt` y no se vuelven a avisar. Test: `scripts/verificar/test_vigilar_bajadas.py`.
"""
import argparse
import re
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import asistido_flow as A  # noqa: E402
from cupos_flow import COPIAS_10_11, carpeta_flow, copias, nombres_copias  # noqa: E402


def esperado(T, docs, x1=(), lite=None):
    """{N: {"aroll": {K: mp4 por bloque}, "broll": [K, …]}} de cada pieza `## <T> · c<N>` de los docs."""
    out = {}
    for d in docs:
        txt = Path(d).read_text(encoding="utf-8", errors="replace")
        for n in sorted({int(m) for m in re.findall(rf"^## {re.escape(T)} · c(\d+)\b", txt, re.M)}):
            if n in out:
                continue
            u = A.unidades(A.seccion(Path(d), T, n))
            mult = copias("aroll", cobra=f"ad{n}" in x1, lite=lite)   # 29-11: cupos_flow.copias (UNA definición con cola.cola_desde_doc)
            out[n] = {"aroll": {int(e[1:]): mult for c, e, _ in u if c == "aroll"},
                      "broll": list(dict.fromkeys(int(e[1:-6]) for c, e, _ in u if c == "broll" and e.endswith("-video"))),
                      "broll_copias": copias("broll", lite=lite),   # la 1.ª = ad<N>-B<K>.mp4 (principal), la j.ª ad<N>-B<K>-j.mp4
                      # 13-11 (H76): b-roll IMAGEN fija = una imagen bajada `ad<N>-B<K>.jpg` (cola.cola_desde_doc)
                      "fija": list(dict.fromkeys(int(e[1:-5]) for c, e, _ in u if c == "broll" and e.endswith("-fija")))}
    return out


IMG_EXT = (".jpg", ".png", ".webp")


def bajado(fl, sub, nombre):
    return any(fl.glob(f"bajadas-*/{sub}/{nombre}"))


def faltan(fl, n, pieza):
    f = [f"b{k}-{j}" for k, m in pieza["aroll"].items() for j in range(1, m + 1)
         if not bajado(fl, "aroll", f"ad{n}-b{k}-{j}.mp4")]
    # «{-j}» = el destino de cola.cola_desde_doc; los nombres salen de cupos_flow.nombres_copias (UNA definición, = CF.nombresCopias)
    f += [nom[len(f"ad{n}-"):-4] for k in sorted(pieza["broll"])
          for nom in nombres_copias(f"ad{n}-B{k}{{-j}}.mp4", pieza.get("broll_copias", 1)) if not bajado(fl, "broll", nom)]
    # la fija llega con la extensión que baje Flow (registrar_bajadas respeta la real: .jpg, a veces .png)
    f += [f"B{k}" for k in pieza.get("fija", []) if not any(bajado(fl, "broll", f"ad{n}-B{k}{x}") for x in IMG_EXT)]
    return f


def estado(fl, esp):
    for n, p in esp.items():
        f = faltan(fl, n, p)
        tot = sum(p["aroll"].values()) + len(p["broll"]) * p.get("broll_copias", 1) + len(p.get("fija", []))
        print(f"ad{n}: {tot - len(f)}/{tot}" + (f" · faltan {', '.join(f)}" if f else " · COMPLETA"))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("T")
    ap.add_argument("--doc", action="append", required=True)
    ap.add_argument("--x1", default="")
    ap.add_argument("--estado", action="store_true")
    ap.add_argument("--copias-10-11", action="store_true", help="tanda generada antes del 29-11: a-roll ×2 · b-roll ×1")
    a = ap.parse_args(argv)
    T = a.T.upper().removesuffix("-LEAN")
    fl = carpeta_flow(T)
    esp = esperado(T, a.doc, {x.strip() for x in a.x1.split(",") if x.strip()},
                   lite=COPIAS_10_11 if a.copias_10_11 else None)
    if not esp:
        sys.exit(f"✗ ninguna sección «## {T} · c<N>» en {', '.join(a.doc)}")
    if a.estado:
        estado(fl, esp)
        return 0
    av = fl / "_avisadas.txt"
    while True:
        avisadas = set(av.read_text(encoding="utf-8").split()) if av.exists() else set()
        nuevas = [f"ad{n}" for n, p in esp.items() if f"ad{n}" not in avisadas and not faltan(fl, n, p)]
        if nuevas:
            av.write_text(" ".join(sorted(avisadas | set(nuevas))), encoding="utf-8")
            print("COMPLETA:", " ".join(nuevas))
            estado(fl, esp)
            return 0
        if len(avisadas) >= len(esp):
            print("todas avisadas")
            return 0
        time.sleep(20)


if __name__ == "__main__":
    sys.exit(main())
