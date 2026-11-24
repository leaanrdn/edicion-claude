# EMMA — H79 · doc de producción

Las **9 réplicas** de EMMA (cápsulas digestivas): cada pieza calca plano a plano un anuncio winner de otra marca (GLOV y otras), con el producto, el texto y la voz de Emma.

> Gemelo del PDF `EMMA-H79-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — Plano a plano de cada referencia: formato, encuadres, acting, cortes y b-roll. Cada plano de la referencia tiene su prompt.

**Voz** — Rioplatense. A-roll con Veo 3.1 en bloques de 8 s (c1, c2, c3, c5, c7, c8); voz en off sobre b-roll (c4, c6, c9).

**Producto** — Frasco blanco de cápsulas Emma: adjuntar Downloads/AVATARS/productoEmma.png en todo prompt que lo muestre (la etiqueta tal cual la foto).

**Qué cambia** — El producto, los ingredientes (los 6 de la tienda) y el CTA (sin país ni precios). Subtítulo de glov1 sólo en su réplica (c6).

## LAS 9 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| H79 · c1 | 1316544467060016 | Entrevista a médica que puntúa | 12 bloques + 11 clips |
| H79 · c2 | 1869709217338175 | Selfie en el auto + b-roll | 10 bloques + 27 clips |
| H79 · c3 | 2306815480144603 | Testimonio de pareja | 7 bloques + 9 clips |
| H79 · c4 | 3161639687376451 | Pizarrón, sólo manos | 0 bloques + 10 clips |
| H79 · c5 | 4387458088184818 | Vocera + 3D por dentro | 12 bloques + 16 clips |
| H79 · c6 | glov1 | Voz en off sobre montaje UGC + 3D | 0 bloques + 32 clips |
| H79 · c7 | glov2 | Animación 3D: personajes que hablan | 14 bloques + 1 clips |
| H79 · c8 | ref-aqo1l | Falso pódcast de dos amigas | 16 bloques + 0 clips |
| H79 · c9 | ref-aqp2 | Línea de tiempo con voz en off + 3D | 0 bloques + 48 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## H79 · c1 · 1 · de 1316544467060016 — Doctora puntúa del 1 al 10 · NIVEL SOLUCIÓN (Entrevista a médica)

Referencia **1316544467060016** · Solución. · **12 CLIPS**

12 bloques de unos 8,6 s · 1 madres y 1 derivadas · referencia 1316544467060016, nivel solución

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/1316544467060016.jpg`_ — 1316544467060016 @ 33,0 s · persona habla a cámara · sentado · frente · mujer (plano 8, 31,0-35,0 s): es nuestro a-roll.

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 9,2 s | mujer argentina de 35 años(no-lipsync) "Doctora, le nombro lo que toman las mujeres para la panza inflada y usted le pone una nota del uno al diez." mujer argentina de 52 años(perfect lipsync): "Dale, pero te adelanto que casi ninguno funciona. | Medica (madre 1) |
| 2 | Dolor 1/4 · 8,4 s | mujer argentina de 35 años(no-lipsync): "El té de manzanilla." mujer argentina de 52 años(perfect lipsync): "Un dos. Te calma la panza un rato y listo. Es un parche. Se pasa el efecto y volvés a estar inflada. | Medica (madre 1) |
| 3 | Dolor 2/4 · 8,4 s | mujer argentina de 35 años(no-lipsync): "Los laxantes de farmacia." mujer argentina de 52 años(perfect lipsync): "Un uno. Ni te ayudan de verdad. Eso te vacía a la fuerza, no te ordena la digestión. | Medica (madre 1) |
| 4 | Dolor 3/4 · 8,4 s | mujer argentina de 52 años(perfect lipsync): "Te lo venden para todo y no es para esto." mujer argentina de 35 años(no-lipsync): "¿Y los probióticos que venden por internet?" mujer argentina de 52 años(perfect lipsync): "Un tres. | Medica (madre 1) |
| 5 | Dolor 4/4 · 8,6 s | Ahí la idea sirve, las bacterias buenas importan, pero te traen bacterias y no les dan de comer a las tuyas. Es un concepto correcto mal aplicado. | Medica (madre 1) |
| 6 | Semilla de consecuencia 1/3 · 8,6 s | mujer argentina de 35 años(no-lipsync): "¿Y entonces qué sirve?" mujer argentina de 52 años(perfect lipsync): "Escuchame, desinflarte es que tu digestión avance en vez de quedarse trabada, nada más. | Medica (madre 1) |
| 7 | Semilla de consecuencia 2/3 · 8,6 s | mujer argentina de 52 años(perfect lipsync): "Y cuando la flora de tu intestino se desequilibra, lo que comés se queda ahí y fermenta." mujer argentina de 35 años(no-lipsync): "Claro, entiendo. | Medica (madre 1) |
| 8 | Semilla de consecuencia 3/3 · 8,4 s | mujer argentina de 52 años(perfect lipsync): "Por más sano que comas, si tu flora no está en equilibrio, no pasa nada." mujer argentina de 35 años(no-lipsync): "¿Y hay alguno que lo haga bien?" mujer argentina de 52 años(perfect lipsync): "Uno solo, y le pongo un diez. Emma. | Medica (madre 1) |
| 9 | Producto 1/2 · 8,9 s | Porque tiene seis ingredientes que trabajan juntos. La raíz de achicoria es fibra prebiótica, que alimenta a las bacterias buenas de tu intestino. | Medicafrasco (derivada de Medica 1) |
| 10 | Producto 2/2 · 8,4 s | mujer argentina de 35 años(no-lipsync): "¿Y qué más tiene?" mujer argentina de 52 años(perfect lipsync): "El anís estrellado ayuda a aliviar los gases. Y la berberina apoya el equilibrio de tu digestión. | Medicafrasco (derivada de Medica 1) |
| 11 | Prueba social · 8,4 s | mujer argentina de 35 años(no-lipsync): "¿Qué pasa a la semana?" mujer argentina de 52 años(perfect lipsync): "A la semana ya te sentís más liviana." mujer argentina de 35 años(no-lipsync): "¿Y después?" mujer argentina de 52 años(perfect lipsync): "A las dos semanas comés y no te inflás como antes. | Medicafrasco (derivada de Medica 1) |
| 12 | Oferta · 8,9 s | Y al mes ya vas al baño con regularidad. Diez de diez, sin dudarlo. Abajo, en el link, lo tenés en dos por uno, con envío gratis y sesenta días de garantía. | Medicafrasco (derivada de Medica 1) |

### Orden de trabajo

#### Paso 1 · madre — Medica (Nanobanana)

_adjuntá: `m (63).png`_ → renombrar «H79c1 Medica MADRE»

```
ugc, iphone shot. MISMA mujer de la foto adjunta, médica argentina de 52 años, guardapolvo blanco, sentada en su consultorio luminoso con biblioteca detrás, plano medio, mira a cámara, asiente con media sonrisa, serena. no text.
```

#### Bloque 1 · Hook · 9,2 s (Veo 3.1)

```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 35 años(no-lipsync) DICE: "Doctora, le nombro lo que toman las mujeres para la panza inflada y usted le pone una nota del uno al diez." mujer argentina de 52 años(perfect lipsync): "Dale, pero te adelanto que casi ninguno funciona." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 35 NO-TALKING NO-LIPSYNC just desde 'Doctora, le' hasta 'diez.'. FEMALE 52 TALKING just desde 'Dale, pero' hasta 'funciona.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. FEMALE 35 NO-LIPSYNC
```

#### Bloque 2 · Dolor 1/4 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Mirá lo que te estoy diciendo._

```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 35 años(no-lipsync): "El té de manzanilla." mujer argentina de 52 años(perfect lipsync): "Un dos. Te calma la panza un rato y listo. Es un parche. Se pasa el efecto y volvés a estar inflada. Mirá lo que te estoy diciendo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 35 NO-TALKING NO-LIPSYNC just desde 'El té' hasta 'manzanilla.'. FEMALE 52 TALKING just desde 'Un dos.' hasta 'inflada.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. FEMALE 35 NO-LIPSYNC
```

#### Bloque 3 · Dolor 2/4 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica._

```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 35 años(no-lipsync): "Los laxantes de farmacia." mujer argentina de 52 años(perfect lipsync): "Un uno. Ni te ayudan de verdad. Eso te vacía a la fuerza, no te ordena la digestión. Es algo que casi nadie te explica." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 35 NO-TALKING NO-LIPSYNC just desde 'Los laxantes' hasta 'farmacia.'. FEMALE 52 TALKING just desde 'Un uno.' hasta 'digestión.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. FEMALE 35 NO-LIPSYNC
```

#### Bloque 4 · Dolor 3/4 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Ojo con esto._

```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 52 años(perfect lipsync): "Te lo venden para todo y no es para esto." mujer argentina de 35 años(no-lipsync): "¿Y los probióticos que venden por internet?" mujer argentina de 52 años(perfect lipsync): "Un tres. Esto lo tendría que saber todo el mundo. Ojo con esto." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 52 TALKING just desde 'Te lo' hasta 'esto.'. FEMALE 35 NO-TALKING NO-LIPSYNC just desde '¿Y los' hasta 'internet?'. FEMALE 52 TALKING just desde 'Un tres.' hasta 'tres.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. FEMALE 35 NO-LIPSYNC
```

#### Bloque 5 · Dolor 4/4 · 8,6 s (Veo 3.1)

```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "A: Ahí la idea sirve, las bacterias buenas importan, pero te traen bacterias y no les dan de comer a las tuyas. Es un concepto correcto mal aplicado." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Semilla de consecuencia 1/3 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Es una de esas cosas que conviene saber._

```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 35 años(no-lipsync): "¿Y entonces qué sirve?" mujer argentina de 52 años(perfect lipsync): "Escuchame, desinflarte es que tu digestión avance en vez de quedarse trabada, nada más. Es una de esas cosas que conviene saber." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 35 NO-TALKING NO-LIPSYNC just desde '¿Y entonces' hasta 'sirve?'. FEMALE 52 TALKING just desde 'Escuchame, desinflarte' hasta 'más.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. FEMALE 35 NO-LIPSYNC
```

#### Bloque 7 · Semilla de consecuencia 2/3 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Y te lo digo con conocimiento de causa. Así es._

```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 52 años(perfect lipsync): "Y cuando la flora de tu intestino se desequilibra, lo que comés se queda ahí y fermenta." mujer argentina de 35 años(no-lipsync): "Claro, entiendo. Y te lo digo con conocimiento de causa. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 52 TALKING just desde 'Y cuando' hasta 'fermenta.'. FEMALE 35 NO-TALKING NO-LIPSYNC just desde 'Claro, entiendo.' hasta 'entiendo.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. FEMALE 35 NO-LIPSYNC
```

#### Bloque 8 · Semilla de consecuencia 3/3 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es un punto clave._

```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: mujer argentina de 52 años(perfect lipsync): "Por más sano que comas, si tu flora no está en equilibrio, no pasa nada." mujer argentina de 35 años(no-lipsync): "¿Y hay alguno que lo haga bien?" mujer argentina de 52 años(perfect lipsync): "Uno solo, y le pongo un diez. Emma. Es un punto clave." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 52 TALKING just desde 'Por más' hasta 'nada.'. FEMALE 35 NO-TALKING NO-LIPSYNC just desde '¿Y hay' hasta 'bien?'. FEMALE 52 TALKING just desde 'Uno solo,' hasta 'Emma.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. FEMALE 35 NO-LIPSYNC
```

#### Paso 2 · derivada de Medica — Medicafrasco (Nanobanana)

_copia de «H79c1 Medica MADRE»_ → renombrar «H79c1 MedicaFrasco»

```
Sobre «Medica»: ahora sostiene con la mano derecha, a la altura del pecho, el frasco blanco de cápsulas Emma de la segunda foto adjunta, con la etiqueta hacia cámara; mismo consultorio, misma luz, todo lo demás igual. En cada mano: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada.
```

#### Bloque 9 · Producto 1/2 · 8,9 s (Veo 3.1)

```
[UGC, FEMALE, 52, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "A: Porque tiene seis ingredientes que trabajan juntos. La raíz de achicoria es fibra prebiótica, que alimenta a las bacterias buenas de tu intestino." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 10 · Producto 2/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Lo repito porque importa mucho._

```
[UGC, FEMALE, 52, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: mujer argentina de 35 años(no-lipsync): "¿Y qué más tiene?" mujer argentina de 52 años(perfect lipsync): "El anís estrellado ayuda a aliviar los gases. Y la berberina apoya el equilibrio de tu digestión. Lo repito porque importa mucho." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 35 NO-TALKING NO-LIPSYNC just desde '¿Y qué' hasta 'tiene?'. FEMALE 52 TALKING just desde 'El anís' hasta 'digestión.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. FEMALE 35 NO-LIPSYNC
```

#### Bloque 11 · Prueba social · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es importante que lo sepas._

```
[UGC, FEMALE, 52, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: mujer argentina de 35 años(no-lipsync): "¿Qué pasa a la semana?" mujer argentina de 52 años(perfect lipsync): "A la semana ya te sentís más liviana." mujer argentina de 35 años(no-lipsync): "¿Y después?" mujer argentina de 52 años(perfect lipsync): "A las dos semanas comés y no te inflás como antes. Es importante que lo sepas." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 35 NO-TALKING NO-LIPSYNC just desde '¿Qué pasa' hasta 'semana?'. FEMALE 52 TALKING just desde 'A la' hasta 'liviana.'. FEMALE 35 NO-TALKING NO-LIPSYNC just desde '¿Y después?' hasta 'después?'. FEMALE 52 TALKING just desde 'A las' hasta 'antes.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. FEMALE 35 NO-LIPSYNC
```

#### Bloque 12 · Oferta · 8,9 s (Veo 3.1)

```
[UGC, FEMALE, 52, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "A: Y al mes ya vas al baño con regularidad. Diez de diez, sin dudarlo. Abajo, en el link, lo tenés en dos por uno, con envío gratis y sesenta días de garantía." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### B-ROLL A GENERAR · 11

**B-ROLL 1 · manos sirviendo agua caliente en una taza con té de manzanilla · va en el BLOQUE 2**

_adjuntá: nada (sólo texto)_ → renombrar «H79c1 B1»
Nanobanana:
```
ugc, iphone shot. Close-up de las manos de una mujer sirviendo agua caliente de una pava en una taza con una bolsita de té de manzanilla, vapor, en la cocina; sólo las manos en cuadro, sin cara. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) sostiene la pava y vuelca el agua en la taza; the left hand (frame right) sostiene la taza por el asa. These are the only two objects: there is no frasco, cara and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. Hot water is pouring from the kettle into the cup, steam rises slowly around the tea bag. No dialogue.
```

**B-ROLL 2 · mujer en el baño con las manos sobre la panza hinchada, hablando al espejo · va en el BLOQUE 2**

_adjuntá: `m (5).jpeg`_ → renombrar «H79c1 B2»
Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años de pie en el baño, plano medio frente al espejo, las dos manos apoyadas sobre la panza inflada, ropa tejido liviano; no mira a cámara, resignada. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) apoyada plana sobre la panza; the left hand (frame right) apoyada plana sobre la panza. These are the only two objects: there is no frasco, objetos and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She presses both hands gently on her bloated belly and sighs, looking at the mirror. No dialogue.
```

**B-ROLL 3 · manos sacando una pastilla de un blíster sin marca sobre la mesada · va en el BLOQUE 3**

_adjuntá: nada (sólo texto)_ → renombrar «H79c1 B3»
Nanobanana:
```
ugc, iphone shot. Close-up de las manos de una mujer presionando una pastilla fuera de un blíster plateado sin marca sobre la mesada de la cocina; sólo las manos en cuadro, sin cara. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) sostiene el blíster plateado sin marca; the left hand (frame right) palma abierta recibiendo la pastilla. These are the only two objects: there is no frasco, cara and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. A thumb presses one pill through the foil blister into her palm. No dialogue.
```

**B-ROLL 4 · manos con un pote genérico de probióticos sobre la mesa de la cocina · va en el BLOQUE 4**

_adjuntá: nada (sólo texto)_ → renombrar «H79c1 B4»
Nanobanana:
```
ugc, iphone shot. Close-up de las manos de una mujer girando un pote genérico transparente de probióticos con cápsulas, sobre la mesa de la cocina; sólo las manos en cuadro, sin cara. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) sostiene la tapa del pote; the left hand (frame right) sostiene el pote por la base. These are the only two objects: there is no frasco Emma, cara and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. Her hands turn the plain tub slowly, capsules rattle inside. No dialogue.
```

**B-ROLL 5 · mujer ante el espejo con el botón del jean sin poder cerrar por la panza · va en el BLOQUE 5 · Es un concepto correcto mal aplicado**.**

_adjuntá: `m (17).png`_ → renombrar «H79c1 B5»
Nanobanana:
```
ugc, iphone shot. Mujer argentina 38 años de pie en el dormitorio frente al espejo de cuerpo entero, plano medio, remera corta, las dos manos en el botón del jean, intenta cerrarlo; mira al espejo, angustiada. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) tira del costado del jean; the left hand (frame right) tira del costado del jean. These are the only two objects: there is no objetos and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She tugs both sides of the jeans trying to close the button, then sighs. No dialogue.
```

**B-ROLL 6 · mujer sentada en la cocina con una mano sobre la panza inflada · va en el BLOQUE 6 · ■ MISMA PERSONA que el a-roll**

_adjuntá: `m (42).jpeg`_ → renombrar «H79c1 B6»
Nanobanana:
```
ugc, iphone shot. Mujer argentina 50 años sentada a la mesa de la cocina, plano cerrado torso y mano, remera musculosa, la mano apoyada sobre la panza inflada; no mira a cámara, incómoda. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) apoyada sobre la panza; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no objetos and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. Her hand rubs the bloated belly slowly, she shifts uncomfortably. No dialogue.
```

**B-ROLL 7 · intestino por dentro con comida detenida y burbujas de gas · va en el BLOQUE 7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c1 B7»
Nanobanana:
```
Render 3d: tramo de intestino delgado visto por dentro, comida densa amarillenta detenida contra la pared rosada, burbujas de gas translúcidas subiendo, fondo oscuro. no text.
```
Veo:
```
Push in. Gas bubbles slowly swell and rise around the stalled food mass. No dialogue.
```

**B-ROLL 8 · mano sosteniendo el frasco blanco de cápsulas Emma a cámara en el living · va en el BLOQUE 8**

_adjuntá: `productoEmma.png`_ → renombrar «H79c1 B8»
Nanobanana:
```
ugc, iphone shot. Close-up de una mano de mujer sosteniendo hacia cámara el frasco blanco de cápsulas Emma de la foto adjunta, etiqueta al frente, living desenfocado detrás, el frasco llena medio cuadro.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) sostiene el frasco blanco de cápsulas Emma, etiqueta hacia cámara; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no cara, otros objetos en mano and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The hand tilts the white bottle slightly toward the camera, then steadies it. No dialogue.
```

