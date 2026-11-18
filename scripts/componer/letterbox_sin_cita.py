# -*- coding: utf-8 -*-
"""letterbox.py — formato LETTERBOX por tramo (25-10, de analisis/refs-edicion-2026-10-23/fabricado/_scripts/g2_letterbox.py).

    python scripts/componer/letterbox.py <edit/> [--tramo T0 T1] [--ventana-y 430] [--ventana-alto 1100] [--crop-y N]
        [--difuminado 130|0] --cita "TEXTO" --fuente <ttf> [--cita-renglones auto|1|2|3] [--cita-pct 75]
        [--zoom T0 T1 F [seco|mantener]] ... [--ancla-y 0.70] [--barras blancas|negras]
        [--formato 1x1] [--fondo negro|blanco|desenfocado]

El cuadro YA COMPUESTO de `edit/av_nosubs.mp4` (a-roll + b-roll puestos) se recorta/encuadra en una VENTANA 1080×<alto> al centro
(`--ventana-y` = su borde de arriba en el video 1080x1920; `--crop-y` = de qué y del cuadro original sale la ventana, default 330:
cabeza con aire arriba; a escala 1,0, nunca se achica a la persona → `aroll_escala`), BARRAS arriba y abajo y el borde de la
ventana DIFUMINADO al color de la barra (`--difuminado` px, rampa^1,5; `0` = BARRAS LISAS, borde recto: 17-11, D10, sólo letterbox;
la rampa sale de `letterbox.degrade_ventana`, compartida). RECUADRO 1:1 y `--fondo negro|blanco|desenfocado` (17-11 tarde,
Leandro: «que sea 1x1 el recuadro sin barras» · «Las tres. Cada una es una variante»): MISMOS flags, geometría, crop-y medido,
columnas negras y fondo que letterbox.py (los importa: `args_ventana`, `resolver_formato`, `preparar_cuadro`, `ventana`,
`componer`, `brillo_con_contraste`); ver su docstring. La CITA queda FIJA en la barra de ARRIBA durante todo el tramo
(centro del hueco y=0↔ventana; el renglón más largo al `--cita-pct` % del ancho). `--cita-renglones auto` elige 1-3 renglones para que
el bloque entre en 60 % de la barra.
BARRAS (27-10, Leandro, reglas/FOUNDER-GRABACION-REAL.md § Formato LETTERBOX — PISA el «bordes negros» del 23-10): default
`--barras blancas` = barras BLANCAS + cita en letra NEGRA #1A1A1A, sin caja ni nube (contraste 17,4:1). `--barras negras` = lo de
antes, cuadro a cuadro: barras negras + cita blanca con sombreado nube (21:1). `_letterbox.json` guarda `barras` (lo leen
`sub_apilado.py` y `leyenda_legal.py` para poner en negro el texto que cae sobre una barra blanca).
ZOOM DENTRO DE LA VENTANA (`--zoom`, repetible): progresivo (ease coseno 1,00→F, vuelve SECO al final salvo `mantener`) o `seco`;
ancla = `--ancla-y` (fracción de la altura de la ventana, default 0,70: la cabeza crece hacia arriba) → las barras y la cita NO se
agrandan. Por eso el zoom del letterbox va AQUÍ y NO en `zoom_tramos.py` (que agrandaría el cuadro entero).
Orden (RECURSOS-EDICION § H2): después de build/b-roll/cards, ANTES de subs y textos eventuales. Copia previa
`edit/av_nosubs_preletterbox.mp4` (re-correr parte siempre de ella; un rebuild pisa av_nosubs → re-correr). Audio copiado, cuadros
iguales. Escribe `edit/_letterbox.json` (ventana, barras, centro de la barra de abajo = donde va el sub).
"""
import argparse
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from letterbox import (degrade_ventana, args_ventana, resolver_formato, sin_comillas, preparar_cuadro,  # noqa: E402
                       ventana, componer, brillo_con_contraste, FONDO_BRILLO, FONDO_SIGMA)
# 17-11: el borde ventana↔barra, el recuadro 1:1 y el fondo son UNO con letterbox.py (forma de cards_detras.py)

sys.stdout.reconfigure(encoding="utf-8")
W, H = 1080, 1920


def sonda(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate,nb_frames",
                        "-of", "json", str(v)], capture_output=True, text=True).stdout
    s = json.loads(r)["streams"][0]
    a, b = s["r_frame_rate"].split("/")
    return float(a) / float(b)


TINTA_NEGRA = (26, 26, 26, 255)   # #1A1A1A (paleta Mentra: negro = letra)


