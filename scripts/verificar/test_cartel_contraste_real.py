# -*- coding: utf-8 -*-
"""test_cartel_contraste_real.py — 28-10 (H66 cuerpo «60 días de garantía»): `cartel_contraste` daba 1,4:1 (FALSO ROJO; Leandro:
«estaba perfectamente legible»). La letra dorada #C8941E OSCURECE la pared clara → no había «texto» (no aclara) y caía en el
modo «caja», que tomaba la PARED entre letras como letra y la letra + sombra como fondo. Ahora, sin caja, la letra se ubica
por su COLOR y se mide contra lo que tiene atrás (la nube negra). Casos sintéticos (sin videos) + el H66 real si está en disco.
Uso: python scripts/verificar/test_cartel_contraste_real.py   (exit 0 = pasa)"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

EDIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
import cartel_contraste as K  # noqa: E402

fallas = []


def chk(n, ok, extra=""):
    print(("PASA " if ok else "FALLA"), n + (f"  [{extra}]" if extra else ""))
    if not ok:
        fallas.append(n)


W, H = 1080, 300
PARED_H66 = (191, 207, 231)        # pared celeste clara medida bajo el cartel en H66 ad1 (final.mp4, t 40,97)
ORO = (200, 148, 30)               # #C8941E
FUENTE = EDIC / "fonts" / "Anton" / "Anton-Regular.ttf"


def mascara(texto="60 DÍAS DE GARANTÍA", fs=106):
    im = Image.new("L", (W, H), 0)
    try:
        f = ImageFont.truetype(str(FUENTE), fs)
    except OSError:
        f = ImageFont.load_default(fs)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = d.textbbox((0, 0), texto, font=f)
    d.text(((W - (x1 - x0)) / 2 - x0, (H - (y1 - y0)) / 2 - y0), texto, font=f, fill=255)
    return np.asarray(im, dtype=float) / 255.0


def quemar(fondo, letra, sombra):
    """(c0, c1) RGB float: fondo liso + sombra negra difusa (alfa máx. `sombra`, 0 = sin sombra) + letra de color."""
    rng = np.random.default_rng(0)
    c0 = np.clip(np.ones((H, W, 3)) * np.asarray(fondo, float) + rng.normal(0, 2, (H, W, 3)), 0, 255)
    a = mascara()
    c1 = c0.copy()
    if sombra > 0:
        m = Image.fromarray((a * 255).astype("uint8")).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(8))
        s = np.clip(np.asarray(m, float) / 255.0 * 1.6, 0, 1) * sombra
        c1 = c1 * (1 - s[..., None])
    c1 = c1 * (1 - a[..., None]) + np.asarray(letra, float) * a[..., None]
    return c0, np.clip(np.round(c1), 0, 255)


def gris(c):
    return 0.299 * c[..., 0] + 0.587 * c[..., 1] + 0.114 * c[..., 2]


def medir(fondo, letra, sombra, estilo="sombra", opts=""):
    c0, c1 = quemar(fondo, letra, sombra)
    return K.medir(gris(c0), gris(c1), c0, c1, K.colores_letra(estilo, opts))


PAL_ORO = '--palabras-estilo [{"i":0,"color":"#C8941E"},{"i":1,"color":"#C8941E"}]'

# (1) los colores de la letra salen del estilo + --palabras-estilo; con caja, el modo «letra» queda apagado
chk("sombra → blanco", K.colores_letra("sombra", "") == [(255, 255, 255)])
chk("sombra + palabras #C8941E → blanco y dorado", K.colores_letra("sombra", PAL_ORO) == [(255, 255, 255), ORO])
chk("palabras por nombre (dorado)", (224, 156, 36) in K.colores_letra("sombra", '--palabras-estilo [{"i":2,"color":"dorado"}]'))
chk("estilo con caja (negra) → [] (sigue el modo caja)", K.colores_letra("negra", PAL_ORO) == [])
chk("estilo desconocido → []", K.colores_letra(None, "") == [])

# (2) blanco con sombreado fuerte sobre fondo claro → VERDE
m = medir((215, 215, 210), (255, 255, 255), 0.9)
chk("blanco + sombra fuerte sobre pared clara → VERDE", m is not None and m[0] >= 4.5, str(m and (round(m[0], 1), m[3])))

# (3) blanco SIN sombreado sobre fondo claro → ROJO
m = medir((215, 215, 210), (255, 255, 255), 0.0)
chk("blanco SIN sombra sobre pared clara → ROJO", m is not None and m[0] < 4.5, str(m and (round(m[0], 1), m[3])))

# (4) el caso H66: dorado + nube negra sobre la pared celeste → VERDE (antes 1,4:1 en modo «caja»)
m = medir(PARED_H66, ORO, 0.85, opts=PAL_ORO)
chk("H66 sintético: dorado + nube sobre pared celeste → VERDE, modo letra", m is not None and m[0] >= 4.5 and m[3] == "letra",
    str(m and (round(m[0], 1), m[3])))
c0, c1 = quemar(PARED_H66, ORO, 0.85)
viejo = K.medir(gris(c0), gris(c1))            # sin colores = la vara de antes
chk("H66 sintético con la vara VIEJA: el falso rojo se reproduce (modo caja < 4,5)",
    viejo is not None and viejo[3] == "caja" and viejo[0] < 4.5, str(viejo and (round(viejo[0], 1), viejo[3])))

# (5) lo ilegible de verdad sigue en ROJO
m = medir(PARED_H66, ORO, 0.0, opts=PAL_ORO)
chk("dorado SIN sombra sobre pared celeste → ROJO", m is not None and m[0] < 4.5, str(m and (round(m[0], 1), m[3])))
m = medir(PARED_H66, ORO, 0.25, opts=PAL_ORO)
chk("dorado con sombra DÉBIL sobre pared celeste → ROJO", m is not None and m[0] < 4.5, str(m and (round(m[0], 1), m[3])))
m = medir((40, 40, 45), (255, 255, 255), 0.85)
chk("blanco + sombra sobre fondo oscuro → VERDE", m is not None and m[0] >= 4.5, str(m and (round(m[0], 1), m[3])))

# (6) el H66 REAL (si está en disco): los 3 instantes de «60 días de garantía» en verde
T66 = EDIC.parent / "FOUNDER" / "FOUNDER-CUERPO-H66-FR"
if (T66 / "ad1" / "edit" / "final_txt.mp4").exists() and (T66 / "ad1" / "edit" / "final.mp4").exists():
    r = K.medir_pieza(T66, "ad1")
    g = [x for x in r["textos"] if "garant" in x["texto"]]
    chk("H66 real ad1 «60 días de garantía» → VERDE (modo letra)",
        len(g) == 1 and not g[0]["rojo"] and all("letra:" in f for f in g[0]["filas"]), str(g and g[0]["filas"]))
    chk("H66 real ad1: la pieza entera sin rojo", not r["rojo"], str([(x["texto"], x["rojo"]) for x in r["textos"]]))
else:
    print("(salteado) H66 real: no está final.mp4/final_txt.mp4 en disco")

print(f"\n{'TODO PASA' if not fallas else f'{len(fallas)} FALLA(N)'}")
sys.exit(1 if fallas else 0)
