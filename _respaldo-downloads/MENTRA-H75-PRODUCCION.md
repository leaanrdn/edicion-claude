# MENTRA — H75 · doc de producción

Las **4 piezas** de H75, una tanda **propia** (sin winner por slot, sin referencias) para el público **consciente del problema**: el que ya sabe que tiene el pitido y ya probó taparlo o esperar. Cliente promedio = 45 años. Tanda de **medición del costo de generar en Flow**. Matriz y hooks aprobados por Leandro (12-11).

> Gemelo del PDF `MENTRA-H75-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se hace** — Cuatro formatos distintos y un mecanismo distinto por pieza: **c1** pizarrón con cara, las tres causas (sin b-roll) · **c2** voz en off sobre b-roll mudo, el nervio auditivo (la voz la graba Leandro) · **c3** dualcast con su marido fuera de cuadro y split en el hook, el cortisol · **c4** talking-head con cartel en la camioneta, la circulación del oído.

**Voz y avatares** — c1 profesor 48 (h DANIEL) · c2 sin persona en cuadro, voz de mujer de 45 en ElevenLabs · c3 administrativa 44 (m PATRICIA) con la VO de su marido (hombre ~44, fuera de cuadro) · c4 electricista 50 (h WALTER). Todos los avatares son archivos sueltos de **Downloads/AVATARS**, ninguno repetido, todos «sin canas». Cada madre de a-roll lleva avatar + **productoMentra.png** con el gotero visible; en H75 no hay excepciones.

**Qué cambia** — c1, c3 y c4 son de 6 bloques (~48-50 s, EXCEPCIÓN DECLARADA de largo): el arco Lalanne entra completo y los envíos de a-roll quedan fijos para medir. El split de c3 y el cartel de c4 se arman en **edición**, nunca en el prompt.

**Endcard** — **RECICLADA** de H74 en las cuatro piezas (`[ENDCARD · OFERTA]` = bloque que no se genera): imagen y Push in ya existen; el texto se quema en edición.

**Cuánto se genera** — c1 6 bloques a-roll · c2 8 b-roll · c3 6 bloques + 6 b-roll · c4 6 bloques + 8 b-roll. A-roll Veo 3.1 Lite LP ×2, b-roll ×1. Detalle de envíos: brief de Flow de la tanda.

## LAS 4 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| H75 · c1 | propia | Talking-head · pizarrón con cara, las tres causas | 6 bloques + 0 clips |
| H75 · c2 | propia | Faceless · voz en off sobre b-roll mudo, el nervio auditivo | 0 bloques + 8 clips |
| H75 · c3 | propia | Dualcast · ella + la voz de su marido, split en el hook | 6 bloques + 6 clips |
| H75 · c4 | propia | Talking-head · electricista en la camioneta + cartel | 6 bloques + 8 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano: prompt de imagen (Nanobanana) + prompt de Veo, MUDO.

---

## H75 · c1 · 1 · TALKING-HEAD · PIZARRÓN CON CARA · PROFESOR 48

Tanda propia · pizarrón con cara · **DESPIECE** · ~48 s. · **6 CLIPS**

6 bloques de unos 8,8 s · 1 madres y 4 derivadas

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | Acostumbrarte al pitido está sobrevalorado. El oído interno recibe poca sangre, el nervio se gasta y el estrés lo sube. | Profe en la pizarra (madre 1) |
| 2 | Dolor · 8,9 s | La primera causa es la sangre: por las venitas del oído interno pasa poca, y a las células del sonido les falta lo que necesitan. Así mandan ese pitido. | La sangre (derivada de Profe en la pizarra 1) |
| 3 | Semilla de consecuencia · 8,9 s | La segunda es el nervio auditivo, que se desgasta con el tiempo. Y la tercera, el estrés diario, que le sube el volumen. Si siguen juntas, cada mes se oye más. | Las tres flechas (derivada de Profe en la pizarra 1) |
| 4 | Producto · 9,3 s | Mentra trabaja las tres. Con Ginkgo biloba, la sangre circula mejor por el oído interno; la B12 y la B9 cuidan el nervio, y la Melisa baja el estrés. | Las hojas (derivada de Profe en la pizarra 1) |
| 5 | Prueba social · 8,6 s | Hace dos meses lo uso, con las gotas bajo la lengua, y el pitido ya no es lo que más escucho. Ya lo usan varios profes de mi escuela, y somos cada vez más. | Las hojas (derivada de Profe en la pizarra 1) |
| 6 | Oferta + cta · 8,9 s | Si hace rato que te acompaña el pitido, se puede encarar por las tres causas. Tenés el link abajo, con sesenta días de garantía. | Tres tildes (derivada de Profe en la pizarra 1) |

### Orden de trabajo

#### Paso 1 · madre — Profe en la pizarra (Nanobanana)

_adjuntá: `h DANIEL(36).png` + `productoMentra.png`_ → renombrar «H75c1 ProfePizarra MADRE»

```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 48 años, sin canas, camisa celeste arremangada, de pie en su aula vacía junto a una pizarra blanca grande; con una mano sostiene un frasco de gotero Mentra a la altura del pecho con la etiqueta a cámara y con la otra señala la pizarra, sin marcador ni tiza en ninguna mano. En la pizarra, un dibujo a marcador negro: un oído de perfil grande al centro, con ondas en zigzag en MARCADOR ROJO saliendo de adentro y el rótulo PITIDO arriba. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. mira a cámara, tranquilo. no ui. no blur. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Te lo digo en serio._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Acostumbrarte al pitido está sobrevalorado. El oído interno recibe poca sangre, el nervio se gasta y el estrés lo sube. Te lo digo en serio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Paso 2 · derivada de Profe en la pizarra — La sangre (Nanobanana)

