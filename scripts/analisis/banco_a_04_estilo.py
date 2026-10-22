# -*- coding: utf-8 -*-
"""Banco A.4 — estilo del subtítulo SIN modelo de visión: se mide sobre las cajas del OCR (cache de 2 fps) y los cuadros.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_a_04_estilo.py [--solo R68-jj5] [--detalle]

Entrada: OCR cacheado (_paso-A/_ocr) -> cartel de subtítulo = `texto_en_video.elegir_subtitulo` (si no hay, los carteles con
texto válido: así entran los rótulos de un video sin voz). Por cada cartel muestreado se recorta su caja del cuadro y se mide:
  anillo   banda alrededor del texto (0,25 de alto de letra): fracción de píxeles dentro de ±14 de luminancia de su mediana
           (uniforme = «caja» detrás) y cuánto cambia su luminancia mediana ENTRE muestras (una caja es constante; el video no)
  texto    por Otsu en la caja: clúster minoritario = trazo; su luminancia vs la del fondo (oscuro sobre claro = caja blanca)
  sat      fracción de píxeles muy saturados (S>=130, V>=130) dentro de la caja del texto; su tono -> color de la caja
  karaoke  el centroide x de los píxeles saturados SE MUEVE entre observaciones del MISMO texto (caja que salta de palabra)
  contorno trazo claro: (luminancia media del anillo lejano 4-7 px) - (anillo cercano 1-2 px); > 25 = borde oscuro (contorno);
           menor = sombra suave o nada
  mayus    proporción de mayúsculas del OCR >= 0,8
Mapa al vocabulario de la verdad (estilo): caja_blanca_texto_negro · mayus_caja_color_por_palabra · blanco_sin_caja ·
blanco_contorno_sin_caja (los únicos 4 valores que usa la verdad de R68; si aparece otro estilo hay que agregarlo).
Salida: analisis/verdad-referencias/_banco/A/04_estilo.json
"""
import sys
import time

import cv2
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_a_comun import REFS, guardar, ocr_cache, video, verdad  # noqa: E402
import texto_en_video as tev  # noqa: E402

MAX_MUESTRAS = 70
TOL_ANILLO = 14

UMBRAL = {"caja_frac": 0.60, "sat_frac": 0.04, "karaoke_mov_x": 0.12, "contorno_delta": 0.5, "mayus": 0.80}


def nombre_color(h_deg, s, v):
    if s < 40 and v > 200:
        return "blanco"
    if s < 40 and v < 60:
        return "negro"
    if h_deg < 10 or h_deg >= 345:
        return "rojo"
    if h_deg < 38:
        return "naranja"
    if h_deg < 70:
        return "amarillo"
    if h_deg < 170:
        return "verde"
    if h_deg < 260:
        return "azul"
    return "violeta/rosa"


def elegir_carteles(lineas, dur):
    bl = tev.a_bloques(lineas)
    tr = tev.a_tracks(bl, 0.5)
    sf, sub = tev.elegir_subtitulo(tr)
    origen = "subtitulo"
    if sf is None:     # sin subtítulo hablado (rótulos): los carteles de texto válido
        sub = [t for t in tr if tev.texto_valido(t["texto"]) and t["h"] <= 0.12]
        origen = "carteles_validos"
    return sub, origen


def muestras_de(sub):
    obs = []
    for t in sub:
        for tt, _ in t["ys_t"]:      # un track = el mismo cartel visto en varios cuadros; caja = mediana del track
            obs.append((tt, {"t": tt, "x0": t["x0"], "y0": t["y0"], "x1": t["x1"], "y1": t["y1"], "h": t["h"], "txt": t["texto"]}, t))
    obs.sort(key=lambda x: x[0])
    if len(obs) > MAX_MUESTRAS:
        idx = np.linspace(0, len(obs) - 1, MAX_MUESTRAS).astype(int)
        obs = [obs[i] for i in idx]
    return obs


def leer_cuadros(v, tiempos):
    cap = cv2.VideoCapture(str(v))
    vfps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    want = {min(n - 1, int(t * vfps)): t for t in tiempos}
    out, i = {}, 0
    ult = max(want)
    while i <= ult:
        if not cap.grab():
            break
        if i in want:
            ok, fr = cap.retrieve()
            if ok:
                out[round(want[i], 3)] = fr
        i += 1
    cap.release()
    return out


