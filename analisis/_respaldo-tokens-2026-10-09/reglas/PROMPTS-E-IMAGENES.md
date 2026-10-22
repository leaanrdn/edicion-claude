# PROMPTS E IMAGENES

> **Leer cuando:** Escribir PROMPTS de imagen (Nanobanana) o de video: avatar, cámara, lámina, gotero, frasco, noche/calle, pizarra/pizarrón, animado, comparativa, reparto de imágenes por bloque.
> Texto completo de cada regla, movido de `CLAUDE.md` el 2026-09-25 (ahí queda UNA línea por regla).
> Si una línea de `CLAUDE.md` y este texto discrepan, **manda este texto**. Regla nueva de este tema → acá.

- ⛔⛔⛔ **RÉPLICA = PLANO A PLANO DE LA REFERENCIA, CON SU ESTILO** (Leandro 30-09: *«es clave ese
  sistema para el análisis/replicación de videos de referencia»*). Cada plano de la referencia es UN
  clip nuestro, en el MISMO orden, con el mismo ESTILO (selfie · selfie espejo · POV mano · filmado por
  otro · 3D pixar · 3D médico · 2D · radiografía · producto · endcard), IMAGEN fija o VIDEO, fondo
  (color liso, gimnasio, cabina) y resaltado (oído→cerebro en naranja). Lo da
  `scripts/verificar/planos_referencia.py` (corta con el detector de escena de ffmpeg de
  `analizar-anuncio` y Gemini describe cada plano con audio; cadena de modelos si se agota la cuota) o
  `scripts/verificar/preflight_referencias.py Downloads/RNN` para toda la tanda. Sólo cambia lo
  nuestro (producto Mentra, nada de parche/caja Tinicalm, puertas adentro).
  Caso R68-c2 (jj2, 9 planos): se había armado como 12 selfies del MISMO living + 3D del banco; la
  referencia era: cerebro dividido rojo/verde (IMAGEN) · selfie ESPEJO en gimnasio, buzo con capucha ·
  POV producto en mano · 3D pixar trabajador de fábrica tocándose el oído · selfie en cabina de camión
  con chaleco y producto · perfil con oído→cerebro resaltado NARANJA sobre fondo TURQUESA · 3D pixar
  aplicando el producto, fondo liso · selfie en el living con el producto · endcard.
  ⚠ El estilo que lee la máquina puede fallar (en jj2 leyó «3D médico» donde Leandro vio «2D
  radiografía», y «2D» donde vio «pixar»): con la descripción de Leandro, manda Leandro.
- ⛔⛔ **RÉPLICA DE UNA REFERENCIA: el avatar tiene el SEXO y la EDAD de la referencia** (Leandro
  30-09, «R68-c1 ES FEMALE»). En R68 se le propuso a Leandro «hombre (Recomendado)» para diferenciar
  de c6 contra una referencia mujer; dijo que sí sobre la recomendación y 2 días después lo corrigió
  (re-armado de spec, guión, bloques y PDF). La variedad NO es motivo para cambiar sexo/edad: sólo se
  cambia si Leandro lo pide de entrada, y en la pregunta la opción recomendada es la de la referencia.
  Y **«mira a cámara» ≠ habla**: si en la referencia no hay lipsync, es VO sobre b-roll — se mide con
  `scripts/verificar/planos_referencia.py` antes de escribir (R67-c1, R68-c2).

- **La imagen (Nanobanana/avatar) es el OPENING FRAME del clip de Veo**, y **Veo nunca escribe ni
  dibuja**: el grafismo ya viene resuelto en la imagen. Memoria `imagen-es-opening-frame`.
- **IMÁGENES DE UNA TANDA — el test primero:** *¿hay LIPSYNC/modulación de boca?* Sí →
  **a-roll**, lleva imagen declarada. No → **b-roll**, insert mudo, **lista aparte** (no es sobre el
  audio: una voz en off sobre alguien que no modula es b-roll, y un personaje animado que habla en
  cuadro va en `perfect lipsync`) (en A10 el frasco genérico
  va solo en cuadro: es b-roll). Por formato: talking-head **1** · animado **una por entrada de
  personaje o cambio de cuadro** · faceless **cero**. Una imagen por **cambio real de cuadro**
  —personaje nuevo, otro fondo, otro ángulo, otro encuadre—, ni de más ni de menos; lo que pasa
  DURANTE el clip lo hace Veo, no es imagen nueva. La derivada se escribe como **modificación
  anclada** (*«Sobre «X»: … Mismo encuadre, mismo fondo, misma luz»*) porque Nanobanana re-genera
  en vez de editar, y siempre describiendo un **estado**, nunca un proceso. Nombres **por
  característica** («Gotero con la B12»), nunca códigos; lo ya creado va sin prompt. El doc se
  ordena **por clip**, encabezado empezando por el bloque, con tabla índice y el b-roll al final.
  Memoria `variedad-imagenes`.
- **⛔ TODO PROMPT DE IMAGEN VA EN 40 PALABRAS COMO MÁXIMO** (Leandro, 2026-08-20). Se cuenta
  **lo que se pega en el motor**: en la madre, lo de adentro de los backticks (la etiqueta
  `Nanobanana Pro:` es contabilidad nuestra); en una derivada, el texto entero **con su
  «Sobre «X»:»**, que sí es instrucción.
  ⚠ **Lo que empuja un prompt arriba del tope casi nunca es lo que se ve.** Son (a) **las
  GUARDAS** —«rótulos que dicen exactamente X, sin reemplazar ninguna palabra por un sinónimo y
  sin comillas» son 17 palabras— que se **comprimen, nunca se eliminan**, porque son lo que impide
  que el motor escriba otra cosa; y (b) **la CONTABILIDAD** —un nombre de imagen de siete palabras
  se paga en CADA derivada que cuelgue de él—. Con nombres de imagen de **una palabra** el
  presupuesto vuelve solo al contenido: ése es el arreglo estructural, recortar adjetivos no
  alcanza.
  **El orden al escribir:** estilo · lugar · personaje · quién habla · acento de color · los
  cierres `no text. no ui. no blur.` — y recién ahí el ambiente, que es lo primero que se cae.
  Lo corta `qa_prompts_imagen.py` (`TOPE_PALABRAS = 40`).
  ⚠ **El corpus es anterior a la regla**: R44 pasa 27 de 28 prompts, R45 52 de 55, R46-FRIO 44 de
  47 — y R45 ya está filmada, así que ahí el prompt mide el pasado. Aplicarla hacia atrás es una
  decisión, no un arreglo automático. Memoria `prompt-imagen-40-palabras`.
- ⛔⛔ **MISMA PERSONA, OTRO FONDO → EL 2º PROMPT DICE DÓNDE SE REUBICA Y QUÉ HAY DETRÁS** (Leandro, 2026-09-27:
  *«si la misma persona del a-roll cambia de fondo (no necesariamente de espacio/escenario, sino de por ejemplo en
  un plano está junto a la ventana, y en el próximo plano está a contraluz y otros elementos en la habitación), al
  segundo prompt-avatar debes explicar dónde se reubica y qué elemento/s importantes hay en el fondo»*). Aplica aunque
  sea la misma habitación. Cuando cambia el lugar de la persona dentro del cuarto, o la luz (ventana → contraluz),
  el prompt del plano nuevo nombra:
  (1) **dónde está parada/sentada ahora** (ej. «ahora de espaldas a la ventana, a contraluz»);
  (2) **los 1-3 elementos del fondo que se ven** (ej. «detrás, la cama y una lámpara»).
  Es una EXCEPCIÓN a «fondo sin detallar si no es protagonista»: sin esto, Veo o Nanobanana inventan otro cuarto o
  repiten el fondo de la madre. Cuenta dentro de las 40 palabras. Si es una derivada anclada, va como la
  modificación («Sobre «X»: ahora junto a …, detrás …»).
