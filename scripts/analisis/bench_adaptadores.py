# -*- coding: utf-8 -*-
"""BENCH LOCAL - ADAPTADORES: un candidato = una clase que sabe cargar su modelo y correr las etapas que le tocan, y devuelve filas con
la misma forma para que bench_comun.puntuar las puntúe contra la verdad (sintética o R68). Lo lanza bench_local.py, uno por vez:

    <python del venv>  scripts/analisis/bench_adaptadores.py <candidato> <etapa>[,<etapa>...] [--n N] [--smoke]

--smoke = 2 filas por etapa y el resultado va a analisis/bench-local/<etapa>/_smoke/ (no ensucia los resultados reales).
Todo lo que carga un modelo corre DENTRO de scripts/comun/gpu_lock.py. Venvs: `.venv-bench` (transformers 5.x, paddle, scenedetect,
sherpa-onnx), `.venv-voz` (llama.cpp VLMs, TransNetV2, RapidOCR, Whisper), `.venv-matanyone/env` (SAM 2). Molmo2 pide transformers 4.57.1
(código remoto): se instala aparte en `.venv-bench/molmo_pkgs` y el adaptador la antepone al sys.path.
"""
import json
import os
import random
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bench_comun as BC  # noqa: E402

RAIZ = BC.RAIZ
HF = Path(os.path.expanduser("~/.cache/huggingface/hub"))
MOLMO_PKGS = RAIZ / ".venv-bench" / "molmo_pkgs"
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
try:
    import truststore
    truststore.inject_into_ssl()
except Exception:  # noqa: BLE001
    pass


def filas_de(etapa, n):
    v = BC.verdad(etapa)["filas"]
    return v[:n] if n else v


def snap(repo_guion):
    """Carpeta del snapshot en la caché de HF (repo con '--')."""
    s = sorted((HF / f"models--{repo_guion}" / "snapshots").glob("*"))
    if not s:
        raise RuntimeError(f"falta {repo_guion} en la caché de HF (lo baja bench_local.py)")
    return s[-1]


class Cand:
    nombre = ""
    etapas = ()
    usa_gpu = True
    libs = ()
    extra_info = None

    def cargar(self):
        pass

    def correr(self, etapa, n):
        raise NotImplementedError

    def cerrar(self):
        pass


# =============================================================================================================================
# B1 · medir_escala.py (ORB): misma lógica que scripts/catalogo/medir_escala.py
class Orb(Cand):
    nombre, etapas, usa_gpu, libs = "orb", ("B1",), False, ("cv2", "numpy")

    def correr(self, etapa, n):
        import cv2
        import numpy as np
        orb = cv2.ORB_create(1500)
        filas = []
        for f in filas_de("B1", n):
            t0 = time.perf_counter()
            a = cv2.imread(f["base"], cv2.IMREAD_GRAYSCALE)
            b = cv2.imread(f["imagen"], cv2.IMREAD_GRAYSCALE)
            ka, da = orb.detectAndCompute(a, None)
            kb, db = orb.detectAndCompute(b, None)
            esc = None
            if da is not None and db is not None:
                m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(da, db)
                if len(m) >= 12:
                    A, _ = cv2.estimateAffinePartial2D(np.float32([ka[x.queryIdx].pt for x in m]), np.float32([kb[x.trainIdx].pt for x in m]))
                    if A is not None:
                        esc = float(np.hypot(A[0, 0], A[1, 0]))
            pred = min(BC.ZOOMS, key=lambda z: abs(z - esc)) if esc is not None else -1
            filas.append({"id": f["id"], "verdad": f["zoom"], "pred": pred, "escala": None if esc is None else round(esc, 4), "s": round(time.perf_counter() - t0, 3)})
        return filas, {}


# B2 · flujo óptico: dirección dominante del desplazamiento del CONTENIDO entre cuadros separados 2/fps
def dir_de_flujo(dx, dy, umbral=0.5):
    if (dx * dx + dy * dy) ** 0.5 < umbral:
        return "quieto"
    if abs(dx) >= abs(dy):
        return "izq" if dx < 0 else "der"
    return "arriba" if dy < 0 else "abajo"


def leer_video_gris(ruta, ancho=270, alto=480):
    import cv2
    cap = cv2.VideoCapture(ruta)
    fr = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        fr.append(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (ancho, alto), interpolation=cv2.INTER_AREA))
    cap.release()
    return fr


class Farneback(Cand):
    nombre, etapas, usa_gpu, libs = "farneback", ("B2",), False, ("cv2", "numpy")

    def correr(self, etapa, n):
        import cv2
        filas = []
        for f in filas_de("B2", n):
            t0 = time.perf_counter()
            fr = leer_video_gris(f["video"])
            dxs, dys = [], []
            for i in range(0, len(fr) - 2, 2):
                fl = cv2.calcOpticalFlowFarneback(fr[i], fr[i + 2], None, 0.5, 3, 15, 3, 5, 1.2, 0)   # mismos parámetros que retencion_plano.py
                dxs.append(float(fl[..., 0].mean()))
                dys.append(float(fl[..., 1].mean()))
            dx, dy = sum(dxs) / len(dxs), sum(dys) / len(dys)
            filas.append({"id": f["id"], "verdad": f["direccion"], "pred": dir_de_flujo(dx, dy), "dx": round(dx, 3), "dy": round(dy, 3),
                          "s": round(time.perf_counter() - t0, 3)})
        return filas, {}


