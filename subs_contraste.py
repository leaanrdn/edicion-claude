# -*- coding: utf-8 -*-
"""¿Qué sombra de subtítulo pide ESTA pieza? — se mide, no se decreta.

    python subs_contraste.py "C:\\Users\\user\\Downloads\\SAB8"          # todos los adN
    python subs_contraste.py "…\\SAB8\\ad4"                              # uno
    python subs_contraste.py "…\\SAB8" --aplicar                         # lo escribe en el job.json

POR QUÉ EXISTE (Leandro, 2026-08-10). *«Debe haber un punto focal o algo que llame la atención…
en la imagen de referencia son todos colores muy claros. Que el contraste del subtítulo sea el más
oscuro le hace bien, porque ahí se concentra uno de los puntos focales más importantes.»*

La sombra no es un estándar único: **depende de lo que la imagen ofrece detrás del cartel.**
- Fondo **claro** → el blanco pierde contra el fondo y no hay foco en ningún lado: la sombra
  fuerte **construye** el punto focal, y encima es donde está la información.
- Fondo **oscuro** → el texto blanco ya destaca solo; una sombra fuerte sólo ensucia.

Mide la LUMA MEDIA de la banda donde cae el subtítulo (según el `mv` del job) sobre el
**prebase sin subs**, que es lo único honesto: en el final la banda incluye el propio cartel.

    luma >= 150   fondo claro       -> nube     (la más oscura: el cartel ES el punto focal)
    luma 110-150  medio             -> media
    luma <  110   fondo oscuro      -> suave

Y de paso informa la SATURACIÓN del cuadro completo: si baja de ~60 el problema no es el
subtítulo, es que **el prompt de imagen no construyó ningún acento de color** y el cartel está
tapando ese agujero.
"""
import io, json, statistics as st, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
try:
    from PIL import Image
except ImportError:
    sys.exit("falta Pillow")

CORTES = ((150, "nube"), (110, "media"), (0, "suave"))


def _frames(video, n, vf):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                "-of", "csv=p=0", str(video)],
                               capture_output=True, text=True).stdout.strip() or 0)
    for k in range(1, n + 1):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(dur * k / (n + 1)),
                              "-i", str(video), "-frames:v", "1", "-vf", vf,
                              "-f", "image2pipe", "-vcodec", "png", "-"],
                             capture_output=True).stdout
        if raw:
            yield Image.open(io.BytesIO(raw))


def medir(prebase, mv, n=8):
    """luma media + desvío de la banda del cartel, y saturación del cuadro entero."""
    y0 = max(0, 1920 - mv - 150)
    lum, des = [], []
    for im in _frames(prebase, n, f"crop=1080:180:0:{y0},format=gray,scale=270:45"):
        px = list(im.getdata())
        lum.append(sum(px) / len(px)); des.append(st.pstdev(px))
    sat = []
    for im in _frames(prebase, max(3, n // 2), "scale=160:284"):
        px = list(im.convert("HSV").getdata())
        sat.append(sum(p[1] for p in px) / len(px))
    if not lum:
        return None
    return (sum(lum) / len(lum), sum(des) / len(des), sum(sat) / len(sat) if sat else 0)


def sugerir(luma):
    return next(s for corte, s in CORTES if luma >= corte)


def main(raiz, aplicar):
    raiz = Path(raiz)
    dirs = ([raiz] if (raiz / "edit" / "job.json").exists()
            else sorted(d for d in raiz.glob("ad*") if (d / "edit" / "job.json").exists()))
    if not dirs:
        sys.exit(f"no encuentro ningún edit/job.json en {raiz}")
    print(f"{'pieza':<10}{'luma':>6}{'desvío':>8}{'satur':>7}   {'sombra':<7} por qué")
    for d in dirs:
        jp = d / "edit" / "job.json"
        job = json.loads(jp.read_text(encoding="utf-8"))
        pre = d / "edit" / "av_nosubs.mp4"
        if not pre.exists():
            print(f"{d.name:<10}  (sin av_nosubs.mp4 — construí el prebase primero)"); continue
        # 22-10 noche: sin 470 inventado — `mv` del job o la 1.ª zona medida (`mv_zonas`)
        mv = job.get("mv")
        if mv is None:
            mv = next((z[2] for z in (job.get("mv_zonas") or []) if len(z) > 2 and z[2] is not None), None)
        if mv is None:
            print(f"{d.name:<10}  (job sin `mv` ni `mv_zonas`: altura del sub sin medir)"); continue
        m = medir(pre, mv)
        if not m:
            print(f"{d.name:<10}  (no pude leer frames)"); continue
        luma, desv, sat = m
        s = sugerir(luma)
        por = ("fondo claro: el cartel construye el punto focal" if s == "nube"
               else "el blanco ya destaca solo" if s == "suave" else "ni una cosa ni la otra")
        flag = "  ⚠ cuadro sin acento de color" if sat < 60 else ""
        print(f"{d.name:<10}{luma:6.0f}{desv:8.0f}{sat:7.0f}   {s:<7} {por}{flag}")
        if aplicar and job.get("shadow_style") != s:
            job["shadow_style"] = s
            jp.write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"{'':<10}  -> escrito en {jp.name} (re-corré subs.py)")
    if not aplicar:
        print("\n(--aplicar lo escribe en cada job.json)")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__); sys.exit(2)
    main(args[0], "--aplicar" in sys.argv)