**B-ROLL 9 · flora del intestino alimentándose de fibra, bacterias buenas · va en el BLOQUE 9 · La raíz de achicoria es fibra prebiótica, que alimenta a las bacterias buenas** de tu intestino.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c1 B9»
Nanobanana:
```
Render 3d: pared del intestino grueso en corte, bacterias buenas verdes luminosas rodeando hebras de fibra dorada, que las alimentan, fondo oscuro. no text.
```
Veo:
```
Push in. Glowing green bacteria cluster around golden fibre strands and multiply gently. No dialogue.
```

**B-ROLL 10 · manos tomando estrellas de anís estrellado sobre una tabla de madera · va en el BLOQUE 10**

_adjuntá: nada (sólo texto)_ → renombrar «H79c1 B10»
Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer tomando una estrella de anís estrellado de un montoncito sobre una tabla de madera, en la cocina; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) sostiene una estrella de anís estrellado entre los dedos; the left hand (frame right) apoyada junto al montoncito. These are the only two objects: there is no frasco, cara, cuchillo and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. Fingers pick up one star anise from the small pile and lift it toward the light. No dialogue.
```

**B-ROLL 11 · mujer de pie frente al espejo del pasillo con las manos sobre la panza ya plana, aliviada · va en el BLOQUE 11 · ■ MISMA PERSONA que el a-roll**

_adjuntá: `m (4).jpeg`_ → renombrar «H79c1 B11»
Nanobanana:
```
ugc, iphone selfie mirror shot. Mujer argentina 52 años de pie en el pasillo de casa frente al espejo, plano medio, sostiene el celular y apoya la otra mano sobre la panza; mira al espejo, aliviada. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) sostiene el celular frente al espejo; the left hand (frame right) apoyada sobre la panza. These are the only two objects: there is no frasco and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She smooths her free hand over her flat belly and smiles faintly at the mirror. No dialogue.
```

---

## H79 · c2 · 2 · de 1869709217338175 — Apretá tu panza en el auto · NIVEL PROBLEMA (Selfie en el auto + b-roll)

Referencia **1869709217338175** · Problema. · **10 CLIPS**

10 bloques de unos 8,5 s · 1 madres y 0 derivadas · referencia 1869709217338175, nivel problema

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/1869709217338175.jpg`_ — 1869709217338175 @ 9,4 s · persona habla a cámara · sentado · frente · mujer (plano 4, 6,8-12,1 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 6,8 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/1869709217338175-P01-PELLIZCO-TORSO.jpg`_ — **B-ROLL 1** · Torso de perfil, se aprieta la panza · 1869709217338175 @ 1,25 s (0-2,5 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/1869709217338175-P02-MUJER-DE-FRENTE.jpg`_ — **B-ROLL 2** · Mujer de pie se toma la panza · 1869709217338175 @ 3,6 s (2,5-4,7 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/1869709217338175-P03-MUJER-SENTADA-ESPERA.jpg`_ — **B-ROLL 3** · Mujer sentada mirándose la panza · 1869709217338175 @ 5,75 s (4,7-6,8 s)

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,7 s | Apretá tu panza a la altura del ombligo ahora mismo, fuerte. Si la sentís dura y tirante, como si estuviera llena de aire y no cediera, eso no es grasa. | Autoselfie (madre 1) |
| 2 | Dolor 1/3 · 8,4 s | Es tu digestión trabada. Es lo que comiste, que se quedó ahí adentro en vez de avanzar, y ahora te tiene inflada todo el día. | Autoselfie (madre 1) |
| 3 | Dolor 2/3 · 8,7 s | Si la panza no baja aunque comas sano, si a la tarde ya te tenés que desabrochar el pantalón, no es por los años. Es tu flora intestinal desequilibrada. | Autoselfie (madre 1) |
| 4 | Semilla de consecuencia 1/2 · 8,5 s | Tu intestino tiene un trabajo: mover lo que comés y sacar lo que no sirve. Pero cuando las bacterias buenas no alcanzan, todo va más lento. | Autoselfie (madre 1) |
| 5 | Semilla de consecuencia 2/2 · 8,4 s | Y lo que comés fermenta, por más poco que comas. Por eso la panza no baja. Por eso te inflás después de cada comida. | Autoselfie (madre 1) |
| 6 | Dolor 3/3 · 8,5 s | Por eso no vas al baño como deberías. El té, los laxantes, sacar las harinas. Te alivian un rato, pero nunca arreglan por qué tu digestión se traba. | Autoselfie (madre 1) |
| 7 | Producto 1/2 · 8,4 s | Emma usa seis ingredientes: berberina, anís estrellado, raíz de regaliz, quercetina, raíz de achicoria y resveratrol. | Autoselfie (madre 1) |
| 8 | Producto 2/2 · 8,8 s | Son cápsulas que sumás a tu día a día, sin cambiar nada más. Y las mujeres cuentan que a la semana ya se sienten más livianas. | Autoselfie (madre 1) |
| 9 | Prueba social · 8,6 s | Que después de comer ya no se inflan como antes y que la ropa les queda más cómoda, sin cambiar nada más. | Autoselfie (madre 1) |
| 10 | Oferta · 8,4 s | Tocá el link de abajo. Ahora está en dos por uno, con sesenta días de garantía. | Autoselfie (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Autoselfie (Nanobanana)

_adjuntá: `m (7).jpg`_ → renombrar «H79c2 AutoSelfie MADRE»

```
ugc, iphone selfie shot. MISMA mujer de la foto adjunta, argentina de 31 años, sentada al volante de un auto estacionado en una cochera, buzo gris, brazo estirado, mira a cámara, seria y cómplice. En cada mano: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. no text.
```

#### Bloque 1 · Hook · 8,7 s (Veo 3.1)

```
[UGC SELFIE SHOT, FEMALE, 31, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Apretá tu panza a la altura del ombligo ahora mismo, fuerte. Si la sentís dura y tirante, como si estuviera llena de aire y no cediera, eso no es grasa." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 2 · Dolor 1/3 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Escuchá bien lo que te digo._

```
[UGC SELFIE SHOT, FEMALE, 31, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Es tu digestión trabada. Es lo que comiste, que se quedó ahí adentro en vez de avanzar, y ahora te tiene inflada todo el día. Escuchá bien lo que te digo." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 3 · Dolor 2/3 · 8,7 s (Veo 3.1)

```
[UGC SELFIE SHOT, FEMALE, 31, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Si la panza no baja aunque comas sano, si a la tarde ya te tenés que desabrochar el pantalón, no es por los años. Es tu flora intestinal desequilibrada." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 4 · Semilla de consecuencia 1/2 · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Así es._

```
[UGC SELFIE SHOT, FEMALE, 31, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Tu intestino tiene un trabajo: mover lo que comés y sacar lo que no sirve. Pero cuando las bacterias buenas no alcanzan, todo va más lento. Así es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 5 · Semilla de consecuencia 2/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Eso es lo que quiero que entiendas._

```
[UGC SELFIE SHOT, FEMALE, 31, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Y lo que comés fermenta, por más poco que comas. Por eso la panza no baja. Por eso te inflás después de cada comida. Eso es lo que quiero que entiendas." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Dolor 3/3 · 8,5 s (Veo 3.1)

```
[UGC SELFIE SHOT, FEMALE, 31, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Por eso no vas al baño como deberías. El té, los laxantes, sacar las harinas. Te alivian un rato, pero nunca arreglan por qué tu digestión se traba." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 7 · Producto 1/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Te lo cuento tal cual es._

```
[UGC SELFIE SHOT, FEMALE, 31, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Emma usa seis ingredientes: berberina, anís estrellado, raíz de regaliz, quercetina, raíz de achicoria y resveratrol. Te lo cuento tal cual es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 8 · Producto 2/2 · 8,8 s (Veo 3.1)

_relleno (se corta al editar): Es importante que lo sepas._

```
[UGC SELFIE SHOT, FEMALE, 31, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Son cápsulas que sumás a tu día a día, sin cambiar nada más. Y las mujeres cuentan que a la semana ya se sienten más livianas. Es importante que lo sepas." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 9 · Prueba social · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Posta._

```
[UGC SELFIE SHOT, FEMALE, 31, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Que después de comer ya no se inflan como antes y que la ropa les queda más cómoda, sin cambiar nada más. Esto lo tendría que saber todo el mundo. Posta." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 10 · Oferta · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es una de esas cosas que conviene saber. Es más común de lo que parece._

```
[UGC SELFIE SHOT, FEMALE, 31, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el teléfono con el brazo estirado (selfie); su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Tocá el link de abajo. Ahora está en dos por uno, con sesenta días de garantía. Es una de esas cosas que conviene saber. Es más común de lo que parece." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

### B-ROLL A GENERAR · 27

**B-ROLL 1 · Torso de perfil, se aprieta la panza · va en el BLOQUE 1**

_adjuntá: `m (46).jpeg`_ → renombrar «H79c2 B1»
Nanobanana:
```
ugc, iphone shot. Close-up torso de mujer argentina de 34 años de pie y de perfil, sin cara en cuadro, preocupada, top deportivo negro, presiona con la palma la panza inflada, en su dormitorio. no text.
```
Veo:
```
Handheld shot. The woman presses the side of her swollen belly with her hand. No dialogue.
```

**B-ROLL 2 · Mujer de pie se toma la panza · va en el BLOQUE 1 · ■ MISMA PERSONA que el a-roll**

_adjuntá: `m (61).png`_ → renombrar «H79c2 B2»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 33 años de pie de frente en su living, top corto celeste claro y short, se cubre la panza inflada con las dos palmas, mira a cámara, preocupada. no text.
```
Veo:
```
Handheld shot. She cups her swollen belly with both hands and looks at the camera. No dialogue.
```

**B-ROLL 3 · Mujer sentada mirándose la panza · va en el BLOQUE 1**

_adjuntá: `m (10).jpg`_ → renombrar «H79c2 B3»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 36 años sentada en un banco de una sala de espera, gorra negra y top fucsia, se mira la panza inflada, no mira a cámara, resignada. no text. plano muy cercano, like snapshot low-angle.
```
Veo:
```
Handheld shot. She looks down at her swollen belly and sighs. No dialogue.
```

**B-ROLL 4 · 3D panza hinchada con burbujas de gas · va en el BLOQUE 2**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B4»
Nanobanana:
```
Render 3d: torso de mujer semitransparente de perfil con la panza hinchada, tres burbujas de gas celestes luminosas dentro del abdomen, fondo oscuro. no text.
```
Veo:
```
Push in. The glowing gas bubbles pulse slowly inside the swollen belly. No dialogue.
```

**B-ROLL 5 · 3D aparato digestivo con comida detenida · va en el BLOQUE 2**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B5»
Nanobanana:
```
Render 3d: estómago e intestino rojizos translúcidos de frente, una masa de comida detenida en el intestino y burbujas de gas amarillas acumuladas, fondo oscuro azulado. no text.
```
Veo:
```
Push in. The stopped food mass sits still while yellow gas bubbles slowly grow. No dialogue.
```

**B-ROLL 6 · 3D flora intestinal desequilibrada (insert) · va en el BLOQUE 3**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B6»
Nanobanana:
```
Render 3d: pared interna del intestino con pocas bacterias buenas verdes y burbujas de gas naranjas flotando entre ellas, fondo oscuro. no text.
```
Veo:
```
Push in. Gas bubbles drift between a few green bacteria along the intestinal wall. No dialogue.
```

**B-ROLL 7 · Mujer de pie, el jean no le cierra · va en el BLOQUE 5 · Por eso la panza no baja**. · ■ MISMA PERSONA que el a-roll**

_adjuntá: `m (9).jpeg`_ → renombrar «H79c2 B7»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 30 años de pie de frente en su dormitorio con cortina y un mueble de madera, remera negra, jean sin abrochar por la panza, manos en la cintura, mira a cámara, resignada. no text.
```
Veo:
```
Handheld shot. She looks at the camera and tries to close her jeans, unable to. No dialogue.
```

**B-ROLL 8 · Mujer cansada en el sillón después de comer · va en el BLOQUE 5 · ■ MISMA PERSONA que el a-roll**

_adjuntá: `m (27).jpeg`_ → renombrar «H79c2 B8»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 32 años sentada en el sillón gris del living con una biblioteca negra detrás, almohadón en el regazo, cabeza apoyada en el brazo, ojos cerrados, no mira a cámara, cansada. no text.
```
Veo:
```
Handheld shot. She lets her head drop slowly against her arm, tired and heavy. No dialogue.
```

**B-ROLL 9 · Mujer comiendo con ganas en la mesa · va en el BLOQUE 5 · ■ MISMA PERSONA que el a-roll**

_adjuntá: `m (17).png`_ → renombrar «H79c2 B9»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 31 años sentada a la mesa de su cocina con una planta grande y un cuadro de flores, muerde una empanada, otra en la otra mano, no mira a cámara, entusiasmada. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) empanada que lleva a la boca; the left hand (frame right) otra empanada. These are the only two objects: there is no frasco, teléfono and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She takes a big bite of the empanada and chews happily. No dialogue.
```

**B-ROLL 10 · Mujer prepara un té de manzanilla · va en el BLOQUE 6 · El té**, los laxantes, sacar las harinas.**

_adjuntá: `m (47).jpeg`_ → renombrar «H79c2 B10»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 35 años de pie en su cocina con una ventana grande, sostiene un saquito de té de manzanilla sobre una taza estampada, no mira a cámara, tranquila. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) saquito de té de manzanilla sobre la taza; the left hand (frame right) taza estampada. These are the only two objects: there is no frasco Emma and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She lowers the tea bag into the mug. No dialogue.
```

**B-ROLL 11 · Manos sacan una pastilla de un blíster · va en el BLOQUE 6 · El té, **los laxantes**, sacar las harinas.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B11»
Nanobanana:
```
ugc, POV: close-up manos de mujer sobre una mesada de cocina, un blíster de pastillas sin marca en una mano y un dedo de la otra sobre una pastilla; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) blíster de pastillas sin marca; the left hand (frame right) dedo apoyado sobre una pastilla. These are the only two objects: there is no frasco Emma and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. A finger pushes a pill out of the blister. No dialogue.
```

**B-ROLL 12 · Panes y medialunas sobre la tabla · va en el BLOQUE 6 · El té, los laxantes, **sacar las harinas**.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B12»
Nanobanana:
```
ugc, iphone shot. Close-up de panes y medialunas sobre una tabla de madera en una mesada de cocina, sin personas. no text.
```
Veo:
```
Macro static shot. Light steam rises slowly from the fresh bread. No dialogue.
```

**B-ROLL 13 · Torso, manos sobre la panza inflada · va en el BLOQUE 6 · Te alivian un rato, pero **nunca arreglan por qué tu digestión se traba**.**

_adjuntá: `m (19).png`_ → renombrar «H79c2 B13»
Nanobanana:
```
ugc, iphone shot. Close-up torso de mujer argentina de 38 años de pie en su baño, sin cara en cuadro, no mira a cámara, dolorida, remera blanca levantada, se acaricia con una mano la panza inflada, jean. no text.
```
Veo:
```
Handheld shot. Her hand rubs her swollen belly slowly. No dialogue.
```

**B-ROLL 14 · Mano sostiene el frasco Emma · va en el BLOQUE 7**

_adjuntá: `productoEmma.png`_ → renombrar «H79c2 B14»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a una pared blanca sosteniendo el frasco blanco de cápsulas Emma, el frasco llena medio cuadro; no mira a cámara, sólo la mano en cuadro.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) frasco blanco de cápsulas Emma; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The hand turns the bottle slightly toward the camera. No dialogue.
```

**B-ROLL 15 · Polvo de berberina en cuchara · va en el BLOQUE 7 · Emma usa seis ingredientes: **berberina**, anís estrellado, raíz de regaliz, quercetina, raíz de achicoria y resveratrol.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B15»
Nanobanana:
```
ugc, iphone shot. Close-up de polvo amarillo de berberina en una cuchara de madera sobre fondo rosa liso, nadie en cuadro. no text.
```
Veo:
```
Macro static shot. A little yellow powder slides off the wooden spoon. No dialogue.
```

**B-ROLL 16 · Anís estrellado macro · va en el BLOQUE 7 · Emma usa seis ingredientes: berberina, **anís estrellado**, raíz de regaliz, quercetina, raíz de achicoria y resveratrol.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B16»
Nanobanana:
```
ugc, iphone shot. Close-up macro de anís estrellado seco apilado, tonos marrón oscuro, sin personas. no text.
```
Veo:
```
Macro static shot. The camera drifts slowly over the dried star anise. No dialogue.
```

**B-ROLL 17 · Raíz de regaliz · va en el BLOQUE 7 · Emma usa seis ingredientes: berberina, anís estrellado, **raíz de regaliz**, quercetina, raíz de achicoria y resveratrol.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B17»
Nanobanana:
```
ugc, iphone shot. Close-up de raíces de regaliz secas, palitos marrón claro sobre una mesa de madera, sin personas. no text.
```
Veo:
```
Macro static shot. The camera drifts slowly along the dry licorice roots. No dialogue.
```

**B-ROLL 18 · Cebollas moradas cortadas · va en el BLOQUE 7 · Emma usa seis ingredientes: berberina, anís estrellado, raíz de regaliz, **quercetina**, raíz de achicoria y resveratrol.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B18»
Nanobanana:
```
ugc, iphone shot. Close-up de cebollas moradas cortadas por la mitad sobre una tabla de cocina, sin personas. no text.
```
Veo:
```
Macro static shot. The camera drifts slowly over the halved red onions. No dialogue.
```

**B-ROLL 19 · Planta de achicoria desde arriba · va en el BLOQUE 7 · Emma usa seis ingredientes: berberina, anís estrellado, raíz de regaliz, quercetina, **raíz de achicoria** y resveratrol.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B19»
Nanobanana:
```
ugc, iphone shot. Close-up cenital de una planta de achicoria con flor celeste en una maceta del patio de una casa, nadie en cuadro. no text.
```
Veo:
```
Handheld POV. The blue flower sways gently in the breeze. No dialogue.
```

**B-ROLL 20 · Uvas moradas con gotas · va en el BLOQUE 7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B20»
Nanobanana:
```
ugc, iphone shot. Close-up de un racimo de uvas moradas con gotas de agua sobre una mesada de mármol, sin personas. no text.
```
Veo:
```
Macro static shot. A water drop rolls slowly down a purple grape. No dialogue.
```

**B-ROLL 21 · Mujer con una cápsula en la palma · va en el BLOQUE 8 · ■ MISMA PERSONA que el a-roll · ■ MISMA PERSONA: vuelve en B-ROLL 22 · ■ MISMO ESPACIO: vuelve en B-ROLL 22**

_adjuntá: `m (20).png` + `productoEmma.png`_ → renombrar «H79c2 B21»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 33 años sentada en la cocina luminosa con mesada de mármol, primer plano, mirando la cápsula en la palma de la mano, aliviada, el frasco blanco de cápsulas Emma adelante.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) una cápsula en la palma; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She lifts the capsule toward her mouth, smiling. No dialogue.
```

**B-ROLL 22 · Mujer toma la cápsula con agua · va en el BLOQUE 8 · ■ MISMA PERSONA que B-ROLL 21 · ■ MISMO ESPACIO que B-ROLL 21**

_adjuntá: `m (20).png` + `productoEmma.png`_ → renombrar «H79c2 B22»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 33 años sentada en la cocina luminosa con mesada de mármol, primer plano, ojos cerrados, estira la mano hacia el vaso de agua, tranquila, el frasco blanco de cápsulas Emma adelante.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) estirada hacia el vaso de agua; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She picks up the glass and drinks water. No dialogue.
```

**B-ROLL 23 · Plato de comida visto desde arriba · va en el BLOQUE 9 · Que **después de comer ya no se inflan como antes** y que la ropa les queda más cómoda, sin cambiar nada más.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c2 B23»
Nanobanana:
```
ugc, iphone shot. Vista cenital de un plato con milanesa, ensalada y puré sobre una mesa de madera, sin personas. no text.
```
Veo:
```
Handheld POV. The camera drifts slowly over the plate. No dialogue.
```

**B-ROLL 24 · Mujer de perfil en el patio · va en el BLOQUE 9 · ■ MISMA PERSONA que el a-roll · ■ MISMA PERSONA: vuelve en B-ROLL 25 · ■ MISMO ESPACIO: vuelve en B-ROLL 25**

_adjuntá: `m (26).jpeg`_ → renombrar «H79c2 B24»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 32 años de pie de perfil en el patio de su casa junto a una pileta y reposeras blancas, short de jean, se toca el pelo, no mira a cámara, relajada. no text.
```
Veo:
```
Handheld shot. She smooths her hair back with one hand, relaxed. No dialogue.
```

**B-ROLL 25 · Mujer apoyada en el borde, manos en el pelo · va en el BLOQUE 9 · ■ MISMA PERSONA que B-ROLL 24 · ■ MISMO ESPACIO que B-ROLL 24**

_adjuntá: `m (26).jpeg`_ → renombrar «H79c2 B25»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 32 años de perfil, plano medio, en el patio junto a una pileta y reposeras blancas, rodilla apoyada en el borde, manos en el pelo, mirando el agua, serena. no text.
```
Veo:
```
Handheld shot. She lifts both hands to her hair and lets out a calm breath. No dialogue.
```

**B-ROLL 26 · Mujer con vestido amarillo en su dormitorio · va en el BLOQUE 9 · Que después de comer ya no se inflan como antes y que **la ropa les queda más cómoda**, sin cambiar nada más. · ■ MISMA PERSONA que el a-roll · ■ MISMA PERSONA: vuelve en B-ROLL 27 · ■ MISMO ESPACIO: vuelve en B-ROLL 27**

_adjuntá: `m (17).jpeg`_ → renombrar «H79c2 B26»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 30 años de pie en su dormitorio con un espejo alto y una cómoda de madera, vestido amarillo largo, mira a cámara, sonriente, balancea la pollera de un lado al otro. no text.
```
Veo:
```
Handheld shot. She swings the skirt gently from side to side, smiling. No dialogue.
```

**B-ROLL 27 · Mujer con vestido amarillo saluda · va en el BLOQUE 9 · ■ MISMA PERSONA que B-ROLL 26 · ■ MISMO ESPACIO que B-ROLL 26**

_adjuntá: `m (17).jpeg`_ → renombrar «H79c2 B27»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 30 años de pie de frente en su dormitorio con un espejo alto y una cómoda de madera, vestido amarillo largo, mira a cámara, sonriente, saluda con la mano extendida. no text.
```
Veo:
```
Handheld shot. She waves one hand toward the camera, smiling. No dialogue.
```

---

## H79 · c3 · 3 · de 2306815480144603 — La pareja: lo terminó tomando él · NIVEL SOLUCIÓN (Testimonio de pareja)

Referencia **2306815480144603** · Solución. · **7 CLIPS**

7 bloques de unos 8,6 s · 1 madres y 0 derivadas · referencia 2306815480144603, nivel solución

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/2306815480144603.jpg`_ — 2306815480144603 @ 2,1 s · persona habla a cámara · de pie · frente · hombre (plano 1 de 17).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/2306815480144603-P02-PAREJA-SILLON.jpg`_ — **B-ROLL 1** · los dos en el sillón, ella con el frasco en la falda, se miran sonriendo · 2306815480144603 @ 5,7 s (4,2-7,2 s)

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | Compré Emma en dos por uno porque quería deshinchar la panza. Y cuando él vio mi cambio, lo empezó a tomar también. | Parejacocina (madre 1) |
| 2 | Dolor · 8,7 s | Esto nos cambió hasta la relación. Yo era la típica que pensaba que esto era humo. Ya había probado de todo. | Parejacocina (madre 1) |
| 3 | Producto 1/3 · 8,8 s | A la semana empecé a notar la panza menos inflada y me sentía más liviana después de comer. Cuando él vio el cambio, me preguntó qué estaba tomando. | Parejacocina (madre 1) |
| 4 | Producto 2/3 · 8,7 s | Le mostré los ingredientes: raíz de achicoria, regaliz, anís estrellado, berberina. Y entendió que no era cosa de mujeres. Empezó a tomarlo también. | Parejacocina (madre 1) |
| 5 | Producto 3/3 · 8,4 s | Son seis ingredientes que trabajan juntos, cada uno para algo distinto: los gases, la flora, el estómago, el tránsito. | Parejacocina (madre 1) |
| 6 | Prueba social + oferta · 8,5 s | Por eso vamos por el tercer pack y no lo soltamos. Si entrás con el link de acá abajo, no arriesgás nada. Sesenta días de garantía. | Parejacocina (madre 1) |
| 7 | Oferta · 8,7 s | Y si no notás el cambio, te devuelven la plata. Dos por uno, envío gratis, no lo dejes pasar. | Parejacocina (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Parejacocina (Nanobanana)

_adjuntá: `m (29).jpeg`_ → renombrar «H79c3 ParejaCocina MADRE»

```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 44 años, de pie en su cocina con el frasco blanco de cápsulas Emma, mira a cámara y habla; su pareja (segunda foto) la abraza, sonríe, no habla. En cada mano: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Eso es lo que quiero que entiendas._

```
[UGC, FEMALE, 44, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto: no hay objetos en las manos de él ni nada más. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Compré Emma en dos por uno porque quería deshinchar la panza. Y cuando él vio mi cambio, lo empezó a tomar también. Eso es lo que quiero que entiendas." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 2 · Dolor · 8,7 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Así es._

```
[UGC, FEMALE, 44, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto: no hay objetos en las manos de él ni nada más. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Esto nos cambió hasta la relación. Yo era la típica que pensaba que esto era humo. Ya había probado de todo. Esto lo tendría que saber todo el mundo. Así es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 3 · Producto 1/3 · 8,8 s (Veo 3.1)

```
[UGC, FEMALE, 44, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto: no hay objetos en las manos de él ni nada más. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "A la semana empecé a notar la panza menos inflada y me sentía más liviana después de comer. Cuando él vio el cambio, me preguntó qué estaba tomando." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 4 · Producto 2/3 · 8,7 s (Veo 3.1)

```
[UGC, FEMALE, 44, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto: no hay objetos en las manos de él ni nada más. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Le mostré los ingredientes: raíz de achicoria, regaliz, anís estrellado, berberina. Y entendió que no era cosa de mujeres. Empezó a tomarlo también." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 5 · Producto 3/3 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Te lo cuento tal cual es._

```
[UGC, FEMALE, 44, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto: no hay objetos en las manos de él ni nada más. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Son seis ingredientes que trabajan juntos, cada uno para algo distinto: los gases, la flora, el estómago, el tránsito. Te lo cuento tal cual es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Prueba social + oferta · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Es así, de verdad._

```
[UGC, FEMALE, 44, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto: no hay objetos en las manos de él ni nada más. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Por eso vamos por el tercer pack y no lo soltamos. Si entrás con el link de acá abajo, no arriesgás nada. Sesenta días de garantía. Es así, de verdad." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 7 · Oferta · 8,7 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Te lo digo en serio._

```
[UGC, FEMALE, 44, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto: no hay objetos en las manos de él ni nada más. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Y si no notás el cambio, te devuelven la plata. Dos por uno, envío gratis, no lo dejes pasar. Esto lo tendría que saber todo el mundo. Te lo digo en serio." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### B-ROLL A GENERAR · 9

**B-ROLL 1 · los dos en el sillón, ella con el frasco en la falda, se miran sonriendo · va en el BLOQUE 1**

_adjuntá: `m (29).jpeg` + `h (10).jpeg` + `productoEmma.png`_ → renombrar «H79c3 B1»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 44 años y hombre argentino de 46 años sentados en el sillón del living, de la cintura para arriba, ella con el frasco blanco de cápsulas Emma sobre la falda, mirándose entre sí, sonrientes.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) sostiene el frasco blanco de cápsulas Emma sobre la falda, etiqueta hacia un costado; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no objetos en las manos de él and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She looks at him and smiles; he turns toward her, warm and relaxed. No dialogue.
```

**B-ROLL 2 · ella de pie frente al espejo de cuerpo entero del living, sonriente y segura · va en el BLOQUE 3 · A la semana empecé a notar** la panza menos inflada y me sentía más liviana después de comer.**

_adjuntá: `m (29).jpeg`_ → renombrar «H79c3 B2»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 44 años de pie en el living frente a un espejo de cuerpo entero de marco de madera, suéter tejido claro y jean, brazos a los costados; mira a cámara, sonriente y segura.
```
Veo:
```
Handheld shot. She smooths her sweater, steps a little closer to the mirror and smiles. No dialogue.
```

**B-ROLL 3 · manos abrochando el botón de un jean holgado sin esfuerzo · va en el BLOQUE 3 · A la semana empecé a notar **la panza menos inflada** y me sentía más liviana después de comer.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c3 B3»
Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie en el dormitorio sosteniendo el botón de un jean todavía sin abrochar, sobre una remera blanca; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) sostiene el botón del jean, todavía sin abrochar; the left hand (frame right) sostiene el borde de la cintura del jean. These are the only two objects: there is no frasco, cara and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. The button slides easily into place and the hands smooth the waistband. No dialogue.
```

**B-ROLL 4 · ella se despierta y se estira en la cama, liviana y descansada · va en el BLOQUE 3 · A la semana empecé a notar la panza menos inflada y **me sentía más liviana después de comer**.**

_adjuntá: `m (29).jpeg`_ → renombrar «H79c3 B4»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 44 años acostada boca arriba en la cama de su dormitorio con pijama gris, recién despierta, los brazos todavía junto al cuerpo; no mira a cámara, tranquila y aliviada. no text.
```
Veo:
```
Handheld shot. She stretches both arms above her head, eyes closed, smiling with relief. No dialogue.
```

**B-ROLL 5 · berberina: polvo amarillo en un platito de vidrio sobre una mesada oscura · va en el BLOQUE 4**

_adjuntá: nada (sólo texto)_ → renombrar «H79c3 B5»
Nanobanana:
```
ugc, iphone shot. Close-up de un platito de vidrio con polvo amarillo intenso de berberina, sobre una mesada de piedra oscura, luz suave de costado. no text.
```
Veo:
```
Macro static shot. Fine yellow powder glints as the light shifts slowly across the dish. No dialogue.
```

**B-ROLL 6 · raíz de achicoria sobre una mesa de madera rústica junto a la ventana · va en el BLOQUE 4**

_adjuntá: nada (sólo texto)_ → renombrar «H79c3 B6»
Nanobanana:
```
ugc, iphone shot. Close-up de raíces secas de achicoria sobre una mesa de madera rústica junto a la ventana, un vaso medidor de vidrio con infusión ámbar al lado, luz cálida de mañana. no text.
```
Veo:
```
Macro static shot. Dust motes drift through the warm window light over the roots. No dialogue.
```

**B-ROLL 7 · anís estrellado sobre una tabla de cortar, con un pocillo humeante al fondo · va en el BLOQUE 4**

_adjuntá: nada (sólo texto)_ → renombrar «H79c3 B7»
Nanobanana:
```
ugc, iphone shot. Close-up de varias estrellas de anís estrellado sobre una tabla de cortar de madera junto a la ventana, un pocillo de té humeante al fondo, luz suave. no text.
```
Veo:
```
Macro static shot. Steam curls up from the cup behind the star anise. No dialogue.
```

**B-ROLL 8 · trozos de raíz de regaliz sobre una tabla de cortar, con un frasco de vidrio al fondo · va en el BLOQUE 4**

_adjuntá: nada (sólo texto)_ → renombrar «H79c3 B8»
Nanobanana:
```
ugc, iphone shot. Close-up de trozos de raíz de regaliz sobre una tabla de cortar de madera junto a la ventana, un frasco de vidrio con más raíz al fondo, luz suave. no text.
```
Veo:
```
Macro static shot. A soft shaft of light moves slowly across the licorice pieces. No dialogue.
```

**B-ROLL 9 · 3D: el frasco Emma flotando sobre un pedestal blanco, con los ingredientes alrededor · va en el BLOQUE 5 · Son seis ingredientes que trabajan juntos**, cada uno para algo distinto: los gases, la flora, el estómago, el tránsito.**

_adjuntá: `productoEmma.png`_ → renombrar «H79c3 B9»
Nanobanana:
```
Render 3d: frasco blanco de cápsulas Emma flotando sobre un pedestal blanco, rodeado de anís estrellado, raíz de regaliz, raíz de achicoria, uvas, cebolla morada y polvo amarillo; fondo rosa claro con haces de luz.
```
Veo:
```
Push in. The ingredients slowly orbit the floating bottle as light beams sweep behind it. No dialogue.
```

---

## H79 · c4 · 4 · de 3161639687376451 — Tu panza tiene horario · NIVEL PROBLEMA (Pizarrón, sólo manos)

Referencia **3161639687376451** · Problema. · **10 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/3161639687376451.jpg`_ — 3161639687376451 @ 4,7 s · close-up manos de persona escriben números y un dibujo en una pizarra verde, con un producto Lipo en la parte inferior (plano 1 de 9).

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 221 palabras · ≈ 69-85 s · termina en «Link abajo.»

```
Tu panza tiene horario: a las ocho no vas al baño, a las quince los gases y a las veintidós la panza inflada. Te explico por qué.

Y cuando entendés el horario, entendés qué necesitás. Es la misma digestión que se va trabando a lo largo del día.

A las ocho el intestino arranca lento y no vas al baño. Para eso está la raíz de achicoria, que es fibra prebiótica y alimenta a las bacterias buenas.

Y la berberina, que ayuda a mantener en orden tu digestión. A las quince, después del almuerzo, aparecen los gases y la pesadez.

Para eso, anís estrellado, que calma la sensación de gases, y raíz de regaliz, que le da confort al revestimiento de tu estómago.

A las veintidós se junta todo en el medio y se suma la cena: la panza inflada. Para eso, quercetina, que cuida la salud de tu intestino.

Y resveratrol, para el equilibrio de todo tu cuerpo. Seis ingredientes, uno para cada momento del día, en cápsulas que sumás a tu rutina.

Los productos de siempre apuntan a una sola cosa. Este te acompaña todo el día. Más de cuarenta y cinco mil mujeres ya lo eligieron.

Llevás dos frascos por uno y el envío es gratis. Y si no te sirve, tenés sesenta días de garantía. Link abajo.
```

**Al bajar el audio:** tiene que durar ≈ 69-85 s y terminar en «Link abajo.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 10

**B-ROLL 1 · Pizarrón con 3 dibujos, la tiza sobre el del medio · HOOK · ■ MISMO ESPACIO: vuelve en B-ROLL 2, B-ROLL 3, B-ROLL 4, B-ROLL 5, B-ROLL 6, B-ROLL 7, B-ROLL 8, B-ROLL 9, B-ROLL 10**

_adjuntá: `productoEmma.png`_ → renombrar «H79c4 B1»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a un pizarrón verde con marco de madera, tres dibujos, la tiza sobre el del medio: inodoro con reloj, burbujas, panza inflada; frasco blanco de cápsulas Emma abajo a la izquierda.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tiza blanca sobre el dibujo del medio; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco en la mano, teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The right hand draws one underline beneath the middle chalk drawing. No dialogue.
```

**B-ROLL 2 · Los 3 dibujos terminados, la tiza señala el primero · DOLOR · Y **cuando entendés el horario, entendés qué necesitás. Es la misma digestión que se va trabando a lo largo del día**. · ■ MISMO ESPACIO que B-ROLL 1**

_adjuntá: `productoEmma.png`_ → renombrar «H79c4 B2»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a un pizarrón verde con marco de madera, suéter gris, los tres dibujos terminados, la tiza señala el de la izquierda; frasco blanco de cápsulas Emma abajo a la izquierda.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tiza blanca señalando el dibujo de la izquierda; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco en la mano, teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The right hand moves the chalk slowly from the left drawing to the right one. No dialogue.
```

**B-ROLL 3 · Segunda fila: planta de achicoria con raíz · PRODUCTO 1/5 · ■ MISMO ESPACIO que B-ROLL 1**

_adjuntá: `productoEmma.png`_ → renombrar «H79c4 B3»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a un pizarrón verde con marco de madera, suéter gris, segunda fila con una planta de achicoria con raíz, la mano dibuja las hojas; frasco blanco de cápsulas Emma abajo a la izquierda.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tiza blanca dibujando las hojas de la achicoria; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco en la mano, teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The right hand adds two chalk leaves to the chicory plant. No dialogue.
```

**B-ROLL 4 · La fila de las 8 suma una cápsula dibujada · PRODUCTO 2/5 · ■ MISMO ESPACIO que B-ROLL 1**

_adjuntá: `productoEmma.png`_ → renombrar «H79c4 B4»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a un pizarrón verde con marco de madera, suéter gris, la segunda fila suma una cápsula dibujada, la tiza apoyada debajo; frasco blanco de cápsulas Emma abajo a la izquierda.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tiza blanca apoyada debajo de la fila; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco en la mano, teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The right hand draws a short chalk line under the second row. No dialogue.
```

**B-ROLL 5 · Tercera fila: anís estrellado dibujado · PRODUCTO 3/5 · ■ MISMO ESPACIO que B-ROLL 1**

_adjuntá: `productoEmma.png`_ → renombrar «H79c4 B5»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a un pizarrón verde con marco de madera, suéter gris, tercera fila con un anís estrellado dibujado, la mano dibuja una punta; frasco blanco de cápsulas Emma abajo a la izquierda.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tiza blanca dibujando la punta del anís estrellado; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco en la mano, teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The right hand draws the last point of the star anise. No dialogue.
```

**B-ROLL 6 · La fila de las 15 suma raíz de regaliz · PRODUCTO 3/5 · Para eso, anís estrellado, que calma la sensación de gases, **y raíz de regaliz, que le da confort al revestimiento de tu estómago**. · ■ MISMO ESPACIO que B-ROLL 1**

_adjuntá: `productoEmma.png`_ → renombrar «H79c4 B6»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a un pizarrón verde con marco de madera, suéter gris, la tercera fila suma palitos de regaliz dibujados, la mano sube la tiza; frasco blanco de cápsulas Emma abajo a la izquierda.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tiza blanca levantándose del dibujo; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco en la mano, teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The right hand lifts the chalk away from the licorice sticks. No dialogue.
```

**B-ROLL 7 · Cuarta fila: cebolla morada cortada dibujada · PRODUCTO 4/5 · ■ MISMO ESPACIO que B-ROLL 1**

_adjuntá: `productoEmma.png`_ → renombrar «H79c4 B7»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a un pizarrón verde con marco de madera, suéter gris, cuarta fila con media cebolla morada dibujada, la tiza en el aire; frasco blanco de cápsulas Emma abajo a la izquierda.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tiza blanca en el aire; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco en la mano, teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The right hand holds the chalk still, then taps once below the onion. No dialogue.
```

**B-ROLL 8 · Pizarrón completo: uvas, silueta de mujer, raya · PRODUCTO 5/5 · Y resveratrol, para el equilibrio de todo tu cuerpo. Seis ingredientes, uno para cada momento del día, en cápsulas que sumás a tu rutina**. · ■ MISMO ESPACIO que B-ROLL 1**

_adjuntá: `productoEmma.png`_ → renombrar «H79c4 B8»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a un pizarrón verde con marco de madera, suéter gris, suma uvas dibujadas, abajo silueta de mujer y una raya, la mano subraya; frasco blanco de cápsulas Emma abajo a la izquierda.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tiza blanca subrayando; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco en la mano, teléfono and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The right hand underlines the bottom of the board with the chalk. No dialogue.
```

**B-ROLL 9 · La mano borra el pizarrón con un borrador · PRUEBA SOCIAL · Los productos de siempre apuntan a una sola cosa. Este te acompaña todo el día. Más de cuarenta y cinco mil mujeres ya lo eligieron**. · ■ MISMO ESPACIO que B-ROLL 1**

_adjuntá: `productoEmma.png`_ → renombrar «H79c4 B9»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a un pizarrón verde con marco de madera, suéter gris, la mano pasa un borrador blanco sobre los dibujos, imagen movida; frasco blanco de cápsulas Emma abajo a la izquierda.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) borrador blanco pasando sobre el pizarrón; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco en la mano, teléfono, tiza and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The right hand wipes the eraser across the board in one wide sweep. No dialogue.
```

**B-ROLL 10 · Pizarrón limpio, la mano levanta el frasco Emma · OFERTA · ■ MISMO ESPACIO que B-ROLL 1**

_adjuntá: `productoEmma.png`_ → renombrar «H79c4 B10»
Nanobanana:
```
ugc, POV: close-up manos de mujer frente a un pizarrón verde con marco de madera, pizarrón limpio con dos frascos de tiza dibujados, la mano izquierda levanta el frasco blanco de cápsulas Emma.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tiza blanca apoyada en el pizarrón; the left hand (frame right) frasco blanco de cápsulas Emma levantado. These are the only two objects: there is no teléfono and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. The left hand lifts the white bottle slightly toward the camera. No dialogue.
```

---

## H79 · c5 · 5 · de 4387458088184818 — Qué pasa adentro desde la primera cápsula · NIVEL SOLUCIÓN (Vocera + 3D)

Referencia **4387458088184818** · Solución. · **12 CLIPS**

12 bloques de unos 8,5 s · 1 madres y 0 derivadas · referencia 4387458088184818, nivel solución

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/4387458088184818.jpg`_ — 4387458088184818 @ 6,7 s · persona habla a cámara · sentado · frente · mujer (plano 2, 4,3-9,0 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 4,3 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/4387458088184818-P01-ANTES.jpg`_ — **B-ROLL 1** · Hook: antes, de perfil, panza inflada · 4387458088184818 @ 2,15 s (0-4,3 s)

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,8 s | La mayoría de las mujeres no saben lo rápido que Emma empieza a desinflar la panza. Esto es lo que pasa adentro de tu cuerpo en las primeras semanas. | Voceraliving (madre 1) |
| 2 | Producto 1/6 · 8,5 s | Con tu primera toma, tu cuerpo recibe seis ingredientes que trabajan juntos, todos de origen natural. | Voceraliving (madre 1) |
| 3 | Producto 2/6 · 8,5 s | Primero, la achicoria: una fibra que llega entera a tu intestino y nutre a tu flora, en vez de pasar de largo. | Voceraliving (madre 1) |
| 4 | Producto 3/6 · 8,5 s | Así que en serio entra en tu sistema y se pone a trabajar. En los primeros días, el anís estrellado te da una mano con los gases. | Voceraliving (madre 1) |
| 5 | Producto 4/6 · 8,4 s | Y la berberina mantiene pareja tu digestión, justo lo que se desordena cuando comés apurada o con estrés. | Voceraliving (madre 1) |
| 6 | Producto 5/6 · 8,4 s | A medida que tu flora vuelve al equilibrio, lo que comés avanza en vez de quedarse fermentando. | Voceraliving (madre 1) |
| 7 | Producto 6/6 · 8,7 s | Y el regaliz cuida la mucosa de tu estómago. A la semana es cuando las mujeres notan los primeros cambios. | Voceraliving (madre 1) |
| 8 | Prueba social 1/3 · 8,6 s | Se sienten más livianas después de comer y la panza amanece más chata. La pesadez de la tarde se va. | Voceraliving (madre 1) |
| 9 | Prueba social 2/3 · 8,4 s | Y ya no le tienen miedo a la cena, porque su digestión por fin volvió a fluir. Ese es el poder de seis ingredientes juntos, apuntando a la causa. | Voceraliving (madre 1) |
| 10 | Prueba social 3/3 · 8,6 s | Nueve de cada diez cuentan que se sienten más livianas después de comer, y ya la eligieron cuarenta y cinco mil mujeres, y siguen sumando. | Voceraliving (madre 1) |
| 11 | Oferta 1/2 · 8,6 s | Pero apurate, porque cada vez que se corre la voz, se agota rápido. Si todavía ves el botón de abajo, Emma está en stock, y con la promo dos por uno. | Voceraliving (madre 1) |
| 12 | Oferta 2/2 · 8,4 s | Seguramente no por mucho tiempo. Tocá abajo y probala con sesenta días de garantía. | Voceraliving (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Voceraliving (Nanobanana)

_adjuntá: `m (55).jpeg`_ → renombrar «H79c5 VoceraLiving MADRE»

```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 50 años, sweater crema, sentada en el sillón del living luminoso con ventanal y plantas, plano medio, sostiene el frasco blanco de cápsulas Emma, mira a cámara, segura. En cada mano: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada.
```

#### Bloque 1 · Hook · 8,8 s (Veo 3.1)

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "La mayoría de las mujeres no saben lo rápido que Emma empieza a desinflar la panza. Esto es lo que pasa adentro de tu cuerpo en las primeras semanas." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 2 · Producto 1/6 · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo._

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Con tu primera toma, tu cuerpo recibe seis ingredientes que trabajan juntos, todos de origen natural. Esto lo tendría que saber todo el mundo." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 3 · Producto 2/6 · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Es una de esas cosas que conviene saber._

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Primero, la achicoria: una fibra que llega entera a tu intestino y nutre a tu flora, en vez de pasar de largo. Es una de esas cosas que conviene saber." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 4 · Producto 3/6 · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Te lo digo en serio._

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Así que en serio entra en tu sistema y se pone a trabajar. En los primeros días, el anís estrellado te da una mano con los gases. Te lo digo en serio." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 5 · Producto 4/6 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica._

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Y la berberina mantiene pareja tu digestión, justo lo que se desordena cuando comés apurada o con estrés. Es algo que casi nadie te explica." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Producto 5/6 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es una de esas cosas que conviene saber. De verdad._

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "A medida que tu flora vuelve al equilibrio, lo que comés avanza en vez de quedarse fermentando. Es una de esas cosas que conviene saber. De verdad." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 7 · Producto 6/6 · 8,7 s (Veo 3.1)

_relleno (se corta al editar): Y te lo digo con conocimiento de causa._

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Y el regaliz cuida la mucosa de tu estómago. A la semana es cuando las mujeres notan los primeros cambios. Y te lo digo con conocimiento de causa." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 8 · Prueba social 1/3 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Y te lo digo con conocimiento de causa. Así es._

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Se sienten más livianas después de comer y la panza amanece más chata. La pesadez de la tarde se va. Y te lo digo con conocimiento de causa. Así es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 9 · Prueba social 2/3 · 8,4 s (Veo 3.1)

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Y ya no le tienen miedo a la cena, porque su digestión por fin volvió a fluir. Ese es el poder de seis ingredientes juntos, apuntando a la causa." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 10 · Prueba social 3/3 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Así es._

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Nueve de cada diez cuentan que se sienten más livianas después de comer, y ya la eligieron cuarenta y cinco mil mujeres, y siguen sumando. Así es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 11 · Oferta 1/2 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Posta._

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Pero apurate, porque cada vez que se corre la voz, se agota rápido. Si todavía ves el botón de abajo, Emma está en stock, y con la promo dos por uno. Posta." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 12 · Oferta 2/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica. No lo tomes a la ligera._

```
[UGC, FEMALE, 50, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Seguramente no por mucho tiempo. Tocá abajo y probala con sesenta días de garantía. Es algo que casi nadie te explica. No lo tomes a la ligera." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### B-ROLL A GENERAR · 16

**B-ROLL 1 · Hook: antes, de perfil, panza inflada · va en el BLOQUE 1 · ■ MISMA PERSONA: vuelve en B-ROLL 2**

_adjuntá: `m (41).jpeg`_ → renombrar «H79c5 B1»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 40 años de pie de perfil en el dormitorio, top deportivo gris y calza gris, panza inflada y hinchada, mira hacia abajo, no mira a cámara, agobiada y abatida. no text.
```
Veo:
```
Handheld shot. She stands in profile and exhales slowly, shoulders dropping. No dialogue.
```

**B-ROLL 2 · Hook: después, de perfil, panza chata · va en el BLOQUE 1 · ■ MISMA PERSONA que B-ROLL 1**

_adjuntá: `m (41).jpeg`_ → renombrar «H79c5 B2»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 40 años de pie de perfil en el dormitorio, top y calza grises, panza chata, espalda derecha, no mira a cámara, aliviada. no text.
```
Veo:
```
Handheld shot. She stands in profile and inhales deeply, chest lifting. No dialogue.
```

**B-ROLL 3 · Insert: la vocera toma la cápsula con agua · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll · ■ MISMO ESPACIO que el A-ROLL**

_adjuntá: `m (55).jpeg`_ → renombrar «H79c5 B3»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 50 años, sentada en un living luminoso con ventanal y plantas, sweater crema, vaso de agua y una cápsula en las manos, mira a cámara, sonriente. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) cápsula blanca entre los dedos; the left hand (frame right) vaso de agua. These are the only two objects: there is no frasco and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She raises the glass and takes the capsule with a sip of water. No dialogue.
```

**B-ROLL 4 · Manos con la raíz de achicoria · va en el BLOQUE 3**

_adjuntá: nada (sólo texto)_ → renombrar «H79c5 B4»
Nanobanana:
```
ugc, POV: close-up manos de mujer sobre una mesada gris claro, acercando un cuenco blanco con trozos secos de raíz de achicoria; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Macro static shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) stays empty, holding nothing; the left hand (frame right) sostiene el borde del cuenco blanco de achicoria. This is the only object: there is no frasco, cápsulas, rostro and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The hand slides the bowl slightly closer to camera. No dialogue.
```

**B-ROLL 5 · 3D: la cápsula se disuelve en el estómago · va en el BLOQUE 4**

_adjuntá: nada (sólo texto)_ → renombrar «H79c5 B5»
Nanobanana:
```
Render 3d: torso humano translúcido azul con el estómago iluminado, dos cápsulas blancas enteras flotando dentro, intestinos detrás, fondo oscuro. no text.
```
Veo:
```
Push in. The capsules dissolve into golden particles that drift toward the intestines. No dialogue.
```

**B-ROLL 6 · 3D: burbujas de gas que se deshacen · va en el BLOQUE 4**

_adjuntá: nada (sólo texto)_ → renombrar «H79c5 B6»
Nanobanana:
```
Render 3d: sección del intestino delgado por dentro, paredes rosadas con pliegues, burbujas de gas translúcidas verdosas atrapadas entre los pliegues, fondo oscuro. no text.
```
Veo:
```
Push in. The gas bubbles shrink and pop one by one. No dialogue.
```

**B-ROLL 7 · 3D: la flora buena gana espacio · va en el BLOQUE 5**

_adjuntá: nada (sólo texto)_ → renombrar «H79c5 B7»
Nanobanana:
```
Render 3d: bacterias buenas verdes y brillantes con forma de bastoncito cubriendo la pared del intestino, pocas esferas rojas alrededor, fondo azul oscuro. no text.
```
Veo:
```
Push in. Green bacteria multiply while the red spheres fade away. No dialogue.
```

**B-ROLL 8 · 3D insert: la comida avanza por el intestino · va en el BLOQUE 6 · A medida que tu flora vuelve al equilibrio, **lo que comés avanza en vez de quedarse fermentando**.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c5 B8»
Nanobanana:
```
Render 3d: tubo intestinal cortado a lo largo con paredes rosadas, una masa ámbar de comida en el centro lista para avanzar, fondo oscuro. no text.
```
Veo:
```
Push in. The amber food mass slides forward along the tube. No dialogue.
```

**B-ROLL 9 · 3D: la mucosa del estómago se calma · va en el BLOQUE 7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c5 B9»
Nanobanana:
```
Render 3d: pared interna del estómago rojiza e irritada, con una capa dorada brillante de mucosa que empieza a recubrirla, fondo oscuro. no text.
```
Veo:
```
Push in. The golden layer spreads and smooths the stomach wall. No dialogue.
```

**B-ROLL 10 · La vocera nota el pantalón flojo · va en el BLOQUE 8 · Se sienten más livianas después de comer y **la panza amanece más chata**. · ■ MISMA PERSONA que el a-roll**

_adjuntá: `m (55).jpeg`_ → renombrar «H79c5 B10»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 50 años, de pie en el vestidor del dormitorio, plano medio, sosteniendo con las dos manos la cintura floja del jean, mira hacia abajo, sorprendida. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) tira de la cintura del jean; the left hand (frame right) tira de la cintura del jean. These are the only two objects: there is no frasco, cápsulas and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She pulls the loose waistband away from her belly, amazed. No dialogue.
```

**B-ROLL 11 · La vocera aparta el plato pesado · va en el BLOQUE 9 · Y **ya no le tienen miedo a la cena**, porque su digestión por fin volvió a fluir. · ■ MISMA PERSONA que el a-roll**

_adjuntá: `m (55).jpeg`_ → renombrar «H79c5 B11»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 50 años, sentada a la mesa de la cocina frente a un plato de milanesas con papas fritas, mira el plato, no mira a cámara, tranquila. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) aparta el plato; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco, cápsulas and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She slides the heavy plate away with one hand and smiles calmly. No dialogue.
```

**B-ROLL 12 · Split resultado: antes, la vocera de perfil · va en el BLOQUE 9 · ■ MISMA PERSONA: vuelve en B-ROLL 13**

_adjuntá: `m (55).jpeg`_ → renombrar «H79c5 B12»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, de pie de perfil en el living, plano medio, ropa deportiva negra, encorvada, una mano sobre la panza hinchada, mira al piso, agobiada. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) apoyada sobre la panza; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco, cápsulas and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She presses her belly gently and sighs, still in profile. No dialogue.
```

**B-ROLL 13 · Split resultado: después, la vocera de perfil · va en el BLOQUE 9 · ■ MISMA PERSONA que B-ROLL 12**

_adjuntá: `m (55).jpeg`_ → renombrar «H79c5 B13»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, de pie de perfil en el living, plano medio, ropa deportiva negra, erguida, panza chata, una mano sobre el pelo, mira al frente, sonrisa amplia. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) tocando el pelo; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco, cápsulas and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She lifts her chin proudly and smooths her hair, still in profile. No dialogue.
```

**B-ROLL 14 · Mosaico de mujeres: antes/después A · va en el BLOQUE 10**

_adjuntá: `m (6).jpg`_ → renombrar «H79c5 B14»
Nanobanana:
```
ugc, iphone shot. Imagen dividida en dos mitades: la misma mujer argentina de 38 años de pie de perfil en el baño, izquierda panza inflada, derecha panza chata, ropa deportiva negra, no mira a cámara, tranquila. no text.
```
Veo:
```
Handheld shot. She stays in profile and breathes in gently. No dialogue.
```

**B-ROLL 15 · Mosaico de mujeres: antes/después B · va en el BLOQUE 10**

_adjuntá: `m (2).jpg`_ → renombrar «H79c5 B15»
Nanobanana:
```
ugc, iphone shot. Imagen dividida en dos mitades: la misma mujer argentina de 32 años de pie de perfil en un pasillo, izquierda panza hinchada, derecha panza plana, top blanco y calza gris, no mira a cámara, serena. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) alisa el top sobre la panza; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco, cápsulas, celular and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She stays in profile and smooths her top over her belly. No dialogue.
```

**B-ROLL 16 · Mosaico de mujeres: antes/después C · va en el BLOQUE 10**

_adjuntá: `m (35).jpeg`_ → renombrar «H79c5 B16»
Nanobanana:
```
ugc, iphone shot. Imagen dividida en dos mitades: la misma mujer argentina de 45 años de pie de perfil en un lavadero, izquierda panza hinchada, derecha panza plana, corpiño violeta y calza negra, no mira a cámara, calma. no text.
```
Veo:
```
Handheld shot. She stays in profile and lifts her chin with a small smile. No dialogue.
```

---

## H79 · c6 · 6 · de glov1 — ¿Dos cápsulas para desinflar? Imposible · NIVEL SOLUCIÓN (Voz en off sobre montaje UGC + 3D)

Referencia **glov1** · Solución. · **32 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/glov1.jpg`_ — glov1 @ 41,8 s · persona habla a cámara · de pie · frente · mujer (plano 22, 41,4-42,2 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 41,4 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/glov1-P01-MANO-CAPSULAS.jpg`_ — **B-ROLL 1** · mano con dos cápsulas frente al frasco Emma · glov1 @ 0,5 s (0-1 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/glov1-P02-PANZA-ESPEJO.jpg`_ — **B-ROLL 2** · mujer con anteojos mirándose la panza en el espejo del baño · glov1 @ 1,75 s (1-2,5 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/glov1-P03-SILLON-CANSADA.jpg`_ — **B-ROLL 3** · la misma mujer tirada en el sillón, cansada · glov1 @ 3,65 s (2,5-4,8 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/glov1-P04-SELFIE-DORMITORIO.jpg`_ — **B-ROLL 4** · selfie en el espejo del dormitorio, escéptica · glov1 @ 5,3 s (4,8-5,8 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/glov1-P05-CAPSULA-VASO.jpg`_ — **B-ROLL 5** · mujer sentada de perfil con una cápsula y un vaso de agua · glov1 @ 6,5 s (5,8-7,2 s)

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 194 palabras · ≈ 61-75 s · termina en «Probá Emma hoy, el link está abajo.»

```
¿Dos cápsulas al día para desinflar la panza y terminar con los gases de después de comer? Imposible. No existe un suplemento que haga todo eso.

La mayoría de los probióticos suman bacterias de afuera, pero dejan con hambre a las que ya tenés.

Pero Emma no tiene ese problema, porque trae raíz de achicoria, una fibra que le da de comer a tu flora.

Ayuda a que lo que comés no se quede trabado en el medio, y con el anís estrellado alivia los gases, para que la panza de la tarde quede tranquila.

Eso explica por qué mujeres que no sintieron nada con los probióticos de siempre de repente notan que se sienten livianas todo el día.

Por qué a la semana los jeans les cierran mejor. Por qué sus amigas les preguntan qué cambiaron. Esto no se trata de ser otra persona.

Se trata de volver a reconocerte en el espejo. Seis ingredientes de origen natural. Sólo dos cápsulas al día.

Sumate a las cuarenta y cinco mil mujeres que ya la encontraron. Y si tu cuerpo no responde, tenés sesenta días de garantía.

Probá Emma hoy, el link está abajo.
```

**Al bajar el audio:** tiene que durar ≈ 61-75 s y terminar en «Probá Emma hoy, el link está abajo.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 32

**B-ROLL 1 · mano con dos cápsulas frente al frasco Emma · HOOK · ¿**Dos cápsulas al día** para desinflar la panza y terminar con los gases de después de comer?**

_adjuntá: `productoEmma.png`_ → renombrar «H79c6 B1»
Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sobre una mesada blanca: una palma abierta con dos cápsulas blancas, detrás el frasco blanco de cápsulas Emma; no mira a cámara, sólo las manos en cuadro. Luz de día.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) stays empty, holding nothing; the left hand (frame right) dos cápsulas blancas en la palma abierta. This is the only object: there is no frasco en la mano (está apoyado detrás) and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The open palm tilts slightly, the two capsules roll toward the fingers. No dialogue.
```

**B-ROLL 2 · mujer con anteojos mirándose la panza en el espejo del baño · HOOK · ¿Dos cápsulas al día para **desinflar la panza** y terminar con los gases de después de comer? · ■ MISMA PERSONA que B-ROLL 3 · ■ MISMA PERSONA: vuelve en B-ROLL 3, B-ROLL 11 · ■ MISMO ESPACIO: vuelve en B-ROLL 11**

_adjuntá: `m (13).jpeg`_ → renombrar «H79c6 B2»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 48 años, de pie en el baño frente al espejo, remera negra, anteojos, una mano en la cintura y otra tirando de la remera; no mira a cámara, molesta.
```
Veo:
```
Handheld shot. She pulls at her shirt over her belly and frowns at the mirror. No dialogue.
```

**B-ROLL 3 · la misma mujer tirada en el sillón, cansada · HOOK · ■ MISMA PERSONA que B-ROLL 2 · ■ MISMA PERSONA: vuelve en B-ROLL 2**

_adjuntá: `m (13).jpeg`_ → renombrar «H79c6 B3»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 48 años, anteojos, apoyada de costado en el respaldo de un sillón de living, la cabeza sobre la mano; no mira a cámara, agotada. Buzo gris.
```
Veo:
```
Handheld shot. She lets her head sink into her hand and exhales, eyes half closed. No dialogue.
```

**B-ROLL 4 · selfie en el espejo del dormitorio, escéptica · HOOK · Imposible**. · ■ MISMA PERSONA que B-ROLL 26 · ■ MISMA PERSONA: vuelve en B-ROLL 26 · ■ MISMO ESPACIO que el A-ROLL**

_adjuntá: `m (16).jpg`_ → renombrar «H79c6 B4»
Nanobanana:
```
ugc, iphone selfie shot. MISMA mujer de la foto adjunta, argentina de 44 años, de pie en un dormitorio con la cama deshecha, sostiene el celular frente al espejo, selfie mirror shot, top deportivo y calzas; mira a cámara, escéptica.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) celular; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco, cápsulas and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She holds the phone to the mirror and shakes her head with a doubtful look. No dialogue.
```

**B-ROLL 5 · mujer sentada de perfil con una cápsula y un vaso de agua · HOOK · No existe un suplemento que haga todo eso**.**

_adjuntá: `m (24).jpeg`_ → renombrar «H79c6 B5»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 40 años sentada al borde de la cama, de perfil, no mira a cámara, una cápsula blanca en la palma y un vaso de agua en la otra mano; resignada.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) vaso de agua; the left hand (frame right) una cápsula blanca en la palma. These are the only two objects: there is no frasco and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She looks at the capsule in her palm, hesitates, then raises the glass slowly. No dialogue.
```

**B-ROLL 6 · manos sostienen el frasco Emma frente a cámara · HOOK**

_adjuntá: `productoEmma.png`_ → renombrar «H79c6 B6»
Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sosteniendo el frasco blanco de cápsulas Emma de frente, el frasco llena medio cuadro; no mira a cámara, sólo las manos y el torso en cuadro. Luz de día.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) frasco Emma; the left hand (frame right) frasco Emma (sostiene con las dos manos). These are the only two objects: there is no cápsulas sueltas and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. The hands tilt the bottle slightly toward the lens. No dialogue.
```

**B-ROLL 7 · mujer en la cocina mirando un frasco de probióticos genérico · DOLOR · ■ MISMO ESPACIO: vuelve en B-ROLL 30**

_adjuntá: `m (7).jpeg`_ → renombrar «H79c6 B7»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 42 años de pie, sobre una mesa de madera redonda junto a una ventana un frasco blanco de probióticos sin marca; lo aparta con la mano, no mira a cámara, desconfiada. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) frasco blanco de probióticos sin marca; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco Emma and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She pushes the generic jar aside with her fingers, unconvinced. No dialogue.
```

**B-ROLL 8 · frasco Emma abierto con raíz de achicoria detrás · PRODUCTO 1/2**

_adjuntá: `productoEmma.png`_ → renombrar «H79c6 B8»
Nanobanana:
```
ugc, iphone shot. Close-up del frasco blanco de cápsulas Emma abierto, la tapa al lado, sobre una mesada de mármol; detrás un bol con trozos de raíz de achicoria. Sin personas. Luz de día.
```
Veo:
```
Macro static shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) una cápsula blanca (entra en la segunda mitad); the left hand (frame right) stays empty, holding nothing. This is the only object: there is no cara and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. A hand enters and lifts one capsule out of the open bottle. No dialogue.
```

**B-ROLL 9 · 3D del intestino con las bacterias buenas alimentándose · PRODUCTO 1/2**

_adjuntá: nada (sólo texto)_ → renombrar «H79c6 B9»
Nanobanana:
```
Render 3d: intestino delgado visto por dentro, bacterias buenas turquesa brillantes que absorben partículas de fibra naranja a lo largo de las paredes rosadas, fondo oscuro. no text.
```
Veo:
```
Push in. Turquoise bacteria drift along the intestinal wall and absorb the glowing orange fibers. No dialogue.
```

**B-ROLL 10 · manos levantando la remera: panza inflada · PRODUCTO 2/2**

_adjuntá: nada (sólo texto)_ → renombrar «H79c6 B10»
Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sentada que levantan la remera clara para mostrar su vientre hinchado después de comer; no mira a cámara, sólo las manos y el vientre en cuadro. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) borde de la remera; the left hand (frame right) borde de la remera. These are the only two objects: there is no frasco, cápsulas and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. The hands press gently on the swollen belly, then pull the shirt back down. No dialogue.
```

**B-ROLL 11 · la mujer de anteojos tirando de la remera en el espejo del baño · PRODUCTO 2/2 · Ayuda a que lo que comés **no se quede trabado en el medio**, y con el anís estrellado alivia los gases, para que la panza de la tarde quede tranquila. · ■ MISMA PERSONA que B-ROLL 2 · ■ MISMO ESPACIO que B-ROLL 2**

_adjuntá: `m (13).jpeg`_ → renombrar «H79c6 B11»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 48 años, de pie en el baño frente al espejo, plano medio, remera negra, anteojos, ambas manos en la panza; no mira a cámara, molesta.
```
Veo:
```
Handheld shot. She presses both hands on her belly and scrunches her mouth in discomfort. No dialogue.
```

**B-ROLL 12 · 3D del colon con burbujas de gas que se disuelven · PRODUCTO 2/2 · Ayuda a que lo que comés no se quede trabado en el medio, y **con el anís estrellado alivia los gases**, para que la panza de la tarde quede tranquila.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c6 B12»
Nanobanana:
```
Render 3d: colon visto por dentro, burbujas de gas ámbar atrapadas en las paredes que se encogen y desaparecen, pliegues rojizos, fondo oscuro. no text.
```
Veo:
```
Push in. Amber gas bubbles shrink and dissolve inside the colon as the walls relax. No dialogue.
```

**B-ROLL 13 · mujer sonriendo en la cocina con el frasco Emma · PRODUCTO 2/2 · Ayuda a que lo que comés no se quede trabado en el medio, y con el anís estrellado alivia los gases, **para que la panza de la tarde quede tranquila**. · ■ MISMA PERSONA que B-ROLL 27 · ■ MISMA PERSONA: vuelve en B-ROLL 27**

_adjuntá: `m (70).jpeg` + `productoEmma.png`_ → renombrar «H79c6 B13»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 40 años, de pie en una cocina blanca, primer plano, remera negra y reloj, mirando el frasco blanco de cápsulas Emma que sostiene con las dos manos; sonriente, tranquila.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) frasco Emma; the left hand (frame right) frasco Emma (con las dos manos). These are the only two objects: there is no cápsulas sueltas and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She turns the bottle in her hands and smiles at it, relaxed. No dialogue.
```

**B-ROLL 14 · primer plano de otra mujer leyendo la etiqueta del frasco · PRODUCTO 2/2**

_adjuntá: `m (33).jpeg` + `productoEmma.png`_ → renombrar «H79c6 B14»
Nanobanana:
```
ugc, iphone shot. Primer plano de mujer argentina de 45 años sentada en un living claro, mirando hacia abajo el frasco blanco de cápsulas Emma que sostiene en la mano, serena, remera clara.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) frasco Emma; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no cápsulas sueltas and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She tilts the bottle toward her and a small smile appears. No dialogue.
```

**B-ROLL 15 · mujer escéptica tocándose la panza frente al espejo · PRUEBA SOCIAL 1/3 · Eso explica por qué **mujeres que no sintieron nada con los probióticos de siempre** de repente notan que se sienten livianas todo el día. · ■ MISMA PERSONA que B-ROLL 17 · ■ MISMA PERSONA: vuelve en B-ROLL 17**

_adjuntá: `m (15).jpg`_ → renombrar «H79c6 B15»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 46 años, de pie frente a un espejo de cuerpo entero junto a una cómoda, remera rosa, una mano en la panza; no mira a cámara, resignada.
```
Veo:
```
Handheld shot. She presses her belly with one hand and looks at her reflection, discouraged. No dialogue.
```

**B-ROLL 16 · mujer sentada en el sofá con gesto de duda · PRUEBA SOCIAL 1/3 · Eso explica por qué mujeres que **no sintieron nada con los probióticos de siempre** de repente notan que se sienten livianas todo el día.**

_adjuntá: `m (23).png`_ → renombrar «H79c6 B16»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 47 años sentada en un sofá gris, remera azul, las manos juntas sobre las rodillas, mira a cámara, entrecierra los ojos con duda, incómoda.
```
Veo:
```
Handheld shot. She squints at the camera and tilts her head, unconvinced. No dialogue.
```

**B-ROLL 17 · selfie en espejo en el living, liviana y sonriente · PRUEBA SOCIAL 1/3 · Eso explica por qué mujeres que no sintieron nada con los probióticos de siempre **de repente notan que se sienten livianas** todo el día. · ■ MISMA PERSONA que B-ROLL 15 · ■ MISMA PERSONA: vuelve en B-ROLL 15**

_adjuntá: `m (15).jpg`_ → renombrar «H79c6 B17»
Nanobanana:
```
ugc, iphone selfie shot. MISMA mujer de la foto adjunta, argentina de 46 años, de pie en el living frente a un espejo grande, top fucsia y calzas negras, sostiene el celular, selfie mirror shot; mira a cámara, sonriente, liviana.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) celular; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco, cápsulas and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She sways lightly side to side with the phone in the mirror, smiling. No dialogue.
```

**B-ROLL 18 · mujer bailando feliz en el living · PRUEBA SOCIAL 1/3 · Eso explica por qué mujeres que no sintieron nada con los probióticos de siempre de repente notan que **se sienten livianas todo el día**.**

_adjuntá: `m (36).jpeg`_ → renombrar «H79c6 B18»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 55 años bailando de pie en un living luminoso con un brazo en alto, blusa floreada y pollera, mira a cámara, riéndose, entusiasmada.
```
Veo:
```
Handheld shot. She dances with one arm raised, laughing toward the camera. No dialogue.
```

**B-ROLL 19 · mujer sonriendo con las manos en la cintura, jeans cómodos · PRUEBA SOCIAL 2/3**

_adjuntá: `m (63).jpeg`_ → renombrar «H79c6 B19»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 42 años de pie en un dormitorio, blusa clara y jeans, las manos en la cintura, mira a cámara, sonriente, cómoda.
```
Veo:
```
Handheld shot. She smooths her jeans at the waist and smiles at the camera. No dialogue.
```

**B-ROLL 20 · mujer sorprendida con las manos en la boca · PRUEBA SOCIAL 2/3 · Por qué **sus amigas les preguntan qué cambiaron**.**

_adjuntá: `m (14).jpg`_ → renombrar «H79c6 B20»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 38 años de pie en un living, remera marrón, ambas manos sobre la boca, mira a cámara, emocionada y sorprendida.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) sobre la boca; the left hand (frame right) sobre la boca. These are the only two objects: there is no objetos and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. Her hands fly to her mouth and her eyes widen with joy. No dialogue.
```

**B-ROLL 21 · mujer en el baño con las manos en la panza, pensativa · PRUEBA SOCIAL 2/3 · Esto no se trata de ser otra persona**. · ■ MISMA PERSONA que B-ROLL 22 · ■ MISMA PERSONA: vuelve en B-ROLL 22**

_adjuntá: `m (2).jpeg`_ → renombrar «H79c6 B21»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 50 años de pie en un baño frente al lavatorio, buzo gris, las manos apoyadas en la panza; no mira a cámara, seria, pensativa.
```
Veo:
```
Handheld shot. She rests her hands on her belly and breathes out slowly, pensive. No dialogue.
```

**B-ROLL 22 · la misma mujer riendo a carcajadas con las manos juntas · PRUEBA SOCIAL 3/3 · Se trata de **volver a reconocerte en el espejo**. · ■ MISMA PERSONA que B-ROLL 21 · ■ MISMA PERSONA: vuelve en B-ROLL 21**

_adjuntá: `m (2).jpeg`_ → renombrar «H79c6 B22»
Nanobanana:
```
ugc, iphone selfie shot. MISMA mujer de la foto adjunta, argentina de 50 años de pie en un living luminoso, remera negra, las manos juntas sobre el pecho, mira a cámara, riéndose feliz, aliviada.
```
Veo:
```
Handheld shot. She claps her hands together and laughs out loud at the camera. No dialogue.
```

**B-ROLL 23 · frasco Emma sobre fondo claro de estudio · PRUEBA SOCIAL 3/3 · Seis ingredientes de origen natural**.**

_adjuntá: `productoEmma.png`_ → renombrar «H79c6 B23»
Nanobanana:
```
ugc, iphone shot. Close-up del frasco blanco de cápsulas Emma de frente sobre una mesada clara, fondo liso color crema, sin personas ni objetos alrededor. Luz suave de estudio.
```
Veo:
```
Macro static shot. The bottle stays still while soft light drifts across its surface. No dialogue.
```

**B-ROLL 24 · los ingredientes naturales sobre una mesada · PRUEBA SOCIAL 3/3 · Seis ingredientes **de origen natural**.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c6 B24»
Nanobanana:
```
ugc, iphone shot. Close-up de ingredientes naturales sobre una mesada de mármol: anís estrellado, raíz de achicoria, raíz de regaliz y un bol con polvo amarillo; sin personas. Luz de día. no text.
```
Veo:
```
Handheld shot. Slow lateral move across the whole ingredients on the counter. No dialogue.
```

**B-ROLL 25 · el frasco Emma acostado con dos cápsulas al lado · PRUEBA SOCIAL 3/3 · Sólo dos cápsulas al día**.**

_adjuntá: `productoEmma.png`_ → renombrar «H79c6 B25»
Nanobanana:
```
ugc, iphone shot. Close-up del frasco blanco de cápsulas Emma acostado sobre una mesa de madera, dos cápsulas blancas sueltas delante, una taza y un tejido crema al fondo. Sin personas. Luz cálida.
```
Veo:
```
Macro static shot. The two capsules sit still as warm light shifts over the table. No dialogue.
```

**B-ROLL 26 · selfie en el espejo levantando la remera, sonriente · OFERTA 1/2 · ■ MISMA PERSONA que B-ROLL 4 · ■ MISMA PERSONA: vuelve en B-ROLL 4 · ■ MISMO ESPACIO que el A-ROLL**

_adjuntá: `m (16).jpg`_ → renombrar «H79c6 B26»
Nanobanana:
```
ugc, iphone selfie shot. MISMA mujer de la foto adjunta, de pie en un dormitorio, plano medio, selfie mirror shot, levanta el top con una mano y sostiene el celular, mira al celular, aliviada.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) celular; the left hand (frame right) borde del top deportivo. These are the only two objects: there is no frasco and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She lifts her top slightly and laughs at her reflection. No dialogue.
```

**B-ROLL 27 · mujer levantando la remera mostrando el vientre, sonriendo · OFERTA 1/2 · ■ MISMA PERSONA que B-ROLL 13 · ■ MISMA PERSONA: vuelve en B-ROLL 13**

_adjuntá: `m (70).jpeg`_ → renombrar «H79c6 B27»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 40 años de pie en un dormitorio, plano medio, remera negra levantada con una mano sobre el vientre, reloj en la muñeca; mira abajo, sonriente, aliviada.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) borde de la remera; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She looks down at her belly and smiles, lifting the shirt a little. No dialogue.
```

