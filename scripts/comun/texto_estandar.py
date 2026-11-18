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


# ─────────────────────────────────────────────────────────────────────────────────────────────
# (22-10, T2/T5) TAMAÑO POR EL RENGLÓN MÁS LARGO. Portado a mano del PLAYGROUND y ajustado a las reglas T2 aprobadas:
#   · renglón todo en MAYÚSCULAS ≤ 15 car.; renglón en oración (aunque tenga palabras en mayúscula) ≤ 22 car.; ≤ 3 renglones
#   · el renglón más largo (tinta) al 75 % del ancho; CON FONDO la CAJA entera (tinta + 2·padding) al 75 %
#   · tope 140 px de alto de mayúscula (a 1920) · piso = mínimo por tipografía (`minimo_tipografia.fs_minimo`, nivel «piso»)
#   · no entra o queda bajo el mínimo → aviso «reescribir más corto» (NUNCA se achica bajo el mínimo)
#   · SUB: 2 tamaños (GRANDE 85 px de «l» / CHICO 63 px) por altura de letra
# ─────────────────────────────────────────────────────────────────────────────────────────────
import sys as _sys
_sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
from comun import decisiones as _D   # noqa: E402  (24-10: el 75 % vive en scripts/comun/decisiones/cartel_ancho.json)
ANCHO_PCT_CARTEL = _D.valor("cartel_ancho", "pct_default")     # default; hasta pct_max_un_renglon SÓLO con 1 renglón (gate cartel_caracteres)
CAP_MAX_CARTEL = 140            # px de mayúscula, lienzo de 1920 de alto (T2)
MAX_CHARS_MAYUS = 15
MAX_CHARS_ORACION = 22
MAX_CHARS_RENGLON = MAX_CHARS_MAYUS      # compat con el PG
MAX_RENGLONES = 3
PAD_X_FS = 0.55                 # padding lateral de la caja de texto_pantalla.render (fracción de fs)
_MONT = "Montserrat/static/Montserrat-ExtraBold.ttf"
SUB_ASS_GRANDE, SUB_ASS_CHICO = 134, 100
_PALABRAS_VACIAS = {"EN", "EL", "LA", "LOS", "LAS", "DE", "DEL", "A", "AL", "Y", "O", "QUE", "UN", "UNA", "CON", "POR",
                    "PARA", "SIN", "TU", "SU", "MI", "SE", "LO", "NO", "ES", "E", "U"}


def _sin_marcas(t):
    return t.replace("*", "")


def es_mayus(renglon):
    """True si el renglón está todo en MAYÚSCULAS (tiene letras y ninguna minúscula)."""
    t = _sin_marcas(renglon)
    return any(c.isalpha() for c in t) and t == t.upper()


def max_chars(renglon, mayusculas=False):
    """Tope de caracteres del renglón: MAYÚSCULAS 15 · oración 22 (T2)."""
    return MAX_CHARS_MAYUS if (mayusculas or es_mayus(renglon)) else MAX_CHARS_ORACION


def _tinta_w(f, txt):
    b = f.getbbox(txt)
    return b[2] - b[0]


def cap_ratio(fuente):
    """Altura de mayúscula / tamaño PIL (tinta, 'H')."""
    from PIL import ImageFont
    f = ImageFont.truetype(str(fuente), 1000)
    b = f.getbbox("H")
    return (b[3] - b[1]) / 1000.0


def _pen_renglones(lns):
    L = [len(_sin_marcas(l)) for l in lns]
    pen = (max(L) - min(L)) * 1.0
    for i, l in enumerate(lns):
        ps = [_sin_marcas(w).upper().strip(".,;:!?¿¡") for w in l.split()]
        if all(p in _PALABRAS_VACIAS for p in ps):
            pen += 100
        elif ps[-1] in _PALABRAS_VACIAS and i < len(lns) - 1:
            pen += 40       # nunca «EN EL» suelto al final de un renglón
    if len(lns) == 3:
        pen += 4
    return pen