- ⛔ **LA POSICIÓN DE CÁMARA SÍ SE DECLARA — deroga en parte la regla de abajo** (Leandro,
  2026-09-22, sobre R64/R65): *«replica la posición de la cámara: distancia con respecto al
  avatar, hasta qué parte del cuerpo se ve, altura de los ojos o pecho o cuello o barbilla»*.
  **Son dos cosas distintas y estaban en la misma bolsa**: la POSICIÓN DE CÁMARA (distancia ·
  recorte del cuerpo · altura del lente) **se declara siempre**; lo que sigue prohibido es la
  **COMPOSICIÓN** —tercios, bordes del cuadro, `subject a la izquierda`—, que es lo que el motor
  no obedece. Al replicar una referencia, el encuadre es lo primero que se copia: es lo que hace
  que la pieza se parezca al original.
  ⚠ **Y el FONDO se nombra SIN DETALLAR cuando no es protagonista**: *«en consultorio»*, no
  «consultorio con lámina del oído y escritorio» — *«si detallas mucho, Nanobanana le da mucha
  importancia a eso en la imagen»*. Es la misma regla de «los elementos compiten», aplicada al
  lugar. Si el fondo SÍ argumenta (los estantes de la farmacia), ahí se describe.
  ⛔ **LA LÁMINA/PIZARRA SE TRANSCRIBE: QUÉ DICE, NO CÓMO ESTÁ DIBUJADA** (Leandro, 2026-09-22).
  Es el **límite de la regla de arriba, y me la comí**: en R64·c1 reduje la pizarra «Anatomía del
  oído» a *«en consultorio»* **citando esta misma regla**, con `no text.` — le pedí al motor que
  no escribiera lo único que el cuadro debía decir. El criterio no es fondo-vs-sujeto: es **si el
  elemento pesa en el encuadre**; una lámina detrás de una autoridad pesa siempre. **Sin
  declararla el motor la llena EN INGLÉS** —tinn2 trae «EAR ANATOMY», vid7 su póster entero—, así
  que **se ADAPTA al español y al ángulo**, y todo prompt con texto cierra con **`TEXTO SIEMPRE
  EN ESPAÑOL`** + el veto de sinónimo. Dos ramas: **rótulos enteros en español, o NINGÚN RÓTULO**.
  ⛔⛔ **Pero va el TÍTULO y los RÓTULOS, nada más** (*«recortá considerablemente lo que
  corresponde al dibujo»*). **Verificado con el A/B**: describiendo el dibujo —técnica, colores,
  «subrayado en rojo», «rótulos con flecha»— **la pizarra se come el cuadro**, el médico queda
  chico y el dibujo sale **garabateado**: 18 palabras que compran un defecto. Es «los elementos
  compiten» dentro del elemento. Forma: *«Detrás, una pizarra con un dibujo del oído, el título
  «Anatomía del oído» y los rótulos «Oído externo»…»* (43→25 palabras).
  ⭐ **Y ACLARA QUÉ MIDE EL TOPE DE 40: la DESCRIPCIÓN, no el largo** — *«es para que no te
  explayes en temas que deben ser mencionados y no detallados; mucho enfoque en algo lo hace el
  protagonista»*. Cumplir una rompía la otra, así que **no cuenta lo que no elijo yo**: la
  cláusula del cartel y la guarda de idioma. El resto sigue contra 40 y sigue cortando (explayarse
  en el ambiente da 81 → rojo). `qa_prompts_imagen.py::_descripcion` imprime los dos números.
  Memoria `lamina-de-fondo-se-transcribe`.
  `qa_prompts_imagen.py` ya no corta por altura de cámara ni por recorte corporal (sí por
  composición). Memoria `posicion-de-camara-se-declara`.
- **EL PROMPT DE AVATAR NOMBRA ELEMENTOS, NO EXPLICA POSICIONES** (2026-08-12; ⚠ **la parte de
  cámara quedó derogada arriba el 2026-09-22**): lleva **la
  persona · EL elemento que la pieza necesita que se vea · la luz**, y el orden ES la prioridad —
  *«persona sentada junto a audiómetro»*. **Fuera** «de la cintura para arriba» y todo encuadre
  por parte del cuerpo, los tercios, los bordes del cuadro, `subject a la izquierda`,
  `camera at eye level`, «a la altura de la cabeza». Nanobanana **no compone por instrucción**.
  **Y los ELEMENTOS FÍSICOS compiten:** *«cuando nombrás "agarrado de otra silla" o "gran
  ventana", Nanobanana le da un lugar importante y el audiómetro se ve muy pequeño»* — nombrar un
  objeto ES pedirlo, así que el ambiente lo trae el lugar («en una cabina de audiometría») y lo
  secundario que importe de verdad va como **b-roll**. ⚠ **La luz NO compite**: describirla es
  válido mientras sea mínima (`luz de cabina pareja y fría`, `luz de mañana cálida`); lo único
  prohibido es nombrar su **fuente** como objeto («entrando por un ventanal»). Es objeto vs.
  cualidad, no cantidad de texto. Sigue declarándose pose y mirada. Lo corta `qa_prompts_imagen.py`; **los prompts sin persona mirando a cámara (b-roll,
  producto, 3D) no cambian**, incluido el close-up obligatorio del producto.
  Memoria `prompt-avatar-elementos-no-posiciones`.
- **EL TORSO DEL QUE HABLA VA HACIA CÁMARA** (2026-08-12): *«siempre torso hacia cámara, no gira
  la cabeza por sobre el hombro»*. **Veo sostiene el opening frame**, así que un cuello torcido
  queda torcido los ocho segundos. Aparecía por querer dirigir la puesta —girar a la persona hacia
  el prop—, que es justo lo que la regla de arriba elimina: el prop **se nombra al lado**
  (`sentada junto al audiómetro`), y si es chico va **en la mano**. Lo corta
  `qa_prompts_imagen.py`: rojo con *por encima del hombro* / *girando la cabeza*, y con *tres
  cuartos / perfil / costado / espaldas* **+ mira a cámara**. Un b-roll de espaldas que NO mira a
  cámara sigue siendo válido. Memoria `avatar-torso-hacia-camara`.
- **Prompt de avatar (imagen):** `ugc, iphone shot.` + características + `frasco de gotero Mentra en mano`
  (si aplica) + `no text.` — ⛔ **salvo que haya producto Mentra en cuadro.**
- ⛔ **SELFIE EN ESPEJO ≠ SELFIE** (Leandro, 2026-09-27). En espejo **se ve el smartphone en el
  encuadre sostenido por la mano** (el reflejo): prompt `ugc, iphone selfie mirror shot.` y header
  del bloque `[UGC SELFIE MIRROR SHOT, MALE, 38, ARGENTINIAN.]`. Selfie común (cámara frontal, el
  teléfono no se ve): `selfie shot` y `[UGC SELFIE SHOT, …]`. El header lo deriva `armar_bloques`
  del prompt (la derivada sin toma propia hereda la de su madre); `qa_prompts_imagen` corta el prompt
  que describe el espejo/teléfono en cuadro sin decir `selfie mirror shot` y el header que no
  coincide con su imagen. En la referencia se mide sin mirar: `leer_frames.py <frames> --pregunta
  "…espejo (se ve el smartphone en la mano) | selfie | filmada por otro"`. R66-c2: gimnasios =
  espejo, camioneta = selfie.
- ⛔ **El OBJETO CON EL QUE TRABAJA el avatar de la referencia también va al prompt** aunque no
  esté en la mano (Leandro 27-09, R66-c5: «no mencionás el portátil» — la ficha n5 decía «sentada
  con laptop» y el prompt lo perdió). Todo objeto de la línea AVATAR/LUGAR de la ficha que la persona
  USA se nombra; `objeto_en_mano.py` lo reporta como «delante:». Si pasa las 40 palabras, se comprime
  lo demás, no se saca el objeto.
- ⛔ **OBJETO EN MANO DE LA REFERENCIA → al prompt del avatar, con el BLOQUE donde aparece y donde
  desaparece** (Leandro, 2026-09-27: *«si el avatar a-roll a partir de cierto momento tiene algo en
  mano, ponerlo en prompt-avatar y desde qué bloque aparece (y si deja de aparecer también)»*).
  **Se mide sin mirar frames:** `python scripts/verificar/objeto_en_mano.py <ref.mp4>` sube el video
  entero a Gemini en UNA llamada y devuelve los tramos `desde-hasta · objeto` del que habla (0 tokens
  de imagen; ~1 min por video; tope gratis 20 pedidos/día). El segundo del cambio se ubica en el
  guión con Whisper sobre ~12 s alrededor (o `--transcript` si ya está el .json). Se traduce: lo de
  la competencia (parche, sobre, caja Tinicalm) → **frasco de gotero Mentra**; y el producto **no
  entra antes de que la voz lo nombre** (si la referencia lo muestra antes, se corre al bloque que
  nombra Mentra). En el spec: madre + derivada `«Sobre «X»: mismo … ahora sostiene un frasco de
  gotero Mentra…»` con `mapa` por bloque y `"objeto_en_mano": true` (exime del tope-2 de pizarra en
  `armar_bloques`); si lo suelta, el `mapa` vuelve a la madre. **En el PDF** se indica SÓLO en la
  casilla «#» de BLOQUES DE PRODUCCIÓN de los bloques que llevan el objeto: nombre de la derivada en
  AZUL y NEGRITA (nunca en el ÍNDICE; lo hace `pdf_produccion_desde_bloques.py`). Hecho en R66-c4 (VentanaFrasco desde
  PRODUCTO 1/2) y R67-c2 (OficinaFrasco sólo en PRODUCTO 1/2-2/2).
