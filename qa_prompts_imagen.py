# -*- coding: utf-8 -*-
"""QA de prompts de imagen: ¿declaran POSE, MIRADA, ENCUADRE y LAS MANOS?

    python qa_prompts_imagen.py guiones/<tanda>-avatar-bloques.md [otro.md ...]

Sale con código 1 si alguno incumple.

Regla de Leandro (2026-08-03): todo prompt de imagen dice **la pose** (sentado, parado, de
espaldas…), **hacia dónde mira** (a cámara, a otro personaje, hacia abajo…), **el encuadre**
(cerrado / cercano / medio) y **qué tiene en las manos**. Sin eso el motor elige por su cuenta.

Las MANOS se agregaron después de R33-c10: el prompt no decía nada de las manos y el gotero
apareció igual **por azar** (el motor lo infirió del audioline). La imagen es el opening frame,
así que un unboxing que arranca sin la caja en las manos no es un unboxing. El **producto** sigue
sin nombrarse (lo agrega Leandro), pero la **pose de las manos** que lo sostiene, sí.
"""
import re, sys
from pathlib import Path

# Gate «NUNCA latina, SIEMPRE argentina» (Leandro 27-09). Autotest al cargar: un caso malo y uno bueno.
LATINA = re.compile(r"\blatin[oa]s?\b|latinoameric|latin[\s-]?american", re.I)
assert LATINA.search("ugc, iphone shot. Médica latina 50 años") and not LATINA.search(
    "ugc, iphone shot. Médica argentina 50 años, Argentinian Spanish"), "gate LATINA roto"

sys.stdout.reconfigure(encoding="utf-8")
sys.path.append(str(Path(__file__).resolve().parent / "scripts" / "comun"))   # 07-11: etiqueta_mentra
import etiqueta_mentra as _EM  # noqa: E402
import off_screen as _OS  # noqa: E402  (12-11: lo que queda FUERA DE CUADRO)
import expresiones as _EX  # noqa: E402  (12-11: la línea fija de Expresiones y sus 2 excepciones)
import manos as _MA  # noqa: E402  (16-11: «En cada mano: …», la guarda de las manos)
ARGS = [a for a in sys.argv[1:] if not a.startswith("-")]

POSE = (r"(sentad|parad|de pie|acostad|dormid|de espaldas|apoyad|recostad|flotando|arrodillad|"
        r"inclinad|caminando|saliendo|tirad|colgad|sostenid|sosteniendo|apilad|hundid|visto desde|"
        r"centrad|sobre (la|una) (mesada|mesa|tabla|cama|cuadr)|"
        # 2026-08-13: en un faceless de pizarra lo ÚNICO en cuadro es una mano, y su pose es lo
        # que hace: «con la tiza en la palma cerrada, señalando». Sin esto el gate exigía
        # «apoyada apenas en el marco», que es exactamente el relleno que Leandro prohibió
        # ([[pizarra-manos-marcador-en-palma]]).
        # 2026-08-20: si el prompt declara «nadie en cuadro» NO HAY A QUIÉN PONERLE UNA POSE, y la
        # ficha de b-roll pide justamente esa frase. El gate la aceptaba para MIRADA y para MANOS
        # pero no para POSE, así que todo inserto sin gente salía rojo — un rojo que se ignora a
        # mano cada corrida es lo que entrena a ignorar los rojos.
        r"nadie en cuadro|"
        r"señaland)")
# la MIRADA solo se exige si hay alguien con cara; «nadie/sin cara en cuadro» también la resuelve,
# y a alguien dormido tampoco se le pide (no mira a ningún lado)
MIRADA = r"(mirando|mira a|mira hacia|de espaldas|ojos cerrados|dormid|durmiendo|mirada|de reojo|mirándo|mirá|nadie en cuadro|sin cara|sin manos ni caras|no a cámara)"
CON_CARA = r"(mujer|hombre|enfermera|doctora|personaje|con ojos|ojos grandes|frasco gotero .{0,30}ojos)"
ENCUADRE = r"(close-up|primer plano|plano (medio|general|cerrado|cercano|abierto|detalle)|medium shot|encuadre|macro|de la cintura para arriba|head and shoulders|contrapicado|cenital)"
# las MANOS solo se exigen si hay una PERSONA DESPIERTA en cuadro: qué sostiene, qué hace con
# ellas, o que están libres/apoyadas. Cualquier verbo de acción manual cuenta como declaración.
MANOS = (r"(manos? (libres|apoyad|sobre|en el|en los bolsillos|cruzad|entrelazad|vac[ií]as)|"
         r"entre los dedos|en la palma|palma abierta|de la mano libre|"
         r"sostien|sostenien|sosteniendo|agarrand|cebándo|cebando|tomando|abriendo|abre |"
         r"escribiendo|escribe |señaland|apuntando|dibujand|sirviendo|levantand|abanicándo|abanicando|"
         # R42-TEL1 (2026-08-14): «el teléfono APRETADO contra la oreja» y «la otra mano TAPANDO»
         # son declaraciones de manos y el gate no las conocía — marcaba NO un prompt correcto.
         r"tapando|tapándo|apretado contra|apretándo|sostenido contra|pegado a (la|una) oreja|"
         r"con (una|un|la|el) [\w\s]{0,24}(en (la|las) mano|en mano)|en (la|las) mano|"
         r"sobre las piernas|sobre la mesa|sobre el escritorio|sobre la falda|"
         r"sin nada en (las )?manos|nadie en cuadro|sin cara|sin manos)")
# a alguien dormido o de espaldas no se le exige declarar las manos
SIN_MANOS = r"(dormid|durmiendo|acostad|recostad|de espaldas|ojos cerrados|silueta|personaje 3D|3d character|dibujo animado|pixar|3d render)"

# ---- EL TORSO DEL AVATAR VA HACIA CÁMARA ---------------------------------------------------
# Leandro, 2026-08-12: *«siempre torso hacia cámara, no gira la cabeza por sobre el hombro»*.
# El que habla se filma de frente. Un torso girado con la cara vuelta hacia el objetivo sale
# incómodo, envejece la toma y —lo peor— **el cuello queda en tensión todo el clip**: Veo
# sostiene el opening frame, así que la torsión no se relaja nunca.
#
# Aparece siempre por el mismo motivo: hay un PROP que mostrar —una pizarra, un monitor, un
# escritorio— y se resuelve girando a la persona hacia él. La salida correcta es al revés:
# **la persona de frente y el prop detrás o al costado**, entrando en su tercio del cuadro.
TORSO_GIRADO = (r"(?<!plano )(?<!plano de )(por encima del hombro|sobre el hombro|"
                r"girando la cabeza|gira la cabeza|mirando hacia atr[áa]s|mira hacia atr[áa]s|"
                r"over the shoulder|mirando por sobre)")
# Un torso a 3/4, de perfil o de costado no es un error POR SÍ MISMO —lo es cuando además se le
# pide mirar a cámara, porque ahí la única forma de resolverlo es torciendo el cuello. Un b-roll
# de espaldas que NO mira a cámara sigue siendo válido y no entra acá.
#
# ⚠ VA ANCLADO A LA POSTURA, no suelto. Buscar «de costado» a secas marcaba en rojo la LUZ
# («luz cálida entrando de costado»), un OBJETO («los auriculares apoyados de costado») y a
# alguien ACOSTADO —que además contiene la subcadena «costado»—: cuatro de seis hits del primer
# barrido eran falsos. Un gate que marca la iluminación como una pose enseña a ignorarlo
# [[gates-ciegos-y-gates-que-mienten]]. Y acostarse de lado no es torcer el torso: es dormir.
# La postura del que habla se declara en MAYÚSCULAS —es la convención de todos los docs y lo que
# emite `armar_bloques.py`—, y eso es justo lo que la separa de un objeto: «unos auriculares
# APOYADOS de costado» no existe, se escribe en minúscula. Sin esa distinción el gate marcaba la
# ubicación de un auricular como si fuera la pose de una persona.
POSTURA = r"(SENTAD[OA]S?|PARAD[OA]S?|DE PIE|APOYAD[OA]S?|INCLINAD[OA]S?|ARRODILLAD[OA]S?)"
TORSO_NO_FRONTAL = (POSTURA + r"[^.,;]{0,24}?\b(de tres cuartos|tres cuartos|de perfil|"
                    r"de costado|de lado|de espaldas)\b")
MIRA_CAMARA = r"(mirando a c[áa]mara|mira a c[áa]mara|mirando al objetivo|casi a c[áa]mara)"

# ---- EL PROMPT DE AVATAR NOMBRA ELEMENTOS, NO EXPLICA POSICIONES ---------------------------
# Leandro, 2026-08-12: *«no expliques nada de la posición de nada, solamente nombrar los
# elementos importantes (y notando la prioridad) … podés poner persona sentada junto a
# audiómetro»*. Reemplaza la exigencia de ENCUADRE y de MANOS en los prompts del que habla.
#
# El motivo es el mismo por el que el frasco se NOMBRA y no se describe: cada palabra de más es
# material para que el motor invente. Coreografiar tercios, bordes y altura de cámara no ubica
# nada —Nanobanana no compone por instrucción— y encima **empuja a girar a la persona** para que
# el prop «entre en su tercio», que es de donde salía el torso torcido.
#
# Y la mitad que más cuesta (Leandro, mismo día): **los ELEMENTOS FÍSICOS compiten.** *«Cuando
# nombrás "agarrado de otra silla" o "gran ventana", Nanobanana le da un lugar importante en la
# imagen y lo que es el audiómetro se ve muy pequeño.»* No hay forma de nombrar un objeto "al
# pasar": nombrarlo ES pedirlo. Así que el prompt lleva **la persona, EL elemento y la luz**, y
# el ambiente lo trae el lugar («en una cabina de audiometría»), nunca una lista de mobiliario.
# ⚠ **La luz NO compite** y describirla es válido mientras sea mínima («luz de cabina pareja y
# fría», «luz de mañana cálida»); lo que no se hace es nombrar su FUENTE como objeto — «un
# ventanal» es un elemento físico y se dibuja grande. El ORDEN es la prioridad.
# ⛔ DEROGADO EN PARTE (Leandro, 2026-09-22, sobre R64/R65): *«replica la posición de la cámara
# —distancia con respecto al avatar, hasta qué parte del cuerpo se ve, altura de los ojos o pecho
# o cuello o barbilla»*. O sea: en el prompt del que HABLA, la posición de cámara **se declara**,
# y lo que sigue prohibido es la COMPOSICIÓN (tercios, bordes, sujeto a la izquierda) — que es lo
# que Nanobanana ignora. Son dos cosas distintas y estaban en la misma bolsa desde el 2026-08-12.
# Por eso `ENCUADRE_CORPORAL` y la altura de cámara salieron de la lista que corta.
# ⚠ Lo que NO cambió: el fondo se nombra **sin detallar** cuando no es protagonista («en
# consultorio», no «consultorio con lámina y escritorio»), porque detallarlo se lo come el cuadro.
ENCUADRE_CORPORAL = (r"de (la cintura|las rodillas|la cadera|el pecho|los hombros) para arriba"
                     r"|de medio cuerpo|waist up|knees up")
STAGING = (r"tercio (superior|inferior|derecho|izquierdo)"
           r"|borde (inferior|superior|derecho|izquierdo) del cuadro"
           r"|subject (centred|centered|a la (derecha|izquierda))"
           r"|DETR[ÁA]S DE (ELLA|[ÉE]L)")

# ---- Y EL PROP TIENE QUE ENTRAR EN EL CUADRO (regla escrita, SIN gate) ---------------------
# La otra mitad de la del torso (Leandro, 2026-08-12: *«pero el audiómetro no se ve, ponlo atrás
# de la persona»*): enderezar al avatar no alcanza — si el prop quedó «sobre el escritorio» y el
# plano es cerrado, el escritorio se va abajo del cuadro. **El prop grande va DETRÁS, a la altura
# de la cabeza; el chico va en la MANO.**
#
# No se automatiza, y el intento quedó anotado para que no se repita: la versión regex
# («prop sobre una superficie» + plano cerrado + sin tercio declarado) marcó **35 prompts en 8
# tandas**, porque no distingue la taza que es mantel del audiómetro que ES la toma. Un gate que
# se prende en un tercio del corpus no informa: entrena a saltearlo
# [[gates-ciegos-y-gates-que-mienten]]. Va en /prompteo y se mira a ojo, que es donde se ve.


