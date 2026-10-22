# -*- coding: utf-8 -*-
"""Banco A.3 — foto / video por plano (y si la foto lleva zoom/paneo), medido con la señal de los cuadros.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_a_03_medio.py [--solo R68-jj5]

Candidatos, todos sobre cuadros grises 135x240 a 10 fps (como paso_c.py), pares de cuadros consecutivos del plano:
  diff      diferencia media abs entre cuadros (mediana de los pares)                 [actual: paso_c.py]
  phase     cv2.phaseCorrelate (ventana Hanning): RESPUESTA del pico; alta = el cambio es una traslación rígida
  ecc       cv2.findTransformECC afín: residuo medio abs tras alinear el cuadro (bajo = foto con zoom/paneo)
  flow      cv2.calcOpticalFlowFarneback + ajuste AFÍN por mínimos cuadrados: residuo RMS (px) del flujo no explicado
En un insert se mide DENTRO de la caja de la verdad; en un pip, AFUERA de la caja (la persona se mueve, lo que es
foto/video es la imagen de atrás) — igual que paso_c.py. Verdad = `medio` de R68-jjN.json (planos con medio no null).

Decisión puntuada: foto si feature < umbral. Para `diff` se reporta el umbral ACTUAL de paso_c (0,6 / 1,5 con zona
ambigua = indeciso) y para todos el mejor umbral único (MARCADO como ajustado sobre R68: sólo 6 fotos en la verdad)
y el MARGEN (mínimo de los video / máximo de las foto; > 1 separa).
Salida: analisis/verdad-referencias/_banco/A/03_medio.json
"""
import sys
import time

import cv2
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_a_comun import REFS, Reloj, guardar, video, verdad  # noqa: E402
from caja_sobre_aroll import decodificar  # noqa: E402

FPS = 10
W, H = 135, 240
HAN = cv2.createHanningWindow((W, H), cv2.CV_32F)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
A_FIT = np.stack([np.ones(H * W, np.float32), XX.ravel(), YY.ravel()], 1)
# ajuste afín del flujo por mínimos cuadrados: u = a + b x + c y (idem v)


def indices(p):
    a = int(round((p["t0"] + 0.06) * FPS))
    b = min(int(round((p["t1"] - 0.06) * FPS)), 10 ** 9)
    return a, b


def zona(p, h, w):
    """Máscara booleana (h,w) de la zona a medir: dentro de la caja (insert), fuera (pip), todo (resto)."""
    m = np.ones((h, w), bool)
    c = p.get("caja")
    if c and p["composicion"] in ("insert", "pip"):
        x0, y0, x1, y1 = c
        ys, xs = slice(int(y0 * h), max(int(y0 * h) + 2, int(y1 * h))), slice(int(x0 * w), max(int(x0 * w) + 2, int(x1 * w)))
        if p["composicion"] == "insert":
            m[:] = False
            m[ys, xs] = True
        else:
            m[ys, xs] = False
    return m


def pares(fr, p):
    a, b = indices(p)
    b = min(b, len(fr) - 1)
    if b - a < 1:
        a = max(0, int(p["t0"] * FPS))
        b = min(len(fr) - 1, max(a + 1, int(p["t1"] * FPS) - 1))
    return [(i, i + 1) for i in range(a, b)]


def f_diff(fr, prs, m):
    return float(np.median([np.abs(fr[j] - fr[i])[m].mean() for i, j in prs]))


def f_phase(fr, prs, m):
    r = []
    for i, j in prs:
        a, b = fr[i].astype(np.float32), fr[j].astype(np.float32)
        (_, _), resp = cv2.phaseCorrelate(a, b, HAN)
        r.append(resp)
    return float(np.median(r))


