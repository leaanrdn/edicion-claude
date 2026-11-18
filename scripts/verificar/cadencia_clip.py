"""cadencia_clip.py — ¿a qué velocidad habla el avatar en un clip generado? (fonemas por segundo)

Leandro, 2026-09-26: *«la persona habla muy lento, necesito que pongas más sílabas por bloque»*.
Para decidir cuántos fonemas lleva un bloque hay que MEDIR la cadencia real del motor, no suponerla:
Whisper `medium` con tiempos por palabra → tramo hablado (1ª palabra → última) → fonemas / segundo,
y cuánto del clip queda en silencio.

    python scripts/verificar/cadencia_clip.py <clip.mp4> [<clip.mp4> …] [--meta 14.6]

Con `--meta` (fon/s objetivo; 14,6 = la cadencia de los winners) imprime cuántos fonemas debería
llevar un bloque para llenar el clip a esa velocidad. Las rutas con unicode/espacios se copian a un
temporal ASCII (Windows).
"""
import shutil
import subprocess
import sys
import tempfile
import warnings
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fonemas import fonemas  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analisis"))
from cadencia_ref import silabas_es  # noqa: E402  (16-11: sílabas al lado de fonemas, informativo)

warnings.filterwarnings("ignore")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    meta = float(sys.argv[sys.argv.index("--meta") + 1]) if "--meta" in sys.argv else None
    if meta:
        args = [a for a in args if a != str(sys.argv[sys.argv.index("--meta") + 1])]
    from scripts.comun.gpu_lock import cargar_whisper  # 07-10: turno de Whisper del sistema
    model = cargar_whisper("medium", "cadencia_clip")
    for f in args:
        tmp = Path(tempfile.gettempdir()) / "cadencia_tmp.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-ac", "1", "-ar", "16000", str(tmp)], check=True)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                    "csv=p=0", f], capture_output=True, text=True).stdout)
        r = model.transcribe(str(tmp), language="es", word_timestamps=True, fp16=False)
        pal = [w for s in r["segments"] for w in s.get("words", [])]
        if not pal:
            print(f"{Path(f).name}: sin voz"); continue
        t0, t1 = pal[0]["start"], pal[-1]["end"]
        txt = r["text"].strip()
        fon = fonemas(txt)
        habla = t1 - t0
        print(f"\n{Path(f).name}  · clip {dur:.2f} s · habla {t0:.2f}-{t1:.2f} ({habla:.2f} s) · "
              f"silencio al final {dur - t1:.2f} s")
        print(f"  «{txt}»")
        sil = silabas_es(txt)
        print(f"  {sil} sílabas · {sil / habla:.1f} sil/s (informativo; la unidad es fonemas)")
        print(f"  {fon} fonemas · {fon / habla:.1f} fon/s hablando · {fon / dur:.1f} fon/s sobre el clip")
        if meta:
            print(f"  a {meta} fon/s, llenar {dur:.0f} s (menos 0,5 s de aire) = {meta * (dur - 0.5):.0f} fonemas")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main()