# Sube acá (2026-08-14) porque ahora lo usan DOS controles: el del rótulo sinonimizado, más
# abajo, y la rama TIER LIST del bucle de prompts, que corre antes.
# ⚠ «sin reemplazar» entró el 2026-09-22: es la forma que da el EJEMPLO de CLAUDE.md
# («rótulos que dicen exactamente X, sin reemplazar ninguna palabra por un sinónimo…»), y el
# gate sólo aceptaba «no reemplazar» — o sea que la regla traía un ejemplo que su propio control
# rechazaba. Es el caso exacto de `el-ejemplo-de-la-regla-se-audita-como-la-regla`.
VETO_PUESTO = (r"(no escribir|n[oi] reemplazar|sin reemplazar|nunca escrib|"
               r"ninguna otra palabra|sin sin[oó]nimo)")

# ⚠ UN PÁRRAFO QUE *HABLA* DE UN PROMPT NO ES UN PROMPT (2026-08-14). Los chequeos de texto
# buscaban el bloque por la palabra «Nanobanana», así que una nota del guión que explicaba *por
# qué* no le pedimos la grilla a Nanobanana se auditaba como si fuera un prompt y salía en rojo
# por no declarar el veto de comillas. Un gate que se prende con la prosa obliga a escribir la
# documentación esquivando palabras, que es peor que no tenerlo. Ahora además se exige que el
# bloque traiga un prompt de verdad: un tramo entre backticks de 60+ caracteres.
def _es_prompt(bloque):
    # la ETIQUETA del doc, con backticks y dos puntos, es lo único que marca un prompt de verdad:
    # `Nanobanana Pro:` / `Veo 3.1:`. Nombrar el motor en prosa —o pegar una ruta larga entre
    # backticks— no alcanza.
    return bool(re.search(r"`(Nanobanana Pro|Veo 3\.1)\s*:`", bloque)
                and re.search(r"`[^`]{60,}`", bloque))


LARGO = re.compile(r"`([^`]{60,})`")
NOMBRE_IMG = r"\*\*(▸ [^*]{3,160}|[^*]{3,60})\*\*"


def prompts(texto, archivo, nombres_largos=False):
    """(nombre, prompt) de cada imagen: el nombre en negrita, y el prompt largo en backticks.

    El nombre puede ir solo en su línea (`**Mujer principal**`) o dentro de un encabezado
    (`### ▸ Imagen **Hombre del control remoto** (madre) — …`), y el prompt puede estar en la
    misma línea o hasta dos abajo. Antes solo se leía la primera forma: los docs que declaran
    la imagen con `###` pasaban **sin revisar**, que es peor que fallar.
    """
    out = []
    lineas = texto.splitlines()
    for i, l in enumerate(lineas):
        if "Audioline" in l:                        # eso es un bloque, no una imagen
            continue
        if l.lstrip().startswith(">"):              # prosa en cita: nunca declara una imagen
            continue
        # ⚠ 2026-10-01 — GATE CIEGO CORREGIDO: el tope de 60 dejaba SIN AUDITAR los b-roll de nombre
        # largo que emite `armar_bloques` («▸ c1-PASTILLAS-COCINA · hombre toma pastillas con agua en
        # la cocina» = 66): R68 20 de 34 y R69 49 de 70 pasaban sin revisar, con el gate en verde. Con
        # `nombres_largos=True` (el `▸` ya marca que es un nombre de imagen) entran TODOS. Al abrirlo
        # (OK de Leandro) se calibró para lo que antes no veía: el b-roll 3D no declara pose/mirada/
        # manos, el close-up de manos no declara postura, y la persona que mira a cámara con el frasco
        # es SELFIE/ACTING, no inserto de producto (cada uno con su nota más abajo).
        m = re.search(NOMBRE_IMG if nombres_largos else r"\*\*([^*]{3,60})\*\*", l)
        if not m:
            continue
        # ⚠ 2026-08-17: la ventana era de 3 líneas CONTANDO las vacías, así que bastó con emitir
        # una línea de nota entre el encabezado y el prompt —el `> **estilo:**` de b-roll— para
        # que 37 prompts dejaran de auditarse: el denominador cayó de 50 a 13 y el gate siguió
        # diciendo OK. Ahora las líneas vacías y las de cita no gastan presupuesto y la ventana
        # llega a 7 [[gates-ciegos-y-gates-que-mienten]].
        for j in range(i, min(i + 7, len(lineas))):
            cuerpo = l[m.end():] if j == i else lineas[j]
            if j > i:
                s = cuerpo.strip()
                if not s or s.startswith(">"):
                    continue                        # separador o nota: el prompt viene más abajo
                if re.search(NOMBRE_IMG if nombres_largos else r"\*\*[^*]{3,60}\*\*", cuerpo):
                    break                         # llegó el nombre siguiente: este no tenía prompt
            # Solo los prompts de IMAGEN (Nanobanana). Un `Veo 3.1:` es un CLIP de b-roll y tiene
            # otras obligaciones —movimiento de cámara, sin pies, micro-evento único—, no pose ni
            # mirada de avatar. Desde R35 el b-roll va al principio del doc y sin esto lo audita
            # con la vara equivocada.
            if "Veo 3.1:" in cuerpo:
                break
            # Un prompt de imagen se reconoce por su cierre `no ui.` / `no text.` — salvo el
            # 2D CREMA, que por definición LLEVA texto (el cartel) y por eso no cierra así.
            # Sin esta segunda puerta esos prompts no entraban al gate y quedaba ciego justo
            # en el formato donde el motor más inventa: el que escribe en pantalla.
            hallados = [p for p in LARGO.findall(cuerpo)
                        if "no ui" in p or "no text" in p
                        or re.search(r"\bsin texto\b", p, re.I)          # 3D golden: cierra en español
                        # producto Mentra en cuadro: desde 27-09 NO cierra en `no text.` (borra la
                        # etiqueta) — se reconoce por la apertura del avatar
                        or re.search(r"^\s*ugc,\s*iphone", p, re.I)
                        or re.search(r"\bfrascos? de gotero mentra\b", p, re.I)   # close-up 3D
                        or re.search(r"animaci[oó]n personificada 2d", p, re.I)]
            if hallados:
                out += [(archivo, m.group(1).strip(), p) for p in hallados]
                break
    # ---- GUARDA DEL DENOMINADOR (2026-08-14, R42): el regex del nombre topa en 60 caracteres,
    # así que un encabezado `### ▸ Imagen **<nombre larguísimo>**` no matchea y su prompt madre
    # pasa SIN REVISAR — en silencio, que es la forma exacta del gate ciego. Pasó al renombrar
    # las imágenes de c4/c6/c9 con nombres descriptivos de 65-77 caracteres: el conteo bajó de
    # 36 a 33 y nada avisó. Acá se detecta el encabezado huérfano y se marca en ROJO.
    for m in re.finditer(r"^#{2,4} ▸ Imagen \*\*([^*]{61,})\*\*", texto, re.M):
        out.append((archivo, "⛔ NOMBRE >60 CARACTERES — PROMPT SIN AUDITAR", m.group(1)[:80]))
    return out


todos = []
for f in ARGS:
    # 07-11: sin la línea de la etiqueta del frasco (H74+): se audita aparte, al final
    todos += prompts(_EM.sin_lineas(Path(f).read_text(encoding="utf-8")), Path(f).name, nombres_largos=True)

# --- El DETERIORO es del ANTES, y la derivada lo hereda literalmente ---------------------
# «Sobre «X»: el mismo hombre, misma cara…» arrastra las ojeras de la madre. Si la pieza
# testimonia un cambio (elipsis, cronología), la cara del DESPUÉS desmiente el testimonio.
# Se chequea solo el caso mecánico: madre con marcas de deterioro → derivada que no las levanta.
DETERIORO = r"(ojeras|cara de no haber dormido|demacrad|ojos hinchad|agotad|exhaust|cansancio en la cara)"
LEVANTA = r"(sin ojeras|descansad|sin (el )?cansancio|mejor color|cara relajada|se le fue el cansancio|recuperad)"
madres = {n: p for _, n, p in todos if not p.strip().startswith(("Sobre «", "Partí de"))}
for arch, nombre, p in todos:
    m = re.match(r"\s*Sobre «([^»]+)»", p)
    if not m:
        continue
    madre = madres.get(m.group(1).strip(), "")
    if re.search(DETERIORO, madre, re.I) and not re.search(LEVANTA, p, re.I):
        print(f"{nombre[:40]:<40}  !! hereda el DETERIORO de «{m.group(1)[:28]}» — si esta imagen "
              f"es el DESPUÉS, tiene que decir «sin ojeras / descansado»")