**B-ROLL 28 · mujer ofreciendo el frasco Emma a cámara · OFERTA 1/2 · Sumate a las cuarenta y cinco mil mujeres que **ya la encontraron**. · ■ MISMO ESPACIO: vuelve en B-ROLL 31**

_adjuntá: `m (16).jpg` + `productoEmma.png`_ → renombrar «H79c6 B28»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, de pie en un living luminoso con cortinas claras, close-up del torso, sin cara, top rosado, sostiene el frasco blanco de cápsulas Emma con las dos manos.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) frasco Emma; the left hand (frame right) frasco Emma (con las dos manos). These are the only two objects: there is no cápsulas sueltas and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She pushes the bottle slightly toward the lens, steady. No dialogue.
```

**B-ROLL 29 · mujer con las manos en la panza, pensativa · OFERTA 1/2 · Y si tu cuerpo no responde**, tenés sesenta días de garantía.**

_adjuntá: `m (12).jpg`_ → renombrar «H79c6 B29»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, argentina de 44 años de pie, plano medio, remera lila y short deportivo, las manos sobre el vientre, mira hacia abajo; preocupada, atenta a su cuerpo.
```
Veo:
```
Handheld shot. She looks down and rests both hands on her belly, thoughtful. No dialogue.
```

**B-ROLL 30 · varios frascos Emma sobre una mesa de madera · OFERTA 1/2 · Y si tu cuerpo no responde, tenés **sesenta días de garantía**. · ■ MISMO ESPACIO que B-ROLL 7**

