# PROMPTS E IMAGENES

> **Leer cuando:** Escribir PROMPTS de imagen (Nanobanana) o de video: avatar, cámara, lámina, gotero, frasco, noche/calle, pizarra/pizarrón, animado, comparativa, reparto de imágenes por bloque.
> Texto completo de cada regla, movido de `CLAUDE.md` el 2026-09-25 (ahí queda UNA línea por regla).
> Si una línea de `CLAUDE.md` y este texto discrepan, **manda este texto**. Regla nueva de este tema → acá.
> ⭐ Prompts de b-roll que Leandro APROBÓ, por estilo (PRODUCT del frasco · 3D DIGITAL): `broll-style-ref/PROMPTS-APROBADOS-POR-ESTILO.md` (10-10, R74-ad5) — usarlos de base.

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
  ⛔ **Y DESDE H74 SE DICTA SU ETIQUETA, TEXTO EXACTO + FOTO** (Leandro 07-11, viendo el prompt de MenLab: *«me gustó
  cómo declara lo que debe decir el frasco, para mantener su fidelidad; en nanobanana y veo se puede desfasar»*).
  Describir sigue prohibido; DICTAR no es describir. Al «frasco de gotero Mentra» `armar_bloques` le pega SOLO la
  línea fija de `scripts/comun/etiqueta_mentra.py` — Nanobanana: «La etiqueta del frasco se lee tal cual la foto
  adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO ·
  DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.» · Veo (b-roll y bloque a-roll cuya imagen tiene
  el frasco): «The label keeps reading MENTRA LABS exactly as in the image; the letters never change.» — y en
  Nanobanana se ADJUNTA la foto oficial `Downloads/AVATARS/productoMentra.png` (la marca ■ PRODUCTO MENTRA del PDF
  lo recuerda). Nunca se escribe ni se retoca a mano: `qa_prompts_imagen.py` corta la falta y la versión retocada;
  los demás gates (40 palabras, comillas, texto en b-roll, casi idénticos) no la cuentan. H70-H73 no se tocan.
  ⚠ El clip del banco `frasco/real/Contenido_frasco_no_ui_202606041720.mp4` muestra OTRA etiqueta (ENFOQUE ·
  CLARIDAD · RENDIMIENTO): no es la oficial.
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
  rompe el registro y trae la etiqueta que el motor inventa). ⚠ **PISADO 07-11 (Leandro):** el gotero dibujado lleva su etiqueta («MENTRA» / «LABS», + hoja de
  ginkgo opcional), o va el frasco REAL en la mano con la imagen del gotero MENTRA LABS declarada como referencia
  → § Producto Mentra en una PIZARRA (07-11). Los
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

⛔ (25-10, Leandro) CADA VIDEO ANALIZADO = UN ESTILO COLECCIONADO. Todo lo que se mide de un video (referencia, recursos de edición, H62 a mano, ASK CLAUDE) se guarda además como su ESTILO propio, uno por video, en la colección `Downloads/ESTILOS/<nombre-del-video>.md` + una línea en `Downloads/ESTILOS/_INDICE.md` (nombre · de dónde · fecha · 1 renglón de qué lo distingue). Formato = el de `ESTILOS/H62-HOOK2.md` (valores concretos, nunca adjetivos; [SUPOSICIÓN] lo no medido): ritmo de cortes · subtítulos (fuente, tamaño, posición vs ENCUADRE, palabras por bloque, apertura, palabra destacada, color) · textos eventuales · carteles · inserts · b-roll/formato plano a plano · transiciones · zooms (por FONDO) · color · sonido · a qué se ancla cada decisión. Otro video = otro estilo; nunca se mezclan dos videos en un estilo. Video ya coleccionado → se actualiza su archivo, no se duplica. (Leandro 25-10: «quiero que las cosas que traigas de cada video, tambien las colecciónes como un estilo. lo de otro video otro estilo y así.»)

⛔⛔ (25-10, Leandro; endurece el 24-10) TODO RECURSO DE EDICIÓN que se agrega encima del video (subtítulo, texto eventual, cartel, insert/placa/ícono, pip, zoom, transición) se MIDE CADA 2 CUADROS del video, en TODO video que se analiza (referencia, H62 a mano, ASK CLAUDE). Sin excepción por apuro ni por «ya estaba medido»: un TIMELINE con OCR/zoom a 0,33 s o sin `eventos.json` NO sirve para un estilo ni para replicar → se re-mide antes (`prep_refs.py <OUT> <ids> frames,eventos --paso 2` con `.venv-voz/Scripts/python.exe`; lo viejo a `_paso10/`). Antes de escribir un estilo, mirar el renglón «OCR cada N cuadros» del TIMELINE: N tiene que ser 2. Lo que NO es recurso (cabeza/pose para ubicar a la persona) sigue a 3 por s. (Leandro 25-10: «textos, inserts, cada elemento que se agrega de edición (recurso de edición) se DEBE medir cada 2 frames»)

⛔ (25-10, Leandro) Videos que comparten el CUERPO (los 6 hooks de H62 y cualquier renovada «hook + cuerpo compartido»): se analiza SÓLO EL HOOK, lo anterior al cuerpo (+0,5 s para ver la unión); el cuerpo se mide UNA vez (H62 → HOOK2). Para medir sólo el hook: cortar el video con `ffmpeg -t <fin del hook + 0,5> -c copy` en una carpeta aparte (`refs_hooks/`) y correr ahí `prep_refs.py … cuts,frames,eventos --paso 2` (≈ 4 min por hook de 8 s, contra ≈ 19 min el video entero). Su estilo dice el corrimiento del cuerpo contra el medido. (Leandro 25-10: «recuerda que los H62 son solo los hooks, lo anterior al cuerpo compartido»)

⛔⛔ (29-10, Leandro, análisis de refs de CARTELES) ANÁLISIS DE REFERENCIAS CON OPUS (cuando Leandro lo pide): (1) lo CONFIABLE de la medición local (tiempos de palabras, cortes «seguros», cajas y alto de texto del OCR, cabeza/mentón de YOLO, duraciones) se USA tal cual: Opus NO lo re-mide ni lo confirma mirando (pisa el «confirmá con los ojos / miralas TODAS» del brief 23-10). Opus mira hojas, tiras y recortes SÓLO para lo que ningún script mide (apertura y curva de un cartel o eventual, familia tipográfica, qué muestra un insert y por qué, delante o detrás de la cabeza, estilo) y para lo que el 23-10 marcó poco confiable (OCR que junta/parte palabras o lee UI, zona vs cabeza en split/pip/b-roll con gente, zoom ORB con texto animado o movimiento, cortes «dudosos»); lo no visto = «no confirmado». (2) FRAME POR FRAME: la medición local va CADA CUADRO (OCR y zoom `--paso 1`; entradas y salidas en n.º de cuadro) y cada apertura y salida de cartel, texto eventual e insert se describe CUADRO A CUADRO (c1, c2… hasta que asienta). Modelo: `analisis/refs-carteles-2026-10-29/_BRIEF.md` puntos 8 y 10; cadena de medición `analisis/refs-edicion-2026-10-23/_scripts/` con `--refs`. (Leandro 29-10: «no, lo que ya sabes que es confiable no lo verificas con opus. · recuerda, analisis frame por frame»)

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

## Reglas traídas del índice (2026-10-09)
> Estaban sólo en CLAUDE.md; el índice se podó a ≤ 20 KB (`indice_claude.py`).

- **Todo prompt de imagen ≤40 palabras de DESCRIPCIÓN** (no cuentan la cláusula del cartel ni la guarda de idioma); guardas se comprimen, nunca se borran; nombres de imagen de una palabra.
- ⛔⛔ **En los prompt-avatar NUNCA «latina/latino», SIEMPRE «argentina/argentino»** (Leandro 27-09; gate `qa_prompts_imagen`).
- **Lámina/pizarra de fondo que pesa en cuadro:** se transcribe el TÍTULO y los RÓTULOS en español (no cómo está dibujada) + `TEXTO SIEMPRE EN ESPAÑOL`; o NINGÚN rótulo. Nunca «rótulos demasiado chicos».
- ⛔⛔ **Lo que en la referencia es un INSERT (imagen superpuesta) NO va al prompt-avatar**: se replica en edición (R67-c3: las hierbas «en el pecho» eran insert; Leandro 27-09). El fondo del prompt se describe por lo que manda en la referencia.
- ⛔⛔ **Réplica con a-roll y cosas encima: SPLIT / INSERT-imagen (con apertura) / PANTALLA COMPLETA se MIDE por geometría** (`scripts/verificar/caja_sobre_aroll.py <ref> --ref <seg. limpios>`), no se lee de cuadros sueltos, y **TODO plano de la ref lleva su prompt, también los del HOOK** (R68-c1: 3 splits + 1 insert del hook quedaron sin prompt y rotulados «recuadro»; Leandro 01-10). Detalle `reglas/PROMPTS-E-IMAGENES.md` § Análisis de la referencia.
- ⛔⛔ **Réplica: SEXO y EDAD del avatar = los de la referencia** (nunca se «recomienda» cambiarlos por variedad; R68-c1, Leandro 30-09) y **«mira a cámara» ≠ habla**: HABLA/VO se mide con `scripts/verificar/planos_referencia.py` ANTES del guión (R67-c1 y R68-c2 salieron a-roll siendo VO).
- ⛔⛔ **Análisis de referencia → a CADA prompt con persona: mirada · postura (sentado/de pie) · frente a qué (escritorio, mesa…) · orientación (frente/perfil; ⛔ diagonal = sólo «persona no mira a cámara») · ÁNIMO · TONO de la imagen**; **prompts casi idénticos → `scripts/verificar/diferencia_planos.py <ref> <tramo> <tramo>` y la diferencia va a cada uno** (Leandro 01-10, R68 «c1-PASTILLAS-COCINA»; gate `qa_prompts_imagen`, corta desde R70). Detalle `reglas/PROMPTS-E-IMAGENES.md` § Análisis de la referencia.
- ⛔⛔ **Misma persona con otro FONDO (otro lugar del cuarto o de luz: ventana → contraluz) → el 2º prompt-avatar dice DÓNDE se reubica y los 1-3 elementos importantes del fondo**; excepción a «fondo sin detallar» (Leandro 27-09).
- **Torso del que habla hacia cámara** (Veo sostiene el opening frame); el prop se nombra al lado o va en la mano.
- ⛔ **Si en la referencia el avatar tiene algo EN LA MANO, va al prompt con el bloque donde aparece y donde lo suelta** — medir con `scripts/verificar/objeto_en_mano.py <ref>` (Gemini, 1 llamada, sin frames); competencia → frasco Mentra; spec `"objeto_en_mano": true` (27-09). ⛔ En RÉPLICA el frasco aparece cuando la referencia muestra el producto, aunque la voz todavía no lo nombre (Leandro 02-10, R69-c4: «se cambia regla»; antes «nunca antes de nombrarlo»).
- ⛔ **Producto Mentra en cuadro → el prompt NO lleva `no text.` / `Sin texto.` / «No text»** (imagen y Veo): le borra la etiqueta al frasco (Leandro 27-09; gate `qa_prompts_imagen`).
- **Toma del gotero:** cabeza derecha, **boca CERRADA** (gesto terminado; entreabierta sólo si no hay cerrada), cero gotas cayendo, nunca lengua afuera ni cabeza atrás.
- **Nada de calle**: todo puertas adentro (lo de la calle se CUENTA). ~~Siempre de día~~ QUITADA (Leandro 08-10): una escena PUEDE ir de noche cuando el plano lo pide; el gate de noche de `qa_prompts_imagen` quedó apagado.
- **La imagen es el OPENING FRAME de Veo**; Veo no escribe ni dibuja. Test de imagen: ¿hay lipsync? sí → a-roll con imagen; no → b-roll, lista aparte. Una imagen por cambio real de cuadro; derivadas como modificación anclada («Sobre «X»: … mismo encuadre…»), describiendo un estado.
- ⚠ `qa_prompts_imagen.py` todavía pide el código de color VIEJO de la pizarra («ROJO lo que falla, VERDE lo resuelto»): su mensaje es incorrecto, manda la regla del 24-08.
- **Pizarra:** gráfica (mapa conceptual + máx. 5 rótulos de 1-3 palabras), dibuja lo que ES (comparación: una por pieza, `DIBUJO COMPARADO:`); una imagen por bloque que siga a la voz; **la mano sólo SEÑALA, sin útil**; el color remarca un elemento (rojo·amarillo·naranja·verde·violeta, máx. 2 acentos), lo anatómico en neutro. Pizarrón: 7 clips, cámara estática, sin b-roll, subs mv 470.
- **Cartel de consultorio = anatómico** y se señala sobre una palabra (`At '<palabra>' señalar cartel de atrás.`, uno por creativo).
- **ANIMADO = 3D pixar con PERSONAJE que es la cosa real**, elenco que HABLA (perfect lipsync, una imagen por bloque, escenario continuo donde se suman), cada uno con su voz y en primera persona; el fondo es un LUGAR donde se vive el problema.
- **Comparativa:** enfrente, lo que la gente ya compró con nombre (melatonina · magnesio · ginkgo), envases distintos; al que apunta bien se le reconoce el acierto.
- ⛔ **Doc de producción: TODA pieza muestra AVATAR + CLIPS SUPERIMPORTANTES + ENDCARD** (Leandro 05-10, dos veces): además del frame del avatar (REFERENCIA; sin voz = la persona del plano 1), el frame de la referencia de cada clip que ARRANCA antes de 7 s y actúa SOLO (antes de que entre el a-roll; si el a-roll abre el video, ninguno) y el de la ENDCARD — `python scripts/pdf/frames_clave.py <config> <Downloads/RNN>…` (idempotente) → `pdf_auditoria.py`. Sin endcard en la ref (R70 c3, c5) se dice. Ej.: R70-R71, 19 superimportantes + 10 endcards.
- ⛔ **Doc de producción: b-roll con la MISMA persona del a-roll → marca VIOLETA** (Leandro 05-10) en la casilla izquierda de su fila (donde los bloques llevan en azul su imagen, p. ej. «ConsultorioFrasco»): «= MISMO HOMBRE / MISMA MUJER DEL A-ROLL («<imagen>»)». Misma persona = mismo sexo y edad (±2) que el prompt-avatar (sólo imágenes MADRE; una derivada «Sobre «X»» lleva «= SOBRE LA IMAGEN «X»», 05-10); pareja/paciente de otra edad no. `scripts/pdf/marcar_mismo_avatar.py <config>` (lo corre solo `pdf_produccion_desde_bloques.py`).
- ⛔ **Doc de producción: TODO plano que no sea la endcard lleva prompt de VEO, también si en la referencia es casi estático; sin acción clara → el Veo es simplemente `animar`. «IMAGEN fija» sólo para la endcard** (Leandro 05-10, R70 c4-P03 pareja: el doc decía «IMAGEN fija» y llegó sólo la imagen). Detalle `reglas/PROMPTS-E-IMAGENES.md` § Análisis de la referencia.
- ⛔ **Imagen IGUAL a otra salvo un producto/objeto agregado (b-roll o avatar) → el prompt es SÓLO lo agregado y dónde: `Sobre «<madre>»: <producto> en mano.`** (o «sobre la mesa», «junto al mentón»…); nada de «mismo hombre, mismo encuadre, misma luz» ni re-describir la escena (Leandro 05-10; R71 c2-P02 corregido). Si cambia el lugar, la ropa o la pose, NO es este caso: va el prompt completo. Detalle `reglas/PROMPTS-E-IMAGENES.md` § Análisis de la referencia.
- ⛔ **Doc de producción: una DERIVADA («Sobre «X»: …») se marca en violeta con SU base — «= SOBRE LA IMAGEN «X»» —, la imagen cuya ESCENA es la del plano en la referencia (un b-roll o el a-roll, la que diga su «Sobre»); NUNCA con «= MISMO HOMBRE DEL A-ROLL («…»)», que hace partir de la imagen del avatar** (Leandro 05-10, R71 c2-P02: marcada con «Cocinataza», el gotero salía en la cocina; en G8 está en la selfie de la cama). Lo hace `scripts/pdf/marcar_mismo_avatar.py`.

**A-roll a cámara con encuadre fijo ≠ selfie** (Leandro 11-10, R74-c7): si en la referencia la cámara está QUIETA (no se mueve con el brazo, no se ve el brazo que sostiene), el prompt NO lleva «selfie» ni «cámara sostenida con la mano»: header `[UGC, GENDER, AGE, ARGENTINIAN.]` y cierre `no handheld camera, no selfie shot. encuadre fijo.`; imagen madre `ugc, iphone shot. no handheld camera, no selfie shot. encuadre fijo. …`. «Selfie» sólo si la ref muestra el brazo/la cámara moviéndose con la persona. Corregir en el config `analisis/_pdf-<t>-produccion.json` (de ahí salen el PDF y el doc Omni), no sólo en el `-avatar-bloques.md`. (Leandro 11-10: «c7 no es selfie shot. es: no handheld camera, no selfie shot. encuadre fijo.»)