print(f"{'imagen':<40}{'pose':>6}{'mirada':>8}{'encuadre':>10}{'manos':>7}")
mal = 0
for arch, nombre, p in todos:
    if p.strip().startswith("Sobre «") or p.strip().startswith("Partí de"):
        continue                                   # derivada: hereda de la madre
    if p.strip().startswith(("Captura de pantalla", "Cartel", "Placa")):
        continue      # tarjeta de overlay: es un gráfico, no una toma — no tiene pose ni encuadre
    # El formato SIEMPRE es vertical 9:16: una «composición horizontal» deja franjas vacías
    # arriba y abajo (R37-NER1: oído a la izquierda, cerebro a la derecha → dos tercios del
    # cuadro vacíos y sin punto focal de entrada). Se declara la vertical, nunca la horizontal.
    if re.search(r"(composici[oó]n horizontal|formato horizontal|landscape|16:9)", p, re.I):
        mal += 1
        print(f"{nombre[:40]:<40}  !! COMPOSICIÓN HORIZONTAL declarada — el formato es vertical 9:16")
        continue
    # VOX-POP: la mirada va CASI a cámara, apenas fuera del eje, nunca «hacia el costado»
    # (la regla ya estaba en [[formato-voxpop-3personas]] y en R39 se escribió al revés).
    # De costado se lee como plano de recurso y se pierde la conexión; a cámara plena, como
    # testimonio. El disparador es que el prompt nombre a quien entrevista.
    if (re.search(r"quien (?:la |lo )?entrevista|entrevistador|el que pregunta", p, re.I)
            and re.search(r"(?:hacia|de|al) (?:el )?(?:costado|perfil|lado)", p, re.I)
            and not re.search(r"casi a c[aá]mara", p, re.I)):
        mal += 1
        print(f"{nombre[:40]:<40}  !! VOX-POP MIRANDO DE COSTADO — va «MIRANDO CASI A CÁMARA», "
              f"apenas fuera del eje")
        continue
    # EL TORSO DEL QUE HABLA VA HACIA CÁMARA (Leandro, 2026-08-12). Sólo se le exige a un prompt
    # con persona: un b-roll de espaldas que no mira al objetivo es válido y no cae acá.
    if re.search(CON_CARA, p, re.I):
        # «over the shoulder shot» = POSICIÓN DE CÁMARA (toma desde el hombro, Leandro 02-10), no un
        # torso girado: se quita antes de buscar el giro.
        giro = re.search(TORSO_GIRADO, re.sub(r"over the shoulder shot", "", p, flags=re.I), re.I)
        # `TORSO_NO_FRONTAL` va SIN re.I a propósito: la postura en mayúsculas es lo que
        # distingue a la persona de un objeto (ver el comentario del patrón).
        torcido = (re.search(TORSO_NO_FRONTAL, p) and re.search(MIRA_CAMARA, p, re.I))
        if giro or torcido:
            mal += 1
            que = (f"«{giro.group(0)}»" if giro
                   else f"«{re.search(TORSO_NO_FRONTAL, p).group(0)[:34]}» + mira a cámara")
            print(f"{nombre[:40]:<40}  !! TORSO GIRADO {que} — el que habla va DE FRENTE A "
                  f"CÁMARA; poné el prop detrás o al costado, no gires a la persona")
            continue

    # El frasco se NOMBRA, no se describe (Leandro, 2026-08-09): *«cuando el prompt referencia
    # el frasco gotero Mentra, debés decir "frasco de gotero Mentra" simplemente, no detallar»*.
    # Describir la etiqueta es exactamente lo que le da al motor material para inventarle texto
    # —«SERUMENTO ALMINESANT CIGNE»— y encima cada tanda le salía un frasco distinto.
    # ⚠ La regla es del frasco NUESTRO. En una COMPARATIVA hay frascos de terceros (R43-c8: tres
    # genéricos contra el gotero Mentra) y ésos **hay que describirlos**: si no se dice qué son,
    # el motor los dibuja igual que el Mentra y la comparación desaparece. Lo que no se describe
    # nunca es su ETIQUETA — el rótulo va declarado literal aparte, con su veto de sinónimos.
    m_fr = re.search(r"frascos?\s+(?:[aá]mbar\b|de\s+suplemento\b)"
                     r"|frascos?[^.]{0,40}?etiqueta\s+clara"
                     r"|frascos?[^.]{0,60}?texto\s+demasiado\s+chico", p, re.I)
    if m_fr and re.search(r"(gotero\s+Mentra|Mentra\s+Labs)", p, re.I) and \
            re.search(r"(gen[eé]ric|de\s+otra\s+marca|de\s+suplemento|de\s+farmacia|herbolario"
                      r"|melatonina|magnesio|ginkgo)", p, re.I):
        m_fr = None   # comparativa declarada: el de terceros se describe, el Mentra se nombra
    if m_fr:
        mal += 1
        print(f"{nombre[:40]:<40}  !! EL FRASCO SE DESCRIBE («{m_fr.group(0)[:38]}…») — va "
              f"«frasco de gotero Mentra» y nada más")
        continue
    # Un b-roll de PRODUCTO va en CLOSE-UP (Leandro, 2026-08-09): *«cuando es un b-roll del
    # producto, debe ser close-up, nada de plano medio cercano o nada»*. En plano medio el frasco
    # queda chico contra la mesa y el inserto no muestra nada — el cutaway existe para que se VEA
    # el producto. Venía copiado con «plano medio corto» desde R36: cuatro tandas seguidas.
    # ⚠ 2026-08-17: el gate miraba la PALABRA, no el objeto — un prompt que declara «sin ningún
    # frasco a la vista» (para que el motor no lo agregue) salía marcado como producto en plano
    # medio. Un prompt que NIEGA el producto no es un inserto de producto.
    niega_producto = re.search(r"sin (ning[uú]n |ninguna |)(frasco|gotero|etiqueta|producto)"
                               r"|ning[uú]n frasco a la vista|sin producto en cuadro", p, re.I)
    # ⚠ 2026-09-27 (R67-c1): una ESCENA con el producto como utilería GIGANTE (la mujer rompe un frasco
    # gigante con un palo de escoba) no es un inserto de producto: el plano medio es lo que deja ver
    # la acción. Un frasco «gigante» exime.
    escena_gigante = re.search(r"\bgigante\b", p, re.I) and re.search(r"\b(mujer|hombre)\b", p, re.I)
    # ⚠ 2026-10-01 (al abrir el gate a los b-roll de nombre largo, R68 c7-P01/P08 · R69 c6-P22): una
    # PERSONA que mira a cámara y muestra el frasco es un b-roll SELFIE/ACTING (estilos 4 y 5), no el
    # inserto de PRODUCTO (estilo 3): el plano medio es el de la referencia. El close-up se le sigue
    # exigiendo al frasco solo o a la mano con el frasco.
    # 03-10 (R70/R71): también la persona que NO mira a cámara y tiene el frasco en su escena (el médico
    # que se lo muestra al paciente, el pasajero con el frasco en la mesita) es ACTING de la referencia,
    # no el inserto de producto: el plano medio es el de su plano.
    persona_con_frasco = (re.search(CON_CARA + r"|\b(m[eé]dic[oa]|doctor|otorrino\w*)\b", p, re.I)
                          and (re.search(MIRA_CAMARA, p, re.I) or re.search(r"no mira[n]? a c[áa]mara", p, re.I)))
    if (re.search(r"\bfrasco\b|\bgotero\b|\betiqueta\b", p, re.I) and not niega_producto
            and not escena_gigante and not persona_con_frasco
            and re.search(r"plano medio|medium shot|plano general|medio corto|plano entero", p, re.I)
            and not re.search(r"\bde la cintura para arriba\b", p, re.I)):
        mal += 1
        print(f"{nombre[:40]:<40}  !! B-ROLL DE PRODUCTO EN PLANO MEDIO — va en CLOSE-UP, con el "
              f"frasco llenando el cuadro")
        continue
    # ---- TIER LIST: LA OTRA VARA (alta 2026-08-14, R42-c4) --------------------------------
    # El tier list que pidió Leandro es **texto por definición** —cuatro letras de fila y una
    # tarjeta por ítem—, así que la vara de la pizarra («va un dibujo, tope 5 rótulos») no le
    # aplica: si se le exigiera, el formato no existiría. Pero tampoco puede entrar por la
    # puerta de atrás: un prompt que dice «tablero de ranking» no contiene «pizarr» y sin esta
    # rama pasaba **sin ninguna revisión** — que es peor que fallar
    # ([[gates-ciegos-y-gates-que-mienten]]). Lo que un tier list sí necesita:
    #   · las CUATRO filas declaradas por su letra (si el motor las inventa, inventa el orden)
    #   · el TÍTULO escrito, porque es lo que acota qué se está rankeando (sin «PARA EL PITIDO»
    #     el cartel afirma algo que la marca no puede afirmar)
    #   · el cierre «Ninguna otra palabra», que es lo único que frena el relleno inventado
    #   · el veto de sinónimos, igual que cualquier rótulo declarado
    if re.search(r"tier list|tablero de ranking", p, re.I):
        falta = []
        filas = re.findall(r"«([SABCD])»", p)
        if len(set(filas)) < 4 and not p.strip().startswith("Sobre «"):
            falta.append("las 4 filas por su letra («S», «A», «B», «C»)")
        if not re.search(r"ninguna otra palabra", p, re.I):
            falta.append("«Ninguna otra palabra»")
        if not re.search(VETO_PUESTO, p, re.I):
            falta.append("el veto de sinónimos")
        if falta:
            mal += 1
            print(f"{nombre[:40]:<40}  !! TIER LIST sin: {', '.join(falta)}")
        continue
    # LA PIZARRA ES GRÁFICA, NO UN TEXTO (regla del 2026-07-28, sin gate hasta hoy). Un dibujo
    # grande tipo mapa conceptual + rótulos sueltos de 1-3 palabras, **máximo 5 por pizarra**;
    # nunca renglones ni listas de frases. Leandro, 2026-08-12: *«necesito que la pizarra tenga un
    # poco más de gráfico/dibujo en lugar de solo texto»*.
    # ⚠ El winner v18 hace justo lo contrario —escribe «SÍNTOMA 2 / L-TEANINA» y nada más— y por
    # calcarlo el c5 de R41 salió con cinco pizarras que eran listas. Un winner gana A PESAR de
    # sus errores: lo que se calca es la estructura, no el defecto.
    if re.search(r"(pizarra|pizarr[oó]n)", p, re.I):
        # el ancla de una derivada («Sobre «Pizarra 1 · …»») no es un rótulo de la pizarra
        cuerpo_p = re.sub(r"^\s*Sobre «[^»]+»", "", p)
        # UN RÓTULO CON FLECHA ES PARTE DEL DIBUJO, no texto suelto. El v13 acumula seis
        # («→ L-TEANINA», «→ GINKGO», …) colgando del corte del oído: son las etiquetas de un
        # diagrama, y el tope de 5 existe contra el pizarrón que se vuelve una LISTA. Sin esta
        # distinción el gate rechazaba el dispositivo del winner que hay que calcar.
        rot = [x for x in re.findall(r"«[^»]{1,26}»", cuerpo_p) if "→" not in x]
        # ⚠ UNA DERIVADA DESCRIBE EL CAMBIO, NO LA ESCENA (2026-08-20). El «va un dibujo» y el
        # color estratégico se le exigen a la MADRE, que es la que define la pizarra; una derivada
        # dice «nada se redibuja» + lo único que se agrega, y no tiene por qué repetir la palabra
        # «dibujo» ni volver a declarar la paleta. Con el tope de 40 palabras eso dejó de ser
        # gratis: al comprimir, estos dos chequeos pasaron de 26 a 39 marcas, **todas falsas**.
        # Mismo criterio que el gate de ANIMADO, que mira sólo el primer prompt.
        # ⚠ El marcador NO es el nombre —el parser ya le sacó el «(derivada ← …)»— ni las comillas
        # angulares, que a veces no están (`Sobre Pizarra 1:`). Se detecta por lo que una derivada
        # SIEMPRE dice: que arranca «Sobre <algo>» o que nada se redibuja.
        es_derivada = bool(re.match(r"\s*Sobre\s+[«A-ZÁÉÍÓÚ0-9]", p)
                           or re.search(r"(no se redibuja|nada se redibuja|CONTENIDO CAMBIÓ ENTERO)",
                                        p, re.I))
        if es_derivada:
            continue
        # 06-11 (Leandro, pizarra FACELESS): la MADRE es la pizarra EN BLANCO — el dibujo y el color los traen sus
        # derivadas. En mayúscula a propósito: «la etiqueta en blanco» del frasco dibujado no es una pizarra vacía.
        if re.search(r"\bEN BLANCO\b", p):
            continue
        if not re.search(r"(dibujad|dibujo|dibujit|trazo|mapa conceptual|esquema|croquis|ilustrad)",
                         p, re.I):
            mal += 1
            print(f"{nombre[:40]:<40}  !! PIZARRA SIN DIBUJO — es gráfica, no un texto: va un "
                  f"dibujo tipo mapa conceptual y rótulos sueltos")
            continue
        if len(rot) > 5:
            mal += 1
            print(f"{nombre[:40]:<40}  !! PIZARRA CON {len(rot)} RÓTULOS (tope 5) — la densidad "
                  f"la da el DIBUJO; los que ya se explicaron quedan sin rótulo")
            continue
        # EL COLOR DE LA PIZARRA ES ARGUMENTO, NO DECORACIÓN (Leandro, 2026-08-15: *«los que son
        # pizarra/pizarrón está bueno utilizar colores estratégicamente»*). Un dibujo entero en
        # tiza blanca obliga al espectador a leer TODO para saber qué mirar; con dos acentos
        # fijos, el ojo va solo al que importa. Código de la casa — siempre el mismo, en tiza o
        # en marcador:
        #   ROJO  = el problema (el pitido, la falla, la luz encendida, el dardo que erra)
        #   VERDE = resuelto / cubierto (la tilde, el dardo que acierta, la flecha del frasco)
        #   neutro (tiza blanca / marcador negro) = la estructura del dibujo
        #   AZUL  = sólo si hay un actor externo que distinguir (el ruido del mundo)
        # Tope: **2 acentos por estado**. Si todo tiene color, nada tiene color — y el motor
        # además empieza a inventar paleta por su cuenta.
        COLOR = r"(roj[ao]|verde|azul|amarill[ao]|naranja)"
        if not re.search(COLOR, cuerpo_p, re.I):
            mal += 1
            print(f"{nombre[:40]:<40}  !! PIZARRA SIN COLOR ESTRATÉGICO — declarar tiza/marcador "
                  f"ROJO en lo que falla y VERDE en lo resuelto (máx 2 acentos)")
            continue
        acentos = {m.group(0).lower().rstrip("ao") for m in re.finditer(COLOR, cuerpo_p, re.I)}
        if len(acentos) > 2:
            mal += 1
            print(f"{nombre[:40]:<40}  !! PIZARRA CON {len(acentos)} COLORES DE ACENTO (tope 2) — "
                  f"si todo tiene color, nada tiene color")
            continue
    # ⛔ NUNCA «LATINA», SIEMPRE «ARGENTINA» (Leandro, 2026-09-27: «en los prompt-avatar NUNCA
    # LATINA, SIEMPRE ARGENTINA»). «Latina» le da al motor una cara/acento genérico de catálogo; el
    # público y la voz son rioplatenses. Vale para persona real, derivada y 3D pixar.
    # Caso malo: «Médica latina 50 años» · caso bueno: «Médica argentina 50 años».
    if LATINA.search(p):
        mal += 1
        print(f"{nombre[:40]:<40}  !! NUNCA latina, SIEMPRE argentina (Leandro 27-09) — "
              f"«{LATINA.search(p).group(0)}» → argentina/argentino")
        continue
    # ⛔ PRODUCTO MENTRA EN CUADRO → SIN `no text.` (Leandro, 2026-09-27: «siempre que se trate de
    # producto Mentra, no podés 'no text.' ya que elimina la etiqueta/rótulo y no queremos eso»).
    # El motor obedece el «no text» también sobre el frasco: sale un gotero LISO, sin la etiqueta
    # de la marca. Con el frasco nombrado, el prompt no lleva ninguna guarda de texto.
    if (re.search(r"\bmentra\b", p, re.I)
            and re.search(r"\bno text\b|\bsin (ning[uú]n )?texto\b", p, re.I)):
        mal += 1
        print(f"{nombre[:40]:<40}  !! PRODUCTO MENTRA CON «no text.» — el motor le borra la "
              f"ETIQUETA al frasco; sacar la guarda de texto de este prompt")
        continue
    # Pedir «rótulos demasiado chicos para leerse» NO evita el texto: el motor los escribe igual
    # y por defecto EN INGLÉS. El póster del sueño de R38-c6 salió con «Sleep Stage / Time
    # (minutes)»; la lámina de R36 con «THE INNER'L EAR»; el winner l1 con «INTERNAL HATRED».
    # En una lámina, póster, pizarra o gráfico se declara SIN TEXTO y punto: la densidad la da
    # el dibujo. Si el rótulo hace falta, va en la EDICIÓN, con ficha medida.
    if (re.search(r"(l[aá]mina|p[oó]ster|poster|pizarr|gr[aá]fico|diagrama|infograf)", p, re.I)
            and re.search(r"(r[oó]tulos?|texto|etiquetas?)\s+(demasiado\s+)?"
                          r"(chicos?|peque[nñ]os?|ilegibles?|borrosos?|sin leerse)", p, re.I)):
        mal += 1
        print(f"{nombre[:40]:<40}  !! LÁMINA CON «RÓTULOS CHICOS» — el motor los escribe igual y "
              f"en inglés; declarar SIN NINGÚN TEXTO NI RÓTULO")
        continue
    # ⛔ TODO PROMPT QUE PIDE TEXTO EN CUADRO DECLARA EL IDIOMA (Leandro, 2026-09-22: «siempre que
    # generes avatar/imagen con texto, debes poner TEXTO SIEMPRE EN ESPAÑOL»). El default del
    # motor es el inglés y no avisa: el «EAR ANATOMY» de tinn2 y el «Tinnitus: Causes, Symptoms
    # and Management» de vid7 son exactamente lo que sale si no se declara. Vale la forma nueva o
    # la vieja de la casa («texto solo en español, nunca traducir al inglés»).
    # ⚠ La OTRA rama de la regla vale igual: declarar que NO hay texto. «sin ningún rótulo» +
    # `no text.` es una lámina sin letras, y ahí no hay idioma que declarar — exigírselo sería
    # pedir una guarda contra algo que el prompt ya prohibió.
    _sin_texto = re.search(r"(sin ning[uú]n (otro )?(r[oó]tulo|texto)|sin r[oó]tulos|"
                           r"sin texto|no text\.)", p, re.I)
    if (re.search(r"«[^»]+»|t[ií]tulo|r[oó]tulos?\b|escrito a mano|que dice", p, re.I)
            and not _sin_texto
            and not re.search(r"(texto siempre en espa[nñ]ol|texto solo en espa[nñ]ol|"
                              r"en espa[nñ]ol|nunca traducir)", p, re.I)):
        mal += 1
        print(f"{nombre[:40]:<40}  !! PIDE TEXTO EN CUADRO Y NO DECLARA EL IDIOMA — "
              f"agregar «TEXTO SIEMPRE EN ESPAÑOL» (el motor escribe en inglés por default)")
        continue
    # 2D CREMA (/prompteo §4): no es una toma de una persona, es una escena animada. No tiene
    # pose ni mirada ni manos, así que exigírselas obliga a escribir relleno para pasar el gate
    # — el clásico gate que se vuelve ciego por ser inaplicable. Se le exigen, en cambio, las
    # CUATRO cosas que este formato sí necesita y que si faltan el motor inventa.
    if re.search(r"animaci[oó]n personificada 2d", p, re.I):
        falta = [n for n, rx in (("protagonista", r"Protagonista en la composici[oó]n:"),
                                 ("título arr/ab", r"T[ií]tulo breve (arriba|abajo)"),
                                 ("fondo crema", r"[Ff]ondo color crema"),
                                 ("elemento esc.", r"Elemento esc[eé]nico:"),
                                 ("cartel literal", r"texto siempre tal cual exacto:"))
                 if not re.search(rx, p, re.I)]
        if falta:
            mal += 1
            print(f"{nombre[:40]:<40}  !! 2D CREMA sin: {', '.join(falta)}")
        continue
    # 3D GOLDEN (/croma-pip §2): un render de una cóclea, un frasco sobre negro o un haz de fibras
    # no tiene mirada ni manos, y pedirle «pose» obliga a inventarla. Se le exige lo que sí define
    # al formato — encuadre, la estética común y el cierre sin texto — y la POSE sólo cuando hay
    # una figura humana en la escena.
    if re.search(r"render 3d cinematogr[aá]fico", p, re.I):
        falta = []
        if not re.search(ENCUADRE, p, re.I):
            falta.append("encuadre")
        if not (re.search(r"fondo en penumbra", p, re.I) and re.search(r"dorado", p, re.I)):
            falta.append("estética penumbra+dorado")
        if not re.search(r"\bsin texto\b", p, re.I):
            falta.append("«Sin texto.»")
        if re.search(CON_CARA, p, re.I) and not re.search(POSE, p, re.I):
            falta.append("pose (hay figura en cuadro)")
        if falta:
            mal += 1
            print(f"{nombre[:40]:<40}  !! 3D GOLDEN sin: {', '.join(falta)}")
        continue
    # B-ROLL 3D (2026-10-01, al abrir el gate a los nombres largos): un «Render 3D médico…», un
    # «Escaneo 3D…» o un «3D pixar.» de b-roll es una ilustración, no la toma de una persona: no tiene
    # pose, mirada ni manos que declarar, y exigirlas ponía R68/R69 en rojo con 30 renders (el gate que
    # se vuelve inaplicable). Sólo los b-roll (`▸`): el elenco 3D que HABLA sigue con sus reglas.
    # ⚠ 2026-10-02 (R68 c3/c4 contra la auditoría): los CLIPS MUDOS de una pieza VO sobre b-roll
    # (`### ▸ Clip **NN · …**` del raw) también son b-roll, pero su nombre llega SIN `▸` («03 · …»):
    # un «Render 3d ultrarrealista: hombre de 28 años…» salía rojo por pose/mirada/manos, justo lo que
    # la regla de Leandro (01-10) dice NO agregarle a un render. Mismo trato que el `▸`.
    es_clip_vo = re.match(r"\s*\d{2}[a-z]? · ", nombre)
    if (nombre.lstrip().startswith("▸") or es_clip_vo) and re.match(
            r"\s*(render 3d|3d render|escaneo 3d|ilustraci[oó]n 3d|3d pixar|3d digital|3d m[eé]dic)", p, re.I):
        continue
    hay_cara = bool(re.search(CON_CARA, p, re.I))
    # ¿Es el prompt del que HABLA? Persona + mira a cámara. Ése va en el formato nuevo —elementos
    # por prioridad, sin posiciones—, así que no se le pide encuadre ni manos, y se le PROHÍBE la
    # coreografía. Un b-roll de espaldas o un close-up de producto no dicen «mirando a cámara» y
    # siguen con las reglas de siempre.
    if hay_cara and re.search(MIRA_CAMARA, p, re.I):
        # Desde el 2026-09-22 la POSICIÓN DE CÁMARA se declara (ver nota arriba): acá sólo
        # corta la COMPOSICIÓN, que es la que el motor no obedece.
        sobra = re.search(STAGING, p)
        if sobra:
            mal += 1
            print(f"{nombre[:40]:<40}  !! EL PROMPT DE AVATAR EXPLICA POSICIÓN «{sobra.group(0)[:34]}» "
                  f"— sólo se nombran los elementos importantes, en orden de prioridad")
        elif not re.search(POSE, p, re.I):
            mal += 1
            print(f"{nombre[:40]:<40}  !! sin POSE (sentada / de pie / apoyado)")
        continue
    # un close-up de MANOS no tiene postura que declarar (01-10: «Close-up de unas manos que tipean…»)
    solo_manos = re.search(r"(close-up|primer plano) de (una|unas|la|las|dos) manos?\b", p, re.I)
    # ⛔ 12-11 (Leandro, H74 c4: «no se ven ojos… 'super close-up en la boca, ojos off-screen'»): con ojos/cara FUERA de
    # cuadro no hay postura ni mirada que declarar. Exigirla fue la causa raíz de «mirada baja» → ojos en 13 de 14 tomas.
    sin_ojos = bool(_OS.CORTA_OJOS.search(p))
    tiene = [bool(re.search(POSE, p, re.I)) or bool(solo_manos) or sin_ojos,
             bool(re.search(MIRADA, p, re.I)) or not hay_cara or bool(solo_manos) or sin_ojos,
             bool(re.search(ENCUADRE, p, re.I)),
             bool(re.search(MANOS, p, re.I)) or not hay_cara
             or bool(re.search(SIN_MANOS, p, re.I))]            # sin persona despierta, no aplica
    if all(tiene):
        continue
    # ⚠ UNA DERIVADA HEREDA LAS CUATRO DE SU MADRE (2026-08-20). Dice «mismo encuadre, misma luz,
    # nada se redibuja» + el cambio: exigirle que vuelva a declarar pose, mirada, encuadre y manos
    # es pedirle que repita la escena, que es justo lo que la derivada NO debe hacer
    # [[imagenes-cambio-minimo-o-total]] — y con el tope de 40 palabras se paga en guardas. Se
    # imprime igual, marcada como heredada, para que no desaparezca del denominador.
    if re.match(r"\s*Sobre\s+[«A-ZÁÉÍÓÚ0-9]", p) or re.search(r"nada se redibuja", p, re.I):
        print(f"{nombre[:40]:<40}    (derivada: hereda pose/mirada/encuadre/manos de su madre)")
        continue
    mal += 1
    print(f"{nombre[:40]:<40}{'sí' if tiene[0] else 'NO':>6}"
          f"{'sí' if tiene[1] else 'NO':>8}{'sí' if tiene[2] else 'NO':>10}"
          f"{'sí' if tiene[3] else 'NO':>7}")
