# -*- coding: utf-8 -*-
"""letterbox.py — formato LETTERBOX por tramo (25-10, de analisis/refs-edicion-2026-10-23/fabricado/_scripts/g2_letterbox.py).

    python scripts/componer/letterbox.py <edit/> [--tramo T0 T1] [--ventana-y 430] [--ventana-alto 1100] [--crop-y N]
        [--difuminado 130|0] --cita "TEXTO" --fuente <ttf> [--cita-renglones auto|1|2|3] [--cita-pct 75]
        [--zoom T0 T1 F [seco|mantener]] ... [--ancla-y 0.70] [--barras blancas|negras]

El cuadro YA COMPUESTO de `edit/av_nosubs.mp4` (a-roll + b-roll puestos) se recorta/encuadra en una VENTANA 1080×<alto> al centro
(`--ventana-y` = su borde de arriba en el video 1080x1920; `--crop-y` = de qué y del cuadro original sale la ventana, default 330:
cabeza con aire arriba; a escala 1,0, nunca se achica a la persona → `aroll_escala`), BARRAS arriba y abajo y el borde de la
ventana DIFUMINADO al color de la barra (`--difuminado` px, rampa^1,5). `--difuminado 0` = BARRAS LISAS: borde recto ventana↔barra,
sin degradé (17-11, Leandro D10 / XCEPTION 26: SÓLO el letterbox; el split 50/50 y el collage siguen con degradé obligatorio,
gate `costura_degrade`). La CITA queda FIJA en la barra de ARRIBA durante todo el tramo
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


def degrade_ventana(alto, g):
    """Columna (alto, 1) float32 = opacidad de la ventana: rampa^1,5 de `g` px arriba y abajo hacia el color de la barra.
    `g` = 0 → todo 1 = borde RECTO (barras lisas). 17-11: antes, con 0, `grad[-0:]` era la columna ENTERA y se le asignaba
    una rampa vacía → ValueError. Consumidores: letterbox.py y letterbox_sin_cita.py (lo importa). Con g > 0, idéntico a antes."""
    grad = np.ones((alto, 1), np.float32)
    if g > 0:
        ramp = np.linspace(0, 1, g) ** 1.5
        grad[:g, 0] = ramp
        grad[-g:, 0] = ramp[::-1]
    return grad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit")
    ap.add_argument("--tramo", nargs=2, type=float, metavar=("T0", "T1"))
    ap.add_argument("--ventana-y", type=int, default=430)
    ap.add_argument("--ventana-alto", type=int, default=1100)
    ap.add_argument("--crop-y", type=int, default=330)
    ap.add_argument("--difuminado", type=int, default=130,
                    help="px del degradé ventana→barra (rampa^1,5) · 0 = barras LISAS, borde recto (17-11, D10: sólo letterbox)")
    ap.add_argument("--cita", required=True)
    ap.add_argument("--fuente", required=True)
    ap.add_argument("--cita-renglones", default="auto")
    ap.add_argument("--cita-pct", type=float, default=75.0)
    ap.add_argument("--zoom", nargs="+", action="append", metavar="T0 T1 F [seco|mantener]")
    ap.add_argument("--ancla-y", type=float, default=0.70)
    ap.add_argument("--barras", choices=("blancas", "negras"), default="blancas",
                    help="blancas (default, 27-10) = barras blancas + cita negra #1A1A1A sin caja · negras = lo de antes")
    a = ap.parse_args()
    blancas = a.barras == "blancas"
    fondo = 255.0 if blancas else 0.0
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
    # cita
    capa, cen_tinta, tam, lineas = cita_capa(a.cita, a.fuente, a.cita_pct, WY, a.cita_renglones, negra=blancas)
    cx = (W - capa.shape[1]) // 2
    cy = int(round(WY / 2.0 - cen_tinta))  # centro de la tinta = centro del hueco 0 <-> ventana
    # degradé de la ventana (G = 0 → barras lisas)
    grad = degrade_ventana(WH, G)
    ay = WH * a.ancla_y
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
            s = escala_en(t, zooms)
            M = np.float32([[s, 0, W / 2 - s * W / 2], [0, s, ay - s * (a.crop_y + ay)]])
            win = cv2.warpAffine(fr, M, (W, WH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            if blancas:      # barra blanca y el borde de la ventana difuminado a BLANCO
                out = np.full((H, W, 3), 255, np.uint8)
                g3 = grad[:, :, None]
                out[WY:WY + WH] = (win.astype(np.float32) * g3 + fondo * (1 - g3)).astype(np.uint8)
            else:            # lo de antes, cuadro a cuadro
                out = np.zeros((H, W, 3), np.uint8)
                out[WY:WY + WH] = (win.astype(np.float32) * grad[:, :, None]).astype(np.uint8)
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
            "cita": a.cita, "cita_lineas": lineas, "cita_px": tam, "cita_y_centro": WY / 2, "cita_ancho_pct": round(100 * max(
                ImageFont.truetype(a.fuente, tam).getlength(x) for x in lineas) / W, 1), "zooms": zooms,
            "barras": a.barras, "cita_color": "#1A1A1A" if blancas else "#FFFFFF",
            "contraste": "17,4:1 (#1A1A1A/blanco)" if blancas else "21:1 (blanco/negro)"}
    (edit / "_letterbox.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK -> {av} · {i} cuadros · barras {a.barras} · cita {tam}px {info['cita_color']} {len(lineas)} renglón(es) al "
          f"{info['cita_ancho_pct']} % · centro barra abajo y={info['centro_barra_abajo']}")


if __name__ == "__main__":
    main()