class Raft(Cand):
    nombre, etapas, libs = "raft", ("B2",), ("torch", "torchvision")

    def cargar(self):
        import torch
        from torchvision.models.optical_flow import raft_large, Raft_Large_Weights
        self.torch = torch
        self.w = Raft_Large_Weights.DEFAULT
        self.m = raft_large(weights=self.w, progress=False).cuda().eval()

    def correr(self, etapa, n):
        import cv2
        torch = self.torch
        filas = []
        for f in filas_de("B2", n):
            t0 = time.perf_counter()
            cap = cv2.VideoCapture(f["video"])
            fr = []
            while True:
                ok, x = cap.read()
                if not ok:
                    break
                fr.append(cv2.resize(cv2.cvtColor(x, cv2.COLOR_BGR2RGB), (480, 272), interpolation=cv2.INTER_AREA))   # múltiplo de 8
            cap.release()
            pares = [(fr[i], fr[i + 2]) for i in range(0, len(fr) - 2, 4)]
            a = torch.from_numpy(__import__("numpy").stack([p[0] for p in pares])).permute(0, 3, 1, 2).cuda()
            b = torch.from_numpy(__import__("numpy").stack([p[1] for p in pares])).permute(0, 3, 1, 2).cuda()
            a, b = self.w.transforms()(a, b)
            with torch.no_grad():
                fl = self.m(a, b)[-1]
            sc = 270 / 272          # mismo umbral en px que Farneback (270×480): el flujo se mide en píxeles de 480×272
            dx, dy = float(fl[:, 0].mean()) * sc, float(fl[:, 1].mean()) * sc
            filas.append({"id": f["id"], "verdad": f["direccion"], "pred": dir_de_flujo(dx, dy), "dx": round(dx, 3), "dy": round(dy, 3),
                          "s": round(time.perf_counter() - t0, 3)})
        return filas, {}


# =============================================================================================================================
# B4 · OCR
def _orden_lectura(items):
    """items = [(x_min, y_min, texto)] -> texto en orden de lectura (por renglón y por x)."""
    items = sorted(items, key=lambda t: (round(t[1] / 25), t[0]))
    return " ".join(t[2] for t in items)


def filas_ocr(leer, n):
    filas = []
    for f in filas_de("B4", n):
        t0 = time.perf_counter()
        txt = leer(f["imagen"])
        # el OCR no ve emojis: en las filas con emoji la verdad es la frase sin el emoji (se puntúa aparte)
        if f["tipo"] == "emoji":
            ver, tipo = f["texto"].replace(f["emoji"], "").strip(), "texto_emoji"
        else:
            ver, tipo = f["texto"], "texto"
        filas.append({"id": f["id"], "tipo": tipo, "verdad": ver, "pred": txt, "s": round(time.perf_counter() - t0, 3)})
    return filas, {}


class RapidOcr(Cand):
    nombre, etapas, usa_gpu, libs = "rapidocr", ("B4",), False, ("rapidocr_onnxruntime", "onnxruntime")

    def cargar(self):
        from rapidocr_onnxruntime import RapidOCR
        self.eng = RapidOCR()

    def correr(self, etapa, n):
        def leer(ruta):
            res, _ = self.eng(ruta)
            return _orden_lectura([(min(p[0] for p in b), min(p[1] for p in b), t) for b, t, _s in (res or [])])
        return filas_ocr(leer, n)


class PaddleOcr(Cand):
    nombre, etapas, usa_gpu, libs = "paddleocr", ("B4",), False, ("paddleocr", "paddle")

    def cargar(self):
        os.environ.setdefault("PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK", "True")
        os.environ.setdefault("FLAGS_use_mkldnn", "0")       # 14-10: paddle 3.3 CPU/Windows + oneDNN: «ConvertPirAttribute2RuntimeAttribute not support»
        from paddleocr import PaddleOCR
        self.ocr = PaddleOCR(lang="es", ocr_version="PP-OCRv5", use_doc_orientation_classify=False, use_doc_unwarping=False,
                             use_textline_orientation=False, enable_mkldnn=False)

    def correr(self, etapa, n):
        def leer(ruta):
            items = []
            for r in self.ocr.predict(ruta):
                polys = r.get("rec_polys") if r.get("rec_polys") is not None else r.get("dt_polys")
                for t, p in zip(r["rec_texts"], polys):
                    items.append((float(min(q[0] for q in p)), float(min(q[1] for q in p)), t))
            return _orden_lectura(items)
        return filas_ocr(leer, n)


# =============================================================================================================================
# B4 (OCR) y B5 (cajas) · Florence-2-large (versión transformers nativa)
class Florence2(Cand):
    nombre, etapas, libs = "florence2", ("B4", "B5"), ("torch", "transformers")
    REPO = "florence-community/Florence-2-large"

    def cargar(self):
        import torch
        from transformers import AutoProcessor, Florence2ForConditionalGeneration
        self.torch = torch
        self.proc = AutoProcessor.from_pretrained(self.REPO)
        self.m = Florence2ForConditionalGeneration.from_pretrained(self.REPO, dtype=torch.bfloat16, device_map={"": 0}).eval()

    def _correr(self, tarea, texto, im):
        torch = self.torch
        inp = self.proc(text=tarea + texto, images=im, return_tensors="pt").to(self.m.device, torch.bfloat16)
        with torch.no_grad():
            ids = self.m.generate(**inp, max_new_tokens=256, num_beams=3)
        gen = self.proc.batch_decode(ids, skip_special_tokens=False)[0]
        return self.proc.post_process_generation(gen, task=tarea, image_size=im.size)[tarea]

    def correr(self, etapa, n):
        if etapa == "B4":
            def leer(ruta):
                return str(self._correr("<OCR>", "", BC._img(ruta))).replace("\n", " ")
            return filas_ocr(leer, n)
        filas = []
        for f in filas_de("B5", n):
            t0 = time.perf_counter()
            im = BC._img(f["imagen"])
            W, H = im.size
            consultas = {"flecha": ["arrow"], "circulo": ["circle"], "ninguna": ["arrow", "circle"]}[f["forma"]]
            mejor = None
            for q in consultas:
                r = self._correr("<CAPTION_TO_PHRASE_GROUNDING>", q, im)
                for b in (r.get("bboxes") or [])[:1]:
                    mejor = mejor or [b[0] / W, b[1] / H, b[2] / W, b[3] / H]
            filas.append({"id": f["id"], "forma": f["forma"], "verdad_caja": f["caja"], "pred_caja": mejor, "s": round(time.perf_counter() - t0, 3)})
        return filas, {}