- ⛔ **PRODUCTO MENTRA EN CUADRO → SIN `no text.` NI `Sin texto.`** (Leandro, 2026-09-27: *«siempre
  que se trate de producto Mentra, no podés 'no text.' ya que elimina la etiqueta/rótulo y no
  queremos eso»*). El motor aplica la guarda también al frasco y sale un gotero LISO, sin marca.
  Vale para la imagen (avatar con el frasco, close-up 3D de producto, frascos en la mesa) **y
  para el prompt de Veo** del mismo plano («Slow orbit around the bottle.» sin «No text»). El
  prompt con el frasco queda **sin ninguna guarda de texto**; las demás guardas (`no ui.`, idioma)
  siguen. Lo corta `qa_prompts_imagen.py` («PRODUCTO MENTRA CON «no text.»»). Se detectó con R66/R67
  ya entregadas: 9 prompts corregidos en fuente, doc de bloques, pendientes y PDF.

- **El frasco se NOMBRA, no se describe** (2026-08-09): en cualquier prompt va **«frasco de
  gotero Mentra»** y nada más — sin *ámbar*, sin *etiqueta clara*, sin *texto demasiado chico
  para leerse*. Describir la etiqueta es lo que le da al motor material para inventarla, y
  además cada tanda salía con un frasco distinto. Lo que sí se declara es el **estado**
  (empezado, cerrado, todavía en la caja). Lo corta `qa_prompts_imagen.py`. Memoria
  `frasco-se-nombra-no-se-describe`.
- **La toma del gotero:** cabeza derecha, el gotero **entra** y descarga bajo la lengua, **cero
  gotas cayendo**, gesto rápido. Nunca lengua afuera ni cabeza atrás.
  ⛔ **Y LA BOCA VA CERRADA, NO ABIERTA** (Leandro, 2026-08-24: *«los clips de toma de gotero me
  gusta más cuando es con la boca cerrada, antes que boca abierta»*). **Cambia el orden de
  preferencia**: lo que se busca es el instante en que **ya se la puso y cierra la boca**, no el de
  la pipeta adentro con la boca abierta. El motivo es lo que cada uno muestra: la boca abierta
  enseña el interior y se lee como **tomar un remedio**; la boca cerrada se lee como **un gesto de
  todos los días**, que es lo que la pieza tiene que vender. Y de paso saca de la mesa el defecto
  que el motor repite —lengua afuera, cabeza atrás—, porque los dos necesitan la boca abierta para
  existir.
  ⚠ **Al elegir por frame, el criterio pasa a ser: primero boca cerrada; boca apenas entreabierta
  sólo si no hay ninguna cerrada.** Al prompear, se pide el gesto **terminado**.
  Memoria `gotero-toma-correcta`.
- **Gotero AFUERA del frasco = líquido ROSA** (frutos rojos, 2026-08-10): adentro del ámbar no se
  ve, pero apenas la pipeta sale el color queda a la vista y el motor lo inventa. Se declara en
  todo plano con el gotero afuera: *«el líquido que se ve adentro de la pipeta es de COLOR ROSA»*.
  Con el frasco cerrado no aplica. Lo corta `qa_prompts_imagen.py`. Memoria `gotero-fuera-liquido-rosa`.
- **⛔ NINGUNA ESCENA SE AMBIENTA EN LA CALLE** (Leandro, 2026-08-24 — *«nunca en la calle»*).
  Hermana de la de abajo y con el mismo alcance —a-roll y todo b-roll de escena real—: fuera la
  vereda, la plaza, el parque, la parada del colectivo, el auto en movimiento, «caminando por».
  **Todo pasa PUERTAS ADENTRO**: la casa, el consultorio, el trabajo. Tres motivos: **(1)** el
  exterior es un fondo que no se controla — el motor lo llena de transeúntes, autos y **carteles**,
  y los carteles vienen con **texto inventado y en inglés**, justo donde el cuadro tenía que tener
  una cosa sola; **(2)** deja de parecer casero —la vereda se lee como rodaje, la casa se lee como
  que lo grabó ella—; **(3)** es donde el problema NO se vive: el pitido se escucha en el silencio
  de adentro, así que la calle contradice lo que el guión dice. Si el guión habla de la calle, **se
  cuenta, no se filma**. ⚠ Se cuela justo cuando el selfie y el acting piden **otra habitación**:
  la calle es la salida fácil apenas se acaban los ambientes — **otra habitación es otro INTERIOR**.
  ⚠ **No hay gate** para el exterior. Memoria `prohibido-escenas-en-la-calle`.
- ✅ **QUITADA 08-10 (Leandro: «había una regla para los prompts de 'siempre de día'. quiero que la
  quites»): una escena PUEDE ambientarse de noche** (a-roll o b-roll) cuando el plano lo pide —
  p. ej. la cama a oscuras donde el pitido se escucha más. El gate de noche de `qa_prompts_imagen.py`
  quedó apagado (`GATE_NOCHE = False`). Sigue: puertas adentro, sin calle. Lo de abajo queda como
  historia (por qué existía: imagen oscura = ruido y cara mal iluminada → si va de noche, declarar
  una fuente de luz que ilumine la cara: velador, pantalla del celular, luz de pasillo).
- ~~**⛔ NINGUNA ESCENA SE AMBIENTA DE NOCHE**~~ (Leandro, 2026-08-18 — *«prohibido guiones en la
  noche»*; QUITADA 08-10). Valía para el a-roll y para todo b-roll de escena real: fuera el dormitorio de noche,
  la cocina de madrugada, la mesa de luz con velador, «a oscuras». **Lo nocturno se CUENTA, no se
  filma** — el avatar habla desde el DESPUÉS y describe lo que le pasaba de noche; el guión no
  cambia una palabra, cambia la luz. Una escena oscura da imagen sucia, ruidosa y con la cara mal
  iluminada, que es lo contrario del UGC que funciona, y encima obliga a fabricar un momento que
  ninguna pieza necesita.
  ⚠ **El 3D queda EXENTO**: *«penumbra y dorado»* es el estilo **3D CINEMATIC GOLDEN** (un render
  sobre fondo oscuro), no una escena nocturna — marcarlo rompería uno de los cuatro estilos de
  b-roll. La distinción es **escena vs. render**, no «oscuro vs. claro».
  Lo corta `qa_prompts_imagen.py`; al darlo de alta marcó 1-2 prompts por tanda en R40, R42, R43,
  R44 y el c8 de R45 (dormitorio de noche → **de día**). ⚠ El **c9 de R45 ya está filmado** con el
  escritorio de noche: si la regla aplica hacia atrás hay que regenerarlo entero.
  Memoria `prohibido-escenas-de-noche`.
- **B-roll de PRODUCTO: CLOSE-UP siempre** (2026-08-09) — el frasco **llena el cuadro** y es
  lo único en foco. Nunca «plano medio corto»: el inserto existe para que se VEA el producto.
  Ojo con el orden del prompt: si arranca describiendo la mesa, el `close-up` de la cola no
  alcanza. Lo corta `qa_prompts_imagen.py`. Memoria `broll-producto-close-up`.
- **Prompt de B-ROLL / producto / 3D: POSE · MIRADA · ENCUADRE · MANOS** (2026-08-03, acotado el
  2026-08-12 a lo que NO es avatar): *sentado/parado/apoyado* · *mirando a cámara o adónde* (si no
  hay nadie, **«nadie en cuadro»**) · el encuadre · qué hay en las manos. La escala es general ·
  medio · **cerrado (cintura para arriba)** · cercano (cabeza y hombros llenan el cuadro) · macro.
  ⚠ **Esto ya NO rige para el prompt del que habla** — ése va por la regla de arriba, sin encuadre
  ni manos. Se verifica: `python qa_prompts_imagen.py <bloques>.md <PRODUCCION>.md`.
  Memoria `prompt-imagen-pose-mirada-encuadre`.
- **Lámina / póster / pizarra / gráfico: o el texto va escrito ENTERO y en español, o se
  declara SIN NINGÚN TEXTO NI RÓTULO** (2026-08-09). «Rótulos demasiado chicos para leerse»
  no funciona: el motor los escribe igual y **en inglés** — R38-c6 «Sleep Stage», R36 «THE
  INNER'L EAR», winner l1 «INTERNAL HATRED». Lo corta `qa_prompts_imagen.py`.
  Memoria `image-prompt-texto-espanol`.