print(f"\n{mal} de {len(todos)} prompts madre incumplen algo")

# ---- VEO: EL MOVIMIENTO DE CÁMARA ABRE EL PROMPT -------------------------------------------
# Leandro, 2026-08-10: *«el movimiento de cámara en Veo 3.1 debe ponerse al principio de cada
# prompt»*. Es la misma mecánica del close-up: **lo que se declara primero manda**. Si el prompt
# arranca por la acción, el motor resuelve la acción y la cámara la inventa.
# ⚠ El token puede venir detrás de calificadores —la casa escribe «Slow push-in», «Very slow
# push-in», «Slow orbital dolly»—, así que se admiten hasta TRES, pero sólo de una lista
# cerrada: con `\w+` libre, «She tilts her head» pasaría y ahí la cámara va al final.
_CALIF = (r"(?:(?:slow|very|extremely|gentle|smooth|subtle|quick|wide|tight|macro|orbital|"
          r"handheld|steady|a|the|un[ao]?|muy|lent[oa])\s+){0,3}")
_MOV = (r"push-?\s?in|pull-?\s?back|travelling|tracking|dolly|pan\b|paneo|tilt|zoom|orbit|"
        r"[óo]rbita|crane|handheld|static|c[áa]mara |plano fijo|la imagen (?:tiembla|se mueve)|"
        r"contrapicado|cenital")
