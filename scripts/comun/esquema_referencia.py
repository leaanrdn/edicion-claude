#!/usr/bin/env python
"""esquema_referencia.py — UNA definicion de cada campo del analisis de una referencia (02-10).

Lo importan la verdad (`analisis/verdad-referencias/`), el comparador (`scripts/verificar/sistema_vs_auditoria.py`),
la migracion (`scripts/verificar/migrar_verdad.py`) y, a futuro, las preguntas a los modelos (Gemma/Qwen/Gemini).
Reglas de Leandro: `reglas/PROMPTS-E-IMAGENES.md` § Análisis de la referencia («CÓMO SE NOMBRA»).

  from comun.esquema_referencia import validar, normalizar
  errores = validar(doc)              # lista de str; [] = el JSON respeta el esquema
  doc2, avisos = normalizar(doc)      # vocabularios VIEJOS -> nuevo (copia; no toca el original)

Campos (planos[]):
  tipo_imagen  habla_a_camara · persona · manos (SOLO manos, sin cara) · pov (vista del que filma, no solo manos) · producto · render_3d (+ `estilo`: ultrarrealista|medico|pixar) ·
               ilustracion_2d · placa.   SIN «otro».
  medio        foto · video · animada (fondo quieto; se mueven textos + producto)
  orientacion  frente · perfil · no_mira_a_camara   (nunca «diagonal»)
  apertura / salida   seco · desenfoque · zoom · fundido · deslizamiento  (str, o dict con `tipo`); propiedad del
               PLANO (o del elemento que entra), no una transicion.
  texto_insert lista de {texto,t0,t1}: texto que entra y sale con su insert (±0,3 s); NO es overlay.
  desc         objeto principal + accion («close-up manos de persona volcando pastillas»).
CRITERIO (Leandro 02-10, tras ver los videos): si el efecto modifica los DOS planos es una TRANSICION (jj3 22,0 y 118,7 =
disolvencia entre clips); si solo modifica el que ENTRA (o el que SALE) es la apertura (o la salida) de ESE plano, no una
transicion (jj2 0,67-0,97 = desenfoque del 2º b-roll; el 1º no cambia).
Raiz: transiciones[] = SOLO lo que pasa ENTRE dos planos (luz · barra_luz · disolvencia); overlays[] = cartel/forma
puesto en edicion sobre el video (no el texto de un insert).
"""

TIPO_IMAGEN = ["habla_a_camara", "persona", "manos", "pov", "producto", "render_3d", "ilustracion_2d", "placa"]
ESTILO_3D = ["ultrarrealista", "medico", "pixar"]
MEDIO = ["foto", "video", "animada"]
ORIENTACION = ["frente", "perfil", "no_mira_a_camara"]
APERTURA = ["seco", "desenfoque", "zoom", "fundido", "deslizamiento"]
TRANSICION = ["luz", "barra_luz", "disolvencia"]
OVERLAY_TIPO = ["cartel", "rotulo", "globo", "flecha", "circulo", "boton", "sello", "forma", "pastilla", "marco"]
QUIEN = ["aroll", "broll", "placa"]
COMPOSICION = ["full", "split_h", "split_v", "insert", "pip", "apilado"]
TOMA = ["selfie", "selfie_espejo", "sobre_el_hombro"]  # campo opcional: como esta tomada la persona (info, no se puntua)
# sobre_el_hombro (Leandro 02-10, R69-f2 39,3 s): «es toma desde el hombro» — la cámara detrás/al costado del hombro de la
# persona; NO es selfie en espejo aunque se vea la persona y el espejo. Prompt: «over the shoulder shot».
PREFIJO_MANOS = "close-up manos de persona"

# Clase VISUAL con la que se compara `tipo_imagen`: un modelo no ve si la persona habla.
CLASE_VISUAL = {"habla_a_camara": "persona", "persona": "persona", "manos": "manos", "pov": "pov", "producto": "producto",
                "render_3d": "render_3d", "ilustracion_2d": "ilustracion_2d", "placa": "placa"}

