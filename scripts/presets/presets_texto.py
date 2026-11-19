"""presets_texto.py — PRESETS DE TEXTO sacados de la referencia `Downloads/videomm.mp4` (28-09).

Leandro 28-09: «Armá presets de subtítulos/textos (con sus animaciones). Los presets serían cada
conjunto de cada plano» — para usarlos en momentos parecidos del guión de otros videos.
Medición de la referencia: `analisis/REF-videomm-PLANO-A-PLANO.md`. Parámetros (con el valor medido
y el plano de donde sale): `presets_texto.json`. Documentación: `analisis/PRESETS-VIDEOMM.md`.

Cómo se usa: NO se llama a mano. `subs.py` (skill edicion-aroll) lo importa SÓLO si el job trae
    "presets": [{"preset": "keyword_dos_niveles", "desde": "la microcirculación", "hasta": "a fallar.",
                 "textos": ["la microcirculación del oído", "EMPIEZA A FALLAR"], "acento": "dorado"}]
En el tramo [desde..hasta] el texto del preset REEMPLAZA al subtítulo normal; afuera sigue el normal.
Todo va al mismo master.ass (un solo quemado).

`textos` (opcional): lista de renglones. La CAJA decide el rol: renglón con minúsculas = CHICO
(Montserrat), renglón todo en MAYÚSCULAS/dígitos = GRANDE (Anton/Bebas, color de acento). Cada
renglón se ancla a la PRIMERA palabra dicha que coincide con su primera palabra (buscando hacia
adelante); si no coincide ninguna («+5000» contra «cinco mil»), toma la siguiente sin usar.
Sin `textos`, cada preset arma sus renglones solo (regla de cada función, abajo).

Métricas de fuente: libass dimensiona `\\fs` con winAscent+winDescent (ass_font.c set_font_metrics),
así que la mayúscula mide fs·capHeight/(winA+winD) px. Verificado en números por
`verificar_presets.py` (alto de mayúscula medido sobre el render).
"""
import json, math, re, shutil, sys, unicodedata
from pathlib import Path
from PIL import ImageFont
sys.path.insert(0, str(Path.home() / ".claude" / "skills" / "edicion-aroll"))
import numeros_es as _NUMES  # noqa: E402  (14-11: LA regla de números, la misma que quema subs.py)
sys.path.append(str(Path(__file__).resolve().parent.parent))   # scripts/ (al FINAL del path: no tapa módulos de la skill)
from comun import entradas as _EN  # noqa: E402  (XCEPTION 17-11, P1: curvas de entrada MEDIDAS = scripts/comun/decisiones/entradas.json)

AQUI = Path(__file__).resolve().parent
BANCO = AQUI.parent.parent / "fonts"
CFG = json.load(open(AQUI / "presets_texto.json", encoding="utf-8"))
C = CFG["comun"]
K = C["escala"]  # 720x1280 -> 1080x1920
CAT = CFG["catalogo"]   # 29-09: GDR · ubicación · permisos por preset (Leandro) — lo usa ugc_dinamico


def catalogo(preset):
    """{"gdr", "familia", "ubicacion", "permisos", "estado"} del preset (29-09)."""
    d = CAT["presets"].get(preset, {})
    return {"gdr": d.get("gdr", 2), "familia": d.get("familia", ""), "ubicacion": d.get("ubicacion", "espacio"),
            "permisos": d.get("permisos", []), "estado": d.get("estado", "vigente")}

# nombre de familia para libass · archivo en el banco · capHeight · winAscent · winDescent · unitsPerEm
FUENTES = {
    "anton":      ("Anton", "Anton/Anton-Regular.ttf", 1760, 2876, 674, 2048),
    "bebas":      ("Bebas Neue", "BebasNeue/BebasNeue-Regular.ttf", 700, 950, 350, 1000),
    "montserrat": ("Montserrat SemiBold", "Montserrat/static/Montserrat-SemiBold.ttf", 700, 1109, 453, 1000),
}
LAYER0 = 5  # por encima de las capas del subtítulo normal (0-2)
ESTILO = "Style: Preset,Anton,100,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,2,0,0,0,1"
FUNCIONALES = {"en", "y", "o", "e", "u", "a", "de", "la", "el", "los", "las"}
CONJ = {"y", "o", "e", "u"}
NUMPAL = {"uno": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6, "siete": 7, "ocho": 8, "nueve": 9,
          "diez": 10, "veinte": 20, "treinta": 30, "cuarenta": 40, "cincuenta": 50, "cien": 100, "mil": 1000}


