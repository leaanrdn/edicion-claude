# -*- coding: utf-8 -*-
"""Banco A.5 — blanco y negro (`bn`) por saturación, por plano de la verdad.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_a_05_bn.py

Candidatos (todos sobre cuadros 160x90 a 5 fps, mediana de los cuadros del plano):
  rgb_chroma_med   mediana por píxel de (max(R,G,B) - min(R,G,B))        [0-255]
  hsv_s_media      saturación HSV media (0-255)
  yuv_uv_med       mediana por píxel de |U-128| + |V-128| (sin conversión a RGB; decodifica yuv444p)
  rgb_color_frac   fracción de píxeles con croma > 24 (robusta a un texto/caja de color encima de un plano gris)
Umbral por candidato = el punto medio entre la peor positiva y la mejor negativa SÓLO para informar la separación (margen);
la decisión que se puntúa usa el umbral FIJO declarado en UMBRALES (elegido por física, no por video: gris = croma ~0).
Un plano sepia (tinte uniforme) tiene croma > 0 constante y NO es bn: se reporta aparte (`sepia_croma`).
Salida: analisis/verdad-referencias/_banco/A/05_bn.json
"""
import subprocess
import sys
import time

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_a_comun import REFS, guardar, video, verdad  # noqa: E402

W, H, FPS = 160, 90, 5
UMBRALES = {"rgb_chroma_med": 6.0, "hsv_s_media": 12.0, "yuv_uv_med": 6.0, "rgb_color_frac": 0.05}


def decodificar(v, pix):
    cmd = ["ffmpeg", "-v", "error", "-i", str(v), "-an", "-vf", f"fps={FPS},scale={W}:{H}:flags=area,format={pix}",
           "-f", "rawvideo", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.uint8)
    n = len(x) // (W * H * 3)
    return x[:n * W * H * 3].reshape(n, H, W, 3) if pix == "rgb24" else x[:n * W * H * 3].reshape(n, 3, H, W)


def por_cuadro(rgb, yuv):
    f = rgb.astype(np.int16)
    mx, mn = f.max(3), f.min(3)
    ch = (mx - mn)
    out = {"rgb_chroma_med": np.median(ch.reshape(len(f), -1), axis=1),
           "rgb_color_frac": (ch > 24).reshape(len(f), -1).mean(1),
           "hsv_s_media": (np.where(mx > 0, ch * 255.0 / np.maximum(mx, 1), 0)).reshape(len(f), -1).mean(1)}
    uv = np.abs(yuv[:, 1].astype(np.int16) - 128) + np.abs(yuv[:, 2].astype(np.int16) - 128)
    out["yuv_uv_med"] = np.median(uv.reshape(len(uv), -1), axis=1)
    return out


def main():
    res = {"planos": [], "tiempo": {}}
    filas = []
    t_dec = t_cal = 0.0
    for ref in REFS:
        v = video(ref)
        t = time.perf_counter()
        rgb = decodificar(v, "rgb24")
        yuv = decodificar(v, "yuv444p")
        t_dec += time.perf_counter() - t
        t = time.perf_counter()
        n = min(len(rgb), len(yuv))
        m = por_cuadro(rgb[:n], yuv[:n])
        t_cal += time.perf_counter() - t
        for p in verdad(ref)["planos"]:
            if p.get("bn") is None:
                continue
            a = int(round((p["t0"] + 0.1) * FPS))
            b = max(a + 1, int(round((p["t1"] - 0.1) * FPS)))
            fila = {"ref": ref, "t0": p["t0"], "t1": p["t1"], "bn": bool(p["bn"]), "desc": p["desc"][:50]}
            for k, arr in m.items():
                fila[k] = round(float(np.median(arr[a:b])), 3)
            filas.append(fila)
    res["planos"] = filas
    res["tiempo"] = {"decodificar_s": round(t_dec, 1), "calcular_s": round(t_cal, 2)}
    pos = [f for f in filas if f["bn"]]
    neg = [f for f in filas if not f["bn"]]
    res["candidatos"] = {}
    for k, u in UMBRALES.items():
        pred = [f[k] < u for f in filas]
        ok = sum(p == f["bn"] for p, f in zip(pred, filas))
        peor_pos = max(f[k] for f in pos)
        mejor_neg = min(f[k] for f in neg)
        res["candidatos"][k] = {"umbral": u, "acierto": f"{ok}/{len(filas)}",
                                "positivos_max": round(peor_pos, 2), "negativos_min": round(mejor_neg, 2),
                                "separa": bool(peor_pos < mejor_neg),
                                "fallos": [f"{f['ref']} {f['t0']}-{f['t1']} bn={f['bn']} {k}={f[k]}" for p, f in zip(pred, filas) if p != f["bn"]]}
        print(k, res["candidatos"][k]["acierto"], "pos<=", round(peor_pos, 2), "neg>=", round(mejor_neg, 2),
              res["candidatos"][k]["fallos"][:6])
    # los 3 negativos más grises (cercanos al umbral): sirven para ver trampas tipo sepia / blanco y negro parcial
    k = "rgb_chroma_med"
    res["negativos_mas_grises"] = [{"ref": f["ref"], "t": f"{f['t0']}-{f['t1']}", k: f[k], "desc": f["desc"]}
                                   for f in sorted(neg, key=lambda f: f[k])[:6]]
    print(res["tiempo"], res["negativos_mas_grises"])
    guardar("05_bn.json", res)


if __name__ == "__main__":
    main()
