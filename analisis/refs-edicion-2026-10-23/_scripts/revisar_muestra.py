"""Tira de REVISIÓN del coordinador: la 1.ª pasada (ref | nuestro) de una muestra, ~20 cuadros en 4x5.

Leandro 23-10: «usá Claude para analizarlo bien a fondo» → el coordinador mira cada muestra antes de pasarla.
Se repetía a mano (ffprobe + ffmpeg tile) en cada revisión: va acá.

Uso: python revisar_muestra.py DETRAS CIFRA ...   (nombre de la carpeta en fabricado/)
Sale: scratchpad/rev_<NOMBRE>.jpg (y lo imprime).
"""
import json
import subprocess
import sys
from pathlib import Path

SALIDA = Path("C:/Users/user/Downloads/MUESTRAS-RECURSOS")
FAB = Path(__file__).resolve().parent.parent / "fabricado"
SCRATCH = Path("C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/"
               "0e53d610-dc9a-49f9-95d9-cc99186653d0/scratchpad")


def revisar(nombre, cuadros=20):
    mp4 = SALIDA / f"MUESTRA-{nombre.replace('_', '-')}.mp4"
    meta = FAB / nombre / "muestra.json"          # muestra_par: pasada1 = dura la ref, pasada2 = dura lo nuestro
    if meta.exists():
        m = json.loads(meta.read_text(encoding="utf-8"))
        desde, pasada = (0.0, m["pasada1"]) if m["pasada1"] >= m["pasada2"] else (m["pasada1"], m["pasada2"])
    else:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                           capture_output=True, text=True)
        desde, pasada = 0.0, float(r.stdout.strip()) / 2
    fps = max(3, min(8, round(cuadros / pasada)))
    out = SCRATCH / f"rev_{nombre}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{desde:.2f}", "-t", f"{pasada:.2f}", "-i", str(mp4), "-vf",
                    f"fps={fps},scale=540:-1,tile=4x5:padding=4:color=red", "-frames:v", "1", str(out)], check=True)
    print(f"{nombre}: {out} · pasada {pasada:.1f} s a {fps} fps")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        revisar(n)