def f_ecc(fr, prs, m):
    res = []
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 40, 1e-4)
    for i, j in prs:
        a, b = fr[i].astype(np.float32), fr[j].astype(np.float32)
        w = np.eye(2, 3, dtype=np.float32)
        try:
            _, w = cv2.findTransformECC(a, b, w, cv2.MOTION_AFFINE, crit, None, 5)
            c = cv2.warpAffine(b, w, (W, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT, borderValue=-1)
            ok = (c >= 0) & m
            res.append(float(np.abs(a - c)[ok].mean()) if ok.sum() > 50 else float(np.abs(a - b)[m].mean()))
        except cv2.error:
            res.append(float(np.abs(a - b)[m].mean()))      # no converge = el cambio no es una transformación rígida
    return float(np.median(res))


def f_flow(fr, prs, m, detalle=False):
    rs, mag, expl = [], [], []
    mv = m.ravel()
    for i, j in prs:
        fl = cv2.calcOpticalFlowFarneback(fr[i].astype(np.uint8), fr[j].astype(np.uint8), None, 0.5, 3, 15, 3, 5, 1.2, 0)
        u, v = fl[..., 0].ravel(), fl[..., 1].ravel()
        res = []
        for c in (u, v):
            co = np.linalg.lstsq(A_FIT[mv], c[mv], rcond=None)[0]
            res.append(c[mv] - A_FIT[mv] @ co)
        rms_res = float(np.sqrt((res[0] ** 2 + res[1] ** 2).mean()))
        rms_flow = float(np.sqrt((u[mv] ** 2 + v[mv] ** 2).mean()))
        rs.append(rms_res)
        mag.append(rms_flow)
        expl.append(1 - (rms_res ** 2) / max(rms_flow ** 2, 1e-6))
    if detalle:
        return float(np.median(rs)), float(np.median(mag)), float(np.median(expl))
    return float(np.median(rs))


CAND = {"diff": f_diff, "phase": f_phase, "ecc": f_ecc, "flow": f_flow}


def main():
    a = sys.argv[1:]
    refs = [a[a.index("--solo") + 1]] if "--solo" in a else REFS
    filas, tiempo = [], {k: 0.0 for k in CAND}
    t_dec = 0.0
    for ref in refs:
        with Reloj() as r:
            fr = decodificar(video(ref), FPS)
        t_dec += r.s
        for p in verdad(ref)["planos"]:
            if p.get("medio") is None:
                continue
            m = zona(p, H, W)
            prs = pares(fr, p)
            if len(prs) < 1:
                continue
            fila = {"ref": ref, "t0": p["t0"], "t1": p["t1"], "medio": p["medio"], "quien": p["quien"],
                    "comp": p["composicion"], "n_pares": len(prs), "desc": p["desc"][:45]}
            for k, fn in CAND.items():
                t = time.perf_counter()
                fila[k] = round(fn(fr, prs, m), 4)
                tiempo[k] += time.perf_counter() - t
            t = time.perf_counter()
            fila["flow_mag"], fila["flow_afin_explica"] = [round(x, 3) for x in f_flow(fr, prs, m, True)[1:]]
            tiempo["flow_detalle_extra"] = tiempo.get("flow_detalle_extra", 0) + time.perf_counter() - t
            filas.append(fila)
            print(ref, f"{p['t0']}-{p['t1']}", p["medio"], {k: fila[k] for k in CAND}, flush=True)
    foto = [f for f in filas if f["medio"] == "foto"]
    vid = [f for f in filas if f["medio"] == "video" and f["quien"] != "aroll"]   # el a-roll es siempre video: no mide
    todos = foto + vid
    res = {"n_planos": len(filas), "n_foto": len(foto), "n_video_no_aroll": len(vid), "decodificar_s": round(t_dec, 1),
           "segundos": {k: round(v, 1) for k, v in tiempo.items()}, "candidatos": {}}
    for k in CAND:
        fmax = max(f[k] for f in foto) if foto else None
        vmin = min(f[k] for f in vid)
        # mejor umbral único (barrido sobre los valores observados)
        vals = sorted(set(f[k] for f in todos))
        mejor = (-1, None)
        for lo, hi in zip(vals, vals[1:]):
            u = (lo * hi) ** 0.5 if lo > 0 else hi / 2
            ok = sum((f[k] < u) == (f["medio"] == "foto") for f in todos)
            if ok > mejor[0]:
                mejor = (ok, u)
        u = mejor[1]
        fall = [f"{f['ref']} {f['t0']}-{f['t1']} {f['medio']} {k}={f[k]}" for f in todos if (f[k] < u) != (f["medio"] == "foto")]
        res["candidatos"][k] = {"foto_max": fmax, "video_min": round(vmin, 4), "margen_vmin_sobre_fmax": round(vmin / fmax, 2) if fmax else None,
                                "mejor_umbral_ajustado_R68": round(u, 4), "acierto": f"{mejor[0]}/{len(todos)}",
                                "foto_acertadas": f"{sum(f[k] < u for f in foto)}/{len(foto)}", "fallos": fall[:12]}
        print(k, res["candidatos"][k])
    # umbrales ACTUALES de paso_c (0,6 / 1,5; en medio = indeciso = fallo sin Gemini)
    ok = ind = 0
    for f in todos:
        pred = "foto" if f["diff"] < 0.6 else ("video" if f["diff"] > 1.5 else None)
        ok += pred == f["medio"]
        ind += pred is None
    res["diff_umbral_actual_paso_c"] = {"acierto": f"{ok}/{len(todos)}", "indecisos": ind}
    # zoom/paneo: de las fotos, cuántas tienen movimiento global que el modelo afín explica
    res["fotos_detalle"] = [{k: f[k] for k in ("ref", "t0", "t1", "comp", "diff", "ecc", "flow", "flow_mag", "flow_afin_explica")} for f in foto]
    print(res["diff_umbral_actual_paso_c"], res["segundos"])
    guardar("03_medio.json", {"resumen": res, "planos": filas})


if __name__ == "__main__":
    main()