_adjuntá: `productoEmma.png`_ → renombrar «H79c6 B30»
Nanobanana:
```
ugc, iphone shot. Tres frascos blancos de cápsulas Emma sobre una mesa de madera redonda junto a una ventana, uno al fondo enfocado y dos grandes en primer plano; sin personas. Luz de día.
```
Veo:
```
Handheld shot. Slow push toward the bottle in the back as the front bottles drift out of frame. No dialogue.
```

**B-ROLL 31 · la mujer del dormitorio sosteniendo el frasco a cámara, sonriendo · OFERTA 2/2 · Probá Emma hoy**, el link está abajo. · ■ MISMO ESPACIO que B-ROLL 28**

_adjuntá: `m (16).jpg` + `productoEmma.png`_ → renombrar «H79c6 B31»
Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta, de pie en un living luminoso con cortinas claras, close-up del frasco blanco de cápsulas Emma sostenido con las dos manos cerca de cámara; arriba asoma la boca sonriente, sin cara.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) frasco Emma; the left hand (frame right) frasco Emma (con las dos manos). These are the only two objects: there is no cápsulas sueltas and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She holds the bottle steady and smiles toward the lens. No dialogue.
```

**B-ROLL 32 · frasco Emma entre flores y cápsulas, plano de cierre · OFERTA 2/2 · Probá Emma hoy, el link está abajo**.**

_adjuntá: `productoEmma.png`_ → renombrar «H79c6 B32»
Nanobanana:
```
ugc, iphone shot. Close-up del frasco blanco de cápsulas Emma de frente sobre una mesa crema, cápsulas blancas sueltas alrededor, un florero con flores claras detrás a la derecha; sin personas. Luz suave de día.
```
Veo:
```
Handheld shot. Slow push toward the bottle while the flower petals stir. No dialogue.
```

---

## H79 · c7 · 7 · de glov2 — La hinchazón habla · ANIMADO (3D estilo Pixar, personajes que hablan)

Referencia **glov2** · Solución. · **14 CLIPS**

14 bloques de unos 8,5 s · 11 madres y 3 derivadas · referencia glov2, nivel solución

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/glov2.jpg`_ — glov2 @ 1,2 s · render_3d full · frente (plano 1 de 12).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/glov2-P02-INTESTINO-TRISTE.jpg`_ — **B-ROLL 1** · Intestino triste y apretado · glov2 @ 6,3 s (2,3-10,3 s)

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | Soy la hinchazón detrás de tu panza inflada. Hace años que te inflo. | Hinchazon (madre 1) |
| 2 | Dolor 1/5 · 8,5 s | Me aseguro de que comas y te infles, de que el pantalón apriete y de que la panza nunca baje. | Hinchazoninfla (derivada de Hinchazon 1) |
| 3 | Dolor 2/5 · 8,4 s | Soy el té de manzanilla. Te calmo la panza un rato, pero no toco lo que en realidad te infla. | Temanzanilla (madre 2) |
| 4 | Dolor 3/5 · 8,4 s | Soy el laxante. Te vacío a la fuerza unas horas, mientras la hinchazón vuelve en la próxima comida. | Laxante (madre 3) |
| 5 | Dolor 4/5 · 8,4 s | Soy el probiótico común. Traigo bacterias, pero nadie les da de comer y paso de largo. | Probiotico (madre 4) |
| 6 | Dolor 5/5 · 8,4 s | Soy el agua con limón en ayunas. Me ves en todos lados, pero paso por tu panza y nunca toco la causa. | Agualimon (madre 5) |
| 7 | Producto 1/5 · 8,6 s | Soy la raíz de achicoria. Soy fibra prebiótica: les doy de comer a las bacterias buenas que viven en tu panza. | Achicoria (madre 6) |
| 8 | Producto 2/5 · 8,5 s | Soy el anís estrellado. Ayudo a aliviar los gases para que tu digestión sea más liviana. | Anis (madre 7) |
| 9 | Producto 3/5 · 8,6 s | Soy la raíz de regaliz. Mimo por dentro las paredes de tu estómago. | Regaliz (madre 8) |
| 10 | Producto 4/5 · 8,7 s | Soy la berberina. Apoyo el equilibrio de tu digestión. | Berberina (madre 9) |
| 11 | Producto 5/5 · 8,7 s | Y nosotras somos la quercetina y el resveratrol. Cuidamos tu salud intestinal y a tu cuerpo entero. | Quercetinaresveratrol (madre 10) |
| 12 | Prueba social 1/2 · 8,4 s | Soy Emma. Los tengo a todos. Nunca más te vas a preguntar por qué se te infla la panza cuando comés. | Emma (madre 11) |
| 13 | Prueba social 2/2 · 8,6 s | Ni vas a gastar otro mes en cosas que nunca tocan la causa. Y te doy sesenta días de garantía para demostrártelo. | Emmapulgar (derivada de Emma 11) |
| 14 | Oferta · 8,4 s | Gracias a mí, cuarenta y cinco mil mujeres se volvieron a sentir livianas. Ahora estoy en dos por uno. Tocá abajo para probarme. | Emmalink (derivada de Emma 11) |

### Orden de trabajo

#### Paso 1 · madre — Hinchazon (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 Hinchazon MADRE»

```
Render 3d: personaje animado estilo Pixar, una burbuja de gas verdosa con cara de villano, sonrisa pícara y bracitos cruzados, flotando en un intestino rosado, luz cálida, de frente, mira a cámara. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber._

