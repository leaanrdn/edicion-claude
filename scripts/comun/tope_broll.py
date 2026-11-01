# -*- coding: utf-8 -*-
"""tope_broll.py — UN solo lugar para el tope de duración de un b-roll en pantalla (Leandro 07-10).

⛔ NINGÚN B-ROLL > 2,2 s EN PANTALLA, siempre (Leandro 10-10: promedio ~1,9 s; pisa el 3,0 del 07-10 y el 4 viejo). Cuenta todo clip a pantalla completa, cutaway,
plano de un split y fondo de pantalla verde; la ENDCARD queda afuera. Si un tramo pide más, se agrega un 2.º clip.
Los topes más estrictos siguen: ~2,5 s sobre a-roll (`broll_vs_reglas.py` B3), 2,5 s en rehook.

⛔ CLIP DE PERSONA CAMINANDO → máx. 2,0 s (Leandro 08-10, R70-ad1 0:15 `Man_walking_toward_camera_smiling`, 4 s:
«muy monótono, no pasa mucho»). Se detecta por el NOMBRE del clip («walk», «camin») o por la DESCRIPCIÓN del índice del
banco («camina…»); vale para todo tipo de video (a-roll, VO, slideshow). Si el tramo pide más, otro clip.

⛔ EXCEPCIÓN (Leandro 27-10, H66-R1 ad2; reglas/BROLL.md § Tope de 3 s por clip): la PIZARRA ANIMADA de
`scripts/componer/pizarra_placa.py` en PANTALLA DIVIDIDA no tiene tope (dibujo que cambia cada 1-1,5 s, Gonza en cuadro
todo el tiempo) y no es b-roll para las cuentas. Se reconoce por la MARCA que deja el script — sidecar `<mp4>.json` con
`"origen": "pizarra_placa"` + `bytes`/`sha1` del mp4 (si el mp4 cambió, la marca no vale) —, NUNCA por el nombre. Sólo en
split: a pantalla completa sigue con tope, y todo OTRO b-roll en split también → `exento_tope(formato, mp4)`.

⛔ INSERTS FUERA DEL TOPE (Leandro 01-11, reglas/BROLL.md § «INSERTS: su tramo + hasta 2 tramos más»): un INSERT = b-roll CHICO
sobre el a-roll con la persona en cuadro (plano `insert` de split_aroll · recuadro de compose.json que no ocupa el ancho ·
post_fx `insert_recuadro`/`insert_oido` · `edit/inserts_detras.json`). No tiene tope de 2,2 s ni «nunca cruza un punto»: dura su
tramo y hasta 2 tramos más (`TRAMOS_INSERT_MAX` = 3 contando el suyo; tramo = `tramos_sentido`, la unidad del editor de
retoques) y corta en el cambio de objeto/b-roll/formato. El FONDO de un pip/croma (inserts de compose a pantalla completa o
franja), los planos `split`/`full` y `_broll_extra` (fondo/esquina/cutaway) SIGUEN con tope → `zona_es_recuadro`.
"""
import hashlib
import json
import re
import time
from pathlib import Path

TOPE_BROLL_S = 2.2          # Leandro 10-10: promedio ~1,9 s, tope 2,2 s (pisa 3,0)
TOPE_CAMINANDO_S = 2.0
TOLERANCIA_S = 0.04          # 1 cuadro a 30 fps de redondeo (2,233 s se acepta como 2,2)
_ENDCARD = ("endcard", "placa_publicitaria", "placa publicitaria", "animar_endcard")
_CAMINA = re.compile(r"walk|camin|strol", re.I)
_BANCO = Path(r"C:/Users/user/Downloads/BANCO CLIPS MENTRA LABS")
_DESC = None                 # basename → descripción (índice Gemini del banco), se carga una vez


