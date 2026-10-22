"""texto_en_video.py - mide con OCR (RapidOCR, sin Claude ni Gemini) el texto en pantalla de un video.

Uso (PYTHONUTF8=1; SOLO con `.venv-voz/Scripts/python.exe`: el python del sistema NO trae rapidocr_onnxruntime ni cv2):
    python scripts/verificar/texto_en_video.py <video> [--planos <json con "planos":[{t0,t1}]>]
                                               [--out <json>] [--fps 2] [--cache <json de OCR crudo>]

Salida JSON: {"subtitulo": {hay, y_centro, altura_fija, tramos[{t0,t1,y}], mayusculas, n_carteles, ...},
              "overlays": [{t0,t1,texto,caja,tipo}], "texto_de_imagen": [{t0,t1,texto,caja,motivo}]}
y una linea de resumen por stdout. --cache guarda/lee el OCR crudo (re-analizar sin repetir OCR).

Convencion (general, sin casos por video):
  subtitulo = texto continuo que cambia frase a frase; se reconoce por su ALTURA DE LETRA (la familia de
              carteles con mas segundos acumulados y varios carteles distintos).
  overlay   = texto de otra familia (otra altura de letra) o en otra zona que el subtitulo, que persiste
              >= MIN_OVERLAY_S mientras el subtitulo sigue cambiando.
  texto_de_imagen = texto pegado al contenido del plano: cubre casi todo un plano (empieza y termina con el
              corte) o reaparece identico en tramos separados (vuelve el mismo plano).
Fuera de alcance (OCR no lo ve): flechas, circulos, trazos sin texto; textos muy tenues.
"""
import argparse
import difflib
import json
import os
import sys
import time
from pathlib import Path

import cv2
import numpy as np

MIN_CONF = 0.5          # confianza minima de una linea de OCR
MIN_OVERLAY_S = 0.8     # un overlay persiste al menos esto
FIJA_TOL = 0.035        # |y - mediana| <= esto cuenta como "en su sitio"
FIJA_FRAC = 0.99        # altura_fija = inmovil: >= este % del tiempo-subtitulo esta en su sitio
CONVIVE_S = 1.0         # dos textos de la misma letra a >= 0,1 de altura que coinciden >= esto: composicion
COBERTURA_PLANO = False  # True: texto que cubre un plano entero = de la imagen (probado: tapa rotulos reales)
MAX_H_SUB = 0.08       # alto de letra maximo de un subtitulo (mas = titulo de placa / texto de imagen)
MAX_LINEAS = 3         # un subtitulo tiene a lo sumo 3 lineas (mas = bloque pegado a otro texto)
CENTRO_TOL = 0.15       # un cartel de subtitulo esta centrado en x (|xc - 0.5| <= esto)
ANCHO_MIN = 0.15        # y no es una palabra suelta (ancho minimo, fraccion del cuadro)
H_TOL = 0.28           # misma familia de letra si la altura difiere <= 28 %
MAX_ALTO = 960          # alto al que se reduce el cuadro para el OCR


def muestrear(video, fps, planos):
    cap = cv2.VideoCapture(str(video))
    vfps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    dur = n / vfps
    ts = set(round(i / fps, 3) for i in range(int(dur * fps)))
    for p in planos:
        m = (p["t0"] + p["t1"]) / 2
        if 0 <= m < dur:
            ts.add(round(m, 3))
    idx = sorted(set(min(n - 1, int(t * vfps)) for t in ts))
    want = set(idx)
    out = []
    i = 0
    while i <= idx[-1]:
        if not cap.grab():
            break
        if i in want:
            ok, fr = cap.retrieve()
            if ok:
                out.append((i / vfps, fr))
        i += 1
    cap.release()
    return out, dur