⛔⛔ **Prompt de b-roll = arranca por el SUJETO y la ACCIÓN, nunca por el lugar** (Leandro 19-10, arranques H50/H53: «Plano abierto de una cocina/living argentino…» salió la habitación entera con la persona chiquita o sin nadie = AMBIENTE). Prohibido «plano abierto» / «plano general» y describir muebles, decoración o luz como protagonistas. Forma: «ugc, iphone shot. Plano medio cerrado de <quién> <acción>, que ocupa más de la mitad del cuadro… de fondo, <lugar> desenfocado» (lugar ≤ 6 palabras, al final). La variedad entre clips sale del ÁNGULO (frente/perfil/cenital/sobre el hombro), no de alejar la cámara. Test: sin el lugar, ¿se entiende la frase? ¿la acción se lee en miniatura de celular? (Leandro 19-10: «mira la mierda que me dieron tus prompts (captura: «Plano abierto de una cocina argentina a la mañana…» → cocina entera, mujer chiquita; «Plano abierto de un living argentino de tarde…» → living VACÍO)»)

## Doc para Google Omni

(11-10, Leandro; corrige la versión de una hora antes, que mandaba el a-roll como bloque Veo) **Qué va en Omni lo decide Leandro por pieza** (`guiones/<T>/_omni/_piezas.json`; R74: c4, c6, c7 — c1, c2, c3, c5 van con los bloques NORMALES de 8 s del doc de producción y no entran al Omni). ⛔ Pieza **A-ROLL** (persona que habla a cámara, R74-c7) = el **bloque Veo 3.1 de 10 s tal cual** (prompt avatar, tabla del doc de producción de 10 s) + su b-roll en Omni plano por plano + el prompt de imagen del avatar (Leandro 11-10: «c7 también debe tener prompt avatar porque es un a-roll · como el c1»). Pieza **PIZARRA** (R74-c6; Leandro 11-10: «c6, prompt-avatar + bloques omni solo video») = el prompt de imagen de la pizarra MADRE + bloques Omni de 10 s **SÓLO VIDEO** («Starting from the attached whiteboard image…»: cada SHOT dice lo que pasa —borra, dibuja, rótulo nuevo, señala, zoom—, nunca re-describe la pizarra; jamás «Mentra» en el prompt, pinta la marca). Pieza **VO sobre b-roll** (c4): **imagen + video en el MISMO prompt, uno por bloque de voz de 10 s**; si la referencia tiene más de un plano en ese tramo, cada plano es una ESCENA del mismo prompt (`10-second clip with N shots and hard cuts. … SHOT 1 (0-3 s): … HARD CUT. …`), con la voz del bloque verbatim (VO off-screen, o lip-sync en las escenas de la persona y off-screen en las demás). Modelo probado: R74-c4 bloques 1-2 (10-10, «fue efectivo»). Los prompts viven en `_omni/cN-bloques.json` (`planos` por bloque: ids de b-roll · `AROLL:<img>` · `PIZARRA:<img>`); brief `guiones/R74-10S/_raw/_BRIEF-OMNI-BLOQUES.md`. `scripts/pdf/omni_desde_bloques.py` controla voz verbatim, N shots = escenas, HARD CUT, cierre (con frasco sin «no text») y que cada b-roll a generar esté una vez; el PDF lleva los frames de la referencia (REFERENCIA · superimportantes · endcard). (Leandro 11-10: «el pdf era r74 c4 era b-roll… al ser en omni, debe ser imagen + video en el mismo bloque · el c1, c2, c3, c5 son con bloques normales, 8s. el resto con omni · dentro de los 10 segundos, si en el video de referencia había más de 1 plano, ponerlo en escenas en el mismo bloque»)

(11-10, Leandro) VOCABULARIO: «prompt-imagen» = «prompt-avatar»: la IMAGEN MADRE de la que parten todos los bloques del a-roll; puede ser una persona o cualquier otra cosa. La PIZARRA/PIZARRÓN faceless ES a-roll. En Omni, toda pieza a-roll (persona o pizarra) = su prompt de imagen madre + bloques que arrancan de esa imagen y describen sólo el video (persona: el bloque Veo 3.1 de 10 s tal cual; pizarra: bloques Omni sólo video). Las escenas imagen + video en un mismo prompt quedan para VO sobre b-roll (c4). (Leandro 11-10: «prompt-imagen = prompt-avatar. mínima diferencia de que uno es una persona e imagen puede ser cualquier otra. pero su rol es que de su imagen parten todo el resto de bloques, a-roll. prácticamente el pizarra/pizarrón faceless es a-roll»)

(11-10, Leandro) Prompt de PIZARRA (imagen o video): EXPLÍCITO con lo que se ve — cada rótulo TAL CUAL entre comillas y en su idioma («the labels "LA EDAD", "ESTÁS LOCO" and "ACOSTUMBRARSE", each struck through in red»), nunca «the three struck labels»; cada SHOT dice qué queda escrito/dibujado. Movimiento de cámara SÓLO si la referencia lo tiene (`tN_PLANOS.json`: t6 = 0 zooms, cortes secos) → pizarra entera, frontal, cámara fija; el cambio de escena lo hace la mano (borra, dibuja, escribe, señala), no un zoom inventado. (Leandro 11-10: «en un prompt pusiste three struck labels, pero debes poner las etiquetas tal cual. debe ser explícita con lo que se ve en la pizarra. ¿el video de referencia hace zoom en la pizarra? creo que no»)

- ⛔ **BLOQUE SELFIE SHOT** (12-10, Leandro, R75-c2 — PISA «SIEMPRE camara sostenido con mano izquierda. misma imagen exacta.» del 22-09): `Expresiones: tono tranquilo.` (sin «gesticula activamente con manos») y el cierre `… encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.` (sin «misma imagen exacta.»). Lo emite `armar_bloques.py` (`MANO` / `_cierre` / `_gest`) para todo bloque con `selfie`; los NO selfie siguen igual. Copia previa: `_backup-motor/2026-10-12-selfie-handheld/`. (Leandro 12-10: «r75 ad2, así el prompt cuando selfie shot. se modifica por 'siempre handheld camera', y en Expresiones solo 'tono tranquilo.'»)

(07-11, Leandro, H70 c2) ⛔ PIZARRA FACELESS EN OMNI = MARCADOR DIBUJANDO, clips de 10 s, UNA sola imagen: la pizarra EN BLANCO con la mano (anclas de continuidad: anillo plateado + puño de camisa celeste) sosteniendo el marcador negro, rojo y verde en la bandeja. Cada clip = UNA toma continua («one continuous take», sin SHOT ni HARD CUT) en la que el marcador dibuja en vivo al ritmo de la voz: tramos «(0-3 s) …», cada rótulo TAL CUAL entre comillas, cierre «At the end the board shows …», voz en off verbatim. Un dibujo que sigue en el bloque siguiente = clips ENCADENADOS: el siguiente arranca del ÚLTIMO CUADRO del anterior, que Leandro saca en Flow (Claude no lo hace) → `planos` = ["PIZARRA:último cuadro del bloque N (lo sacás en Flow)"] y el prompt dice qué ya está dibujado («nothing is erased»); un dibujo nuevo vuelve a la pizarra en blanco. La madre propia de Omni va en `_omni/cN.json` "prompts_imagen" (pisa la del config de producción). Pisa «la mano sólo señala, sin útil» SÓLO en Omni; con Veo + derivadas sigue igual. Modelo: guiones/H70-10S/_omni/c2-bloques.json → Downloads/MENTRA-H70-10S-OMNI.pdf. (Leandro 07-11: «el H70 · c2 que sea para OMNI, 10s, con marcador dibujando … a partir de una unica pizarra en blanco (unica prompt imagen), hacer los videos que dibujen. si hay algun plano que dure +10s (lo mas probable es que sean 2 clips), solo agarro un frame (lo hago con la opcion de google flow, tu no lo haces) y continuo el segundo clip necesario»)

## Prompt Nanobanana de un plano POV (12-10, R75 c3-c4)

⛔ Prompt Nanobanana de un plano POV = «ugc, POV: close-up manos de <hombre argentino 45 años> …; no mira a cámara, sólo las manos. <lugar>, <luz de la ref>. no text.» — SIN «iphone shot.» (default de `armar_bloques.py`: «ugc, iphone shot. POV» → «ugc, POV» en las madres/POV con prompt propio; la derivada «Sobre «X»:» no lleva prefijo). La LUZ es la de la referencia: R75 c3 (t10, «Ocho de la noche») va «luz de noche» en madre, derivadas y planos del mismo depósito; c4 (t11) es de DÍA según su análisis («luz natural de día») y sigue de día. Con la regla «siempre de día» QUITADA (08-10) la noche vale si el plano la pide; las notas ya no dicen «el plano va de día». ⛔ **La plantilla es FIJA** (Leandro 12-10): `ugc, POV: close-up manos de hombre argentino 45 años de pie <acción>; no mira a cámara, sólo las manos. <lugar>, <luz>.` (+ «no text.» sólo si no hay producto Mentra en cuadro) — NO «POV de un hombre de pie, plano medio: …». `armar_bloques.py` FALLA (`!!`) si un plano POV de una pieza con `pov_voz` (c3/c4) y prompt propio no arranca «ugc, POV: close-up manos de»; ≤40 palabras. (Leandro 12-10: «prompt cuando es POV: ugc, POV: close-up manos de hombre argentino 45 años de pie levantando una caja de cartón de una pila en un depósito; no mira a cámara, sólo las manos. Portón abierto, luz de noche. no text.»)

## Prompts de b-roll: sin texto en pantalla (12-10)

⛔ (12-10, Leandro, R75 ad3/ad4: «no pongas texto» → «en los b-rolls nunca promptear texto en pantalla o subtitulos. forman parte del proceso de edición») Ningún prompt de B-ROLL (Nanobanana ni Veo) pide texto en pantalla, carteles, rótulos ni subtítulos: el texto y los subs se ponen en EDICIÓN. Un cartel/placa/sello de la referencia va como NOTA DE EDICIÓN en la fila del plano, nunca dentro del prompt. (El «no text.» de cierre sigue igual; con producto Mentra en cuadro, sin «no text.».) ✅ Gate `_broll_pide_texto` en `qa_prompts_imagen` (corre en `qa_reno`; `TEXTO EN B-ROLL DECLARADO:` lo salta). (Leandro 12-10: «en los b-rolls nunca promptear texto en pantalla o subtitulos. forman parte del proceso de edición»)

⛔ **El b-roll NO va «en la casa» por defecto: el LUGAR y el ENFOQUE salen de la REFERENCIA** (Leandro 15-10, R75 c4: «no siempre tiene que ser en la casa los b-rolls. creo que los videos de referencia tienen otro enfoque»). R75 c3/c4 replican t10/t11 (POV del dueño en su depósito/taller, mesa de acero, bandejas de frascos) y el doc metió b-roll de hogar (frasco junto a la ventana, estante, hojas sobre madera, mujer en la cama). Antes de escribir cada b-roll: ¿qué muestra la referencia en ese plano y DÓNDE (taller, depósito, producción, exterior, 3D, producto en la mesa de trabajo)? Si la referencia no está en una casa, el b-roll tampoco; si el plano de la ref no existe (guión más largo), el b-roll nuevo sigue el mismo mundo que la ref. Es parte de «réplica = PLANO A PLANO con su ESTILO». (Leandro 15-10: «no siempre tiene que ser en la casa los b-rolls. creo que los videos de referencia tienen otro enfoque.»)

(17-10, Leandro, H40 cuerpo) ⛔ PISA la del 16-10 («render 3d SÓLO adentro del organismo»). RENDER 3D, en cualquier tanda: (1) MUCHO de ADENTRO del cuerpo (cóclea, células ciliadas, nervio, capilares, cerebro, la gota bajo la lengua): lo que se puede contar desde adentro del oído se cuenta desde adentro (el ruido blanco que tapa la onda, el volumen que entra desde afuera, la pastilla que apaga el cerebro y no el oído); (2) de lo NO TANGIBLE (el zumbido, el ruido, el silencio, el sueño, la calma, el tiempo), o transmitirlo con TEXTURA / MATERIAL (el pitido como un hilo de metal que vibra, el ruido blanco como estática o arena, el silencio como terciopelo); (3) un OBJETO conocido (parlante, audífono, blíster, sobre…) TAMBIÉN puede ir en 3D. En un cuerpo con b-roll generado, la MAYORÍA de los clips va en 3D. El frasco Mentra sigue con su foto de producto como referencia (sin «no text.»). Vale para rehooks, FOUNDER y docs de b-roll. (Leandro 17-10: «los del cuerpo que sean bastante 3d render porfavor · (elige «cambiar la regla») · pero que haya mucho de 3d adentro del cuerpo · y de cosas no tangibles o transmitirlas con textura»)

## Doc de producción: toda derivada marcada en color (12-10)

⛔ (12-10, Leandro, R75 c3/c4) En el doc de producción TODO plano cuyo Nanobanana es una derivada «Sobre «X»: …» lleva en su casilla de plano la marca violeta «= SOBRE LA IMAGEN «X»» — también en los BLOQUES A-ROLL POV (madre + derivadas con audioline), no sólo en el b-roll. Lo pone solo `scripts/pdf/marcar_mismo_avatar.py` (lo llama `pdf_produccion_desde_bloques.py`). (Leandro 12-10: «r75 c3 y c4, marca el plano con indicaciones de 'derivada' con color en el doc pdf»)

## Doc de producción: versión PARA LEER (13-10)

El PDF de producción (y su .md) se dibuja con `scripts/pdf/legible.py` (lo llama `pdf_auditoria.py`): (1) todo NUMERADO — BLOQUE n (avatar y POV) y B-ROLL n corrido por pieza (el del banco sigue la cuenta); (2) ningún id interno (c1-P07b-CHARLA) a la vista: se cambia por su número, también en «Sobre «BLOQUE 1»:» de las derivadas y en los pies de frames; (3) en cada b-roll sólo tres marcas — ■ DERIVADA (violeta) · ■ MISMA PERSONA (naranja; del a-roll, de la madre POV o declarada en la nota «misma mujer que P07») · ■ PRODUCTO MENTRA (verde) — y «va en el BLOQUE k»; sin estilo (ACTING/3D…) ni nota de la referencia; banco sin ruta; (4) «Nanobanana:» / «Veo:» en su renglón y el prompt abajo, solo (copiar sin arrastrar el rótulo). Los prompts, tal cual. El config en disco conserva ids y notas (los lee `frames_clave.py`). (Leandro 13-10: «lo que debo copiar se debe mantener tal cual, pero el resto debe gestionarse… estos nombres c1-P07b-CHARLA no me aparezcan, sino CLIP 1… optimizar la legibilidad»)

## B-roll de tandas hermanas (H31/H32, 13-10)

(Leandro 13-10) Dos tandas hermanas (mismo tema, p. ej. H31 «regalo para mamá» y H32 «regalate») NO llevan b-rolls gemelos: un prompt de la 2.ª tanda que repite el objeto + lugar + ángulo de la 1.ª (flores en la mesa, caja de perfume en la mesa, 3 frascos sobre la mesa) es un clip REPETIDO aunque se genere de nuevo. Se cambia el OBJETO (pañuelo en vez de perfume, bombones en vez de flores), el LUGAR (frascos en el baño, asado en la galería) o el ÁNGULO. Tampoco se reusa el mismo archivo entre hermanas (`broll_reuso_founder`, no declarable). Ejemplo hecho: `Downloads/PROMPTS-BROLL-H32-MADRE-v2.md`. (Leandro 13-10: «se genera prácticamente el mismo tipo de clip (casi idéntico). necesitamos otros, porque repites flores en la mesa, caja con perfume en la mesa, etc etc.»)

(Leandro 13-10, aclaración al ARMAR con el banco) Al elegir b-roll del BANCO para una tanda hermana, sólo cuenta no repetir el MISMO archivo (`broll_reuso_founder`); escenas PARECIDAS a la otra tanda (otra mesa familiar, otra mujer durmiendo, otros 3 frascos) VALEN y no se cuentan ni se frena por eso. La regla de gemelos de arriba es para ESCRIBIR prompts nuevos, no para elegir del banco. (Leandro 13-10: «mientras que no se repitan los mismos videos/clips (prompt no importa), como te parezca más rápido.»)

## Referencia hecha con Veo 3.1 (voz dentro del a-roll): se analiza por CLIPS de ≤8 s (14-10, R75 c3-c4)

