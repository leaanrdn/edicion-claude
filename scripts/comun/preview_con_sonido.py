"""Copia de VISTA PREVIA con sonido para los links .mp4 del chat (VS Code).

Leandro 19-10: «las preview que me das de los .mp4 no tienen sonido, soluciona
para ahora y futuro».

Por qué: los entregables llevan audio AAC (lo que pide Meta/Drive) y la vista
previa de VS Code (Electron) NO decodifica AAC → el video se ve mudo. MP3
dentro del mp4 sí suena (y también en el reproductor de Windows).

Qué hace: por cada .mp4 (o carpeta con .mp4) escribe
`Downloads/_PREVIEW/<mismo nombre>.mp4` con el video COPIADO (sin re-render)
y el audio en MP3 192k. El original NO se toca. Si la copia ya está al día
(más nueva que el original) no se rehace. Imprime una línea por archivo con
la ruta relativa al workspace (EdicionClaude) para pegar como link.

Uso:
    python scripts/comun/preview_con_sonido.py <mp4|carpeta> [<mp4|carpeta> ...]
"""
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sistema.sin_ventana import kwargs_sin_ventana  # noqa: E402

DOWNLOADS = Path(__file__).resolve().parents[3]
WORKSPACE = DOWNLOADS / "EdicionClaude"
DESTINO = DOWNLOADS / "_PREVIEW"


def _mp4s(rutas):
    for r in rutas:
        p = Path(r)
        if p.is_dir():
            yield from sorted(p.glob("*.mp4"))
        elif p.suffix.lower() == ".mp4" and p.exists():
            yield p
        else:
            print(f"!! no existe o no es .mp4: {r}")


def _nombre(src: Path) -> str:
    # COMPLETOS/v3 y COMPLETOS/v4 traen el MISMO nombre de archivo → la carpeta de versión va al nombre
    if re.fullmatch(r"v\d+|COMPLETOS(-v\d+)?", src.parent.name, re.I):
        return f"{src.stem}-{src.parent.name}{src.suffix}"
    return src.name


def preview(src: Path) -> Path:
    out = DESTINO / _nombre(src)
    if out.exists() and out.stat().st_mtime >= src.stat().st_mtime:
        return out
    DESTINO.mkdir(exist_ok=True)
    tmp = out.with_suffix(".tmp.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(src), "-map", "0:v:0", "-map", "0:a:0?",
           "-c:v", "copy", "-c:a", "libmp3lame", "-b:a", "192k", "-movflags", "+faststart", str(tmp)]
    r = subprocess.run(cmd, capture_output=True, text=True, **kwargs_sin_ventana())
    if r.returncode != 0:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(r.stderr.strip()[-400:])
    os.replace(tmp, out)
    return out


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    for src in _mp4s(sys.argv[1:]):
        try:
            out = preview(src)
        except RuntimeError as e:
            print(f"!! {src.name}: {e}")
            continue
        rel = os.path.relpath(out, WORKSPACE).replace(os.sep, "/").replace(" ", "%20")
        print(f"[{src.name}]({rel})")


if __name__ == "__main__":
    main()
