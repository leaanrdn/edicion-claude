# -*- coding: utf-8 -*-
"""El doc de bloques SE GENERA desde el guión — nunca se escribe a mano.

    python armar_bloques.py guiones/R36-MIERCOLES/mentra-r36-miercoles-10.md

Lee el guión (PARTE 1) + el spec `_bloques-*.json` de la misma carpeta y emite
`mentra-rNN-<dia>-avatar-bloques.md` en el formato exacto que leen `sync_bloques.py`
y `qa_prompts_imagen.py`.

POR QUÉ EXISTE (R36, 2026-08-06): el doc escrito a mano dio «coinciden: 0 · difieren: 0»
en el sync — verde ciego, el parser no veía ni un bloque — y hubo que tirarlo y generarlo.
Generado desde el guión, el audioline coincide POR CONSTRUCCIÓN (69/69) y una corrección
de copy se propaga re-corriendo esto, sin tocar dos archivos a mano.

El spec (JSON) lleva lo que NO está en el guión:
{
  "accent": "ACCENT: ...",                       // opcional, hay default
  "notas": ["párrafo md", ...],                  // cabecera del doc
  "broll": [ {"id","titulo","para","tramo","nanobanana","veo","nota"?} ],   // tramo = palabras TEXTUALES del guión donde cae

  "creativos": {
    "1": {"titulo": "1 · Mujer 42 — el swap",    // DEBE empezar con el número (sync lo exige)
          "genero": "FEMALE", "edad": 42,
          "imagen": "Mujer del dormitorio", "prompt": "...",
          "vo": {"genero": "hombre", "edad": 45} | null,
          "nota": "blockquote md bajo el título"?,
          // el cartel de atrás, señalado sobre UNA palabra dicha (ver SENALAR abajo):
          "senalar": {"ETIQUETA": "palabra"},
  "relleno": {"ETIQUETA": "texto que se dice DESPUES del Corte. y el trim corta"},
          // pizarra / multi-imagen:
          "imagenes": [["nombre","origen","prompt"], ...],
          "mapa": {"ETIQUETA": indice_de_imagen},
          // escape para formatos que el generador no cubre (animado, faceless):
          "raw": "markdown verbatim"?,
          // VO SOBRE B-ROLL sin a-roll (12-10): SIN imagen/prompt/generacion/relleno; emite «EL VO» + b-roll
          "vo_sobre_broll": true,
          // POV del dueño con voz de Veo (12-10): la voz va en el Veo de los planos POV (audioline + accent)
          "pov_voz": {"genero": "MALE", "edad": 45, "planos": {"ETIQUETA": "id-del-plano-POV"}},
          // 12-11 QUÉ SE ADJUNTA EN FLOW (scripts/pdf/avatar_a_adjuntar.py → línea «_adjuntá: … → renombrar «…»_»):
          "avatar": "h ALBERTO(3).png",           // archivo de Downloads/AVATARS: va con la madre y el b-roll ■ de la persona
          "avatares": {"Boca ventilador": "h RAMIRO(5).png"},   // avatar POR imagen o clip mudo «01» (vox-pop bocas)
          "sin_frasco": "motivo",                 // madre sin gotero aprobada (pizarra faceless, bocas en macro)
          "solo_edicion": {"ETIQUETA": "qué se hace en edición"},  // bloque del guión que NO se genera (tarjetas)
          // b-roll (en "broll" o sus broll_files): "adjuntar": "avatar + producto" | ["madre"] | "nada" | "<archivo>"
          }
  },
  "notas_final": ["párrafo md", ...]             // cola del doc
}

Falla (exit 1) si un gesto o una entrada del mapa nombra una etiqueta que el guión no
tiene, o si guión y spec no tienen los mismos creativos — eso ES el drift que evita.
"""
# ⛔ ACCION_FUERA (Leandro, 2026-08-08): *«cuando colocás un "Action" en un bloque por guión,
# eso es lo único que no quiero»*. El bloque que se le pasa a Veo lleva SOLO el audioline, las
# expresiones y el acento — nunca una línea `Acción:` diciéndole qué hacer con las manos, el
# prop o el sonido. Lo que pasa DURANTE el clip lo resuelve el motor.
# El campo `gestos` del spec queda inerte: se avisa si aparece, pero no se emite.
#
# ✅ SENALAR — la ÚNICA excepción (Leandro, 2026-08-11): *«si hay un cartel detrás, en uno de los
# bloques que se mencione y sea digno de señalar el cartel debes colocar al final del bloque:
# "At '[palabra]' señalar cartel de atrás."»*. No contradice lo de arriba: no es una acción
# genérica que el motor ya sabe hacer, es un gesto **anclado a UNA palabra dicha** — la misma
# gramática de [[keyframe-sigue-la-palabra]]. Sin el ancla, Veo señala en cualquier momento (o
# nunca) y el gesto no cae sobre el dato. Va al FINAL del bloque, literal, y UNO por creativo.
import json, re, sys, unicodedata
from pathlib import Path

# 06-11 (SPEC H70): con `python -P` (la forma de correr Python en esta PC) la carpeta del script no entra al path
# y `import fonemas` fallaba → el agente tenía que poner PYTHONPATH=. a mano.
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.append(str(Path(__file__).resolve().parent / "scripts" / "comun"))   # 07-11: etiqueta_mentra
import etiqueta_mentra as _EM  # noqa: E402
sys.path.append(str(Path(__file__).resolve().parent / "scripts" / "pdf"))      # 12-11: qué se adjunta en Flow
import avatar_a_adjuntar as _AA  # noqa: E402
import off_screen as _OS  # noqa: E402  (12-11: lo que queda FUERA DE CUADRO, scripts/comun)
import expresiones as _EX  # noqa: E402  (12-11: la línea fija de Expresiones y sus 2 excepciones, scripts/comun)
import manos as _MA  # noqa: E402  (16-11: qué objeto en cada mano, del primer al último cuadro, scripts/comun)

sys.stdout.reconfigure(encoding="utf-8")
_YA_GENERADAS = set()
_ETIQUETA = False   # 07-11: tanda H74+ → el frasco Mentra lleva su etiqueta dictada (ver _etiqueta_spec)
ACC_DEFAULT = "ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural."
# 25-11 (Leandro, EMMA para México: «necesito hacerlo para MEXICO las voces … y regenerar los a-roll»): el país de la
# voz sale del spec — `"pais": "MX"` cambia el header `[UGC, …, MEXICAN.]`, el gentilicio de cada voz («mujer mexicana»)
# y el ACCENT por defecto. Sin `pais` (o "AR") todo sigue rioplatense, como siempre.
PAISES = {
    "AR": {"tag": "ARGENTINIAN", "f": "argentina", "m": "argentino", "acc": ACC_DEFAULT},
    "MX": {"tag": "MEXICAN", "f": "mexicana", "m": "mexicano",
           "acc": "ACCENT: Mexican Spanish (neutral, Ciudad de México), tuteo, acento mexicano natural."},
}
PAIS = PAISES["AR"]


def _gent(genero):
    """«mujer argentina» / «hombre mexicano» según el país del spec (genero = FEMALE|MALE|mujer|hombre)."""
    return f"hombre {PAIS['m']}" if genero in ("MALE", "hombre") else f"mujer {PAIS['f']}"


# ⛔ ENCUADRE FIJO AL FINAL DE TODO BLOQUE (Leandro, 2026-09-22: *«siempre en los bloques también
# añadir al final "encuadre fijo." para que se mantenga estático y no haga acercamientos
# involuntarios»*). Sin esto el motor mete push-ins y zooms que nadie pidió, y dos clips de la
# misma pieza terminan con encuadres distintos — el salto se ve al concatenar el spine.
# El movimiento de cámara, cuando la pieza lo quiere, se decide en EDICIÓN, no acá.
FIJO = " encuadre fijo."

# ⛔ TODO BLOQUE DE AVATAR CIERRA CON «misma imagen exacta.» (Leandro, 2026-09-22). La imagen de
# Nanobanana es el OPENING FRAME del clip de Veo [[imagen-es-opening-frame]], y sin decírselo el
# motor la toma como referencia y la re-interpreta: cambia el encuadre, la ropa o la cara en el
# frame 1 y los clips de una misma pieza dejan de ser la misma persona en el mismo lugar.
MISMA = " misma imagen exacta."

# ⛔ IMAGEN PIXAR TERMINA EN «NO BLUR, 9:16.» (Leandro 06-11: «que cuando sea animado 3d estilo pixar, los prompts imagen
# digan al final textual "NO BLUR, 9:16."» · sólo Pixar · va después de «no text.» · en Pixar le gana a la duda del 19-10
# sobre sacar «Vertical 9:16»). Se pone UNA vez sobre el spec, antes de emitir nada: madres que dicen «pixar» y sus
# derivadas «Sobre «X»» (en cadena). Así ningún punto de emisión se lo olvida.
NO_BLUR = "NO BLUR, 9:16."


def _cierre_pixar(pr, pixar):
    if not pr:
        return pr
    m = re.match(r"\s*Sobre «([^»]+)»", pr)
    if not (re.search(r"pixar", pr, re.I) or (m and m.group(1) in pixar)):
        return pr
    s = pr.rstrip()
    return s if s.endswith(NO_BLUR) else f"{s} {NO_BLUR}"


def _cerrar_pixar_spec(spec):
    prompts = {b["id"]: b.get("nanobanana") or "" for b in spec.get("broll", []) if b.get("id")}
    for c in spec["creativos"].values():
        prompts.update({x[0]: x[2] or "" for x in c.get("imagenes") or []})
        if c.get("imagen") and c.get("prompt"):
            prompts[c["imagen"]] = c["prompt"]
    pixar = {k for k, p in prompts.items() if re.search(r"pixar", p, re.I)}
    while True:                                       # derivada de derivada de una Pixar
        mas = {k for k, p in prompts.items() if k not in pixar
               and (m := re.match(r"\s*Sobre «([^»]+)»", p)) and m.group(1) in pixar}
        if not mas:
            break
        pixar |= mas
    for b in spec.get("broll", []):
        if b.get("nanobanana"):
            b["nanobanana"] = _cierre_pixar(b["nanobanana"], pixar)
    for c in spec["creativos"].values():
        if c.get("prompt"):
            c["prompt"] = _cierre_pixar(c["prompt"], pixar)
        if c.get("imagenes"):
            c["imagenes"] = [[x[0], x[1], _cierre_pixar(x[2], pixar)] for x in c["imagenes"]]


# ⛔ ETIQUETA DEL FRASCO DICTADA (Leandro 07-11, desde H74 — `scripts/comun/etiqueta_mentra.py`). Nanobanana y Veo
# deforman las letras de la etiqueta («SERUMENTO ALMINESANT CIGNE»); el prompt de MenLab que dicta su etiqueta letra
# por letra no se deformaba. El frasco se sigue NOMBRANDO («frasco de gotero Mentra», sin describirlo) y a ese nombre
# se le suma SIEMPRE LA MISMA línea: la del texto exacto (Nanobanana) y la de «las letras no cambian» (Veo). La foto
# oficial va adjunta (la marca ■ PRODUCTO MENTRA lo recuerda). Se pone UNA vez sobre el spec, como el cierre Pixar:
# ningún punto de emisión se la olvida y nadie la escribe a mano (qa_prompts_imagen corta la versión retocada).
def _etiqueta_spec(spec):
    for b in spec.get("broll", []):
        nb = b.get("nanobanana") or ""
        fr = _EM.con_frasco(nb) or _EM.con_frasco(b.get("veo") or "")
        if nb:
            b["nanobanana"] = _EM.con_etiqueta_nb(nb)
        if b.get("veo"):
            b["veo"] = _EM.con_etiqueta_veo(b["veo"], frasco=fr)
    for c in spec["creativos"].values():
        if c.get("prompt"):
            c["prompt"] = _EM.con_etiqueta_nb(c["prompt"])
        if c.get("imagenes"):
            c["imagenes"] = [[x[0], x[1], _EM.con_etiqueta_nb(x[2])] for x in c["imagenes"]]