CAMARA_VEO = r"^" + _CALIF + r"(?:" + _MOV + r")"


def _veo_sin_camara(txt):
    """⚠ GATE CIEGO CORREGIDO (2026-08-12). El regex viejo era `Veo 3\\.1:\\s*\\n(.+)` — exigía
    que la línea de Veo empezara en el renglón SIGUIENTE. Pero `armar_bloques.py` la emite en UNA
    sola línea, entre backticks:  `Veo 3.1:` `La luz recorre…`  — así que el gate encontraba
    **0 de 14** líneas en el doc generado y no reportaba nada. Verde por no mirar, no por estar
    bien: en R41 las catorce llevaban la cámara al final y ninguna se marcó.
    Se aceptan las dos formas, y el chequeo cuenta cuántas MIRÓ para que un cero se vea
    ([[gates-ciegos-y-gates-que-mienten]])."""
    out, vistas = [], 0
    for m in re.finditer(r"`?Veo 3\.1:`?\s*(?:\n\s*)?`?([^`\n]+)", txt):
        linea = m.group(1).strip()
        if not linea:
            continue
        vistas += 1
        if not re.match(CAMARA_VEO, linea, re.I):
            out.append(linea[:110])
    return out, vistas


# ---- MECANISMO Y AUTORIDAD = ILUSTRACIÓN 3D ------------------------------------------------
# Leandro, 2026-08-10: *«mecanismo y reels/anuncios/videos autoridad siempre illustration 3d y
# esa gama»*. El 3D no es uno de tres estilos elegibles: se IMPONE en esos dos casos. Un
# mecanismo filmado como escena doméstica no explica nada.
# Se excluye la lámina/póster/cartel colgado en una pared: ahí la anatomía es escenografía de una
# escena real, no el inserto de mecanismo.
MECANISMO = (r"(c[oó]clea|o[ií]do interno|capilares|nervio auditivo|microcirculaci[oó]n|"
             r"vasos fin[ií]simos|vasos finos)")
# ⚠ «render» NO es la palabra que define un 3D (2026-08-20). Con el tope de 40 palabras se cae
# primero —no le dice nada al motor—, y sin ella este chequeo marcaba 12 prompts que SÍ eran 3D
# («3d digital, fondo neutro oscuro: …»). Se ancla en «3d <estilo>», que es lo que el prompt
# siempre trae, y no en un prefijo opcional.
# ⛔ Entre «3d» y la palabra del estilo puede haber adjetivos: el nombre de casa es
# «3D CINEMATIC GOLDEN», y exigirlas pegadas daba rojo falso en toda pieza que lo use.
ES_3D     = r"(ilustraci[oó]n 3d|3d m[eé]dica|render 3d|\b3d(?: \w+){0,2} (?:digital|cinemat\w*|golden|pixar))"
# La PIZARRA es escenografía, igual que la lámina y el póster: un oído dibujado en tiza detrás del
# que habla no es un b-roll de mecanismo, es el decorado del formato autoridad — y es exactamente
# lo que hace el winner v13. Sin `pizarr` acá, el gate mandaba a ilustración 3D el a-roll de la
# pieza cuyo dispositivo ES el pizarrón.
ESCENOGRAFIA = (r"(l[aá]mina|p[oó]ster|poster|cartel|cuadro colgado|en la pared|negatoscopio|"
                r"pizarr|tiza|marcador de tiza)")


TOPE_PALABRAS = 40

# La oración que TRANSCRIBE el cartel de la referencia, y la guarda de idioma/sinónimo. Las dos
# son texto DICTADO —por la referencia una, por la regla de la casa la otra—, no descripción
# elegida, así que no gastan presupuesto. Ver `_descripcion`.
DICTADO = re.compile(
    # ⚠ `\w*` y no `\b`: con `pizarr\b` no matcheaba «PIZARRA» —el borde de palabra cae después
    # de la «a», no de la raíz— ni «LÁMINAS» con `l[aá]mina\b`. El descuento quedaba en cero y el
    # rojo seguía, que es justo el modo de falla silencioso que el gate tiene que evitar.
    # 03-10 (R70/R71): la ENDCARD dicta sus textos en la frase del título/lista/píldora («Arriba título
    # dorado «…»; lista con checks «…»; al pie píldora «…»») — es la cláusula del cartel y no cuenta.
    r"([^.]*\b(l[aá]min\w*|p[oó]ster\w*|poster\w*|pizarr\w*|afiche\w*|cartel\w*|t[ií]tulo\w*|p[ií]ldora\w*|"
    r"cuadro colgado)\b[^.]*\.)"
    r"|(texto siempre en espa[nñ]ol[^.]*\.)"
    r"|(texto solo en espa[nñ]ol[^.]*\.)"
    r"|(sin reemplazar[^.]*\.)"
    r"|(no escribir[^.]*\.)"
    # 06-11 (Leandro): la cola fija de toda imagen Pixar «NO BLUR, 9:16.» la pone armar_bloques; es guarda, no descripción
    r"|(NO BLUR, 9:16\.)"
    # 12-11 (H74 c4): la oración «Super close-up en la boca, ojos off-screen, sin manos en cuadro.» también (off_screen.py)
    r"|(" + _OS.FRASE_RE.pattern + r")"
    # 16-11 (H77 ad2): «En cada mano: su mano derecha … .» también (manos.py: la pone armar_bloques, es guarda)
    r"|(" + _MA.FRASE_RE.pattern + r")", re.I)


def _descripcion(p):
    """-> (palabras de DESCRIPCIÓN, palabras totales).

    Lo que se mide contra el tope es lo que YO elijo decir. Se descuenta la transcripción de la
    lámina y la guarda de idioma: si se contaran, cumplir la regla de transcribir el cartel
    obligaría a romper la de las 40 palabras, y una de las dos quedaría siempre en rojo.
    """
    total = len(p.split())
    return len(DICTADO.sub(" ", p).split()), total


def _prompt_largo(txt, tope=TOPE_PALABRAS):
    """⛔ 40 PALABRAS MÁXIMO POR PROMPT DE IMAGEN (Leandro, 2026-08-20).

    Se cuenta **lo que se pega en el motor**: para la madre, lo que va entre backticks (la
    etiqueta `Nanobanana Pro:` es contabilidad nuestra); para una derivada, el texto entero
    incluido su «Sobre «X»:», que sí forma parte de la instrucción.

    ⚠ Lo que empuja un prompt por arriba del tope casi nunca es la descripción: son las GUARDAS
    («rótulos que dicen exactamente X, sin reemplazar ninguna palabra por un sinónimo y sin
    comillas» son 17 palabras) y la CONTABILIDAD (un nombre de imagen de siete palabras se paga
    en cada derivada que cuelgue de ella). Se comprimen las dos antes de tocar lo que se ve —
    la guarda no se elimina, que es lo que impide que el motor escriba otra cosa.

    ⛔ **NO CUENTA LO QUE DICTA LA REFERENCIA** (Leandro, 2026-09-22). El tope no es un límite de
    largo: es para **no explayarse en lo que sólo había que mencionar** — *«a veces mucho enfoque
    en algo lo hace el protagonista de la imagen»*. Por eso se mide el **presupuesto de
    DESCRIPCIÓN**, y quedan afuera las dos cosas que no elijo yo: la **transcripción de la lámina**
    (lo que el cartel de la referencia dice, rótulo por rótulo → [[lamina-de-fondo-se-transcribe]])
    y la **guarda de idioma/sinónimo**. Así el control sigue mordiendo donde importa: si me pongo
    a describir el ambiente, el mobiliario o la luz, salta igual.
    El informe imprime los dos números — descripción y total — para que se vea qué se descontó.
    """
    out = []

    def _de_quien(pos):
        # 05-10 (R72): tres prompts que empiezan igual («ugc, iphone shot. Mujer argentina 55…») no se distinguían
        # → se antepone el último encabezado «▸ …» (id del b-roll o imagen) antes del prompt
        h = re.findall(r"(?m)^.*▸.*$", txt[:pos])
        return re.sub(r"[*#`]", "", h[-1]).strip()[:48] + " · " if h else ""

    for m in re.finditer(r"Nanobanana Pro:`\s*`([^`]+)`", txt):
        n, tot = _descripcion(m.group(1))
        if n > tope:
            out.append(f"{_de_quien(m.start())}madre · {n} de descripción (total {tot}): «{m.group(1)[:60]}…»")
    for m in re.finditer(r"^> \*(Sobre «[^»]+»:.*?)(?=\*\n)", txt, re.M | re.S):
        n, tot = _descripcion(m.group(1))
        if n > tope:
            out.append(f"derivada · {n} de descripción (total {tot}): «{m.group(1)[:60]}…»")
    return out


def _animado_sin_personaje(txt):
    """ANIMADO = render 3D estilo PIXAR **con PERSONAJE** (Leandro, 2026-08-20).

    No es un esquema. La pieza 5 de la tanda FRÍO decía ANIMADO en la Matriz y sus prompts eran
    `3D digital representation. nervio auditivo con su cobertura` — un diagrama sin nadie adentro,
    que es exactamente el otro formato. El personaje **es la cosa real** (la venita, el nervio, la
    hoja de ginkgo), así que mostrarlo ES explicar el mecanismo: no hay nada que traducir después.

    Se mira **sólo la sección de una pieza cuyo título dice ANIMADO**, y dentro de ella **sólo el
    primer prompt de imagen** — el de la madre, que es el que define al personaje; los inserts de
    la pieza pueden no tenerlo.
    """
    out = []
    for sec in re.split(r"^#{2,4} (?=\d+ ·)", txt, flags=re.M)[1:]:
        titulo = sec.split("\n")[0]
        if "ANIMADO" not in titulo.upper():
            continue
        # 13-11 (H76 c1, matriz aprobada por Leandro «va así»): RÉPLICA de una referencia que ES voz en
        # off sobre b-roll 3D animado (ANIMADO2: un esqueleto mudo en su día, nadie habla en cuadro).
        # Réplica = calco del formato de la ref, así que no hay a-roll ni personaje que hable: el
        # «perfect lipsync» y el «un personaje por bloque» no tienen sujeto. Sólo con las DOS marcas que
        # escribe armar_bloques: el bloque «EL VO» (spec `vo_sobre_broll`) y «> Referencia `X`» (spec
        # `winner`). Un animado propio con VO, sin referencia, sigue cayendo (regla 06-11).
        if (re.search(r"^### ▸ \*\*EL VO\b", sec, re.M)
                and re.search(r"^> Referencia `[^`]+`", sec, re.M)):
            continue
        m = re.search(r"Nanobanana Pro:`\s*`([^`]+)`", sec)
        if not m:
            continue
        p = m.group(1).lower()
        falta = []
        if "pixar" not in p:
            falta.append("estilo pixar")
        # el personaje puede declararse de varias formas; alcanza una
        if not re.search(r"personificad|antropomorf|personaje|con ojos", p):
            falta.append("un PERSONAJE (personificado/antropomorfo, con ojos y boca)")
        # ⛔ Y EL PERSONAJE HABLA (Leandro, 2026-08-20: *«el animado es el personaje/personajes
        # hablando, no voz en off»*). En un animado la narración la lleva el personaje, así que la
        # madre va en `perfect lipsync`. Sin eso queda un muñeco mudo con una voz encima, que es
        # otro formato — y arrastra el guión: si el personaje ES la cosa real, habla en PRIMERA
        # persona (la pieza 5 de la tanda FRÍO decía «el nervio» en tres bloques, y puesto en su
        # boca sonaba a que hablaba de otro).
        if "lipsync" not in p:
            falta.append("`perfect lipsync` (en un animado habla el personaje, no una voz en off)")
        if falta:
            out.append(f"{titulo[:52]} — le falta: {' + '.join(falta)}")

        # ⛔ Y ES UN ELENCO: UNA IMAGEN POR BLOQUE (Leandro, 2026-08-20: *«el animado debe ser
        # múltiples personajes, cada personaje entra por bloque y habla; debes crear múltiples
        # imágenes»*). Con una sola imagen para once bloques el animado se convierte en una
        # ilustración fija con voz encima — que es el defecto que ya cortaba
        # [[imagenes-cambio-minimo-o-total]] para las pizarras, y acá pesa más porque el formato
        # ES el elenco. Se cuentan las imágenes distintas que declaran los bloques.
        # ⚠ los dos docs emiten la línea distinto — `▸ a-roll: **X**` y `▸ **a-roll: X**` — y con
        # una sola forma el gate encontraba 0 bloques y pasaba en verde (2026-08-20: la c7 de R46
        # tenía 4 imágenes para 7 bloques y no la marcó). [[gates-ciegos-y-gates-que-mienten]]
        # ⚠ 2026-09-23: la línea puede seguir con ` · ⏱ bloque corto…` — el nombre corta en `*`.
        bloques = re.findall(r"^▸ \*?\*?a-roll:\s*\*{0,2}([^*\n]+?)\*{0,2}(?:\s+·\s.*)?\s*$", sec, re.M)
        if bloques:
            distintas = len(set(bloques))
            if distintas < len(bloques):
                out.append(f"{titulo[:52]} — {len(bloques)} bloques y sólo {distintas} imagen(es): "
                           f"en un animado entra un personaje POR BLOQUE, así que va una imagen "
                           f"por bloque")
    return out