_copia de «H75c1 ProfePizarra MADRE»_ → renombrar «H75c1 Sangre»

```
Sobre «Profe en la pizarra»: misma aula, pizarra, encuadre, luz, el mismo hombre y el mismo frasco. NADA SE REDIBUJA. Se suma SOLO una flecha curva en MARCADOR ROJO que llega al oído desde un manojo de venitas finas dibujadas, con el rótulo POCA SANGRE. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

#### Bloque 2 · Dolor · 8,9 s (Veo 3.1)

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "La primera causa es la sangre: por las venitas del oído interno pasa poca, y a las células del sonido les falta lo que necesitan. Así mandan ese pitido." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. At 'sangre' señalar cartel de atrás. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Paso 3 · derivada de La sangre — Las tres flechas (Nanobanana)

_copia de «H75c1 Sangre»_ → renombrar «H75c1 TresFlechas»

```
Sobre «La sangre»: misma aula, pizarra, encuadre, luz, hombre y frasco. NADA SE REDIBUJA. La flecha de las venitas queda sin rótulo; se suman SOLO dos flechas rojas al oído, rotuladas NERVIO y ESTRÉS. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

#### Bloque 3 · Semilla de consecuencia · 8,9 s (Veo 3.1)

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "La segunda es el nervio auditivo, que se desgasta con el tiempo. Y la tercera, el estrés diario, que le sube el volumen. Si siguen juntas, cada mes se oye más." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Paso 4 · derivada de Las tres flechas — Las hojas (Nanobanana)

_copia de «H75c1 TresFlechas»_ → renombrar «H75c1 Hojas»

