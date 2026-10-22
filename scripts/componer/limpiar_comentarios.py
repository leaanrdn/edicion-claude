# -*- coding: utf-8 -*-
"""limpiar_comentarios.py — cards de comentario SIN FONDO (Leandro 20-10).

Para cada imagen de Downloads/comments/ (png/jpg/jpeg, sin subcarpetas) escribe
comments/_sin_fondo/<mismo nombre>.png = PNG RGBA recortado JUSTO a la casilla (caja clara redondeada
con avatar + texto), todo lo de afuera transparente (damero, marco/contorno negro, fondo liso).
Lo que no se resuelve con seguridad se lista DUDOSA y NO se escribe.

    python scripts/componer/limpiar_comentarios.py [--solo <nombre|parte>] [--forzar] [--dir <carpeta>]

Importable:  from limpiar_comentarios import ruta_limpia
    ruta_limpia(path) -> Path de la versión sin fondo (la genera al vuelo si falta; si es DUDOSA devuelve el original).
Método: píxeles claros (min canal >= 205, alfa > 128) -> apertura (borra cuadritos blancos del damero) ->
mayor componente -> rellenar agujeros (texto, avatar) -> reconstruir esquinas -> alfa antialias x4.
"""
import sys
import argparse
from pathlib import Path

try:
    import cv2
    import numpy as np
except ImportError:  # intérprete sin cv2: ruta_limpia() sólo devuelve lo ya generado (correr con Python312 para generar)
    cv2 = np = None

COMMENTS = Path(r"C:\Users\user\Downloads\comments")
EXT = {".png", ".jpg", ".jpeg"}


def _mask_card(rgba):
    """Devuelve (mask uint8 0/255 del tamaño de la imagen, motivo_dudoso|None)."""
    h, w = rgba.shape[:2]
    rgb, a = rgba[..., :3], rgba[..., 3]
    opaco = a > 128
    light = (rgb.min(axis=2) >= 205) & opaco
    k = max(7, min(h, w) // 22)
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    op = cv2.morphologyEx(light.astype(np.uint8) * 255, cv2.MORPH_OPEN, ker)
    n, lab, st, _ = cv2.connectedComponentsWithStats(op, connectivity=4)
    if n < 2:
        return None, "sin caja clara"
    i = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    comp = (lab == i).astype(np.uint8) * 255
    # rellenar agujeros (texto, avatar)
    ff = comp.copy()
    pad = cv2.copyMakeBorder(ff, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0)
    m2 = np.zeros((pad.shape[0] + 2, pad.shape[1] + 2), np.uint8)
    cv2.floodFill(pad, m2, (0, 0), 255)
    holes = cv2.bitwise_not(pad)[1:-1, 1:-1]
    filled = cv2.bitwise_or(comp, holes)
    # reconstruir esquinas: lo claro original a <= k/2 px de la caja abierta
    dil = cv2.dilate(filled, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k + 1, k + 1)))
    rec = cv2.bitwise_and(dil, light.astype(np.uint8) * 255)
    filled = cv2.bitwise_or(filled, rec)
    filled = cv2.morphologyEx(filled, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    # cortar flecos finos (cuadritos claros del damero pegados al borde, filas de 1-3 px)
    filled = cv2.morphologyEx(filled, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(filled, connectivity=4)
    if n2 > 2:
        filled = (lab2 == 1 + int(np.argmax(st2[1:, cv2.CC_STAT_AREA]))).astype(np.uint8) * 255
    # sólo la caja: nada que no sea claro-rellenado
    ys, xs = np.where(filled > 0)
    bw, bh = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
    area = (filled > 0).sum()
    if area < 0.55 * bw * bh:
        return None, f"forma poco compacta ({area / (bw * bh):.2f})"
    if bw * bh > 0.985 * h * w:
        return None, "la caja ocupa toda la imagen (sin fondo que separar o fondo claro)"
    if bw < 0.45 * w or bh < 0.25 * h:
        return None, f"caja chica vs imagen ({bw}x{bh} de {w}x{h})"
    return filled, None


def _mask_llena(rgba):
    """La imagen ES la card (la caja llena el cuadro): (a) RGBA con esquinas transparentes -> el alfa manda;
    (b) captura rectangular opaca cuyo anillo de 3 px es claro y liso (sin damero ni marco negro) -> tal cual."""
    h, w = rgba.shape[:2]
    a = rgba[..., 3]
    if (a < 128).mean() > 0.0005:
        m = (a > 128).astype(np.uint8) * 255
        n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
        i = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        comp = (lab == i).astype(np.uint8) * 255
        pad = cv2.copyMakeBorder(comp, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0)
        m2 = np.zeros((pad.shape[0] + 2, pad.shape[1] + 2), np.uint8)
        cv2.floodFill(pad, m2, (0, 0), 255)
        comp = cv2.bitwise_or(comp, cv2.bitwise_not(pad)[1:-1, 1:-1])
        # sin contorno oscuro: el anillo opaco exterior no puede ser casi negro
        ring = cv2.subtract(comp, cv2.erode(comp, np.ones((5, 5), np.uint8))) > 0
        lum = rgba[..., :3].mean(axis=2)
        if (lum[ring] < 90).mean() > 0.10:
            return None, "contorno oscuro en el borde de la card"
        return comp, None
    ring = np.zeros((h, w), bool)
    ring[:3, :] = ring[-3:, :] = True
    ring[:, :3] = ring[:, -3:] = True
    lum = rgba[..., :3].mean(axis=2)
    if (lum[ring] < 90).mean() > 0.02 or lum[ring].mean() < 150:
        return None, "captura rectangular con borde oscuro/damero"
    return np.full((h, w), 255, np.uint8), None


def limpiar(src, dst, forzar=False):
    """-> (estado, nota). estado in OK / YA / DUDOSA."""
    src, dst = Path(src), Path(dst)
    if dst.exists() and not forzar and dst.stat().st_mtime >= src.stat().st_mtime:
        return "YA", ""
    data = np.fromfile(str(src), np.uint8)
    im = cv2.imdecode(data, cv2.IMREAD_UNCHANGED)
    if im is None:
        return "DUDOSA", "no abre"
    if im.ndim == 2:
        im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGRA)
    elif im.shape[2] == 3:
        im = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA)
    rgba = cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA)
    mask, why = _mask_card(rgba)
    if mask is None and why.startswith("la caja ocupa"):
        mask, why = _mask_llena(rgba)
    if mask is None:
        return "DUDOSA", why
    # alfa suave: máscara x4 -> blur -> bajar
    ys, xs = np.where(mask > 0)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    soft = cv2.GaussianBlur(mask, (0, 0), 0.9).astype(np.float32) / 255.0
    # erosión de 1 px para no arrastrar el borde oscuro del contorno
    er = cv2.erode(mask, np.ones((5, 5), np.uint8))  # 2 px: quita el anillo gris del JPEG en el borde
    soft = np.minimum(soft, cv2.GaussianBlur(er, (0, 0), 0.9).astype(np.float32) / 255.0 * 1.0 + (er > 0))
    soft = np.clip(soft, 0, 1)
    out = rgba.copy()
    out[..., 3] = (soft * (rgba[..., 3] / 255.0) * 255).astype(np.uint8)
    out = out[y0:y1, x0:x1]
    dst.parent.mkdir(parents=True, exist_ok=True)
    ok, buf = cv2.imencode(".png", cv2.cvtColor(out, cv2.COLOR_RGBA2BGRA))
    buf.tofile(str(dst))
    return "OK", f"{im.shape[1]}x{im.shape[0]} -> {x1 - x0}x{y1 - y0}"