# ⛔ LO QUE QUEDA FUERA DE CUADRO (Leandro 12-11, H74 c4 — `scripts/comun/off_screen.py`). La madre de un vox-pop de bocas
# decía «Macro de su boca…, mirada baja» y salieron ojos en 13 de 14 tomas: nombrar la mirada se la dibuja. Se declara
# (`off_screen` por imagen; en el b-roll, en la entrada) y la frase «Super close-up en la boca, ojos off-screen, sin manos
# en cuadro.» va UNA vez sobre el spec, como el cierre Pixar; el bloque la repite en Expresiones (`_cola_bloque`).
def _off_screen_spec(spec):
    for b in spec.get("broll", []):
        if b.get("nanobanana") and b.get("off_screen"):
            b["nanobanana"] = _OS.con_frase_nb(b["nanobanana"], b["off_screen"])
    for c in spec["creativos"].values():
        dec = c.get("off_screen") or {}
        if c.get("prompt") and c.get("imagen") in dec:
            c["prompt"] = _OS.con_frase_nb(c["prompt"], dec[c["imagen"]])
        if c.get("imagenes"):
            c["imagenes"] = [[x[0], x[1], _OS.con_frase_nb(x[2], dec.get(x[0]))] for x in c["imagenes"]]


# ⛔ QUÉ OBJETO EN CADA MANO (Leandro 16-11, H77 ad2 — `scripts/comun/manos.py`). T4 decía «sostiene el paquete … Acción:
# termina de verter» sin la otra mano: Veo soltó el paquete, lo cambió de mano y vertió líquido. Se declara (`manos` por
# imagen; en el b-roll, en la entrada) y sale sola, como lo off-screen: la madre dice «En cada mano: …» (cuadro 0), el
# bloque a-roll la línea MANOS antes del Audioline (`_cola_bloque`) y el Veo del b-roll «HANDS, from the first…».
def _manos_spec(spec):
    for b in spec.get("broll", []):
        if b.get("veo") and b.get("manos"):
            b["veo"] = _MA.con_manos(b["veo"], b["manos"])
    for c in spec["creativos"].values():
        dec = c.get("manos") or {}
        if c.get("prompt") and c.get("imagen") in dec:
            c["prompt"] = _MA.con_frase_imagen(c["prompt"], dec[c["imagen"]])
        if c.get("imagenes") and dec:
            c["imagenes"] = [[*x[:2], _MA.con_frase_imagen(x[2], dec.get(x[0])), *x[3:]] for x in c["imagenes"]]


def _frasco_en_toma(c, nom, _vistos=()):
    """¿La imagen que anima el bloque a-roll tiene el frasco Mentra? La propia o, si es derivada «Sobre «X»» que no
    lo saca, la de su madre (en cadena)."""
    pr = _prompt_de(c, nom)
    if _EM.con_frasco(pr):
        return True
    if _EM._NIEGA.search(pr or ""):
        return False
    m = re.match(r"\s*Sobre «([^»]+)»", pr)
    return _frasco_en_toma(c, m.group(1), _vistos + (nom,)) if m and m.group(1) not in _vistos else False

# ⛔ Y SI EL PROMPT ES SELFIE, ANTES DE ESO VA LA MANO (Leandro, 2026-09-22 — *«si está sostenida
# con una mano (selfie shot, front-camera shot, brazo extendido hacia la cámara)»*). Sin la línea
# el motor entrega el plano como si la cámara estuviera en trípode: se pierde el temblor mínimo y
# el ángulo de brazo extendido, que es justo lo que hace leer el clip como grabado por la persona
# y no como producción.
# ⚠ Va **al FINAL del prompt**, no pegada al header (corregido el 2026-09-22), y dice **mano
# IZQUIERDA**, no «una mano»: sin lado declarado el motor cambia de brazo entre clips y el
# encuadre salta de lado en cada corte.
# ⚠ Se DECLARA por imagen en el spec (`"selfie": ["Cocina", …]`), no se deduce del texto del
# prompt: «primer plano» y «a la altura de los ojos» también los tiene un plano de trípode.
# ⛔ 12-10 (Leandro, R75-c2): el SELFIE cierra con «siempre handheld camera.» y SIN «misma imagen
# exacta.»; «Expresiones:» queda en «tono tranquilo.» (sin «gesticula activamente con manos»: con
# una mano sosteniendo la cámara, pedirle gesticular con las dos lo contradice).
MANO = " siempre handheld camera."


def _cierre(selfie=False):
    """Lo que cierra TODO bloque de avatar, en el orden que lo dictó Leandro."""
    return MANO if selfie else MISMA


def _gest(selfie=False):
    return "" if selfie else ", gesticula activamente con manos"

# Cuántas veces habla la voz en off en cada winner QA-DUALCAST. **CONTADO SOBRE EL VIDEO**, no
# derivado del transcript: Whisper fusiona pregunta y respuesta cuando no hay pausa y se come el
# «?» (en el v11 el hook parece un monólogo y no lo es — el v10 tiene el MISMO guión y ahí se ve
# partido). Vive acá arriba y no adentro de una función porque `qa_calco.py` lo importa: es un
# HECHO verificado del corpus, y dos copias del mismo hecho se desincronizan.
VO_WINNER = {"v04": 5, "v09": 3, "v10": 6, "v11": 5,
             # v06 no es QA-dualcast: es un unboxing con UNA pregunta suelta en off tras el
             # arranque (f3 del winner). Con una sola participación, el invariante del
             # HOOK-con-VO no aplica — el concepto de la pieza no es la charla.
             "v06": 1}


def _pizarra_estatica(k, c, bl, fallas):
    """UNA PIZARRA QUE ENUMERA TIENE QUE CAMBIAR CON LA ENUMERACIÓN.

    Si la pieza va nombrando activos y el pizarrón queda igual, el cuadro es el mismo durante
    cuarenta y cinco segundos y la enumeración no se ve — sólo se oye. Los dos winners de pizarra
    lo hacen: el **v13** acumula las flechas («→ L-TEANINA», después «→ GINKGO», …) sobre un corte
    del oído dibujado en tiza y al final **las borra todas** para dejar un círculo con «UN SOLO
    GOTERO»; el **v18** va escribiendo síntoma por síntoma. Es el dispositivo, no un adorno.

    En R41 el c6 salió con **una sola imagen para diez bloques** y nadie lo vio: `sync_bloques` y
    `qa_prompts_imagen` miran cada prompt por separado, así que un prompt correcto repetido diez
    veces pasa los dos.
    """
    txt = (c.get("prompt") or "") + " " + str(c.get("raw", "")) + " ".join(
        str(x) for im in (c.get("imagenes") or []) for x in im)
    # 2026-08-14: vale igual para el TIER LIST — un tablero que rankea cinco cosas y no cambia
    # es el mismo cuadro quieto durante toda la pieza.
    if not re.search(r"pizarr|tier list|tablero de ranking", txt, re.I) or len(bl) < 6:
        return
    n_im = len(c.get("imagenes") or ([1] if c.get("prompt") else
               re.findall(r"### ▸ Imagen", str(c.get("raw", "")))))
    if n_im <= 1:
        fallas.append(f"c{k}: pizarra con UNA sola imagen para {len(bl)} bloques — si la pieza "
                      f"enumera, el pizarrón cambia con la enumeración (el v13 acumula flechas y "
                      f"las borra al final; el v18 escribe síntoma por síntoma)")
CARTEL = re.compile(r"(cartel|p[óo]ster|l[áa]mina|afiche|pizarr)", re.I)


def _norm(s):
    """sin tildes y en minúscula — «cóclea» en el spec tiene que matchear el audioline."""
    return "".join(c for c in unicodedata.normalize("NFD", s.lower())
                   if unicodedata.category(c) != "Mn")


def _senal(pal):
    """`At '<palabra>' señalar cartel de atrás.` — ver ✅ SENALAR arriba."""
    return f" At '{pal}' señalar cartel de atrás." if pal else ""


def _accion(par):
    """`At '<palabra>' <acción>.` — el gesto anclado a una palabra DICHA en ese bloque.

    Es el hermano genérico de `_senal`, que sólo sabía señalar el cartel de atrás. Nace en
    R64-c5 (2026-09-22): el otorrino dice «Tres, dos, uno.» y **destapa la bandeja** sobre la
    palabra «uno». Sin el ancla, el motor hace el gesto cuando se le ocurre, y un reveal a
    destiempo no es un reveal.

    ⚠ NO es la línea `Acción:` que la casa prohíbe ([[ACCION_FUERA]]): eso describía qué hacer
    durante todo el clip. Esto ancla UN gesto a UNA palabra, igual que el `senalar` del cartel.
    """
    if not par:
        return ""
    pal, txt = par
    return f" At '{pal}' {txt.rstrip('.')}."


def _hay_piz(c):
    """¿El creativo transcurre frente a una SUPERFICIE que el motor podría terminar de escribir?

    Devuelve cómo se llama esa superficie («pizarra» / «el tablero») o None. Empezó siendo un
    bool que sólo miraba «pizarr», y con el **tier list de R42-c4 (2026-08-14)** quedó ciego: un
    tablero de ranking con tarjetas es exactamente el mismo riesgo —hay texto en cuadro y el
    motor lo completa— pero no dice «pizarra» en ninguna parte, así que la pieza salía sin el
    `No escribe, solo señala.` y sin el control de una-imagen-por-enumeración.

    ⛔ **UNA LÁMINA COLGADA DETRÁS NO ES UNA PIZARRA** (2026-09-22). Desde que los prompts
    transcriben el cartel de la referencia ([[lamina-de-fondo-se-transcribe]]), la palabra
    «pizarra» aparece en piezas que no tienen el formato: el R64·c1 es un otorrino con un
    CELULAR en la mano y una lámina fija en la pared, y esta función lo convertía en pieza de
    pizarra — le metía `No escribe, solo señala.` en los 13 bloques. Eso es peor que no ponerlo:
    le AFIRMA al motor que señala algo, cuando las dos manos están en el teléfono.
    La diferencia es **si el avatar TRABAJA con la superficie** o si es decorado con texto. El
    decorado se declara con «Detrás,» / «en la pared» / «colgante» / «pegada», que es como se
    escribe naturalmente, y ahí no va ninguna dirección de señalado.
    """
    txt = (c.get("prompt") or "") + " " + str(c.get("raw", "")) + " ".join(
        str(x) for im in (c.get("imagenes") or []) for x in im)
    _decorado = re.search(r"(detr[aá]s,|en la pared|colgante|pegad[ao] en la pared|"
                          r"de pared)", txt, re.I)
    # ⛔ FACELESS (09-10, R74-c6): «pizarra blanca DE PARED … NADIE EN CUADRO salvo la mano» la
    # TRABAJA la mano — no es decorado. Sin esto el faceless salía sin «Señala …» en ningún bloque.
    _faceless = re.search(r"salvo la mano|solo una mano", txt, re.I)
    if re.search(r"pizarr", txt, re.I) and (_faceless or not _decorado):
        return "pizarra"
    if re.search(r"tier list|tablero de ranking", txt, re.I):
        return "el tablero"
    return None


def _no_escribe(hay_pizarra, elemento=None):
    """EN PIZARRA: CÁMARA ESTÁTICA Y EL AVATAR NO ESCRIBE, SEÑALA (Leandro, 2026-08-12).

    La imagen es el opening frame y ya trae el dibujo terminado. Si el clip lo muestra
    escribiendo, el motor tiene que INVENTAR el trazo que falta —y con él las letras—, que es
    justo lo que el gate de texto en pizarra viene evitando. Señalar deja el cuadro quieto y hace
    el mismo trabajo: dirige la mirada a lo que se está explicando.

    **En un FACELESS de pizarrón la mano es lo único que se mueve**, así que el bloque nombra
    **QUÉ** señala y le prohíbe al motor tocar el dibujo:

        Cámara estática. Señala <elemento del dibujo>. No modificar pizarra.

    El elemento sale del campo `senala` del spec (`{"ETIQUETA": "los dos frasquitos"}`) — uno por
    bloque, no uno por creativo como el `senalar` del cartel de atrás. Sin elemento declarado
    queda la forma genérica, que sirve para la pizarra CON cara.
    """
    if not hay_pizarra:
        return ""
    sup = hay_pizarra if isinstance(hay_pizarra, str) else "pizarra"
    if elemento:
        # 06-11 (Leandro, H70 c2): «debes poner que señala. + no man on screen, just hand.» — en el faceless el
        # motor metía un hombre entero delante de la pizarra; la línea va en TODO bloque faceless, sola.
        return f" Cámara estática. Señala {elemento}. No modificar {sup}. no man on screen, just hand."
    return " Cámara estática. No escribe, solo señala."


def leer_guion(md):
    t = Path(md).read_text(encoding="utf-8")
    ini = t.index("# PARTE 1")
    fin = t.index("# PARTE 2") if "# PARTE 2" in t else len(t)
    out = {}
    for sec in re.split(r"^## ", t[ini:fin], flags=re.M)[1:]:
        m = re.match(r"(\d+)", sec.splitlines()[0])
        if m:
            out[int(m.group(1))] = re.findall(r"^`\[([^\]]+)\]`\s*(.+)$", sec, re.M)
    return out


