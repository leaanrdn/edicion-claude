# -*- coding: utf-8 -*-
"""BANCO B · transcripcion: whisper `medium` (el del repo: transcribir.py, openai-whisper, fp16=False) contra
large-v3-turbo en GPU (fp16), sin Gemini ni red.

    HF_HUB_OFFLINE=1 .venv-voz/Scripts/python.exe scripts/analisis/banco_b_voz_a_texto.py R68-jj2 R68-jj4 R68-jj7 [--ct2]

large-v3-turbo por defecto = el MISMO modelo por `transformers` (pipeline fp16, chunks de 30 s) desde la cache local de
Hugging Face (sin `HF_HUB_OFFLINE=1` intenta la red y falla). `--ct2` = faster-whisper (CTranslate2): exige CONVERTIR el
modelo a ~/.cache/ct2-whisper-large-v3-turbo (0,8-1,6 GB); el disco C: estaba lleno el 02-10 (OSError 28), por eso no es el
default. Se borra al final. Por referencia: segundos de cada modelo (sin carga) y diferencia de palabras (distancia de edicion
sobre palabras normalizadas) entre medium, turbo y el transcript que ya existe en Downloads/R68/_referencias/edit/transcripts.
Salida: _banco/B/voz_a_texto.json y los textos en _banco/B/voz_a_texto/. Cada modelo corre dentro de `with gpu(...)`.
"""
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banco_b_comun import BANCO, VIDEOS, guardar, transcript  # noqa: E402

from scripts.comun.gpu_lock import gpu  # noqa: E402

CT2 = Path.home() / ".cache" / "ct2-whisper-large-v3-turbo"
HF_TURBO = "openai/whisper-large-v3-turbo"


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ ]+", " ", t).split()


def dist(a, b):
    """Distancia de edicion entre listas de palabras."""
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def audio(ref, tmp):
    out = Path(tmp) / f"{ref}.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(VIDEOS / f"{ref}.mp4"), "-vn", "-ac", "1", "-ar", "16000",
                    str(out)], check=True)
    return str(out)


def convertir():
    from ctranslate2.converters import TransformersConverter
    t = time.time()
    TransformersConverter(HF_TURBO, copy_files=["tokenizer.json", "preprocessor_config.json"],
                          load_as_float16=True).convert(str(CT2), quantization="int8_float16")
    return time.time() - t


def main():
    refs = [a for a in sys.argv[1:] if not a.startswith("--")] or ["R68-jj2", "R68-jj4", "R68-jj7"]
    usar_ct2 = "--ct2" in sys.argv
    res = {"refs": {}}
    tmp = tempfile.mkdtemp(prefix="banco_b_wav_")
    wavs = {r: audio(r, tmp) for r in refs}
    textos = {}
    with gpu("banco B voz a texto medium"):
        import torch
        import whisper
        t = time.time()
        m = whisper.load_model("medium")
        res["carga_medium_s"] = round(time.time() - t, 1)
        for r in refs:
            t = time.time()
            x = m.transcribe(wavs[r], language="es", word_timestamps=True, fp16=False)
            res["refs"].setdefault(r, {})["medium_s"] = round(time.time() - t, 1)
            textos.setdefault(r, {})["medium"] = x["text"].strip()
        del m
        torch.cuda.empty_cache()
    with gpu("banco B voz a texto turbo"):
        import torch
        t = time.time()
        if usar_ct2:
            res["convertir_s"] = round(convertir(), 1)
            from faster_whisper import WhisperModel
            m = WhisperModel(str(CT2), device="cuda", compute_type="int8_float16")
        else:
            from transformers import pipeline
            m = pipeline("automatic-speech-recognition", model=HF_TURBO, torch_dtype=torch.float16, device="cuda:0")
        res["carga_turbo_s"] = round(time.time() - t, 1)
        res["turbo_motor"] = "faster-whisper int8_float16" if usar_ct2 else "transformers pipeline fp16 (chunk 30 s)"
        for r in refs:
            t = time.time()
            if usar_ct2:
                seg, _ = m.transcribe(wavs[r], language="es", word_timestamps=True)
                tx = " ".join(s.text.strip() for s in seg)
            else:
                tx = m(wavs[r], chunk_length_s=30, return_timestamps=True,
                       generate_kwargs={"language": "spanish", "task": "transcribe"})["text"].strip()
            res["refs"][r]["turbo_s"] = round(time.time() - t, 1)
            textos[r]["turbo"] = tx
        del m
        torch.cuda.empty_cache()
    out_dir = BANCO / "voz_a_texto"
    out_dir.mkdir(parents=True, exist_ok=True)
    for r in refs:
        textos[r]["existente"] = " ".join(w["text"] for w in transcript(r))
        for k, v in textos[r].items():
            (out_dir / f"{r}_{k}.txt").write_text(v, encoding="utf8")
        n = {k: norm(v) for k, v in textos[r].items()}
        d = res["refs"][r]
        d["palabras"] = {k: len(v) for k, v in n.items()}
        for a, b in (("medium", "turbo"), ("medium", "existente"), ("turbo", "existente")):
            d[f"dif_{a}_{b}"] = dist(n[a], n[b])
    guardar(BANCO / "voz_a_texto.json", res)
    print(res)
    shutil.rmtree(tmp, ignore_errors=True)
    if usar_ct2:
        shutil.rmtree(CT2, ignore_errors=True)


if __name__ == "__main__":
    main()