def partir_renglones(texto, mayusculas=False, max_renglones=MAX_RENGLONES):
    """Texto → (renglones, aviso|None). Cada renglón ≤ 15 (todo MAYÚS) / ≤ 22 (oración) car.; ≤ max_renglones; parejos; ninguno de
    sólo palabras vacías y, si se puede, ninguno termina en «EN», «DE», «EL»… Respeta los «\n» que traiga SI ENTRAN.
    aviso = «reescribir más corto»."""
    import itertools
    pre = [p.strip() for p in texto.split("\n") if p.strip()]
    if len(pre) > 1:
        res = [" ".join(p.split()) for p in pre]
        if len(res) <= max_renglones and not any(len(_sin_marcas(r)) > max_chars(r, mayusculas) for r in res):
            return res, None
        # (16-11, test_cartel_reflow_caja) los «\n» NO entran (4 renglones H70-LEAN ad3 · 23 car. H71-LEAN ad1): antes se quemaban igual
        # con el aviso → rojo de cartel_caracteres. Se re-parten LAS MISMAS PALABRAS (mismo orden) con la búsqueda de abajo; el aviso
        # queda sólo si ni así entra (H70-LEAN ad1 → reescribir).
    pal = texto.split()
    una = " ".join(pal)
    if len(_sin_marcas(una)) <= max_chars(una, mayusculas):
        return [una], None
    mejor = None
    for n in range(2, max_renglones + 1):
        for cortes in itertools.combinations(range(1, len(pal)), n - 1):
            lim = (0,) + cortes + (len(pal),)
            lns = [" ".join(pal[lim[i]:lim[i + 1]]) for i in range(n)]
            if any(len(_sin_marcas(l)) > max_chars(l, mayusculas) for l in lns):
                continue
            pen = _pen_renglones(lns)
            if mejor is None or pen < mejor[0]:
                mejor = (pen, lns)
        if mejor and mejor[0] < 40:
            break
    if mejor is None:
        return (res if len(pre) > 1 else [una]), "reescribir más corto"
    return mejor[1], None


def fs_cartel(texto_renglones, fuente, ancho_pct=ANCHO_PCT_CARTEL, cap_max=CAP_MAX_CARTEL, ancho_video=ANCHO,
              mayusculas=False, con_fondo=False, pad_fs=PAD_X_FS):
    """Tamaño PIL EXACTO para que el renglón MÁS LARGO (tinta, PIL) ocupe `ancho_pct` % del ancho (CON FONDO: la caja entera =
    tinta + 2·pad·fs), con tope de mayúscula `cap_max` px (a 1920). Bisección sobre la medida real."""
    from PIL import ImageFont
    lns = texto_renglones.split("\n") if isinstance(texto_renglones, str) else list(texto_renglones)
    lns = [_sin_marcas(l.upper() if mayusculas else l) for l in lns if l.strip()]
    obj = ancho_video * ancho_pct / 100.0
    fuente = str(fuente)

    def ancho(fs):
        f = ImageFont.truetype(fuente, fs)
        w = max(_tinta_w(f, l) for l in lns)
        return w + (2 * round(fs * pad_fs) if con_fondo else 0)
    lo, hi = 8, 600
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ancho(mid) <= obj:
            lo = mid
        else:
            hi = mid - 1
    fs_cap = int(cap_max * escala(ancho_video) / cap_ratio(fuente))
    return min(lo, fs_cap)


def fs_minimo_tipografia(fuente, ancho_video=ANCHO):
    """Tamaño PIL mínimo de esa tipografía (scripts/comun/minimo_tipografia.py, nivel «piso»); None si el módulo no está."""
    try:
        import sys as _s
        _d = str(_Path(__file__).resolve().parent)
        if _d not in _s.path:
            _s.path.insert(0, _d)
        import minimo_tipografia as _MT
        return int(_MT.fs_minimo(fuente, "piso", ancho_video))
    except Exception:
        return None


def info_cartel(texto, fuente, mayusculas=False, con_fondo=False, **kw):
    """Todo junto: renglones, fs, cap, ancho, mínimo de la tipografía y aviso (None | «reescribir más corto»).
    El fs NUNCA baja del mínimo de la tipografía: si el 75 % da menos → aviso (y se usa el mínimo)."""
    from PIL import ImageFont
    lns, av = partir_renglones(texto, mayusculas)
    fs = fs_cartel(lns, fuente, mayusculas=mayusculas, con_fondo=con_fondo, **kw)
    mn = fs_minimo_tipografia(fuente)
    if mn and fs < mn:
        av = av or "reescribir más corto"
        fs = mn
    f = ImageFont.truetype(str(fuente), fs)
    w = max(_tinta_w(f, _sin_marcas(l.upper() if mayusculas else l)) for l in lns)
    if con_fondo:
        w += 2 * round(fs * PAD_X_FS)
    if w > ANCHO * kw.get("ancho_pct", ANCHO_PCT_CARTEL) / 100.0 + 2:
        av = av or "reescribir más corto"
    return {"renglones": lns, "fs": fs, "cap": round(fs * cap_ratio(fuente), 1), "ancho": w, "pct": round(100 * w / ANCHO, 1),
            "minimo_fs": mn, "aviso": av}