def ocr_video(video, fps, planos, cache):
    if cache and Path(cache).exists():
        d = json.load(open(cache, encoding="utf8"))
        return d["lineas"], d["dur"], d.get("seg", 0.0)
    from rapidocr_onnxruntime import RapidOCR
    # OCR_THREADS (lo fija `analizar_referencias.py`): 3 OCR en paralelo con TODOS los hilos cada uno se pisaban
    # (medido 02-10: jj4 de 35 s pasó a 290 s); con hilos repartidos cada uno rinde igual que solo.
    motor, dispositivo = None, "cpu"
    if os.environ.get("OCR_GPU", "1") != "0":
        # GPU (02-10): onnxruntime-gpu está instalado en `.venv-voz` y SÓLO ve CUDA si antes se importó torch (trae las
        # DLL de cuDNN/cuBLAS). Medido: 40 cuadros 8,5 s en CPU -> 2,7 s en GPU, MISMO texto en 40/40.
        try:
            import torch  # noqa: F401
            motor = RapidOCR(det_use_cuda=True, cls_use_cuda=True, rec_use_cuda=True)
            dispositivo = "gpu"
        except Exception:  # noqa: BLE001
            motor = None
    if motor is None:
        n_hilos = int(os.environ.get("OCR_THREADS", "0") or 0)
        motor = RapidOCR(intra_op_num_threads=n_hilos, inter_op_num_threads=1) if n_hilos else RapidOCR()
    print(f"[OCR en {dispositivo}]", file=sys.stderr)
    cuadros, dur = muestrear(video, fps, planos)
    lineas = []
    t_ocr = time.time()
    for t, fr in cuadros:
        h0, w0 = fr.shape[:2]
        if h0 > MAX_ALTO:
            fr = cv2.resize(fr, (int(w0 * MAX_ALTO / h0), MAX_ALTO), interpolation=cv2.INTER_AREA)
        h, w = fr.shape[:2]
        res, _ = motor(fr)
        for box, txt, sc in res or []:
            txt = txt.strip()
            if float(sc) < MIN_CONF or len(txt) < 2:
                continue
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]
            x0, x1, y0, y1 = min(xs) / w, max(xs) / w, min(ys) / h, max(ys) / h
            # contraste local: diferencia de luminancia dentro de la caja vs. anillo exterior (detecta sellos tenues)
            g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
            a, b, c, d = int(x0 * w), int(x1 * w), int(y0 * h), int(y1 * h)
            reg = g[c:d, a:b]
            con = float(np.percentile(reg, 90) - np.percentile(reg, 10)) if reg.size else 0.0
            lineas.append({"t": round(t, 3), "txt": txt, "sc": round(float(sc), 3),
                           "x0": round(x0, 4), "y0": round(y0, 4), "x1": round(x1, 4), "y1": round(y1, 4),
                           "con": round(con, 1)})
    seg = time.time() - t_ocr
    if cache:
        json.dump({"lineas": lineas, "dur": dur, "seg": seg}, open(cache, "w", encoding="utf8"), ensure_ascii=False)
    return lineas, dur, seg


def a_bloques(lineas):
    """Une las lineas de un mismo cuadro que forman un cartel (apiladas, solapadas en x)."""
    por_t = {}
    for l in lineas:
        por_t.setdefault(l["t"], []).append(l)
    out = []
    for t in sorted(por_t):
        ls = sorted(por_t[t], key=lambda l: (l["y0"] + l["y1"]) / 2)
        bl = []
        for l in ls:
            h = l["y1"] - l["y0"]
            for b in bl:
                gap = l["y0"] - b["y1"]
                sol = min(b["x1"], l["x1"]) - max(b["x0"], l["x0"])
                if gap < 0.8 * max(h, b["h"]) and sol > 0.3 * min(b["x1"] - b["x0"], l["x1"] - l["x0"]) \
                        and 0.75 < h / b["h"] < 1.33:
                    b["txt"] += " " + l["txt"]
                    b["x0"], b["x1"] = min(b["x0"], l["x0"]), max(b["x1"], l["x1"])
                    b["y1"] = max(b["y1"], l["y1"])
                    b["n"] += 1
                    b["hs"].append(h)
                    b["con"] = max(b["con"], l["con"])
                    break
            else:
                bl.append({"t": t, "txt": l["txt"], "x0": l["x0"], "x1": l["x1"], "y0": l["y0"], "y1": l["y1"],
                           "h": h, "n": 1, "hs": [h], "con": l["con"]})
        for b in bl:
            b["h"] = float(np.median(b["hs"]))
            out.append(b)
    return out


def norm(s):
    return "".join(ch for ch in s.upper() if ch.isalnum())