# --- MAPEOS desde los vocabularios viejos (verdad v1, Gemma banco_c_*, Qwen banco_c2/c3, piloto Gemini) ---------
MAPEO_TIPO_IMAGEN = {
    "persona_muda": "persona", "persona": "persona", "habla_a_camara": "habla_a_camara",
    "selfie": "persona", "selfie_espejo": "persona",       # (la toma queda en `toma`)
    "pov": "pov",                                          # POV que no es de SOLO manos queda pov (Leandro 02-10)
    "3d": "render_3d", "render3d": "render_3d", "render_3d": "render_3d", "medica": "render_3d", "otro": "render_3d",
    "2d": "ilustracion_2d", "ilustracion_2d": "ilustracion_2d", "ilustracion": "ilustracion_2d",
    "endcard": "placa", "placa": "placa", "producto": "producto", "manos": "manos",
}
MAPEO_TOMA = {"selfie": "selfie", "selfie_espejo": "selfie_espejo", "sobre_el_hombro": "sobre_el_hombro",
              "over_the_shoulder": "sobre_el_hombro", "ots": "sobre_el_hombro"}
MAPEO_MEDIO = {"foto": "foto", "imagen": "foto", "video": "video", "animada": "animada", "animado": "animada"}
MAPEO_ORIENTACION = {"frente": "frente", "perfil": "perfil", "no_mira_a_camara": "no_mira_a_camara",
                     "diagonal": "no_mira_a_camara", "no mira a camara": "no_mira_a_camara", "no_aplica": None}
MAPEO_APERTURA = {"seco": "seco", "corte_seco": "seco", "ninguna": "seco", "desenfoque": "desenfoque",
                  "unblur": "desenfoque", "blur": "desenfoque", "apertura": "desenfoque", "zoom": "zoom",
                  "escala": "zoom", "fundido": "fundido", "fade": "fundido", "deslizamiento": "deslizamiento",
                  "slide": "deslizamiento", "barrido": "deslizamiento"}
# transiciones viejas que en realidad son una apertura del plano que entra
TRANS_QUE_ES_APERTURA = {"apertura", "zoom", "escala", "desenfoque", "unblur", "deslizamiento", "fundido"}
MAPEO_TRANSICION = {"luz": "luz", "barra_luz": "barra_luz", "disolvencia": "disolvencia", "disolucion": "disolvencia"}
MAPEO_OVERLAY = {"texto": "cartel", "overlay": "forma", "insert": "forma"}


def _tipo_de(v):
    return v.get("tipo") if isinstance(v, dict) else v


def clase_visual(tipo_imagen):
    """Clase con la que se compara el tipo (acepta vocabulario viejo)."""
    t = MAPEO_TIPO_IMAGEN.get(tipo_imagen, tipo_imagen)
    return CLASE_VISUAL.get(t)


def apertura_tipo(v):
    """str normalizado de una apertura/salida (str o dict) o None si no es de la lista (ni vacio)."""
    t = _tipo_de(v)
    if t is None:
        return None
    return MAPEO_APERTURA.get(str(t).lower().strip())


def normalizar(doc):
    """Copia de `doc` con los vocabularios viejos pasados al nuevo. -> (doc2, avisos[str]).
    No decide nada que requiera mirar: los valores sin mapeo se dejan tal cual (los marca `validar`)."""
    import copy
    d = copy.deepcopy(doc)
    av = []
    for p in d.get("planos") or []:
        ti = p.get("tipo_imagen")
        if ti is not None and ti in MAPEO_TIPO_IMAGEN:
            nuevo = MAPEO_TIPO_IMAGEN[ti]
            if ti in MAPEO_TOMA and not p.get("toma"):
                p["toma"] = MAPEO_TOMA[ti]
            if ti == "otro":
                av.append(f"plano {p.get('t0')}: otro -> render_3d")
            p["tipo_imagen"] = nuevo
        m = p.get("medio")
        if m is not None and m in MAPEO_MEDIO:
            p["medio"] = MAPEO_MEDIO[m]
        o = p.get("orientacion")
        if o is not None and o in MAPEO_ORIENTACION:
            p["orientacion"] = MAPEO_ORIENTACION[o]
            if p["orientacion"] is None:
                del p["orientacion"]
        for campo in ("apertura", "salida"):
            v = p.get(campo)
            if v is not None:
                t = apertura_tipo(v)
                if t is not None:
                    if isinstance(v, dict):
                        v["tipo"] = t
                    else:
                        p[campo] = t
    # transiciones que son aperturas -> plano.apertura (el plano que arranca cerca de `t`)
    trans = []
    planos = d.get("planos") or []
    for x in d.get("transiciones") or []:
        t = str(x.get("tipo", "")).lower()
        if t in TRANS_QUE_ES_APERTURA:
            alvo = min(planos, key=lambda p: abs(p["t0"] - x["t"]), default=None)
            if alvo is not None and abs(alvo["t0"] - x["t"]) <= 0.4:
                if apertura_tipo(alvo.get("apertura")) in (None, "seco"):
                    alvo["apertura"] = {"tipo": MAPEO_APERTURA[t], "t": x["t"]}
                av.append(f"transicion {x['t']} {t} -> apertura del plano {alvo['t0']}")
                continue
            av.append(f"transicion {x['t']} {t} sin plano que entre cerca: queda como apertura suelta")
            d.setdefault("aperturas_sueltas", []).append({"t": x["t"], "tipo": MAPEO_APERTURA[t]})
            continue
        y = dict(x)
        y["tipo"] = MAPEO_TRANSICION.get(t, x.get("tipo"))
        trans.append(y)
    if d.get("transiciones") is not None:
        d["transiciones"] = trans
    for o in d.get("overlays") or []:
        if o.get("tipo") in MAPEO_OVERLAY:
            o["tipo"] = MAPEO_OVERLAY[o["tipo"]]
    return d, av


