# -*- coding: utf-8 -*-
"""BENCH LOCAL - piezas comunes: rutas, formato del resultado, medidor de VRAM, métricas (CER/WER/IoU), prompts y tareas VLM sobre las
verdades sintéticas (B1 zoom, B2 dirección, B4 texto/emoji, B5 formas). Sólo stdlib + PIL (corre en cualquier venv del bench).

El resultado de CADA candidato en CADA etapa es analisis/bench-local/<etapa>/<candidato>.json:
  {"etapa","candidato","estado":"ok","puntaje","metrica","sentido":"mayor"|"menor","n","detalle":{...},"s_por_fila","vram_pico_gb",
   "gb_disco","version","comando","fecha","filas":"<candidato>_filas.json"}    o    {"estado":"no_entra"|"fallo"|"falta_licencia","motivo":...}
"""
import json
import os
import re
import subprocess
import sys
import threading
import time
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "scripts"))
BENCH = RAIZ / "analisis" / "bench-local"
VERDAD = BENCH / "_verdad"
FECHA = time.strftime("%Y-%m-%d")

try:
    from sistema.sin_ventana import kwargs_sin_ventana
except Exception:  # noqa: BLE001
    kwargs_sin_ventana = lambda detach=False: {}  # noqa: E731


def verdad(etapa):
    return json.loads((VERDAD / etapa / "verdad.json").read_text(encoding="utf8"))


def guardar(etapa, cand, res, filas=None, smoke=False):
    d = BENCH / etapa / ("_smoke" if smoke else "")
    d.mkdir(parents=True, exist_ok=True)
    res = {"etapa": etapa, "candidato": cand, "fecha": FECHA, **res}
    if filas is not None:
        (d / f"{cand}_filas.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1, default=str), encoding="utf8")
        res["filas"] = f"{cand}_filas.json"
    (d / f"{cand}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf8")
    return d / f"{cand}.json"


# ---------------------------------------------------------------------------------------------------------------------------
class PicoGpu(threading.Thread):
    """Muestrea cada 0,5 s la VRAM usada de toda la GPU (nvidia-smi) y el RSS de este proceso; resumen = pico menos la base."""

    def __init__(self):
        super().__init__(daemon=True)
        self.base = self.consulta()
        self.vram = self.base
        self.rss = 0.0
        self.vivo = True

    @staticmethod
    def consulta():
        try:
            r = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"], capture_output=True, text=True,
                               **kwargs_sin_ventana())
            return float(r.stdout.strip().splitlines()[0])
        except Exception:  # noqa: BLE001
            return 0.0

    def run(self):
        try:
            import psutil
            p = psutil.Process()
        except Exception:  # noqa: BLE001
            p = None
        while self.vivo:
            self.vram = max(self.vram, self.consulta())
            if p:
                try:
                    self.rss = max(self.rss, p.memory_info().rss / 2**30)
                except Exception:  # noqa: BLE001
                    pass
            time.sleep(0.5)

    def resumen(self):
        return {"vram_pico_gb": round((self.vram - self.base) / 1024, 2), "rss_proceso_pico_gb": round(self.rss, 2)}


def versiones(*mods):
    out = {"python": sys.version.split()[0]}
    for m in mods:
        try:
            out[m] = __import__(m).__version__
        except Exception:  # noqa: BLE001
            pass
    return out


