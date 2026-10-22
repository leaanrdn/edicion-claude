# -*- coding: utf-8 -*-
"""Transcripts con word-timestamps para un proyecto entero, en el formato que espera build.py.

    python transcribir.py "C:\\Users\\user\\Downloads\\MIER5"          # todos los ad*/
    python transcribir.py "<proyecto>" ad3 ad7                          # solo esos

SIEMPRE `medium` [[whisper-medium-no-base]]: el transcript define el trim y con `base` se pierde
el ancla `Corte`. Saltea lo ya transcripto (re-ejecutable). Antes esto era un `_transcribe_words.py`
copiado a mano en cada carpeta de proyecto — ahora es la herramienta.

⚠ GUARDA DE COLA COMIDA (R40, 2026-08-11). Whisper puede cortar la transcripción después del
primer segmento y devolver un transcript **corto pero verosímil**: el clip
`Woman_explaining_product_ingredi…` de R40-c1 dio *«¿Y qué lleva dentro?»* —4 palabras— sobre 8 s
de audio continuo, y la respuesta entera de la avatar quedó afuera. **No lo arregla ningún
parámetro**: probamos wav vs mp4, `condition_on_previous_text=False`, `temperature=0` y los tres
thresholds en None — todos dan las mismas 4 palabras. Lo único que lo destraba es **no arrancar
desde el principio** (o pasarle un `initial_prompt`), así que acá se compara el fin del transcript
contra el fin del habla real por VAD y, si sobra habla, se re-transcribe la cola y se pega con su
offset. Sin esto el bloque entra al job mudo o se pierde: en R40-c1 `qa_clips_generados.py` lo vio
como «BLOQUE SIN CLIP», que es la única razón por la que apareció.

API (03-10, Leandro: «para la etapa de la voz/transcripción debés usar lo mismo que usás para la transcripción al editar»):
`analizar_referencias.py` (etapa T) importa `cargar_modelo()` y `transcribir(f, model)` de ACÁ — no hay otra copia.
Importar este módulo no corre nada; el CLI vive en `main()`.
"""
import glob, json, os, subprocess, sys, tempfile, warnings
from pathlib import Path

warnings.filterwarnings("ignore")

COLA_MIN = 1.0          # s de habla sin transcribir que disparan el segundo pase
MODELO = "medium"
_MODEL = None


def cargar_modelo():
    """Whisper `medium` (uno por proceso; se reusa). 07-10: con el TURNO de Whisper del sistema (uno en toda la
    máquina; espera en vez de cargar otro en CPU) — `scripts/comun/gpu_lock.py::cargar_whisper`."""
    global _MODEL
    if _MODEL is None:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from scripts.comun.gpu_lock import cargar_whisper
        _MODEL = cargar_whisper(MODELO, f"transcribir {Path(sys.argv[0]).name}")
    return _MODEL


def _palabras(r, off=0.0):
    return [{"type": "word", "text": w["word"].strip(),
             "start": round(w["start"] + off, 3), "end": round(w["end"] + off, 3),
             "speaker_id": None}
            for seg in r["segments"] for w in seg.get("words", [])]


def transcribir(f, model=None):
    """Transcript completo, con el segundo pase sobre la cola si Whisper la abandonó. -> (texto, words, aviso)."""
    from trim_vad import speech_bounds
    model = model or cargar_modelo()
    r = model.transcribe(f, language="es", word_timestamps=True, fp16=False)
    words = _palabras(r)
    texto = r["text"].strip()
    if not words:
        return texto, words, ""
    try:
        _, fin_habla = speech_bounds(f)
    except Exception:
        return texto, words, ""                       # sin VAD no hay guarda, pero no se cae
    if fin_habla is None or fin_habla - words[-1]["end"] < COLA_MIN:
        return texto, words, ""
    # Arrancar DESPUÉS de lo ya transcripto es lo único que destraba el dropout, y tiene que ser
    # un wav recortado de verdad: con `clip_timestamps=` el modelo se cuelga (probado, R40).
    off = words[-1]["end"] + 0.10
    fd, wav = tempfile.mkstemp(suffix=".wav"); os.close(fd)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{off:.3f}", "-i", f,
                    "-ac", "1", "-ar", "16000", wav], check=True)
    r2 = model.transcribe(wav, language="es", word_timestamps=True, fp16=False)
    try:
        os.unlink(wav)
    except OSError:
        pass
    w2 = _palabras(r2, off)
    if not w2:
        return texto, words, f"  ~~ cola de {fin_habla - words[-1]['end']:.1f}s sin transcribir"
    return (texto + " " + r2["text"].strip()).strip(), words + w2, \
           f"  ++ 2º pase: +{len(w2)} palabras desde {off:.1f}s (Whisper había cortado)"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    BASE = Path(sys.argv[1])
    # ⛔ GUARDA (2026-08-14): con una ruta relativa mal parada o una carpeta sin adN esto terminaba
    # en «listo — 0 clips transcriptos» con exit 0 — un éxito que no hizo nada, la peor clase de
    # fallo [[gates-ciegos-y-gates-que-mienten]]. Pasó con `transcribir.py "R42 MARTES"` corrido
    # desde EdicionClaude: la carpeta vive en Downloads y el glob devolvió vacío sin quejarse.
    if not BASE.is_dir():
        sys.exit(f"!! no existe la carpeta {BASE} — ¿la ruta es absoluta? (la relativa se resuelve "
                 f"desde el cwd, no desde Downloads)")
    ads = sys.argv[2:] or sorted(d.name for d in BASE.glob("ad*") if d.is_dir())
    if not ads:
        sys.exit(f"!! {BASE} no tiene subcarpetas ad* — nada que transcribir (¿es la carpeta del "
                 f"proyecto o la de un creativo? acá va la RAÍZ del proyecto)")
    faltan = [a for a in ads if not (BASE / a).is_dir()]
    if faltan:
        sys.exit(f"!! no existen: {', '.join(faltan)}")
    # ⚠ Y los NOMBRES CON EMOJI rompen a Whisper: ffmpeg no abre la ruta y el error parece de audio.
    # Los clips del estudio no traen emojis, pero un video de REFERENCIA de Instagram sí («…👇🏻.mp4»):
    # a esos, copiarlos al scratchpad con nombre plano antes de transcribir.
    model = cargar_modelo()
    total = 0
    for ad in ads:
        out = BASE / ad / "edit" / "transcripts"
        out.mkdir(parents=True, exist_ok=True)
        for f in sorted(glob.glob(str(BASE / ad / "*.mp4"))):
            dst = out / (Path(f).stem + ".json")
            if dst.exists():
                continue
            texto, words, aviso = transcribir(f, model)
            dst.write_text(json.dumps({"language": "es", "text": texto, "words": words},
                                      ensure_ascii=False, indent=1), encoding="utf-8")
            total += 1
            print(f"  {ad}/{Path(f).stem}  ({len(words)} palabras)", flush=True)
            if aviso:
                print(aviso, flush=True)
    print(f"listo — {total} clips transcriptos")


if __name__ == "__main__":
    main()