def fs_palabra_hook(palabras, fuente, ancho_pct=55.0, cap_max=CAP_MAX_CARTEL * 2, ancho_video=ANCHO, mayusculas=True):
    """(T5) Estilo HOOK palabra a palabra: tamaño PIL con que la palabra MÁS LARGA ocupa `ancho_pct` % (50-60) del ancho; las demás
    palabras usan ESE mismo tamaño. `cap_max` laxo (el hook puede ser grande)."""
    return fs_cartel([max(palabras, key=len)], fuente, ancho_pct=ancho_pct, cap_max=cap_max, ancho_video=ancho_video,
                     mayusculas=mayusculas)


def fs_sub(tamano, fuente):
    """`Fontsize` ASS del subtítulo 'grande' | 'chico' con ESA tipografía (misma mayúscula que Montserrat ExtraBold 134/100)."""
    mont = _EDIC / "fonts" / _MONT
    base = SUB_ASS_GRANDE if str(tamano).lower() != "chico" else SUB_ASS_CHICO
    if str(fuente) == str(mont) or not mont.exists():
        return base
    cap_obj = base / k_ass(str(mont)) * cap_ratio(mont)
    fs = round(cap_obj / cap_ratio(fuente) * k_ass(str(fuente)))
    if str(tamano).lower() == "chico":
        # (22-10 noche, aviso 6ee36c88) el CHICO (63 px de «l») no baja del MÍNIMO COMPENSADO estándar de la tipografía:
        # Anton 63,3 → 64. Se compara la «l» contra la de Montserrat chico, escalada por mínimo/63.
        try:
            import minimo_tipografia as _MT
            l_obj = asc_px(mont, base / k_ass(str(mont)), "l") * max(1.0, _MT.minimo_px(fuente, "estandar") / 63.0)
            while asc_px(fuente, fs / k_ass(str(fuente)), "l") < l_obj:
                fs += 1
        except Exception:
            pass
    return fs


FUENTES_TABLA = {"Montserrat ExtraBold": "Montserrat/static/Montserrat-ExtraBold.ttf",
                 "Poppins Bold": "Poppins/Poppins-Bold.ttf",
                 "Anton": "Anton/Anton-Regular.ttf",
                 "Bebas": "BebasNeue/BebasNeue-Regular.ttf",
                 "Roboto ExtraBold": "Roboto/static/Roboto-ExtraBold.ttf"}


def tabla():
    """Tabla car.(1-15) → (cap px / fs PIL) por fuente, MAYÚSCULAS de ancho medio, SIN fondo, al 75 % y tope 140."""
    base = _EDIC / "fonts"
    prueba = "OAENRSTLDIMUCPB"
    print(f"Tabla fs_cartel: renglón de N car. → 75 % de {ANCHO} px = {ANCHO * ANCHO_PCT_CARTEL // 100} px · tope cap {CAP_MAX_CARTEL} px (1920)")
    print("car | " + " | ".join(FUENTES_TABLA))
    for n in range(1, 16):
        fil = []
        for nombre, rel in FUENTES_TABLA.items():
            p = base / rel
            if not p.exists():
                fil.append("   n/d   ")
                continue
            fs = fs_cartel([prueba[:n]], p)
            fil.append(f"{fs * cap_ratio(p):5.0f} / {fs:3d}")
        print(f"{n:3d} | " + " | ".join(fil))


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    if "--tabla" in sys.argv:
        tabla()
        sys.exit(0)
    print(f"margen lateral {MARGEN_LATERAL} px · ancho máx {ANCHO_MAX} px · ascendente {ALTO_ASCENDENTE} px · "
          f"x {ALTO_X} px · interlínea {INTERLINEA} px (a 1080)")
    for p in sys.argv[1:]:
        print(p, "→ fs", fs_para(p))
