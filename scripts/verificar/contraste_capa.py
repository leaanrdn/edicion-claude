# -*- coding: utf-8 -*-
"""contraste_capa.py — contraste WCAG del TEXTO quemado, con la misma medida de `qa_contraste_render.medir`
(núcleo del glifo contra el anillo de 6 px ya con la sombra), para piezas que NO tienen `av_nosubs.mp4`/job de subs
(slideshow sin voz, carteles sueltos): compara dos capas consecutivas en los instantes pedidos.

    python scripts/verificar/contraste_capa.py <con_texto.mp4> <sin_texto.mp4> --tiempos 1.2,5.0,9.4 [--minimo 4.5]
    python scripts/verificar/contraste_capa.py R68/ad7/edit/final.mp4 R68/ad7/edit/sin_texto.mp4 \
        --timeline R68/ad7/edit/slideshow_timeline.json        (3 instantes por texto: 15 %, 50 %, 85 %)

Sale 1 si algún instante queda bajo el mínimo (4,5 = texto sin defensa propia; el blanco con contorno también va
contra 4,5 porque es lo que pide `qa_contraste_render` para todo estilo que no sea montserrat/karaoke de caja).
Nació el 04-10 (R68-ad7): `qa_contraste_render.py` exige `av_nosubs.mp4` + `master.ass` y una pieza sin voz no
los tiene. Los cuadros se sacan con -ss DESPUÉS de -i (exacto en los dos archivos: con -ss antes, un concat
`-c copy` y su re-codificado caen en cuadros distintos y la «capa» sale del tamaño del cuadro).
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from qa_contraste_render import medir  # noqa: E402


def cuadro(video, t, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-ss", f"{t:.3f}", "-frames:v", "1", str(out)],
                   check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("con")
    ap.add_argument("sin")
    ap.add_argument("--tiempos", default="")
    ap.add_argument("--timeline", help="slideshow_timeline.json: 3 instantes por texto")
    ap.add_argument("--minimo", type=float, default=4.5)
    a = ap.parse_args()
    puntos = []
    if a.timeline:
        for t in json.loads(Path(a.timeline).read_text(encoding="utf-8"))["textos"]:
            for f in (0.15, 0.5, 0.85):
                puntos.append((t["desde"] + f * (t["hasta"] - t["desde"]), t["texto"][:28]))
    puntos += [(float(x), "") for x in a.tiempos.split(",") if x.strip()]
    malos, peor = 0, None
    with tempfile.TemporaryDirectory() as td:
        for t, txt in puntos:
            c, s = Path(td) / "c.png", Path(td) / "s.png"
            cuadro(a.con, t, c)
            cuadro(a.sin, t, s)
            r = medir(s, c)
            if r is None:
                print(f"   {t:6.2f}s  sin texto medible  {txt}")
                continue
            k, ln, la = r
            peor = k if peor is None else min(peor, k)
            marca = "!!" if k < a.minimo else "  "
            malos += k < a.minimo
            print(f"{marca} {t:6.2f}s  {k:5.1f}:1  (núcleo {ln:.0f} · anillo {la:.0f})  {txt}")
    print(f"peor {peor:.1f}:1 · mínimo {a.minimo}" if peor else "nada medible")
    print("ROJO" if malos else "verde")
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
