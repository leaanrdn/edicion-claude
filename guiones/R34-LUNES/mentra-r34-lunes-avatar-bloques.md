# R34 LUNES — PROMPTS DE IMAGEN Y BLOQUES DE VIDEO

> **Público:** hombres de 65+ · **avatares en pantalla 52 a 60**. Todos argentinos.
> **Cómo leer esto:** cada **imagen** con su prompt, y **debajo los bloques que abren con ella**.
> Veo 3.1 arranca cada clip desde una imagen: un bloque sin imagen declarada no se genera bien.
>
> **Los prompts de imagen NO llevan el gotero** — Leandro lo agrega después con su imagen de
> referencia. Pero **sí declaran la pose de las manos** que lo va a sostener.
>
> **Encuadre: `close-up framing, head and shoulders fill the frame`** en todos los talking-head.
> La competencia filma en primer plano extremo el 80-100 % de los planos; nosotros veníamos en 30 %.
>
> **Los 4 campos obligatorios de cada prompt: POSE · MIRADA · ENCUADRE · MANOS.**
> Se verifica con `python qa_prompts_imagen.py guiones/R34-LUNES/mentra-r34-lunes-avatar-bloques.md`

## ⚠ FORMA DEL BLOQUE cuando hay DOS VOCES (validado en el motor, 2026-08-05)

**Los rótulos describen a la PERSONA, no un alias.** `Vecino A(perfect lipsync)` el motor no sabe
quién es; `hombre argentino de 52 años(perfect lipsync)` sí. Lo mismo la voz en off:
`mujer argentina de 35 años(no-lipsync)`, y su **primera** intervención lleva **`DICE:`**.

**Y el bloque CIERRA con `<SEXO> <EDAD> NO-TALKING.`** — es lo que impide que el que está en cámara
**mueva la boca mientras habla el otro**. Sin eso el motor le hace lipsync a las dos voces y se ve
como si el vecino recitara también la pregunta de la entrevistadora.

```
[UGC, MALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 35 años(no-lipsync) DICE: "<pregunta>"
hombre argentino de 52 años(perfect lipsync): "<respuesta>" mujer argentina de 35 años(no-lipsync):
"<remate> Corte." Expresiones: <tono>. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento
porteño natural. MALE 52 NO-TALKING.
```

**Va en todo bloque con voz en off Y avatar en cuadro** — los 3 dualcast (c3, c4, c6) y el vox-pop
(c10). Un bloque donde habla solo el avatar **no lleva NO-TALKING**.

## ⚠ Las voces en off TAMBIÉN llevan opening frame

**Un bloque = un clip, y todo clip necesita una imagen — incluida la voz en off.** De la voz en off
se tira el video y se queda **solo el .mp3** [[vo-nunca-en-video]], pero la imagen igual hace falta:
**es de donde el motor saca la voz**. Si no se declara, el motor inventa el personaje y sale otra voz.

**Un clip no puede pasar de ~112 fonemas** (Veo da ~8 s). Si un bloque suma más, **va partido en
varios clips**, no en uno con pausas. Todo lo que en este doc tiene varios tramos entre comillas
está **medido** para que entre.

**Los tres lugares donde hay voz en off en esta tanda:**

| Creativo | Quién habla en off | Imagen | Clips |
|---|---|---|---|
| **c3, c4, c6** dualcast | la que pregunta | **ninguna** — su línea va DENTRO del clip del avatar, el motor hace las dos voces | — |
| **c7** faceless | el que narra | **El que narra el faceless** (o ElevenLabs, ver §7) | 7 |
| **c10** vox-pop | la que pregunta | **ninguna propia** — su voz sale de los clips de los vecinos, igual que en el dualcast. **Ningún clip se descarta** | — |

| Creativo | Imágenes de a-roll | Base |
|---|---|---|
| 1 · las cinco señales | **1** — Hombre del control remoto | talking-head |
| 2 · el pizarrón de los siete | **5** — 4 pizarras + la 1ª repetida | pizarra |
| 3 · por qué llegan tarde | **1** — Otorrino junto a la ventana | dualcast |
| 4 · el asado | **5** — una por bloque, cambia de sitio de la casa | dualcast |
| 5 · la cronología del covid | **1** — Hombre de la cocina | talking-head |
| 6 · el ventilador y la caja | **4** — dormitorio ×3 + comedor | dualcast |
| 7 · tres cosas | **0** — VO de ElevenLabs, todo b-roll | faceless |
| 8 · el mensaje | **1** — Hombre del escritorio | talking-head |
| 9 · cuarenta años de ruido | **1** — Hombre del taller **con la caja** | talking-head |
| 10 · vox-pop | **3** — un vecino cada una · **14 clips** | vox-pop |

---

## 1 · Hombre 56 — las cinco señales

### ▸ Imagen **Hombre del control remoto** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino de 56 años, pelo corto entrecano y barba de tres días, buzo liso azul marino, SENTADO en el sillón del living con la tele apagada detrás y una biblioteca baja desenfocada, MIRANDO A CÁMARA. En la mano libre tiene el control remoto de la tele, apoyado sobre la pierna. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz natural de tarde por la ventana lateral. no text. no ui.`

> **El control remoto es el objeto del día para esta pieza** — la primera señal es *«subís la tele
> sin notarlo»*. Que esté en la mano desde el primer frame.

▸ **a-roll: Hombre del control remoto**
**[HOOK]** `[UGC, MALE, 56, ARGENTINIAN.] Audioline: "Cinco cosas que hacés sin darte cuenta cuando el oído ya te viene fallando. Te lo digo derecho: yo tenía cuatro de las cinco. Corte." Expresiones: de tipo que se sincera con un amigo, sin dramatizar. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del control remoto**
**[UNA]** `[UGC, MALE, 56, ARGENTINIAN.] Audioline: "La primera. Subís la tele bastante más que antes y ni lo notás. No es la tele: es que de un oído estás escuchando cada vez menos. Corte." Expresiones: señala el control como quien cae en la cuenta. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del control remoto**
**[DOS]** `[UGC, MALE, 56, ARGENTINIAN.] Audioline: "La segunda. Cuando hay tres o cuatro charlando juntos, agarrás pedazos sueltos. Las voces se te mezclan y perdés el hilo enseguida. Corte." Expresiones: incomodidad contenida, como recordando una mesa. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del control remoto**
**[TRES]** `[UGC, MALE, 56, ARGENTINIAN.] Audioline: "La tercera. Contestás con evasivas para que no te repitan. Y así, despacio, te vas corriendo solo de cualquier conversación. Corte." Expresiones: baja el tono, es la que más le duele. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del control remoto**
**[CUATRO]** `[UGC, MALE, 56, ARGENTINIAN.] Audioline: "La cuarta. A la madrugada, con la casa callada, el zumbido se agiganta. Y ahí caés en que suena las veinticuatro horas. Corte." Expresiones: cuenta algo que le pasa esa misma noche. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del control remoto**
**[CINCO]** `[UGC, MALE, 56, ARGENTINIAN.] Audioline: "La quinta. Lo justificás con que es la edad y hay que aguantar. Y con esa excusa lo dejás sin tratar durante años enteros. Corte." Expresiones: se señala a sí mismo, medio irónico. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del control remoto**
**[LA SEMILLA]** `[UGC, MALE, 56, ARGENTINIAN.] Audioline: "Y cada una de esas cosas te corre un poco del grupo. Hasta que sostener una charla te agota más que no participar. Corte." Expresiones: serio, mirando fijo, sin lástima. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del control remoto**
**[EL RIEGO]** `[UGC, MALE, 56, ARGENTINIAN.] Audioline: "Lo que sirve es atacar la circulación. Podés taparlo con ruido, pero ese oído sigue mal irrigado. El Ginkgo destraba el caudal. Corte." Expresiones: explicativo, con las manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del control remoto**
**[OFERTA]** `[UGC, MALE, 56, ARGENTINIAN.] Audioline: "Son treinta gotas por día, quince a la mañana y quince a la noche. Contá cuántas tenés vos. Corte." Expresiones: cierra tranquilo, sin apuro de venta. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

---

## 2 · Doctor clínico 55 — el pizarrón de los siete

> **Formato PIZARRÓN, y vuelve después de R29.** Cámara **estática** en las cinco. Al editar:
> **sin b-roll** y subs a **mv 470**.
> **El dibujo es un mapa conceptual, no renglones:** un **corte del oído** grande a la izquierda,
> con los capilares dibujados, y de cada zona sale una flecha a un rótulo de 1-3 palabras.
> El dibujo del oído **queda igual en las cuatro**; lo que cambia son los rótulos que se agregan.
> **Es un dibujo nuevo:** el árbol de vasos (R29-c5) y el mapa del pitido (R29-c4) ya se usaron.

### ▸ Imagen **Pizarra 1 · el oído y la noche** (madre) — define el aula, el doctor y el dibujo base

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 55 años con guardapolvo blanco sobre camisa celeste, pelo entrecano corto, PARADO de perfil tres cuartos frente a un PIZARRÓN VERDE de aula, MIRANDO A CÁMARA por encima del hombro. Sostiene una tiza blanca en la mano derecha, a la altura del pecho. En el pizarrón, dibujado a mano con tiza: un CORTE DEL OÍDO grande a la izquierda, con el caracol y los capilares finos marcados, y una flecha que sale hacia la derecha terminando en el rótulo «L-TEANINA». Arriba, escrito a mano, «Mentra Labs». plano medio, se ve el pizarrón entero y él a un costado, luz de aula neutra. texto solo en español, nunca traducir al inglés. no ui.`

