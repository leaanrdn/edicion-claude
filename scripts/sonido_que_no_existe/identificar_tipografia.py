"""Identifica la tipografía de una IMAGEN de texto comparando contra fuentes locales (forma de las letras).

Separa las palabras por COLOR (blanco / acento cálido), renderiza cada candidata (archivo × peso ×
espaciado), la lleva a la misma altura y mide la coincidencia (IoU) + el error de proporción.

Uso:
  .venv-voz/Scripts/python.exe scripts/sonido_que_no_existe/identificar_tipografia.py <imagen> "<palabra blanca>" "<palabra acento>" [--top N] [--muestra salida.png]
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

F = Path(__file__).resolve().parents[2] / "fonts"

ESTATICAS = [
    "Poppins/Poppins-SemiBold.ttf", "Poppins/Poppins-Bold.ttf", "Poppins/Poppins-ExtraBold.ttf", "Poppins/Poppins-Black.ttf",
    "gotham-similar-fonts/Montserrat/static/Montserrat-Bold.ttf", "gotham-similar-fonts/Montserrat/static/Montserrat-ExtraBold.ttf",
    "gotham-similar-fonts/Montserrat/static/Montserrat-Black.ttf",
    "Gotham/Gotham/Gotham Bold/Gotham Bold.otf", "Gotham/Gotham/Gotham Black/Gotham Black.otf",
    "gotham-similar-fonts/metropolis/Metropolis-Bold.otf", "gotham-similar-fonts/metropolis/Metropolis-ExtraBold.otf",
    "gotham-similar-fonts/metropolis/Metropolis-Black.otf", "gotham-similar-fonts/homepage baukasten/Homepagebaukasten Bold.ttf",
    "Roboto/static/Roboto-Black.ttf", "Roboto/static/Roboto-ExtraBold.ttf",
]
PESOS = [600, 700, 800, 900]


def candidatas():
    for r in ESTATICAS:
        p = F / r
        if p.exists():
            yield p.stem, p, None
    vistos = set()
    for p in sorted((F / "_candidatas2").glob("*")) + sorted((F / "_candidatas").glob("*wght*")):
        nombre = p.name.split("%5B")[0].split("[")[0].split(".")[0]
        if nombre in vistos:
            continue
        vistos.add(nombre)
        if "wght" in p.name or "Variable" in p.name:
            for w in PESOS:
                yield f"{nombre} {w}", p, w
        else:
            yield nombre, p, None


def mascaras(im):
    a = np.asarray(im.convert("RGBA")).astype(int)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    blanco = (np.minimum(np.minimum(r, g), b) > 170) & (np.ptp(a[..., :3], axis=2) < 45) & (al > 0)
    calido = (r > 170) & (r - b > 45) & (g > 110) & (al > 0)
    return blanco, calido


def recorte(m):
    filas, cols = np.where(m.any(1))[0], np.where(m.any(0))[0]
    return m[filas[0]:filas[-1] + 1, cols[0]:cols[-1] + 1]


def banda_principal(m):
    """Se queda con la franja horizontal de filas con más tinta (descarta manchas sueltas arriba/abajo)."""
    filas = m.sum(1) > 0
    mejor, ini, run = (0, 0, 0), None, 0
    for i, f in enumerate(list(filas) + [False]):
        if f and ini is None:
            ini = i
        if not f and ini is not None:
            tinta = m[ini:i].sum()
            if tinta > mejor[0]:
                mejor = (tinta, ini, i)
            ini = None
    out = np.zeros_like(m)
    out[mejor[1]:mejor[2]] = m[mejor[1]:mejor[2]]
    return out


def render(path, peso, palabra, track, size=160):
    font = ImageFont.truetype(str(path), size)
    if peso:
        # sólo el eje de PESO; el resto (opsz, wdth, …) en su valor por defecto
        try:
            axes = font.get_variation_axes()
            vals = []
            for ax in axes:
                nom = ax.get("name")
                nom = nom.decode() if isinstance(nom, bytes) else str(nom)
                es_peso = nom.lower() == "weight"
                v = peso if es_peso else ax.get("default")
                vals.append(min(max(v, ax.get("minimum")), ax.get("maximum")))
            font.set_variation_by_axes(vals)
        except Exception:
            return None
    im = Image.new("L", (int(size * len(palabra) * 1.2), int(size * 1.6)), 0)
    d = ImageDraw.Draw(im)
    x = 10
    for i, c in enumerate(palabra):
        d.text((x, 10), c, font=font, fill=255)
        sig = palabra[i + 1] if i + 1 < len(palabra) else ""
        x += (font.getlength(c + sig) - font.getlength(sig)) + track * size
    return recorte(np.asarray(im) > 127)


def puntaje(ref, cand):
    h, w = ref.shape
    hc, wc = cand.shape
    prop = abs(np.log((wc / hc) / (w / h)))
    c = np.asarray(Image.fromarray(cand.astype(np.uint8) * 255).resize((w, h), Image.LANCZOS)) > 127
    iou = (ref & c).sum() / max(1, (ref | c).sum())
    return iou * np.exp(-4 * prop), iou, prop


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("imagen")
    ap.add_argument("blanca")
    ap.add_argument("acento")
    ap.add_argument("--top", type=int, default=12)
    ap.add_argument("--muestra")
    a = ap.parse_args()
    bl, ca = mascaras(Image.open(a.imagen))
    refs = {a.blanca: recorte(banda_principal(bl)), a.acento: recorte(banda_principal(ca))}
    for k, r in refs.items():
        print(f"ref «{k}»: {r.shape[1]}x{r.shape[0]} px")
    filas = []
    for nombre, path, peso in candidatas():
        tot, det = 0, []
        for palabra, ref in refs.items():
            mejor = (0, 0, 0, 0)
            for t in np.arange(-0.10, 0.041, 0.01):
                c = render(path, peso, palabra, t)
                if c is None:
                    break
                s, iou, prop = puntaje(ref, c)
                if s > mejor[0]:
                    mejor = (s, iou, prop, t)
            tot += mejor[0]
            det.append(mejor)
        filas.append((tot / len(refs), nombre, path, peso, det))
    filas.sort(key=lambda f: -f[0])
    print("puntaje | fuente | IoU «blanca» · IoU «acento» | espaciado")
    for s, nombre, _, _, det in filas[:a.top]:
        print(f"{s:.3f} | {nombre} | {det[0][1]:.3f} · {det[1][1]:.3f} | {det[0][3]:+.2f} / {det[1][3]:+.2f}")
    if a.muestra:
        tw = 420
        filas_m = filas[:4]
        hoja = Image.new("RGB", (tw * (len(filas_m) + 1), 260), (18, 20, 26))
        d = ImageDraw.Draw(hoja)
        def pegar(m, x, y, col):
            im = Image.fromarray(m.astype(np.uint8) * 255).resize((int(m.shape[1] * 70 / m.shape[0]), 70))
            hoja.paste(Image.new("RGB", im.size, col), (x, y), im)
        for palabra, ref in refs.items():
            pass
        x = 10
        pegar(refs[a.blanca], x, 40, (240, 240, 240)); pegar(refs[a.acento], x, 130, (246, 196, 132))
        d.text((x, 220), "REFERENCIA", fill=(200, 200, 200))
        for i, (s, nombre, path, peso, det) in enumerate(filas_m):
            x = 10 + tw * (i + 1)
            pegar(render(path, peso, a.blanca, det[0][3]), x, 40, (240, 240, 240))
            pegar(render(path, peso, a.acento, det[1][3]), x, 130, (246, 196, 132))
            d.text((x, 220), f"{i+1}. {nombre}  ({s:.2f})", fill=(200, 200, 200))
        hoja.save(a.muestra)
        print("muestra:", a.muestra)


if __name__ == "__main__":
    main()
