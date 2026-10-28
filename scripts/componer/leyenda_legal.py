# -*- coding: utf-8 -*-
"""leyenda_legal.py — quema la LEYENDA LEGAL (texto del cliente, docx) ANTES de subs (26-10, H49 ad7 letterbox + ad1 columna; unificado).
Letterbox: barra negra de abajo, centrada, sin sombra. Columna: `--x 810 --sombra` (ex `leyenda_legal_x.py`, borrado).

    python scripts/componer/leyenda_legal.py <video_in> <video_out> --desde T0 --hasta T1 [--fs 34] [--y 1725] [--ancho 860]
        [--x 540] [--sombra] [--fuente <ttf>] [--texto "..."]
    --x = centro horizontal del bloque (default 540 = centrada); --sombra = sombra negra sin caja.
    Desde `editar.py`: `_edicion.json[adN].leyenda_legal = {texto?, desde, hasta, x?, y?, fs?, ancho?, sombra?}` la quema sola antes de subs.

Por qué existe: la leyenda (115 car., letra chica 32-36 px) NO cumple `cartel_caracteres` (<=22 car./renglón, letra >= minimo) ni
`interlineado_cartel` (NO declarables), pensados para carteles/eventuales. En el letterbox cae sobre la barra negra (sin nube, contraste
21:1), así que va quemada ANTES de subs como el SUB APILADO (mismo orden: letterbox -> sub_apilado -> leyenda_legal). Parte siempre de
`<video_in>`; reparte el texto en renglones <= --ancho px (PIL) y los centra en x, bloque centrado en --y. Tiempos en SALIDA.
27-10 (Leandro: LETTERBOX = barras BLANCAS; «todo texto sobre una barra blanca va en negro»): `--color auto` (default) = NEGRO #1A1A1A
si no hay `--sombra` y el `_letterbox.json` (junto a <video_in> o en la carpeta de arriba) dice `"barras": "blancas"`; si no, blanco
como antes. `--color blanco|negro` lo fuerza.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

from PIL import ImageFont

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
TXT = ("Suplementa dietas insuficientes. Consulte a su médico y/o farmacéutico. "
       "Los resultados varían de una persona a otra.")


def renglones(texto, font, ancho):
    out, cur = [], ""
    for w in texto.split():
        t = (cur + " " + w).strip()
        if font.getlength(t) <= ancho or not cur:
            cur = t
        else:
            out.append(cur)
            cur = w
    out.append(cur)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video_in")
    ap.add_argument("video_out")
    ap.add_argument("--desde", type=float, required=True)
    ap.add_argument("--hasta", type=float, required=True)
    ap.add_argument("--fs", type=int, default=34)
    ap.add_argument("--y", type=int, default=1725, help="centro vertical del bloque")
    ap.add_argument("--ancho", type=int, default=860)
    ap.add_argument("--x", type=int, default=540, help="centro horizontal del bloque")
    ap.add_argument("--sombra", action="store_true", help="sombra negra (sin caja)")
    ap.add_argument("--fuente", default=str(EDIC / "fonts" / "Montserrat" / "static" / "Montserrat-Medium.ttf"))
    ap.add_argument("--texto", default=TXT)
    ap.add_argument("--color", choices=("auto", "blanco", "negro"), default="auto",
                    help="auto = negro #1A1A1A sobre barra blanca del letterbox (sin --sombra), si no blanco")
    a = ap.parse_args()
    color = a.color
    if color == "auto":
        lb = next((p for p in (Path(a.video_in).parent / "_letterbox.json", Path(a.video_in).parent.parent / "_letterbox.json")
                   if p.exists()), None)
        blancas = bool(lb) and json.loads(lb.read_text(encoding="utf-8")).get("barras") == "blancas"
        color = "negro" if (blancas and not a.sombra) else "blanco"
    fcolor = "0x1A1A1A" if color == "negro" else "white"
    font = ImageFont.truetype(a.fuente, a.fs)
    rs = renglones(a.texto, font, a.ancho)
    lh = int(a.fs * 1.25)
    y0 = a.y - (len(rs) * lh) // 2
    f = a.fuente.replace("\\", "/").replace(":", "\\:")
    filtros = []
    sombra = "shadowcolor=black@0.95:shadowx=2:shadowy=2:borderw=1:bordercolor=black@0.6:" if a.sombra else ""
    tmp = Path(a.video_out).parent
    for i, r in enumerate(rs):
        tf = tmp / f"_leyenda_{i}.txt"
        tf.write_text(r, encoding="utf-8")
        tp = str(tf).replace("\\", "/").replace(":", "\\:")
        filtros.append(f"drawtext=fontfile='{f}':textfile='{tp}':fontsize={a.fs}:fontcolor={fcolor}:"
                       f"{sombra}x={a.x}-text_w/2:y={y0 + i * lh}:enable='between(t,{a.desde},{a.hasta})'")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", a.video_in, "-vf", ",".join(filtros), "-c:v", "libx264", "-crf", "14",
           "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", a.video_out]
    subprocess.run(cmd, check=True)
    for i in range(len(rs)):
        (tmp / f"_leyenda_{i}.txt").unlink(missing_ok=True)
    print(f"OK -> {a.video_out} · {len(rs)} renglón(es) {a.fs}px {fcolor} centro x={a.x} y={a.y} · {a.desde}-{a.hasta}s")


if __name__ == "__main__":
    main()
