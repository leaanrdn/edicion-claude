# -*- coding: utf-8 -*-
"""byn_tramo.py — BLANCO Y NEGRO por tramo (23-10, de fabricado/BYN): la toma pasa a B/N y el color vuelve SECO.

    python scripts/componer/byn_tramo.py <edit/> --tramo T0 T1 [--tramo T0 T1 ...] [--contraste 1.06]

Saturación 0 EXACTA al cuadro (cuadros [round(T0·fps), round(T1·fps)) ), sin rampas, contraste ×1,06. Sobre `edit/av_nosubs.mp4`, ANTES de
`zoom_tramos --aplicar`, subs y cartel; copia previa `edit/av_nosubs_prebyn.mp4` (re-correr no apila; un rebuild pisa av_nosubs -> re-correr).
Audio copiado. NO asume una sola manera de usarlo (pide sólo el tramo exacto): (a) CITA de lo malo («te dijeron que no tiene arreglo») en B/N
y el color vuelve en la refutación · (b) ACLARACIÓN rápida («pero antes tenés que saber algo»), con o sin texto eventual. No abusar: de vez en
cuando, nunca dos veces de la misma manera en la tanda. Sin luz, sin cambio de escala (el a-roll nunca baja de 1,0).
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def fps_de(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0",
                        str(v)], capture_output=True, text=True).stdout.strip().rstrip(",")
    a, b = r.split("/")
    return float(a) / float(b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit")
    ap.add_argument("--tramo", nargs=2, type=float, action="append", required=True, metavar=("T0", "T1"))
    ap.add_argument("--contraste", type=float, default=1.06)
    a = ap.parse_args()
    edit = Path(a.edit).resolve()
    av, pre = edit / "av_nosubs.mp4", edit / "av_nosubs_prebyn.mp4"
    if (edit / "av_nosubs_sin_zoom.mp4").exists() and not pre.exists():
        sys.exit("ERROR: av_nosubs.mp4 ya tiene el ZOOM aplicado (av_nosubs_sin_zoom.mp4). Restauralo (sin_zoom -> av_nosubs), borrá sin_zoom, corré esto y después zoom_tramos --aplicar.")
    if not pre.exists():
        shutil.copy2(av, pre)
        print("copia previa:", pre)
    fps = fps_de(pre)
    en = "+".join(f"between(n,{round(t0 * fps)},{round(t1 * fps) - 1})" for t0, t1 in a.tramo)
    for t0, t1 in a.tramo:
        print(f"B/N cuadros {round(t0 * fps)}-{round(t1 * fps) - 1} ({t0:.2f}-{t1:.2f} s)")
    tmp = av.with_suffix(".tmp_byn.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(pre), "-vf", f"eq=contrast={a.contraste}:saturation=0:enable='{en}'",
                    "-map", "0:v", "-map", "0:a", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-c:a", "copy", str(tmp)], check=True)
    shutil.move(str(tmp), str(av))
    print("OK ->", av)


if __name__ == "__main__":
    main()