▸ **a-roll: Pizarra 1 · el oído y la noche**
**[HOOK]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: "El Ginkgo es el suplemento con más estudios encima para el zumbido del oído. Fijate cuál de estos casos es el tuyo. Corte." Expresiones: de médico que enseña, tranquilo y sin apuro. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Pizarra 1 · el oído y la noche**
**[LA NOCHE]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Si apenas apagás la luz el ruido se vuelve enorme, lo que te falta es L-Teanina. Es la que baja la alerta cuando todo queda quieto. Corte." Expresiones: marca el rótulo con la tiza mientras habla. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

### ▸ Imagen **Pizarra 2 · la sangre y los vasos** (derivada ← Pizarra 1)

`Nanobanana Pro:` `Sobre «Pizarra 1 · el oído y la noche»: el MISMO pizarrón, el mismo dibujo del corte del oído y el mismo hombre, PARADO en la misma posición con la tiza en la mano derecha y MIRANDO A CÁMARA. Ahora hay TRES flechas saliendo del dibujo, cada una a su rótulo: «L-TEANINA», «GINKGO» y «HESPERIDINA». Mismo encuadre, mismo pizarrón, misma luz de aula, misma letra de tiza. texto solo en español, nunca traducir al inglés. no ui.`

▸ **a-roll: Pizarra 2 · la sangre y los vasos**
**[LA SANGRE]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Si ese oído quedó mal irrigado, lo que te falta es Ginkgo Biloba. Ese destraba la microcirculación del oído interno. Corte." Expresiones: sigue la flecha con la tiza. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Pizarra 2 · la sangre y los vasos**
**[LOS VASOS]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Si esos capilares se te volvieron frágiles, lo que te falta es Hesperidina. Esa refuerza la pared de los conductos más finos. Corte." Expresiones: señala los capilares del dibujo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

### ▸ Imagen **Pizarra 3 · el nervio** (derivada ← Pizarra 1)

`Nanobanana Pro:` `Sobre «Pizarra 1 · el oído y la noche»: el MISMO pizarrón, el mismo dibujo y el mismo hombre, PARADO igual con la tiza en la mano derecha y MIRANDO A CÁMARA. Ahora son SEIS flechas con sus rótulos: «L-TEANINA», «GINKGO», «HESPERIDINA», «B12», «ZINC» y «FOSFATIDILSERINA». El pizarrón se ve más lleno pero ordenado, con el dibujo del oído todavía dominando a la izquierda. Mismo encuadre, mismo pizarrón, misma luz, misma letra. texto solo en español, nunca traducir al inglés. no ui.`

▸ **a-roll: Pizarra 3 · el nervio**
**[EL NERVIO]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Si ese nervio ya viene desgastado, lo que te falta es Vitamina B12. Esa reconstruye la mielina que lo recubre por fuera. Corte." Expresiones: dibuja el nervio con la tiza al nombrarlo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Pizarra 3 · el nervio**
**[LA INFLAMACIÓN]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Si hay inflamación ahí adentro, lo que te falta es Zinc. Y para blindar ese mismo nervio, Fosfatidilserina. Corte." Expresiones: encadena los dos rótulos rápido. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

### ▸ Imagen **Pizarra 4 · los siete juntos** (derivada ← Pizarra 1)

`Nanobanana Pro:` `Sobre «Pizarra 1 · el oído y la noche»: el MISMO pizarrón y el mismo hombre, PARADO igual con la tiza en la mano y MIRANDO A CÁMARA. Ahora las siete flechas confluyen en un ÚNICO círculo dibujado a la derecha que dice «UN SOLO GOTERO», y debajo, más chico, «SUBLINGUAL». Los siete rótulos siguen visibles alrededor. Mismo encuadre, mismo pizarrón, misma luz, misma letra de tiza. texto solo en español, nunca traducir al inglés. no ui.`

▸ **a-roll: Pizarra 4 · los siete juntos**
**[EL REMATE]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Y no hace falta que compres los siete por separado. Mentra Labs los junta en un gotero que se absorbe abajo de la lengua. Corte." Expresiones: rodea el círculo con la tiza, remata. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Pizarra 1 · el oído y la noche** *(repetida — el mismo frame del arranque, cierra el círculo)*
**[OFERTA]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Treinta gotas por día, quince a la mañana y quince a la noche. Mirá cuáles marcaste. Corte." Expresiones: baja la tiza y cierra mirando a cámara. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

---

## 3 · Otorrino 55 — por qué llegan tarde

> **DUALCAST:** el que pregunta (VO) **no se ve nunca** — su clip se genera solo por el audio y el
> video se descarta [[vo-nunca-en-video]]. Solo el otorrino tiene imagen.
> **Pregunta una MUJER de 40** (entrevistadora). El dualcast va siempre cruzado de género: si las
> dos voces son del mismo, no se distingue quién habla y el formato se cae [[dualcast-contraste-de-voz]].
> **Variación de la imagen respecto de R33-c3** (que era consultorio con lámina anatómica detrás):
> acá el profesional está **junto a la ventana**, de noche, sin póster. Misma idea, otro cuadro.

### ▸ Imagen **Otorrino junto a la ventana** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 55 años, pelo entrecano y barba corta canosa, camisa oscura sin guardapolvo, SENTADO en un sillón bajo de su consultorio JUNTO A UNA VENTANA GRANDE con la ciudad de noche desenfocada detrás, MIRANDO A CÁMARA. Tiene las dos manos entrelazadas sobre la rodilla, relajadas. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz cálida de lámpara de pie desde la izquierda, entrevista nocturna. no text. no ui.`

▸ **a-roll: Otorrino junto a la ventana** *(la pregunta del VO se genera aparte, sin video)*
**[HOOK]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync) DICE: "¿Por qué los hombres llegan tan tarde al consultorio?" hombre argentino de 55 años(perfect lipsync): "Porque les parece poca cosa consultar por un ruido. Y aguantan diez años. Corte." Expresiones: responde con calma, como en una entrevista larga. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 55 NO-TALKING.`
▸ **a-roll: Otorrino junto a la ventana**
**[EL DAÑO]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync) DICE: "¿Y en esos diez años qué pasa?" hombre argentino de 55 años(perfect lipsync): "Adentro del oído hay células muy chiquitas que procesan sonido. Se dañan con años de mala circulación. Corte." Expresiones: hace un gesto chico con los dedos al decir «chiquitas». ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 55 NO-TALKING.`
▸ **a-roll: Otorrino junto a la ventana**
**[EL AUDÍFONO]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync) DICE: "¿Y el audífono no las arregla?" hombre argentino de 55 años(perfect lipsync): "El audífono amplifica el sonido de afuera. No toca el fondo. Y a veces ese ruido las castiga más. Corte." Expresiones: niega apenas con la cabeza, sin condescendencia. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 55 NO-TALKING.`
▸ **a-roll: Otorrino junto a la ventana**
**[QUÉ SÍ]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync) DICE: "¿Entonces qué las ayuda?" hombre argentino de 55 años(perfect lipsync): "Que les vuelva a llegar sangre. Cuando el caudal mejora, lo que el cerebro recibe deja de llegar tan áspero. Corte." Expresiones: se inclina apenas hacia adelante. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 55 NO-TALKING.`
▸ **a-roll: Otorrino junto a la ventana**
**[EL ACTIVO]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync) DICE: "¿Y eso con qué se trabaja?" hombre argentino de 55 años(perfect lipsync): "Con Ginkgo Biloba sublingual, el activo más estudiado para la microcirculación del oído interno. Corte." Expresiones: lo dice como un dato, sin vender. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 55 NO-TALKING.`
▸ **a-roll: Otorrino junto a la ventana**
**[LOS TIEMPOS]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync) DICE: "¿En cuánto se nota?" hombre argentino de 55 años(perfect lipsync): "La primera semana, más claridad. A la segunda las charlas se entienden mejor. Cerca de la cuarta lo escuchás más lejos. Corte." Expresiones: enumera con la mano, tres tiempos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 55 NO-TALKING.`
▸ **a-roll: Otorrino junto a la ventana**
**[OFERTA]** `[UGC, MALE, 55, ARGENTINIAN.] Audioline: mujer argentina de 40 años(no-lipsync) DICE: "¿Y si alguien lo prueba y no le hace nada?" hombre argentino de 55 años(perfect lipsync): "Lo probás sin riesgo: si no ves nada, te devuelven cada peso. Corte." Expresiones: cierra corto, se recuesta en el sillón. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 55 NO-TALKING.`
---

