"""Sonda G (revision de sobreajuste, CPU, R68 solo lectura): CORTE SECO (concat, sin ningun efecto) entre dos tramos de video REAL
con movimiento propio. apertura_elemento() debe decir `seco` en la salida del primero y en la apertura del segundo.
Uso: .venv-voz/Scripts/python.exe <este archivo> <video_R68_a> <ss_a> <video_R68_b> <ss_b> <dir_salida> [dur=3]
Sin rutas dentro.
"""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
import eventos_video as ev  # noqa: E402


def main(argv):
    va, sa, vb, sb, d = argv[:5]
    dur = float(argv[5]) if len(argv) > 5 else 3.0
    d = Path(d)
    d.mkdir(parents=True, exist_ok=True)
    out = d / f"corte_{Path(va).stem}_{Path(vb).stem}_{sa}_{sb}.mp4"
    fg = ("[0:v]scale=360:640,fps=30,setsar=1[a];[1:v]scale=360:640,fps=30,setsar=1[b];[a][b]concat=n=2:v=1:a=0")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sa), "-t", str(dur), "-i", va, "-ss", str(sb), "-t", str(dur), "-i", vb,
                    "-filter_complex", fg, "-an", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)], check=True)
    fps, u8 = ev.decodificar(out)
    print(out.name, "cuadros", len(u8), "corte duro en t =", dur)
    print("  salida del 1er tramo :", ev.apertura_elemento(u8, fps, dur, False))
    print("  apertura del 2o tramo:", ev.apertura_elemento(u8, fps, dur, True))


if __name__ == "__main__":
    main(sys.argv[1:])