```
Sobre «Las tres flechas»: misma aula, pizarra, encuadre, luz, hombre y frasco. NADA SE REDIBUJA. Las flechas quedan sin rótulo; se suman SOLO una hoja de ginkgo y una de melisa en MARCADOR VERDE, rotulada GINKGO. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

#### Bloque 4 · Producto · 9,3 s (Veo 3.1)

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Mentra trabaja las tres. Con Ginkgo biloba, la sangre circula mejor por el oído interno; la B12 y la B9 cuidan el nervio, y la Melisa baja el estrés." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 5 · Prueba social · 8,6 s (Veo 3.1)

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Hace dos meses lo uso, con las gotas bajo la lengua, y el pitido ya no es lo que más escucho. Ya lo usan varios profes de mi escuela, y somos cada vez más." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Paso 5 · derivada de Profe en la pizarra — Tres tildes (Nanobanana)

_copia de «H75c1 ProfePizarra MADRE»_ → renombrar «H75c1 TresTildes»

```
Sobre «Profe en la pizarra»: misma aula, encuadre, luz, el mismo hombre y el mismo frasco. La pizarra ahora está borrada y tiene un DIBUJO nuevo: tres tildes grandes en MARCADOR VERDE, una debajo de la otra, SIN NINGUNA LETRA ni número. no ui. no blur.
```

#### Bloque 6 · Oferta + cta · 8,9 s (Veo 3.1)

_relleno (se corta al editar): Escuchá bien lo que te digo._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Si hace rato que te acompaña el pitido, se puede encarar por las tres causas. Tenés el link abajo, con sesenta días de garantía. Escuchá bien lo que te digo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

### EN EDICIÓN

- **[ENDCARD · OFERTA]** no se genera: se recicla la endcard de H74 (imagen y Push in ya generados, no se genera): titular «Bajale el volumen al pitido.» · ✅ 60 días de garantía · ✅ Envío gratis · ✅ 3 cuotas sin interés · barra «Tocá el botón de MÁS INFORMACIÓN». · guión: «Cierra la endcard.»

---

## H75 · c2 · 2 · FACELESS · VO SOBRE B-ROLL

Tanda propia · voz sobre b-roll mudo · **MONO-TEMA** · ~46 s. · **8 CLIPS + VO**

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 140 palabras · ≈ 44-54 s · termina en «Después, la endcard de la tanda anterior.»

```
Esto es para vos, si ya te resignaste al pitido. El nervio auditivo se gasta, y ese desgaste se puede acompañar.

Una noche más con el mismo ruido, y vos ya ni lo discutís. Pero el nervio que manda el sonido al cerebro trabaja sin pausa, y con los años se va desgastando.

Cuando ese nervio se gasta, el sonido llega al cerebro con fallas, y suenan como un pitido. La mielina, la capa que lo protege, se va afinando.

Mentra lleva vitamina B12 y B9, que ayudan a regenerar esa capa del nervio, y selenio, que protege las células. Las gotas van bajo la lengua.

Resignarte no le da al nervio lo que le falta. Y el pitido puede pasar a segundo plano. Tenés el link abajo, con sesenta días de garantía.

Después, la endcard de la tanda anterior.
```

**Al bajar el audio:** tiene que durar ≈ 44-54 s y terminar en «Después, la endcard de la tanda anterior.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 8

**B-ROLL 1 · la oreja sobre la almohada, el reloj marca 3:12 · HOOK · Esto es para vos, si **ya te resignaste al pitido**.**

_adjuntá: nada (sólo texto)_ → renombrar «H75c2 B1»
Nanobanana:
```
ugc, iphone shot. Primer plano de la oreja de una mujer acostada de espaldas a cámara sobre una almohada blanca, de noche, cara fuera de cuadro; en la mesita, un reloj digital desenfocado con los números 3:12.
```
Veo:
```
Static shot. The ear rests on the pillow while the digital clock numbers glow softly in the background. No dialogue.
```

**B-ROLL 2 · el nervio auditivo con un tramo gastado · HOOK · El nervio auditivo se gasta**, y ese desgaste se puede acompañar.**

_adjuntá: nada (sólo texto)_ → renombrar «H75c2 B2»
Nanobanana:
```
Render 3d: un corte del nervio auditivo como un cordón claro que baja del oído interno hacia el cerebro, con un tramo gris y adelgazado en el medio y el resto encendido, fondo oscuro. no text.
```
Veo:
```
Push in. The camera moves along the cord toward the thinned gray stretch. No dialogue.
```

**B-ROLL 3 · la mano sobre la oreja, sobre la sábana · DOLOR · Una noche más con el mismo ruido**, y vos ya ni lo discutís. · ■ DERIVADA de B-ROLL 1**

_copia de «H75c2 B1»_ → renombrar «H75c2 B3»
Nanobanana:
```
Sobre «B-ROLL 1»: mismo dormitorio, almohada, reloj y luz de velador. Ahora una mano de mujer se apoya sobre la oreja, con la cara fuera de cuadro.
```
Veo:
```
Static shot. The hand presses gently over the ear and stays there while the clock glows behind. No dialogue.
```

**B-ROLL 4 · el nervio que sube del oído al cerebro · DOLOR · Pero **el nervio que manda el sonido al cerebro** trabaja sin pausa, y con los años se va desgastando.**

_adjuntá: nada (sólo texto)_ → renombrar «H75c2 B4»
Nanobanana:
```
Render 3d cinematográfico, fondo en penumbra y dorado: un cordón nervioso fino que sube desde el oído interno hasta la silueta de un cerebro, pulsando con una luz suave. plano medio. nadie en cuadro. Sin texto.
```
Veo:
```
Travelling lateral. The camera glides along the nerve cord as a soft golden pulse travels up toward the brain. No dialogue.
```

**B-ROLL 5 · la capa del nervio que se afina · POR QUÉ · La mielina, la capa que lo protege**, se va afinando.**

_adjuntá: nada (sólo texto)_ → renombrar «H75c2 B5»
Nanobanana:
```
Render 3d: corte transversal de un nervio con su capa protectora alrededor, gruesa en un extremo y afinada y partida en un tramo, fondo oscuro. no text.
```
Veo:
```
Push in. The camera approaches the thinned part of the protective layer as it flickers. No dialogue.
```

**B-ROLL 6 · el frasco Mentra sobre la mesita de luz · PRODUCTO · Mentra lleva vitamina B12 y B9**, que ayudan a regenerar esa capa del nervio, y selenio, que protege las células. · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_adjuntá: `productoMentra.png`_ → renombrar «H75c2 B6»
Nanobanana:
```
ugc, iphone shot. Close-up de un frasco de gotero Mentra apoyado en la mesita de luz, llenando medio cuadro, único en foco; detrás, el velador encendido y la almohada desenfocados. nadie en cuadro. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```
Veo:
```
Push in. The Mentra dropper bottle stays still on the nightstand while the lamp glows warmly behind it. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 7 · las gotas bajo la lengua · PRODUCTO · Las gotas van bajo la lengua**.**