⛔ Referencia hecha con IA (Veo 3.1) cuya voz sale de los propios clips a-roll (POV de manos o persona sin lipsync; R75 c3 = t10, c4 = t11) NO es «VO sobre b-roll». Cada clip de Veo dura ≤8 s y trae SU audioline (y su acento) → el análisis agrupa los cortes en CLIPS: un corte cada 5-8 s = clip nuevo (se nota en el arranque: imagen nueva o la MISMA imagen previa; además salta el volumen/tono de la voz). Un corte antes de 5 s es (a) cambio de formato: b-roll full encima mientras sigue el audio del clip, o pantalla dividida; o (b) recorte de silencio dentro del mismo clip (mismo lugar y encuadre, la voz sigue). Lo que se ve de cada clip (manos POV, persona de perfil) es A-ROLL; b-roll = sólo lo que tapa el audio de un clip (render 3D, macro, producto) o la otra mitad de un split, que se mide en TODA su duración. Doc de producción: 1 bloque a-roll por clip de la ref (+ los que pida un guión más largo, declarados como EXTRA); NUNCA convertir un recorte en un b-roll mudo, ni un a-roll de la ref en b-roll + «gemelo», ni partir un clip continuo de 7-8 s en dos de «≤4 s». El estilo de cada clip se copia (si la ref muestra al dueño de perfil, no se pasa a POV). Medido en R75 (14-10): t10 = 8 clips (b-roll sólo en 0-7,6 · 22,9-29,9 split · ~32-36,8 · 38,7-40,9); t11 = 9 clips (splits 9,8-19,0 y 26,0-33,9 · pote 19,0-26,0 · raíces 35,8-41,6). (Leandro 14-10: «este motor veo3.1 gestiona hasta 8s por video generado… cada bloque tiene un audioline… lo normal son cortes entre 5 y 8 segs. si un corte aparece antes, puede ser un cambio de formato visual (b-roll fullscreen superpuesto mientras corre el audio del a-roll, o pantalla dividida)»)

## Réplica: el LUGAR de cada plano es el de la REFERENCIA, aunque el guión nombre otro (14-10, R75 c3)

⛔ En una réplica, el lugar de un plano sale de lo que MUESTRA la referencia en ese tramo, no de lo que dice la frase del guión. R75 c3: el guión dice «embalando en el comedor de mi casa» y el doc pidió un b-roll en un comedor; en la referencia (t10, 7,6-15,2 s) ese tramo es el MISMO depósito del a-roll, un solo clip sin corte. Si el guión nombra otro lugar, se queda el de la referencia (el texto lo cuenta la voz). (Leandro 14-10: «b-roll3 es deposito, vos lo captaste mal»). (Leandro 14-10: «b-roll3 es deposito, vos lo captaste mal»)

(15-10, R75 c6 ← t13 Humedex) LÍMITE de esta regla: de la referencia se copia el PAPEL de cada plano (llegada, producto, problema, uso, resultado, CTA), el tipo de plano y el estilo (persona de perfil, no mira, plano general, luz), NO el mundo del PRODUCTO de la otra marca. Si el lugar de la ref existe por SU producto/problema (Humedex = humedad en paredes → obra, rodillo, escalera), el lugar sale de NUESTRA comunicación: dónde vive el problema de Mentra en el guión (se levanta / se acuesta con el zumbido → cama, cocina de mañana, sillón). El depósito/taller de un dueño (t10/t11) sí se copia: cuenta el despacho de Mentra. Prueba: «¿esta escena tiene sentido para lo que DICE nuestra frase?» — si no, gana la comunicación. (Leandro 15-10: «no tiene sentido que esté pintando al ad6 como el video de referencia. hazlo de acuerdo a la comunicación»)

## Réplica: la ACCIÓN de cada plano a-roll es la de la REFERENCIA, no un gesto que ilustra la frase (14-10, R75 c3)

⛔ La imagen de un bloque a-roll de réplica copia la ACCIÓN y el OBJETO que muestra la referencia en ese clip (adaptados a Mentra), no un gesto inventado para ilustrar la frase del guión. R75 c3 BLOQUE 4: el guión dice «el pitido en el oído…» y el doc pidió «POV mano que se toca la oreja»; en la referencia (t10, 22,9-29,9 s) es un SPLIT: arriba la mano agarra tierra seca de una maceta y la deja caer, abajo el macro de la tierra agrietada → arriba «la mano agarra hojas de ginkgo secas y las deja caer», abajo el 3D del oído con poca sangre. Antes de escribir el prompt, mirar el cuadro del medio del clip de la ref (no sólo el del arranque). (Leandro 14-10: «no existe pov oreja. puede ser un pantalla dividida»). (Leandro 14-10: «no existe pov oreja. puede ser un pantalla dividida, verifica con claude tambien»)

(PISADO 26-11 → `reglas/PROMPTS-E-IMAGENES.md` § POV / primera persona: «NO PHONE ON-SCREEN.» obligatorio + «snapshot iphone shot» (26-11, ARKON)) ## A-roll POV = UN solo prompt-imagen: un gesto distinto de las manos NO pide imagen nueva · POV = «Handheld POV.» (15-10, R75 c4)

⛔ En un a-roll POV (manos de quien filma; ref hecha con Veo, R75 c3/c4) las manos se mueven TODO el tiempo dentro de cada clip de 6-8 s: el cuadro que el análisis toma de cada clip (palmas arriba, señalando, mano con el frasco) es sólo un instante de ese movimiento. Un gesto distinto NO es motivo para un prompt de imagen nuevo: TODOS los bloques a-roll POV de la pieza salen de la MISMA imagen madre (un solo Nanobanana) y lo que cambia es el Veo (el gesto, o una acción con lo que YA está en la imagen). Un plano POV MUDO que sólo cambia el gesto en el mismo lugar NO va (15-10, ver el párrafo de abajo: se quita). Imagen nueva sólo si la referencia cambia de LUGAR, de CÁMARA (POV → persona de perfil en 3.ª persona) o muestra un OBJETO que no está en la madre. Aclara la regla del 14-10 «la ACCIÓN de cada plano a-roll es la de la referencia»: esa acción va al Veo, no a otra imagen. El Veo de un POV arranca «Handheld POV.», NUNCA «Static camera.» (es alguien filmando con el teléfono en la mano). En el doc: el bloque sin imagen propia dice «Imagen: NO se genera — la MISMA del BLOQUE 1». (Leandro 15-10: ««R75 · c4 · de t11, tus cambios son simplemente gesticulares de las manos, tu lo capturas diferente por el frame, pero a lo largo de los clips estas manos se mueven constantemente. no es motivo para nuevo prompt imagen. es a-roll de un único prompt-imagen. no static camera porque es pov.»»)

(15-10, Leandro) Un b-roll que sale de la imagen del a-roll y sólo cambia el GESTO de las manos NO va: en la referencia es el mismo clip del a-roll (recorte o gesto), el análisis lo tomó mal como plano aparte. Se QUITA del doc (no se pasa a «Veo desde la madre»). R75 c4: fuera «manos se abren hacia el taller» (BLOQUE 1) y «manos abiertas, si no funciona» (último bloque); el bloque queda entero, sin nada encima. (Leandro 15-10: ««los b-rolls que corresponden a la imagen del a-roll y el cambio es simplemente gesto de manos, prefiero que los quites porque estan mal analizados» (R75 c4)»)

## Réplica: NO se juzga con las reglas FOUNDER / rehook (16-10)

(16-10, Leandro) Una réplica de una referencia de OTRA marca se copia plano a plano y NO se evalúa ni se corrige con las reglas nacidas para FOUNDER y rehooks: arranque con b-roll, cartel del hook rotativo, 2 formatos por hook, b-roll que «sucede», encuadre abierto/cerrado, «qué comunica» sin repetir entre videos, onda roja ≤ 2. Lo que la referencia hace (aunque repita un b-roll, arranque con a-roll + texto, etc.) es lo que va. Siguen valiendo las reglas propias de la réplica (plano a plano con su estilo, endcard reciclada, subtítulo estándar de la casa, producto Mentra). Lo que se observe de la referencia frente a esas reglas (si arranca con b-roll, b-rolls compartidos entre referencias, formatos del hook) SÍ se ANOTA como dato en `Downloads/<H>/_referencias/_analisis/_OBSERVACIONES.md` — puede servir más adelante — pero NO cambia la edición de hoy. (Leandro 16-10: «igual cuando son videos de referencia de otra marca, no se les juzga de acuerdo lo que hablamos de los rehooks, b-rolls en el hook, etc.» · «pero sí se puede anotar. maybe nos sirve en algún momento pero no para editar hoy»)

## Arranque distinto entre los videos de la tanda — TODA tanda (17-10)

(17-10, Leandro, tras el Loom de Gonza «Evitar similitud creativa», `feedback/2026-10-17-loom-gonza-similitud-creativa.md`) En TODA tanda (FOUNDER, réplica/REF, rehook, ángulo) no hay dos videos que arranquen igual: los primeros segundos (0 s → 1.ª minipausa) difieren en FORMATO y en lo que COMUNICA lo que se ve. Si todos arrancan con la misma persona a cámara y el mismo titular, Meta los lee como un solo anuncio y no vende (H35 FOUNDER: 6 de 9 a «arreglar»). FOUNDER: como ya dice `reglas/FOUNDER-GRABACION-REAL.md` § Arranque rotativo. RÉPLICA: se copia la referencia plano a plano (sigue valiendo); al armar el doc, el coordinador lista el arranque de cada pieza (formato + qué comunica) y si dos piezas de la tanda chocan, la SEGUNDA cambia su arranque (otro b-roll u otro formato: full · pantalla dividida · pip croma · card), sin tocar el guión. Tabla ARRANQUE (pieza · formato · qué comunica) en el doc o en `_DECISIONES.md` antes de generar/editar. (Leandro 17-10: «(Loom de Gonza 17-10, similitud creativa) fundamental que lo tengas MUY EN CUENTA EN LAS RENOVADAS, EN LAS FOUNDER Y LAS QUE SEA · (¿vale también para las réplicas?) si»)

## ⛔⛔⛔ CLIPS METÁFORA: PROHIBIDOS (18-10)

⛔⛔⛔ (Leandro 18-10, en mayúsculas, viendo H40 ad5: pila de sobres sobre «lo tienen hace años») NINGÚN clip (b-roll, insert, 3D, arranque de hook, cuerpo) puede ser una METÁFORA o ANALOGÍA: el clip muestra LITERALMENTE lo que se dice (la persona, el oído, el lugar, el objeto, la acción real), nunca algo que «lo representa» (sobres = años, vela que se apaga = bajar el zumbido, almohadón = tapar, hilo de metal = pitido, arena/estática = ruido, terciopelo = silencio). PISA la parte (2) de la regla del 17-10 «RENDER 3D … transmitirlo con TEXTURA / MATERIAL»: lo no tangible se muestra con su efecto REAL (la persona molesta, el oído, la cóclea/células ciliadas/nervio por dentro en 3D anatómico), no con una textura. Vale para docs de b-roll, prompts, elección del banco y edición. Al escribir cada prompt: «¿un espectador sin audio entiende QUÉ se dice con este clip, sin traducir un símbolo?» → si hay que traducir, es metáfora y no va. (Leandro 18-10: «CLIPS METAFORA NUNCA JAMÁS, PROHIBIDO») ⚠ AJUSTADA 03-11 (Leandro): la prohibición de metáforas sigue entera, pero «muestra LITERALMENTE lo que se dice» ya no obliga a retratar la oración exacta: el b-roll cumple una FUNCIÓN del guión (relleno con intención: dolor, frustración, cotidiano, producto en la oferta) con cosas reales → § «Réplica: cada b-roll … FUNCIÓN» (al final).

(18-10, Leandro, 2.ª respuesta) La prohibición INCLUYE la PIZARRA: nada de dibujos-analogía (la diana, la canilla, la planta con flechas, el banquito, el tablero del auto, las dos líneas) — la skill `formato-pizarra-dibujos` queda VENCIDA en eso; en pizarra se dibuja LITERAL (el oído, la cóclea, el nervio, la persona, el producto). Y se REVISA lo ya hecho: H40 (hooks + cuerpo LOTAPA) y H39 (hooks + cuerpo FINDEANO de sus completos): todo clip metáfora se lista (qué se dice ahí → clip literal + prompt) y se reemplaza en versión nueva (lo entregado no se pisa). (Leandro 18-10: «(¿también la pizarra con dibujos/analogías?) «sí» · (¿se revisan el cuerpo LOTAPA y H39?) «sí»»)

⛔⛔ (19-10, Leandro, H39 chat 9) Los clips METÁFORA que se reemplazan en la revisión (H39: 4 de los hooks + ~21 del cuerpo FINDEANO) salen del BANCO, TODOS los que hagan falta — NO se le piden a Leandro para generar (pisa, para esta revisión, el «b-roll GENERADO por Leandro» de H39). Igual pasan `broll_reuso_founder` (ningún clip ya usado en otro FOUNDER), el clip muestra LITERAL lo que se dice en ese tramo y ninguno se repite en el video. (Leandro 19-10: «no, usa clips del banco, todos los que necesites») (Leandro 19-10: «3. no, usa clips del banco, todos los que necesites.»)

⛔⛔ (19-10, Leandro, H39 chat 10) Cuando el banco NO tiene un clip literal libre para la frase exacta (medido en FINDEANO: fin de año, fiestas, «5.000 personas», 3x2/envío, garantía, devolver el dinero — 0 libres), el reemplazo de la metáfora se busca POR EL BLOQUE DE LA ESTRUCTURA del guión: dolor/consecuencia → persona viviendo el pitido/cansancio/insomnio · prueba social → personas bien/aliviadas · producto → frasco/gotero/oído 3D anatómico · oferta/CTA → producto o celular. En el cuerpo FOUNDER valen PERSONAS (pisa el «sin personas» del cuerpo FINDEANO 17-10). Sigue: nada de clips con hologramas/cerebros/ondas superpuestos, `broll_reuso_founder`, ninguno repetido; si ni el bloque tiene clip → Gonza (≤5 s solo). (Leandro 19-10: «busca clips de acuerdo a la estructura.») (Leandro 19-10: «busca clips de acuerdo a la estructura.»)

## PDF de producción: prompts COPIABLES (19-10)

⛔⛔ (19-10, Leandro, H39 chat 10) TODO PDF de producción / doc de prompts que se le da a Leandro (prompts de imagen, de video, bloques/audiolines, inserts, b-roll): cada prompt/bloque se imprime en su caja legible y JUSTO DEBAJO **4 copias seguidas** del MISMO texto en letra mínima, **cada copia en UN SOLO renglón** (tamaño calculado para que entre en el ancho; triple clic → Ctrl+C copia el prompt entero; 4 = más margen para apuntar con el mouse). Las imágenes de referencia van IMPRESAS en el PDF (en un .md sólo se ven con hover: «no me sirve si no están impresas»). Modelo: `scripts/pdf/prompts_md_a_pdf.py` (md → PDF, verificado con fitz: 4 × prompts renglones completos). ✅ (25-10, H6) El PDF de producción ya las pone solo: `pdf_auditoria.py` (`copias()`/`_celda()`) bajo cada PROMPT DE IMAGEN, cada Nanobanana/Veo de b-roll y cada bloque Audioline (el VO corrido, no); verificado 286/286 con fitz. ⏭ Falta `omni_desde_bloques.py` (doc Omni). (Leandro 19-10: «quiero que esto lo hagas SIEMPRE que me des un pdf producción con los prompts/bloques») (Leandro 19-10: «quiero que no agregues 1 sino 4 consecutivos uno justo debajo del otro (…) quiero que esto lo hagas SIEMPRE que me des un pdf producción con los prompts/bloques»)

⛔⛔ (19-10, Leandro, H39 chat 11) Cada vez que se le pide a Leandro que genere algo (imagen, video, insert, b-roll) o que abra otro chat, los PROMPTS EXACTOS van PEGADOS EN EL CHAT, cada uno en su propio bloque de código (un bloque = un prompt, nada más adentro: ni título, ni comentarios, ni rutas), listos para copiar y pegar tal cual. Arriba de cada bloque, UNA línea: qué es, para qué pieza, con qué herramienta (Nanobanana / Veo) y con qué NOMBRE guardarlo y dónde. El doc/PDF sigue existiendo, pero NO alcanza con mandarle el link. Vale también para el prompt de la sesión siguiente («Leé …_SIGUIENTE-SESION.md y hacé la próxima tarea pendiente.»): va en su bloque al cerrar cada chat. (Leandro 19-10: «dame para copiar siempre los prompts exactos para copiar y pegar listos») (Leandro 19-10: «dame para copiar siempre los prompts exactos para copiar y pegar listos. no quiero tener que poner /rename ni nada.»)

(20-10, Leandro) Los 4 renglones mínimos de cada prompt van de COLOR según la herramienta: **naranja chillón `#FF6A00` = Nanobanana Pro** · **morado `#8B00FF` = Veo 3.1** (otra etiqueta → gris). Lo hace solo `scripts/pdf/prompts_md_a_pdf.py` leyendo la etiqueta que va justo antes del bloque (`Nanobanana Pro:` / `Veo 3.1:`), así que el .md tiene que llevar esa etiqueta encima de cada prompt. (Leandro 20-10: «los renglones minúsculos de los prompts: hazlos de color naranja (chillante) Nanobanana Pro, morado los de Veo3.1»)

⛔ (30-10, Leandro) En el doc/PDF de prompts de Flow (`Downloads/H<NN>-R<n>-PROMPTS-FLOW-HOOKS.md` → `.pdf`), CADA clip de b-roll lleva, debajo de su título, la ORACIÓN ENTERA del hook donde va, con las palabras del tramo donde aparece el clip en DORADO (`#B8860B`, negrita); las filas de STOCK (sin sección propia) llevan la suya debajo de su tabla. Lo hace SOLO `scripts/pdf/prompts_md_a_pdf.py` (llama a `scripts/pdf/oracion_por_clip.py`, idempotente, también reescribe el .md gemelo): el texto sale de `<proyecto>/adN/_tomas.json` y lo dorado = la cita «…» de la columna «tramo en el hook» de la tabla → la tabla tiene que traer la cita LITERAL del guión. Si una cita no se encuentra, el script lo avisa («sin encontrar») y se corrige la cita, no se escribe a mano. (Leandro 30-10: «cada clip b-roll de los pdf, que tambien pongas la oración en donde se encuentra su colocación(las palabras que se supone en dodne aparece que se coloreen de dorado)»)