## 4 · Hombre 60 — el turno que no fue

> **DUALCAST con personas reales.** Ella es la VOZ y **no se ve nunca** [[vo-nunca-en-video]];
> él está en cámara. Cruce de género obligatorio: **VO mujer 57 + avatar hombre 60**.
> **SOLO DOS IMÁGENES**, una por lugar: el recibidor (donde está el papel) y la cocina de noche.
> **NO ES UNA CHARLA, SON DOS, Y ENTRE MEDIO PASARON TRES MESES.** Los bloques 1-3 son la tarde
> del turno perdido; los 4-5, meses después. El corte entre el 3 y el 4 **es** la elipsis: no se
> explica, se ve que están en otro lado y en otro momento. Por eso ninguna línea de ella en la
> segunda escena empieza con «¿Y…» —ese encadenado soldaba los cinco bloques en una sola
> conversación—, en el bloque 4 **ella nombra los tres meses** y en el 5 ya no pregunta, afirma.
> **Todo bloque con voz en off cierra en `MALE 60 NO-TALKING.`** [[bloque-dos-voces-no-talking]]
> **Las dos imágenes van en `high-angle camera`, NO `camera at eye level`** (Leandro, 2026-08-05):
> en un dualcast el eye level se lee como *mirando al lente*, y acá él le habla a ella, fuera de
> cuadro. `camera at eye level` queda solo para el dualcast en que sí mira a cámara.