# ---------------------------------------------------------------------------------------------------------------------------
def norm_txt(s):
    s = unicodedata.normalize("NFC", str(s or "")).lower()
    s = re.sub(r"[¿?¡!.,;:\"'«»()\[\]…\-–—*]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def lev(a, b):
    """Distancia de edición entre dos secuencias (cadenas o listas de palabras)."""
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def sim_texto(ref, hip):
    """1 - CER (0..1) con ambos normalizados."""
    r, h = norm_txt(ref), norm_txt(hip)
    return max(0.0, 1.0 - lev(r, h) / max(len(r), 1))


def wer(refs, hips):
    err = pal = 0
    for r, h in zip(refs, hips):
        rw, hw = norm_txt(r).split(), norm_txt(h).split()
        err += lev(rw, hw)
        pal += len(rw)
    return err / max(pal, 1)


def iou_caja(a, b):
    x0, y0, x1, y1 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    i = max(0.0, x1 - x0) * max(0.0, y1 - y0)
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0.0


def media(xs):
    xs = list(xs)
    return sum(xs) / len(xs) if xs else 0.0


# ---------------------------------------------------------------------------------------------------------------------------
# Prompts de las tareas VLM (MCQ por letra: mismo contrato `M.elegir` que el banco C3 -> (letra, {letra: prob}))
ZOOMS = [1.0, 1.05, 1.10, 1.20]
DIRS = ["izq", "der", "arriba", "abajo", "quieto"]
FORMAS = ["flecha", "circulo", "ninguna"]
EMOJIS = ["👇", "✅", "❌", "⚠️", "🔥", "👉", "👂", "💧"]

P_B1 = """Las imágenes 1 y 2 son el MISMO plano de un video, tomadas de la misma toma. La imagen 2 puede estar ampliada (zoom hacia el centro: se ve un poco menos de los bordes y los objetos se ven más grandes) respecto de la imagen 1. ¿Cuánto más cerca está la imagen 2? Respondé SOLO una letra:
A = igual, sin zoom
B = zoom leve, 5 %
C = zoom medio, 10 %
D = zoom fuerte, 20 %"""

P_B2 = """Las imágenes 1 y 2 son el primer y el último cuadro de un movimiento de cámara de 1 segundo. ¿Hacia dónde se desplazó el CONTENIDO de la imagen (lo que se ve) entre la 1 y la 2? Respondé SOLO una letra:
A = hacia la izquierda
B = hacia la derecha
C = hacia arriba
D = hacia abajo
E = no se movió (quieto)"""

P_B4_TXT = "En la imagen hay un cartel de texto agregado por la edición del video. Transcribí EXACTAMENTE el texto del cartel (sin emojis, sin comentarios, sin agregar nada)."

P_B4_EMO = ("En la imagen hay un cartel de texto con UN emoji. ¿Cuál es el emoji? Respondé SOLO una letra:\n"
            + "\n".join(f"{'ABCDEFGH'[i]} = {e}" for i, e in enumerate(EMOJIS)))

P_B5 = """Es un cuadro de un video vertical. ¿Hay dibujado ENCIMA de la imagen, agregado por la edición, alguno de estos gráficos? Respondé SOLO una letra:
A = una flecha (trazo de color con punta de flecha)
B = un círculo u óvalo trazado (línea de color que rodea algo)
C = ninguno de los dos"""


def _img(ruta):
    from PIL import Image
    return Image.open(ruta).convert("RGB")


def tarea_vlm(etapa, M, filas_v, n=None, log=print):
    """Corre la tarea `etapa` (B1/B2/B4/B5) con un backend M (elegir/preguntar) sobre las filas de la verdad. -> filas con `pred`."""
    out = []
    filas_v = filas_v[:n] if n else filas_v
    for f in filas_v:
        t0 = time.perf_counter()
        r = {"id": f["id"]}
        if etapa == "B1":
            op, pr = M.elegir(None, None, [_img(f["base"]), _img(f["imagen"])], P_B1, list("ABCD"))
            r.update(verdad=f["zoom"], pred=ZOOMS["ABCD".index(op)], op=op, pr=pr)
        elif etapa == "B2":
            op, pr = M.elegir(None, None, [_img(f["a"]), _img(f["b"])], P_B2, list("ABCDE"))
            r.update(verdad=f["direccion"], pred=DIRS["ABCDE".index(op)], op=op, pr=pr)
        elif etapa == "B4" and f["tipo"] == "texto":
            txt, _ = M.preguntar(None, None, [_img(f["imagen"])], P_B4_TXT)
            r.update(tipo="texto", verdad=f["texto"], pred=txt)
        elif etapa == "B4":
            op, pr = M.elegir(None, None, [_img(f["imagen"])], P_B4_EMO, list("ABCDEFGH"))
            r.update(tipo="emoji", verdad=f["emoji"], pred=EMOJIS["ABCDEFGH".index(op)], op=op, pr=pr)
        elif etapa == "B5":
            op, pr = M.elegir(None, None, [_img(f["imagen"])], P_B5, list("ABC"))
            r.update(verdad=f["forma"], pred=FORMAS["ABC".index(op)], op=op, pr=pr)
        r["s"] = round(time.perf_counter() - t0, 2)
        out.append(r)
    return out


def puntuar(etapa, filas):
    """filas con `verdad` y `pred` (o las claves propias de B3/B5-det/B6/B7) -> {puntaje, metrica, sentido, n, detalle}."""
    n = len(filas)
    if etapa == "B1":
        acc = media(f["pred"] == f["verdad"] for f in filas)
        bi = media((f["pred"] > 1.0) == (f["verdad"] > 1.0) for f in filas)
        por = {str(z): round(media(f["pred"] == f["verdad"] for f in filas if f["verdad"] == z), 3) for z in ZOOMS if any(f["verdad"] == z for f in filas)}
        mae = [abs(f["escala"] - f["verdad"]) for f in filas if f.get("escala") is not None]
        det = {"acc_4clases": round(acc, 3), "acc_hay_zoom": round(bi, 3), "acc_por_zoom": por, "azar": 0.25}
        if mae:
            det["error_medio_escala"] = round(media(mae), 4)
            det["sin_estimar"] = sum(f.get("escala") is None for f in filas)
        return {"puntaje": round(acc, 3), "metrica": "acc 4 clases (1,00/1,05/1,10/1,20)", "sentido": "mayor", "n": n, "detalle": det}
    if etapa == "B2":
        acc = media(f["pred"] == f["verdad"] for f in filas)
        por = {d: round(media(f["pred"] == f["verdad"] for f in filas if f["verdad"] == d), 3) for d in DIRS if any(f["verdad"] == d for f in filas)}
        return {"puntaje": round(acc, 3), "metrica": "acc dirección (izq/der/arriba/abajo/quieto)", "sentido": "mayor", "n": n,
                "detalle": {"acc_por_direccion": por, "azar": 0.2}}
    if etapa == "B4":
        tx = [f for f in filas if f.get("tipo") == "texto"]
        em = [f for f in filas if f.get("tipo") == "emoji"]
        te = [f for f in filas if f.get("tipo") == "texto_emoji"]      # OCR: la frase del cartel con emoji, sin el emoji
        det = {}
        if te:
            det["texto_en_carteles_con_emoji_sim"] = round(media(sim_texto(f["verdad"], f["pred"]) for f in te), 3)
            det["n_texto_emoji"] = len(te)
        if tx:
            det["texto_sim_media"] = round(media(sim_texto(f["verdad"], f["pred"]) for f in tx), 3)
            det["texto_exacto"] = round(media(norm_txt(f["verdad"]) == norm_txt(f["pred"]) for f in tx), 3)
            det["n_texto"] = len(tx)
        if em:
            det["emoji_acc"] = round(media(f["pred"] == f["verdad"] for f in em), 3)
            det["n_emoji"] = len(em)
        return {"puntaje": det.get("texto_sim_media", det.get("emoji_acc", 0.0)), "metrica": "1-CER del texto del cartel (emoji aparte)",
                "sentido": "mayor", "n": n, "detalle": det}
    if etapa == "B5":
        if filas and "pred_caja" in filas[0]:                  # detectores con caja
            pos = [f for f in filas if f["verdad_caja"]]
            neg = [f for f in filas if not f["verdad_caja"]]
            hit = [bool(f["pred_caja"]) and iou_caja(f["pred_caja"], f["verdad_caja"]) >= 0.5 for f in pos]
            pt = [f.get("punto_ok") for f in pos if f.get("punto_ok") is not None]
            fp = media(bool(f["pred_caja"]) for f in neg) if neg else None
            det = {"recall_iou50": round(media(hit), 3), "iou_medio": round(media(iou_caja(f["pred_caja"], f["verdad_caja"]) if f["pred_caja"] else 0 for f in pos), 3),
                   "falsos_positivos_en_sin_forma": None if fp is None else round(fp, 3),
                   "por_forma": {k: round(media(h for h, f in zip(hit, pos) if f["forma"] == k), 3) for k in ("flecha", "circulo") if any(f["forma"] == k for f in pos)}}
            if pt:
                det["punto_dentro_caja"] = round(media(pt), 3)
            return {"puntaje": round(media(hit), 3), "metrica": "recall con IoU>=0,5 (cuadros con forma dibujada)", "sentido": "mayor", "n": n, "detalle": det}
        acc = media(f["pred"] == f["verdad"] for f in filas)
        por = {k: round(media(f["pred"] == f["verdad"] for f in filas if f["verdad"] == k), 3) for k in FORMAS if any(f["verdad"] == k for f in filas)}
        return {"puntaje": round(acc, 3), "metrica": "acc forma (flecha/círculo/ninguna)", "sentido": "mayor", "n": n,
                "detalle": {"acc_por_forma": por, "azar": 0.33}}
    if etapa == "B6":
        ious = [f["iou"] for f in filas]
        return {"puntaje": round(media(ious), 3), "metrica": "IoU medio de la máscara", "sentido": "mayor", "n": n,
                "detalle": {"iou_min": round(min(ious), 3), "iou_ge_080": round(media(i >= 0.8 for i in ious), 3), "iou_ge_090": round(media(i >= 0.9 for i in ious), 3)}}
    if etapa == "B7":
        w = wer([f["verdad"] for f in filas], [f["pred"] for f in filas])
        return {"puntaje": round(w, 4), "metrica": "WER (palabras, normalizado)", "sentido": "menor", "n": n,
                "detalle": {"wer": round(w, 4), "filas_sin_error": sum(norm_txt(f["verdad"]) == norm_txt(f["pred"]) for f in filas)}}
    raise ValueError(etapa)
