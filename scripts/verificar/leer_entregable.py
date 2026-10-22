# -*- coding: utf-8 -*-
"""LECTURA DE COHERENCIA (reglas/FOUNDER-GRABACION-REAL.md §6): transcribe el ENTREGABLE con Whisper medium y
deja el texto por segmentos (con tiempos) para que el MODELO lo lea frase por frase contra el guión. No juzga nada.

    python scripts/verificar/leer_entregable.py <final1.mp4> [final2.mp4 ...] --out <proyecto>/_logs/lectura

Salida: `<out>/<nombre>.txt` (una línea por segmento: «12.34-15.67  texto»; sin --out, sólo consola). Nunca a
`FINAL CLAUDE/` (es la carpeta de entregables). Creado 30-09 (corrección FV4 de R2): antes cada sesión transcribía a mano.
07-10: toma el TURNO de Whisper del sistema (`gpu_lock.cargar_whisper`): si otro Whisper está cargado, ESPERA (antes
cargaba otro y caía con rc=3221225477 — IMPREVISTOS).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.comun.gpu_lock import cargar_whisper  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
args = sys.argv[1:]
out = None
if "--out" in args:
    i = args.index("--out")
    out = Path(args[i + 1])
    out.mkdir(parents=True, exist_ok=True)
    args = args[:i] + args[i + 2:]
m = cargar_whisper("medium", "leer_entregable")
for f in map(Path, args):
    r = m.transcribe(str(f), language="es")
    lineas = [f"{s['start']:6.2f}-{s['end']:6.2f}  {s['text'].strip()}" for s in r["segments"]]
    if out:
        (out / (f.stem + ".txt")).write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"===== {f.name}\n" + "\n".join(lineas))
