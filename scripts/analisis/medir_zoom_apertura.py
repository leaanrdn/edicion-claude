# -*- coding: utf-8 -*-
"""medir_zoom_apertura.py — mide el ZOOM de arranque de un video (24-10, HERRAMIENTA zoom).

Por cuadro de los primeros N s: escala + traslación contra el cuadro anterior (flujo LK + estimateAffinePartial2D/RANSAC),
acumuladas desde el 1.er cuadro de cada plano (se reinicia en cada corte), PUNTO FIJO del zoom (hacia donde cierra), desenfoque
(varianza del Laplaciano relativa a los cuadros quietos del mismo plano), caja de la cabeza en el cuadro 0 (YOLOv8n-pose del repo),
texto en la zona del punto fijo (rapidocr) y golpe/whoosh de audio al arranque. Sin Claude: todo local.

Uso:  python scripts/analisis/medir_zoom_apertura.py <video> [--segundos 4] [--json out.json] [--sin-ocr] [--sin-cabeza] [--serie]
Salida (stdout): resumen en texto; --json guarda TODO (serie por cuadro incluida). Importable: medir(video, segundos) -> dict.
Convenciones: escala acumulada S (1 = encuadre del 1.er cuadro del plano; 1,10 = más cerrado 10 %); punto fijo en 0-1 del cuadro
(x a la derecha, y hacia abajo); cuadros = índices desde 0 del video.
Límite conocido: una persona que se ACERCA a cámara (v13) mide como escala (no distingue zoom de edición de movimiento real):
el informe lo marca si el punto fijo cae sobre la cara y el fondo no escala; mirar con `--serie`."""
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
AN = 360                      # ancho de análisis (px)
UMBRAL_PASO = 0.004           # |log s| por cuadro para contar como «en movimiento»
MIN_EVENTO = 0.02             # |ΔS| mínimo para que sea un zoom


def _leer(video, segundos):
    cap = cv2.VideoCapture(str(video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    n_max = int(round(segundos * fps)) + 1
    bgr = []
    while len(bgr) < n_max:
        ok, f = cap.read()
        if not ok:
            break
        bgr.append(f)
    cap.release()
    return bgr, fps, W, H


def _hist(f):
    h = cv2.calcHist([cv2.cvtColor(f, cv2.COLOR_BGR2HSV)], [0, 1, 2], None, [8, 8, 8], [0, 180, 0, 256, 0, 256])
    return cv2.normalize(h, h).flatten()


def _par(g0, g1, mask=None):
    """-> (s, tx, ty, fx, fy, inliers, n_pts) de g0->g1 (coords del cuadro de análisis) o None.
    `mask` (u8, 255 = buscar puntos) = sólo el FONDO (29-11, camara_plano.py excluye a la persona)."""
    p0 = cv2.goodFeaturesToTrack(g0, 500, 0.01, 6, mask=mask)
    if p0 is None or len(p0) < 15:
        return None
    p1, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, p0, None, winSize=(21, 21), maxLevel=4)
    ok = st.ravel() == 1
    a, b = p0[ok].reshape(-1, 2), p1[ok].reshape(-1, 2)
    if len(a) < 15:
        return None
    M, inl = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=1.2, maxIters=2000)
    if M is None:
        return None
    s = math.hypot(M[0, 0], M[1, 0])
    A, t = M[:, :2], M[:, 2]
    fx = fy = None
    if abs(s - 1) > 1e-3:
        try:
            fx, fy = np.linalg.solve(np.eye(2) - A, t)
        except np.linalg.LinAlgError:
            pass
    return s, float(t[0]), float(t[1]), fx, fy, int(inl.sum()), len(a)