def _mecanismo_no_3d(txt):
    out = []
    for bloque in re.split(r"\n\s*\n", txt):
        # un bloque de diálogo NO es un prompt: el avatar puede NOMBRAR el oído interno todo lo
        # que quiera. El header `[UGC, FEMALE, …]` hacía que pasara por prompt y el gate mentía.
        if re.search(r"(Audioline:|Di[áa]logo:|Expresiones:)", bloque):
            continue
        # Un ENCABEZADO tampoco es un prompt. `### ▸ Clip **09 · la cóclea que se aquieta**` es su
        # propio bloque (va solo entre renglones vacíos), trae la palabra del mecanismo y no trae
        # el «Render 3D» — así que se marcaba solo. Mismo bug que ya se arregló en el chequeo del
        # gotero rosa: el filtro es el MARCADOR de prompt, no el contenido.
        if not _es_prompt(bloque):
            continue
        # …y un RÓTULO tampoco. Lo que va entre «comillas» es texto ESCRITO en un cartel, una
        # pizarra o una pantalla — no una ilustración del mecanismo. En R42-c6 la notebook dice
        # «OÍDO INTERNO» y el gate pedía que el prompt del avatar fuera un render 3D (2026-08-14).
        bloque = re.sub(r"«[^»]*»", " ", bloque)
        if (re.search(MECANISMO, bloque, re.I) and not re.search(ES_3D, bloque, re.I)
                and not re.search(ESCENOGRAFIA, bloque, re.I)
                and re.search(r"(ugc,\s*iphone|nanobanana|close-up|plano )", bloque, re.I)):
            out.append(" ".join(bloque.split())[:110])
    return out


# ---- GOTERO AFUERA = LÍQUIDO ROSA ----------------------------------------------------------
# Leandro, 2026-08-10: *«si el gotero (el palito con el líquido) está fuera del frasco, el
# líquido es de color ROSA (frutos rojos)»*. Dentro del frasco ámbar no se ve; en cuanto la
# pipeta sale, el color queda a la vista y el motor lo inventa —ámbar, transparente, verde— y
# ahí el producto del video deja de ser el producto real.
# Solo dispara cuando la pipeta está AFUERA: «frasco de gotero Mentra» cerrado no cuenta.
GOTERO_AFUERA = (r"(pipeta|gotero (de vidrio|ya |en la mano|sobre |cargad)|"
                 r"gotero .{0,40}(saliendo|fuera del frasco|entrando|bajo la lengua|"
                 r"debajo de la lengua)|(sostiene|sosteniendo) el gotero)")
ROSA = r"(ros[ao]|frutos rojos)"
# «Ninguna lleva el gotero en la mano» es la frase estándar de los docs de avatar: ahí el gotero
# NO está en cuadro. Un gate que la marca es un gate que miente.
GOTERO_NEGADO = r"(ningun[ao]s?\s+\w*\s*(lleva|tiene)|sin (el )?gotero|no lleva|nunca lleva)"


def _gotero_sin_rosa(txt):
    out = []
    for bloque in re.split(r"\n\s*\n", txt):
        # Mismo recaudo que `_mecanismo_no_3d`: **solo se miran PROMPTS**. Un bloque de diálogo, o
        # una línea de prosa del guión que nombra el gotero al pasar («la toma correcta del gotero
        # ya está en el banco»), no es un prompt y no tiene que declarar el color del líquido.
        # Sin esto el gate marcaba rojo por una línea de la PARTE 2 de R40 y `qa_reno` mentía.
        if re.search(r"(Audioline:|Di[áa]logo:|Expresiones:)", bloque): continue
        # El marcador, no el backtick: una línea de prosa con una RUTA entre backticks
        # (`…/Gotero_bajo_la_lengua_toma_correcta_r33.mp4`) pasa el largo mínimo y se colaba.
        if not _es_prompt(bloque): continue
        if (re.search(GOTERO_AFUERA, bloque, re.I) and not re.search(ROSA, bloque, re.I)
                and not re.search(GOTERO_NEGADO, bloque, re.I)):
            out.append(" ".join(bloque.split())[:110])
    return out


# ---- 3D ANATÓMICO COLOR REAL: subestilo del 3D DIGITAL (Leandro, 2026-11-07) ------------------
# Sale del análisis de specs JSON ajenos (anuncios MenLab): render médico con el tejido en su COLOR
# REAL, sobre fondo NEGRO neutro, en UNA de tres escalas — cuerpo translúcido (órgano) · atlas / en
# corte (sistema) · microscopía (célula). Hermano del «ESTADO ENFERMO» del 29-10. Lo que lo separa
# del 3D DIGITAL (fondo oscuro azulado, luminoso) y del GOLDEN (penumbra + dorado) es que NO lleva
# esa luz: si el prompt pide tonos dorados/azulados o glow, el motor vuelve a uno de los otros dos y
# el subestilo se pierde. El color de una SUSTANCIA (partículas doradas, gotas rosadas) sí vale: lo
# que se veta es la luz o el fondo teñidos. Sólo mira prompts que se declaran «Render 3d anatómico»,
# así que ningún doc anterior cambia de color.
ANATOMICO = r"render 3d anat[oó]mic"
ANAT_ESCALA = r"(transl[uú]cid|transparente|atlas|en corte|corte anat[oó]mic|microscop|c[eé]lula)"
ANAT_TONO_AJENO = (r"(penumbra|glow|resplandor|luminos|ne[oó]n|bloom|"
                   r"(fondo|tonos?|luz|gama)\s+(?:\w+\s+){0,2}?(azulad|dorad|golden))")
ANAT_PRODUCTO = r"(mentra|frasco|gotero)"


def _anatomico_incompleto(txt):
    out = []
    for m in re.finditer(r"Nanobanana Pro:`\s*`([^`]+)`", txt):
        p = m.group(1)
        if not re.search(ANATOMICO, p, re.I):
            continue
        falta = []
        if not re.search(r"color real", p, re.I):
            falta.append("«color real»")
        if not re.search(r"fondo negro", p, re.I):
            falta.append("«fondo negro neutro»")
        if not re.search(ANAT_ESCALA, p, re.I):
            falta.append("la escala (translúcido · atlas/en corte · microscopía/célula)")
        # con el frasco Mentra en cuadro NO va «no text»: le borra la etiqueta (Leandro 27-09)
        if not re.search(r"\b(no text|sin texto)\b", p, re.I) and not re.search(ANAT_PRODUCTO, p, re.I):
            falta.append("«no text.»")
        ajenos = []
        for a in re.finditer(ANAT_TONO_AJENO, p, re.I):
            if a.group(0) not in ajenos:
                ajenos.append(a.group(0))
        if ajenos:
            lista = ", ".join("«" + a + "»" for a in ajenos)
            falta.append(f"sobra {lista} (es la luz del 3D DIGITAL/GOLDEN)")
        if falta:
            out.append(f"{' · '.join(falta)} — «{p[:70]}…»")
    return out

# ---- ⛔ NINGUNA ESCENA SE AMBIENTA DE NOCHE (Leandro, 2026-08-18) --------------------------
# «prohibido guiones en la noche». Lo nocturno se CUENTA («de noche queda solo y ahí lo escuchás
# entero»), no se filma: una escena a oscuras da una imagen sucia, ruidosa y con la cara mal
# iluminada, que es lo contrario del UGC que funciona — y no hace falta, porque el avatar habla
# desde el DESPUÉS ([[avatar-estado-sigue-el-arco]]).
# ⚠ EXENTO el 3D: «penumbra y dorado» es el estilo 3D CINEMATIC GOLDEN, un render sobre fondo
# oscuro, no una escena nocturna. Marcar eso sería romper uno de los cuatro estilos de b-roll.
NOCHE = re.compile(r"\bde noche\b|\bnocturn|\bde madrugada\b|luz de velador|a la luz de la l[aá]mpara"
                   r"|con la luz apagada|a oscuras|\bde noche cerrada\b", re.I)
# ⚠ 2026-08-21: la exención sólo conocía «3d cinematográfico» EN ESPAÑOL, y el estilo de la casa
# se llama **3D CINEMATIC GOLDEN** — en inglés. Un prompt que abre «3D cinematic. negro y dorado»
# salía marcado como escena nocturna, que es exactamente el estilo que la exención existe para
# proteger. Se reusa `ES_3D`, que ya tolera los calificadores entre «3d» y la palabra del estilo.
NOCHE_EXENTA = re.compile(ES_3D + r"|render 3d|penumbra y dorado|negro y dorado"
                          r"|fondo (en penumbra|neutro oscuro)", re.I)


def _escena_de_noche(txt):
    out = []
    for bloque in re.split(r"\n\s*\n", txt):
        if re.search(r"(Audioline:|Di[áa]logo:|Expresiones:)", bloque): continue
        if not _es_prompt(bloque): continue
        if re.search(NOCHE_EXENTA, bloque): continue
        if re.search(NOCHE, bloque):
            out.append(" ".join(bloque.split())[:110])
    return out


# ---- EL RÓTULO DECLARADO NO ESTÁ BLINDADO: hay que VETAR el sinónimo (2026-08-14) ----------
# R42-c1: el prompt pedía el rótulo «LA SANGRE» y Nanobanana escribió «EL RIEGO» — la palabra
# que Leandro prohibió el 13-08. Salió en DOS clips y queda quemada en cuadro: no se arregla
# editando. El motor entiende el CONCEPTO y elige él la palabra, así que declarar la correcta
# no alcanza cuando el concepto tiene un sinónimo vetado: hay que nombrar el veto.
# Sólo se exige en prompts que DECLARAN un rótulo con un término de esta lista de riesgo.
VETADAS = ["riego", "tinnitus", "curar", "revertir", "cura"]
CONCEPTO_RIESGOSO = (r"«[^»]*\b(sangre|circulaci[oó]n|flujo|zumbido|pitido|o[ií]do|mejora|"
                     r"alivio|soluci[oó]n)\b[^»]*»")
# VETO_PUESTO se define arriba, junto a LARGO: lo usa también la rama TIER LIST.


def _rotulo_sin_veto(txt):
    out = []
    for bloque in re.split(r"\n\s*\n", txt):
        if re.search(r"(Audioline:|Di[áa]logo:|Expresiones:)", bloque): continue
        if not _es_prompt(bloque): continue
        if not re.search(r"(r[oó]tulo|cartel|escrito a mano|dice)", bloque, re.I): continue
        if not re.search(CONCEPTO_RIESGOSO, bloque, re.I): continue
        if re.search(VETO_PUESTO, bloque, re.I): continue
        out.append(" ".join(bloque.split())[:110])
    return out


