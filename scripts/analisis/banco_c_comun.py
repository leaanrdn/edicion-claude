# -*- coding: utf-8 -*-
"""BANCO C (modelos de visión LOCALES) - piezas comunes: rutas, verdad de R68, cuadros del medio de cada plano, mapa de etiquetas.

Todo local (SigLIP / Gemma-4-E4B / ffmpeg / numpy). SIN Gemini ni ninguna API. Salidas en analisis/verdad-referencias/_banco/C/.
Sólo R68 (R69 es control ciego). Nada va por nombre de archivo, de video ni por tiempo.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

VERDAD = RAIZ / "analisis" / "verdad-referencias"
VIDEOS = RAIZ / "referencias" / "verdad"
SALIDA = VERDAD / "_banco" / "C"
CACHE = SALIDA / "cache"
REFS = [f"R68-jj{i}" for i in range(1, 8)]
HASTA_MAX = 150.0

from scripts.comun.gpu_lock import gpu  # noqa: F401,E402  (si falla el import, FALLA: nunca un candado de mentira, 02-10)


def video(ref):
    return VIDEOS / f"{ref}.mp4"


def verdad(ref):
    return json.loads((VERDAD / f"{ref}.json").read_text(encoding="utf8"))


def hasta_de(ref):
    v = verdad(ref)
    return min(float(v.get("auditado_hasta_s") or v["dur_s"]), HASTA_MAX)


def planos_verdad(ref):
    """Planos de la verdad recortados a hasta_de(ref): la segmentación es la de la verdad (aísla al clasificador)."""
    T = hasta_de(ref)
    out = []
    for p in verdad(ref)["planos"]:
        if p["t0"] >= T:
            continue
        q = dict(p)
        q["t1"] = min(p["t1"], T)
        out.append(q)
    return out


def guardar(nombre, obj):
    SALIDA.mkdir(parents=True, exist_ok=True)
    (SALIDA / nombre).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf8")


def leer(nombre):
    return json.loads((SALIDA / nombre).read_text(encoding="utf8"))


def cuadro(ref, t, destino=None, ancho=540, video_path=None, cache=None):
    """Un cuadro del video en `t` s (jpg en cache). ffmpeg -ss antes de -i. `video_path` = otro video que no está en VIDEOS.
    `cache` = carpeta de caché propia (la integración `sin_gemini.py` NO usa la del banco: pisaría cuadros de otra referencia)."""
    destino = destino or (Path(cache) if cache else CACHE) / "frames" / f"{ref}_{t:08.3f}.jpg"
    destino = Path(destino)
    if destino.exists() and destino.stat().st_size > 0:
        return destino
    destino.parent.mkdir(parents=True, exist_ok=True)
    # (07-10, R74) un `t` en la cola del video (último plano, fin de un límite) cae DESPUÉS del último
    # cuadro decodificable → «Nothing was written… received no packets» y la excepción tiraba la etapa V
    # entera (6 de 7 referencias). Se reintenta un poco antes; sólo si ninguno sale, se corta.
    for dt in (0.0, 0.1, 0.3, 0.6, 1.0):
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0.0, t - dt):.3f}", "-i", str(video_path or video(ref)),
                            "-frames:v", "1", "-vf", f"scale={ancho}:-2:flags=area", "-q:v", "2", str(destino)], capture_output=True)
        if not r.returncode and destino.exists() and destino.stat().st_size > 0:
            return destino
    raise RuntimeError(r.stderr.decode("utf8", "replace")[-200:])


_REGION = None


def region_de(ref, t0):
    """Caja [x0,y0,x1,y1] (fracciones) del B-ROLL en el plano que empieza en t0 (banco_c_region.py), o None = cuadro entero."""
    global _REGION
    if _REGION is None:
        _REGION = leer("region.json")
    for r in _REGION.get(ref, []):
        if abs(r["t0"] - t0) < 0.06:
            return r["caja"] if r["modo"] == "recorte" else None
    return None


def recorte(ruta, caja, destino=None, cache=None):
    """Recorta `ruta` (jpg) a `caja` (fracciones) y lo guarda en cache/crops/; devuelve la ruta nueva."""
    from PIL import Image
    ruta = Path(ruta)
    destino = Path(destino) if destino else (Path(cache) if cache else CACHE) / "crops" / (ruta.stem + "_" + "_".join(f"{v:.3f}" for v in caja) + ".jpg")
    if not destino.exists():
        destino.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(ruta).convert("RGB")
        w, h = im.size
        im.crop((int(caja[0] * w), int(caja[1] * h), int(caja[2] * w), int(caja[3] * h))).save(destino, quality=92)
    return destino


def cuadros_plano(ref, p, n=1):
    """n cuadros repartidos DENTRO del plano (n=1 -> el del medio; n=3 -> 25/50/75 %)."""
    a, b = p["t0"], p["t1"]
    fr = [0.5] if n == 1 else [(i + 1) / (n + 1) for i in range(n)]
    return [(a + f * (b - a)) for f in fr]


# --- mapa de etiquetas de la verdad -> clases visuales (ver README: persona_muda y habla_a_camara dependen de `quien`) ---
CLASES10 = ["3d", "2d", "selfie", "selfie_espejo", "pov", "producto", "endcard", "persona_muda", "habla_a_camara", "otro"]
A_VISUAL = {"3d": "3d", "2d": "2d", "selfie": "selfie", "selfie_espejo": "selfie", "pov": "pov", "producto": "producto",
            "endcard": "placa", "persona_muda": "persona", "habla_a_camara": "persona", "otro": "otro"}
CLASES_V = ["3d", "2d", "selfie", "pov", "producto", "placa", "persona", "otro"]


def visual_de(tipo):
    return A_VISUAL.get(tipo, "otro")


class Reloj:
    def __enter__(self):
        self.t = time.perf_counter()
        return self

    def __exit__(self, *a):
        self.s = time.perf_counter() - self.t
