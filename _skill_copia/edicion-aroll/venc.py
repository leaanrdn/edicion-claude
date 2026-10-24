# -*- coding: utf-8 -*-
"""venc.py — EL codificador de video del motor, en un solo lugar.

    from venc import venc
    ["ffmpeg", ..., *venc(18), "-pix_fmt", "yuv420p", out]

Devuelve los argumentos de `-c:v` para una calidad dada en la escala CRF de libx264:
  · con GPU NVIDIA → `h264_nvenc` preset p5, VBR con `-cq = crf + 4`
  · sin GPU (o `EDICION_NO_NVENC=1`) → `libx264 -crf <crf> -preset medium`, lo de siempre

⛔ Por qué (Leandro 28-09, «optimizar la velocidad manteniendo calidad»). MEDIDO sobre R65/ad6
(92 s, av_nosubs, VMAF contra el fuente):
  libx264 CRF 18 medium → 21,4 s · 66 MB · VMAF 97,3   (lo que había)
  nvenc p5 CQ 22        →  7,6 s · 81 MB · VMAF 97,7   (2,8× más rápido, calidad ≥, +23 % de peso)
  nvenc p5 CQ 24        →  7,6 s · 63 MB · VMAF 97,2
Por eso el mapeo es CQ = CRF + 4: iguala o supera la calidad de cada CRF que usaba el motor.

⚠ La prueba de NVENC corre UNA vez por proceso (~0,3 s). Si la GPU está ocupada por otros encodes
(las GeForce limitan las sesiones NVENC simultáneas) y un ffmpeg falla con «OpenEncodeSessionEx
failed» / «No capable devices found», correr con `EDICION_NO_NVENC=1` → vuelve a libx264.
⚠ 24-10 (auditoría E, `AUDITORIA-SISTEMA-2026-10-24/datos/E-nvenc/_INFORME-E.md`): con la GPU llena la prueba fallaba UNA
vez y la pieza entera salía en libx264 SIN AVISO (fx 28 s contra 9 s, CPU al 99 %). Ahora se reintenta 3 veces (~2 s
entre intentos) y, si igual cae, se avisa por stderr. La calidad no cambia (VMAF 97,4 NVENC contra libx264); el tiempo sí.
"""
import functools, os, subprocess, sys, time

NVENC_INTENTOS = 3
NVENC_PAUSA_S = 2.0


def _prueba_nvenc():
    try:
        r = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=s=256x256:d=0.2",
                            "-c:v", "h264_nvenc", "-f", "null", "-"], capture_output=True, timeout=30)
        return r.returncode == 0
    except Exception:
        return False


@functools.lru_cache(None)
def nvenc_ok():
    if os.environ.get("EDICION_NO_NVENC"):
        return False
    for i in range(NVENC_INTENTOS):
        if _prueba_nvenc():
            return True
        if i < NVENC_INTENTOS - 1:
            time.sleep(NVENC_PAUSA_S)
    print(f"⚠ NVENC no disponible ({NVENC_INTENTOS} pruebas) → libx264 (≈3× más lento, misma calidad)", file=sys.stderr,
          flush=True)
    return False


def venc(crf=18):
    crf = int(crf)
    if nvenc_ok():
        # `-profile:v high`: sin esto NVENC sale en Main (sin transformada 8x8) y libx264 en High.
        return ["-c:v", "h264_nvenc", "-preset", "p5", "-tune", "hq", "-profile:v", "high", "-rc", "vbr",
                "-cq", str(crf + 4), "-b:v", "0"]
    return ["-c:v", "libx264", "-crf", str(crf), "-preset", "medium"]


# ── 11-10: mp4 SANO (un ffmpeg con NVENC que cae deja 48 bytes y nadie lo ve hasta el final) ──────────────────
def _dur_stream(p, sel):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", sel, "-show_entries", "stream=duration",
                        "-of", "default=nw=1:nk=1", str(p)], capture_output=True, text=True).stdout.strip()
    try:
        return float(o.splitlines()[0]) if o and o.splitlines()[0] != "N/A" else 0.0
    except Exception:
        return 0.0


def vdur(p):
    """Duración del STREAM de video (el contenedor miente cuando hay truncado)."""
    return _dur_stream(p, "v:0")


def mp4_sano(p, D=None, tol=0.5):
    """(ok, motivo). mp4 > 10 kB y stream de video ≈ D (si D es None, ≈ la duración de su propio audio, si tiene)."""
    import pathlib
    p = pathlib.Path(p)
    if not p.exists():
        return False, "no existe"
    n = p.stat().st_size
    if n <= 10_000:
        return False, f"pesa {n} bytes"
    v = vdur(p)
    if v <= 0:
        return False, "sin stream de video legible"
    if D is None:
        D = _dur_stream(p, "a:0") or None
    if D is not None and abs(v - D) >= tol:
        return False, f"video dura {v:.2f} s y se esperaba {D:.2f} s"
    return True, ""
