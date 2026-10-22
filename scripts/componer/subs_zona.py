"""subs_zona.py — mueve la posición del subtítulo en una VENTANA de tiempo y re-quema.

Para las piezas donde una parte va en split (sub sobre la costura) y otra a pantalla completa
(sub debajo del mentón): el CTA del FOUNDER, el hook sin split. `subs.py` sólo sabe separar
hook/cuerpo/CTA por TAKES; con una toma continua (FOUNDER Alejo, 2026-09-24) no hay takes que
separar. Receta de la memoria `split-cuerpo-merge-encuadre-subs` §3 («editando el master.ass»).

    python scripts/componer/subs_zona.py <carpeta edit/> <desde_s> <hasta_s> <y>

Cambia `\\pos(540,Y)` de las líneas del `master.ass` que EMPIEZAN en [desde, hasta) y re-quema
`av_nosubs.mp4` → `final.mp4` con el mismo filtro que `subs.py` (subtitles + fontsdir).
Correrlo SIEMPRE después de `subs.py` (que regenera el master.ass).

⛔ **CHUNK-AWARE, no por línea** (2026-09-25, ver la nota completa en `aplicar_zonas_pip.py`): un
bloque de texto son VARIAS líneas .ass (silueta layer-0 con el start del CHUNK + karaoke layer-1
con el start de CADA PALABRA, más tardío). Mover por el start de cada línea suelta puede partir un
chunk en dos ventanas si el borde [t0,t1) cae ENTRE el start del chunk y el de una de sus palabras
— la silueta queda en la posición vieja (la «mancha» que reportó Leandro) y el karaoke en la
nueva. Se agrupa por chunk (el start más temprano entre las líneas layer-0 que solapan) y TODAS
las líneas de ese chunk se mueven juntas.
"""
import re, subprocess, sys
from pathlib import Path

EDIT = Path(sys.argv[1]).resolve(); t0, t1, y = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
ass = EDIT / "master.ass"; L = ass.read_text(encoding="utf-8").splitlines()
seg = lambda s: (lambda h, m, x: int(h) * 3600 + int(m) * 60 + float(x))(*s.split(":"))


def parse(l):
    parts = l.split(",", 9)
    return int(parts[0].split(":")[1].strip()), seg(parts[1]), seg(parts[2])


idxs = [i for i, l in enumerate(L) if l.startswith("Dialogue:")]
l0 = [(i,) + parse(L[i]) for i in idxs if parse(L[i])[0] == 0]
chunk_start = {}
for i in idxs:
    layer, st, en = parse(L[i])
    best = st
    for (j, jl, jst, jen) in l0:
        if jst < en and jen > st:
            best = min(best, jst)
    chunk_start[i] = best

n = 0
for i in idxs:
    st = chunk_start[i]
    if t0 <= st < t1:
        L[i] = re.sub(r"\\pos\((\d+),\d+\)", lambda m: f"\\pos({m.group(1)},{y})", L[i]); n += 1
ass.write_text("\n".join(L), encoding="utf-8")
assp = ass.as_posix().replace(":", "\\:"); fd = (EDIT / "fonts").as_posix().replace(":", "\\:")
r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(EDIT / "av_nosubs.mp4"), "-vf",
                    f"subtitles='{assp}':fontsdir='{fd}'", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                    "-c:a", "copy", str(EDIT / "final.mp4")], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr[-2000:])
print(f"OK: {n} líneas movidas a y={y} en [{t0}, {t1}) → final.mp4 re-quemado")
