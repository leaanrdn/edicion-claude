# -*- coding: utf-8 -*-
"""Preparación MECÁNICA (0 tokens) de las 16 referencias de edición (23-10).
    python prep_refs.py <OUT> [v01,v02] [copy,cuts,frames,eventos,zoomfondo,whisper] [--paso N]
Por video: cuts.json (escena ffmpeg) · ocr.json (RapidOCR) · pose.json (YOLO pose, persona principal, 3 por s)
· zoom.json (escala ORB entre cuadros analizados seguidos) · eventos.json (INSERTS / pip / carteles: `eventos_video.py`)
· zoom_fondo.json (25-10: zoom por plano medido en el FONDO sin persona ni textos; cabeza de respaldo — manda sobre zoom.json)
· sheets/sNN.jpg (1 cuadro/s, 6x2, con tiempo) · words.json · _tiempos.json (segundos por parte).
24-10 (Leandro): textos en pantalla (OCR) y zoom (ORB) CADA 2 CUADROS del video (`PASO`); la cabeza (YOLO) sigue a 3 por s.
`--paso 10` = como el 23-10 (3 por s a 30 fps), para comparar. Sólo para el análisis de RECURSOS DE EDICIÓN.
Cachea: lo que ya existe no se rehace.
29-10 (2.ª vez que se usa → reusable): `--refs <refs.json>` = lista [{id, archivo (ruta ABSOLUTA), lang}] en vez de los 16
del 23-10 fijos (sin el flag, todo igual). Un video de menos de 720 de ancho (v20 = 360x640) se copia ESCALADO a 720 (lanczos):
así los umbrales en px de toda la cadena (tarados a 720) valen igual y build_timeline lleva a 1080 con K = 1,5; el index guarda
`escalado_de`. `--ocr-gpu` = RapidOCR en CUDA en el paso «frames» (0,053 vs 0,15 s/cuadro, 29-10); mirar `nvidia-smi` antes.
Whisper: con `lang` es se detecta el idioma en los primeros 30 s; si sale otro con p ≥ 0,7, se usa ese (queda en words.json)."""
import sys, os, json, glob, shutil, subprocess, re, time
import numpy as np, cv2

REPO = r"C:\Users\user\Downloads\EdicionClaude"
DL = r"C:\Users\user\Downloads"
FUENTES = [DL, os.path.join(DL, "ASK CLAUDE")]   # 24-10: las 16 referencias se movieron a Downloads/ASK CLAUDE
VENV_VOZ = os.path.join(REPO, ".venv-voz", "Scripts", "python.exe")
FPS = 3            # YOLO (cabeza/mentón/hombros) por segundo, como el 23-10
PASO = 2           # textos (OCR) y zoom (ORB): 1 de cada PASO cuadros del video
ARGS = sys.argv[1:]
if "--paso" in ARGS:
    _i = ARGS.index("--paso"); PASO = max(1, int(ARGS[_i + 1])); del ARGS[_i:_i + 2]
REFS = None        # 29-10: --refs <refs.json>
if "--refs" in ARGS:
    _i = ARGS.index("--refs"); REFS = ARGS[_i + 1]; del ARGS[_i:_i + 2]
OCR_GPU = "--ocr-gpu" in ARGS
if OCR_GPU:
    ARGS.remove("--ocr-gpu")
ANCHO_MIN = 720    # 29-10: debajo de esto el mp4 se copia escalado a 720 de ancho
OUT = ARGS[0]
ONLY = ARGS[1].split(",") if len(ARGS) > 1 and ARGS[1] else None
STEPS = ARGS[2].split(",") if len(ARGS) > 2 else ["copy", "cuts", "frames", "eventos", "zoomfondo", "whisper"]