def _cabeza(frame0, W, H):
    """Caja de la cabeza (0-1) en el cuadro 0, de la persona más grande (YOLOv8n-pose, CPU). None si no hay."""
    try:
        from ultralytics import YOLO
        y = YOLO(str(RAIZ / "yolov8n-pose.pt"))
        r = y(frame0, verbose=False, conf=0.25, device="cpu")[0]
        if r.keypoints is None or len(r.boxes) == 0:
            return None
        i = int(np.argmax([(b[2] - b[0]) * (b[3] - b[1]) for b in r.boxes.xyxy.cpu().numpy()]))
        kp = r.keypoints.xy.cpu().numpy()[i]; kc = r.keypoints.conf.cpu().numpy()[i]
        pts = [kp[j] for j in range(5) if kc[j] > 0.35]
        if len(pts) < 2:
            return None
        pts = np.array(pts)
        cx, cy = pts.mean(0)
        ancho = max(np.ptp(pts[:, 0]), 1.0)
        if kc[3] > 0.35 and kc[4] > 0.35:
            ancho = max(ancho, abs(kp[3][0] - kp[4][0]))
        hw = ancho * 0.75 + 4          # media anchura de la cabeza
        hh = hw * 1.25
        cy2 = cy - hh * 0.12           # los keypoints 0-4 están en la mitad superior-media de la cara
        return dict(x0=float((cx - hw) / W), y0=float((cy2 - hh) / H), x1=float((cx + hw) / W), y1=float((cy2 + hh) / H),
                    cx=float(cx / W), cy=float(cy2 / H), nariz=[float(kp[0][0] / W), float(kp[0][1] / H)])
    except Exception as e:  # noqa
        return dict(error=str(e)[:120])


_YOLO = []


def _ancho_persona(frame):
    """Distancia entre orejas (o 2.4 x entre ojos) de la persona más grande, en px del cuadro dado. None si no se ve."""
    try:
        if not _YOLO:
            from ultralytics import YOLO
            _YOLO.append(YOLO(str(RAIZ / "yolov8n-pose.pt")))
        r = _YOLO[0](frame, verbose=False, conf=0.25, device="cpu")[0]
        if r.keypoints is None or len(r.boxes) == 0:
            return None
        i = int(np.argmax([(b[2] - b[0]) * (b[3] - b[1]) for b in r.boxes.xyxy.cpu().numpy()]))
        kp = r.keypoints.xy.cpu().numpy()[i]; kc = r.keypoints.conf.cpu().numpy()[i]
        if kc[3] > 0.3 and kc[4] > 0.3:
            return float(np.hypot(*(kp[3] - kp[4])))
        if kc[1] > 0.3 and kc[2] > 0.3:
            return float(np.hypot(*(kp[1] - kp[2])) * 2.4)
    except Exception:
        pass
    return None


def _ocr(frame, W, H):
    try:
        from rapidocr_onnxruntime import RapidOCR
        res, _ = RapidOCR()(frame)
        cajas = []
        for box, txt, conf in (res or []):
            xs = [p[0] for p in box]; ys = [p[1] for p in box]
            if float(conf) >= 0.6 and len(txt.strip()) >= 2:
                cajas.append(dict(txt=txt, x0=min(xs) / W, y0=min(ys) / H, x1=max(xs) / W, y1=max(ys) / H))
        return cajas
    except Exception:
        return None