_adjuntá: nada (sólo texto)_ → renombrar «H75c2 B7»
Nanobanana:
```
Render 3d: vista frontal del piso de la boca con la lengua levantada y gotas rosas que se absorben en el tejido de abajo y entran a un vaso fino, fondo oscuro. no text.
```
Veo:
```
Push in. Pink droplets slowly soak into the tissue under the tongue and enter a thin vessel. No dialogue.
```

**B-ROLL 8 · el dormitorio al amanecer, la cama vacía · CIERRE · OFERTA · Y **el pitido puede pasar a segundo plano**. · ■ DERIVADA de B-ROLL 1**

_copia de «H75c2 B1»_ → renombrar «H75c2 B8»
Nanobanana:
```
Sobre «B-ROLL 1»: mismo dormitorio de la pieza, ahora de mañana con la luz del sol entrando por la ventana sobre la cama deshecha y la almohada. nadie en cuadro. no text.
```
Veo:
```
Static shot. Morning sunlight slowly spreads across the unmade bed. No dialogue.
```

---

## H75 · c3 · 3 · DUALCAST · QA · ADMINISTRATIVA 44

Tanda propia · dualcast Q&A · **CONFESIONAL** · ~50 s. · **6 CLIPS**

6 bloques de unos 8,7 s · 1 madres y 0 derivadas

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | hombre argentino de 44 años(no-lipsync) "¿Otra noche en vela con el pitido?" mujer argentina de 44 años(perfect lipsync): "Lo que me hubiera gustado saber al principio: el estrés de no dormir sube el cortisol, y eso lo agranda. | Ella en la cama (madre 1) |
| 2 | Dolor · 8,6 s | hombre argentino de 44 años(no-lipsync): "¿No será el cansancio nomás?" mujer argentina de 44 años(perfect lipsync): "Eso pensaba yo. Pero me acostaba con el día entero encima, y cuanto más tardaba en dormirme, más fuerte lo escuchaba. | Ella en la cama (madre 1) |
| 3 | Semilla de consecuencia · 9,1 s | mujer argentina de 44 años(perfect lipsync): "Ahí entendí qué pasaba. El cortisol, la hormona del estrés, se queda alto al acostarte y hace sonar más fuerte el pitido. Con el oído sensible, se nota enseguida. | Ella en la cama (madre 1) |
| 4 | Producto · 8,6 s | hombre argentino de 44 años(no-lipsync): "¿Y qué te cambió?" mujer argentina de 44 años(perfect lipsync): "Mentra. Tiene Melisa, que ayuda a bajar ese cortisol, y Ginkgo biloba, que suma circulación al oído. Me pongo las gotas bajo la lengua. | Ella en la cama (madre 1) |
| 5 | Prueba social · 8,8 s | hombre argentino de 44 años(no-lipsync): "¿Y ahora cómo dormís?" mujer argentina de 44 años(perfect lipsync): "Al mes y medio lo notaba más bajo, y me duermo enseguida aunque el día sea un lío. En la oficina ya lo usan varias, y somos cada vez más. | Ella en la cama (madre 1) |
| 6 | Oferta + cta · 8,4 s | mujer argentina de 44 años(perfect lipsync): "Si te acostás con el pitido y la cabeza a mil, se puede bajar de a poco. Tenés el link abajo, con sesenta días de garantía. | Ella en la cama (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Ella en la cama (Nanobanana)

