"""Mide la NUBE de texto_pantalla.py contra la referencia (25-10, analisis/sombreado-nube-2026-10-25).

1) PIXEL A PIXEL: usa el glifo de la ref (`glifo_ref_s|h.png`: la letra, tomada de los huecos del mapa) como alfa del cartel, aplica
   `_nube` y compara con `alfa_quieto_s|h.npy` (el mapa alfa real de la ref). Diferencia media / máx / % > 0,05 (todo y sin anillo de 1,5 px).
2) PERFIL con NUESTRA Poppins: render('segundos') con nube, alfa medio por anillo de distancia al glifo vs el perfil 'todos' de la ref.
Uso: python scripts/analisis/medir_nube_ref.py [--json salida.json]"""
import sys, json, argparse
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
AN = RAIZ / "analisis" / "sombreado-nube-2026-10-25"
import texto_pantalla as tp


def nube_sobre_mascara(mask, fs):
    """mask float 0-1 del glifo (en el lienzo de la ref, con sobra). Devuelve el alfa de la sombra (0-1) en ese mismo lienzo."""
    h, w = mask.shape
    m = round(fs * tp.NUBE_MARGEN_FS)
    im = Image.new("RGBA", (w, h), (255, 255, 255, 0))
    im.putalpha(Image.fromarray((mask * 255).astype(np.uint8)))
    out = tp._nube(im, fs)                      # (w+2m, h+2m)
    a = np.asarray(out.split()[3], np.float32)[m:m + h, m:m + w] / 255.0
    return a


def pixel(k, fs, H):
    ref = np.load(AN / f"alfa_quieto_{k}.npy")
    ref = ref.mean(axis=2) if ref.ndim == 3 else ref
    # glifo = huecos del mapa (alfa < 0,12) que NO tocan el borde del recorte (el fondo sí lo toca); ±1 px de incertidumbre en el borde
    from scipy.ndimage import label
    lab, n = label(ref < 0.12)
    borde = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])).tolist())
    g = np.isin(lab, [i for i in range(1, n + 1) if i not in borde]).astype(np.float32)
    a = nube_sobre_mascara(g, fs)
    afuera = g < 0.5
    dist = distance_transform_edt(afuera)
    zona = afuera & (dist > 1.5)
    ys, xs = np.nonzero(ref > 0.01)
    box = (ys.min() - 5, ys.max() + 6, xs.min() - 5, xs.max() + 6)
    sl = (slice(max(0, box[0]), box[1]), slice(max(0, box[2]), box[3]))
    d = np.abs(a - ref)
    z = zona[sl]
    dz = d[sl][z]
    yy, xx = np.indices(ref.shape)
    wr, wn = ref * afuera, a * afuera
    off = ((xx * wn).sum() / wn.sum() - (xx * wr).sum() / wr.sum(), (yy * wn).sum() / wn.sum() - (yy * wr).sum() / wr.sum())
    return {"k": k, "H": H, "fs": fs, "centroide_nueva_menos_ref_px": [round(float(off[0]), 2), round(float(off[1]), 2)],
            "alfa_max_ref": float(ref[afuera].max()), "alfa_max_nueva": float(a[afuera].max()),
            "dif_media": float(dz.mean()), "dif_max": float(dz.max()), "pct_mayor_0.05": float((dz > 0.05).mean() * 100),
            "dif_media_con_anillo": float(d[sl][afuera[sl]].mean()),
            "rms_sin_anillo": float(np.sqrt((dz ** 2).mean()))}


def anillos(a, g, n=70):
    dist = distance_transform_edt(g < 0.5)
    di = np.rint(dist).astype(int)
    return [float(a[(di == d) & (g < 0.5)].mean()) if ((di == d) & (g < 0.5)).any() else 0.0 for d in range(n)]


def alcance(perf):
    return max([d for d, v in enumerate(perf) if v >= 0.01] or [0])


def perfil_poppins(fs, H):
    tp.NUBE = False
    im0, _ = tp.render("segundos", "sombra", fs=fs)
    tp.NUBE = True
    im1, _ = tp.render("segundos", "sombra", fs=fs)
    tp.NUBE = False
    m = tp.NUBE_MARGEN
    a1 = np.asarray(im1.split()[3], np.float32) / 255.0
    g = np.zeros_like(a1)
    g0 = np.asarray(im0.split()[3], np.float32) / 255.0
    g[m:m + g0.shape[0], m:m + g0.shape[1]] = g0
    sh = a1.copy()
    perf = anillos(sh, g)
    # offset: centroide de la sombra (fuera del glifo) - centroide del glifo
    out = (g < 0.5)
    yy, xx = np.indices(g.shape)
    w = sh * out
    cs = (float((xx * w).sum() / w.sum()), float((yy * w).sum() / w.sum()))
    cg = (float((xx * g).sum() / g.sum()), float((yy * g).sum() / g.sum()))
    return {"fs": fs, "H": H, "alfa_max": float(sh[out].max()), "alcance_px": alcance(perf), "alcance_H": alcance(perf) / H,
            "offset_x_H": (cs[0] - cg[0]) / H, "offset_y_H": (cs[1] - cg[1]) / H, "perfil": perf}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    a = ap.parse_args()
    ref = json.load(open(AN / "resultados_quieto.json"))
    res = {"pixel": [], "perfil": []}
    for k, fs, H in (("s", 53.5, 54), ("h", 98.0, 99)):
        res["pixel"].append(pixel(k, fs, H))
        pp = perfil_poppins(round(H / 1.01), H)
        rp = [(v[0] if v[0] is not None else 0.0) for v in ref[k]["perfil"]["todos"]]
        pp["ref_alcance_px"] = alcance(rp)
        pp["ref_alcance_H"] = alcance(rp) / H
        n = min(len(rp), len(pp["perfil"]))
        dif = [abs(rp[d] - pp["perfil"][d]) for d in range(1, n)]
        pp["dif_perfil_max"], pp["dif_perfil_media"] = max(dif), float(np.mean(dif))
        pp["cmp"] = {d: (round(rp[d], 3), round(pp["perfil"][d], 3)) for d in (1, 2, 4, 6, 8, 10, 12, 15, 18, 21, 24, 30, 36) if d < n}
        res["perfil"].append(pp)
    for p in res["pixel"]:
        print("PIXEL", {kk: round(v, 4) if isinstance(v, float) else v for kk, v in p.items()})
    for p in res["perfil"]:
        q = {kk: (round(v, 4) if isinstance(v, float) else v) for kk, v in p.items() if kk not in ("perfil",)}
        print("PERFIL", q)
    if a.json:
        json.dump(res, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