VIDS = [
    ("v01", "La estructura de una marca que factura 142", "es"),
    ("v02", "y que bonito es poder vivir con este don", "es"),
    ("v03", "El tema no es el problema, es c", "es"),
    ("v04", "Muchas veces un v*deo no despega", "es"),
    ("v05", "Asi te vas a convertir en un editor 10-10", "es"),
    ("v06", "C*mo cambiar tu identidad r", "es"),
    ("v07", "Si le ped*s a Claude", "es"),
    ("v08", "Drop *EDIT* below", "en"),
    ("v09", "Hay claves del *xito", "es"),
    ("v10", "comenta *PILARES*", "es"),
    ("v11", "Comenta *P*ginas*", "es"),
    ("v12", "Comenta *EDITAR*", "es"),
    ("v13", "*Cu*ntas veces debes publicar", "es"),
    ("v14", "La importancia del Branding Visual", "es"),
    ("v15", "My Video vs. My Script", "en"),
    ("v16", "Est*s 3 p*ginas", "es"),
    # 23-10 noche, Leandro: «también analizar a fondo estos» — los 6 hooks de H62 (subcarpeta propia en Downloads)
    ("h1", "H62-HOOK1/H62-HOOK1", "es"),
    ("h2", "H62-HOOK2/H62-HOOK2", "es"),
    ("h3", "H62-HOOK3/H62-HOOK3", "es"),
    ("h4", "H62-HOOK4/H62-HOOK4", "es"),
    ("h5", "H62-HOOK5/H62-HOOK5", "es"),
    ("h6", "H62-HOOK6/H62-HOOK6", "es"),
]
if REFS:
    # 29-10: la lista viene de afuera; `archivo` es una ruta absoluta (nombres con emojis/comillas: se resuelven con glob al
    # armar el refs.json, nunca a mano en bash)
    VIDS = [(r["id"], r["archivo"], r.get("lang", "es")) for r in json.load(open(REFS, encoding="utf-8"))]


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def probe(f):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate:format=duration", "-of", "json", f],
                       capture_output=True, text=True).stdout
    j = json.loads(o)
    s = j["streams"][0]
    n, d = s["r_frame_rate"].split("/")
    return {"w": s["width"], "h": s["height"], "fps": round(int(n) / int(d), 3),
            "dur": round(float(j["format"]["duration"]), 3)}


def step_copy(vid, pref):
    dst = os.path.join(OUT, f"{vid}.mp4")
    if os.path.isabs(pref) and os.path.exists(pref):        # 29-10: --refs trae la ruta absoluta
        m = [pref]
    else:
        # 25-10: los hooks de H62 ya no están en su subcarpeta: también se busca el nombre suelto (ASK CLAUDE/H62-HOOK2.mp4)
        m = next((x for x in (glob.glob(os.path.join(f, p + "*.mp4")) for f in FUENTES
                              for p in dict.fromkeys((pref, os.path.basename(pref)))) if x), [])
    assert len(m) == 1, (vid, m)
    escalado = None
    if not os.path.exists(dst):
        o = probe(m[0])
        if o["w"] < ANCHO_MIN:
            # 29-10 (v20 = 360x640): copia ESCALADA a 720 de ancho; el audio va tal cual (Whisper)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", m[0], "-vf", f"scale={ANCHO_MIN}:-2:flags=lanczos",
                            "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", dst],
                           check=True)
            escalado = f"{o['w']}x{o['h']}"
        else:
            shutil.copy2(m[0], dst)
    return os.path.basename(m[0]), dst, escalado


def step_cuts(vid, src, d):
    out = os.path.join(d, "cuts.json")
    if os.path.exists(out):
        return
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-an", "-vf",
                        "scale=180:320,select='gt(scene,0.15)',metadata=print", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="ignore")
    cuts, t = [], None
    for ln in p.stderr.splitlines():
        m = re.search(r"pts_time:([\d.]+)", ln)
        if m:
            t = float(m.group(1))
        m = re.search(r"lavfi\.scene_score=([\d.]+)", ln)
        if m and t is not None:
            cuts.append([round(t, 3), round(float(m.group(1)), 3)])
            t = None
    json.dump(cuts, open(out, "w"), indent=0)