def cita_capa(texto, fuente, pct, barra_h, renglones, negra=False):
    """Devuelve RGBA con la cita y la altura de tinta. Renglones: 'auto' o N. `negra` = letra #1A1A1A sin nube (barra
    blanca); si no, letra blanca con sombreado nube (barra negra, lo de antes)."""
    objetivo = W * pct / 100.0
    pal = texto.split()

    def partir(n):
        if n == 1:
            return [texto]
        # reparto por palabras buscando equilibrar el largo en caracteres
        mejor, mejor_d = None, 1e9
        import itertools
        for cortes in itertools.combinations(range(1, len(pal)), n - 1):
            idx = (0,) + cortes + (len(pal),)
            ls = [" ".join(pal[idx[i]:idx[i + 1]]) for i in range(n)]
            d = max(len(x) for x in ls) - min(len(x) for x in ls)
            if d < mejor_d:
                mejor, mejor_d = ls, d
        return mejor or [texto]

    def armar(n):
        ls = partir(min(n, len(pal)))
        tam = 400
        while tam > 20:
            f = ImageFont.truetype(fuente, tam)
            if max(f.getlength(x) for x in ls) <= objetivo:
                break
            tam -= 1
        # el renglón más largo al pct % exacto: ajuste fino hacia arriba
        while True:
            f2 = ImageFont.truetype(fuente, tam + 1)
            if max(f2.getlength(x) for x in ls) <= objetivo:
                tam += 1
            else:
                break
        f = ImageFont.truetype(fuente, tam)
        return ls, f, tam

    if renglones == "auto":
        for n in (1, 2, 3):
            ls, f, tam = armar(n)
            alto = n * tam * 0.95
            if alto <= barra_h * 0.60 or n == 3:
                break
    else:
        ls, f, tam = armar(int(renglones))
    n = len(ls)
    inter = int(tam * 1.0)
    pad = int(tam * 0.5)
    ancho = int(max(f.getlength(x) for x in ls)) + 2 * pad
    alto = inter * n + 2 * pad
    base = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    sh = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    ds, db = ImageDraw.Draw(sh), ImageDraw.Draw(base)
    centros = []
    for i, x in enumerate(ls):
        bb = f.getbbox(x, anchor="ls")
        y_base = pad + i * inter + int(tam * 0.8)
        xx = (ancho - f.getlength(x)) / 2
        if not negra:
            ds.text((xx, y_base + 3), x, font=f, fill=(0, 0, 0, 230), anchor="ls", stroke_width=3, stroke_fill=(0, 0, 0, 230))
        db.text((xx, y_base), x, font=f, fill=TINTA_NEGRA if negra else (255, 255, 255, 255), anchor="ls")
        centros.append(y_base + (bb[1] + bb[3]) / 2)
    if negra:
        out = base
    else:
        nube = sh.filter(ImageFilter.GaussianBlur(max(3, tam // 14)))
        out = Image.alpha_composite(nube, base)
    # centro de la tinta (entre el tope del primer renglón y la base del último)
    tope = min(c for c in centros) - tam * 0.35
    fondo = max(c for c in centros) + tam * 0.35
    return np.array(out), (tope + fondo) / 2.0, tam, ls


def pegar(dst, capa, x, y):
    h, w = capa.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0:
        return
    c = capa[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = c[:, :, 3:4] / 255.0
    d = dst[y0:y1, x0:x1].astype(np.float32)
    dst[y0:y1, x0:x1] = (d * (1 - a) + c[:, :, :3] * a).astype(np.uint8)


def escala_en(t, zooms):
    for z in zooms:
        t0, t1, f, modo = z
        if t0 <= t < t1:
            if modo == "seco":
                return f
            p = (t - t0) / (t1 - t0)
            return 1.0 + (f - 1.0) * (0.5 - 0.5 * math.cos(math.pi * p))
    # 2.ª pasada: un progresivo `mantener` se queda en F hasta que otro tramo lo reemplace (el último que ya terminó)
    ult = None
    for z in zooms:
        if z[3] == "mantener" and t >= z[1]:
            ult = z
    return ult[2] if ult else 1.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit")
    ap.add_argument("--tramo", nargs=2, type=float, metavar=("T0", "T1"))
    args_ventana(ap)
    ap.add_argument("--cita", default="")
    ap.add_argument("--fuente", default="")
    ap.add_argument("--cita-renglones", default="auto")
    ap.add_argument("--cita-pct", type=float, default=75.0)
    ap.add_argument("--zoom", nargs="+", action="append", metavar="T0 T1 F [seco|mantener]")
    ap.add_argument("--ancla-y", type=float, default=0.70)
    a = resolver_formato(ap.parse_args())
    blancas = a.fondo == "blanco"
    if a.formato and a.cita.strip():
        a.cita = sin_comillas(a.cita)
    edit = Path(a.edit).resolve()
    av, pre = edit / "av_nosubs.mp4", edit / "av_nosubs_preletterbox.mp4"
    if (edit / "av_nosubs_sin_zoom.mp4").exists() and not pre.exists():
        sys.exit("ERROR: av_nosubs.mp4 ya tiene el zoom_tramos aplicado (av_nosubs_sin_zoom.mp4): el zoom de este formato va con --zoom "
                 "(dentro de la ventana). Restaurá sin_zoom -> av_nosubs, borrá sin_zoom y re-corré.")
    meta = edit / "_letterbox.json"
    mio = False  # ¿av_nosubs.mp4 es el que escribí yo la última vez (y no un rebuild)?
    if meta.exists() and pre.exists():
        try:
            mio = json.loads(meta.read_text(encoding="utf-8")).get("av_mtime_ns") == av.stat().st_mtime_ns
        except Exception:
            mio = False
    if not pre.exists() or not mio:
        if pre.exists():
            print("av_nosubs.mp4 cambió desde la última corrida (rebuild) -> copia previa renovada")
        shutil.copy2(av, pre)
        print("copia previa:", pre)
    WY, WH, G = a.ventana_y, a.ventana_alto, a.difuminado
    if WY + WH > H:
        sys.exit("ERROR: la ventana se sale del cuadro")
    if G < 0:
        sys.exit("ERROR: --difuminado va de 0 (barras lisas, borde recto) para arriba")
    zooms = []
    for z in a.zoom or []:
        modo = z[3] if len(z) > 3 else "prog"
        zooms.append((float(z[0]), float(z[1]), float(z[2]), modo))
    fps = sonda(pre)
    cap = cv2.VideoCapture(str(pre))
    n_tot = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    t0, t1 = (a.tramo if a.tramo else (0.0, 1e9))
    # 1:1 / desenfocado: crop-y medido, columnas negras, escala base (sin flags nuevos: 0, 1.0, {})
    lados, s0, extra = preparar_cuadro(a, edit, pre, t0, min(t1, n_tot / fps))
    # cita
    if a.cita.strip():
        capa, cen_tinta, tam, lineas = cita_capa(a.cita, a.fuente, a.cita_pct, WY, a.cita_renglones, negra=blancas)
    else:  # H69 ad6 (28-10): SIN cita fija (los eventuales van aparte, overlay_alfa)
        capa, cen_tinta, tam, lineas = np.zeros((2, 2, 4), np.uint8), 1.0, 0, [""]
    cx = (W - capa.shape[1]) // 2
    cy = int(round(WY / 2.0 - cen_tinta))  # centro de la tinta = centro del hueco 0 <-> ventana
    # degradé de la ventana (G = 0 → barras lisas)
    grad = degrade_ventana(WH, G)
    ay = WH * a.ancla_y
    brillo = FONDO_BRILLO
    if a.fondo == "desenfocado":
        c_med = None
        if tam:   # con cita: el brillo baja hasta que el titular mida ≥ 4,5
            brillo, c_med = brillo_con_contraste(pre, t0, min(t1, n_tot / fps), capa, cx, cy, WY, WH, grad, ay, a.crop_y, s0, lados)
        extra.update({"fondo_sigma_px": FONDO_SIGMA, "fondo_brillo": brillo,
                      "contraste_medido": round(c_med, 2) if c_med is not None else None})
    tmp = av.with_suffix(".tmp_lb.mp4")
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", f"{fps}", "-i", "-",
                            "-i", str(pre), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "14", "-preset", "medium",
                            "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", str(tmp)], stdin=subprocess.PIPE)
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        t = i / fps
        if t0 <= t < t1:
            win = ventana(fr, escala_en(t, zooms) * s0, a.crop_y, ay, WH)
            out = componer(fr, win, WY, WH, grad, a.fondo, brillo, lados)
            pegar(out, capa, cx, cy)
        else:
            out = fr
        enc.stdin.write(out.tobytes())
        i += 1
    cap.release()
    enc.stdin.close()
    if enc.wait() != 0:
        sys.exit("ERROR: ffmpeg falló")
    shutil.move(str(tmp), str(av))
    info = {"av_mtime_ns": av.stat().st_mtime_ns,"tramo": [t0, min(t1, i / fps)], "ventana_y": WY, "ventana_alto": WH, "crop_y": a.crop_y, "difuminado": G,
            "barra_arriba": [0, WY], "barra_abajo": [WY + WH, H], "centro_barra_abajo": (WY + WH + H) / 2,
            "cita": a.cita, "cita_lineas": lineas, "cita_px": tam, "cita_y_centro": WY / 2, "cita_ancho_pct": (round(100 * max(
                ImageFont.truetype(a.fuente, tam).getlength(x) for x in lineas) / W, 1) if tam else 0), "zooms": zooms,
            "barras": a.barras, "cita_color": "#1A1A1A" if blancas else "#FFFFFF",
            "contraste": "17,4:1 (#1A1A1A/blanco)" if blancas else "21:1 (blanco/negro)"}
    if a.nuevo:   # 17-11: sólo con --formato/--fondo (sin ellos el json queda idéntico a antes)
        info.update({"formato": a.formato, "fondo": a.fondo, **extra})
        if a.fondo == "desenfocado":
            c_med = extra.get("contraste_medido")
            info["contraste"] = (f"{c_med:.1f}:1 medido (blanco con nube / desenfocado ×{brillo})".replace(".", ",", 1)
                                 if c_med is not None else ("sin cita" if not tam else "no medible"))
    (edit / "_letterbox.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK -> {av} · {i} cuadros · barras {a.barras} · cita {tam}px {info['cita_color']} {len(lineas)} renglón(es) al "
          f"{info['cita_ancho_pct']} % · centro barra abajo y={info['centro_barra_abajo']}")


if __name__ == "__main__":
    main()
