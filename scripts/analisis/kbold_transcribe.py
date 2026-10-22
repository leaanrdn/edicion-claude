# -*- coding: utf-8 -*-
"""Transcript con word-timestamps (Whisper medium) para UN video suelto de referencia
(no es un proyecto ad*/, por eso no uso transcribir.py). Escribe JSON con las palabras.

    python kbold_transcribe.py <video.mp4> <out.json> [--lang en]
"""
import json, sys, warnings
warnings.filterwarnings("ignore")

def main():
    path = sys.argv[1]
    out = sys.argv[2]
    lang = "en"
    if "--lang" in sys.argv:
        lang = sys.argv[sys.argv.index("--lang") + 1]
    import whisper
    model = whisper.load_model("medium")
    r = model.transcribe(path, language=lang, word_timestamps=True, fp16=False)
    words = [{"text": w["word"].strip(), "start": round(w["start"], 3), "end": round(w["end"], 3)}
             for seg in r["segments"] for w in seg.get("words", [])]
    data = {"text": r["text"].strip(), "words": words}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f"# {len(words)} palabras -> {out}")
    print(f"# texto: {data['text'][:200]}")
    for w in words[:20]:
        print(w)

if __name__ == "__main__":
    main()