def step_frames(vid, src, d, info):
    if all(os.path.exists(os.path.join(d, x)) for x in ("ocr.json", "pose.json", "zoom.json")):
        return
    from rapidocr_onnxruntime import RapidOCR
    from ultralytics import YOLO
    if OCR_GPU:
        import torch  # noqa: F401  (trae las DLL de cuDNN/cuBLAS que onnxruntime-gpu necesita; = eventos_video.py)
        ocr = RapidOCR(det_use_cuda=True, cls_use_cuda=True, rec_use_cuda=True)
    else:
        ocr = RapidOCR()
    pose = YOLO(os.path.join(REPO, "yolov8n-pose.pt"))
    orb = cv2.ORB_create(nfeatures=800)
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    W, H, fps_v = info["w"], info["h"], info["fps"]
    cada_pose = max(1, round(fps_v / FPS))      # 30 fps -> 1 de cada 10 cuadros
    cada_hoja = max(1, round(fps_v))            # 1 por segundo
    os.makedirs(os.path.join(d, "sheets"), exist_ok=True)
    # 24-10: se leen TODOS los cuadros y cada parte toma los suyos (OCR/zoom cada PASO, YOLO cada `cada_pose`)
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo",
                             "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    seg = {"ocr": 0.0, "pose": 0.0, "zoom": 0.0}
    O, P, Z = [], [], []
    prev = None
    tiles = []
    TW, TH, LB = 240, 427, 24
    sheet_i = 0

    def flush(tiles, k):
        cols, rows = 6, 2
        sh = np.full((rows * (TH + LB), cols * TW, 3), 255, np.uint8)
        for j, (tt, im) in enumerate(tiles):
            r, c = divmod(j, cols)
            y0, x0 = r * (TH + LB), c * TW
            sh[y0 + LB:y0 + LB + TH, x0:x0 + TW] = im
            cv2.putText(sh, f"{tt:.0f}s", (x0 + 6, y0 + 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
            cv2.rectangle(sh, (x0, y0 + LB), (x0 + TW - 1, y0 + LB + TH - 1), (180, 180, 180), 1)
        cv2.imwrite(os.path.join(d, "sheets", f"s{k:02d}.jpg"), sh, [cv2.IMWRITE_JPEG_QUALITY, 82])

    i = 0
    while True:
        buf = proc.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        t = round(i / fps_v, 3)
        if i % PASO == 0:
            t0 = time.time()
            res, _ = ocr(fr)
            lines = []
            for box, txt, sc in (res or []):
                if float(sc) < 0.6 or not txt.strip():
                    continue
                xs = [p[0] for p in box]; ys = [p[1] for p in box]
                lines.append([int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys)), txt.strip(), round(float(sc), 2)])
            O.append([t, lines])
            seg["ocr"] += time.time() - t0
            t0 = time.time()
            g = cv2.cvtColor(cv2.resize(fr, (W // 2, H // 2)), cv2.COLOR_BGR2GRAY)
            kpp, des = orb.detectAndCompute(g, None)
            if prev is not None and des is not None and prev[1] is not None:
                ms = bf.match(prev[1], des)
                if len(ms) >= 25:
                    a = np.float32([prev[0][m.queryIdx].pt for m in ms]); b = np.float32([kpp[m.trainIdx].pt for m in ms])
                    M, inl = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=3)
                    if M is not None:
                        s = float(np.sqrt(M[0, 0] ** 2 + M[1, 0] ** 2))
                        Z.append([t, round(s, 4), round(float(M[0, 2]) * 2, 1), round(float(M[1, 2]) * 2, 1),
                                  int(inl.sum()), len(ms)])
                    else:
                        Z.append([t, None])
                else:
                    Z.append([t, None])
            prev = (kpp, des)
            seg["zoom"] += time.time() - t0
        if i % cada_pose == 0:
            t0 = time.time()
            r = pose(fr, verbose=False, device="cpu", imgsz=640)[0]
            best = None
            if r.boxes is not None and len(r.boxes):
                bx = r.boxes.xyxy.cpu().numpy(); cf = r.boxes.conf.cpu().numpy()
                kp = r.keypoints.xy.cpu().numpy() if r.keypoints is not None else None
                kc = r.keypoints.conf.cpu().numpy() if (r.keypoints is not None and r.keypoints.conf is not None) else None
                areas = [(b[2] - b[0]) * (b[3] - b[1]) if c > 0.4 else 0 for b, c in zip(bx, cf)]
                j = int(np.argmax(areas))
                if areas[j] > 0:
                    k = {}
                    if kp is not None:
                        for name, idx in (("nariz", 0), ("ojoI", 1), ("ojoD", 2), ("orejaI", 3), ("orejaD", 4),
                                          ("hombroI", 5), ("hombroD", 6)):
                            if kc is None or kc[j][idx] > 0.5:
                                k[name] = [int(kp[j][idx][0]), int(kp[j][idx][1])]
                    best = {"box": [int(v) for v in bx[j]], "n": int(sum(1 for a in areas if a > 0)), "kp": k}
            P.append([t, best])
            seg["pose"] += time.time() - t0
        if i % cada_hoja == 0:
            tiles.append((t, cv2.resize(fr, (TW, TH), interpolation=cv2.INTER_AREA)))
            if len(tiles) == 12:
                flush(tiles, sheet_i); sheet_i += 1; tiles = []
        i += 1
    if tiles:
        flush(tiles, sheet_i)
    proc.wait()
    json.dump(O, open(os.path.join(d, "ocr.json"), "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(P, open(os.path.join(d, "pose.json"), "w"))
    json.dump(Z, open(os.path.join(d, "zoom.json"), "w"))
    json.dump({"paso": PASO, "fps_video": fps_v, "cuadros_video": i, "cuadros_ocr": len(O), "cuadros_pose": len(P),
               "ocr_en": "gpu" if OCR_GPU else "cpu", "seg": {k: round(v, 1) for k, v in seg.items()}},
              open(os.path.join(d, "_tiempos.json"), "w"), indent=1)


def step_eventos(vid, src, d):
    """24-10 (Leandro): INSERTS, pip y carteles con `scripts/verificar/eventos_video.py` (lee TODOS los cuadros en chico;
    las semillas de cartel, cada `min(PASO, 3)` cuadros). Corre con `.venv-voz`, sin ventana."""
    out = os.path.join(d, "eventos.json")
    if os.path.exists(out):
        return
    t0 = time.time()
    r = subprocess.run([VENV_VOZ, os.path.join(REPO, "scripts", "verificar", "eventos_video.py"), src, "--out", out,
                        "--dec-islas", str(min(PASO, 3)), "--cache-dir", os.path.join(d, "_eventos")],
                       capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env={**os.environ, "PYTHONUTF8": "1"}, creationflags=0x08000000)
    ult = ((r.stdout or "") + (r.stderr or "")).strip().splitlines()
    log(vid, "eventos", round(time.time() - t0), "s ·", ult[-1][:220] if ult else f"rc {r.returncode}")


FONDO_MIN = 50     # puntos del fondo (inliers medianos) para creerle; menos -> la cabeza (distancia entre ojos) de respaldo


def _eventos_zoom(serie, dt):
    """cambio ≥ 6 % en ~0,1 s (sigue mientras siga del mismo lado ≥ 2 % por paso) -> SECO (≤ 0,2 s) / rápido."""
    if len(serie) < 4:
        return []
    v = [st_median([x[1] for x in serie[max(0, k - 2):k + 3]]) for k in range(len(serie))]   # mediana de 5: saca el ruido
    n = max(1, round(0.1 / dt))
    ev, k = [], 0
    while k + n < len(v):
        r = v[k + n] / v[k]
        if abs(r - 1) >= 0.06:
            j = k + n
            while j + 1 < len(v) and abs(v[j + 1] / v[j] - 1) >= 0.02 and (v[j + 1] / v[j] - 1) * (r - 1) > 0:
                j += 1
            ev.append({"t": serie[k][0], "hasta": serie[j][0], "escala": round(v[j] / v[k], 3),
                       "tipo": "SECO" if serie[j][0] - serie[k][0] <= 0.2 else "rápido"})
            k = j
        else:
            k += 1
    return ev


def st_median(x):
    return float(np.median(x))


def _iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - ix * iy
    return ix * iy / u if u > 0 else 0.0


def step_zoomfondo(vid, src, d, info):
    """25-10 (Leandro: «por la cabeza, aunque preferiría el fondo»): ZOOM por plano medido en el FONDO = puntos ORB del cuadro
    SIN la persona (caja YOLO +8 %) y SIN los textos (cajas OCR +20 px), contra el 1.er cuadro del plano (se re-ancla si se
    pierden puntos), cada PASO cuadros. En H62-HOOK2 la cabeza mintió en «BRONCA» y el ORB de cuadro entero lo dejó en 1,00.
    Si el fondo tiene < FONDO_MIN puntos (pantalla lisa, croma, persona que llena el cuadro) va la CABEZA de respaldo.
    -> zoom_fondo.json: por plano {t0, t1, metodo fondo|cabeza|—, puntos, neto, min, max, eventos, serie}."""
    import bisect
    out = os.path.join(d, "zoom_fondo.json")
    if os.path.exists(out):
        return
    from ultralytics import YOLO
    yolo = YOLO(os.path.join(REPO, "yolov8n-pose.pt"))
    orb = cv2.ORB_create(3000)
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    ocr = json.load(open(os.path.join(d, "ocr.json"), encoding="utf-8"))
    ot = [o[0] for o in ocr]
    W, H, fps_v = info["w"], info["h"], info["fps"]
    cortes = [c[0] for c in json.load(open(os.path.join(d, "cuts.json"))) if c[1] >= 0.35]   # = HARD de build_timeline
    bordes = [0.0] + cortes + [info["dur"]]
    dt = PASO / fps_v
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                            stdout=subprocess.PIPE)
    planos = [{"t0": round(a, 3), "t1": round(b, 3), "fondo": [], "cabeza": [], "puntos": []}
              for a, b in zip(bordes[:-1], bordes[1:])]
    p, ref, i = 0, None, 0
    while True:
        buf = proc.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        t = i / fps_v
        i += 1
        while p < len(planos) and t >= planos[p]["t1"] - 0.03:
            p += 1; ref = None
        if p >= len(planos):
            continue
        pl = planos[p]
        if t < pl["t0"] + 0.05 or (i - 1 - round((pl["t0"] + 0.05) * fps_v)) % PASO:
            continue
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        m = np.full((H, W), 255, np.uint8)
        r = yolo(fr, verbose=False, device="cpu", imgsz=640)[0]
        ojos, hombros, mejor = None, None, None
        if r.boxes is not None and len(r.boxes):
            bx = r.boxes.xyxy.cpu().numpy(); cf = r.boxes.conf.cpu().numpy()
            kp = r.keypoints.xy.cpu().numpy() if r.keypoints is not None else None
            kc = r.keypoints.conf.cpu().numpy() if (r.keypoints is not None and r.keypoints.conf is not None) else None
            cand = []
            for q, ((x0, y0, x1, y1), c) in enumerate(zip(bx, cf)):
                if c > 0.3:
                    ex, ey = (x1 - x0) * 0.08, (y1 - y0) * 0.08
                    m[int(max(0, y0 - ey)):int(min(H, y1 + ey)), int(max(0, x0 - ex)):int(min(W, x1 + ex))] = 0
                    # conf ≥ 0,7: con 0,59-0,63 los ojos bailan ±13 % (H62 12,50) y salía un zoom SECO falso
                    if c >= 0.7 and kp is not None and kc is not None and kc[q][1] > 0.5 and kc[q][2] > 0.5:
                        o_ = float(np.hypot(*(kp[q][1] - kp[q][2])))
                        if o_ < 0.5 * (x1 - x0):       # ojos más separados que media caja = puntos basura (H62 37,37: 871 px)
                            cand.append((q, o_, (x0, y0, x1, y1)))
            # la MISMA persona en todo el plano (con 2 personas la más grande se alterna y la cabeza «salta», H62 12,40)
            if cand:
                mejor = max(cand, key=lambda c_: _iou(c_[2], pl.get("caja")) if pl.get("caja") is not None
                            else (c_[2][2] - c_[2][0]) * (c_[2][3] - c_[2][1]))
                if pl.get("caja") is not None and _iou(mejor[2], pl["caja"]) < 0.3:
                    mejor = None
            if mejor:
                q, ojos, pl["caja"] = mejor
                hombros = float(np.hypot(*(kp[q][5] - kp[q][6]))) if kc[q][5] > 0.5 and kc[q][6] > 0.5 else None
        k = min(bisect.bisect_left(ot, t), len(ot) - 1)
        for j in (k - 1, k, k + 1):
            if 0 <= j < len(ocr):
                for x0, y0, x1, y1, *_ in ocr[j][1]:
                    m[max(0, int(y0) - 20):int(y1) + 20, max(0, int(x0) - 20):int(x1) + 20] = 0
        if ojos:
            pl["cabeza"].append((round(t, 3), ojos, hombros))
        kpo, de = orb.detectAndCompute(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), m)
        if ref is None:
            if de is not None and len(kpo) > 20:
                ref = (kpo, de, 1.0)
                pl["fondo"].append((round(t, 3), 1.0)); pl["puntos"].append(len(kpo))
            continue
        s_, inl = None, 0
        if de is not None and len(kpo) > 20:
            ms = bf.match(ref[1], de)
            if len(ms) >= 12:
                p0 = np.float32([ref[0][x.queryIdx].pt for x in ms]); p1 = np.float32([kpo[x.trainIdx].pt for x in ms])
                M, il = cv2.estimateAffinePartial2D(p0, p1, method=cv2.RANSAC, ransacReprojThreshold=3)
                if M is not None and il.sum() >= 10:
                    s_, inl = ref[2] * float(np.hypot(M[0, 0], M[1, 0])), int(il.sum())
        pl["puntos"].append(inl)
        if s_ is not None:
            pl["fondo"].append((round(t, 3), round(s_, 4)))
            if inl < 40:                 # se van perdiendo puntos (zoom grande / paneo): se re-ancla en este cuadro
                ref = (kpo, de, s_)
    proc.wait()
    res = []
    for pl in planos:
        pts = int(np.median(pl["puntos"])) if pl["puntos"] else 0
        if pts >= FONDO_MIN and len(pl["fondo"]) >= 4:
            met, serie = "fondo", pl["fondo"]
        elif len(pl["cabeza"]) >= 6:
            b0 = st_median([x[1] for x in pl["cabeza"][:4]])
            met, serie = "cabeza", [(t, round(v / b0, 4)) for t, v, _ in pl["cabeza"]]
        else:
            res.append({"t0": pl["t0"], "t1": pl["t1"], "metodo": "—", "puntos": pts}); continue
        v = [x[1] for x in serie]
        ev, mueve = _eventos_zoom(serie, dt), []
        if met == "cabeza":
            # un zoom agranda IGUAL cabeza y hombros; si la cabeza crece y los hombros no (se inclina) o es la persona del
            # b-roll que se acerca/aleja, no es zoom (H62-HOOK2: «bronca» +14 % cabeza, +4,7 % hombros; 12,40 · 37,27 = b-roll)
            hs = {t: h for t, _, h in pl["cabeza"] if h}
            for e in list(ev):
                h0 = [hs[t] for t in hs if abs(t - e["t"]) <= 0.07]; h1 = [hs[t] for t in hs if abs(t - e["hasta"]) <= 0.07]
                rh = st_median(h1) / st_median(h0) if h0 and h1 else None
                if rh is None or abs(rh - 1) < 0.5 * abs(e["escala"] - 1):
                    e["hombros"] = round(rh, 3) if rh else None
                    ev.remove(e); mueve.append(e)
        res.append({"t0": pl["t0"], "t1": pl["t1"], "metodo": met, "puntos": pts, "neto": round(v[-1] / v[0], 3),
                    "min": round(min(v) / v[0], 3), "max": round(max(v) / v[0], 3),
                    "eventos": ev, "se_mueve": mueve, "serie": serie})
    json.dump({"paso": PASO, "fondo_min": FONDO_MIN, "planos": res}, open(out, "w"), indent=0)


def step_whisper(todo):
    sys.path.insert(0, REPO)
    os.chdir(REPO)
    import transcribir as T
    model = None
    for vid, src, d, lang in todo:
        out = os.path.join(d, "words.json")
        if os.path.exists(out):
            continue
        model = model or T.cargar_modelo()
        detectado = None
        if REFS:
            # 29-10 (pedido: «lang = es; si Whisper detecta otro, usá ese»): idioma de los primeros 30 s
            import whisper
            try:
                mel = whisper.log_mel_spectrogram(whisper.pad_or_trim(whisper.load_audio(src)),
                                                  n_mels=model.dims.n_mels).to(model.device)
                _, probs = model.detect_language(mel)
                top = max(probs, key=probs.get)
                detectado = [top, round(float(probs[top]), 3)]
            except Exception as ex:          # sin detección se sigue con el declarado
                log(vid, "whisper: no se pudo detectar el idioma", repr(ex)[:120]); top, probs = lang, {lang: 1.0}
            if top != lang and probs[top] >= 0.7:
                log(vid, "whisper: declarado", lang, "· detectado", top, round(float(probs[top]), 2), "→ se usa", top)
                lang = top
        log(vid, "whisper", lang)
        if lang == "es":
            texto, words, aviso = T.transcribir(src, model)
        else:
            r = model.transcribe(src, language=lang, word_timestamps=True, fp16=False)
            texto, words, aviso = r["text"].strip(), T._palabras(r), ""
        json.dump({"language": lang, "text": texto, "words": words, "aviso": aviso,
                   **({"idioma_detectado": detectado} if detectado else {})},
                  open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)


def main():
    os.makedirs(OUT, exist_ok=True)
    idx_f = os.path.join(OUT, "index.json")
    idx = json.load(open(idx_f, encoding="utf-8")) if os.path.exists(idx_f) else {}
    todo = []
    for vid, pref, lang in VIDS:
        if ONLY and vid not in ONLY:
            continue
        d = os.path.join(OUT, vid); os.makedirs(d, exist_ok=True)
        name, src, escalado = step_copy(vid, pref)
        info = probe(src)
        escalado = escalado or idx.get(vid, {}).get("escalado_de")
        idx[vid] = {"archivo": name, "lang": lang, **info, **({"escalado_de": escalado} if escalado else {})}
        json.dump(idx, open(idx_f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        todo.append((vid, src, d, lang))
        if "cuts" in STEPS:
            step_cuts(vid, src, d)
        if "frames" in STEPS:
            t0 = time.time()
            step_frames(vid, src, d, info)
            log(vid, "frames", round(time.time() - t0), "s", f"(paso {PASO})")
        if "eventos" in STEPS:
            step_eventos(vid, src, d)
        if "zoomfondo" in STEPS:
            t0 = time.time()
            step_zoomfondo(vid, src, d, info)
            log(vid, "zoomfondo", round(time.time() - t0), "s", f"(paso {PASO})")
    if "whisper" in STEPS:
        step_whisper(todo)
    log("FIN")


if __name__ == "__main__":
    main()