# B5 · detectores de vocabulario abierto
class Owlv2(Cand):
    etapas, libs = ("B5",), ("torch", "transformers")
    REPO = "google/owlv2-base-patch16-ensemble"
    UMBRAL = 0.15

    def cargar(self):
        import torch
        from transformers import Owlv2ForObjectDetection, Owlv2Processor
        self.torch = torch
        self.proc = Owlv2Processor.from_pretrained(self.REPO)
        self.m = Owlv2ForObjectDetection.from_pretrained(self.REPO).cuda().eval()

    def correr(self, etapa, n):
        torch = self.torch
        filas = []
        for f in filas_de("B5", n):
            t0 = time.perf_counter()
            im = BC._img(f["imagen"])
            W, H = im.size
            textos = ["an arrow", "a circle"]
            inp = self.proc(text=[textos], images=im, return_tensors="pt").to("cuda")
            with torch.no_grad():
                out = self.m(**inp)
            L = max(W, H)        # OWLv2 rellena a cuadrado (abajo/derecha): las cajas vienen en píxeles del cuadrado
            res = self.proc.post_process_grounded_object_detection(out, threshold=self.UMBRAL, target_sizes=torch.tensor([(L, L)]), text_labels=[textos])[0]
            quiero = {"flecha": "an arrow", "circulo": "a circle"}.get(f["forma"])
            mejor, sc = None, 0.0
            for b, s, lab in zip(res["boxes"].tolist(), res["scores"].tolist(), res["text_labels"]):
                if (quiero is None or lab == quiero) and s > sc:
                    mejor, sc = [max(0, b[0]) / W, max(0, b[1]) / H, min(W, b[2]) / W, min(H, b[3]) / H], s
            filas.append({"id": f["id"], "forma": f["forma"], "verdad_caja": f["caja"], "pred_caja": mejor, "score": round(sc, 3), "s": round(time.perf_counter() - t0, 3)})
        return filas, {"umbral": self.UMBRAL}


class Owlv2Base(Owlv2):
    nombre = "owlv2"


class Owlv2Large(Owlv2):
    nombre = "owlv2_large"
    REPO = "google/owlv2-large-patch14-ensemble"


class GroundingDino(Cand):
    nombre, etapas, libs = "grounding_dino_tiny", ("B5",), ("torch", "transformers")
    REPO = "IDEA-Research/grounding-dino-tiny"

    def cargar(self):
        import torch
        from transformers import AutoModelForZeroShotObjectDetection, AutoProcessor
        self.torch = torch
        self.proc = AutoProcessor.from_pretrained(self.REPO)
        self.m = AutoModelForZeroShotObjectDetection.from_pretrained(self.REPO).cuda().eval()

    def correr(self, etapa, n):
        torch = self.torch
        filas = []
        for f in filas_de("B5", n):
            t0 = time.perf_counter()
            im = BC._img(f["imagen"])
            W, H = im.size
            textos = [["an arrow.", "a circle."]]
            inp = self.proc(images=im, text=textos, return_tensors="pt").to("cuda")
            with torch.no_grad():
                out = self.m(**inp)
            res = self.proc.post_process_grounded_object_detection(out, inp.input_ids, threshold=0.25, text_threshold=0.2, target_sizes=[(H, W)])[0]
            etiquetas = res.get("text_labels") or res.get("labels")
            quiero = {"flecha": "arrow", "circulo": "circle"}.get(f["forma"])
            mejor, sc = None, 0.0
            for b, s, lab in zip(res["boxes"].tolist(), res["scores"].tolist(), etiquetas):
                if (quiero is None or quiero in str(lab)) and s > sc:
                    mejor, sc = [max(0, b[0]) / W, max(0, b[1]) / H, min(W, b[2]) / W, min(H, b[3]) / H], s
            filas.append({"id": f["id"], "forma": f["forma"], "verdad_caja": f["caja"], "pred_caja": mejor, "score": round(sc, 3), "s": round(time.perf_counter() - t0, 3)})
        return filas, {"umbral_caja": 0.25, "umbral_texto": 0.2}


# =============================================================================================================================
# B6 · máscaras (SAM 2 actual / SAM 3)
def caja_prompt(f, W, H):
    """Caja que se le da a los dos SAM: la verdad con un desvío fijo (±4 % del tamaño), igual para todos (semilla = id)."""
    rnd = random.Random(f["id"])
    x0, y0, x1, y1 = f["caja"]
    w, h = x1 - x0, y1 - y0
    j = lambda v, d: v + rnd.uniform(-0.04, 0.04) * d   # noqa: E731
    return [max(0, j(x0, w)) * W, max(0, j(y0, h)) * H, min(1, j(x1, w)) * W, min(1, j(y1, h)) * H]


def iou_mascara(a, b):
    import numpy as np
    a, b = a.astype(bool), b.astype(bool)
    u = np.logical_or(a, b).sum()
    return float(np.logical_and(a, b).sum() / u) if u else 0.0


def mascara_verdad(ruta):
    import numpy as np
    from PIL import Image
    return np.asarray(Image.open(ruta).convert("L")) >= 128