- **Cartel atrás = se detalla qué dice, y en consultorio va ANATÓMICO** (2026-07-28): el contenido del cartel
  va **dentro del prompt del avatar** (es el opening frame; si no, el motor lo inventa) **y** como línea legible
  en el doc (`> Cartel de atrás: «TÍTULO» — dibujo + rótulos`). **El disparador de "anatómico" es el LUGAR:**
  consultorio / clínica / entorno médico → corte del oído, cóclea, capilares, nervio auditivo; nunca conceptual
  ni de texto, aunque el guión hable de otra cosa. Gráfico como la pizarra y único por creativo y por tanda.
  **Y SE SEÑALA, SOBRE UNA PALABRA** (2026-08-11): en el bloque que menciona lo que el cartel dibuja
  —y solo si vale la pena— va al **final del bloque**, literal: `At '<palabra>' señalar cartel de
  atrás.` **Uno por creativo**, después del ACCENT (y del `NO-TALKING` si es dualcast), con la
  palabra **dicha en ese bloque**; sin ancla el motor señala en cualquier momento. Vale también en
  dualcast, siempre en la línea del avatar. Se declara en el spec (`"senalar": {"ETIQUETA":
  "palabra"}`) y lo emite `armar_bloques.py`, que corta si la palabra no está en el audioline.
  Memoria `formato-autoridad-poster`.
- **COMPARATIVA: enfrente va LO QUE LA GENTE YA COMPRÓ, con nombre** (2026-08-15, R43-c8):
  cuando la pieza enfrenta **tres productos de terceros contra el gotero Mentra**, esos tres son
  **el más conocido para cada caso** —`MELATONINA` para dormir · `MAGNESIO` para los nervios ·
  `GINKGO` suelto para la circulación—, **nunca frascos genéricos blancos con una etiqueta de
  función**: el que mira tiene esos tres en su mesita y los reconoce al instante. Y los **envases
  van distintos entre sí** (frasco de farmacia ámbar · pote alto con tapa negra · caja verde de
  herbolario), porque tres blancos iguales se leen como uno solo y la comparación desaparece.
  ⚠ **El giro va en el que SÍ apunta bien**: al ginkgo no se lo descarta («no sirve») sino que se
  le reconoce el acierto y se muestra el límite —*«solo, sin los que lo sostienen, no alcanza»*—,
  que es exactamente lo que el gotero resuelve; a los otros dos también se les reconoce lo que sí
  hacen. El estado se lee sin audio: el descartado queda **acostado** sobre la mesa.
  Los de terceros **se describen** (si no, el motor los dibuja iguales al nuestro) — el gotero
  Mentra sigue nombrándose y nada más. `qa_prompts_imagen` exime la descripción cuando el prompt
  nombra al gotero Mentra junto a un envase de tercero (genérico · de farmacia · herbolario ·
  melatonina · magnesio · ginkgo).
- **⛔ ANIMADO = RENDER 3D ESTILO PIXAR **CON PERSONAJE**, NO UN ESQUEMA** (Leandro, 2026-08-20:
  *«cuando es animado, es 3d pixar render + personaje»*). Si la Matriz dice ANIMADO, la imagen
  madre lleva **el personaje declarado**: personificado / antropomorfo, **con ojos y boca
  expresivos**, estilo pixar. Un `3D digital representation` de un órgano es el OTRO formato —
  mecanismo—, y se cuela porque el tema es el mismo.
  **Y el personaje ES LA COSA REAL** —la venita, el nervio, la hoja de ginkgo—, no una mascota
  al lado: así mostrarlo **es** explicar el mecanismo y no queda nada que traducir después
  (`personificación`, no analogía → [[guion-educacional-directo]]).
  ⛔ **Y ES UN ELENCO QUE HABLA: UN PERSONAJE Y UNA IMAGEN POR BLOQUE** (Leandro, mismo día:
  *«el animado es el personaje/personajes hablando, no voz en off»* + *«debe ser múltiples
  personajes, cada personaje entra por bloque y habla; debes crear múltiples imágenes»*). Nada de
  voz en off: la madre y las derivadas van en **`perfect lipsync`**. Y nada de una imagen para toda
  la pieza — con once bloques van **once imágenes**.
  **La forma que funciona: un escenario continuo donde los personajes se SUMAN.** Cada derivada es
  un cambio MÍNIMO —entra alguien, o cambia el estado de uno— y la escena nunca se rehace; así el
  motor mantiene el elenco parejo de punta a punta.
  ⚠ **Y cada bloque va en la VOZ del que lo dice.** Es el arrastre que nadie ve venir: la pieza 5
  de la tanda FRÍO tenía cuatro bloques en tercera persona —el cerebro decía «el cerebro no recibe
  menos», las vitaminas decían «me sostienen», que era la línea del nervio—. Puesto en boca de su
  propio personaje, eso suena a que habla de otro: **es la huella de que el guión se escribió para
  una voz en off**. Al pasar una pieza a animado, ese es el primer barrido.
  ⛔ **Y EL FONDO ES UN LUGAR, NO UN VACÍO** (Leandro, 2026-08-20: *«que el fondo sea algo, no un
  vacío; que tenga que ver con un común espacio del personaje»*). Nada de «fondo neutro oscuro»:
  el elenco tiene **un espacio común donde vive**, y ése es el escenario. En la pieza 5 de la tanda
  FRÍO es **la almohada de una cama con luz de mañana y, al lado, la oreja de alguien que duerme**
  (Leandro, 20-08): el glóbulo rojo apoyado ahí, la cóclea asomándose del conducto, el nervio
  detrás de la oreja, el cerebro por encima. **Escena de DÍA** — la cama con luz de mañana no
  choca con la prohibición de guiones de noche, y no hace falta la penumbra para que se entienda.
  ⚠ **EL ESPACIO SE ELIGE POR DÓNDE SE VIVE EL PROBLEMA, NO POR DÓNDE MEJOR SE EXPLICA.** Costó
  tres intentos y ése es el aprendizaje: el **interior del oído** era el que más explicaba (el
  fondo ERA el mecanismo) y quedó descartado; la **mesada de la cocina** era la más reconocible y
  también; ganó **la almohada**, que es donde el que mira efectivamente escucha el pitido. En frío
  inconsciente el espacio tiene que hacer que se reconozca, no que entienda: entender viene
  después. Corolario: **si el lugar hay que explicarlo, es el lugar equivocado.**
  ⚠ **Dar lugar cambia dos cosas más:** el **encuadre** deja de ser cerrado (si el fondo argumenta,
  tiene que verse: personaje adelante, lugar detrás con profundidad), y el **elenco** se revisa
  contra el lugar — un personaje llamado «el oído interno» parado ADENTRO del oído es recursivo;
  el residente correcto era **la cóclea**, que además ya estaba en el escenario y sólo tuvo que
  abrir los ojos.
  ⚠ **Y cada personaje lleva SU voz** (`[UGC, MALE, 50, …]` distinto por personaje): un elenco de
  seis hablando todos con la misma voz de mujer de 46 deshace el elenco en el primer corte.
  Lo corta `qa_prompts_imagen.py`; al darlo de alta marcó la pieza 5 de la tanda FRÍO (decía
  ANIMADO y estaba prompteada como diagrama). Memoria `animado-es-pixar-con-personaje`.
- **IMÁGENES: cambio MÍNIMO o TOTAL, nunca intermedio** (2026-08-13): entre estados, o se
  agrega SOLO un elemento puntual con el dibujo congelado («si hay casillas, el cambio mínimo
  son las tildes — no un oído distinto») o el CONTENIDO cambia entero (**la pizarra es LA
  MISMA** — mismo marco, encuadre y luz —, se borra todo y se pasa a graficar/enumerar/mapa
  conceptual). Nada de redibujar más grande, remarcar ni borrar a medias: Nanobanana re-genera,
  y el cambio intermedio le da permiso de tocar las constantes.
  **El HOOK NO COMPARTE imagen —siempre la suya— y del segundo bloque en adelante cada estado
  vive ≥2 bloques** (misma imagen exacta o con cambio mínimo). **Y en FACELESS de pizarra/pizarrón
  el CTA tampoco comparte** (2026-08-14): imagen única, **cambio TOTAL**, con **un solo dibujo de
  conclusión educacional** —el resumen de la clase— y **el gotero DIBUJADO e indirecto**: el frasco
  de gotero Mentra dibujado con el mismo útil y trazo que el resto, chiquito y a un costado, **sin
  ninguna letra en la etiqueta** y sin que nada lo señale (un frasco real en un cuadro de tiza
  rompe el registro y trae la etiqueta que el motor inventa). Los
  dos extremos van solos y el medio de a ≥2: queda `1 · 2 · … · 2 · 1`. En la derivada
  se declara «EL DIBUJO EXISTENTE NO SE REDIBUJA NI SE MUEVE» / «LA PIZARRA ES LA MISMA pero
  EL CONTENIDO CAMBIÓ ENTERO».
  Refina el «una imagen por bloque». Memoria `imagenes-cambio-minimo-o-total`.