## Prompts de B-ROLL generado = formato de la era R (19-10)

⛔⛔ Todo prompt de b-roll a generar (renovada, FOUNDER, arranques, cuerpo) vuelve al formato de R74/R75 (`broll-style-ref/PROMPTS-APROBADOS-POR-ESTILO.md`), NO al de H39/H40/H50 (16-19 oct, rechazado). (1) UN estilo de la LISTA CERRADA por clip, declarado: 3D DIGITAL · 3D GOLDEN · PRODUCT · SELFIE · ACTING (SELFIE y ACTING no se mezclan en una pieza; 3D DIGITAL y GOLDEN tampoco); objeto suelto, lugar, metáfora y catálogo de 25 estilos (`ESTILOS-VISUALES.md`) quedan FUERA. (2) Imagen 25-35 palabras: 3D = `Render 3d:` + UNA parte del cuerpo + lo que le pasa + fondo oscuro + `no text.`; ACTING = `ugc, iphone shot.` + persona argentina + edad + pose + emoción + `no mira a cámara` + cuarto y luz en 3-4 palabras + `no text.`; PRODUCT = `ugc, iphone shot. Close-up` del frasco + UN gesto + lugar desenfocado (sin no text). (3) Veo ~15 palabras: `Handheld shot.` (persona/producto) o `Push in.` (3D) + UNA acción + `No dialogue.` (~~`Static camera.` o `Slow push-in.`~~ PISADO 29/31-10 → § «Push in.», NUNCA «Slow push-in»; lo frena `gate_prompts_flow.py`) (4) PROHIBIDO en el prompt: órdenes de composición («zona libre para la persona», «acción en la banda del medio», «tercio de arriba despejado»), «Vertical 9:16», «In the first 2 seconds», sonido; el encaje del pip/split se resuelve en edición. (5) Frase que nombra el pitido (1.ª/2.ª mención) con b-roll → 3D del pitido o persona sufriéndolo. (6) RESULTADO → transformación en el mismo clip (empieza con el síntoma, termina aliviado). (7) PRODUCT (frasco) sale del BANCO, no se genera. Medido: R74/R75 imagen 33 palabras · Veo 15; H39/H40/H50 56-62 · 29-33; PRODUCT 25 % → 0 %. Análisis: `Downloads/FOUNDER/FOUNDER-H50-RENOVADA-1/_ANALISIS-BROLL-19-10.md`. Modelo: `PRODUCCIÓN/H50…/MENTRA-H50-H53-FOUNDER-ARRANQUES-v4.md`. (Leandro 19-10: «no pienso hacer los B-rolls que me acabas de poner en H50 y H53 porque son muy deficientes. Y siguen saliendo iguales que la renovada de ayer · 1. lista cerrada · 2. sí (sin órdenes de composición) · 3. esos los utilizas del banco»)

⛔⛔ VARIEDAD en la tanda (Leandro 19-10, captura de H50-01…04 del v4: dos ACTING «persona con la mano en la oreja» y dos 3D «oído con brillo rojo» = iguales). Ningún clip a generar de una tanda repite lo que SE VE: cada 3D muestra OTRA parte del mecanismo (cóclea · nervio auditivo · células ciliadas · vasos · cerebro/zona auditiva · tímpano · onda de sonido sola · cabeza translúcida) y cada ACTING OTRO gesto y OTRA situación (nunca dos «mano en la oreja»; variar: sacude la cabeza, aprieta los ojos, almohada sobre la cabeza, aparta la taza, levanta la mano en la audiometría, auriculares puestos…). Antes de entregar: tabla «clip · estilo · qué se ve» con la columna «qué se ve» sin repetidos, cruzada también contra el CUERPO compartido. Estilos parejos (p. ej. 6 3D / 6 ACTING), cada uno justificado por su frase; el resto de estilos de la lista cerrada (PRODUCT) entra como 2.º clip del banco donde la frase lo pide («te muestro con qué», «solución sí hay»). Modelo: `PRODUCCIÓN/H50…/MENTRA-H50-H53-FOUNDER-ARRANQUES-v5.md`. (Leandro 19-10: «pero porque todos acting? necesito que haya mas variedad de estilos (que se justifiquen en el momento que se coloquen, obviamente) · [captura] hice 4 prompts con 2 identicos a otros 2»)

(20-10, Leandro, H59/H60 — AMPLÍA la LISTA CERRADA) IMPACTO entra PARA SIEMPRE a la lista cerrada de estilos de b-roll generado (también FOUNDER): 3D DIGITAL · 3D GOLDEN · PRODUCT · SELFIE · ACTING · IMPACTO (formato y ejemplos: `reglas/BROLL.md` § IMPACTO y `Downloads/R72-R73-REHOOK-IMPACTO-PROMPTS.md`). CÁMARA DE SEGURIDAD (CCTV NOCTURNO de `broll-style-ref/ESTILOS-VISUALES.md`) NO entra: valió SÓLO para H59/H60. ACTING DE MANOS (sin cara ni cabeza) es ACTING, no un estilo «objeto». (Leandro 20-10: «(¿IMPACTO queda en la lista de estilos para siempre o sólo para estas tandas?) para siempre. (CÁMARA DE SEGURIDAD) no para siempre, solo estas tandas.»)

⛔⛔ (01-11 20:2x, Leandro, PARA SIEMPRE) **B-ROLL ACTING/SELFIE en un LUGAR PÚBLICO REAL (bar, café, supermercado, sala de espera, colectivo…) → el prompt de IMAGEN (Nanobanana) termina, justo al final y después de `no text.`, con la cláusula VERBATIM «plano muy cercano, like snapshot low-angle.»**. Origen: H69 R3 n.º 2 (mujer en un bar de barrio): «me dio un resultado mucho mejor». Sólo b-rolls: el avatar a-roll NO la lleva (su encuadre deja el aire de subs y cartel). Interiores de casa (cocina, cuarto, patio propio) no la llevan. La calle sigue prohibida (24-08). Una derivada del mismo lugar (misma persona, misma mesa) la repite, para que los planos encajen. Es cláusula fija: no cuenta para el tope de 25-35 / 40 palabras de la descripción. (Leandro 01-11: ««en el pdf de h69 r3, el prompt imagen del clip Numero 2, añadí esto justo al final "plano muy cercano, like snapshot low-angle." y me dio un resultado mucho mejor. lo propongo cuando son lugares publicos reales(ugc)» · «1- solo b-rolls. 2- siempre» (01-11 20:2x)»)

⛔⛔ (01-11 21:3x, Leandro, PARA SIEMPRE) **Doc de LO QUE FALTA generar: todo bloque a-roll faltante cuyo avatar ya se usó lleva la IMAGEN del avatar en el PDF, al lado del bloque (rótulo «avatar a adjuntar en Flow» + ruta del archivo), y una copia en `Downloads/<T>-AVATAR-<pieza>-<imagen>.png` para adjuntarla rápido en Flow.** Fuente: primero la imagen ORIGINAL de Nanobanana (Downloads, Downloads/<T>*); si no está, el CUADRO 0 de un a-roll ya generado de la misma pieza (`<T>/_flow/subir/<pieza>-IMG-<imagen>-cuadro0.png`; 03-11: «el frame inicial suele ser el ideal», no se re-elige → § Frame del avatar = el CUADRO 0). 03-11: vale también para los b-roll «■ MISMA PERSONA» y lo hace `scripts/pdf/avatar_a_adjuntar.py` (nunca a mano). Avatar que todavía no existe (pieza sin generar): queda el prompt de la imagen madre. El doc nuevo sale como archivo NUEVO (v6), nunca pisa el entregado. Origen: H29 v6-FALTA, c1 OFERTA 3/3 → `Downloads/H29-AVATAR-c1-ComedorDosEnvases.png`. (Leandro 01-11: ««si el faltante corresponde a un bloque a-roll, pon el avatar usado en dos lugares: en el pdf y en la carpeta descargas para ubicarlo rapidamente y utilizarlo» (01-11 21:3x)»)

## Innovar la posición de cámara (20-10)

(20-10, Leandro) Cuando un b-roll repite un motivo ya visto (oído interno, cóclea, vaso sanguíneo, oreja), además de cambiar de motivo se puede INNOVAR DESDE DÓNDE ESTÁ LA CÁMARA: desde adentro del canal mirando hacia afuera, desde abajo, cenital, a ras del objeto, siguiendo a la gota o a la partícula, desde atrás de la persona. Antes de escribir un prompt de b-roll, mirar si el motivo y el punto de vista ya salieron en otro FOUNDER/tanda (`grep` en `PRODUCCIÓN/*/*.md`); si el motivo es obligatorio (p. ej. «la causa» = circulación), cambia el punto de vista. Leandro 20-10: oreja dorada y vaso sanguíneo por dentro «ya los vemos siempre». (Leandro 20-10: «(H59-06b, 3D del oído interno con la circulación trabada) dejalo. pero la próxima puedes innovar desde qué posición está la cámara.»)

## Coordenadas: PRIMERO respecto del ENCUADRE (23-10)

⛔⛔ (23-10, Leandro: «las coordenadas deben basarse principalmente con respecto al encuadre (piso, techo y laterales)» · «el resto también es válido») Toda coordenada de una medición (análisis de referencias, TIMELINE, fichas, specs de muestras, gates, informes) se da PRIMERO respecto del ENCUADRE: distancia en px al TECHO (y=0), al PISO (y=1920) y a los LATERALES (x=0 y x=1080), o el % del alto/ancho del cuadro, en el lienzo 1080x1920. La referencia al cuerpo (pelo, ojos, mentón, hombros: «pisa el pelo», «pegado al cuello») TAMBIÉN vale y va al lado, de complemento, nunca sola. Así una medida no depende de la escala de la fuente: en H62, `build_timeline.py` daba todo ×1,5 por asumir refs de 720. Herramienta: `analisis/refs-edicion-2026-10-23/_scripts/build_timeline.py` (columnas techo · piso · izq · der). (Leandro 23-10: «las coordenadas deben basarse principalmente con respecto al encuadre (piso, techo y laterales) · el resto tambien es valido»)

## Veo/Flow: «Push in.», NUNCA «Slow push-in» (29-10)

⛔⛔ (29-10, Leandro) En Flow/Veo 3.1 Lite «Slow push-in» YA NO FUNCIONA (el «Slow» rompe el movimiento). Todo prompt de video NUEVO abre con «Push in.» (no «Slow push-in.», no «Very slow push-in», no «Slow camera push-in»). Las demás aperturas siguen igual (~~«Static camera.»~~ ⛔⛔ PISADO 31-10, Leandro: «no pongas nunca más "Static camera"» — en NINGÚN prompt, tampoco «static camera on tripod»; default persona/ACTING → «Handheld shot.», 3D → «Push in.»; H66 R4 corregido · «Tracking shot …» · «Handheld POV.» · «Macro static shot.»). Los docs/PDF YA ENTREGADOS no se corrigen: Leandro escribe «Push in» al generar. Plantillas actualizadas: `broll-style-ref/PROMPTS-APROBADOS-POR-ESTILO.md`, `_RECETAS-MANUAL.md` § Veo abre con la cámara, /prompteo, `suggest_broll.py`. (Leandro 29-10: «el "Slow" de "Slow push-in" no funciona más. Ahora funciona solo "Push in". no corregir pdf, pero modificar sistema al crear prompts»)

## Imagen = CUADRO 0 del video: muestra el ESTADO INICIAL de la acción (31-10)

⛔⛔ (31-10, Leandro, H66 R4 «Man closing car trunk») La imagen Nanobanana es el PRIMER CUADRO del clip: describe el estado ANTES de la acción del prompt de video. Acción que cambia un estado (cerrar/abrir, apagar/prender, tapar, guardar, sentarse) → la imagen lo dice explícito: «trunk wide OPEN, his hand on the lid» para cerrar. Si la imagen ya muestra el estado final, Veo hace la acción al revés (abrió el baúl). Arreglo de un clip ya generado: invertirlo con ffmpeg (`-vf reverse -af areverse`, archivo NUEVO `…_REVERSA_…`). (Leandro 31-10: «este clip hazlo en reversa, ya que abre el baul en lugar de cerrarlo (ya que en la imagen no especificaste que baul abierto con mano en la tapa, sino que ya estaba cerrado) (31-10, H66 R4)»)

## PDF de prompts / bloques / producción: la ORACIÓN de cada clip, coloreada (01-11)

⛔ PARA SIEMPRE (Leandro 01-11 21:5x) en TODO PDF con prompts, bloques o de producción (doc completo, de LO QUE FALTA, de pedidos de Flow): debajo del título de CADA clip (b-roll, bloque a-roll, REUSA, pedido) una línea «Oración: «…»» con la oración COMPLETA del guión donde entra el clip y las palabras que el clip CUBRE coloreadas (color propio, en negrita, distinto del NARANJA de Nanobanana y del MORADO de Veo). Bloque a-roll = todo su texto coloreado. La oración sale del plano a plano / del plan (verbatim, TEXTO DEL CLIENTE); sin mapeo → «Oración: (sin mapear — ver referencia)», nunca inventada. Antes de entregar, Claude MIRA 2-3 páginas del PDF en PNG (color legible, línea sin cortar, sin pisar imágenes). (Leandro 01-11: «que en el pdf diga a la oración que corresponde el clip, y coloreado las palabras que abarcaría el clip · siempre en los pdf con prompts/bloques/producción»)

⛔ (Leandro 01-11 22:1x) El renglón chiquito PARA COPIAR (y la celda de prompts de donde sale) lleva SÓLO el prompt: Nanobanana + Veo, nada más. La nota de producción (plano de la ref, tiempos «4,1-7,2 s», «pantalla completa · VIDEO», «en la ref…», «termina en disolvencia…») va FUERA: en la columna «plano» o en el config, nunca pegada al final del prompt con «<br/><i>…</i>». Control antes de entregar: el texto del PDF no tiene «pantalla completa» ni «disolvencia» dentro de un renglón de copiar. (Leandro 01-11: «esto no va en el renglón único chiquitito para copiar "b37 plano 2 · 4,1-7,2 s · pantalla completa · VIDEO. Manos abriendo la caja…"»)

## ⛔⛔ Persona (mujer u hombre): NUNCA canas, salvo REF con el pelo COMPLETAMENTE canoso (03-11)

Leandro 03-11: «cuando promptees una mujer, nunca digas que tiene canas, a menos que una REF lo tenga completamente; sino no». Y minutos después, para los hombres: «lo mismo con hombre». Vale para TODO prompt de una persona, MUJER u HOMBRE (avatar, b-roll, Nanobanana, Veo, 3D pixar, 2D, dualcast, réplica): fuera «canas», «canoso/a», «pelo/cabello gris», «barba/bigote canosos o grises», «plateado», «entrecano», «canas naturales», «grey/gray/silver hair», «grey beard», «salt and pepper». ÚNICA excepción: la REFERENCIA muestra a la persona con el pelo (o la barba) COMPLETAMENTE canoso/gris → se puede nombrar. Ref con canas PARCIALES (mechas, raíz, «castaño con canas») → NO se nombran. Sin ref → NO se nombran. Cómo aplicarlo: con 55+ años nombrar un color que no sea gris (castaño, castaño claro, oscuro, rubio), porque el motor tiende a agregar canas solo por la edad. Las tandas ya generadas no se tocan. Los ejemplos que decían «pelo gris» / «con canas naturales» (/prompteo, memoria) y «Hombre argentino 55 años, canoso» (IMPREVISTOS) se corrigieron el 03-11. (Leandro 03-11: «cuando promptees una mujer, nunca digas que tiene canas, a menos que una REF lo tenga completamente; sino no.»)

## ⛔⛔ B-roll «■ MISMA PERSONA» con el a-roll ya generado → frame del avatar en el PDF + copia en Descargas (03-11)

Leandro 03-11: «si un b-roll dice necesita la MISMA PERSONA que el a-roll que ya se generó, debes poner en el pdf un frame del avatar y ponerlo en la carpeta Descargas así la puedo utilizar». Amplía la regla del 01-11 (bloque a-roll faltante → avatar en el PDF + Descargas) a los b-roll. Doc de producción y doc de LO QUE FALTA: todo b-roll marcado «■ MISMA PERSONA que el a-roll» cuya pieza YA tiene el a-roll generado lleva (1) una sección «AVATAR A ADJUNTAR EN FLOW · <imagen>» con el frame, justo antes de «B-ROLL A GENERAR», con la ruta y qué B-ROLL lo usan; (2) en la casilla de cada fila marcada «■ ADJUNTAR <archivo>»; (3) la copia en `Downloads/<T>-AVATAR-<pieza>-<imagen>.png`. A-roll sin generar todavía → nada (queda el prompt de la madre). La persona que sale de OTRO b-roll («MISMA PERSONA que «<b-roll>»») → nada. ⛔ Lo hace la HERRAMIENTA, nunca a mano: `scripts/pdf/avatar_a_adjuntar.py <config> [--seco]` (también el caso del 01-11); la corre sola `pdf_produccion_desde_bloques.py`; en un doc de LO QUE FALTA se corre antes de guardar el config en `analisis/`. Origen: H29 v9-FALTA (c2 ×3, c3 ×7). (Leandro 03-11: «si un b-roll dice necesita la MISMA PERSONA que el a-roll que ya se generó, debes poner en el pdf un frame del avatar y ponerlo en la carpeta Descargas así la puedo utilizar.»)