def _sin_raya(t):
    """«—» y «–» → coma, sin dejar comas dobles ni una coma al arranque."""
    t = re.sub(r"\s*[—–]\s*", ", ", t)
    t = re.sub(r",\s*,", ",", t)
    t = re.sub(r",\s*([.:;?!…])", r"\1", t)
    t = re.sub(r"([.:;?!¿¡])\s*,\s*", r"\1 ", t)
    return re.sub(r"^\s*,\s*", "", t).strip()


def _sin_raya_en_audioline(linea):
    """Aplica `_sin_raya` sólo a lo DICHO («…» entre comillas) del tramo Audioline de un bloque."""
    if "Audioline:" not in linea or ("—" not in linea and "–" not in linea):
        return linea
    i = linea.index("Audioline:")
    j = linea.find(" Expresiones:", i)
    j = len(linea) if j < 0 else j
    tramo = re.sub(r'"([^"]*)"', lambda m: '"' + _sin_raya(m.group(1)) + '"', linea[i:j])
    return linea[:i] + tramo + linea[j:]


def _rel(t):
    """El relleno va DESPUES del ancla: el motor lo dice, el trim lo corta."""
    return (" " + t.strip()) if t else ""


# ⛔ GENERACIÓN «SILENCIO» — SIN RELLENO NI «Corte.» (Leandro, 2026-09-23, sobre R64-c2).
# El relleno después del ancla tenía un costo que no se veía: Whisper escribe el ancla mal
# («Corten.») y la cola del guión engancha la REPETICIÓN del relleno — el «Corten» quedó audible
# en un entregable. La otra forma de llenar el clip: el audioline dice SÓLO el guión, y al final
# del bloque se le pide al motor que se calle y que hable rápido. Con este motor el clip dura
# 10 s (y trae marca de agua); los silencios que meta en el medio los saca el recorte interno
# del build. Se declara por pieza en el spec: `"generacion": "silencio"`.
# Forma validada (R64-c2 ginkgo): `At "poca sangre." se calla 4 segundos. mujer habla cadencia
# muy rapida.` — las dos últimas palabras del guión, con su puntuación.
# ⛔ LOS SEGUNDOS DE SILENCIO SALEN DEL LARGO DEL BLOQUE (2026-09-23): con el clip de 10 s el
# bloque se re-divide a 120-132 fonemas, y ahí 4 s de silencio ya no entran. Calibrado sobre el
# único punto medido (ginkgo: 97 fonemas + «se calla 4» → habló hasta 8,8 s): 97 → 4 s,
# 120+ → 1 s, tope 6 s para los bloques cortos. Es UN punto: recalibrar con los primeros clips.
from fonemas import BLOQUE_10S   # fonemas por bloque con el clip de 10 s (110-122, techo 128)


def _silencio_seg(tx):
    # 2026-09-23 (tarde): el silencio completa el clip de 10 s a partir de la voz ESTIMADA
    # (fonemas / 13,3 fon/s). La fórmula anterior —(130 − f) / 8,25— pedía más de lo que entraba
    # (117 fonemas ≈ 8,8 s de habla + 2 s = 10,8 s). Así el «se calla N» y el ⏱ que se imprime
    # salen del mismo modelo. Recalibrar FON_POR_SEG_10S con los primeros clips de 10 s.
    from fonemas import fonemas
    return max(1, min(6, round(10 - fonemas(tx) / FON_POR_SEG_10S)))


_COLA_VIEJA = False
CIERRE_AUDIO = " audio sin microfono, voz no aislada."


def _silencio(tx, genero):
    """⛔ CIERRE DEL FORMATO SILENCIO (Leandro, 2026-09-25: *«para futuro y todo bloque de R65 c6 y
    c7, al final poner 'audio sin microfono, voz no aislada.', y remover 'At "de abajo." se calla 2
    segundos. mujer habla cadencia muy rapida.'»*). El bloque ya NO pide el silencio ni la cadencia:
    cierra con la calidad de audio. La forma vieja queda SÓLO para las piezas ya generadas con ella
    (`"cola_silencio_vieja": true` en el spec — R65 c1-c5), porque el doc es el registro de lo que se
    pidió. En dualcast el cierre `<VOZ> NO-LIPSYNC` del prompt ganador sigue siendo lo último."""
    if not _COLA_VIEJA:
        return CIERRE_AUDIO
    cola = " ".join(tx.split()[-2:])
    quien = "hombre" if genero.upper().startswith("MALE") else "mujer"
    s = _silencio_seg(tx)
    return (f" At \"{cola}\" se calla {s} segundo{'s' if s > 1 else ''}. "
            f"{quien} habla cadencia muy rapida.")


# ⏱ EL BLOQUE CORTO DICE CUÁNTO DURA (Leandro, 2026-09-23: *«si el bloque tiene menos sílabas
# (menos duración) indicá de cuántos segundos estimados es el bloque»*). Con el clip de 10 s un
# bloque por debajo de 120 fonemas no llena el clip: se imprime la duración estimada de la VOZ
# (a ~13,3 fon/s, la cadencia medida con este motor) y el silencio que se le pide al final.
# Va en la línea `▸ **a-roll: …**`, FUERA del prompt — el prompt es lo que se pega en Veo.
# ⚠ Esa línea la leen `sync_bloques` y `qa_prompts_imagen`: los dos cortan el nombre en `**`.
FON_POR_SEG_10S = 13.3


_CLIP_S = 10    # largo del clip de la pieza en curso: `"clip_s": 8` en el spec (Leandro 26-09)
_VIEJO_10 = False   # 10-10: spec SIN `clip_s` = el 10 s viejo (R64/R65); `"clip_s": 10` declarado lleva relleno


def _duracion(tx, silencio):
    from fonemas import fonemas
    f = fonemas(tx)
    if not silencio or not _VIEJO_10 or f >= BLOQUE_10S[0]:   # con `clip_s` declarado el bloque corto lleva RELLENO
        return ""
    habla = f / FON_POR_SEG_10S
    if not _COLA_VIEJA:     # el bloque ya no pide silencio: sólo cuánto dura la voz
        return f" · ⏱ **bloque corto: ≈ {habla:.1f} s de habla** ({f} fonemas, clip de 10 s)".replace(".", ",")
    s = _silencio_seg(tx)
    return (f" · ⏱ **bloque corto: ≈ {habla:.1f} s de habla** ({f} fonemas) + se calla {s} s "
            f"(clip de 10 s)").replace(".", ",")


def bloque_simple(nom, et, genero, edad, tx, acc, senal, pizarra=False, senala=None,
                  relleno="", accion=None, selfie=False, silencio=False):
    a = ""                       # ⛔ ACCION_FUERA: el bloque nunca lleva línea `Acción:`
    # clip de 8 s + cierre silencio (Leandro 26-09: «8 segundos… sí relleno»): el relleno va pegado
    # al texto, sin «Corte.» — se corta en edición por `fin_por_guion`, igual que el relleno_inicio.
    audio = f"{tx}{_rel(relleno)}" if silencio else f"{tx} Corte.{_rel(relleno)}"
    # FACELESS (`senala` en pizarra, 09-10 R74-c6): la mano sólo SEÑALA — «gesticula activamente con
    # manos» le pedía al motor lo contrario (en R44-c6 el bloque decía sólo «tono tranquilo»).
    gest = "" if (pizarra and senala) else _gest(selfie)
    return (f"\n▸ **a-roll: {nom}**{_duracion(tx, silencio)}\n**[{et}]** `[UGC, {genero}, {edad}, {PAIS['tag']}.] "
            f"Audioline: \"{audio}\" "
            f"Expresiones: tono tranquilo{gest}.{a} {acc}"
            f"{_senal(senal)}{_accion(accion)}{_no_escribe(pizarra, senala)}{FIJO}"
            f"{_cierre(selfie)}{_silencio(tx, genero) if silencio else ''}`")


def bloque_dualcast(nom, et, genero, edad, tx, acc, senal, vo, primero, relleno="", selfie=False,
                    silencio=False, inicio=""):
    """Formato validado en R35: el que pregunta descrito y en (no-lipsync), el avatar en
    (perfect lipsync), y la etiqueta <SEXO> <EDAD> NO-TALKING para que no mueva la boca
    en la línea del otro.

    ⚠ EN DUALCAST LA VOZ EN OFF NO ESTÁ EN TODOS LOS BLOQUES (Leandro, 2026-07-23 y
    reiterado 2026-08-08). Un bloque del guión SIN `VO: … / A: …` es una **tirada del
    avatar solo**: habla él, sin pregunta que la dispare, encadenando lo anterior. Va
    en (perfect lipsync) y **sin** la etiqueta NO-TALKING, que existe solo para que no
    mueva la boca mientras habla el otro. Todo-Q&A suena mecánico; el winner tiene ~6
    preguntas en 7 bloques, no una por bloque."""
    a = ""                       # ⛔ ACCION_FUERA: el bloque nunca lleva línea `Acción:`
    yo_solo = _gent(genero)
    # ⛔ Formato SILENCIO también en dualcast (2026-09-24, R65-c2 la LLAMADA): sin «Corte.» ni
    # relleno; la cola `At "…" se calla N` va sobre las dos últimas palabras del AVATAR, y el
    # largo se mide sobre las dos voces juntas, que es lo que ocupa el clip.
    turnos = _turnos(tx)
    # ⛔ RELLENO DE ARRANQUE EN LOS BLOQUES DE VOZ DE AFUERA SOLA (Leandro, 2026-09-25, R65-c2: *«el
    # resto de las generaciones salen mal al ser únicamente de la voz de la llamada. deberemos añadir
    # pequeño relleno al arranque, y luego el guión correspondiente… eso por bloque»*). Con una sola
    # voz y la persona en cuadro, el motor le pone esa voz en la boca. El único que salió bien fue el
    # HOOK, donde ella habla PRIMERO: se replica esa forma — ella dice un relleno corto (distinto por
    # bloque, `relleno_inicio` del spec) y después la voz de afuera dice el guión. En edición el
    # relleno se corta (el take arranca en la 1ª palabra del guión). NO está en el guión: sync lo ignora.
    if inicio and turnos and all(q == "VO" for q, _ in turnos):
        turnos = [("A", inicio)] + turnos
    # La orden de cadencia nombra a QUIEN HABLA en el bloque, no al avatar (2026-09-25, R65-c2:
    # la voz del teléfono pasó a hombre y 6 de 7 bloques decían «mujer habla…» con él solo).
    vg_ = "MALE" if (vo or {}).get("genero") == "hombre" else "FEMALE"
    sexos = {vg_ if q == "VO" else genero for q, _ in turnos}

    def _fin(dicho, todo):
        if not silencio:
            return (f"\"{dicho} Corte.{_rel(relleno)}\"", "")
        cola = _silencio(todo, next(iter(sexos)) if len(sexos) == 1 else genero)
        if len(sexos) > 1:
            cola = re.sub(r"(hombre|mujer) habla ", "mujer y hombre hablan ", cola)
        # clip de 8 s (26-09): el relleno lo dice QUIEN cierra el bloque, pegado a su último turno —
        # la voz de afuera también se estira hasta llenar el clip si su texto no llega a ~110.
        return (f"\"{dicho}{_rel(relleno)}\"", cola)
    if not _tiene_vo(tx):                       # tirada del avatar, sin voz en off
        solo = turnos[0][1]
        au, cola = _fin(solo, solo)
        return (f"\n▸ **a-roll: {nom}**{_duracion(solo, silencio)}\n**[{et}]** `[UGC, {genero}, {edad}, {PAIS['tag']}.] "
                f"Audioline: {yo_solo} de {edad} años(perfect lipsync): {au} "
                f"Expresiones: tono tranquilo{_gest(selfie)}.{a} {acc}{_senal(senal)}{FIJO}"
                f"{_cierre(selfie)}{cola}`")
    voz = f"{_gent(vo['genero'])} de {vo['edad']} años"
    # `canal`: de dónde sale la otra voz cuando no es la de atrás de cámara (la LLAMADA: «por
    # teléfono»). ⚠ CORTO: la etiqueta entera tiene que caber en 50 caracteres, o `sync_bloques`
    # no la reconoce como rol y la compara como si fuera habla.
    if vo.get("canal"):
        voz += f" {vo['canal']}"
    yo = _gent(genero)
    # Los turnos van en el ORDEN del guión (2026-09-24, R65-c2: en la LLAMADA el avatar saluda y
    # la VO cuenta todo lo demás — `A: … / VO: …` y bloques `VO: …` solos, con el avatar
    # escuchando). `DICE:` va en el primer turno que suena en la pieza; la cola `At "…" se calla`
    # sobre las dos últimas palabras del ÚLTIMO turno, sea de quien sea.
    todo = " ".join(t for _, t in turnos)
    partes, cola = [], ""
    for i, (q, t) in enumerate(turnos):
        if i == len(turnos) - 1:
            txt, cola = _fin(t, todo)
        else:
            txt = f"\"{t}\""
        d = " DICE:" if (primero and i == 0) else ":"
        # `vo.en_cuadro` (07-10, R74-c1, Leandro: «son hombre y mujer en cuadro. dualcast»): la otra
        # persona también se VE y habla → perfect lipsync para las dos.
        partes.append(f"{voz}({'perfect lipsync' if vo.get('en_cuadro') else 'no-lipsync'}){d} {txt}" if q == "VO"
                      else f"{yo} de {edad} años(perfect lipsync){d} {txt}")
    return (f"\n▸ **a-roll: {nom}**{_duracion(todo, silencio)}\n**[{et}]** `[UGC, {genero}, {edad}, {PAIS['tag']}.] "
            f"Audioline: {' '.join(partes)} Expresiones: tono tranquilo{_gest(selfie)}."
            f"{a} {acc} {_quien_habla(turnos, genero, edad, vo, silencio)}"
            f"{_senal(senal)}{FIJO}{_cierre(selfie)}{cola}`")


