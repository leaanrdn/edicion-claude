# -*- coding: utf-8 -*-
"""QA TOTAL de una tanda de renovación — UN solo comando, todos los gates.

    python qa_tanda.py guiones/R32-SABADO/mentra-r32-sabado-10.md
    python qa_tanda.py guiones/<tanda>.md --fijar     # además asienta la tanda en el registro

Por qué existe: los gates estaban sueltos (`fonemas.py`, `variedad.py`) y era fácil correr uno
y olvidarse del otro — o de ninguno. Esto los corre todos juntos y **sale con código 1 si algo
no cumple**, así la tanda no se entrega a medias.

Gates que corre:
  1. RITMO     — dispersión dentro de un creativo (corta) + bloques que NO ENTRAN en un clip
                 de 8 s, o sea >112 fonemas (corta). Quedarse corto sólo informa (fonemas.py)
  2. VARIEDAD  — bases, dinámicas, pares gemelos y REGISTRO histórico    (variedad.py)
  3. LÉXICO    — palabras prohibidas y datos viejos (dosis, cura, tinnitus en hook/dolor)
  4. CONTEXTO  — el primer bloque da el MÍNIMO de contexto: se entiende de qué habla.
                 Las tres patas del ángulo (síntoma · situación · salida) informan, no cortan
  5. REPETICIÓN— oraciones-fórmula calcadas entre creativos (n-gramas de 6 palabras).
                 El CTA genérico de los winners está exento, igual que la dosis (FIJAS)
  6. ESTRUCTURA— Matriz con columna Dinámica, CTA por creativo, y que los hooks de la
                 Matriz no hayan quedado viejos respecto de los bloques
"""
import argparse, importlib.util, re, subprocess, sys, unicodedata
from collections import Counter, defaultdict
from pathlib import Path


def _cargar_fonemas():
    """El contador se IMPORTA de fonemas.py, no se reimplementa: dos parsers que miden lo mismo
    se separan solos y el gate termina midiendo otra cosa que el generador ([[gate-y-generador-no-
    comparten-parser]])."""
    ruta = Path(__file__).with_name("fonemas.py")
    spec = importlib.util.spec_from_file_location("_fon_qa", ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.fonemas


_fonemas = _cargar_fonemas()

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).parent


# ---------------------------------------------------------------- utilidades
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def bloques(md_path):
    """[(creativo, etiqueta, texto)] de la PARTE 1 — mismo criterio que fonemas.py."""
    md = Path(md_path).read_text(encoding="utf-8")
    ini = md.find("# PARTE 1")
    fin = md.find("# PARTE 2")
    tramo = md[ini if ini >= 0 else 0: fin if fin > 0 else len(md)]
    out, cre = [], 0
    for linea in tramo.splitlines():
        m = re.match(r"^##\s*(\d+)\s*[·.]", linea)
        if m:
            cre = int(m.group(1))
            continue
        b = re.match(r"^`\[([^\]]+)\]`\s*(.+)$", linea.strip())
        if b and cre:
            out.append((cre, b.group(1).strip(), b.group(2).strip()))
    return out


