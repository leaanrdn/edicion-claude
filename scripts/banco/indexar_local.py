# -*- coding: utf-8 -*-
"""Índice LOCAL del banco de b-roll (capa 1 del sistema híbrido — `analisis/retencion/SISTEMA-BROLL-A-ARMAR.md`).
Gratis, sin cuota, reproducible. Gemini/Gemma (capa 2) va DESPUÉS y sólo sobre la lista corta.

    python scripts/banco/indexar_local.py                       # todos los módulos, en orden, todo el banco
    python scripts/banco/indexar_local.py --modulos meta,ocr    # sólo esos
    python scripts/banco/indexar_local.py --estado              # cuánto hay hecho por módulo
    python scripts/banco/indexar_local.py --consolidar          # une todo en _INDICE_LOCAL.json
    python scripts/banco/indexar_local.py --validar             # corre los casos de validación del spec
    flags: --procesos N (default 8) · --clips <ruta>… (rutas relativas al banco o absolutas)

⛔ GUARDA A MEDIDA QUE AVANZA (Leandro, 2026-09-24: «puede que tenga que apagar el sistema»):
cada clip terminado se APPENDEA a `_INDICE_LOCAL/<modulo>.jsonl` con flush+fsync. Cortar en
cualquier momento pierde, como mucho, los clips en vuelo. Al relanzar retoma solo: salta todo
(clip, firma) ya presente. Si el clip cambia (tamaño/fecha), se re-analiza.
El orden es MÓDULO por módulo sobre todo el banco (no clip por clip): si se corta, quedan todos los
clips con los módulos baratos completos, que es más útil que pocos clips con todo.

Módulos (en orden):
  meta       ffprobe (dur, res, fps) + cortes internos (ffmpeg scene > 0.30)
  retencion  retencion_plano.medir sobre el clip entero y ventanas de 2 s (foco, acción, arranque,
             avance/tensión, color) → mejor ventana
  ocr        RapidOCR sobre 5 cuadros → texto quemado
  pose       YOLO-pose ~8 fps → velocidad ABSOLUTA de manos y cabeza (fracción del alto por s),
             tramo quieto más largo, mejor ventana 2 s. ⛔ nunca umbral relativo al clip
  siglip     SigLIP: embedding de 3 cuadros (búsqueda por frase, duplicados) + zero-shot (noche,
             exterior, estilo, frasco, audífono, pastillas…)
  cara       mediapipe FaceMesh ~8 fps → boca que se mueve como hablando, mira a cámara
  arcface    misma persona entre clips + género/edad (`arcface_banco.py`: .onnx de buffalo_l con
             onnxruntime + mediapipe; insightface no instala en Windows sin compilador).
             Mismo avatar 0,92 · distinto ≤0,31 → umbral 0,45.
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

# ⚠ RAM: con 8 procesos × 16 hilos de onnxruntime el arena reventó (MemoryError / BFCArena) con 2 GB
# libres. 2 hilos por proceso; rembg lee OMP_NUM_THREADS al crear la sesión. Se hereda en los hijos.
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")
sys.stdout.reconfigure(encoding="utf-8")
BANCO = Path.home() / "Downloads" / "BANCO CLIPS MENTRA LABS"
OUT = BANCO / "_INDICE_LOCAL"
SALTEAR = ("_DESCARTADOS", "_DUPLICADOS", "_INDICE_LOCAL")
ORDEN = ["meta", "retencion", "ocr", "pose", "siglip", "cara", "arcface"]
# SigLIP ya está en la caché de HF; online dio «RuntimeError: client has been closed» en los procesos hijos.
os.environ.setdefault("HF_HUB_OFFLINE", "1")
REPO = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------- común
def clips_del_banco():
    return sorted(p for p in BANCO.rglob("*.mp4") if not any(s in p.parts for s in SALTEAR))


def rel(p):
    return p.relative_to(BANCO).as_posix()


def firma(p):
    s = p.stat()
    return f"{s.st_size}-{int(s.st_mtime)}"


def hechos(modulo):
    f = OUT / f"{modulo}.jsonl"
    d = {}
    if f.exists():
        for ln in f.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(ln)
                d[r["clip"]] = r
            except Exception:
                pass  # línea truncada por un corte: se ignora y ese clip se rehace
    return d


def guardar(modulo, rec):
    OUT.mkdir(exist_ok=True)
    with open(OUT / f"{modulo}.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


def leer_cuadros(clip, ts, alto=None):
    import cv2
    c = cv2.VideoCapture(str(clip))
    fps = c.get(cv2.CAP_PROP_FPS) or 24
    n = int(c.get(cv2.CAP_PROP_FRAME_COUNT))
    out = []
    for t in ts:
        c.set(cv2.CAP_PROP_POS_FRAMES, min(max(0, int(t * fps)), max(0, n - 2)))
        ok, im = c.read()
        if ok:
            if alto and im.shape[0] > alto:
                im = cv2.resize(im, (int(im.shape[1] * alto / im.shape[0]), alto))
            out.append((t, im))
    return out


def serie_cuadros(clip, fps_obj=8, alto=480):
    """Lectura secuencial (sin seek: IMPREVISTOS §1) a ~fps_obj."""
    import cv2
    c = cv2.VideoCapture(str(clip))
    fps = c.get(cv2.CAP_PROP_FPS) or 24
    paso = max(1, round(fps / fps_obj))
    k, out = 0, []
    while True:
        ok = c.grab()
        if not ok:
            break
        if k % paso == 0:
            ok, im = c.retrieve()
            if ok:
                if im.shape[0] > alto:
                    im = cv2.resize(im, (int(im.shape[1] * alto / im.shape[0]), alto))
                out.append((k / fps, im))
        k += 1
    return out


def duracion(clip):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                        str(clip)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def ventanas(dur, largo=2.0, paso=0.5):
    if dur <= largo:
        return [(0.0, dur)]
    return [(round(t, 2), largo) for t in np.arange(0, dur - largo + 1e-6, paso)]


# ---------------------------------------------------------------- módulos
_M = {}  # modelos por proceso


def m_meta(clip):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(clip)],
                       capture_output=True, text=True)
    j = json.loads(r.stdout or "{}")
    st = (j.get("streams") or [{}])[0]
    n, _, d = (st.get("r_frame_rate") or "0/1").partition("/")
    fps = float(n) / float(d or 1) if float(d or 1) else 0
    s = subprocess.run(["ffmpeg", "-v", "info", "-i", str(clip), "-an", "-vf",
                        "scale=270:-2,select='gt(scene,0.30)',showinfo", "-f", "null", "-"],
                       capture_output=True, text=True, errors="replace")
    cortes = []
    for ln in s.stderr.splitlines():
        if "pts_time:" in ln:
            try:
                cortes.append(round(float(ln.split("pts_time:")[1].split()[0]), 2))
            except ValueError:
                pass
    return {"dur": float(j.get("format", {}).get("duration", 0) or 0), "w": st.get("width"),
            "h": st.get("height"), "fps": round(fps, 2), "cortes_internos": cortes}


def m_retencion(clip):
    sys.path.insert(0, str(REPO / "scripts" / "verificar"))
    import retencion_plano as rp
    if "rembg" not in _M:
        _M["rembg"] = rp._sesion()
    dur = duracion(clip)
    total = rp.medir(_M["rembg"], clip, 0.0, dur)
    vs = []
    for t0, lg in ventanas(dur, 2.0, 1.0):
        m = rp.medir(_M["rembg"], clip, t0, lg)
        if m:
            vs.append({"desde": t0, "hasta": round(t0 + lg, 2), "score": round(m["score"], 4),
                       "avance": round(m["avance"], 2), "accion": round(m["accion"], 3)})
    mejor = max(vs, key=lambda v: (v["score"], v["avance"])) if vs else None
    red = {k: (round(v, 4) if isinstance(v, float) else v) for k, v in (total or {}).items()}
    return {"total": red, "ventanas_2s": vs, "mejor_ventana": mejor,
            "retiene": bool(total and (total["score"] >= 0.10 or total["avance"] >= 3.0))}


def m_ocr(clip):
    if "ocr" not in _M:
        from rapidocr_onnxruntime import RapidOCR
        _M["ocr"] = RapidOCR()
    dur = duracion(clip)
    textos = {}
    for t, im in leer_cuadros(clip, np.linspace(0.2, max(0.3, dur - 0.2), 5), alto=960):
        res, _ = _M["ocr"](im)
        for box, txt, sc in res or []:
            txt = txt.strip()
            if float(sc) >= 0.6 and len(txt) >= 2:
                e = textos.setdefault(txt, {"texto": txt, "conf": 0.0, "en_t": []})
                e["conf"] = round(max(e["conf"], float(sc)), 3)
                e["en_t"].append(round(float(t), 2))
    return {"textos": sorted(textos.values(), key=lambda e: -e["conf"]), "tiene_texto": bool(textos)}


POSE_PT = REPO / "yolov8n-pose.pt"   # ⚠ se descarga UNA vez en el proceso principal: 8 procesos
                                     # bajándolo a la vez lo dejaron corrupto (PytorchStreamReader)


def m_pose(clip):
    if "pose" not in _M:
        import torch
        torch.set_num_threads(2)
        from ultralytics import YOLO
        _M["pose"] = YOLO(str(POSE_PT))
    fr = serie_cuadros(clip, 8, 640)
    if len(fr) < 3:
        return {"personas_max": 0}
    ts, kps, npers = [], [], []
    for t, im in fr:
        r = _M["pose"].predict(im, verbose=False, conf=0.35)[0]
        H = im.shape[0]
        npers.append(0 if r.boxes is None else len(r.boxes))
        if r.keypoints is None or len(r.boxes) == 0:
            ts.append(t); kps.append(None); continue
        areas = (r.boxes.xywh[:, 2] * r.boxes.xywh[:, 3]).cpu().numpy()
        i = int(areas.argmax())
        k = r.keypoints.data[i].cpu().numpy()  # 17 x (x, y, conf)
        k[:, :2] /= H                           # fracción del ALTO: absoluto e independiente de resolución
        ts.append(t); kps.append(k)
    # velocidad por parte: cabeza = nariz (0), manos = muñecas (9, 10).
    # ⚠ cuadro a cuadro el keypoint de YOLO-nano TIEMBLA (y salta entre muñecas): dio 6,6 altos/s.
    # Se suaviza (mediana de 3) y se mide el DESPLAZAMIENTO en 0,5 s, que cancela el temblor.
    T = len(kps)
    dt = (ts[-1] - ts[0]) / max(1, T - 1)
    k5 = max(1, int(round(0.5 / dt)))

    def serie(j):
        a = np.full((T, 2), np.nan)
        for i, k in enumerate(kps):
            if k is not None and k[j, 2] > 0.5:
                a[i] = k[j, :2]
        b = a.copy()
        for i in range(T):
            b[i] = np.nanmedian(a[max(0, i - 1):i + 2], axis=0) if np.any(~np.isnan(a[max(0, i - 1):i + 2, 0])) else np.nan
        return b

    def vel(idx):
        v = np.full(T - k5, np.nan)
        for j in idx:
            s = serie(j)
            d = np.hypot(*(s[k5:] - s[:-k5]).T) / (k5 * dt)
            v = np.fmax(v, d)
        return v
    if T <= k5 + 1:
        return {"personas_max": int(max(npers)), "frac_con_persona": round(float(np.mean([k is not None for k in kps])), 2)}
    vm, vc = vel([9, 10]), vel([0])
    mov = np.fmax(np.nan_to_num(vm, nan=0), np.nan_to_num(vc, nan=0))
    # fracción del alto por segundo. Calibrado 24-09 con los casos del spec: «no pasa nada» (cama,
    # señora) llegan a 0,078 · con acción (cajones, push-in) 0,15-0,6. Con 0,04 todo era «movimiento».
    UMBRAL = 0.10
    quieto, run = 0.0, 0.0
    for a in range(len(mov)):
        run = run + dt if mov[a] < UMBRAL else 0.0
        quieto = max(quieto, run)
    con_persona = [k is not None for k in kps]
    mejor = None
    w = max(1, int(round(2.0 / dt)))
    if len(mov) > w:
        sums = np.convolve(mov, np.ones(w), "valid")
        i = int(sums.argmax())
        mejor = {"desde": round(ts[i], 2), "hasta": round(ts[i] + 2.0, 2), "mov_medio": round(float(sums[i] / w), 3)}
    f = lambda a: None if np.all(np.isnan(a)) else round(float(np.nanmedian(a)), 4)
    g = lambda a: None if np.all(np.isnan(a)) else round(float(np.nanpercentile(a, 90)), 4)
    return {"personas_max": int(max(npers)), "frac_con_persona": round(float(np.mean(con_persona)), 2),
            "manos_med": f(vm), "manos_p90": g(vm), "cabeza_med": f(vc), "cabeza_p90": g(vc),
            "quieto_max_s": round(quieto, 2) if any(con_persona) else None, "mejor_ventana": mejor,
            "mov_cada_05s": [[round(ts[i], 1), round(float(mov[i]), 3)] for i in range(0, len(mov), k5)],
            "umbral_frac_alto_s": UMBRAL}


SIGLIP = "google/siglip-base-patch16-224"
ETIQUETAS = {
    "noche": ("a photo taken at night, dark room lit by a lamp", "a photo taken during the day with daylight"),
    "exterior": ("an outdoor scene, street or park", "an indoor scene inside a house or office"),
    "render3d": ("a 3D computer render", "a real photograph of real life"),
    "dorado": ("a dark cinematic render with golden glowing light", "a clean bright scientific diagram render"),
    "frasco": ("a small amber dropper bottle", "no bottle"),
    "gotero_boca": ("a person putting a dropper under the tongue", "a person not using a dropper"),
    "audifono": ("a hearing aid device", "no hearing aid"),
    "pastillas": ("pills and tablets", "no pills"),
    "persona": ("a person", "no people, an empty scene"),
    "oido": ("a human ear", "no ear"),
    "cerebro": ("a human brain", "no brain"),
    "sangre": ("blood vessels and red blood cells", "no blood vessels"),
    "texto": ("text and letters written on the image", "an image without any text"),
}


def m_siglip(clip):
    import torch
    if "siglip" not in _M:
        from transformers import AutoModel, AutoProcessor
        torch.set_num_threads(2)
        mod, proc = AutoModel.from_pretrained(SIGLIP).eval(), AutoProcessor.from_pretrained(SIGLIP)
        pares = [t for par in ETIQUETAS.values() for t in par]
        with torch.no_grad():
            ti = proc(text=pares, padding="max_length", return_tensors="pt")
            te = mod.get_text_features(**ti)
            te = getattr(te, "pooler_output", te)
            te = te / te.norm(dim=-1, keepdim=True)
        _M["siglip"] = (mod, proc, te)
    import cv2
    from PIL import Image
    mod, proc, te = _M["siglip"]
    dur = duracion(clip)
    fr = leer_cuadros(clip, [0.15 * dur, 0.5 * dur, 0.85 * dur], alto=448)
    ims = [Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)) for _, im in fr]
    with torch.no_grad():
        ie = mod.get_image_features(**proc(images=ims, return_tensors="pt"))
        ie = getattr(ie, "pooler_output", ie)
        ie = ie / ie.norm(dim=-1, keepdim=True)
        sim = (ie @ te.T).numpy()  # cuadros x (2*etiquetas)
    zs = {}
    for j, k in enumerate(ETIQUETAS):
        a, b = sim[:, 2 * j], sim[:, 2 * j + 1]
        p = 1 / (1 + np.exp(-(a - b) * 100))       # softmax del par (escala CLIP)
        zs[k] = round(float(p.max() if k not in ("noche", "exterior", "render3d", "dorado") else p.mean()), 3)
    emb = ie.numpy().astype(np.float16)
    return {"zero_shot": zs, "emb_t": [round(float(t), 2) for t, _ in fr],
            "emb_b64": base64.b64encode(emb.tobytes()).decode(), "emb_dim": int(emb.shape[1])}


def m_cara(clip):
    # mediapipe 1.0 ya no trae `solutions.face_mesh`: va la Tasks API con el modelo al lado del script.
    import mediapipe as mp
    if "cara" not in _M:
        from mediapipe.tasks import python as mpt
        from mediapipe.tasks.python import vision
        op = vision.FaceLandmarkerOptions(
            base_options=mpt.BaseOptions(model_asset_path=str(Path(__file__).with_name("face_landmarker.task"))),
            running_mode=vision.RunningMode.IMAGE, num_faces=2, min_face_detection_confidence=0.5)
        _M["cara"] = vision.FaceLandmarker.create_from_options(op)
    import cv2
    fr = serie_cuadros(clip, 8, 640)
    aper, yaw, caras = [], [], 0
    for t, im in fr:
        r = _M["cara"].detect(mp.Image(image_format=mp.ImageFormat.SRGB,
                                       data=np.ascontiguousarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))))
        if not r.face_landmarks:
            aper.append(np.nan); yaw.append(np.nan); continue
        caras += 1
        L = max(r.face_landmarks, key=lambda f: abs(f[152].y - f[10].y))   # la cara más grande
        alto_cara = abs(L[152].y - L[10].y) or 1e-6
        aper.append(abs(L[14].y - L[13].y) / alto_cara)            # labio inf − sup
        izq, der, nar = L[234].x, L[454].x, L[1].x                    # mejillas y nariz
        ancho = (der - izq) or 1e-6
        yaw.append((nar - izq) / ancho - 0.5)                         # 0 = de frente
    aper, yaw = np.array(aper), np.array(yaw)
    if caras == 0:
        return {"frac_con_cara": 0.0}
    d = np.abs(np.diff(aper))
    return {"frac_con_cara": round(caras / len(fr), 2),
            "boca_apertura_p90": round(float(np.nanpercentile(aper, 90)), 3),
            "boca_variacion": round(float(np.nanmean(d)) if np.any(~np.isnan(d)) else 0.0, 4),
            "habla_probable": bool(np.nanstd(aper) > 0.02 and np.nanmean(d[~np.isnan(d)] if np.any(~np.isnan(d)) else [0]) > 0.012),
            "mira_camara_frac": round(float(np.nanmean(np.abs(yaw) < 0.12)), 2)}


def m_arcface(clip):
    sys.path.insert(0, str(Path(__file__).parent))
    import arcface_banco
    return arcface_banco.m_arcface(clip)


FUNCS = {"meta": m_meta, "retencion": m_retencion, "ocr": m_ocr, "pose": m_pose, "siglip": m_siglip, "cara": m_cara,
         "arcface": m_arcface}


def _trabajo(modulo, ruta):
    t = time.time()
    try:
        datos = FUNCS[modulo](Path(ruta))
        err = None
    except Exception as e:  # un clip roto no frena el banco; queda anotado y se reintenta con --reintentar
        datos, err = None, f"{type(e).__name__}: {str(e)[:200]}"
    return ruta, datos, err, round(time.time() - t, 1)


# ---------------------------------------------------------------- orquestación
def correr(modulo, clips, procesos, reintentar):
    ya = hechos(modulo)
    pend = [p for p in clips if not (rel(p) in ya and ya[rel(p)]["firma"] == firma(p)
                                     and (ya[rel(p)].get("error") is None or not reintentar))]
    print(f"\n== {modulo}: {len(clips) - len(pend)} ya hechos · {len(pend)} por hacer · {procesos} procesos", flush=True)
    if not pend:
        return
    t0, n = time.time(), 0
    with ProcessPoolExecutor(max_workers=procesos) as ex:
        futs = {ex.submit(_trabajo, modulo, str(p)): p for p in pend}
        for fu in as_completed(futs):
            p = futs[fu]
            ruta, datos, err, seg = fu.result()
            guardar(modulo, {"clip": rel(p), "firma": firma(p), "modulo": modulo, "seg": seg,
                             "error": err, **({"datos": datos} if datos is not None else {})})
            n += 1
            if n % 10 == 0 or err or n == len(pend):
                eta = (time.time() - t0) / n * (len(pend) - n)
                print(f"[{modulo} {n}/{len(pend)} · {time.time() - t0:5.0f}s · faltan ~{eta / 60:4.1f} min] "
                      f"{rel(p)[:60]}{'  ERROR ' + err if err else ''}", flush=True)


def estado(clips):
    total = len(clips)
    print(f"banco: {total} clips")
    for m in ORDEN:
        h = hechos(m)
        ok = sum(1 for p in clips if rel(p) in h and h[rel(p)]["firma"] == firma(p) and not h[rel(p)].get("error"))
        er = sum(1 for p in clips if rel(p) in h and h[rel(p)].get("error"))
        print(f"  {m:10s} {ok:4d}/{total}  ({er} con error)")


def consolidar(clips):
    idx = {rel(p): {} for p in clips}
    for m in ORDEN:
        for k, r in hechos(m).items():
            if k in idx and "datos" in r:
                d = dict(r["datos"])
                if m in ("siglip", "arcface"):
                    d.pop("emb_b64", None)  # los embeddings quedan en su .jsonl
                idx[k][m] = d
    (BANCO / "_INDICE_LOCAL.json").write_text(json.dumps(idx, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"_INDICE_LOCAL.json: {len(idx)} clips")


VALIDAR = [  # del spec — respuesta correcta conocida
    ("insomnio/ugc/adulto-mayor__Woman_waking_up_coughing_202606031517 (2).mp4", "noche"),
    ("pitido/3d/NEW24_3d_digital_represent_1783833364200.mp4", "texto «LOUD»"),
    ("otros/varios/adulto__Man_tapping_calendar_square_202608260818_2.mp4", "texto «Noviembre 2024»"),
    ("pitido/ugc/adulto-mayor__Señora_mayor_mirando_televisión_202607142037.mp4", "quieto, foco claro, color apagado"),
    ("insomnio/ugc/Woman_sitting_on_bed_202608012043.mp4", "no pasa nada (0,5–2,9 s)"),
    ("niebla-fatiga/3d/Mental_fog_digital_representation_202606041927 (1).mp4", "tensión: avance"),
    ("aislamiento/ugc/Woman_searching_in_drawers_202606031853.mp4", "pasa algo"),
    ("niebla-fatiga/3d/slow_push-in_on_the__1783886922936.mp4", "pasa algo (4,0–6,6)"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modulos", default=",".join(ORDEN))
    ap.add_argument("--procesos", type=int, default=3)
    ap.add_argument("--clips", nargs="*")
    ap.add_argument("--estado", action="store_true")
    ap.add_argument("--consolidar", action="store_true")
    ap.add_argument("--validar", action="store_true")
    ap.add_argument("--reintentar", action="store_true", help="rehace los que dieron error")
    a = ap.parse_args()
    if "pose" in a.modulos and not a.estado and not a.consolidar:
        from ultralytics import YOLO
        YOLO(str(POSE_PT))  # descarga/verifica en el principal, antes de repartir
    if "siglip" in a.modulos and not a.estado and not a.consolidar:
        # Windows: sin truststore → CERTIFICATE_VERIFY_FAILED. Se baja una vez acá y los procesos
        # leen de la caché en modo offline (heredan el entorno).
        import truststore
        truststore.inject_into_ssl()
        from huggingface_hub import snapshot_download
        snapshot_download(SIGLIP)
        os.environ["HF_HUB_OFFLINE"] = "1"
    clips = clips_del_banco()
    if a.estado:
        return estado(clips)
    if a.consolidar:
        return consolidar(clips)
    if a.validar:
        clips = [BANCO / c for c, _ in VALIDAR]
        falt = [c for c in clips if not c.exists()]
        for c in falt:
            print("NO EXISTE:", rel(c))
        clips = [c for c in clips if c.exists()]
    elif a.clips:
        clips = [Path(c) if Path(c).is_absolute() else BANCO / c for c in a.clips]
    for m in [x.strip() for x in a.modulos.split(",") if x.strip()]:
        # SigLIP carga ~1 GB por proceso: con ~1,7 GB libres, más de 2 revienta la RAM
        procesos = min(a.procesos, 2) if m in ("siglip",) else a.procesos
        correr(m, clips, procesos, a.reintentar)
    if a.validar:
        for c, esperado in VALIDAR:
            print(f"\n### {c}\n    esperado: {esperado}")
            for m in [x.strip() for x in a.modulos.split(",")]:
                r = hechos(m).get(c)
                if r:
                    d = r.get("datos", {}).copy() if r.get("datos") else {"error": r.get("error")}
                    d.pop("emb_b64", None); d.pop("ventanas_2s", None)
                    print(f"    {m}: {json.dumps(d, ensure_ascii=False)[:600]}")


if __name__ == "__main__":
    main()