```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Soy la hinchazón detrás de tu panza inflada. Hace años que te inflo. Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 2 · derivada de Hinchazon — Hinchazoninfla (Nanobanana)

_copia de «H79c7 Hinchazon MADRE»_ → renombrar «H79c7 HinchazonInfla»

```
Sobre «Hinchazon»: mismo intestino, misma luz, la burbuja igual; ahora más inflada, bracitos abiertos, mira a cámara, burlona. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 2 · Dolor 1/5 · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Y te lo digo con conocimiento de causa. Es así, de verdad._

```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Me aseguro de que comas y te infles, de que el pantalón apriete y de que la panza nunca baje. Y te lo digo con conocimiento de causa. Es así, de verdad." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 3 · madre — Temanzanilla (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 TeManzanilla MADRE»

```
Render 3d: personaje animado estilo Pixar, una taza de té de manzanilla con cara amable y culpable y bracitos, apoyada sobre un pliegue rosado de un intestino, luz cálida, de frente, mira a cámara. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 3 · Dolor 2/5 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica. Pensalo un segundo._

```
[UGC, FEMALE, 60, ARGENTINIAN.] Audioline: "Soy el té de manzanilla. Te calmo la panza un rato, pero no toco lo que en realidad te infla. Es algo que casi nadie te explica. Pensalo un segundo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 4 · madre — Laxante (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 Laxante MADRE»

```
Render 3d: personaje animado estilo Pixar, un blíster de pastillas laxantes con cara apurada y nerviosa, ojos grandes y bracitos, parado sobre un pliegue rosado de un intestino, luz cálida tenue, de frente, mira a cámara. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 4 · Dolor 3/5 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Eso es lo que quiero que entiendas. Ojo con esto._