_adjuntá: `m PATRICIA(22).png` + `productoMentra.png`_ → renombrar «H75c3 EllaCama MADRE»

```
ugc, iphone shot. MISMA mujer de la foto adjunta PERO de 44 años, sin canas, buzo gris, sentada en su cama de noche, sostiene frasco de gotero Mentra al pecho, etiqueta a cámara. mira a cámara, cansada. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Tal cual._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: hombre argentino de 44 años(no-lipsync) DICE: "¿Otra noche en vela con el pitido?" mujer argentina de 44 años(perfect lipsync): "Lo que me hubiera gustado saber al principio: el estrés de no dormir sube el cortisol, y eso lo agranda. Tal cual." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 44 NO-TALKING NO-LIPSYNC just desde '¿Otra noche' hasta 'pitido?'. FEMALE 44 TALKING just desde 'Lo que' hasta 'agranda.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. MALE 44 NO-LIPSYNC
```

#### Bloque 2 · Dolor · 8,6 s (Veo 3.1)

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: hombre argentino de 44 años(no-lipsync): "¿No será el cansancio nomás?" mujer argentina de 44 años(perfect lipsync): "Eso pensaba yo. Pero me acostaba con el día entero encima, y cuanto más tardaba en dormirme, más fuerte lo escuchaba." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 44 NO-TALKING NO-LIPSYNC just desde '¿No será' hasta 'nomás?'. FEMALE 44 TALKING just desde 'Eso pensaba' hasta 'escuchaba.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. MALE 44 NO-LIPSYNC
```

#### Bloque 3 · Semilla de consecuencia · 9,1 s (Veo 3.1)

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: mujer argentina de 44 años(perfect lipsync): "Ahí entendí qué pasaba. El cortisol, la hormona del estrés, se queda alto al acostarte y hace sonar más fuerte el pitido. Con el oído sensible, se nota enseguida." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 4 · Producto · 8,6 s (Veo 3.1)

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: hombre argentino de 44 años(no-lipsync): "¿Y qué te cambió?" mujer argentina de 44 años(perfect lipsync): "Mentra. Tiene Melisa, que ayuda a bajar ese cortisol, y Ginkgo biloba, que suma circulación al oído. Me pongo las gotas bajo la lengua." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 44 NO-TALKING NO-LIPSYNC just desde '¿Y qué' hasta 'cambió?'. FEMALE 44 TALKING just desde 'Mentra. Tiene' hasta 'lengua.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. MALE 44 NO-LIPSYNC
```