- **UNA IMAGEN NO SE QUEDA QUIETA 3 BLOQUES, Y `LA VÍA` NO CAE SOBRE EL CTA** (2026-08-15):
  *«estos con imagen propia (no imagen 4). imagen no de gotero»*. Dos fallas que venían juntas —
  la pizarra congelada 3-4 bloques **deja de explicar** (el dibujo dice una cosa mientras la voz
  ya está en otra), y al amontonar los últimos bloques en el estado final **`LA VÍA` y `EL PLAZO`
  caían sobre la imagen del CTA, la única con el gotero dibujado**: el producto aparecía tres
  bloques antes de que la pieza lo nombre. Tope: **2 bloques por imagen**, y **el CTA no comparte
  con nadie**. Estaba en **6 de las 23 series** de R43+R44 y ningún gate lo veía —`sync_bloques` y
  `qa_prompts_imagen` miran cada prompt por separado, y un prompt correcto repetido cuatro veces
  los pasa a los dos—. Lo corta `armar_bloques.py`, que es el único que ve el `mapa`.
  ⛔ **Y por eso una tanda escrita como DOC DE PRODUCCIÓN no tiene esta guarda**: ese doc
  no pasa por `armar_bloques`, así que nadie mira el reparto. Medido el 20-08 en la
  pieza 7 de la tanda FRÍO — **una sola pizarra cubría CINCO bloques** y los seis
  controles daban verde. Al escribir sin `/renovacion`, el reparto de imágenes se cuenta
  **a mano, pieza por pieza**, igual que el total de la §E.
- **Formato PIZARRÓN:** 7 clips (4 pizarras + la 1ª repetida + 2 de producto), cámara **estática**,
  al editar **sin b-roll** y con **subs a mv 470**. Memoria `pizarra-estructura-y-dispositivo`.
- ⛔ **LAS MANOS DE LA PIZARRA: SÓLO SEÑALA — SIN ÚTIL** (Leandro, 2026-08-24: *«solo señala»* —
  **deroga el «útil cerrado en la palma» del 13-08**). En todo prompt con pizarra/pizarrón/hoja, en
  los **dos** formatos —con cara y faceless—, va **la mano señalando el dibujo ya hecho**: nada de
  marcador ni tiza en la mano, **ni suelto ni cerrado en la palma**. Sin nada con qué escribir, el
  motor no puede escribir; con el útil en la mano el opening frame es el de alguien **por escribir**
  y Veo escribe (e inventa texto) los ocho segundos. Si la otra mano sostiene algo (frasco), esa
  pizarra va sin señalado. Y al reescribir la mano, NO borrar su pose — `qa_prompts_imagen` corta.
  Memoria `pizarra-manos-marcador-en-palma`.
- ⛔ **EL COLOR DE LA PIZARRA REMARCA UN ELEMENTO — NO SIGNIFICA UN ESTADO** (Leandro, 2026-08-24 —
  **deroga el código semántico del 15-08**: *«el color es para remarcar algo como hojas naturales,
  cruz, camino, puntos en el dibujo… nada de oreja verde por ejemplo, no tiene sentido»*).
  Paleta: **rojo · amarillo · naranja · verde · violeta**, en tiza o marcador; el resto del dibujo
  en **neutro**. **El color NO se le pone al objeto que se explica** —una oreja verde no dice nada:
  el que mira no tiene cómo saber que el verde significa «resuelto», y sólo ve una oreja del color
  equivocado—. **Lo anatómico va en neutro, siempre.** Entra en dos lugares y nada más: **lo que
  tiene ese color** (las hojas del ginkgo en verde, la sangre en rojo) y **la marca sobre el
  dibujo** (una cruz, un camino o flecha, unos puntos, un círculo, una tilde). O sea: el color es
  **un elemento más del dibujo**, no una capa de pintura sobre uno que ya estaba. **Tope 2 acentos
  por estado** y se declara explícito («las hojas en TIZA VERDE») o el motor dibuja monocromo.
  ⚠ Se fue con el código el **arco rojo→verde**. ⚠ **`qa_prompts_imagen.py` quedó midiendo lo
  viejo** —pide «ROJO en lo que falla y VERDE en lo resuelto» y no conoce el violeta—: hasta que se
  actualice, su mensaje es incorrecto. Memoria `pizarra-color-estrategico`.
- **La pizarra es GRÁFICA, no un texto** (2026-07-28, **con gate desde 2026-08-12**): dibujo grande
  tipo **mapa conceptual** que explica visualmente + **rótulos sueltos de 1-3 palabras (máx. 5 por
  pizarra)**; nunca renglones ni listas de frases.
  ⚠ **POR DEFAULT DIBUJA LO QUE ES — PERO LA COMPARACIÓN SE PERMITE: UNA POR PIEZA, DECLARADA**
  (Leandro, 2026-08-24, **afloja la regla del 17-08**). El default sigue siendo el oído de perfil,
  las venitas, la cóclea, el frasco: el mismo dibujo hace de esquema anatómico y no obliga a
  explicar nada antes del problema. **Pero cuando el dibujo metafórico —los caños al tanque, los
  vasos que se llenan— se lee mejor SIN AUDIO que el esquema, se usa**, declarándolo con
  `DIBUJO COMPARADO: <cuál> — <por qué>` en la sección de la pieza. **Lo que sigue cortando** es la
  metáfora que **hay que sostener con la voz**: si el guión tiene que explicar la comparación antes
  de explicar el problema, sobra —y con el guión educacional directo ese texto no existe—. Test:
  el dibujo sin audio ante alguien que no vio la pieza; si pregunta «¿qué es eso?», va el esquema.
  ⚠ Es una regla de **DIBUJO**, no de guionado: el texto sigue yendo sin rodeos ni metáforas
  extensas. La densidad la da el dibujo, y conviene un
  **dibujo-constante** que se modifica pizarra a pizarra. En una serie, **los dibujitos se acumulan
  y los rótulos NO**: sólo lleva palabra el que se está explicando, los anteriores quedan como
  dibujo pelado — así nunca se pasa de 5. Lo corta `qa_prompts_imagen.py` (sin dibujo declarado, o
  más de 5 rótulos).
  ⚠ **El winner v18 hace lo contrario** —escribe «SÍNTOMA 2 / L-TEANINA» y nada más, cero dibujo— y
  por calcarlo el c5 de R41 salió con cinco listas. Se calca la **estructura**, no el defecto: es
  la excepción consciente a `qa_calco`. Un rótulo **con flecha** («→ GINKGO») cuenta como dibujo,
  no como texto: así acumula el v13.
- **Y la pizarra que ENUMERA CAMBIA con la enumeración — UN ESTADO POR ORACIÓN** (2026-08-12): el
  v13 acumula las flechas sobre un corte del oído y **las borra al final** para dejar «UN SOLO
  GOTERO»; el v18 escribe síntoma por síntoma. **Una imagen por BLOQUE**, no por grupo: si el
  pizarrón muestra cuatro activos mientras la voz nombra el primero, va adelantado y deja de
  explicar. Y **la imagen del hook dibuja lo que el HOOK dice** — el c7 de R41 mostraba «GINKGO»
  en grande mientras la voz hablaba de pastillas para dormir. El c6 salió con **una imagen para
  diez bloques** y ningún gate lo vio, porque `sync_bloques` y `qa_prompts_imagen` miran cada
  prompt **por separado** y un prompt correcto repetido diez veces los pasa a los dos. Lo corta
  `armar_bloques.py`, que además emite en todo bloque de pizarra **`Cámara estática. No escribe,
  solo señala.`** Memoria `pizarra-estructura-y-dispositivo`.

## Análisis de la referencia → lo que tiene que llegar a CADA prompt (Leandro 01-10)

> ⛔⛔ **Quién mira (Leandro 03-10):** el análisis lo hace el SISTEMA (`analizar_referencias.py`, Gemini/Gemma,
> geometría). **ÚNICAMENTE los planos que el sistema marca DUDOSOS se verifican aparte, con GEMINI; sólo si no hay
> ninguna API disponible, recién ahí con Claude** («UNICAMENTE en los planos dudosos puedes verificar con Gemini, si
> no hay ninguna api disponible hazlo recien ahí con Claude»): la lista «DUDOSOS» de `_analisis/<ref>.md` /
> `_ESTRUCTURA.md`, un cuadro por plano dudoso, sólo la pregunta que quedó en duda (p. ej. foto o video, cartel o
> subtítulo) con `scripts/verificar/leer_frames.py <cuadro> --pregunta "…"` (recorre todas las claves de
> `~/.gemini_keys` y cae a Gemma), y la respuesta se anota en texto junto al análisis. «Sin API» = todas las claves
> y modelos fallan (402/429/503); recién ahí Claude mira ESE cuadro, y se dice. Nunca el video entero, ni un plano
> ya resuelto, ni una auditoría completa (ésa fue sólo la del 02-10).
> ⛔ **La cuota de Gemini se gestiona MIDIENDO, no ahorrando a ciegas** (Leandro 03-10: «si mides la cantidad de uso
> diario exacto, puedes gestionarlo de acuerdo a 6 renovadas por día»): `python scripts/analisis/uso_gemini.py`. La
> cuota se reinicia a la medianoche del Pacífico (04:00 ART).

