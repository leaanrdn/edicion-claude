# -*- coding: utf-8 -*-
r"""¿EL SUBTÍTULO SE VA A LEER? — contraste del fondo JUSTO DONDE CAE EL TEXTO (2026-08-28).

    python qa_contraste_subs.py "<proyecto>" [adN ...] [--estilo montserrat2]

Nace de que dos de los cuatro estilos (`inter` y `montserrat2`) van **sin contorno y sin sombra**:
sobre fondo oscuro se ven perfectos y sobre fondo claro el blanco desaparece. Hasta ahora eso se
decidía mirando un frame elegido a ojo. Acá se mide.

QUÉ MIDE, y por qué así:
  · Se recorre el video en los instantes en que HAY palabra, y en cada uno se toma el rectángulo
    donde el cartel va a caer: alto = la línea de texto, ancho = el del cartel de ese momento,
    centrado — no la banda entera, porque el aire a los costados baja el promedio y esconde el
    caso que importa.
  · De ese rectángulo salen dos números: la LUMA MEDIA (qué tan claro es el fondo) y el
    CONTRASTE contra el blanco del texto, en la escala de WCAG. El contraste es el que decide;
    la luma se imprime porque es con lo que uno mira el frame.
  · Y la TEXTURA (desvío estándar): un fondo de luma media pero muy dibujado —un estampado, una
    pared de ladrillo— rompe la lectura aunque el contraste dé bien. Se marca aparte.

VEREDICTO por estilo, según la defensa que trae:
  · `off`  (inter, montserrat2): sin nada. Necesita contraste >= 4.5 en TODO el tramo.
  · `bord` (montserrat): contorno fino. Aguanta hasta 3.0.
  · silueta (u7): el contorno negro por letra hace el trabajo. No se marca nunca.

⚠ Los umbrales son la escala de WCAG (4.5 para texto normal, 3.0 para texto grande), NO una
medición nuestra sobre estas piezas. Son un punto de partida razonable y hay que corregirlos
cuando tengamos un caso que se vea mal pasando el gate, o al revés.
⚠ El rectángulo es una ESTIMACIÓN de dónde cae el cartel (se calcula con las mismas métricas que
usa `subs.py`, convertidas a píxeles de pantalla). Para el chequeo exacto DESPUÉS de quemar, la
forma correcta es restar `final.mp4` contra `av_nosubs.mp4` y quedarse con la máscara real del
texto — la misma técnica del cartel [[cartel-no-tapa-la-cabeza]].
"""
import json, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).parent
PIL_A_PANTALLA = 0.642      # `Fontsize` de ASS -> tamaño real; ver subs.py
DEFENSA = {"off": 4.5, "bord": 3.0, "silueta": None}


def rel(l):
    """Luminancia relativa (WCAG) de un gris sRGB 0-255."""
    c = l / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def contraste_vs_blanco(l):
    return 1.05 / (rel(l) + 0.05)


def fuente(nombre, fs):
    for p in (RAIZ / "fonts" / nombre / f"{nombre}-Bold.ttf",
              RAIZ / "fonts" / nombre / "static" / f"{nombre}-Bold.ttf"):
        if p.exists():
            return ImageFont.truetype(str(p), fs)
    # 20-10: familias con tamaño óptico (Inter): no hay Inter-Bold.ttf sino Inter_28pt-Bold.ttf (igual que subs.py)
    _st = RAIZ / "fonts" / nombre / "static"
    _op = sorted(_st.glob(f"{nombre}_*pt-Bold.ttf"), key=lambda p: int(p.stem.split("_")[1].split("pt")[0])) if _st.exists() else []
    if _op:
        return ImageFont.truetype(str(_op[-1]), fs)
    # 20-10 (H59 ad4): Roboto sólo trae Black/ExtraBold/SemiBold (sin Bold) -> ExtraBold, el peso que usa subs.py
    # 20-10 (H59 ad6): InstrumentSerif sólo trae Italic/Regular (SERIF de la casa = Italic)
    for _ps in ("ExtraBold", "SemiBold", "Black", "Italic", "Regular"):
        _p = RAIZ / "fonts" / nombre / "static" / f"{nombre}-{_ps}.ttf"
        if not _p.exists():
            _p = RAIZ / "fonts" / nombre / f"{nombre}-{_ps}.ttf"
        if _p.exists():
            return ImageFont.truetype(str(_p), fs)
    sys.exit(f"!! no encuentro el TTF de {nombre}")


def defensa_de(job):
    if job.get("shadow_style", "silueta") not in ("off", None) and job.get("sub_shadow", 2):
        return "silueta"
    return "bord" if job.get("sub_bord", 4) else "off"


# ⚠ CALIBRADO sobre R50, no elegido a ojo: el umbral separa las dos piezas donde ya sabíamos el
# resultado mirando. La c5 (pizarrón, fondo liso) da 52 y ahí `montserrat2` se ve perfecto; la c8
# (remera estampada azul y blanca) da 77 y ahí el estampado se mete adentro de la letra. Con 55
# —el primer valor que puse— saltaban 9 de 10 piezas, que es un gate que enseña a ignorarlo.
TEXTURA_MAX = 70


