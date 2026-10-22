"""Sonda H (revision de sobreajuste, CPU): pantalla dividida horizontal SIN a-roll (dos b-roll 3D reales de R68 apilados) con la costura en
varias alturas. Pasa cada clip por la misma decision de banco_b_quien_comp (mejor_seam + seam_ok).
Uso: .venv-voz/Scripts/python.exe <este archivo> <video_R68> <ss_arriba> <ss_abajo> <dir_salida>
Sin rutas dentro.
"""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
sys.path.insert(0, str(RAIZ / "scripts" / "verificar"))
import banco_b_quien_comp as Q  # noqa: E402
from banco_b_agregar import FPS_G  # noqa: E402
from caja_sobre_aroll import decodificar  # noqa: E402


def main(argv):
    v, sa, sb, d = argv[0], argv[1], argv[2], Path(argv[3])
    vb = argv[4] if len(argv) > 4 else v       # otro video para la mitad de abajo (contraste distinto)
    d.mkdir(parents=True, exist_ok=True)
    for c in (0.30, 0.35, 0.42, 0.50, 0.58, 0.65, 0.70):
        h1 = int(round(640 * c / 2)) * 2
        h2 = 640 - h1
        out = d / f"split_h_{int(c * 100)}.mp4"
        fg = (f"[0:v]scale=360:{h1}:force_original_aspect_ratio=increase,crop=360:{h1},setsar=1[a];"
              f"[1:v]scale=360:{h2}:force_original_aspect_ratio=increase,crop=360:{h2},setsar=1[b];[a][b]vstack")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", sa, "-t", "3", "-i", v, "-ss", sb, "-t", "3", "-i", vb, "-filter_complex", fg,
                        "-an", "-r", "30", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)], check=True)
        gris = decodificar(out, FPS_G, 3.0)
        q = {"t0": 0.0, "t1": 3.0}
        s = Q.mejor_seam(gris, q)
        print(f"costura real {h1 / 640:.3f} -> medida={s[0]} cobertura={s[1]:.2f} margen={s[2]:.2f} eje={s[3]} | seam_ok={Q.seam_ok(s)} "
              f"(gate: cob>={Q.SEAM_COB} marg>={Q.SEAM_MARG} fraccion en {Q.SEAM_FRAC})", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