def validar(doc, verdad=False):
    """Errores de FORMATO (valores fuera de lista). No juzga si el valor es correcto, solo si existe.
    `verdad=True` (la verdad de prueba) exige ademas el prefijo del desc de `manos`."""
    e = []

    def en(lista, v, donde, nulo=True):
        if v is None:
            if not nulo:
                e.append(f"{donde}: falta")
        elif v not in lista:
            e.append(f"{donde}: «{v}» fuera de lista {lista}")

    for i, p in enumerate(doc.get("planos") or []):
        w = f"plano[{i}] {p.get('t0')}-{p.get('t1')}"
        if not (isinstance(p.get("t0"), (int, float)) and isinstance(p.get("t1"), (int, float)) and p["t0"] < p["t1"]):
            e.append(f"{w}: t0/t1 invalidos")
        en(QUIEN, p.get("quien"), w + " quien")
        en(COMPOSICION, p.get("composicion"), w + " composicion")
        en(TIPO_IMAGEN, p.get("tipo_imagen"), w + " tipo_imagen")
        en(MEDIO, p.get("medio"), w + " medio")
        en(ORIENTACION, p.get("orientacion"), w + " orientacion")
        en(TOMA, p.get("toma"), w + " toma")
        if p.get("estilo") is not None:
            if p.get("tipo_imagen") != "render_3d":
                e.append(f"{w}: `estilo` solo con render_3d")
            en(ESTILO_3D, p["estilo"], w + " estilo")
        for campo in ("apertura", "salida"):
            v = p.get(campo)
            if v is not None:
                t = _tipo_de(v)
                if t is not None and t not in APERTURA:
                    e.append(f"{w} {campo}: «{t}» fuera de lista {APERTURA}")
        if verdad and p.get("tipo_imagen") == "manos" and not str(p.get("desc") or "").startswith(PREFIJO_MANOS):
            e.append(f"{w}: manos pero desc no empieza con «{PREFIJO_MANOS}»")
        for ti in p.get("texto_insert") or []:
            if not ti.get("texto"):
                e.append(f"{w}: texto_insert sin texto")
    for x in doc.get("transiciones") or []:
        en(TRANSICION, x.get("tipo"), f"transicion {x.get('t')}", nulo=False)
    for o in doc.get("overlays") or []:
        w = f"overlay {o.get('t0')}-{o.get('t1')}"
        en(OVERLAY_TIPO, o.get("tipo"), w + " tipo", nulo=False)
    return e


def _auto():
    import json
    import sys
    for fn in [a for a in sys.argv[1:] if not a.startswith("--")]:
        with open(fn, encoding="utf8") as f:
            err = validar(json.load(f), verdad="--verdad" in sys.argv)
        print(fn, "OK" if not err else f"{len(err)} errores")
        for x in err[:20]:
            print("   -", x)


if __name__ == "__main__":
    _auto()
