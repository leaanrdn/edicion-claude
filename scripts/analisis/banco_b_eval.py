# -*- coding: utf-8 -*-
"""BANCO B · evaluacion de quien / composicion (sin Gemini) y de persona (orientacion, mirada, postura).

    .venv-voz/Scripts/python.exe scripts/analisis/banco_b_eval.py

Frontera ORACULO: se clasifican los planos de la verdad (la segmentacion no se mide aca, es de transiciones_video/scene).
Reglas generales, umbrales unicos (elegidos sobre R68; R69 no se toco). Salida: _banco/B/quien_comp.json y persona.json.

quien/composicion
  1. a-roll de referencia = el mayor CLUSTER de planos donde la boca acompana la voz (banco_b_habla.combo) cuyos cuadros
     son casi iguales entre si (< 22 % de pixeles distintos); exige >= 8 s en total. Sin cluster => el video no tiene a-roll.
  2. contra esos cuadros (caja_sobre_aroll.mascara): cov < 0,07 -> aroll/full; cov >= 0,4 y columnas cambiadas -> full broll;
     en medio -> banda (split_h si la banda llega al borde de abajo y ocupa el ancho, insert si deja margenes).
  3. sin a-roll: costura dura de pantalla completa (banco_b_geom.seam_cobertura) -> split_v/split_h; si no, full.
  4. placa: sin persona, sin cara y con >= 6 lineas de texto de OCR fijas en el plano.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banco_b_agregar import FPS_G  # noqa: E402
from banco_b_comun import BANCO, CACHE, REFS, guardar, planos_verdad  # noqa: E402
from banco_b_geom import cambio_vs_aroll, seam_cobertura  # noqa: E402
from banco_b_quien_comp import medir_ref  # noqa: E402
from caja_sobre_aroll import mascara  # noqa: E402

U_ESTRICTO = 0.12
U_IGUAL = 0.22
MIN_AROLL_S = 8.0


def cuadro_medio(gris, p, u=0.5):
    return gris[min(len(gris) - 1, max(0, int((p["t0"] + u * (p["t1"] - p["t0"])) * FPS_G)))]


def refs_de_aroll(pm, gris):
    cand = [i for i, q in enumerate(pm) if q["hablando"] and q["t1"] - q["t0"] >= 0.5]
    if not cand:
        return [], 0.0
    fr = {i: cuadro_medio(gris, pm[i]) for i in cand}
    # primero el umbral ESTRICTO (a-roll de camara fija); si no junta MIN_AROLL_S se relaja (a-roll con encuadre que se mueve)
    for u_ig in (U_ESTRICTO, U_IGUAL):
        mejor = ([], 0.0)
        for i in cand:
            grp = [j for j in cand if float((np.abs(fr[i] - fr[j]) > 28).mean()) < u_ig]
            dur = sum(pm[j]["t1"] - pm[j]["t0"] for j in grp)
            if dur > mejor[1]:
                mejor = (grp, dur)
        grp, dur = mejor
        if dur >= MIN_AROLL_S:
            break
    if dur < MIN_AROLL_S:
        return [], dur
    refs = []
    for j in grp:
        for u in (0.2, 0.5, 0.8):
            refs.append(cuadro_medio(gris, pm[j], u))
    return refs, dur


def clasificar(pm, gris):
    refs, dur = refs_de_aroll(pm, gris)
    out = []
    for q in pm:
        q2 = {"quien": None, "comp": None, "cov": None}
        sin_persona = (q["pers_n"] or 0) == 0 and q["cara_frac"] < 0.2
        if sin_persona and q["txt_pers"] >= 6:
            q2.update(quien="placa", comp="full")
        elif refs:
            g = cambio_vs_aroll(gris, FPS_G, q["t0"], q["t1"], refs)
            cov = g["cov"]
            q2["cov"] = round(cov, 3)
            if cov < 0.07:
                q2.update(quien="aroll", comp="full")
            elif cov >= 0.4 and g["cols_frac"] >= 0.4:
                q2.update(quien="broll", comp="full")
            else:
                # banda parcial: split si la banda cambiada llega al borde de ABAJO (el a-roll queda arriba) o, si la mascara
                # no da banda, si hay una costura dura a lo ancho de TODO el cuadro (>= 88,5 % de columnas, p25 temporal);
                # insert (recuadro flotante con margenes, no toca el borde) si no
                sh = seam_cobertura(gris, FPS_G, q["t0"], q["t1"], "h")
                bajo = g["caja_y"] is not None and g["caja_y"][1] >= 0.97
                if bajo or (g["caja_y"] is None and sh[1] >= 0.885):
                    q2.update(quien="broll", comp="split_h")
                else:
                    q2.update(quien="broll", comp="insert")
        else:
            sv = seam_cobertura(gris, FPS_G, q["t0"], q["t1"], "v")
            sh = seam_cobertura(gris, FPS_G, q["t0"], q["t1"], "h")
            if sv[1] >= 0.78 and sv[2] >= 0.2:
                q2.update(quien="broll", comp="split_v")
            elif sh[1] >= 0.88 and sh[2] >= 0.2:
                q2.update(quien="broll", comp="split_h")
            else:
                q2.update(quien="broll", comp="full")
        out.append(q2)
    return out, {"aroll_refs": len(refs), "aroll_dur": round(dur, 1)}


def evaluar_quien_comp():
    res, tot = {}, {"quien": [0, 0], "comp": [0, 0], "comp_sin_full_aroll": [0, 0]}
    conf = {}
    for ref in REFS:
        pm, gris = medir_ref(ref)
        pred, info = clasificar(pm, gris)
        fq = fc = 0
        fallos = []
        for q, p in zip(pm, pred):
            okq = p["quien"] == q["quien"]
            okc = p["comp"] == q["composicion"]
            fq += okq
            fc += okc
            conf[(q["composicion"], p["comp"])] = conf.get((q["composicion"], p["comp"]), 0) + 1
            if not (okq and okc):
                fallos.append(f"{q['t0']:.1f}-{q['t1']:.1f} verdad={q['quien']}/{q['composicion']} sis={p['quien']}/{p['comp']} cov={p['cov']}")
        n = len(pm)
        res[ref] = {"planos": n, "quien": [fq, n], "composicion": [fc, n], **info, "fallos": fallos}
        tot["quien"][0] += fq
        tot["quien"][1] += n
        tot["comp"][0] += fc
        tot["comp"][1] += n
        print(ref, f"quien {fq}/{n} comp {fc}/{n}", info)
        for f in fallos:
            print("   x", f)
    print("TOTAL quien", tot["quien"], "composicion", tot["comp"])
    print("confusion composicion (verdad -> sistema):", {f"{a}->{b}": v for (a, b), v in sorted(conf.items())})
    guardar(BANCO / "quien_comp.json", {"total": tot, "refs": res,
                                          "confusion": {f"{a}->{b}": v for (a, b), v in conf.items()}})


if __name__ == "__main__":
    evaluar_quien_comp()
