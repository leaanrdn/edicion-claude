"""Tira de REVISIÓN del coordinador: la 1.ª pasada (ref | nuestro) de una muestra, ~20 cuadros en 4x5.

Leandro 23-10: «usá Claude para analizarlo bien a fondo» → el coordinador mira cada muestra antes de pasarla.
Se repetía a mano (ffprobe + ffmpeg tile) en cada revisión: va acá.

Uso: python revisar_muestra.py DETRAS CIFRA ...   (nombre de la carpeta en fabricado/)
Sale: Temp/claude/revisar_muestra/rev_<NOMBRE>_<hoja>.jpg (una hoja cada 20 cuadros; las imprime).
"""
import json
import subprocess
import sys
from pathlib import Path

SALIDA = Path("C:/Users/user/Downloads/MUESTRAS-RECURSOS")
FAB = Path(__file__).resolve().parent.parent / "fabricado"
SCRATCH = Path("C:/Users/user/AppData/Local/Temp/claude/revisar_muestra")   # fuera de una sesión: no se borra con ella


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
    # 23-10 noche: con fps 3 y pasada > 6,7 s la tira 4x5 se llenaba y CORTABA el final (justo el «fin de oración» de G12)
    # → tantas tiras de 20 como hagan falta (ffmpeg tile emite una imagen por cada 20 cuadros).
    total = round(fps * pasada)
    hojas = -(-total // 20)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    for i in range(hojas):
        n = min(20, total - 20 * i)
        t0 = desde + 20 * i / fps
        out = SCRATCH / f"rev_{nombre}_{i + 1}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.2f}", "-t", f"{n / fps:.2f}", "-i", str(mp4), "-vf",
                        f"fps={fps},scale=540:-1,tile=4x{-(-n // 4)}:padding=4:color=red", "-frames:v", "1", str(out)],
                       check=True)
        print(f"{nombre}: {out} · hoja {i + 1}/{hojas} · {t0 - desde:.1f}-{t0 - desde + n / fps:.1f} s a {fps} fps")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        revisar(n)
