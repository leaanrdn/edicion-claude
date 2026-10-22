"""Transcribe una VO con tiempos por palabra (Whisper medium, turno del sistema vía gpu_lock) y la guarda en JSON.
Imprime una línea por frase: inicio–fin y texto.

Uso:
  python scripts/sonido_que_no_existe/transcribir_vo.py <vo.mp3> <salida.json>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
from gpu_lock import cargar_whisper  # noqa: E402

GUION = ("¿Y si te dijera que hay personas que nunca escuchan el silencio? Aunque no haya ningún ruido alrededor, "
         "pueden percibir un zumbido, un pitido o un sonido constante. Y lo más interesante es que no se trata "
         "solamente del oído. El cerebro también participa en cómo percibimos ese sonido. Se llama tinnitus. Y hace "
         "décadas que científicos de todo el mundo investigan cómo entenderlo y abordarlo. Porque entender lo que "
         "escuchamos es el primer paso para explorar nuevas posibilidades.")


def main():
    vo, out = sys.argv[1], Path(sys.argv[2])
    m = cargar_whisper("medium", quien="sonido_vo")
    r = m.transcribe(vo, language="es", word_timestamps=True, initial_prompt=GUION, condition_on_previous_text=False)
    palabras = [{"w": w["word"].strip(), "a": round(w["start"], 3), "b": round(w["end"], 3)}
                for s in r["segments"] for w in s["words"]]
    out.write_text(json.dumps({"vo": vo, "palabras": palabras}, ensure_ascii=False, indent=1), encoding="utf-8")
    frase, ini = [], None
    for p in palabras:
        if ini is None:
            ini = p["a"]
        frase.append(p["w"])
        if p["w"].endswith((".", "?", "!")):
            print(f"{ini:6.2f}–{p['b']:6.2f}  {' '.join(frase)}")
            frase, ini = [], None
    if frase:
        print(f"{ini:6.2f}–{palabras[-1]['b']:6.2f}  {' '.join(frase)}")


if __name__ == "__main__":
    main()