⛔⛔ **(11-11, Leandro — acota el frame del 03-11) B-roll ■ MISMA PERSONA en OTRO ESPACIO que el a-roll → en Flow se adjunta la imagen de REFERENCIA DEL AVATAR** (la foto de `Downloads/AVATARS` con que se hizo la madre, o su `H<NN>-AVATAR-…` ya cargado en el proyecto «Mentra Labs»), **NUNCA una imagen generada** (madre, derivada, frame/cuadro 0 del a-roll ni otro b-roll): Flow copia el LUGAR de la imagen adjunta (el living del a-roll) aunque el prompt pida otro. El prompt describe el espacio NUEVO y no nombra el del a-roll; mantiene la línea de edad de la madre («MISMA mujer de la foto adjunta PERO de NN años, sin canas…») para que siga siendo la misma persona. La madre o el frame del a-roll se adjuntan SÓLO si el b-roll pasa en el MISMO lugar que el a-roll. (Leandro 11-11: «cuando generes en Google Flow, si vas a hacer b-rolls que no corresponden en el mismo espacio que el a-roll, debes agarrar la imagen referencia DEL AVATAR, y no de una imagen que generaste. si tomas la imagen que generaste, va a hacer la imagen en ese mismo espacio si el espacio es un living y en el prompt también.»)

## Frame del avatar sacado de un a-roll = el CUADRO 0 (03-11)

Leandro 03-11: «el frame inicial de un clip a-roll suele ser el ideal. anotalo cuando tengas que extraer el frame de un avatar de un a-roll». Cuando hace falta el avatar de un a-roll ya generado (adjuntarlo en Flow, derivadas, doc de LO QUE FALTA, referencia) y no está el original de Nanobanana → el CUADRO 0 del clip (`<T>/_flow/subir/<pieza>-IMG-<imagen>-cuadro0.png`). No se busca «uno mejor» a mitad del clip: medido el 03-11, elegir el cuadro más quieto con boca cerrada (mediapipe `boca_cuadros.py` + movimiento) dio en H29 c1 un cuadro a mitad de palabra con la mano gesticulando, peor que el cuadro 0. «Suele»: si el cuadro 0 de ESE clip viene mal (boca a mitad de palabra), se prueba el cuadro 0 de OTRO clip de la misma imagen antes que un cuadro del medio. `avatar_a_adjuntar.py` ya toma el cuadro 0. (Leandro 03-11: «el frame inicial de un clip a-roll suele ser el ideal. anotalo cuando tengas que extraer el frame de un avatar de un a-roll»)

## ⛔⛔ B-roll realista: el prompt Nanobanana SIEMPRE arranca con «ugc, iphone shot.» o similar (03-11)

Leandro 03-11: «en los prompts nanobanana, el b-roll si es realista (si ugc, no render, 3d u otro) no debe perder la nomenclatura de 'ugc, iphone shot' o similar. veo que lo olvidaste y pones directamente "Close-up.." o "Primer plano.."». Todo b-roll REALISTA (ACTING, SELFIE, PRODUCT, POV, comida/objetos reales) arranca con «ugc, iphone shot.» o su variante («ugc, POV: close-up manos de…», «ugc, iphone selfie shot.»): «ugc, iphone shot. Close-up del frasco de gotero Mentra…», nunca «Close-up del frasco…» / «Primer plano de dos huevos…» a secas. Sin prefijo SÓLO: 3D DIGITAL / 3D GOLDEN («Render 3d: …»), render publicitario, ilustración / 2D / pizarra / animado, y la derivada «Sobre «X»: …» (sale de otra imagen). Confirma el formato de la era R (19-10: PRODUCT = «ugc, iphone shot. Close-up…», ACTING = «ugc, iphone shot. <persona>…») y PISA la parte «SIN «ugc, iphone shot»» de la regla H39 del 19-10 (de ahí salía el olvido). ⛔ Lo hace la HERRAMIENTA: `scripts/pdf/prefijo_ugc.py <config> [--seco]` (lo corre solo `pdf_produccion_desde_bloques.py`; doc de LO QUE FALTA → a mano con `avatar_a_adjuntar.py`). Origen: H29 v9-FALTA, 9 PRODUCT de c2 → v10. (Leandro 03-11: «en los prompts nanobanana, el b-roll si es realista(si ugc, no render, 3d u otro) no debe perder la nomenclatura de 'ugc, iphone shot' o similar. veo que lo olvidaste y pones directamente "Close-up.." o "Primer plano.."»)

## ⛔⛔ Réplica: cada b-roll de la referencia se traduce por su FUNCIÓN en el guión, nunca objeto → objeto (03-11)

Leandro 03-11, viendo H29 c3 B-ROLL 12 (en b24 una ensalada sobre «independientemente de lo que cenes» se había traducido a «manos sirviendo té» porque nuestro guión dice «de lo que tomes»): «no debe ser traducción literal al plano. ya que es un producto y problema totalmente diferente. debes ver cada clip b-roll y ver en que se relaciona con el guión (problema/angulo) y ver como lo puedes articular con nuestro guión … el b-roll se coloca ahi por una razón en relacion del guión (a veces simplemente no se retrata exacto lo que dice el tramo/oración, ese es como un relleno pero con intención …) … siempre respetando los elementos en encuadre como persona o no en encuadre, cara si o no, ¿solo manos?, sobre que superficie». MÉTODO, por cada b-roll de la referencia: (1) su FUNCIÓN en SU guión — no qué muestra sino para qué está: momento del dolor · frustración · cotidiano · esfuerzo que no alcanza · causa/mecanismo · resignación · alivio/resultado · en la oferta: persona feliz, frasco en mano, frasco en uso, unboxing…; (2) dónde cumple esa misma función NUESTRO guión (nuestro problema y ángulo) en ese tramo; (3) una escena REAL de nuestro problema/producto que la cumpla, aunque no retrate la oración palabra por palabra (relleno con intención); (4) con el ENCUADRE de la ref: persona sí/no, cara sí/no, sólo manos, superficie, tipo de toma, movimiento. Nunca objeto → objeto (ensalada → té por «cenes» → «tomes»; ejercicio → «mujer con taza»). En la fila del doc va «Función en la ref: X → acá: Y» (reemplaza «En la ref X; acá = «frase»»), así se ve y se audita. AJUSTA la regla del 18-10 «CLIPS METÁFORA NUNCA» (Leandro confirmó 03-11 «SI, es así»): la prohibición de metáforas/analogías sigue ENTERA (el relleno muestra siempre cosas reales: la persona, su dolor, su cotidiano, el frasco; nunca un símbolo); lo que cambia es que el clip ya no tiene que retratar la oración exacta, tiene que cumplir una función del guión. Prueba nueva: «¿se entiende sin traducir un símbolo, y qué función cumple?». Origen: H29 v10-FALTA → v11 (b-roll pendientes de c3/c5/c6/c7 rehechos). (Leandro 03-11: «no debe ser traducción literal al plano. ya que es un producto y problema totalmente diferente. debes ver cada clip b-roll y ver en que se relaciona con el guión(problema/angulo) y ver como lo puedes articular con nuestro guión. se entiende? el b-roll se coloca ahi por una razón en relacion del guión(a veces simplemente no se retrata exacto lo que dice el tramo/oración, ese es como un relleno pero con intención. ese clip relleno, es decir que no retrata exacto el tramo/oracion del guión, tiene una intención comunicativa. ya sea demostrar el momento del dolor, frustración del momento o cotidiano. si se menciona una oferta del producto y se muestra una persona feliz o el frasco en mano, o el frasco en uso, o unboxingm, etc etc. siempre respetando los elementos en encuadre como persona o no en encuadre, cara si o no, ¿solo manos?, sobre que superficie, etc etc como ya sabes hacer)»)

## ⛔⛔ «Misma persona» en un b-roll = se le ve POR LO MENOS LA CABEZA (06-11)

Un b-roll es «la misma persona» (■ MISMA PERSONA en el doc, avatar adjunto en Flow, avatar ESTRELLA con su nombre en la Fábrica de Clips) SÓLO si en el cuadro se ve por lo menos su cabeza (de frente, perfil, espaldas o cerrado sobre la cara). Manos, mano con el frasco, POV, oído/oreja, pies, «sólo las manos en cuadro», «no se ve la cara» → SIN marca, SIN avatar adjunto y SIN nombre de estrella: no hay cara que sostener y el avatar adjunto sólo ensucia (Leandro lo vio en clips de close-up de manos con el producto). La continuidad de ropa/manga, si hace falta, se escribe en el prompt. Una derivada de un plano con persona que pasa a sólo manos tampoco la lleva; si el plano sí muestra la cabeza, el prompt lo dice explícito («cabeza y hombros en cuadro»). Herramienta: `scripts/pdf/marcar_mismo_avatar.py` (`SIN_CABEZA_RE`, sólo filas B-ROLL; los BLOQUES A-ROLL POV siguen como el 13-10). Medido 06-11 contra todos los configs: la regla vieja había marcado 18 b-roll de sólo manos (H29 ×4, R67 ×1, R75 ×13); ninguno con cabeza perdió la marca. (Leandro 06-11: «quiero que al entender que una persona es la misma en un clip b-roll, debe por lo menos verse la cabeza. he visto veces que promptear 'misma persona' para un clip que es solo close-up manos producto, para darte un ejemplo.»)

## ⛔⛔ Claude NO juzga canas en un frame (06-11)

Claude no percibe bien si una persona tiene canas o no en un cuadro generado: lo confunde con luz, reflejos o compresión. Al revisar clips/imágenes (consistencia de una estrella o avatar, «misma persona», control de un b-roll) NUNCA se reporta «salió más canoso», «el pelo más gris» o parecido como defecto, ni se descarta un clip o un cuadro por eso. Para decir si es la misma persona se usan rasgos estables (cara, anteojos, bigote, contextura, ropa) y si eso coincide, el clip está bien. Si Leandro pregunta por las canas, la respuesta es que eso lo ve él. No cambia la regla del 03-11 (los PROMPTS no nombran canas): ésa es sobre lo que se escribe, ésta sobre lo que Claude cree ver. Origen: el 06-11 Claude marcó el par 4 de la Fábrica H70–H73 (Alberto) como «más canoso, puede no pasar como el mismo»; Leandro: no había problema con el clip ni con el modelo. (Leandro 06-11: «lo de las canas lo mal interpretas tu, no eres capaz de percibir bien si alguien tiene canas o no. asi que olvidate porque no hay problema con el clip ni modelo»)

## ⛔⛔ Claude NO estima edades a ojo: las infla (06-11)

Claude percibe mal la edad de una persona en un cuadro y la SUBE. En los docs H70–H73 escribió 63–70 años a personas que, según el análisis de la referencia (`REPLICAS-LEAN/_referencias/_analisis/<REF>_PLANOS.json`, persona.edad), tienen 35–50: Alberto y Beatriz (S07) iban como 70, Elsa 63, Susana 66, Jorge 63. Leandro 06-11: las personas de las referencias por lo general tienen entre 40 y 60 años; dos están apenas por debajo de 40 (Ricardo, a-roll de H72 c7, y Gustavo, a-roll de H71 c3). Cómo aplicarlo: la edad de un prompt de réplica (avatar, b-roll, estrella de la Fábrica) sale del rango del análisis de ese plano o de lo que diga Leandro, NUNCA del ojo de Claude; una edad fuera de 40–60 se confirma con Leandro antes de escribirla. Complementa la regla 30-09 (el avatar tiene el sexo y la edad de la referencia: esta dice de dónde sale la edad) y la del 06-11 sobre canas (Claude tampoco las percibe). Lo ya generado no se toca. (Leandro 06-11: «además de mal percibir las canas, mal percibes las edades. por lo generales las edades de referncia son de entre 40 y 60. 2 menores levemente menores a 40 (ricarod y gustavo)»)

## ⛔⛔ Pizarra FACELESS = bloques de A-ROLL: madre = pizarra EN BLANCO + derivadas con el dibujo (06-11)

Leandro 06-11 (H70 c2, réplica de P03 que había salido como VO sobre 19 b-roll de una mano que DIBUJA): «pizarra faceless es a-roll (bloques con diálogo) con imagen madre (pizarra en blanco) y derivadas (a veces, cuando se continúa/agrega algo el dibujo de la imagen anterior)». (1) NUNCA `vo_sobre_broll`: son bloques de a-roll normales con la voz de Veo — tag `[UGC, MALE|FEMALE, NN, ARGENTINIAN.]` + Audioline, `imagenes` + `mapa` + `senala` en el spec. (2) Imagen MADRE = la pizarra EN BLANCO (sin dibujo ni letra; sólo el marco, la luz y la mano que señala); no va en ningún bloque, es la base. Cada DERIVADA trae el dibujo YA HECHO: «Sobre» la anterior cuando el dibujo continúa (cambio MÍNIMO), «Sobre» la madre cuando cambia entero (cambio TOTAL). (3) En el clip la mano SÓLO SEÑALA, nunca dibuja; si el bloque nombra dos o más cosas, señala una y después la otra (`senala`: «la tele y después la carita resignada»). (4) Todo bloque faceless lleva «no man on screen, just hand.» — lo emite `armar_bloques.py` (`_no_escribe`) junto a «Señala …». Los bloques de 10 s de H70 c2 fueron «solo para este doc»: el default sigue siendo 8 s. (Leandro 06-11: «pizarra faceless es a-roll(bloques con dialogo) con imagen madre(pizarra en blanco) y derivadas(a veces. cuando se continua/agrega algo el dibujo de la imagen anterior) · es el mismo bloque de un a-roll, pero debes poner que señala. + no man on screen, just hand.»)

## ⛔⛔ Doc de producción: cada B-ROLL muestra la ORACIÓN del guión con su TRAMO en azul (06-11)