class Sam2(Cand):
    nombre, etapas, libs = "sam2", ("B6",), ("torch",)

    def cargar(self):
        import torch
        from sam2.build_sam import build_sam2
        from sam2.sam2_image_predictor import SAM2ImagePredictor
        self.torch = torch
        pesos = RAIZ / ".venv-matanyone" / "modelos" / "sam2.1_hiera_tiny.pt"
        self.pred = SAM2ImagePredictor(build_sam2("configs/sam2.1/sam2.1_hiera_t.yaml", str(pesos), device="cuda"))

    def correr(self, etapa, n):
        import numpy as np
        filas = []
        for f in filas_de("B6", n):
            t0 = time.perf_counter()
            im = np.asarray(BC._img(f["imagen"]))
            H, W = im.shape[:2]
            with self.torch.inference_mode(), self.torch.autocast("cuda", dtype=self.torch.bfloat16):
                self.pred.set_image(im)
                m, _s, _ = self.pred.predict(box=np.array(caja_prompt(f, W, H)), multimask_output=False)
            filas.append({"id": f["id"], "iou": round(iou_mascara(m[0] > 0, mascara_verdad(f["mascara"])), 4), "s": round(time.perf_counter() - t0, 3)})
        return filas, {"prompt": "caja (verdad ±4 %)", "pesos": "sam2.1_hiera_tiny"}


class Sam3(Cand):
    nombre, etapas, libs = "sam3", ("B5", "B6"), ("torch", "transformers")
    REPO = "facebook/sam3"        # gated: 403 -> "falta aceptar licencia" (lo detecta bench_local); SAM3_REPO para probar el cableado con tiny-random/sam3

    def cargar(self):
        import torch
        from transformers import Sam3Model, Sam3Processor
        self.torch = torch
        repo = os.environ.get("SAM3_REPO", self.REPO)
        self.proc = Sam3Processor.from_pretrained(repo)
        self.m = Sam3Model.from_pretrained(repo).cuda().eval()

    def _segmentar(self, im, texto=None, caja=None):
        torch = self.torch
        kw = {"images": im, "return_tensors": "pt"}
        if texto:
            kw["text"] = texto
        if caja is not None:
            kw["input_boxes"] = [[caja]]
            kw["input_boxes_labels"] = [[1]]
        inp = self.proc(**kw).to("cuda")
        with torch.no_grad():
            out = self.m(**inp)
        r = self.proc.post_process_instance_segmentation(out, threshold=0.5, mask_threshold=0.5, target_sizes=inp.get("original_sizes").tolist())[0]
        return r

    def correr(self, etapa, n):
        import numpy as np
        filas = []
        if etapa == "B5":
            for f in filas_de("B5", n):
                t0 = time.perf_counter()
                im = BC._img(f["imagen"])
                W, H = im.size
                consultas = {"flecha": ["arrow"], "circulo": ["circle"], "ninguna": ["arrow", "circle"]}[f["forma"]]
                mejor, sc = None, 0.0
                for q in consultas:
                    r = self._segmentar(im, texto=q)
                    for b, s in zip(r["boxes"].tolist(), r["scores"].tolist()):
                        if s > sc:
                            mejor, sc = [b[0] / W, b[1] / H, b[2] / W, b[3] / H], s
                filas.append({"id": f["id"], "forma": f["forma"], "verdad_caja": f["caja"], "pred_caja": mejor, "score": round(sc, 3), "s": round(time.perf_counter() - t0, 3)})
            return filas, {}
        for f in filas_de("B6", n):
            t0 = time.perf_counter()
            im = BC._img(f["imagen"])
            W, H = im.size
            ver = mascara_verdad(f["mascara"])
            rc = self._segmentar(im, caja=caja_prompt(f, W, H))
            rt = self._segmentar(im, texto="bottle")
            mc = rc["masks"][int(np.argmax(rc["scores"].tolist()))].cpu().numpy() if len(rc["masks"]) else np.zeros_like(ver)
            mt = rt["masks"][int(np.argmax(rt["scores"].tolist()))].cpu().numpy() if len(rt["masks"]) else np.zeros_like(ver)
            filas.append({"id": f["id"], "iou": round(iou_mascara(mc, ver), 4), "iou_texto": round(iou_mascara(mt, ver), 4), "s": round(time.perf_counter() - t0, 3)})
        return filas, {"prompt": "caja (verdad ±4 %) — igual que SAM 2; el IoU con sólo texto «bottle» va en `iou_texto` de las filas"}


# =============================================================================================================================
# B3 · cortes y disolvencias contra R68 (sistema_vs_auditoria.medir)
def tiempos_ref(ref):
    """(video, verdad con auditado_hasta_s fijado = lo que mide el banco C: min(auditado o duración, 150 s))."""
    sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
    import banco_c_comun as C
    v = C.verdad(ref)
    v["auditado_hasta_s"] = C.hasta_de(ref)
    return str(C.video(ref)), v


def puntuar_b3(por_ref):
    """por_ref = {ref: {"cortes": [t...], "transiciones": [t...] , "dur": s}} -> resultado agregado con la métrica de sistema_vs_auditoria."""
    sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
    sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
    import sistema_vs_auditoria as S
    tot = {k: [0, 0] for k in ("cortes_R", "cortes_P", "trans_R", "trans_P")}
    det = {}
    visto, n_disolv = 0, 0
    for ref, d in por_ref.items():
        _v, ver = tiempos_ref(ref)
        cs = sorted(d["cortes"])
        lim = [0.0] + cs + [d["dur"]]
        sis = {"planos": [{"t0": a, "t1": b} for a, b in zip(lim[:-1], lim[1:])],
               "transiciones": [{"t": t, "tipo": "disolvencia"} for t in d.get("transiciones", [])]}
        M = S.medir(sis, ver)
        for k in tot:
            tot[k][0] += M[k]["num"]
            tot[k][1] += M[k]["den"]
        det[ref] = {k: f"{M[k]['num']}/{M[k]['den']}" for k in tot}
        # ¿hay algún corte del detector dentro de ±0,4 s de cada disolvencia/transición de la verdad? (los que no tienen tipo de transición)
        for x in ver.get("transiciones") or []:
            if x["t"] <= ver["auditado_hasta_s"]:
                n_disolv += 1
                visto += any(abs(c - x["t"]) <= 0.4 for c in cs) or any(abs(c - x["t"]) <= 0.4 for c in d.get("transiciones", []))
    R = tot["cortes_R"][0] / max(tot["cortes_R"][1], 1)
    P = tot["cortes_P"][0] / max(tot["cortes_P"][1], 1)
    f1 = 2 * R * P / (R + P) if R + P else 0.0
    res = {"puntaje": round(f1, 3), "metrica": "F1 de cortes (±0,25 s) sobre R68 jj1-7",
           "sentido": "mayor", "n": sum(len(d["cortes"]) for d in por_ref.values()),
           "detalle": {"cortes_R": f"{tot['cortes_R'][0]}/{tot['cortes_R'][1]}", "cortes_P": f"{tot['cortes_P'][0]}/{tot['cortes_P'][1]}",
                       "recall": round(R, 3), "precision": round(P, 3), "transiciones_R": f"{tot['trans_R'][0]}/{tot['trans_R'][1]}",
                       "transiciones_P": f"{tot['trans_P'][0]}/{tot['trans_P'][1]}", "transiciones_con_corte_cerca": f"{visto}/{n_disolv}", "por_ref": det}}
    return res