```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Soy el laxante. Te vacío a la fuerza unas horas, mientras la hinchazón vuelve en la próxima comida. Eso es lo que quiero que entiendas. Ojo con esto." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 5 · madre — Probiotico (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 Probiotico MADRE»

```
Render 3d: personaje animado estilo Pixar, un frasco genérico de probiótico con cara despistada y bracitos abiertos, flotando entre bacterias de colores en un intestino, luz cálida, de frente, mira a cámara. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 5 · Dolor 4/5 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Y esto le pasa a muchísima gente. Te lo cuento tal cual es._

```
[UGC, MALE, 30, ARGENTINIAN.] Audioline: "Soy el probiótico común. Traigo bacterias, pero nadie les da de comer y paso de largo. Y esto le pasa a muchísima gente. Te lo cuento tal cual es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 6 · madre — Agualimon (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 AguaLimon MADRE»

```
Render 3d: personaje animado estilo Pixar, un vaso de agua con rodaja de limón, cara presumida y bracitos, apoyado sobre un pliegue rosado de un intestino, luz cálida, de frente, mira a cámara. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 6 · Dolor 5/5 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Lo digo con total tranquilidad. Sin vueltas._

```
[UGC, FEMALE, 30, ARGENTINIAN.] Audioline: "Soy el agua con limón en ayunas. Me ves en todos lados, pero paso por tu panza y nunca toco la causa. Lo digo con total tranquilidad. Sin vueltas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 7 · madre — Achicoria (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 Achicoria MADRE»

```
Render 3d: personaje animado estilo Pixar, una raíz de achicoria con hojitas, cara amable y bracitos, de pie entre bacterias buenas felices en un intestino, luz dorada, de frente, mira a cámara, sonriente. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 7 · Producto 1/5 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Lo repito porque importa mucho. Te juro._

```
[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: "Soy la raíz de achicoria. Soy fibra prebiótica: les doy de comer a las bacterias buenas que viven en tu panza. Lo repito porque importa mucho. Te juro." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 8 · madre — Anis (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 Anis MADRE»

```
Render 3d: personaje animado estilo Pixar, una estrella de anís con cara sabia, bigote y bracitos, flotando en un intestino entre burbujas de gas que se deshacen, luz dorada, de frente, mira a cámara, sonriente. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 8 · Producto 2/5 · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Y nadie te lo dice así de claro. Escuchá bien lo que te digo._

```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Soy el anís estrellado. Ayudo a aliviar los gases para que tu digestión sea más liviana. Y nadie te lo dice así de claro. Escuchá bien lo que te digo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 9 · madre — Regaliz (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 Regaliz MADRE»

```
Render 3d: personaje animado estilo Pixar, una raíz de regaliz con cara tranquila y anteojitos, ojos grandes y bracitos, recostada sobre la pared rosada de un estómago, luz dorada cálida, de frente, mira a cámara, serena. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 9 · Producto 3/5 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber._

```
[UGC, MALE, 60, ARGENTINIAN.] Audioline: "Soy la raíz de regaliz. Mimo por dentro las paredes de tu estómago. Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 10 · madre — Berberina (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 Berberina MADRE»

```
Render 3d: personaje animado estilo Pixar, una ramita de agracejo con bayas rojas y cara decidida, ojos grandes y bracitos, de pie dentro de un intestino, luz dorada cálida, de frente, mira a cámara, segura. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 10 · Producto 4/5 · 8,7 s (Veo 3.1)

_relleno (se corta al editar): Es algo que se repite muchísimo. Mirá lo que te estoy diciendo. Es importante que lo sepas. Así es._

```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Soy la berberina. Apoyo el equilibrio de tu digestión. Es algo que se repite muchísimo. Mirá lo que te estoy diciendo. Es importante que lo sepas. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 11 · madre — Quercetinaresveratrol (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 QuercetinaResveratrol MADRE»

```
Render 3d: personajes animados estilo Pixar, una cebolla morada y un racimo de uvas con caras simpáticas, de pie y abrazados en un intestino, plano medio, luz dorada, mirando a cámara, sonrientes; habla la cebolla. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 11 · Producto 5/5 · 8,7 s (Veo 3.1)

_relleno (se corta al editar): Y te lo digo con conocimiento de causa. Así es._

```
[UGC, FEMALE, 30, ARGENTINIAN.] Audioline: "Y nosotras somos la quercetina y el resveratrol. Cuidamos tu salud intestinal y a tu cuerpo entero. Y te lo digo con conocimiento de causa. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 12 · madre — Emma (Nanobanana)

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 Emma MADRE»

```
Render 3d: personaje animado estilo Pixar, el frasco blanco de cápsulas Emma con cara alegre y bracitos, de pie en un intestino sano, luz dorada, de frente, mira a cámara, sonriente. La etiqueta, tal cual la foto adjunta. perfect lipsync. NO BLUR, 9:16.
```

#### Bloque 12 · Prueba social 1/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Prestale atención a esto. Te lo digo en serio._

```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Soy Emma. Los tengo a todos. Nunca más te vas a preguntar por qué se te infla la panza cuando comés. Prestale atención a esto. Te lo digo en serio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 13 · derivada de Emma — Emmapulgar (Nanobanana)

_copia de «H79c7 Emma MADRE»_ → renombrar «H79c7 EmmaPulgar»

```
Sobre «Emma»: mismo intestino brillante, misma luz, el frasco igual; ahora con un bracito hace pulgar arriba, mira a cámara, orgulloso. perfect lipsync. NO BLUR, 9:16.
```

#### Bloque 13 · Prueba social 2/2 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Vale la pena que lo escuches. Es así._

```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Ni vas a gastar otro mes en cosas que nunca tocan la causa. Y te doy sesenta días de garantía para demostrártelo. Vale la pena que lo escuches. Es así." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 14 · derivada de Emma — Emmalink (Nanobanana)

_copia de «H79c7 Emma MADRE»_ → renombrar «H79c7 EmmaLink»

```
Sobre «Emma»: mismo intestino brillante, misma luz, el frasco igual; ahora señala hacia abajo con un bracito, mira a cámara, entusiasmado. perfect lipsync. NO BLUR, 9:16.
```

#### Bloque 14 · Oferta · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Así de simple._

```
[UGC, FEMALE, 35, ARGENTINIAN.] Audioline: "Gracias a mí, cuarenta y cinco mil mujeres se volvieron a sentir livianas. Ahora estoy en dos por uno. Tocá abajo para probarme. Así de simple." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### B-ROLL A GENERAR · 1

**B-ROLL 1 · Intestino triste y apretado · va en el BLOQUE 2 · ■ MISMO ESPACIO que el A-ROLL**

_adjuntá: nada (sólo texto)_ → renombrar «H79c7 B1»
Nanobanana:
```
Render 3d: personaje animado estilo Pixar, un intestino delgado pálido con cara triste y agobiada, ojos grandes y bracitos, se abraza la panza hinchada, encogido, dentro de un intestino por dentro, luz cálida tenue, fondo oscuro. no text. NO BLUR, 9:16.
```
Veo:
```
Push in. The small sad intestine character hugs its swollen belly and trembles slightly. No dialogue.
```

---

## H79 · c8 · 8 · de ref-aqo1l — Pódcast de dos amigas · NIVEL SOLUCIÓN (Falso pódcast)

Referencia **ref-aqo1l** · Solución. · **16 CLIPS**