Leandro 06-11 (doc FALTA H70–H73, B-ROLL 13 «toma el café en la cocina, calma»): la nota gris «Función en la ref…» debajo de «PRODUCTO + OFERTA» no le sirve visualmente. (1) La casilla izquierda de CADA b-roll = «B-ROLL n» · qué es · en qué BLOQUE va · la ORACIÓN del guión donde cae el clip, con el TRAMO exacto en AZUL (#1565C0, negrita) · marcas ■. La «Función en la ref» NO se muestra: queda en el spec y en el config. (2) El spec de b-roll lleva `"tramo"` = las palabras TEXTUALES del guión donde cae el clip (después de `"para"`); `armar_bloques.py` frena si no está textual en el guión de esa pieza y avisa si falta. (3) `scripts/pdf/legible.py` busca la oración en los audiolines (sin relleno rojo ni «VO:»/«A:») o en la cita del VO; si el tramo se DICE en otro bloque que el de `entra`, manda dónde se dice («va en el BLOQUE k»). Un b-roll sin tramo sale sin oración y legible lo avisa por stderr. Excepción: POV y DEL BANCO no llevan oración. (Leandro 06-11: «el texto de abajo de PRODUCTO + OFERTA, está de más para mi visual. si te sirve guardalo en otro lado pero a mi no me sirve visualmente. ahi pon la oración del guión + en azul donde se ubica el clip. eso en cada b-roll»)

## ⛔⛔ Imagen PIXAR (animado 3D) cierra con «NO BLUR, 9:16.» (06-11)

Leandro 06-11: «que cuando sea animado 3d estilo pizar, los prompts imagen digan al final textual "NO BLUR, 9:16."» (aclarado: es PIXAR, no pizarra). (1) Todo prompt de IMAGEN de estilo Pixar —madre, derivada «Sobre «X»» de una imagen Pixar (encadenada), y el `nanobanana` de un b-roll Pixar— termina TEXTUAL «… no text. NO BLUR, 9:16.» (el producto Mentra en cuadro sigue sin «no text.»: termina «… NO BLUR, 9:16.»). (2) SÓLO Pixar: el «Render 3d:» sublingual/anatómico NO lo lleva. (3) En Pixar pisa la duda del 19-10 sobre «Vertical 9:16»; en el resto la prohibición sigue. (4) Lo pone SOLO `armar_bloques.py` (`_cerrar_pixar_spec`/`_cierre_pixar`): no se escribe a mano en el spec. `qa_prompts_imagen.py` no lo cuenta en el tope de 40 palabras (`DICTADO`). (Leandro 06-11: «que cuando sea animado 3d estilo pizar, los prompts imagen digan al final textual "NO BLUR, 9:16." · (aclaraciones) pixar · 1-si · 2- solo pixar · 3- si · 4-si»)

## ⛔⛔ Réplica: HABLA A CÁMARA medido + MISMO ESPACIO entre planos → mismo lugar en los prompts (07-11)

Leandro eligió «texto + marca»: nada se adjunta en Flow. Lo mide el análisis de referencias, 0 tokens: `scripts/analisis/habla_camara.py` (boca hablando + cara de frente |yaw| < 0,12 o Gemma «mira» + voz; 92 % contra los PLANO FUERA de H70–H73; antes `quien == aroll` decía «habla a cámara» por suposición y perdía 189 de 298 planos hablando) y `scripts/analisis/espacios.py` (el FONDO sin persona ni carteles: SigLIP + DINOv2 + ORB; v3 07-11: filmadas F1 0,94, precisión 0,98; ANIMADAS/3D F1 0,57 → el agente confirma el espacio mirando la hoja). Llega a `<ref>.json`/`.md`, a `_PLANOS.json` (`habla_camara` {modo, seguro} y `espacio` por plano; `espacios[]` y `espacios_dudosos` arriba) y a la hoja `_planos/<ref>_ESPACIOS-NN.jpg`. (1) `PLANO FUERA: … — es nuestro a-roll` = los HC (habla a cámara), + los HP (habla sin mirar) si la ref es entrevista/diálogo; un MC (mira a cámara con la boca quieta = selfie muda) NUNCA es a-roll; DUDOSO → se mira ese cuadro. Las líneas PLANO FUERA «sin equivalente» van aparte, sin «nuestro a-roll». (2) Mismo espacio → las MISMAS palabras de lugar y los mismos 1-3 elementos del fondo (los que SE VEN en ese plano) en TODOS sus prompts (b-roll y avatar), + lo que CAMBIA en cada plano (párrafo de abajo, `cambia`); la entrada de b-roll declara `"lugar"`; si el detector se equivocó, «OTRO ESPACIO» en la nota. (3) Avatar que habla en 2+ espacios → una imagen por espacio. Gate `scripts/verificar/planos_vs_prompts.py` (corre en qa_reno): ROJO si un espacio tiene dos `lugar` distintos; avisos si el prompt no nombra su lugar, si la entrada no declara `lugar`, o si el PLANO FUERA a-roll tiene un plano medido mudo seguro (aviso y no rojo: el detector se pierde a quien habla de costado). PDF: `scripts/pdf/marcar_mismo_espacio.py` (lo llama `pdf_produccion_desde_bloques.py`) → «■ MISMO ESPACIO que …» en cian. Brief: `guiones/REPLICAS-LEAN/_BRIEF-AGENTES-PLANOS.md`. (Leandro 07-11: «que el sistema identifique cuando personaje/persona hable a cámara. mirando de frente a cámara, hablando. identificación de misma escenografía/espacio entre escenas/planos/cortes; para perfeccionamiento de prompts»)

(07-11, Leandro) **Mismo espacio NO es misma imagen: lo que CAMBIA entre planos también se promptea.** Cada prompt de un espacio repite el lugar con las mismas palabras y además dice lo que ESE plano tiene distinto: quién está (personas, cuántas), DÓNDE está dentro del lugar (sentada en el sofá / recostada / de pie junto a la ventana), hacia dónde mira o si está de perfil/de espaldas, la postura, los objetos en mano o sobre el cuerpo y los objetos del fondo que aparecen, faltan o cambian. Los elementos fijos del fondo se nombran sólo si SE VEN en ese plano (un primer plano no arrastra el monitor del plano general); todo dentro del tope de 40 palabras. La entrada de b-roll suma `"cambia"` (lo distinto del 1.er plano del espacio, con las MISMAS palabras que su `nanobanana`; «nada» si de verdad no cambia); el 1.er plano del espacio no lo lleva. Ejemplo S05 E5 (living): P88 «sentada derecha, de frente, sosteniendo con las dos manos una almohadilla térmica naranja en el cuello» · P90 «recostada hacia atrás en el sofá, cabeza inclinada, ojos cerrados, masajeador cervical gris en el cuello». Para comparar: `scripts/verificar/hoja_espacios_todos.py <Downloads/X> <ref> --por-espacio` (una imagen por espacio, sus planos uno al lado del otro). Gate `planos_vs_prompts.py` (en qa_reno): aviso si falta `cambia`, si el prompt no dice lo declarado en `cambia`, o si dos prompts de planos distintos del mismo espacio son casi iguales sin el lugar (≥ 0,90). (Leandro 07-11: «si existen diferencias entre planos de un mismo espacio, debes promptear también esas diferencias, como por ejemplo personas, objetos, objetos en el fondo/espacio, etc. · si la persona u objeto está en otro lugar, mirando/perfilado en otra dirección, etc. (ej. S05 P88 y P90, E5)»)

## ⛔⛔ Réplica: clip REUSADO / ESPEJADO / MOSAICO en la referencia → se copia igual (07-11)

(07-11 noche, Leandro: «como la referencia») Cuando la REFERENCIA repite un clip — el MISMO video otra vez, ESPEJADO, o un MOSAICO 2×2 de otros planos (S05 P125 = 4 clips, uno por esquina) — la réplica hace LO MISMO: reusa NUESTRO clip de ese plano en los planos donde la ref lo repite, espejado (hflip) donde la ref lo espeja, y arma el mosaico en edición con los clips de sus cuartos. Es EXCEPCIÓN DECLARADA a «ningún clip repetido en el video» y vale SÓLO en esos planos (se DECLARA con `reuso_ref` en el plano que reusa: job.json `broll_fx[ix]` · plano de `split.json` · beat del `storyboard.json`; NO va en `diferencias_declaradas.json`); fuera de ellos la regla sigue. DOC: el plano repetido NO lleva otro prompt (no se genera dos veces: los videos son el recurso limitado); `planos_vs_prompts.py` lo da por cubierto si su clip fuente tiene entrada («reusa como la ref»). Lo mide `espacios.py` v4 → `_PLANOS.json` (`mismo_clip {de, espejo}`, `mosaico_de`; arriba `repetidos`, `mosaicos` con `cuadrantes` [arriba-izq, arriba-der, abajo-izq, abajo-der]); la FICHA lo lista sola (`ficha_pieza.py` → «Reuso de la ref», con el id de la entrada). Espejo y mosaico los HACE el motor (07-11: build.py, split_aroll, build_av): `espejo: true` = hflip; `mosaico` = 4 ix/clips [arriba-izq, arriba-der, abajo-izq, abajo-der] + `espejo` [4 true/false]; cuadros exactos o corta. Contrato en `~/.claude/skills/edicion-aroll/broll_fx.py`, prueba `scripts/verificar/test_broll_fx.py`. Sin `reuso_ref` el clip repetido se sigue avisando. Los `broll_fx` los escribe a mano quien arma el plan, leyendo la ficha. Los planos de a-roll que habla NO cuentan (la misma toma cortada en pedazos). (Leandro 07-11: «como la referencia (sobre: la ref reusa el mismo clip, lo espeja o arma un mosaico 2×2 — «p125 es un clip pero 4 a la vez, uno en cada esquina»)»)

## Doc de producción: ORDEN DEL FLUJO DE TRABAJO + ícono de la madre (07-11)

(07-11, Leandro) ⛔⛔ El doc de producción (PDF + .html) va en el ORDEN EN QUE SE GENERA, no «todas las imágenes arriba y los bloques abajo»: arriba el GUIÓN en el orden del video (qué bloque va dónde y de qué imagen arranca); después PASO 1 = la imagen madre → SUS videos; PASO 2 = la derivada (o el cuadro que se saca en Flow) → SUS videos; y así. ⛔ Toda mención de una DERIVADA lleva un ÍCONO de cuadro 9:16 con el NÚMERO de su imagen madre adentro y, debajo, el título de lo que muestra esa madre. Estado 07-11: el orden ya lo arma `scripts/pdf/omni_desde_bloques.py` (`flujo_de_trabajo`); FALTAN el orden en `pdf_produccion_desde_bloques.py` / doc de a-roll pendiente y el ícono (PDF + .html). (Leandro 07-11: «el documento pdf y html, debe ser organizado segun el workflow. yo no genero todas las imagenes y de ahí los videos. primero hago el prompt-imagen, y el video. luego si necesita una derivada, hago su derivada y genero el/los video/s que corresponda a esa derivada, y así… · cuando menciones/refieras de derivadas haz un icono de frame 9:16 y dentro el numero de imagen madre (y debajo un titulo de lo que aparece en esa imagen madre)»)

## ⛔⛔ Producto Mentra en una PIZARRA: DIBUJADO con su etiqueta, o REAL en la mano con la imagen del gotero de referencia (07-11)

(07-11, Leandro, H70 c2 en Omni) ⛔⛔ PISA el «gotero DIBUJADO chiquito y SIN NINGUNA LETRA en la etiqueta» del 14/15-08 (pizarra faceless, más arriba). El producto Mentra en una pizarra va de una de dos maneras, o AMBAS en bloques distintos: (A) DIBUJADO con su etiqueta: el marcador dibuja el gotero con una etiqueta rectangular y escribe «MENTRA» y, más chico abajo, «LABS» (con 3-4 s de dibujo no entra el resto de la etiqueta en letra chica sin deformarse); se le puede sumar una HOJA DE GINKGO en verde al lado, «para que aporte». (B) REAL en la mano: el prompt DECLARA que se toma como referencia la imagen del gotero MENTRA LABS («Two attached images: … the MENTRA LABS dropper bottle image is the reference for the real bottle …: take its shape, colors and label exactly from that image») + la línea de etiqueta de `scripts/comun/etiqueta_mentra.py` (LINEA_VEO) + «the bottle's own label» como texto permitido; la mano deja el marcador en la bandeja y lo levanta del borde de abajo, etiqueta a cámara, quieta. El doc de Omni avisa solo «+ ADJUNTÁ LA IMAGEN DEL GOTERO MENTRA LABS» (`GOTERO_REF` en `scripts/pdf/omni_desde_bloques.py`; foto oficial `Downloads/AVATARS/productoMentra.png`). ⛔ Y el producto tiene que verse ANTES del relleno: lo que se dibuja después de la voz útil se corta en edición (H70 c2 bloque 6: voz útil ~5,5 s → el frasco en mano a los 5 s). Modelo: H70 c2 bloque 5 (A) y bloque 6 (B), `guiones/H70-10S/_omni/c2-bloques.json`. (Leandro 07-11: «cuando se trata del producto mentra, si lo vas a dibujar hazlo con la etiqueta y todo (puedes sumarlo una hoja de ginkgo si quieres, para que aporte). o sino lo puedes hacer que el producto lo tenga en la mano (para eso tiene que declarar que se debe tomar como referencia la imagen de gotero MENTRA LABS) … o ambas y el producto aparece en otro bloque/clip»)

## Doc de producción (.html): la foto del frasco Mentra A LA IZQUIERDA del prompt que la necesita (07-11)

(07-11, Leandro) Todo prompt que necesita el frasco Mentra de referencia lleva, A LA IZQUIERDA, una caja «Referencia · frasco Mentra» con la miniatura, la ruta `C:\Users\user\Downloads\AVATARS\productoMentra.png` y su botón «Copiar ruta». Sale SOLO, sin tokens: `scripts/pdf/html_produccion.py` (`necesita_frasco`: Nanobanana que nombra Mentra fuera de comillas, sin negarlo; Omni que declara «MENTRA LABS dropper image»; el gotero DIBUJADO no la pide; Veo no, porque la imagen ya lo trae) + la plantilla (`refBox`). En secciones «PROMPT DE IMAGEN» va como columna izquierda; en las tablas, en la casilla izquierda de la fila. Los botones de ruta no cuentan en «copiados». Ruta única: `scripts/comun/etiqueta_mentra.py` FOTO. (Leandro 07-11: «si un prompt necesita el frasco Mentra de referencia, debes poner "C:\Users\user\Downloads\AVATARS\productoMentra.png" ahi a la izquierda»)

## Doc de producción: diseño aprobado + ORDEN DEL FLUJO, sale solo del motor (07-11)

(07-11, Leandro aprobó el rediseño: canvas https://claude.ai/artifact/MnFLx85QprYafRYknKsdGz) Toda pieza con PROMPT DE IMAGEN + BLOQUES DE PRODUCCIÓN sale, en PDF y .html, en el ORDEN DEL FLUJO: «El video, en orden» (bloques 1..N, lo dicho sin relleno) y «Orden de trabajo» = cada imagen MADRE (numerada por primera aparición) → sus videos → cada DERIVADA de esa madre (por primer uso; padre = «Sobre «X»») → sus videos → la madre siguiente. Íconos: madre = cuadro 9:16 RELLENO con su número; derivada = cuadro de CONTORNO con el número de su madre y el nombre de la madre debajo; video = círculo violeta con cámara. Minimalista, Poppins, sin cromo de tabla; el prompt sobre superficie gris; el frasco a la izquierda si lo pide; los 4 renglones de copia quedan como franja discreta en el PDF; en el .html, botones «Copiar prompt»/«Copiar bloque»/«Copiar ruta» (la ruta no cuenta) y progreso «N de M copiados». Una pieza con `"omni": {"doc": …}` en el config sale sólo como aviso «Va en Google Omni». Sale SOLO, 0 tokens: `scripts/pdf/flujo_produccion.py` (lógica única, PDF y .html) + `scripts/pdf/pdf_flujo.py` (PDF) + `html_produccion.py`/plantilla (.html); el número de bloque se lee de la casilla (tabla partida no renumera). Piezas sin PROMPT ni BLOQUES (VO sobre b-roll) y auditorías: diseño viejo, idéntico. Tests: `scripts/verificar/test_flujo_produccion.py`, `test_html_diseno.py`, `test_html_produccion.py`. NO armar el doc a mano ni con parches: se cambia el motor. (Leandro 07-11: «mira esto, me parece un choclo. quiero que uses a fondo claude design, habilidad profesional senio de ux ui y diseño grafico ,etc etc. luego si me gusta lo estandarizas para el sistema independiente — (sobre el rediseño) si, hazlo»)

## ⛔⛔ Réplica: lo que la REFERENCIA deja FUERA de cuadro se dice «off-screen» (12-11)

⛔⛔ (12-11, Leandro, H74 ad4 vox-pop de bocas, ref keWQ) Si el plano de la referencia CORTA una parte del cuerpo (macro de boca sin ojos, manos sin cara, etc.), el prompt lo dice explícito: «super close-up en la boca, ojos off-screen» (ídem «cara off-screen», «manos off-screen»). «Macro de su boca centrada» NO alcanza, y una palabra que nombre lo cortado la trae de vuelta: «mirada baja» → salieron los ojos en 13 de 14 tomas. Va en la MADRE y repetido en el BLOQUE de video (Veo abre el plano), y el bloque no lleva «gesticula activamente con manos» si las manos no están en la ref (salieron manos en 10 de 14). Test: leer el prompt y preguntar «¿nombra algo que la ref no muestra?». (Leandro 12-11: «los prompts los hiciste un poco mal, ya que en los planos del video de referencia, no se ven ojos. y la mayoria de estos si se les ve los ojos. en ese caso puedes ponerle 'super close-up en la boca, ojos off-screen' para darte un ejemplo»)

## ⛔⛔ Cuadro de la referencia que se SUBE a Flow = SIN subtítulos (15-11)

⛔⛔ (15-11, Leandro, H77 VELIA) Todo cuadro de una referencia que se sube a Flow como adjunto (madre «Recreá la foto adjunta tal cual», réplica Omni, Cola Flow o Claude in Chrome) se sube SIN el subtítulo quemado: `python -P scripts/flow/sin_subs_cuadro.py <cuadros…> --hoja <scratchpad>.jpg` → «… LIMPIO.jpg» al lado (RapidOCR busca el renglón con estilo de sub, centrado, en el 35–92 % de alto; borra placa blanca o trazos con contorno; inpaint TELEA; vuelve a leer y avisa «!! QUEDA TEXTO»). La etiqueta del producto y los rótulos del fondo quedan. La cola adjunta los LIMPIO, nunca los CUADRO. Medido H77: 9/9 limpios a la primera; las madres hechas con el cuadro sucio salieron sin sub (el prompt ya decía «sin subtítulos»), pero no se confía en eso. (Leandro 15-11: «recuerda que debes sacarle los subtitulos a las imagenes que cargas»)

## ⛔⛔ Animado de UN espacio/encuadre = UNA sola imagen madre; el zoom se hace en EDICIÓN (15-11)

(15-11, Leandro, H77 ad6 «tribunal» VELIA vs INYECCIÓN vs JUEZA) Si la referencia animada transcurre en UN espacio/encuadre, se genera UNA sola imagen madre y TODOS los clips salen de ella (Cola Flow: `iniciar` = el nombre exacto de esa madre, `depende_de: []`). Los acercamientos/encuadres más cerrados de la ref NO son madres nuevas: se hacen en edición (`edit/zooms.json` / `zoom_tramos`). Madres B/C/D por cada zoom = error (cambia el lugar, la luz y los personajes entre clips). (Leandro 15-11: «el animado debías generar una unica imagen madre. Es un unico espacio/encuadre, no debias generar mas de una imagen; y si existia un zoom, se hace en edición. a partir de una imagen haces los clips, corrige.»)

## ⛔⛔ Acción con objetos en mano: QUÉ objeto en CADA mano, del primer al último cuadro (16-11)

Todo prompt de VIDEO (a-roll o b-roll) cuya acción usa objetos en mano lleva una línea «MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) <objeto, cómo lo agarra>; su mano izquierda (a la derecha del cuadro) <objeto>», copiada de la IMAGEN madre (cuadro 0), más «Son los N únicos objetos. Cada uno queda en SU mano todo el clip: ninguno se suelta, cambia de mano, se apoya ni flota». Si el objeto cambia de mano o se apoya, se dice EN QUÉ momento y DÓNDE queda. Nunca una acción que pida más objetos que manos libres (H77 ad2 T5: vaso + paquete en las dos manos y además «revolver con un mezclador» → el vaso flotaba; T4: el paquete se soltaba al terminar de verter y flotaba). Lado: el de la persona + el del cuadro entre paréntesis. Vale para Cola Flow y Claude in Chrome. (Leandro 16-11: «siempre cuando hay acciones con objeto en mano designa que objeto hay en cada mano, si se mantiene desde el primer al ultimo frame en la misma mano, etc etc») **Herramienta (16-11, HERRAMIENTA C):** la línea NO se escribe a mano: se declara en el spec `"manos": {"<imagen>": {"der": "…", "izq": null}}` (b-roll: en la entrada) y `scripts/comun/manos.py` la pone sola (armar_bloques: «En cada mano: …» en la madre, la línea MANOS en cada bloque a-roll de esa madre y «HANDS, from the first to the last frame…» en el Veo); desde H78 armar_bloques frena un objeto en mano sin `manos`. Cola armada a mano → `cola.py <T> --revisar <cola>` antes de cargarla.

## ⛔⛔ Varios personajes que HABLAN: el que habla DOMINA la imagen de su clip; si no, CLOSE-UP de él solo (16-11)

Cuando en una pieza hablan 2+ personajes (animado Pixar, juzgado, objetos que hablan), cada clip sale de una imagen donde el que HABLA domina el cuadro (encuadre «primer plano / close-up / plano medio de X», X «en primer plano», o el único nombrado; lo off-screen no cuenta). Si sale de una madre donde domina OTRO, Veo le pone la voz al que domina: H77 ad6 J1 salió de la madre A (plano general, el paquete VELIA en primer plano y la jueza chiquita al fondo) y «¿En serio?» lo dijo el paquete. Se pide una imagen NUEVA derivada de la madre (la madre adjunta): «PRIMER PLANO (close-up) de la jueza sola en el cuadro … Los demás personajes y el público, off-screen», y el clip se genera con ESA imagen (ingrediente / iniciar), sin nombrar a los otros personajes ni «los demás escuchan»; el audioline no cambia. Lo arma solo `scripts/comun/quien_habla.py` (`close_up` / `arreglar`): `cola.py <T> --revisar <cola> --arreglar <otra.json>` sobre cualquier cola (también la de un script de tanda) y `cola_desde_doc` lo alarma desde H78. Vale para Cola Flow y Claude in Chrome. (Leandro 16-11: «debes hacer una imagen close-up de la jueza, sin otro personaje/persona en el encuadre. y generas el clip con esa imagen close-up de la jueza»)

## BANCO DE TOMAS UGC: tomas que Flow YA hizo, para armar UGC desde cero (16-11)

`Downloads/BANCO-TOMAS/BANCO-TOMAS.md` (+ `tomas.json`): cada toma de una réplica con el prompt EXACTO que se mandó (madre y a-roll),
su estado (🟢 probada · 🟡 con_cuidado = defecto + cómo se evitó · 🔴 no_salio = por qué), las CLAVES que la hicieron salir y una
PLANTILLA con marcadores ({PRODUCTO} {ETIQUETA} {BEBIDA} {AVATAR} {LUGAR} {AUDIOLINE}). Un UGC sin ref arma sus planos con tomas 🟢
del banco antes de inventar una toma nueva: `python -P -X utf8 scripts/banco/banco_tomas.py --forma <polvo|gotero|frasco>`. Al cerrar
una réplica: `banco_tomas.py <T> --agregar` (+ `_notas/<T>.json` con lo que el disco no dice).

⛔ **«Probada con polvo» ≠ «probada con gotero».** Con otra FORMA de producto sólo vale el estado de una toma 🌐 universal (mostrar,
hablar, entrar con productos). Una 🔁 adaptable cambia la acción (verter polvo → gotero: gotas BAJO LA LENGUA con el molde; frasco:
cápsula en la palma; revolver/sorbo sólo si se diluye) y esa variante es PROPUESTA ⚪ no_probada hasta que salga en Flow. Una 📌
solo_su_forma («el agua se pone roja») no se ofrece con otra forma. Mentra = gotero sublingual: madre con avatar + productoMentra.png,
gotero VISIBLE con la etiqueta legible, etiqueta dictada por `etiqueta_mentra.py`, nunca en agua.
**Vaso de bebida:** un gotero sublingual o un frasco de pastillas NO tienen bebida. Vaso de accesorio (delante, en la mesada) →
🔁 adaptable, se propone ⚪ SIN el vaso (madre y a-roll); vaso EN la acción (producto y vaso, hablar con el vaso, revolver, sorbo,
acercar) → 📌🥤 sólo para marcas que se toman diluidas (`se_diluye`: VELIA sí, Mentra no).

## ⛔⛔ Objeto que tiene que estar desde el cuadro 0 → va EN LA MADRE; revisar cuadros 0-12 de cada a-roll (19-11, H77 ad5)

⛔⛔ (19-11, cliente VELIA vía Leandro). Veo NO respeta «está desde el primer cuadro» si el objeto no está en la imagen madre: lo agrega tarde. H77 ad5 DOLOR: el vaso con sorbete aparecía de golpe en el cuadro 10; regenerado ×2 con la misma madre + «el vaso está desde el primer cuadro, quieto», apareció en el cuadro 9 y en el ~48, y la mano lo movía. Regla: todo objeto que el plano necesita desde el arranque (vaso, producto, taza, celular) va DIBUJADO en la madre; el prompt sólo lo nombra. Al elegir la toma, mirar los cuadros 0-12 de cada a-roll: un objeto que aparece o desaparece = descartar. Si ya está generado y no se puede recortar (la frase arranca en 0,0): pegar el objeto del 1.er cuadro donde está sobre los anteriores (máscara = diferencia entre ese cuadro y el anterior; `Downloads/H77/_MEDICION/parche_vaso.py`) y verificar que no queden dedos ni restos. (Leandro (cliente VELIA) 19-11: «cliente VELIA marcó el vaso que aparece de golpe; Leandro: «hazlo» (regenerar también el DOLOR)»)

## ⛔⛔ Volcar de un paquete/sobre = el polvo sale por la BOCA, paquete dado vuelta (19-11, H77 ad5)

⛔⛔ (19-11, cliente VELIA vía Leandro: «tendría que salir desde más arriba del sobre» — «así es»). Plano donde la persona VUELCA polvo de un paquete o sobre: la IMAGEN MADRE ya muestra el paquete DADO VUELTA, con la boca abierta abajo apuntando al vaso, y el prompt de video dice que el polvo cae SÓLO por esa boca y que el resto del paquete está cerrado, sin agujeros. Si la madre lo muestra de pie con la boca arriba, Veo inventa la salida por una esquina de abajo (H77 ad5 V2, Omni 7 s). Las letras del paquete al revés son esperables, no un error. Al elegir la toma: mirar 0-6 s que el chorro nazca de la boca. (Leandro (cliente VELIA) 19-11: «cliente VELIA: «tendría que salir desde más arriba del sobre» — Leandro: «así es»»)

## Flow rechaza por «menores de edad» (23-11)

23-11 (FORMATOS-13 p09, Pixar papá+nena de 5 en el baño): Flow rechaza el VIDEO por «contenido dañino relacionado con menores» aunque sea animación 3D y la imagen haya pasado. Gatillos medidos: adulto sentado en la bañadera / arrodillado cerca de la nena, «voz baja/susurro», nena sacando la lengua, pijama+baño. Pasaron: nena cepillándose sola frente al espejo, familia en la puerta del baño, pasillo. Con un menor: escena en la PUERTA del baño o con luz del pasillo, adulto a un paso, tono teatral (nunca susurro), sin bañadera, sin lengua. (COORDINADOR 23-11)

## Sin música de fondo en los prompts (23-11)

⛔ 23-11 (Leandro, PERMANENTE): TODO prompt de video (a-roll, b-roll, Omni, Veo, Flow, cola de Cola Flow) declara explícitamente «sin música de fondo» (p. ej. «No background music. Sin música de fondo: sólo voces y sonido ambiente»). La música la pone la EDICIÓN (la de la ref en una réplica, el bed en una renovada); la que mete el generador obliga a aislar la voz y ensucia el clip. Vale también para los clips mudos («sólo sonido ambiente, sin música»). (Leandro 23-11: «de ahora en adelante, siempre los prompts deben declarar que no deben llevar musica de fondo»)

## Versión de OTRO PAÍS (25-11, H79-MX)

⛔⛔ (PISADO 25-11 → `reglas/PROMPTS-E-IMAGENES.md` § Versión de OTRO PAÍS (25-11, H79-MX)) 25-11 (Leandro, EMMA México): versión de otro país = el spec declara `"pais": "MX"` → `armar_bloques.py` pone `[UGC, …, MEXICAN.]`, «mujer mexicana» y el ACCENT mexicano; `rellenos.py` usa el banco en tuteo. NINGÚN prompt ni nota dice nada argentino (ni «argentina», ni rioplatense, ni voseo, ni léxico: buzo, remera, guardapolvo, living, anteojos → sudadera, playera, bata, sala, lentes). En AVATARS no hay mujeres mexicanas → la persona del a-roll NO lleva avatar: el prompt de su imagen MADRE la describe (≤ 40 palabras: piel, pelo, rasgos, ropa, pose, mirada; sin canas) y los b-roll donde vuelve a aparecer van con `"adjuntar": ["madre"]` («La MISMA mujer de la imagen adjunta»). Otra marca: `producto_foto` + `producto_marca` en el creativo → `avatar_a_adjuntar.py` adjunta esa foto (no la de Mentra). Pisa, sólo para otro país, «Persona realista = SIEMPRE con avatar de AVATARS». (Leandro 25-11: «necesito hacerlo para MEXICO las voces … los prompts no debe contener nada argentino. recuerda el acento mexicano … vas a tener que promptear vos a la mujer mexicana. prompts bien hechos. no va a haber mujer mexicana»)

⛔ 25-11 15:2x (Leandro: «aquí tengo avatars mexicanas … usalos»): si en AVATARS HAY avatares del país, la persona del a-roll vuelve a llevar `avatar`/`avatares` y su madre dice «MISMA mujer de la foto adjunta, mexicana de NN años» + ropa/lugar/pose (≤40 palabras); se describe en el prompt SÓLO quien no tiene foto (H79-MX: el esposo de c3). Sexo/edad de cada foto → `leer_frames.py <foto> --local` (foto > 2 MB: achicar antes con ffmpeg, si no MemoryError). H79-MX: c1 `m (59).png` · c2 `m (68).png` · c3 `m (67).png` · c5 `m (33).jpeg` · c8 Ana `m (24).png` / Sofi `m (66).png`. ⚠ Leandro guardó las capturas MX con números que YA existían en .jpeg (otras mujeres): en el spec, SIEMPRE con extensión. Reemplazo living→sala / dormitorio→recámara / estantería→librero: corregir el género («la sala», «la recámara», «un librero»). (Leandro 25-11: «aquí tengo avatars mexicanas … usalos»)

⛔ 25-11 (Leandro, H79-MX: «aca deberias poner la imagen del avatar asi yo se cual es el que tengo que adjuntar»): en el doc de producción (PDF y .html), cada PROMPT DE IMAGEN muestra a la izquierda, bajo «Adjuntá», la MINIATURA + el nombre con extensión de CADA archivo de su línea de Flow (avatar, frasco). Lo hace solo la herramienta: `flujo_produccion.adjuntos(sec)` (archivos `<code>` de la línea «adjuntá:» que existen en AVATARS) → `pdf_flujo._fila_imagen` y `html_produccion.pieza_flujo` (`R.refs`). Sin línea de Flow, queda la foto del frasco Mentra de siempre. (Leandro 25-11: «aca deberias poner la imagen del avatar asi yo se cual es el que tengo que adjuntar»)

## Réplica: personas de la referencia (25-11, H80)

⛔⛔ (25-11, Leandro, H80 Huellitas) Un plano de la referencia con una PERSONA nunca se reusa ni se «edita cambiando sólo el producto» (Nanobanana sobre el cuadro de la ref): se hace DE CERO con prompt propio + avatar de AVATARS (otra persona) + foto del producto. Sólo se reusan de la ref los clips SIN personas (perros, objetos, 3D). Pisa la idea del 25-11 de «mismo cuadro, sólo cambia el producto». (Leandro 25-11: «al final, todos los videos con personas DEBEN ser con otras personas. no puedo cambiarle unicamente el producto. lo hacemos de 0, con prompt, avatar y prod de referencia»)

## Huellitas: el producto por dentro (25-11, H80)

(25-11, Leandro) HUELLITAS = probiótico en POLVO BLANCO dentro del doypack verde. Todo prompt (a-roll o b-roll) que abra o muestre el producto por dentro: polvo blanco fino adentro, nunca comida, bolitas ni cápsulas. Modo de uso (imagen oficial de la marca): una MEDIDA chica (cucharita dosificadora blanca) de polvo espolvoreada DIRECTO sobre el balanceado del plato de acero; TIP 1: si come seco, se humedece apenas con agua de una jarrita para que el polvo se adhiera; TIP 2: se puede sumar a premios caseros. La comida del perro es balanceado marrón; el polvo blanco es el producto. (Leandro 25-11: «cuando muestres el producto (atento a los b-rolls), el producto tiene polvo blanco dentro (prebiótico)»)

## Acción en el prompt de video = anclada a UNA palabra (25-11, H80)

(25-11, Leandro) Toda acción física dentro de un prompt de video que habla (verter, levantar el producto, señalar, poner algo en un vaso) se ancla a la PALABRA exacta del diálogo en la que ocurre: «At the word "<palabra>" he pours the powder from the tiny spoon into the THIRD glass («6 semanas»).» Nunca «as he finishes the sentence» ni «while talking». Con ordinal + rótulo cuando hay varios objetos iguales. (Leandro 25-11: «debes indicar cuando (en que momento) coloca el polvo de la cuchara. por ejemplo: At '(palabra)' coloca el polvo de la cuchara dentro del tercer vaso»)

## Réplica: la MIRADA del a-roll se copia de la referencia (25-11, H80)

(25-11, Leandro, H80 c2) Si la persona del a-roll de la referencia NO mira a cámara (entrevista, pódcast, habla a alguien fuera de cuadro), CADA bloque Veo lo dice en «Expresiones:» — «MIRADA: NUNCA mira a cámara, del primer al último cuadro mira fuera de cámara hacia un costado, como hablándole a un entrevistador.» — y el prompt de imagen tampoco dice «mira a cámara». No alcanza con la imagen: Veo la hace mirar a cámara si el bloque no lo prohíbe. Un «habla a cámara (dudoso)» del análisis de la ref se resuelve mirando la ref antes de escribir los bloques. (Leandro 25-11: «el c2 NUNCA MIRA A CAMARA. CORREGIR BLOQUES, EL PROMPT AVATAR YA LO GENERÉ A MANO.»)

## Personaje 3D que habla (producto animado) — NO PERSON ON-SCREEN (25-11)

⛔⛔ (25-11, Leandro, H79-MX ad7) Todo prompt de VIDEO cuyo hablante es un PRODUCTO/PERSONAJE 3D animado (el frasco Emma, ingredientes con cara) lleva «NO PERSON ON-SCREEN.» al inicio y repetido en la ESCENA, el header sin «[UGC, FEMALE…]» (va «[3D ANIMATED, PIXAR STYLE, FEMALE VOICE: adult woman NN, <PAÍS>.]») y la voz explícita «voz de mujer/hombre ADULTO de NN años (never a child voice, never a male/female voice)». Causa: con Ingredientes + «[UGC, FEMALE, 35…] Soy Emma», Veo inventó mujeres reales (12, 13, 14: 3 de 6 tomas) y el reintento sin voz explícita salió con voz de niño. Los ingredientes no-Emma (té, laxante…) no fallaron. (Leandro 25-11: «LOS CLIPS DE EMMA SE GENERAN MAL. VAS A TENER QUE PONER EN EL PROMPT: NO PERSON ON-SCREEN.») (Leandro 25-11: «LOS CLIPS DE EMMA SE GENERAN MAL. VAS A TENER QUE PONER EN EL PROMPT: NO PERSON ON-SCREEN.»)

## Réplica: selfie intercalada con POV = MISMO lugar, OTRO fondo (26-11, ARKON)

⛔⛔ (26-11, Leandro, ARKON ← IMG_3715) Cuando la ref intercala selfie con POV en el mismo lugar, la selfie se hace en el MISMO espacio del POV pero con OTRO fondo, nunca con el mismo fondo detrás. Cómo se promptea: (1) «en el MISMO <lugar> de <lo del POV>, pero de espaldas a eso: <lo del POV> queda off-screen, detrás de la cámara»; (2) el fondo nuevo describe OTRA parte de ese lugar, la que muestra la ref (esquina, pasillo, otra pared); (3) se repiten los materiales que atan los dos espacios (mismas paredes, mismo piso o pasto, misma luz o clima); (4) cada bloque Veo de selfie lleva «<lo del POV> queda off-screen, detrás de la cámara, todo el clip». (Leandro 26-11: «el selfie es en el espacio que hace el pov (no debe ser el mismo fondo…)») (Leandro 26-11: «el selfie es en el espacio que hace el pov (no debe ser el mismo fondo. fijate bien eso como promptear el mismo espacio sin que sea el mismo fondo)»)

## POV / primera persona: «NO PHONE ON-SCREEN.» obligatorio + «snapshot iphone shot» (26-11, ARKON)

⛔⛔ (26-11, Leandro, ARKON) Todo prompt en primera persona (imagen Nanobanana y video Veo) lleva «NO PHONE ON-SCREEN.» OBLIGATORIO (en el video, «del primer al último cuadro»), y nunca dice «celular en la mano» ni «POV … celular»: con eso Nanobanana dibujó un iPhone en cuadro (las 3 candidatas de REJA DESPUÉS). En vez de «POV» sirve «snapshot iphone shot, en primera persona» (video: «Handheld snapshot iphone shot, first person.»). (Leandro 26-11: «se ve un iphone; esta mal. pon "no phone on-screen" obligatorio + la nomenclatura 'snapshot iphone shot' sirve en lugar de pov tambien») (Leandro 26-11: «hay una genracion que se hizo y se ve un iphone; esta mal. pon "no phone on-screen" obligatorio + la nomenclatura 'snapshot iphone shot' sirve en lugar de pov tambien»)

## Clips 3D Pixar y PS2 — espacio y posición de personajes

⛔⛔⛔ (26-11, Leandro) Al CREAR clips en estilo 3D PIXAR (marca personal: VIDAL, CHIARA…) o estilo PS2, el ESPACIO y la POSICIÓN de los personajes son OBLIGATORIOS, siempre. Antes del prompt se miran el plano ANTERIOR y el SIGUIENTE ya hechos y se copia quién está dónde (izquierda/derecha en cuadro, acera/calle, dentro/fuera, quién al volante y quién pegado a la ventanilla, dirección en que camina, hacia quién mira y a quién le habla, vehículo quieto/andando, estado de puertas) en un renglón «ESPACIO Y POSICIONES, fijos en todos los planos: …», y la captura de ese plano vecino va a Flow como imagen de REFERENCIA. Manda lo ya filmado, no una regla teórica. Al bajar el clip, se revisa cuadro a cuadro contra el plano vecino. Puertas: estado inicial explícito y UNA sola acción (Omni las abre y las vuelve a cerrar). Caso: VIDAL v08 (otra casa, auto andando mientras conversan, los Vidal fuera del coche). (Leandro 26-11: «tener en cuenta el espacio y posición de los personajes es obligatorio siempre al crear los clips en este estilo y en el de ps2»)

⛔⛔⛔ (26-11, Leandro, CHIARA V4) ENCUADRES COMO EN UNA PELÍCULA PIXAR, nunca el mismo plano repetido. Una imagen del LUGAR pasada como ingrediente a Omni hace que TODOS los clips arranquen con SU encuadre (V4: 4 clips abrían con el mismo plano general desde la puerta). Por eso: (1) una imagen de referencia del lugar POR ÁNGULO (contraplano desde el otro lado, rincón de cerca, etc.) y cada clip recibe la del ángulo de su PRIMER plano; el plano general de ubicación va UNA vez, al presentar el lugar; (2) cada SHOT declara el encuadre con lenguaje de cine (plano/contraplano sobre el hombro, primer plano, plano detalle, plano americano, cámara baja, travelling lento) y la escala/ángulo cambia de un plano al siguiente y de un clip al siguiente; diálogo de dos = plano/contraplano sobre el hombro, eje respetado (quien está a la derecha sigue a la derecha); (3) el prompt dice que la imagen del lugar es referencia del ESPACIO, no del encuadre. (Leandro 26-11: «hay un problema y es que SE USA EL MISMO ENCUADRE. ES HORRIBLE. DEBES USAR ENCUADRES COMO SE USA EN PELICULAS PIXAR»)

⛔⛔ (26-11, Leandro) **Prompt de clip = GUION TÉCNICO + STORYBOARD, plano por plano.** Cada SHOT se escribe así: `SHOT n (t) · TIPO DE PLANO (general / americano / medio / primer plano / detalle / cenital / sobre el hombro / contraplano) + altura y lugar de la cámara [fondo: «imagen de la vista del lugar»]. EN CUADRO: adelante …; en el medio …; al fondo … (con IZQUIERDA/DERECHA). ACCIÓN: … DICE <quién>: «…»`. Nunca un SHOT sólo con la acción. Y el lugar va en VISTAS: una imagen por PARED del mismo espacio (puerta→fondo, fondo→puerta, de frente a cada lateral), derivadas de la general; cada SHOT nombra la vista que es su fondo. Modelo: `Downloads/CHIARA-V4-MOZA-2026-11-26/armar_cola.py` (B1-B7) + `Downloads/CHIARA-V4-PRUEBA-ANGULOS/armar_prueba.py` (las 4 vistas: decir qué pared queda a la ESPALDA de la cámara y qué hay —y qué NO hay— en la de enfrente; si no, Nano repite la vista original o la espeja). (Leandro 26-11: «en los prompts de los clips debes promptear los planos (plano general que se ve esto esto y esto, plano detalle de ..., etc) · es como un guión más elaborado + storyboard»)

⛔⛔ (26-11, Leandro) Cada SHOT del storyboard lleva también **MOVIMIENTO** (fija · travelling · dolly-in · paneo · tilt · cámara en mano suave) y **COMPOSICIÓN** (tercios, aire de mirada hacia donde mira, diagonales, punto de fuga, simetría, quién domina el cuadro), antes de «EN CUADRO:». Modelo: dict `CAM[(clip, shot)]` + `con_camara()` en `Downloads/CHIARA-V4-MOZA-2026-11-26/armar_cola.py`. (Leandro 26-11: «pueden haber planos con movimiento. tambien tal vez ¿composición de encuadre?»)

## Réplica: selfies y PIP calcados de la referencia (26-11)

⛔⛔ **Réplica con SELFIES: la imagen madre de cada selfie = UN CUADRO de ese plano selfie de la REFERENCIA con la persona cambiada por NUESTRO avatar** (26-11, Leandro, ARKON). Nada de inventar el lugar con un prompt. Cómo: sacar un cuadro por plano selfie de la ref (gesto que coincida con la frase: «cinco» → mano abierta) → Nano Banana Pro con adjuntos [cuadro de la ref, avatar (+ producto si la ref tiene objeto en mano)] y prompt «usá la PRIMERA imagen como base EXACTA (encuadre, fondo, luz, pose, gesto); cambiá SÓLO a la persona por la de la SEGUNDA foto; remera sin logos» → cada a-roll selfie arranca de SU imagen (una por plano, no una madre para todos). Receta: `Downloads/ARKON-SELFIE/_flow/cola.json`. ⛔⛔ **PIP de una réplica = misma POSICIÓN y TAMAÑO que la persona del PIP de la ref, calcado encima** (que no se note la persona de la ref): medir la cara (haar) en la ref y en el nuestro y mover/escalar el overlay hasta que coincidan (ARKON: overlay x=-30 y=1171, cara ≈ x 265 y 1365, ancho ≈200). (Leandro 26-11: «EN LOS SELFIE, AGARRA UN FRAME DE CADA CLIP SELFIE DEL VIDEO DE REFERENCIA Y LE CAMBIAS AL AVATAR QUE HICIMOS · EL PIP DEBE ESTAR ENCIMA DEL PIP DEL VIDEO DE REFERENCIA (QUE NO SE NOTE LA PERSONA DEL VIDEO DE REFERENCIA)»)

⛔⛔ **Réplica: el POV de la REFERENCIA (manos + producto en uso, sin la cara) se USA TAL CUAL como video, mudo, bajo nuestra voz** (26-11, Leandro, ARKON: «por eso las selfies con el fondo de la ref, para la máxima coherencia espacial»). Las selfies salen de cuadros de la ref para que el lugar sea EL MISMO que el de esos POV. Cada tramo POV nuestro ↔ el tramo de la ref con la misma acción (echa, chorrea, comparación, trapo), estirado al largo de nuestra frase (0,8-1,2×); se mantienen las disolvencias de la ref. Receta: `ARKON/ad1/edit/_arkon_compo_pov.sh`. No se generan POV propios en Flow si la ref los tiene. (Leandro 26-11: «No pusiste la parte del vídeo de referencia que muestra el producto en uso en POV. POR ESO TE DECIA QUE LAS PARTES DEL SELFIE LOS HAGAS CAMBIANDO EL FONDO DEL VIDEO DE REF, PARA LA MAXIMA COHERENCIA ESPACIAL»)

## ⛔⛔ 27-11: animado (3D/plastilina) — imagen de REFERENCIA del lugar, sin copiarla

⛔⛔ (27-11, Leandro, LAUCA C2) En los clips ANIMADOS (3D, plastilina) donde importa DÓNDE va el producto (p. ej. la cinta en el pliegue mesada/pared o base del inodoro/piso), el prompt de imagen lleva como ADJUNTO una foto real de referencia del lugar/colocación (cuadro de los reales del cliente o foto del producto puesto) y el texto dice que es SÓLO referencia de ubicación: «usá la imagen adjunta sólo como referencia de DÓNDE va; NO copies la imagen: otro encuadre, otro ambiente, estilo animado». El texto solo no alcanza (el lugar sale mal) y la foto sola se calca. (Leandro 27-11: «en el animado está mal. debes poner imagenes de referencia de donde se coloca la cinta pero que no salgan igual a la imagen»)

## Producto generado = el producto REAL (28-11)

(28-11, Leandro, LAUCA cinta) El producto generado (imagen/clip, real, 3D o plastilina) tiene que ser IGUAL al real en tamaño y forma: la cinta selladora es ANGOSTA (rollo chico, entra en la palma) y LISA, nunca ancha ni acanalada. Además de la foto de producto se adjunta un cuadro del producto REAL sacado de los videos del cliente (`LAUCAROLLOREAL.jpg`). Motivo: el cliente tiene quejas, devoluciones y comentarios negativos cuando el rollo sale más ancho. Si el estilo (plastilina) lo deforma, se mete un plano del rollo REAL justo antes. · NUNCA un personaje con derechos de autor ni algo que lo parezca (esponja amarilla con cara = Bob Esponja): riesgo de rechazo del anuncio o baneo de la cuenta → objeto común, sin cara. (Leandro 28-11: «los rollos no corresponden al producto, se ven muy anchos y como acanalados; tiene que ser el rollo real · sacar a Bob Esponja (derechos de autor)»)

(28-11 00:1x, Leandro, LAUCA parasol) El parasol para parabrisas tipo paraguas se describe SIEMPRE de FORMA RECTANGULAR (abierto cubre todo el parabrisas, no redondo) y, visto desde ADENTRO del auto, su tela es NEGRA MATE (lo plateado mira al vidrio, afuera); nunca plateado ni gris desde adentro. Va en la imagen Y en el prompt de video. (Leandro 28-11: «p3 0:13 es gris por dentro, debe ser negro · el prompt del parasol debe decir forma rectangular»)

## Movimiento de cámara declarado en TODO prompt de video (28-11)

Todo prompt de video declara la cámara al principio, con una de dos palabras: `CAMERA: STATIC` (trípode, quieta, sin temblor) o `CAMERA: HANDHELD` (en mano, micro temblor natural), más el movimiento si lo hay (push-in, desde el piso…). Nunca un prompt sin declararla ni las dos a la vez. Réplica: la que tiene cada plano de la referencia. (Leandro 28-11: «DECLARAR SIEMPRE EL MOVIMIENTO DE LA CAMARA: ESTATICO O HANDHELD»)

CRITERIO (28-11, Leandro «revisá tu criterio, está mal»): el STATIC/HANDHELD de una réplica se decide MIRANDO la referencia toma por toma (el fondo se mueve respecto del marco o no), NUNCA copiado de una ficha de estilo ni de un «temblor» medido: un zoom digital / punch-in o el movimiento de la persona NO es cámara en mano. Ante duda → STATIC (lo normal en un talking head con trípode). La ficha xception-silencio-viral decía «cámara en mano» y era falso: todas las tomas de Ara son estáticas. (Leandro 28-11: «todas las tomas son estaticas. hubo alguna que pusiste handheld creo, hay que revisar tu criterio porque está mal»)

## Avatar de persona real: tono natural + modo Ingredientes (28-11)

1) Clips de avatar/persona real: tono NATURAL y conversado, gestos chicos a la altura del pecho; las acciones con intención de la ref se describen suaves ("small", "lightly", "calm"), nunca "big/throws/wide/startled"; cada prompt lleva la línea TONE: natural, relaxed… NOT exaggerated, no grimaces, no theatrical acting, no big arm movements, no shouting. Hablar rápido ≠ gritar: "fast but at a calm normal volume". Veo con verbos fuertes sobreactúa (muecas, manos en las orejas — ARA C7). 2) Los clips de avatar van en modo INGREDIENTES (madre del lugar + cara de la persona), no Fotogramas. 3) Revisar los primeros clips apenas bajan (tira de cuadros) antes de dejar correr la tanda. (Leandro 28-11: «Me parece que la estas prompteando demasiado exaltada, revisa los clips que se van generando. ademas recuerda que debe ser en ingredients»)