def _audio(video, seg=1.2):
    """Golpe/whoosh en el arranque: onset (subida ≥15 dB sobre el piso) y su carácter espectral (plano/ruidoso = whoosh, no voz)."""
    try:
        r = subprocess.run(["ffmpeg", "-v", "error", "-t", str(seg), "-i", str(video), "-vn", "-ac", "1", "-ar", "22050",
                            "-f", "f32le", "-"], capture_output=True, timeout=60)
        x = np.frombuffer(r.stdout, dtype=np.float32)
        if len(x) < 2000:
            return dict(onset_s=None, golpe=False, nota="sin audio")
        hop = 220                                   # 10 ms
        n = len(x) // hop
        rms = np.array([math.sqrt(float(np.mean(x[i * hop:(i + 1) * hop] ** 2)) + 1e-12) for i in range(n)])
        db = 20 * np.log10(rms + 1e-9)
        piso = np.percentile(db, 10)
        on = None
        for i in range(2, n):
            if db[i] - min(db[max(0, i - 8):i]) >= 15 and db[i] > piso + 15:
                on = i; break
        if on is None:
            return dict(onset_s=None, golpe=False, pico_db=float(db.max()), nota="sin subida >=15 dB")
        seg_x = x[on * hop:on * hop + int(0.15 * 22050)]
        F = np.abs(np.fft.rfft(seg_x * np.hanning(len(seg_x)))) + 1e-12
        fr = np.fft.rfftfreq(len(seg_x), 1 / 22050)
        hf = float(F[fr > 3000].sum() / F.sum())
        plan = float(np.exp(np.mean(np.log(F))) / np.mean(F))      # planitud espectral (ruido ~ 0,5; voz ~ 0,05)
        golpe = on * 0.01 <= 0.4 and (hf > 0.35 or plan > 0.12)
        return dict(onset_s=round(on * 0.01, 3), hf=round(hf, 2), planitud=round(plan, 3), golpe=bool(golpe),
                    nota="whoosh/golpe probable" if golpe else "arranca con voz u otro sonido (carácter de voz)")
    except Exception as e:  # noqa
        return dict(onset_s=None, golpe=False, nota="error audio " + str(e)[:80])


def _eventos(S, fps, cortes):
    """S: lista por cuadro de (plano, S acumulada | None). Agrupa los pasos en eventos de zoom por plano."""
    ev = []
    n = len(S)
    i = 0
    while i < n:
        pl, s = S[i]
        if s is None:
            i += 1; continue
        # paso i-1 -> i dentro del mismo plano
        if i > 0 and S[i - 1][0] == pl and S[i - 1][1] is not None and abs(math.log(s / S[i - 1][1])) > UMBRAL_PASO:
            ini = i - 1
            j = i
            sg = 1 if s > S[i - 1][1] else -1          # un evento = un solo sentido (subida o bajada)

            def _paso(k):
                return math.log(S[k][1] / S[k - 1][1])
            while j + 1 < n and S[j + 1][0] == pl and S[j + 1][1] is not None:
                d1 = _paso(j + 1)
                if abs(d1) > UMBRAL_PASO and d1 * sg > 0:
                    j += 1
                elif abs(d1) <= UMBRAL_PASO and j + 2 < n and S[j + 2][0] == pl and S[j + 2][1] is not None and \
                        abs(_paso(j + 2)) > UMBRAL_PASO and _paso(j + 2) * sg > 0:
                    j += 2
                else:
                    break
            s0, s1 = S[ini][1], S[j][1]
            if abs(s1 - s0) >= MIN_EVENTO:
                pasos = [S[k][1] / S[k - 1][1] for k in range(ini + 1, j + 1)]
                mid = ini + (j - ini) / 2
                km = min(range(ini, j + 1), key=lambda k: abs(k - mid))
                p = (math.log(S[km][1]) - math.log(s0)) / (math.log(s1) - math.log(s0)) if s1 != s0 else .5
                curva = "ease-in" if p < 0.4 else "ease-out" if p > 0.6 else "lineal"
                nf = j - ini
                tipo = "seco/punch" if nf <= 3 else "rapido" if nf <= 5 else "progresivo"
                ev.append(dict(plano=pl, cuadro_ini=ini, cuadro_fin=j, nf=nf, t_ini=round(ini / fps, 3), S_de=round(s0, 4),
                               S_a=round(s1, 4), delta=round(s1 / s0 - 1, 4), tipo=tipo, curva=curva,
                               paso_max=round(max(max(x, 1 / x) for x in pasos) - 1, 4), p_medio=round(p, 2)))
            i = j + 1
        else:
            i += 1
    return ev


