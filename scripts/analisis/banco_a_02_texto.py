# -*- coding: utf-8 -*-
"""Banco A.2 — texto en pantalla: RapidOCR GPU completo · RapidOCR SÓLO detección · OCR de Windows (Windows.Media.Ocr).

    .venv-voz/Scripts/python.exe scripts/analisis/banco_a_02_texto.py extraer [--solo R68-jj2] [--cand rapid_full,rapid_det,windows]
    .venv-voz/Scripts/python.exe scripts/analisis/banco_a_02_texto.py medir

extraer: mismos cuadros para todos (rejilla de 2 fps + punto medio de cada plano de la verdad, alto 960), tiempo de OCR por
         candidato y video -> _banco/A/_texto/<cand>_<jjN>.json (mismo formato de líneas que _paso-A/_ocr).
medir:   (a) acuerdo de CAJAS contra el OCR cacheado de RapidOCR completo (IoU >= 0,4 por cuadro): recall/precisión;
         (b) acuerdo de TEXTO (similitud >= 0,8) en las cajas emparejadas;
         (c) la tubería de texto_en_video.analizar (planos = los de la verdad, para aislar el OCR) y su resultado contra la
             verdad: sub_y, sub_fija, overlays, overlays_P (sistema_vs_auditoria.medir).
         Sólo detección no tiene texto: su sub_y/sub_fija salen de la geometría (banda centrada con más segundos y varios anchos
         distintos) y sus overlays = cajas fuera de la banda del subtítulo que duran >= 0,8 s.
Windows OCR necesita `pip install winrt-runtime winrt-Windows.Media.Ocr winrt-Windows.Graphics.Imaging
winrt-Windows.Storage.Streams winrt-Windows.Foundation winrt-Windows.Foundation.Collections winrt-Windows.Globalization`
(instalado el 02-10 en `.venv-voz`, ~1 MB) y el idioma es-ES de Windows.
"""
import torch  # noqa: F401  (ANTES que onnxruntime: sólo así onnxruntime-gpu ve CUDA; ver IMPREVISTOS §5)
import asyncio
import difflib
import json
import sys
import time

import cv2
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_a_comun import REFS, SALIDA, gpu, guardar, ocr_cache, video, verdad  # noqa: E402
import texto_en_video as tev  # noqa: E402
import sistema_vs_auditoria as sva  # noqa: E402

CARPETA = SALIDA / "_texto"
MAX_ALTO = 960


def preparar(v, planos):
    cuadros, dur = tev.muestrear(v, 2.0, planos)
    out = []
    for t, fr in cuadros:
        h0, w0 = fr.shape[:2]
        if h0 > MAX_ALTO:
            fr = cv2.resize(fr, (int(w0 * MAX_ALTO / h0), MAX_ALTO), interpolation=cv2.INTER_AREA)
        out.append((t, fr))
    return out, dur