# ───────────────────────── utilidades ─────────────────────────
def norm(t):
    t = unicodedata.normalize("NFD", (t or "").lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn" and c.isalnum())


def cs(t):
    t = max(0.0, t); h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def _r2(t):
    return round(t + 1e-9, 2)


def fs_de_cap(fuente, cap720):
    _, _, cap, wa, wd, _ = FUENTES[fuente]
    return cap720 * K * (wa + wd) / cap


_PIL = {}
def _ancho_pil(texto, fuente, fs):
    """ancho de avance (px de pantalla) del texto a \\fs fs, SIN el interletrado/espaciado del tramo (el `ancho` de antes de P12)."""
    fam, rel, cap, wa, wd, upem = FUENTES[fuente]
    size = max(1, int(round(fs * upem / (wa + wd) * 4)))  # x4 para medir fino
    key = (fuente, size)
    if key not in _PIL: _PIL[key] = ImageFont.truetype(str(BANCO / rel), size)
    return _PIL[key].getlength(texto) / 4.0


def ancho(texto, fuente, fs):
    """ancho de avance (px de pantalla) del texto a \\fs fs — el que usa libass para alinear. P12 (XCEPTION 17-11): dentro de un
    tramo con `palabras_tracking` / `espaciado_palabras` suma lo que agregan los \\fsp de `_pintar` (así parten y centran bien);
    sin esas claves = `_ancho_pil` (el de siempre)."""
    w = _ancho_pil(texto, fuente, fs)
    return w + _extra_layout(texto, fuente, fs) if (_PTRK[0] or _ESP[0]) else w


# ── P12 TEXTO-LAYOUT (XCEPTION 17-11): claves OPCIONALES del spec; sin ellas nada cambia (golden: test_texto_layout.py) ──
_PTRK = [None]   # "palabras_tracking": [{"w", "pct"?}] → {norm(palabra): pct} — interletra de ESA palabra (D11), por ancla textual
_ESP = [None]    # "espaciado_palabras": k → cada espacio mide ×k (S10; 1 < k ≤ ESPACIADO_MAX)
_JUST = [None]   # "justificar": true | fracción → el renglón se estira a ese ancho repartiendo en los espacios (S10)
_PAL = [None]    # palabras dichas del tramo (las mismas que recibe el preset): el TIPEO las sigue
_LA = [None]     # "linea_activa": estado del 2.º pase de `correr` (t0 del renglón siguiente por elemento + la curva)
TRACKING_PCT = 60       # D11 (fichas 38 R2/R6/R8): interletra +40-80 % del em → el medio; mismo % que `tracking_pct` de subs.py
ESPACIADO_MAX = 4       # S10 (fichas 33/21/37/32): espacio entre palabras ×3 hasta ×4
JUSTIFICA_ANCHO = 0.90  # S10 (ficha 37 R1/R3): renglones justificados al 90 % del ancho
OCULTO = "{\\1a&HFF&\\3a&HFF&\\4a&HFF&}"   # TIPEO: lo que falta tipear va invisible (el renglón no se mueve: misma caja que el quieto)


def _px_trk(pct, fuente, fs):
    """% de tracking → px (convención `tracking_pct` de subs.py: % del tamaño PIL = el em de la fuente a \\fs fs)."""
    _, _, _, wa, wd, upem = FUENTES[fuente]
    return fs * upem / (wa + wd) * float(pct) / 100.0


def _extra_layout(texto, fuente, fs):
    """px que suman al renglón el tracking por palabra ((letras−1)·px: el \\fsp vuelve a 0 antes de la última) y el espaciado."""
    ex = 0.0
    if _PTRK[0]:
        for w in texto.split():
            p = _PTRK[0].get(norm(w))
            if p and len(w) > 1: ex += (len(w) - 1) * _px_trk(p, fuente, fs)
    if _ESP[0]: ex += texto.count(" ") * (_ESP[0] - 1) * _ancho_pil(" ", fuente, fs)
    return ex


_TOPE = [None]  # 28-09 (ugc-dinámico): "ancho_max" del spec = tope de ancho de TODO renglón del tramo (fracción de 1080)
_LECT_ON = [False]   # 29-09: "lectura": true del spec → los renglones cortos entran antes (lectura mínima)
_T_INI = [None]      # 29-09: entrada del primer renglón del tramo (tope del adelanto en presets que acumulan)
_MIN_T0 = [None]     # 29-09: "retraso_s" del spec → ningún renglón del tramo entra antes de (1ª palabra + retraso)
_DY = [0.0]     # 28-09 (ugc-dinámico): "dy" del spec = px (1080x1920) que se corre el tramo entero en vertical


EST = C["estandar"]            # 28-09: tamaño ESTÁNDAR = el medido de «Prestarles ATENCIÓN» (piso de todo renglón)
MAX_LETRAS = C.get("max_letras", 34)


_DX = [0.0]      # 07-10: "dx" del spec
_PCOL = [None]   # (11-10, editor de retoques V6) "palabras_color" del spec: {norm(palabra): color ASS} → {\1c} en línea; None = como siempre
_SMUL = [1.0]    # (11-10, editor de retoques V8a) "sombra" del spec: factor 0-2.2 sobre el halo de ESE texto (1.0 = como siempre)
_ENT = [None]    # (11-10, editor de retoques V9c) "entrada" del spec: {"tipo": corte|fundido|sube|pop|revela, "ms"} → pisa la anim de ENTRADA de todo el tramo; None = la del preset
_SAL = [None]    # (11-10, editor de retoques V10a) "salida" del spec: {"tipo": corte|fundido|baja, "ms"} → los últimos `ms` de cada renglón se funden (baja: además bajan); None = como siempre (de golpe)
_EST_F = [1.0]   # 07-10: "est_f" del spec = factor del estándar de texto en pantalla (texto_estandar.py: ascendente 49 px)


_SUB_CAP = [None]    # 21-10: altura de mayúscula (px 1080) del SUBTÍTULO de la pieza; None = sin piso (muestras sueltas)


def fijar_sub(fontname, fontsize, bold=0, edit_dir=None):
    """21-10 (PISO = SUB): lo llama subs.py antes de `eventos` con el Style Sub del master.ass. Devuelve el cap en px."""
    import sys as _s
    _s.path.insert(0, str(AQUI.parent / "comun"))
    import texto_estandar as TE
    _SUB_CAP[0] = TE.tinta_ass(fontname, float(fontsize), bool(bold), edit_dir, "H")
    return _SUB_CAP[0]


def piso_cap(fuente):
    """cap (px a 720) mínimo del renglón: la chica (Montserrat) 40, la GRANDE (Anton/Bebas) 96 — Leandro 28-09.
    07-10: × `est_f` del spec (default 1 → nada cambia en las tandas que no lo piden)."""
    f = _EST_F[0]
    if _SUB_CAP[0]:   # 21-10 (Leandro, PISO = SUB): el renglón chico mide ≥ el sub (altura de mayúscula); el GRANDE escala igual (proporción)
        f = max(f, (_SUB_CAP[0] + 0.6) / (EST["chico_cap"] * K))
    return (EST["chico_cap"] if fuente == "montserrat" else EST["grande_cap"]) * f


def cap_px(fuente, fs):
    _, _, cap, wa, wd, _ = FUENTES[fuente]
    return fs * cap / (wa + wd)


def letras(t):
    """letras + dígitos (sin espacios ni signos) — la unidad del «máximo 34 letras por preset»."""
    return len(norm(t))


def fs_ajustado(texto, fuente, cap720, ancho_max):
    """(sólo coro_acumulado) tamaño con PISO estándar; se achica sólo si ni así entra a lo ancho."""
    if _TOPE[0]: ancho_max = min(ancho_max, _TOPE[0])
    fs = fs_de_cap(fuente, max(cap720, piso_cap(fuente)))
    w = ancho(texto, fuente, fs); lim = ancho_max * 1080
    return fs * lim / w if w > lim else fs


def _partir(pals, fuente, fs, lim):
    """menor nº de renglones con todos ≤ lim (a igual nº, el más ancho lo más angosto posible) → (líneas, ancho máx)."""
    n = len(pals)
    for nl in range(1, n + 1):
        memo = {}
        def f(i, k):
            if (i, k) in memo: return memo[(i, k)]
            if k == 1:
                r = (ancho(" ".join(pals[i:]), fuente, fs), ())
            else:
                r = (1e18, ())
                for j in range(i + 1, n - k + 2):
                    w = ancho(" ".join(pals[i:j]), fuente, fs)
                    if w >= r[0]: break
                    sub = f(j, k - 1); m = max(w, sub[0])
                    if m < r[0]: r = (m, (j,) + sub[1])
            memo[(i, k)] = r
            return r
        m, cortes = f(0, nl)
        if m <= lim or nl == n:
            b = (0,) + cortes + (n,)
            return [" ".join(pals[b[q]:b[q + 1]]) for q in range(nl)], m


def renglones(texto, fuente, cap720, ancho_max):
    """28-09 (Leandro: «tamaño como el de 'Prestarles ATENCIÓN'» · «no debes hacer demasiado pequeño las letras»)
    → (fs, [líneas], achicado). El tamaño del preset (nunca menos que el ESTÁNDAR) se conserva: si el renglón no
    entra a lo ancho, primero se achica hasta el estándar y, si ni así, se PARTE en líneas (balanceadas). Sólo una
    palabra sola más ancha que el cuadro a tamaño estándar se achica (achicado=True: el gate lo informa)."""
    if _TOPE[0]: ancho_max = min(ancho_max, _TOPE[0])
    lim = ancho_max * 1080
    piso = piso_cap(fuente)
    fs = fs_de_cap(fuente, max(cap720, piso)); fs_piso = fs_de_cap(fuente, piso)
    w = ancho(texto, fuente, fs)
    if w <= lim: return fs, [texto], False
    if ancho(texto, fuente, fs_piso) <= lim: return fs * lim / w, [texto], False
    lineas, m = _partir(texto.split(), fuente, fs_piso, lim)
    if m * fs / fs_piso <= lim: return fs, lineas, False
    return fs_piso * lim / m, lineas, m > lim


def _aire(sup, inf):
    """aire (px 1080) entre dos líneas apiladas: descendentes del de arriba + tilde del de abajo + 12."""
    (ts, fs_s, f_s), (ti, fs_i, f_i) = sup, inf
    d = (0.30 if re.search(r"[gjpqy,;Q]", ts) else 0.05) * cap_px(f_s, fs_s)
    t = (0.24 if re.search(r"[ÁÉÍÓÚÑÜ]", ti) else 0.08) * cap_px(f_i, fs_i)
    return d + t + 12


def pila(items, base_ref, ancla="abajo"):
    """items = [(texto, fs, fuente)] de arriba hacia abajo → bases (px 1080). ancla «abajo»: la ÚLTIMA en base_ref;
    «arriba»: la PRIMERA en base_ref."""
    n = len(items); b = [0.0] * n
    if not n: return b
    if ancla == "abajo":
        b[-1] = base_ref
        for k in range(n - 2, -1, -1):
            b[k] = b[k + 1] - cap_px(items[k + 1][2], items[k + 1][1]) - _aire(items[k], items[k + 1])
    else:
        b[0] = base_ref
        for k in range(1, n):
            b[k] = b[k - 1] + _aire(items[k - 1], items[k]) + cap_px(items[k][2], items[k][1])
    return b


def _alfa(op):
    return "&H%02X&" % max(0, min(255, int(round((1 - op) * 255))))


def _ease(u):  # ease-out cuadrática: 57 % / 84 % a 1/3 y 2/3 (medido en el zoom de P7: 57/84)
    u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 2


def es_grande(r):
    return not any(ch.islower() for ch in r)


def limpio(t, grande=False):
    t = t.strip().rstrip(".,;:!…\"”'").lstrip("\"“'")
    return t.upper() if grande else t


def color(spec, cfg):
    # 03-10 (Leandro: «el estándar es sin el amarillo»): sin acento pedido, blanco (antes caía en el amarillo del karaoke)
    return C["colores"][spec.get("acento") or cfg.get("acento_default", "blanco")]


# ───────────────────────── el ELEMENTO animado ─────────────────────────
LECT = CAT["frecuencia"]["lectura"]


def _col_ass(c):
    """«dorado» | «amarillo» | «blanco» | «#RRGGBB» | «&HBBGGRR&» → «&HBBGGRR&» (None si no se entiende)."""
    c = str(c or "").strip()
    if c in C["colores"]:
        return C["colores"][c]
    if c.startswith("&H"):
        return c if c.endswith("&") else c + "&"
    h = c.lstrip("#")
    if len(h) == 6:
        try:
            int(h, 16)
            return f"&H{h[4:6]}{h[2:4]}{h[0:2]}&".upper()
        except ValueError:
            pass
    return None


def _mapa_pcol(lista):
    """[{"w": "gratis", "color": "dorado"}] → {norm(w): «&H…&»} (V6: color por palabra DENTRO del renglón; el tamaño y la fuente no
    cambian, así que el ancho medido sigue valiendo). Una palabra repetida en el mismo preset se pinta en todas sus apariciones."""
    m = {}
    for e in (lista or []):
        c = _col_ass(e.get("color"))
        if c and e.get("w"):
            m[norm(e["w"])] = c
    return m or None


def _mapa_trk(lista):
    """P12 (D11): [{"w": "silencio", "pct": 60}] → {norm(w): pct} (forma copiada de `_mapa_pcol`: la palabra la NOMBRA el spec, ancla
    textual — nunca por densidad). Sin "pct" = TRACKING_PCT; se recorta a 0-150 %."""
    m = {}
    for e in (lista or []):
        if isinstance(e, dict) and e.get("w"):
            p = max(0.0, min(150.0, float(e.get("pct") if e.get("pct") is not None else TRACKING_PCT)))
            if p: m[norm(e["w"])] = p
    return m or None


def _pintar(texto, base, fuente=None, fs=None, just_px=0.0):
    """(V6) color por palabra + (P12) \\fsp por palabra (tracking) y en los espacios (espaciado ×k + justificado `just_px`).
    Sin ninguna de esas claves = el mismo texto; sólo color = el ASS de siempre."""
    if not (_PCOL[0] or _PTRK[0] or _ESP[0] or just_px):
        return texto
    def f(mo):
        w = mo.group(0)
        p = _PTRK[0].get(norm(w)) if (_PTRK[0] and fuente) else None
        if p and len(w) > 1:   # D11: la interletra vuelve a 0 ANTES de la última letra (no ensancha el espacio de después)
            w = "{\\fsp%.1f}" % _px_trk(p, fuente, fs) + w[:-1] + "{\\fsp0}" + w[-1]
        c = _PCOL[0].get(norm(mo.group(0))) if _PCOL[0] else None
        return w if not c else "{\\1c" + c + "}" + w + "{\\1c" + base + "}"
    t = re.sub(r"\S+", f, texto)
    sp = ((_ESP[0] - 1) * _ancho_pil(" ", fuente, fs) if (_ESP[0] and fuente) else 0.0) + (just_px or 0.0)
    return t.replace(" ", "{\\fsp%.1f} {\\fsp0}" % sp) if sp > 0.05 else t


_FZA = [None]   # 29-09: silueta_fuerza del job (subs.py la fija con fijar_fuerza); None = fuerza_default


def fijar_fuerza(f):
    _FZA[0] = None if f is None else float(f)


def sombra():
    """29-09: el halo negro escalado por la fuerza de la pieza (la elige qa_contraste_render contra el umbral)."""
    s = C["sombra"]; f = _FZA[0] if _FZA[0] is not None else s["fuerza_default"]
    if _SMUL[0] != 1.0: f = f * _SMUL[0]   # V8a: halo de este texto × factor (el editor de retoques)
    return {"bord": max(1, round(s["bord_max"] * f)), "blur": max(1, round(s["blur_max"] * f)), "op": min(1.0, f),
            "shad": s.get("shad", 0), "shad_op": s.get("shad_op", 0)}


def lectura(txt, piso=None):
    """29-09 (Leandro: «cada elemento debe mantenerse el suficiente tiempo MÍNIMO para que el espectador lo pueda
    leer»): segundos mínimos en pantalla = max(piso, letras / 17)."""
    return max(LECT["piso_elemento_s"] if piso is None else piso, letras(txt) / LECT["letras_por_s"])


ENTRADAS = ("corte", "fundido", "sube", "baja", "pop", "revela", "derecha", "izquierda")   # V9c (+V11a lados, +V21 «baja»): vocabulario de la ENTRADA de un texto (editor de retoques)
ENTRADAS = ENTRADAS + _EN.tipos("texto")   # XCEPTION 17-11 (P1): + las curvas MEDIDAS de entradas.json (blur, blur_lento, sube_borde, asienta, desliza_blur)
ENTRADAS = ENTRADAS + ("tipeo",)   # XCEPTION 17-11 (P12, S09): letra a letra con cursor (`_anim_tipeo`; números en entradas.json «tipeo»)
ALTO_CUADRO = 1920   # P1: borde de abajo del cuadro (px) para `desde_borde` (sube_borde / desliza_blur arrancan enteros afuera)
SALIDAS = ("fundido", "baja", "sube", "derecha", "izquierda")   # V10a (+V11a lados, +V21 «sube»)
LADO_PX = 160   # V11a: recorrido lateral (px de 1080) de la entrada/salida «derecha»/«izquierda»
# 21-10 (Leandro): apertura POR RENGLÓN y DIRECCIONAL (barrido = clip rectangular que avanza). Sólo si el spec trae
# `renglones` con ítems que llevan "entrada" (los del editor V21 llevan "lado"/"texto": otra cosa, no se tocan).
BARRIDOS = ("izq_der", "der_izq", "abajo_arriba", "arriba_abajo")
BARRIDO_MS = 220
_RL = [None]   # lista de ítems por renglón (en orden de dibujo) del tramo en curso; None = como siempre
_RC = [0]      # contador de renglones dibujados en el tramo en curso
_RT = [None]   # `textos` del spec del tramo en curso (para ligar cada renglón dibujado a su ítem aunque el preset lo parta por ancho)


def _renglon_ov(texto):
    """→ ítem de `renglones` que le toca al renglón que se está dibujando (por "texto" si lo trae, si no por orden), o None."""
    if not _RL[0]: return None
    k = _RC[0]; _RC[0] += 1
    nt = " " + " ".join(norm(w) for w in str(texto).split()) + " "
    for it in _RL[0]:   # por "texto" del ítem (igual o contenido en él: un renglón que el preset partió por ancho)
        if it.get("texto") and nt in " " + " ".join(norm(w) for w in str(it["texto"]).split()) + " ": return it
    cand = [it for it in _RL[0] if not it.get("texto")]
    # por posición en `textos` del spec (renglón i = ítem i); un renglón partido por ancho conserva el ítem de su texto
    for i, t in enumerate(_RT[0] or []):
        if nt in " " + " ".join(norm(w) for w in str(t).split()) + " ":
            return cand[i] if i < len(cand) else None
    return cand[k] if k < len(cand) else None


def _lista_renglones(sp):
    """ítems de sp["renglones"] que son APERTURA por renglón (llevan "entrada" y no "lado")."""
    r = [it for it in (sp.get("renglones") or []) if isinstance(it, dict) and it.get("entrada") and not it.get("lado")]
    return r or None


def _anim_entrada(e):
    """V9c: {"tipo","ms"} → dict `anim` de `elemento` (fade_ms/op0/mov_ms/sube/pop_ms/pop_de/revela_ms). corte = de golpe."""
    k = e.get("tipo"); ms = int(max(30, min(1500, float(e.get("ms") or (90 if k == "pop" else 200)))))   # V11: Pop = 90 ms si no trae ms
    if k == "fundido": return {"fade_ms": ms, "op0": 0.0}
    if k == "sube": return {"fade_ms": ms, "op0": 0.0, "mov_ms": ms, "sube": 30}
    if k == "baja": return {"fade_ms": ms, "op0": 0.0, "mov_ms": ms, "sube": -30}   # V21: parte 30 px más arriba y baja a su lugar
    if k in ("derecha", "izquierda"): return {"fade_ms": ms, "op0": 0.0, "mov_ms": ms, "sube": 0, "lado": 1 if k == "derecha" else -1}   # V11a
    if k == "pop": return {"fade_ms": min(ms, 120), "op0": 0.0, "pop_ms": ms, "pop_de": 0.6}
    if k == "revela": return {"revela_ms": ms}
    if k == "tipeo": return _anim_tipeo(e)   # XCEPTION 17-11 (P12): letra a letra + cursor
    if k in _EN.tipos("texto"): return _anim_curva(e)   # XCEPTION 17-11 (P1): curva medida (blur, blur_lento, sube_borde, asienta, desliza_blur)
    return {"fade_ms": 0, "op0": 1.0, "mov_ms": 0, "sube": 0}


def _anim_tipeo(e):
    """XCEPTION 17-11 (P12 TEXTO-LAYOUT, S09): {"tipo": "tipeo", "cps"?, "cursor"?} → {"tipeo": {...}} para `elemento` (forma copiada de
    `_anim_curva`: los números los da `_EN.curva("tipeo")` = entradas.json, acá no hay ninguno). Con VOZ (`_PAL` del tramo) cada palabra
    entra cuando se dice y sus letras se reparten en `fraccion_palabra` de su duración (forma de scripts/plan/buscador_tipeado.py);
    sin voz que coincida, o con `cps` pedido, ritmo fijo = cps (tabla: fps/cuadros = 15 car/s, recortado a `cps_rango` 12-30).
    `cursor: false` = sin la barra."""
    c = _EN.curva("tipeo")
    lo, hi = c["cps_rango"]
    pedido = e.get("cps")
    cps = max(float(lo), min(float(hi), float(pedido))) if pedido else c["fps"] / float(c["cuadros"])
    return {"tipeo": {"cps": cps, "forzar_cps": bool(pedido), "cursor": e.get("cursor") is not False,
                      "fraccion": float(c["fraccion_palabra"]), "cursor_ancho_cap": float(c["cursor_ancho_cap"]),
                      "cursor_px_min": float(c["cursor_px_min"]), "cursor_alto_cap": [float(v) for v in c["cursor_alto_cap"]]}}


def _tiempos_voz(texto, frac, ref):
    """TIPEO con voz: instante de cada CARÁCTER de `texto` siguiendo a las palabras dichas del tramo (`_PAL`). Forma de
    buscador_tipeado.py: letra k de una palabra de n en s + (e − s)·(k/n)·frac; el espacio entra al terminar la palabra (o cuando
    empieza la siguiente, si es antes). La 1.ª palabra se busca por texto (norm) con el inicio más cerca de `ref` (±1,5 s); las otras
    hacia adelante (hasta 3 palabras). Una palabra que no coincide → None (el que llama usa el cps)."""
    pal = _PAL[0]
    toks = texto.split(" "); js = []; prev = None
    for tok in toks:
        nt = norm(tok)
        if not nt: js.append(None); continue
        cand = [j for j, p in enumerate(pal) if nt in (norm(p["t"]), norm(p["raw"]))]
        cand = ([j for j in cand if abs(pal[j]["s"] - ref) <= 1.5] if prev is None else [j for j in cand if prev < j <= prev + 3])
        if not cand: return None
        j = min(cand, key=lambda j: abs(pal[j]["s"] - ref)) if prev is None else cand[0]
        js.append(j); prev = j
    if prev is None: return None
    tt = []
    for i, (tok, j) in enumerate(zip(toks, js)):
        w = pal[j] if j is not None else None
        tt += [w["s"] + (w["e"] - w["s"]) * (k / len(tok)) * frac if w else None for k in range(len(tok))]
        if i + 1 < len(toks):
            sig = next((pal[x]["s"] for x in js[i + 1:] if x is not None), None)
            tt.append((min(w["e"], sig) if sig is not None else w["e"]) if w else None)
    pri = next(v for v in tt if v is not None)
    for k in range(len(tt)):   # signos sueltos («—», «+»): con lo anterior (al principio, con la 1.ª palabra)
        if tt[k] is None: tt[k] = tt[k - 1] if k else pri
    return tt


def _tiempos_tipeo(texto, t0, t1, tip, ref):
    """→ (instante de cada carácter, "audio"|"cps"). Nunca antes de t0 ni después de t1 − 0,05 (queda el renglón quieto).
    cps: carácter c en t0 + c/cps; si no entra, se comprime al 60 % de la ventana (o hasta 0,3 s antes del fin)."""
    n = len(texto)
    tt = None if (tip.get("forzar_cps") or not _PAL[0]) else _tiempos_voz(texto, tip["fraccion"], ref)
    if tt and tt[0] < t1 - 0.1:
        tt = [min(max(v, t0), t1 - 0.05) for v in tt]
        for k in range(1, n): tt[k] = max(tt[k], tt[k - 1])
        return tt, "audio"
    paso = 1.0 / tip["cps"]; tope = max(t1 - t0 - 0.3, 0.6 * (t1 - t0))
    if n > 1 and (n - 1) * paso > tope: paso = tope / (n - 1)
    return [t0 + k * paso for k in range(n)], "cps"


def _partir_visible(texto_ass, c):
    """texto con tags → (lo que contiene los primeros `c` caracteres visibles, el resto). Los {tags} no cuentan."""
    i = n = 0
    while i < len(texto_ass) and n < c:
        if texto_ass[i] == "{":
            i = texto_ass.index("}", i) + 1; continue
        n += 1; i += 1
    return texto_ass[:i], texto_ass[i:]


def _avance(texto_ass, c, fuente, fs):
    """px de avance de los primeros `c` caracteres visibles como los pone libass: PIL + el \\fsp vigente después de cada letra."""
    pre = _partir_visible(texto_ass, c)[0]; fsp = 0.0; extra = 0.0; i = 0; vis = []
    while i < len(pre):
        if pre[i] == "{":
            j = pre.index("}", i)
            for v in re.findall(r"\\fsp(-?[\d.]+)", pre[i:j]): fsp = float(v)
            i = j + 1; continue
        vis.append(pre[i]); extra += fsp; i += 1
    return _ancho_pil("".join(vis), fuente, fs) + extra


def _anim_curva(e):
    """XCEPTION 17-11 (P1 ENTRADAS-TEXTO): {"tipo": <tipo de entradas.json>, "ms"?, "desde"?} → el MISMO dict `anim` que las ramas
    `sube` y `pop` de `_anim_entrada` (forma copiada de ellas; los números NO van acá: `scripts/comun/entradas.py` los lee de
    `scripts/comun/decisiones/entradas.json`). Claves de siempre: fade_ms/op0 (opacidad), mov_ms/sube (px@720)/lado, pop_ms/pop_de
    (escala desde el centro: «asienta» 1,17 → 1). Claves NUEVAS (sólo existen con estas entradas; sin ellas `elemento` = el de hoy):
      blur0 + blur_ms  desenfoque del GLIFO (sigma px 1080) que va a 0 → en el ASS, relleno \\bord0\\blur + halo en capa hueca
      desde_borde      'abajo'|'arriba': el recorrido sale del BORDE del cuadro (`elemento` mide la distancia; arranca entero afuera)
      ease             la curva medida (out_quad = `_ease` de la casa · out_cubic = A01); sin la clave, `_ease`
    `desde` (opcional): 'derecha'|'izquierda' = T01 (+ recorrido lateral LADO_PX) · 'abajo'|'arriba' = el borde de sube_borde/desliza_blur."""
    ms = e.get("ms")
    c = _EN.curva(e["tipo"], int(max(30, min(1500, float(ms)))) if ms else None)
    ms = c["ms"]
    a = {"ease": c["ease"]}
    if c["op0"] < 1: a.update(fade_ms=ms, op0=c["op0"])
    if c["sube_px"]: a.update(mov_ms=ms, sube=c["sube_px"] / K)
    if c["escala0"] != 1: a.update(pop_ms=ms, pop_de=c["escala0"])
    if c["blur_px"]: a.update(blur0=c["blur_px"], blur_ms=ms)
    d = e.get("desde")
    if d in ("derecha", "izquierda"): a.update(mov_ms=ms, lado=1 if d == "derecha" else -1); a.setdefault("sube", 0)
    borde = (d if d in ("abajo", "arriba") else c["desde_borde"]) if c["desde_borde"] else None
    if borde: a.update(mov_ms=ms, desde_borde=borde); a.setdefault("sube", 0)
    return a


def elemento(texto, fuente, fs, x, base, an, t0, t1, col, anim, capa, op_final=1.0, luego=None, meta=None, rol="", ancla=None,
             desde="auto", lect_s=None):
    """`lect_s` (07-10 tarde): lectura mínima a cumplir en vez de la del renglón solo (el par chico+GRANDE entero).
    `desde` (29-09, lectura mínima): hasta dónde puede ADELANTARSE la entrada si el renglón no llega a su tiempo
    de lectura — «auto» = el primer renglón del tramo (presets que acumulan); un número = ese instante (presets que
    reemplazan: el inicio de su par/ítem); None = no se adelanta. Sólo con "lectura": true en el spec."""
    texto = fijas_mayus(texto)
    ov = _renglon_ov(texto)   # 21-10: apertura por renglón (None = como siempre)
    t0_voz = t0
    if _MIN_T0[0] is not None and t0 < _MIN_T0[0]:   # 29-09: "retraso_s" — el tramo entra más tarde (lectura del anterior)
        t0 = min(_MIN_T0[0], t1 - 0.05)
    if _LECT_ON[0]:
        if _T_INI[0] is None: _T_INI[0] = t0
        lim = _T_INI[0] if desde == "auto" else desde
        need = lectura(texto) if lect_s is None else lect_s
        if lim is not None and t1 - t0 < need: t0 = max(min(lim, t0), t1 - need)
        if _MIN_T0[0] is not None: t0 = max(t0, min(_MIN_T0[0], t1 - 0.05))
    """Un renglón: entra en t0 con fade (op0→1) + sube (ease-out) + pop de escala; queda hasta t1
    (sin animación de salida, como la referencia). `base` = línea de base en px 1080x1920, `an` 1/2/3
    = izq/centro/der con el borde inferior de ASS. `luego` = [(t_abs_ini, t_abs_fin, tags)] extra
    en el tramo estático (p. ej. la palabra fantasma que pasa a blanco).
    libass alinea abajo con el DESCENSO de la fuente (winDescent), no con la base: se corrige acá."""
    if ov and float(ov.get("desfase") or 0) > 0:   # 21-10: desfase (ms) de ESTE renglón respecto del instante en que le toca entrar
        t0 = min(t0 + float(ov["desfase"]) / 1000.0, t1 - 0.05)
    if t1 - t0 < 0.05: t1 = t0 + 0.05
    if _ENT[0]: anim = _anim_entrada(_ENT[0])   # V9c: la entrada elegida en el editor pisa la del preset
    barrido = None
    if ov:   # 21-10: la entrada de ESTE renglón pisa la del preset y la del tramo
        ent = ov["entrada"]; ent = ent if isinstance(ent, dict) else {"tipo": ent}
        if ov.get("ms") and not ent.get("ms"): ent = dict(ent, ms=ov["ms"])
        if ent.get("tipo") in BARRIDOS:
            barrido = (ent["tipo"], int(max(30, min(1500, float(ent.get("ms") or BARRIDO_MS)))))
            anim = {"fade_ms": 0, "op0": 1.0, "mov_ms": 0, "sube": 0}
        elif ent.get("tipo") in ENTRADAS: anim = _anim_entrada(ent)
    x = x + _DX[0]        # 07-10: "dx" del spec corre TODO el tramo en horizontal (px 1080)
    base = base + _DY[0]   # 28-09 (ugc-dinámico): "dy" del spec corre TODO el tramo en vertical (0 = medida de la ref)
    jpx = wx = 0.0   # P12 (S10) JUSTIFICADO: px de más en cada espacio (renglón de ≥ 2 palabras), márgenes simétricos según el anclaje
    if _JUST[0] and texto.count(" "):
        lim = 1080 * _JUST[0]
        lim = min(lim, 2 * min(x, 1080 - x) if an in (2, 5) else (1080 - 2 * x if an == 1 else 2 * x - 1080))
        w_nat = ancho(texto, fuente, fs)
        if lim > w_nat: jpx = (lim - w_nat) / texto.count(" "); wx = jpx * texto.count(" ")
    tip = anim.get("tipeo")   # P12 (S09) TIPEO: instante de cada letra (con voz = la voz; sin = cps de la tabla)
    if tip:
        tt, modo_tip = _tiempos_tipeo(texto, t0, t1, tip, ancla if ancla is not None else t0_voz)
        t0 = tt[0]
    dim = None   # P12 (D09) LÍNEA ACTIVA: cuando entra el renglón siguiente, éste pasa a historial (difuminado, 30 %)
    if _LA[0] is not None and meta is not None:
        k_la = _LA[0]["k"]; _LA[0]["k"] += 1
        nt = _LA[0]["sig"][k_la] if k_la < len(_LA[0]["sig"]) else None
        if nt is not None and nt < t1 - 0.05:
            c_la = _LA[0]["curva"]
            dim = (nt, f"\\bord0\\blur{c_la['blur_ass']:g}\\1a{_alfa(c_la['op_historial'] * op_final)}\\3a&HFF&\\4a&HFF&")
            luego = list(luego or []) + [(nt, nt + c_la["ms"] / 1000.0, dim[1])]
    fam, _, cap, wa, wd, _ = FUENTES[fuente]
    ypos = base + fs * wd / (wa + wd)
    sh = sombra()   # 29-09: escalado por la fuerza de la pieza (umbral de contraste)
    fade = max(0, anim.get("fade_ms", 0)); op0 = anim.get("op0", 1.0) if fade > 0 else 1.0
    mov = max(0, anim.get("mov_ms", 0)); sube = anim.get("sube", 0) * K if mov > 0 else 0
    popms = max(0, anim.get("pop_ms", 0)); pop0 = anim.get("pop_de", 1.0) if popms > 0 else 1.0
    rev = max(0, anim.get("revela_ms", 0))   # 29-09: revelado de ARRIBA hacia ABAJO (recorte \clip que baja)
    lado = anim.get("lado", 0) * LADO_PX if mov > 0 else 0   # V11a: entrada desde la derecha (+) / izquierda (−)
    bar_ms = barrido[1] if barrido else 0   # 21-10: barrido direccional (clip rectangular que avanza)
    hcap = fs * cap / (wa + wd)
    rv_y0 = base - 1.24 * hcap - 14; rv_y1 = base + 0.32 * hcap + 14   # tilde + descendentes + halo
    # XCEPTION 17-11 (P1): claves que sólo traen las entradas de `_anim_curva` (sin ellas: ease de siempre, sin blur, sin borde)
    ez = (lambda u, _n=anim["ease"]: _EN.ease(_n, u)) if anim.get("ease") else _ease
    blur0 = float(anim.get("blur0") or 0); bms = max(0, anim.get("blur_ms", 0)) if blur0 else 0
    if mov and anim.get("desde_borde"):   # A07/A01: arranca ENTERO fuera del cuadro (caja con tilde+halo) y entra a su lugar
        sube = (ALTO_CUADRO - rv_y0) if anim["desde_borde"] == "abajo" else -rv_y1
    T = max(fade if op0 < 1 else 0, mov if (sube or lado) else 0, popms if pop0 != 1 else 0, rev, bar_ms, bms) / 1000.0
    if barrido:   # caja del renglón (px 1080) + 14 de halo, ANTES de que el pop mueva el ancla
        _w = ancho(texto, fuente, fs) + wx; _x0 = x if an == 1 else (x - _w / 2 if an in (2, 5) else x - _w)
        bx0, bx1 = _x0 - 14, _x0 + _w + 14
    if pop0 != 1:
        # el POP de la referencia crece desde el CENTRO del renglón (sin desplazamiento vertical, P2-P5);
        # libass escala desde el punto de alineación → se pasa a \an5 con el centro calculado.
        w = ancho(texto, fuente, fs) + wx
        x = x + w / 2 if an == 1 else (x - w / 2 if an == 3 else x)
        an = 5; ypos = base + fs / 2 - fs * wa / (wa + wd)
    # 29-09 (Leandro: más contraste texto/a-roll): halo negro denso + sombra negra corrida (\shad, color \4c)
    texto_ass = _pintar(texto, col, fuente, fs, jpx)   # (V6) sin "palabras_color" (ni las claves de P12) = el mismo texto
    base_tags = (f"\\an{an}\\fn{fam}\\fs{fs:.1f}\\b0\\fsp0\\shad{sh.get('shad', 0)}\\4c&H000000&"
                 f"\\bord{sh['bord']}\\blur{sh['blur']}"
                 f"\\1c{col}\\3c&H000000&")

    def estado(ms):
        op = (op0 + (1 - op0) * ez(ms / fade)) if (fade and op0 < 1) else 1.0
        dy = sube * (1 - ez(ms / mov)) if (mov and sube) else 0.0
        sc = (pop0 + (1 - pop0) * ez(ms / popms)) if (popms and pop0 != 1) else 1.0
        op *= op_final
        return op, dy, sc * 100

    def dxe(ms):   # V11a: desplazamiento lateral de la entrada (0 sin «lado»)
        return lado * (1 - ez(ms / mov)) if (mov and lado) else 0.0

    def alf(op):
        return f"\\1a{_alfa(op)}\\3a{_alfa(op * sh['op'])}\\4a{_alfa(op * sh.get('shad_op', 0))}"

    def alf_halo(op, k):   # P1: capa del HALO durante el blur-in — relleno invisible (\1a&HFF&), halo/sombra aparecen con el avance k
        return f"\\1a&HFF&\\3a{_alfa(op * sh['op'] * k)}\\4a{_alfa(op * sh.get('shad_op', 0) * k)}"

    def clip(ms):
        if barrido:   # 21-10: el borde de entrada avanza (ease-out) por la caja; nunca queda un rectángulo vacío (mín. 1 px)
            e = max(0.0, min(1.0, _ease(ms / bar_ms))); k = barrido[0]
            if k == "izq_der": r = (bx0, rv_y0, bx0 + max(1.0, (bx1 - bx0) * e), rv_y1)
            elif k == "der_izq": r = (bx1 - max(1.0, (bx1 - bx0) * e), rv_y0, bx1, rv_y1)
            elif k == "abajo_arriba": r = (bx0, rv_y1 - max(1.0, (rv_y1 - rv_y0) * e), bx1, rv_y1)
            else: r = (bx0, rv_y0, bx1, rv_y0 + max(1.0, (rv_y1 - rv_y0) * e))
            return "\\clip(%.0f,%.0f,%.0f,%.0f)" % r
        if not rev: return ""
        y = rv_y0 + (rv_y1 - rv_y0) * _ease(ms / rev)
        return f"\\clip(0,{rv_y0:.0f},1080,{y:.0f})"

    out = []
    t = _r2(t0)
    if T > 0 and t1 - t0 > T:
        seg = C["segmento_ms"] / 1000.0
        n = max(1, int(math.ceil(T / seg - 1e-6)))
        bnd = sorted({_r2(t0 + k * T / n) for k in range(n + 1)})
        for a, b in zip(bnd[:-1], bnd[1:]):
            dur = int(round((b - a) * 1000))
            opa, dya, sca = estado((a - t0) * 1000); opb, dyb, scb = estado((b - t0) * 1000)
            dxa, dxb = dxe((a - t0) * 1000), dxe((b - t0) * 1000)
            pos = (f"\\move({x + dxa:.1f},{ypos + dya:.1f},{x + dxb:.1f},{ypos + dyb:.1f},0,{dur})" if (abs(dya - dyb) > 0.05 or abs(dxa - dxb) > 0.05)
                   else f"\\pos({x + dxa:.1f},{ypos + dya:.1f})")
            if blur0:
                # P1 (XCEPTION 17-11) blur-in del GLIFO. libass con \bord>0 desenfoca SÓLO el borde (medido): mientras entra van 2 líneas
                # en la misma capa — el halo HUECO (aparece con el avance) y encima el relleno en \bord0\shad0 con \blur → 0
                # (`_EN.blur_ass`: sigma px 1080 × 1,2 medido). Halo hueco + relleno \bord0 nítido = la línea normal: el tramo
                # estático de abajo es el de siempre.
                ka, kb = ez((a - t0) * 1000 / bms), ez((b - t0) * 1000 / bms)
                bla, blb = _EN.blur_ass(blur0 * (1 - ka)), _EN.blur_ass(blur0 * (1 - kb))
                esc_a, esc_b = f"\\fscx{sca:.1f}\\fscy{sca:.1f}{clip((a - t0) * 1000)}", f"\\fscx{scb:.1f}\\fscy{scb:.1f}{clip((b - t0) * 1000)}"
                out.append(f"Dialogue: {capa},{cs(a)},{cs(b)},Preset,,0,0,,{{{base_tags}{pos}{alf_halo(opa, ka)}{esc_a}"
                           f"\\t(0,{dur},{alf_halo(opb, kb)}{esc_b})}}{texto_ass}")
                out.append(f"Dialogue: {capa},{cs(a)},{cs(b)},Preset,,0,0,,{{{base_tags}\\bord0\\shad0\\blur{bla:g}{pos}\\1a{_alfa(opa)}{esc_a}"
                           f"\\t(0,{dur},\\blur{blb:g}\\1a{_alfa(opb)}{esc_b})}}{texto_ass}")
                continue
            tr = f"\\t(0,{dur},{alf(opb)}\\fscx{scb:.1f}\\fscy{scb:.1f}{clip((b - t0) * 1000)})"
            out.append(f"Dialogue: {capa},{cs(a)},{cs(b)},Preset,,0,0,,{{{base_tags}{pos}{alf(opa)}"
                       f"\\fscx{sca:.1f}\\fscy{sca:.1f}{clip((a - t0) * 1000)}{tr}}}{texto_ass}")
        t = bnd[-1]
    if tip:   # P12 TIPEO: un evento por estado — lo tipeado visible + el resto OCULTO (misma caja: el renglón no se mueve); el último = el quieto
        est = []
        for c in range(1, len(texto) + 1):
            a = _r2(tt[c - 1])
            if est and est[-1][0] == a: est[-1] = (a, c)
            else: est.append((a, c))
        for (a, c), (b, _) in zip(est[:-1], est[1:]):
            pre, resto = _partir_visible(texto_ass, c)
            out.append(f"Dialogue: {capa},{cs(a)},{cs(b)},Preset,,0,0,,{{{base_tags}\\pos({x:.1f},{ypos:.1f}){alf(op_final)}}}{pre}{OCULTO}{resto}")
        t = est[-1][0]
    extra = ""
    for (la, lb, tags) in (luego or []):
        ra = max(0, int(round((la - t) * 1000))); rb = max(ra + 1, int(round((lb - t) * 1000)))
        extra += f"\\t({ra},{rb},{tags})"
    t_fin_est = t1
    if _SAL[0]:
        # V10a: SALIDA = el espejo de la entrada. Los últimos `ms` del renglón: opacidad → 0 (fundido) y, en «baja», además baja `sube` px
        # (ease-in). Sin la clave, esta rama no corre (mismo ASS). El tramo estático se acorta; el cambio de color `luego` queda en él.
        ms_s = int(max(30, min(1500, float(_SAL[0].get("ms") or 200))))
        ts = max(0.05, min(ms_s / 1000.0, t1 - t - 0.05))
        if t1 - t > 0.1:
            t_fin_est = _r2(t1 - ts)
            dur = int(round((t1 - t_fin_est) * 1000))
            dy_s = 30 * K if _SAL[0].get("tipo") == "baja" else (-30 * K if _SAL[0].get("tipo") == "sube" else 0.0)   # V21: «sube» sale hacia arriba
            dx_s = LADO_PX if _SAL[0].get("tipo") == "derecha" else (-LADO_PX if _SAL[0].get("tipo") == "izquierda" else 0.0)   # V11a
            pos_s = (f"\\move({x:.1f},{ypos:.1f},{x + dx_s:.1f},{ypos + dy_s:.1f},0,{dur})" if (dy_s or dx_s) else f"\\pos({x:.1f},{ypos:.1f})")
            hist = dim[1] if (dim and dim[0] < t_fin_est) else ""   # P12 línea activa: sale desde el historial (no vuelve a 100 %)
            out.append(f"Dialogue: {capa},{cs(t_fin_est)},{cs(t1)},Preset,,0,0,,{{{base_tags}{pos_s}{alf(op_final)}{hist}"
                       f"\\t(0,{dur},2,\\1a&HFF&\\3a&HFF&\\4a&HFF&)}}{texto_ass}")
    out.append(f"Dialogue: {capa},{cs(t)},{cs(t_fin_est)},Preset,,0,0,,{{{base_tags}\\pos({x:.1f},{ypos:.1f})"
               f"{alf(op_final)}{extra}}}{texto_ass}")
    if tip and tip["cursor"]:
        # P12 CURSOR: barra del color de la letra (con el halo del texto) pegada a la última letra tipeada; dibujo SUELTO (Name
        # «cursor_tipeo», \p1 → los gates de sub lo saltan), un evento por estado; queda quieta hasta el fin del renglón.
        W = ancho(texto, fuente, fs) + wx; xl = x if an == 1 else (x - W / 2 if an in (2, 5) else x - W)
        cw = max(tip["cursor_px_min"], round(tip["cursor_ancho_cap"] * hcap)); arr, aba = tip["cursor_alto_cap"]
        ch = round((arr + aba) * hcap); aire = max(2.0, 0.05 * hcap)
        for i, (a, c) in enumerate(est):
            b = est[i + 1][0] if i + 1 < len(est) else t_fin_est
            if b - a < 0.005: continue
            xc = xl + _avance(texto_ass, c, fuente, fs) + aire
            out.append(f"Dialogue: {capa},{cs(a)},{cs(b)},Preset,cursor_tipeo,0,0,,{{\\an7\\pos({xc:.1f},{base - arr * hcap:.1f})"
                       f"\\bord{sh['bord']}\\blur{sh['blur']}\\shad0\\1c{col}\\3c&H000000&{alf(op_final)}\\p1}}"
                       f"m 0 0 l {cw:g} 0 {cw:g} {ch} 0 {ch}{{\\p0}}")
    if meta is not None:
        w = ancho(texto, fuente, fs) + wx; h = fs * cap / (wa + wd)
        x0 = x if an == 1 else (x - w / 2 if an in (2, 5) else x - w)
        meta.append({"texto": texto, "rol": rol, "ancla": ancla, "t0": round(t0, 3), "t1": round(t1, 3), "fuente": fuente,
                     "fs": round(fs, 1), "caja1080": [round(x0), round(base - h), round(x0 + w), round(base)],
                     "cap_px": round(h, 1), "estandar_px": piso_cap(fuente) * K, "achicado": h < piso_cap(fuente) * K - 0.5,
                     "color": col, "anim": {k: v for k, v in anim.items() if not k.startswith("_")},
                     "op_final": op_final, "luego": [(round(a, 3), round(b, 3)) for a, b, _ in (luego or [])],
                     "adelanto_lectura": round(t0_voz - t0, 3), "lectura_s": round(lectura(texto), 3),
                     # 02-10 (motor Remotion, scripts/remotion/render_ugc.py): ancla real del renglón y los tags de
                     # `luego`, para dibujarlo igual fuera de libass. Sólo meta: el ASS no cambia.
                     "an": an, "x": round(x, 1), "base": round(base, 1), "luego_tags": [g for _, _, g in (luego or [])]})
        if tip: meta[-1]["tipeo"] = {"modo": modo_tip, "cps": round(tip["cps"], 2), "fin": round(tt[-1], 3)}   # P12: sólo con tipeo
    return out


# ───────────────────────── armado de renglones ─────────────────────────
def palabras(i0, i1, words, disp):
    return [{"t": (disp[j] if disp and disp[j] else words[j]["text"]).strip(), "raw": words[j]["text"],
             "s": words[j]["s"], "e": words[j]["e"]} for j in range(i0, i1 + 1)
            if (disp[j] if disp else words[j]["text"]).strip()]


def _num(tok):
    d = re.sub(r"[^\d]", "", tok)
    return d if d else None


def anclar(renglones, pal):
    """→ [(texto, idx_palabra)] — la 1ª palabra del renglón contra lo dicho, hacia adelante."""
    out = []; ptr = 0
    for r in renglones:
        toks = r.split(); f = norm(toks[0]) if toks else ""; fn = _num(toks[0]) if toks else None
        hit = None
        for j in range(ptr, len(pal)):
            pn = norm(pal[j]["t"]); rn = norm(pal[j]["raw"])
            if f and (f == pn or f == rn or (fn and fn == _num(pal[j]["t"]))):
                hit = j; break
        if hit is None: hit = min(ptr, len(pal) - 1)
        out.append((r, hit)); ptr = min(hit + 1, len(pal) - 1) if hit + 1 < len(pal) else hit
    return out


def segmentos(pal):
    """parte lo dicho en la coma/punto y ANTES de una conjunción (y/o) → listas de índices."""
    segs = [[]]
    for j, p in enumerate(pal):
        if segs[-1] and norm(p["t"]) in CONJ: segs.append([])
        segs[-1].append(j)
        if p["raw"].strip().rstrip("\"”'").endswith((",", ";", ":", ".", "?", "!")): segs.append([])
    return [s for s in segs if s]


def _txt(pal, idx, grande=False, sin_funcional_inicial=False):
    idx = list(idx)
    while sin_funcional_inicial and len(idx) > 1 and norm(pal[idx[0]]["t"]) in FUNCIONALES: idx = idx[1:]
    t = " ".join(limpio(pal[j]["t"]) for j in idx)
    return t.upper() if grande else (t[:1].upper() + t[1:] if t else t)


def _chunks(idx, maxp, maxl, pal):
    out = [[]]
    for j in idx:
        cur = " ".join(pal[k]["t"] for k in out[-1] + [j])
        if out[-1] and (len(out[-1]) >= maxp or len(cur) > maxl): out.append([])
        out[-1].append(j)
        if pal[j]["raw"].strip().endswith((",", ";", ".", "?", "!")): out.append([])
    return [c for c in out if c]


# ───────────────────────── los 12 PRESETS ─────────────────────────
def _hook_pregunta_apilada(pal, textos, spec, cfg, t_fin, meta):
    """P1: renglones chicos + remate GRANDE abajo, apilados; cada uno entra con su palabra y queda."""
    if not textos:
        n = len(pal); kg = max(1, min(4, round(n * 0.35))); ch = list(range(n - kg))
        textos = []
        if ch:
            if len(ch) > 3:
                h = (len(ch) + 1) // 2; textos += [_txt(pal, ch[:h]), _txt(pal, ch[h:]).lower()]
            else: textos.append(_txt(pal, ch))
        textos.append(_txt(pal, range(n - kg, n), True) + ("?" if pal[-1]["raw"].rstrip().endswith("?") and not textos else ""))
    ren = anclar(textos, pal); col = color(spec, cfg); out = []
    # 28-09: cada renglón a tamaño estándar (partido en líneas si no entra); la pila se ancla ABAJO en base_grande
    lin = []; ich = 0
    for r, j in ren:
        g = es_grande(r)
        if g:
            f = cfg["fuente_grande"]; fs, ls, _ = renglones(r, f, cfg["grande_cap"], cfg["grande_ancho_max"]); an_ = dict(cfg["anim_grande"])
        else:
            f = cfg["fuente_chico"]; fs, ls, _ = renglones(r, f, cfg["chico_cap"][min(ich, len(cfg["chico_cap"]) - 1)], 0.9)
            an_ = dict(cfg["anim_chico"]); an_["sube"] = cfg["anim_chico"]["sube"][min(ich, len(cfg["anim_chico"]["sube"]) - 1)]; ich += 1
        lin += [(l, f, fs, j, g, an_) for l in ls]
    bases = pila([(l, fs, f) for l, f, fs, *_ in lin], cfg["base_grande"] * K, "abajo")
    tprev = -1
    for k, (l, f, fs, j, g, an_) in enumerate(lin):
        t0 = max(tprev, pal[j]["s"] + cfg["offset_s"]); tprev = t0
        out += elemento(l, f, fs, 540, bases[k], 2, t0, t_fin, col if g else C["colores"]["blanco"],
                        an_, LAYER0 + k, meta=meta, ancla=pal[j]["s"], rol="grande" if g else "chico")
    return out


def _coro_acumulado(pal, textos, spec, cfg, t_fin, meta):
    """P2-P5: grupos de 2 palabras en MAYÚSCULAS en zig-zag, se acumulan y sobreviven a los cortes."""
    if not textos:
        grupos = []
        for sg in segmentos(pal):
            cs_ = [sg[i:i + cfg["palabras_por_grupo"]] for i in range(0, len(sg), cfg["palabras_por_grupo"])]
            if len(cs_) > 1 and len(cs_[-1]) == 1:
                _ult = cs_.pop(); cs_[-1] = cs_[-1] + _ult   # 29-09: `cs_[-2] += cs_.pop()` reventaba IndexError con 2 grupos
            grupos += cs_
        textos = [_txt(pal, g, True) for g in grupos]
    ren = anclar(textos, pal); col = color(spec, cfg); out = []; tprev = -1
    for k, (r, j) in enumerate(ren):
        sl = cfg["slots"][k % len(cfg["slots"])]; dy = 90 * (k // len(cfg["slots"]))
        fs = fs_ajustado(r.upper(), cfg["fuente_grande"], sl["cap"], cfg["ancho_max"])
        izq = sl["lado"] == "izq"
        # 29-09: la columna derecha termina en 972 (safe zone IG x ≤ 980 − halo 8); con 1045 el coro quedaba fuera
        x = max(C["margen_x_px1080"] + 8, sl["x"] * K) if izq else min(1080 - 8, sl["x"] * K)
        t0 = max(tprev, pal[j]["s"] + cfg["offset_s"]); tprev = t0
        out += elemento(r.upper(), cfg["fuente_grande"], fs, x, (sl["base"] + dy) * K, 1 if izq else 3, t0, t_fin,
                        col, cfg["anim"], LAYER0 + k, meta=meta, ancla=pal[j]["s"], rol="grupo")
    return out


def _pares(ren):
    """agrupa renglones anclados en PARES (chico(s) + grande(s)): un chico después de un grande abre par."""
    g = []
    for r, j in ren:
        if not g or (not es_grande(r) and any(es_grande(x) for x, _ in g[-1])): g.append([])
        g[-1].append((r, j))
    return g


def _dos_niveles(pal, ren, spec, cfg, t_fin, meta, off_ch, off_gr, anim_ch, anim_gr, fantasma=False):
    """motor común de todos_repiten / keyword_dos_niveles / palabra_fantasma / atributos:
    cada PAR reemplaza al anterior; chico en chico_base, grande en grande_base."""
    col = color(spec, cfg); out = []; pares = _pares(ren); capa = LAYER0
    tini = []
    for p in pares:
        ts = [pal[j]["s"] + (off_gr if es_grande(r) and not fantasma else off_ch) for r, j in p]
        tini.append(min(ts))
    for pi, p in enumerate(pares):
        fin = tini[pi + 1] if pi + 1 < len(pares) else t_fin
        chicos = [(r, j) for r, j in p if not es_grande(r)]; grandes = [(r, j) for r, j in p if es_grande(r)]
        # 28-09: tamaño estándar como piso; lo que no entra a lo ancho se parte en líneas. Los chicos se apilan
        # hacia ARRIBA desde chico_base; las grandes hacia ABAJO, la 1ª en grande_base o debajo del último chico.
        fch, fgr = cfg["fuente_chico"], cfg["fuente_grande"]
        lc = []
        for r, j in chicos:
            fs, ls, _ = renglones(r, fch, cfg["chico_cap"], 0.9); lc += [(l, fs, j) for l in ls]
        lg = []
        for r, j in grandes:
            fs, ls, _ = renglones(r, fgr, cfg["grande_cap"], cfg["grande_ancho_max"]); lg += [(l, fs, j) for l in ls]
        bc = pila([(l, fs, fch) for l, fs, _ in lc], cfg["chico_base"] * K, "abajo")
        b0 = cfg["grande_base"] * K
        if lc and lg:
            b0 = max(b0, bc[-1] + _aire((lc[-1][0], lc[-1][1], fch), (lg[0][0], lg[0][1], fgr)) + cap_px(fgr, lg[0][1]))
        bg = pila([(l, fs, fgr) for l, fs, _ in lg], b0, "arriba")
        for (r, fs, j), base in zip(lc, bc):
            t0 = max(tini[pi], pal[j]["s"] + off_ch)
            out += elemento(r, fch, fs, cfg["x"] * 1080, base, 2, t0, fin, C["colores"]["blanco"],
                            anim_ch, capa, meta=meta, ancla=pal[j]["s"], rol="chico", desde=tini[pi]); capa += 1
        for ig, ((r, fs, j), base) in enumerate(zip(lg, bg)):
            # 07-10 tarde (Leandro, ad2 «ENVÍO / GRATIS»: «GRATIS en dorado»): "acento_ultimo": el acento sólo en el último
            # renglón grande del par; los anteriores quedan en blanco (dos renglones en MAYÚSCULAS = los dos «grandes»)
            col_g = col if (not spec.get("acento_ultimo") or ig == len(lg) - 1) else C["colores"]["blanco"]
            if fantasma:
                t0 = tini[pi]; tw = max(t0 + 0.05, pal[j]["s"] + cfg["a_blanco_s"])
                sh = sombra()["op"]
                luego = [(tw, tw + cfg["a_blanco_ms"] / 1000.0, f"\\1a&H00&\\3a{_alfa(sh)}")]
                # 28-09: la opacidad se puede pisar por aplicación ("fantasma_op": 0.20) — Leandro pidió VER
                # 20/35/55 % (muestra palabra_fantasma_opacidades.mp4) antes de elegir; el default sigue 0,35
                out += elemento(r, fgr, fs, cfg["x"] * 1080, base, 2, t0, fin, col,
                                anim_ch, capa, op_final=spec.get("fantasma_op", cfg["fantasma_op"]), luego=luego,
                                meta=meta, ancla=pal[j]["s"], rol="fantasma")
            else:
                t0 = max(tini[pi], pal[j]["s"] + off_gr)
                # 07-10 tarde (Leandro, R4-SUSC ad2 «No lo / ELIMINA»: «el 2.º entra pegado al 1.º y el preset entero queda
                # quieto y completo el tiempo de LECTURA»): con "lectura": true el GRANDE tiene que estar en pantalla, junto
                # con su chico, ≥ max(piso_cartel_s, letras del par/17); si entra con su palabra y no alcanza, `elemento` lo
                # ADELANTA (hasta el inicio del par; queda marcado adelanto_lectura). La salida (`fin`) no se mueve.
                _lec_par = (max(LECT["piso_cartel_s"], sum(letras(x) for x, _ in p) / LECT["letras_por_s"])
                            if (_LECT_ON[0] and chicos) else None)
                out += elemento(r, fgr, fs, cfg["x"] * 1080, base, 2, t0, fin, col_g,
                                anim_gr, capa, meta=meta, ancla=pal[j]["s"], rol="grande", desde=tini[pi], lect_s=_lec_par)
            capa += 1
    return out


def _auto_pares(pal, kgrande, sin_y=False, dos_si_prep=False):
    textos = []
    for sg in segmentos(pal):
        idx = list(sg)
        if sin_y and len(idx) > 1 and norm(pal[idx[0]]["t"]) in CONJ: idx = idx[1:]
        k = kgrande
        if dos_si_prep and len(idx) >= 2 and norm(pal[idx[-2]]["t"]) in {"sin", "con", "de", "a", "en", "por", "para"}: k = 2
        k = min(k, len(idx) - 1) if len(idx) > 1 else 1
        if idx[:-k]: textos.append(_txt(pal, idx[:-k]))
        textos.append(_txt(pal, idx[-k:], True))
    return textos


_RE_ENVIO = re.compile(r"\benv[ií]o\s+gratis\b", re.I)


def fijas_mayus(texto):
    """⛔ Leandro 07-10: «ENVÍO GRATIS» va SIEMPRE en MAYÚSCULAS y con tilde, en cualquier preset y renglón («envio gratis»,
    «Envío gratis» → «ENVÍO GRATIS»)."""
    if isinstance(texto, str) and re.fullmatch(r"\s*env[ií]o\s*", texto, re.I):   # 07-10 tarde: «ENVÍO» solo (renglón de «ENVÍO / GRATIS» en dos renglones)
        return "ENVÍO"
    return _RE_ENVIO.sub("ENVÍO GRATIS", texto) if isinstance(texto, str) else texto


def textos_casa(textos, preset=None):
    """abajo_mayus + frases fijas en mayúsculas, sobre una lista de textos."""
    return [fijas_mayus(t) for t in (abajo_mayus(textos, preset) or [])] or textos


DOS_RENGLONES = ("todos_repiten", "keyword_dos_niveles", "palabra_fantasma", "atributos")   # chico arriba + GRANDE abajo


def abajo_mayus(textos, preset=None):
    """⛔ Leandro 07-10: el renglón de ABAJO de un preset de dos renglones va SIEMPRE en MAYÚSCULAS («Todos los meses / ENVÍO
    GRATIS»). `str.upper()` conserva tildes y cifras. Sólo toca el último de ≥ 2 textos y sólo en los presets de DOS_RENGLONES."""
    if not textos or len(textos) < 2 or (preset is not None and preset not in DOS_RENGLONES):
        return textos
    return list(textos[:-1]) + [str(textos[-1]).upper()]


def _todos_repiten(pal, textos, spec, cfg, t_fin, meta):
    """P7: frase chica + remate GRANDE («LO MISMO») que sube 8 px."""
    textos = abajo_mayus(textos)
    if not textos:
        n = len(pal); k = min(cfg["palabras_grande"], n)
        textos = ([_txt(pal, range(n - k))] if n - k > 0 else []) + [_txt(pal, range(n - k, n), True)]
    return _dos_niveles(pal, anclar(textos, pal), spec, cfg, t_fin, meta, cfg["offset_chico_s"],
                        cfg["offset_grande_s"], cfg["anim_chico"], cfg["anim_grande"])


def _keyword_dos_niveles(pal, textos, spec, cfg, t_fin, meta):
    """P8-P13: frase chica ARRIBA + keyword grande DORADA debajo (sin el «detrás del sujeto»)."""
    textos = abajo_mayus(textos)
    if not textos: textos = _auto_pares(pal, cfg["palabras_grande"])
    return _dos_niveles(pal, anclar(textos, pal), spec, cfg, t_fin, meta, cfg["offset_chico_s"],
                        cfg["offset_grande_s"], cfg["anim_chico"], cfg["anim_grande"])


def _palabra_fantasma(pal, textos, spec, cfg, t_fin, meta):
    """P26-P27: chico + GRANDE. 29-09 (Leandro): sin fantasma — la GRANDE entra con su palabra y SUBE de abajo hacia
    arriba con fade de todo el texto a la vez (anim_grande; el revelado con recorte se descartó). Con "fantasma": true (jobs del 28-09) vuelve la GRANDE semitransparente
    que pasa a blanco pleno cuando se dice (+0,11 s)."""
    textos = abajo_mayus(textos)
    if not textos: textos = _auto_pares(pal, 1)
    if spec.get("fantasma", cfg.get("fantasma")):
        return _dos_niveles(pal, anclar(textos, pal), spec, cfg, t_fin, meta, cfg["offset_chico_s"], 0.0,
                            cfg["anim_chico"], cfg["anim_chico"], fantasma=True)
    return _dos_niveles(pal, anclar(textos, pal), spec, cfg, t_fin, meta, cfg["offset_chico_s"],
                        cfg["offset_grande_s"], cfg["anim_chico"], cfg["anim_grande"])


def _atributos(pal, textos, spec, cfg, t_fin, meta):
    """P28-P31: pares «El curso es / ONLINE»: la palabra grande entra con su palabra y sube 6 px."""
    textos = abajo_mayus(textos)
    if not textos: textos = _auto_pares(pal, 1, sin_y=True, dos_si_prep=True)
    return _dos_niveles(pal, anclar(textos, pal), spec, cfg, t_fin, meta, cfg["offset_chico_s"],
                        cfg["offset_grande_s"], cfg["anim_chico"], cfg["anim_grande"])


def _nombre_producto(pal, textos, spec, cfg, t_fin, meta):
    """P14: nombre en DORADO, palabra por palabra en ESCALERA (cada una 72 px más abajo)."""
    if not textos:
        textos = [limpio(p["t"], True) for p in pal][:3]
    ren = anclar([r.upper() for r in textos], pal); col = color(spec, cfg); f = cfg["fuente_grande"]
    # 28-09 (Leandro: «no debes hacer demasiado pequeño las letras» — antes se achicaba todo el bloque hasta entrar
    # en el 89 % del ancho): tamaño fijo (≥ estándar) y, si la escalera no entra a lo ancho, sigue en otra FILA
    # (debajo de la anterior); las filas de una sola palabra se corren en diagonal para conservar la escalera.
    fs = fs_de_cap(f, max(cfg["cap"], piso_cap(f))); ws = [ancho(r, f, fs) for r, _ in ren]
    lim = min(cfg["ancho_max"], _TOPE[0] or 9) * 1080; hueco = cfg["hueco"] * K
    if max(ws) > lim: fs *= lim / max(ws); ws = [w * lim / max(ws) for w in ws]   # una palabra sola más ancha que el cuadro
    filas = [[]]
    for k, w in enumerate(ws):
        if filas[-1] and sum(ws[i] for i in filas[-1]) + hueco * len(filas[-1]) + w > lim: filas.append([])
        filas[-1].append(k)
    cp = cap_px(f, fs); esc = cfg["escalon"] * K * fs / fs_de_cap(f, cfg["cap"])
    xs, bs = [0.0] * len(ren), [0.0] * len(ren); base = cfg["base0"] * K
    for fi, fila in enumerate(filas):
        if fi: base = bs[filas[fi - 1][-1]] + cp + _aire((ren[filas[fi - 1][-1]][0], fs, f), (ren[fila[0]][0], fs, f))
        tot = sum(ws[i] for i in fila) + hueco * (len(fila) - 1)
        if len(fila) == 1 and len(filas) > 1:   # escalera en diagonal: de izquierda a derecha, fila por fila
            m0 = (1080 - lim) / 2; x = m0 + (lim - tot) * fi / (len(filas) - 1)
        else: x = (1080 - tot) / 2
        for q, i in enumerate(fila):
            xs[i] = x; bs[i] = base + (q * esc if len(fila) > 1 else 0); x += ws[i] + hueco
    out = []; tprev = None
    for k, (r, j) in enumerate(ren):
        t0 = pal[j]["s"] + cfg["offset_s"] if tprev is None else max(tprev + cfg["paso_min_s"], pal[j]["s"] + cfg["adelanto_s"])
        tprev = t0
        out += elemento(r, f, fs, xs[k], bs[k], 1, t0, t_fin, col, cfg["anim"],
                        LAYER0 + k, meta=meta, ancla=pal[j]["s"], rol="palabra")
    return out


def _enumeracion_items(pal, textos, spec, cfg, t_fin, meta):
    """P16-P19: (intro chica) + un ítem GRANDE por plano; cada ítem reemplaza al anterior."""
    if not textos:
        segs = segmentos(pal); textos = []
        for si, sg in enumerate(segs):
            idx = list(sg)
            if len(idx) > 1 and norm(pal[idx[0]]["t"]) in CONJ: idx = idx[1:]
            if si == 0 and len(idx) > 3: textos.append(_txt(pal, idx[:-3])); idx = idx[-3:]
            textos.append(_txt(pal, idx, True))
    ren = anclar(textos, pal); col = color(spec, cfg); out = []
    ts = [pal[j]["s"] + (cfg["offset_s"] if es_grande(r) else 0.0) for r, j in ren]
    for k in range(1, len(ts)): ts[k] = max(ts[k], ts[k - 1] + 0.1)
    capa = LAYER0
    for k, (r, j) in enumerate(ren):
        fin = ts[k + 1] if k + 1 < len(ren) else t_fin
        if es_grande(r):   # el ítem: líneas hacia ABAJO desde item_base
            f = cfg["fuente_grande"]; fs, ls, _ = renglones(r, f, cfg["item_cap"], cfg["item_ancho_max"])
            bs = pila([(l, fs, f) for l in ls], cfg["item_base"] * K, "arriba")
            for l, b in zip(ls, bs):
                out += elemento(l, f, fs, 540, b, 2, ts[k], fin, col, cfg["anim_item"], capa, meta=meta,
                                ancla=pal[j]["s"], rol="item", desde=None); capa += 1
        else:              # el rótulo chico: líneas hacia ARRIBA desde chico_base
            f = cfg["fuente_chico"]; fs, ls, _ = renglones(r, f, cfg["chico_cap"], 0.9)
            bs = pila([(l, fs, f) for l in ls], cfg["chico_base"] * K, "abajo")
            for l, b in zip(ls, bs):
                out += elemento(l, f, fs, 540, b, 2, ts[k], fin, C["colores"]["blanco"], cfg["anim_chico"], capa,
                                meta=meta, ancla=pal[j]["s"], rol="chico", desde=None); capa += 1
    return out


def _dos_carteles_escalonados(pal, textos, spec, cfg, t_fin, meta):
    """P20-P21: carteles chicos que se reemplazan + «CUIDA» grande y «TU BOLSILLO» debajo, 8 cuadros después."""
    if not textos:
        n = len(pal); r2 = list(range(max(0, n - 2), n)); r1 = [n - 3] if n >= 3 else []
        ch = list(range(0, max(0, n - 3)))
        textos = [_txt(pal, c) for c in _chunks(ch, 3, 14, pal)] + ([_txt(pal, r1, True)] if r1 else []) + [_txt(pal, r2, True)]
    ren = anclar(textos, pal); col = color(spec, cfg); out = []
    chicos = [(r, j) for r, j in ren if not es_grande(r)]; grandes = [(r, j) for r, j in ren if es_grande(r)]
    if len(grandes) > 2: grandes = [grandes[0], (" ".join(r for r, _ in grandes[1:]), grandes[1][1])]
    tg = []
    for gi, (r, j) in enumerate(grandes):
        t = pal[j]["s"] + (cfg["offset_r1_s"] if gi == 0 else cfg["offset_r2_s"])
        if gi == 1: t = max(t, tg[0] + cfg["r2_min_tras_r1_s"])
        tg.append(t)
    tch = [pal[j]["s"] + cfg["offset_chico_s"] for r, j in chicos]
    fch, fgr = cfg["fuente_chico"], cfg["fuente_grande"]
    for k, (r, j) in enumerate(chicos):
        fin = tch[k + 1] if k + 1 < len(chicos) else (tg[0] if tg else t_fin)
        fs, ls, _ = renglones(r, fch, cfg["chico_cap"], 0.9)
        for q, (l, b) in enumerate(zip(ls, pila([(l, fs, fch) for l in ls], cfg["chico_base"] * K, "abajo"))):
            out += elemento(l, fch, fs, 540, b, 2, tch[k], fin, C["colores"]["blanco"],
                            cfg["anim_chico"], LAYER0 + 3 + q if q else LAYER0, meta=meta, ancla=pal[j]["s"], rol="chico",
                            desde=None)
    # renglón 1 hacia ARRIBA desde r1_base; renglón 2 hacia ABAJO desde r2_base (o debajo del 1, si creció)
    capa = LAYER0 + 1; ult = None
    for gi, (r, j) in enumerate(grandes):
        cap = cfg["r1_cap"] if gi == 0 else cfg["r2_cap"]
        fs, ls, _ = renglones(r, fgr, cap, cfg["ancho_max"])
        if gi == 0: bs = pila([(l, fs, fgr) for l in ls], cfg["r1_base"] * K, "abajo")
        else:
            b0 = cfg["r2_base"] * K
            if ult: b0 = max(b0, ult[1] + _aire((ult[0], ult[2], fgr), (ls[0], fs, fgr)) + cap_px(fgr, fs))
            bs = pila([(l, fs, fgr) for l in ls], b0, "arriba")
        for l, b in zip(ls, bs):
            out += elemento(l, fgr, fs, 540, b, 2, tg[gi], t_fin, col, cfg["anim_grande"],
                            capa, meta=meta, ancla=pal[j]["s"], rol=f"renglon{gi + 1}", desde=tg[0]); capa += 1
        ult = (ls[-1], bs[-1], fs)
    return out


def _cifra_cruza_cortes(pal, textos, spec, cfg, t_fin, meta):
    """P32-P34: la CIFRA grande entra 0,45 s ANTES de decirse y queda fija; la palabra chica se suma debajo."""
    if not textos:
        jn = next((j for j, p in enumerate(pal) if _num(p["t"])), None)
        if jn is None:
            jn = next((j for j, p in enumerate(pal) if norm(p["t"]) in NUMPAL), 0)
            v = NUMPAL.get(norm(pal[jn]["t"]), 0)
            if jn + 1 < len(pal) and norm(pal[jn + 1]["t"]) == "mil": v *= 1000
            num = str(v) if v else limpio(pal[jn]["t"], True)
        else:
            num = _num(pal[jn]["t"])
            if jn + 1 < len(pal) and norm(pal[jn + 1]["t"]) == "mil": num = str(int(num) * 1000)
        mas = jn >= 2 and norm(pal[jn - 2]["t"]) == "mas" and norm(pal[jn - 1]["t"]) == "de"
        textos = [("+" if mas else "") + num]
        jr = jn + 1 + (1 if jn + 1 < len(pal) and norm(pal[jn + 1]["t"]) == "mil" else 0)
        if jr < len(pal): textos.append(limpio(pal[jr]["t"]).lower())
    # la cifra se ancla a la palabra del NÚMERO aunque el texto diga «+5000»
    ren = []
    for r in textos:
        if es_grande(r):
            j = next((j for j, p in enumerate(pal) if _num(p["t"]) and _num(p["t"]) == _num(r)), None)
            if j is None: j = next((j for j, p in enumerate(pal) if _num(p["t"]) or norm(p["t"]) in NUMPAL), 0)
            ren.append((r, j))
        else:  # la palabra chica se busca DESPUÉS del número
            st = ren[-1][1] + 1 if ren and ren[-1][1] + 1 < len(pal) else 0
            _, jj = anclar([r], pal[st:])[0]
            ren.append((r, jj + st))
    col = color(spec, cfg); out = []; tg = None; ult = None; capa = LAYER0
    for k, (r, j) in enumerate(ren):
        g = es_grande(r); f = cfg["fuente_grande"] if g else cfg["fuente_chico"]
        fs, ls, _ = renglones(r, f, cfg["grande_cap"] if g else cfg["chico_cap"], 0.8)
        b0 = (cfg["grande_base"] if g else cfg["chico_base"]) * K
        if ult: b0 = max(b0, ult[1] + _aire((ult[0], ult[2], ult[3]), (ls[0], fs, f)) + cap_px(f, fs))
        bs = pila([(l, fs, f) for l in ls], b0, "arriba")
        if g: t0 = tg = pal[j]["s"] + cfg["offset_grande_s"]
        else:
            t0 = pal[j]["s"] + cfg["offset_chico_s"]
            if tg is not None: t0 = max(t0, tg + 0.1)
        for l, b in zip(ls, bs):
            out += elemento(l, f, fs, 540, b, 2, t0, t_fin, col if g else C["colores"]["blanco"],
                            cfg["anim_grande"] if g else cfg["anim_chico"], capa, meta=meta, ancla=pal[j]["s"],
                            rol="cifra" if g else "chico"); capa += 1
        ult = (ls[-1], bs[-1], fs, f)
    return out


def _lista_apilada(pal, textos, spec, cfg, t_fin, meta):
    """P35: lista a la IZQUIERDA, arriba, un renglón por ítem 0,22 s antes de su palabra; se acumulan."""
    if not textos: textos = [_txt(pal, sg, True, sin_funcional_inicial=True) for sg in segmentos(pal)]
    ren = anclar([r.upper() for r in textos], pal); col = color(spec, cfg); out = []; tprev = -1
    # 22-10 noche (zona segura fuera): sin `x_izq` = el margen del estándar de texto (148 px, texto_estandar.MARGEN_LATERAL),
    # nunca menos que el borde + halo (margen_x_px1080 + 8); antes caía en 35 + 8 = la zona segura de IG
    x = spec.get("x_izq") or max(148, C["margen_x_px1080"] + 8)   # 07-10: x_izq = margen del estándar de texto (148 px)
    f = cfg["fuente_grande"]; ult = None; capa = LAYER0
    for k, (r, j) in enumerate(ren):
        cap = cfg["caps"][min(k, len(cfg["caps"]) - 1)]
        fs, ls, _ = renglones(r, f, cap, cfg["ancho_max"])
        # paso de la referencia (115) o, si la línea (≥ estándar) no cabe, lo justo para no pisarse
        b0 = cfg["base0"] * K if ult is None else ult[1] + max(cfg["paso"] * K, _aire((ult[0], ult[2], f), (ls[0], fs, f)) + cap_px(f, fs))
        bs = pila([(l, fs, f) for l in ls], b0, "arriba")
        t0 = max(tprev + 0.05, pal[j]["s"] + cfg["offset_s"]); tprev = t0
        for l, b in zip(ls, bs):
            out += elemento(l, f, fs, x, b, 1, t0, t_fin, col, cfg["anim"], capa, meta=meta, ancla=pal[j]["s"], rol="item")
            capa += 1
        ult = (ls[-1], bs[-1], fs)
    return out


def _cta_carteles(pal, textos, spec, cfg, t_fin, meta):
    """P36: subtítulo CHICO por fragmentos de 2-3 palabras que entra de golpe 0,11 s antes de la voz."""
    if not textos:
        textos = [" ".join(limpio(pal[j]["t"]) for j in c) for c in _chunks(range(len(pal)), cfg["max_palabras"], cfg["max_letras"], pal)]
    ren = anclar(textos, pal); col = color(spec, cfg); out = []
    ts = [pal[j]["s"] + cfg["offset_s"] for _, j in ren]
    for k in range(1, len(ts)): ts[k] = max(ts[k], ts[k - 1] + 0.1)
    for k, (r, j) in enumerate(ren):
        fin = ts[k + 1] if k + 1 < len(ren) else t_fin
        f = cfg["fuente_chico"]; fs, ls, _ = renglones(r, f, cfg["cap"], 0.9)
        for l, b in zip(ls, pila([(l, fs, f) for l in ls], cfg["base"] * K, "abajo")):
            out += elemento(l, f, fs, 540, b, 2, ts[k], fin, col, cfg["anim"],
                            LAYER0, meta=meta, ancla=pal[j]["s"], rol="cartel", desde=None)
    return out


PRESETS = {
    "hook_pregunta_apilada": _hook_pregunta_apilada, "coro_acumulado": _coro_acumulado,
    "todos_repiten": _todos_repiten, "keyword_dos_niveles": _keyword_dos_niveles,
    "nombre_producto": _nombre_producto, "enumeracion_items": _enumeracion_items,
    "dos_carteles_escalonados": _dos_carteles_escalonados, "palabra_fantasma": _palabra_fantasma,
    "atributos": _atributos, "cifra_cruza_cortes": _cifra_cruza_cortes,
    "lista_apilada": _lista_apilada, "cta_carteles": _cta_carteles,
}


# ───────────────────────── API para subs.py ─────────────────────────
def cortada(words, i):
    """29-09: ¿la palabra i quedó dentro de un `removed` del job? El timeline la deja con DURACIÓN CERO, colapsada
    con sus vecinas en el punto del corte (ad2: 10 palabras en 24,762). ⚠ Whisper también da duración cero a UNA
    palabra suelta que SÍ se dice (ad1 «un», ad6 «dinero.»): sólo cuenta una corrida de ≥ 3 en el mismo instante."""
    cero = lambda j: 0 <= j < len(words) and words[j].get("e", 1) - words[j].get("s", 0) <= 0.001 \
        and abs(words[j].get("s", 0) - words[i].get("s", 0)) < 0.001
    if not cero(i): return False
    a = i
    while cero(a - 1): a -= 1
    b = i
    while cero(b + 1): b += 1
    return b - a + 1 >= 3


def fundir_ceros(words):
    """18-11 (HERRAMIENTA «sin rojo», H77 ad4/ad1 «Mmm,» 44,875–44,875): la palabra de DURACIÓN CERO que el audio SÍ dice
    (no `cortada`) se funde con su vecina del MISMO take → (words nuevas, cuántas fundió). Sola, subs.py le daba un cartel de
    0,00 s: `subs_vs_guion` INVISIBLE + EXTRA (2 rojos en H77) y el editor la pegaba a mano con `fix_seq` {"mmm está": "Mmm,
    está"}. Hace lo mismo que ese parche (forma copiada de `fix_seq` de subs.py: s del primero, e del último, take del
    primero): va con la SIGUIENTE; si cierra oración («dinero.») o no hay siguiente con duración en su take, con la ANTERIOR.
    Una corrida ≥ 3 en el mismo instante (`cortada`, un `removed`) no se toca. La usan subs.py y ugc_dinamico.cargar.
    19-11 (H77 ad3 «a todos lados. lados», «Ideal para · para llevarlo»): ANTES de fundir, la palabra de < 40 ms (no
    `cortada`) cuyo texto (`norm`) es el de su vecina del MISMO take y esa vecina dura MÁS se DESCARTA: es el pedacito
    que un corte dejó de una palabra repetida (la que el audio dice es la gemela). Red para timelines armados antes de
    `build.resto_del_corte` (que ya no la deja nacer). Cuenta en `n`. Límite: si anclar_bloques insertara en 0 s la 2.ª
    de un «muy muy» que Whisper oyó una vez, también saldría (0 casos en disco; subs_vs_guion lo marcaría)."""
    tk = lambda w: w.get("take", 0)   # noqa: E731
    dur = lambda x: x.get("e", 1) - x.get("s", 0)   # noqa: E731
    gemela = lambda j, k: 0 <= k < len(words) and tk(words[k]) == tk(words[j]) \
        and norm(words[k]["text"]) == norm(words[j]["text"]) and dur(words[k]) > dur(words[j])   # noqa: E731
    fuera = {j for j in range(len(words)) if dur(words[j]) < 0.040 and norm(words[j]["text"])
             and not cortada(words, j) and (gemela(j, j - 1) or gemela(j, j + 1))}
    if fuera:
        words = [x for j, x in enumerate(words) if j not in fuera]
    dur0 = lambda j: words[j].get("e", 1) - words[j].get("s", 0) <= 0.001 and not cortada(words, j)   # noqa: E731
    out, i, n = [], 0, len(fuera)
    while i < len(words):
        w = words[i]
        if not dur0(i):
            out.append(w); i += 1; continue
        j = i
        while j + 1 < len(words) and dur0(j + 1) and tk(words[j + 1]) == tk(w):
            j += 1
        txt = " ".join(x["text"].strip() for x in words[i:j + 1])
        nx = words[j + 1] if j + 1 < len(words) else None
        cierra = words[j]["text"].strip().rstrip('"”\'').endswith((".", "?", "!", "…"))
        if nx is not None and tk(nx) == tk(w) and nx.get("e", 0) - nx.get("s", 0) > 0.001 and not cierra:
            out.append({**w, "text": txt + " " + nx["text"].strip(), "e": nx["e"]}); i = j + 2; n += 1
        elif out and tk(out[-1]) == tk(w) and out[-1].get("e", 0) - out[-1].get("s", 0) > 0.001:
            out[-1] = {**out[-1], "text": out[-1]["text"].strip() + " " + txt, "e": max(out[-1]["e"], words[j]["e"])}
            i = j + 1; n += 1
        else:
            out += words[i:j + 1]; i = j + 1
    return out, n


def _match(seq, words, desde_i):
    """→ (índice de la 1ª palabra, índice de la última) de `seq` desde `desde_i`, o None.
    29-09: las palabras de un `removed` (cortada) no cuentan NI al arrancar NI en el medio: el audio no las dice.
    FOUNDER ad2: «mucho más por» se casaba con el «por» cortado (24,762, duración cero) y el «por» real quedaba
    afuera del tramo → subtítulo normal «Por» sobrante.
    14-11: un NÚMERO cuenta como UN token en forma canónica de los dos lados (numeros_es): «cinco mil» del spec
    encuentra «5.000» (subs.py ya fundió) y también «cinco» «mil» / «5» «.000» (timeline crudo de los otros scripts)."""
    toks = [norm(t) for t in _NUMES.comparables(seq) if norm(t)]
    if not toks: return None
    vis = [i for i in range(len(words)) if not cortada(words, i)]
    txt = [words[i]["text"] for i in vis]
    st, k = [], 0                                  # [(token, 1.ª palabra, última palabra)]
    for a, b, t in _NUMES.grupos(txt, "comparar"):
        st += [(norm(txt[x]), vis[x], vis[x]) for x in range(k, a)]
        st.append((norm(t), vis[a], vis[b - 1])); k = b
    st += [(norm(txt[x]), vis[x], vis[x]) for x in range(k, len(txt))]
    n = len(toks)
    for p in range(len(st) - n + 1):
        if st[p][1] >= desde_i and [x[0] for x in st[p:p + n]] == toks:
            return st[p][1], st[p + n - 1][2]
    return None


def _buscar(seq, words, desde_i):
    m = _match(seq, words, desde_i)
    return m[0] if m else None


def expandir_fases(specs):
    """21-10 (Leandro): un texto eventual de > 2 renglones va en FASES de 2 renglones que se REEMPLAZAN. Un spec con
    `"fases": [{"desde","hasta","textos"[,"renglones":[…],"dy",…]}, …]` se expande a un tramo por fase (cada uno hereda el resto
    del spec; la fase pisa sus claves). La fase siguiente entra donde termina la anterior (el tramo anterior corta en la palabra
    siguiente), así reemplaza sin solaparse. Los textos de una fase salen SIEMPRE en MAYÚSCULAS (regla de los textos eventuales).
    Sin `fases` devuelve la MISMA lista (mismo ASS)."""
    if not any(isinstance(s, dict) and s.get("fases") for s in specs): return specs
    out = []
    for sp in specs:
        if not (isinstance(sp, dict) and sp.get("fases")): out.append(sp); continue
        base = {k: v for k, v in sp.items() if k not in ("fases", "desde", "hasta", "textos", "renglones")}
        for f in sp["fases"]:
            nf = dict(base); nf.update({k: v for k, v in f.items() if k != "textos"})
            if "textos" in f: nf["textos"] = [str(t).upper() for t in f["textos"]]
            if "renglones" in nf:
                nf["renglones"] = [dict(r, texto=str(r["texto"]).upper()) if isinstance(r, dict) and r.get("texto") and not r.get("lado") else r
                                   for r in nf["renglones"]]
            out.append(nf)
    return out


def resolver(specs, words):
    """→ [{"i0","i1","spec"}] · ubica cada tramo por sus palabras (desde/hasta), en orden."""
    out = []; ptr = 0
    specs = expandir_fases(specs)
    for sp in specs:
        if sp.get("preset") not in PRESETS:
            raise SystemExit(f"!! preset '{sp.get('preset')}' no existe. Hay: {', '.join(PRESETS)}")
        i0 = _buscar(sp["desde"], words, ptr)
        if i0 is None: i0 = _buscar(sp["desde"], words, 0)
        if i0 is None: raise SystemExit(f"!! preset {sp['preset']}: no encuentro «{sp['desde']}» en el timeline")
        h = _match(sp.get("hasta", sp["desde"]), words, i0)
        if h is None: raise SystemExit(f"!! preset {sp['preset']}: no encuentro «{sp.get('hasta')}» después de «{sp['desde']}»")
        i1 = h[1]
        out.append({"i0": i0, "i1": i1, "spec": sp}); ptr = i1 + 1
    return out


def indices(tramos):
    """índice de palabra → nº de tramo (para que subs.py no emita el subtítulo normal ahí)."""
    return {j: k for k, tr in enumerate(tramos) for j in range(tr["i0"], tr["i1"] + 1)}


def cfg_de(sp):
    """cfg del preset, con dos pisadas OPCIONALES por aplicación (28-09, estilo ugc-dinámico):
      "al_cuadro": true → todo renglón entra en el cuadro de SU palabra (offsets, adelantos y pasos mínimos
                          a 0): cuando el preset ES el subtítulo de toda la pieza, entrar 0,23 s tarde o 0,45 s
                          antes (la cifra) desincroniza la lectura.
      "ancho_max": 0.795 → tope de ancho de cada renglón (centrado → borde derecho + halo ≤ 980 px, safe zone IG).
    (La tercera, "dy": px que se corre el tramo en vertical, la aplica `correr` vía _DY.)
    Sin esas claves devuelve el cfg tal cual (nada cambia). Las usa scripts/presets/ugc_dinamico.py."""
    cfg = CFG["presets"][sp["preset"]]
    if not (sp.get("al_cuadro") or sp.get("ancho_max") or sp.get("cfg") or sp.get("escala")): return cfg
    cfg = dict(cfg)
    if sp.get("escala"):   # (11-10, editor de retoques V5) "escala": factor 0.5-2 sobre TODOS los tamaños (cap) del preset; el ancho máximo sigue mandando
        f = float(sp["escala"]); num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
        for k in list(cfg):
            if k == "cap" or (k.endswith("_cap") and not k.startswith("_")):
                v = cfg[k]; cfg[k] = round(v * f, 2) if num(v) else [round(x * f, 2) if num(x) else x for x in v] if isinstance(v, list) else v
            elif k == "slots" and isinstance(cfg[k], list):
                cfg[k] = [dict(s, cap=round(s["cap"] * f, 2)) if isinstance(s, dict) and num(s.get("cap")) else s for s in cfg[k]]
    if sp.get("cfg"): cfg.update(sp["cfg"])   # 28-09: pisada libre de parámetros del json por aplicación (ugc-dinámico)
    if sp.get("al_cuadro"):
        for k in list(cfg):
            if k.startswith("offset") or k in ("adelanto_s", "paso_min_s", "r2_min_tras_r1_s"): cfg[k] = 0.0
    if sp.get("ancho_max"):
        for k in list(cfg):
            if k.endswith("ancho_max") and isinstance(cfg[k], (int, float)): cfg[k] = min(cfg[k], sp["ancho_max"])
    return cfg


def _renglones_extra(sp, m):
    """(11-10, editor de retoques V21) RENGLÓN EXTRA de un texto: `"renglones": [{"lado": "arriba"|"abajo", "texto", "n"?}]` (lo agrega Leandro con el
    «+» del borde de la caja). Se dibuja con la fuente, tamaño, color, anclaje, tiempos y animación (entrada/salida incluidas) del renglón más
    arriba (arriba) o más abajo (abajo) del texto, a 1,55 alturas de letra (n veces). Es texto EXTRA: no cuenta para «34 letras» ni entra a la meta."""
    out = []
    for r in sp.get("renglones") or []:
        txt = str(r.get("texto") or "").strip()
        if not txt or not m: continue
        arriba = r.get("lado") == "arriba"
        ref = min(m, key=lambda e: e["caja1080"][1]) if arriba else max(m, key=lambda e: e["caja1080"][3])
        n = max(1, int(r.get("n") or 1)); h = float(ref["cap_px"])
        base = float(ref["base"]) + (-1 if arriba else 1) * 1.55 * h * n
        out += elemento(txt, ref["fuente"], ref["fs"], float(ref["x"]) - _DX[0], base - _DY[0], ref["an"], ref["t0"], ref["t1"], ref["color"],
                        dict(ref["anim"]), LAYER0 + 20, op_final=ref.get("op_final", 1.0))
    # Name «renglon_extra» (igual que el del sub): `subs_vs_guion` lo salta — es texto declarado a mano, no voz (hallado en la prueba V21)
    return [l.replace(",Preset,,0,0,,", ",Preset,renglon_extra,0,0,,", 1) for l in out]


def correr(tr, words, disp, out_end, meta):
    """dibuja UN tramo → líneas Dialogue; `meta` recibe la geometría de cada elemento."""
    sp = tr["spec"]; _TOPE[0] = sp.get("ancho_max"); _DY[0] = float(sp.get("dy") or 0.0); _DX[0] = float(sp.get("dx") or 0.0)
    _LECT_ON[0] = bool(sp.get("lectura")); _T_INI[0] = None; _EST_F[0] = float(sp.get("est_f") or 1.0) * float(sp.get("escala") or 1.0)
    _PCOL[0] = _mapa_pcol(sp.get("palabras_color"))
    _SMUL[0] = float(sp["sombra"]) if sp.get("sombra") is not None else 1.0
    _ENT[0] = sp["entrada"] if isinstance(sp.get("entrada"), dict) and sp["entrada"].get("tipo") in ENTRADAS else None   # V9c
    _SAL[0] = sp["salida"] if isinstance(sp.get("salida"), dict) and sp["salida"].get("tipo") in SALIDAS else None   # V10a
    # 29-09 (opción para la lectura mínima): "retraso_s" atrasa la entrada de ESTE tramo; "extiende_s" (en el tramo
    # anterior) lo deja ese tiempo más en pantalla — van de a pareja
    _MIN_T0[0] = words[tr["i0"]]["s"] + sp["retraso_s"] if sp.get("retraso_s") else None
    _RL[0] = _lista_renglones(sp); _RC[0] = 0; _RT[0] = [fijas_mayus(t) for t in abajo_mayus(sp.get("textos"), sp.get("preset")) or []] or None   # 21-10: apertura por renglón (sin ítems con "entrada" = None)
    # P12 (XCEPTION 17-11) TEXTO-LAYOUT, todas opcionales: tracking por palabra, espaciado, justificado y las palabras dichas (tipeo)
    _PTRK[0] = _mapa_trk(sp.get("palabras_tracking"))
    _ESP[0] = min(float(ESPACIADO_MAX), float(sp["espaciado_palabras"])) if float(sp.get("espaciado_palabras") or 1) > 1 else None
    j = sp.get("justificar"); _JUST[0] = (JUSTIFICA_ANCHO if j is True else max(0.3, min(1.0, float(j)))) if j else None
    pal = palabras(tr["i0"], tr["i1"], words, disp); _PAL[0] = pal
    try:
        la = _EN.curva("linea_activa", **(sp["linea_activa"] if isinstance(sp["linea_activa"], dict) else {})) if sp.get("linea_activa") else None
        if la:   # D09: 1.er pase sólo para saber cuándo entra cada renglón (el 2.º lo difumina en el t0 del siguiente); meta descartada
            m0 = []
            PRESETS[sp["preset"]](pal, sp.get("textos"), sp, cfg_de(sp), t_fin(tr, words, out_end), m0)
            _RC[0] = 0; _T_INI[0] = None
            _LA[0] = {"curva": la, "k": 0, "sig": [min((u["t0"] for u in m0 if u["t0"] > e["t0"] + 0.01), default=None) for e in m0]}
            if meta is None: meta = []
        ls = PRESETS[sp["preset"]](pal, sp.get("textos"), sp, cfg_de(sp),
                                   t_fin(tr, words, out_end), meta)
        _RL[0] = None
        if la: ls = list(ls) + _flechas(m0, la)
        if sp.get("renglones"): ls = list(ls) + _renglones_extra(sp, meta)   # V21: sin la clave, el ASS es el de siempre
        return ls
    finally:
        _TOPE[0] = None; _DY[0] = 0.0; _DX[0] = 0.0; _LECT_ON[0] = False; _T_INI[0] = None; _MIN_T0[0] = None; _EST_F[0] = 1.0; _PCOL[0] = None; _SMUL[0] = 1.0; _ENT[0] = None; _SAL[0] = None; _RL[0] = None; _RC[0] = 0; _RT[0] = None
        _PTRK[0] = None; _ESP[0] = None; _JUST[0] = None; _PAL[0] = None; _LA[0] = None


def _flechas(m0, la):
    """P12 (D09, ficha 17 R4): flecha «→» azul a la IZQUIERDA del renglón activo, desde que entra hasta que entra el siguiente (los
    renglones que entran juntos = un grupo, flecha en el de arriba). Dibujo suelto (Name «flecha_linea_activa», \\p1: los gates de sub
    lo saltan); medidas y color de entradas.json «linea_activa»; halo = el del texto (`sombra`)."""
    grupos = []
    for e in sorted(m0, key=lambda e: e["t0"]):
        if grupos and abs(grupos[-1][0] - e["t0"]) <= 0.01: grupos[-1][1].append(e)
        else: grupos.append((e["t0"], [e]))
    sh = sombra(); col = _col_ass(la["flecha_color"]) or C["colores"]["blanco"]; out = []
    for i, (t0, es) in enumerate(grupos):
        fin = max(e["t1"] for e in es)
        if i + 1 < len(grupos): fin = min(fin, grupos[i + 1][0])
        if fin - t0 < 0.05: continue
        top = min(es, key=lambda e: e["caja1080"][1]); cap = float(top["cap_px"]); base = float(top["caja1080"][3])
        L = la["flecha_largo_cap"] * cap; H = la["flecha_alto_cap"] * cap; s = max(3.0, 0.12 * cap); hd = 0.5 * H; c = H / 2
        xa = max(4.0, min(e["caja1080"][0] for e in es) - la["flecha_aire_cap"] * cap - L)
        ya = base - la["flecha_centro_cap"] * cap - c
        dib = (f"m 0 {c - s / 2:.1f} l {L - hd:.1f} {c - s / 2:.1f} {L - hd:.1f} 0 {L:.1f} {c:.1f} {L - hd:.1f} {H:.1f} "
               f"{L - hd:.1f} {c + s / 2:.1f} 0 {c + s / 2:.1f}")
        out.append(f"Dialogue: {LAYER0 + 19},{cs(t0)},{cs(fin)},Preset,flecha_linea_activa,0,0,,{{\\an7\\pos({xa:.1f},{ya:.1f})"
                   f"\\fad({min(la['ms'], 200)},0)\\bord{sh['bord']}\\blur{sh['blur']}\\shad0\\1c{col}\\3c&H000000&"
                   f"\\1a&H00&\\3a{_alfa(sh['op'])}\\p1}}{dib}{{\\p0}}")
    return out


def t_fin(tr, words, out_end):
    # 29-09: `corta_en` = un cambio de MODO del cuadro (full↔split↔PIP): el cartel no lo cruza (ugc_dinamico)
    ce = tr["spec"].get("corta_en")
    f = _t_fin(tr, words, out_end)
    return min(f, float(ce)) if ce else f


def _t_fin(tr, words, out_end):
    i1 = tr["i1"]
    if i1 + 1 < len(words) and words[i1 + 1]["s"] - words[i1]["e"] < C["fin"]["hueco_max_s"]:
        return words[i1 + 1]["s"] + float(tr["spec"].get("extiende_s") or 0.0)
    # 29-09 (lectura mínima): antes de una pausa larga o al final de la pieza el cartel se queda hasta el piso del
    # cartel (0,8 s) después de su última palabra, sin pisar la palabra siguiente
    cola = max(C["fin"]["cola_s"], LECT["piso_cartel_s"]) if tr["spec"].get("lectura") else C["fin"]["cola_s"]
    tope = words[i1 + 1]["s"] if i1 + 1 < len(words) else out_end
    return min(out_end, tope, words[i1]["e"] + cola)


def eventos(tramos, words, disp, out_end, meta=None):
    """→ líneas Dialogue de todos los tramos. `meta` (lista) recibe la geometría esperada de cada
    elemento; con la variable de entorno PRESETS_META=<archivo.json> además se escribe a disco
    (la usa muestra_presets.py → verificar_presets.py, sin tocar subs.py)."""
    import os
    dump = os.environ.get("PRESETS_META")
    if dump and meta is None: meta = []
    lines = []
    _SFX.clear()
    for k, tr in enumerate(tramos):
        sp = tr["spec"]
        pal = palabras(tr["i0"], tr["i1"], words, disp)
        tf = t_fin(tr, words, out_end)
        m = []
        ls = correr(tr, words, disp, out_end, m)
        nl = sum(letras(e["texto"]) for e in m)   # 28-09 Leandro: «máximo 34 letras por preset»
        if nl > MAX_LETRAS:
            msg = (f"preset {sp['preset']} «{' '.join(e['texto'] for e in m)}»: {nl} letras > {MAX_LETRAS} "
                   f"(Leandro 28-09: «máximo 34 letras por preset»)")
            if not sp.get("largo_declarado"):
                raise SystemExit("!! " + msg + " — partir la frase en dos aplicaciones (ugc_dinamico lo hace solo) "
                                 "o declarar \"largo_declarado\": true en el spec")
            print("   (largo_declarado) " + msg)
        if sp.get("detras"):
            # 29-09 (Leandro: «permiso detrás de cabeza»): el tramo va DETRÁS de la persona. En master.ass queda como
            # Comment (no se quema encima; subs_vs_guion lo lee igual) con estilo PresetDetras; subs.py corre
            # detras_cabeza.py, que lo quema sobre av_nosubs y vuelve a poner a la persona encima (máscara rembg).
            ls = [l.replace("Dialogue: ", "Comment: ", 1).replace(",Preset,", ",PresetDetras,", 1) for l in ls]
        lines += ls
        if sp.get("sfx"):  # 28-09: pop opcional sobre el ATAQUE visual de cada palabra grande/dorada
            _SFX.extend({"t": e["t0"], "texto": e["texto"], "preset": sp["preset"], "rol": e["rol"],
                         "caja1080": e["caja1080"]} for e in m if e["rol"] in C["sfx"]["roles"])
        if meta is not None: meta.append({"preset": sp["preset"], "i0": tr["i0"], "i1": tr["i1"], "t_fin": tf,
                                          "palabras": [(p["t"], p["s"], p["e"]) for p in pal], "elementos": m,
                                          "detras": bool(sp.get("detras"))})   # 02-10: Remotion no lo dibuja (va en av_nosubs_detras)
        print(f"preset {sp['preset']}: palabras {tr['i0']}-{tr['i1']} «{' '.join(p['t'] for p in pal)}» → {len(ls)} eventos")
    if dump: json.dump(meta, open(dump, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return lines


_SFX = []  # lo llena eventos() con los tramos que traen "sfx": true


def exportar_sfx(edit):
    """28-09 (Leandro, sobre el pop en las palabras doradas: «sí y también no» → opcional por aplicación).
    subs.py la llama después de eventos(): deja <edit>/presets_sfx.json con el instante en que ENTRA cada
    palabra (t0 del evento ASS = su ataque visual). La mezcla la hace scripts/presets/sfx_presets.py sobre
    final.mp4 (re-mux del audio, el video va copiado). Sin ningún "sfx": true la lista queda vacía."""
    p = Path(edit) / "presets_sfx.json"
    json.dump({"_que_es": "instantes (s, timeline de salida) donde entra cada palabra con SFX; lo mezcla sfx_presets.py",
               "sfx": list(_SFX)}, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if _SFX: print(f"presets: {len(_SFX)} SFX → {p.name} (mezclar con scripts/presets/sfx_presets.py)")


def inicio(tramos, words, disp, out_end):
    """instante en que aparece el PRIMER texto de cada tramo (puede adelantarse a la voz: cifra, lista, CTA)."""
    r = []
    for tr in tramos:
        m = []
        correr(tr, words, disp, out_end, m)
        r.append(min([e["t0"] for e in m] + [words[tr["i0"]]["s"]]))
    return r


def copiar_fuentes(dir_fonts):
    dir_fonts = Path(dir_fonts); dir_fonts.mkdir(parents=True, exist_ok=True)
    for fam, rel, *_ in FUENTES.values():
        dst = dir_fonts / Path(rel).name
        if not dst.exists(): shutil.copy(BANCO / rel, dst)
