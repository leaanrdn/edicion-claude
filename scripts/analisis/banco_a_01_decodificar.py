# -*- coding: utf-8 -*-
"""Banco A.1 — decodificar TODOS los cuadros en chico (160x90 gris, fps nativo): ffmpeg pipe · ffmpeg NVDEC · PyAV.

    .venv-voz/Scripts/python.exe scripts/analisis/banco_a_01_decodificar.py [--reps 2] [--solo R68-jj2]

Mide por candidato y por video: segundos (mínimo de --reps) y IGUALDAD de cuadros contra el candidato `ffmpeg_pipe`
(el actual de `transiciones_video.perfil`): n de cuadros, % de cuadros idénticos, diferencia media/máx por píxel.
Salida: analisis/verdad-referencias/_banco/A/01_decodificar.json
"""
import subprocess
import sys
import time

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from banco_a_comun import REFS, Reloj, gpu, guardar, video  # noqa: E402

W, H = 160, 90


def fps_de(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                        "-of", "csv=p=0", str(v)], capture_output=True, text=True)
    a, b = r.stdout.strip().split("/")
    return float(a) / float(b)


def _crudo(p):
    x = np.frombuffer(p.stdout, np.uint8)
    n = len(x) // (W * H)
    return x[:n * W * H].reshape(n, H, W)


def ffmpeg_pipe(v, fps):      # actual
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(v), "-an", "-vf",
                        f"fps={fps},scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    return _crudo(p)


def ffmpeg_pipe_sinfps(v, fps):   # sin el filtro fps (cuadros tal como vienen)
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(v), "-an", "-vf",
                        f"scale={W}:{H}:flags=area,format=gray", "-vsync", "passthrough", "-f", "rawvideo", "-"],
                       capture_output=True)
    return _crudo(p)


def nvdec_cpu_scale(v, fps):    # NVDEC decodifica; el escalado y el gris los hace la CPU (misma matemática que el actual)
    with gpu("banco A1 nvdec"):
        p = subprocess.run(["ffmpeg", "-v", "error", "-hwaccel", "cuda", "-i", str(v), "-an", "-vf",
                            f"fps={fps},scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    return _crudo(p)


def nvdec_gpu_scale(v, fps):    # decodifica Y escala en la GPU (scale_cuda) y baja sólo el plano de luminancia
    with gpu("banco A1 nvdec+scale_cuda"):
        p = subprocess.run(["ffmpeg", "-v", "error", "-hwaccel", "cuda", "-hwaccel_output_format", "cuda", "-i", str(v),
                            "-an", "-vf", f"fps={fps},scale_cuda={W}:{H}:interp_algo=bilinear,hwdownload,format=nv12,format=gray",
                            "-f", "rawvideo", "-"], capture_output=True)
    return _crudo(p)


def pyav(v, fps):
    import av
    out = []
    with av.open(str(v)) as c:
        s = c.streams.video[0]
        s.thread_type = "AUTO"
        for f in c.decode(s):
            out.append(f.reformat(width=W, height=H, format="gray", interpolation="AREA").to_ndarray())
    return np.stack(out)


def pyav_yuv_plano(v, fps):     # PyAV sin conversión de color: toma el plano Y y lo reduce con cv2 (INTER_AREA)
    import av
    import cv2
    out = []
    with av.open(str(v)) as c:
        s = c.streams.video[0]
        s.thread_type = "AUTO"
        for f in c.decode(s):
            y = f.to_ndarray(format="gray")
            out.append(cv2.resize(y, (W, H), interpolation=cv2.INTER_AREA))
    return np.stack(out)


def cv2_cap(v, fps):
    import cv2
    cap = cv2.VideoCapture(str(v))
    out = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
        out.append(cv2.resize(g, (W, H), interpolation=cv2.INTER_AREA))
    cap.release()
    return np.stack(out)


CANDIDATOS = {"ffmpeg_pipe": ffmpeg_pipe, "ffmpeg_pipe_sinfps": ffmpeg_pipe_sinfps, "ffmpeg_nvdec_escala_cpu": nvdec_cpu_scale,
              "ffmpeg_nvdec_scale_cuda": nvdec_gpu_scale, "pyav_area": pyav, "pyav_plano_Y_cv2": pyav_yuv_plano,
              "cv2_videocapture": cv2_cap}


def main():
    a = sys.argv[1:]
    reps = int(a[a.index("--reps") + 1]) if "--reps" in a else 2
    refs = [a[a.index("--solo") + 1]] if "--solo" in a else REFS
    res = {}
    for ref in refs:
        v = video(ref)
        fps = fps_de(v)
        base = None
        res[ref] = {"fps": fps}
        for nom, fn in CANDIDATOS.items():
            ts, fr = [], None
            try:
                for _ in range(reps):
                    with Reloj() as r:
                        fr = fn(v, fps)
                    ts.append(r.s)
            except Exception as e:  # noqa: BLE001
                res[ref][nom] = {"error": str(e)[:200]}
                continue
            if nom == "ffmpeg_pipe":
                base = fr
            d = {"seg": round(min(ts), 2), "n": int(len(fr))}
            if base is not None and nom != "ffmpeg_pipe":
                m = min(len(base), len(fr))
                if m:
                    df = np.abs(base[:m].astype(np.int16) - fr[:m].astype(np.int16))
                    d.update({"dn": int(len(fr) - len(base)), "pct_identicos": round(float((df.reshape(m, -1).max(1) == 0).mean()) * 100, 1),
                              "dif_media": round(float(df.mean()), 3), "dif_max": int(df.max()),
                              "pct_cuadros_dif_media_gt1": round(float((df.reshape(m, -1).mean(1) > 1).mean()) * 100, 1)})
            res[ref][nom] = d
            print(ref, nom, d, flush=True)
        del base
    tot = {}
    for ref in refs:
        for nom, d in res[ref].items():
            if isinstance(d, dict) and "seg" in d:
                tot.setdefault(nom, 0.0)
                tot[nom] += d["seg"]
    res["_total_seg"] = {k: round(v, 1) for k, v in tot.items()}
    print("TOTAL seg:", res["_total_seg"])
    guardar("01_decodificar.json", res)


if __name__ == "__main__":
    main()