def contraste(fr, x0, y0, x1, y1):
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    h, w = g.shape
    reg = g[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
    return float(np.percentile(reg, 90) - np.percentile(reg, 10)) if reg.size else 0.0


def linea(t, fr, txt, x0, y0, x1, y1, sc):
    h, w = fr.shape[:2]
    x0, x1, y0, y1 = x0 / w, x1 / w, y0 / h, y1 / h
    return {"t": round(t, 3), "txt": txt, "sc": round(sc, 3), "x0": round(x0, 4), "y0": round(y0, 4), "x1": round(x1, 4),
            "y1": round(y1, 4), "con": round(contraste(fr, x0, y0, x1, y1), 1)}


def rapid(cuadros, det_only):
    from rapidocr_onnxruntime import RapidOCR
    with gpu("banco A2 rapidocr " + ("det" if det_only else "full")):
        m = RapidOCR(det_use_cuda=True, cls_use_cuda=True, rec_use_cuda=True)
        m(cuadros[0][1])                                   # calentamiento fuera del reloj
        lineas = []
        t0 = time.perf_counter()
        for t, fr in cuadros:
            if det_only:
                bx, _ = m(fr, use_det=True, use_cls=False, use_rec=False)
                for b in bx or []:
                    xs, ys = [p[0] for p in b], [p[1] for p in b]
                    lineas.append(linea(t, fr, "", min(xs), min(ys), max(xs), max(ys), 1.0))
            else:
                res, _ = m(fr)
                for b, txt, sc in res or []:
                    txt = txt.strip()
                    if float(sc) < tev.MIN_CONF or len(txt) < 2:
                        continue
                    xs, ys = [p[0] for p in b], [p[1] for p in b]
                    lineas.append(linea(t, fr, txt, min(xs), min(ys), max(xs), max(ys), float(sc)))
        seg = time.perf_counter() - t0
        del m
        torch.cuda.empty_cache()
    return lineas, seg


async def _windows(cuadros):
    from winrt.windows.globalization import Language
    from winrt.windows.graphics.imaging import BitmapPixelFormat, SoftwareBitmap
    from winrt.windows.media.ocr import OcrEngine
    from winrt.windows.storage.streams import DataWriter
    eng = OcrEngine.try_create_from_language(Language("es-ES"))

    async def uno(fr):
        bgra = cv2.cvtColor(fr, cv2.COLOR_BGR2BGRA)
        dw = DataWriter()
        dw.write_bytes(bgra.tobytes())
        bmp = SoftwareBitmap.create_copy_from_buffer(dw.detach_buffer(), BitmapPixelFormat.BGRA8, bgra.shape[1], bgra.shape[0])
        return await eng.recognize_async(bmp)

    await uno(cuadros[0][1])                               # calentamiento
    lineas = []
    t0 = time.perf_counter()
    for t, fr in cuadros:
        r = await uno(fr)
        for l in r.lines:
            txt = l.text.strip()
            if len(txt) < 2 or not l.words:
                continue
            xs0 = [w.bounding_rect.x for w in l.words]
            ys0 = [w.bounding_rect.y for w in l.words]
            xs1 = [w.bounding_rect.x + w.bounding_rect.width for w in l.words]
            ys1 = [w.bounding_rect.y + w.bounding_rect.height for w in l.words]
            lineas.append(linea(t, fr, txt, min(xs0), min(ys0), max(xs1), max(ys1), 1.0))
    return lineas, time.perf_counter() - t0


def windows(cuadros):
    return asyncio.run(_windows(cuadros))


CAND = {"rapid_full": lambda c: rapid(c, False), "rapid_det": lambda c: rapid(c, True), "windows": windows}


def extraer(a):
    refs = [a[a.index("--solo") + 1]] if "--solo" in a else REFS
    cands = a[a.index("--cand") + 1].split(",") if "--cand" in a else list(CAND)
    CARPETA.mkdir(parents=True, exist_ok=True)
    for ref in refs:
        cuadros, dur = preparar(video(ref), verdad(ref)["planos"])
        for c in cands:
            lineas, seg = CAND[c](cuadros)
            (CARPETA / f"{c}_{ref}.json").write_text(json.dumps({"lineas": lineas, "dur": dur, "seg": seg, "n_cuadros": len(cuadros)},
                                                                 ensure_ascii=False), encoding="utf8")
            print(f"{ref} {c}: {seg:.1f} s · {len(cuadros)} cuadros · {len(lineas)} lineas", flush=True)


# ------------------------------------------------------------------ medir
def iou(a, b):
    ix = max(0.0, min(a["x1"], b["x1"]) - max(a["x0"], b["x0"]))
    iy = max(0.0, min(a["y1"], b["y1"]) - max(a["y0"], b["y0"]))
    i = ix * iy
    u = (a["x1"] - a["x0"]) * (a["y1"] - a["y0"]) + (b["x1"] - b["x0"]) * (b["y1"] - b["y0"]) - i
    return i / u if u > 0 else 0.0


def acuerdo(ref_l, cand_l, con_texto):
    por_t = {}
    for l in cand_l:
        por_t.setdefault(l["t"], []).append(l)
    tr = {}
    for l in ref_l:
        tr.setdefault(l["t"], []).append(l)
    ts = sorted(set(tr) & set(por_t))
    rec_n = rec_d = pre_n = pre_d = tx_n = tx_d = 0
    for t in ts:
        R, C = tr[t], por_t[t]
        usados = set()
        for r in R:
            mejor, bi = None, 0.4
            for j, c in enumerate(C):
                if j in usados:
                    continue
                v = iou(r, c)
                if v >= bi:
                    mejor, bi = j, v
            rec_d += 1
            if mejor is not None:
                usados.add(mejor)
                rec_n += 1
                if con_texto:
                    tx_d += 1
                    a, b = tev.norm(r["txt"]), tev.norm(C[mejor]["txt"])
                    tx_n += difflib.SequenceMatcher(None, a, b).ratio() >= 0.8
        pre_d += len(C)
        pre_n += len(usados)
    return {"cuadros_comunes": len(ts), "recall_cajas": f"{rec_n}/{rec_d}", "precision_cajas": f"{pre_n}/{pre_d}",
            "texto_igual_en_emparejadas": f"{tx_n}/{tx_d}" if con_texto else None}


def geometria_det(lineas, dur, paso):
    """Subtítulo y overlays SÓLO con cajas (sin texto): banda centrada con más segundos y varios anchos distintos."""
    por_t = {}
    for l in lineas:
        por_t.setdefault(l["t"], []).append(l)
    cen = [l for l in lineas if abs((l["x0"] + l["x1"]) / 2 - 0.5) <= tev.CENTRO_TOL and l["x1"] - l["x0"] >= tev.ANCHO_MIN
           and (l["y1"] - l["y0"]) <= tev.MAX_H_SUB]
    if not cen:
        return {"hay": False, "y_centro": None, "altura_fija": None}, []
    bins = {}
    for l in cen:
        bins.setdefault(min(25, int(((l["y0"] + l["y1"]) / 2) / 0.04)), []).append(l)
    mejor = None
    for b in range(26):
        grp = [l for k in (b - 1, b, b + 1) for l in bins.get(k, [])]
        if not grp:
            continue
        cuadros = len(set(l["t"] for l in grp))
        anchos = len(set(round((l["x1"] - l["x0"]) / 0.03) for l in grp))
        sc = cuadros * min(1.0, anchos / 5)
        if mejor is None or sc > mejor[0]:
            mejor = (sc, grp)
    grp = mejor[1]
    ys = np.array([(l["y0"] + l["y1"]) / 2 for l in grp])
    y_med = float(np.median(ys))
    fija = float((np.abs(ys - y_med) <= tev.FIJA_TOL).mean()) >= tev.FIJA_FRAC
    # overlays: cajas fuera de la banda (|y - y_med| > 0,1) que persisten >= MIN_OVERLAY_S en la misma zona
    otros = [l for l in lineas if abs((l["y0"] + l["y1"]) / 2 - y_med) > 0.1 and (l["y1"] - l["y0"]) >= 0.012]
    tracks = []
    for l in sorted(otros, key=lambda l: l["t"]):
        for tr in tracks:
            if l["t"] - tr["t1"] <= 2.2 * paso and iou(l, tr["ult"]) >= 0.3:
                tr["t1"], tr["ult"], tr["n"] = l["t"], l, tr["n"] + 1
                break
        else:
            tracks.append({"t0": l["t"], "t1": l["t"], "ult": l, "n": 1})
    ov = [{"t0": round(t["t0"] - paso / 2, 2), "t1": round(t["t1"] + paso / 2, 2), "tipo": "rotulo",
           "caja": [t["ult"]["x0"], t["ult"]["y0"], t["ult"]["x1"], t["ult"]["y1"]]}
          for t in tracks if t["n"] >= 2 and (t["t1"] - t["t0"] + paso) >= tev.MIN_OVERLAY_S]
    return {"hay": True, "y_centro": round(y_med, 3), "altura_fija": bool(fija)}, ov


def contra_verdad(ref, sub, ov):
    M = sva.medir({"subtitulo": sub, "overlays": ov}, verdad(ref))
    return {k: M[k] for k in ("sub_y", "sub_fija", "overlays", "overlays_P")}


def medir():
    filas = {}
    tot = {}
    for ref in REFS:
        tr = ocr_cache(ref)
        v = verdad(ref)
        for c in CAND:
            f = CARPETA / f"{c}_{ref}.json"
            if not f.exists():
                continue
            d = json.loads(f.read_text(encoding="utf8"))
            fila = {"seg": round(d["seg"], 1), "n_cuadros": d["n_cuadros"], "n_lineas": len(d["lineas"])}
            fila.update(acuerdo(tr["lineas"], d["lineas"], c != "rapid_det"))
            if c == "rapid_det":
                sub, ov = geometria_det(d["lineas"], d["dur"], 0.5)
            else:
                r = tev.analizar(d["lineas"], d["dur"], v["planos"], 0.5)
                sub, ov = r["subtitulo"], r["overlays"]
            fila["sub"] = {"y": sub.get("y_centro"), "fija": sub.get("altura_fija"), "hay": sub.get("hay")}
            fila["n_overlays"] = len(ov)
            for k, m in contra_verdad(ref, sub, ov).items():
                fila[k] = f"{m['num']}/{m['den']}"
                tot.setdefault(c, {}).setdefault(k, [0, 0])
                tot[c][k][0] += m["num"]
                tot[c][k][1] += m["den"]
            filas.setdefault(ref, {})[c] = fila
            print(ref, c, fila, flush=True)
    # referencia: el OCR cacheado completo pasado por la misma tubería (resultado de `_paso-A`)
    for ref in REFS:
        tr = ocr_cache(ref)
        r = tev.analizar(tr["lineas"], tr["dur"], verdad(ref)["planos"], 0.5)
        fila = {"seg_cache": round(tr["seg"], 1), "sub": {"y": r["subtitulo"].get("y_centro"), "fija": r["subtitulo"].get("altura_fija")}}
        for k, m in contra_verdad(ref, r["subtitulo"], r["overlays"]).items():
            fila[k] = f"{m['num']}/{m['den']}"
            tot.setdefault("rapid_full_cache", {}).setdefault(k, [0, 0])
            tot["rapid_full_cache"][k][0] += m["num"]
            tot["rapid_full_cache"][k][1] += m["den"]
        filas.setdefault(ref, {})["rapid_full_cache"] = fila
    seg = {}
    for ref in REFS:
        for c, f in filas.get(ref, {}).items():
            seg[c] = round(seg.get(c, 0) + f.get("seg", f.get("seg_cache", 0)), 1)
    out = {"por_video": filas, "total_vs_verdad": {c: {k: f"{a}/{b}" for k, (a, b) in m.items()} for c, m in tot.items()},
           "segundos_ocr_total": seg}
    print(json.dumps(out["total_vs_verdad"], indent=1), out["segundos_ocr_total"])
    guardar("02_texto.json", out)


if __name__ == "__main__":
    if sys.argv[1:2] == ["extraer"]:
        extraer(sys.argv[2:])
    elif sys.argv[1:2] == ["medir"]:
        medir()
    else:
        print(__doc__)
