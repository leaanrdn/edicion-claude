# -*- coding: utf-8 -*-
"""La ESTRUCTURA de un winner base, en una tabla lista para calcar.

    python estructura_winner.py "<video.mp4>" [más videos...]
    python estructura_winner.py --dir "C:\\Users\\user\\Downloads\\VIDEOS REFERENCIA"

Lee lo que dejó `analizar-anuncio/scripts/extract.py` (`analisis/<stem>/`) y emite, por pieza:

  · la ficha  — duración · cortes · cortes/min · plano medio · palabras · palabras/min
  · las FRASES — el guión partido por puntuación, con `t`, duración, fonemas y palabras, más
    dos marcas que son las que dejan ver la estructura sin mirar el video:
      **✂** — cae un corte de plano dentro de esa frase (sale de `scene_cuts` de meta.json)
      **?** — la frase es una PREGUNTA: en los winners de cabina eso es el turno de la voz en
              off, así que la columna sola ya dibuja el ida y vuelta del dualcast.

⚠ **Las pausas NO salen del transcript.** Whisper comprime los silencios —en v11 el hueco más
grande entre dos palabras es de 0,36 s sobre un video de 63 s con cinco turnos— así que agrupar
«por pausa» devuelve un solo bloque. Y `silencedetect` tampoco sirve acá: estas piezas llevan
cama musical (gap a −23 dB), o sea que nunca hay silencio digital. **El bloque se decide leyendo
la tabla**: turno de voz, cambio de función, o corte de plano. La máquina marca; el bloque lo
pone uno.

El conteo de fonemas usa `fonemas.py` del estudio, así que la guía 105-112 se lee directo contra
el winner: si el winner base tiene bloques de 140, el calco lleva bloques de 140
([[lalanne-no-fija-la-forma]]).
"""
import json, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))

try:
    from fonemas import fonemas as contar
except Exception:                        # pragma: no cover
    contar = None

FIN = re.compile(r"[.!?…]+$")


def _fon(t):
    if contar is not None:
        try:
            return contar(t)
        except Exception:
            pass
    return len(re.sub(r"[^a-záéíóúñü]", "", t.lower()))


def frases(words):
    """Parte por puntuación de Whisper. Devuelve [(t0, t1, texto)]."""
    out, cur = [], []
    for w in words:
        txt = (w.get("text") or w.get("word") or "").strip()
        if not txt:
            continue
        cur.append({**w, "txt": txt})
        if FIN.search(txt):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return [(b[0]["start"], b[-1]["end"], " ".join(x["txt"] for x in b).strip()) for b in out]


def datos(d):
    m = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    t = json.loads((d / "transcript.json").read_text(encoding="utf-8"))
    return m, (t.get("words") or [])


def una(video):
    v = Path(video)
    d = v.parent / "analisis" / v.stem
    if not (d / "meta.json").exists():
        print(f"## {v.stem} — SIN ANÁLISIS (corré extract.py)\n"); return
    m, ws = datos(d)
    sc = m.get("scene_cuts") or {}
    cortes = sc.get("times") or []
    dur = m.get("duration_s") or 0
    fs = frases(ws)
    pal = sum(len(f[2].split()) for f in fs)
    preg = sum(1 for f in fs if f[2].rstrip().endswith("?"))

    print(f"## {v.stem}")
    print(f"**{dur:.1f} s · {len(cortes)} cortes · {len(cortes)/dur*60 if dur else 0:.1f} cortes/min "
          f"· plano medio {sc.get('avg_shot_s', 0):.1f} s · {pal} palabras "
          f"· {pal/dur*60 if dur else 0:.0f} pal/min · {len(fs)} frases · {preg} preguntas**\n")
    print("| # | t | dur | fon | pal | ✂ | texto |")
    print("|---|---|---|---|---|---|---|")
    for i, (a, b, t) in enumerate(fs, 1):
        cut = "✂" if any(a <= c <= b for c in cortes) else ""
        q = " **?**" if t.rstrip().endswith("?") else ""
        print(f"| {i} | {a:.1f} | {b-a:.1f}s | {_fon(t)} | {len(t.split())} | {cut} |{q} {t} |")
    fuera = [c for c in cortes if not any(a <= c <= b for a, b, _ in fs)]
    if fuera:
        print(f"\n_cortes fuera de habla (b-roll mudo / respiración): "
              f"{', '.join(f'{c:.1f}' for c in fuera)}_")
    print()


def main(argv):
    if "--dir" in argv:
        base = Path(argv[argv.index("--dir") + 1])
        vids = sorted(base.glob("*.mp4"), key=lambda p: (len(p.stem), p.stem))
    else:
        vids = [Path(x) for x in argv if not x.startswith("--")]
    if not vids:
        print(__doc__); return 2
    for v in vids:
        una(v)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