def a_tracks(bloques, paso):
    """Sigue cada cartel en el tiempo: mismo texto aproximado y misma zona."""
    tracks = []
    for b in sorted(bloques, key=lambda b: b["t"]):
        yc = (b["y0"] + b["y1"]) / 2
        nb = norm(b["txt"])
        mejor = None
        for tr in tracks:
            if b["t"] - tr["last"] > 2.2 * paso:
                continue
            if abs(yc - tr["yc"][-1]) > 0.06 or abs(((b["x0"] + b["x1"]) / 2) - tr["xc"][-1]) > 0.25:
                continue
            r = difflib.SequenceMatcher(None, nb, tr["nb"][-1]).ratio() if nb and tr["nb"][-1] else 0
            if r >= 0.6 and (mejor is None or r > mejor[0]):
                mejor = (r, tr)
        if mejor:
            tr = mejor[1]
        else:
            tr = {"obs": [], "yc": [], "xc": [], "nb": [], "last": b["t"], "txt": []}
            tracks.append(tr)
        tr["obs"].append(b)
        tr["yc"].append(yc)
        tr["xc"].append((b["x0"] + b["x1"]) / 2)
        tr["nb"].append(nb)
        tr["txt"].append(b["txt"])
        tr["last"] = b["t"]
    res = []
    for tr in tracks:
        ob = tr["obs"]
        txt = max(set(tr["txt"]), key=lambda s: (tr["txt"].count(s), len(s)))
        res.append({
            "t0": max(0.0, ob[0]["t"] - paso / 2), "t1": ob[-1]["t"] + paso / 2, "n": len(ob),
            "texto": txt, "nb": norm(txt),
            "y": float(np.median(tr["yc"])), "h": float(np.median([b["h"] / b["n"] if False else b["h"] for b in ob])),
            "x0": float(np.median([b["x0"] for b in ob])), "x1": float(np.median([b["x1"] for b in ob])),
            "y0": float(np.median([b["y0"] for b in ob])), "y1": float(np.median([b["y1"] for b in ob])),
            "con": float(np.median([b["con"] for b in ob])), "lineas": int(np.median([b["n"] for b in ob])),
            "ys_t": [(b["t"], (b["y0"] + b["y1"]) / 2) for b in ob],
        })
    return res


def familias(tracks):
    """Agrupa tracks por altura de letra; devuelve lista de familias (listas de tracks)."""
    fam = []
    for tr in sorted(tracks, key=lambda t: t["h"]):
        for f in fam:
            if abs(tr["h"] - f["h"]) / f["h"] <= H_TOL:
                f["tr"].append(tr)
                f["h"] = float(np.median([t["h"] for t in f["tr"]]))
                break
        else:
            fam.append({"h": tr["h"], "tr": [tr]})
    return fam


def zona_subtitulo(fam):
    """De la familia de letra, deja los carteles de la zona principal (pico de la altura ponderada por
    tiempo) y los que, estando en otra altura, no coinciden en el tiempo con ninguno de la zona
    principal (el subtitulo cambio de sitio). Un cartel de la misma letra en otra altura que SI coincide
    con la zona principal no es el subtitulo."""
    bins = np.zeros(26)
    for t in fam:
        bins[min(25, int(t["y"] / 0.04))] += t["t1"] - t["t0"]
    sm = np.convolve(bins, [1, 1, 1], mode="same")
    pico = (int(np.argmax(sm)) + 0.5) * 0.04
    prin = [t for t in fam if abs(t["y"] - pico) <= 0.06]
    ext = []
    for t in fam:
        if t in prin:
            continue
        solape = sum(max(0.0, min(t["t1"], p["t1"]) - max(t["t0"], p["t0"])) for p in prin)
        if solape < 0.3:
            ext.append(t)
    return prin + ext


def union_s(tr):
    """Segundos cubiertos por la union de los intervalos de los tracks."""
    tot, fin = 0.0, -1e9
    for t in sorted(tr, key=lambda t: t["t0"]):
        a = max(t["t0"], fin)
        if t["t1"] > a:
            tot += t["t1"] - a
            fin = t["t1"]
    return tot


