"""remap_tiempos.py — lleva los tiempos de TODAS las capas de una pieza FOUNDER al timeline nuevo tras sacar cuadros de la voz.

Complementa `matte_remap.py` (que imprime los rangos viejo→nuevo) y `quitar_tramo.py` (que se niega si un SPLIT cruza el
tramo). Mapa en CUADROS (30 fps): `i0-i1:j0,...` = cuadros viejos i0..i1 pasan a j0.. del nuevo; lo que cae en un hueco colapsa.

    python scripts/componer/remap_tiempos.py <edit/> "0-136:0,143-423:137,432-1077:418,1079-1379:1064" [--aplicar]

Sin --aplicar sólo imprime el antes→después. Con --aplicar reescribe (backup *.pre_remap.json al lado, una vez):
  split.json (split + planos t0/t1) · split_modos.json · compose.json (inserts/pips/carteles; `src_t0` de un PIP sobre
  video_concat re-sincroniza a t0; el de un insert de banco NO se toca) · zooms.json · _broll_extra.json (tramos) ·
  job.json (cortes_forzados, mv_zonas) · <edit>/../../_edicion.json NO (se parcha a mano: sólo la entrada de la pieza).
"""
import json
import shutil
import sys
from pathlib import Path

FPS = 30.0


def parse(s):
    rs = []
    for p in s.split(","):
        a, j0 = p.split(":")
        i0, i1 = a.split("-")
        rs.append((int(i0), int(i1), int(j0)))
    return rs


RS = []


def f(t):
    i = round(float(t) * FPS)
    last = None
    for i0, i1, j0 in RS:
        if i0 <= i <= i1 + 1:
            return round((j0 + (i - i0)) / FPS, 3)
        if i > i1 + 1:
            last = j0 + (i1 + 1 - i0)
    return round((last if last is not None else i) / FPS, 3)


def main():
    global RS
    edit = Path(sys.argv[1])
    RS = parse(sys.argv[2])
    aplicar = "--aplicar" in sys.argv
    cambios = {}

    def cargar(n):
        p = edit / n
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None

    def mv(d, k):
        if k in d and isinstance(d[k], (int, float)):
            n = f(d[k])
            if n != d[k]:
                print(f"   {k} {d[k]} -> {n}")
            d[k] = n

    S = cargar("split.json")
    if S:
        print("split.json")
        S["split"] = [f(S["split"][0]), f(S["split"][1])]
        for p in S["planos"]:
            mv(p, "t0"); mv(p, "t1")
        cambios["split.json"] = S
    M = cargar("split_modos.json")
    if M:
        print("split_modos.json")
        for p in M:
            mv(p, "t0"); mv(p, "t1")
        cambios["split_modos.json"] = M
    C = cargar("compose.json")
    if C:
        print("compose.json")
        for sec in ("inserts", "pips", "carteles"):
            for it in C.get(sec, []):
                mv(it, "t0"); mv(it, "t1")
                if sec == "pips" and "video_concat" in str(it.get("src", "")) and "src_t0" in it:
                    it["src_t0"] = it["t0"]
        cambios["compose.json"] = C
    Z = cargar("zooms.json")
    if Z:
        print("zooms.json")
        for z in Z:
            mv(z, "t0"); mv(z, "t1")
        cambios["zooms.json"] = Z
    X = cargar("_broll_extra.json")
    if X:
        print("_broll_extra.json")
        for z in X["tramos"]:
            mv(z, "t0"); mv(z, "t1")
        cambios["_broll_extra.json"] = X
    J = cargar("job.json")
    if J:
        print("job.json")
        if "cortes_forzados" in J:
            n = sorted({f(c) for c in J["cortes_forzados"]})
            print(f"   cortes_forzados {J['cortes_forzados']} -> {n}")
            J["cortes_forzados"] = n
        for z in J.get("mv_zonas", []):
            a, b = f(z[0]), f(z[1])
            print(f"   mv_zona {z[0]}-{z[1]} -> {a}-{b}")
            z[0], z[1] = a, b
        cambios["job.json"] = J
    if aplicar:
        for n, o in cambios.items():
            p = edit / n
            bk = p.with_suffix(".pre_remap.json")
            if not bk.exists():
                shutil.copy2(p, bk)
            p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")
        print("APLICADO:", ", ".join(cambios))


if __name__ == "__main__":
    main()
