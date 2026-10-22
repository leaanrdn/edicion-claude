# -*- coding: utf-8 -*-
"""BANCO B · medidas por CUADRO de persona (YOLOv8n-pose, mediapipe cara, rembg u2net_human_seg) en cache.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_b_features.py [--solo R68-jj2] [--sin-rembg]

Escribe analisis/verdad-referencias/_banco/B/cache/<ref>_f.json (por cuadro a 3 fps) y <ref>_alfa.npz (alfa 64x112
de rembg). Los tres modelos corren dentro de `with gpu(...)` (YOLO y rembg; mediapipe es CPU). Anota segundos por
herramienta en <ref>_f.json -> "_seg". Sin Gemini ni ninguna API.
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banco_b_comun import CACHE, FPS_F, REFS, VIDEOS, Reloj, cuadros_rgb, guardar, hasta_de, RAIZ  # noqa: E402

from scripts.comun.gpu_lock import gpu  # noqa: E402


def cargar_modelos(rembg_on=True):
    import mediapipe as mp
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    from ultralytics import YOLO
    M = {}
    M["yolo"] = YOLO(str(RAIZ / "yolov8n-pose.pt"))
    op = vision.FaceLandmarkerOptions(
        base_options=mpt.BaseOptions(model_asset_path=str(RAIZ / "scripts" / "banco" / "face_landmarker.task")),
        running_mode=vision.RunningMode.IMAGE, num_faces=3, min_face_detection_confidence=0.4,
        output_face_blendshapes=True)
    M["cara"] = vision.FaceLandmarker.create_from_options(op)
    M["mp"] = mp
    if rembg_on:
        from rembg import new_session
        M["rembg"] = new_session("u2net_human_seg")
    return M


def medir_cuadro(M, bgr, T, rembg_on):
    import cv2
    h, w = bgr.shape[:2]
    out = {}
    with T("yolo"):
        r = M["yolo"](bgr, verbose=False, conf=0.25, device=0)[0]
        pers = []
        if r.boxes is not None and len(r.boxes):
            bx = r.boxes.xyxyn.cpu().numpy()
            cf = r.boxes.conf.cpu().numpy()
            kp = r.keypoints.data.cpu().numpy() if r.keypoints is not None else None
            for i in range(len(bx)):
                k = kp[i].copy() if kp is not None else np.zeros((17, 3))
                k[:, 0] /= w
                k[:, 1] /= h
                pers.append({"conf": round(float(cf[i]), 3), "bbox": [round(float(v), 4) for v in bx[i]],
                             "kp": [[round(float(a), 3) for a in row] for row in k]})
        pers.sort(key=lambda p: -(p["bbox"][2] - p["bbox"][0]) * (p["bbox"][3] - p["bbox"][1]))
        out["yolo"] = pers[:3]
    with T("mediapipe_cara"):
        mp = M["mp"]
        rgb = np.ascontiguousarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
        rr = M["cara"].detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
        caras = []
        for i, L in enumerate(rr.face_landmarks or []):
            xs = [p.x for p in L]
            ys = [p.y for p in L]
            alto = abs(L[152].y - L[10].y) or 1e-6
            ancho = (L[454].x - L[234].x) or 1e-6
            bs = {}
            if rr.face_blendshapes and i < len(rr.face_blendshapes):
                bs = {c.category_name: c.score for c in rr.face_blendshapes[i]
                      if c.category_name in ("jawOpen", "mouthClose", "mouthFunnel", "mouthPucker",
                                             "mouthSmileLeft", "mouthSmileRight")}
            caras.append({"bbox": [round(min(xs), 4), round(min(ys), 4), round(max(xs), 4), round(max(ys), 4)],
                          "aper": round(abs(L[14].y - L[13].y) / alto, 4),
                          "yaw": round((L[1].x - L[234].x) / ancho - 0.5, 4),
                          "pitch": round((L[1].y - L[10].y) / alto - 0.5, 4),
                          "jaw": round(float(bs.get("jawOpen", -1)), 4),
                          "bs": {k: round(float(v), 3) for k, v in bs.items()}})
        caras.sort(key=lambda c: -(c["bbox"][2] - c["bbox"][0]) * (c["bbox"][3] - c["bbox"][1]))
        out["caras"] = caras
    alfa = None
    if rembg_on:
        with T("rembg_u2net_human_seg"):
            from rembg import remove
            a = remove(bgr[:, :, ::-1], session=M["rembg"], only_mask=True)
            a = np.asarray(a)
            alfa = cv2.resize(a, (64, 112), interpolation=cv2.INTER_AREA)
    return out, alfa


def extraer(video, hasta, rembg_on=False, fps=FPS_F):
    """Medidas por cuadro (a `fps`) de UN video hasta `hasta` s -> (filas, alfas|None, segundos por herramienta). No toca la
    verdad ni rutas de R68: la usa la integración `scripts/analisis/sin_gemini.py` (rembg_on=False: ningún clasificador usa el
    alfa). Va DENTRO de `with gpu(...)`: sin el candado FALLA (no hay candado de mentira)."""
    from scripts.comun import gpu_lock
    gpu_lock.exigir("banco B features")
    T = Reloj()
    t0 = time.time()
    M = cargar_modelos(rembg_on)
    T.t["carga_modelos"] = time.time() - t0
    filas, alfas = [], []
    for t, bgr in cuadros_rgb(video, fps, hasta):
        o, a = medir_cuadro(M, bgr, T, rembg_on)
        o["t"] = round(t, 3)
        filas.append(o)
        if a is not None:
            alfas.append(a)
    del M
    try:
        import torch
        torch.cuda.empty_cache()
    except Exception:  # noqa: BLE001
        pass
    seg = {k: round(v, 1) for k, v in T.t.items()}
    seg["total"] = round(time.time() - t0, 1)
    return filas, (alfas or None), seg


def procesar(ref, rembg_on=True):
    video = VIDEOS / f"{ref}.mp4"
    hasta = hasta_de(ref)
    with gpu(f"banco B features {ref}"):
        filas, alfas, seg = extraer(video, hasta, rembg_on)
    alfas = alfas or []
    guardar(CACHE / f"{ref}_f.json", {"ref": ref, "fps": FPS_F, "hasta": hasta, "cuadros": filas, "_seg": seg})
    if alfas:
        np.savez_compressed(CACHE / f"{ref}_alfa.npz", alfa=np.array(alfas, np.uint8))
    print(ref, len(filas), "cuadros", seg, flush=True)


def main():
    a = sys.argv[1:]
    solo = a[a.index("--solo") + 1] if "--solo" in a else None
    rembg_on = "--sin-rembg" not in a
    for ref in REFS:
        if solo and ref != solo:
            continue
        procesar(ref, rembg_on)


if __name__ == "__main__":
    main()
