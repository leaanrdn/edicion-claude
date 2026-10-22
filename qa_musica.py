# -*- coding: utf-8 -*-
"""Detecta música con VOZ o MARCA DE AGUA en el catálogo — no sirve de bed.

    python qa_musica.py                       # informa sobre el catálogo MUSIC/
    python qa_musica.py "<carpeta>"           # sobre una carpeta candidata, ANTES de sumarla
    python qa_musica.py --descartar           # además mueve los sucios a <carpeta>/_DESCARTADOS/

Un bed lleva la voz del anuncio encima: si el track **habla o canta**, compite con el VO,
y si trae la marca de agua de la biblioteca ("audiojungle", "envato"…) es directamente
inusable. Los dos casos se ven recién al escuchar, así que se miden.

Cómo: muestrea **inicio, medio y final** de cada track (la marca de agua casi siempre va en
una punta) y los pasa por Whisper. Lo que decide NO es que el modelo escriba texto —sobre
música instrumental alucina— sino `no_speech_prob`: si en algún tramo baja del umbral Y el
texto tiene palabras de verdad, hay voz.
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MUSIC = Path(__file__).resolve().parent / "MUSIC"
# Los slogans cuentan tanto como el nombre: Artlist no dice «Artlist», dice
# «Music Licensing Reimagined» — así apareció en Kobi Lilian y en Out of Flux.
MARCAS = (r"(audiojungle|envato|premiumbeat|epidemic|artlist|motion\s?array|storyblocks|"
          r"pond5|soundstripe|melodyloops|bensound|uppbeat|"
          r"music licensing|licensing reimagined|música de reimagino|royalty[- ]free)")
UMBRAL = 0.50      # no_speech_prob por debajo de esto = el modelo está seguro de que hay voz
MIN_PAL = 3        # y el tramo tiene que traer al menos esta cantidad de palabras reales
MIN_LOGPROB = -0.9  # por encima de esto el modelo "entendió" de verdad; más abajo, inventa

# Whisper ALUCINA sobre música instrumental: escupe créditos de subtitulado, despedidas de
# YouTube y frases sin sentido con caracteres de otros alfabetos, todo con no_speech_prob bajo.
# Sin estos filtros daban "sucios" dos tracks que no tienen una sola voz:
#   · `Action Man Hard.WAV`      → «Subtítulos por la comunidad de Amara.org»  (no_speech 0.36)
#   · `Background Inspiration…`  → texto incoherente con caracteres coreanos   (no_speech 0.19)
# El segundo es el bed más usado del estudio: un falso positivo ahí habría tirado media
# biblioteca. Por eso la regla no es "Whisper escribió algo" sino "escribió algo COHERENTE".
RUIDO = (r"(amara\.org|subtítulos?\s|subtitulado|subscribe|suscr[ií]b|gracias por ver|"
         r"hasta la próxima|no olvides|dale like|www\.|\.com|copyright|"
         r"editor de subtítulos|a\.?r\.?v\.?i)")
NO_LATINO = r"[^\x00-\x7F -ɏ -⁯]"   # coreano, japonés, cirílico, árabe…


def muestras(src, dur):
    """El track ENTERO, sin muestrear.

    Muestrear no sirve: la marca de agua de Artlist cae a los **30 s y a los 80 s**, y el
    muestreo inicio/medio/final dejaba huecos justo ahí. Con él, `Guy Manor - Longing` (marca a
    los 80 s, track de 118 s) y `Peter Cavallo - Motionless` daban **ok** — y los dos estaban
    sucios. Un escaneo completo tarda más, pero esto se corre una vez por track nuevo.
    """
    w = Path(tempfile.gettempdir()) / "_qamus.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                    "-ac", "1", "-ar", "16000", str(w)], capture_output=True)
    if w.exists():
        yield 0.0, w


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def main(descartar, carpeta=None):
    import whisper
    raiz = Path(carpeta).expanduser() if carpeta else MUSIC
    if not raiz.is_dir():
        print("no existe la carpeta:", raiz); return 2
    files = sorted(p for p in raiz.iterdir()
                   if p.is_file() and p.suffix.lower() in (".wav", ".mp3", ".m4a", ".flac"))
    if not files:
        print("no hay audio en", raiz); return 0
    print(f"revisando {len(files)} archivo(s) en {raiz}")

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from scripts.comun.gpu_lock import cargar_whisper  # 07-10: turno de Whisper del sistema
    m = cargar_whisper("small", "qa_musica")
    sucios = []
    for p in files:
        peor, dicho = 1.0, []
        for t, w in muestras(p, dur(p)):
            r = m.transcribe(str(w), language="es", verbose=False, condition_on_previous_text=False)
            for s in r["segments"]:
                txt = s["text"].strip()
                pal = re.findall(r"[a-záéíóúñü]{2,}", txt.lower())
                if (s.get("no_speech_prob", 1.0) < UMBRAL and len(pal) >= MIN_PAL
                        and s.get("avg_logprob", -9) > MIN_LOGPROB
                        and not re.search(RUIDO, txt, re.I)
                        and not re.search(NO_LATINO, txt)):
                    peor = min(peor, s["no_speech_prob"])
                    dicho.append(f"[{t + s['start']:.0f}s] {txt}")
            w.unlink(missing_ok=True)
        marca = re.search(MARCAS, " ".join(dicho), re.I)
        if dicho:
            sucios.append((p, peor, marca.group(0) if marca else None, dicho[:3]))
            print(f"\n!! {p.name}   no_speech={peor:.2f}"
                  + (f"   ⚠ MARCA DE AGUA: «{marca.group(0)}»" if marca else "   (voz)"))
            for d in dicho[:3]:
                print("     ", d[:100])
        else:
            print(f"   ok  {p.name}")

    print(f"\n{len(sucios)} de {len(files)} con voz o marca de agua")
    if sucios and descartar:
        dst = raiz / "_DESCARTADOS"
        dst.mkdir(exist_ok=True)
        for p, _, _, _ in sucios:
            shutil.move(str(p), str(dst / p.name))
        print(f"movidos a {dst} — {len(sucios)} archivo(s)")
    return 1 if sucios else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main("--descartar" in sys.argv, args[0] if args else None))
