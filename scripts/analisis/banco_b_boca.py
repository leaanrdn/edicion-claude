# -*- coding: utf-8 -*-
"""BANCO B · apertura de boca por cuadro (20 fps) con mediapipe face landmarker sobre el RECORTE de la persona que
detecta YOLOv8n-pose (la cara del que habla suele ser chica en cuadro: mediapipe sobre el cuadro entero no la ve).

    .venv-voz/Scripts/python.exe scripts/analisis/banco_b_boca.py [--solo R68-jj5]

Escribe cache/<ref>_boca.json: por cuadro t, ok, jaw (blendshape jawOpen), aper (labio inf-sup / alto de cara),
yaw, pitch, cara_h (alto de cara / alto del cuadro), movimiento de la boca (|diferencia de cuadros| en la caja de la
boca, gris), y la envolvente RMS del audio (cache/<ref>_rms.json). GPU (YOLO) dentro de `with gpu(...)`.

`extraer(video, hasta)` es la función SIN verdad ni rutas de R68 (la usa `scripts/analisis/sin_gemini.py`): sin el candado
de GPU FALLA en voz alta (`gpu_lock.exigir`).
"""
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banco_b_comun import CACHE, REFS, VIDEOS, RAIZ, Reloj, cuadros_rgb, guardar, hasta_de  # noqa: E402

from scripts.comun.gpu_lock import gpu  # noqa: E402

FPS_B = 20
W, H = 540, 960