def elegir_subtitulo(tracks):
    """El subtitulo es texto CENTRADO en x que va cambiando de a uno: se busca la banda vertical con mas
    segundos cubiertos por carteles centrados y varios textos distintos (el texto de las laminas es
    disperso, concurrente o fijo = 1 solo texto). Luego se toman los carteles centrados de la misma
    altura de letra."""
    cen = [t for t in tracks if abs((t["x0"] + t["x1"]) / 2 - 0.5) <= CENTRO_TOL and t["x1"] - t["x0"] >= ANCHO_MIN
           and t["lineas"] <= MAX_LINEAS and t["h"] <= MAX_H_SUB]
    if not cen:
        return None, []
    bins = {}
    for t in cen:
        bins.setdefault(min(25, int(t["y"] / 0.04)), []).append(t)
    mejor = None
    for b in range(26):
        grp = [t for k in (b - 1, b, b + 1) for t in bins.get(k, [])]
        if not grp:
            continue
        distintos = len(set(t["nb"] for t in grp))
        sc = union_s(grp) * min(1.0, distintos / 5)
        if mejor is None or sc > mejor[0]:
            mejor = (sc, grp)
    grp = mejor[1]
    h = float(np.median([t["h"] for t in grp]))
    fam = [t for t in cen if abs(t["h"] - h) / h <= H_TOL]
    # el subtitulo es UN cartel a la vez: textos de la misma letra que conviven >= 1 s en otra altura
    # son una composicion (placa, lamina), no subtitulo
    def convive(a, b):
        return min(a["t1"], b["t1"]) - max(a["t0"], b["t0"]) >= CONVIVE_S and abs(a["y"] - b["y"]) >= 0.1
    fam = [t for t in fam if not any(convive(t, u) for u in fam if u is not t)]
    if not fam:
        return None, []
    return {"h": h, "tr": fam}, zona_subtitulo(fam)


def cambios_en(tracks_sub, t0, t1):
    return sum(1 for t in tracks_sub if t0 - 0.01 <= t["t0"] <= t1 + 0.01)


def analizar(lineas, dur, planos, paso):
    bloques = a_bloques(lineas)
    tracks = a_tracks(bloques, paso)
    # ruido: un track de 1 sola observacion no cuenta como overlay, pero si como cartel breve de subtitulo
    # el texto de una PLACA (endcard / lamina grafica: plano quien=placa) es texto de imagen, no overlay
    placas = [p for p in planos if p.get("quien") == "placa"]
    en_placa = [t for t in tracks if any(p["t0"] - 0.3 <= (t["t0"] + t["t1"]) / 2 <= p["t1"] + 0.3 for p in placas)]
    tracks = [t for t in tracks if t not in en_placa]
    fams = familias(tracks)
    if not fams:
        return {"subtitulo": {"hay": False, "y_centro": None, "altura_fija": None, "tramos": [],
                              "mayusculas": None, "n_carteles": 0}, "overlays": [], "texto_de_imagen": []}

    sub_f, sub = elegir_subtitulo(tracks)
    if sub_f is None:
        return {"subtitulo": {"hay": False, "y_centro": None, "altura_fija": None, "tramos": [],
                              "mayusculas": None, "n_carteles": 0}, "overlays": [], "texto_de_imagen": []}
    # --- subtitulo
    ys, ws = [], []
    for t in sub:
        ys.append(t["y"])
        ws.append(t["t1"] - t["t0"])
    y_med = float(np.median(ys))
    # mediana ponderada por tiempo
    o = np.argsort(ys)
    cw = np.cumsum(np.array(ws)[o])
    y_med = float(np.array(ys)[o][np.searchsorted(cw, cw[-1] / 2)])
    en_sitio = sum(w for y, w in zip(ys, ws) if abs(y - y_med) <= FIJA_TOL)
    frac = en_sitio / sum(ws)
    # tramos: fusiona carteles consecutivos con y parecida
    tramos = []
    for t in sorted(sub, key=lambda t: t["t0"]):
        if tramos and abs(tramos[-1]["_ys"][-1] - t["y"]) <= FIJA_TOL and t["t0"] - tramos[-1]["t1"] < 2.5:
            tramos[-1]["t1"] = t["t1"]
            tramos[-1]["_ys"].append(t["y"])
        else:
            tramos.append({"t0": t["t0"], "t1": t["t1"], "_ys": [t["y"]]})
    tramos = [{"t0": round(x["t0"], 2), "t1": round(x["t1"], 2), "y": round(float(np.median(x["_ys"])), 3)}
              for x in tramos]
    letras = [c for t in sub for c in t["texto"] if c.isalpha()]
    mayus = sum(c.isupper() for c in letras) / max(1, len(letras))
    sub_json = {"hay": True, "y_centro": round(y_med, 3), "altura_fija": bool(frac >= FIJA_FRAC),
                "frac_en_sitio": round(frac, 3), "tramos": tramos, "mayusculas": bool(mayus >= 0.8),
                "prop_mayusculas": round(mayus, 3), "n_carteles": len(sub), "h_letra": round(sub_f["h"], 4)}

    # --- overlays / texto de imagen: tracks que NO son del subtitulo
    otros = [t for t in tracks if t not in sub and (t["t1"] - t["t0"]) >= MIN_OVERLAY_S and t["n"] >= 2
             and texto_valido(t["texto"])]
    # tracks de la familia del subtitulo en otra zona tambien cuentan como candidatos (pastillas)
    for t in sub:
        if abs(t["y"] - y_med) > 0.12 and (t["t1"] - t["t0"]) >= MIN_OVERLAY_S and t["n"] >= 2 \
                and cambios_en(sub, t["t0"], t["t1"]) >= 1 and t not in otros:
            pass  # carteles de subtitulo movidos de sitio: se quedan como subtitulo
    pl = sorted(planos, key=lambda p: p["t0"])
    overlays, imagen = [], []
    for t in sorted(otros, key=lambda t: t["t0"]):
        d = t["t1"] - t["t0"]
        # el subtitulo debe seguir cambiando mientras persiste (si no, es parte de la imagen/placa)
        sigue = cambios_en(sub, t["t0"], t["t1"]) >= 1
        motivo = None
        for p in pl:
            cubre = (min(t["t1"], p["t1"]) - max(t["t0"], p["t0"])) / max(1e-6, p["t1"] - p["t0"])
            if COBERTURA_PLANO and cubre >= 0.7 and abs(t["t0"] - p["t0"]) <= 0.6 and abs(t["t1"] - p["t1"]) <= 0.6:
                motivo = "cubre un plano entero"
                break
        if motivo is None:
            rep = [u for u in tracks if u is not t and u["nb"] and
                   difflib.SequenceMatcher(None, u["nb"], t["nb"]).ratio() >= 0.8 and
                   (u["t0"] > t["t1"] + 1.0 or u["t1"] < t["t0"] - 1.0)]
            if rep:
                motivo = "reaparece en otro tramo"
        if motivo is None and not sigue:
            motivo = "el subtitulo no cambia mientras persiste"
        e = {"t0": round(t["t0"], 2), "t1": round(t["t1"], 2), "texto": t["texto"],
             "caja": [round(t["x0"], 3), round(t["y0"], 3), round(t["x1"], 3), round(t["y1"], 3)]}
        if motivo:
            e["motivo"] = motivo
            imagen.append(e)
        else:
            e["tipo"] = tipo_de(t)
            e["contraste"] = round(t["con"], 1)
            overlays.append(e)
    for t in en_placa:
        imagen.append({"t0": round(t["t0"], 2), "t1": round(t["t1"], 2), "texto": t["texto"],
                       "caja": [round(t["x0"], 3), round(t["y0"], 3), round(t["x1"], 3), round(t["y1"], 3)],
                       "motivo": "dentro de una placa"})
    return {"subtitulo": sub_json, "overlays": overlays, "texto_de_imagen": imagen}


