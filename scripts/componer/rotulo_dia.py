# -*- coding: utf-8 -*-
"""rotulo_dia.py — el RÓTULO GRANDE BLANCO «DÍA N», sin caja (R66-c2, 2026-09-27).

`texto_pantalla.py` es el cartel de la casa pero SIEMPRE dibuja una caja rellena (blanca,
invertida, tintada, amarilla, roja); un diario en 1ª persona pide lo que trae la referencia n2:
texto BLANCO desnudo, con un contorno negro fino para que se lea contra cualquier fondo (gimnasio,
camioneta), no una tarjeta. Nace acá en vez de forzarlo dentro de `render()` porque el trazo
(stroke) cambia el bbox de una manera que ese wrap por palabra no contempla — meterlo ahí arriesgaba
romper el cálculo de ancho de TODOS los carteles existentes por un caso de uso nuevo.

    python rotulo_dia.py "DÍA 0" --fs 130 --y 850 --video final.mp4 --desde 0 --hasta 2.0 \\
        --out-video con_dia0.mp4

Una sola línea (no hay wrap: el texto es corto por diseño — «DÍA N»). Centrado en X. El `--y` se
mide a mano por escenario con `banda_cabeza()` de `texto_pantalla.py` (cada rótulo vive sólo
durante SU día, así que puede pararse donde el hueco de ESE plano lo permite, a diferencia de la
banda fija que tiene que convivir con los tres).
"""
import argparse, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
FONTS = Path(__file__).resolve().parent.parent.parent / "fonts"
W = 1080
BLANCO = (255, 255, 255, 255)   # 22-10: `--color #RRGGBB` o `_edicion.json[pieza].rotulos[i].color` lo cambia (p. ej. el «3» rojo de H46 ad3)
NEGRO = (0, 0, 0, 255)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "comun"))
from texto_estandar import ANCHO_MAX as ANCHO_STD, INTERLINEA, fs_para   # noqa: E402  07-10 estándar fijo


def _fuente(fs):
    return ImageFont.truetype(str(FONTS / "Poppins" / "Poppins-Bold.ttf"), fs)


def render(texto, fs=None, stroke=None, out=None):
    """⛔ 07-10 ESTÁNDAR FIJO: fs None = el que da 49 px de ascendente; texto ≤ 784 px (más renglones si no entra,
    nunca letra más chica); interlínea 85 px (piso)."""
    fs = fs or fs_para(FONTS / "Poppins" / "Poppins-Bold.ttf", W)
    stroke = round(fs * 0.09) if stroke is None else stroke
    f = _fuente(fs)
    lineas = []
    for parr in texto.split("\n"):
        act = ""
        for w in parr.split():
            cand = (act + " " + w).strip()
            if f.getlength(cand) + 2 * stroke <= ANCHO_STD or not act:
                act = cand
            else:
                lineas.append(act)
                act = w
        lineas.append(act)
    bbs = [f.getbbox(l) for l in lineas]
    th = max(b[3] - b[1] for b in bbs)
    paso = max(INTERLINEA, th + round(fs * 0.22))
    tw = max(b[2] - b[0] for b in bbs)
    pad = stroke + 6
    im = Image.new("RGBA", (tw + 2 * pad, th + paso * (len(lineas) - 1) + 2 * pad), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for i, (l, bb) in enumerate(zip(lineas, bbs)):
        dr.text(((im.size[0] - (bb[2] - bb[0])) // 2 - bb[0], pad - bb[1] + i * paso), l, font=f, fill=BLANCO,
                stroke_width=stroke, stroke_fill=NEGRO)
    if out:
        im.save(out)
    return im


def sobre_video(png, video, out_video, y, desde=None, hasta=None, entrada=None, ms=250):
    en = f":enable='between(t,{desde},{hasta})'" if desde is not None else ""
    x = "(W-w)/2"
    pre, fc = [], f"[0:v][1:v]overlay={x}:{y}{en}[v]"
    if entrada == "sube":      # 20-10: igual que texto_pantalla --entrada sube (fundido de alfa + 56 px desde abajo, ease-out)
        d0 = float(desde or 0); dd = max(0.03, min(1.5, ms / 1000.0))
        yy = f"'{y}+56*pow(1-min(1,max(0,(t-{d0})/{dd})),2)'"
        pre = ["-loop", "1", "-framerate", "30"]
        fc = f"[1:v]format=rgba,fade=t=in:st={d0}:d={dd}:alpha=1[c];[0:v][c]overlay={x}:{yy}{en}:shortest=1[v]"
    r = subprocess.run(["ffmpeg", "-y", "-i", video, *pre, "-i", str(png),
                        "-filter_complex", fc,
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                        "-preset", "medium", "-c:a", "copy", out_video],
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-800:]); sys.exit(1)
    print(f"OK -> {out_video}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("texto")
    # ⛔ 07-10 ESTÁNDAR FIJO de texto en pantalla (scripts/comun/texto_estandar.py): default = ascendente 49 px a 1080.
    # `--fs N` lo pisa sólo si Leandro lo pide (antes 130).
    ap.add_argument("--fs", type=int, default=None)
    ap.add_argument("--stroke", type=int, default=None, help="contorno px (default 9 %% del fs)")
    ap.add_argument("--out", default="rotulo.png")
    ap.add_argument("--video"); ap.add_argument("--out-video")
    ap.add_argument("--y", type=int, required=True)
    ap.add_argument("--desde", type=float); ap.add_argument("--hasta", type=float)
    ap.add_argument("--entrada", choices=("corte", "sube"), default=None)
    ap.add_argument("--entrada-ms", type=int, default=250)
    ap.add_argument("--fuente", default=None, help="TTF (default Poppins-Bold; Poppins no trae la flecha →)")
    ap.add_argument("--color", default=None, help="relleno #RRGGBB (default blanco)")
    a = ap.parse_args()
    # 20-10: `editar.py` llama a rotulo_dia sin esos flags → se leen de `_edicion.json[pieza].rotulos[i]` (entrada/entrada_ms/fuente)
    # buscando el rótulo por texto+desde. Sin esas claves, todo idéntico.
    try:
        import json
        if a.video:
            ed = Path(a.video).resolve().parent.parent
            cfg = json.loads((ed.parent / "_edicion.json").read_text(encoding="utf-8")).get(ed.name, {})
            for r_ in cfg.get("rotulos") or []:
                if r_.get("texto") == a.texto and abs(float(r_.get("desde", 0)) - float(a.desde or 0)) < 0.01:
                    a.entrada = a.entrada or r_.get("entrada")
                    a.entrada_ms = r_.get("entrada_ms", a.entrada_ms)
                    a.fuente = a.fuente or r_.get("fuente")
                    a.color = a.color or r_.get("color")
    except Exception as e:
        print(f"   (rotulo_dia: sin config de _edicion.json: {e})")
    if a.fuente:
        _fp = Path(a.fuente) if Path(a.fuente).is_absolute() else FONTS.parent / a.fuente
        _fuente = lambda fs, _fp=_fp: ImageFont.truetype(str(_fp), fs)   # noqa: E731
    if a.color:
        _c = a.color.lstrip("#")
        BLANCO = tuple(int(_c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
    im = render(a.texto, a.fs, a.stroke, out=a.out)
    print(f"rotulo {im.size[0]}x{im.size[1]} (fs {a.fs or 'estándar'}) en y={a.y} -> {a.out}")
    if a.video:
        sobre_video(a.out, a.video, a.out_video or "con_rotulo.mp4", a.y, a.desde, a.hasta, a.entrada, a.entrada_ms)