### ▸ Imagen **Él en el recibidor** (madre)

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 60 años, pelo canoso corto y bigote, camisa a cuadros arremangada, PARADO en el recibidor de su casa al lado de una mesa angosta de entrada con un papel doblado y unas llaves encima, la puerta de calle cerrada detrás, MIRANDO HACIA FUERA DE CUADRO A SU IZQUIERDA, a alguien que no se ve. Tiene una mano apoyada en el borde de la mesa. close-up framing, head and shoulders fill the frame, high-angle camera, subject centred, luz de tarde por la ventana del pasillo. no text. no ui. no blur.`

> **El papel doblado sobre la mesa de la entrada es el villano** y tiene que estar en el primer frame.

▸ **a-roll: Él en el recibidor**
**[HOOK]** `[UGC, MALE, 60, ARGENTINIAN.] Audioline: mujer argentina de 57 años(no-lipsync) DICE: "El turno era el martes a las diez. ¿Se puede saber por qué no fuiste?" hombre argentino de 60 años(perfect lipsync): "Porque me daba no sé qué sentarme ahí a decir que me suena un oído. Parezco un pelotudo. Corte." Expresiones: incómodo, contesta de costado sin mirar a cámara. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 60 NO-TALKING.`

▸ **a-roll: Él en el recibidor**
**[EL PAPEL]** `[UGC, MALE, 60, ARGENTINIAN.] Audioline: mujer argentina de 57 años(no-lipsync) DICE: "Te dejo el papel acá en la mesa, entonces." hombre argentino de 60 años(perfect lipsync): "Dejalo ahí. Tengo sesenta años y un pitido en el oído. Me van a decir que es la edad y que me lo aguante. No sé para qué voy. Corte." Expresiones: lo dice sin drama, convencido de que no hay nada que hacer; la última pregunta es real, no irónica. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 60 NO-TALKING.`

▸ **a-roll: Él en el recibidor**
**[LO QUE COSTABA]** `[UGC, MALE, 60, ARGENTINIAN.] Audioline: mujer argentina de 57 años(no-lipsync) DICE: "Hace meses que el teléfono lo atiendo yo." hombre argentino de 60 años(perfect lipsync): "Y sí. Por teléfono no le veo la cara a nadie, y si no le veo la cara no entiendo lo que me dice. Prefiero mandar un mensaje. Corte." Expresiones: baja el tono; es lo que más le cuesta admitir. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 60 NO-TALKING.`

### ▸ Imagen **Él en la cocina de noche** (derivada ← Él en el recibidor)

`Nanobanana Pro:` `Sobre «Él en el recibidor»: el MISMO hombre —misma cara, mismo bigote, misma camisa a cuadros—, ahora SENTADO a la mesa de la cocina de noche, con una taza delante y la ventana oscura detrás, MIRANDO HACIA FUERA DE CUADRO A SU IZQUIERDA, a alguien que no se ve. Tiene las dos manos alrededor de la taza. close-up framing, head and shoulders fill the frame, high-angle camera, subject centred, luz cálida de la lámpara de la cocina. no text. no ui. no blur.`

> **El cambio de lugar ES la elipsis:** del recibidor —donde quedó el papel— a la cocina de noche,
> tres meses después y ya tranquilo. No se explica; lo dice el lugar y lo confirma la línea de ella.
> **Acá empieza una conversación NUEVA, no sigue la anterior:** ella ya no interroga, constata.

▸ **a-roll: Él en la cocina de noche**
**[NO ERA LA EDAD]** `[UGC, MALE, 60, ARGENTINIAN.] Audioline: mujer argentina de 57 años(no-lipsync) DICE: "Tres meses estuvo ese papel en la mesa." hombre argentino de 60 años(perfect lipsync): "Bueno, pero ya está. Fui, y me dijeron que no era la edad: era la circulación de la sangre. Corte." Expresiones: se endereza, ya sin la incomodidad del principio. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 60 NO-TALKING.`

▸ **a-roll: Él en la cocina de noche**
**[OFERTA]** `[UGC, MALE, 60, ARGENTINIAN.] Audioline: mujer argentina de 57 años(no-lipsync) DICE: "Y el teléfono lo estás atendiendo." hombre argentino de 60 años(perfect lipsync): "Lo puedo atender, sí. Con treinta gotas por día, quince a la mañana y quince a la noche, ya estoy bien. Corte." Expresiones: tranquilo, medio sonriendo; la dosis la dice simple. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 60 NO-TALKING.`

### ▸ Imagen **Él con el frasco, a cámara** (derivada ← Él en la cocina de noche)

`Nanobanana Pro:` `Sobre «Él en la cocina de noche»: el MISMO hombre —misma cara, mismo bigote, misma camisa a cuadros—, SENTADO en la misma mesa de la cocina, ahora MIRANDO A CÁMARA. Sostiene el frasco gotero con las dos manos a la altura del pecho, la taza apoyada delante. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz cálida de la lámpara de la cocina. no text. no ui. no blur.`

> **Es la única del creativo que mira al lente**, y por eso es la única en `camera at eye level`:
> acá deja de hablarle a ella y le habla a la gente. Los otros cinco bloques van en `high-angle`.

▸ **a-roll: Él con el frasco, a cámara**
**[CTA]** `[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Les dejo más info abajo, por si también tienen pitido en el oído. Corte." Expresiones: tranquilo, sin vender; lo dice como un dato que pasa. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

---

## 5 · Hombre 54 — la cronología del covid

### ▸ Imagen **Hombre de la cocina** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino de 54 años, pelo oscuro con canas en las sienes, remera lisa gris, PARADO apoyado contra la mesada de su cocina, MIRANDO A CÁMARA. Tiene la mano libre apoyada sobre la mesada, al lado de un mate. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz de mañana por la ventana de atrás. no text. no ui.`

▸ **a-roll: Hombre de la cocina**
**[HOOK]** `[UGC, MALE, 54, ARGENTINIAN.] Audioline: "Me contagié en la primera ola y me quedó este pitido. Tengo cincuenta y cuatro y tardé tres años en relacionarlo. Corte." Expresiones: arranca directo, sin preámbulo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[LA PREGUNTA]** `[UGC, MALE, 54, ARGENTINIAN.] Audioline: "Todos me preguntan a los cuántos días arranca a moverse esto. Te lo cuento sin adornar, semana por semana. Corte." Expresiones: de tipo que va a ser honesto. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[SEMANA UNO]** `[UGC, MALE, 54, ARGENTINIAN.] Audioline: "Semana uno: nada de nada. Te lo digo de una porque es ahí donde lo deja la mayoría. Y es justo donde no hay que soltarlo. Corte." Expresiones: levanta un dedo, advierte. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[SEMANA DOS]** `[UGC, MALE, 54, ARGENTINIAN.] Audioline: "Semanas dos y tres empieza por el sueño. La L-Teanina te acomoda la noche antes de que el oído dé señales. Y eso ya cambia el día. Corte." Expresiones: se le afloja la cara al hablar del sueño. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[EL MES]** `[UGC, MALE, 54, ARGENTINIAN.] Audioline: "Cerca del mes el Ginkgo muestra lo suyo. Destapa el riego que el virus había dejado cerrado, y hay ratos en que te olvidás del ruido. Corte." Expresiones: explicativo, con las manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[LOS TRES MESES]** `[UGC, MALE, 54, ARGENTINIAN.] Audioline: "A los dos o tres meses el pitido pasa al fondo. No es magia: la circulación que el virus ensució tarda ese tiempo en acomodarse. Corte." Expresiones: baja la intensidad, honesto. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre de la cocina**
**[OFERTA]** `[UGC, MALE, 54, ARGENTINIAN.] Audioline: "Treinta gotas por día, quince a la mañana y quince a la noche. Si arrancó con el virus, mirá abajo. Corte." Expresiones: cierra señalando hacia abajo con la cabeza. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

---

## 6 · Hombre 61 — el ventilador y la caja

> **DUALCAST doméstico: él y su mujer.** Ella **nunca se ve** —es voz en off, su clip se genera
> solo por el audio [[vo-nunca-en-video]]—; él está en cámara. VO mujer 57 + avatar hombre 61.
>
> **LO QUE HAY QUE RESPETAR AL GENERAR ES A QUIÉN MIRA.** Era el defecto de la versión anterior:
> no se sabía si le hablaba a ella o a la gente. Ahora cada bloque lo declara y **cada cambio de
> interlocutor es una imagen nueva**:
>
> | Bloque | Le habla a | Dónde | Mirada |
> |---|---|---|---|
> | 1 · HOOK | **a ella** | dormitorio, de noche | **fuera de cuadro**, hacia la izquierda |
> | 2 · A CÁMARA | **a la gente** | el mismo dormitorio | **a cámara** |
> | 3 · LO QUE NO SABÍA | **a la gente** | el mismo dormitorio | **a cámara** |
> | 4 · LA SORPRESA | **a ella** | dormitorio, ya de pie | **fuera de cuadro**, hacia la puerta |
> | 5 · OFERTA | **a ella** | la mesa del comedor | **fuera de cuadro** y a la caja |
>
> **El giro del bloque 2 es el pico del creativo:** venía discutiendo de costado y se da vuelta a
> cámara. Es lo único que hay que clavar bien.
> **Termina en el reconocimiento, no en una oferta**: abre la caja y cae en que es *ese* producto.

### ▸ Imagen **Él en la cama, discutiendo** (madre) — define al hombre, la pieza y el ventilador

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 61 años, pelo blanco corto y anteojos de marco fino, remera lisa de dormir, SENTADO al borde de la cama en el dormitorio de noche, con un VENTILADOR DE PIE ENCENDIDO al lado de la cama y la ventana con la persiana baja detrás, MIRANDO HACIA FUERA DE CUADRO A SU IZQUIERDA, a alguien que no se ve, con cara de estar contestando. Tiene una mano apoyada en el colchón y la otra sobre la rodilla. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz baja de velador. no text. no ui.`

> **El ventilador prendido tiene que estar en el primer frame** — es el villano del creativo y
> aparece en los cinco bloques o en su b-roll.

▸ **a-roll: Él en la cama, discutiendo**
**[HOOK]** `[UGC, MALE, 61, ARGENTINIAN.] Audioline: mujer argentina de 57 años(no-lipsync) DICE: "Sesenta y uno y seguís tapándote con el ventilador. Andá y consultá." hombre argentino de 61 años(perfect lipsync): "A mí me sirve, no me vendas nada." mujer argentina de 57 años(no-lipsync): "A vos te tapa el pitido. A mí me hiela. Corte." Expresiones: discusión de matrimonio de años, sin pelea — él contesta de costado, medio a la defensiva, sin mirar a cámara. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 61 NO-TALKING.`
### ▸ Imagen **Él en la cama, a cámara** (derivada ← Él en la cama, discutiendo)

`Nanobanana Pro:` `Sobre «Él en la cama, discutiendo»: el MISMO hombre —misma cara, mismo pelo blanco, mismos anteojos, misma remera—, en el MISMO dormitorio con el MISMO ventilador de pie encendido al lado, SENTADO igual al borde de la cama, pero ahora GIRADO Y MIRANDO A CÁMARA, como quien deja la discusión y se dirige a otra persona. Tiene las dos manos apoyadas sobre las rodillas. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, misma luz baja de velador. no text. no ui.`

> **Es la misma imagen girada, y ese giro es el pico.** Al editar, el corte entre el bloque 1 y el
> 2 es seco: se pasa de perfil a frente.

▸ **a-roll: Él en la cama, a cámara**
**[A CÁMARA]** `[UGC, MALE, 61, ARGENTINIAN.] Audioline: hombre argentino de 61 años(perfect lipsync): "Se los cuento a ustedes, que capaz están igual. Tengo el pitido hace quince años y en silencio no me duermo. Por eso el ventilador. Corte." Expresiones: baja la guardia y habla derecho a cámara, en confianza, como si ella ya no estuviera. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Él en la cama, a cámara**
**[LO QUE NO SABÍA]** `[UGC, MALE, 61, ARGENTINIAN.] Audioline: hombre argentino de 61 años(perfect lipsync): "Lo que yo no sabía es que el ruido de afuera no lo toca. El pitido sale de adentro, de un oído al que le está llegando muy poca sangre. Corte." Expresiones: sigue a cámara; se señala el oído al nombrarlo, sin dramatizar. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
### ▸ Imagen **Él de pie, la llaman** (derivada ← Él en la cama, discutiendo)

`Nanobanana Pro:` `Sobre «Él en la cama, discutiendo»: el MISMO hombre —misma cara, mismo pelo blanco, mismos anteojos, misma remera—, en el MISMO dormitorio con el MISMO ventilador encendido, ahora PARADO al lado de la cama y GIRADO HACIA LA PUERTA, MIRANDO FUERA DE CUADRO A SU DERECHA hacia donde lo llaman. Tiene una mano estirada hacia el ventilador, apagándolo. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, misma luz baja de velador. no text. no ui.`

▸ **a-roll: Él de pie, la llaman**
**[LA SORPRESA]** `[UGC, MALE, 61, ARGENTINIAN.] Audioline: mujer argentina de 57 años(no-lipsync) DICE: "Apagá el ventilador y vení a la mesa, que te tengo una sorpresa." hombre argentino de 61 años(perfect lipsync): "¿A esta hora una sorpresa? Si yo no pedí nada ni es mi cumpleaños. Corte." Expresiones: intrigado y medio en broma, hablándole a ella fuera de cuadro. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 61 NO-TALKING.`
### ▸ Imagen **Él en la mesa con la caja** (derivada ← Él en la cama, discutiendo) — el remate

`Nanobanana Pro:` `Sobre «Él en la cama, discutiendo»: el MISMO hombre —misma cara, mismo pelo blanco, mismos anteojos—, ahora con un cárdigan encima de la remera, SENTADO a la mesa del comedor con una CAJA DE CARTÓN KRAFT CHICA ABIERTA delante y el papel de embalaje al costado, aparador de madera desenfocado detrás. MIRA HACIA ABAJO, a lo que acaba de sacar de la caja, y de reojo FUERA DE CUADRO hacia ella. Sostiene con una mano algo chico que sacó de la caja, a la altura del pecho, y con la otra sujeta la tapa. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz cálida de la lámpara del comedor. no text. no ui.`

> **La caja va sin marca ni etiqueta:** el motor no escribe, y el frasco lo agrega Leandro con su
> imagen de referencia [[avatar-sin-gotero]] [[imagen-es-opening-frame]].

▸ **a-roll: Él en la mesa con la caja**
**[OFERTA]** `[UGC, MALE, 61, ARGENTINIAN.] Audioline: hombre argentino de 61 años(perfect lipsync): "A ver qué es... Ah, mirá vos. El producto viral ese para el zumbido. José se lo compró y me dijo que en una semana le cambió. Corte." Expresiones: sorpresa genuina al abrir, después reconocimiento — lo dice como quien ata cabos, no como quien vende. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
---

## 7 · Hombre 57 — tres cosas que el ruido no hace

> **YA NO ES FACELESS: va con avatar a cámara** (Leandro, 2026-08-05). Del L3 se replica el
> **despiece** —el listicle de tres cosas que el ruido de fondo NO hace—, no el envase de b-roll
> puro con voz en off.
> **Una sola imagen para los siete bloques:** mismo hombre, mismo lugar, misma acción de hablar a
> cámara. Todo lo demás que se ve es b-roll.
> **El escenario es el único no-doméstico de la tanda:** sentado al volante, el auto estacionado
> (c1 living · c5 cocina · c8 escritorio · c9 taller · c4 recibidor y cocina).
> **Sin voz en off, así que sin `NO-TALKING`.**

### ▸ Imagen **Él en el auto** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino de 57 años, pelo canoso corto y barba de tres días, campera de trabajo azul sobre remera, SENTADO al volante de su auto estacionado, con la ventanilla del acompañante y una calle de barrio desenfocada detrás, MIRANDO A CÁMARA. Tiene las dos manos sobre el volante, la de arriba suelta al hablar. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz de tarde entrando por el parabrisas. no text. no ui. no blur.`

> **El auto estacionado, no andando** — el avatar nunca va en movimiento ni en la calle a pie.

▸ **a-roll: Él en el auto**
**[HOOK]** `[UGC, MALE, 57, ARGENTINIAN.] Audioline: "Tengo cincuenta y siete y hace años que no puedo dormirme en silencio. Hay tres cosas que ese ruido de fondo no hace por vos. Corte." Expresiones: arranca directo, de tipo que se sincera; nada de queja. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Él en el auto**
**[UNA]** `[UGC, MALE, 57, ARGENTINIAN.] Audioline: "La primera: no le devuelve el riego al oído. El pitido aparece cuando a esos vasitos finos les llega poca sangre, y el ruido no toca eso. Corte." Expresiones: levanta un dedo; explicativo, con la mano. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Él en el auto**
**[DOS]** `[UGC, MALE, 57, ARGENTINIAN.] Audioline: "La segunda: no frena el desgaste del nervio. El nervio auditivo se sigue gastando igual mientras tapás un ruido con otro ruido. Corte." Expresiones: serio, se toca detrás de la oreja al nombrar el nervio. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Él en el auto**
**[TRES]** `[UGC, MALE, 57, ARGENTINIAN.] Audioline: "La tercera: no te deja descansar. Dormís con algo prendido y el cuerpo nunca baja del todo, así que al otro día estás igual de cansado. Corte." Expresiones: se le nota el cansancio al decirlo; es el que más le pega. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Él en el auto**
**[QUÉ SÍ]** `[UGC, MALE, 57, ARGENTINIAN.] Audioline: "Lo que sí hace algo es ir al lugar. El Ginkgo abre la microcirculación del oído interno y la B12 trabaja sobre la mielina del nervio. Corte." Expresiones: cambia el ánimo, ya explicando lo que sirve. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Él en el auto**
**[SUBLINGUAL]** `[UGC, MALE, 57, ARGENTINIAN.] Audioline: "Y es sublingual: entra apenas toca, no se traga, así que no pierde media dosis peleando con los ácidos del estómago. Corte." Expresiones: gesto de «directo» con la mano. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Él en el auto**
**[OFERTA]** `[UGC, MALE, 57, ARGENTINIAN.] Audioline: "Treinta gotas por día, quince a la mañana y quince a la noche. Corte." Expresiones: cierra corto, sin apuro de venta. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

---

## 8 · Hombre 53 — el mensaje que me llegó

> **La captura del comentario va GRANDE y se pega en la EDICIÓN**, no en el prompt
> [[texto-en-pantalla-ficha-medida]]. En el prompt: `no text.`

### ▸ Imagen **Hombre del escritorio** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 53 años, pelo oscuro corto y barba prolija con algunas canas, camisa de trabajo arremangada, SENTADO al escritorio de su casa con un monitor apagado y una biblioteca desenfocada detrás, MIRANDO A CÁMARA. Sostiene su celular con una mano, a la altura del pecho, como quien acaba de leer algo; la otra mano apoyada en el escritorio. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz de tarde por la ventana lateral. no text. no ui.`

> **Va en trípode y no en selfie a propósito:** el creativo entero es *«me llegó un mensaje y te lo
> leo»*, así que el celular tiene que estar **en su mano, no filmando**. Con selfie quedaban dos
> teléfonos en cuadro.

▸ **a-roll: Hombre del escritorio**
**[HOOK]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Me escribió un tipo de sesenta y dos y me dejó pensando todo el día. Te lo leo tal cual me llegó, sin cambiarle una coma. Corte." Expresiones: levanta el celular, todavía impresionado. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del escritorio**
**[EL MENSAJE]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Dice: lo tengo hace quince años, nunca lo consulté, me daba cosa ir por un ruido, y ahora mi mujer me habla y le contesto cualquiera. Corte." Expresiones: lee del celular, con la voz de otro. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del escritorio**
**[POR QUÉ PEGA]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Me pegó porque yo tengo cincuenta y tres y venía haciendo lo mismo. Callado, aguantando, y diciéndome que era una pavada. Corte." Expresiones: baja el celular, se sincera. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del escritorio**
**[LO QUE APRENDÍ]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Lo que aprendí es que el pitido no es una pavada ni es la edad. Es que al oído interno le está llegando bastante poca sangre. Corte." Expresiones: firme, ya sin la incomodidad. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del escritorio**
**[EL ACTIVO]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Y eso se trabaja. El Ginkgo destapa esa circulación y la Hesperidina cuida los capilares del oído, que son más finos que un pelo. Corte." Expresiones: hace el gesto de «finito» con los dedos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del escritorio**
**[OFERTA]** `[UGC, MALE, 53, ARGENTINIAN.] Audioline: "Treinta gotas por día, quince a la mañana y quince a la noche. Si sos ese tipo, mirá abajo. Corte." Expresiones: cierra hablándole a uno solo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

---

## 9 · Hombre 58 — cuarenta años de ruido

> **UNBOXING: la caja va en las manos DESDE EL PRIMER FRAME.** Un unboxing que arranca sin la caja
> no es un unboxing — es la corrección que salió de R33-c10.

### ▸ Imagen **Hombre del taller con la caja** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 58 años, pelo canoso corto, barba de tres días, camisa de trabajo azul arremangada, SENTADO en un taburete de su taller con máquinas y herramientas colgadas desenfocadas detrás, MIRANDO A CÁMARA. Sostiene con las dos manos una CAJA DE CARTÓN KRAFT CHICA SIN ABRIR, a la altura del pecho. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz de galpón entrando por una ventana alta. no text. no ui.`

▸ **a-roll: Hombre del taller con la caja**
**[HOOK]** `[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Me llegó esto y lo abro con vos. Trabajé cuarenta años entre máquinas y hace un montón que arrastro un zumbido que no afloja. Corte." Expresiones: levanta la caja, curioso. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del taller con la caja**
**[EL DAÑO]** `[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Cuarenta años de ruido no te dejan sordo de golpe. Te van desgastando los conductos más chicos, que alimentan la parte que escucha. Corte." Expresiones: señala hacia atrás, a las máquinas. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del taller con la caja**
**[LO QUE PROBÉ]** `[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Probé taparlo con la radio y probé dormir con la tele prendida. El ruido de afuera lo cubre un rato y después está igual que antes. Corte." Expresiones: resignado, mientras abre la caja. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del taller con la caja**
**[QUÉ ES ESTO]** `[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Esto no es una pastilla más. Es un gotero sublingual: se absorbe ahí mismo, apenas toca, y no tiene que pasar por la digestión. Corte." Expresiones: saca el frasco de la caja y lo muestra. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del taller con la caja**
**[EL ACTIVO]** `[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Adentro está el Ginkgo, que destapa la circulación del oído interno. Y también la L-Teanina, que a la noche te baja el nivel de alerta. Corte." Expresiones: gira el frasco leyendo la etiqueta. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del taller con la caja**
**[LA DOSIS]** `[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Son treinta gotas por día. Quince a la mañana y quince a la noche, siempre abajo de la lengua. Nada más que eso hay que hacer. Corte." Expresiones: muestra el gotero, gesto simple. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

▸ **a-roll: Hombre del taller con la caja**
**[OFERTA]** `[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Si trabajaste entre ruido toda la vida, fijate abajo. Corte." Expresiones: cierra corto, de igual a igual. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`

---

## 10 · Vox-pop — ¿hace cuánto lo escuchás?

> **Tres hombres en la calle, una pregunta por ronda.** Pregunta una **mujer (VO) que no se ve** —
> son tres voces masculinas seguidas y una cuarta del mismo género las volvería indistinguibles
> [[dualcast-contraste-de-voz]]. **El vox-pop no lleva CTA**: cierra con lo que recomiendan los tres.
>
> **CÓMO SE PARTE (cambió el 2026-08-04): por RONDA, no por persona.**
> Cada respuesta es **su propio clip**, y la pregunta del entrevistador va **dentro del clip del
> primero** que contesta. Antes estaban las 4 respuestas de cada hombre juntas en un solo clip;
> ahora el orden de generación es el orden del video. **Son 14 clips.**
>
> **Los tres van escalonados en edad: 52 · 61 · 70.** Estaban en 66, 68 y 65 —tres años— y ese es
> el defecto de R32-c4 (tres mujeres de 54, 57 y 51): el motor les da el mismo timbre y el corte
> entre ellos no se lee como cambio de persona. El de 70 es el que dice *«desde que me jubilé»*.
>
> ⚠ **Cuatro respuestas son muy cortas** —*«Tampoco.»* (7 fonemas), *«Yo subo la tele.»* (12),
> *«Doce años, más o menos.»* (17), *«Yo ni sé, siempre estuvo.»* (19)—. Veo llena los 8 s igual,
> así que **es probable que hable después del ancla**: pasarles `normalizar_ancla.py` antes de
> editar. Es el precio de que suenen a respuesta real de calle, no a guión.

## Las tres imágenes — no hay ninguna otra

> **✅ Los tres prompts de los vecinos ya se generaron y salieron bien (2026-08-04).** Están tal
> cual. Lo que los hace funcionar: **`off-screen mano con microfono lavalier.`** (sin eso son tres
> señores hablándole al teléfono) · **`no blur.`** · **`MIRANDO CASI A CÁMARA`** o **`MIRANDO A
> persona detrás del telefono`**, nunca *«a cámara»* a secas · **`high-angle shot`** en el que está
> sentado, porque el que filma está parado · el barrio con nombre y **`no lentes.`** si no usa
> anteojos. Cada imagen se reusa en **sus 4 clips**.

### ▸ Imagen **Vecino A · el del kiosco** — 52 años

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 52 años, campera liviana sobre camisa, PARADO en la vereda de un barrio porteño frente a un kiosco desenfocado, MIRANDO A persona detrás del telefono, como quien contesta a alguien que le acaba de preguntar. Tiene una bolsa de mandados en la mano izquierda. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz de mañana nublada. no text. no ui. off-screen mano con microfono lavalier. no blur.`

### ▸ Imagen **Vecino B · el del banco de plaza** — 70 años

`Nanobanana Pro:` `ugc, iphone tripod shot. Hombre argentino de 70 años, calvo con pelo canoso a los costados y anteojos, chaleco sobre camisa a cuadros, SENTADO en un banco de plaza con árboles desenfocados detrás, MIRANDO CASI A CÁMARA como quien contesta a alguien que le acaba de preguntar. Tiene las dos manos apoyadas sobre un bastón entre las rodillas. close-up framing, head and shoulders fill the frame, high-angle shot, subject centred, luz de mañana nublada. no text. no ui. off-screen mano con microfono lavalier. no blur.`

### ▸ Imagen **Vecino C · el de la esquina** — 61 años

`Nanobanana Pro:` `ugc, iphone tripod shot pov 28mm lens. Hombre argentino de 61 años, pelo gris despeinado, campera de trabajo azul, PARADO en la esquina de Palermo Soho apoyado contra una pared con un local desenfocado detrás, MIRANDO CASI A CÁMARA de costado como quien contesta a alguien que le acaba de preguntar. Tiene las dos manos en los bolsillos de la campera. no lentes. close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, luz de mañana nublada. no text. no ui. off-screen mano con microfono lavalier. no blur.`

## Los 14 clips, en orden de edición

### ▸ RONDA 1 — «¿Hace cuánto lo escuchás?»

> La pregunta va **dentro del clip del primero**. B y C solo contestan.

▸ **a-roll: Vecino A · el del kiosco**
**[RONDA UNO · A]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 35 años(no-lipsync) DICE: "¿Hace cuánto lo escuchás?" hombre argentino de 52 años(perfect lipsync): "Doce años, más o menos. Corte." Expresiones: de vecino que contesta sin vueltas, un poco sorprendido por la pregunta. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 52 NO-TALKING.`
▸ **a-roll: Vecino B · el del banco de plaza**
**[RONDA UNO · B]** `[UGC, MALE, 70, ARGENTINIAN.] Audioline: hombre argentino de 70 años(perfect lipsync): "Desde que me jubilé lo noto mucho más, capaz veinte. Corte." Expresiones: tranquilo, con la calma del que tiene tiempo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Vecino C · el de la esquina**
**[RONDA UNO · C]** `[UGC, MALE, 61, ARGENTINIAN.] Audioline: hombre argentino de 61 años(perfect lipsync): "Yo ni sé, siempre estuvo. Corte." Expresiones: seco, de pocas palabras, honesto. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
### ▸ RONDA 2 — «¿Y lo consultaste alguna vez?»

> La pregunta va **dentro del clip del primero**. B y C solo contestan.

▸ **a-roll: Vecino A · el del kiosco**
**[RONDA DOS · A]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 35 años(no-lipsync) DICE: "¿Y lo consultaste alguna vez?" hombre argentino de 52 años(perfect lipsync): "No, nunca. Me parecía al pedo ir por un ruido. Corte." Expresiones: de vecino que contesta sin vueltas, un poco sorprendido por la pregunta. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 52 NO-TALKING.`
▸ **a-roll: Vecino B · el del banco de plaza**
**[RONDA DOS · B]** `[UGC, MALE, 70, ARGENTINIAN.] Audioline: hombre argentino de 70 años(perfect lipsync): "Una vez, y me contestaron que a los sesenta es esperable. Corte." Expresiones: tranquilo, con la calma del que tiene tiempo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Vecino C · el de la esquina**
**[RONDA DOS · C]** `[UGC, MALE, 61, ARGENTINIAN.] Audioline: hombre argentino de 61 años(perfect lipsync): "Yo tampoco. Corte." Expresiones: seco, de pocas palabras, honesto. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
### ▸ RONDA 3 — «¿Y qué hacen para taparlo?»

> La pregunta va **dentro del clip del primero**. B y C solo contestan.

▸ **a-roll: Vecino A · el del kiosco**
**[RONDA TRES · A]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 35 años(no-lipsync) DICE: "¿Y qué hacen para taparlo?" hombre argentino de 52 años(perfect lipsync): "Yo subo la tele. Corte." Expresiones: de vecino que contesta sin vueltas, un poco sorprendido por la pregunta. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 52 NO-TALKING.`
▸ **a-roll: Vecino B · el del banco de plaza**
**[RONDA TRES · B]** `[UGC, MALE, 70, ARGENTINIAN.] Audioline: hombre argentino de 70 años(perfect lipsync): "Duermo con el ventilador prendido todo el año. Corte." Expresiones: tranquilo, con la calma del que tiene tiempo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Vecino C · el de la esquina**
**[RONDA TRES · C]** `[UGC, MALE, 61, ARGENTINIAN.] Audioline: hombre argentino de 61 años(perfect lipsync): "Yo pongo la radio bajita y me duermo así. Corte." Expresiones: seco, de pocas palabras, honesto. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
### ▸ EL GIRO y EL ACTIVO — los dos con el Vecino A

> **La entrevistadora le habla SOLO al avatar 1.** Es lo que la vuelve una persona y no un
> narrador: si su voz sale de tres clips distintos, el motor le da tres timbres y se escucha como
> tres entrevistadoras [[continuidad-voz-entre-clips]]. **Todas sus líneas viven en clips del
> Vecino A** — las tres preguntas de ronda y estos dos bloques. B y C solo contestan.
>
> **Y todo lo que ella dice se lo dice a A, nunca al espectador.** Nada de resumir a los tres:
> A no conoce a los otros dos, son entrevistas distintas en otro momento y otra cuadra. La
> convergencia la dicen ellos solos en el cierre, sin haberse cruzado — eso ES la prueba social.
>
> Las dos respuestas están escritas **para A**: nunca consultó (*«me parecía al pedo ir por un
> ruido»*) y tapa el pitido subiendo la tele. Por eso el remate del activo es *«y yo subiéndole a
> la tele»*: le paga lo que él mismo dijo en la ronda 3.

▸ **a-roll: Vecino A · el del kiosco**
**[EL GIRO · A]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 35 años(no-lipsync) DICE: "¿Y sabés por qué te suena así?" hombre argentino de 52 años(perfect lipsync): "Ni idea, nunca me lo planteé en serio." mujer argentina de 35 años(no-lipsync): "Sale del oído: se quedó sin riego y por eso te avisa con ese ruido. Corte." Expresiones: se encoge de hombros, honesto — no lo sabe y no le da vergüenza decirlo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 52 NO-TALKING.`
▸ **a-roll: Vecino A · el del kiosco**
**[EL ACTIVO · A]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 35 años(no-lipsync) DICE: "Eso se trabaja con Ginkgo sublingual." hombre argentino de 52 años(perfect lipsync): "Mirá vos, y yo subiéndole a la tele." mujer argentina de 35 años(no-lipsync): "Treinta gotas por día, quince a la mañana y quince a la noche. Corte." Expresiones: se ríe de sí mismo al caer en la cuenta. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 52 NO-TALKING.`
### ▸ LAS TRES RECOMENDACIONES — el cierre, sin pregunta y sin CTA

> **El vox-pop no lleva CTA**: cierra con lo que recomiendan los tres, y escala de lo genérico
> a la marca. Nadie dice «el link está abajo».

▸ **a-roll: Vecino A · el del kiosco**
**[RECOMENDACIÓN · A]** `[UGC, MALE, 52, ARGENTINIAN.] Audioline: hombre argentino de 52 años(perfect lipsync): "Si lo tenés hace años, andá y preguntá. Corte." Expresiones: de vecino que contesta sin vueltas, un poco sorprendido por la pregunta. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Vecino B · el del banco de plaza**
**[RECOMENDACIÓN · B]** `[UGC, MALE, 70, ARGENTINIAN.] Audioline: hombre argentino de 70 años(perfect lipsync): "Yo esperé veinte, no esperes vos. Corte." Expresiones: tranquilo, con la calma del que tiene tiempo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
▸ **a-roll: Vecino C · el de la esquina**
**[RECOMENDACIÓN · C]** `[UGC, MALE, 61, ARGENTINIAN.] Audioline: hombre argentino de 61 años(perfect lipsync): "Y no lo tapes más con ruido, que abajo sigue igual. Corte." Expresiones: seco, de pocas palabras, honesto. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural.`
## Resumen — 14 clips

| # | Imagen | Bloque | Fonemas | Qué se usa |
|---|---|---|---|---|
| 1 | Vecino A | RONDA UNO · A *(con la pregunta)* | 35 | video + audio |
| 2 | Vecino B | RONDA UNO · B | 39 | video + audio |
| 3 | Vecino C | RONDA UNO · C | 19 ⚠ | video + audio |
| 4 | Vecino A | RONDA DOS · A *(con la pregunta)* | 57 | video + audio |
| 5 | Vecino B | RONDA DOS · B | 44 | video + audio |
| 6 | Vecino C | RONDA DOS · C | 7 ⚠⚠ | video + audio |
| 7 | Vecino A | RONDA TRES · A *(con la pregunta)* | 30 ⚠ | video + audio |
| 8 | Vecino B | RONDA TRES · B | 38 | video + audio |
| 9 | Vecino C | RONDA TRES · C | 32 | video + audio |
| 10 | **Vecino A** | EL GIRO *(ella pregunta, él no sabe, ella explica)* | 105 | video + audio |
| 11 | **Vecino A** | EL ACTIVO *(ella explica, él cae en la cuenta)* | 108 | video + audio |
| 12 | Vecino A | RECOMENDACIÓN · A | 29 | video + audio |
| 13 | Vecino B | RECOMENDACIÓN · B | 26 | video + audio |
| 14 | Vecino C | RECOMENDACIÓN · C | 37 | video + audio |

**Las etiquetas `· k/3` no se pegan en el motor** — dicen a qué bloque del guión va cada clip para
que `sync_bloques.py` verifique que el texto no se desvió. Lo que se pega es lo que está entre
comillas.

---

## VO COMPLETO — para ElevenLabs

## c7 · voz masculina, 55-65, rioplatense

> Texto corrido, sin etiquetas. El **video** del clip de VO **no se usa**: solo el mp3.

```
¿Cada noche terminás subiéndole el volumen a algo para no escuchar el pitido? Hay tres cosas que ese ruido de fondo no hace. La primera: no le devuelve el riego al oído. El pitido aparece cuando a esos vasitos finos les llega poca sangre, y el ruido no toca eso. La segunda: no frena el desgaste del nervio. El nervio auditivo se sigue gastando igual mientras tapás un ruido con otro ruido. La tercera: no te deja descansar. Dormís con algo prendido y el cuerpo nunca baja del todo, así que al otro día estás igual de cansado. Lo que sí hace algo es ir al lugar. El Ginkgo abre la microcirculación del oído interno y la B12 trabaja sobre la mielina del nervio. Y va sublingual: se absorbe apenas toca la mucosa, así que no tiene que pelear con los ácidos de la digestión. Treinta gotas por día, quince a la mañana y quince a la noche.
```

## c3 y c6 · las preguntas del dualcast

> **Las dos van en voz FEMENINA, y los que contestan son hombres.** Es la regla del formato: el
> dualcast **siempre cruza género**, nunca dos voces del mismo. Si las dos son masculinas el
> oyente no sabe quién habla, y en una tanda entera de hombres esto pasa desapercibido al escribir
> y se escucha recién en el video [[dualcast-contraste-de-voz]].

**c3 — voz femenina (40), tono de entrevistadora:**
```
¿Por qué los hombres llegan tan tarde al consultorio? ¿Y en esos diez años qué pasa? ¿Y el audífono no las arregla? ¿Entonces qué las ayuda? ¿Y eso con qué se trabaja? ¿En cuánto se nota? ¿Y si no me hace nada?
```

**c6 — voz femenina (35), tono de escéptica que desafía:**
```
Convenceme de que esto no es lo mismo que poner un ventilador. ¿Y si no me funciona?
```

## c10 · las preguntas y los dos bloques narrados

**Voz femenina (35), tono de quien sale a la calle a preguntar** — mismo motivo: los tres que
contestan son hombres.
```
¿Hace cuánto lo escuchás? ¿Y lo consultaste alguna vez? ¿Y qué hacen para taparlo? Ninguno consultó y los tres lo tapan con ruido. Pero ese zumbido no entra por la oreja: sale de un oído que quedó con poco caudal. Eso se trabaja con Ginkgo sublingual, que destapa esa microcirculación. Son treinta gotas por día, quince a la mañana y quince a la noche.
```

---

## OVERLAYS DE EDICIÓN — capturas que se pegan encima, no se promptean en el avatar

> **Van en la EDICIÓN, nunca en el prompt del avatar** [[texto-en-pantalla-ficha-medida]]: si se
> meten en la imagen del personaje, el motor los deforma al animar.
> **Molde fijo:** entran en el **primer frame** y se van **cuando el avatar termina de decir la
> frase que los cita**. Estáticos, sin animación, **nunca sobre la cara**, dentro del safe zone de
> IG [[overlays-sin-animacion-sin-tapar-caras]].
>
> **La cara se detecta, no se adivina.** `pegar_comentario.py` mide dónde está la cara en el tramo
> visible y manda la tarjeta a la banda libre; `--lateral` es el recurso para cuando el plano es
> tan cerrado que no queda banda [[overlay-cara-se-detecta]].
>
> **Pipeline:** generar la tarjeta → `overlay_comentario.py <captura.jpeg> <card.png> [ancho]`
> (recorta el damero y devuelve el alpha con esquinas redondeadas) → `pegar_comentario.py`.

### ▸ c8 · EL MENSAJE — el overlay más importante de la tanda

> **El creativo entero existe por esta captura.** El original (L2) tiene **2 planos en 34 s**: la
> captura ocupa la pantalla y él reacciona. Va **grande** —~900 px de ancho— y entra desde el
> primer frame hasta que él termina de leerlo, o sea todo el bloque **[EL MENSAJE]**.
> **El texto es exactamente lo que él lee en voz alta.** Si no coincide palabra por palabra, se ve.

`Nanobanana Pro:` `Captura de pantalla de un mensaje directo de Instagram sobre fondo blanco, un solo mensaje recibido: arriba a la izquierda la foto de perfil redonda y chica de un hombre mayor de pelo canoso, al lado el nombre de usuario en negrita «hector.a.62», debajo la burbuja del mensaje recibido en gris muy claro con el texto en negro, y abajo a la izquierda la marca de tiempo «hace 2 h». El texto del mensaje dice: «Lo tengo hace quince años. Nunca lo consulté, me daba cosa ir por un ruido. Y ahora mi mujer me habla y le contesto cualquiera.». Estilo limpio, sin bordes, esquinas redondeadas. texto solo en español, nunca traducir al inglés. no ui.`

### ▸ c5 · LA PREGUNTA — la que dispara la cronología

> Va sobre el bloque **[LA PREGUNTA]** (*«todos me preguntan a los cuántos días arranca a moverse
> esto»*) y se va cuando arranca **[SEMANA UNO]**. Más chica que la del c8 (~700 px): acá la
> captura es el pie, no el protagonista.

`Nanobanana Pro:` `Captura de pantalla de un comentario de Instagram sobre fondo blanco, con la foto de perfil redonda y chica de un hombre de unos cincuenta a la izquierda, el nombre de usuario en gris «ruben.o.54», la marca de tiempo «4 h», el texto del comentario en negro y el botón «Responder» debajo. El texto del comentario dice: «¿A los cuántos días se empieza a notar?». Estilo limpio, sin bordes. texto solo en español, nunca traducir al inglés. no ui.`

### ▸ c10 · CARTEL DE URGENCIA — este NO es una imagen generada

> Es un **cartel de edición**: caja blanca redondeada, letra negra, tamaño 140
> [[title-card-size-140]]. Arriba del centro, estático, todo el creativo.
> **Texto:** «Se lo preguntamos a tres».
> Se hace con el motor de subs, no con Nanobanana — un cartel generado sale con la tipografía
> equivocada y no se puede medir.

### ▸ Los otros ocho no llevan overlay

c1, c2, c3, c4, c6, c7 y c9 no tienen ninguno: el c2 es pizarra (el texto ya está en el pizarrón),
el c3 y el c6 son dualcast (la pregunta es audio, duplicarla en pantalla la subraya de más) y el
resto no cita nada escrito. **Un overlay que no cita algo que se dice es ruido.**


## B-ROLL — la lista aparte

> **Son inserts MUDOS: no llevan imagen declarada de a-roll y no abren ningún bloque.**
> El test es *¿hay lipsync?* — si no lo hay, es b-roll y va acá.
> **Ninguno se repite dentro de una pieza ni contra otra renovación** — al armar el job,
> `banco.py buscar <tema>` y tomar solo los `[sin usar]`.

## Lo que SÍ sale del banco (19 planos · no tienen personas, no rompen continuidad)

`2_MECANISMO/` — el capilar del oído en corte · los glóbulos avanzando · el vaso que se abre · la
cóclea en espiral · el nervio auditivo · la señal subiendo al cerebro · el cerebro recibiéndola.
`4_PRODUCTO/` — el frasco apoyado · el push-in a la etiqueta · el gotero en la mano · la caja
abierta con los frascos · el frasco en la mesita de luz.

## Los 4 clips de hombre reutilizables — uno por pieza, sin mezclarlos

| Clip | Va en | Por qué solo ahí |
|---|---|---|
| `_EXCLUSIVOS/jorge/Man_frustrated_at_noisy_dinner` | **c1** | la mesa con varios hablando |
| `_EXCLUSIVOS/r14-/Man_unable_to_sleep_in` | **c5** | la madrugada sin dormir |
| `_EXCLUSIVOS/roberto/Man_sitting_on_bed` | **c6** | el que se levanta con el ventilador |
| `1_PROBLEMA/SINTOMAS_NIEBLA_FATIGA/Man_with_mental_fatigue` | **c8** | el cansancio de aguantar |

> **Son tres avatares distintos** (`jorge`, `roberto`, `r14-`): si dos entran en la misma pieza, se
> lee como dos personas. Uno por creativo y nada más.

## A GENERAR — el banco no tiene nada de esto

**c1 · las cinco señales** — la mano subiendo el volumen del control remoto · la mesa larga vista
desde su lugar, con varios hablando a la vez · él contestando con un gesto vago · el dormitorio a
oscuras de madrugada · el calendario con años tachados.

**c2 · pizarrón** — **sin b-roll**, son los 5 clips de pizarra + 2 de producto del banco.

**c3 · otorrino** — el audífono solo sobre la mesita del consultorio · la sala de espera vacía ·
la ventana de noche con la ciudad.

**c4 · el asado** — **todo animado 3D**: la mesa larga del patio con una silla vacía · el celular
con las fotos del asado · el oído por dentro en versión 3D animada · el riego que vuelve a correr ·
la mesa completa al atardecer con él sentado.

**c5 · covid** — el barbijo guardado en el fondo de un cajón · el reloj de la mesita a las cuatro
de la mañana · la ventana clareando · el mate de la mañana.

**c6 · convenceme** — el ventilador de pie girando de noche · la radio vieja encendida ·
el audífono en el estuche abierto · la tele a volumen alto en un living a oscuras.

**c7 · faceless** — **~45 planos**, el más rápido de la tanda. Ruido de fondo (ventilador, radio,
tele, aire acondicionado) · el mecanismo (capilar, glóbulos, nervio, mielina) · el producto (frasco,
gotero, sublingual) · el hombre que no descansa.

**c8 · el mensaje** — la captura del comentario (overlay de **edición**, no b-roll) · el celular
sobre el escritorio · casi nada más: el original tiene **2 planos en 34 s**.

**c9 · taller** — el galpón con máquinas andando · las manos abriendo la caja · el frasco saliendo ·
la etiqueta en primer plano · el oído por dentro.

**c10 · vox-pop** — la vereda del barrio · la plaza · la esquina · planos de apoyo de los tres
mientras el VO narra.

---

## Checklist antes de generar — corrido el 2026-08-04, todo en verde

```bash
python qa_prompts_imagen.py guiones/R34-LUNES/mentra-r34-lunes-avatar-bloques.md
python sync_bloques.py      guiones/R34-LUNES/mentra-r34-lunes-10.md
python qa_tanda.py          guiones/R34-LUNES/mentra-r34-lunes-10.md
python qa_cruzado.py        guiones/R34-LUNES/mentra-r34-lunes-10.md
python fonemas.py --md      guiones/R34-LUNES/mentra-r34-lunes-10.md
python variedad.py --md     guiones/R34-LUNES/mentra-r34-lunes-10.md --registro
```

| Gate | Resultado |
|---|---|
| POSE · MIRADA · ENCUADRE · MANOS | **0 de 21** prompts madre incumplen |
| Guión ↔ bloques (drift) | **67 coinciden · 0 difieren · 0 huérfanos** |
| `qa_tanda.py` | **5/5** |
| `qa_cruzado.py` (contra tandas viejas) | **0 frases repetidas** |
| Ritmo (lo que corta: dispersión >20 % dentro de un creativo) | **0** |
| Variedad (base × dinámica × ángulo) | **OK** · 6 bases, 10 dinámicas, 6/10 fuera de talking-head |

> **Sobre el ritmo:** 60 de los 72 bloques quedan por debajo de la guía 105-112 (la mayoría entre
> 90 y 103). Es a propósito y **no corta**: la tanda replica referencias medidas de 3 a 52
> cortes/min, y estirar los bloques con muletillas para llegar al mínimo es justo lo que la regla
> dejó de castigar. Lo que sí importa —que dos bloques del mismo creativo no se escuchen como dos
> personas distintas— da **cero**.
