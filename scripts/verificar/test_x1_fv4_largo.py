# -*- coding: utf-8 -*-
"""test_x1_fv4_largo.py — X1 (auditoría 24-10): la rama SIN música de voz_fv4_en_base lleva -t; el control a:0 vs v:0.
Sintético: voz de 6,533 s (largo de ad4), la cadena real `vox` (loudnorm...) con y sin el flag.
Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_x1_fv4_largo.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "audio"))
import voz_fv4_en_base as v  # noqa: E402

RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_x1_"))
ADUR = 6.533
t = np.arange(int(ADUR * 48000)) / 48000
voz = 0.2 * np.sin(2 * np.pi * 220 * t) * (1 + np.sin(2 * np.pi * 3 * t)) / 2
wav = T / "fv4.wav"
with wave.open(str(wav), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
    w.writeframes((voz * 32767).astype(np.int16).tobytes())
VOX = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,volume=1.0"


def mux(audio, nombre):
    """video mudo de ADUR s a 30 fps + el audio, sin -shortest (como voz_fv4_en_base)."""
    out = T / nombre
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=gray:s=108x192:r=30:d={ADUR}", "-i", str(audio),
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "copy", str(out)], check=True)
    return out


a_sin = T / "sin.m4a"
subprocess.run([str(c) for c in v.cmd_sin_musica(wav, VOX, ADUR, a_sin, recortar=False)], capture_output=True, check=True)
a_con = T / "con.m4a"
subprocess.run([str(c) for c in v.cmd_sin_musica(wav, VOX, ADUR, a_con, recortar=True)], capture_output=True, check=True)
d_sin = v.dur_stream(a_sin, "a:0")
d_con = v.dur_stream(a_con, "a:0")
chk("sin flag: el audio sobra >= 20 ms (el defecto medido)", d_sin - ADUR >= 0.020, f"{d_sin:.3f} vs {ADUR}")
chk("con flag: el audio mide el spine (+-5 ms)", abs(d_con - ADUR) <= 0.005, f"{d_con:.3f} vs {ADUR}")
ok_sin, dif_sin = v.audio_vs_video_ok(mux(a_sin, "m_sin.mp4"))
ok_con, dif_con = v.audio_vs_video_ok(mux(a_con, "m_con.mp4"))
chk("control a:0 vs v:0 marca el audio largo", not ok_sin, f"{dif_sin * 1000:+.0f} ms")
chk("control a:0 vs v:0 pasa con -t", ok_con, f"{dif_con * 1000:+.0f} ms")
chk("el comando con flag lleva -t y el otro no", "-t" in [str(x) for x in v.cmd_sin_musica(wav, VOX, ADUR, a_con, recortar=True)]
    and "-t" not in [str(x) for x in v.cmd_sin_musica(wav, VOX, ADUR, a_con, recortar=False)])
os.environ["FV4_AUDIO_AL_SPINE"] = "0"
chk("env FV4_AUDIO_AL_SPINE=0 apaga", v.recortar_al_spine() is False)
os.environ["FV4_AUDIO_AL_SPINE"] = "1"
chk("env FV4_AUDIO_AL_SPINE=1 enciende", v.recortar_al_spine() is True)
del os.environ["FV4_AUDIO_AL_SPINE"]
_dec = json.loads((Path(v.__file__).resolve().parents[1] / "comun" / "decisiones" / "fv4_audio.json").read_text(encoding="utf-8"))
chk("sin env manda decisiones/fv4_audio.json (apagado hasta el OK de Leandro)",
    v.recortar_al_spine() is bool(_dec["recortar_audio_al_spine_sin_musica"]))

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