#### Bloque 5 · Prueba social · 8,8 s (Veo 3.1)

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: hombre argentino de 44 años(no-lipsync): "¿Y ahora cómo dormís?" mujer argentina de 44 años(perfect lipsync): "Al mes y medio lo notaba más bajo, y me duermo enseguida aunque el día sea un lío. En la oficina ya lo usan varias, y somos cada vez más." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 44 NO-TALKING NO-LIPSYNC just desde '¿Y ahora' hasta 'dormís?'. FEMALE 44 TALKING just desde 'Al mes' hasta 'más.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. MALE 44 NO-LIPSYNC
```

#### Bloque 6 · Oferta + cta · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Te lo cuento tal cual es._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: mujer argentina de 44 años(perfect lipsync): "Si te acostás con el pitido y la cabeza a mil, se puede bajar de a poco. Tenés el link abajo, con sesenta días de garantía. Te lo cuento tal cual es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

### EN EDICIÓN

- **[HOOK]** SPLIT 50/50: arriba el reloj de la mesita con las 3:12 (b-roll c3-B01), abajo el a-roll de ella en la cama. Se abre a full al terminar el bloque.
- **[ENDCARD · OFERTA]** no se genera: se recicla la endcard de H74 (imagen y Push in ya generados, no se genera): titular «Bajale el volumen al pitido.» · ✅ 60 días de garantía · ✅ Envío gratis · ✅ 3 cuotas sin interés · barra «Tocá el botón de MÁS INFORMACIÓN». · guión: «Y la endcard que ya existe.»

### B-ROLL A GENERAR · 6

**B-ROLL 1 · el reloj de la mesita de luz marca 3:12 · va en el BLOQUE 1 · ¿**Otra noche en vela con el pitido**?**

_adjuntá: la imagen «H75c3 EllaCama MADRE»_ → renombrar «H75c3 B1»
Nanobanana:
```
ugc, iphone shot. Close-up de un reloj digital sobre la mesita de luz de un dormitorio de noche con los números 3:12 encendidos, el velador apagado y la cama desenfocada detrás. nadie en cuadro.
```
Veo:
```
Static shot. The digital clock glows on the nightstand while the dark bedroom stays still. No dialogue.
```

**B-ROLL 2 · ella acostada con la mano sobre la oreja · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll**

_adjuntá: la imagen «H75c3 EllaCama MADRE»_ → renombrar «H75c3 B2»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta PERO de 44 años, sin canas, buzo gris, acostada de costado en la cama del mismo dormitorio, ojos abiertos y mano sobre la oreja; no mira a cámara, agobiada.
```
Veo:
```
Handheld shot. She covers her ear with her hand and stares at the ceiling, then turns over. Mouth closed. No dialogue.
```

**B-ROLL 3 · el oído interno rodeado de cortisol · va en el BLOQUE 3 · El cortisol, la hormona del estrés**, se queda alto al acostarte y hace sonar más fuerte el pitido.**

_adjuntá: nada (sólo texto)_ → renombrar «H75c3 B3»
Nanobanana:
```
Render 3d: un corte del oído interno con la zona auditiva en un tono suave y, rodeándola, partículas naranjas que se acumulan y la hacen brillar más fuerte, fondo oscuro. no text.
```
Veo:
```
Push in. Orange particles gather around the inner ear zone and it glows brighter. No dialogue.
```

**B-ROLL 4 · las gotas bajo la lengua · va en el BLOQUE 4**

_adjuntá: nada (sólo texto)_ → renombrar «H75c3 B4»
Nanobanana:
```
Render 3d: corte lateral de la boca con la lengua y, debajo, gotas rosas que se esparcen por la mucosa y siguen hacia un hilo de luz que sale hacia afuera, fondo oscuro. no text.
```
Veo:
```
Push in. Pink droplets spread under the tongue and a thin thread of light travels away. No dialogue.
```

**B-ROLL 5 · ella en su escritorio de la oficina · va en el BLOQUE 5 · ■ MISMA PERSONA que el a-roll**

_adjuntá: `m PATRICIA(22).png`_ → renombrar «H75c3 B5»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta PERO de 44 años, sin canas, blusa clara, sentada en su escritorio de una oficina luminosa de día, con una taza en la mano; mira a cámara, aliviada.
```
Veo:
```
Handheld shot. She takes a sip from the mug and smiles slightly at the camera. Mouth closed. No dialogue.
```

**B-ROLL 6 · el frasco Mentra en la mesita con el velador · va en el BLOQUE 6 · Tenés el link abajo**, con sesenta días de garantía. · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_adjuntá: `productoMentra.png`_ → renombrar «H75c3 B6»
Nanobanana:
```
ugc, iphone shot. Close-up de un frasco de gotero Mentra sobre la mesita de luz, llenando medio cuadro, único en foco; detrás, el velador encendido y la cama desenfocados. nadie en cuadro. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```
Veo:
```
Push in. The Mentra dropper bottle stays still on the nightstand while the lamp glows warmly behind it. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

---

## H75 · c4 · 4 · TALKING-HEAD · cartel · ELECTRICISTA 50

Tanda propia · talking-head + cartel · **DEMOSTRATIVA** · ~50 s. · **6 CLIPS**