16 bloques de unos 8,5 s · 2 madres y 0 derivadas · referencia ref-aqo1l, nivel solución

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/ref-aqo1l.jpg`_ — ref-aqo1l @ 53,6 s · persona habla a cámara · sentado · frente · mujer (plano 11, 51,2-56,0 s): es nuestro a-roll.

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | Bueno, conseguí Emma. Hace semanas que vengo hablando de esto a los gritos. Mis amigas ya le dicen «la pastilla de la panza chata». | Ana (madre 1) |
| 2 | Dolor 1/3 · 8,4 s | Esto se trata de acompañar tu digestión. ¿Y viste esos tés detox que te tienen todo el día corriendo al baño? | Ana (madre 1) |
| 3 | Dolor 2/3 · 8,4 s | Sí, los probé todos, y la mitad no te hacen bien. | Sofi (madre 2) |
| 4 | Dolor 3/3 · 8,6 s | Exacto, esto no es eso. Simplemente ayuda a tu digestión a hacer lo que tiene que hacer: que lo que comés avance en vez de quedarse ahí inflándote. | Ana (madre 1) |
| 5 | Semilla de consecuencia 1/2 · 8,4 s | ¿Y cómo funciona, en realidad? | Sofi (madre 2) |
| 6 | Semilla de consecuencia 2/2 · 8,4 s | Va a la verdadera razón por la que te inflás, que es la flora intestinal desequilibrada. | Ana (madre 1) |
| 7 | Producto 1/4 · 8,4 s | Si te faltan bacterias buenas, lo que comés fermenta y se hace gas. Y la berberina ayuda a ordenar tu digestión. | Ana (madre 1) |
| 8 | Producto 2/4 · 8,5 s | Eso no lo sabía. | Sofi (madre 2) |
| 9 | Producto 3/4 · 8,6 s | Y acá está la clave. Un probiótico común te trae bacterias, pero no les da de comer. | Ana (madre 1) |
| 10 | Producto 4/4 · 8,4 s | Este suma achicoria: su fibra les da de comer a tus bacterias de siempre. Además de anís estrellado, para los gases. | Ana (madre 1) |
| 11 | Prueba social 1/3 · 8,4 s | O sea que no es uno de esos que te alivian una hora y después vuelve todo. | Sofi (madre 2) |
| 12 | Prueba social 2/3 · 8,5 s | Para nada. Es sentirte liviana todo el día. Y honestamente, lo principal para mí es que se me fue el miedo a comer afuera. | Ana (madre 1) |
| 13 | Prueba social 3/3 · 8,4 s | Esa cosa de pensar todo el tiempo qué me va a inflar, simplemente se fue. | Ana (madre 1) |
| 14 | Oferta 1/3 · 8,6 s | Bueno, eso me vendría bárbaro. | Sofi (madre 2) |
| 15 | Oferta 2/3 · 8,5 s | Así que, chicas, si tienen curiosidad pero no quieren andar con laxantes y todo eso, de verdad vale la pena. | Ana (madre 1) |
| 16 | Oferta 3/3 · 8,9 s | Y esta es la versión que trae los seis ingredientes juntos. Hoy la promo es dos por uno y tenés sesenta días de garantía. ¡Vayan a verlo! | Ana (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Ana (Nanobanana)

_adjuntá: `m (30).jpeg`_ → renombrar «H79c8 Ana MADRE»

```
ugc, podcast shot, plano frontal. MISMA mujer de la foto adjunta, argentina de 40 años, conjunto verde bosque, sentada en un sillón rosa, estudio de pódcast, micrófono delante, sostiene el frasco blanco de cápsulas Emma, mira a cámara, entusiasmada. En cada mano: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Pensalo un segundo._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Bueno, conseguí Emma. Hace semanas que vengo hablando de esto a los gritos. Mis amigas ya le dicen «la pastilla de la panza chata». Pensalo un segundo." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 2 · Dolor 1/3 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Esto se trata de acompañar tu digestión. ¿Y viste esos tés detox que te tienen todo el día corriendo al baño? Es algo que casi nadie te explica." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 4 · Dolor 3/3 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Así es._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Exacto, esto no es eso. Simplemente ayuda a tu digestión a hacer lo que tiene que hacer: que lo que comés avance en vez de quedarse ahí inflándote. Así es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Semilla de consecuencia 2/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Lo digo con total tranquilidad. Te lo cuento tal cual es._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Va a la verdadera razón por la que te inflás, que es la flora intestinal desequilibrada. Lo digo con total tranquilidad. Te lo cuento tal cual es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 7 · Producto 1/4 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Eso es lo que quiero que entiendas._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Si te faltan bacterias buenas, lo que comés fermenta y se hace gas. Y la berberina ayuda a ordenar tu digestión. Eso es lo que quiero que entiendas." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 9 · Producto 3/4 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Mirá lo que te estoy diciendo. Es más común de lo que parece. Es así._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Y acá está la clave. Un probiótico común te trae bacterias, pero no les da de comer. Mirá lo que te estoy diciendo. Es más común de lo que parece. Es así." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 10 · Producto 4/4 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es más común de lo que parece._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Este suma achicoria: su fibra les da de comer a tus bacterias de siempre. Además de anís estrellado, para los gases. Es más común de lo que parece." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 12 · Prueba social 2/3 · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Escuchá bien lo que te digo._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Para nada. Es sentirte liviana todo el día. Y honestamente, lo principal para mí es que se me fue el miedo a comer afuera. Escuchá bien lo que te digo." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 13 · Prueba social 3/3 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Prestale atención a esto. Vale la pena que lo escuches. Es un punto clave._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Esa cosa de pensar todo el tiempo qué me va a inflar, simplemente se fue. Prestale atención a esto. Vale la pena que lo escuches. Es un punto clave." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 15 · Oferta 2/3 · 8,5 s (Veo 3.1)

_relleno (se corta al editar): No es un detalle menor. Es así, de verdad._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Así que, chicas, si tienen curiosidad pero no quieren andar con laxantes y todo eso, de verdad vale la pena. No es un detalle menor. Es así, de verdad." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 16 · Oferta 3/3 · 8,9 s (Veo 3.1)

_relleno (se corta al editar): Quedate con esto._

```
[UGC, FEMALE, 40, ARGENTINIAN.] MANOS, del primer al último cuadro, sin cambiar nunca: su mano derecha (a la izquierda del cuadro) sostiene el frasco blanco de cápsulas Emma a la altura del pecho; su mano izquierda (a la derecha del cuadro) queda vacía, sin agarrar nada. Es el único objeto. Queda en SU mano todo el clip: no se suelta, no cambia de mano, no se apoya ni flota. Audioline: "Y esta es la versión que trae los seis ingredientes juntos. Hoy la promo es dos por uno y tenés sesenta días de garantía. ¡Vayan a verlo! Quedate con esto." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 2 · madre — Sofi (Nanobanana)

_adjuntá: `m (45).jpeg`_ → renombrar «H79c8 Sofi MADRE»

```
ugc, podcast shot, plano medio. MISMA mujer de la foto adjunta, argentina de 44 años, camisa verde, sentada en un sillón beige, estudio de pódcast, micrófono delante, manos sobre las piernas, mirando a su amiga, curiosa. no text.
```

#### Bloque 3 · Dolor 2/3 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Te lo digo en serio._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Sí, los probé todos, y la mitad no te hacen bien. Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Te lo digo en serio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 5 · Semilla de consecuencia 1/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Y te lo digo con conocimiento de causa. Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. De verdad._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "¿Y cómo funciona, en realidad? Y te lo digo con conocimiento de causa. Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. De verdad." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 8 · Producto 2/4 · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Lo repito porque importa mucho. Y nadie te lo dice así de claro. Esto conviene tenerlo claro. Es algo que se repite muchísimo. Posta._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Eso no lo sabía. Lo repito porque importa mucho. Y nadie te lo dice así de claro. Esto conviene tenerlo claro. Es algo que se repite muchísimo. Posta." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 11 · Prueba social 1/3 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es importante que lo sepas. Por eso te lo quiero contar. Fijate bien en esto._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "O sea que no es uno de esos que te alivian una hora y después vuelve todo. Es importante que lo sepas. Por eso te lo quiero contar. Fijate bien en esto." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 14 · Oferta 1/3 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): No hay que darle más vueltas. No lo tomes a la ligera. Seguime un segundo más. Tenelo muy en cuenta. Guardate este dato._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Bueno, eso me vendría bárbaro. No hay que darle más vueltas. No lo tomes a la ligera. Seguime un segundo más. Tenelo muy en cuenta. Guardate este dato." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

---

## H79 · c9 · 9 · de ref-aqp2 — Línea de tiempo del desinflarse · NIVEL SOLUCIÓN (Línea de tiempo con voz en off + 3D)

Referencia **ref-aqp2** · Solución. · **48 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/ref-aqp2.jpg`_ — ref-aqp2 @ 1,0 s · persona mira a cámara SIN hablar · de pie · frente · hombre (plano 1 de 47).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/ref-aqp2-P02-RELOJ-ARENA.jpg`_ — **B-ROLL 2** · Reloj de arena con esferas · ref-aqp2 @ 2,95 s (2-3,9 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/ref-aqp2-P03-PANZA-GLOBO.jpg`_ — **B-ROLL 3** · Vientre 3D de perfil, panza como globo · ref-aqp2 @ 5,1 s (3,9-6,3 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h79/ref-aqp2-P04-MANANA-CORTINAS.jpg`_ — **B-ROLL 4** · Mujer abre las cortinas, mañana liviana · ref-aqp2 @ 6,85 s (6,3-7,4 s)

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 298 palabras · ≈ 93-115 s · termina en «Probala sin riesgo y mirá cómo se siente tu cuerpo cuando no está inflado.»

```
¿Qué tan rápido pueden unas cápsulas digestivas desinflar la panza que se te pone como un globo después de comer? Esta es la línea de tiempo.

Desde la primera cápsula, le das a tu cuerpo seis ingredientes de origen natural.

Raíz de achicoria, quercetina, berberina, resveratrol, anís estrellado y raíz de regaliz.

Juntos empiezan a destrabar lo que lleva tiempo quieto en tu intestino, fermentando y haciéndose gas. Y acá es donde se pone interesante.

En los primeros días, la achicoria empieza a alimentar a tus bacterias buenas y el anís estrellado empieza a calmar los gases.

La pesadez de después de comer se empieza a ir. A la semana, tu digestión empieza a fluir en vez de quedarse trabada.

Muchas mujeres dicen que andan más livianas y que la panza amanece un poco más chata.

Y el regaliz va más profundo: suaviza tu estómago por dentro. Esa panza inflada que ves en el espejo cada noche se está yendo.

Tu energía cambia y ya no te arrastrás a la tarde.

A las dos semanas, las mujeres notan cambios reales: comen y no se inflan, van al baño con regularidad y el cuerpo se siente más liviano.

La berberina sigue cuidando el equilibrio de tu digestión, mientras la quercetina cuida tu salud intestinal.

Y te sentís mejor en tu día, porque cuando tu digestión funciona, todo funciona mejor y tu cuerpo por fin vuelve a estar de tu lado.

Eso hacen seis ingredientes digestivos trabajando en equipo. Cuidate, por favor: apenas alguien lo recomienda, se agota rápido.

Mientras el botón de compra siga abajo, hay stock, pero seguramente no por mucho tiempo. Viene dos frascos al precio de uno, y sesenta días de garantía.

Probala sin riesgo y mirá cómo se siente tu cuerpo cuando no está inflado.
```

**Al bajar el audio:** tiene que durar ≈ 93-115 s y terminar en «Probala sin riesgo y mirá cómo se siente tu cuerpo cuando no está inflado.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 48

**B-ROLL 1 · Torso 3D con el intestino naranja · HOOK**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B1»
Nanobanana:
```
Render 3d: torso de mujer semitransparente visto de frente, el intestino iluminado en naranja por el gas acumulado y la panza hinchada, órganos grises alrededor, fondo oscuro. no text.
```
Veo:
```
Push in. The orange glow inside the gut pulses slowly. No dialogue.
```

**B-ROLL 2 · Reloj de arena con esferas · HOOK · ■ MISMO ESPACIO: vuelve en B-ROLL 25**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B2»
Nanobanana:
```
Render 3d: reloj de arena de vidrio transparente con esferas blancas y algunas naranjas cayendo hacia abajo, sobre un fondo turquesa oscuro con burbujas. no text.
```
Veo:
```
Push in. White and orange spheres fall slowly through the hourglass neck. No dialogue.
```

**B-ROLL 3 · Vientre 3D de perfil, panza como globo · HOOK**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B3»
Nanobanana:
```
Render 3d: vientre de mujer visto de perfil, la panza inflada como un globo con un halo amarillo de gas por dentro, silueta translúcida, fondo oscuro. no text.
```
Veo:
```
Push in. The swollen belly slowly expands and the yellow glow shimmers. No dialogue.
```

**B-ROLL 4 · Mujer abre las cortinas, mañana liviana · PRODUCTO 1/7**

_adjuntá: `m (72).jpeg`_ → renombrar «H79c9 B4»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 38 años de pie junto a la ventana de su dormitorio, camisón claro, abre las cortinas con las dos manos, no mira a cámara, aliviada y sonriente. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) borde de la cortina derecha; the left hand (frame right) borde de la cortina izquierda (al final, las suelta y estira los brazos). These are the only two objects: there is no frasco, celular and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She pulls the curtains open and stretches her arms toward the light. No dialogue.
```

**B-ROLL 5 · Pared del intestino con luz dorada · PRODUCTO 1/7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B5»
Nanobanana:
```
Render 3d: pared interior del intestino rosada con vellosidades, filamentos de luz dorada y partículas brillantes que fluyen entre ellas, vista de cerca, fondo oscuro. no text.
```
Veo:
```
Push in. Golden light threads flow along the intestinal wall. No dialogue.
```

**B-ROLL 6 · Manos con ramitas de berberis · PRODUCTO 2/7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B6»
Nanobanana:
```
ugc, POV: close-up de las manos de una mujer que sostienen ramitas de berberis con bayas rojas frente a un arbusto; sólo las manos en cuadro, sin cara. no text.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) ramitas de berberis con bayas rojas; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco, cara and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. The hand gently turns the berberis twig toward the camera. No dialogue.
```

**B-ROLL 7 · Anís estrellado sobre tabla · PRODUCTO 2/7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B7»
Nanobanana:
```
ugc, iphone shot. Estrellas de anís secas esparcidas sobre una tabla de madera rústica, con unas pocas ramitas de hojas verdes al costado, close-up, luz natural. no text.
```
Veo:
```
Macro static shot. A hand slides one star anise slightly into frame. No dialogue.
```

**B-ROLL 8 · Raíces de regaliz sobre madera · PRODUCTO 2/7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B8»
Nanobanana:
```
ugc, iphone shot. Raíces de regaliz marrones y astillas de raíz sobre una mesa de madera rústica, con unas hojas verdes al costado, close-up, luz natural. no text.
```
Veo:
```
Macro static shot. A hand nudges a licorice root into place. No dialogue.
```

**B-ROLL 9 · Macro de cebolla morada · PRODUCTO 2/7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B9»
Nanobanana:
```
ugc, iphone shot. Macro de una cebolla morada cortada al medio sobre una tabla negra, capas brillantes y húmedas, fondo oscuro desenfocado, luz suave lateral. no text.
```
Veo:
```
Macro static shot. A drop of water slides down the cut onion layers. No dialogue.
```

**B-ROLL 10 · Achicoria con flores celestes · PRODUCTO 2/7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B10»
Nanobanana:
```
ugc, iphone shot. Matas de achicoria con hojas verdes largas y flores celestes abiertas, close-up, creciendo en una huerta bajo luz natural suave, nadie en cuadro. no text.
```
Veo:
```
Handheld shot. The camera moves slowly across the chicory leaves and blue flowers. No dialogue.
```

**B-ROLL 11 · Racimo de uvas negras · PRODUCTO 2/7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B11»
Nanobanana:
```
ugc, iphone shot. Racimo de uvas negras con hojas de parra sobre una mesa de madera clara, close-up, algunas uvas partidas mostrando la pulpa. no text.
```
Veo:
```
Macro static shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) tallo del racimo de uvas negras (entra desde el borde); the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco, cara and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. A hand slides the grape cluster slightly closer. No dialogue.
```

**B-ROLL 12 · Torso azul con puntos de luz · PRODUCTO 3/7 · Juntos empiezan a destrabar lo que lleva tiempo quieto** en tu intestino, fermentando y haciéndose gas.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B12»
Nanobanana:
```
Render 3d: torso translúcido azul con el intestino por dentro, puntos de luz amarilla que viajan y empiezan a romper los nudos de comida detenida, fondo oscuro. no text.
```
Veo:
```
Push in. Yellow points of light travel along the gut and break the knots. No dialogue.
```

**B-ROLL 13 · Intestino con masa oscura y gas · PRODUCTO 3/7 · Juntos empiezan a destrabar lo que lleva tiempo quieto en tu intestino, **fermentando y haciéndose gas**.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B13»
Nanobanana:
```
Render 3d: intestino grueso por dentro con una masa oscura de comida detenida que fermenta y suelta burbujas de gas doradas, vista de cerca, fondo oscuro. no text.
```
Veo:
```
Push in. Golden gas bubbles rise slowly from the dark mass. No dialogue.
```

**B-ROLL 14 · Estómago e intestinos quietos color hielo · PRODUCTO 3/7 · Juntos empiezan a destrabar **lo que lleva tiempo quieto en tu intestino**, fermentando y haciéndose gas.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B14»
Nanobanana:
```
Render 3d: estómago e intestinos translúcidos color hielo, quietos y apretados bajo las costillas, con pequeñas burbujas de gas inmóviles entre los pliegues, fondo oscuro. no text.
```
Veo:
```
Push in. The frozen-looking gut barely moves, tiny bubbles tremble. No dialogue.
```

**B-ROLL 15 · Mujer sorprendida, manos en las mejillas · PRODUCTO 4/7**

_adjuntá: `m (53).jpeg`_ → renombrar «H79c9 B15»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 45 años de pie en su cocina, con las dos manos en las mejillas, mira a cámara con la boca abierta, entusiasmada y sorprendida. no text.
```
Veo:
```
Handheld shot. She widens her eyes and raises her eyebrows in surprise. No dialogue.
```

**B-ROLL 16 · Bacterias buenas verdes en el intestino · PRODUCTO 4/7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B16»
Nanobanana:
```
Render 3d: intestino por dentro con bacterias buenas verdes que se multiplican y brillan sobre la pared, ondas suaves de luz verde que se expanden, fondo oscuro. no text.
```
Veo:
```
Push in. Green bacteria multiply and soft light rings spread outward. No dialogue.
```

**B-ROLL 17 · Rostro de perfil, alivio · PRODUCTO 4/7**

_adjuntá: `m (57).jpeg`_ → renombrar «H79c9 B17»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 40 años sentada en su living, primer plano de perfil, manos sobre la falda, mira hacia la ventana, aliviada y serena. no text.
```
Veo:
```
Handheld shot. She breathes out slowly and her shoulders relax. No dialogue.
```

**B-ROLL 18 · Intestino delgado con flujo rosado · PRODUCTO 5/7 · A la semana, tu digestión empieza a fluir en vez de quedarse trabada**.**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B18»
Nanobanana:
```
Render 3d: abdomen translúcido con el intestino delgado enrollado en rosa, el contenido fluyendo suavemente por dentro y avanzando sin trabarse, fondo verde azulado oscuro. no text.
```
Veo:
```
Push in. Pink contents flow smoothly along the coiled intestine. No dialogue.
```

**B-ROLL 19 · Mujer sentada en el sofá, liviana · PRUEBA SOCIAL 1/5 · ■ MISMO ESPACIO que el A-ROLL**

_adjuntá: `m (73).jpeg`_ → renombrar «H79c9 B19»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 50 años sentada en el borde del sofá gris del living, blusa verde oliva sin mangas y pantalón claro, mira a cámara, sonriente y liviana. no text.
```
Veo:
```
Handheld shot. She shifts her weight lightly and smiles toward the camera. No dialogue.
```

**B-ROLL 20 · Mujer de perfil, panza más chata · PRUEBA SOCIAL 1/5 · Muchas mujeres dicen que andan más livianas y que **la panza amanece un poco más chata**.**

_adjuntá: `m (54).jpeg`_ → renombrar «H79c9 B20»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 42 años de pie y de perfil en su living, top corto verde oscuro y jeans, se mira la panza chata, no mira a cámara, contenta. no text.
```
Veo:
```
Handheld shot. She glances down at her flat belly and smooths it with one hand. No dialogue.
```

**B-ROLL 21 · Estómago por dentro con capa protectora · PRODUCTO 6/7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B21»
Nanobanana:
```
Render 3d: estómago por dentro, la pared interna cubierta por una capa suave y brillante que la protege, tonos rojizos tranquilos, vista de cerca, fondo oscuro. no text.
```
Veo:
```
Push in. A soft glossy layer spreads over the stomach lining. No dialogue.
```

**B-ROLL 22 · Selfie en espejo de noche, panza inflada · PRODUCTO 6/7 · ■ MISMA PERSONA: vuelve en B-ROLL 23**

_adjuntá: `m (51).jpeg`_ → renombrar «H79c9 B22»
Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina de 40 años de pie, de noche frente al espejo del baño, remera ajustada, se toca la panza inflada y mira a cámara, selfie mirror shot, agobiada. no text.
```
Veo:
```
Handheld shot. She presses her swollen belly with one hand and sighs. No dialogue.
```

**B-ROLL 23 · Misma mujer, panza más chata y sonriente · PRODUCTO 6/7 · ■ MISMA PERSONA que B-ROLL 22**

_adjuntá: `m (51).jpeg`_ → renombrar «H79c9 B23»
Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina de 40 años de pie, de noche frente al espejo del baño, remera ajustada, apoya la mano suelta sobre la panza chata, mira a cámara, selfie mirror shot, aliviada y sonriente. no text.
```
Veo:
```
Handheld shot. She smiles and rests her hand loosely on her flat belly. No dialogue.
```

**B-ROLL 24 · Selfie en el espejo del baño con celular · PRODUCTO 6/7 · Esa panza inflada que ves en el espejo cada noche se está yendo**.**

_adjuntá: `m (69).jpeg`_ → renombrar «H79c9 B24»
Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina de 47 años de pie frente al espejo de su baño, selfie mirror shot, sostiene el celular y se toca la mejilla con la otra mano, mira a cámara, sonriente. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) celular que sostiene delante del espejo; the left hand (frame right) apoyada en la mejilla. These are the only two objects: there is no frasco and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She tilts her head against her hand and smiles at the mirror. No dialogue.
```

**B-ROLL 25 · Reloj de arena casi vacío, agua clara · PRODUCTO 6/7 · ■ MISMO ESPACIO que B-ROLL 2**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B25»
Nanobanana:
```
Render 3d: reloj de arena de vidrio casi vacío, el agua azul clara termina de caer hacia abajo con unas pocas burbujas, sobre un fondo turquesa oscuro con burbujas. no text.
```
Veo:
```
Push in. The last clear water drips through the hourglass neck. No dialogue.
```

**B-ROLL 26 · Burbujas de gas que se disuelven · PRODUCTO 6/7**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B26»
Nanobanana:
```
Render 3d: tubo de vidrio con un racimo de burbujas oscuras de gas que se disuelve mientras una hoja verde luminosa lo libera, vista de cerca, fondo oscuro. no text.
```
Veo:
```
Push in. The dark gas bubbles dissolve around a glowing green leaf. No dialogue.
```

**B-ROLL 27 · Mujer riendo en la cocina con una taza · PRUEBA SOCIAL 2/5 · Tu energía cambia** y ya no te arrastrás a la tarde.**

_adjuntá: `m (67).jpeg`_ → renombrar «H79c9 B27»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 52 años de pie en su cocina, camisa verde y taza amarilla de café en la mano, se ríe a carcajadas, no mira a cámara, entusiasmada. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) taza amarilla de café; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no frasco, celular and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She laughs out loud and lifts the yellow mug slightly. No dialogue.
```

