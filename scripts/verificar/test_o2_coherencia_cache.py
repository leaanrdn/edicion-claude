# -*- coding: utf-8 -*-
"""test_o2_coherencia_cache.py — O2 (24-10): `coherencia.transcribir_entregable` cachea por HASH DEL AUDIO (paquetes), no por
ruta+fecha: dos mp4 con otra imagen y el mismo audio = UNA transcripción; otro audio = otra; sin audio = clave vieja.
Whisper FALSO (sin GPU) y caché en una carpeta temporal. Uso: PYTHONIOENCODING=utf-8 "C:/Program Files/Python312/python.exe" scripts/verificar/test_o2_coherencia_cache.py"""
import shutil
import subprocess
import sys
import tempfile
import types
from pathlib import Path

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
sys.path.insert(0, str(EDIC))
RES = []
chk = lambda n, ok, d="": RES.append((n, "PASA" if ok else "FALLA", d))
T = Path(tempfile.mkdtemp(prefix="test_o2_"))


def ff(*a):
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *map(str, a)], check=True, stdin=subprocess.DEVNULL)


# audio AAC codificado DOS veces desde la misma fuente (como dos pasadas de fx) + otro audio
for n, f in (("a1", 440), ("a2", 440), ("b", 880)):
    ff("-f", "lavfi", "-i", f"sine=f={f}:d=6", "-c:a", "aac", "-b:a", "192k", T / f"{n}.m4a")
ff("-f", "lavfi", "-i", "testsrc=d=6:s=320x240:r=30", "-i", T / "a1.m4a", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-c:a", "copy", T / "A.mp4")
ff("-f", "lavfi", "-i", "color=red:d=6:s=320x240:r=30", "-i", T / "a2.m4a", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-c:a", "copy", T / "B.mp4")
ff("-f", "lavfi", "-i", "testsrc=d=6:s=320x240:r=30", "-i", T / "b.m4a", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-c:a", "copy", T / "D.mp4")
ff("-f", "lavfi", "-i", "testsrc=d=6:s=320x240:r=30", "-c:v", "libx264", T / "mudo.mp4")

import coherencia as C  # noqa: E402

C.CACHE = T / "cache"
llamadas = []
falso = types.ModuleType("transcribir")
falso.transcribir = lambda wav, m: (llamadas.append(wav) or ("hola", [{"text": " hola", "start": 0.1, "end": 0.5}], None))
sys.modules["transcribir"] = falso
C.modelo = lambda: ("falso", "cpu")

hA, hB, hD = C.hash_audio(T / "A.mp4"), C.hash_audio(T / "B.mp4"), C.hash_audio(T / "D.mp4")
chk("hash de audio: 64 hex", bool(hA) and len(hA) == 64, str(hA))
chk("misma fuente codificada 2 veces + otra imagen → mismo hash", hA == hB, f"{hA} {hB}")
chk("otro audio → otro hash", hA != hD)
chk("sin pista de audio → None", C.hash_audio(T / "mudo.mp4") is None)

w1, _, how1 = C.transcribir_entregable(T / "A.mp4")
w2, _, how2 = C.transcribir_entregable(T / "B.mp4")
chk("A transcribe (1 llamada)", len(llamadas) == 1 and "whisper" in how1, f"{len(llamadas)} {how1}")
chk("B (misma voz, otra imagen) sale de la caché sin Whisper", len(llamadas) == 1 and how2.startswith("caché") and w2 == w1, f"{len(llamadas)} {how2}")
C.transcribir_entregable(T / "D.mp4")
chk("D (otra voz) vuelve a transcribir", len(llamadas) == 2)
chk("los archivos de caché por audio se llaman audio-*.json", len(list(C.CACHE.glob("audio-*.json"))) == 2)
chk("sin temporales sueltos", not list(C.CACHE.glob("*.tmp")))

# dicho_aislado: la misma ventana del mismo audio no vuelve a cargar Whisper
cargas = []


class _M:
    def transcribe(self, wav, **k):
        cargas.append(wav)
        return {"text": "hola"}


C.modelo = lambda: (_M(), "cpu")
r1 = C.dicho_aislado(T / "A.mp4", 1.0, 2.0, ["hola"])
r2 = C.dicho_aislado(T / "B.mp4", 1.0, 2.0, ["hola"])
r3 = C.dicho_aislado(T / "A.mp4", 2.0, 3.0, ["hola"])
chk("dicho_aislado: misma ventana y mismo audio (otro mp4) = 1 sola transcripción", r1 and r2 and len(cargas) == 2 and r3,
    f"{r1} {r2} {r3} cargas={len(cargas)}")

for n, e, x in RES:
    print(f"{e:6} {n}" + (f"  [{x}]" if e == "FALLA" else ""))
shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if any(e == "FALLA" for _, e, _ in RES) else 0)