## Réplica: cada clip prompteado entero — acción, expresiones y cámara (28-11)

Todo prompt de video de una réplica describe TODO lo que pasa en ese plano de la referencia, en orden: la ACCIÓN (qué hace cada personaje, gesto por gesto: levanta el dedo, se da vuelta, guiña), la EXPRESIÓN de cada avatar y sus cambios (sonrisa pícara → sorpresa → ojos cerrados), y el MOVIMIENTO DE CÁMARA (STATIC/HANDHELD + push-in, paneo, órbita, travelling; lo da la referencia). Nada queda librado a Veo: lo que no se escribe, Veo lo inventa y el plano deja de ser réplica. Fuente: `scripts/verificar/planos_referencia.py` (Gemini describe cada plano) completado a mano donde falte expresión o cámara. (Leandro 28-11: «recuerda que lo que sucede en cada clip se debe promptear. incluso las expresiones de los avatares. tambien los movimientos de camara»)

## Persona de piel clara: tono NATURAL, nunca «white skin» (28-11)

Para pedir una persona de piel clara (p. ej. reemplazar avatares para el mercado argentino) NUNCA escribir «white skin» / «FAIR WHITE skin» / «porcelain»: Nano Banana Pro y Veo la pintan BLANCA PAPEL. Escribir: «light natural skin tone (warm light-beige with a peach undertone, realistic healthy human skin color, NOT paper-white, NOT pale)». Caso Maylen 28-11: 2 avatares 3D salieron blanco literal con «FAIR WHITE skin». (Leandro 28-11: «2 AVATARES TIENEN PIEL BLANCA LITERAL, NO TEZ CLARA, SINO BLANCA BLANCA»)