def medir(video, segundos=4.0, ocr=True, cabeza=True):
    video = Path(video)
    bgr, fps, W, H = _leer(video, segundos)
    n = len(bgr)
    if n < 3:
        return dict(video=video.name, error="menos de 3 cuadros")
    esc = AN / W
    pq = [cv2.resize(f, (AN, int(round(H * esc))), interpolation=cv2.INTER_AREA) for f in bgr]
    gr = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in pq]
    hs = [_hist(f) for f in pq]
    lap = [float(cv2.Laplacian(g, cv2.CV_64F).var()) for g in gr]
    serie, plano, S, cortes = [], 0, 1.0, []
    Sx = [(0, 1.0)]
    for i in range(1, n):
        corr = float(cv2.compareHist(hs[i - 1], hs[i], cv2.HISTCMP_CORREL))
        r = _par(gr[i - 1], gr[i])
        inr = (r[5] / max(r[6], 1)) if r else 0.0
        corte = corr < 0.6 or (corr < 0.85 and inr < 0.3 and cv2.absdiff(gr[i - 1], gr[i]).mean() > 18)
        if corte:
            plano += 1; S = 1.0; cortes.append(i)
            serie.append(dict(c=i, plano=plano, corte=True, S=1.0, corr=round(corr, 3)))
            Sx.append((plano, 1.0)); continue
        if r is None or r[5] < 10:
            serie.append(dict(c=i, plano=plano, corte=False, S=None, s=None, nota="sin rasgos")); Sx.append((plano, None)); continue
        s, tx, ty, fx, fy, inl, npt = r
        S *= s
        serie.append(dict(c=i, plano=plano, corte=False, s=round(s, 5), S=round(S, 4), fx=None if fx is None else round(fx / AN, 3),
                          fy=None if fy is None else round(fy / (H * esc), 3), tx=round(tx / AN, 4), ty=round(ty / (H * esc), 4),
                          inl=inl, npt=npt))
        Sx.append((plano, S))
    serie.insert(0, dict(c=0, plano=0, corte=False, S=1.0))
    ev = _eventos(Sx, fps, cortes)
    # desenfoque relativo por plano: lap / mediana(lap de los cuadros con |S-1|<0.02 o los últimos 40 % del plano)
    pl_de = [0] + [d["plano"] for d in serie[1:]]
    blur = [None] * n
    for p in set(pl_de):
        idx = [k for k in range(n) if pl_de[k] == p]
        quiet = [k for k in idx[len(idx) // 2:]] or idx
        ref = float(np.median([lap[k] for k in quiet])) or 1.0
        for k in idx:
            blur[k] = lap[k] / ref
    for d, b, l in zip(serie, blur, lap):
        d["blur_rel"] = round(b, 3); d["lap"] = round(l, 1)
    cuadros_blur = [k for k in range(n) if blur[k] is not None and blur[k] < 0.5 and pl_de[k] == 0 and k < n]
    # sigma de gblur equivalente (fracción del ancho) por cuadro borroso: se busca el sigma que, aplicado al cuadro NÍTIDO del
    # mismo plano, deja la misma varianza del Laplaciano relativa (blur_rel). Sirve para copiar el desenfoque con gblur.
    for k in range(min(n, 90)):
        if blur[k] is not None and blur[k] < 0.85:
            idx = [q for q in range(n) if pl_de[q] == pl_de[k]]
            nit = max(idx[len(idx) // 2:] or idx, key=lambda q: lap[q])
            objetivo = blur[k] * float(np.median([lap[q] for q in idx[len(idx) // 2:] or idx]))
            lo, hi = 0.0, 14.0
            for _ in range(12):
                mid = (lo + hi) / 2
                v = float(cv2.Laplacian(cv2.GaussianBlur(gr[nit], (0, 0), mid), cv2.CV_64F).var()) if mid > 0.05 else lap[nit]
                lo, hi = (mid, hi) if v > objetivo else (lo, mid)
            serie[k]["sigma_frac"] = round((lo + hi) / 2 / AN, 5)
    # punto fijo por evento
    ch = _cabeza(bgr[0], W, H) if cabeza else None
    for e in ev:
        # punto fijo por mínimos cuadrados PONDERADOS por la magnitud del paso: t_i = (1 - s_i) p  ->  p = sum(a t) / sum(a^2).
        # (la mediana de t/(1-s) explota cuando el paso es chico; esto pesa los pasos grandes, que son los que informan)
        pas = [d for d in serie[e["cuadro_ini"] + 1:e["cuadro_fin"] + 1] if d.get("s") is not None and d.get("tx") is not None]
        aa = np.array([1 - d["s"] for d in pas]); tx_ = np.array([d["tx"] for d in pas]); ty_ = np.array([d["ty"] for d in pas])
        if len(pas) and float((aa ** 2).sum()) > 1e-8:
            den = float((aa ** 2).sum())
            pxn, pyn = float((aa * tx_).sum() / den), float((aa * ty_).sum() / den)
            e["punto_fijo"] = [round(pxn, 3), round(pyn, 3)]
            e["punto_fijo_residuo"] = round(float(np.sqrt(((tx_ - aa * pxn) ** 2 + (ty_ - aa * pyn) ** 2).sum() / max(len(pas), 1))), 4)
            e["punto_fijo_dispersion"] = e["punto_fijo_residuo"]
        pts = e.get("punto_fijo")
        if e.get("punto_fijo") and ch and "x0" in ch:
            px, py = e["punto_fijo"]
            hw, hh = (ch["x1"] - ch["x0"]) / 2, (ch["y1"] - ch["y0"]) / 2
            dx, dy = (px - ch["cx"]) / max(hw, 1e-3), (py - ch["cy"]) / max(hh, 1e-3)
            e["punto_vs_cabeza"] = dict(dx_cabezas=round(dx, 2), dy_cabezas=round(dy, 2))
            e["donde"] = ("sobre la cabeza" if abs(dx) <= 1.0 and abs(dy) <= 1.0 else
                          "cerca de la cabeza" if abs(dx) <= 2.5 and abs(dy) <= 2.5 else "al costado/lejos de la cabeza")
        elif e.get("punto_fijo"):
            px, py = e["punto_fijo"]
            e["donde"] = "centro del cuadro" if abs(px - .5) < .12 and abs(py - .5) < .12 else "sin cabeza detectada"
        # escala de la PERSONA (ancho entre orejas/ojos con YOLO) al inicio y al fin: si difiere de S, la persona se mueve (v13/v16)
        if cabeza and ev.index(e) < 4:
            a_, b_ = _ancho_persona(bgr[e["cuadro_ini"]]), _ancho_persona(bgr[e["cuadro_fin"]])
            if a_ and b_:
                e["escala_persona"] = round(b_ / a_, 3)
                e["persona_se_mueve"] = abs(b_ / a_ - e["S_a"] / e["S_de"]) > 0.04
        # vuelve / se queda
        sig = [x for x in ev if x["plano"] == e["plano"] and x["cuadro_ini"] >= e["cuadro_fin"] and x is not e]
        corte_sig = next((c for c in cortes if c > e["cuadro_fin"]), None)
        if sig and (sig[0]["delta"] * e["delta"] < 0) and abs(sig[0]["S_a"] - e["S_de"]) < 0.04:
            e["despues"] = f"VUELVE en {sig[0]['cuadro_fin'] - e['cuadro_fin']} cuadros (fin de la bajada: cuadro {sig[0]['cuadro_fin']})"
        else:
            e["despues"] = ("SE QUEDA hasta el corte del cuadro %d (%.2f s)" % (corte_sig, corte_sig / fps)) if corte_sig \
                else f"SE QUEDA hasta el fin de la ventana ({n - 1} cuadros)"
        # desenfoque en el evento
        bl = [k for k in range(e["cuadro_ini"], min(n, e["cuadro_fin"] + 6)) if blur[k] is not None and blur[k] < 0.6]
        e["desenfoque"] = (f"si, cuadros {bl[0]}-{bl[-1]} (blur_rel min {min(blur[k] for k in bl):.2f})" if bl else "no")
    # OCR en la zona del punto fijo
    texto = None
    if ocr and ev:
        e0 = ev[0]
        cajas = _ocr(bgr[min(n - 1, e0["cuadro_fin"])], W, H)
        if cajas is not None:
            texto = cajas
            pf = e0.get("punto_fijo")
            if pf:
                en = [c for c in cajas if c["x0"] - .08 <= pf[0] <= c["x1"] + .08 and c["y0"] - .08 <= pf[1] <= c["y1"] + .08]
                e0["texto_en_punto_fijo"] = [c["txt"] for c in en] or "no"
            e0["texto_en_cuadro"] = [c["txt"] for c in cajas][:6]
    # TEMBLOR (vuelta 2): componente de ALTA FRECUENCIA del movimiento cuadro a cuadro (lo que se ve como «tiembla»): en cada tramo de >= 6
    # cuadros seguidos sin paso de zoom (|s-1| < 0,02) se toma de (s-1), tx y ty la segunda diferencia /sqrt(6) (ruido por cuadro; una rampa no cuenta) y lo que queda se pasa a px del
    # video (escala: (s-1)*W/2 = desplazamiento en el borde). temblor_px = rms de sqrt(hs^2 + hx^2 + hy^2). «con zoom» = tramos con
    # |S-1| > 0,02 (zoom sostenido); «sin zoom» = |S-1| < 0,01 (cámara/persona sin zoom: piso de la toma). Salto de 1-2 px por redondeo = 1-2.
    def _hf(x):
        # segunda diferencia / sqrt(6): sigma de un ruido blanco por cuadro; una rampa o una deriva lenta dan 0 (no se confunden con temblor)
        x = np.asarray(x, float)
        d2 = (x[:-2] - 2 * x[1:-1] + x[2:]) / math.sqrt(6)
        return np.concatenate([[0.0], d2, [0.0]])
    hz, hq, i = [], [], 1
    while i < len(serie):
        j = i
        while j < len(serie) and serie[j].get("s") is not None and serie[j].get("tx") is not None and abs(serie[j]["s"] - 1) < 0.02 \
                and serie[j]["plano"] == serie[i]["plano"] and not serie[j].get("corte"):
            j += 1
        if j - i >= 6:
            tr = serie[i:j]
            comp = np.sqrt((_hf([d["s"] - 1 for d in tr]) * W / 2) ** 2 + (_hf([d["tx"] for d in tr]) * W) ** 2 + (_hf([d["ty"] for d in tr]) * H) ** 2)
            m = float(np.median([abs(d["S"] - 1) for d in tr]))
            (hz if m > 0.02 else hq if m < 0.01 else []).extend(comp.tolist())
        i = max(j, i + 1)
    def _rms(x):
        return round(float(np.sqrt(np.mean(np.square(x)))), 3) if x else None
    temblor = dict(px_con_zoom=_rms(hz), p95_px_con_zoom=round(float(np.percentile(hz, 95)), 3) if hz else None, px_sin_zoom=_rms(hq),
                   n_con_zoom=len(hz), n_sin_zoom=len(hq))
    # resumen
    primer_plano_t = (cortes[0] / fps) if cortes else None
    ap = [e for e in ev if e["plano"] == 0 and e["t_ini"] <= 1.0] or [e for e in ev if e["t_ini"] <= 1.0]
    res = dict(video=video.name, fps=round(fps, 3), W=W, H=H, cuadros=n, segundos=round(n / fps, 2), cortes_cuadros=cortes,
               cortes_s=[round(c / fps, 2) for c in cortes], eventos=ev, cabeza_cuadro0=ch, texto=texto,
               apertura_zoom=bool(ap), desenfoque_cuadros_plano0=cuadros_blur[:12], audio=_audio(video),
               primer_corte_s=None if primer_plano_t is None else round(primer_plano_t, 2))
    res["temblor"] = temblor
    res["serie"] = serie
    return res


def resumen(r):
    if "error" in r:
        return f"{r['video']}: {r['error']}"
    L = [f"== {r['video']}  ({r['W']}x{r['H']} @{r['fps']}, {r['segundos']} s, cortes en {r['cortes_s']})"]
    ch = r.get("cabeza_cuadro0")
    if ch and "x0" in ch:
        L.append(f"   cabeza cuadro 0: centro ({ch['cx']:.2f},{ch['cy']:.2f}) caja x{ch['x0']:.2f}-{ch['x1']:.2f} y{ch['y0']:.2f}-{ch['y1']:.2f}")
    else:
        L.append("   cabeza cuadro 0: no detectada")
    if not r["eventos"]:
        L.append("   zoom: NO (ningun cambio de escala >= 2 %)")
    for e in r["eventos"]:
        L.append(f"   zoom plano {e['plano']}: cuadros {e['cuadro_ini']}->{e['cuadro_fin']} ({e['t_ini']} s, {e['nf']} cuad) S {e['S_de']}->{e['S_a']} "
                 f"({e['delta']*100:+.1f} %) {e['tipo']} {e['curva']} paso_max {e['paso_max']*100:.1f} %")
        L.append(f"      {e.get('despues')} | desenfoque: {e.get('desenfoque')} | punto fijo {e.get('punto_fijo')} -> {e.get('donde')} "
                 f"{e.get('punto_vs_cabeza', '')} | texto en punto fijo: {e.get('texto_en_punto_fijo', '-')} | "
                 f"escala persona {e.get('escala_persona', '-')}{' (LA PERSONA SE MUEVE)' if e.get('persona_se_mueve') else ''}")
    a = r["audio"]
    L.append(f"   audio: onset {a.get('onset_s')} s, golpe/whoosh: {'SI' if a.get('golpe') else 'no'} ({a.get('nota')}, hf {a.get('hf')}, planitud {a.get('planitud')})")
    t_ = r.get("temblor") or {}
    L.append(f"   TEMBLOR (alta frecuencia, px del video): con zoom {t_.get('px_con_zoom')} px (p95 {t_.get('p95_px_con_zoom')}) "
             f"(n {t_.get('n_con_zoom')}) | sin zoom {t_.get('px_sin_zoom')} px (n {t_.get('n_sin_zoom')})")
    L.append(f"   apertura zoom (evento en <=1,0 s): {'SI' if r['apertura_zoom'] else 'no'}")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("video")
    ap.add_argument("--segundos", type=float, default=4.0)
    ap.add_argument("--json", default=None)
    ap.add_argument("--sin-ocr", action="store_true")
    ap.add_argument("--sin-cabeza", action="store_true")
    ap.add_argument("--serie", action="store_true", help="imprime S por cuadro")
    ap.add_argument("--t", type=float, default=0.0, help="con --solo-cabeza: segundo del cuadro donde se busca la cabeza (default 0)")
    ap.add_argument("--solo-cabeza", action="store_true", help="imprime SOLO el JSON de la caja de la cabeza del cuadro 0 (lo usa fx_pass)")
    a = ap.parse_args()
    if a.solo_cabeza:
        cap = cv2.VideoCapture(str(a.video))
        if a.t:
            cap.set(cv2.CAP_PROP_POS_MSEC, a.t * 1000.0)
        ok, f0 = cap.read(); cap.release()
        c = _cabeza(f0, f0.shape[1], f0.shape[0]) if ok else None
        if c and "x0" in c:                       # primer cambio de plano en los primeros 8 s (histograma): hasta ahí «se queda» un zoom
            cap = cv2.VideoCapture(str(a.video)); fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
            prev, k, c["primer_corte_s"] = None, 0, None
            while k < int(8 * fps):
                ok, f = cap.read()
                if not ok:
                    break
                h = _hist(cv2.resize(f, (AN, int(round(f.shape[0] * AN / f.shape[1])))))
                if prev is not None and cv2.compareHist(prev, h, cv2.HISTCMP_CORREL) < 0.6:
                    c["primer_corte_s"] = round(k / fps, 3); break
                prev, k = h, k + 1
            cap.release()
        print(json.dumps(c))
        return
    r = medir(a.video, a.segundos, ocr=not a.sin_ocr, cabeza=not a.sin_cabeza)
    print(resumen(r))
    if a.serie and "serie" in r:
        print("   cuadro: S (blur_rel) :", " ".join(f"{d['c']}:{d.get('S')}({d.get('blur_rel')})" for d in r["serie"]))
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
