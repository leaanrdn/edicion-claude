# -*- coding: utf-8 -*-
"""Contador de fonemas rioplatense + QA de RITMO sobre un .md de renovación.

QUÉ MIDE EL RANGO, EN REALIDAD (medido en R32-c7, 2026-08-02): el motor **no alarga el clip para
meter más texto, acelera al locutor**. Un bloque de 134 fonemas salió en 7,33 s y uno de 86 en
6,20 s -> 18,3 contra 13,9 fonemas/s. O sea que 105-112 no calibra duración: calibra **velocidad
de habla**. De ahí los dos gates, con pesos distintos:

  ROJO  · DISPERSIÓN intra-creativo. Si el bloque más rápido y el más lento de la MISMA pieza
          difieren más de `--disp` % (default 20), se escuchan como dos personas distintas y rompe
          la continuidad de voz. Esto es lo que realmente se nota, y es lo que corta la entrega.
  ROJO  · PASARSE DEL MÁXIMO (112, o 70 en OFERTA). **No es estilo: el clip no se puede
          generar.** Un clip de Veo 3.1 da 8,0 s como máximo —medido sobre 247 clips a-roll de
          R38/R39/R40, ninguno lo supera— y a 14,6 fonemas/s eso son ~117 fonemas. Un bloque
          más largo se resuelve PARTIÉNDOLO, no acortándolo.
  AMARILLO · quedarse CORTO. Un bloque corto y bueno vale más que uno estirado hasta el número;
          el relleno para llegar al mínimo es un defecto documentado ([[guion-bloques-drift]]).
          El rango es ASIMÉTRICO a propósito: pasarse es imposible, quedarse corto no.

En vox-pop la dispersión se calcula **por hablante** (labels tipo `RONDA 1 · A`): tres personas
distintas hablando a velocidades distintas es correcto; la misma persona cambiando de velocidad
entre rondas, no.

Convenciones del conteo (validadas contra bloques ya verificados de R27, dan 109-112):
  yeísmo (ll -> 1) · seseo (z / ce-ci -> s) · h muda · dígrafos ch, rr · qu/gu ante e,i -> 1 ·
  x -> /ks/ (2) · ñ -> 1 · tildes ignoradas. "Corte." NO se cuenta (es el ancla de trim).

Uso:
    python fonemas.py "frase suelta"
    python fonemas.py --md guiones/R28-JUEVES/mentra-r28-jueves-12.md        # QA de toda la tanda
    ... [--min 105] [--max 112] [--min-cta 44] [--max-cta 70] [--disp 20]
    ... [--rango-duro]        # vuelve al comportamiento viejo: el rango absoluto corta
    echo texto | python fonemas.py                                 # una línea por entrada
"""
import argparse, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")


ANCLA = re.compile(r"\s*\bcorte\.?\s*$", re.I)

_UNI = ("cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince "
        "dieciseis diecisiete dieciocho diecinueve veinte veintiuno veintidos veintitres "
        "veinticuatro veinticinco veintiseis veintisiete veintiocho veintinueve").split()
_DEC = "_ _ _ treinta cuarenta cincuenta sesenta setenta ochenta noventa".split()
_CEN = ("_ ciento doscientos trescientos cuatrocientos quinientos seiscientos setecientos "
        "ochocientos novecientos").split()
_LETRA = {"a": "a", "b": "be", "c": "ce", "d": "de", "e": "e", "k": "ka", "q": "cu"}


