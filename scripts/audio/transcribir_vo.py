"""Transcribe un VO suelto (mp3/wav) a <pieza>/edit/transcripts/<stem>.json (formato de build_av.py).

Uso: PYTHONUTF8=1 python scripts/transcribir_vo.py <carpeta_pieza> <audio.mp3>
Whisper medium + word_timestamps. Imprime el texto y la cantidad de palabras.
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.comun.gpu_lock import cargar_whisper, whisper_a_cpu  # 07-10: turno de Whisper del sistema

pieza = Path(sys.argv[1]); audio = pieza / sys.argv[2]
out = pieza / "edit" / "transcripts"; out.mkdir(parents=True, exist_ok=True)
import time
r = None
for intento in range(8):         # el turno ya serializa los Whisper; esto cubre un OOM de CUDA al transcribir
    try:                          # (carga Y transcribe: CUBLAS/CUDA OOM sale recién al transcribir)
        r = cargar_whisper("medium", "transcribir_vo", device="cpu" if intento else None).transcribe(
            str(audio), language="es", word_timestamps=True, fp16=False)
        break
    except Exception as ex:
        print(f"   intento {intento+1}: {type(ex).__name__} — reintento en CPU en 30 s", flush=True)
        whisper_a_cpu()
        time.sleep(30)
if r is None:
    sys.exit("!! no pude transcribir (GPU/RAM ocupadas): reintentar más tarde")
words = [{"type": "word", "text": w["word"].strip(), "start": round(w["start"], 3),
          "end": round(w["end"], 3), "speaker_id": None}
         for s in r["segments"] for w in s.get("words", [])]
json.dump({"language": "es", "text": r["text"].strip(), "words": words},
          open(out / (audio.stem + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(r["text"].strip()); print(len(words), "palabras")
print(" ".join(f"{w['text']}[{w['start']:.2f}]" for w in words))
