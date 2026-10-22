"""Sonda F (revision de sobreajuste, CPU): una FOTO quieta que sale con un fundido encadenado (xfade) hacia otra foto quieta.
medir_planos() mide la salida (apertura_elemento(.., entrada=False)) pero SOLO pasa a movimiento_plano() la duracion de la APERTURA;
aqui se mide el plano A como lo haria medir_planos y luego pasando la salida medida, para ver si cambia foto -> video.
Uso: .venv-voz/Scripts/python.exe <este archivo> <png_A> <png_B> <dir_salida>   (stills de 720x1280)
Sin rutas dentro.
"""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
import eventos_video as ev  # noqa: E402


def fabricar(a, b, out, dur_fade):
    off = 3.0 - dur_fade / 2          # el fundido queda centrado en t = 3,0 s (donde caeria el corte detectado)
    fg = (f"[0:v]scale=360:640,fps=30,format=yuv420p[a];[1:v]scale=360:640,fps=30,format=yuv420p[b];"
          f"[a][b]xfade=transition=fade:duration={dur_fade}:offset={off}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "6", "-i", str(a), "-loop", "1", "-t", "6", "-i", str(b),
                    "-filter_complex", fg, "-t", "6", "-an", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                    str(out)], check=True)


def main(argv):
    a, b, d = Path(argv[0]), Path(argv[1]), Path(argv[2])
    d.mkdir(parents=True, exist_ok=True)
    for fade in (0.2, 0.6, 1.0, 1.6):
        out = d / f"xf_{int(fade * 10)}.mp4"
        fabricar(a, b, out, fade)
        fps, u8 = ev.decodificar(out)
        sal = ev.apertura_elemento(u8, fps, 3.0, False)
        m1 = ev.movimiento_plano(u8, fps, 0.0, 3.0)                                    # como medir_planos (sin la salida)
        m2 = ev.movimiento_plano(u8, fps, 0.0, 3.0, apertura_s=sal.get("duracion_s"))    # pasando tambien la salida medida
        print(f"fundido {fade} s: salida medida={sal} | SIN usar la salida -> {m1['movimiento']} act={m1.get('act_10fps')} dif={m1.get('dif_principio_fin')} "
              f"| usando la salida -> {m2['movimiento']} act={m2.get('act_10fps')} dif={m2.get('dif_principio_fin')}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