def dur_ref(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", video], capture_output=True, text=True)
    return float(r.stdout.strip())


class TransNet(Cand):
    nombre, etapas, usa_gpu, libs = "transnetv2", ("B3",), False, ("torch", "transnetv2_pytorch")
    UMBRAL = 0.3        # el del sistema (limites_plano.py); 0,5 = el de la publicación, va en `detalle.variantes`

    def cargar(self):
        import torch
        from transnetv2_pytorch import TransNetV2
        torch.set_num_threads(4)
        self.torch = torch
        self.m = TransNetV2(device="cpu")
        self.m.eval()

    def _prob(self, video, hasta):
        import numpy as np
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "default=nw=1:nk=1", video],
                           capture_output=True, text=True)
        a, b = r.stdout.split()[0].split("/")
        fps = float(a) / float(b)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-t", str(hasta), "-i", video, "-an", "-vf", f"fps={fps},scale=48:27:flags=area,format=rgb24", "-f", "rawvideo", "-"],
                             capture_output=True).stdout
        fr = np.frombuffer(raw, np.uint8).reshape(-1, 27, 48, 3)
        s, a = self.m.predict_frames(self.torch.from_numpy(fr.copy()), quiet=True)
        return s.numpy().astype(np.float32), a.numpy().astype(np.float32), fps

    @staticmethod
    def _picos(p, umbral, fps):
        out, i = [], 0
        while i < len(p):
            if p[i] >= umbral:
                j = i
                while j + 1 < len(p) and p[j + 1] >= umbral:
                    j += 1
                k = i + int(max(range(i, j + 1), key=lambda q: p[q]) - i)
                out.append((k + 1) / fps)         # TransNet predice entre i e i+1 -> límite en i+1
                i = j + 1
            else:
                i += 1
        return out

    @staticmethod
    def _graduales(a, s, fps, umbral=0.5, min_cuadros=5):
        out, i = [], 0
        while i < len(a):
            if a[i] >= umbral:
                j = i
                while j + 1 < len(a) and a[j + 1] >= umbral:
                    j += 1
                if j - i + 1 >= min_cuadros and s[i:j + 1].max() < 0.5:
                    out.append(((i + j) / 2 + 1) / fps)
                i = j + 1
            else:
                i += 1
        return out

    def correr(self, etapa, n):
        sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
        import banco_c_comun as C
        refs = C.REFS[:1] if n else C.REFS
        por, var = {}, {}
        t0 = time.perf_counter()
        for ref in refs:
            video, ver = tiempos_ref(ref)
            hasta = ver["auditado_hasta_s"]
            s, a, fps = self._prob(video, hasta)
            por[ref] = {"cortes": self._picos(s, self.UMBRAL, fps), "transiciones": self._graduales(a, s, fps), "dur": hasta}
            var.setdefault("0.5", {})[ref] = {"cortes": self._picos(s, 0.5, fps), "transiciones": por[ref]["transiciones"], "dur": hasta}
        res = puntuar_b3(por)
        res["detalle"]["umbral"] = self.UMBRAL
        res["detalle"]["variantes"] = {"umbral_0.5": {k: v for k, v in puntuar_b3(var["0.5"])["detalle"].items() if k in ("cortes_R", "cortes_P", "recall", "precision")}}
        res["s_por_fila"] = None
        return None, res


class SceneDetect(Cand):
    etapas, usa_gpu, libs = ("B3",), False, ("scenedetect", "cv2")

    def detector(self):
        raise NotImplementedError

    def correr(self, etapa, n):
        from scenedetect import detect
        sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
        import banco_c_comun as C
        por = {}
        for ref in (C.REFS[:1] if n else C.REFS):
            video, ver = tiempos_ref(ref)
            hasta = ver["auditado_hasta_s"]
            esc = detect(video, self.detector(), end_time=hasta)
            por[ref] = {"cortes": [float(getattr(e[0], "seconds", None) if getattr(e[0], "seconds", None) is not None else e[0].get_seconds()) for e in esc[1:]],
                        "transiciones": [], "dur": hasta}
        res = puntuar_b3(por)
        res["detalle"]["config"] = self.config
        return None, res


class SceneContent(SceneDetect):
    nombre, config = "pyscenedetect_content", "ContentDetector() por defecto (threshold 27, min_scene_len 15)"

    def detector(self):
        from scenedetect import ContentDetector
        return ContentDetector()


class SceneAdaptive(SceneDetect):
    nombre, config = "pyscenedetect_adaptive", "AdaptiveDetector() por defecto (adaptive_threshold 3.0, min_scene_len 15)"

    def detector(self):
        from scenedetect import AdaptiveDetector
        return AdaptiveDetector()


# =============================================================================================================================
# B7 · transcripción
def filas_asr(transcribir, n):
    filas = []
    for f in filas_de("B7", n):
        t0 = time.perf_counter()
        txt = transcribir(f["wav"])
        filas.append({"id": f["id"], "verdad": f["texto"], "pred": txt, "s": round(time.perf_counter() - t0, 3)})
    return filas, {}