def corre(script, args):
    r = subprocess.run([sys.executable, str(RAIZ / script), *args],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


# ---------------------------------------------------------------- gate 3: léxico
# (patrón, por qué está mal, dónde aplica: None = en todos los bloques)
# Un bloque que NIEGA la promesa ("no se cura, se reduce") está haciendo lo contrario de
# prometer cura — la desarma. Si el texto trae uno de estos, el patrón de cura no cuenta.
DESARMA_CURA = re.compile(r"no se cura|no cura|no te (?:lo )?cura|nadie te (?:lo )?cura", re.I)

PROHIBIDO = [
    (r"\bzumban?\b|\bzumbaba\b|\bzumbar\b", "verbo 'zumbar' — no se usa así en rioplatense (el sustantivo 'zumbido' SÍ va)", None),
    # 2026-08-13 (Leandro): «riego» no se dice — no es claro para el que escucha. Va «sangre» /
    # «le llega menos sangre». Tampoco se dibuja como rótulo.
    (r"\briego\b", "«riego» no se dice (2026-08-13): no es claro — va «sangre» / «le llega menos sangre»", None),
    # ⛔ LA CANTIDAD DE GOTAS NO VA EN NINGÚN GUIÓN (Leandro, 2026-08-13): *«siempre en los
    # guiones, eliminar la cantidad de gotas»*. Hasta hoy la regla era la contraria —la dosis
    # textual «30 gotas, 15 a la mañana y 15 a la noche» era obligatoria y estaba EXENTA de los
    # dos gates de n-gramas— así que este patrón invierte el gate: ahora corta cualquier
    # posología dicha, vieja o nueva. La posología vive en la etiqueta y en la landing, no en la
    # boca del avatar; el VO ya no dice precios y ahora tampoco cuenta gotas.
    # ✅ LO QUE SIGUE VALIENDO es la VÍA: «abajo de la lengua», «sublingual», «en gotas» — eso es
    # mecanismo (entra directo a la sangre sin frenarse en el estómago), no dosis.
    (r"\b(una|dos|tres|cuatro|cinco|diez|quince|veinte|treinta|\d+)\s+gotas?\b",
     "CANTIDAD DE GOTAS — la posología no va en el guión; dejá la vía («abajo de la lengua»)", None),
    (r"\bquince a la (ma[ñn]ana|noche)\b|\bgotas por d[ií]a\b",
     "posología dicha — no va en el guión (vive en la etiqueta y en la landing)", None),
    (r"\buna\s+(sola\s+)?vez\s+al\s+d[ií]a\b", "posología dicha — no va en el guión", None),
    (r"de un tir[oó]n", "va «dormir enseguida / dormir rápido» — cambia la promesa", None),
    (r"corta de ra[ií]z|cortamos de ra[ií]z", "suena a promesa de cura — va «va derecho al lugar» / «no lo tapa»", None),
    (r"\b(cura|curar|curarte|te cura|se cura|elimina el|desaparece el|nunca m[aá]s el)\b", "promesa de cura", None),
    # ⛔ RETENCIÓN-BAIT (Leandro, 2026-08-12): *«elimina las oraciones que invitan a quedarte en
    # el video. por ejemplo "sentate que.."»*. Una oración que pide TIEMPO o POSTURA en vez de
    # decir algo es una oración que no informa: le avisa al que mira que lo bueno todavía no
    # empezó. El winner v09 y el v17 las traen —*«a ver, sentate acá que te lo muestro»*,
    # *«prestá mucha atención a estos 7 vasos»*— y **no se calcan**: es de las pocas cosas del
    # winner que se sacan.
    #
    # OJO con lo que NO es bait, y por eso el patrón es angosto:
    #  · «Mirá esta curva» / «Fijate cuál de estos casos es el tuyo» → hay REFERENTE en cuadro o
    #    una instrucción concreta; eso es deíctico, no pedido de atención [[deictico-referente-en-cuadro]].
    #  · «ninguno te sentó donde estás sentada» → afirma lo que los otros no hicieron.
    # Por eso se piden los imperativos de segunda persona, no la raíz suelta.
    (r"\bd(a|á)me\s+(treinta|30)\s+segundos|\bqued(a|á)te\b|escuch(a|á)me dos minutos"
     r"|\bsent(a|á)te\b|\bsi(e|é)ntate\b|\bpar(a|á)\s+un\s+(segundo|minuto)\b"
     r"|prest(a|á)\s+(mucha\s+|much(a|í)sima\s+)?atenci[oó]n|presten\s+atenci[oó]n"
     r"|\bmir(a|á)\s+(esto|bien)\b|atenci[oó]n\s+a\s+esto|\bescuch(a|á)\s+bien\b"
     r"|no\s+te\s+vayas|hasta\s+el\s+final|antes\s+de\s+que\s+sigas",
     "RETENCIÓN-BAIT: la oración pide tiempo o postura en vez de decir algo — el que mira "
     "escucha «lo bueno todavía no empezó». Decí la cosa y listo", None),
    # ⛔ LA FRASE DE ANUNCIO (Leandro, 2026-08-15): *«"Vení que te lo muestro en esta pantalla" es
    # pésimo, no da nada de valor, es una pérdida de tiempo para el espectador»*. Es el primo del
    # bait de arriba y se cuela por otro lado: no pide tiempo ni postura —suena servicial—, pero
    # gasta el tramo más caro de la pieza PROMETIENDO contenido en vez de entregarlo. El que mira
    # no se queda por la promesa de una explicación: se queda porque ya recibió algo.
    # La cola del hook lleva EL DATO, no el anuncio del dato:
    #   ✗ «...aunque nadie te los haya juntado. Te muestro dónde se cruzan.»
    #   ✓ «...aunque te los atiendan tres médicos distintos y ninguno hable con el otro.»
    # Aparece sobre todo cuando la pieza tiene un prop que explica (pizarra, pantalla, vasos): el
    # reflejo es presentar el prop. No hace falta — el prop está en cuadro y se usa solo.
    # NO es anuncio el deíctico con referente («Mirá esta curva», «dá vuelta este frasco»): eso
    # manda a mirar algo que YA está [[deictico-referente-en-cuadro]].
    (r"\b(te|les)\s+(lo\s+|las\s+|los\s+)?(muestro|explico|dibujo|cuento|resumo|ense[ñn]o)\b"
     r"|\bven(i|í)\s+que\s+te\b|\bd(e|é)jame\s+que\s+te\b"
     r"|\b(ahora|ya)\s+te\s+(cuento|explico|muestro|digo)\b"
     r"|\bte\s+voy\s+a\s+(contar|explicar|mostrar|dibujar)\b"
     r"|\bvas\s+a\s+ver\s+por\s+qu[eé]\b|\bmir(a|á)\s+lo\s+que\s+(pasa|queda|hace)\s+si\b"
     # ⚠ 2026-08-17: la variante de AUTORIDAD. «Y lo primero que digo siempre: …» presenta al que
     # habla en vez de decir lo que sabe — mismo gasto, mismo lugar caro. No aparece en ninguna
     # de las 27 tandas entregadas: entró escribiendo R45, así que se corta antes de que se copie.
     r"|\blo\s+(primero|primer[ao])\s+que\s+(te\s+)?(digo|aclaro|explico|pregunto)\b"
     r"|\blo\s+que\s+siempre\s+(digo|aclaro|repito)\b"
     r"|\balgo\s+que\s+siempre\s+(digo|aclaro)\b",
     "FRASE DE ANUNCIO: el bloque promete decir algo en vez de decirlo — no da valor y gasta el "
     "tramo más caro. Poné EL DATO que ibas a anunciar (el prop ya está en cuadro)", None),
    # ⚠ 2026-08-17: sale «HOOK» de la lista. La regla nueva de Leandro obliga a nombrar el problema
    # en los primeros 3 s y **«tinnitus» es una de las palabras válidas** —los dos ganadores la
    # dicen en la palabra 2, y es la que el que lo tiene busca—. En el DOLOR y en el cuerpo la
    # regla vieja sigue intacta: ahí la gente no entiende la palabra. Sin este ajuste, cada hook
    # correcto necesitaba un `LÉXICO DECLARADO`, y una excepción que hay que declarar siempre no
    # es una excepción: es la regla mal escrita.
    (r"\btinnitus\b", "en el DOLOR va «el pitido» / «el zumbido en el oído» (en el HOOK sí vale)",
     ("DOLOR",)),
    # ⛔ EL DISCLAIMER (Leandro, 2026-08-09): *«lo que es NO ASEGURAR LA SOLUCIÓN es pésimo»*.
    # No prometer cura NO es negar el resultado. «No prometo que desaparezca», «no sería
    # honesto», «no fue mágico» le dicen al que está por comprar que quizá no funcione — es la
    # pieza saboteándose sola con cara de honestidad. El resultado se AFIRMA con los verbos
    # permitidos: baja · se achica · pasa a segundo plano · vuelve a dormir · queda atrás.
    (r"no prometo|no (?:te |les )?(?:puedo )?(?:digo|dije|voy a decir) que|no ser[ií]a honesto"
     r"|ser[ií]a mentir|no fue m[aá]gico|no es magia|no esper(?:es|e|en) milagros"
     r"|no te lo voy a negar|no te voy a mentir|no te aseguro|milagros no",
     "DISCLAIMER: no asegurar la solución es peor que no decir nada — el resultado se AFIRMA "
     "(baja · se achica · pasa a segundo plano), sin prometer cura", None),
    # «no se fue / no desaparece» dicho DEL RESULTADO es lo mismo. Se salva cuando habla de que
    # no se va SOLO —«esto solo no se va a ir»—, que es urgencia y empuja a comprar.
    (r"(?<!solo )(?<!sola )no se (?:fue|va a ir|va solo)|no desaparec\w*|no se le va",
     "DISCLAIMER sobre el resultado — se afirma que BAJA. (Si querés decir que no se va SOLO, "
     "escribilo con «solo»: «esto solo no se va a ir» es urgencia, no disclaimer)", None),
    # ⛔ LA DUDA, que es el disclaimer disfrazado de modestia (Leandro, 2026-08-20, sobre el
    # c6 de la tanda FRÍO: *«estás transmitiendo inseguridad; NO LO HAGAS»*). Las dos reglas de
    # arriba atrapaban la NEGACIÓN explícita —«no prometo», «no fue mágico»— y dejaban pasar la
    # forma dubitativa, que dice exactamente lo mismo y suena todavía más honesta:
    # *«Todavía no sé si a mí me va a resolver todo»* y *«tampoco promete arreglarlo en una
    # semana»*. El que está por comprar escucha **quizá no funcione**, que es lo único que no
    # puede escuchar en el bloque donde la pieza tiene que empujar.
    # ⚠ La tilde de «sé» es OBLIGATORIA en el patrón: sin ella marcaba «un público que todavía
    # no SE reconoce enfermo» y «todavía no SE instaló» —los dos reflexivos, los dos correctos—,
    # y un gate que grita seguido enseña a ignorarlo. Medido sobre el corpus entero: con la tilde
    # quedan 4 apariciones reales en 3 archivos.
    (r"todav[ií]a no sé|no sé si .{0,40}(?:va a|funcion|sirv|resuelv|ayud|result)"
     r"|(?:tampoco |no )promete|no puedo asegurar|no (?:te |les )?garantiz\w+"
     r"|habr[aá] que ver|en el mejor de los casos",
     "DUDA sobre el resultado — es el disclaimer en versión modesta y dice lo mismo: «quizá no "
     "funcione». El resultado se AFIRMA (bajó · se achicó · pasó a segundo plano)", None),
]


LEXICO_DECLARADO = re.compile(r"^\s*>?\s*\**LÉXICO DECLARADO\**:\s*(.+)$", re.M)


def _lexico_declarado(md_path):
    """{n: motivo} de las secciones que usan a propósito una palabra que el gate prohíbe.

    ⛔ Nació con R43-c10 (2026-08-15): Leandro pidió **«tinnitus» en el HOOK de esa sola pieza**,
    contra la regla de la casa (en HOOK y DOLOR va «el pitido» / «el zumbido en el oído», porque
    la gente no entiende la palabra). El motivo es del formato: **es un BOF de oferta visible** —
    le habla al que YA nos vio, que a esta altura aprendió la palabra y la busca. Sin un mecanismo
    de excepción quedaba un rojo que se sabía que se iba a ignorar, y **un rojo que se ignora
    entrena a ignorar los rojos** (mismo criterio que `LISTA DECLARADA` y `EXCEPCIÓN DECLARADA`).
    Se imprime en cada corrida, así que la desviación queda a la vista y no se hereda por
    descuido a la tanda siguiente.
    """
    out = {}
    if not md_path:
        return out
    t = Path(md_path).read_text(encoding="utf-8")
    for sec in re.split(r"^## ", t, flags=re.M)[1:]:
        m = re.match(r"(\d+)\s*·", sec)
        d = LEXICO_DECLARADO.search(sec)
        if m and d:
            out[int(m.group(1))] = d.group(1).strip()
    return out


CONTEXTO_VISUAL = re.compile(r"^\s*>?\s*\**CONTEXTO VISUAL\**\s*:\s*(.+)$", re.M)


def _contexto_visual(md_path):
    """{n: qué se ve} de las piezas que comunican el problema POR EL CUADRO.

    ⛔ Leandro, 2026-08-19: *«si no se dice explícitamente el problema/ángulo, es fundamental
    transmitirlo VISUALMENTE… obligatorio comunicarlo explícitamente en el guión y/o visual»*.
    Son **dos canales** y el problema tiene que estar en al menos uno, **explícito**: un deíctico
    («ese ruido») no cuenta en ninguno. Cuando la pieza lo resuelve por el cuadro —el cartel, la
    card del comentario, el prop, el gráfico— lo declara acá y el gate deja pasar el deíctico,
    imprimiendo qué se ve. Si no está declarado, el hook tiene que decirlo.
    """
    out = {}
    if not md_path:
        return out
    t = Path(md_path).read_text(encoding="utf-8")
    for sec in re.split(r"^## ", t, flags=re.M)[1:]:
        m = re.match(r"(\d+)\s*·", sec)
        d = CONTEXTO_VISUAL.search(sec)
        if m and d:
            out[int(m.group(1))] = d.group(1).strip()
    return out


def gate_lexico(bl, declarados=None):
    declarados = declarados or {}
    fallas = []
    for cre, et, tx in bl:
        if cre in declarados:
            continue
        _es_hook = "HOOK" in et.upper() or bool(
            re.match(r"RONDA (UNO|1)\s*[·.]\s*A", et.upper()))
        for pat, motivo, ambito in PROHIBIDO:
            if ambito and not any(a in et.upper() for a in ambito):
                continue
            # con las reglas de hook dormidas, BAIT y FRASE DE ANUNCIO no cortan DENTRO del
            # hook; en el cuerpo siguen cortando igual.
            if (REGLAS_HOOK_DORMIDAS and _es_hook
                    and ("RETENCIÓN-BAIT" in motivo or "FRASE DE ANUNCIO" in motivo)):
                continue
            m = re.search(pat, tx, re.I)
            if not m:
                continue
            if motivo == "promesa de cura" and DESARMA_CURA.search(tx):
                continue        # el bloque niega la cura, no la promete
            fallas.append(f"c{cre} [{et}] «{m.group(0)}» → {motivo}")
    return fallas


# ------------------------------------------------- gate 3.bis: CONTEXTO en el HOOK
#
# ⚠ RELAJADO EL 2026-08-13 (Leandro, con el banco de hooks virales en la mano): *«si hay
# condiciones que te había dado previamente para hooks, y van en contra de muchos de estos
# hooks, quiero que remuevas/modifiques las condiciones porque estos hooks sí son virales
# (eso sí, hay que dar un mínimo de contexto en el primer bloque)»*.
#
# Lo que este gate corta ahora es UNA sola cosa, la que Leandro dejó explícita:
#   ✅ EL MÍNIMO DE CONTEXTO — el primer bloque tiene que dejar claro DE QUÉ HABLA.
#      Da igual en qué oración: si en todo el bloque no hay ni síntoma ni salida, va en rojo.
#      Ese es el caso original («en c3 ni te enteras de nada») y sigue siendo el único que se
#      puede afirmar sin leer la pieza.
#
# Lo que DEJÓ de cortar (y por qué):
#   ✗ «el síntoma tiene que estar en la PRIMERA oración» (regla del 2026-08-09) — pasa a
#     AMARILLO. Media docena de construcciones virales del banco demoran el tema a propósito
#     («Hace tres años…, hoy…», «No sos el único. Yo también lo escucho»), y ese retardo ES el
#     gancho. Cortarlas era prohibir la familia entera.
#   ✗ «las TRES patas» (síntoma · situación · salida) — nunca cortó salvo el caso de arriba, y
#     ahora queda declarado como lo que es: **señal, no requisito**. Sigue siendo la forma que
#     mejor rinde cuando el molde la admite, y por eso se informa.
#
# Las tres patas, para leer los amarillos:
#   1 SÍNTOMA  · el pitido nombrado, que se entienda de qué habla
#   2 SITUACIÓN· el anclaje concreto (cuándo pasa, hace cuánto, qué te impide)
#   3 SALIDA   · el giro: que exista algo que hacer. NO es vender —el producto sigue sin
#                presentarse—, es el «hasta que entendí…», el «no era lo que me dijeron»,
#                el «taparlo no lo apaga».
# El rojo se cuela sobre todo en los dualcast, donde la pregunta abre un tema («¿ya puede
# aparecer?», «¿qué no se dice en tu rubro?») sin decir nunca de qué habla.
# El síntoma se nombra de más de una forma, y en esta cuenta el DOLOR también entra por sus
# consecuencias — «repetime», «el volumen al máximo», «no sigo una charla» dicen de qué se habla
# igual que «el pitido». Calibrado contra los 39 hooks de R34-R37: lo que tiene que quedar en
# rojo es el hook que no dice NADA («¿A los treinta y cinco ya puede aparecer?»), no el que lo
# dice con otras palabras.
SINTOMA = re.compile(r"pitido|zumbido|silbido|chillido|\bruido\b|pit(a|ea)\b|suena adentro"
                     # ⚠ 2026-08-17: la familia de SONIDOS con la que la gente lo cuenta. Faltaba,
                     # y por eso el gate marcaba en rojo los dos hooks de grillos y el del mar —
                     # que son el ángulo ⭐ de la llamada del 16-08 y el que trajo las 247 mil
                     # vistas. Un vocabulario viejo convierte al gate en un rojo falso.
                     r"|\bgrillos?\b|chicharra|cigarra|caracola|campanit|ac[uú]fen|siseo"
                     r"|\bel mar\b|\bzumb(a|an)\b"
                     r"|me suena el o[ií]do|tinnitus|\bo[ií]dos?\b|repetime|repet[ií]|sordera"
                     r"|no (te )?escuch|escucho mal|volumen (al )?m[aá]ximo|subo el volumen"
                     r"|no sigo una charla|audi[fó]ono|auricular|dormir(me)?|duermo|insomnio", re.I)
ANCLA = re.compile(r"\bnoches?\b|\bd[ií]as?\b|\bmeses?\b|\ba[ñn]os?\b|\bsemanas?\b|\bhoras?\b"
                   r"|\bminutos?\b|\bdorm(ir|í|is|imos)|\bduerm|\bhace \w+ que\b|\btodas? las\b"
                   r"|\bcada\b|\bsiempre\b|\bnunca\b|\bdesde\b|\bcuando\b|\bapenas\b"
                   # la edad DICHA es el anclaje de esta cuenta, con o sin la palabra «años»
                   r"|\b(treinta|cuarenta|cincuenta|sesenta|setenta)\b", re.I)
# La SALIDA es el giro, no la venta: producto nombrado, conector de vuelta de tuerca,
# negación de lo que le habían dicho, o verbo de haber encontrado por dónde.
SALIDA = re.compile(
    r"\bgotero\b|\bmentra\b|\bgotas\b"                                  # el producto, si aparece
    r"|hasta que|resulta que|hasta el d[ií]a|as[ií] que|y ahora\b|reci[eé]n ahora|al final\b"
    r"|no era\b|no es la edad|no se va solo|no lo apaga|no alcanza|casi nunca|no ten[ií]a nada"
    r"|entend[ií]|encontr[eé]|prob[eé]|emp(ec[eé]|ez[aá])|resolv|acompa[ñn]|hay que\b"
    r"|responde mejor|mejor responde|no va a ser igual|tuve que\b"
    # las construcciones que también son salida y el detector marcaba en amarillo de más
    # (R39: seis de ocho amarillos eran esto, no hooks rotos)
    r"|\bvolv[ií]\w*\b|la excepci[oó]n|ya no es la regla|no es un diagn[oó]stico"
    r"|primero mir[aá]|antes de resignar|lo peor que pod[eé]s hacer|nunca (tapes|hagas)"
    r"|al rev[eé]s\b|baj[oó]\b|se achic|segundo plano|dej[oó] de\b", re.I)


# El síntoma en la PRIMERA ORACIÓN — regla del 2026-08-09, **degradada a amarillo el
# 2026-08-13**. El argumento original sigue siendo cierto y por eso se informa: en el scroll la
# segunda oración llega tarde, así que cuando el molde admite el síntoma adelante, adelante va.
# Lo que dejó de valer es la parte absoluta: hay familias virales que **demoran el tema a
# propósito** y el retardo es el gancho. Vocabulario DURO —el síntoma dicho— y no la familia de
# consecuencias («dormir», «auriculares»), que sirve para el resto del bloque pero no dice el
# tema: «Mi mujer volvió a dormir de noche» no te cuenta que esto es sobre el pitido.
SINTOMA_DURO = re.compile(r"pitido|zumbido|silbido|chillido|\bruido\b|\bo[ií]dos?\b|sordera"
                          r"|\bgrillos?\b|chicharra|cigarra|caracola|ac[uú]fen|siseo|\bel mar\b"
                          r"|tinnitus|pit(a|ea)\b|suena adentro", re.I)


# ─────────────────────────────────────────────────────────────────────────────────────────────
# EL PROBLEMA SE NOMBRA EN LOS PRIMEROS 3 SEGUNDOS (Leandro, 2026-08-17)
#
#   «obligatorio nombrar en el hook (primeros 3 segundos = 35 fonemas) "tinnitus", "zumbido",
#    "tinnitus crónico", "pitido", "grillo", etc.»
#
# Es la conclusión de la llamada del 16-08 puesta en duro. Los dos ganadores —el reel orgánico de
# 247 mil vistas y el winner v11— nombran el problema en la palabra 2, y es LO único que comparten.
# Hasta acá eso vivía como consejo («el hook nombra el problema en la primera frase») y por eso se
# incumplía sin que nada avisara: la ventana real no es «la primera oración» sino **el tiempo que
# el dedo tarda en decidir**, ~3 s, que a 14,6 fonemas/s son 35 fonemas.
#
# ⚠ Esto RELAJA, sólo en el hook, la regla de decir «el pitido» y nunca «tinnitus»: en el HOOK vale
# cualquiera de los nombres, «tinnitus» incluido —el que lo tiene ya escuchó la palabra del médico
# y es la que busca—. En el DOLOR y en el cuerpo la regla vieja sigue intacta.
#
# Dos familias:
#   · DIRECTO   — el nombre del síntoma o el sonido con el que la gente lo cuenta. Alcanza solo.
#   · INDIRECTO — el genérico («ruido», «sonido», «el mar»). Vale SI en la misma ventana está el
#                 ancla que lo vuelve este problema y no el ruido del vecino: el oído, la cabeza,
#                 o que no lo escucha nadie más.
# ⚠ VOCABULARIO CERRADO (Leandro, 2026-08-17, segunda pasada): *«no me gusta "mar". grillos
# únicamente en 3, ponlo. el resto que sea tinnitus, tinnitus crónico, zumbido, pitido.»*
# Se fueron **el mar, la caracola, la chicharra, la cigarra, la campanita, el chillido y el
# acúfeno**: la lista de palabras que abren un ad no es la lista de sinónimos correctos, es la
# lista corta de las que la gente reconoce sin pensar. **«silbido» sí entra** (Leandro, misma
# conversación). Quedan cuatro nombres + silbido, y grillos con cupo.
PROBLEMA_DIRECTO = re.compile(
    r"tinnitus|zumbid|pitido|silbido|\bruido\b|\bpit(a|ea|an|ean)\b|\bzumb(a|an)\b", re.I)
# Grillos va aparte porque **tiene tope**: es un ángulo, no la palabra por default de la tanda.
PROBLEMA_GRILLOS = re.compile(r"\bgrillos?\b", re.I)
MAX_GRILLOS = 3
# El genérico vale sólo con su ancla en la MISMA ventana. ⚠ «ruido» pasó a DIRECTO por orden de
# Leandro (misma conversación), así que ya no necesita ancla para PASAR — pero se sigue mirando:
# «un ruido» a secas puede ser el del vecino, y sin el oído cerca el hook pierde puntería. Cuando
# aparece solo, el gate lo saca en AMARILLO en vez de cortar.
PROBLEMA_INDIRECTO = re.compile(r"\bsonido\b|\bsuena\b", re.I)
PROBLEMA_FLOJO = re.compile(r"\bruidos?\b|\bsonidos?\b", re.I)
# ⛔ EL PROBLEMA SE COMUNICA EXPLÍCITAMENTE — dicho, visto, o las dos (Leandro, 2026-08-19).
# Un DEÍCTICO no nombra nada: «ese ruido», «eso que escuchás», «esto» sólo funcionan si el que
# mira ya sabe de qué se habla — y el frío inconsciente no lo sabe. Si el hook los usa, el
# problema tiene que estar **en el cuadro** (cartel, card de comentario, prop, gráfico) y la
# pieza lo DECLARA con `CONTEXTO VISUAL:` en su sección.
DEICTICO_VACIO = re.compile(
    r"\b(ese|esa|eso|este|esta|esto|aquel)\s+(ruidit\w+|ruidos?|sonidos?|pitidos?|zumbidos?"
    r"|silbidos?|problema|tema)\b|\beso que (escuch|te suena|oís)", re.I)
PROBLEMA_ANCLA = re.compile(
    r"\bo[ií]dos?\b|\boreja|\bcabeza\b|ah[ií] adentro|adentro\b|nadie m[aá]s|s[oó]lo vos|solo vos"
    r"|que no est[aá]|no hay ning|no est[aá] sonando|nadie escucha|vos no escuch", re.I)

# 3 s reales de VO: 14,6 fonemas/s (FON_POR_SEG de fonemas.py) × 3 = ~44. Se toma **35** a
# propósito, con margen: el motor entrega el arranque un poco más lento que el promedio del clip.
# ══════════════════════════════════════════════════════════════════════════════════════
# ⛔ LAS REGLAS DE HOOK ESTAN DORMIDAS (Leandro, 2026-08-19: «las reglas de hook dejalas
#    dormidas hasta nuevo aviso»).
#
# NO SE BORRA NADA: el gate sigue midiendo igual y sigue imprimiendo TODO lo que encuentra
# — pero como INFORMACION, no como rojo, y con un cartel arriba que dice que estan dormidas.
#   · un hook que rinde no se poda para dar un numero [[priorizar-el-hook-es-mantenerlo]];
#   · la medicion no se pierde, que es lo que sirve si despues hay que buscar por que cayo
#     el CTR de una pieza;
#   · y no queda un rojo que se sabe que se va a ignorar — que es lo que entrena a ignorar
#     los rojos, la razon por la que existen `EXCEPCION DECLARADA` y `LEXICO DECLARADO`.
#
# Para despertarlas: poner False aca, o `--hooks-despiertas` en la corrida.
# QUE DUERME: el problema en 35 fonemas · el deictico vacio · la primera oracion en 39 · el
# minimo de contexto · el comentario en la 1a oracion · el cupo de grillos · y el
# RETENCION-BAIT y la FRASE DE ANUNCIO **solo dentro del bloque de HOOK** (en el cuerpo
# siguen cortando).
# ⚠ La que conviene mirar aparte es `presupone_consciencia`: esa no es una regla de forma
# del hook — decide A QUIEN LE MUESTRA META la pieza, porque el creativo ES el targeting
# [[meta-el-creativo-es-el-targeting]]. Duerme con las otras porque la orden fue «las reglas
# de hook», pero su costo no es editorial: es de plata.
# ══════════════════════════════════════════════════════════════════════════════════════
REGLAS_HOOK_DORMIDAS = True

FON_VENTANA_HOOK = 35

# ⛔ LA PRIMERA ORACIÓN DEL HOOK NO PASA DE 39 FONEMAS (Leandro, 2026-08-17)
#
# Es el gemelo del de arriba y no lo reemplaza: aquél dice **qué** tiene que estar en los primeros
# 3 s; éste dice que **la oración entera** tiene que caber ahí. Sale de medir el banco viral: los
# **20 hooks traducidos entran los 20** (12-39 fonemas, mediana 29) y de los 89 crudos entran 86.
# Los virales no son cortos por casualidad — una primera oración que dura más de 3 s ya gastó la
# ventana de decisión antes de terminar de plantear.
#
# ⚠ Medido sobre lo entregado: **88 de 203 hooks (43 %) se pasan**, y el promedio empeoró con las
# últimas tandas (R43 7/10 · R44 7/10 · R45 8/10) — la primera oración se fue estirando con
# cláusulas de matiz, que es exactamente lo que hay que cortar.
FON_PRIMERA_ORACION = 39


def _ventana_hook(tx, tope=FON_VENTANA_HOOK):
    """Lo que se alcanza a escuchar en los primeros ~3 s. Palabra entera, nunca cortada."""
    tx = re.sub(r"^\s*(VO|A)\s*:\s*", "", tx)
    acc = ""
    for w in tx.split():
        cand = (acc + " " + w).strip()
        if _fonemas(cand) > tope:
            break
        acc = cand
    return acc or " ".join(tx.split()[:5])


def nombra_el_problema(tx):
    """(ok, ventana, con_grillos) — ¿el problema está dicho dentro de los primeros 35 fonemas?

    ⚠ Que la palabra ESTÉ no alcanza: si viene con demostrativo («ese ruido») el hook señala algo
    que el espectador todavía no tiene. Eso lo corta aparte el CORTE 1.bis con `DEICTICO_VACIO`,
    que da un mensaje propio y admite la salida por `CONTEXTO VISUAL:`.
    """
    win = _ventana_hook(tx)
    grillos = bool(PROBLEMA_GRILLOS.search(win))
    ok = grillos or bool(PROBLEMA_DIRECTO.search(win)) or bool(
        PROBLEMA_INDIRECTO.search(win) and PROBLEMA_ANCLA.search(win))
    return ok, win, grillos


# ─────────────────────────────────────────────────────────────────────────────────────────────
# EL COMENTARIO SE NOMBRA EN LA PRIMERA ORACIÓN (Leandro, 2026-08-17)
#
#   «los guiones con COMENTARIO, se debe nombrar el comentario (o hacer referencia al comentario,
#    por ej "me habló este cliente con tinnitus") desde la primera oración»
#
# El hook de comentario respondido es de los formatos más robados del rubro (4 de 11 en el corpus
# de competencia; el winner 22/7 de la cuenta es uno). Lo que lo hace funcionar es que **la pieza
# no arranca vendiendo: arranca contestándole a alguien** — y eso sólo pasa si el que mira sabe,
# desde la primera oración, que hay un tercero preguntando. Si la referencia llega en el bloque 2,
# los primeros segundos son un talking-head más y el formato se pierde justo donde se decide.
#
# Es el gemelo de la regla de los 3 s: una dice QUÉ problema, ésta dice DE QUIÉN es la pregunta.
COMENTARIO_FORMATO = re.compile(
    r"comentario|rese[ñn]a|captura de pantalla|responde (los )?mensajes|le[eí] los mensajes"
    r"|nos escriben|me escriben|caja de mensajes|dm\b", re.I)
COMENTARIO_REFERENCIA = re.compile(
    r"me (escribi[oó]|habl[oó]|pregunt[oó]|lleg[oó])|nos (escribi[oó]|escriben|preguntan)"
    r"|me escriben|me preguntan|este (comentario|mensaje|cliente|se[ñn]or|caso)"
    r"|esta (rese[ñn]a|clienta|se[ñn]ora|pregunta|consulta)|un(a)? (cliente|clienta) me"
    r"|leo (esto|este|los mensajes)|(el|un) comentario\b|me lo pregunt", re.I)


def piezas_con_comentario(md_path):
    """{n de creativo} de las piezas cuyo FORMATO es responder un comentario/mensaje/reseña.

    Se mira el **encabezado, la línea del avatar y las notas** de cada sección — nunca los
    bloques: el cuerpo de cualquier pieza puede decir «nos escriben» sin que el formato sea ése,
    y un gate que confunde una frase del guión con una decisión de formato marca de más.
    """
    md = Path(md_path).read_text(encoding="utf-8")
    fuera = set()
    # la fila de la Matriz también declara el formato
    for m in re.finditer(r"^\|\s*(\d+)\s*\|(.+)$", md, re.M):
        if COMENTARIO_FORMATO.search(m.group(2)):
            fuera.add(int(m.group(1)))
    secs = list(re.finditer(r"^##\s*(\d+)\s*[·.]\s*(.+)$", md, re.M))
    for i, m in enumerate(secs):
        n = int(m.group(1))
        fin = secs[i + 1].start() if i + 1 < len(secs) else len(md)
        cuerpo = md[m.end():fin]
        # encabezado + líneas de nota (negrita del avatar y blockquotes), sin los bloques
        notas = [l for l in cuerpo.splitlines()
                 if l.lstrip().startswith(">") or (l.strip().startswith("**") and "`[" not in l)]
        if COMENTARIO_FORMATO.search(m.group(2) + "\n" + "\n".join(notas)):
            fuera.add(n)
    return fuera


def primera_oracion(tx):
    tx = re.sub(r"^VO:\s*", "", tx)
    # en dualcast la primera oración es la pregunta del que abre; es la que se escucha primero
    return re.split(r"(?<=[.?!])\s", tx)[0]


# ⛔ NIVEL DE CONSCIENCIA (2026-08-19) — lo que DELATA a un público más avanzado que el declarado.
# Cada entrada es (qué presupone, patrón). El orden importa: se reporta el primero que engancha.
PRESUPONE = [
    ("una consulta médica previa",
     r"te dijeron que est|me dijeron que est|te revisaron|me revisaron|revisaron el o[ií]do"
     r"|fui al otorrino|al otorrino me|el estudio que te|los estudios te dieron|te diagnostic"
     r"|te dieron bien|no te encontraron nada|no encontraron nada"),
    ("un intento anterior que falló",
     r"\bya probaste\b|\bprobaste\b.*\bno\b|ya tomaste|no te (sirvi[oó]|funcion[oó]|hizo nada)"
     r"|\bintentaste\b|probaste de todo"),
    ("una búsqueda que ya abandonó",
     r"te resignaste|ya te resignaste|se resign[oó]|dej[oó] de (buscar|preguntar)"
     r"|dejaste de (buscar|preguntar)|ya no busc"),
]
# La NEGACIÓN invierte el sentido y no delata nada: «casi ninguna lo consulta nunca» es
# justamente el retrato del inconsciente. Sin esto el c4 salía en rojo falso.
NIEGA = re.compile(r"\b(nunca|jam[aá]s|ni siquiera|casi (ninguna?|nadie)|sin (haber|que))\b", re.I)


def presupone_consciencia(tx):
    """(qué presupone, el fragmento) si el texto le habla a un público más consciente, o None."""
    for etiqueta, rx in PRESUPONE:
        m = re.search(rx, tx, re.I)
        if not m:
            continue
        ventana = tx[max(0, m.start() - 60):m.end() + 20]
        if NIEGA.search(ventana):
            continue
        return etiqueta, m.group(0).strip()
    return None


_es_frio_inconsciente = False      # lo fija main() leyendo la declaración de la tanda


def gate_hook_contexto(bl, filmadas=None, con_comentario=None, con_contexto_visual=None):
    """Devuelve (rojo, amarillo).

    **Corta UNA sola cosa: el mínimo de contexto.** Si el primer bloque no dice de qué habla —ni
    por el síntoma ni por la salida, en ninguna de sus oraciones— va en rojo. Es el caso que
    señaló Leandro («en c3 ni te enteras de nada») y el único que se puede afirmar sin leer la
    pieza.

    Todo lo demás informa. Las tres patas del ángulo nunca cortaron (medido: en rojo duro caían
    **37 de los 39 hooks de R34-R37**, moldes validados incluidos), y desde el **2026-08-13**
    tampoco corta **el síntoma en la primera oración**: hay familias virales que demoran el tema
    a propósito y ese retardo es el gancho.

    El amarillo NO se ignora — es la lista de hooks a mirar a mano antes de cerrar la tanda.
    """
    # `YA GENERADO:` — el hook está filmado y el .md refleja lo dicho en cámara. Desde ahí este
    # gate mide el PASADO: el defecto se corrige regenerando el clip, no reescribiendo el bloque.
    filmadas = filmadas or {}
    con_comentario = con_comentario or set()
    con_contexto_visual = con_contexto_visual or {}
    rojo, amarillo, grillos = [], [], []
    for cre, et, tx in bl:
        # el primer bloque de un vox-pop también es lo primero que se escucha del ad
        if "HOOK" not in et.upper() and not re.match(r"RONDA (UNO|1)\s*·\s*A\b", et.upper()):
            continue
        if cre in filmadas:
            continue
        s, a, sal = (bool(SINTOMA.search(tx)), bool(ANCLA.search(tx)), bool(SALIDA.search(tx)))
        pri = primera_oracion(tx)
        # ── CORTE 1: el problema NOMBRADO en los primeros 3 s (Leandro, 2026-08-17)
        nom, win, con_grillos = nombra_el_problema(tx)
        if con_grillos:
            grillos.append(cre)
        elif (nom and PROBLEMA_FLOJO.search(win) and not PROBLEMA_ANCLA.search(win)
              and not re.search(r"tinnitus|zumbid|pitido|silbido", win, re.I)):
            amarillo.append(f"c{cre} abre con «ruido/sonido» a secas y sin el oído cerca — pasa, "
                            f"pero un ruido también puede ser el del vecino: «{win}▮»")
        if not nom:
            rojo.append(f"c{cre} [{et}] el problema no está nombrado en los primeros "
                        f"{FON_VENTANA_HOOK} fonemas (~3 s) — falta «tinnitus / tinnitus crónico "
                        f"/ zumbido / pitido» (o «grillos», máx. {MAX_GRILLOS}): «{win}▮»")
            continue
        # ── CORTE 1.bis: nombrarlo con un DEÍCTICO no es nombrarlo (Leandro, 2026-08-19).
        # «Siete señales de que ESE RUIDO no es del ambiente» no le dice nada al que todavía no
        # sabe de qué se habla. O se dice explícito, o se ve en el cuadro y la pieza lo declara.
        if DEICTICO_VACIO.search(win) and cre not in con_contexto_visual:
            rojo.append(f"c{cre} [{et}] el problema aparece sólo como DEÍCTICO en los primeros "
                        f"3 s («{DEICTICO_VACIO.search(win).group(0)}») — decilo explícito, o "
                        f"ponelo en el cuadro y declaralo con `CONTEXTO VISUAL:`: «{win}▮»")
            continue
        # ── CORTE 2: la PRIMERA ORACIÓN entera cabe en los 3 s (Leandro, 2026-08-17)
        f_pri = _fonemas(re.sub(r"^\s*(VO|A)\s*:\s*", "", pri))
        if f_pri > FON_PRIMERA_ORACION:
            rojo.append(f"c{cre} [{et}] la primera oración dura {f_pri} fonemas "
                        f"(máx {FON_PRIMERA_ORACION} ≈ 3 s) — cortá la cláusula de matiz del "
                        f"final: «{pri[:64]}…»")
            continue
        # ── CORTE 3: si la pieza RESPONDE UN COMENTARIO, se nombra en la PRIMERA oración
        if cre in con_comentario and not COMENTARIO_REFERENCIA.search(pri):
            rojo.append(f"c{cre} [{et}] es una pieza de COMENTARIO y la primera oración no lo "
                        f"nombra — falta «me escribió…» / «me habló este cliente…» / «este "
                        f"comentario…»: «{pri[:64]}…»")
            continue
        # ── CORTE 3.bis: el hook NO PUEDE PRESUPONER más consciencia de la que declara la tanda
        # (Leandro, 2026-08-19: *«RECUERDA QUE DEBEN SER HOOKS Y GUIONES CONSCIENCIA FRÍO
        # INCONSCIENTE»*). El frío inconsciente **no fue al médico, no probó nada y no sabe que
        # eso tiene nombre**: un hook que abre con «te dijeron que estabas bien» o «ya te
        # resignaste» le está hablando a otro público, y Meta arma la audiencia leyendo el
        # creativo [[meta-el-creativo-es-el-targeting]]. Se rompió TRES veces en la misma tanda
        # (c2, c9 y c10) sin que nada lo marcara — y las dos primeras ya están filmadas.
        if _es_frio_inconsciente and (pres := presupone_consciencia(tx)):
            rojo.append(f"c{cre} [{et}] la tanda va a FRÍO INCONSCIENTE y el hook presupone "
                        f"{pres[0]} («{pres[1]}») — ese público no fue al médico, no probó nada "
                        f"y no sabe que eso tiene nombre: «{pri[:56]}…»")
            continue
        # ── CORTE 4: el mínimo de contexto en el primer bloque
        if not (s or sal):
            rojo.append(f"c{cre} [{et}] el hook no dice de qué habla — ni síntoma ni salida: "
                        f"«{tx[:70]}…»")
            continue
        # ── de acá para abajo, todo informa
        if s and not SINTOMA_DURO.search(pri):
            amarillo.append(f"c{cre} el síntoma llega en la 2ª oración — válido si la construcción "
                            f"lo pide, revisar a mano: «{pri[:56]}…»")
        elif not s:
            amarillo.append(f"c{cre} sin síntoma nombrado (¿se entiende de qué habla?): «{tx[:56]}…»")
        elif not a:
            amarillo.append(f"c{cre} sin situación concreta (cuándo pasa, hace cuánto): «{tx[:56]}…»")
        elif not sal:
            amarillo.append(f"c{cre} sin SALIDA — el ángulo se queda en la postal: «{tx[:56]}…»")
    # ── CORTE 3: el cupo de GRILLOS. Es un ÁNGULO, no la palabra por default de la tanda: si lo
    # abren cinco piezas, Meta las lee como una sola y se pierde lo que el cupo protege.
    # ── CORTE 5: el cupo de GRILLOS.
    if len(grillos) > MAX_GRILLOS:
        rojo.append(f"GRILLOS en {len(grillos)} hooks ({', '.join('c%d' % c for c in grillos)}) — "
                    f"el tope es {MAX_GRILLOS}. El resto abre con tinnitus / tinnitus crónico / "
                    f"zumbido / pitido.")
    if REGLAS_HOOK_DORMIDAS:
        # todo lo que habria cortado pasa a informacion, etiquetado
        return [], ['(dormida) ' + r for r in rojo] + amarillo
    return rojo, amarillo


# ---------------------------------------------------------------- gate 8: CLARIDAD DEL BLOQUE
# ⛔ Los tres controles que faltaban al 2026-08-19. Los tres nacieron de una corrección de Leandro
# sobre un bloque YA ESCRITO, o sea: los tres se descubrieron tarde. Van juntos porque miran la
# MECÁNICA del bloque, no lo que dice — son baratos de chequear y caros de encontrar mirando el
# video.
_NUM = (r"(?:un|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce)")
# Si detrás del número viene esto, el número quedó HUERFANO: no hay sustantivo.
# ⚠ «a las tres», «a las cuatro» es LA HORA, no un número huérfano — el lookbehind lo saca
# (2026-08-20: el gate marcó «A las tres mirás la hora, después a las cuatro» de la pieza 3 de la
# tanda FRÍO, que se entiende perfecto). La hora aparece seguido en estos guiones y el falso
# positivo entrena a ignorar el gate, que es exactamente lo que el gate venía a evitar.
_SIN_SUSTANTIVO = re.compile(
    r"(?<!a )(?<!de )\b(?:los|las)\s+(" + _NUM + r")\s+(?:que|de|del|en|con|por|a|y|o|se|le|les|lo|"
    r"me|te|nos|ya|no)\b"
    r"|(?<!a )(?<!de )\b(?:los|las)\s+(" + _NUM + r")\s*[.,;:]", re.I)
# ...salvo que el bloque ACABE de enumerar lo que cuenta: ahí «los tres» sí tiene a qué referirse.
_ENUMERA = re.compile(r"[,:]\s*(?:y\s+)?\S+.*?,\s*(?:y\s+)?\S+", re.S)

def gate_claridad(bl):
    """(rojo, amarillo) — dos controles de mecanica del bloque.

    1 · ⛔ EL NUMERO LLEVA SU SUSTANTIVO. «los siete que al oido le faltan» no dice siete DE QUE:
        es una elipsis que el que escucha **no puede completar**, porque del audio no se deduce.
        Leandro, 2026-08-19, sobre un bloque ya escrito: *«pesimo, no se entiende. se claro»*.
        ⚠ Y el defecto venia **del ejemplo que la propia regla daba como correcto** — «los siete
        que tu oido dejo de recibir» —, por eso salio identico en TRES bloques de la misma tanda:
        no fue descuido, fue OBEDIENCIA. **Cuando una regla trae un ejemplo, el ejemplo tambien se
        audita: se copia literal y se propaga mas rapido que la regla.**
        Va AMARILLO si el bloque enumera antes (ahi «los tres» si tiene antecedente) y ROJO si no.

    ⚠ LOS OTROS DOS CONTROLES DEL 19-08 NO ESTAN ACA, Y ES A PROPOSITO: `Expresiones:` fija y el
    RELLENO de hook/CTA viven en el doc de AVATAR-BLOQUES, no en el .md de la tanda — este archivo
    no tiene ni `Audioline:` ni `Corte.`. Los emite y los verifica `armar_bloques.py`.
    ⛔ El primer intento los puso aca con un parser propio y quedo CIEGO: encontraba **0 bloques**
    en una tanda real y salia en verde. Es [[gate-y-generador-no-comparten-parser]] otra vez —
    **un gate que no usa el parser de la casa no esta midiendo, esta adivinando.**
    """
    rojo, amarillo = [], []
    for cre, et, tx in bl:
        m = _SIN_SUSTANTIVO.search(tx)
        if m:
            num = m.group(1) or m.group(2)
            ctx = tx[max(0, m.start() - 26):m.end() + 26]
            msg = (f"c{cre} [{et}] «los {num}» sin sustantivo — no dice {num} DE QUE: «{ctx}»")
            (amarillo if _ENUMERA.search(tx[:m.start()]) else rojo).append(msg)
    return rojo, amarillo


# ---------------------------------------------------------------- gate 4: repetición
STOP = set("de la que el en y a los se del las un por con no una su para es al lo como mas pero sus le ya o este si porque esta entre cuando muy sin sobre tambien me hasta hay donde quien desde todo nos durante todos uno les ni contra otros ese eso ante ellos e esto mi antes algunos que unos yo otro otras otra el tanto esa estos mucho quienes nada muchos cual poco ella estar estas algunas algo nosotros mi mis tu te ti tus ellas nosotras vosostros vosostras os mio mia mios mias tuyo tuya tuyos tuyas suyo suya suyos suyas nuestro nuestra nuestros nuestras vuestro vuestra vuestros vuestras esos esas".split())


# Frases FIJAS de marca: son datos, no redacción. Tienen que decirse igual en todas las piezas,
# así que no cuentan como oración-fórmula repetida.
FIJAS = [
    # ⛔ LA DOSIS SALIÓ DE ACÁ EL 2026-08-13 — y con ella la mitad de esta lista. Hasta esa fecha
    # la posología textual era obligatoria en toda pieza que explicara la toma, así que estaba
    # exenta del gate de repetición (era un dato, no redacción). Leandro la sacó de los guiones:
    # *«siempre en los guiones, eliminar la cantidad de gotas»*. Ahora no hay nada que eximir —
    # y si alguien la escribe igual, el gate LÉXICO la corta antes de llegar hasta acá.
    # Lo que SÍ queda exento es **la vía sublingual**, que es mecanismo y se repite por eso.
    #
    # ✅ Y desde el 2026-08-13 el mecanismo tiene FORMA TEXTUAL, dada por Leandro — ocupa el lugar
    # que dejó la dosis, con el mismo estatus: es un dato de producto, no redacción, así que se
    # dice igual en toda pieza que lo explique y no cuenta como oración-fórmula repetida.
    "gotitas abajo de la lengua y el cuerpo lo absorbe yendo por la sangre sin pasar por el estomago",
    "gotitas abajo de la lengua",
    "el cuerpo lo absorbe yendo por la sangre",
    "yendo por la sangre sin pasar por el estomago",
    "sin pasar por el estomago",
    "abajo de la lengua",
    "en gotas abajo de la lengua",
    # la misma vía con «debajo», que es como sale escrita la mitad de las veces
    "en gotas debajo de la lengua",
    "unas gotas debajo de la lengua",
    "gotas debajo de la lengua",
    "debajo de la lengua",
    "gotas abajo de la lengua no pasa por el estomago",
    "el ginkgo en gotas abajo de la lengua",
    "unas gotas abajo de la lengua",
    "sesenta dias de garantia",
    "noventa dias",
    "el link",
    # El CTA va con la FÓRMULA GENÉRICA DE LOS WINNERS (Leandro, 2026-08-08): no se inventa una
    # por pieza. Sale de los transcripts del corpus — 1-8 newss «Te dejo el link.» · 18-7 nuevoss
    # «Tenés el link abajo del vídeo…» · 22-7 nuevooo «Tenés el link abajo con 60 días de
    # garantía.». Que se repita entre piezas es lo esperado, no una oración calcada.
    "tenes el link abajo del video con sesenta dias de garantia",
    "tienen el link abajo del video con sesenta dias de garantia",
    "tenes el link abajo con sesenta dias de garantia",
    "te dejo el link aca abajo",
    "tenes el link abajo",
    # …y el MISMO CTA con el otro dato de oferta. El dato varía (garantía · envío gratis ·
    # cuotas); la fórmula no, y es justamente lo que Leandro pidió que no se reinvente por pieza.
    # Faltaban las variantes de envío gratis, así que el gate marcaba en rojo el CTA correcto.
    # …y las formas con el link como SUJETO, que es como lo dicen las autoridades («el link te
    # queda abajo»). Faltaban, y el gate marcaba en rojo el CTA correcto — el mismo agujero que
    # tenían las variantes de envío gratis.
    "el link te queda abajo con sesenta dias de garantia",
    "el link te queda abajo",
    "link te queda abajo",
    "te queda abajo con sesenta dias de garantia",
    "link abajo sesenta dias de garantia",
    "link abajo con sesenta dias de garantia",
    "tenes el link abajo del video con envio gratis",
    "tenes el link aca abajo del video con envio gratis",
    "link abajo del video con envio gratis",
    "link aca abajo con envio gratis",
    "tenes el link aca abajo con envio gratis",
    "con envio gratis y sesenta dias de garantia",
]


def gate_repeticion(bl, n=6):
    fijas = [norm(f) for f in FIJAS]
    grams = defaultdict(set)
    for cre, et, tx in bl:
        pal = [p for p in re.findall(r"[a-záéíóúñü]+", norm(tx))]
        # `Corte.` es el ANCLA de recorte del clip, no texto hablado: se saca antes de contar.
        # Si se deja, se pega al final de cada bloque y arruina el exento: «con sesenta días de
        # garantía» + «corte» deja de matchear la frase FIJA del CTA y el gate marca en rojo
        # justo la línea que tiene que repetirse en todas las piezas. Mismo criterio que el
        # `norm()` de armar_job.py.
        while pal and pal[-1] == "corte":
            pal.pop()
        for i in range(len(pal) - n + 1):
            g = tuple(pal[i:i + n])
            if sum(1 for w in g if w in STOP) >= n - 1:      # n-grama todo de conectores
                continue
            # el núcleo del n-grama, sin conectores en los bordes: así "y en gotas abajo de la"
            # y "en gotas abajo de la lengua" se reconocen como la MISMA frase fija
            nu = list(g)
            while nu and nu[0] in STOP:
                nu.pop(0)
            while nu and nu[-1] in STOP:
                nu.pop()
            if nu and any(" ".join(nu) in f for f in fijas):  # dato de marca, no redacción
                continue
            grams[g].add(cre)
    fallas = []
    for g, cres in grams.items():
        if len(cres) > 1:
            fallas.append(f"«{' '.join(g)}» aparece en c{' y c'.join(str(c) for c in sorted(cres))}")
    return fallas


# ---------------------------------------------------------------- vox-pop: rango propio
# Una respuesta de entrevista real son 18-25 palabras, no 27. El rango de avatar (105-112) obliga
# a rellenar, y el relleno se escucha ("aunque sea", "todos los demás", "nada más"). El techo se
# mantiene: ningún bloque puede pasarse del clip.
VOX_MIN, VOX_MAX = 55, 112
DISP_MAX = 20          # % de dispersión de fonemas tolerada DENTRO de un mismo creativo


def creativos_voxpop(md_path):
    try:
        import variedad
        return {n for n, fmt, _h, _d in variedad.matriz(md_path)
                if variedad.base_de(fmt) == "VOX-POP"}
    except Exception:
        return set()


# ---------------------------------------------------------------- gate 5: estructura
ACTIVOS = (r"\b(ginkgo|melisa|selenio|vitamina b6|vitamina b12|vitamina b9|vitamina d3|"
           r"b6|b12|b9|d3|l-teanina|teanina|hesperidina|esperidina|fosfatidilserina|zinc|"
           r"ácido fólico|acido folico)\b")


def gate_lista_activos(bl, md_path=None):
    """EL CUERPO NO CUENTA LOS INGREDIENTES UNO POR UNO. NUNCA.

    Leandro, 2026-08-12: *«no quiero que el cuerpo cuente los ingredientes uno por uno, en ningún
    guión jamás»*.

    Un guión que recita síntoma→activo siete veces es un prospecto leído en voz alta: la pieza
    deja de tener argumento y pasa a tener índice. La fórmula se nombra **como conjunto** («los
    siete que tu oído dejó de recibir») o se elige **UNO solo** y se desarrolla
    [[mono-activo-un-video-por-activo]] — lo que no se hace es la lista.

    ⚠ **Choca de frente con cuatro winners.** El v13, el v16, el v17 y el v18 son exactamente eso,
    y la guía semanal los reparte como base. Cuando toque uno de ellos se calca **la estructura**
    (el arco, el largo, el dispositivo visual) y el cuerpo se reescribe sin la enumeración: es la
    misma excepción consciente que la pizarra gráfica [[pizarra-estructura-y-dispositivo]].

    Corta con **3 o más activos distintos repartidos en 3 o más bloques**. Nombrar dos (el que
    resuelve y el que lo sostiene) sigue siendo argumento, no lista.

    **EXCEPCIÓN — `LISTA DECLARADA:` (2026-08-14, R42-c2).** Leandro pidió tres activos con un
    hook de listicle («tres cosas…») sobre el formato de los frascos. Es el mismo mecanismo que
    `EXCEPCIÓN DECLARADA` en variedad.py y `CALCO LIBRE` en qa_calco: la pieza lo declara en su
    sección con el motivo, el gate deja pasar **esa** pieza y **lo imprime en cada corrida**. No
    silencia nada — existe porque un rojo que ya se sabe que se va a ignorar entrena a ignorar
    los rojos [[bases-dos-y-excepcion-declarada]].
    """
    def canon(s):
        s = s.lower().replace("vitamina ", "").replace("ácido fólico", "b9")
        return s.replace("acido folico", "b9").replace("esperidina", "hesperidina")
    fallas, por_cre = [], {}
    for n, etq, tx in bl:
        act = {canon(m.group(0)) for m in re.finditer(ACTIVOS, tx, re.I)}
        if act:
            por_cre.setdefault(n, []).append(act)
    declaradas = _listas_declaradas(md_path)
    for n, lista in por_cre.items():
        distintos = set().union(*lista)
        if len(distintos) >= 3 and len(lista) >= 3:
            if n in declaradas:
                print(f"   (!) c{n} enumera {len(distintos)} activos "
                      f"({', '.join(sorted(distintos))}) con **LISTA DECLARADA**: "
                      f"{declaradas[n][:110]}")
                continue
            fallas.append(f"c{n}: el cuerpo enumera {len(distintos)} activos en {len(lista)} "
                          f"bloques ({', '.join(sorted(distintos))}) — la fórmula se nombra como "
                          f"conjunto, o se elige UNO y se desarrolla")
    return fallas


LISTA_DECLARADA = re.compile(r"^\s*>?\s*\**LISTA DECLARADA\**:\s*(.+)$", re.M)


def _listas_declaradas(md_path):
    """{n: motivo} de las secciones que declaran la enumeración de activos a propósito."""
    out = {}
    if not md_path:
        return out
    t = Path(md_path).read_text(encoding="utf-8")
    for sec in re.split(r"^## ", t, flags=re.M)[1:]:
        m = re.match(r"(\d+)\s*·", sec)
        d = LISTA_DECLARADA.search(sec)
        if m and d:
            out[int(m.group(1))] = d.group(1).strip()
    return out


def gate_estructura(md_path, bl):
    md = Path(md_path).read_text(encoding="utf-8")
    fallas = []
    m = re.search(r"^##\s*Matriz del día", md, re.M)
    if not m:
        fallas.append("no hay sección '## Matriz del día'")
    else:
        cab = re.search(r"^\|\s*#\s*\|.*$", md[m.end():], re.M)
        if not cab or "dinamic" not in norm(cab.group()):
            fallas.append("la Matriz del día no declara la columna **Dinámica** "
                          "(TAXONOMIA §7 — sin ella el eje se adivina y se equivoca)")
    # La MATRIZ es lo primero que se lee (y lo que va al PDF), pero no se regenera: cuando se
    # corrigen los hooks queda mostrando los viejos y nadie se entera. Pasó en R38 — la matriz
    # decía «Apago la luz y ahí aparece» mucho después de que el bloque dijera otra cosa.
    hooks_bloque = {cre: tx for cre, et, tx in bl if "HOOK" in et.upper()}
    for fila in re.finditer(r"^\|\s*(\d+)\s*\|([^\n]*)\|\s*([\d,]+\s*s)\s*\|", md, re.M):
        cre = int(fila.group(1))
        m2 = re.search(r'"([^"]{6,})"', fila.group(2))
        if not m2 or cre not in hooks_bloque:
            continue
        dicho = norm(re.sub(r"^VO:\s*", "", m2.group(1)))
        real = norm(re.sub(r"^VO:\s*", "", hooks_bloque[cre]))
        if dicho and not real.startswith(dicho[:max(12, len(dicho) - 4)]):
            fallas.append(f"c{cre}: la Matriz del día muestra un hook viejo «{m2.group(1)[:44]}…» "
                          f"— el bloque dice «{hooks_bloque[cre][:44]}…»")

    # el VOX-POP no lleva CTA: cierra con las recomendaciones que convergen (ver TAXONOMIA §1)
    sin_cta = set()
    try:
        import variedad
        for n, fmt, _h, _d in variedad.matriz(md_path):
            if variedad.base_de(fmt) == "VOX-POP":
                sin_cta.add(n)
    except Exception:
        pass

    # `ARCO DECLARADO: <motivo>` en la sección de la pieza (03-10, R70/R71): la voz del cliente en una
    # renovada de «videos visuales» son 1-3 oraciones dichas sobre UN plano de la referencia (el médico
    # que le habla al paciente, la selfie de la cocina); el resto de la pieza son textos en pantalla y la
    # endcard. Ahí no hay arco Lalanne de 5 bloques ni bloque [OFERTA] que medir: se declara y se imprime.
    arco_decl = {}
    for sec in re.split(r"^## ", md, flags=re.M)[1:]:
        m_a = re.match(r"(\d+)\s*·", sec)
        d_a = re.search(r"^ARCO DECLARADO:\s*(.+)$", sec, re.M)
        if m_a and d_a:
            arco_decl[int(m_a.group(1))] = d_a.group(1).strip()
    porcre = defaultdict(list)
    for cre, et, _ in bl:
        porcre[cre].append(et.upper())
    for cre, ets in sorted(porcre.items()):
        if cre in arco_decl:
            print(f"   (!) c{cre}: {len(ets)} bloque(s), sin arco Lalanne de 5 ni [OFERTA] — "
                  f"**ARCO DECLARADO**: {arco_decl[cre][:110]}")
            continue
        if not any("OFERTA" in e for e in ets):
            if cre in sin_cta:
                pass        # vox-pop: correcto que no tenga CTA
            else:
                fallas.append(f"c{cre} no tiene bloque etiquetado [OFERTA] (el CTA no se mide)")
        elif cre in sin_cta:
            fallas.append(f"c{cre} es VOX-POP y tiene un bloque [OFERTA]: el vox-pop NO lleva CTA, "
                          f"cierra con las recomendaciones de las 3 personas")
        if len(ets) < 5:
            fallas.append(f"c{cre} tiene solo {len(ets)} bloques (el arco Lalanne pide al menos 5)")
    return fallas


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("md")
    ap.add_argument("--fijar", action="store_true",
                    help="asentar la tanda en _registro-formatos.json (correr solo cuando esté cerrada)")
    ap.add_argument("--hooks-despiertas", action="store_true",
                    help="despierta las reglas de hook (dormidas por decisión del 2026-08-19)")
    a = ap.parse_args()
    if a.hooks_despiertas:
        global REGLAS_HOOK_DORMIDAS
        REGLAS_HOOK_DORMIDAS = False
    md = a.md
    bl = bloques(md)
    print(f"\n{'=' * 72}\nQA TANDA · {Path(md).name} · {len(bl)} bloques\n{'=' * 72}")
    malos = 0

    print("\n[1/8] RITMO (fonemas)")
    # Lo que CORTA es la dispersión dentro de un mismo creativo, no el rango absoluto: el motor
    # no alarga el clip, ACELERA al locutor, así que dos bloques muy distintos de la misma pieza
    # se escuchan como dos personas. El rango 105-112 queda como guía de escritura (amarillo):
    # castigarlo en duro es lo que me hacía estirar bloques con muletillas para llegar al mínimo.
    import fonemas as F
    # El VOX-POP tiene su propio rango: una respuesta de entrevista es CORTA por naturaleza.
    voxpop = creativos_voxpop(md)
    # El criterio de CUERPO se lee del .md: `CRITERIO ALTERNATIVO` → 102-107 en vez de 105-112
    # (Leandro, 2026-08-17). Va declarado y no por flag para que no dependa de acordarse.
    _lo, _hi, _crit = F.criterio_de(md)
    dispersion, rango, total, no_entra = F.analiza(
        md, lo=_lo, hi=_hi, disp_max=DISP_MAX,
        rangos_vox={n: (VOX_MIN, VOX_MAX) for n in voxpop})
    print(f"   criterio de CUERPO: {_lo}-{_hi} · {_crit}")
    _p8 = F.piezas_8s(md)
    if _p8:
        print(f"   clip de 8 s con relleno («clip_s: 8» en el spec): c{', c'.join(map(str, sorted(_p8)))}"
              f" → cuerpo {F.ESTANDAR[0]}-{F.ESTANDAR[1]} · techo {F.TECHO_CLIP} · la dispersión no corta "
              f"(el motor estira la voz: lo de <{F.ESTANDAR[0]} lleva relleno hasta el piso)")
    _p10 = F.piezas_10s(md)
    if _p10:
        print(f"   clip de 10 s («generacion: silencio» en el spec): c{', c'.join(map(str, sorted(_p10)))}"
              f" → cuerpo {F.BLOQUE_10S[0]}-{F.BLOQUE_10S[1]} · techo {F.TECHO_10S} · la dispersión "
              f"no corta (el «se calla N» iguala la cadencia)")
    # Un creativo FACELESS es VO de ElevenLabs sobre b-roll: el bloque no es un clip generado
    # sino un tramo de una lectura continua, así que no hay motor que acelere. Se informa.
    #
    # ⭐ `YA GENERADO:` (2026-08-14) — la pieza está filmada y el .md refleja lo dicho en cámara.
    # A partir de ahí este gate mide el PASADO: apagarlo exigiría reescribir un bloque ya rodado,
    # o sea desincronizar el .md de los clips. Se declara en la sección, pasa, y se imprime en
    # cada corrida. Se corrige REGENERANDO el clip, nunca reescribiendo. Sin esto toda tanda
    # entregada quedaba en rojo para siempre, y un rojo permanente entrena a ignorar los rojos.
    filmadas = F._ya_generados(md)
    for n, motivo in sorted(filmadas.items()):
        print(f"   (!) c{n} **YA GENERADO** — mide texto que ya está en cámara; se corrige "
              f"regenerando, no reescribiendo. {motivo[:95]}")
    no_entra = [x for x in no_entra if x[0] not in filmadas]
    dispersion = [x for x in dispersion if x[0] not in filmadas]
    duros = [d for d in dispersion if not d[4]]
    print(f"   {Path(md).name}: dispersión >{DISP_MAX}%: {len(duros)}"
          f"  ·  NO ENTRAN en su clip (8 o 10 s): {len(no_entra)}"
          f"  ·  bloques CORTOS: {len(rango)} (amarillo, no corta)")
    # El techo de 115 fonemas NO es estilo: es que el clip no se puede generar. Corta.
    for n, lab, f, seg, tope in no_entra:
        clip = "10 s (generación silencio)" if tope > F.TECHO_CLIP else "8,0 s como máximo, medido sobre 247 clips"
        print(f"   !! c{n} [{lab}]: {f} fonemas (el máximo del rango es {tope}) ≈ {seg:.1f} s — "
              f"el clip da {clip}. Hay que PARTIR el bloque, no acortarlo.")
    for n, h, pct, g, vo in dispersion:
        quien = f" · hablante {h}" if h else ""
        if vo:
            print(f"   (i) c{n}: {pct:.0f}% de dispersión — VO sobre b-roll, una sola lectura, no corta")
            continue
        print(f"   !! c{n}{quien}: {pct:.0f}% ({g[0][1]}-{g[-1][1]} fonemas) — dos velocidades de habla"
              f" en la misma pieza:  {' · '.join(f'{lab} {f}' for lab, f in g)}")
    for n, lab, f, g_lo, g_hi, txt in rango:      # ojo: no usar `a`/`b`, pisan los args de argparse
        print(f"   ~  c{n:<3}{lab:<12}{f:>4}  (guía {g_lo}-{g_hi})  {txt[:66]}")
    # ⚠ `no_entra` TAMBIÉN suma. Estaba sólo en `duros` (la dispersión), así que el gate imprimía
    # «NO ENTRAN en un clip de 8 s: 1» y encima daba 6/6 en verde — el reporte contando algo que
    # el veredicto ignoraba. Un número que se imprime y no pesa es peor que no imprimirlo: hace
    # creer que se está midiendo ([[gates-ciegos-y-gates-que-mienten]]).
    if duros or no_entra:
        malos += 1

    print("\n[2/8] VARIEDAD + REGISTRO")
    rc, out = corre("variedad.py", ["--md", md] + (["--fijar"] if a.fijar else ["--registro"]))
    # el "(!)" es la EXCEPCIÓN DECLARADA de bases: pasa el gate, así que tiene que VERSE.
    # lstrip: out.strip() ya le comió la sangría a la PRIMERA línea, así que filtrar por
    # "   !!" perdía lo que saliera primero (la excepción declarada salía justo ahí).
    print("   " + "\n   ".join(l.strip() for l in out.strip().splitlines()
                               if l.lstrip().startswith(("MIX", "VARIEDAD", "!!", "(!)"))))
    if rc != 0:
        malos += 1

    print("\n[3/8] LÉXICO (palabras prohibidas y datos viejos)")
    lexdec = _lexico_declarado(md)
    f = gate_lexico(bl, lexdec)
    print("   OK — nada prohibido" if not f else "   " + "\n   !! ".join([""] + f).lstrip())
    malos += 1 if f else 0
    for n, motivo in sorted(lexdec.items()):
        print(f"   (!) c{n} con **LÉXICO DECLARADO** — se salta el gate a propósito: {motivo}")

    print(f"\n[4/8] HOOK: el problema NOMBRADO en los primeros {FON_VENTANA_HOOK} fonemas (~3 s)"
          f" + el mínimo de contexto")
    if REGLAS_HOOK_DORMIDAS:
        print("   ⛔ REGLAS DE HOOK **DORMIDAS** (Leandro, 19-08) — este gate MIDE e "
              "IMPRIME todo, pero NO CORTA.")
        print("      Lo que aparece con «(dormida)» habria sido ROJO. Para despertarlas: "
              "--hooks-despiertas")
    coment = piezas_con_comentario(md)
    # el nivel de consciencia lo DECLARA la tanda; sin declaración, el corte no aplica
    global _es_frio_inconsciente
    _es_frio_inconsciente = bool(re.search(r"fr[ií]o\s+INCONSCIENTE",
                                           Path(md).read_text(encoding="utf-8"), re.I))
    if _es_frio_inconsciente:
        print("   (i) la tanda declara FRÍO INCONSCIENTE — el hook no puede presuponer médico, "
              "intento previo ni búsqueda abandonada")
    ctxvis = _contexto_visual(md)
    f, amar = gate_hook_contexto(bl, filmadas, coment, ctxvis)
    for n, q in sorted(ctxvis.items()):
        print(f"   (!) c{n} con **CONTEXTO VISUAL** — el problema se comunica en el cuadro: {q}")
    print("   OK — los hooks nombran el problema en los primeros 3 s" if not f
          else "   !! " + "\n   !! ".join(f))
    if coment:
        print(f"   ·  piezas de COMENTARIO (el comentario va en la 1ª oración): "
              f"{', '.join('c%d' % c for c in sorted(coment))}")
    for n in sorted(filmadas):
        print(f"   (!) c{n} **YA GENERADO** — el hook está en cámara; se corrige regenerando.")
    for x in amar:
        print(f"   ~  {x}")
    malos += 1 if f else 0

    print("\n[5/8] REPETICIÓN entre creativos (n-gramas de 6)")
    f = gate_repeticion(bl)
    # `TEXTO DEL CLIENTE:` (Leandro 26-09, R65-R67): el guión lo escribió el cliente y repite frases
    # entre sus piezas a propósito. Mide e imprime igual, pero no corta — mismo criterio que qa_cruzado.
    import qa_cruzado as _QC
    _cli = _QC.texto_del_cliente(md) if f else None
    if _cli:
        print(f"   (!) TEXTO DEL CLIENTE — {len(f)} n-gramas repetidos entre piezas, no cortan: {_cli}")
        for x in f[:5]: print("      " + x)
        f = []
    else:
        print("   OK — cero oraciones calcadas" if not f else "   !! " + "\n   !! ".join(f[:10]))
    malos += 1 if f else 0

    print("\n[6/8] ESTRUCTURA")
    f = gate_estructura(md, bl)
    print("   OK" if not f else "   !! " + "\n   !! ".join(f))
    malos += 1 if f else 0

    print("\n[7/8] LISTA DE ACTIVOS (el cuerpo no los cuenta uno por uno)")
    f = gate_lista_activos(bl, md)
    print("   OK — ningún creativo recita la fórmula" if not f else "   !! " + "\n   !! ".join(f))
    malos += 1 if f else 0

    print("\n[8/8] EL NÚMERO LLEVA SU SUSTANTIVO")
    f, amar = gate_claridad(bl)
    # 07-10 (R75-c5 «te traemos los dos en un solo gotero», antecedente en el bloque anterior): el TEXTO DEL
    # CLIENTE va verbatim y este control no tenía forma de declararse → rojo sin salida. Con
    # `TEXTO DEL CLIENTE:` en el .md mide y avisa, no corta (como las repeticiones).
    if f and re.search(r"^\s*>?\s*\**TEXTO DEL CLIENTE\**:", Path(md).read_text(encoding="utf-8"), re.M):
        amar = [x + " (TEXTO DEL CLIENTE: avisa, no corta)" for x in f] + amar
        f = []
    print("   OK — ningún número quedó sin decir de qué"
          if not f else "   !! " + "\n   !! ".join(f))
    for x in amar:
        print(f"   ~  {x}")
    malos += 1 if f else 0

    print(f"\n{'=' * 72}")
    print("TANDA OK — se puede generar" if not malos else f"NO CUMPLE — {malos} gate(s) en rojo")
    print(f"{'=' * 72}\n")
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