> ⛔⛔ **A-roll con cosas ENCIMA (split · insert · pantalla completa): se MIDE, y todo plano lleva prompt**
> (Leandro 01-10, R68-c1: «en el arranque existe pantalla dividida de algunos clips y luego un
> insert-imagen (con apertura). ¿leíste correctamente?»). El preflight describe QUÉ se ve; CÓMO está
> compuesto lo da `scripts/verificar/caja_sobre_aroll.py <ref> --ref <segundos con el a-roll limpio>`
> (geometría cuadro a cuadro, sin modelo): caja a todo el ancho en la franja de abajo = PANTALLA DIVIDIDA
> (el a-roll de arriba NO se reencuadra) · caja con márgenes = INSERT · caja que crece = entra con
> APERTURA · todo distinto = b-roll a pantalla completa. Medido en jj1: 0-3,8 s tres splits · 4,0-5,4 s
> insert-imagen centrado (x 21-84 %, y 52-70 %) con apertura · costura del split en y≈58-61 %.
> Ese rótulo va a la `nota` de cada entrada del `broll-planos.json` (no «insert RECUADRO» por default) y
> **cada plano de la referencia tiene su prompt, también los del HOOK**: no se deja «lo genera Leandro»
> sin escribirle el prompt. Un b-roll que va en la franja de abajo se promptea con la acción CENTRADA y grande.

> *«Si hay un prompt casi idéntico, volver a verificar en qué se diferencian cada plano y agregarlo a cada
> prompt. · verificar el tono de la imagen, y ánimo de la persona, como en "c1-PASTILLAS-COCINA hombre toma
> pastillas con agua en la cocina". · verificar si está mirando a cámara o no, si está sentado o no, si frente
> un escritorio, mesa o qué, si está de frente o de perfil o diagonal (si es diagonal, simplemente poner
> 'persona no mira a cámara').»*

De cada plano de la referencia con una PERSONA, el prompt de imagen dice (y el análisis lo mide antes):

| qué | de dónde sale | cómo va al prompt |
|---|---|---|
| **mirada** | `_PREFLIGHT.md` → `mira:` | «mira a cámara» / «no mira a cámara» |
| **orientación** | campo `orientacion` | «de frente» · «de perfil» · «de espaldas». ⛔ **Diagonal NO se escribe**: va sólo «persona no mira a cámara» (el script ya lo convierte) |
| **postura** | campo `postura` | «sentado» · «de pie» · «acostado»… |
| **frente a qué** | campo `frente_a` | «frente a un escritorio / la mesa del comedor / la mesada» — o nada |
| **ánimo** | campo `ánimo` | 1-2 palabras: «resignado», «cansada», «aliviado» |
| **tono de la imagen** | campo `tono` | la luz como cualidad: «luz cálida tenue», «luz fría de consultorio», «blanco y negro» |

> ⛔⛔ **CÓMO SE NOMBRA un plano de la referencia (Leandro 02-10, al revisar los 13 casos donde Gemini, los modelos
> locales y las mediciones coincidían contra la auditoría de Claude — `analisis/verdad-referencias/_discrepancias/R68.md`).**
> Vale para el análisis (Claude, Gemini, modelo local) y para la verdad de prueba:
> 1. **Plano de sólo MANOS (sin cara): se describe OBJETO PRINCIPAL + ACCIÓN/SITUACIÓN**, no una categoría
>    («persona», «acting», «POV», «producto»): *«close-up manos de persona usando teclado»*, *«close-up manos volcando
>    pastillas»*. El objeto principal son las manos. ⛔ **Un POV que NO es sólo manos** (celular en la cama
>    mostrando comentarios, vista en primera persona) **queda como POV** (Leandro 02-10). Selfie y selfie en espejo =
>    persona + `toma: selfie / selfie_espejo` (el dato sigue llegando al prompt).
> 2. **Imagen rara / hecha con IA: «render 3d»** si es lo que parece; ⛔ **nunca «otro»**.
> 3. **Render 3D con personajes (anciano, joven, escena de fantasía): «render 3d ultrarrealista»**, no «persona».
> 4. **Orientación: «de perfil» cuando está de costado; ⛔ «diagonal» NO se declara nunca → «no mira a cámara».**
> 5. **Endcard / placa a pantalla completa con cosas que entran = ANIMADA**: el fondo queda quieto, se mueven algunos
>    textos + el producto. No es «foto quieta» ni «video».
> 6. **Texto DENTRO de un insert que entra y sale con él (±0,3 s) = texto DEL insert** (atributo del insert), no un
>    cartel aparte (jj6 «Células Dañadas / Reparadas»). **Cómo se replica (Leandro 02-10):** el prompt del insert va
>    SIN esos textos (Veo/Nanobanana no escriben bien); en EDICIÓN se toma la imagen generada, se le ponen los rótulos
>    como en la referencia (posición, color, forma) — **sólo si el guión de Mentra dice eso en ese momento** — y se hace
>    el insert en el video con su apertura, caja y tiempos de la referencia. Si en la referencia el insert tapa la cara
>    un instante, se copia igual («seguramente por un cortísimo tiempo, así que sí, como la refe»).
> 7. **No se anota un cartel/sello que no se ve a simple vista**: jj3 139,8-143,9 s es «b-roll video de producto, fondo
>    blanco, el producto gira sobre su eje», sin sello («no sé qué le ves de sello»).
> 8. **TRANSICIÓN vs APERTURA**: si el efecto modifica los DOS planos es una transición entre clips (luz, barra
>    de luz, disolvencia); si modifica sólo el plano que ENTRA (o el que sale) es su APERTURA (o salida): desenfoque,
>    zoom, deslizamiento. Casos de Leandro mirando video: jj3 ~22 s y ~118,7 s «ambos disolvencia entre clips»; jj2
>    ~0,7 s «es sólo desenfoque en el segundo b-roll, ya que el efecto no modifica el primer b-roll».
> 9. **Las dudas sobre transiciones se le muestran a Leandro en VIDEO corto** (normal + 0,25×), no en fotos.
> 10. **TOMA DESDE EL HOMBRO** (over the shoulder): la cámara detrás o al costado del hombro de la persona. NO es selfie
>     en espejo aunque se vea un espejo (Leandro 02-10, R69-f2 39,3 s: «es toma desde el hombro»). Campo `toma:
>     sobre_el_hombro`; en el prompt «over the shoulder shot». Señal para distinguirla: no se ve el teléfono en la mano
>     y el borde del cuadro tiene un hombro o nuca fuera de foco.
> ⛔ **Cuando ≥ 2 analistas de familias distintas coinciden contra la verdad, se revisa la VERDAD antes de dar por malo
> al sistema** (`scripts/verificar/discrepancias_verdad.py`); los cuadros de los casos van a
> `Downloads/MUESTRA-disputas-<tanda>/` con su `LEEME.md` y decide Leandro.

- ⛔⛔⛔ **El ENCUADRE de la referencia se lee como USO DEL ESPACIO** (Leandro 01-10, «fundamental»): cabeza
  muy arriba = abajo van subtítulos o inserts · mucho aire sobre la cabeza = arriba va algo · pantalla
  dividida = se ve algo arriba y algo abajo, subtítulo en el medio. Del análisis sale QUÉ ocupa ese espacio y
  pasa a la posición de cámara del prompt (distancia · recorte · altura del lente, para que el espacio
  exista en nuestra imagen) y a la edición. Texto completo: `reglas/SUBS-CARTELES-OVERLAYS.md` § Uso del espacio.
- **El ejemplo** (R68-c1, jj1 plano 7): salió «Hombre argentino 50 años, camisa gris, toma pastillas con un
  vaso de agua en la cocina de su casa de día. Plano medio. No mira a cámara.» — sin postura, sin ánimo, sin
  tono. La referencia era: **sentado frente a la mesa, resignado y serio, luz cálida tenue hogareña, pastillas
  en la palma abierta, mirada hacia abajo**. Y el plano 14 de la misma referencia («hombre tomando pastillas
  con agua», en blanco y negro) era OTRO: más cerrado, de perfil, chaqueta negra, mano a la boca, frustrado.
