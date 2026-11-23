# -*- coding: utf-8 -*-
"""minimo_tipografia.py — MÍNIMO de tamaño de un texto según su TIPOGRAFÍA, compensado por ANCHO (Leandro 22-10).

    python scripts/comun/minimo_tipografia.py [--todas] [fuente.ttf ...]

Regla (reglas/SUBS-CARTELES-OVERLAYS.md § MÍNIMO de tamaño por TIPOGRAFÍA): al EDITAR, ningún texto (sub, cartel, texto
eventual, preset, rótulo, placa) baja de su mínimo. Referencia = Inter Bold: PISO 40 px · ESTÁNDAR 45 px de alto de «l»
a 1080 de ancho. Una tipografía más ANGOSTA que Inter sube su mínimo hasta que el mismo texto ocupe el mismo ancho que
en Inter Bold; igual o más ancha queda en 40/45 (nunca se achica). No aplica a la lectura de referencias.

El ancho se mide UNA vez por archivo de fuente sobre TEXTO_MEDIDA (fijo) y se guarda en caché: una tipografía NUEVA en
`fonts/` se mide sola la primera vez que se pide, sin tabla a mano (Leandro: «que aplique para las próximas tipografías»).

API:
  factor(fuente)                       → ≥ 1,0 (1 / ancho relativo a Inter, si es más angosta)
  minimo_px(fuente, nivel="piso")      → px de «l» a `ancho_video` (nivel "piso" = 40 · "estandar" = 45, compensados)
  fs_minimo(fuente, nivel="piso")      → tamaño PIL entero cuya «l» mide ≥ minimo_px
  aplicar(fuente, fs, nivel="piso")    → max(fs, fs_minimo): lo que debería usar un generador antes de dibujar
"""
import argparse
import json
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
FONTS = RAIZ / "fonts"
REF = FONTS / "Inter" / "static" / "Inter_18pt-Bold.ttf"
PISO, ESTANDAR = 40, 45
NIVELES = {"piso": PISO, "estandar": ESTANDAR}
TEXTO_MEDIDA = "El zumbido no me dejaba dormir. Probé de todo y nada funcionaba hasta que encontré esto"
CACHE = RAIZ / "analisis" / "_cache" / "minimo_tipografia.json"
_FS_MEDIDA = 200


def _tinta(f, s):
    """(alto, ancho) de la tinta de `s` dibujado con la fuente `f` (lienzo a la medida: un texto largo no se corta)."""
    w = int(f.getlength(s)) + 2 * f.size + 40
    h = 3 * f.size + 40
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).text((20 + f.size // 2, f.size), s, font=f, fill=255)
    a = np.array(m) > 127
    ys, xs = np.where(a.any(1))[0], np.where(a.any(0))[0]
    if not len(ys):
        raise ValueError(f"la fuente no dibuja «{s[:20]}»")
    if xs[-1] >= w - 2 or ys[-1] >= h - 2:
        raise ValueError("texto cortado al medir")
    return int(ys[-1] - ys[0] + 1), int(xs[-1] - xs[0] + 1)


def _clave(p):
    p = Path(p)
    st = p.stat()
    return f"{p.resolve()}|{st.st_size}|{int(st.st_mtime)}"


def _leer_cache():
    try:
        return json.loads(CACHE.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001  (sin caché o ilegible → se vuelve a medir)
        return {}


def _guardar_cache(c):
    try:
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        CACHE.write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8")
    except Exception:  # noqa: BLE001  (sin permiso de escritura: se mide igual, sólo no se guarda)
        pass


@lru_cache(maxsize=256)
def ancho_por_l(fuente):
    """ancho de TEXTO_MEDIDA por px de alto de «l» (una vez por archivo; caché en disco)."""
    c = _leer_cache()
    k = _clave(fuente)
    if k in c:
        return c[k]
    f = ImageFont.truetype(str(fuente), _FS_MEDIDA)
    alto_l = _tinta(f, "l")[0]
    v = round(_tinta(f, TEXTO_MEDIDA)[1] / alto_l, 4)
    c[k] = v
    _guardar_cache(c)
    return v


def sin_tracking(fuente):
    """(22-11, Inter −74) una A del texto dinámico APRETADA (copia de fonts/EventualA/_tracking/, `eventual_tipografia.ttf_a`) se
    mide SIN apretar: el interletrado del estilo no mueve el mínimo (la vara = Inter Bold sin apretar, regla 22-10)."""
    p = Path(str(fuente))
    if p.parent.name != "_tracking":
        return fuente
    try:
        if str(RAIZ / "scripts" / "comun") not in sys.path:
            sys.path.insert(0, str(RAIZ / "scripts" / "comun"))
        import eventual_tipografia as _ET
        return _ET.sin_tracking(p)
    except Exception:  # noqa: BLE001 — sin el módulo: se mide la que vino
        return fuente


def ancho_relativo(fuente):
    """1,00 = tan ancha como Inter Bold; < 1 = más angosta. El tracking de una A apretada no cuenta (`sin_tracking`)."""
    return ancho_por_l(sin_tracking(fuente)) / ancho_por_l(REF)


def factor(fuente):
    return max(1.0, 1.0 / ancho_relativo(fuente))


def minimo_px(fuente, nivel="piso", ancho_video=1080):
    return NIVELES[nivel] * factor(fuente) * ancho_video / 1080


@lru_cache(maxsize=1024)
def _alto_l(fuente, fs):
    return _tinta(ImageFont.truetype(str(fuente), fs), "l")[0]


def fs_minimo(fuente, nivel="piso", ancho_video=1080):
    """menor tamaño PIL entero cuya «l» mide ≥ minimo_px."""
    obj = minimo_px(fuente, nivel, ancho_video)
    fs = max(4, int(obj / (_alto_l(str(fuente), _FS_MEDIDA) / _FS_MEDIDA)) - 2)
    while _alto_l(str(fuente), fs) < obj - 0.5:
        fs += 1
    return fs


def aplicar(fuente, fs, nivel="piso", ancho_video=1080):
    """tamaño a usar: el pedido, o el mínimo de esa tipografía si el pedido queda por debajo."""
    return max(int(fs), fs_minimo(fuente, nivel, ancho_video))


def _todas():
    vistos = {}
    for p in sorted(FONTS.rglob("*")):
        if p.suffix.lower() in (".ttf", ".otf") and "italic" not in p.name.lower() and "_candidatas" not in str(p):
            vistos.setdefault(p.name.lower(), p)
    return list(vistos.values())


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("fuentes", nargs="*")
    ap.add_argument("--todas", action="store_true", help="todas las tipografías de fonts/ (sin itálicas ni candidatas)")
    a = ap.parse_args()
    fs = [Path(x) for x in a.fuentes] or (_todas() if a.todas else [REF])
    print(f"{'tipografía':46s} {'ancho':>6s} {'×':>5s} {'piso':>5s} {'estándar':>8s}")
    for p in fs:
        try:
            print(f"{p.name[:46]:46s} {ancho_relativo(p) * 100:5.0f}% {factor(p):5.2f} {minimo_px(p, 'piso'):5.0f} "
                  f"{minimo_px(p, 'estandar'):8.0f}")
        except Exception as e:  # noqa: BLE001
            print(f"{p.name[:46]:46s} NO SE PUDO MEDIR: {e}")


if __name__ == "__main__":
    main()