def medir_cartel(fr, o, hline_px):
    """Medidas de un cartel en un cuadro. Devuelve dict o None."""
    H, W = fr.shape[:2]
    x0, y0, x1, y1 = int(o["x0"] * W), int(o["y0"] * H), int(o["x1"] * W), int(o["y1"] * H)
    pad = max(3, int(0.25 * hline_px))
    px0, py0, px1, py1 = max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)
    if x1 - x0 < 8 or y1 - y0 < 6:
        return None
    gris = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
    # anillo = caja con padding menos caja del texto
    m = np.zeros((H, W), bool)
    m[py0:py1, px0:px1] = True
    m[y0:y1, x0:x1] = False
    anillo = gris[m]
    if anillo.size < 50:
        return None
    med = float(np.median(anillo))
    uniforme = float((np.abs(anillo.astype(np.int16) - med) <= TOL_ANILLO).mean())
    # texto: Otsu dentro de la caja del texto
    reg = gris[y0:y1, x0:x1]
    th, bw = cv2.threshold(reg, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    claro = bw > 0
    minor = claro if claro.mean() < 0.5 else ~claro
    lum_trazo = float(reg[minor].mean()) if minor.any() else float(reg.mean())
    lum_fondo = float(reg[~minor].mean()) if (~minor).any() else float(reg.mean())
    # saturación (caja de color / karaoke)
    hs = hsv[y0:y1, x0:x1]
    sat = (hs[..., 1] >= 130) & (hs[..., 2] >= 130)
    sat_frac = float(sat.mean())
    cx = float(np.nonzero(sat)[1].mean() / max(1, x1 - x0)) if sat.sum() > 15 else None
    col = None
    hh = None
    if sat.sum() > 15:
        # tono circular (0-360): el rojo cruza el 0, así que se promedia en seno/coseno
        # el tono de la CAJA = pico del histograma de tono (10°) de los píxeles saturados (no el promedio: piel o fondo
        # saturado en la misma caja de texto lo corría)
        hg = np.bincount((hs[..., 0][sat].astype(int) * 2 // 10) % 36, minlength=36)
        hg3 = hg + np.roll(hg, 1) + np.roll(hg, -1)
        hh = float((int(np.argmax(hg3)) * 10 + 5) % 360)
        col = nombre_color(hh, float(np.median(hs[..., 1][sat])), float(np.median(hs[..., 2][sat])))
    # contorno: sólo si hay trazo CLARO (blanco): borde oscuro pegado al trazo
    # contorno: ¿hay un borde OSCURO pegado al trazo claro? anillo cercano (2-4 px del trazo) vs lejano (8-12 px). Una sombra
    # suave oscurece poco el anillo cercano; un contorno lo deja casi negro. Sólo cuenta si el anillo lejano NO es oscuro de
    # por sí (sobre fondo negro no hay evidencia).
    contorno = None
    far_lum = None
    claro_px = reg >= max(200.0, th)
    if claro_px.sum() > 20 and lum_trazo > lum_fondo:
        big = np.zeros((H, W), np.uint8)
        big[y0:y1, x0:x1] = claro_px.astype(np.uint8)
        el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
        d1, d4, d8, d12 = (cv2.dilate(big, el(r)) for r in (1, 4, 8, 12))
        cerca = (d4 > 0) & (d1 == 0)
        lejos = (d12 > 0) & (d8 == 0)
        if cerca.sum() > 20 and lejos.sum() > 20:
            far_lum = float(gris[lejos].mean())
            contorno = float((gris[cerca] < 45).mean())
    return {"anillo_unif": uniforme, "anillo_lum": med, "trazo_oscuro": bool(lum_trazo < lum_fondo), "lum_trazo": lum_trazo,
            "lum_fondo": lum_fondo, "sat_frac": sat_frac, "cx_sat": cx, "color_sat": col, "hue": hh, "contorno_delta": contorno,
            "far_lum": far_lum}


def color_anillo(fr, o):
    H, W = fr.shape[:2]
    x0, y0, x1, y1 = int(o["x0"] * W), int(o["y0"] * H), int(o["x1"] * W), int(o["y1"] * H)
    pad = max(3, int(0.25 * (y1 - y0)))
    px0, py0 = max(0, x0 - pad), max(0, y0 - pad)
    hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
    m = np.zeros((H, W), bool)
    m[py0:min(H, y1 + pad), px0:min(W, x1 + pad)] = True
    m[y0:y1, x0:x1] = False
    p = np.median(hsv[m].reshape(-1, 3), axis=0)
    return nombre_color(float(p[0]) * 2, float(p[1]), float(p[2]))


FUENTE_OCR = "cache"      # cache = _paso-A/_ocr · rapid_full | windows = salida de banco_a_02_texto.py extraer


def cargar_ocr(ref):
    if FUENTE_OCR == "cache":
        return ocr_cache(ref)
    import json
    from banco_a_comun import SALIDA
    return json.loads((SALIDA / "_texto" / f"{FUENTE_OCR}_{ref}.json").read_text(encoding="utf8"))


def estilo_de(ref, detalle=False):
    c = cargar_ocr(ref)
    return estilo_de_lineas(c["lineas"], video(ref))


def estilo_de_lineas(lineas, vpath):
    """Estilo del subtítulo desde las LÍNEAS de OCR (`texto_en_video`: t, txt, x0..y1, con) y el video: sin verdad ni rutas de R68
    (la usa `scripts/analisis/sin_gemini.py` con OCR sólo en VENTANAS alrededor del subtítulo: 7/7 igual que con el OCR
    completo a 2 fps, medido el 02-10 sobre R68)."""
    t0 = time.perf_counter()
    sub, origen = elegir_carteles(lineas, None)
    obs = muestras_de(sub)
    letras = [ch for t in sub for ch in t["texto"] if ch.isalpha()]
    mayus = sum(ch.isupper() for ch in letras) / max(1, len(letras))
    fr = leer_cuadros(vpath, [x[0] for x in obs]) if obs else {}
    med = []
    por_track = {}
    anillos = []
    for t, o, tr in obs:
        f = fr.get(round(t, 3))
        if f is None:
            continue
        r = medir_cartel(f, o, o["h"] * f.shape[0])
        if r is None:
            continue
        med.append(r)
        por_track.setdefault(id(tr), []).append(r)
        anillos.append(color_anillo(f, o))
    if not med:
        return {"estilo": None, "motivo": "sin muestras", "origen": origen}
    mm = lambda k: float(np.median([m[k] for m in med if m[k] is not None])) if any(m[k] is not None for m in med) else None
    anillo_unif = mm("anillo_unif")
    cambia = float(np.std([m["anillo_lum"] for m in med]))
    # caja detrás: en la mayoría de las muestras el texto es OSCURO sobre un anillo claro-uniforme (no un fondo de video)
    caja_frac = float(np.mean([m["trazo_oscuro"] and m["anillo_unif"] >= 0.5 for m in med]))
    trazo_osc = caja_frac
    sat_frac = mm("sat_frac")
    # contorno: sólo muestras con anillo lejano no oscuro (hay evidencia)
    cs = [m["contorno_delta"] for m in med if m["contorno_delta"] is not None and m["far_lum"] is not None and m["far_lum"] > 70]
    contorno = float(np.median(cs)) if len(cs) >= 3 else None
    sat_pres = float(np.mean([m["sat_frac"] >= 0.03 for m in med]))
    # karaoke: la posición x de lo saturado cambia entre observaciones de un MISMO cartel
    mov = []
    for tr in por_track.values():
        xs = [m["cx_sat"] for m in tr if m["cx_sat"] is not None]
        if len(xs) >= 2:
            mov.append(max(xs) - min(xs))
    mov_x = float(np.median(mov)) if mov else 0.0
    color_sat = max(set(m["color_sat"] for m in med if m["color_sat"]), key=[m["color_sat"] for m in med].count) if any(m["color_sat"] for m in med) else None
    color_anillo_mod = max(set(anillos), key=anillos.count)
    es_caja_fija = caja_frac >= UMBRAL["caja_frac"]
    hues = [m["hue"] for m in med if m["hue"] is not None and m["sat_frac"] >= 0.03]
    if hues:      # consistencia = dispersión circular del tono (la caja de un karaoke es siempre del mismo color)
        a_ = np.radians(hues)
        R = float(np.hypot(np.sin(a_).mean(), np.cos(a_).mean()))
        hue_med = float(np.degrees(np.arctan2(np.sin(a_).mean(), np.cos(a_).mean())) % 360)
        hue_sd = float(np.degrees(np.sqrt(-2 * np.log(max(R, 1e-6)))))
        dist = [abs((h - hue_med + 180) % 360 - 180) for h in hues]
        hue_sd = float(np.percentile(dist, 70))      # el 70 % de las muestras a esta distancia del tono mediano
    else:
        hue_med = hue_sd = None
    color_consistente = bool(hues) and hue_sd <= 20.0
    es_karaoke = (sat_frac is not None and sat_frac >= UMBRAL["sat_frac"] and mov_x >= UMBRAL["karaoke_mov_x"]
                  and sat_pres >= 0.7 and color_consistente)
    if es_caja_fija:
        estilo, color = "caja_blanca_texto_negro" if color_anillo_mod == "blanco" else f"caja_{color_anillo_mod}_texto_oscuro", color_anillo_mod
    elif es_karaoke:
        estilo, color = "mayus_caja_color_por_palabra" if mayus >= UMBRAL["mayus"] else "caja_color_por_palabra", color_sat
    elif contorno is not None and contorno >= UMBRAL["contorno_delta"]:
        estilo, color = "blanco_contorno_sin_caja", None
    else:
        estilo, color = "blanco_sin_caja", None
    out = {"estilo": estilo, "color_caja": color, "karaoke": bool(es_karaoke), "mayusculas": bool(mayus >= UMBRAL["mayus"]),
           "origen": origen, "n_muestras": len(med),
           "medidas": {"caja_frac": round(caja_frac, 2), "sat_frac": round(sat_frac or 0, 3), "sat_presente": round(sat_pres, 2),
                       "mov_x_sat": round(mov_x, 3), "color_consistente": color_consistente,
                       "hue_med": None if hue_med is None else round(hue_med, 1), "hue_sd": None if hue_sd is None else round(hue_sd, 1),
                       "contorno_cerca_oscuro": None if contorno is None else round(contorno, 2), "n_contorno": len(cs),
                       "prop_mayus": round(mayus, 3), "color_sat": color_sat, "color_anillo": color_anillo_mod},
           "seg": round(time.perf_counter() - t0, 1)}
    return out


def main():
    a = sys.argv[1:]
    global FUENTE_OCR
    refs = [a[a.index("--solo") + 1]] if "--solo" in a else REFS
    if "--ocr" in a:
        FUENTE_OCR = a[a.index("--ocr") + 1]
    res = {}
    ok = ok_k = ok_m = ok_c = n = 0
    for ref in refs:
        r = estilo_de(ref)
        v = verdad(ref)["subtitulo"]
        r["verdad"] = {k: v.get(k) for k in ("estilo", "color_caja", "karaoke", "mayusculas")}
        r["ok_estilo"] = r["estilo"] == v["estilo"]
        r["ok_karaoke"] = r.get("karaoke") == v["karaoke"]
        r["ok_mayusculas"] = r.get("mayusculas") == v["mayusculas"]
        r["ok_color_caja"] = r.get("color_caja") == v["color_caja"]
        n += 1
        ok += r["ok_estilo"]
        ok_k += r["ok_karaoke"]
        ok_m += r["ok_mayusculas"]
        ok_c += r["ok_color_caja"]
        res[ref] = r
        print(ref, r["estilo"], "| verdad:", v["estilo"], "|", r.get("medidas"), r.get("seg"), flush=True)
    res["_resumen"] = {"estilo": f"{ok}/{n}", "karaoke": f"{ok_k}/{n}", "mayusculas": f"{ok_m}/{n}", "color_caja": f"{ok_c}/{n}",
                       "segundos_total": round(sum(r.get("seg", 0) for k, r in res.items() if k != "_resumen"), 1), "umbrales": UMBRAL}
    print(res["_resumen"])
    guardar("04_estilo.json" if FUENTE_OCR == "cache" else f"04_estilo_{FUENTE_OCR}.json", res)


if __name__ == "__main__":
    main()
