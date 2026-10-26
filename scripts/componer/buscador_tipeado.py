# -*- coding: utf-8 -*-
"""buscador_tipeado.py — clip de BUSCADOR que se tipea, a pantalla completa 1080x1920 (H65 ad3, 25-10).

Barra de búsqueda clara y genérica (sin logos ni marcas), letra GRANDE en 2 renglones, cursor que parpadea.
El tipeo sigue la VOZ: cada palabra se escribe a lo largo de su propio tramo del timeline (s..e), así el último
carácter cae cuando la palabra termina.

    python scripts/componer/buscador_tipeado.py <edit/timeline.json> <salida.mp4> --texto "¿por qué esto sí y lo demás no?"
        [--dur 2.06] [--palabras 8] [--fps 30] [--fs 88]

--palabras N = cuántas palabras del timeline (desde la 0) forman el texto; --dur = largo del clip (queda el texto
completo con cursor parpadeando hasta el final).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
W, H = 1080, 1920


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("timeline")
    ap.add_argument("salida")
    ap.add_argument("--texto", required=True)
    ap.add_argument("--dur", type=float, default=2.06)
    ap.add_argument("--palabras", type=int, required=True)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--fs", type=int, default=88)
    a = ap.parse_args()

    tl = json.loads(Path(a.timeline).read_text(encoding="utf-8"))
    pals = tl["words"][:a.palabras]
    toks = a.texto.split()
    if len(toks) != len(pals):
        raise SystemExit(f"!! el texto tiene {len(toks)} palabras y pediste {len(pals)} del timeline")
    # instante (s) en que aparece cada carácter del texto completo (con espacios)
    t_car = []
    for i, (tok, w) in enumerate(zip(toks, pals)):
        n = len(tok)
        for k in range(n):
            t_car.append(w["s"] + (w["e"] - w["s"]) * (k / max(1, n)) * 0.92)
        if i < len(toks) - 1:
            t_car.append(w["e"])  # el espacio entra al terminar la palabra
    full = a.texto

    font = ImageFont.truetype(str(RAIZ / "fonts/Montserrat/static/Montserrat-Medium.ttf"), a.fs)
    # corte en 2 renglones: el más equilibrado
    best = None
    for k in range(1, len(toks)):
        l1, l2 = " ".join(toks[:k]), " ".join(toks[k:])
        wmax = max(font.getlength(l1), font.getlength(l2))
        if best is None or wmax < best[0]:
            best = (wmax, k)
    k_corte = best[1]
    l1 = " ".join(toks[:k_corte])
    n1 = len(l1)
    lh = int(a.fs * 1.28)

    bx0, bx1 = 48, W - 48
    by0, by1 = 640, 640 + 2 * lh + 150
    tx = bx0 + 140
    base = Image.new("RGB", (W, H), (242, 243, 245))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((bx0, by0, bx1, by1), radius=70, fill=(255, 255, 255), outline=(205, 208, 212), width=4)
    # lupa genérica
    cx, cy, r = bx0 + 74, (by0 + by1) // 2 - 6, 26
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(130, 134, 140), width=8)
    d.line((cx + r * 0.72, cy + r * 0.72, cx + r * 1.7, cy + r * 1.7), fill=(130, 134, 140), width=9)

    ty1 = by0 + 75
    ty2 = ty1 + lh

    def frame(t):
        n = sum(1 for tc in t_car if tc <= t)
        s = full[:n]
        im = base.copy()
        dd = ImageDraw.Draw(im)
        s1, s2 = s[:n1], s[n1 + 1:] if len(s) > n1 + 1 else ""
        dd.text((tx, ty1), s1, font=font, fill=(32, 33, 36))
        if s2:
            dd.text((tx, ty2), s2, font=font, fill=(32, 33, 36))
        escribiendo = n < len(full)
        if escribiendo or int(t / 0.5) % 2 == 0:
            if n <= n1:
                xl, yl = tx + font.getlength(s1) + 6, ty1
            else:
                xl, yl = tx + font.getlength(s2) + 6, ty2
            dd.rectangle((xl, yl + 6, xl + 7, yl + a.fs + 12), fill=(26, 115, 232))
        return im

    out = Path(a.salida)
    out.parent.mkdir(parents=True, exist_ok=True)
    nfr = round(a.dur * a.fps)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(a.fps),
           "-i", "-", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(nfr):
        p.stdin.write(frame(i / a.fps).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit("!! ffmpeg falló")
    print(f"ok {out} · {nfr} cuadros · texto completo en {t_car[-1]:.2f} s · letra {a.fs} px · renglones: «{l1}» / «{' '.join(toks[k_corte:])}»")


if __name__ == "__main__":
    main()