def analizar(ad, forzar=None):
    edit = ad / "edit"
    job = json.loads((edit / "job.json").read_text(encoding="utf-8"))
    if forzar:
        job = {**job, "estilo": forzar}
    tl = json.loads((edit / "timeline.json").read_text(encoding="utf-8"))
    vid = edit / "av_nosubs.mp4"
    if not vid.exists():
        return None

    est = job.get("estilo", "montserrat2")
    # el preset vive en subs.py; acá alcanza con lo que el job ya dejó resuelto
    defensa = defensa_de(job)
    if est == "inter":
        defensa = "off"
    elif est == "montserrat":
        defensa = "bord"
    umbral = DEFENSA[defensa]

    fs = job.get("sub", 134)
    # 22-10 noche: sin 470 inventado — `mv` del job o la 1.ª zona medida (`mv_zonas`)
    mv = job.get("mv")
    if mv is None:
        mv = next((z[2] for z in (job.get("mv_zonas") or []) if len(z) > 2 and z[2] is not None), None)
    if mv is None:
        print(f"  {ad.name:<6} sin `mv` ni `mv_zonas` en el job: no hay altura del sub que medir (subs.py da ROJO)")
        return None
    f = fuente(job.get("font", "Poppins"), fs)
    alto = int(fs * PIL_A_PANTALLA * 1.15)          # alto de la línea, en px de pantalla
    y1 = 1920 - mv
    y0 = max(0, y1 - alto)

    ws = [w for w in tl["words"] if w["text"].strip()]
    if not ws:
        return None

    # un muestreo por palabra: el cartel de ese momento se aproxima con la palabra y sus vecinas
    muestras = []
    for i, w in enumerate(ws):
        t = (w["s"] + w["e"]) / 2
        ctx = " ".join(x["text"].strip() for x in ws[max(0, i - 1):i + 2])
        ancho = min(960, f.getlength(ctx) * PIL_A_PANTALLA)
        muestras.append((t, ancho))

    # ⚠ Un `select` con un `between` por palabra revienta el parser de ffmpeg (175 términos =
    # «Error while parsing expression»). Se muestrea a TASA FIJA y después cada palabra se
    # resuelve contra el frame más cercano: una sola pasada, sin expresión gigante.
    # Se recorta ACÁ la banda del subtítulo: mueve muchísimos menos datos.
    FPS = 4.0
    tmp = edit / "_qa_contraste"
    tmp.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid),
                    "-vf", f"fps={FPS},crop=1080:{y1 - y0}:0:{y0}", "-vsync", "0",
                    str(tmp / "f_%05d.png")], check=True)
    pngs = sorted(tmp.glob("f_*.png"))
    if not pngs:
        return None
    bandas = [np.asarray(Image.open(p).convert("L"), dtype=float) for p in pngs]

    filas = []
    for t, ancho in muestras:
        k = min(len(bandas) - 1, max(0, int(round(t * FPS - 0.5))))
        a = bandas[k]
        x0 = max(0, int(540 - ancho / 2)); x1 = min(a.shape[1], int(540 + ancho / 2))
        r = a[:, x0:x1]
        if r.size == 0:
            continue
        filas.append((t, float(r.mean()), float(r.std()), contraste_vs_blanco(r.mean())))
    for p in pngs:
        p.unlink()
    tmp.rmdir()
    return est, defensa, umbral, filas


def main(proj, ads, forzar=None):
    proj = Path(proj)
    carpetas = [proj / a for a in ads] if ads else sorted(
        d for d in proj.iterdir() if d.is_dir() and d.name.lower().startswith("ad"))
    malas = 0
    for ad in carpetas:
        r = analizar(ad, forzar)
        if not r:
            continue
        est, defensa, umbral, filas = r
        if not filas:
            continue
        peor = min(filas, key=lambda x: x[3])
        lumas = [f[1] for f in filas]
        textura = max(f[2] for f in filas)
        ok = umbral is None or peor[3] >= umbral
        marca = "ok" if ok else "!! NO SE LEE"
        print("  %-6s estilo %-12s defensa %-8s luma %3.0f-%3.0f · peor contraste %4.1f:1 "
              "en t=%5.2f s%s  %s"
              % (ad.name, est, defensa, min(lumas), max(lumas), peor[3], peor[0],
                 "" if umbral is None else " (mín %.1f)" % umbral, marca))
        if not ok:
            malas += 1
            bajo = [f for f in filas if f[3] < umbral]
            print("       %d de %d instantes por debajo del mínimo · el peor tiene luma %.0f"
                  % (len(bajo), len(filas), peor[1]))
            print("       -> o se cambia a un estilo con contorno/silueta, o se mira por frame y se acepta")
        if textura > TEXTURA_MAX:
            print("       ⚠ fondo TEXTURADO (desvío %.0f): aunque el contraste dé, el dibujo del "
                  "fondo se mete adentro de la letra" % textura)
    print()
    print("  %d pieza(s) con el subtítulo en riesgo" % malas if malas else "  TODO EN ORDEN")
    return 1 if malas else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    args = sys.argv[2:]
    forzar = None
    if "--estilo" in args:
        forzar = args[args.index("--estilo") + 1]
    sys.exit(main(sys.argv[1], [a for a in args if not a.startswith("--")
                                and a != forzar], forzar))