def _quien_habla(turnos, genero, edad, vo, silencio):
    """⛔ EN DUALCAST CADA BLOQUE DICE QUIÉN HABLA Y DESDE DÓNDE HASTA DÓNDE (Leandro, 2026-09-25,
    sobre R65-c2: *«te olvidaste poner en cada bloque este tipo de órdenes»*). Un tramo por turno,
    en el orden del audioline: dos primeras palabras → última palabra (el último turno termina en
    'Corte' si el formato lo lleva). **La persona EN CUADRO va `TALKING`; la voz FUERA de cuadro
    (VO, teléfono) va `NO-TALKING`**, así el motor no le hace lipsync involuntario a la que se ve:
    `FEMALE 45 TALKING just desde 'Hola, vi' hasta 'Mentra.'. MALE 30 NO-TALKING just desde 'Sí,
    pedí' hasta 'claro…'.`"""
    # ⛔ LA VOZ QUE NO ESTÁ EN PANTALLA VA NO-TALKING (Leandro, 2026-09-25: *«la lógica es que la
    # persona que no está en pantalla diga NO-TALKING así no se hace un lipsync involuntario»*).
    # Corrige la primera versión de esta función (misma fecha), que marcaba TALKING a las dos voces:
    # con la del teléfono en TALKING el motor le pone esa voz en la boca a la que está en cuadro.
    vg = "MALE" if vo["genero"] == "hombre" else "FEMALE"
    out = []
    for i, (q, t) in enumerate(turnos):
        pal = t.split()
        desde = " ".join(pal[:2])
        hasta = "Corte" if (i == len(turnos) - 1 and not silencio) else pal[-1]
        if q == "VO" and vo.get("en_cuadro"):      # 07-10: las dos personas en cuadro (dualcast a dos caras)
            out.append(f"{vg} {vo['edad']} TALKING just desde '{desde}' hasta '{hasta}'.")
        elif q == "VO":
            out.append(f"{vg} {vo['edad']} NO-TALKING NO-LIPSYNC just desde '{desde}' hasta '{hasta}'.")
        else:
            out.append(f"{genero} {edad} TALKING just desde '{desde}' hasta '{hasta}'.")
    return " ".join(out)


def _turnos(tx):
    """[(quién, texto)] de un bloque de dualcast. Formas: `VO: x / A: y` · `x / A: y` (la VO sin
    etiqueta, la forma vieja) · `A: x / VO: y` · `VO: x` sola (el avatar escucha) · `x` (tirada)."""
    partes = [p.strip() for p in re.split(r"\s/\s(?=(?:VO|A):\s)", tx)]
    out = []
    for i, p in enumerate(partes):
        m = re.match(r"^(VO|A):\s*", p)
        if m:
            out.append((m.group(1), p[m.end():]))
        else:                                   # sin etiqueta: VO si abre un diálogo, si no avatar
            out.append(("VO" if i == 0 and len(partes) > 1 else "A", p))
    return out


def _tiene_vo(tx):
    return any(q == "VO" for q, _ in _turnos(tx))



def _prompt_de(c, nom):
    if c.get("imagen") == nom:
        return c.get("prompt", "")
    return next((pr for n, _, pr in (c.get("imagenes") or []) if n == nom), "")


def _toma(c, nom, _vistos=()):
    """⛔ EL HEADER DICE LA TOMA DEL SELFIE (Leandro, 2026-09-27): prompt `selfie mirror shot` →
    `[UGC SELFIE MIRROR SHOT, …]` · `selfie shot` → `[UGC SELFIE SHOT, …]` · resto `[UGC, …]`.
    Sale del PROMPT de la imagen (una sola fuente); una derivada «Sobre «X»: …» sin toma propia
    hereda la de su madre."""
    pr = _prompt_de(c, nom)
    if re.search(r"over the shoulder shot", pr, re.I):   # toma desde el hombro (Leandro 02-10)
        return " OVER THE SHOULDER SHOT"
    if re.search(r"selfie mirror shot", pr, re.I):
        return " SELFIE MIRROR SHOT"
    if re.search(r"selfie shot", pr, re.I):
        return " SELFIE SHOT"
    m = re.match(r"\s*Sobre «([^»]+)»", pr)
    return _toma(c, m.group(1), _vistos + (nom,)) if m and m.group(1) not in _vistos else ""


def _cola_bloque(c, s):
    """`cola_bloque` del spec: una instrucción fija que va AL FINAL de todos los bloques de la
    pieza (2026-09-24, R65-c2 la LLAMADA: «Holding a smartphone to her ear…»). El bloque termina
    en la comilla invertida del prompt; la cola entra justo antes.
    Acá también entra la TOMA del selfie en el header (el bloque ya trae «a-roll: <imagen>»)."""
    m = re.search(r"a-roll: ([^*]+)\*\*", s)
    if m:
        s = s.replace("`[UGC, ", f"`[UGC{_toma(c, m.group(1).strip())}, ", 1)
        s = _OS.en_expresiones(s, _OS.de_imagen(c, m.group(1).strip()))   # 12-11: lo cortado, como en su madre
        if "Audioline:" in s:      # 16-11 (H77 ad2): qué objeto en cada mano, el de su madre, antes del Audioline
            s = _MA.con_manos(s, _OS.de_imagen(c, m.group(1).strip(), clave="manos"))
    s = _EX.con_registro(s, c)       # 12-11 (H74 c4): «susurra tranquilo» sólo en RÉPLICA, una por pieza (19-08)
    # 07-11 (H74+): el frasco en la imagen que Veo anima → «las letras de la etiqueta no cambian»
    if _ETIQUETA and m and s.endswith("`") and _frasco_en_toma(c, m.group(1).strip()):
        s = f"{s[:-1]} {_EM.LINEA_VEO}`"
    cola = (c.get("cola_bloque") or "").strip()
    return f"{s[:-1]} {cola}`" if cola and s.endswith("`") else s


def _cierre_no_lipsync(s, vo, tx):
    """⭐ EL PROMPT GANADOR DE LA LLAMADA (Leandro, 2026-09-25, R65-c2: *«el único que lo hizo bien
    desde la primera generación; en los otros la mujer abría la boca como si hablara por el
    hombre»*): la voz de afuera va `NO-TALKING NO-LIPSYNC just desde…` Y el bloque CIERRA —después
    de todo, cola incluida— repitiendo `<SEXO> <EDAD> NO-LIPSYNC`. La última instrucción es la que
    más pesa: sin ella el motor le pone la voz del otro en la boca a la que está en cuadro."""
    if not (vo and _tiene_vo(tx) and s.endswith("`")) or vo.get("en_cuadro"):
        return s       # en cuadro (07-10) la otra persona SÍ mueve la boca: sin cierre NO-LIPSYNC
    vg = "MALE" if vo["genero"] == "hombre" else "FEMALE"
    return f"{s[:-1]} {vg} {vo['edad']} NO-LIPSYNC`"


def _ya_generadas(md_path):
    """Piezas declaradas `YA GENERADO:` — el bloque esta filmado y no se puede reescribir."""
    txt = Path(md_path).read_text(encoding="utf-8")
    out, cre = set(), None
    for l in txt.splitlines():
        m = re.match(r"^##\s*(\d+)\s*[·.]", l)
        if m:
            cre = int(m.group(1))
        if cre and re.search(r"YA GENERADO\s*:", l):
            out.add(cre)
    return out