class WhisperOpenAI(Cand):
    libs = ("torch", "whisper")
    MODELO = "medium"

    def cargar(self):
        import whisper
        self.m = whisper.load_model(self.MODELO, device="cuda")

    def correr(self, etapa, n):
        return filas_asr(lambda w: self.m.transcribe(w, language="es", fp16=True)["text"].strip(), n)


class WhisperMedium(WhisperOpenAI):
    nombre, etapas, MODELO = "whisper_medium", ("B7",), "medium"


class WhisperLarge(WhisperOpenAI):
    nombre, etapas, MODELO = "whisper_large_v3", ("B7",), "large-v3"


class WhisperTurbo(Cand):
    nombre, etapas, libs = "whisper_large_v3_turbo", ("B7",), ("torch", "transformers")

    def cargar(self):
        import torch
        from transformers import pipeline
        self.p = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", dtype=torch.float16, device="cuda")

    def correr(self, etapa, n):
        import soundfile as sf
        def tr(w):
            a, sr = sf.read(w, dtype="float32")
            return self.p({"raw": a, "sampling_rate": sr}, generate_kwargs={"language": "es", "task": "transcribe"}, return_timestamps=True)["text"].strip()
        return filas_asr(tr, n)


class Parakeet(Cand):
    nombre, etapas, usa_gpu, libs = "parakeet_tdt_v3", ("B7",), False, ("sherpa_onnx",)
    REPO = "csukuangfj--sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8"

    def cargar(self):
        import sherpa_onnx
        d = snap(self.REPO)
        self.r = sherpa_onnx.OfflineRecognizer.from_transducer(
            encoder=str(d / "encoder.int8.onnx"), decoder=str(d / "decoder.int8.onnx"), joiner=str(d / "joiner.int8.onnx"),
            tokens=str(d / "tokens.txt"), model_type="nemo_transducer", num_threads=4, provider="cpu")

    def correr(self, etapa, n):
        import soundfile as sf

        def tr(w):
            a, sr = sf.read(w, dtype="float32")
            s = self.r.create_stream()
            s.accept_waveform(sr, a)
            self.r.decode_stream(s)
            return s.result.text.strip()
        return filas_asr(tr, n)


# =============================================================================================================================
# VLMs: A (R68) y B1/B2/B4/B5 con llama.cpp (GGUF) o transformers 4-bit (Molmo2). Todos exponen M.elegir / M.preguntar (contrato del banco C3)
class MLibre:
    """Contrato M del banco C3, pero `preguntar` en texto LIBRE. El del banco usa response_format json_schema con la clave «descripcion» (pensado para describir
    planos): en la lectura de carteles (B4) el E4B devolvía el eco del prompt o '' (14-10, probado: libre lee bien, con schema falla). Mismo método para todos."""

    def __init__(self, Q):
        self.Q = Q

    def elegir(self, *a, **k):
        return self.Q.M.elegir(*a, **k)

    def preguntar(self, modelo, proc, imagenes, texto, max_nuevos=150, max_soft_tokens=None):
        r = self.Q.pedir(imagenes, texto, {"max_tokens": 80})
        return r["choices"][0]["message"]["content"].strip(), r["usage"]["prompt_tokens"]


class VlmLlama(Cand):
    etapas, libs = ("B1", "B2", "B4", "B5"), ()
    CLAVE, EXTRA, TOK = "", [], 280

    def cargar(self):
        sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
        import banco_c3_llama as L
        import banco_c2_qwen25vl as Q
        self.L, self.Q = L, Q
        if self.CLAVE not in L.MODELOS:      # claves propias del bench (E4B en GGUF de unsloth)
            L.MODELOS[self.CLAVE] = self.REGISTRO
        gguf, mmproj, dyn = L.rutas(self.CLAVE, [])
        tok = self.TOK if dyn else 0
        Q.URL = f"http://127.0.0.1:{L.PUERTO}"
        t0 = time.perf_counter()
        self.pr, self.pico, self.cmd, self.carga = L.lanzar(L.MOTORES["cuda"], gguf, mmproj, tok, 99, 8192, list(self.EXTRA), L.SALIDA3 / f"_server_bench_{self.CLAVE}.log")
        self.tam_gb = round((gguf.stat().st_size + mmproj.stat().st_size) / 2**30, 2)
        from PIL import Image
        im = Image.open(next(iter(sorted((RAIZ / "analisis" / "bench-local" / "_verdad" / "_base").glob("base_*.jpg"))))).convert("RGB")
        Q.M.elegir(None, None, [im], BC.P_B5, list("ABC"))        # 1.ª llamada aparte (kernels): no entra en los s por fila

    def correr(self, etapa, n):
        self.L.reiniciar_pico(self.pico)
        filas = BC.tarea_vlm(etapa, MLibre(self.Q), filas_de(etapa, n))
        return filas, {"info": {"motor": "llama.cpp cuda", "comando": " ".join(self.cmd), "tamano_disco_gb": self.tam_gb, "segundos_carga": self.carga, **self.pico.resumen()}}

    def cerrar(self):
        try:
            self.Q.cerrar(self.pr, self.pico)
        except Exception:  # noqa: BLE001
            pass


class VlmE4b(VlmLlama):
    nombre, CLAVE, EXTRA = "e4b_gguf", "e4b", ["--reasoning", "off"]
    REGISTRO = ("unsloth--gemma-4-E4B-it-GGUF", "gemma-4-E4B-it-Q4_K_M.gguf", "mmproj-F16.gguf", True)


class VlmQwen3vl8b(VlmLlama):
    nombre, CLAVE = "qwen3vl8b", "qwen3vl8b"


class VlmQwen3vl4b(VlmLlama):
    nombre, CLAVE = "qwen3vl4b", "qwen3vl4b"


