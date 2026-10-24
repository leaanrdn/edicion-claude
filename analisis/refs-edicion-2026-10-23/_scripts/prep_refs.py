# -*- coding: utf-8 -*-
"""Preparación MECÁNICA (0 tokens) de las 16 referencias de edición (23-10).
    python prep_refs.py <OUT> [v01,v02] [copy,cuts,frames,whisper]
Por video: cuts.json (escena ffmpeg) · ocr.json (RapidOCR 3 fps) · pose.json (YOLO pose, persona principal)
· zoom.json (escala ORB entre cuadros consecutivos) · sheets/sNN.jpg (1 cuadro/s, 6x2, con tiempo) · words.json.
Cachea: lo que ya existe no se rehace."""
import sys, os, json, glob, shutil, subprocess, re, time
import numpy as np, cv2

REPO = r"C:\Users\user\Downloads\EdicionClaude"
DL = r"C:\Users\user\Downloads"
OUT = sys.argv[1]
ONLY = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else None
STEPS = sys.argv[3].split(",") if len(sys.argv) > 3 else ["copy", "cuts", "frames", "whisper"]
FPS = 3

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
    m = glob.glob(os.path.join(DL, pref + "*.mp4"))
    assert len(m) == 1, (vid, m)
    if not os.path.exists(dst):
        shutil.copy2(m[0], dst)
    return os.path.basename(m[0]), dst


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
    ocr = RapidOCR()
    pose = YOLO(os.path.join(REPO, "yolov8n-pose.pt"))
    orb = cv2.ORB_create(nfeatures=800)
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    W, H = info["w"], info["h"]
    os.makedirs(os.path.join(d, "sheets"), exist_ok=True)
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"fps={FPS}", "-f", "rawvideo",
                             "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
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
        t = round(i / FPS, 3)
        res, _ = ocr(fr)
        lines = []
        for box, txt, sc in (res or []):
            if float(sc) < 0.6 or not txt.strip():
                continue
            xs = [p[0] for p in box]; ys = [p[1] for p in box]
            lines.append([int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys)), txt.strip(), round(float(sc), 2)])
        O.append([t, lines])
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
        if i % FPS == 0:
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
        log(vid, "whisper", lang)
        if lang == "es":
            texto, words, aviso = T.transcribir(src, model)
        else:
            r = model.transcribe(src, language=lang, word_timestamps=True, fp16=False)
            texto, words, aviso = r["text"].strip(), T._palabras(r), ""
        json.dump({"language": lang, "text": texto, "words": words, "aviso": aviso},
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
        name, src = step_copy(vid, pref)
        info = probe(src)
        idx[vid] = {"archivo": name, "lang": lang, **info}
        json.dump(idx, open(idx_f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        todo.append((vid, src, d, lang))
        if "cuts" in STEPS:
            step_cuts(vid, src, d)
        if "frames" in STEPS:
            t0 = time.time()
            step_frames(vid, src, d, info)
            log(vid, "frames", round(time.time() - t0), "s")
    if "whisper" in STEPS:
        step_whisper(todo)
    log("FIN")


if __name__ == "__main__":
    main()
