# -*- coding: utf-8 -*-
"""ArcFace SIN insightface (tarea 6 de la cola del banco): misma persona entre clips + género/edad.

insightface no instala en Windows sin compilador, pero sus modelos son .onnx sueltos: se usan con
onnxruntime directo. La detección y los 5 puntos de alineación salen de mediapipe (ya instalado para el
módulo `cara`), así que de buffalo_l sólo hacen falta:
  w600k_r50.onnx   reconocimiento → embedding 512 (coseno ≥ UMBRAL_MISMA = misma persona)
  genderage.onnx   género + edad  → la regla «el b-roll de situación respeta el género del avatar»
Modelos en `~/Downloads/models/insightface/buffalo_l/` (bajados el 2026-09-24 del release v0.7).

    python scripts/banco/arcface_banco.py <clip> <clip> …        # prueba: imprime género/edad y cosenos
Se integra como módulo `arcface` de `indexar_local.py` (misma firma m_<modulo>(clip) → dict).
"""
import base64
import sys
from pathlib import Path

import numpy as np

MODELOS = Path.home() / "Downloads" / "models" / "insightface" / "buffalo_l"
LANDMARKER = Path(__file__).with_name("face_landmarker.task")
# plantilla ArcFace 112×112: ojo izq (en imagen), ojo der, nariz, comisura izq, comisura der
PLANTILLA = np.array([[38.2946, 51.6963], [73.5318, 51.5014], [56.0252, 71.7366],
                      [41.5493, 92.3655], [70.7299, 92.2041]], dtype=np.float32)
UMBRAL_MISMA = 0.45     # coseno ArcFace; se calibra con pares conocidos (ver --prueba)
_M = {}


def _modelos():
    if "rec" not in _M:
        import onnxruntime as ort
        so = ort.SessionOptions()
        so.intra_op_num_threads = 2
        so.enable_cpu_mem_arena = False          # ⚠ el arena reventó con 8 procesos (Novedades de la cola)
        prov = ["CPUExecutionProvider"]
        _M["rec"] = ort.InferenceSession(str(MODELOS / "w600k_r50.onnx"), so, providers=prov)
        _M["ga"] = ort.InferenceSession(str(MODELOS / "genderage.onnx"), so, providers=prov)
        from mediapipe.tasks import python as mpt
        from mediapipe.tasks.python import vision
        op = vision.FaceLandmarkerOptions(base_options=mpt.BaseOptions(model_asset_path=str(LANDMARKER)),
                                          running_mode=vision.RunningMode.IMAGE, num_faces=2,
                                          min_face_detection_confidence=0.5)
        _M["det"] = vision.FaceLandmarker.create_from_options(op)
    return _M["rec"], _M["ga"], _M["det"]


def _cinco_puntos(L, w, h):
    p = lambda i: np.array([L[i].x * w, L[i].y * h], dtype=np.float32)
    ojos = sorted([p(468), p(473)], key=lambda q: q[0])          # centros de iris, izq→der en la imagen
    boca = sorted([p(61), p(291)], key=lambda q: q[0])
    return np.stack([ojos[0], ojos[1], p(1), boca[0], boca[1]])


def _alinear(im, pts, tam, plantilla):
    import cv2
    M, _ = cv2.estimateAffinePartial2D(pts, plantilla, method=cv2.LMEDS)
    return cv2.warpAffine(im, M, (tam, tam), borderValue=0.0)


def m_arcface(clip, n_cuadros=6):
    import cv2
    import mediapipe as mp
    sys.path.insert(0, str(Path(__file__).parent))
    from indexar_local import duracion, leer_cuadros
    rec, ga, det = _modelos()
    dur = duracion(clip)
    embs, gen, eda, anchos = [], [], [], []
    for _, im in leer_cuadros(clip, np.linspace(0.1 * dur, 0.9 * dur, n_cuadros), alto=960):
        h, w = im.shape[:2]
        r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,
                                data=np.ascontiguousarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))))
        if not r.face_landmarks:
            continue
        L = max(r.face_landmarks, key=lambda f: abs(f[152].y - f[10].y))
        xs, ys = np.array([q.x for q in L]) * w, np.array([q.y for q in L]) * h
        ancho = float(xs.max() - xs.min())
        if ancho < 40:            # cara de menos de 40 px: el embedding no es confiable
            continue
        pts = _cinco_puntos(L, w, h)
        a = _alinear(im, pts, 112, PLANTILLA)
        blob = cv2.dnn.blobFromImage(a, 1 / 127.5, (112, 112), (127.5, 127.5, 127.5), swapRB=True)
        e = rec.run(None, {rec.get_inputs()[0].name: blob})[0][0]
        embs.append(e / np.linalg.norm(e))
        # genderage: recorte centrado en la caja, lado = 1,5 × el mayor (como insightface), 96×96, sin normalizar
        cx, cy, lado = (xs.max() + xs.min()) / 2, (ys.max() + ys.min()) / 2, 1.5 * max(ancho, ys.max() - ys.min())
        s = 96 / lado
        M = np.array([[s, 0, 48 - s * cx], [0, s, 48 - s * cy]], dtype=np.float32)
        g = cv2.warpAffine(im, M, (96, 96), borderValue=0.0)
        pr = ga.run(None, {ga.get_inputs()[0].name: cv2.dnn.blobFromImage(g, 1.0, (96, 96), (0, 0, 0),
                                                                          swapRB=True)})[0][0]
        gen.append(int(np.argmax(pr[:2])))     # 0 mujer · 1 hombre
        eda.append(float(pr[2] * 100))
        anchos.append(ancho)
    if not embs:
        return {"caras": 0}
    E = np.stack(embs)
    m = E.mean(axis=0)
    m /= np.linalg.norm(m)
    consist = float(np.min(E @ m))              # <0,5 = el clip mezcla personas o la cara cambia
    emb = m.astype(np.float16)
    return {"caras": len(embs), "genero": "hombre" if np.mean(gen) > 0.5 else "mujer",
            "genero_frac_hombre": round(float(np.mean(gen)), 2), "edad_med": round(float(np.median(eda)), 1),
            "ancho_cara_px_med": round(float(np.median(anchos)), 1), "consistencia": round(consist, 3),
            "emb_b64": base64.b64encode(emb.tobytes()).decode()}


def emb_de(d):
    return np.frombuffer(base64.b64decode(d["emb_b64"]), dtype=np.float16).astype(np.float32)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, str(Path(__file__).parent))
    import indexar_local as il
    rs = []
    for c in sys.argv[1:]:
        p = Path(c) if Path(c).is_absolute() else il.BANCO / c
        d = m_arcface(p)
        nombre = il.rel(p) if il.BANCO in p.parents else p.as_posix()   # clips de fuera del banco: controles
        rs.append((nombre, d))
        print(nombre,{k: v for k, v in d.items() if k != "emb_b64"})
    con = [(k, emb_de(d)) for k, d in rs if d.get("caras")]
    for i in range(len(con)):
        for j in range(i + 1, len(con)):
            s = float(con[i][1] @ con[j][1] / np.linalg.norm(con[i][1]) / np.linalg.norm(con[j][1]))
            print(f"  {s:+.3f}  {'MISMA' if s >= UMBRAL_MISMA else '  —  '}  {con[i][0][-45:]}  ↔  {con[j][0][-45:]}")
