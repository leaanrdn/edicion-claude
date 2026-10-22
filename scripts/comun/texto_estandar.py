# -*- coding: utf-8 -*-
"""texto_estandar.py — ESTÁNDAR de la casa para TEXTO EN PANTALLA (carteles, destacados, placas, rótulos, slideshow).

Leandro 07-10 (captura de referencia, TikTok «I like honey soy, honey soy salmon.»): «quisiera que estandarices para
texto en pantalla: ésta distancia entre bordes (o padding de laterales), y éste tamaño de letra».
Medido sobre la captura (612 px de ancho → ×1,7647 a 1080):
  margen lateral 85 / 83 px → 148 px por lado · ancho máx. del bloque 784 px (72,6 %)
  alto de ascendente («l», «h», «k») 28 px → 49 px · alto de «x» 20 px → 35 px · interlínea 48 px → 85 px
Todo en px de un cuadro de 1080×1920; para otro ancho, multiplicar por ancho/1080 (`escala()`).
El tamaño se fija por la ALTURA MEDIDA de las letras (no por el número de `Fontsize`, que cambia de fuente a fuente):
`fs_para(fuente)` devuelve el tamaño que da 49 px de ascendente con ESA fuente.
Si el texto no entra en 784 px: más renglones, nunca letra más chica. El GRANDE de un preset chico/GRANDE conserva su
proporción por encima de este nivel (este es el nivel normal).
"""
from functools import lru_cache

ANCHO = 1080
MARGEN_LATERAL = 148          # px por lado
ANCHO_MAX = ANCHO - 2 * MARGEN_LATERAL   # 784
ALTO_ASCENDENTE = 49          # px, «l»/«h»/«k» de la base a la punta
ALTO_X = 35                   # px, alto de la «x»
INTERLINEA = 85               # px, de renglón a renglón
TOLERANCIA = 0.10             # el gate acepta ±10 % en alto y −15 px en margen


def escala(ancho_video):
    return ancho_video / ANCHO


@lru_cache(maxsize=32)
def fs_para(fuente, ancho_video=ANCHO, objetivo=ALTO_ASCENDENTE):
    """Tamaño de fuente (px, el que piden PIL / ASS Fontsize aprox. / CSS font-size) para que el ascendente mida `objetivo`."""
    from PIL import ImageFont
    prueba = 200
    f = ImageFont.truetype(str(fuente), prueba)
    x0, y0, x1, y1 = f.getbbox("lhk")
    asc = max(1, y1 - y0)
    return round(prueba * objetivo * escala(ancho_video) / asc)


@lru_cache(maxsize=32)
def k_ass(fuente):
    """Factor libass: `Fontsize` de ASS = em × (winAscent + winDescent) / unitsPerEm (medido 07-10: Poppins Bold, Fontsize 66 →
    ascendente 27 px, no 48). Para quemar con ASS: `fontsize_ass = fs_para(...) * k_ass(fuente)`; el ancho de wrap se
    mide con PIL al `fs_para`, no al de ASS."""
    try:
        from fontTools.ttLib import TTFont
        f = TTFont(str(fuente))
        o = f["OS/2"]
        return (o.usWinAscent + o.usWinDescent) / f["head"].unitsPerEm
    except Exception:
        return 1.0


# ── 21-10 (Leandro: «jamás textos menores al tamaño del subtítulo»): PISO = SUB ───────────────────────────────────────
# Medida única = px de TINTA del ascendente («lhk», base→punta) a 1080 de ancho; es la misma con que se mide el sub (85 px en
# H46: Roboto ExtraBold, Fontsize ASS 134) y el cartel (Poppins fs 70 ≈ 52-54 px).
import re as _re
from pathlib import Path as _Path

_EDIC = _Path(__file__).resolve().parents[2]


def asc_px(fuente, fs, glifos="lhk"):
    """px de tinta del ascendente de `fuente` (ttf) a tamaño PIL `fs` (`glifos="H"` = altura de mayúscula)."""
    from PIL import ImageFont
    f = ImageFont.truetype(str(fuente), 200)
    x0, y0, x1, y1 = f.getbbox(glifos)
    return (y1 - y0) / 200 * fs


def fs_para_asc(fuente, px_min, ancho_video=ANCHO):
    """Menor tamaño PIL entero cuyo ascendente mide ≥ `px_min` (a 1080)."""
    fs = fs_para(fuente, ancho_video, objetivo=px_min)
    while asc_px(fuente, fs) < px_min * escala(ancho_video):
        fs += 1
    return fs


def _norm(s):
    return _re.sub(r"[^a-z0-9]", "", str(s).lower())


def resolver_ttf(nombre, bold=False, dirs=()):
    """ttf de la familia ASS `nombre` (busca en `dirs` y en EdicionClaude/fonts); None si no está."""
    n = _norm(nombre)
    cands = []
    for d in list(dirs) + [_EDIC / "fonts"]:
        d = _Path(d)
        if d.is_dir():
            cands += [p for p in d.rglob("*") if p.suffix.lower() in (".ttf", ".otf")]
    for pref in ([n] if _re.search(r"(bold|black|light|medium|semibold|extra)", n) else ([n + "bold", n] if bold else [n + "regular", n, n + "bold"])):
        for p in cands:
            if _norm(p.stem) == pref:
                return p
    for p in cands:
        if _norm(p.stem).startswith(n):
            return p
    return None


def estilos_ass(ass):
    """{estilo: (fuente, fontsize, bold)} de un .ass."""
    out = {}
    for ln in _Path(ass).read_text(encoding="utf-8", errors="ignore").splitlines():
        if ln.startswith("Style:"):
            p = [x.strip() for x in ln[6:].split(",")]
            try:
                out[p[0]] = (p[1], float(p[2]), p[7] not in ("0", "") )
            except (ValueError, IndexError):
                pass
    return out


def tinta_ass(fuente, fontsize, bold, edit_dir=None, glifos="lhk"):
    """px de tinta del ascendente que libass dibuja con (Fontsize `fontsize`); fallback ≈ 0,78·em si no se halla el ttf."""
    ttf = resolver_ttf(fuente, bold, [_Path(edit_dir) / "fonts"] if edit_dir else [])
    if ttf is None:
        return fontsize / 1.2 * (0.78 if glifos == "lhk" else 0.72)
    return asc_px(ttf, fontsize / k_ass(ttf), glifos)


def sub_tinta_px(ass, glifos="lhk"):
    """px de tinta del SUBTÍTULO de un master.ass (estilo «Sub»); None si no hay ass o estilo."""
    ass = _Path(ass)
    if not ass.exists():
        return None
    st = estilos_ass(ass).get("Sub")
    return None if st is None else tinta_ass(st[0], st[1], st[2], ass.parent, glifos)


if __name__ == "__main__":
    import sys
    print(f"margen lateral {MARGEN_LATERAL} px · ancho máx {ANCHO_MAX} px · ascendente {ALTO_ASCENDENTE} px · "
          f"x {ALTO_X} px · interlínea {INTERLINEA} px (a 1080)")
    for p in sys.argv[1:]:
        print(p, "→ fs", fs_para(p))
