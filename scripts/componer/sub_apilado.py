# -*- coding: utf-8 -*-
"""sub_apilado.py — SUB APILADO de 4 roles del LETTERBOX (25-10 noche, Leandro; ref v14, analisis/refs-edicion-2026-10-23/fabricado/LETTERBOX/FICHA.md).

    .venv-voz/Scripts/python.exe scripts/componer/sub_apilado.py <video_in> <video_out> --json spec.json

Quema sobre `video_in` (el cuadro 1080x1920 YA con letterbox) 3-4 renglones que se APILAN con la voz, uno por ROL, SECOS (aparecen de
golpe en el cuadro de su palabra), y el bloque se VACÍA en `t1` (corte de plano). Audio copiado, cuadros iguales.
ROLES (tamaños de la FICHA; `escala` los multiplica):
    A conector/sujeto  Montserrat SemiBold 74 BLANCO      B verbo  Poppins Regular 58 DORADO #C8941E
    C matiz            Times Bold Italic 80 BLANCO        D remate Anton 116 MAYÚSCULA DORADO #C8941E (anticipa 2-10 cuadros a su palabra: ponele `t` ya adelantado)
SOMBREADO = NUBE de la casa (la de texto_pantalla.py, commit beb9448: 2 capas dilatada+gauss, offset abajo-derecha, SIN contorno ni sombra dura).
POSICIÓN: al COSTADO (`lado` izquierda|derecha = el de más aire, alineado a ese borde con `margen` px, escalonado en x por rol como la ref:
A+60 · B+195 · C+48 · D+0 desde el borde), NUNCA centrado; el bloque se alinea por ABAJO a `bottom` (default 1500, arriba de la barra negra
inferior); `y_top` por bloque lo pisa. La posición de cada renglón es fija durante todo el bloque (no se corre cuando entra el siguiente).
spec.json:
  {"lado":"derecha","margen":70,"bottom":1500,"gap":14,"escala":1.0,"min_top":1260,
   "bloques":[{"t0":3.97,"t1":6.52,"filas":[{"rol":"A","texto":"te entiendo.","t":3.97}, …], "y_top":null,"bottom":null,"min_top":null}]}
Escribe <video_out dir>/_sub_apilado.json con las cajas (x0,y0,x1,y1 de la tinta) de cada renglón y avisa si un bloque queda con el tope
por encima de `min_top` (tapa mentón/cuello). Nunca más de 4 renglones por bloque.
BARRAS BLANCAS (27-10, Leandro, reglas/FOUNDER-GRABACION-REAL.md § Formato LETTERBOX: «todo texto que caiga SOBRE una barra blanca va en
negro»): `--barras auto` (default) lee `_letterbox.json` (junto a <video_in> o en la carpeta de arriba): si dice `"barras": "blancas"`,
el renglón cuyo centro de tinta cae sobre ≥ 50 % de blanco (la barra o la mitad de afuera del difuminado) va en letra NEGRA #1A1A1A,
sin nube; el resto sigue con su color de rol. Sin json o con barras negras = lo de antes. `--barras blancas` lo fuerza (geometría del
json o 430/1100/130) · `--barras negras` = lo de antes siempre, cuadro a cuadro.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt, gaussian_filter, shift as _shift

sys.stdout.reconfigure(encoding="utf-8")
EDIC = Path(__file__).resolve().parents[2]
FONTS = EDIC / "fonts"
W, H = 1080, 1920
DORADO = (200, 148, 30)
BLANCO = (255, 255, 255)
# rol: (archivo, tamaño, color, desplazamiento x desde el borde, mayúscula)
ROLES = {
    "A": (FONTS / "Montserrat" / "static" / "Montserrat-SemiBold.ttf", 74, BLANCO, 60, False),
    "B": (FONTS / "Poppins" / "Poppins-Regular.ttf", 58, DORADO, 195, False),
    "C": (Path("C:/Windows/Fonts/timesbi.ttf"), 80, BLANCO, 48, False),
    "D": (FONTS / "Anton" / "Anton-Regular.ttf", 116, DORADO, 0, True),
}
# NUBE de texto_pantalla.py (beb9448): (dilatación, σ, A) × fs, offset × fs
NUBE_REF = ((0.150, 0.105, 0.74), (0.027, 0.040, 0.45))
NUBE_DX, NUBE_DY, NUBE_MARGEN_FS = 0.047, 0.046, 0.65


NEGRA = (26, 26, 26)   # #1A1A1A: letra sobre barra blanca (paleta Mentra: negro = letra)


def capa_nube(texto, rol, escala, negra=False):
    ruta, tam, col, dx, mayus = ROLES[rol]
    fs = max(8, round(tam * escala))
    f = ImageFont.truetype(str(ruta), fs)
    txt = texto.upper() if mayus else texto
    bb = f.getbbox(txt, anchor="ls")                     # (x0, y0, x1, y1) respecto de la línea base
    m = round(fs * NUBE_MARGEN_FS)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    im = Image.new("RGBA", (w + 2 * m, h + 2 * m), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((m - bb[0], m - bb[1]), txt, font=f, fill=(NEGRA if negra else col) + (255,), anchor="ls")
    if negra:                                            # sobre barra blanca: letra negra sola, sin nube
        return np.asarray(im, np.float32), m, w, h, dx
    al = np.asarray(im.split()[3], np.float32) / 255.0
    dist = distance_transform_edt(al < 0.5)
    sh = np.zeros_like(al)
    for dil, sig, A in NUBE_REF:
        mk = np.clip(dil * fs + 0.5 - dist, 0, 1)
        mk = _shift(mk, (NUBE_DY * fs, NUBE_DX * fs), order=1, mode="constant")
        sh = 1 - (1 - sh) * (1 - np.clip(gaussian_filter(mk, sig * fs) * A, 0, 1))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    lay.putalpha(Image.fromarray(np.clip(sh * 255, 0, 255).astype(np.uint8)))
    out = np.asarray(Image.alpha_composite(lay, im), np.float32)
    return out, m, w, h, dx


def peso_barra(y, geo):
    """fracción de BARRA (0 = video, 1 = barra) del fondo en la fila y del letterbox (ventana_y, ventana_alto, difuminado)"""
    wy, wh, g = geo
    if y < wy or y >= wy + wh: return 1.0
    d = min(y - wy, wy + wh - y)
    return 1.0 - min(1.0, d / g) ** 1.5 if g > 0 else 0.0


def geometria_barras(entrada, modo):
    """-> (ventana_y, ventana_alto, difuminado) si hay que poner en negro lo que cae sobre barra BLANCA; si no, None"""
    if modo == "negras": return None
    lb = next((p for p in (Path(entrada).parent / "_letterbox.json", Path(entrada).parent.parent / "_letterbox.json")
               if p.exists()), None)
    d = json.loads(lb.read_text(encoding="utf-8")) if lb else {}
    if modo == "auto" and d.get("barras") != "blancas": return None
    return (d.get("ventana_y", 430), d.get("ventana_alto", 1100), d.get("difuminado", 130))


def planear(spec, escala, geo=None):
    """-> bloques con filas ya colocadas: cada fila trae capa, x, y (esquina de la capa) y caja de tinta. Con `geo` (barras
    BLANCAS), la fila cuyo centro de tinta cae sobre ≥ 50 % de barra se re-pinta en negro #1A1A1A sin nube."""
    lado, margen = spec.get("lado", "derecha"), spec.get("margen", 70)
    gap = spec.get("gap", 14)
    avisos, bloques = [], []
    for bi, b in enumerate(spec["bloques"]):
        if len(b["filas"]) > 4:
            sys.exit(f"ERROR: el bloque {bi + 1} tiene {len(b['filas'])} renglones (máximo 4)")
        caps = [capa_nube(f["texto"], f["rol"], escala) for f in b["filas"]]
        alto_total = sum(c[3] for c in caps) + gap * (len(caps) - 1)
        bottom = b.get("bottom") or spec.get("bottom", 1500)
        top = b.get("y_top") or (bottom - alto_total)
        mt = b.get("min_top") or spec.get("min_top")
        if mt and top < mt:
            avisos.append(f"bloque {bi + 1} ({b['t0']}-{b['t1']}): tope y={top:.0f} < min_top {mt} (tapa mentón/cuello) — bajá `bottom`, `escala` o `gap`")
        y = top
        filas = []
        for f, (img, m, w, h, dx) in zip(b["filas"], caps):
            ancho_ok = W - 2 * margen
            off = min(dx, max(0, ancho_ok - w))
            x_tinta = (W - margen - off - w) if lado == "derecha" else (margen + off)
            if lado == "derecha":
                x_tinta = max(margen, x_tinta)
            negra = geo is not None and peso_barra(y + h / 2, geo) >= 0.5
            if negra:
                img = capa_nube(f["texto"], f["rol"], escala, negra=True)[0]
            filas.append({"rol": f["rol"], "texto": f["texto"], "t": f["t"], "img": img, "cx": int(round(x_tinta - m)), "cy": int(round(y - m)),
                          "caja": [int(x_tinta), int(round(y)), int(x_tinta + w), int(round(y + h))],
                          "color": "#1A1A1A (sobre barra blanca)" if negra else "rol"})
            y += h + gap
        bloques.append({"t0": b["t0"], "t1": b["t1"], "filas": filas, "top": round(top), "bottom": round(y - gap)})
    return bloques, avisos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("--json", required=True)
    ap.add_argument("--barras", choices=("auto", "blancas", "negras"), default="auto",
                    help="auto (default) = lo que diga _letterbox.json · negras = lo de antes siempre")
    a = ap.parse_args()
    spec = json.loads(Path(a.json).read_text(encoding="utf-8"))
    escala = spec.get("escala", 1.0)
    geo = geometria_barras(a.entrada, a.barras)
    bloques, avisos = planear(spec, escala, geo)
    n_neg = sum(f["color"] != "rol" for b in bloques for f in b["filas"])
    if geo:
        print(f"  barras BLANCAS (ventana {geo[0]}-{geo[0] + geo[1]}, difuminado {geo[2]}): {n_neg} renglón(es) en negro #1A1A1A"
              + (f" — caen sobre el difuminado blanco; la regla pide el sub POR ENCIMA del difuminado: `bottom` ≤ "
                 f"{geo[0] + geo[1] - geo[2]} los deja con su color de rol" if n_neg else ""))
    for v in avisos:
        print("  !!", v)
    src = Path(a.entrada)
    cap = cv2.VideoCapture(str(src))
    fps = cap.get(cv2.CAP_PROP_FPS)
    dst = Path(a.salida)
    tmp = dst.with_suffix(".tmp_ap.mp4")
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", f"{fps}", "-i", "-",
                            "-i", str(src), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "14", "-preset", "medium",
                            "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", str(tmp)], stdin=subprocess.PIPE)
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        t = i / fps + 1e-6
        for b in bloques:
            if b["t0"] <= t < b["t1"]:
                for f in b["filas"]:
                    if t >= f["t"]:
                        img = f["img"]
                        pegar_rgba(fr, img, f["cx"], f["cy"])
        enc.stdin.write(fr.tobytes())
        i += 1
    cap.release()
    enc.stdin.close()
    if enc.wait() != 0:
        sys.exit("ERROR: ffmpeg falló")
    dst.parent.mkdir(parents=True, exist_ok=True)
    Path(tmp).replace(dst)
    info = [{"t0": b["t0"], "t1": b["t1"], "top": b["top"], "bottom": b["bottom"],
             "filas": [{k: f[k] for k in ("rol", "texto", "t", "caja", "color")} for f in b["filas"]]} for b in bloques]
    (dst.parent / "_sub_apilado.json").write_text(json.dumps({"lado": spec.get("lado", "derecha"), "bloques": info, "avisos": avisos},
                                                             ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK -> {dst} · {i} cuadros · {len(bloques)} bloques · avisos {len(avisos)}")


def pegar_rgba(fr, rgba, x, y):
    h, w = rgba.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x0 >= x1 or y0 >= y1:
        return
    sub = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    al = sub[:, :, 3:4] / 255.0
    reg = fr[y0:y1, x0:x1].astype(np.float32)
    fr[y0:y1, x0:x1] = np.clip(reg * (1 - al) + sub[:, :, [2, 1, 0]] * al, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    main()