def texto_valido(s):
    """Ruido del OCR: al menos 4 letras y casi todas latinas (descarta ideogramas y basura de 1-3 letras)."""
    letras = [c for c in s if c.isalpha()]
    return len(letras) >= 4 and sum(ord(c) < 0x250 for c in letras) / len(letras) >= 0.9


def tipo_de(t):
    """Etiqueta orientativa del overlay con texto (el OCR no ve la forma del soporte)."""
    w = t["x1"] - t["x0"]
    if t["con"] < 60 and (t["x1"] - t["x0"]) < 0.3:
        return "sello"
    if ("!" in t["texto"] or "¡" in t["texto"]) and w > 0.3:
        return "globo"
    return "rotulo"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--planos")
    ap.add_argument("--out")
    ap.add_argument("--fps", type=float, default=2.0)
    ap.add_argument("--cache")
    a = ap.parse_args()
    planos = []
    if a.planos:
        d = json.load(open(a.planos, encoding="utf8"))
        planos = d["planos"] if isinstance(d, dict) else d
    t0 = time.time()
    lineas, dur, seg = ocr_video(a.video, a.fps, planos, a.cache)
    res = analizar(lineas, dur, planos, 1.0 / a.fps)
    res["_meta"] = {"dur_s": round(dur, 1), "seg_ocr": round(seg, 1), "fps": a.fps}
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        json.dump(res, open(a.out, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    s = res["subtitulo"]
    print(f"{Path(a.video).name}: sub y={s.get('y_centro')} fija={s.get('altura_fija')} may={s.get('mayusculas')} "
          f"| overlays={len(res['overlays'])} texto_de_imagen={len(res['texto_de_imagen'])} "
          f"| {time.time() - t0:.0f}s para {dur:.0f}s de video")


if __name__ == "__main__":
    sys.exit(main())