- ⛔ **Prompts casi idénticos en una pieza** → `python scripts/verificar/diferencia_planos.py <ref.mp4>
  <desde-hasta> <desde-hasta>` (Gemini, 1 llamada, sin frames): devuelve lo que cada plano tiene y el otro no
  («→ AL PROMPT: …») + mirada/orientación/postura/frente a/ánimo/tono de cada uno. Eso se agrega a CADA
  prompt. Si contesta «¿MISMO PLANO?: sí», es UNA imagen usada dos veces, no dos prompts.
- **Herramientas:** `planos_referencia.py` (y por lo tanto `preflight_referencias.py`) pide los cinco campos
  nuevos desde el 01-10 y, si dos planos se parecen, que diga en cada uno en qué difiere. ⚠ Los
  `_preflight/*.planos.txt` cacheados ANTES del 01-10 no los traen: `preflight_referencias.py … --rehacer`.
- **Gate** (`qa_prompts_imagen.py`, corta de R70 en adelante; en R≤69 imprime AVISO): «PROMPTS CASI IDÉNTICOS»
  (dentro de una pieza, sólo madres; deja de cortar cuando cada prompt tiene ≥3 palabras propias) y «SIN ÁNIMO»
  (persona filmada que no mira a cámara; no se le pide a un render, una placa ni a un close-up de manos).
  La POSE y la MIRADA las corta el gate de siempre — pero ver el gate ciego de abajo.
- ⚠ **El tope de 40 palabras sigue**: estos datos son 1-2 palabras cada uno; lo que se poda para hacerles
  lugar es el ambiente, nunca la postura, la mirada ni el ánimo.
- ✅ **En un RENDER 3D el «de perfil» está bien y se queda** (Leandro 01-10: «en render 3d sí estaba bien
  cuando ponías 'de perfil', estaba perfecto… no tuve problemas con eso»). Esta sección es para la PERSONA
  FILMADA (ugc / acting / selfie / foto): a un render no se le agrega postura, ánimo ni «no mira a cámara»,
  ni se le saca la orientación que ya tenía.
- ✅ **GATE CIEGO encontrado al hacer esto, CERRADO el 01-10 (OK de Leandro):** el nombre de imagen topaba
  en 60 caracteres y los b-roll de nombre largo que emite `armar_bloques` pasaban SIN AUDITAR por
  pose/mirada/encuadre/manos (R68: 20 de 34 · R69: 49 de 70; por eso «c1-PASTILLAS-COCINA» nunca dio «sin
  POSE»). Ahora entran todos, con tres calibraciones para lo que el gate antes no veía: el **b-roll 3D**
  (render / escaneo / pixar) no declara pose, mirada ni manos · el **close-up de manos** no declara postura
  ni mirada · la **persona que mira a cámara y muestra el frasco** es SELFIE/ACTING, no el inserto de
  PRODUCTO (el close-up se le sigue exigiendo al frasco solo y a la mano con el frasco).
- **Hoja de trabajo** para corregir o revisar una tanda: `python scripts/verificar/prompts_vs_planos.py RNN`
  → cada prompt con persona al lado de SU plano de la referencia (ubicado por tiempo) y «FALTA: postura ·
  ánimo · tono…». Los prompts se corrigen en `guiones/RNN/_raw/` y se regenera el doc.

**Referencia repetida = no se re-analiza (Leandro 05-10: «muchos videos de referencia se van a repetir entre renovadas»).** Medido 05-10 sobre R64-R73: 72 videos → 64 distintos; se repiten con OTRO NOMBRE (`R68/jj7` = `R70/G1`, analizado dos veces; `R66/slideshow_AQP` = `R71/G12`; `R67/slideshow_AQO` = `R71/G11`; rehooks R72 = R73). Caché global por contenido en `analisis/_cache-referencias/` (`scripts/comun/ref_cache.py`, sobrevive al borrado de la tanda): (1) SHA-256 del archivo; (2) si no, firma visual = duración ±0,2 s + 10 cuadros 16×16 gris (4 en el hook: 0,5/1,5/3/5 s), diferencia ≤ 4 en todos, y el punto que no coincide se re-mide a ±0,1/±0,25 s (una re-exportación corre los cortes unos ms) → «re-exportada», se reusa; coinciden ≥ la mitad pero no todos → «VARIANTE» (mismo cuerpo, OTRO HOOK: `R71/G7`-`G9`, `R65/vid3`-`R66/n1` difieren en los primeros 1,5-3 s) → se avisa y se analiza ENTERA, porque el hook es lo que cambia. `analizar_referencias.py` (los dos modos), `preflight_referencias.py` y `musica_referencias.py` restauran SOLOS al arrancar (renombrando archivos, `<RNN>-<ref>` y el nombre dentro de .json/.md/.txt; la pista de música se copia a `MUSIC/referencias/<RNN>-<ref>.wav` con `archivo` corregido; nunca pisan lo que ya está en la tanda) y guardan al terminar. Lo reusado se lista como `<ref>: REUSADA de R68/jj7 (idéntica) — 0 s` y queda en `_analisis/_reusadas.json`. `--rehacer` o `--solo <ref>` fuerzan el análisis. A mano: `python scripts/comun/ref_cache.py <Downloads/RNN>` (sólo restaura) · `--lista` · `--sembrar` (guarda lo de todas las `Downloads/R*`). No se guardan audio, imágenes ni archivos > 8 MB (34 MB las 36 sembradas). (Leandro 05-10: «muchos videos de referencia se van a repetir entre renovadas. así no hacés un re-análisis al pedo cuando ya estaba previamente»)

**Doc de producción — clips SUPERIMPORTANTES con su frame (Leandro 05-10).** Además del frame del avatar (a-roll) en REFERENCIA, va el frame de la referencia de cada b-roll que cumple las DOS: (1) arranca en los primeros 7 s; (2) el a-roll todavía no narra ahí (ni imagen ni voz del avatar: el clip actúa solo). Por qué: esos clips cargan el impacto del hook sin ayuda del a-roll. Se decide por la referencia (dónde aparece por primera vez el plano a-roll) y por nuestra pieza (si el bloque 1 del avatar suena encima, no entra: R70 c4 y c5 abren con el a-roll). La etiqueta «entra en [HOOK…]» de la tabla de b-roll NO dice que el avatar narre encima. Cómo: frame del MEDIO de cada plano de la ref (`ffmpeg -ss <t> … scale=540:-2` → `analisis/_img-<tandas>/<ref>-<plano>.jpg`, no se mira), sección `{"t": "CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra", "texto": …, "imgs": [{"img", "cap"}]}` debajo de REFERENCIA; `pdf_auditoria.py` las pone en fila (44 mm cada una). Primer caso: `MENTRA-R70-R71-PRODUCCION.pdf` (R70 c2 · G2 P01/P03/P05; R71 c2 · G8 P01/P02/P03). (Leandro 05-10: «colocar además del frame del avatar, el frame del clip importante»)

**Ampliado el mismo día (Leandro 05-10: «en la primera pieza de R70 también. b-roll importante + avatar + endcard. revisá bien el resto»): vale para TODA pieza, también las SIN VOZ, y suma la ENDCARD.** Sin voz no hay a-roll: el «avatar» es la persona del plano 1 (el frame de REFERENCIA) y TODOS los demás clips que arrancan antes de 7 s son superimportantes (un split 03a/03b = un frame). La endcard va en su propia sección `ENDCARD · frame de la referencia`, con el frame 1 s antes de que termine (la animada ya completa). Lo hace `python scripts/pdf/frames_clave.py <config> <Downloads/RNN> [<Downloads/RMM>]` (`--seco` imprime la decisión por pieza sin escribir; idempotente: reemplaza sus dos secciones) y después `pdf_auditoria.py` con el Python312 (el de `.venv`/uv no tiene reportlab). Medido R70-R71: 19 superimportantes + 10 endcards en 12 piezas; R70 c3 (G3) y c5 (G5) NO tienen endcard en la ref (auditoría «Sin endcard» / `endcard: null`) y no se inventa.

**Doc de producción — la MISMA persona del a-roll en un b-roll se marca en VIOLETA (Leandro 05-10).** En cada fila de b-roll de una pieza con a-roll, la casilla izquierda (la de «plano», debajo del estilo gris; el mismo lugar donde las filas de bloques llevan en azul la imagen del a-roll, p. ej. «ConsultorioFrasco» = con el frasco en la mano) lleva `= MISMO HOMBRE DEL A-ROLL («Cocina»)` / `= MISMA MUJER…` en violeta `#7B1FA2`. Se decide por el TEXTO de los prompts, sin mirar imágenes: la persona del b-roll tiene el mismo sexo (de «argentino/argentina» o del sustantivo) y la misma edad ±2 que el prompt-avatar de la pieza, o el b-roll es una derivada «Sobre «<plano>»: …» de un plano que ya es esa persona. Pareja, paciente de otra edad (autoridad: el b-roll muestra a OTRO, R70 c4), render: no. Herramienta `scripts/pdf/marcar_mismo_avatar.py <config> [--seco]` (idempotente); `pdf_produccion_desde_bloques.py` la llama sola al reescribir una pieza (y desde 05-10 conserva pegadas a REFERENCIA las secciones de `frames_clave.py`). Medido R70-R71: 11 marcas (c2 ×7, c5 ×1, R71 c2 ×3); R68 c1: la otorrinolaringóloga en MICROSCOPIO y CONSULTA. (Leandro 05-10: «es importante marcar si el hombre del a-roll es el mismo en un clip b-roll (lo pones en color violeta, en el mismo lugar que pones cuando un a-roll tiene objeto/producto en mano)»)

