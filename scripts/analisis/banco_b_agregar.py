# -*- coding: utf-8 -*-
"""BANCO B · agrega las medidas por cuadro (cache de banco_b_features.py) y la geometria (caja_sobre_aroll) POR PLANO.

Biblioteca: `planos_con_medidas(ref, planos)` -> lista de dicts con las agregadas de cada plano.
`--explora` imprime la tabla contra la verdad (para elegir umbrales GENERALES, sin casos por video).
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banco_b_comun import CACHE, FPS_F, REFS, VIDEOS, hasta_de, planos_verdad  # noqa: E402
from caja_sobre_aroll import costura_con_borde, decodificar  # noqa: E402

FPS_G = 5


def cargar_cache(ref):
    d = json.loads((CACHE / f"{ref}_f.json").read_text(encoding="utf8"))
    f = d["cuadros"]
    alfa = None
    p = CACHE / f"{ref}_alfa.npz"
    if p.exists():
        alfa = np.load(p)["alfa"]
    return f, alfa


def area(b):
    return max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])


def agregar_plano(p, fr_f, alfa, gris, m_frac=0.12, costuras=True):
    """Agregadas de un plano [t0,t1): mediana sobre los cuadros del plano sin el `m_frac` de cada borde.
    `costuras=False` no calcula costura_h/v (ningún clasificador las usa y en un plano de 5 min piden ~1 GB de RAM)."""
    t0, t1 = p["t0"], p["t1"]
    mg = m_frac * (t1 - t0)
    idx = [i for i, c in enumerate(fr_f) if t0 + mg <= c["t"] < t1 - mg + 1e-9]
    if not idx:                                   # plano muy corto: el cuadro mas cercano al centro
        idx = [min(range(len(fr_f)), key=lambda i: abs(fr_f[i]["t"] - (t0 + t1) / 2))]
    out = {"n_cuadros": len(idx), "t0": t0, "t1": t1}
    pa, pn, ph, pcx, pcy, ptop, pbot, kv, conf = [], [], [], [], [], [], [], [], []
    ncara, fa, fcx, fcy, aper, jaw, yaw, pitch = [], [], [], [], [], [], [], []
    top_vis, pipf, pipb = [], [], []
    for i in idx:
        c = fr_f[i]
        ys = c["yolo"]
        pn.append(len([q for q in ys if q["conf"] >= 0.5]))
        # PIP: una persona CHICA, pegada al borde de abajo y a un costado, mientras otra persona/figura mayor llena el fondo
        pip_ = False
        for q in ys:
            b = q["bbox"]
            cx_ = (b[0] + b[2]) / 2
            if (q["conf"] >= 0.4 and 0.05 <= area(b) <= 0.38 and b[3] >= 0.97 and (cx_ < 0.42 or cx_ > 0.58)
                    and any(area(o["bbox"]) > 1.3 * area(b) for o in ys if o is not q)):
                pip_ = True
                pipb.append(b)
        pipf.append(pip_)
        if ys:
            q = ys[0]
            b = q["bbox"]
            pa.append(area(b))
            ph.append(b[3] - b[1])
            pcx.append((b[0] + b[2]) / 2)
            pcy.append((b[1] + b[3]) / 2)
            ptop.append(b[1])
            pbot.append(b[3])
            conf.append(q["conf"])
            k = np.array(q["kp"])
            kv.append(int((k[[5, 6, 11, 12], 2] > 0.5).sum()))
            top_vis.append(int((k[[0, 1, 2], 2] > 0.5).sum()))
        else:
            pa.append(0.0)
            ph.append(0.0)
            kv.append(0)
            top_vis.append(0)
        cs = c["caras"]
        ncara.append(len(cs))
        if cs:
            b = cs[0]["bbox"]
            fa.append(area(b))
            fcx.append((b[0] + b[2]) / 2)
            fcy.append((b[1] + b[3]) / 2)
            aper.append(cs[0]["aper"])
            jaw.append(cs[0]["jaw"])
            yaw.append(cs[0]["yaw"])
            pitch.append(cs[0]["pitch"])
        else:
            fa.append(0.0)
    med = lambda v: float(np.median(v)) if len(v) else None  # noqa: E731
    out.update({"pers_n": med(pn), "pers_area": med(pa), "pers_h": med(ph), "pers_cx": med(pcx),
                "pers_cy": med(pcy), "pers_top": med(ptop), "pers_bot": med(pbot), "kp_tronco": med(kv),
                "kp_cabeza": med(top_vis), "pers_frac": float(np.mean([a > 0 for a in pa])),
                "cara_n": med(ncara), "cara_frac": float(np.mean([n > 0 for n in ncara])),
                "cara_area": med(fa), "cara_cx": med(fcx), "cara_cy": med(fcy),
                "cara_yaw": med(yaw), "cara_pitch": med(pitch), "pip_frac": float(np.mean(pipf)),
                "pip_caja": [round(float(np.median([b[k] for b in pipb])), 3) for k in range(4)] if pipb else None})
    if alfa is not None:
        ar, bb, borde = [], [], []
        for i in idx:
            a = alfa[i] > 127
            ar.append(float(a.mean()))
            if a.any():
                ys_, xs_ = np.where(a)
                bb.append((xs_.min() / 64, ys_.min() / 112, (xs_.max() + 1) / 64, (ys_.max() + 1) / 112))
                borde.append(int(xs_.min() == 0) + int(xs_.max() == 63) + int(ys_.max() == 111))
        out["alfa_area"] = med(ar)
        out["alfa_bbox"] = [med([b[k] for b in bb]) for k in range(4)] if bb else None
        out["alfa_toca_bordes"] = med(borde) if borde else None
        # compacidad: area alfa / area de su caja (una persona recortada chica = compacta y chica)
        if bb:
            ba = np.median([(b[2] - b[0]) * (b[3] - b[1]) for b in bb])
            out["alfa_caja_area"] = float(ba)
    # geometria: costura h / v
    if costuras and gris is not None and t1 - t0 >= 0.4:
        sh, fh, _ = costura_con_borde(gris, FPS_G, t0, t1, "h", rango=(0.25, 0.75), fuerza_min=0)
        sv, fv, _ = costura_con_borde(gris, FPS_G, t0, t1, "v", rango=(0.25, 0.75), fuerza_min=0)
        out.update({"costura_h": sh, "fuerza_h": fh, "costura_v": sv, "fuerza_v": fv})
    return out


def planos_con_medidas(ref, planos=None):
    fr_f, alfa = cargar_cache(ref)
    gris = decodificar(VIDEOS / f"{ref}.mp4", FPS_G, hasta_de(ref))
    planos = planos if planos is not None else planos_verdad(ref)
    return [{**agregar_plano(p, fr_f, alfa, gris), **{k: p.get(k) for k in ("quien", "composicion", "tipo_imagen", "desc")}}
            for p in planos]


def main():
    f = lambda v: "-" if v is None else (f"{v:.2f}" if isinstance(v, float) else str(v))  # noqa: E731
    for ref in REFS:
        print("==", ref)
        for k, m in enumerate(planos_con_medidas(ref)):
            print(k, f"{m['t0']:.1f}-{m['t1']:.1f}", m["quien"][:2], m["composicion"][:6], m["tipo_imagen"][:8],
                  "| pn", f(m["pers_n"]), "pa", f(m["pers_area"]), "pcy", f(m["pers_cy"]), "kp", f(m["kp_tronco"]),
                  "cf", f(m["cara_frac"]), "ca", f(m["cara_area"]), "al", f(m.get("alfa_area")),
                  "tb", f(m.get("alfa_toca_bordes")), "| H", f(m.get("costura_h")), f(m.get("fuerza_h")),
                  "V", f(m.get("costura_v")), f(m.get("fuerza_v")))


if __name__ == "__main__":
    main()