6 bloques de unos 8,7 s · 1 madres y 0 derivadas

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | El error con el pitido: esperar a que se vaya solo. Por el oído interno pasa poca sangre, y eso no se arregla esperando. | Electricista en la camioneta (madre 1) |
| 2 | Dolor · 8,6 s | Yo esperé años. Pasaba el día en las obras con el pitido, y a la noche, en la camioneta, seguía igual. Creía que el oído se iba a acostumbrar, y nunca pasó. | Electricista en la camioneta (madre 1) |
| 3 | Semilla de consecuencia · 8,7 s | Por esas venitas pasa poca sangre, y a las células del oído interno les falta lo que necesitan. Cada año que esperaba, esa zona seguía igual de corta. | Electricista en la camioneta (madre 1) |
| 4 | Producto · 9,4 s | Hace falta que le llegue más a esa zona. Mentra lleva Ginkgo biloba, que mejora la circulación del oído. Así se usa: gotero abajo de la lengua, unos segundos y a seguir. | Electricista en la camioneta (madre 1) |
| 5 | Prueba social · 8,4 s | Al mes y medio el pitido había bajado. En las obras ya lo usan varios compañeros, y los que esperaban a que se les pase hoy ya no esperan, igual que yo. | Electricista en la camioneta (madre 1) |
| 6 | Oferta + cta · 8,4 s | Si venís esperando que se vaya solo, probalo. Tenés el link abajo, con sesenta días de garantía. | Electricista en la camioneta (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Electricista en la camioneta (Nanobanana)

_adjuntá: `h WALTER.jpeg` + `productoMentra.png`_ → renombrar «H75c4 ElectricistaCamioneta MADRE»

```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 50 años, sin canas, campera azul, sentado al volante de su camioneta de noche, sostiene frasco de gotero Mentra al pecho, etiqueta a cámara. mira a cámara, cansado. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es más común de lo que parece._

```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "El error con el pitido: esperar a que se vaya solo. Por el oído interno pasa poca sangre, y eso no se arregla esperando. Es más común de lo que parece." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 2 · Dolor · 8,6 s (Veo 3.1)

```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Yo esperé años. Pasaba el día en las obras con el pitido, y a la noche, en la camioneta, seguía igual. Creía que el oído se iba a acostumbrar, y nunca pasó." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 3 · Semilla de consecuencia · 8,7 s (Veo 3.1)

```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Por esas venitas pasa poca sangre, y a las células del oído interno les falta lo que necesitan. Cada año que esperaba, esa zona seguía igual de corta." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 4 · Producto · 9,4 s (Veo 3.1)

```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Hace falta que le llegue más a esa zona. Mentra lleva Ginkgo biloba, que mejora la circulación del oído. Así se usa: gotero abajo de la lengua, unos segundos y a seguir." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 5 · Prueba social · 8,4 s (Veo 3.1)

```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Al mes y medio el pitido había bajado. En las obras ya lo usan varios compañeros, y los que esperaban a que se les pase hoy ya no esperan, igual que yo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 6 · Oferta + cta · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Tal cual._

```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Si venís esperando que se vaya solo, probalo. Tenés el link abajo, con sesenta días de garantía. Esto lo tendría que saber todo el mundo. Tal cual." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

### EN EDICIÓN

- **[ENDCARD · OFERTA]** no se genera: se recicla la endcard de H74 (imagen y Push in ya generados, no se genera): titular «Bajale el volumen al pitido.» · ✅ 60 días de garantía · ✅ Envío gratis · ✅ 3 cuotas sin interés · barra «Tocá el botón de MÁS INFORMACIÓN». · guión: «Remata con la endcard reciclada.»

### B-ROLL A GENERAR · 8

**B-ROLL 1 · sus manos sobre el volante de la camioneta, de noche · va en el BLOQUE 1 · El error con el pitido: **esperar a que se vaya solo**.**

_adjuntá: la imagen «H75c4 ElectricistaCamioneta MADRE»_ → renombrar «H75c4 B1»
Nanobanana:
```
ugc, iphone shot. Close-up de manos apoyadas sobre el volante de una camioneta de noche, con la luz del techo prendida y un tablero apagado detrás; sólo las manos en cuadro. no text.
```
Veo:
```
Handheld shot. His fingers tap slowly on the steering wheel, then stop. No dialogue.
```

**B-ROLL 2 · las venitas del oído interno con poca sangre · va en el BLOQUE 1 · Por el oído interno pasa poca sangre**, y eso no se arregla esperando.**

_adjuntá: nada (sólo texto)_ → renombrar «H75c4 B2»
Nanobanana:
```
Render 3d cinematográfico, fondo en penumbra y dorado: un manojo flotando de venitas finísimas que se angostan hacia un sector diminuto del oído interno, con esa zona apagada en gris. plano cerrado. nadie en cuadro. Sin texto.
```
Veo:
```
Push in. The camera moves slowly toward the dim gray zone while the golden particles thin out. No dialogue.
```

**B-ROLL 3 · él en la obra con el casco, tocándose la oreja · va en el BLOQUE 2 · Pasaba el día en las obras con el pitido**, y a la noche, en la camioneta, seguía igual. · ■ MISMA PERSONA que el a-roll**

_adjuntá: `h WALTER.jpeg`_ → renombrar «H75c4 B3»
Nanobanana:
```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 50 años, sin canas, casco blanco y chaleco naranja, de pie en una obra de día, tocándose la oreja con un dedo; mira a cámara, incómodo.
```
Veo:
```
Handheld shot. He touches his ear with two fingers and winces slightly, standing on the building site. Mouth closed. No dialogue.
```

**B-ROLL 4 · las células del oído interno, algunas apagadas · va en el BLOQUE 3 · Por esas venitas pasa poca sangre, y a **las células del oído interno** les falta lo que necesitan.**

_adjuntá: nada (sólo texto)_ → renombrar «H75c4 B4»
Nanobanana:
```
Render 3d: un campo de células ciliadas del oído interno, la mayoría encendidas en un tono suave y un grupo en el centro apagado en gris, fondo oscuro. no text.
```
Veo:
```
Push in. The camera approaches the dim gray cells as the lit ones flicker around them. No dialogue.
```

**B-ROLL 5 · el frasco Mentra en su mano · va en el BLOQUE 4 · Mentra lleva Ginkgo biloba**, que mejora la circulación del oído. · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_adjuntá: `productoMentra.png`_ → renombrar «H75c4 B5»
Nanobanana:
```
ugc, iphone shot. Close-up de la mano de un hombre sosteniendo un frasco de gotero Mentra a la altura del pecho, llenando medio cuadro; detrás, una camioneta de noche desenfocada. sólo la mano en cuadro. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```
Veo:
```
Handheld shot. The hand turns the Mentra bottle slowly toward the camera. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 6 · las gotas bajo la lengua · va en el BLOQUE 4 · Así se usa: **gotero abajo de la lengua**, unos segundos y a seguir.**

_adjuntá: nada (sólo texto)_ → renombrar «H75c4 B6»
Nanobanana:
```
Render 3d: corte de la boca con la lengua levantada y gotas rosas que se absorben bajo la lengua y se meten en una venita fina que sigue hacia arriba, fondo oscuro. no text.
```
Veo:
```
Push in. Pink drops sink under the tongue and travel up a thin vessel. No dialogue.
```

**B-ROLL 7 · él cierra el frasco y lo guarda en la campera · va en el BLOQUE 4 · Así se usa: gotero abajo de la lengua, **unos segundos y a seguir**. · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_adjuntá: la imagen «H75c4 ElectricistaCamioneta MADRE» + `productoMentra.png`_ → renombrar «H75c4 B7»
Nanobanana:
```
ugc, iphone shot. Close-up de manos apoyadas sobre un frasco de gotero Mentra, enroscándole la tapa, dentro de una camioneta de noche con la luz del techo prendida; sólo las manos en cuadro. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```
Veo:
```
Handheld shot. His hands screw the cap on the dropper bottle and slip it into the jacket pocket. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 8 · él camina por la obra de mañana, aliviado · va en el BLOQUE 5 · En las obras ya lo usan varios compañeros**, y los que esperaban a que se les pase hoy ya no esperan, igual que yo. · ■ MISMA PERSONA que el a-roll**

_adjuntá: `h WALTER.jpeg`_ → renombrar «H75c4 B8»
Nanobanana:
```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 50 años, sin canas, casco blanco en la mano y chaleco naranja, caminando por una obra en construcción de mañana, con el sol de frente; mira a cámara, aliviado.
```
Veo:
```
Handheld shot. He walks across the building site with the helmet in his hand and nods at the camera. Mouth closed. No dialogue.
```