**Plano casi estático ≠ IMAGEN fija (Leandro 05-10, R70 c4-P03):** en G4 la pareja que duerme es «una foto casi estática» y el doc la rotuló «IMAGEN fija» sin prompt de Veo → Leandro generó sólo la imagen y el plano quedó sin video (en los primeros 9 s, donde el banco no entra). Regla: todo plano que no sea la ENDCARD lleva su línea de Veo; si no hay una acción clara, el Veo es simplemente `animar`. «IMAGEN fija» queda SÓLO para la endcard (que además se recicla, ver BROLL.md § Endcard reciclado). (Leandro 05-10: «me pusiste que era imagen fija. fue culpa tuya, haz el prompt de Veo. si no hay una acción clara, poner simplemente 'animar'»)

**Derivada que sólo AGREGA un objeto (Leandro 05-10):** cuando la imagen de un plano (b-roll o avatar) es la MISMA que otra y lo único que cambia es un producto/objeto que aparece, el prompt dice SÓLO eso y dónde va: `Sobre «<madre>»: frasco de gotero Mentra en mano.` / `…: gotero de Mentra con líquido rosa en la mano, junto al mentón.` / `…: frasco de gotero Mentra sobre la mesa.`. No se repite «mismo hombre, mismo encuadre y misma luz», ni la mirada, ni la boca: todo eso lo hereda de la madre (y `qa_prompts_imagen` ya trata la derivada «Sobre «…»» como heredada). Se siguen respetando las reglas del objeto (el frasco se NOMBRA, gotero afuera = líquido ROSA). NO aplica si además cambia el lugar, la ropa, la pose o el plano (p. ej. R71 c1-02 «el mismo médico, ahora con bata, en el consultorio»): ahí va el prompt completo. Revisado en R71 (05-10): el único caso era c2-P02, corregido en `_raw/broll-planos.json` y en el doc de bloques. (Leandro 05-10: «si el prompt de b-roll o avatar se le agrega unicamente un producto/objeto pero el resto de la imagen es la misma a otra, el prompt solo debe decir 'producto en mano' o donde sea que se ubique lo que sea que se agregue»)

**La base de una derivada = la imagen de la ESCENA del plano en la referencia (Leandro 05-10, R71 c2-P02):** el doc marcaba toda imagen con la persona del a-roll como «= MISMO HOMBRE DEL A-ROLL («Cocinataza»)», también las derivadas «Sobre «c2-P01-SELFIE-CAMA»: …». Leandro partió de la imagen de la cocina con la taza y le agregó la pipeta, y el plano salió en la cocina, pero en G8 el gotero aparece en la selfie de la cama (el b-roll P01). Regla: la derivada se genera sobre la imagen cuya escena coincide con la del plano en la ref (b-roll o a-roll, no hay «nunca»), su `Sobre «X»` la nombra, y la marca violeta del doc dice «= SOBRE LA IMAGEN «X»» (`marcar_mismo_avatar.py`). La marca «MISMO HOMBRE DEL A-ROLL» queda sólo para las imágenes MADRE con la misma persona. Al escribir el `Sobre «X»`, elegir X mirando en qué escena está el plano en la referencia, no quién aparece. (Leandro 05-10: «el b-roll 'c2-P02-SELFIE-GOTERO' no es con la imagen de avatar, sino con la del b-roll 'c2-P01-SELFIE-CAMA' … no es 'nunca', sino que te confundiste porque si yo tenía la imagen de referencia de la taza, lo único que iba a cambiar era que tenía la pipeta en mano pero en la cocina. en el video de referencia es en el b-roll»)

⛔ (Leandro 07-10) **El análisis de las referencias se hace UNA vez, para el doc de producción.** Queda en disco: `_referencias/_analisis/<ref>.md|.json` (sistema), `<ref>_PLANOS.json` + `_analisis/_planos/<ref>_pNN.jpg` (un cuadro por plano, `scripts/verificar/planos_a_cuadros.py`), `_dudosos/_RESPUESTAS.json` (`dudosos_a_cuadros.py`) y los prompts/notas del doc. Al generar, editar o corregir esa tanda se trabaja con eso; NO se re-mira ni se re-analiza la referencia. Si algo es imprescindible y no está, se mira lo MÍNIMO (un cuadro, una pregunta) y se dice. Sin cuota de Gemini, el contenido de cada plano lo describe UNA vez un agente Sonnet sobre los cuadros de `planos_a_cuadros.py`. (Leandro 07-10: «los analisis de videos de referencia se hacen una sola vez, en relacion al doc produccion pdf. luego no accedes más a analizar. obviamente si es necesario hazlo, pero lo menos posible»)

## Endcard de una réplica = la PLACA de la referencia, con su estilo y sus textos (Leandro 01-10)

> R68-c2, clip 09: *«me devuelve una endcard realista y no como el del video de referencia. tampoco pusiste
> texto cuando sí debería.»*

- **Qué pasó:** el prompt era «frasco de gotero Mentra cerrado sobre musgo y helechos en una repisa de madera
  junto a una ventana de día» + una nota «el texto va en edición». Eso es una FOTO de ambiente. La referencia
  (jj2, 23,0-24,6 s) cierra con una **placa de diseño gráfico**: fondo de bosque verde oscuro con destellos,
  producto flotando arriba con un destello, titular grande amarillo y blanco «Recupera tu silencio», lista de
  beneficios con tildes amarillas y barra blanca al pie. `planos_referencia.py` sólo decía «endcard».
- **Regla:** el endcard se replica como el resto de los planos — **su ESTILO** (placa diseñada / foto / render,
  lo que sea en la referencia) **y sus TEXTOS adentro de la imagen**. Nanobanana escribe; Veo no → el endcard
  con texto es **IMAGEN fija** (sin `Veo 3.1:`); lo que se mueve en la ref (un ícono que late) va en edición.
- **Medir antes de escribirlo:** `python scripts/verificar/endcard_referencia.py <ref.mp4> [desde-hasta]`
  (Gemini, 1 llamada) → estilo, fondo, producto, composición y CADA texto con posición, color y tamaño.
- **Qué textos van:** la ESTRUCTURA de la referencia (titular · beneficios · barra/botón) con **nuestra
  oferta**, la del bloque OFERTA del guión del cliente (R68-c2: la ref dice «Garantía de 30 días / Compra 2 y
  la tercera gratis / Pídelo en Floravance.com» → «60 días de garantía» · «Hoy 2x1» · «Envío gratis» · «Link
  abajo»). Nunca la marca, la web ni los números del competidor. El producto es el frasco de gotero Mentra.
- **Cómo se escribe** (pasa `qa_prompts_imagen`): la descripción en ≤40 palabras; los textos en UNA oración que
  empieza con «Cartel con…» (así no cuentan para el tope), entre «», y cierra «sin las comillas. TEXTO SIEMPRE EN
  ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.» Sin `no text.` (hay producto Mentra).
- **El fondo es el de la referencia** aunque sea un exterior (bosque): es el fondo de una placa gráfica, no una
  escena filmada; «puertas adentro» sigue valiendo para las tomas (lo «de día» se quitó el 08-10).
- ✅ 01-10 (Leandro: «termina de analizar el restante»): medidos y reescritos los otros ocho endcards de
  R68/R69 (R68 c3-50, c4-14, c7-P10 · R69 c1-25, c2-39, c4-P03, c5-P20, c6-P24). Las nueve referencias cierran
  con LA MISMA plantilla (bosque de fondo, producto al centro, titular «Recupera tu silencio», tres beneficios
  con tildes, botón o barra): lo que cambia de una a otra —color del titular, color de las tildes, si el
  producto flota o apoya, el botón— es lo que va a cada prompt.
- **El texto del botón/barra es el cierre del bloque OFERTA de ESA pieza** («Link abajo» · «Tocá el botón de
  abajo» · «Probalo» · en c7, la placa 10 del cliente «Tocá el botón de MÁS INFORMACIÓN»), no uno genérico.
