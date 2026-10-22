# -*- coding: utf-8 -*-
"""Utilidades comunes del BANCO B (persona y habla) del analisis de referencias SIN Gemini.

Todo local: ffmpeg + numpy + YOLO/mediapipe/rembg/whisper. Salidas en analisis/verdad-referencias/_banco/B/.
Nada va por nombre de archivo, de video ni por tiempo.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
VERDAD = RAIZ / "analisis" / "verdad-referencias"
VIDEOS = RAIZ / "referencias" / "verdad"
BANCO = VERDAD / "_banco" / "B"
CACHE = BANCO / "cache"
TRANSCRIPTS = Path.home() / "Downloads" / "R68" / "_referencias" / "edit" / "transcripts"
REFS = [f"R68-jj{i}" for i in range(1, 8)]
FPS_F = 3            # cuadros por segundo para las medidas por cuadro
HASTA_MAX = 150.0    # s evaluados como mucho por referencia (jj1 auditado a 68 s; jj3 entero = 144,6 s; jj5/jj6 son a-roll fijo despues)


def verdad(ref):
    return json.loads((VERDAD / f"{ref}.json").read_text(encoding="utf8"))


def hasta_de(ref):
    """Segundos que se miden de la referencia: auditado_hasta_s (o el video entero) con tope HASTA_MAX."""
    v = verdad(ref)
    t = v.get("auditado_hasta_s") or v["dur_s"]
    return min(float(t), HASTA_MAX)


def planos_verdad(ref):
    """Planos de la verdad recortados a `hasta_de(ref)` (frontera oraculo: aisla al clasificador de la segmentacion)."""
    T = hasta_de(ref)
    out = []
    for p in verdad(ref)["planos"]:
        if p["t0"] >= T:
            continue
        q = dict(p)
        q["t1"] = min(p["t1"], T)
        out.append(q)
    return out


def transcript(ref):
    j = TRANSCRIPTS / f"{ref.split('-')[-1]}.json"
    d = json.loads(j.read_text(encoding="utf8"))
    return [w for w in d.get("words", []) if w.get("type", "word") == "word"]


def cuadros_rgb(video, fps, hasta, w=360, h=640):
    """Generador (t, cuadro BGR uint8 h x w x 3) a `fps` hasta `hasta` s, por pipe de ffmpeg (sin disco)."""
    cmd = ["ffmpeg", "-v", "error", "-t", str(hasta), "-i", str(video), "-an", "-vf",
           f"fps={fps},scale={w}:{h}:flags=area", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = w * h * 3
    i = 0
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield i / fps, np.frombuffer(b, np.uint8).reshape(h, w, 3)
        i += 1
    p.stdout.close()
    p.wait()


def guardar(path, obj):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf8")


class Reloj:
    def __init__(self):
        self.t = {}

    def __call__(self, k):
        r = self

        class _C:
            def __enter__(s):
                s.t0 = time.time()

            def __exit__(s, *a):
                r.t[k] = r.t.get(k, 0.0) + time.time() - s.t0
        return _C()
