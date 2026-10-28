# -*- coding: utf-8 -*-
"""contraste_zonas.py — CONTRASTE ESTÁNDAR del texto eventual por VIDEO y por TERCIO (28-10, Leandro: «en cada video,
normalmente se comparten espacios; por ejemplo tercio superior, o tercio inferior, de ahí estandarizar qué contraste es
ideal en ese video, no está bueno revisar en todo momento porque gasta mucho tiempo»).

    python scripts/verificar/contraste_zonas.py <proy> <adN> [--forzar] [--no-guardar] [--json]
    (<proy> relativo a Downloads o absoluto · rc 0 = tabla lista · rc 2 = no hay fondo para medir)

QUÉ DA: por tercio del cuadro (superior y 0-640 · medio 640-1280 · inferior 1280-1920) y por color de la PALETA (blanco ·
dorado #C8941E · rojo #E53935 · verde #43A047), si un texto eventual LEE (WCAG ≥ 4,5 + margen 0,3) con:
  C = `--estilo sombra --sombra nube` (ganancia 1,0: la nube calibrada, la de la referencia que usa también el sub) = el
      ESTÁNDAR y el TECHO. Si con C no lee, ese color NO va en ese tercio → otro tercio u otro color de la paleta. JAMÁS
      `--sombra-ganancia` > 1: la nube se ve CAJA (ERRORES-EDICION #93; regla 28-10 en SUBS-CARTELES-OVERLAYS).
  D = `--sombra nube-suave` (0,72): también vale donde lee con margen (C y D se mezclan en el video, regla 23-10).
UNA medición por pieza: queda en `<adN>/edit/contraste_zonas.json` y se rehace sólo si cambia el fondo (firma tamaño+fecha).
La usan el EDITOR (antes de poner un eventual: tercio + color + sombreado de la tabla, sin probar a ciegas) y
`cartel_contraste.py` (la salida de un eventual en rojo y el aviso de sombra de más).

CÓMO MIDE: 6 cuadros del fondo SIN subtítulos (`edit/av_nosubs.mp4`; si no está, `final.mp4`) · una palabra de muestra
(Anton, fs 150, centrada en x) con la nube REAL de `texto_pantalla._nube`, en 2 alturas por tercio · núcleo = la letra,
anillo = 1-6 px alrededor (la vara de `cartel_contraste`) · valor del tercio = percentil 20 de los 12 casos (manda el
fondo claro, sin que un solo cuadro raro decida) · el alfa de la nube se simula como queda en el VIDEO con apertura
(ALFA_POT, calibrado contra un render real). Rojo #E53935 llega a 4,5 sólo sobre negro casi puro (máx. 4,97:1).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
EDIC = AQUI.parents[1]
for _p in (AQUI, EDIC, EDIC / "scripts" / "comun"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

DL = AQUI.parents[2]
W, H = 1080, 1920
VERSION = 2                              # 2 = alfa del video (ALFA_POT); invalida las tablas v1
NOMBRE = "contraste_zonas.json"
TERCIOS = (("superior", 0, 640), ("medio", 640, 1280), ("inferior", 1280, 1920))
GANANCIA_D = 0.72                        # espejo de texto_pantalla.NUBE_SUAVE_GANANCIA (se relee al medir)
LOOKS = (("C", 1.0, "--sombra nube"), ("D", GANANCIA_D, "--sombra nube-suave"))
COLORES = {"blanco": (255, 255, 255), "dorado": (200, 148, 30), "rojo": (229, 57, 53), "verde": (67, 160, 71)}
MINIMO, MARGEN = 4.5, 0.3                # lee = ≥ 4,8 en la simulación (el render real comprime y varía)
FRACS = (0.10, 0.25, 0.40, 0.55, 0.70, 0.85)
ALTURAS = (1 / 3, 2 / 3)
PCTL = 20
# Calibrado contra el render REAL (H66 ad3, scratch 28-10): con entrada/salida (pop, sube…) texto_pantalla arma TODOS los
# cuadros del cartel con nube en `_anim_nube` → `lienzo.paste(src, pos, src)` (máscara = el mismo PNG) → el alfa queda
# ELEVADO AL CUADRADO (anillo: PNG 0,78 → video 0,63; queda del fondo 0,22 → 0,37). Sin apertura (corte) el PNG va
# directo (alfa ×1, más oscuro). Se simula con ALFA_POT = 2 = el caso más claro: si lee así, lee en los dos caminos.
# Si se arregla ese paste en texto_pantalla, pasa a 1.
ALFA_POT = 2
MUESTRA, FS = "PALABRA", 150
FUENTE = EDIC / "fonts" / "Anton" / "Anton-Regular.ttf"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0


# ───────────────────────── WCAG ─────────────────────────
def _lin(c):
    c = np.asarray(c, dtype=float) / 255.0
    return np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lum_rgb(rgb):
    lc = _lin(rgb)
    return float(0.2126 * lc[0] + 0.7152 * lc[1] + 0.0722 * lc[2])


def lum_gris(g):
    return float(_lin(g))


def wcag(l1, l2):
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)


def gris(rgb):
    return 0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]


def contraste_color(col, anillo_rgb):
    """La vara de cartel_contraste: letra BLANCA = modo «texto» (gris del anillo); de color = modo «letra» (por canal)."""
    if tuple(col) == (255, 255, 255):
        return wcag(1.0, lum_gris(float(gris(np.asarray(anillo_rgb, float)))))
    return wcag(lum_rgb(col), lum_rgb(anillo_rgb))


def color_nombre(rgb):
    """Nombre de la paleta más cercano a un RGB (amarillo/naranja caen en dorado: es el acento que los reemplaza)."""
    rgb = np.asarray(rgb[:3], float)
    return min(COLORES, key=lambda n: float(((np.asarray(COLORES[n], float) - rgb) ** 2).sum()))


# ───────────────────────── muestra con la nube real ─────────────────────────
def _f(mask, k, maxf=True):
    m = Image.fromarray((mask * 255).astype("uint8"))
    return np.asarray(m.filter(ImageFilter.MaxFilter(k) if maxf else ImageFilter.MinFilter(k)), dtype=bool)


_MUESTRA = {}


def muestra():
    """(letra bool, alfa de la nube a ganancia 1,0, anillo bool) de la palabra de muestra, con `texto_pantalla._nube`."""
    if "m" in _MUESTRA:
        return _MUESTRA["m"]
    global GANANCIA_D, LOOKS
    import texto_pantalla as TP
    GANANCIA_D = float(getattr(TP, "NUBE_SUAVE_GANANCIA", GANANCIA_D))
    LOOKS = (("C", 1.0, "--sombra nube"), ("D", GANANCIA_D, "--sombra nube-suave"))
    try:
        f = ImageFont.truetype(str(FUENTE), FS)
    except OSError:
        f = ImageFont.truetype(str(EDIC / "fonts" / "Poppins" / "Poppins-Bold.ttf"), FS)
    x0, y0, x1, y1 = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), MUESTRA, font=f)
    pad = 4
    im = Image.new("RGBA", (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - x0, pad - y0), MUESTRA, font=f, fill=(255, 255, 255, 255))
    g0 = TP.SOMBRA_GANANCIA
    TP.SOMBRA_GANANCIA = 1.0
    try:
        big = TP._nube(im, FS)
    finally:
        TP.SOMBRA_GANANCIA = g0
    m = int(TP.NUBE_MARGEN)
    alfa = np.asarray(big.split()[3], dtype=np.float32) / 255.0
    letra = np.zeros(alfa.shape, bool)
    la = np.asarray(im.split()[3]) > 127
    letra[m:m + la.shape[0], m:m + la.shape[1]] = la
    anillo = _f(letra, 13) & ~_f(letra, 3)
    _MUESTRA["m"] = (letra, alfa, anillo)
    return _MUESTRA["m"]


# ───────────────────────── fondo ─────────────────────────
def _duracion(ruta):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
                       capture_output=True, text=True, creationflags=NO_WINDOW)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def _cuadro_rgb(ruta, t):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t):.3f}", "-i", str(ruta), "-frames:v", "1",
           "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, creationflags=NO_WINDOW).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3) if len(raw) == W * H * 3 else None


def fuente_fondo(edit):
    for n in ("av_nosubs.mp4", "final.mp4"):
        if (edit / n).exists():
            return edit / n
    return None


def _firma(p):
    s = p.stat()
    return [int(s.st_size), int(s.st_mtime)]


def tercio_de(y):
    for nom, a, b in TERCIOS:
        if a <= y < b:
            return nom
    return TERCIOS[-1][0] if y >= H else TERCIOS[0][0]


def sub_de(edit):
    """Dónde va el SUBTÍTULO (job.json `mv_zonas`/`mv` = MarginV desde abajo): {mv, y, tercio} o None."""
    try:
        j = json.loads((edit / "job.json").read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return None
    mvs = [z[2] for z in (j.get("mv_zonas") or []) if isinstance(z, (list, tuple)) and len(z) >= 3 and z[2] is not None]
    mv = float(np.median(mvs)) if mvs else j.get("mv")
    if mv is None:
        return None
    y = int(round(H - float(mv) - 45))             # centro aprox. de la letra (la base es 1920 − mv)
    return {"mv": round(float(mv)), "y": y, "tercio": tercio_de(y)}


# ───────────────────────── medición ─────────────────────────
def medir_cuadros(cuadros):
    """{tercio: {"fondo", "contraste": {look: {color: k}}, "lee": {color: [looks]}, "estandar": {color: "C"|None}}}"""
    letra, alfa, anillo = muestra()
    ph, pw = letra.shape
    x0 = max(0, (W - pw) // 2)
    if pw > W:
        letra, alfa, anillo = letra[:, :W], alfa[:, :W], anillo[:, :W]
        pw = W
    a_an = alfa[anillo][:, None]
    vals = {t: {lk: {c: [] for c in COLORES} for lk, _, _ in LOOKS} for t, _, _ in TERCIOS}
    fondo = {t: [] for t, _, _ in TERCIOS}
    for fr in cuadros:
        for ter, ya, yb in TERCIOS:
            for al in ALTURAS:
                y0 = int(round(ya + al * (yb - ya) - ph / 2))
                y0 = min(max(0, y0), H - ph)
                parche = fr[y0:y0 + ph, x0:x0 + pw].astype(float)
                bg = parche[anillo]
                fondo[ter].append(float(gris(parche).mean()))
                for lk, g, _ in LOOKS:
                    an = (bg * (1.0 - np.clip(a_an * g, 0, 1) ** ALFA_POT)).mean(axis=0)
                    for c, rgb in COLORES.items():
                        vals[ter][lk][c].append(contraste_color(rgb, an))
    out = {}
    for ter, ya, yb in TERCIOS:
        ks = {lk: {c: round(float(np.percentile(v, PCTL)), 1) for c, v in d.items()} for lk, d in vals[ter].items()}
        lee = {c: [lk for lk, _, _ in LOOKS if ks[lk][c] >= MINIMO + MARGEN] for c in COLORES}
        out[ter] = {"y": [ya, yb], "fondo": round(float(np.percentile(fondo[ter], 80))), "contraste": ks, "lee": lee,
                    "estandar": {c: ("C" if "C" in lee[c] else None) for c in COLORES}}
    return out


def calcular(edit):
    src = fuente_fondo(edit)
    if src is None:
        return None
    dur = _duracion(src)
    if not dur:
        return None
    ts = [round(f * dur, 3) for f in FRACS]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=len(ts)) as ex:
        cuadros = [c for c in ex.map(lambda t: _cuadro_rgb(src, t), ts) if c is not None]
    if not cuadros:
        return None
    return {"version": VERSION, "fuente": src.name, "firma": _firma(src), "instantes": ts, "minimo": MINIMO,
            "margen": MARGEN, "looks": {lk: {"ganancia": g, "opts": o} for lk, g, o in LOOKS},
            "sub": sub_de(edit), "tercios": medir_cuadros(cuadros)}


def cargar(tdir, pieza, forzar=False, guardar=True):
    """La tabla de la pieza (json al día o medida ahora y guardada); None si no hay fondo para medir."""
    edit = Path(tdir) / pieza / "edit"
    src = fuente_fondo(edit)
    if src is None:
        return None
    ruta = edit / NOMBRE
    if not forzar and ruta.exists():
        try:
            d = json.loads(ruta.read_text(encoding="utf-8"))
            if d.get("version") == VERSION and d.get("fuente") == src.name and d.get("firma") == _firma(src):
                return d
        except Exception:  # noqa: BLE001
            pass
    d = calcular(edit)
    if d is not None and guardar:
        try:
            ruta.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        except OSError:
            pass
    return d


# ───────────────────────── lectura para el editor y el gate ─────────────────────────
def orden_tercios(z):
    """El tercio del SUB primero (ahí el sub ya lee: «moverlo a la zona donde el sub sí lee»), después el resto."""
    sub = (z.get("sub") or {}).get("tercio")
    return sorted((t for t, _, _ in TERCIOS), key=lambda t: (t != sub, [x[0] for x in TERCIOS].index(t)))


def renglon(z, ter):
    d = z["tercios"][ter]
    sub = " · SUB" if (z.get("sub") or {}).get("tercio") == ter else ""
    cs = []
    for c in COLORES:
        lee = d["lee"][c]
        k = d["contraste"]["C"][c]
        if not lee:
            cs.append(f"{c} NO ({k:.1f})")
        else:
            cs.append(f"{c} {'C/D' if 'D' in lee else 'C'} {k:.1f}")
    return f"{ter:<9}{sub:<6} fondo {d['fondo']:>3} · " + " · ".join(cs)


def tabla(z):
    return [renglon(z, t) for t, _, _ in TERCIOS]


def resolver_tanda(nombre):
    t = Path(nombre)
    tdir = t if t.is_absolute() else DL / nombre
    if not tdir.is_dir():
        try:
            import tanda_nombre as _TN
            tdir = _TN.dl_dir(nombre)
        except Exception:  # noqa: BLE001
            pass
    return tdir


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tanda")
    ap.add_argument("pieza")
    ap.add_argument("--forzar", action="store_true", help="medir de nuevo aunque el json esté al día")
    ap.add_argument("--no-guardar", action="store_true", help="no escribir edit/contraste_zonas.json")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    tdir = resolver_tanda(a.tanda)
    z = cargar(tdir, a.pieza, forzar=a.forzar, guardar=not a.no_guardar)
    if z is None:
        print(f"contraste_zonas {a.tanda} {a.pieza}: sin fondo para medir (falta edit/av_nosubs.mp4 y edit/final.mp4)")
        return 2
    if a.json:
        print(json.dumps(z, ensure_ascii=False, indent=1))
        return 0
    print(f"contraste_zonas {Path(tdir).name} {a.pieza} — fondo {z['fuente']} · WCAG ≥ {MINIMO + MARGEN:.1f} (4,5 + margen) · "
          f"C = `--estilo sombra --sombra nube` (1,0, el estándar y el techo) · D = `--sombra nube-suave` ({GANANCIA_D})")
    for r in tabla(z):
        print("   " + r)
    print("   → el eventual va en un tercio y color que LEEN con C (o D); si no lee: otro tercio u otro color. "
          "`--sombra-ganancia` > 1 NO (la nube se ve CAJA).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
