# -*- coding: utf-8 -*-
"""tope_broll.py — UN solo lugar para la duración de un b-roll en pantalla (Leandro 07-10 · 17-11).

⛔ 17-11 (Leandro «si, pasalo», ritmo de MAGIC-CLEAN v6 — `Downloads/MAGIC-CLEAN/_MEDICION/editar_magic.py` L590-596): sobre A-ROLL
(hay palabras que anclan) el b-roll DURA LO QUE SE TARDA EN DECIR SUS PALABRAS ANCLA → `ventana_ancla` (entra 0,04 s antes de la
1.ª palabra, sale 0,10 s después de la última). SIN TOPE FIJO: el techo es el FIN DE FRASE (`cruza_frase` → rojo, no declarable).
Piso 0,5 s; la ACCIÓN (rocía, aplica, gotero… `es_accion`) tiene piso 2,2 s recortado por el fin de frase. Huecos de cara
< 0,45 s entre dos b-roll (< 0,35 s en la cabeza/cola) se cubren → `cubrir_destellos`. Reemplaza el «tope 2,2 s / promedio ~1,9 s /
uno estirado a 2,6 s» del 10-10 / 20-10 para el a-roll (`anclado=True`).
  · SIN palabras que anclen (editor de VO, slideshow sin voz, placas generadas onda/contador/línea de tiempo) sigue el tope
    2,2 s del 10-10 (`TOPE_SIN_ANCLA_S`, default `anclado=False`) y la tolerancia de estirado (`evaluar_estirado`).
Cuenta todo clip a pantalla completa, cutaway, plano de un split y fondo de pantalla verde; la ENDCARD queda afuera.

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

TOPE_SIN_ANCLA_S = 2.2      # Leandro 10-10 — desde 17-11 SÓLO sin palabras que anclen (VO / slideshow / placas)
TOPE_BROLL_S = TOPE_SIN_ANCLA_S   # alias histórico (llamadores sin voz)
TOPE_CAMINANDO_S = 2.0      # Leandro 08-10 — vale SIEMPRE, anclado o no

# ── 17-11 ritmo Magic Clean (editar_magic.py L590-596) ──
MARGEN_IN_S = 0.04          # entra 0,04 s antes de la 1.ª palabra ancla
MARGEN_OUT_S = 0.10         # sale 0,10 s después de la última
PEGADA_S = 0.03             # … pero no se mete más de 1 cuadro en la palabra vecina pegada (no parte una palabra)
ACCION_MIN_S = 2.2          # Leandro 15-11 «b-rolls más largos para que se vea la acción» — recortado por el fin de frase
PISO_BROLL_S = 0.5          # un plano de 0,5-1 s vale (listas, hook, «el inodoro» 0,56 s)
DESTELLO_ENTRE_S = 0.45     # hueco de cara < 0,45 s entre dos b-roll → se cubre (encadenados)
DESTELLO_BORDE_S = 0.35     # < 0,35 s de cara en la cabeza / cola → el b-roll llega al borde
CRUZA_TOL_S = 0.10          # habla de la otra oración que se tolera bajo el b-roll (la salida +0,10 en la pausa del punto)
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


def tope_para(nombre="", desc=None, anclado=False):
    """Tope en segundos para el clip `nombre`: 2,0 si es persona caminando; si no, ANCLADO a palabras (a-roll, 17-11) → None (sin
    tope fijo: manda el fin de frase), SIN anclar (VO / slideshow / placas) → 2,2 (`TOPE_SIN_ANCLA_S`)."""
    if es_caminando(nombre, desc):
        return TOPE_CAMINANDO_S
    return None if anclado else TOPE_SIN_ANCLA_S


def excede(dur, nombre="", desc=None, anclado=False):
    """True si el b-roll de `dur` segundos (clip `nombre`) viola su tope; la endcard queda afuera. `anclado=True` (a-roll): sólo el
    tope de persona caminando — el fin de frase lo mide `cruza_frase`."""
    t = tope_para(nombre, desc, anclado)
    return t is not None and dur > t + TOLERANCIA_S and not es_endcard(nombre) and not es_captura_fondo(nombre)


# ── 17-11 (Leandro «si, pasalo»): el b-roll del a-roll dura lo que se tarda en decir sus palabras ancla ─────────────────────
_ACCION = re.compile(r"roc[ií]a|rociando|spray|pulveriz|aplica|aplicando|unta|limpi|frota|refrieg|restrieg|cepill|"
                     r"vierte|vertiendo|echa\b|sirve\b|gotas?\b|gotero|dropper|masaj|massag|se (?:pone|coloca|pasa|pone)\b|"
                     r"pone (?:unas|las|una|el|la)|bajo la lengua|sublingual|abre el frasco|desenrosc|enrosc|exprime|escurre|"
                     r"lava\b|lavando|seca\b|secando|pours?\b|pouring|appl(?:y|ies|ying)|wip(?:e|es|ing)\b|scrub|rub(?:s|bing)?\b|"
                     r"clean(?:s|ing)\b|drops?\b|spray", re.I)
_FIN_FRASE = re.compile(r"[.?!…]+[\"'»”)\]]*$")


def es_accion(nombre="", desc=None, declarado=None):
    """True si el b-roll muestra un GESTO que necesita verse (piso 2,2 s, Leandro 15-11). Manda lo DECLARADO (`"accion": true/false`
    en `_PLAN-BROLL.json`); si no, la descripción (la del plan o la del índice del banco) y el nombre del clip."""
    if declarado is not None:
        return bool(declarado)
    d = desc if desc is not None else _descripcion(nombre)
    return bool(_ACCION.search(d or "") or _ACCION.search(Path(str(nombre or "")).stem.replace("_", " ")))


def _txt(w):
    return str(w.get("text") or w.get("word") or w.get("w") or "").strip()


def es_fin_frase(w):
    """la palabra cierra oración (. ? ! … al final, con comillas/paréntesis de cierre)."""
    return bool(_FIN_FRASE.search(_txt(w)))


def fin_de_frase(W, k):
    """índice de la última palabra de la oración que contiene a la palabra k (la última de W si no hay puntuación)."""
    j = k
    while j < len(W) - 1 and not es_fin_frase(W[j]):
        j += 1
    return j


def salida_palabra(W, k):
    """borde de SALIDA limpio tras la palabra k: +0,10 s, sin meterse más de 1 cuadro (0,03) en la palabra siguiente pegada."""
    e = W[k]["e"]
    if k + 1 < len(W):
        return min(e + MARGEN_OUT_S, max(e, W[k + 1]["s"]) + PEGADA_S)
    return e + MARGEN_OUT_S


def parte_palabra(t, W, tol=0.08):
    """La palabra de W que un borde de b-roll en `t` PARTE (cae dentro de [s + tol, e − tol]); None si cae entre palabras.
    17-11: el borde del b-roll se ancla a las palabras (`entrada_palabra` / `salida_palabra`), no a la minipausa de la onda —
    una «t» o una «p» hacen silencio DENTRO de la palabra y no son borde (H75 ad4: «necesi|tan.»)."""
    return next((w for w in W if w["s"] + tol < t < w["e"] - tol), None)


def entrada_palabra(W, k):
    """borde de ENTRADA limpio antes de la palabra k: −0,04 s, sin meterse más de 1 cuadro en la cola de la anterior pegada."""
    s = W[k]["s"]
    a = s - MARGEN_IN_S
    if k > 0:
        a = max(a, min(s, W[k - 1]["e"]) - PEGADA_S)
    return max(0.0, a)


def ventana_ancla(W, i0, i1, accion=False, techo=None):
    """(t0, t1) del b-roll anclado a las palabras W[i0..i1] (W = [{text, s, e}] en el tiempo de la pieza). Es la cuenta de
    `editar_magic.py` L590-596: entra −0,04 s / sale +0,10 s; si dura menos que el piso (2,2 s ACCIÓN, si no 0,5 s) sale en la 1.ª
    palabra siguiente que lo alcanza (nunca en mitad de una palabra); el TECHO es la salida de la última palabra de la frase
    (o `techo` si se pasa). Sin tope fijo."""
    oa = entrada_palabra(W, i0)
    jf = fin_de_frase(W, i1)
    tope = salida_palabra(W, jf) if techo is None else techo
    ob = salida_palabra(W, i1)
    mn = ACCION_MIN_S if accion else PISO_BROLL_S
    k = i1
    while ob - oa < mn - 1e-9 and k < jf:
        k += 1
        ob = salida_palabra(W, k)
    return round(oa, 4), round(min(ob, tope), 4)


def _nombre_item(x):
    return x.get("clip") or x.get("nombre") or x.get("src") or ""


def cubrir_destellos(v, fin, nombre=_nombre_item, fijo=lambda x: False, W=None):
    """paso «sin destellos» de `editar_magic.py` L596. `v` = [{t0, t1, …}] ORDENADOS por t0 (se modifican en el lugar):
    < 0,35 s de cara en la cabeza → t0 = 0 · hueco de cara < 0,45 s entre dos → comparten borde · < 0,35 s antes de `fin` → t1 = fin
    (`fin=None`: la cola no se toca). Se estira el de ANTES; entra antes el de DESPUÉS si estirar el de antes lo pasa de su tope
    (persona caminando), si es `fijo(x)` (no se mueve) o si el de antes cierra oración justo ahí (con `W`: el hueco es el arranque de
    la oración siguiente → lo tapa el que la cuenta, sin CRUZA_FRASE). → v"""
    if not v:
        return v
    p = v[0]
    if 0 < p["t0"] < DESTELLO_BORDE_S and not fijo(p) and not excede(p["t1"], nombre(p), anclado=True):
        p["t0"] = 0.0
    for a, b in zip(v, v[1:]):
        if not 0 < b["t0"] - a["t1"] < DESTELLO_ENTRE_S:
            continue
        cierra = W is not None and any(es_fin_frase(w) and a["t1"] - MARGEN_OUT_S - 0.05 <= w["e"] <= a["t1"] for w in W)
        va_a = not fijo(a) and not excede(b["t0"] - a["t0"], nombre(a), anclado=True)
        va_b = not fijo(b) and not excede(b["t1"] - a["t1"], nombre(b), anclado=True)
        if va_a and not (cierra and va_b):
            a["t1"] = b["t0"]
        elif va_b:
            b["t0"] = a["t1"]
    u = v[-1]
    if fin is not None and 0 < fin - u["t1"] < DESTELLO_BORDE_S and not fijo(u) \
            and not excede(fin - u["t0"], nombre(u), anclado=True):
        u["t1"] = fin
    return v


SIN_CARA_MAX = 0.80         # 17-11: > 80 % del video tapado por b-roll → aviso (Magic Clean v1 dio 87 % y se bajó a 71 %)
RACHA_MAX = 3               # ≤ 3 b-roll seguidos sin volver a la cara (regla que sigue)


CON_PERSONA = ("split", "verde", "pip", "esquina")


def tapa_persona(x):
    """¿El b-roll `x` saca a la persona del cuadro? Sí a pantalla completa (full / cutaway / insert); no en split, verde o PIP,
    donde la persona sigue en cuadro (Leandro 23-10: «b-rolls en split: NO, no cuenta» para la racha). Mira `formato`
    (broll_vs_reglas) o `modo` (split.json / plan_broll)."""
    f = str(x.get("formato") or x.get("modo") or "full").lower()
    return not any(k in f for k in CON_PERSONA)


def cobertura(v, fin):
    """fracción del video [0, fin] SIN la persona: la tapan los planos `v` ([{t0, t1, formato|modo}], unión) que la sacan del
    cuadro (`tapa_persona`)."""
    cub, t = 0.0, 0.0
    for p in sorted((x for x in v if tapa_persona(x)), key=lambda x: x["t0"]):
        a, b = max(p["t0"], t), min(p["t1"], fin)
        if b > a:
            cub += b - a
        t = max(t, p["t1"])
    return cub / fin if fin else 0.0


ENUM_CORTA = 4              # oración de ≤ 4 palabras = ítem de lista coral («Cansancio. Mareos. Zumbido.»)
_SEP_LISTA = (",", ";", ":")


def es_enumeracion(t0, t1, W, tol=CRUZA_TOL_S):
    """¿La tira de b-roll [t0, t1] tapa una ENUMERACIÓN? (Leandro 17-11 «se puede»: ahí valen > 3 b-roll seguidos y > 5 s
    sin la cara — Magic Clean v6 encadena 6 en «el horno…, la campana…, abajo de la bacha, cinco productos…, hasta que…».)
    Sí si los separadores de lista dentro del tramo son ≥ 2 — cada «,» «;» «:» que no cierra la oración + cada oración
    corta (≤ ENUM_CORTA palabras, lista coral) — y no tapa dos o más oraciones LARGAS (eso es explicar, no enumerar)."""
    tocadas = [o for o in oraciones(W)
               if sum(max(0.0, min(t1, w["e"]) - max(t0, w["s"])) for w in o) > tol]
    largas = [o for o in tocadas if len(o) > ENUM_CORTA]
    if len(largas) >= 2:
        return False
    sep = len(tocadas) - len(largas)
    for o in largas:
        sep += sum(1 for w in o[:-1] if t0 - tol < w["s"] < t1 + tol and _txt(w).endswith(_SEP_LISTA))
    return sep >= 2


def rachas(v, max_=RACHA_MAX, W=None, enumeraciones=None):
    """[(t0, t1, n)] de cada tira de MÁS de `max_` b-rolls encadenados (sin cara entre ellos, borde a < 0,01 s).
    Uno que PISA al anterior (arranca > 0,10 s antes de que termine) es el mismo lugar — el plan y su plano FIJO de
    split.json (H75 ad4, 17-11) — y no suma otro b-roll a la tira. Sólo cuentan los que sacan a la persona (`tapa_persona`).
    Con las palabras `W`, la tira que tapa una enumeración (`es_enumeracion`, Leandro 17-11 «se puede») no se devuelve:
    se anota en la lista `enumeraciones` si viene."""
    out, n, t0_cur, fin_cur = [], 0, None, None

    def _cerrar():
        if n <= max_:
            return
        if W and es_enumeracion(t0_cur, fin_cur, W):
            if enumeraciones is not None:
                enumeraciones.append((t0_cur, fin_cur, n))
            return
        out.append((t0_cur, fin_cur, n))

    for p in sorted((x for x in v if tapa_persona(x)), key=lambda x: x["t0"]):
        if n and p["t0"] - fin_cur < 0.01:
            if p["t0"] > fin_cur - 0.10:
                n += 1
            fin_cur = max(fin_cur, p["t1"])
            continue
        _cerrar()
        n, t0_cur, fin_cur = 1, p["t0"], p["t1"]
    _cerrar()
    return out


def oraciones(W):
    """W partido en oraciones (listas de palabras) por la puntuación de cierre."""
    out, cur = [], []
    for w in W:
        cur.append(w)
        if es_fin_frase(w):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def cruza_frase(t0, t1, W, tol=CRUZA_TOL_S):
    """None si el b-roll [t0, t1] tapa habla de UNA sola oración; si tapa > `tol` s de habla de dos o más → «tras «palabra»» (la
    última palabra de la 1.ª oración tapada). Es el techo del b-roll anclado (17-11): ROJO, no declarable."""
    tocadas = []
    for o in oraciones(W):
        hab = sum(max(0.0, min(t1, w["e"]) - max(t0, w["s"])) for w in o)
        if hab > tol:
            tocadas.append(o)
    if len(tocadas) < 2:
        return None
    return f"tras «{_txt(tocadas[0][-1])}»"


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
