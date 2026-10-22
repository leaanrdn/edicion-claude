"""Recorta tramos de un VO (silencios) AGUAS ARRIBA de build_av.py y desplaza el transcript.

    python scripts/audio/recortar_tramos_vo.py <carpeta_pieza> <VO.mp3> <salida_stem> a:b [a:b ...]

Escribe `<carpeta_pieza>/<salida_stem>.wav` (48 kHz mono, fades de 12 ms en cada empalme, como
build_av) y `<carpeta_pieza>/edit/transcripts/<salida_stem>.json` = el transcript de `<VO>` con
los tiempos corridos (las palabras dentro de un tramo se descartan). Úsese cuando build_av no
llega a la banda de una pausa larga (R68-ad2, 01-10): el hueco queda en el objetivo y build_av
lo ve «ok natural» y no lo toca. Los tramos `a:b` son segundos del VO crudo.
"""
import json, subprocess, sys
from pathlib import Path

pieza = Path(sys.argv[1]); src = pieza / sys.argv[2]; stem = sys.argv[3]
cuts = sorted(tuple(map(float, a.split(":"))) for a in sys.argv[4:])
keep, prev = [], 0.0
for a, b in cuts:
    keep.append((prev, a)); prev = b
keep.append((prev, 1e6))
parts = []
for j, (s, e) in enumerate(keep):
    if e > 1e5:
        parts.append(f"[0:a]atrim=start={s:.4f},asetpts=N/SR/TB,afade=t=in:st=0:d=0.012[a{j}]")
    else:
        L = e - s
        parts.append(f"[0:a]atrim={s:.4f}:{e:.4f},asetpts=N/SR/TB,afade=t=in:st=0:d=0.012,"
                     f"afade=t=out:st={max(0, L-0.012):.4f}:d=0.012[a{j}]")
fc = ";".join(parts) + ";" + "".join(f"[a{j}]" for j in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[out]"
r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-filter_complex", fc, "-map", "[out]",
                    "-ac", "1", "-ar", "48000", str(pieza / f"{stem}.wav")], capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr[-800:])

def corr(t):
    o = t
    for a, b in cuts:
        if b <= t: o -= (b - a)
        elif a < t < b: o -= (t - a)
    return round(o, 3)

tj = json.load(open(pieza / "edit" / "transcripts" / (Path(src).stem + ".json"), encoding="utf-8"))
words = []
for w in tj["words"]:
    if any(a <= w["start"] and w["end"] <= b for a, b in cuts):
        continue
    words.append({**w, "start": corr(w["start"]), "end": corr(w["end"])})
json.dump({**tj, "words": words}, open(pieza / "edit" / "transcripts" / f"{stem}.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"-> {stem}.wav + transcript ({len(words)} palabras, -{sum(b-a for a,b in cuts):.3f} s)")