def ruta_limpia(path):
    """Versión sin fondo de una card de comments/ (la genera si falta). Si no es de comments/ o es DUDOSA -> original."""
    p = Path(path)
    if p.parent.name == "_sin_fondo":
        return p
    if p.parent.resolve() != COMMENTS.resolve() or p.suffix.lower() not in EXT:
        return p
    dst = COMMENTS / "_sin_fondo" / (p.stem + ".png")
    if cv2 is None:
        return dst if dst.exists() else p
    est, _ = limpiar(p, dst)
    return dst if dst.exists() else p


def cargar_card(c):
    """(PIL RGBA, limpia:bool) de una card de cards.json ({"fuente","crop"?}). Si la fuente es de comments/ -> su versión
    sin fondo COMPLETA (el crop se ignora: ya está recortada a la casilla); si no -> original (+crop) opaco."""
    from PIL import Image
    p = Path(c["fuente"])
    q = ruta_limpia(p)
    if q != p:
        return Image.open(q).convert("RGBA"), True
    im = Image.open(p).convert("RGBA")   # 20-10: NO descartar el alfa (convert("RGB") pintaba de negro lo transparente)
    if c.get("crop"):
        x, y, w, h = c["crop"]
        im = im.crop((x, y, x + w, y + h))
    transp = sum(im.getchannel("A").histogram()[:128])
    tiene_alfa = transp > 0.0005 * im.width * im.height
    return im, tiene_alfa   # con transparencia real, la forma es su alfa (como una card limpia)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo")
    ap.add_argument("--forzar", action="store_true")
    ap.add_argument("--dir", default=str(COMMENTS))
    a = ap.parse_args()
    d = Path(a.dir)
    cnt = {"OK": 0, "YA": 0, "DUDOSA": 0}
    for f in sorted(d.iterdir()):
        if not f.is_file() or f.suffix.lower() not in EXT:
            continue
        if a.solo and a.solo.lower() not in f.name.lower():
            continue
        est, nota = limpiar(f, d / "_sin_fondo" / (f.stem + ".png"), a.forzar)
        cnt[est] += 1
        if est != "YA":
            print(f"{est:7s} {f.name} · {nota}")
    print(cnt)


if __name__ == "__main__":
    main()