class Molmo2(Cand):
    """Molmo2 en transformers 4.57.1 (código remoto del repo) con bitsandbytes 4-bit nf4. B1/B2/B4/B5 + A (R68) con el mismo contrato M."""
    etapas, libs = ("A", "B1", "B2", "B4", "B5"), ("torch", "transformers", "bitsandbytes")
    REPO = ""

    def info_carga(self):
        pico = {}
        try:
            pico = {"vram_pico_gb_torch": round(self.torch.cuda.max_memory_allocated() / 2**30, 2)}
        except Exception:  # noqa: BLE001
            pass
        return {"transformers": self.tf_version, "repo": self.REPO, **pico}

    def cargar(self):
        if MOLMO_PKGS.exists():
            sys.path.insert(0, str(MOLMO_PKGS))
        import torch
        import transformers
        from transformers import AutoModelForImageTextToText, AutoProcessor, BitsAndBytesConfig
        self.torch = torch
        self.tf_version = transformers.__version__
        d = str(snap(self.REPO.replace("/", "--")))
        self.proc = AutoProcessor.from_pretrained(d, trust_remote_code=True)
        # 14-10: el smoke de Molmo2-4B falló con «LayerNormKernelImpl not implemented for 'Byte'»: el código remoto hace images.to(dtype=self.dtype) y
        # self.dtype sale del 1.er parámetro, que con 4-bit es uint8 empaquetado. Fix SIN PROBAR: la visión queda sin cuantizar (si el nombre del módulo
        # es otro, mirar `m.named_modules()` y ajustar la lista).
        bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.bfloat16,
                                 llm_int8_skip_modules=["vision_backbone", "image_vit", "image_pooling_2d", "image_projector"])
        self.m = AutoModelForImageTextToText.from_pretrained(d, trust_remote_code=True, quantization_config=bnb, dtype=torch.bfloat16, device_map={"": 0}).eval()
        self.tok = self.proc.tokenizer
        self.ids = {}

    # --- entradas
    def _inputs(self, imagenes, texto):
        cont = [{"type": "image", "image": im} for im in imagenes] + [{"type": "text", "text": texto}]
        inp = self.proc.apply_chat_template([{"role": "user", "content": cont}], tokenize=True, add_generation_prompt=True, return_tensors="pt", return_dict=True)
        return {k: v.to(self.m.device) for k, v in inp.items()}

    def _id_letra(self, op):
        if op not in self.ids:
            self.ids[op] = sorted({self.tok.encode(x, add_special_tokens=False)[0] for x in (op, " " + op)})
        return self.ids[op]

    # --- contrato M del banco C3
    def elegir(self, modelo, proc, imagenes, texto, opciones, max_soft_tokens=None):
        import math
        torch = self.torch
        inp = self._inputs(imagenes, texto)
        with torch.no_grad():
            g = self.m.generate(**inp, max_new_tokens=1, do_sample=False, output_scores=True, return_dict_in_generate=True)
        lg = g.scores[0][0].float()
        lp = {o: max(float(lg[i]) for i in self._id_letra(o)) for o in opciones}
        mx = max(lp.values())
        z = sum(math.exp(v - mx) for v in lp.values())
        p = {o: round(math.exp(v - mx) / z, 4) for o, v in lp.items()}
        return max(p, key=p.get), p

    def preguntar(self, modelo, proc, imagenes, texto, max_nuevos=150, max_soft_tokens=None):
        torch = self.torch
        inp = self._inputs(imagenes, texto + " Respondé SOLO con la respuesta, en una línea.")
        with torch.no_grad():
            ids = self.m.generate(**inp, max_new_tokens=40, do_sample=False)
        n = inp["input_ids"].shape[1]
        return self.tok.decode(ids[0, n:], skip_special_tokens=True).strip().split("\n")[0], int(n)

    def apuntar(self, im, objeto):
        """Pointing de Molmo2: devuelve [(x, y)] en fracciones del cuadro (coordenadas del modelo en 0-1000)."""
        torch = self.torch
        inp = self._inputs([im], f"Point to the {objeto}.")
        with torch.no_grad():
            ids = self.m.generate(**inp, max_new_tokens=80, do_sample=False)
        txt = self.tok.decode(ids[0, inp["input_ids"].shape[1]:], skip_special_tokens=True)
        pts = []
        for c in re.finditer(r"<(?:points|tracks).*?coords=\"([0-9\t:;, .]+)\"/?>", txt):
            for m in re.finditer(r"([0-9]+) ([0-9]{3,4}) ([0-9]{3,4})", c.group(1)):
                pts.append((int(m.group(2)) / 1000, int(m.group(3)) / 1000))
        return pts, txt

    def correr(self, etapa, n):
        if etapa == "A":
            return None, correr_A_transformers(self, self.nombre, n)
        filas = BC.tarea_vlm(etapa, self, filas_de(etapa, n))
        extra = {}
        if etapa == "B5":      # además: señalar la forma (pointing) -> ¿el punto cae dentro de la caja (con 5 % de margen)?
            ok, rows = [], []
            for f in filas_de("B5", n):
                if not f["caja"]:
                    continue
                pts, txt = self.apuntar(BC._img(f["imagen"]), {"flecha": "arrow", "circulo": "circle"}[f["forma"]])
                x0, y0, x1, y1 = f["caja"]
                dentro = any(x0 - 0.05 <= x <= x1 + 0.05 and y0 - 0.05 <= y <= y1 + 0.05 for x, y in pts)
                ok.append(dentro)
                rows.append({"id": f["id"], "puntos": pts, "dentro": dentro})
            extra["pointing"] = {"punto_dentro_caja": round(BC.media(ok), 3) if ok else None, "n": len(ok)}
            filas.append({"id": "_pointing", "filas": rows})
        return filas, extra