# ---- …Y EL MOTOR ESCRIBE TAMBIÉN LAS COMILLAS (2026-08-14, R42-c2 verificado por frame) -----
# Usamos «» para decirle al motor QUÉ dice el rótulo, y Nanobanana entendió que las comillas son
# parte del rótulo: la etiqueta del primer frasco salió **«GiNKGO»**, guillemets incluidos,
# quemada en los siete clips. Las otras dos («MELISA», «SELENIO») salieron limpias — o sea que
# es aleatorio, que es lo peor: no se ve venir y no se arregla editando.
#
# No se puede sacar el «» del prompt: es la convención que estos gates parsean para saber qué
# texto se declaró. Así que se declara el veto **explícito**, igual que con los sinónimos: el
# texto va SIN las comillas angulares.
COMILLAS_OK = r"(sin las comillas|sin comillas|no escribir las comillas)"
ROTULO_CAPS = r"«([A-ZÁÉÍÓÚÑ][A-ZÁÉÍÓÚÑ0-9 ·:.,\-]{2,})»"


def _comillas_sin_veto(txt):
    out = []
    for bloque in re.split(r"\n\s*\n", txt):
        if re.search(r"(Audioline:|Di[áa]logo:|Expresiones:)", bloque): continue
        if not _es_prompt(bloque): continue
        # el ancla de una derivada («Sobre «Pizarra 1 · …»») no es un rótulo que se escriba
        cuerpo = re.sub(r"^\s*>?\s*`?Sobre «[^»]+»", "", bloque)
        if not re.search(ROTULO_CAPS, cuerpo): continue
        if re.search(COMILLAS_OK, cuerpo, re.I): continue
        out.append(" ".join(bloque.split())[:110])
    return out


# ---- B-ROLL: NUNCA PROMPTEAR TEXTO EN PANTALLA (Leandro 12-10, R75 ad3/ad4) ---------------------
# «en los b-rolls nunca promptear texto en pantalla o subtitulos. forman parte del proceso de edición».
# Un prompt de B-ROLL (entrada `**▸ id · título**` de `armar_bloques`) no pide cartel, rótulo, letrero,
# subtítulo, texto ni palabras entre «»: eso se pone en EDICIÓN y la ref queda como NOTA del plano.
# El «no text.» / «Sin texto.» de cierre NO cuenta. Se puede declarar en el doc `TEXTO EN B-ROLL DECLARADO:`.
_NEG_TXT = re.compile(r"\b(no text|sin texto|without (any )?text|no on-screen text|no captions|no subtitles)\b\.?", re.I)
_PIDE_TXT = re.compile(
    r"(cartel|r[oó]tulo|letrero|subt[ií]tulo|leyenda|\btexto\b|\btext\b|caption|on-screen|lettering|"
    r"\bescrit[oa]s?\b|\bdice\b|\breads?\b|\bsays?\b|placa con|banner)", re.I)


def _broll_pide_texto(txt):
    if re.search(r"TEXTO EN B-ROLL DECLARADO:", txt):
        return []
    out = []
    ent = None
    for l in txt.splitlines():
        m = re.match(r"\*\*▸ (\S+) · ", l)
        if m:
            ent = m.group(1)
            continue
        if l.startswith(("## ", "---")):
            ent = None
        if not ent or not re.match(r"`(Nanobanana Pro|Veo 3\.1):`", l):
            continue
        cuerpo = re.sub(r"^`(Nanobanana Pro|Veo 3\.1):`\s*`?", "", l)
        cuerpo = re.sub(r"^Sobre «[^»]+»:", "", cuerpo)
        cuerpo = _NEG_TXT.sub("", cuerpo)
        h = _PIDE_TXT.search(cuerpo) or re.search(ROTULO_CAPS, cuerpo)
        if h:
            out.append(f"{ent}: …{cuerpo[max(0, h.start()-40):h.end()+40].strip()}…")
    return out


# ---- EXPRESIONES: siempre «tono tranquilo» -------------------------------------------------
# Leandro, 2026-08-10: *«expresiones: tono tranquilo. siempre»*. `armar_bloques.py` ya lo emite
# fijo, pero los docs escritos A MANO (reels de calendario, one-offs) se llenan de direcciones
# de actuación —«se le afloja la cara», «enuncia el mito con distancia»— y el motor las
# SOBREACTÚA: un UGC sobreactuado deja de parecer una persona contando algo.
# 19-08: no es un default al que se le agrega algo, es LA línea (BLOQUES-Y-GENERACION); ver más abajo.
raw = "\n".join(Path(a).read_text(encoding="utf-8", errors="ignore") for a in sys.argv[1:]
                if Path(a).exists())
raw = _EM.sin_lineas(raw)   # 07-11: la línea de la etiqueta del frasco no la miden los gates viejos (ver al final)

sincam, veo_vistas = _veo_sin_camara(raw)
# Se imprime SIEMPRE el denominador: «0 de 0» no es verde, es ciego — que es exactamente lo que
# este chequeo venía haciendo en silencio.
print(f"\nVeo · movimiento de cámara al principio: {veo_vistas - len(sincam)}/{veo_vistas}")
if sincam:
    print(f"!! {len(sincam)} prompt(s) de Veo que NO abren con el movimiento de cámara — la 1.ª palabra (tras hasta 3 "
          f"de: slow · very · gentle · smooth · subtle · quick · macro · handheld · steady) tiene que ser: Static · "
          f"push-in · pull-back · tracking · dolly · pan · tilt · zoom · orbit · crane · handheld. Ej.: «Static camera.» · "
          f"«Slow push-in.» · «Tracking shot …» · «Handheld POV.» · «Macro static shot.» (NO: «Slow camera push-in», "
          f"«POV, …», «The camera follows…», «Animated infographic…», «Slow top-down push-in»):")
    # 05-10 (R72): se listaban sólo 6 de 9 y hubo que correr el gate otra vez para ver el resto → todos
    for l in sincam:
        print("   " + l)
    mal += len(sincam)

nomec = _mecanismo_no_3d(raw)
if nomec:
    print(f"\n!! {len(nomec)} prompt(s) de MECANISMO que no van en ilustración 3D:")
    for l in nomec:
        print("   " + l)
    mal += len(nomec)

sinveto = _rotulo_sin_veto(raw)
if sinveto:
    print(f"\n!! {len(sinveto)} prompt(s) con RÓTULO de concepto riesgoso y SIN el veto del "
          f"sinónimo (el motor escribe {'/'.join(VETADAS[:3])} por su cuenta):")
    for l in sinveto:
        print("   " + l)
    mal += len(sinveto)

sincom = _comillas_sin_veto(raw)
if sincom:
    print(f"\n!! {len(sincom)} prompt(s) que declaran un RÓTULO entre «» y no dicen que va SIN "
          f"las comillas (R42-c2: la etiqueta salió «GiNKGO», guillemets incluidos):")
    for l in sincom:
        print("   " + l)
    mal += len(sincom)

contexto_txt = _broll_pide_texto(raw)
if contexto_txt:
    print(f"\n!! {len(contexto_txt)} prompt(s) de B-ROLL que piden TEXTO en pantalla (Leandro 12-10: «en los b-rolls "
          f"nunca promptear texto en pantalla o subtitulos; forman parte del proceso de edición» — el cartel de la "
          f"ref va como NOTA DE EDICIÓN en la fila del plano):")
    for l in contexto_txt:
        print("   " + l)
    mal += len(contexto_txt)

largos = _prompt_largo(raw)
if largos:
    print(f"\n!! {len(largos)} prompt(s) de imagen de MÁS DE {TOPE_PALABRAS} PALABRAS "
          f"(Leandro, 2026-08-20). Antes de podar lo que se ve, comprimir las guardas de rótulo "
          f"y los nombres largos de imagen, que se pagan en cada derivada:")
    for l in largos:
        print("   " + l)
    mal += len(largos)

sinpj = _animado_sin_personaje(raw)
if sinpj:
    print(f"\n!! {len(sinpj)} pieza(s) ANIMADO sin PERSONAJE en la imagen madre — animado es "
          f"«render 3D estilo pixar + personaje», no un esquema (Leandro, 2026-08-20):")
    for l in sinpj:
        print("   " + l)
    mal += len(sinpj)

# ✅ 08-10 (Leandro: «había una regla para los prompts de 'siempre de día'. quiero que la quites»):
# la noche ya NO está prohibida. El detector queda por si se vuelve a prender.
GATE_NOCHE = False
denoche = _escena_de_noche(raw) if GATE_NOCHE else []
if denoche:
    print(f"\n!! {len(denoche)} prompt(s) con la ESCENA AMBIENTADA DE NOCHE — prohibido "
          f"(Leandro, 2026-08-18). La escena va de día; lo nocturno se CUENTA, no se filma:")
    for l in denoche:
        print("   " + l)
    mal += len(denoche)

sinrosa = _gotero_sin_rosa(raw)
if sinrosa:
    print(f"\n!! {len(sinrosa)} prompt(s) con el GOTERO AFUERA y sin declarar el líquido ROSA:")
    for l in sinrosa:
        print("   " + l)
    mal += len(sinrosa)

anat = _anatomico_incompleto(raw)
if anat:
    print(f"\n!! {len(anat)} prompt(s) de 3D ANATÓMICO COLOR REAL incompletos (Leandro 07-11: color real del "
          f"tejido · fondo negro neutro · una escala · sin la luz del DIGITAL/GOLDEN · no text):")
    for l in anat:
        print("   " + l)
    mal += len(anat)

# 12-11: se lee también el BLOQUE (`**[ET]** `… Expresiones: … ACCENT …``), no sólo el renglón propio, y la línea es
# FIJA (no «arranca en tono tranquilo»): sus dos excepciones salen del spec de al lado → scripts/comun/expresiones.py
malexp, totexp = [], 0
for a in ARGS:
    if Path(a).exists():
        m_, n_ = _EX.revisar(_EM.sin_lineas(Path(a).read_text(encoding="utf-8", errors="ignore")), _EX.spec_de(a))
        malexp, totexp = malexp + [(Path(a).name, *x) for x in m_], totexp + n_
if malexp:
    print(f"\n!! {len(malexp)} Expresiones fuera de la línea fija «{_EX.FIJA}» (19-08; excepciones sólo desde el "
          f"spec: `direccion_voz` en RÉPLICA y `off_screen`, 12-11):")
    for arch, pz, img, e, mot in malexp[:8]:
        print(f"   {arch} {f'c{pz} ' if pz else ''}{img or ''}: «{e[:70]}» — {mot}")
    if len(malexp) > 8:
        print(f"   … y {len(malexp) - 8} más")
    mal += len(malexp)
elif totexp:
    print(f"Expresiones: {totexp}/{totexp} en la línea fija")

# ⛔ LA TOMA DEL SELFIE (Leandro, 2026-09-27). Selfie EN ESPEJO = **se ve el smartphone en el
# encuadre sostenido por la mano** (el reflejo) → el prompt dice `selfie mirror shot` y el header
# del bloque `[UGC SELFIE MIRROR SHOT, …]`; selfie común (cámara frontal, el teléfono NO se ve) →
# `selfie shot` y `[UGC SELFIE SHOT, …]`. En R66-c2 los gimnasios de la referencia eran espejo y
# el prompt decía sólo «selfie shot». `armar_bloques` deriva el header del prompt; esto atrapa el
# doc escrito a mano y el prompt que describe el espejo sin declararlo.
ESPEJO = (r"\b(espejo|mirror|reflejo|reflection)\b|"
          r"(smartphone|celular|tel[eé]fono|iphone)[^.]{0,40}(visible|se ve|en (el )?(cuadro|encuadre|la mano))")
mal_toma = []
for arch, nombre, p in todos:
    declara = re.search(r"selfie mirror shot", p, re.I)
    if re.search(r"over the shoulder shot", p, re.I):   # toma desde el hombro (02-10): ni selfie ni espejo
        continue
    if re.search(ESPEJO, p, re.I) and re.search(r"selfie", p, re.I) and not declara:
        mal_toma.append(f"{nombre[:40]} — describe el ESPEJO / el teléfono en cuadro y no dice «selfie mirror shot»")
    if declara and re.search(r"(sin|no se ve (el )?)(tel[eé]fono|celular|smartphone)", p, re.I):
        mal_toma.append(f"{nombre[:40]} — «selfie mirror shot» pero niega el teléfono: en el espejo SE VE en la mano")