**B-ROLL 28 · Mujer en el escritorio con energía · PRUEBA SOCIAL 2/5 · Tu energía cambia y **ya no te arrastrás a la tarde**. · ■ MISMA PERSONA que B-ROLL 29 · ■ MISMA PERSONA: vuelve en B-ROLL 29, B-ROLL 30, B-ROLL 31**

_adjuntá: `m (65).jpeg`_ → renombrar «H79c9 B28»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 55 años sentada en un escritorio con laptop y papeles, remera violeta, ríe con los ojos cerrados, no mira a cámara, tranquila y con energía. no text.
```
Veo:
```
Handheld shot. She laughs with her eyes closed and leans back in the chair. No dialogue.
```

**B-ROLL 29 · Selfie cercana, serena · PRUEBA SOCIAL 3/5 · A las dos semanas, las mujeres notan cambios reales**: comen y no se inflan, van al baño con regularidad y el cuerpo se siente más liviano. · ■ MISMA PERSONA que B-ROLL 28 · ■ MISMA PERSONA: vuelve en B-ROLL 28**

_adjuntá: `m (65).jpeg`_ → renombrar «H79c9 B29»
Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina de 55 años sentada en su living con sofá, en primer plano, remera violeta, mira a cámara, sonriente y serena, como contando con calma lo que le pasó. no text.
```
Veo:
```
Handheld shot. She smiles at the camera and nods slightly. No dialogue.
```

**B-ROLL 30 · Mujer frente al espejo del baño · PRUEBA SOCIAL 3/5 · ■ MISMA PERSONA que B-ROLL 28**

_adjuntá: `m (65).jpeg`_ → renombrar «H79c9 B30»
Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina de 55 años de pie en su baño de azulejos con toallas, plano medio, selfie mirror shot, sostiene el celular y se toca el mentón, mira al espejo, contenta. no text.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) celular frente al espejo; the left hand (frame right) toca el mentón, sin objeto. These are the only two objects: there is no frasco and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She touches her chin and smiles at her reflection. No dialogue.
```

**B-ROLL 31 · Mujer girando en el living, liviana · PRUEBA SOCIAL 3/5 · A las dos semanas, las mujeres notan cambios reales: comen y no se inflan, van al baño con regularidad y **el cuerpo se siente más liviano**. · ■ MISMA PERSONA que B-ROLL 28 · ■ MISMO ESPACIO que el A-ROLL**

_adjuntá: `m (65).jpeg`_ → renombrar «H79c9 B31»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 55 años de pie en el living con sofá gris, remera violeta y jeans, gira hacia un costado con la panza chata, no mira a cámara, sonriente y liviana. no text.
```
Veo:
```
Handheld shot. She spins lightly to one side with a big smile. No dialogue.
```

**B-ROLL 32 · Tubo de vidrio con esfera dorada · PRODUCTO 7/7 · La berberina sigue cuidando el equilibrio de tu digestión**, mientras la quercetina cuida tu salud intestinal. · ■ MISMO ESPACIO: vuelve en B-ROLL 33**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B32»
Nanobanana:
```
Render 3d: dentro de un tubo de vidrio transparente, una esfera dorada brillante rodeada de una masa blanca que empieza a deshacerse, sobre fondo azul oscuro. no text.
```
Veo:
```
Push in. The golden sphere glows as the white mass starts to dissolve. No dialogue.
```

**B-ROLL 33 · Esfera luminosa que se resquebraja · PRODUCTO 7/7 · La berberina sigue cuidando el equilibrio de tu digestión, mientras **la quercetina cuida tu salud intestinal**. · ■ MISMO ESPACIO que B-ROLL 32**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B33»
Nanobanana:
```
Render 3d: dentro del mismo tubo de vidrio sobre fondo azul oscuro, la esfera luminosa se resquebraja y suelta partículas amarillas que flotan alrededor. no text.
```
Veo:
```
Push in. The glowing sphere cracks and yellow particles drift outward. No dialogue.
```

**B-ROLL 34 · Vientre con zona roja que se calma · PRUEBA SOCIAL 4/5**

_adjuntá: nada (sólo texto)_ → renombrar «H79c9 B34»
Nanobanana:
```
Render 3d: vientre translúcido de mujer, una zona roja inflamada del intestino que se calma y se vuelve verde suave, ramificaciones luminosas alrededor, fondo oscuro. no text.
```
Veo:
```
Push in. The red inflamed area slowly fades into soft green. No dialogue.
```

**B-ROLL 35 · Mujer se estira sentada en la cama · PRUEBA SOCIAL 4/5 · Y **te sentís mejor en tu día**, porque cuando tu digestión funciona, todo funciona mejor y tu cuerpo por fin vuelve a estar de tu lado. · ■ MISMA PERSONA: vuelve en B-ROLL 36 · ■ MISMO ESPACIO: vuelve en B-ROLL 36**

_adjuntá: `m (71).jpeg`_ → renombrar «H79c9 B35»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 57 años sentada en su cama, plano medio, remera blanca con mangas oscuras, estira los brazos hacia arriba con los ojos cerrados, relajada y descansada. no text.
```
Veo:
```
Handheld shot. She stretches her arms up and smiles with her eyes closed. No dialogue.
```

**B-ROLL 36 · Misma mujer en la cama, mira a cámara · PRUEBA SOCIAL 4/5 · Y te sentís mejor en tu día, porque **cuando tu digestión funciona**, todo funciona mejor y tu cuerpo por fin vuelve a estar de tu lado. · ■ MISMA PERSONA que B-ROLL 35 · ■ MISMO ESPACIO que B-ROLL 35**

_adjuntá: `m (71).jpeg`_ → renombrar «H79c9 B36»
Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina de 57 años sentada derecha en su cama, remera blanca con mangas oscuras, brazos sobre las sábanas, mira a cámara, sonriente y tranquila. no text.
```
Veo:
```
Handheld shot. She smiles at the camera and gives a small nod. No dialogue.
```

**B-ROLL 37 · Selfie con auriculares en una galería · PRUEBA SOCIAL 4/5 · Y te sentís mejor en tu día, porque **cuando tu digestión funciona, todo funciona mejor** y tu cuerpo por fin vuelve a estar de tu lado. · ■ MISMA PERSONA: vuelve en B-ROLL 38 · ■ MISMO ESPACIO que el A-ROLL**

_adjuntá: `m (56).jpeg`_ → renombrar «H79c9 B37»
Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina de 50 años caminando dentro de una galería comercial, plano medio con los locales detrás, cárdigan beige y auriculares grandes, mira a cámara, serena y sonriente. no text.
```
Veo:
```
Handheld shot. She walks a step forward and smiles at the camera. No dialogue.
```

**B-ROLL 38 · Misma mujer, más cerca, mira a cámara · PRUEBA SOCIAL 4/5 · Y te sentís mejor en tu día, porque cuando tu digestión funciona, todo funciona mejor y **tu cuerpo por fin vuelve a estar de tu lado**. · ■ MISMA PERSONA que B-ROLL 37 · ■ MISMO ESPACIO que el A-ROLL**

_adjuntá: `m (56).jpeg`_ → renombrar «H79c9 B38»
Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina de 50 años de pie y quieta dentro de una galería comercial, sólo cara y hombros, cárdigan beige y auriculares grandes, mira a cámara, entusiasmada. no text. plano muy cercano, like snapshot low-angle.
```
Veo:
```
Handheld shot. She stays still, raises her eyebrows and smiles warmly. No dialogue.
```

**B-ROLL 39 · Frasco Emma rodeado de ingredientes · PRUEBA SOCIAL 5/5 · ■ MISMO ESPACIO: vuelve en B-ROLL 40, B-ROLL 48**

_adjuntá: `productoEmma.png`_ → renombrar «H79c9 B39»
Nanobanana:
```
ugc, iphone shot. Close-up del frasco blanco de cápsulas Emma de pie sobre una mesada de mármol blanco con luz suave, rodeado de estrellas de anís, raíz de regaliz y hojas verdes.
```
Veo:
```
Macro static shot. Star anise and green leaves float up slightly around the bottle. No dialogue.
```

**B-ROLL 40 · Manos sostienen el frasco Emma · PRUEBA SOCIAL 5/5 · ■ MISMO ESPACIO que B-ROLL 39**

_adjuntá: `productoEmma.png`_ → renombrar «H79c9 B40»
Nanobanana:
```
ugc, POV: close-up manos de mujer sostienen el frasco blanco de cápsulas Emma frente a la cámara, una mano arriba y otra abajo, sobre una mesada de mármol blanco; sólo las manos en cuadro, el frasco llena medio cuadro.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tapa del frasco Emma, sostenido desde arriba; the left hand (frame right) base del frasco Emma, sostenido desde abajo. These are the only two objects: there is no cápsulas, cara and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. The hands turn the bottle slightly toward the camera. No dialogue.
```

**B-ROLL 41 · Mujer toma una cápsula con agua · PRUEBA SOCIAL 5/5 · ■ MISMA PERSONA: vuelve en B-ROLL 42 · ■ MISMO ESPACIO: vuelve en B-ROLL 42**

_adjuntá: `m (62).jpeg` + `productoEmma.png`_ → renombrar «H79c9 B41»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 46 años sentada a la mesa del comedor, suéter beige, se lleva una cápsula a la boca, vaso de agua en la otra mano, frasco Emma detrás, no mira a cámara, tranquila.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) una cápsula blanca entre los dedos, cerca de la boca; the left hand (frame right) vaso de agua. These are the only two objects: there is no frasco en la mano (está apoyado en la mesa) and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She places the capsule in her mouth and raises the glass. No dialogue.
```

**B-ROLL 42 · Misma mujer bebe el vaso de agua · PRUEBA SOCIAL 5/5 · Cuidate, por favor: apenas alguien lo recomienda, **se agota rápido**. · ■ MISMA PERSONA que B-ROLL 41 · ■ MISMO ESPACIO que B-ROLL 41**

_adjuntá: `m (62).jpeg` + `productoEmma.png`_ → renombrar «H79c9 B42»
Nanobanana:
```
ugc, iphone shot. Mujer argentina de 46 años sentada a la mesa de su comedor, suéter beige, bebe agua del vaso con los ojos cerrados, el frasco blanco de cápsulas Emma a un costado, no mira a cámara, aliviada.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) stays empty, holding nothing; the left hand (frame right) vaso de agua en la boca. This is the only object: there is no cápsula, frasco en la mano and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. She drinks the water and lowers the glass slowly. No dialogue.
```

**B-ROLL 43 · Manos muestran el frasco Emma · OFERTA 1/2 · ■ MISMO ESPACIO: vuelve en B-ROLL 44**

_adjuntá: `productoEmma.png`_ → renombrar «H79c9 B43»
Nanobanana:
```
ugc, POV: close-up manos de mujer sostienen de frente el frasco blanco de cápsulas Emma, una mano arriba y otra abajo, en una cocina luminosa de fondo claro; sólo las manos, el frasco llena medio cuadro.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tapa del frasco Emma, desde arriba; the left hand (frame right) base del frasco Emma, desde abajo. These are the only two objects: there is no cara, cápsulas and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. The hands present the bottle and tilt it slightly. No dialogue.
```

**B-ROLL 44 · Frasco Emma más cerca de cámara · OFERTA 1/2 · Mientras el botón de compra siga abajo, hay stock, pero **seguramente no por mucho tiempo**. · ■ MISMO ESPACIO que B-ROLL 43**

_adjuntá: `productoEmma.png`_ → renombrar «H79c9 B44»
Nanobanana:
```
ugc, POV: close-up manos de mujer acercan a la cámara el frasco blanco de cápsulas Emma, la tapa sujeta desde arriba y la base desde abajo, en una cocina luminosa de fondo claro; sólo las manos.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) tapa del frasco Emma; the left hand (frame right) base del frasco Emma. These are the only two objects: there is no cara, cápsulas and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. The hands push the bottle slowly toward the camera. No dialogue.
```

**B-ROLL 45 · Dos frascos Emma sobre el mármol · OFERTA 1/2 · ■ MISMO ESPACIO: vuelve en B-ROLL 46**

_adjuntá: `productoEmma.png`_ → renombrar «H79c9 B45»
Nanobanana:
```
ugc, iphone shot. Close-up de dos frascos blancos de cápsulas Emma apoyados de lado sobre una mesada de mármol blanco con una maceta pequeña al fondo, luz de día.
```
Veo:
```
Macro static shot. Soft daylight shifts slowly over the two bottles. No dialogue.
```

**B-ROLL 46 · Mano levanta un frasco, otros dos detrás · OFERTA 1/2 · ■ MISMO ESPACIO que B-ROLL 45**

_adjuntá: `productoEmma.png`_ → renombrar «H79c9 B46»
Nanobanana:
```
ugc, POV: close-up manos de mujer levantan un frasco blanco de cápsulas Emma, con otros dos frascos detrás sobre una mesada de mármol blanco con una maceta; sólo las manos, el frasco llena medio cuadro.
```
Veo:
```
Handheld POV. HANDS, from the first to the last frame, never changing: the right hand (frame left) frasco Emma levantado, sujeto por la tapa; the left hand (frame right) stays empty, holding nothing. This is the only object: there is no cara, cápsulas and nothing else. It stays in ITS hand the whole clip: it is never dropped, never switches hands, is never set down and never floats. A hand lifts the bottle from the table. No dialogue.
```

**B-ROLL 47 · Mujer sostiene el frasco ante la cara · OFERTA 2/2 · Probala sin riesgo y mirá cómo se siente tu cuerpo** cuando no está inflado.**

_adjuntá: `m (68).jpeg` + `productoEmma.png`_ → renombrar «H79c9 B47»
Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina de 58 años sentada a su mesa, primer plano, sostiene el frasco blanco de cápsulas Emma frente a su cara, mirada por encima del frasco, sonriente.
```
Veo:
```
Handheld shot. HANDS, from the first to the last frame, never changing: the right hand (frame left) frasco Emma sostenido a la altura de la cara; the left hand (frame right) puño cerrado apoyado cerca del hombro. These are the only two objects: there is no cápsulas and nothing else. Each one stays in ITS hand the whole clip: nothing is dropped, switches hands, is set down or floats. She lowers the bottle a little and smiles at the camera. No dialogue.
```

**B-ROLL 48 · Frasco Emma solo, centrado · OFERTA 2/2 · ■ MISMO ESPACIO que B-ROLL 39**

_adjuntá: `productoEmma.png`_ → renombrar «H79c9 B48»
Nanobanana:
```
ugc, iphone shot. Close-up del frasco blanco de cápsulas Emma de pie, solo y centrado, sobre una mesada de mármol blanco con luz suave, fondo claro desenfocado.
```
Veo:
```
Macro static shot. Soft light glides slowly over the bottle. No dialogue.
```

---

## ESTADO DE LOS CONTROLES

### qa_reno 24-11: TANDA OK

- **H79** — qa_tanda 8/8 · qa_cruzado ok · sync_bloques 71/71 · qa_prompts_imagen 154/154 · qa_coherencia 9/9 · planos_vs_prompts sólo avisos.
- **c4** — los números y rótulos del pizarrón se ponen en edición (la imagen va sin texto).
- **c7** — el b-roll P02 se puede descartar si no hace falta.
- **c9** — el reloj de arena va como b-roll; la calle de la referencia pasa a ser una galería.

