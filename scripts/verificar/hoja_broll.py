# -*- coding: utf-8 -*-
"""hoja_broll.py — AUDITORÍA MANUAL de los b-roll de una pieza ya entregada: una hoja con un cuadro del ENTREGABLE en el
medio de cada tramo de b-roll, rotulado con el tiempo, el modo, la FRASE que se dice ahí y el clip.

    python scripts/verificar/hoja_broll.py FOUNDER/FOUNDER-R4-MADRE ad1 [ad2 …] [--out DIR]

Leandro 07-10 (R4-MADRE): «LOS B-ROLLS NO PEGAN (auditoría manual. descripción del sistema + vista visual manual)».
La descripción del índice dice qué es el clip; esta hoja muestra QUÉ VE el público en ese momento (el cuadro del
entregable, con el recorte, el split y el texto encima) al lado de lo que dice la voz. Lee los tramos de
`edit/compose.json` (`inserts`: pantalla verde) y `edit/split.json` (`planos`: split / full / insert) y las palabras
de `edit/timeline.json`. Salida: `<out>/HOJA-BROLL-<proyecto>-<adN>.png` (default: `Downloads/`).
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
DL = Path(__file__).resolve().parents[3]
TW, TH = 270, 480
FONT = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 15)
FONTB = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 16)


def _dlx(n, estricto=False):
    """16-10: carpeta de la tanda con el TIPO (H29-REF) o en Downloads/FOUNDER/ -> tanda_nombre.dl_o (estricto: corta si no existe)."""
    _c = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "comun" / "tanda_nombre.py").exists()) / "scripts" / "comun"
    if str(_c) not in sys.path:
        sys.path.append(str(_c))
    import tanda_nombre as _TN
    return _TN.dl_o(n, estricto)


def usos(e):
    out = []
    c = e / "compose.json"
    if c.exists():
        for x in json.loads(c.read_text(encoding="utf-8")).get("inserts", []):
            zona = x.get("zona", [0, 0, 1080, 1920])
            out.append((x["t0"], x["t1"], "verde" if zona == [0, 0, 1080, 1920] else "verde-esq", x["src"]))
    s = e / "split.json"
    if s.exists():
        for x in json.loads(s.read_text(encoding="utf-8")).get("planos", []):
            out.append((x["t0"], x["t1"], x.get("modo", "split"), x["clip"]))
    # _broll_extra.json (tramos: cutaway/fondo/esquina; 07-10): sólo los que no repiten un tramo ya leído
    x_ = e / "_broll_extra.json"
    if x_.exists():
        for x in json.loads(x_.read_text(encoding="utf-8")).get("tramos", []):
            if any(abs(o[0] - x["t0"]) < 0.06 and abs(o[1] - x["t1"]) < 0.06 for o in out):
                continue
            for t in _partir_src(x["t0"], x["t1"], x.get("tipo", "extra"), x["src"]):
                if not _ya_esta(out, t):
                    out.append(t)
    return sorted(out)


def _ya_esta(out, t):
    """07-10 (auditoría R4: Leandro dejó en blanco las tarjetas «repetidas»): el MISMO tramo aparece en `compose.json`
    («verde») y en `_broll_extra.json` («esquina») con bordes corridos 0,1-0,3 s → misma pieza de video dos veces.
    Mismo clip + solape ≥ 50 % del más corto = repetido."""
    stem = lambda s: Path(str(s).split(" (")[0]).stem.lower()  # noqa: E731
    for o in out:
        sol = min(o[1], t[1]) - max(o[0], t[0])
        if stem(o[3]) == stem(t[3]) and sol > 0.5 * min(o[1] - o[0], t[1] - t[0]):
            return True
    return False


def _partir_src(t0, t1, tipo, src):
    """07-10 (Leandro, auditoría R4-MADRE ad2 22,47: «la descripción es del b-roll previo al que mostrás»): `src` de
    `_broll_extra.json` puede traer VARIOS clips «a + b (nota: 2.º clip desde 25.0 s …)». Cada clip es su propio tramo:
    el corte sale de «desde N s» si la nota lo dice; si no, partes iguales. La nota entre paréntesis no es un clip."""
    import re
    nota = re.search(r"\((.*)\)\s*$", src)
    limpio = re.sub(r"\s*\(.*\)\s*$", "", src)
    clips = [c.strip() for c in limpio.split(" + ") if c.strip()]
    if len(clips) <= 1:
        return [(t0, t1, tipo, clips[0] if clips else src)]
    cortes = [float(m) for m in re.findall(r"desde\s+(\d+(?:[.,]\d+)?)\s*s", nota.group(1) if nota else "")]
    cortes = [c for c in cortes if t0 < c < t1][:len(clips) - 1]
    if len(cortes) != len(clips) - 1:
        paso = (t1 - t0) / len(clips)
        cortes = [t0 + paso * (i + 1) for i in range(len(clips) - 1)]
    bordes = [t0] + cortes + [t1]
    return [(bordes[i], bordes[i + 1], tipo, c) for i, c in enumerate(clips)]


def cuadro(video, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
                          "-vf", f"scale={TW}:{TH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.frombytes("RGB", (TW, TH), raw) if len(raw) == TW * TH * 3 else Image.new("RGB", (TW, TH), (60, 0, 0))


def wrap(d, txt, f, w):
    lines, cur = [], ""
    for p in txt.split():
        if d.textlength(cur + " " + p, font=f) > w and cur:
            lines.append(cur); cur = p
        else:
            cur = (cur + " " + p).strip()
    return lines + ([cur] if cur else [])


def hoja(proy, ad, out):
    e = proy / ad / "edit"
    from _ruta import entregable_proy
    video = entregable_proy(proy, ad)
    W = json.loads((e / "timeline.json").read_text(encoding="utf-8")).get("words", [])
    us = usos(e)
    if not us:
        print(f"{ad}: sin b-roll"); return
    cols = 4
    rows = (len(us) + cols - 1) // cols
    LAB = 120
    img = Image.new("RGB", (cols * TW, rows * (TH + LAB)), (20, 20, 20))
    d = ImageDraw.Draw(img)
    for k, (t0, t1, modo, clip) in enumerate(us):
        x, y = (k % cols) * TW, (k // cols) * (TH + LAB)
        img.paste(cuadro(video, (t0 + t1) / 2), (x, y))
        dicho = " ".join(w["text"] for w in W if w["s"] < t1 - 0.05 and w["e"] > t0 + 0.05)
        d.text((x + 6, y + TH + 4), f"#{k + 1} {t0:.1f}-{t1:.1f}s · {modo}", font=FONTB, fill=(255, 220, 80))
        for i, ln in enumerate(wrap(d, f"«{dicho}»", FONT, TW - 12)[:4]):
            d.text((x + 6, y + TH + 26 + i * 17), ln, font=FONT, fill=(255, 255, 255))
        d.text((x + 6, y + TH + 98), Path(clip).name[:34], font=FONT, fill=(150, 150, 150))
    dest = out / f"HOJA-BROLL-{proy.name}-{ad}.png"
    img.save(dest)
    print(f"{ad}: {len(us)} b-roll → {dest}")


def main():
    sal = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else None
    args = [a for a in sys.argv[1:] if not a.startswith("--") and a != sal]
    if len(args) < 2:
        sys.exit(__doc__)
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else DL
    proy = _dlx(args[0], True).resolve()
    for ad in args[1:]:
        hoja(proy, ad, out)


if __name__ == "__main__":
    main()
