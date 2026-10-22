# -*- coding: utf-8 -*-
"""Sonda de API (banco A.2): ¿cómo se llama RapidOCR sólo con detección, y cómo se invoca Windows.Media.Ocr desde winrt?"""
import asyncio
import sys
import time

import cv2
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_a_comun import gpu, video  # noqa: E402
from texto_en_video import muestrear  # noqa: E402

cuadros, dur = muestrear(video("R68-jj3"), 0.5, [])
t, fr = cuadros[3]
fr = cv2.resize(fr, (int(fr.shape[1] * 960 / fr.shape[0]), 960), interpolation=cv2.INTER_AREA)
print("cuadro", t, fr.shape)

from rapidocr_onnxruntime import RapidOCR  # noqa: E402
import torch  # noqa: F401,E402
with gpu("sonda ocr"):
    m = RapidOCR(det_use_cuda=True, cls_use_cuda=True, rec_use_cuda=True)
    r = m(fr)
    print("full:", [(round(float(s), 2), tx) for b, tx, s in r[0]][:4])
    r2 = m(fr, use_det=True, use_cls=False, use_rec=False)
    print("solo det:", type(r2), str(r2)[:300])


async def win(fr):
    from winrt.windows.globalization import Language
    from winrt.windows.graphics.imaging import BitmapPixelFormat, SoftwareBitmap
    from winrt.windows.media.ocr import OcrEngine
    from winrt.windows.storage.streams import DataWriter
    eng = OcrEngine.try_create_from_language(Language("es-ES"))
    bgra = cv2.cvtColor(fr, cv2.COLOR_BGR2BGRA)
    dw = DataWriter()
    dw.write_bytes(bgra.tobytes())
    bmp = SoftwareBitmap.create_copy_from_buffer(dw.detach_buffer(), BitmapPixelFormat.BGRA8, bgra.shape[1], bgra.shape[0])
    t0 = time.time()
    res = await eng.recognize_async(bmp)
    print("win:", round(time.time() - t0, 3), [(l.text, [(round(w.bounding_rect.x), round(w.bounding_rect.y)) for w in l.words][:1]) for l in res.lines][:4])

asyncio.run(win(fr))