# Tolerancia de estirado (Leandro 20-10): si NO queda otra (no se puede partir/recortar sin cortar entre palabras de corrido), UN SOLO
# b-roll por video puede llegar a 2,6 s. Nunca dos, nunca > 2,6 s, nunca cruza un punto (eso lo mide su propio gate), y se anota en el informe.
# No vale para persona caminando (su tope 2,0 s no se estira). 2,60 s pasa; 2,61 s no (1 cuadro a 30 fps = 0,033 s).
TOPE_ESTIRADO_S = 2.6
ESTIRADOS_MAX = 1
EPS_ESTIRADO_S = 0.005

# Inserts (Leandro 01-11): su tramo + hasta 2 más. El planeador propone +1 por default (máximo +2).
TRAMOS_INSERT_MAX = 3
TRAMOS_INSERT_MAS_DEFAULT = 1


def zona_es_recuadro(z, ancho=1080):
    """`zona` [x, y, w, h] de un insert de compose.json (como la lee marco_pip.py) → True si es un RECUADRO que no ocupa el ancho
    (la persona sigue en cuadro = insert). Pantalla completa [0,0,1080,1920] o franja a todo el ancho (split de R64-c6) → False."""
    try:
        return float(z[2]) < ancho - 80
    except (TypeError, ValueError, IndexError):
        return False


def tramos_de_ventana(tramos, words, t0, t1):
    """índices de los tramos (`tramos_sentido.tramos(...)["tramos"]`) que abarca la ventana [t0, t1]: un tramo cuenta si el
    PUNTO MEDIO de alguna de sus palabras cae adentro. Ventana sobre silencio puro → []."""
    return [k for k, t in enumerate(tramos)
            if any(t0 < (w["s"] + w["e"]) / 2 < t1 for w in words[t["i0"]:t["i1"] + 1])]


def evaluar_estirado(clips, ya_usados=0):
    """clips = [(id, dur_s, nombre)] EN ORDEN DE APARICIÓN. Devuelve [(id, estado, aviso)] sólo de los que pasan su tope normal + tolerancia
    de cuadro (`excede`): estado 'tolerancia' (el 1.º ≤ 2,6 s que no es persona caminando; aviso «tolerancia 1/1») o 'rojo'
    (ya se usó la tolerancia, > 2,6 s, o camina). `ya_usados` = estirados que otro tramo de la misma pieza ya gastó."""
    usados, out = ya_usados, []
    for cid, dur, nombre in clips:
        if not excede(dur, nombre):
            continue
        if es_caminando(nombre):
            out.append((cid, "rojo", f"{dur:.2f} s > {TOPE_CAMINANDO_S} s (persona caminando: no se estira)"))
        elif dur > TOPE_ESTIRADO_S + EPS_ESTIRADO_S:
            out.append((cid, "rojo", f"{dur:.2f} s > {TOPE_ESTIRADO_S} s (máximo de la tolerancia)"))
        elif usados >= ESTIRADOS_MAX:
            out.append((cid, "rojo", f"{dur:.2f} s > {TOPE_BROLL_S} s y la tolerancia ya se usó {usados}/{ESTIRADOS_MAX} en este video"))
        else:
            usados += 1
            out.append((cid, "tolerancia", f"tolerancia {usados}/{ESTIRADOS_MAX}: {dur:.2f} s (tope {TOPE_BROLL_S} s, estirado ≤ {TOPE_ESTIRADO_S} s)"))
    return out


def es_endcard(nombre):
    n = str(nombre or "").lower()
    return any(k in n for k in _ENDCARD)


def _descripcion(nombre):
    global _DESC
    if _DESC is None:
        _DESC = {}
        try:
            g = json.loads((_BANCO / "_INDICE_GEMINI.json").read_text(encoding="utf-8"))
            for k, v in g.items():
                if isinstance(v, dict):
                    _DESC[Path(k).name.lower()] = v.get("descripcion") or ""
        except (OSError, ValueError):
            pass
    return _DESC.get(Path(str(nombre or "").replace("\\", "/")).name.lower(), "")