toma_de = {}
for _, nombre, p in todos:
    toma_de[nombre.strip()] = ("OVER THE SHOULDER SHOT" if re.search(r"over the shoulder shot", p, re.I)
                               else "SELFIE MIRROR SHOT" if re.search(r"selfie mirror shot", p, re.I)
                               else "SELFIE SHOT" if re.search(r"selfie shot", p, re.I) else "")
for _, nombre, p in todos:                       # la derivada sin toma propia hereda la de la madre
    m = re.match(r"\s*Sobre «([^»]+)»", p)
    if m and not toma_de.get(nombre.strip()):
        toma_de[nombre.strip()] = toma_de.get(m.group(1).strip(), "")
for m in re.finditer(r"a-roll: ([^*]+)\*\*[^\n]*\n\*\*\[[^\]]+\]\*\* `\[UGC( [A-Z ]+)?,", raw):
    img, hdr = m.group(1).strip(), (m.group(2) or "").strip()
    if img in toma_de and hdr != toma_de[img]:
        mal_toma.append(f"a-roll {img[:30]} — header «UGC {hdr or '(sin toma)'}» y el prompt es "
                        f"«{toma_de[img] or 'sin selfie'}»")
if mal_toma:
    print(f"\n!! {len(mal_toma)} TOMA DE SELFIE mal declarada (espejo = se ve el smartphone en la mano):")
    for l in dict.fromkeys(mal_toma):
        print("   " + l)
    mal += len(set(mal_toma))

# ⛔ PROMPTS CASI IDÉNTICOS (Leandro, 2026-10-01: «Si hay un prompt casi idéntico, volver a verificar en
# qué se diferencian cada plano y agregarlo a cada prompt»). Dos planos de la referencia descritos igual
# dan dos imágenes iguales y la réplica pierde un plano (R68-c1: jj1 planos 7 y 14, «hombre toma pastillas
# con agua» — uno en plano medio, resignado, luz cálida; el otro más cerrado, de perfil, frustrado).
# Se compara dentro de cada doc, sólo MADRES (la derivada es casi idéntica a propósito). Converge: deja de
# cortar cuando CADA prompt tiene ≥3 palabras propias que el otro no tiene.
_RUIDO = set("iphone shot text argentino argentina argentinos años plano medio mira miran cámara camara casa "
             "para como sobre desde hacia entre esta este unos unas".split())


def _propias(p):
    return set(re.findall(r"[a-záéíóúñü]{4,}", DICTADO.sub(" ", p).lower())) - _RUIDO


def _pieza_de(todos):
    """La PIEZA de cada prompt (el `## N · …` que lo contiene): se compara dentro de una pieza — el endcard
    de c5 y el de c6 son iguales a propósito. Los prompts salen en el orden del doc: búsqueda secuencial."""
    cab = [(m.start(), m.group(1)) for m in re.finditer(r"^## (\d+) · ", raw, re.M)]
    out, pos = [], 0
    for _, _, p in todos:
        i = raw.find(p, pos)
        if i < 0:
            i = raw.find(p)
        pos = max(pos, i)
        out.append(next((n for s, n in reversed(cab) if s <= i), "") if i >= 0 else "")
    return out


# La regla rige de R70 en adelante (se escribió el 01-10 con R68/R69 ya entregadas): en una tanda anterior
# los dos chequeos se IMPRIMEN como aviso y no cortan — sus imágenes ya están generadas.
_m_tanda = re.search(r"^# R(\d{2})\b", raw, re.M)
_REGLA_0110 = not _m_tanda or int(_m_tanda.group(1)) >= 70


def _casi_identicos(todos):
    piezas = _pieza_de(todos)
    madres = [(a + "#" + pz, n.strip(), p) for (a, n, p), pz in zip(todos, piezas)
              if not p.strip().startswith(("Sobre «", "Partí de", "Captura de pantalla", "Cartel", "Placa"))
              and not n.startswith("⛔")
              # 09-10, R74-c6: la derivada de pizarra arranca «Sobre Mentiras 1:» (sin «») — se reconoce
              # por el NOMBRE «(derivada ← …)», si no las 11 derivadas daban 4 gemelos falsos.
              and "(derivada" not in n and not re.match(r"Sobre [^:«]{1,60}:", p.strip())]
    out = []
    for i, (a1, n1, p1) in enumerate(madres):
        w1 = _propias(p1)
        for a2, n2, p2 in madres[i + 1:]:
            if a1 != a2 or n1 == n2 or p1 == p2:    # la misma imagen citada dos veces no es un gemelo
                continue
            w2 = _propias(p2)
            if len(w1) < 5 or len(w2) < 5:
                continue
            if len(w1 & w2) / len(w1 | w2) >= 0.7 and min(len(w1 - w2), len(w2 - w1)) < 3:
                out.append(f"«{n1[:34]}» ≈ «{n2[:34]}» — sólo difieren en: "
                           f"{', '.join(sorted(w1 - w2)) or '∅'} / {', '.join(sorted(w2 - w1)) or '∅'}")
    return out


todos_largos = todos      # desde el 01-10 `todos` ya trae los b-roll de nombre largo (ver `prompts`)
gemelos = _casi_identicos(todos_largos)
if gemelos:
    print(f"\n!! {len(gemelos)} par(es) de PROMPTS CASI IDÉNTICOS (Leandro 01-10) — volver a la referencia: "
          f"`python scripts/verificar/diferencia_planos.py <ref.mp4> <desde-hasta> <desde-hasta>` y agregar a CADA "
          f"prompt lo que ese plano tiene y el otro no (encuadre, postura, mirada, gesto, ropa, tono). Si es el "
          f"MISMO plano, es UNA imagen usada dos veces, no dos prompts:")
    for l in gemelos[:8]:
        print("   " + l)
    if _REGLA_0110:
        mal += len(gemelos)
    else:
        print("   (AVISO, no corta: tanda anterior a R70 — la regla es del 01-10)")

# ⛔ ÁNIMO de la persona que NO mira a cámara (Leandro, 2026-10-01: «verificar el tono de la imagen, y ánimo
# de la persona, como en c1-PASTILLAS-COCINA»). Un b-roll de acting existe para transmitir la EMOCIÓN (test:
# tapar el audio); «hombre toma pastillas con agua en la cocina» sin ánimo sale neutro, de catálogo. Sólo se
# exige a la persona que no mira a cámara (el que habla lleva su `Expresiones:` en el bloque).
ANIMO = (r"(amable|perdid[oa]|confiad|estresad|seren[oa]|desesperad|agobiad|sufrimiento|solemne|decidid|segur[oa]\b|pl[aá]cid|cansad|agotad|resignad|frustrad|abatid|preocupad|angustiad|fastidi|molest|irritad|tens[ao]|triste|"
         r"desanimad|dolorid|aturdid|desvelad|pensativ|concentrad|seri[ao]s?\b|aliviad|tranquil|relajad|content|"
         r"feliz|alegr|sonr[ií]|sonriente|sorprend|asustad|nervios|incómod|esc[eé]ptic|atent[ao]|ceño|gesto de|"
         r"expresi[oó]n|cara de|entusiasmad|ilusionad|emocionad|calm[ao]\b|en calma|"
         r"con (alivio|calma|fastidio|dolor|cansancio|preocupaci[oó]n|frustraci[oó]n))")
# 05-10 (R72): sólo MANOS en cuadro no actúan → no se les pide ánimo («Close-up manos de mujer…», «POV de mujer
# de pie: sus manos…», «…sólo la mano en cuadro»). Antes sólo se eximía «close-up de UNA mano(s)».
SOLO_MANOS = (r"(close-up|primer plano|macro)[:\s]+(de )?(una |la |unas |las |los )?manos?\b|\bPOV\b|"
              r"s[oó]lo (la|las) manos? en cuadro")
sin_animo = [n.strip()[:44] for _, n, p in todos_largos
             if not p.strip().startswith(("Sobre «", "Partí de"))
             and re.search(r"no mira[n]? a c[áa]mara|sin mirar a c[áa]mara", p, re.I)
             and re.search(r"\b(mujer|hombre|se[ñn]ora?|m[eé]dic[oa]|doctora?|otorrino\w*|enfermer[ao]|paciente)\b", p, re.I)
             and not re.search(r"(close-up|primer plano)( centrado)? de (una|la|unas|las|los) (manos?|oreja|ojos)|"
                               r"sin cara|de espaldas", p, re.I)
             and not re.search(SOLO_MANOS, p, re.I)
             # un render, una placa o un dibujo no actúan: el ánimo se le pide a la persona filmada
             and not re.search(r"\b3d\b|render|pixar|ilustraci[oó]n|radiograf|placa|endcard|animaci[oó]n", p, re.I)
             and not re.search(ANIMO, p, re.I)]
if sin_animo:
    print(f"\n!! {len(sin_animo)} persona(s) que NO mira(n) a cámara SIN ÁNIMO declarado (Leandro 01-10) — el ánimo "
          f"sale del plano de la referencia (`_PREFLIGHT.md`, campo «ánimo»): 1-2 palabras de esta lista (raíz): "
          f"cansad · agotad · resignad · frustrad · molest · angustiad · agobiad · preocupad · triste · desvelad · "
          f"pensativ · seren · tranquil · relajad · aliviad · content · feliz · sonriente · segur · decidid · "
          f"entusiasmad · emocionad · calm:")
    for l in dict.fromkeys(sin_animo):
        print("   " + l)
    if _REGLA_0110:
        mal += len(set(sin_animo))
    else:
        print("   (AVISO, no corta: tanda anterior a R70 — la regla es del 01-10)")


# ⛔ ETIQUETA DEL FRASCO DICTADA (Leandro 07-11, desde H74 — `scripts/comun/etiqueta_mentra.py`). Todo prompt con el
# frasco Mentra lleva la línea EXACTA de la etiqueta (Nanobanana) / «las letras no cambian» (Veo); la pone
# `armar_bloques`. Corta si falta o si viene retocada (deriva = el motor vuelve a inventar letras). H70-H73 no se miden.
# Los gates de arriba la ven SACADA (`raw`/`todos` sin la línea): no es descripción, ni texto en pantalla, ni rótulo.
etq_mal, etq_vistos = [], 0
for f in ARGS:
    if not Path(f).exists():
        continue
    tx_ = Path(f).read_text(encoding="utf-8", errors="ignore")
    if not (_EM.aplica(Path(f).resolve()) or _EM.aplica(tx_)):
        continue
    for _, nombre, p in prompts(tx_, Path(f).name, nombres_largos=True):
        if _EM.con_frasco(p):
            etq_vistos += 1
            r = _EM.revisar(p)
            if r:
                etq_mal.append(f"{re.sub(r'[*#`▸]', '', nombre).strip()[:40]} · {r}: «{_EM.sin_lineas(p)[:50]}…»")
    for m in re.finditer(r"`Veo 3\.1:`\s*`([^`]+)`", tx_):
        if _EM.con_frasco(m.group(1)):
            etq_vistos += 1
            r = _EM.revisar(m.group(1), veo=True)
            if r:
                etq_mal.append(f"Veo · {r}: «{m.group(1)[:50]}…»")
if etq_vistos or etq_mal:
    print(f"\nEtiqueta del frasco Mentra dictada (H74+): {etq_vistos - len(etq_mal)}/{etq_vistos}")
if etq_mal:
    print(f"!! {len(etq_mal)} prompt(s) con el frasco Mentra SIN la línea exacta de la etiqueta — regenerar el doc con "
          f"armar_bloques (la pone sola); no se retoca. Doc escrito a mano → copiar LINEA_NB / LINEA_VEO de "
          f"scripts/comun/etiqueta_mentra.py. Foto a adjuntar: {_EM.FOTO}")
    for l in etq_mal:
        print("   " + l)
    mal += len(etq_mal)

sys.exit(1 if mal else 0)
