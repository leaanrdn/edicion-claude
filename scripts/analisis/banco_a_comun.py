# -*- coding: utf-8 -*-
"""Piezas comunes del BANCO DE HERRAMIENTAS LOCALES, grupo A (señal): rutas, verdad de R68, candado de GPU.

Los scripts `banco_a_*.py` leen la verdad (`analisis/verdad-referencias/R68-jjN.json`), los videos
(`referencias/verdad/R68-jjN.mp4`) y escriben en `analisis/verdad-referencias/_banco/A/`. Sólo R68 (R69 es control ciego).
"""
import json
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))

VERDAD = RAIZ / "analisis" / "verdad-referencias"
VIDEOS = RAIZ / "referencias" / "verdad"
SALIDA = VERDAD / "_banco" / "A"
OCR_CACHE = VERDAD / "_paso-A" / "_ocr"
REFS = [f"R68-jj{i}" for i in range(1, 8)]

from scripts.comun.gpu_lock import gpu  # noqa: F401,E402  (si falla el import, FALLA: nunca un candado de mentira, 02-10)


def video(ref):
    return VIDEOS / f"{ref}.mp4"


def verdad(ref):
    return json.loads((VERDAD / f"{ref}.json").read_text(encoding="utf8"))


def ocr_cache(ref):
    return json.loads((OCR_CACHE / f"{ref.split('-')[-1]}.json").read_text(encoding="utf8"))


def guardar(nombre, obj):
    SALIDA.mkdir(parents=True, exist_ok=True)
    (SALIDA / nombre).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf8")


class Reloj:
    def __enter__(self):
        self.t = time.perf_counter()
        return self

    def __exit__(self, *a):
        self.s = time.perf_counter() - self.t
