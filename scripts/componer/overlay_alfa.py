# -*- coding: utf-8 -*-
"""overlay_alfa.py — pega un overlay CON ALFA (video ProRes 4444 .mov/.webm, o PNG RGBA) sobre un video, en (x,y), de t0 a hasta, EN SECO (28-10, H67).
Lo usa el `editor` con los assets de `card_redonda.py` (-card-pop.mov / -card-sombra.png) y `flecha_dorada.py` (.mov 1080×1920).

    python scripts/componer/overlay_alfa.py <overlay> --video IN.mp4 --out-video OUT.mp4 --t0 T0 [--hasta T1] [--x 0] [--y 0]
        [--mantener] [--crf 12] [--forzar]

  --t0      segundo del VIDEO (del timeline de la pieza, no del crudo) donde entra el overlay (el 1.er cuadro del overlay cae en t0).
  --hasta   segundo donde sale SECO (default: cuando se acaba el overlay; con PNG es obligatorio).
  --x --y   esquina sup-izq del overlay en el cuadro (el lienzo 1080×1920 de la flecha va en 0,0; card con sombra: x_card−pad, y_card−pad).
  --mantener el ÚLTIMO cuadro del overlay se queda hasta --hasta (el -card-pop.mov: pop de 0,2 s y la card queda quieta).
Salida: NUNCA pisa IN ni un OUT existente (error salvo --forzar); mismos cuadros que IN, audio copiado, libx264 yuva→yuv420p BT.709.
Es un paso MANUAL sobre el entregable de `fx`; `editar.py --desde fx` rehace el entregable y se lo lleva → volver a correrlo. Para que persista hay
que sumarlo como paso de `post_fx` (`scripts/comun/decisiones/post_fx.json`; entrada propuesta en `Downloads/FOUNDER/FOUNDER-CUERPO-H67-SI/ad1/_BROLL-PLAN.md`).
"""
import argparse
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:   # noqa: BLE001
    pass

NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
VIDEO_EXT = {".mov", ".webm", ".mp4", ".mkv", ".avi", ".m4v"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("overlay")
    ap.add_argument("--video", required=True)
    ap.add_argument("--out-video", required=True)
    ap.add_argument("--t0", type=float, required=True)
    ap.add_argument("--hasta", type=float, default=None)
    ap.add_argument("--x", type=int, default=0)
    ap.add_argument("--y", type=int, default=0)
    ap.add_argument("--mantener", action="store_true")
    ap.add_argument("--crf", type=int, default=12)
    ap.add_argument("--forzar", action="store_true")
    a = ap.parse_args()
    ov, vid, out = Path(a.overlay), Path(a.video), Path(a.out_video)
    for p in (ov, vid):
        if not p.exists():
            sys.exit(f"!! no existe {p}")
    if out.resolve() == vid.resolve():
        sys.exit("!! --out-video no puede ser el mismo archivo que --video")
    if out.exists() and not a.forzar:
        sys.exit(f"!! ya existe {out} (no se pisa; otro nombre o --forzar)")
    es_vid = ov.suffix.lower() in VIDEO_EXT
    if not es_vid and a.hasta is None:
        sys.exit("!! con un PNG hace falta --hasta")
    if a.hasta is not None and a.hasta <= a.t0:
        sys.exit("!! --hasta tiene que ser mayor que --t0")
    en = f":enable='lt(t,{a.hasta:.4f})'" if a.hasta is not None else ""
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(vid)]
    if es_vid:
        dec = ["-c:v", "libvpx-vp9"] if ov.suffix.lower() == ".webm" else []     # el decoder nativo de VP9 descarta el alfa
        cmd += ["-itsoffset", f"{a.t0:.4f}"] + dec + ["-i", str(ov)]
        eof = "repeat" if a.mantener else "pass"
        fc = f"[0:v][1:v]overlay={a.x}:{a.y}:format=auto:eof_action={eof}{en}[v]"
    else:
        cmd += ["-loop", "1", "-framerate", "30", "-t", f"{a.hasta + 0.5:.3f}", "-i", str(ov)]
        fc = f"[0:v][1:v]overlay={a.x}:{a.y}:format=auto:eof_action=pass:enable='between(t,{a.t0:.4f},{a.hasta:.4f})'[v]"
    cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", str(a.crf), "-preset", "fast",
            "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "copy", "-movflags", "+faststart", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=NO_WINDOW)
    if r.returncode:
        sys.exit(f"!! ffmpeg rc {r.returncode}\n{r.stderr[-800:]}")
    print(f"   overlay_alfa: {ov.name} @ ({a.x},{a.y}) {a.t0:.3f}->{a.hasta if a.hasta is not None else 'fin del overlay'}"
          f"{' (último cuadro se queda)' if a.mantener else ''} -> {out}")


if __name__ == "__main__":
    main()
