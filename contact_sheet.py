#!/usr/bin/env python3
"""
contact_sheet.py — Motor general de "contact sheet" para decisiones estéticas.

Idea (robada del patron de Tella y generalizada): antes de un render caro,
renderiza UN frame representativo con N variantes en grilla, lo mira, elige,
y recien ahi hace el render completo. Vale para color, subtitulos, thumbnail,
o cualquier eje con variantes discretas. Decision barata antes de render caro.

Deterministico, offline, vertical-first (1080x1920). Companero de trim_vad.py.

Subcomandos:
  sheet  — genera el contact sheet (PNG): frame representativo x N variantes en grilla.
  apply  — renderiza el video completo con la variante elegida (solo packs kind=vf).
  list   — lista las variantes de un pack.

Uso rapido:
  python contact_sheet.py sheet --video clip.mp4 --pack color
  python contact_sheet.py sheet --video clip.mp4 --pack subs --label-text "Reduce el zumbido"
  python contact_sheet.py sheet --video clip.mp4 --pack thumb
  python contact_sheet.py apply --video clip.mp4 --pack color --name terracotta -o graded.mp4
  python contact_sheet.py sheet --video clip.mp4 --variants mis_variantes.json
  (--abrir abre el PNG en el visor de Windows: ventana visible, apagado por defecto; no usar desde agentes)

Formato de --variants JSON (lista de dicts):
  [
    {"name": "original", "kind": "vf", "vf": ""},
    {"name": "punchy",   "kind": "vf", "vf": "eq=contrast=1.1:saturation=1.15"}
  ]
kinds: "vf" (cadena de filtro ffmpeg sobre el frame) | "overlay_text" (muestra de
subtitulo dibujada con PIL) | "frame" (otro timestamp del video, para thumbnail).
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageStat

# Sin ventanas de consola (Leandro 09-10): helper de scripts/sistema/sin_ventana.py
try:
    sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
    from sistema.sin_ventana import kwargs_sin_ventana
except Exception:  # fallback sin dependencias
    def kwargs_sin_ventana(detach=False):
        return {"creationflags": 0x08000000} if sys.platform == "win32" else {}

# ---------------------------------------------------------------------------
# Rutas del proyecto (para resolver fuentes del banco)
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent
FONTS = ROOT / "fonts"

# Fuentes del banco usadas para etiquetas y muestras de subtitulo. Fallback al
# default de PIL si alguna no esta.
FONT_LABEL = FONTS / "Fjalla_One,Inter,Montserrat" / "Montserrat" / "static" / "Montserrat-Bold.ttf"
FONT_SUBS = {
    "montserrat_xbold": FONTS / "Fjalla_One,Inter,Montserrat" / "Montserrat" / "static" / "Montserrat-ExtraBold.ttf",
    "montserrat_black": FONTS / "Fjalla_One,Inter,Montserrat" / "Montserrat" / "static" / "Montserrat-Black.ttf",
    "inter_bold": FONTS / "Fjalla_One,Inter,Montserrat" / "Inter" / "static" / "Inter_18pt-Bold.ttf",
    "inter_bold_italic": FONTS / "Fjalla_One,Inter,Montserrat" / "Inter" / "static" / "Inter_18pt-BoldItalic.ttf",
    "fjalla": FONTS / "Fjalla_One,Inter,Montserrat" / "Fjalla_One" / "FjallaOne-Regular.ttf",
}


# ---------------------------------------------------------------------------
# PACKS DE VARIANTES
# ---------------------------------------------------------------------------
# Pack "color": cadenas ffmpeg reales (bounded). Reusa los presets de
# video-use/helpers/grade.py + looks nombrados extra tipo Tella para dar
# opciones de decision. Todo en ±pocos %, sin destruir la piel.
COLOR_PACK = [
    {"name": "original", "kind": "vf", "vf": ""},
    {"name": "clean", "kind": "vf", "vf": "eq=contrast=1.03:saturation=0.99"},
    {"name": "neutral_punch", "kind": "vf",
     "vf": "eq=contrast=1.06:saturation=1.0,curves=master='0/0 0.25/0.23 0.75/0.77 1/1'"},
    {"name": "warm_cinematic", "kind": "vf",
     "vf": ("eq=contrast=1.12:brightness=-0.02:saturation=0.88,"
            "colorbalance=rs=0.02:gs=0.0:bs=-0.03:rm=0.04:gm=0.01:bm=-0.02:rh=0.08:gh=0.02:bh=-0.05,"
            "curves=master='0/0 0.25/0.22 0.75/0.78 1/1'")},
    {"name": "golden_hour", "kind": "vf",
     "vf": ("eq=contrast=1.05:saturation=1.05,"
            "colorbalance=rm=0.05:bm=-0.02:rh=0.08:bh=-0.05:bs=-0.03,"
            "curves=master='0/0.02 0.5/0.52 1/0.98'")},
    {"name": "honey", "kind": "vf",
     "vf": ("eq=contrast=1.04:saturation=1.08,"
            "colorbalance=rm=0.06:gm=0.02:bm=-0.04:rh=0.06:bh=-0.06")},
    {"name": "creamy", "kind": "vf",
     "vf": ("eq=contrast=0.96:saturation=0.92:brightness=0.02,"
            "curves=master='0/0.05 0.5/0.5 1/0.95'")},
    {"name": "linen", "kind": "vf",
     "vf": ("eq=contrast=1.03:saturation=0.95,"
            "colorbalance=rs=-0.02:bs=0.03:bh=0.03")},
    {"name": "terracotta", "kind": "vf",
     "vf": ("eq=contrast=1.08:saturation=0.95:brightness=-0.02,"
            "colorbalance=rm=0.05:bm=-0.03:rh=0.06:bh=-0.04:bs=-0.04,"
            "curves=master='0/0 0.25/0.22 0.75/0.76 1/0.97'")},
    {"name": "cool_teal", "kind": "vf",
     "vf": ("eq=contrast=1.06:saturation=1.02,"
            "colorbalance=rs=-0.04:gs=0.02:bs=0.05:rh=0.04:bh=-0.03")},
]

# Pack "subs": estilos de subtitulo de muestra dibujados sobre el frame. Sirve
# para comparar fuente/tamano/color/posicion antes de quemar los subs reales.
# El texto sale de --label-text.
SUBS_PACK = [
    {"name": "u7_blanco", "kind": "overlay_text", "font": "montserrat_xbold",
     "size": 0.052, "fill": (255, 255, 255), "stroke": 8, "stroke_fill": (0, 0, 0),
     "pos": "lower_third", "upper": False},
    {"name": "u7_karaoke", "kind": "overlay_text", "font": "montserrat_xbold",
     "size": 0.052, "fill": (255, 255, 255), "stroke": 8, "stroke_fill": (0, 0, 0),
     "pos": "lower_third", "upper": False, "highlight": (255, 128, 0)},
    {"name": "lumina_jerarquia", "kind": "overlay_text", "font": "inter_bold_italic",
     "size": 0.060, "fill": (255, 255, 255), "stroke": 0, "stroke_fill": (0, 0, 0),
     "pos": "center", "upper": True},
    {"name": "fjalla_amarillo", "kind": "overlay_text", "font": "fjalla",
     "size": 0.058, "fill": (255, 214, 10), "stroke": 7, "stroke_fill": (0, 0, 0),
     "pos": "bottom", "upper": True},
    {"name": "black_caja", "kind": "overlay_text", "font": "montserrat_black",
     "size": 0.050, "fill": (0, 0, 0), "stroke": 0, "stroke_fill": (0, 0, 0),
     "pos": "center", "upper": True, "box": (255, 255, 255)},
    {"name": "inter_bottom", "kind": "overlay_text", "font": "inter_bold",
     "size": 0.046, "fill": (255, 255, 255), "stroke": 6, "stroke_fill": (0, 0, 0),
     "pos": "bottom", "upper": False},
]

# Pack "thumb": el mismo video en distintos instantes, para elegir portada.
THUMB_PACK = [
    {"name": "08%", "kind": "frame", "at": "8%"},
    {"name": "22%", "kind": "frame", "at": "22%"},
    {"name": "38%", "kind": "frame", "at": "38%"},
    {"name": "54%", "kind": "frame", "at": "54%"},
    {"name": "70%", "kind": "frame", "at": "70%"},
    {"name": "86%", "kind": "frame", "at": "86%"},
]

PACKS = {"color": COLOR_PACK, "subs": SUBS_PACK, "thumb": THUMB_PACK}


# ---------------------------------------------------------------------------
# ffmpeg / ffprobe helpers
# ---------------------------------------------------------------------------
def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                   **kwargs_sin_ventana())


def probe_duration(video: Path) -> float:
    try:
        out = subprocess.check_output([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(video),
        ], **kwargs_sin_ventana()).decode().strip()
        return float(out)
    except Exception:
        return 0.0


def parse_at(spec: str, duration: float) -> float:
    """'20%' -> duration*0.2 ; '3.5' -> 3.5 (segundos)."""
    spec = spec.strip()
    if spec.endswith("%"):
        return max(0.0, duration * float(spec[:-1]) / 100.0)
    return float(spec)


def extract_frame(video: Path, t: float, out_png: Path, width: int | None = None) -> None:
    vf = f"scale={width}:-2" if width else None
    cmd = ["ffmpeg", "-y", "-hide_banner", "-nostats", "-ss", f"{t:.3f}", "-i", str(video)]
    if vf:
        cmd += ["-vf", vf]
    cmd += ["-frames:v", "1", "-q:v", "2", str(out_png)]
    _run(cmd)


def apply_vf_to_png(src_png: Path, vf: str, out_png: Path) -> None:
    if not vf:
        Image.open(src_png).save(out_png)
        return
    _run(["ffmpeg", "-y", "-hide_banner", "-nostats", "-i", str(src_png),
          "-vf", vf, "-q:v", "2", str(out_png)])


# ---------------------------------------------------------------------------
# Seleccion de frame representativo
# ---------------------------------------------------------------------------
def pick_representative(video: Path, duration: float, n: int, tmp: Path) -> list[float]:
    """Muestrea ~9 frames chicos y elige los n con mas 'contenido'
    (mayor stddev de luma, penalizando casi-negros/blown). Evita cortes y planos."""
    cand = [duration * p for p in (0.08, 0.18, 0.30, 0.42, 0.54, 0.66, 0.78, 0.88, 0.95)]
    scored = []
    for i, t in enumerate(cand):
        p = tmp / f"probe_{i}.png"
        try:
            extract_frame(video, t, p, width=160)
            g = Image.open(p).convert("L")
            st = ImageStat.Stat(g)
            mean, std = st.mean[0], st.stddev[0]
            # penaliza extremos de exposicion (negro/quemado)
            pen = 1.0 - min(1.0, abs(mean - 128) / 128.0) * 0.5
            scored.append((std * pen, t))
        except Exception:
            continue
    if not scored:
        return [duration * 0.5]
    scored.sort(reverse=True)
    picks = sorted(t for _, t in scored[:max(1, n)])
    return picks


# ---------------------------------------------------------------------------
# Dibujo de celdas y grilla (PIL)
# ---------------------------------------------------------------------------
def load_font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(str(path), size)
    except Exception:
        return ImageFont.load_default()


def wrap_text(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=font) <= max_w or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_overlay_text(cell: Image.Image, spec: dict, text: str) -> Image.Image:
    """Dibuja el texto de muestra sobre la celda segun el estilo del spec."""
    W, H = cell.size
    img = cell.convert("RGB")
    d = ImageDraw.Draw(img)
    fsize = max(10, int(H * spec.get("size", 0.05)))
    font = load_font(FONT_SUBS.get(spec.get("font", "montserrat_xbold"), FONT_LABEL), fsize)
    txt = text.upper() if spec.get("upper") else text
    lines = wrap_text(d, txt, font, W * 0.86)
    lh = int(fsize * 1.18)
    block_h = lh * len(lines)
    pos = spec.get("pos", "lower_third")
    if pos == "center":
        y0 = (H - block_h) // 2
    elif pos == "bottom":
        y0 = int(H * 0.86) - block_h
    else:  # lower_third
        y0 = int(H * 0.66) - block_h // 2
    stroke = spec.get("stroke", 0)
    stroke_fill = tuple(spec.get("stroke_fill", (0, 0, 0)))
    fill = tuple(spec.get("fill", (255, 255, 255)))
    box = spec.get("box")
    hl = spec.get("highlight")
    for i, ln in enumerate(lines):
        lw = d.textlength(ln, font=font)
        x = (W - lw) // 2
        y = y0 + i * lh
        if box:
            pad = int(fsize * 0.22)
            d.rectangle([x - pad, y - int(pad * 0.4), x + lw + pad, y + fsize + int(pad * 0.6)],
                        fill=tuple(box))
        if hl and i == len(lines) - 1:
            # resalta la ultima palabra (simula karaoke)
            parts = ln.rsplit(" ", 1)
            if len(parts) == 2:
                head, last = parts[0] + " ", parts[1]
                d.text((x, y), head, font=font, fill=fill,
                       stroke_width=stroke, stroke_fill=stroke_fill)
                hx = x + d.textlength(head, font=font)
                d.text((hx, y), last, font=font, fill=tuple(hl),
                       stroke_width=stroke, stroke_fill=stroke_fill)
                continue
        d.text((x, y), ln, font=font, fill=fill,
               stroke_width=stroke, stroke_fill=stroke_fill)
    return img


def label_cell(cell: Image.Image, idx: int, name: str) -> Image.Image:
    """Barra superior con [n] nombre."""
    W, H = cell.size
    bar_h = max(26, int(H * 0.072))
    out = Image.new("RGB", (W, H + bar_h), (17, 17, 19))
    out.paste(cell, (0, bar_h))
    d = ImageDraw.Draw(out)
    d.rectangle([0, 0, W, bar_h], fill=(24, 24, 28))
    fs = int(bar_h * 0.56)
    fnum = load_font(FONT_LABEL, fs)
    fname = load_font(FONT_LABEL, int(fs * 0.92))
    num = f"[{idx}]"
    d.text((10, (bar_h - fs) // 2), num, font=fnum, fill=(255, 190, 60))
    nx = 10 + d.textlength(num, font=fnum) + 10
    d.text((nx, (bar_h - fs) // 2), name, font=fname, fill=(235, 235, 235))
    return out


def build_grid(cells: list[Image.Image], cols: int, title: str, out_png: Path) -> None:
    pad = 14
    cw = max(c.width for c in cells)
    ch = max(c.height for c in cells)
    rows = (len(cells) + cols - 1) // cols
    title_h = 64
    W = cols * cw + pad * (cols + 1)
    H = title_h + rows * ch + pad * (rows + 1)
    canvas = Image.new("RGB", (W, H), (12, 12, 14))
    d = ImageDraw.Draw(canvas)
    tf = load_font(FONT_LABEL, 30)
    d.text((pad, (title_h - 30) // 2), title, font=tf, fill=(255, 255, 255))
    for i, c in enumerate(cells):
        r, cc = divmod(i, cols)
        x = pad + cc * (cw + pad)
        y = title_h + pad + r * (ch + pad)
        canvas.paste(c, (x, y))
    out_png.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_png)


# ---------------------------------------------------------------------------
# Comando: sheet
# ---------------------------------------------------------------------------
def cmd_sheet(args) -> None:
    variants = load_variants(args)
    src_is_video = bool(args.video)
    src = Path(args.video or args.image)
    if not src.exists():
        sys.exit(f"no existe: {src}")

    cell_w = args.cell_w
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)

        # timestamps de frame(s) representativos
        if src_is_video:
            dur = probe_duration(src)
            if args.at:
                times = [parse_at(s, dur) for s in args.at.split(",")]
            else:
                times = pick_representative(src, dur, args.frames, tmp)
        else:
            times = [0.0]

        pack_kind = variants[0].get("kind", "vf")
        cols = args.cols or _default_cols(len(variants), pack_kind)

        outputs = []
        for fi, t in enumerate(times):
            base = tmp / f"base_{fi}.png"
            if src_is_video:
                extract_frame(src, t, base, width=cell_w)
            else:
                im = Image.open(src).convert("RGB")
                w = cell_w
                im = im.resize((w, int(im.height * w / im.width)))
                im.save(base)

            cells = []
            for i, v in enumerate(variants, 1):
                kind = v.get("kind", "vf")
                cell_png = tmp / f"cell_{fi}_{i}.png"
                if kind == "vf":
                    apply_vf_to_png(base, v.get("vf", ""), cell_png)
                    cell_img = Image.open(cell_png).convert("RGB")
                elif kind == "overlay_text":
                    cell_img = draw_overlay_text(Image.open(base), v, args.label_text)
                elif kind == "frame":
                    vt = parse_at(v["at"], dur) if src_is_video else 0.0
                    extract_frame(src, vt, cell_png, width=cell_w)
                    cell_img = Image.open(cell_png).convert("RGB")
                else:
                    cell_img = Image.open(base).convert("RGB")
                cells.append(label_cell(cell_img, i, v["name"]))

            tstamp = f"{int(t//60):02d}:{int(t%60):02d}" if src_is_video else "img"
            suffix = "" if len(times) == 1 else f"_f{fi+1}"
            out_png = Path(args.out) if args.out else src.with_name(
                f"{src.stem}_contact_{args.pack or 'custom'}{suffix}.png")
            if len(times) > 1 and args.out:
                out_png = Path(args.out).with_name(Path(args.out).stem + suffix + ".png")
            title = f"{src.name}   ·   frame {tstamp}   ·   pack:{args.pack or 'custom'}   ·   elegi [n]"
            build_grid(cells, cols, title, out_png)
            outputs.append(out_png)
            print(f"OK  {out_png}")

        if args.open and outputs:
            try:
                os.startfile(str(outputs[0]))  # noqa: Windows
            except Exception:
                pass


def _default_cols(n: int, kind: str) -> int:
    if kind == "overlay_text":
        return min(3, n)
    if n <= 4:
        return n
    if n <= 6:
        return 3
    if n <= 12:
        return min(4, (n + 2) // 3 + 1) if n % 4 else 4
    return 5


# ---------------------------------------------------------------------------
# Comando: apply
# ---------------------------------------------------------------------------
def cmd_apply(args) -> None:
    variants = load_variants(args)
    match = next((v for v in variants if v["name"] == args.name), None)
    if not match:
        sys.exit(f"variante '{args.name}' no esta en el pack. Opciones: "
                 + ", ".join(v["name"] for v in variants))
    if match.get("kind", "vf") != "vf":
        sys.exit(f"apply solo sirve para variantes kind=vf (color). '{args.name}' es "
                 f"{match.get('kind')}.")
    vf = match.get("vf", "")
    src, out = Path(args.video), Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if not vf:
        _run(["ffmpeg", "-y", "-i", str(src), "-c", "copy", str(out)])
    else:
        subprocess.run([
            "ffmpeg", "-y", "-i", str(src), "-vf", vf,
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(out),
        ], check=True, **kwargs_sin_ventana())
    print(f"OK  {out}  (variante: {args.name})")


# ---------------------------------------------------------------------------
# Comando: list
# ---------------------------------------------------------------------------
def cmd_list(args) -> None:
    variants = load_variants(args)
    for i, v in enumerate(variants, 1):
        extra = v.get("vf") or v.get("at") or v.get("font") or ""
        print(f"[{i:2d}] {v['name']:18s} {v.get('kind','vf'):12s} {extra}")


def load_variants(args) -> list[dict]:
    if getattr(args, "variants", None):
        data = json.loads(Path(args.variants).read_text(encoding="utf-8"))
        if not isinstance(data, list) or not data:
            sys.exit("--variants debe ser una lista JSON no vacia")
        return data
    if getattr(args, "pack", None):
        if args.pack not in PACKS:
            sys.exit(f"pack desconocido '{args.pack}'. Opciones: {', '.join(PACKS)}")
        return PACKS[args.pack]
    sys.exit("indica --pack {color,subs,thumb} o --variants archivo.json")


# ---------------------------------------------------------------------------
def main() -> None:
    ap = argparse.ArgumentParser(description="Contact sheet: N variantes en grilla para elegir antes del render caro.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("sheet", help="genera el contact sheet PNG")
    s.add_argument("--video", type=str, default=None)
    s.add_argument("--image", type=str, default=None)
    s.add_argument("--pack", type=str, default=None, choices=list(PACKS))
    s.add_argument("--variants", type=str, default=None, help="JSON custom de variantes")
    s.add_argument("--at", type=str, default=None, help="timestamps: '20%%,50%%,80%%' o segundos")
    s.add_argument("--frames", type=int, default=1, help="cuantos frames auto-representativos (si no das --at)")
    s.add_argument("--cols", type=int, default=0, help="columnas de la grilla (0=auto)")
    s.add_argument("--cell-w", dest="cell_w", type=int, default=300, help="ancho de celda px")
    s.add_argument("--label-text", dest="label_text", type=str,
                   default="Reduce el zumbido del tinnitus", help="texto de muestra para pack subs")
    s.add_argument("--out", type=str, default=None)
    s.add_argument("--abrir", "--open", dest="open", action="store_true",
                   help="abre el PNG en el visor de Windows (ventana visible; APAGADO por defecto, "
                        "no usar desde agentes)")
    s.set_defaults(func=cmd_sheet)

    a = sub.add_parser("apply", help="renderiza el video entero con la variante elegida (kind=vf)")
    a.add_argument("--video", type=str, required=True)
    a.add_argument("--pack", type=str, default=None, choices=list(PACKS))
    a.add_argument("--variants", type=str, default=None)
    a.add_argument("--name", type=str, required=True, help="nombre de la variante elegida")
    a.add_argument("-o", "--out", type=str, required=True)
    a.set_defaults(func=cmd_apply)

    l = sub.add_parser("list", help="lista las variantes de un pack")
    l.add_argument("--pack", type=str, default=None, choices=list(PACKS))
    l.add_argument("--variants", type=str, default=None)
    l.set_defaults(func=cmd_list)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