## ⛔⛔ Réplica: la apertura de cámara del Veo = el movimiento MEDIDO de la referencia (29-11)

⛔⛔ (29-11, Leandro) Réplica: la apertura de cámara del Veo = el movimiento MEDIDO de la ref (`scripts/analisis/camara_plano.py`; `planos_a_cuadros.py` lo deja en cada plano del `_PLANOS.json` como `camara {tipo, seguro, veo}`); ref estática → `Locked-off tripod shot.` («Static camera» sigue PROHIBIDO) · paneo → `Pan left.`/`Pan right.` · tilt → `Tilt up.`/`Tilt down.` · push_in → `Push in.` · pull_back → `Pull back.` · handheld → `Handheld shot.` (vale también para 3D). `seguro: false` (plano corto, persona que llena el cuadro, sin textura, cerca del umbral, pip/split/insert) → la apertura de siempre. Tracking no se distingue de paneo (sale como paneo). Fuera de réplicas sigue `Handheld shot.` / `Push in.`. `gate_prompts_flow.py` acepta esas aperturas. Motivo: los prompts no reflejaban la cámara de la ref (29-11, Leandro). Brief: `guiones/REPLICAS-LEAN/_BRIEF-AGENTES-PLANOS.md` § Veo. (Leandro 29-11)

## ⛔⛔ Mirada en diálogos: se mira a la persona, NUNCA a cámara (29-11)

29-11 Leandro (Chiara V5): en clips de DIÁLOGO el personaje miraba a CÁMARA en vez de a quien le habla. Todo SHOT con dos o más personajes que se hablan dice la MIRADA en pocas palabras: «Chiara mira a <la panadera> (a su IZQUIERDA), nunca a cámara» + «nadie mira a cámara». A cámara sólo el CTA / el que le habla al espectador. Vale para todo prompt de video (Omni, Veo), sin alargar el prompt (estilo TJR = corto). (Leandro 29-11: «AL PROMPTEAR, REVISÁ ALGUNOS CLIPS QUE CHIARA MIRA A CÁMARA Y NO A LA PERSONA CON LA QUE HABLA»)