def resultado_A(clave):
    """Resultado de la etapa A de un modelo con _banco/C3/<clave>_<tarea>.json, puntuado con banco_c3_eval (el mismo código que la E4B)."""
    sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
    import banco_c3_eval as E
    r = E.resumen(clave)
    num, den = (r.get("tipo") or "0/1").split(" ")[0].split("/")
    filas = sum(len(json.loads(p.read_text(encoding="utf8"))["filas"]) for p in E.archivos(clave).values())
    return {"puntaje": round(int(num) / max(int(den), 1), 3), "metrica": f"tipo de plano (clase visual) aciertos/{den} · banco C3 sobre R68", "sentido": "mayor",
            "n": filas, "unidad": filas, "detalle": r, "info": {"tamano_disco_gb": r.get("tamano_disco_gb"), "vram_servidor_pico_gb": r.get("vram_servidor_pico_gb")}}


def correr_A_transformers(backend, clave, n):
    """Etapa A con un backend M (elegir/preguntar) que NO es llama-server: las MISMAS tareas del banco C3 (banco_c2_qwen25vl.TAREAS)."""
    sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
    import banco_c2_qwen25vl as Q
    import banco_c3_llama as L
    import banco_c_gemma_v2 as V
    Q.M = backend             # las tareas buscan `M` como global del módulo
    tareas = list(Q.TAREAS)
    if n:                     # smoke: 2 planos de jj2, sólo tipo y actividad
        orig = V.planos_verdad
        V.REFS = ["R68-jj2"]
        V.planos_verdad = lambda ref: orig(ref)[:n]
        tareas = ["tipo", "actividad"]
    L.SALIDA3.mkdir(parents=True, exist_ok=True)
    for q in tareas:
        t1 = time.perf_counter()
        filas = Q.TAREAS[q]()
        seg = round(time.perf_counter() - t1, 1)
        info = {"modelo": clave, "motor": "transformers 4-bit nf4", "comando": f"bench_adaptadores.py {clave} A", **backend.info_carga()}
        obj = {"filas": filas, "segundos_total": seg, "s_por_fila": round(seg / max(len(filas), 1), 2), "info_carga": info}
        (L.SALIDA3 / f"{clave}_{q}.json").write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf8")
        print(f"A {clave} {q}: {len(filas)} filas, {seg}s", flush=True)
    return resultado_A(clave)


class Molmo2_8b(Molmo2):
    nombre, REPO = "molmo2_8b", "allenai/Molmo2-8B"


class Molmo2_4b(Molmo2):
    nombre, REPO = "molmo2_4b", "allenai/Molmo2-4B"


REGISTRO = {c.nombre: c for c in (Orb, Farneback, Raft, RapidOcr, PaddleOcr, Florence2, Owlv2Base, Owlv2Large, GroundingDino, Sam2, Sam3, TransNet,
                                  SceneContent, SceneAdaptive, WhisperMedium, WhisperLarge, WhisperTurbo, Parakeet, VlmE4b, VlmQwen3vl8b,
                                  VlmQwen3vl4b, Molmo2_8b, Molmo2_4b)}


# =============================================================================================================================
def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    nombre, etapas = argv[0], argv[1].split(",")
    n = int(argv[argv.index("--n") + 1]) if "--n" in argv else 0
    smoke = "--smoke" in argv
    if smoke and not n:
        n = 2
    cand = REGISTRO[nombre]()
    sys.path.insert(0, str(RAIZ))
    from scripts.comun.gpu_lock import gpu
    from contextlib import nullcontext
    pico = BC.PicoGpu()
    pico.start()
    codigo = 0
    with (gpu(f"bench {nombre} {','.join(etapas)}", espera=0.05) if cand.usa_gpu else nullcontext()):
        t0 = time.perf_counter()
        try:
            cand.cargar()
        except Exception as e:  # noqa: BLE001
            import traceback
            traceback.print_exc()
            for et in etapas:
                BC.guardar(et, nombre, {"estado": "fallo", "motivo": f"al cargar: {type(e).__name__}: {str(e)[:300]}"}, smoke=smoke)
            print(f"FALLO al cargar {nombre}: {e}", flush=True)
            return 1
        carga = round(time.perf_counter() - t0, 1)
        try:
            for et in etapas:
                if et not in cand.etapas:
                    print(f"{nombre}: no corre {et}", flush=True)
                    continue
                t1 = time.perf_counter()
                try:
                    pico.vram = pico.base
                    filas, extra = cand.correr(et, n)
                    seg = time.perf_counter() - t1
                    if filas is None:                       # B3: el candidato ya devuelve el resultado armado (unidad = video de referencia)
                        res = extra
                        unidad = res.pop("unidad", None) or len(res["detalle"].get("por_ref", {}))
                    else:
                        res = BC.puntuar(et, [f for f in filas if f.get("id") != "_pointing"])
                        info = extra.pop("info", {}) if isinstance(extra, dict) else {}
                        if "pointing" in extra:
                            res["detalle"]["pointing"] = extra.pop("pointing")
                        res["detalle"].update({k: v for k, v in extra.items()})
                        res["info"] = info
                        unidad = res.get("n")
                    res.update({"s_por_fila": round(seg / max(unidad or 1, 1), 3), "segundos_total": round(seg, 1), "segundos_carga": carga,
                                "version": BC.versiones(*cand.libs), "estado": "ok",
                                "comando": f"{Path(sys.executable).name} scripts/analisis/bench_adaptadores.py {nombre} {et}" + (f" --n {n}" if n else ""),
                                **pico.resumen()})
                    out = BC.guardar(et, nombre, res, filas, smoke=smoke)
                    print(f"{nombre} {et}: {res['metrica']} = {res['puntaje']} (n={res['n']}, {res['s_por_fila']} s/fila) -> {out}", flush=True)
                except Exception as e:  # noqa: BLE001
                    import traceback
                    traceback.print_exc()
                    BC.guardar(et, nombre, {"estado": "fallo", "motivo": f"{type(e).__name__}: {str(e)[:400]}"}, smoke=smoke)
                    print(f"FALLO {nombre} {et}: {e}", flush=True)
                    codigo = 1
        finally:
            cand.cerrar()
            pico.vivo = False
    return codigo


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
