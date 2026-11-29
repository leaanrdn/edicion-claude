# -*- coding: utf-8 -*-
"""camara_plano.py — MOVIMIENTO DE CÁMARA de un plano (29-11, Leandro: en las réplicas el movimiento de la ref no
llegaba al Veo; todo salía «Handheld shot.» / «Push in.»). CPU, sin API, sin Claude.

Método: cuadros SEGUIDOS (≤15 fps, 360 px de ancho, gris) de [t0, t1] sin 0,1 s de cada borde; por par de cuadros,
puntos del FONDO (la persona sale con la caja de YOLOv8n-pose del repo, unión de 1.º/medio/último cuadro) → flujo LK
+ `estimateAffinePartial2D` RANSAC (`medir_zoom_apertura._par`, la misma función del zoom de apertura) → desplazamiento
del CENTRO del cuadro (dx, dy) y escala. Con eso:
  trayectoria neta X / Y (fracción del ancho) y zoom neto Z (log de la escala), con su CONSTANCIA (|neto| / Σ|paso|)
  temblor = RMS del paso menos su media móvil (alta frecuencia) · deriva = desvío de la trayectoria a su recta
Tipos: estatica · paneo_izq / paneo_der · tilt_arriba / tilt_abajo · push_in / pull_back · handheld.
  dirección = neto grande + rápido + constante (la mayor gana; un paneo con temblor sigue siendo paneo, `temblor: true`)
  handheld  = sin dirección pero temblor o deriva sobre el umbral · estatica = todo chico.
TRACKING queda FUERA: con un afín 2D un travelling lateral mide igual que un paneo (distinguirlo pide paralaje
fondo-vs-sujeto, que no es fiable acá) → sale como paneo.
`seguro: false` (el brief usa la apertura de siempre): plano < 0,5 s, fondo sin textura / sin puntos (placa lisa), la
persona llena el cuadro (fondo < 12 %: se mide con todos los puntos y la cabeza que se mueve puede pasar por cámara),
composición pip / split / insert (el movimiento es de la composición, no se mide).
`veo` = la apertura del prompt de Veo para ese tipo (sólo si `seguro`): estatica → «Locked-off tripod shot.»
(29-11, Leandro; «Static camera» sigue PROHIBIDO) · «Pan left/right.» · «Tilt up/down.» · «Push in.» · «Pull back.» ·
«Handheld shot.».

Uso:  python -P scripts/analisis/camara_plano.py <video> [t0 t1] [--json]        un tramo (sin t0/t1 = todo el video)
      python -P scripts/analisis/camara_plano.py <Downloads/TANDA> [refs…]        tabla por plano de cada ref (usa/escribe
                                                                                   la caché `_work_sin_gemini/<ref>/camara.json`)
En código: medir(video, t0, t1) -> dict · por_planos(video, planos, work=None) -> [dict] (con caché; lo usa
`scripts/verificar/planos_a_cuadros.py`) · `shot_analysis.camera_movement` (skill analizar-anuncio) también llama acá.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
import medir_zoom_apertura as MZ  # noqa: E402  (_par: LK + afín RANSAC, la misma medida del zoom de apertura)

VERSION = 5                   # 2 = margen handheld/estática · 3-4 = corte interno · 5 = salto de encuadre + tramos
CORTE_RES = 20.0              # corte interno: residuo tras el afín > máx(4 × mediana, mediana + 20 niveles de gris)
CORTE_MAG, CORTE_MAG_X = 0.08, 8.0   # … o paso de un par > máx(8 × mediana, 8 % del ancho)
MISMA_INL, MISMA_FRAC = 25, 0.10    # candidato a corte con ≥ 25 inliers ORB y ≥ 10 % de los matches = misma toma
BORDE_CORTE = 0.35           # s: corte a menos de esto de una punta = límite corrido (se recorta, no es corte interno)
AN = 360                      # ancho de análisis (px)
FPS_MAX = 15.0
BORDE = 0.10                  # s que se ignoran en cada punta (transiciones, aperturas)
MIN_DUR = 0.5                 # s: plano más corto → seguro false
MIN_INL = 0.5                 # inliers / puntos para que el par valga
MIN_VALIDOS = 0.6             # fracción de pares válidos
FONDO_MIN = 0.12              # fracción del cuadro fuera de la persona para medir sólo el fondo
T_PAN, V_PAN = 0.06, 0.03     # neto (fracción del ancho) y velocidad (/s) para paneo/tilt
T_ZOOM, V_ZOOM = math.log(1.04), math.log(1.02)   # zoom neto y por segundo
CONS = 0.6                    # constancia mínima de una dirección
J_HF = 0.0015                 # temblor: RMS por cuadro (fracción del ancho, a 15 fps) ≈ 0,5 px a 360
J_DERIVA = 0.006              # deriva: desvío de la trayectoria a su recta (fracción del ancho)
COMPUESTOS = ("pip", "split_h", "split_v", "insert")
VEO = {"estatica": "Locked-off tripod shot.", "paneo_izq": "Pan left.", "paneo_der": "Pan right.",
       "tilt_arriba": "Tilt up.", "tilt_abajo": "Tilt down.", "push_in": "Push in.", "pull_back": "Pull back.",
       "handheld": "Handheld shot."}

_YOLO = []


# ------------------------------------------------------------------------------------------------ decodificación
def _dims(video):
    cap = cv2.VideoCapture(str(video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    W, H = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap.release()
    if not W or not H:
        raise RuntimeError(f"no se lee el video: {video}")
    return fps, W, H


def _stream(video, t0=0.0, t1=None):
    """Genera (t, gris AN×AH) a ≤15 fps desde t0 hasta t1 (None = fin). Una sola decodificación, en streaming."""
    fps, W, H = _dims(video)
    F = min(fps, FPS_MAX)
    AH = max(2, int(round(AN * H / W / 2)) * 2)
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(t0, 0):.3f}", "-i", str(video)]
    if t1 is not None:
        cmd += ["-t", f"{max(t1 - t0, 0.05):.3f}"]
    cmd += ["-an", "-vf", f"fps={F},scale={AN}:{AH}:flags=area,format=gray", "-f", "rawvideo", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=AN * AH * 4,
                         creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    n, i = AN * AH, 0
    try:
        while True:
            b = p.stdout.read(n)
            if len(b) < n:
                break
            yield F, max(t0, 0) + i / F, np.frombuffer(b, np.uint8).reshape(AH, AN)
            i += 1
    finally:
        p.stdout.close()
        p.wait()


# ------------------------------------------------------------------------------------------------ persona
def _yolo():
    if not _YOLO:
        try:
            from ultralytics import YOLO
            _YOLO.append(YOLO(str(RAIZ / "yolov8n-pose.pt")))
        except Exception:  # noqa: BLE001 — sin YOLO se mide con todos los puntos (RANSAC toma el movimiento mayoritario)
            _YOLO.append(None)
    return _YOLO[0]


def mascara_fondo(cuadros):
    """u8 255 = fondo (fuera de toda persona en 1.º/medio/último cuadro, caja +6 %) o None si no hay YOLO/persona."""
    y = _yolo()
    if y is None:
        return None
    h, w = cuadros[0].shape
    m = np.full((h, w), 255, np.uint8)
    hay = False
    for g in (cuadros[0], cuadros[len(cuadros) // 2], cuadros[-1]):
        try:
            r = y(cv2.cvtColor(g, cv2.COLOR_GRAY2BGR), verbose=False, conf=0.3, device="cpu")[0]
        except Exception:  # noqa: BLE001
            return None
        for x1, y1, x2, y2 in r.boxes.xyxy.cpu().numpy():
            ex, ey = 0.06 * (x2 - x1), 0.06 * (y2 - y1)
            m[max(0, int(y1 - ey)):int(y2 + ey) + 1, max(0, int(x1 - ex)):int(x2 + ex) + 1] = 0
            hay = True
    return m if hay else None


# ------------------------------------------------------------------------------------------------ medida
def _residuo(a, b, s=1.0, tx=0.0, ty=0.0):
    """Diferencia media (niveles de gris) entre `a` llevado por el afín medido y `b`, en el 80 % central: un par de
    la MISMA toma queda chico aunque la cámara se mueva; un par que cruza un corte queda enorme."""
    h, w = a.shape
    wa = cv2.warpAffine(a, np.float32([[s, 0, tx], [0, s, ty]]), (w, h), borderMode=cv2.BORDER_REPLICATE)
    y0, y1, x0, x1 = h // 10, h - h // 10, w // 10, w - w // 10
    return float(np.mean(cv2.absdiff(wa[y0:y1, x0:x1], b[y0:y1, x0:x1])))


def _pasos(cuadros, mask):
    """-> (pasos [(dx, dy, log s) | None], residuos [float], w)."""
    h, w = cuadros[0].shape
    cx, cy = w / 2, h / 2
    out, res = [], []
    for a, b in zip(cuadros[:-1], cuadros[1:]):
        r = MZ._par(a, b, mask)
        if r is None or r[5] < MIN_INL * r[6]:
            out.append(None)
            res.append(_residuo(a, b))
            continue
        s, tx, ty = r[0], r[1], r[2]
        # desplazamiento del CENTRO del cuadro (el afín parcial pone la traslación en el origen)
        out.append(((s - 1) * cx + tx, (s - 1) * cy + ty, math.log(max(s, 1e-6))))
        res.append(_residuo(a, b, s, tx, ty))
    return out, res, w


def _cortes(pasos, res, w):
    """Índices de par que son un CORTE INTERNO (29-11, O03 p2: 3 tomas pegadas que limites_plano no separó y se
    midieron como tilt): el residuo tras el afín se dispara frente al resto del plano, o el paso de un solo par es
    desproporcionado frente a la mediana (ninguna cámara salta así entre dos cuadros seguidos)."""
    r = np.array(res, float)
    base = float(np.median(r)) if len(r) else 0.0
    mag = np.array([math.hypot(p[0], p[1]) / w + abs(p[2]) if p is not None else 0.0 for p in pasos])
    mbase = float(np.median(mag[mag > 0])) if (mag > 0).any() else 0.0
    out = []
    for i in range(len(pasos)):
        if r[i] > max(4 * base, base + CORTE_RES) or mag[i] > max(CORTE_MAG_X * mbase, CORTE_MAG):
            out.append(i)
    return out


_ORB = []


def _misma_escena(a, b):
    """Paso (dx, dy, log s) del centro si `a` y `b` comparten contenido (ORB, invariante a escala, + afín RANSAC con
    ≥ MISMA_INL inliers y ≥ MISMA_FRAC de los matches); None si no hay contenido común (= corte de verdad).
    Medido en O03 p2: salto de encuadre 8,93 s → 80/492 inliers · corte 10,47 s → 4/356."""
    if not _ORB:
        _ORB.append((cv2.ORB_create(1500, scaleFactor=1.2, nlevels=8), cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)))
    orb, bf = _ORB[0]
    ka, da = orb.detectAndCompute(a, None)
    kb, db = orb.detectAndCompute(b, None)
    if da is None or db is None:
        return None
    m = bf.match(da, db)
    if len(m) < MISMA_INL:
        return None
    pa = np.float32([ka[x.queryIdx].pt for x in m])
    pb = np.float32([kb[x.trainIdx].pt for x in m])
    M, msk = cv2.estimateAffinePartial2D(pa, pb, method=cv2.RANSAC, ransacReprojThreshold=3.0)
    if M is None or msk.sum() < max(MISMA_INL, MISMA_FRAC * len(m)):
        return None
    h, w = a.shape
    s = float(math.hypot(M[0, 0], M[1, 0]))
    return ((s - 1) * w / 2 + float(M[0, 2]), (s - 1) * h / 2 + float(M[1, 2]), math.log(max(s, 1e-6)))


def _suave(v, k):
    if len(v) < 3:
        return v.copy()
    k = max(3, min(k, len(v) // 2 * 2 - 1))
    pad = np.pad(v, k // 2, mode="edge")
    return np.convolve(pad, np.ones(k) / k, mode="valid")


def analizar(cuadros, F, persona=True, t_ini=0.0):
    """Cuadros gris seguidos a F fps (el 1.º en `t_ini` s) → {tipo, seguro, por, mov{x,y,zoom,temblor,deriva}, veo?,
    corte_interno?}."""
    n = len(cuadros)
    dur = (n - 1) / F if n > 1 else 0.0
    if n < 3:
        return {"tipo": "estatica", "seguro": False, "por": "plano muy corto (< 3 cuadros)"}
    por = []
    mask = mascara_fondo(cuadros) if persona else None
    if mask is not None and (mask > 0).mean() < FONDO_MIN:
        mask = None
        por.append("la persona llena el cuadro (fondo < 12 %)")
    pasos, res, w = _pasos(cuadros, mask)
    validos = [p for p in pasos if p is not None]
    if mask is not None and len(validos) < MIN_VALIDOS * len(pasos):
        mask = None
        pasos, res, w = _pasos(cuadros, None)
        validos = [p for p in pasos if p is not None]
        por.append("fondo sin puntos: se midió con todo el cuadro")
    # 29-11 (Leandro, O03 p2 8,93 s): un salto grande NO alcanza para ser corte; si los dos cuadros comparten contenido
    # (ORB + afín consistente) es la MISMA toma con un salto de encuadre (zoom de edición / movimiento brusco) → el
    # paso medido por ORB se suma al movimiento y queda `salto_encuadre`. Sólo sin contenido común → corte.
    cortes, saltos = [], []
    for i in _cortes(pasos, res, w):
        m = _misma_escena(cuadros[i], cuadros[i + 1])
        if m is None:
            cortes.append(i)
        else:
            saltos.append(i)
            pasos[i] = m
    validos = [p for p in pasos if p is not None]
    # corte pegado a una PUNTA (≤ 0,35 s) = el límite del plano quedó corrido unos cuadros o una transición se estira
    # (glov2 p2/p8/p10/p11: a 0,2 s del inicio): no son planos de más → se recorta esa punta y se mide lo demás
    lim = int(round(BORDE_CORTE * F))
    ini = max([i + 1 for i in cortes if i + 1 <= lim], default=0)
    fin = min([i + 1 for i in cortes if len(pasos) - (i + 1) <= lim], default=n)
    if (ini or fin < n) and fin - ini >= 3:
        r = analizar(cuadros[ini:fin], F, persona, t_ini + ini / F)
        r["por"] = " · ".join([x for x in (r.get("por"), "límite de plano corrido: se recortó la punta") if x])
        return r
    corte_t = [round(t_ini + (i + 1) / F, 2) for i in cortes]
    salto_t = [round(t_ini + (i + 1) / F, 2) for i in saltos]
    if cortes:   # el plano son VARIAS tomas: cada TRAMO se mide por separado (un clip por tramo, cada uno con su veo)
        bordes = [0] + [i + 1 for i in cortes] + [n]
        tramos = []
        for a, b in zip(bordes[:-1], bordes[1:]):
            r = analizar(cuadros[a:b], F, persona, t_ini + a / F) if b - a >= 3 else \
                {"tipo": "estatica", "seguro": False, "por": "tramo muy corto"}
            tr = {"t0": round(t_ini + a / F, 2), "t1": round(t_ini + b / F, 2)}
            tr.update({k: r[k] for k in ("tipo", "seguro", "veo", "por", "salto_encuadre", "temblor") if k in r})
            tramos.append(tr)
        return {"tipo": "varias_tomas", "seguro": False, "dur": round(dur, 2), "corte_interno": corte_t,
                "tramos": tramos,
                "por": " · ".join(por + [f"CORTE INTERNO en {', '.join(f'{t:.2f}' for t in corte_t)} s (tomas pegadas "
                                         f"que el límite de plano no vio): un clip por tramo"])}
    if len(validos) < max(2, MIN_VALIDOS * len(pasos)):
        out = {"tipo": "estatica", "seguro": False, "dur": round(dur, 2),
               "por": " · ".join(por + [f"sin textura para medir ({len(validos)}/{len(pasos)} pares)"])}
        if corte_t:
            out["corte_interno"] = corte_t
        return out
    med = np.median(np.array(validos), axis=0)
    # par que falta: el corte suma 0 (no es movimiento); el que no se pudo medir, la mediana
    P = np.array([p if p is not None else ((0.0, 0.0, 0.0) if i in cortes else tuple(med))
                  for i, p in enumerate(pasos)], float)
    vx, vy, vz = P[:, 0] / w, P[:, 1] / w, P[:, 2]
    X, Y, Z = float(vx.sum()), float(vy.sum()), float(vz.sum())
    cons = lambda v: float(abs(v.sum()) / (np.abs(v).sum() + 1e-9))  # noqa: E731
    k = int(round(F / 3)) | 1
    hf = float(np.sqrt(np.mean((vx - _suave(vx, k)) ** 2 + (vy - _suave(vy, k)) ** 2)))
    t = np.arange(len(vx) + 1)
    der = 0.0
    for v in (vx, vy):
        tr = np.concatenate([[0], np.cumsum(v)])
        c = np.polyfit(t, tr, 1)
        der += float(np.var(tr - np.polyval(c, t)))
    der = math.sqrt(der)
    d = max(dur, 1e-6)
    cands = []
    for net, v, tipos in ((X, vx, ("paneo_izq", "paneo_der")), (Y, vy, ("tilt_arriba", "tilt_abajo"))):
        # el CONTENIDO se mueve al revés que la cámara: contenido a la derecha = la cámara panea a la izquierda
        if abs(net) >= T_PAN and abs(net) / d >= V_PAN and cons(v) >= CONS:
            cands.append((abs(net) / T_PAN, tipos[0] if net > 0 else tipos[1]))
    if abs(Z) >= T_ZOOM and abs(Z) / d >= V_ZOOM and cons(vz) >= CONS:
        cands.append((abs(Z) / T_ZOOM, "push_in" if Z > 0 else "pull_back"))
    temblor = hf >= J_HF or der >= J_DERIVA
    if cands:
        tipo = max(cands)[1]
    elif temblor:
        tipo = "handheld"
    else:
        tipo = "estatica"
    if not cands:   # handheld ↔ estática se decide por un umbral: cerca de él (×0,75–×1,33) no se apuesta
        rt = max(hf / J_HF, der / J_DERIVA)
        if 0.75 <= rt <= 1.33:
            por.append(f"cerca del umbral handheld/estática (×{rt:.2f})")
    seguro = not por and dur >= MIN_DUR
    if dur < MIN_DUR:
        por.append(f"plano corto ({dur:.2f} s)")
    out = {"tipo": tipo, "seguro": seguro, "dur": round(dur, 2),
           "mov": {"x": round(X, 4), "y": round(Y, 4), "zoom": round(math.exp(Z), 4), "temblor": round(hf, 5),
                   "deriva": round(der, 5)},
           "fondo": "sin persona" if mask is None and not por else ("persona excluida" if mask is not None else "todo el cuadro"),
           "pares": f"{len(validos)}/{len(pasos)}"}
    if cands and temblor:
        out["temblor"] = True
    if salto_t:   # misma toma con un salto de encuadre: en la réplica suele ser un zoom/recorte de EDICIÓN, no del Veo
        out["salto_encuadre"] = salto_t
    if por:
        out["por"] = " · ".join(por)
    if seguro:
        out["veo"] = VEO[tipo]
    return out


def medir(video, t0=0.0, t1=None, persona=True):
    """Un tramo [t0, t1] de `video` (sin 0,1 s de cada punta)."""
    a = t0 + BORDE
    b = None if t1 is None else max(t1 - BORDE, a + 0.05)
    F, cuadros = FPS_MAX, []
    for F, _t, g in _stream(video, a, b):
        cuadros.append(g)
    return analizar(cuadros, F, persona, a)


def por_planos(video, planos, work=None, persona=True):
    """Lista de `camara` para cada plano ({t0, t1, composicion?}); UNA decodificación del video. Caché en
    `<work>/camara.json` (por t0/t1 redondeados); composición pip/split/insert → no se mide (`seguro: false`)."""
    cache_p = Path(work) / "camara.json" if work else None
    cache = {}
    if cache_p and cache_p.exists():
        try:
            c = json.loads(cache_p.read_text(encoding="utf-8"))
            if c.get("v") == VERSION:
                cache = {(e["t0"], e["t1"]): e["camara"] for e in c.get("planos", [])}
        except Exception:  # noqa: BLE001
            cache = {}
    clave = lambda p: (round(float(p["t0"]), 2), round(float(p["t1"]), 2))  # noqa: E731
    res = [None] * len(planos)
    falta = []
    for i, p in enumerate(planos):
        comp = p.get("composicion")
        if comp in COMPUESTOS:
            res[i] = {"tipo": "n/d", "seguro": False, "por": f"composición {comp}: el movimiento es de la composición"}
        elif clave(p) in cache:
            res[i] = cache[clave(p)]
        else:
            falta.append(i)
    if falta and not Path(video).exists():
        raise FileNotFoundError(f"camara_plano: no está el video {video}")
    if falta:
        tramos = sorted(falta, key=lambda i: planos[i]["t0"])
        abiertos, buf, F = {}, {}, FPS_MAX   # abiertos[i] = tiempo del 1.er cuadro del plano i
        j = 0
        fin_video = max(float(planos[i]["t1"]) for i in tramos)
        for F, t, g in _stream(video, 0.0, fin_video + 0.1):
            while j < len(tramos) and float(planos[tramos[j]]["t0"]) + BORDE <= t:
                abiertos[tramos[j]] = t
                buf[tramos[j]] = []
                j += 1
            for i in list(abiertos):
                if t <= float(planos[i]["t1"]) - BORDE:
                    buf[i].append(g)
                else:
                    res[i] = analizar(buf.pop(i), F, persona, abiertos.pop(i))
        for i in list(abiertos):
            res[i] = analizar(buf.pop(i), F, persona, abiertos.pop(i))
        for i in tramos:
            if res[i] is None:
                res[i] = analizar([], F, persona)
        if cache_p:
            for i in tramos:
                cache[clave(planos[i])] = res[i]
            cache_p.parent.mkdir(parents=True, exist_ok=True)
            cache_p.write_text(json.dumps({"v": VERSION, "planos": [{"t0": k[0], "t1": k[1], "camara": v}
                                                                     for k, v in sorted(cache.items())]},
                                          ensure_ascii=False, indent=1), encoding="utf-8")
    return res


def linea(n, p, c):
    m = c.get("mov") or {}
    return (f"p{n:03d} {p['t0']:7.2f}-{p['t1']:7.2f}  {str(p.get('composicion') or ''):8s} {c['tipo']:12s} "
            f"{'seguro' if c['seguro'] else 'DUDOSO'}  x={m.get('x', 0):+.3f} y={m.get('y', 0):+.3f} "
            f"z={m.get('zoom', 1):.3f} temb={m.get('temblor', 0):.4f} der={m.get('deriva', 0):.4f}"
            + (f"  ({c['por']})" if c.get("por") else "")
            + (f"  salto_encuadre {c['salto_encuadre']}" if c.get("salto_encuadre") else "")
            + "".join(f"\n      tramo {r['t0']:.2f}-{r['t1']:.2f} {r['tipo']} {'seguro' if r['seguro'] else 'DUDOSO'}"
                      f" {r.get('veo', '')}{' salto_encuadre ' + str(r['salto_encuadre']) if r.get('salto_encuadre') else ''}"
                      for r in c.get("tramos", [])))


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a:
        print(__doc__)
        return 2
    src = Path(a[0])
    if src.is_dir():
        an = src / "_referencias" / "_analisis"
        for js in sorted(an.glob("*.json")):
            ref = js.stem
            if ref.startswith("_") or ref.endswith("_PLANOS") or (a[1:] and ref not in a[1:]):
                continue
            d = json.loads(js.read_text(encoding="utf-8"))
            planos = d.get("planos") or []
            res = por_planos(src / "_referencias" / f"{ref}.mp4", planos, an / "_work_sin_gemini" / ref)
            print(f"== {ref}: {len(planos)} planos")
            for n, (p, c) in enumerate(zip(planos, res), 1):
                print(linea(n, p, c))
        return 0
    t0 = float(a[1]) if len(a) > 2 else 0.0
    t1 = float(a[2]) if len(a) > 2 else None
    r = medir(src, t0, t1)
    print(json.dumps(r, ensure_ascii=False, indent=1) if "--json" in sys.argv else
          f"{r['tipo']} ({'seguro' if r['seguro'] else 'DUDOSO'}) {r.get('veo', '')} {r.get('mov', '')} {r.get('por', '')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
