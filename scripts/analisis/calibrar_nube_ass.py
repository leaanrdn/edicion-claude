"""Calibra / mide la NUBE del subtítulo ASS (libass) contra la referencia (25-10, analisis/sombreado-nube-2026-10-25).

Renderiza «segundos» (fuente de la casa) sobre blanco con las capas de sombra pedidas (fracciones de fs), obtiene el mapa alfa
(1 - gris/255, la letra blanca queda como hueco, MISMO método del análisis) y compara el perfil por anillos de distancia al glifo
contra `resultados_quieto.json` ('todos'), a H=54 y H=99.
Uso: python scripts/analisis/calibrar_nube_ass.py "dil,blur,alfa;dil,blur,alfa" [--dx 0.047 --dy 0.046] [--font Montserrat]
  (dil y blur = fracción de fs; alfa = opacidad 0-1; se convierte a \\bord, \\blur y \\1a/\\3a de ASS)."""
import sys, json, argparse, subprocess, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt

RAIZ = Path(__file__).resolve().parents[2]
AN = RAIZ / "analisis" / "sombreado-nube-2026-10-25"
FONTS = RAIZ / "fonts"
HDR = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,{font},{fs},&H00FFFFFF,&H000000FF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,0,0,2,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, Effect, Text
"""


def render(fs, capas, dx, dy, font, texto="segundos", negro=False, extra="", u=None):
    """-> gris float 0-1 (1920x1080 recortado). capas = [(dil, blur, A)] fracciones de u (= alto H de la letra; por defecto fs).
    negro=True: sólo la letra en negro (máscara)."""
    ev = ""
    X, Y = 540, 700
    u = u or fs
    if not negro:
        for dil, bl, A in capas:
            al = "%02X" % int(round(255 * (1 - A)))
            ev += (f"Dialogue: 0,0:00:00.00,0:00:01.00,Sub,,0,0,,{{\\an2\\pos({X + dx * u:.1f},{Y + dy * u:.1f})\\bord{dil * u:.2f}\\shad0\\blur{bl * u:.2f}"
                   f"\\1c&H000000&\\3c&H000000&\\1a&H{al}&\\3a&H{al}&{extra}}}{texto}\n")
        ev += f"Dialogue: 1,0:00:00.00,0:00:01.00,Sub,,0,0,,{{\\an2\\pos({X},{Y})\\bord0{extra}}}{texto}\n"
    else:
        ev += f"Dialogue: 1,0:00:00.00,0:00:01.00,Sub,,0,0,,{{\\an2\\pos({X},{Y})\\bord0\\1c&H000000&{extra}}}{texto}\n"
    d = Path(tempfile.mkdtemp())
    (d / "m.ass").write_text(HDR.format(font=font, fs=fs) + ev, encoding="utf-8")
    png = d / "o.png"
    ass = (d / "m.ass").as_posix().replace(":", "\\:")
    fd = FONTS.as_posix().replace(":", "\\:")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "color=white:s=1080x1920:d=1,format=rgb24", "-vf",
                    f"subtitles='{ass}':fontsdir='{fd}'", "-frames:v", "1", str(png)], check=True)
    g = np.asarray(Image.open(png).convert("L"), np.float32) / 255.0
    return g[300:1000, 0:1080]


def perfil(fs, capas, dx, dy, font, H):
    glifo = 1 - render(fs, capas, 0, 0, font, negro=True)          # 1 en la letra
    sh = 1 - render(fs, capas, dx, dy, font, u=H)                  # alfa de la sombra (la letra blanca = hueco)
    sh0 = 1 - render(fs, capas, 0, 0, font, u=H)                   # idem sin offset (para medir el corrimiento sin sesgo del glifo)
    g = glifo > 0.5
    # alto real de la letra (asc d - desc g) para fijar H: se informa
    ys = np.nonzero(g.any(1))[0]
    Hreal = int(ys.max() - ys.min() + 1)
    dist = distance_transform_edt(~g)
    di = np.rint(dist).astype(int)
    out = ~g
    perf = [float(sh[(di == d) & out].mean()) if ((di == d) & out).any() else 0.0 for d in range(70)]
    yy, xx = np.indices(g.shape)
    w = sh * out
    cs = ((xx * w).sum() / w.sum(), (yy * w).sum() / w.sum())
    w0 = sh0 * out
    cg = ((xx * w0).sum() / w0.sum(), (yy * w0).sum() / w0.sum())
    return perf, Hreal, float(sh[out].max()), (float(cs[0] - cg[0]), float(cs[1] - cg[1]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("capas")
    ap.add_argument("--dx", type=float, default=0.047)
    ap.add_argument("--dy", type=float, default=0.046)
    ap.add_argument("--font", default="Montserrat")
    ap.add_argument("--json")
    a = ap.parse_args()
    capas = [tuple(float(v) for v in c.split(",")) for c in a.capas.split(";")]
    ref = json.load(open(AN / "resultados_quieto.json"))
    res = []
    for k, H in (("s", 54), ("h", 99)):
        # fs por tamaño: se busca el fs cuyo alto de letra (asc d - desc g) = H
        fs = round(H / 1.01)
        for _ in range(4):
            _, Hr, _, _ = perfil(fs, capas, a.dx, a.dy, a.font, H)
            if Hr == H:
                break
            fs = max(10, round(fs * H / Hr))
        p, Hr, pico, off = perfil(fs, capas, a.dx, a.dy, a.font, H)
        rp = [(v[0] if v[0] is not None else 0.0) for v in ref[k]["perfil"]["todos"]]
        n = min(len(rp), len(p))
        dif = [abs(rp[d] - p[d]) for d in range(1, n)]
        alc = max([d for d, v in enumerate(p) if v >= 0.01] or [0])
        ralc = max([d for d, v in enumerate(rp) if v >= 0.01] or [0])
        r = {"k": k, "H_ref": H, "fs": fs, "H_real": Hr, "alfa_max": round(pico, 4), "alcance_px": alc, "alcance_ref_px": ralc,
             "alcance_H": round(alc / Hr, 3), "offset_px": [round(off[0], 2), round(off[1], 2)],
             "offset_H": [round(off[0] / Hr, 3), round(off[1] / Hr, 3)], "dif_max": round(max(dif), 4), "dif_media": round(float(np.mean(dif)), 4),
             "cmp": {d: (round(rp[d], 3), round(p[d], 3)) for d in (1, 2, 4, 6, 8, 10, 12, 15, 18, 21, 24, 30, 36) if d < n}}
        res.append(r)
        print(json.dumps(r, ensure_ascii=False))
    if a.json:
        json.dump(res, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