def main(guion_md):
    gp = Path(guion_md)
    global _YA_GENERADAS, _ETIQUETA
    _YA_GENERADAS = _ya_generadas(guion_md)
    spec_files = sorted(gp.parent.glob("_bloques-*.json"))
    if not spec_files:
        sys.exit(f"no hay _bloques-*.json en {gp.parent} — el spec es obligatorio (ver docstring)")
    spec = json.loads(spec_files[0].read_text(encoding="utf-8"))
    # R68 (30-09): el spec puede traer la lista de clips/b-roll en archivos aparte (el `raw` de
    # 50 clips no se edita bien en una línea de JSON). `raw_file` reemplaza la lista de clips y
    # conserva, del `raw` viejo, desde «### ▸ **EL VO» (el VO verbatim del cliente no se retipea);
    # `broll_files` AGREGA b-roll al final de `broll`. Rutas relativas a la carpeta del spec.
    for _c in spec["creativos"].values():
        if _c.get("raw_file"):
            _nuevo = (spec_files[0].parent / _c["raw_file"]).read_text(encoding="utf-8")
            _viejo = str(_c.get("raw", ""))
            _i = _viejo.find("### ▸ **EL VO")
            _c["raw"] = _nuevo + (_viejo[_i:] if _i >= 0 else "")
    for _f in spec.get("broll_files", []):
        spec.setdefault("broll", []).extend(
            json.loads((spec_files[0].parent / _f).read_text(encoding="utf-8")))
    _cerrar_pixar_spec(spec)
    _off_screen_spec(spec)
    _manos_spec(spec)
    _ETIQUETA = _EM.aplica(gp)
    if _ETIQUETA:
        _etiqueta_spec(spec)
    global PAIS
    PAIS = PAISES[spec.get("pais", "AR")]
    acc = spec.get("accent", PAIS["acc"])
    CRE = leer_guion(gp)
    CRE_TODO = {n: list(v) for n, v in CRE.items()}   # 12-11: con los bloques `solo_edicion` (CRE[k] los pierde)

    en_spec = {int(k) for k in spec["creativos"]}
    if en_spec != set(CRE):
        sys.exit(f"guión y spec no coinciden: guión tiene {sorted(CRE)}, spec {sorted(en_spec)}")

    L = [f"# {gp.stem.replace('mentra-', '').replace('-', ' ').upper()} — imágenes y bloques\n"]
    L += [f"> **Guión:** `{gp.name}`.\n"]
    if _ETIQUETA:
        L += [f"> 🏷 **Frasco Mentra:** en todo prompt con el frasco, **adjuntá la foto oficial** `{_EM.FOTO}` en Nanobanana. La línea de la etiqueta ya va pegada al prompt (no se retoca).\n"]
    # ⛔ CÓMO SE LLAMA CADA COSA (Leandro, 2026-09-22). «Bloque» significaba cuatro cosas
    # distintas y pedir «el bloque» devolvía cualquiera de las cuatro. La tabla va en TODO doc
    # generado, que es donde se usan los nombres.
    L += ["## Cómo se llama cada cosa\n",
          "| nombre | qué es | se pide así |",
          "|---|---|---|",
          "| **bloque Lalanne** | el tramo del arco (HOOK MIEDO · DOLOR · SEMILLA · PRODUCTO · "
          "PRUEBA · OFERTA). Puede abarcar **varios** clips. | «el bloque Lalanne de DOLOR» |",
          "| **bloque de guión** | una línea `` `[ETIQUETA]` texto `` del `.md` del guión: **sólo "
          "lo que se dice**. Un bloque de guión = **un clip**. | «el bloque de guión de HOOK 1/2» |",
          "| **bloque de producción** · *bloque Veo* · *bloque Veo 3.1* | el pegable completo: "
          "`[UGC, …]` + `Audioline:` + `Expresiones:` + `ACCENT:` (+ `At '…'` si lleva acción). "
          "**Los tres nombres son lo mismo.** | «el bloque de producción de c5» |",
          "| **prompt de imagen** · *prompt Nanobanana* | el `ugc, iphone shot. …` que genera el "
          "**opening frame** del clip. | «el prompt de imagen de la c2» |",
          "| **prompt de Veo** | el **movimiento** del clip, aparte del bloque de producción. | "
          "«el prompt de Veo del hook» |",
          "| **audioline** | sólo la línea `Audioline: \"…\"` de adentro del bloque de producción. | "
          "«el audioline del CTA» |",
          "| **relleno** | lo que va **después del `Corte.`** dentro del audioline: el motor lo "
          "dice y el trim lo corta. | «el relleno de PRUEBA SOCIAL» |\n"]
    # ⚠ 2026-08-19: `notas` y `notas_final` son LISTAS de párrafos. Con un STRING, este `for`
    # itera CARÁCTER POR CARÁCTER y escribe una letra por línea: el doc de R45 salió con **1478
    # líneas de basura** antes del primer contenido, y nada lo detectó porque el .md se generó
    # sin error. Se normaliza en vez de exigir la lista: es la falla que menos cuesta prevenir.
    def _parrafos(v):
        return [] if not v else ([v] if isinstance(v, str) else list(v))

    for n in _parrafos(spec.get("notas")):
        L.append(n + "\n")

    # ⛔ LOS CUATRO ESTILOS DE B-ROLL QUE FUNCIONAN CON A-ROLL (Leandro, 2026-08-17). La lista es
    # CERRADA: **3D DIGITAL · 3D GOLDEN · PRODUCT · PERSONA-GOTERO**. Quedan afuera el selfie
    # orgánico, el acting documental y **toda escena real de ambiente** — el depósito, la mesada,
    # la calle por la ventana, el ventilador en el placard. Es lo que más se escribe por reflejo
    # (el guión nombra un lugar y uno lo filma) y es justo lo que no pega con un a-roll.
    # Se valida acá porque `armar_bloques` es el único que ve el spec entero.
    # 2026-09-24: + SELFIE y ACTING — la lista de CLAUDE.md tiene cinco estilos desde el 24-08 y
    # el gate seguía en cuatro; PERSONA-GOTERO queda como alias viejo del SELFIE.
    ESTILOS_OK = {"3D DIGITAL", "3D GOLDEN", "PRODUCT", "PERSONA-GOTERO", "SELFIE", "ACTING"}
    # 28-09 (R69): `fallas` se creaba más abajo → un estilo inválido crasheaba con
    # UnboundLocalError; ahora se junta acá y se suma a `fallas` cuando nace.
    fallas_estilo = []
    fallas = fallas_estilo
    for b in spec.get("broll", []):
        e = (b.get("estilo") or "").strip().upper()
        if not e:
            fallas.append(f"b-roll {b['id']}: sin `estilo` declarado — va uno de "
                          f"{' · '.join(sorted(ESTILOS_OK))}")
        elif e not in ESTILOS_OK:
            fallas.append(f"b-roll {b['id']}: estilo «{b['estilo']}» fuera de la lista cerrada "
                          f"({' · '.join(sorted(ESTILOS_OK))}) — el selfie orgánico, el acting "
                          f"documental y las escenas reales de ambiente no funcionan con a-roll")

    # ⛔ CADA GUIÓN SE LEE SOLO (Leandro, 2026-08-19): *«un guión debe contener prompt/s-avatar o
    # prompts-imagen + (opcional: prompt comentario) + bloques»*. Antes el b-roll vivía en una
    # PARTE A aparte y el que generaba la pieza tenía que ir y volver entre dos secciones para
    # armar un solo creativo. Ahora el b-roll se reparte a su pieza por el campo `para` («c3 [EL
    # GOTERO]») y se emite ADENTRO de ella, después de los bloques. Sin PARTE A / PARTE B.
    porc = {}
    for b in spec.get("broll", []):
        m = re.match(r"\s*c(\d+)", str(b.get("para", "")))
        porc.setdefault(int(m.group(1)) if m else 0, []).append(b)

    def _pov_cfg(n):
        return (spec["creativos"].get(str(n)) or {}).get("pov_voz") or {}

    def _fonem_(t):
        from fonemas import fonemas as _fn
        return _fn(t)

    _pov_cache = {}

    def _pov_tramos(n):
        """{id del plano POV: (nº de tramo, total, etiqueta, texto del guión, relleno, clip_s)} — `pov_voz` del spec."""
        if n in _pov_cache:
            return _pov_cache[n]
        _pov_cache[n] = _pov_tramos_(n)
        return _pov_cache[n]

    def _pov_tramos_(n):
        pv = _pov_cfg(n)
        if not pv or n not in CRE:
            return {}
        rels = spec["creativos"][str(n)].get("relleno") or {}
        out = {}
        for i, (et, tx) in enumerate(CRE[n], 1):
            pid = pv.get("planos", {}).get(et)
            if not pid:
                fallas.append(f"c{n}: el tramo [{et}] no tiene plano POV en `pov_voz.planos` — la voz no tiene dónde decirse")
                continue
            # ⛔ UN BLOQUE = UN PLANO de 8 s con SU audioline (Leandro 12-10): fonemas del audioline
            # (tramo + relleno) dentro del rango de SU clip (8 s = 112-119; 6/10 s sólo declarados).
            cs = int((pv.get("clip_s") or {}).get(et, 8))
            # Leandro 12-10: «bloques de 8s… cada plano del a-roll corresponde un bloque de guión» (Veo 3.1 genera
            # de 8 s). 6/10 s SÓLO declarados a mano: `pov_voz.clip_s_declarado: true`.
            if cs != 8 and not pv.get("clip_s_declarado"):
                fallas.append(f"c{n}: [{et}] bloque POV de {cs} s — todos los bloques `pov_voz` son de 8 s (Veo 3.1); "
                              f"6/10 s sólo con `pov_voz.clip_s_declarado: true`")
            if cs not in (6, 8, 10):
                fallas.append(f"c{n}: [{et}] clip_s={cs}: el bloque POV dura 8 s (6 o 10 sólo declarado)")
            else:
                from fonemas import fonemas as _fn, rango_clip as _rg
                lo, hi, _ = _rg(cs)
                nf = _fn(tx.strip() + _rel(rels.get(et, "")))
                if not (lo <= nf <= hi):
                    fallas.append(f"c{n}: [{et}] audioline de {nf} fonemas fuera de {lo}-{hi} para su clip de {cs} s "
                                  f"(ajustar `relleno` o `pov_voz.clip_s` en el spec)")
            if pid in out:
                fallas.append(f"c{n}: el plano {pid} lleva dos tramos de VO — un bloque = un plano con SU audioline")
            out[pid] = (i, len(CRE[n]), et, tx.strip(), rels.get(et, ""), cs)
        # ⛔ (12-10 noche, Leandro) SÓLO el A-ROLL (el POV de la madre y sus derivadas = `pov_voz.planos`) lleva
        # audioline. Todo otro plano de la pieza (mitad de abajo de un split, render 3D, insert, otro lugar)
        # es B-ROLL MUDO: se acepta, se lista aparte y su Veo conserva «No dialogue.». Un mudo no puede
        # llevar `Audioline:` (si lo trae, falla); un plano con audioline que no es de `pov_voz` no existe.
        for b in porc.get(n, []):
            if b["id"] not in out and re.search(r"Audioline:", b.get("veo") or ""):
                fallas.append(f"c{n}: el plano mudo {b['id']} trae «Audioline:» en su Veo — sólo el a-roll "
                              f"(`pov_voz.planos`) lleva voz; el b-roll mudo va con «No dialogue.»")
        return out

    def emitir_broll(n):
        """Los b-roll de la pieza n, con su estilo declarado y el bloque al que entran."""
        if not porc.get(n):
            return
        # En una pieza `pov_voz` (12-10 noche): primero los BLOQUES A-ROLL (con audioline), después el B-ROLL MUDO.
        lista_ = porc[n]
        if _pov_cfg(n):
            _aro = _pov_tramos(n)
            lista_ = ([b for b in porc[n] if b["id"] in _aro] + [b for b in porc[n] if b["id"] not in _aro])
            L.append(f"\n### B-ROLL de la pieza ({len(porc[n])}) — {len(_aro)} bloques A-ROLL con audioline + "
                     f"{len(porc[n]) - len(_aro)} b-roll MUDO\n")
        else:
            L.append(f"\n### B-ROLL de la pieza ({len(porc[n])})\n")
        for b in lista_:
            # `org` para el b-roll que es DERIVADA de otro (2026-08-14, el tier list de R42-c4):
            # cinco estados de un mismo tablero son cambio MÍNIMO sobre el primero, y decirles
            # «madre» a los cinco invita a generarlos sueltos — que es como el tablero termina
            # redibujado distinto en cada estado [[imagenes-cambio-minimo-o-total]].
            L.append(f"**▸ {b['id']} · {b['titulo']}** ({b.get('org', 'madre')}) — entra en "
                     f"{b['para'].split(' ', 1)[-1] if ' ' in b['para'] else b['para']}\n")
            # ⛔ ESTILO declarado (Leandro, 2026-08-17): la lista es CERRADA — 3D DIGITAL ·
            # 3D GOLDEN · PRODUCT · PERSONA-GOTERO. Salen el selfie orgánico, el acting
            # documental y toda escena real de ambiente, que es lo que se escribe por reflejo
            # cuando el guión nombra un lugar [[broll-cuatro-estilos-que-funcionan]].
            if b.get("estilo"):
                L.append(f"> **estilo:** {b['estilo']}\n")
            # 12-11: qué se adjunta en Flow (avatar · madre · producto · nada · <archivo>) — el doc lo convierte en
            # «adjuntá: … → renombrar «<T>c<N> B<K>»» (avatar_a_adjuntar.adjuntos_flow); sin el campo, la regla sola
            if b.get("adjuntar"):
                L.append(f"> 📎 **adjuntar:** {' + '.join(_AA._lista(b['adjuntar']))}\n")
            # 04-10 (Leandro: b-roll del banco en los docs, sin repetir, nunca en los primeros 7 s, ≤24 %):
            # el plano con un clip CONCRETO del banco no lleva prompts — `banco_para_doc.py --aplicar`.
            if b.get("banco"):
                L.append(f"> 🏦 **DEL BANCO (no se genera):** `{b['banco']}`"
                         + (f" ({b['banco_dur']} s)" if b.get("banco_dur") else "")
                         + (f" — {b['banco_desc']}" if b.get("banco_desc") else "") + "\n")
                if b.get("nota"):
                    L.append(f"> ⚠ {b['nota']}\n")
                continue
            # ⛔ PLANO POV (12-10, Leandro, R75 c3-c4): el prompt de Nanobanana arranca «ugc, POV: …» y SIN
            # «iphone shot.» («ugc, POV: close-up manos de hombre argentino 45 años … no mira a cámara,
            # sólo las manos. <lugar>, <luz de la ref>. no text.»). La derivada «Sobre «X»:» no lleva prefijo.
            nb_ = re.sub(r"^(\s*)ugc, iphone shot\. POV", r"\1ugc, POV", b["nanobanana"])
            # La plantilla es FIJA (Leandro 12-10): «ugc, POV: close-up manos de hombre argentino 45 años de pie
            # <acción>; no mira a cámara, sólo las manos. <lugar>, <luz>.» (+ «no text.» sólo sin producto Mentra).
            # Un POV con prompt propio que no arranque así FALLA (no sólo se reemplaza el prefijo).
            if (_pov_cfg(n) and not nb_.lstrip().startswith(("Sobre «", "Partí de"))
                    and (re.match(r"\s*Handheld POV", b.get("veo") or "") or re.search(r"\bPOV\b", nb_)
                         or b["id"] in _pov_tramos(n))
                    and not re.match(r"ugc, POV: close-up manos de ", nb_)):
                fallas.append(f"b-roll {b['id']}: plano POV con prompt propio que no arranca «ugc, POV: close-up manos de …» "
                              f"(plantilla fija, Leandro 12-10): «{nb_[:60]}…»")
            L.append(f"`Nanobanana Pro:` `{nb_}`\n")
            # IMAGEN fija (01-10, réplica plano a plano): sin `veo` → no se anima, no lleva línea
            # de Veo (antes se rellenaba con texto falso para que el gate de Veo no fallara).
            veo, nota = b.get("veo"), b.get("nota")
            # 06-11 (Leandro: «ahí pon la oración del guión + en azul donde se ubica el clip. eso en cada b-roll»): el
            # spec dice DÓNDE cae el clip — `"tramo": "<palabras textuales del guión>"` — y legible.py lo pinta en azul
            # dentro de su oración en el PDF (la «Función en la ref» queda en la nota, ya no se muestra).
            if b.get("tramo"):
                _pl = lambda s: " ".join(re.sub(r"[^\w]+", " ", _norm(s)).split())  # noqa: E731
                if _pl(b["tramo"]) not in _pl(" ".join(t for _, t in CRE_TODO.get(n, []))):
                    fallas.append(f"b-roll {b['id']}: su `tramo` «{b['tramo'][:60]}» no está textual en el guión de "
                                  f"c{n} — son las palabras exactas donde cae el clip")
                nota = f"Tramo: «{b['tramo']}». " + (nota or "")
            else:
                print(f"~~ b-roll {b['id']}: sin `tramo` — en el PDF no va a tener su oración con el tramo en azul")
            # ⛔ POV CON VOZ DE VEO (12-10, Leandro, R75 c3-c4): el POV del dueño (cámara = él, se ven
            # sólo sus manos) lleva en el Veo, además de la acción del b-roll, el Audioline del tramo de
            # VO + ACCENT: la voz es la del que filma, fuera de cuadro y SIN lipsync (formato de la VO
            # del dualcast: `(no-lipsync)` + `NO-TALKING NO-LIPSYNC just desde…` + cierre `NO-LIPSYNC`).
            # Spec: `"pov_voz": {"genero","edad","planos": {ETIQUETA_DEL_TRAMO: id_del_plano_POV}}`.
            if veo and b["id"] in _pov_tramos(n):
                i, N, et, tx, rl, cs = _pov_tramos(n)[b["id"]]
                g, ed = _pov_cfg(n)["genero"], _pov_cfg(n)["edad"]
                quien = _gent(g)
                pal = tx.split()
                veo = (re.sub(r"\s*No dialogue\.?\s*$", "", veo)
                       + f" Audioline: {quien} de {ed} años(no-lipsync): \"{tx}{_rel(rl)}\" {acc} "
                       f"{g} {ed} NO-TALKING NO-LIPSYNC just desde '{' '.join(pal[:2])}' hasta '{pal[-1]}'."
                       f"{CIERRE_AUDIO} {g} {ed} NO-LIPSYNC")
                nota = (f"🎙 BLOQUE {i}/{N} · [{et}] · 1 plano de {cs} s con SU audioline ({_fonem_(tx + _rel(rl))} fonemas) · "
                        f"voz de Veo (POV, sin lipsync). ") + (f"{b['split']}. " if b.get("split") else "") + (nota or "")
            elif _pov_cfg(n):
                if veo and not re.search(r"No dialogue", veo):
                    fallas.append(f"b-roll mudo {b['id']}: su Veo debe cerrar con «No dialogue.»")
                nota = ("🔇 B-ROLL MUDO · sin audioline (el audio es el del bloque a-roll de su tramo)"
                        + (f" · {b['split']}" if b.get("split") else "") + ". ") + (nota or "")
            if veo:
                L.append(f"`Veo 3.1:` `{veo}`\n")
            if nota:
                L.append(f"> ⚠ {nota}\n")
    # ⭐ `YA GENERADO:` también acá (2026-08-15, R42-c9). Estos chequeos son instrucciones de
    # ESCRITURA — «calcá los 5 turnos de VO del winner», «señalá el póster una vez» —, y una vez
    # que la pieza está filmada miden el pasado: si un bloque no se generó, su turno de VO y su
    # señalado se caen con él y no hay forma de cumplirlos sin inventar un clip que no existe.
    # Declarados, informan y dejan pasar; el arreglo es REGENERAR el clip, no editar el .md
    # [[ya-generado-el-gate-mide-el-pasado]].
    import fonemas as _F
    _filmadas = _F._ya_generados(guion_md)
    fallas = list(fallas_estilo)
    # 12-11: lo que el doc va a mandar ADJUNTAR en Flow sale del spec (`avatar`, `avatares`, b-roll `adjuntar`) →
    # tiene que estar y existir. Corta desde H75; H74 (docs-h74 armando con el spec viejo) y las R, aviso.
    try:
        import tanda_nombre as _TN
        _t = _TN.resolver(gp.parent.name)
        _corta_adj = _t.tipo in ("H", "F") and bool(_t.num) and _t.num >= _AA.CORTA_DESDE
    except Exception:  # noqa: BLE001
        _m = re.match(r"H(\d{2,3})\b", gp.parent.name, re.I)
        _corta_adj = bool(_m) and int(_m.group(1)) >= _AA.CORTA_DESDE
    for k in sorted(CRE):
        for grave, msg in _AA.revisar_spec(k, spec["creativos"][str(k)], porc.get(k, [])):
            if grave and _corta_adj:
                fallas.append(msg)
            else:
                print("~~ " + msg)
    # 12-11 (H74 c4): con ojos/cara/manos `off_screen`, la madre (o su derivada) no nombra la mirada ni pide gesticular
    for k in sorted(CRE):
        c = spec["creativos"][str(k)]
        dec = c.get("off_screen") or {}
        noms = [x[0] for x in c.get("imagenes") or []] + ([c["imagen"]] if c.get("imagen") else [])
        for nom, oc in dec.items():
            mal = _OS.validar(oc) or (None if nom in noms else "no es una imagen de la pieza (un `raw` pasa verbatim)")
            if mal:
                fallas.append(f"c{k}: off_screen «{nom}»: {mal}")
        for nom in noms:
            oc = _OS.de_imagen(c, nom)
            if oc and not _OS.validar(oc):
                fallas += [f"c{k}: off-screen «{nom}»: {p}" for p in _OS.revisar(_prompt_de(c, nom), oc, nom in dec)]
        if _EX.falla_direccion(c):     # 12-11: sólo en una RÉPLICA (`winner`), simple, una por pieza
            fallas.append(f"c{k}: {_EX.falla_direccion(c)}")
    for b in spec.get("broll", []):
        oc = b.get("off_screen")
        if oc:
            fallas += [f"b-roll {b.get('id')}: off-screen: {p}" for p in
                       ([_OS.validar(oc)] if _OS.validar(oc) else _OS.revisar(b.get("nanobanana") or "", oc))]
    if _MA.aplica(gp):       # 16-11 (H77 ad2): objeto en mano sin `manos`, 3.ª mano, suelta/flota → freno desde H78
        fallas += _MA.revisar_spec(spec)
    for k in sorted(CRE):
        c = spec["creativos"][str(k)]
        global _COLA_VIEJA, _CLIP_S, _VIEJO_10
        _COLA_VIEJA = bool(c.get("cola_silencio_vieja"))
        _CLIP_S = int(c.get("clip_s", 10))
        _VIEJO_10 = "clip_s" not in c
        L.append(f"\n---\n\n## {c['titulo']}\n")
        if c.get("nota"):
            L.append("> " + c["nota"].replace("\n", "\n> ") + "\n")
        if c.get("raw"):                                  # formato no cubierto: pasa verbatim
            L.append(c["raw"])
            continue
        # ⛔ VO SOBRE B-ROLL (12-10, R75 c3-c6): la pieza NO tiene a-roll — la voz se baja de ElevenLabs
        # en UNA lectura y en cuadro va sólo b-roll mudo (como R68 c2-c4 / R69). Antes el spec le
        # ponía `imagen`+`prompt`+`generacion` (avatar «Deposito»/«Locutor») y el doc salía con
        # bloques `[UGC, MALE, 45…] … gesticula … misma imagen exacta` + «PROMPT DE IMAGEN» de un
        # avatar que nadie ve. `"vo_sobre_broll": true` → sin imagen ni bloques Veo: sólo «EL VO»
        # (el guión verbatim, un párrafo por bloque de guión, sin relleno ni «Corte.») + el b-roll.
        if c.get("vo_sobre_broll") or c.get("pov_voz"):
            if not c.get("pov_voz"):
                L.append("### ▸ **EL VO — una sola lectura, corrida**\n")
                L.append("```")
                L.append("\n\n".join(t.strip() for _, t in CRE[k]))
                L.append("```\n")
            emitir_broll(k)       # con `pov_voz` la voz va DENTRO del Veo de cada plano POV (sin «EL VO» aparte)
            continue
        etiquetas = [e for e, _ in CRE[k]]
        # 12-11 (H74 c4, antes `post_h74.py` a mano: pasaba la pieza a `raw_file` para borrar el bloque): un bloque del
        # guión que NO se genera — tarjetas en pantalla, logo con bajada — se declara `solo_edicion`
        # {ETIQUETA: qué se hace en edición}. Sale de los bloques Veo (sin relleno ni gate de fonemas) y va como nota
        # 🎬 → «EN EDICIÓN» del doc. El guión no se toca.
        solo = c.get("solo_edicion") or {}
        for e in solo:
            if e not in etiquetas:
                fallas.append(f"c{k}: `solo_edicion` nombra [{e}] y el guión no lo tiene")
        if solo:
            CRE[k] = [(e, t) for e, t in CRE[k] if e not in solo]
        # ⛔ EL GUIÓN NO LLEVA «Corte.» ESCRITO — lo agrega este generador (2026-08-12).
        # R41 se escribió con «Corte.» en los 98 bloques y salió «… Corte. Corte.» en todos.
        # Y no fue sólo cosmético: `fonemas.py` lo estaba CONTANDO, así que cada bloque medía
        # 5 fonemas de más y con eso se calcularon la dispersión, el techo de los 8 s y el largo
        # de cada pieza. R38, R39 y R40 no lo traen en ninguno de sus 236 bloques: la convención
        # estaba, sólo que nada la verificaba.
        con_ancla = [e for e, t in CRE[k] if re.search(r"\bCorte\.?\s*$", t)]
        if con_ancla:
            fallas.append(f"c{k}: {len(con_ancla)} bloque(s) del GUIÓN ya terminan en «Corte.» "
                          f"({', '.join(con_ancla[:3])}…) — el ancla la pone este script, en el "
                          f"guión no va escrita")
        # ⛔ ACCION_FUERA: el campo `gestos` no se emite; se avisa para limpiar el spec.
        if c.get("gestos"):
            print(f"~~ c{k}: el spec trae `gestos` y se IGNORA — el bloque no lleva `Acción:`")
        sen = c.get("senalar", {})
        rel = c.get("relleno", {})
        # ⛔ CLIP DE 8 s (Leandro 26-09: «8 segundos… sí relleno… sólo si es necesario… habla muy lento»).
        # MEDIDO (cadencia_clip.py): este motor ESTIRA la voz hasta llenar el clip — 91 fonemas en 8 s
        # hablaron 7,62 s (11,9 fon/s, lento). Para ~14,6 fon/s el audioline necesita ~110 fonemas: todo
        # bloque de < 105 declara `relleno` hasta ~110 (`scripts/guion/rellenos.py`). El umbral de 80
        # del primer intento venía de un dato de OTRO motor y dejó la voz lenta.
        if c.get("generacion") == "silencio" and "clip_s" in c and k not in _filmadas:   # 10-10: 10 declarado también
            from fonemas import fonemas as _fon, rango_clip as _rc   # piso de SU clip (8 s = 112; 11 s = 154)
            _EST = _rc(c["clip_s"])
            for e, t in CRE[k]:
                _ini = str((c.get("relleno_inicio") or {}).get(e, ""))   # se mide el audioline entero,
                if _fon(re.sub(r"\b(A|VO):", " ", t) + " " + _ini) < _EST[0] and not rel.get(e):  # igual que rellenos.py
                    fallas.append(f"c{k}: [{e}] tiene {_fon(t)} fonemas en clip de 8 s y no declara "
                                  f"`relleno` en el spec (python scripts/guion/rellenos.py <guión> --aplicar)")
        for g in list(c.get("gestos", {})) + list(c.get("mapa", {})) + list(sen) + list(rel):
            if g not in etiquetas:
                fallas.append(f"c{k}: el spec nombra [{g}] y el guión no lo tiene")

        # ⛔ EL HOOK Y EL CTA LLEVAN RELLENO DESPUÉS DEL «Corte.» (Leandro, 2026-08-19).
        # El motor **no ajusta la duración del clip al texto** — medido: 134 fonemas dieron 7,33 s
        # y 86 dieron 6,20, o sea el texto creció 56 % y el clip 18 %. Un hook de 41 fonemas se
        # entrega a menos de la mitad de la cadencia natural: **no sale corto, sale ARRASTRADO**.
        # El relleno lo dice el motor (y por eso entrega el guión real a ritmo normal) y el trim
        # lo corta en el ancla, igual que ya hace `normalizar_ancla.py` con el ad-lib.
        # ⚠ Va en el SPEC, no en el guión: el guión es lo que queda en el video.
        # ⚠ Una pieza YA FILMADA no se puede arreglar: el gate mediría el pasado y quedaría en
        # rojo para siempre. Se saltea con la misma declaración que ya usa el resto del sistema
        # (`YA GENERADO:` en la sección de la pieza) — [[ya-generado-el-gate-mide-el-pasado]].
        sil = c.get("generacion") == "silencio"
        # (el dualcast en formato silencio quedó implementado el 2026-09-24 para R65-c2)
        _gen = [e for e in etiquetas if e not in solo]       # el HOOK/CTA que SE GENERA
        if _gen and k not in _YA_GENERADAS and not sil:
            for q, et in (("HOOK", _gen[0]), ("CTA", _gen[-1])):
                if et not in rel:
                    fallas.append(
                        f"c{k}: el {q} [{et}] no declara `relleno` en el spec — sin él el motor lo "
                        f"entrega arrastrado. Va texto que parafrasee lo ya dicho, hasta llegar al "
                        f"nivel de fonemas del cuerpo de la pieza (±15)")

        # ⛔ UNA IMAGEN NO SE QUEDA QUIETA 3 BLOQUES, Y `LA VÍA` NO CAE SOBRE EL CTA
        # (Leandro, 2026-08-15, sobre R43-c6: *«estos con imagen propia (no imagen 4). imagen no
        # de gotero»*). Dos fallas distintas que aparecían juntas:
        #  1. una pizarra congelada 3-4 bloques deja de explicar — el dibujo dice una cosa (las
        #     tres flechas) mientras la voz ya está en otra (la vía, el plazo);
        #  2. al amontonar los últimos bloques en el estado final, `LA VÍA` y `EL PLAZO` caían
        #     sobre la IMAGEN DEL CTA, que es la única que lleva el **gotero dibujado** — el
        #     producto aparecía en cuadro tres bloques antes de que la pieza lo nombre.
        # Estaba en 6 de las 23 series de R43+R44 y ningún gate lo veía: `sync_bloques` y
        # `qa_prompts_imagen` miran cada prompt por separado, y un prompt correcto repetido cuatro
        # veces los pasa a los dos ([[pizarra-estructura-y-dispositivo]]).
        # ⚠ ESTA GUARDA ES DE PIZARRA, NO DE AVATAR (2026-09-22, armando R64-c5). Mide «el dibujo
        # tiene que acompañar lo que se dice», y eso sólo aplica cuando las imágenes son un
        # DIBUJO que avanza. Una pieza con DOS AVATARES —el otorrino abre y la mujer sigue— usa
        # `imagenes`+`mapa` para otra cosa: cada imagen es el opening frame de SU hablante, y
        # repetirla en todos sus bloques es lo correcto, no un defecto. Se declara con
        # `"multi_avatar": true` y la guarda se saltea; el resto de los chequeos sigue igual.
        # Mismo caso (2026-09-27, R66-c4): el MISMO avatar que desde un bloque tiene un objeto en la
        # mano (lo que muestra la referencia, `scripts/verificar/objeto_en_mano.py`) es madre +
        # derivada con el prop — opening frames de un hablante, no un dibujo que avanza. Se declara
        # con `"objeto_en_mano": true`.
        mapa = {} if (c.get("multi_avatar") or c.get("objeto_en_mano")) else c.get("mapa", {})
        if mapa:
            porimg = {}
            for et, i in mapa.items():
                porimg.setdefault(i, []).append(et)
            ult = max(mapa.values())
            for i, ets in porimg.items():
                if len(ets) > 2:
                    fallas.append(f"c{k}: la imagen {i} cubre {len(ets)} bloques ({', '.join(ets)}) "
                                  f"— tope 2: el dibujo tiene que acompañar lo que se dice")
            # La imagen del CTA = la del ÚLTIMO bloque de cierre (09-10, R74-c6: OFERTA 1/3 es el
            # repaso sobre las cadenas cortadas y el gotero recién entra en OFERTA 2/3; mirar la del
            # PRIMER «OFERTA» daba falso rojo). Otro bloque de OFERTA en esa imagen no es defecto.
            cta = [e for e in mapa if "CIERRE" in e or "OFERTA" in e]
            if cta:
                otros = [e for e in porimg.get(mapa[cta[-1]], [])
                         if "CIERRE" not in e and "OFERTA" not in e]
                if otros:
                    fallas.append(f"c{k}: {', '.join(otros)} comparte(n) la imagen del CTA — ahí está "
                                  f"el gotero dibujado y el producto aparece antes de nombrarlo")
            _ = ult

        # ✅ SENALAR: uno por creativo, y la palabra tiene que estar DICHA en ese bloque.
        if len(sen) > 1:
            fallas.append(f"c{k}: `senalar` en {len(sen)} bloques — el cartel se señala UNA sola "
                          f"vez por creativo; elegí el bloque donde explica el mecanismo")
        dicho = dict(CRE[k])
        for et, pal in sen.items():
            if et in dicho and _norm(pal) not in _norm(dicho[et]):
                fallas.append(f"c{k} [{et}]: «{pal}» no está en el audioline — el gesto se ancla "
                              f"a una palabra DICHA; sin ancla el motor señala en cualquier lado")
        # ✅ ACCION: misma guarda. La etiqueta tiene que existir y la palabra estar dicha.
        for et, par in (c.get("accion") or {}).items():
            if et not in dicho:
                fallas.append(f"c{k}: `accion` sobre [{et}], que el guión no tiene")
                continue
            if _norm(par[0]) not in _norm(dicho[et]):
                fallas.append(f"c{k} [{et}]: «{par[0]}» no está en el audioline — la acción se "
                              f"ancla a una palabra DICHA; sin ancla el gesto cae en cualquier lado")
        # Amarillo: hay cartel atrás y ningún bloque lo señala. No corta —el QA dualcast puro
        # y el cartel que el guión nunca nombra son casos válidos— pero se avisa siempre.
        if not sen and not c.get("senala") and k not in _filmadas and CARTEL.search(c.get("prompt", "") or " ".join(
                p for _, _, p in c.get("imagenes", []))):
            print(f"~~ c{k}: hay cartel/lámina atrás y NINGÚN bloque lo señala — "
                  f"¿ningún bloque lo menciona, o falta el `senalar`?")

        # ⭐ PROMPT DE COMENTARIO (Leandro, 2026-08-19): *«un guión debe contener prompt/s-avatar o
        # prompts-imagen + (opcional: prompt comentario) + bloques»*. En una pieza de COMENTARIO la
        # captura que se pega en el hook es un entregable más — se generaba a ojo, fuera del doc, y
        # por eso no tenía ni versión ni veto de texto. Va ANTES de los prompts de avatar porque es
        # lo primero que se ve en pantalla [[overlays-captura-pipeline]].
        if c.get("comentario"):
            L.append(f"\n### ▸ Comentario **la captura del hook**\n")
            L.append("> Se pega con `pegar_comentario.py` sobre el hook (detecta la cara y no la "
                     "tapa). Ventana con `--desde/--hasta`; `--lateral` si centrada pisa el prop.\n")
            L.append(f"`Nanobanana Pro:` `{c['comentario']}`\n")

        if c.get("imagenes"):                             # pizarra / multi-imagen
            for nom, org, pr in c["imagenes"]:
                L.append(f"\n### ▸ Imagen **{nom}** ({org})\n\n`Nanobanana Pro:` `{pr}`\n")
            _primero_vo = True                            # `DICE:` en el primer turno de la VO (dualcast)
            for et, tx in CRE[k]:
                idx = c["mapa"].get(et, len(c["imagenes"]) - 1)
                # ⭐ UN BLOQUE CON DOS TOMAS (2026-09-24, R65-c5/c7): el `mapa` acepta una LISTA
                # de imágenes y el bloque se emite una vez por cada una. Es para el cambio de
                # plano DENTRO de un bloque que la referencia hace con la misma persona hablando
                # (vid5/vid7: el plano cerrado en B/N a mitad del hook): se genera el mismo
                # audioline con las dos imágenes y en edición se corta de una a la otra por la
                # palabra. El `escena` del bloque dice en qué palabra.
                for idx in (idx if isinstance(idx, list) else [idx]):
                    img = c["imagenes"][idx][0]
                    # ⭐ DUALCAST CON VARIAS IMÁGENES (07-10, R74-c1: el médico + la entrevistadora EN CUADRO y,
                    # desde que nombra Mentra, la derivada con el frasco). Antes el `vo` sólo se leía en la rama de
                    # UNA imagen: con `imagenes`+`mapa` el bloque salía simple, con «VO: … / A: …» crudo en el
                    # audioline y sin los «TALKING just desde…» (sync_bloques en rojo, 9 bloques).
                    if c.get("vo") and _tiene_vo(tx):
                        L.append(_cierre_no_lipsync(_cola_bloque(c, bloque_dualcast(
                            img, et, c["genero"], c["edad"], tx, acc, sen.get(et), c["vo"], _primero_vo,
                            (c.get("relleno") or {}).get(et, ""), img in (c.get("selfie") or []),
                            c.get("generacion") == "silencio", (c.get("relleno_inicio") or {}).get(et, ""))),
                            c["vo"], tx))
                        _primero_vo = False
                        continue
                    # ⛔ EN UNA PIEZA DE VARIOS AVATARES, LA VOZ ES DE QUIEN HABLA ESE BLOQUE
                    # (2026-09-22). `genero`/`edad` son del creativo, así que un hook dicho por
                    # otra persona salía con la voz del principal — en R64-c2 el hook lo dice una
                    # mujer de 30 y el cuerpo una de 48, y el clip se generaba con 48. Se declara
                    # por IMAGEN con `voces: {"NombreImagen": ["FEMALE", 30]}`.
                    gen, ed = (c.get("voces") or {}).get(img, [c["genero"], c["edad"]])
                    L.append(_cola_bloque(c, bloque_simple(img, et, gen, ed, tx, acc, sen.get(et),
                                           _hay_piz(c), (c.get("senala") or {}).get(et),
                                           (c.get("relleno") or {}).get(et, ""),
                                           (c.get("accion") or {}).get(et),
                                           img in (c.get("selfie") or []),
                                           c.get("generacion") == "silencio")))
                esc = (c.get("escena") or {}).get(et)
                if esc:
                    L.append(f"> 🎬 {esc}\n")
        else:
            L.append(f"### ▸ Imagen **{c['imagen']}** (madre) — la única del creativo\n\n"
                     f"`Nanobanana Pro:` `{c['prompt']}`\n")
            vo = c.get("vo")
            if vo:
                # El dualcast es ÚNICAMENTE mixto (Leandro, 2026-08-04 y 2026-08-07): el motor
                # da timbres casi idénticos dentro del mismo género y las dos voces se leen como
                # una sola persona. En tanda de un solo género es donde se cuela (R34, R37-c3).
                # EXCEPCIÓN DECLARADA (2026-09-24, R65-c2 la LLAMADA, pedido de Leandro): el vo
                # trae `mismo_genero` con el motivo → pasa y se imprime en cada corrida.
                if (vo["genero"] == "hombre") == (c["genero"] == "MALE") and vo.get("mismo_genero"):
                    print(f"~~ c{k}: dualcast de MISMO GÉNERO declarado — {vo['mismo_genero']}")
                elif (vo["genero"] == "hombre") == (c["genero"] == "MALE"):
                    fallas.append(f"c{k}: dualcast con las DOS voces {vo['genero']}s — "
                                  f"el dualcast es ÚNICAMENTE mixto; la VO va del género contrario")
                # ⚠ La voz en off NO está en todos los bloques: 1-2 tiradas del avatar solo
                # cada 6-7. Todo-Q&A suena mecánico y no es la cadencia del winner.
                # ⛔ QA-DUALCAST — dos palabras que no son lo mismo (Leandro, 2026-08-12):
                #   · **dualcast** es la participación de una SEGUNDA PERSONA EN UN BLOQUE — una
                #     propiedad del bloque, no un concepto de la pieza.
                #   · **QA-DUALCAST** es el CONCEPTO: la persona detrás de cámara (voz en off)
                #     pregunta y la que está en encuadre responde.
                #
                # ¿CUÁNTAS preguntas y DÓNDE? **Se calca del winner, no hay porcentaje.** Se probó
                # con una banda de 35-40 % y no existe: medido sobre los cuatro winners de cabina
                # da 3 de 8 en uno y 6 de 9 en otro. Lo que se replica es **la ubicación**: qué
                # bloques del arco llevan la pregunta en el video que se está calcando.
                #
                #   v11 → 5: HOOK · audífonos · empeorar · caro · recomendás
                #   v10 → 6: HOOK · qué · cómo · audífonos · caro · recomendás
                #   v09 → 3: HOOK · por qué lo genera · no me resigno
                #   v04 → 5
                #
                # Dos invariantes que SÍ valen en los cuatro:
                #   ✅ el PRIMER bloque lleva voz en off — el concepto se establece en el hook.
                #      (En el v11 parecía que no, pero es un artefacto de Whisper: fusionó la
                #      pregunta y la respuesta en una oración sin «?». El v10 tiene el MISMO
                #      guión y ahí se ve partido.)
                #   ✅ el ÚLTIMO bloque va SIN voz en off — el CTA lo cierra el avatar solo. La
                #      última pregunta cae 7-10 s antes del final y prepara el cierre; después
                #      no vuelve a hablar nadie.
                bl = CRE[k]
                con_vo = [e for e, t in bl if _tiene_vo(t)]
                # LA LLAMADA (`vo.canal`, R65-c2) NO es un QA: el avatar saluda y la otra punta
                # cuenta el testimonio y cierra. Los invariantes de QA-dualcast no le aplican.
                llamada = bool(vo.get("canal"))
                _pizarra_estatica(k, c, bl, fallas)
                if _hay_piz(c) and not (c.get("prompt") or c.get("imagen")):
                    faltan = [e for e, _ in bl if e not in (c.get("senala") or {})]
                    if faltan:
                        fallas.append(f"c{k}: faceless de pizarrón sin `senala` en "
                                      f"{len(faltan)} bloque(s) ({', '.join(faltan[:4])}…) — cada "
                                      f"uno nombra QUÉ señala la mano; es lo único que se mueve")
                # Con UNA sola participación no es QA-dualcast sino una pregunta suelta
                # (patrón v06: el unboxing con la pregunta en off tras el arranque) — ahí el
                # HOOK del avatar solo es correcto y calcado del winner.
                if llamada:
                    print(f"~~ c{k}: LLAMADA ({vo['canal']}) — {len(con_vo)} bloques con la otra "
                          f"punta; sin los invariantes de QA-dualcast")
                elif not _tiene_vo(bl[0][1]) and len(con_vo) > 1:
                    fallas.append(f"c{k}: QA-DUALCAST sin voz en off en el HOOK [{bl[0][0]}] — "
                                  f"el concepto se establece en el bloque 1, no a mitad de la pieza")
                if not llamada and _tiene_vo(bl[-1][1]):
                    fallas.append(f"c{k}: voz en off en el ÚLTIMO bloque [{bl[-1][0]}] — en los "
                                  f"cuatro winners el CTA lo cierra el avatar SOLO; la última "
                                  f"pregunta va un bloque antes y prepara el cierre")
                win = c.get("winner")
                if win in VO_WINNER and len(con_vo) != VO_WINNER[win] and k in _filmadas:
                    print(f"~~ c{k} **YA GENERADO**: {len(con_vo)} turnos de VO contra los "
                          f"{VO_WINNER[win]} del winner {win} — mide una pieza ya filmada, "
                          f"se corrige regenerando el clip que falta")
                elif win in VO_WINNER and len(con_vo) != VO_WINNER[win]:
                    fallas.append(f"c{k}: {len(con_vo)} participaciones de la voz en off y el "
                                  f"winner {win} tiene {VO_WINNER[win]} — la cantidad y la "
                                  f"ubicación se CALCAN del winner, no salen de un porcentaje")
                elif not win:
                    print(f"~~ c{k}: el spec no declara `winner` — no puedo verificar que las "
                          f"{len(con_vo)} participaciones de la voz en off calquen las del video base")
                # EN UN QA-DUALCAST LA VOZ DE ATRÁS ES EL PACIENTE: pregunta, o cuenta lo suyo en
                # PRIMERA persona. Si habla en segunda («Tenés el pitido hace años y nunca lo
                # consultaste», «Gastaste en audífonos») es la línea del PROFESIONAL puesta en su
                # boca, y quedan dos profesionales hablando entre sí — nadie diría eso al médico.
                # Pasó en R41-c3 y c4 al pegar el hook de la guía semanal, que viene escrito desde
                # el punto de vista del que mira, sin convertirlo a la voz del paciente.
                # Ojo: sólo vale en QA-DUALCAST. En un dualcast entre pares («apagá el ventilador
                # y vení a la mesa», R34) la segunda persona es normal y correcta.
                SEGUNDA = (r"\b(ten[ée]s|gastaste|probaste|sos|est[áa]s|vas|pod[ée]s|hac[ée]s|"
                           r"tu |tus |te )\b")
                for e, t in bl:
                    if " / A: " not in t:
                        continue
                    turno = t.split(" / A: ")[0].replace("VO:", "").strip()
                    if "?" in turno or "¿" in turno:
                        continue
                    m2 = re.search(SEGUNDA, turno, re.I)
                    if m2:
                        fallas.append(f"c{k} [{e}]: la voz en off habla en SEGUNDA persona "
                                      f"(«{m2.group(0).strip()}») sin preguntar — en un QA-DUALCAST "
                                      f"la VO es el paciente: pregunta, o cuenta lo suyo en primera "
                                      f"persona. Eso que dice es la línea del profesional")
                # …Y EL PROFESIONAL NO PUEDE CONTRADECIR EL GÉNERO DE ESA VOZ. En un dualcast
                # cruzado, si la línea del avatar le asigna género al paciente en segunda persona
                # («te sentó donde estás sentadA») y la VO está declarada hombre, el clip sale con
                # una voz masculina a la que tratan de mujer. En R41-c2 pasó exactamente eso.
                # Sólo cuenta la segunda persona: «manda señal sola» concuerda con «señal», no con
                # el paciente, y marcarlo sería un falso positivo.
                GENERA = (r"\b(est[áa]s|segu[ií]s|qued[áa]s|and[áa]s|te ve[oa]|te sent[óo]|"
                          r"te dej[óa]|te levant[áa]s|sos)\b[^.,;]{0,24}?"
                          r"\b(sentad|cansad|despiert|dormid|preocupad|sol|tranquil|convencid|"
                          r"hart|acostumbrad|resignad|dispuest)([oa])\b")
                for e, t in bl:
                    if " / A: " not in t:
                        continue
                    m3 = re.search(GENERA, t.split(" / A: ")[1], re.I)
                    if not m3:
                        continue
                    dicho = "mujer" if m3.group(3).lower() == "a" else "hombre"
                    if dicho != (vo.get("genero") or "").lower():
                        fallas.append(f"c{k} [{e}]: el avatar trata al paciente de **{dicho}** "
                                      f"(«{m3.group(0)[:40]}») y la voz en off está declarada "
                                      f"**{vo.get('genero')}** — o se cambia la línea a algo sin "
                                      f"género, o se cambia la voz")
                solos = [e for e, t in bl if not _tiene_vo(t)]
                cruce = ("Mismo género DECLARADO" if vo.get("mismo_genero")
                         else "Cruce de género obligatorio")
                L.append(f"> **{cruce}:** la VO es **{vo['genero']} "
                         f"{vo['edad']}** y **no lleva imagen** — no se ve nunca.\n")
                L.append(f"> **Tiradas del avatar solo (sin voz en off):** "
                         f"{', '.join('`[%s]`' % e for e in solos) if solos else '—'}.\n")
            primero = True
            for et, tx in CRE[k]:
                ges = sen.get(et)
                if vo:
                    L.append(_cierre_no_lipsync(_cola_bloque(c, bloque_dualcast(c["imagen"], et, c["genero"], c["edad"], tx, acc,
                                             ges, vo, primero,
                                             (c.get("relleno") or {}).get(et, ""),
                                             c["imagen"] in (c.get("selfie") or []),
                                             c.get("generacion") == "silencio",
                                             (c.get("relleno_inicio") or {}).get(et, ""))), vo, tx))
                    # `DICE:` presenta la voz en off la PRIMERA vez que suena: si el bloque
                    # de arriba fue una tirada del avatar, todavía no sonó.
                    primero = primero and not _tiene_vo(tx)
                else:
                    L.append(_cola_bloque(c, bloque_simple(c["imagen"], et, c["genero"], c["edad"], tx, acc, ges,
                                           _hay_piz(c), (c.get("senala") or {}).get(et),
                                           (c.get("relleno") or {}).get(et, ""), None,
                                           c["imagen"] in (c.get("selfie") or []),
                                           c.get("generacion") == "silencio")))
                    primero = False
                # NOTA DE ESCENA POR BLOQUE (Leandro, 2026-08-14: *«no entiendo un carajo el
                # a-roll: Mujer del ranking [LOS RUIDOS]»*). Cuando la acción visual de la pieza
                # vive en la EDICIÓN (el overlay del tier list, un inserto, un cartel), el bloque
                # generado es sólo imagen+audioline y no cuenta qué pasa en pantalla — el doc se
                # vuelve ilegible para el que genera los clips. El spec lo declara por bloque en
                # `"escena": {"ETIQUETA": "qué se ve"}` y acá se emite debajo de cada uno.
                esc = (c.get("escena") or {}).get(et)
                if esc:
                    L.append(f"> 🎬 {esc}\n")
        for et, tx in CRE_TODO[k]:                          # 12-11: `solo_edicion` → nota de EDICIÓN con su etiqueta
            if et in solo:
                L.append(f"> 🎬 **[{et}]** no se genera: {solo[et]} · guión: «{' '.join(tx.split())}»\n")

        emitir_broll(k)          # el b-roll de la pieza, al final de la pieza

    # R68-c7 (30-09): una pieza SIN guión de VO (slideshow de placas) no está en CRE pero sí
    # tiene b-roll a generar; antes ese b-roll se perdía en silencio (no se emitía en ningún lado).
    for n_sin in sorted(set(porc) - set(CRE) - {0}):
        L.append(f"\n---\n\n## c{n_sin} · pieza sin guión de voz (placas) — imágenes/clips a generar\n")
        emitir_broll(n_sin)

    huerf = porc.get(0) or []
    if huerf:
        L.append(f"\n---\n\n## B-ROLL sin pieza asignada ({len(huerf)})\n")
        L.append("> ⚠ El campo `para` de estos no empieza por `cN`, así que no se pudo repartir.\n")
        for b in huerf:
            L.append(f"**▸ {b['id']} · {b['titulo']}** — {b['para']}\n")
            L.append(f"`Nanobanana Pro:` `{b['nanobanana']}`\n")
            if b.get("veo"):
                L.append(f"`Veo 3.1:` `{b['veo']}`\n")

    for n in _parrafos(spec.get("notas_final")):
        L.append("\n" + n)

    if fallas:
        print("\n".join("!! " + f for f in fallas)); sys.exit(1)

    out = gp.with_name(re.sub(r"-\d+\.md$", "-avatar-bloques.md", gp.name))
    # ⛔ SI EL NOMBRE NO TERMINA EN `-<N>.md`, EL re.sub NO SUSTITUYE NADA y `out` queda igual a
    # la ENTRADA: el doc de bloques PISA el guión, sin un solo aviso (2026-09-22, con un guión
    # llamado `_guion-r64.md`). El guión es la fuente: perderlo obliga a rehacerlo entero.
    if out.resolve() == gp.resolve():
        print(f"!! el guión «{gp.name}» no termina en `-<N>.md`, así que la salida caería sobre "
              f"ÉL MISMO y lo borraría. Renombralo (p. ej. `mentra-r64-martes-3.md`) y repetí.")
        sys.exit(1)
    # ⛔ EN EL AUDIOLINE NO VA LA RAYA «—» (Leandro 2026-09-26: «en los audiolines no puedes poner esos
    # guiones raros… me refiero a —»). El guión queda verbatim; lo que se pega en Veo la cambia por coma
    # («7 activos —melisa, ginkgo…— pensados» → «7 activos, melisa, ginkgo…, pensados»). Sólo el texto
    # dicho entre comillas del bloque; sync_bloques compara palabras, así que no se desincroniza.
    L = [_sin_raya_en_audioline(x) for x in L]
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"OK -> {out.name} · {sum(len(v) for v in CRE.values())} bloques · "
          f"{len(CRE)} creativos · spec {spec_files[0].name}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    main(sys.argv[1])