def es_caminando(nombre, desc=None):
    """True si el clip es de una persona CAMINANDO (nombre o descripción del índice)."""
    if es_endcard(nombre):
        return False
    d = desc if desc is not None else _descripcion(nombre)
    d = re.split(r"\bmientras\b", d or "", maxsplit=1)[0]   # sólo el sujeto principal («…árbol… mientras dos personas caminan al fondo» no)
    return bool(_CAMINA.search(Path(str(nombre or "")).name) or _CAMINA.search(d))


def tope_para(nombre="", desc=None):
    """Tope en segundos para el clip `nombre`: 2,0 si es persona caminando, si no 2,2 (`TOPE_BROLL_S`)."""
    return TOPE_CAMINANDO_S if es_caminando(nombre, desc) else TOPE_BROLL_S


def excede(dur, nombre="", desc=None):
    """True si el b-roll de `dur` segundos (clip `nombre`) viola su tope; la endcard queda afuera."""
    return dur > tope_para(nombre, desc) + TOLERANCIA_S and not es_endcard(nombre) and not es_captura_fondo(nombre)


def es_captura_fondo(nombre):
    """12-10 (FOUNDER H25): `fondo_captura*.mp4` = la CAPTURA de una reseña (PNG) a pantalla completa con el resaltado,
    generada por `captura_resaltada.py`; es el fondo de todo el hook, NO un clip de b-roll → fuera del tope."""
    return Path(str(nombre or "").replace("\\", "/")).name.lower().startswith("fondo_captura")


# ── 27-10 (Leandro, H66-R1 ad2): PIZARRA ANIMADA en SPLIT = exenta del tope (ver el docstring) ─────────────────────────────
ORIGEN_PIZARRA = "pizarra_placa"
EXENTO_PIZARRA = "exento: pizarra animada en split (Leandro 27-10)"


def marca_path(mp4):
    """sidecar de la marca: `<clip>.mp4.json` al lado del mp4."""
    return Path(str(mp4) + ".json")


def _sha1(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def escribir_marca_pizarra(mp4, **datos):
    """La escribe `pizarra_placa.py` después de CADA render (y `--solo-marca` para un mp4 ya hecho, sin tocarlo).
    `datos` = escena, dibujos, zoom, costura… (informativos). → ruta del sidecar."""
    mp4 = Path(mp4)
    d = {"origen": ORIGEN_PIZARRA, "bytes": mp4.stat().st_size, "sha1": _sha1(mp4),
         "fecha": time.strftime("%Y-%m-%d %H:%M:%S"), **datos,
         "regla": "en SPLIT exenta del tope 2,2 s y de las cuentas de b-roll (Leandro 27-10, reglas/BROLL.md § Tope de 3 s por "
                  "clip); a pantalla completa NO"}
    s = marca_path(mp4)
    s.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    return s


def marca_pizarra(mp4):
    """dict de la marca si `mp4` salió de `pizarra_placa.py` y la marca es de ESTE archivo (bytes + sha1); si no, None."""
    try:
        mp4 = Path(mp4)
        d = json.loads(marca_path(mp4).read_text(encoding="utf-8"))
        if d.get("origen") != ORIGEN_PIZARRA or int(d.get("bytes", -1)) != mp4.stat().st_size:
            return None
        if d.get("sha1") != _sha1(mp4):
            return None
        return d
    except (OSError, ValueError, TypeError, AttributeError):
        return None


def exento_tope(formato, mp4):
    """motivo (str) si el plano queda FUERA del tope y de las cuentas de b-roll: SÓLO la pizarra animada marcada en `split`.
    Si no, None (a pantalla completa / insert / pip / verde, o sin marca válida → sigue con tope)."""
    if formato != "split" or not mp4:
        return None
    return EXENTO_PIZARRA if marca_pizarra(mp4) else None