def _num(n):
    if n < 30:   return _UNI[n]
    if n < 100:  return _DEC[n // 10] + ("" if n % 10 == 0 else " y " + _UNI[n % 10])
    if n == 100: return "cien"
    if n < 1000: return _CEN[n // 100] + ("" if n % 100 == 0 else " " + _num(n % 100))
    if n < 1_000_000:
        m, r = divmod(n, 1000)
        return ("mil" if m == 1 else _num(m) + " mil") + ("" if r == 0 else " " + _num(r))
    return " ".join(_UNI[int(d)] for d in str(n))


def _digitos_a_palabras(txt):
    # ⛔ Los dígitos SE DICEN y ocupan clip: antes el filtro [^a-z] los borraba y «B6, B9, B12, D3»
    # contaba 4 fonemas (dichos: 25) y «5.000 · 15 · 60» contaba 0. R66-c1 llegó con 2 clips de
    # 8 s con el AUDIO CORTADO midiendo «113» cuando decían 138-139 (IMPREVISTOS §4).
    txt = re.sub(r"\b([abcdekq])(\d+)\b", lambda m: _LETRA[m.group(1).lower()] + " " + m.group(2),
                 txt, flags=re.I)                                   # vitaminas: B12 → be 12
    txt = re.sub(r"(\d+)\s*%", r"\1 por ciento", txt)
    txt = re.sub(r"(\d)\s*[x×]\s*(\d)", r"\1 por \2", txt)          # 2x1 → dos por uno (27-09)
    txt = re.sub(r"(?<=\d)\.(?=\d{3}\b)", "", txt)                  # 5.000 → 5000
    return re.sub(r"\d+", lambda m: " " + _num(int(m.group())) + " ", txt)


def fonemas(txt):
    # ⛔ «Corte.» es el ANCLA DE TRIM, no habla: NO se cuenta. El docstring lo decía desde siempre
    # pero el código no lo hacía, y nunca se notó porque ningún guión lo traía escrito — lo agrega
    # `armar_bloques.py` al generar. En R41 se escribió en los 98 bloques y sumó **5 fonemas a
    # cada uno**, inflando la dispersión, el techo de los 8 s y el largo de cada pieza.
    # Se saca en bucle por si quedó duplicado («… Corte. Corte.»).
    prev = None
    while prev != txt:
        prev, txt = txt, ANCLA.sub("", txt)
    t = _digitos_a_palabras(txt).lower().replace("ñ", "\x01")
    t = "".join(c for c in unicodedata.normalize("NFD", t)
                if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-z\x01]", "", t)
    n, i = 0, 0
    while i < len(t):
        c, nx = t[i], (t[i + 1] if i + 1 < len(t) else "")
        n2 = t[i + 2] if i + 2 < len(t) else ""
        if c == "c" and nx == "h":                  n += 1; i += 2   # ch
        elif c == "l" and nx == "l":                n += 1; i += 2   # ll (yeísmo)
        elif c == "r" and nx == "r":                n += 1; i += 2   # rr
        elif c == "q" and nx == "u" and n2 in "ei": n += 1; i += 2   # que / qui
        elif c == "g" and nx == "u" and n2 in "ei": n += 1; i += 2   # gue / gui
        elif c == "h":                                       i += 1  # muda
        elif c == "x":                              n += 2; i += 1   # /ks/
        else:                                       n += 1; i += 1   # incluye seseo (1 a 1)
    return n


def bloques_md(md_path):
    """[(creativo, etiqueta, texto)] desde la PARTE 1 de un .md de renovación."""
    md = Path(md_path).read_text(encoding="utf-8")
    ini = md.index("# PARTE 1")
    # ⚠ 2026-08-17: cortar en el PRIMER título de nivel 1 posterior, no sólo en «# PARTE 2».
    # Al agregar una sección `# ESTADO DE EDICIÓN` entre medio, sus notas quedaron dentro del
    # rango de la PARTE 1 y una línea que abría con `[EL GOTERO]` se leyó como un bloque del
    # último creativo — el gate de ESTRUCTURA marcó al c10 en rojo por un texto que es prosa.
    m_fin = re.search(r"^#\s+\S", md[ini + 10:], re.M)
    fin = ini + 10 + m_fin.start() if m_fin else len(md)
    out = []
    for sec in re.split(r"^## ", md[ini:fin], flags=re.M)[1:]:
        m = re.match(r"(\d+)", sec.splitlines()[0])
        if not m:
            continue
        n = int(m.group(1))
        for lab, txt in re.findall(r"^`\[([^\]]+)\]`\s*(.+)$", sec, re.M):
            txt = re.sub(r"^\(solo\)\s*", "", txt)
            txt = txt.replace("VO:", " ").replace("*", "").replace("—", " ")
            out.append((n, lab, txt.strip()))
    return out


def bases_md(md_path):
    """{creativo: BASE} leído de la línea `**Base × dinámica:**` de cada sección."""
    md = Path(md_path).read_text(encoding="utf-8")
    ini = md.index("# PARTE 1")
    fin = md.index("# PARTE 2") if "# PARTE 2" in md else len(md)
    out = {}
    for sec in re.split(r"^## ", md[ini:fin], flags=re.M)[1:]:
        m = re.match(r"(\d+)", sec.splitlines()[0])
        b = re.search(r"\*\*Base × dinámica:\*\*\s*([A-ZÁÉÍÓÚÑ0-9 \-]+)", sec)
        if m and b:
            out[int(m.group(1))] = b.group(1).strip()
    return out


def _hablante(lab):
    """Vox-pop: el hablante va al final del label (`RONDA 2 · B`). None si no aplica."""
    m = re.search(r"[·\-]\s*([A-Z])\s*$", lab)
    return m.group(1) if m else None


def _solo_de(lab, txt):
    """Para la DISPERSIÓN: solo lo que dice el hablante que nombra el label.

    Un bloque puede traer dos voces (`VO: pregunta / A: respuesta`). Contarlo entero le atribuye
    al avatar los fonemas del que pregunta, y en un vox-pop eso desfigura todo: en `[EL GIRO · A]`
    el vecino dice 12 fonemas y la entrevistadora ~90, pero el gate leía 104 y lo comparaba contra
    las respuestas cortas del mismo hombre. La dispersión mide la velocidad de UN locutor: hay que
    contar solo lo suyo."""
    q = _hablante(lab)
    if not q or " / " not in txt:
        return txt
    partes = [x.strip() for x in txt.split(" / ")]
    mias = [re.sub(r"^[A-ZÁÉÍÓÚÑ]{1,3}:\s*", "", x) for x in partes
            if re.match(rf"^{q}\s*:", x)]
    return " ".join(mias) if mias else txt


# Techo físico de un clip de Veo 3.1 y velocidad de habla, los dos MEDIDOS (2026-08-12):
#   · 247 clips a-roll de R38/R39/R40 → ninguno supera 8,0 s (el máximo es exactamente 8,0)
#   · los winners hablan a 14,6 fonemas/s (v11: 924 fonemas en 63,7 s)
# 8,0 s × 14,6 = 117 fonemas. Se deja el corte en 115 para tener aire.
TECHO = 115
FON_POR_SEG = 14.6

# ─────────────────────────────────────────────────────────────────────────────────────────────
# LOS DOS CRITERIOS DE CUERPO (Leandro, 2026-08-17)
#
#   · ESTÁNDAR    105-112 — el default de siempre.
#   · ALTERNATIVO 102-107 — **sólo cuando Leandro lo pide**. Ventana más angosta y más abajo:
#     deja aire contra el techo físico de los 8 s y empareja el ritmo entre piezas.
#
# Se DECLARA en el .md de la tanda con una línea `CRITERIO ALTERNATIVO` — así `qa_reno` lo
# respeta sin depender de que alguien se acuerde del flag. `--alt` fuerza lo mismo a mano.
# ⛔ 2026-09-27 (Leandro, desde R66-c4 y a futuro): *«lo que entendés como 8,2 segundos debe ser el
# PISO de sílabas»* — a 13,3 fon/s (el modelo del PDF, armar_bloques.FON_POR_SEG_10S) 8,2 s son
# ≈109 fonemas. El piso pasa de 105 a 109 y el rango conserva su ancho (7): **109-116**. Es la
# FUENTE ÚNICA: `rellenos.py` (relleno hasta el piso), `armar_bloques` (qué bloque exige relleno) y
# `partir_10s.py --clip 8` la importan. El techo por oración suelta (125) y el de 10 s no cambian.
# ⛔ Y el mismo día, después de verlo: *«que el mínimo sea 112 fonemas»* → **112-119** (mismo ancho).
ESTANDAR = (112, 119)
ALTERNATIVO = (102, 107)
# ⚠ El techo del HOOK es FÍSICO, no del criterio: el criterio alternativo aprieta el CUERPO para
# emparejar el ritmo entre bloques de una misma pieza, y el hook es un clip suelto que no compite
# con nadie. Medirlo contra 107 marcaba en rojo tres hooks perfectamente generables.
TECHO_CLIP = ESTANDAR[1]      # 112 hasta el 27-09; sube con el rango (un hook de 114 es generable)
CRITERIO_ALT = re.compile(r"^\s*>?\s*\**CRITERIO ALTERNATIVO\**\s*[:.]?", re.M | re.I)

# ⛔ CLIP DE 10 s — GENERACIÓN «SILENCIO» (Leandro, 2026-09-23: *«verificá que la división de
# guión por bloques considere los 10 segundos, por lo tanto el rango de sílabas se extiende»*).
# Con el motor nuevo el clip dura 10 s y el bloque se escribe sin relleno ni «Corte.»; cierra con
# `At "…" se calla N segundos`, donde N sale del largo del bloque (armar_bloques::_silencio_seg).
# El rango de cuerpo pasa a 120-132 y el techo físico a 137 (a ~13,3 fon/s deja ~1 s de aire).
# ⚠ La pieza se reconoce por el SPEC (`"generacion": "silencio"` en `_bloques-*.json` de la
#   carpeta de la tanda), no por el .md: una tanda puede mezclar piezas ya filmadas a 8 s (R64
#   c1-c3) con piezas a 10 s, y cada una se mide contra SU clip.
# ⚠ La DISPERSIÓN no corta en estas piezas: el «se calla N» ya iguala la cadencia — un bloque
#   corto recibe más segundos de silencio y el motor no lo arrastra. Se informa, no corta.
# ⚠ Se probó bajarlo a 110-122 / techo 128 y Leandro lo revirtió el mismo día (*«estaba bien
# antes»*): 120-132 con techo 137 es el rango. No volver a bajarlo sin que lo pida.
BLOQUE_10S = (120, 132)
TECHO_10S = 137
TECHO_8S_ORACION = 125   # clip de 8 s: una oración entera hasta acá no se parte (partir_10s.PARTIR_DESDE)


def rango_clip(clip_s):
    """(piso, techo de empaquetado, techo de oración suelta) de un clip CON RELLENO de `clip_s` segundos.
    8 s = (112, 119, 125), la fuente; otro largo escala a la misma cadencia (Leandro 07-10, R74-c1: «bloques de
    11 segundos… dividir el guión en puntos… puedes poner relleno» → 11 s = 154-164, oración suelta hasta 172).
    El clip de 10 s SIN relleno («se calla N», R64/R65: spec SIN `clip_s`) es otro régimen: BLOQUE_10S / TECHO_10S.
    `"clip_s": 10` DECLARADO (Leandro 10-10, R74/R75 «bloques de 10 s») es ESTE régimen: 140-149, suelta 156."""
    s = int(clip_s)
    if s == 8:
        return (ESTANDAR[0], ESTANDAR[1], TECHO_8S_ORACION)
    k = s / 8
    return (round(ESTANDAR[0] * k), round(ESTANDAR[1] * k), round(TECHO_8S_ORACION * k))


def clips_con_relleno(md_path):
    """{n: clip_s} de los creativos `"generacion": "silencio"` con `clip_s` ≠ 10 (8, 11…: relleno hasta el piso)."""
    import json
    out = {}
    for sp in Path(md_path).parent.glob("_bloques*.json"):
        try:
            cs = json.loads(sp.read_text(encoding="utf-8")).get("creativos", {})
        except Exception:
            continue
        it = cs.items() if isinstance(cs, dict) else enumerate(cs, 1)
        for k, c in it:
            # 10-10: un `clip_s` DECLARADO (también 10) = relleno hasta el piso; sin `clip_s` = el 10 s viejo
            if isinstance(c, dict) and c.get("generacion") == "silencio" and "clip_s" in c:
                try:
                    out[int(k)] = int(c["clip_s"])
                except ValueError:
                    pass
    return out


def piezas_8s(md_path):
    """{n} de los creativos `"generacion": "silencio"` + `"clip_s": 8` (Leandro 2026-09-26).
    ⚠ La DISPERSIÓN no corta en estas piezas: medido (armar_bloques, 19-08) el clip de 8 s NO es
    fijo — 86 fonemas dieron 6,20 s y 134 dieron 7,33 —, así que entre ~80 y 112 la cadencia queda
    ~14 fon/s; lo que arrastra es lo de menos de ~80, y eso lleva `relleno` (lo exige armar_bloques).
    Mismo razonamiento que el «no corta» del clip de 10 s."""
    import json
    out = set()
    for sp in Path(md_path).parent.glob("_bloques*.json"):
        try:
            cs = json.loads(sp.read_text(encoding="utf-8")).get("creativos", {})
        except Exception:
            continue
        it = cs.items() if isinstance(cs, dict) else enumerate(cs, 1)
        for k, c in it:
            # 07-10: también 11 s (y todo clip con relleno): misma lógica, su rango sale de `rango_clip`
            # 10-10: `"clip_s": 10` declarado también (R74/R75); sólo el spec SIN `clip_s` es el 10 s viejo
            if isinstance(c, dict) and c.get("generacion") == "silencio" and "clip_s" in c:
                try:
                    out.add(int(k))
                except ValueError:
                    pass
    return out


def piezas_10s(md_path):
    """{n} de los creativos declarados `"generacion": "silencio"` en el spec de la tanda."""
    import json
    out = set()
    for sp in Path(md_path).parent.glob("_bloques*.json"):
        try:
            cs = json.loads(sp.read_text(encoding="utf-8")).get("creativos", {})
        except Exception:
            continue
        it = cs.items() if isinstance(cs, dict) else enumerate(cs, 1)
        for k, c in it:
            # `"clip_s": 8` (Leandro 26-09): cierre silencio pero clip de 8 s → se mide contra 105-112
            if isinstance(c, dict) and c.get("generacion") == "silencio" and "clip_s" not in c:   # 10-10: sólo R64/R65
                try:
                    out.add(int(k))
                except ValueError:
                    pass
    return out


def criterio_de(md_path):
    """(lo, hi, nombre) — lee la declaración del .md; por defecto, el estándar."""
    try:
        txt = Path(md_path).read_text(encoding="utf-8")
    except Exception:
        return (*ESTANDAR, "estándar")
    if CRITERIO_ALT.search(txt):
        return (*ALTERNATIVO, "ALTERNATIVO (declarado en el .md)")
    return (*ESTANDAR, "estándar")


def analiza(md_path, lo=105, hi=112, lo_cta=44, hi_cta=70, disp_max=20, rangos_vox=None):
    """-> (dispersion, rango, n_bloques).

    dispersion: [(creativo, hablante|None, pct, [(lab, f), ...])] — solo las que se pasan.
    rango:      [(creativo, lab, f, a, b, txt)] — informativo.
    `rangos_vox`: {creativo: (min, max)} para los que corren con rango propio (vox-pop).
    """
    rows = bloques_md(md_path)
    rangos_vox = rangos_vox or {}
    # VO sobre b-roll: el bloque NO es un clip generado, es un tramo de una lectura
    # continua de ElevenLabs. El motor no puede acelerar al locutor porque no hay motor:
    # la velocidad ya es una sola y el bloque solo marca dónde cortar el b-roll.
    # El gate de dispersión no tiene sujeto ahí; se informa, no corta.
    # VOX-POP: cada bloque es SU PROPIO clip (una respuesta = un clip), así que no hay un locutor
    # al que el motor acelere para meter más texto en 8 s — que una persona conteste largo a una
    # pregunta y corto a otra es como habla la gente, no un defecto. El gate informa, no corta.
    # (Distinto del talking-head, donde varios bloques del MISMO clip sí se escuchan a dos velocidades.)
    try:
        vo_puro = {n for n, b in bases_md(md_path).items()
                   if b.startswith("FACELESS") or b.startswith("VOX-POP")}
    except Exception:
        vo_puro = set()

    # CIERRES: bloques cortos por diseño (la oferta, el CTA suelto). Van con el rango corto y
    # quedan FUERA de la dispersión — cada uno es su propio clip y no hay locutor al que acelerar.
    CIERRES = ("OFERTA", "CTA")
    # ⚠ Por SUBCADENA, no por igualdad (fix 2026-08-13): las etiquetas reales son
    # «CIERRE · OFERTA» y el `lab in CIERRES` exacto no disparaba NUNCA — la exclusión
    # existía escrita y el gate igual medía el CTA contra el cuerpo. Se descubrió al
    # acortar los CTA de autoridad (regla del 13-08): dispersiones de 95 % con el CTA
    # de 54 fonemas EN su propio rango (44-70).
    es_cierre = lambda lab: any(c in lab for c in CIERRES)

    # ⭐ EL HOOK TAMBIÉN PUEDE IR CORTO (Leandro, 2026-08-17): *«hooks y CTA's tienen permitido
    # 44-70»*. Baja el MÍNIMO, no el techo — un hook de 50 fonemas es legítimo y no debe salir en
    # amarillo por «quedarse corto». El techo del hook sigue siendo el físico (se genera igual que
    # cualquier clip); el del cierre queda exento como siempre.
    # ⚠ Y si con esos fonemas el clip igual sale de 8 s, **NO se reescribe: se acelera en edición**
    # hasta **1,09× como máximo** (`setpts=PTS/1.09` + `atempo=1.09`, que conserva el tono), y se
    # re-transcribe [[cadencia-hook-y-cta-mas-rapidos]].
    # ⛔ Y EL HOOK NO SIEMPRE SE LLAMA «HOOK» (2026-08-20). Las tandas que nombran los bloques
    # por CONTENIDO —`[DE NOCHE ES LO ÚNICO]`, `[NO ES CASUALIDAD]`— dejaban al gate sin poder
    # encontrarlo, así que el hook volvía a entrar en la dispersión del cuerpo y marcaba **las
    # diez piezas** de la tanda FRÍO en rojo. Por el arco, **el primer bloque de un creativo ES
    # el hook**: se identifica también por posición, que es lo único que no depende de cómo se
    # haya decidido nombrar las etiquetas ese día.
    _primero = set()
    _visto = set()
    for _i, (_n, _lab, _t) in enumerate(rows):
        if _n not in _visto:
            _visto.add(_n); _primero.add(_i)
    _idx = {id(r): i for i, r in enumerate(rows)}
    es_hook = lambda lab, i=None: "HOOK" in lab.upper() or (i is not None and i in _primero)

    p10 = piezas_10s(md_path)
    p8_ = piezas_8s(md_path)
    _clip = clips_con_relleno(md_path)
    rango, no_entra = [], []
    for _i, (n, lab, txt) in enumerate(rows):
        f = fonemas(re.sub(r"\b(A|VO):", " ", txt))      # las marcas de turno del dualcast no se dicen
        if n in p8_:
            # clip de 8 s (26-09): cada bloque termina en PUNTO con todas las oraciones que entren
            # (techo de empaquetado 115); una oración ENTERA de hasta TECHO_8S_ORACION no se parte
            # (~16 fon/s, rápido pero entra). Sólo lo que pasa ese techo no entra en el clip.
            # 07-10: el techo es el de SU clip (11 s → 172), `rango_clip`.
            _techo = rango_clip(_clip.get(n, 8))[2]
            if f > _techo and n not in vo_puro:
                no_entra.append((n, lab, f, f / 14.6, _techo))
            continue
        if n in p10:
            # clip de 10 s: el cierre y el hook tampoco pueden pasar el techo físico
            if es_cierre(lab) or es_hook(lab, _i):
                a, b = lo_cta, TECHO_10S
            else:
                a, b = BLOQUE_10S[0], TECHO_10S
            if f > b and n not in vo_puro:
                no_entra.append((n, lab, f, f / 13.3, b))
            elif f < a:
                rango.append((n, lab, f, a, BLOQUE_10S[1], txt))
            continue
        if es_cierre(lab):
            a, b = lo_cta, hi_cta
        elif es_hook(lab, _i):
            a, b = lo_cta, TECHO_CLIP   # mínimo del CTA, techo FÍSICO del clip (no el del criterio)
        elif n in rangos_vox:
            a, b = rangos_vox[n]
        else:
            a, b = lo, hi
        # ⛔ EL RANGO NO ES SIMÉTRICO (2026-08-12). Pasarse y quedarse corto no son el mismo error:
        #
        #   · **PASARSE CORTA.** Un clip de Veo 3.1 da **8,0 s como máximo** —medido sobre 247
        #     clips a-roll de R38/R39/R40, ninguno lo supera y el máximo es exactamente 8,0— y a
        #     14,6 fonemas/s (la velocidad de los winners) eso son ~117 fonemas. Un bloque más
        #     largo no queda «un poco apurado»: el motor **acelera al locutor** hasta que entre, y
        #     ahí las dos voces del dualcast suenan como una sola persona corriendo. No es estilo,
        #     es que el clip no se puede generar.
        #   · **QUEDARSE CORTO INFORMA.** Eso ya estaba decidido el 2026-08-05: un bloque corto y
        #     bueno vale más que uno estirado hasta el número, y castigarlo en duro es lo que
        #     empujaba a rellenar con muletillas ([[guion-bloques-drift]]).
        #
        # Por eso el techo de 8 s no es un chequeo aparte: **es el máximo del rango**. Tener dos
        # umbrales a tres fonemas de distancia sólo servía para confundir cuál mandaba.
        if f > b and not es_cierre(lab) and n not in vo_puro:
            no_entra.append((n, lab, f, f / FON_POR_SEG, b))
        elif f < a:
            rango.append((n, lab, f, a, b, txt))

    # --- dispersión: solo bloques de CUERPO
    # ⚠ 2026-08-19: el HOOK también sale, por la misma razón que el cierre. Los dos tienen rango
    # PROPIO desde el 17-08 (44 al techo físico), y desde el 15-08 hay una regla que dice que
    # **el hook y el CTA pueden ir más rápidos que el cuerpo** — o sea, esa diferencia de cadencia
    # es deseada [[cadencia-hook-y-cta-mas-rapidos]]. Medirla como dispersión castigaba justo lo
    # que la otra regla pide: con hooks de 84-99 contra cuerpos de 105-112 el gate marcaba
    # **8, 9 y 10 piezas por tanda** en R42-R46; excluyendo el hook quedan 0-2, y esas sí son
    # dispersión real del cuerpo. R37/R38/R39 dan 0 en las dos variantes: el problema nace cuando
    # el hook dejó de compartir rango con el cuerpo y **el gate no se actualizó con la regla**
    # (misma familia que [[parser-de-gate-muere-cuando-cambia-el-metodo]], con un umbral en vez
    # de un parser).
    porcre = {}
    p8 = piezas_8s(md_path)
    for _i, (n, lab, txt) in enumerate(rows):
        if es_cierre(lab) or es_hook(lab, _i) or n in p10 or n in p8:
            continue
        porcre.setdefault(n, []).append((lab, fonemas(_solo_de(lab, txt))))

    dispersion = []
    for n, items in sorted(porcre.items()):
        # vox-pop: agrupar por hablante — tres personas a distinta velocidad es correcto
        grupos = {}
        for lab, f in items:
            grupos.setdefault(_hablante(lab), []).append((lab, f))
        if len(grupos) > 1 and None in grupos:      # mezcla rara -> tratar la pieza entera junta
            grupos = {None: items}
        for h, g in sorted(grupos.items(), key=lambda kv: (kv[0] or "")):
            if len(g) < 2:
                continue
            fs = [f for _, f in g]
            pct = (max(fs) - min(fs)) / min(fs) * 100
            if pct > disp_max:
                dispersion.append((n, h, pct, sorted(g, key=lambda x: x[1]), n in vo_puro))
    return dispersion, rango, len(rows), no_entra


YA_GENERADO = re.compile(r"^\s*>?\s*\**YA GENERADO\**:\s*(.+)$", re.M)


def _ya_generados(md_path):
    """{n: motivo} de las piezas cuyo texto YA ESTÁ FILMADO.

    ⭐ 2026-08-14. Después de adoptar las ediciones manuales que Leandro hace al generar
    ([[clips-distintos-vs-bloques]]), el .md refleja **lo que se dijo en cámara**. A partir de ahí
    el gate de ritmo deja de ser una guía de escritura y pasa a medir el pasado: la única forma de
    apagarlo sería reescribir un bloque que ya está filmado, o sea **desincronizar el .md de los
    clips**, que es exactamente lo que no hay que hacer.

    Sin esta declaración toda tanda entregada queda con `qa_reno` en rojo para siempre — y un rojo
    permanente que todos saben que hay que ignorar entrena a ignorar los rojos
    [[bases-dos-y-excepcion-declarada]]. Declarada, la pieza pasa y el motivo **se imprime en cada
    corrida**: el defecto sigue a la vista, pero no bloquea la entrega.

    Se corrige **regenerando el clip**, nunca reescribiendo el bloque.
    """
    out = {}
    if not md_path:
        return out
    t = Path(md_path).read_text(encoding="utf-8")
    for sec in re.split(r"^## ", t, flags=re.M)[1:]:
        m = re.match(r"(\d+)\s*[·.]", sec)
        d = YA_GENERADO.search(sec)
        if m and d:
            out[int(m.group(1))] = d.group(1).strip()
    return out


def qa(md_path, lo, hi, lo_cta, hi_cta, disp_max=20, rango_duro=False):
    dispersion, rango, total, no_entra = analiza(md_path, lo, hi, lo_cta, hi_cta, disp_max)
    filmadas = _ya_generados(md_path)
    if filmadas:
        for n, motivo in sorted(filmadas.items()):
            print(f"  (!) c{n} **YA GENERADO** — el gate mide texto que ya está en cámara; "
                  f"se corrige regenerando, no reescribiendo. {motivo[:90]}")
    no_entra = [x for x in no_entra if x[0] not in filmadas]
    dispersion = [x for x in dispersion if x[0] not in filmadas]
    duros = [d for d in dispersion if not d[4]]
    print(f"{Path(md_path).name}: {total} bloques · "
          f"dispersión >{disp_max}%: {len(duros)} · NO ENTRAN en 8 s: {len(no_entra)}"
          f" · cortos (informativo): {len(rango)}")
    for n, lab, f, seg, tope in no_entra:
        print(f"  !! c{n:<3}[{lab}] {f} fonemas (máx {tope}) ≈ {seg:.1f} s — NO ENTRA en un "
              f"clip de 8 s. Se PARTE el bloque, no se acorta.")
    for n, h, pct, g, vo in dispersion:
        quien = f" · hablante {h}" if h else ""
        if vo:
            print(f"  (i) c{n}{quien}: {pct:.0f}% de dispersión — informativo: "
                  f"cada bloque es su propio clip, no hay un locutor al que acelerar")
            continue
        print(f"  !! c{n}{quien}: {pct:.0f}% de dispersión "
              f"({g[0][1]}-{g[-1][1]} fonemas) — se escucha como dos velocidades distintas")
        for lab, f in g:
            print(f"       {f:>4}  [{lab}]")
    for n, lab, f, a, b, txt in rango:
        print(f"  ~  c{n:<3}{lab:<10}{f:>4}  (guía {a}-{b})  {txt[:80]}")
    return (len(rango) if rango_duro else 0) + len(duros) + len(no_entra)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("texto", nargs="*")
    ap.add_argument("--md")
    ap.add_argument("--min", type=int, default=None)
    ap.add_argument("--max", type=int, default=None)
    ap.add_argument("--alt", action="store_true",
                    help="criterio ALTERNATIVO de cuerpo (102-107) en vez del estándar (105-112)")
    ap.add_argument("--min-cta", type=int, default=44)
    ap.add_argument("--max-cta", type=int, default=70)
    ap.add_argument("--disp", type=int, default=20,
                    help="%% máximo de dispersión de fonemas dentro de un mismo creativo")
    ap.add_argument("--rango-duro", action="store_true",
                    help="comportamiento viejo: el rango absoluto corta (sale 1)")
    a = ap.parse_args()
    if a.md:
        # el criterio sale del .md salvo que se fuerce a mano: así `qa_reno` lo respeta sin que
        # nadie tenga que acordarse del flag, que es como se pierden las decisiones declaradas.
        lo, hi, nombre = (ALTERNATIVO + ("ALTERNATIVO (--alt)",)) if a.alt else criterio_de(a.md)
        if a.min is not None:
            lo, nombre = a.min, "manual"
        if a.max is not None:
            hi, nombre = a.max, "manual"
        print(f"criterio de CUERPO: {lo}-{hi} · {nombre}")
        sys.exit(1 if qa(a.md, lo, hi, a.min_cta, a.max_cta,
                         a.disp, a.rango_duro) else 0)
    if a.texto:
        for s in a.texto:
            print(fonemas(s), "|", s)
    else:
        for line in sys.stdin.read().splitlines():
            if line.strip():
                print(fonemas(line), "|", line[:80])