def rms_audio(video, hasta, fps=FPS_B):
    cmd = ["ffmpeg", "-v", "error", "-t", str(hasta), "-i", str(video), "-vn", "-ac", "1", "-ar", "16000",
           "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32)
    paso = 16000 // fps
    n = len(x) // paso
    if n == 0:
        return []
    v = x[:n * paso].reshape(n, paso)
    return [round(float(np.sqrt((r * r).mean())), 5) for r in v]


def extraer(video, hasta):
    """-> (filas por cuadro a FPS_B, rms por cuadro, segundos por herramienta). DENTRO de `with gpu(...)`."""
    from scripts.comun import gpu_lock
    gpu_lock.exigir("banco B boca")
    import cv2
    import mediapipe as mp
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    from ultralytics import YOLO
    T = Reloj()
    t0 = time.time()
    op = vision.FaceLandmarkerOptions(
        base_options=mpt.BaseOptions(model_asset_path=str(RAIZ / "scripts" / "banco" / "face_landmarker.task")),
        running_mode=vision.RunningMode.IMAGE, num_faces=1, min_face_detection_confidence=0.3,
        min_face_presence_confidence=0.3, output_face_blendshapes=True)
    fl = vision.FaceLandmarker.create_from_options(op)
    filas = []
    prev_gray = None
    yolo = YOLO(str(RAIZ / "yolov8n-pose.pt"))
    for t, bgr in cuadros_rgb(video, FPS_B, hasta, W, H):
        fila = {"t": round(t, 2), "ok": 0}
        with T("yolo"):
            r = yolo(bgr, verbose=False, conf=0.25, device=0)[0]
        cajas = []
        if r.boxes is not None and len(r.boxes):
            bx = r.boxes.xyxy.cpu().numpy()
            kp = r.keypoints.data.cpu().numpy() if r.keypoints is not None else None
            for i in range(len(bx)):
                cajas.append((bx[i], None if kp is None else kp[i]))
            cajas.sort(key=lambda c: -(c[0][2] - c[0][0]) * (c[0][3] - c[0][1]))
        # recorte de cabeza: de los keypoints de cara si los hay; si no, el tercio de arriba de la persona
        crops = []
        for b, k in cajas[:2]:
            x0, y0, x1, y1 = [float(v) for v in b]
            cara = None
            if k is not None and (k[[0, 1, 2, 3, 4], 2] > 0.4).sum() >= 2:
                pts = k[[0, 1, 2, 3, 4]]
                pts = pts[pts[:, 2] > 0.4]
                cx, cy = pts[:, 0].mean(), pts[:, 1].mean()
                ancho = max(pts[:, 0].max() - pts[:, 0].min(), 8) * 3.2
                cara = (cx - ancho, cy - ancho * 0.9, cx + ancho, cy + ancho * 1.1)
            if cara is None:
                hh = (y1 - y0) * 0.42
                ww = x1 - x0
                cara = (x0 - 0.1 * ww, y0, x1 + 0.1 * ww, y0 + hh)
            crops.append(cara)
        crops.append((0, 0, W, H))          # cuadro entero como ultimo recurso (cabezas grandes / 3D)
        for (a, b_, c, d) in crops:
            a, b_, c, d = max(0, int(a)), max(0, int(b_)), min(W, int(c)), min(H, int(d))
            if c - a < 16 or d - b_ < 16:
                continue
            crop = bgr[b_:d, a:c]
            s = 384 / max(crop.shape[:2])
            if s > 1.0:
                crop = cv2.resize(crop, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
            with T("mediapipe_cara_recorte"):
                rr = fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB,
                                        data=np.ascontiguousarray(cv2.cvtColor(crop, cv2.COLOR_BGR2RGB))))
            if not rr.face_landmarks:
                continue
            L = rr.face_landmarks[0]
            ch, cw = crop.shape[:2]
            sc = 1.0 / s if s > 1.0 else 1.0
            alto = abs(L[152].y - L[10].y) or 1e-6
            ancho_c = (L[454].x - L[234].x) or 1e-6
            bs = {c_.category_name: c_.score for c_ in rr.face_blendshapes[0]} if rr.face_blendshapes else {}
            # caja de la boca en px del cuadro (landmarks 61,291 comisuras; 13/14 labios; 0/17 bordes)
            mx = [L[i].x for i in (61, 291, 0, 17, 13, 14)]
            my = [L[i].y for i in (61, 291, 0, 17, 13, 14)]
            fx_ = [L[i].x for i in (10, 67, 297, 109, 338, 9, 107, 336)]
            fy_ = [L[i].y for i in (10, 67, 297, 109, 338, 9, 107, 336)]
            frente = [round((a + min(fx_) * cw * sc) / W, 4), round((b_ + min(fy_) * ch * sc) / H, 4),
                      round((a + max(fx_) * cw * sc) / W, 4), round((b_ + max(fy_) * ch * sc) / H, 4)]
            bx0 = a + min(mx) * cw * sc
            bx1 = a + max(mx) * cw * sc
            by0 = b_ + min(my) * ch * sc
            by1 = b_ + max(my) * ch * sc
            fila.update({"ok": 1, "jaw": round(float(bs.get("jawOpen", 0)), 4),
                         "aper": round(abs(L[14].y - L[13].y) / alto, 4),
                         "yaw": round((L[1].x - L[234].x) / ancho_c - 0.5, 4),
                         "pitch": round((L[1].y - L[10].y) / alto - 0.5, 4),
                         "cara_h": round(alto * ch * sc / H, 4),
                         "cara_cx": round((a + (L[1].x) * cw * sc) / W, 4),
                         "cara_cy": round((b_ + (L[1].y) * ch * sc) / H, 4),
                         "frente": frente,
                         "boca": [round(bx0 / W, 4), round(by0 / H, 4), round(bx1 / W, 4), round(by1 / H, 4)]})
            if bs:
                # mirada de los OJOS (07-11, para «habla a cámara»): + = hacia la derecha de la imagen / arriba.
                # Se GUARDA para calibrar; habla_camara.py todavía no la usa en la decisión.
                g_ = lambda k: float(bs.get(k, 0))  # noqa: E731
                fila["ojo_h"] = round(((g_("eyeLookOutLeft") + g_("eyeLookInRight"))
                                       - (g_("eyeLookInLeft") + g_("eyeLookOutRight"))) / 2, 4)
                fila["ojo_v"] = round(((g_("eyeLookUpLeft") + g_("eyeLookUpRight"))
                                       - (g_("eyeLookDownLeft") + g_("eyeLookDownRight"))) / 2, 4)
            break
        g = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).astype(np.float32)
        if prev_gray is not None:
            fila["gmov"] = round(float(np.abs(g[::4, ::4] - prev_gray[::4, ::4]).mean()), 3)
        if fila["ok"] and prev_gray is not None:
            x0, y0, x1, y1 = fila["boca"]
            xs = slice(max(0, int(x0 * W) - 4), min(W, int(x1 * W) + 5))
            ys = slice(max(0, int(y0 * H) - 4), min(H, int(y1 * H) + 5))
            if xs.stop - xs.start > 3 and ys.stop - ys.start > 3:
                fila["mov"] = round(float(np.abs(g[ys, xs] - prev_gray[ys, xs]).mean()), 3)
            x0, y0, x1, y1 = fila["frente"]
            xs = slice(max(0, int(x0 * W)), min(W, int(x1 * W) + 1))
            ys = slice(max(0, int(y0 * H)), min(H, int(y1 * H) + 1))
            if xs.stop - xs.start > 3 and ys.stop - ys.start > 3:
                fila["movf"] = round(float(np.abs(g[ys, xs] - prev_gray[ys, xs]).mean()), 3)
        prev_gray = g
        filas.append(fila)
    del yolo
    try:
        import torch
        torch.cuda.empty_cache()
    except Exception:  # noqa: BLE001
        pass
    seg = {k: round(v, 1) for k, v in T.t.items()}
    seg["total"] = round(time.time() - t0, 1)
    seg["fps"] = FPS_B
    return filas, rms_audio(video, hasta), seg


def procesar(ref):
    video = VIDEOS / f"{ref}.mp4"
    hasta = hasta_de(ref)
    with gpu(f"banco B boca {ref}"):
        filas, rms, seg = extraer(video, hasta)
    guardar(CACHE / f"{ref}_boca.json", {"ref": ref, "fps": FPS_B, "hasta": hasta, "cuadros": filas, "_seg": seg})
    guardar(CACHE / f"{ref}_rms.json", {"fps": FPS_B, "rms": rms})
    print(ref, len(filas), "cuadros", seg, flush=True)


def main():
    a = sys.argv[1:]
    solo = a[a.index("--solo") + 1] if "--solo" in a else None
    for ref in REFS:
        if solo and ref != solo:
            continue
        procesar(ref)


if __name__ == "__main__":
    main()
