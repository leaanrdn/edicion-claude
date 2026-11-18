# MENTRA — H74 · doc de producción

Las **6 piezas** de H74, una tanda **propia** (sin winner por slot, sin referencias salvo la forma de c4) para el público **consciente del problema**: el que ya sabe que tiene el pitido y ya probó taparlo. Cliente promedio = 45 años. Guión aprobado por Leandro (12-11).

> Gemelo del PDF `MENTRA-H74-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se hace** — Seis formatos distintos sobre el mismo público: **c1** pizarrón faceless (sólo la mano que señala) · **c2** text-stack mudo con música · **c3** dualcast en la garita · **c4** vox-pop de siete bocas (calca la FORMA de la ref keWQ: «Mi ___.» → «Todo.» → tarjetas) · **c5** talking-head con cartel de las 3 cosas · **c6** pantalla partida en el hook.

**Voz y avatares** — c1 voz de hombre de 45 sin cara · c2 sin voz (él, h RICARDO) · c3 guardia 47 (h ROBERTO) con la VO de un compañero de 44 (h ALBERTO) · c4 siete bocas de 42 a 55 (h RAMIRO, m BEATRIZ, h Gustavo, m ELSA, h JORGE, m LILIANA, m SUSANA) · c5 mecánico 48 (h DANIEL) · c6 enfermera 44 (m CLAUDIA). Todos los avatares son archivos sueltos de **Downloads/AVATARS**, ninguno repetido, todos «sin canas». Cada madre de a-roll de una persona lleva avatar + **productoMentra.png** con el gotero visible.

**Qué cambia / excepciones** — **c1** no lleva avatar ni frasco real (gotero sólo dibujado, sin letras) y se genera en **Omni 10 s ×1**. **c4** no lleva gotero en las bocas (aparece en el logo y la endcard). Las dos son excepciones que el coordinador le consulta a Leandro. **c3**: las dos voces son de hombre (declarado, se separan por edad y por estar la VO fuera de cuadro). El texto de las tarjetas de c2 y c4 y el split de c6 se arman en **edición**, nunca en el prompt.

**Endcard** — **NUEVA** (Leandro 12-11: «crea tu la endcard, no recicles»): la genera aparte el coordinador (§ 5 del guión); no está en este documento.

**Cuánto se genera** — c1 6 bloques Omni · c2 3 clips mudos · c3 9 bloques + 6 b-roll · c4 7 bocas (14 envíos) · c5 9 bloques + 8 b-roll · c6 7 bloques + 5 b-roll. A-roll Veo 3.1 Lite LP ×2, b-roll ×1.

## LAS 6 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| H74 · c1 | propia | Faceless · pizarrón, sólo la mano que señala (Omni 10 s) | 6 bloques + 0 clips |
| H74 · c2 | propia | Faceless · text-stack mudo + música | 0 bloques + 3 clips |
| H74 · c3 | propia | Dualcast · guardia en la garita, VO compañero | 9 bloques + 6 clips |
| H74 · c4 | keWQ (forma) | Vox-pop · siete bocas en macro | 7 bloques + 0 clips |
| H74 · c5 | propia | Talking-head · mecánico + cartel de las 3 cosas | 9 bloques + 8 clips |
| H74 · c6 | propia | Pantalla partida · enfermera en el dormitorio | 7 bloques + 5 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## H74 · c1 · 1 · FACELESS · PIZARRÓN · «Dejé de pelearme con el pitido»

Tanda propia · pizarrón faceless · **EL CICLO** · ~45 s. · **6 CLIPS**

6 bloques de unos 10,7 s · 1 madres y 4 derivadas

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 10,5 s | Dejé de pelearme con el pitido y ahí bajó. Cuanto más lo peleaba de noche, más fuerte lo escuchaba al otro día. | Pizarra en blanco (madre 1) |
| 2 | Dolor · 10,8 s | Es un círculo que se repite. Un día de estrés te deja la cabeza a mil, a la noche te cuesta dormirte, y con el cansancio el zumbido se oye más. | Pizarra en blanco (madre 1) |
| 3 | Semilla de consecuencia · 10,8 s | Y al día siguiente estás más nervioso, así que el círculo da otra vuelta. Cada vuelta lo hace un poco más grande, y la noche pasa a ser la peor parte. | Pizarra en blanco (madre 1) |
| 4 | Producto · 10,5 s | A mí ese círculo me lo cortó Mentra. Trae Melisa, que baja el estrés que se te acumula de noche, justo la hora en la que el pitido más se agranda. | Pizarra en blanco (madre 1) |
| 5 | Producto + prueba social · 10,8 s | Y trae Ginkgo biloba para las venitas del oído interno, de donde sale el ruido, y les abre el paso. Hoy me duermo enseguida, como cada vez más gente. | Pizarra en blanco (madre 1) |
| 6 | Oferta + cta · 10,5 s | Si estás adentro de ese círculo, se puede cortar. Tenés el link abajo, con sesenta días de garantía. | Pizarra en blanco (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Pizarra en blanco (Nanobanana)

```
Plano frontal cerrado de una pizarra blanca de pared sobre un escritorio, ocupando todo el cuadro, COMPLETAMENTE EN BLANCO: sin ningún dibujo, letra, número ni marca. Desde abajo a la derecha entra SOLO una mano de hombre de unos 45 años con el dedo índice señalando, sin marcador ni nada en la mano; nadie en cuadro salvo la mano. Plano cerrado, frontal y perpendicular de la pizarra llenando el cuadro, luz pareja. no ui. no blur.
```

#### Bloque 1 · Hook · 10,5 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Eso es lo que quiero que entiendas._

```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Dejé de pelearme con el pitido y ahí bajó. Cuanto más lo peleaba de noche, más fuerte lo escuchaba al otro día. Esto lo tendría que saber todo el mundo. Eso es lo que quiero que entiendas." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala el oído y después las ondas rojas del pitido. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 2 · Dolor · 10,8 s (Veo 3.1)

_relleno (se corta al editar): Es una de esas cosas que conviene saber. Así es._

```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Es un círculo que se repite. Un día de estrés te deja la cabeza a mil, a la noche te cuesta dormirte, y con el cansancio el zumbido se oye más. Es una de esas cosas que conviene saber. Así es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala ESTRÉS, después DORMÍS MAL y después PITIDO. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 3 · Semilla de consecuencia · 10,8 s (Veo 3.1)

_relleno (se corta al editar): Y te lo digo con conocimiento de causa._

```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y al día siguiente estás más nervioso, así que el círculo da otra vuelta. Cada vuelta lo hace un poco más grande, y la noche pasa a ser la peor parte. Y te lo digo con conocimiento de causa." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala la flecha roja que vuelve al principio, y después el oído. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 4 · Producto · 10,5 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica. Te juro._

```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "A mí ese círculo me lo cortó Mentra. Trae Melisa, que baja el estrés que se te acumula de noche, justo la hora en la que el pitido más se agranda. Es algo que casi nadie te explica. Te juro." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala la hoja de melisa y después la línea que corta el círculo. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 5 · Producto + prueba social · 10,8 s (Veo 3.1)

_relleno (se corta al editar): Y esto le pasa a muchísima gente. Posta._

```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y trae Ginkgo biloba para las venitas del oído interno, de donde sale el ruido, y les abre el paso. Hoy me duermo enseguida, como cada vez más gente. Y esto le pasa a muchísima gente. Posta." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala la hoja de ginkgo y después el oído. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Oferta + cta · 10,5 s (Veo 3.1)

_relleno (se corta al editar): Lo digo con total tranquilidad. Lo repito porque importa mucho. Es así, de verdad._

```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Si estás adentro de ese círculo, se puede cortar. Tenés el link abajo, con sesenta días de garantía. Lo digo con total tranquilidad. Lo repito porque importa mucho. Es así, de verdad." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala el círculo abierto y después la flecha que sale. No modificar pizarra. no man on screen, just hand. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 2 · derivada de Pizarra en blanco — Oído con ondas (Nanobanana)

```
Sobre «Pizarra en blanco»: misma pizarra, encuadre, luz y mano. Se suma SOLO un dibujo a marcador negro: un oído de perfil grande al centro, con ondas en zigzag en MARCADOR ROJO saliendo de adentro y el rótulo PITIDO arriba. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

#### Paso 3 · derivada de Pizarra en blanco — Círculo (Nanobanana)

```
Sobre «Pizarra en blanco»: misma pizarra, encuadre, luz y mano. Pizarra borrada, con un DIBUJO nuevo a marcador negro: el oído de perfil chiquito al centro y alrededor un círculo de tres flechas curvas en MARCADOR ROJO que pasan por los rótulos ESTRÉS, DORMÍS MAL y PITIDO y vuelven al principio. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

#### Paso 4 · derivada de Pizarra en blanco — Hojas y corte (Nanobanana)

```
Sobre «Círculo»: misma pizarra, encuadre, luz y mano. NADA SE REDIBUJA. Se suman SOLO una hoja de melisa y otra de ginkgo en MARCADOR VERDE y una línea que corta el círculo. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

#### Paso 5 · derivada de Pizarra en blanco — Círculo abierto (Nanobanana)

```
Sobre «Pizarra en blanco»: misma pizarra, encuadre, luz y mano. Pizarra borrada, con un DIBUJO nuevo a marcador negro: el círculo de flechas ahora ABIERTO, con una flecha que sale hacia afuera, y chiquito a un costado un frasco de gotero dibujado con el mismo trazo, SIN NINGUNA LETRA en la etiqueta. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

---

## H74 · c2 · 2 · FACELESS · TEXT-STACK MUDO · «A los 45 nadie me avisó» 🧪 TEST

Tanda propia · text-stack mudo 🧪 TEST · **NOSTALGIA** · ~28 s. · **3 CLIPS + VO**

### CLIPS MUDOS A GENERAR · 3 (Nanobanana → Veo, 3-4 s)

**01 · él de perfil en la ventana con el mate · [HEADER · EL LOOP] — **VIDEO** · ~8 s · estilo: filmado por otro, plano medio de perfil, la lluvia afuera**

Nanobanana:
```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 46 años, sin canas, buzo gris, de pie y de perfil junto a la ventana del living, mirando por el vidrio, sosteniendo un mate; afuera llueve. Plano medio, melancólico.
```
Veo:
```
Handheld shot. He stands in profile by the living room window holding a mate, looking at the rain outside, and takes a slow sip. Mouth closed. No dialogue.
```

**02 · close-up de su mano con el mate y las gotas en el vidrio · [LA PILA] — **VIDEO** · ~8 s · estilo: macro, sólo la mano**

Nanobanana:
```
ugc, iphone shot. Close-up de las manos de un hombre sosteniendo un mate junto a la ventana del living; detrás, gotas de lluvia en el vidrio desenfocado; sólo las manos en cuadro. no text.
```
Veo:
```
Macro static shot. The hand holding the mate stays still while raindrops slowly run down the glass behind it. No dialogue.
```

**03 · el frasco Mentra en el marco de la ventana con la lluvia atrás · [EL DESEO · CIERRE] — **VIDEO** · ~8 s · estilo: PRODUCT**

Nanobanana:
```
ugc, iphone shot. Close-up de un frasco de gotero Mentra apoyado en el marco de la ventana del living, llenando medio cuadro, único en foco; detrás, la lluvia en el vidrio desenfocada. nadie en cuadro. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```
Veo:
```
Push in. The Mentra dropper bottle stays still on the window frame while rain streaks the glass behind it. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

---

## H74 · c3 · 3 · DUALCAST · turno noche · «Yo también lo escucho»

Tanda propia · dualcast Q&A · **QA** · ~65 s. · **9 CLIPS**

9 bloques de unos 8,6 s · 1 madres y 0 derivadas

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | hombre argentino de 44 años(no-lipsync) "¿A vos también te pita el oído de noche?" hombre argentino de 47 años(perfect lipsync): "No sos el único. Yo también lo escucho, y acá en la garita, de madrugada, suena más que nunca. | Guardia en la garita (madre 1) |
| 2 | Dolor · 8,7 s | hombre argentino de 44 años(no-lipsync): "¿Y fuiste a ver qué era?" hombre argentino de 47 años(perfect lipsync): "Me hice los estudios del oído y salieron perfectos. Me dijeron que estaba todo bien, y yo seguía con el pitido en la garita. | Guardia en la garita (madre 1) |
| 3 | Semilla de consecuencia · 8,4 s | hombre argentino de 47 años(perfect lipsync): "Ahí pensé que me iba a quedar así para siempre, con la radio prendida toda la guardia para no escucharlo, y llegando a casa sin poder dormir. | Guardia en la garita (madre 1) |
| 4 | El estudio · 8,7 s | hombre argentino de 44 años(no-lipsync): "¿Y entonces de dónde sale?" hombre argentino de 47 años(perfect lipsync): "Que no aparezca en los estudios es buena noticia. Esos estudios miran si oís bien, no cuánta sangre le llega al oído. | Guardia en la garita (madre 1) |
| 5 | Dónde nace · 8,4 s | hombre argentino de 47 años(perfect lipsync): "El pitido nace en unas venitas finísimas del oído interno. Cuando por ahí circula poco, la zona se queda corta y te avisa con ese ruido. | Guardia en la garita (madre 1) |
| 6 | Producto · 8,6 s | hombre argentino de 44 años(no-lipsync): "¿Y qué usás?" hombre argentino de 47 años(perfect lipsync): "Mentra. El Ginkgo biloba que trae mejora esa circulación chiquita, y la Melisa me baja la cabeza después de doce horas despierto. | Guardia en la garita (madre 1) |
| 7 | Cómo se toma · 8,5 s | hombre argentino de 47 años(perfect lipsync): "Son gotitas abajo de la lengua: el cuerpo lo absorbe yendo por la sangre sin pasar por el estómago. No hay nada que preparar, lo llevo en la mochila. | Guardia en la garita (madre 1) |
| 8 | Prueba social · 8,9 s | hombre argentino de 47 años(perfect lipsync): "Al mes lo noté más bajo, y ahora cuando llego a casa a la mañana me quedo dormido enseguida. En el turno de noche ya lo usan varios compañeros míos. | Guardia en la garita (madre 1) |
| 9 | Cierre · oferta · 8,4 s | hombre argentino de 47 años(perfect lipsync): "Si a vos también te pita de noche, no sos el único y se puede encarar. Tenés el link abajo, con sesenta días de garantía. | Guardia en la garita (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Guardia en la garita (Nanobanana)

_adjuntá la foto del frasco: `C:\Users\user\Downloads\AVATARS\productoMentra.png`_

```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 47 años, sin canas, uniforme, sentado en la garita de noche con monitor y radio, sostiene frasco de gotero Mentra al pecho, etiqueta a cámara. mira a cámara, cansado. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es un punto clave._

```
[UGC, MALE, 47, ARGENTINIAN.] Audioline: hombre argentino de 44 años(no-lipsync) DICE: "¿A vos también te pita el oído de noche?" hombre argentino de 47 años(perfect lipsync): "No sos el único. Yo también lo escucho, y acá en la garita, de madrugada, suena más que nunca. Es un punto clave." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 44 NO-TALKING NO-LIPSYNC just desde '¿A vos' hasta 'noche?'. MALE 47 TALKING just desde 'No sos' hasta 'nunca.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. MALE 44 NO-LIPSYNC
```

#### Bloque 2 · Dolor · 8,7 s (Veo 3.1)

_relleno (se corta al editar): Así es._

```
[UGC, MALE, 47, ARGENTINIAN.] Audioline: hombre argentino de 44 años(no-lipsync): "¿Y fuiste a ver qué era?" hombre argentino de 47 años(perfect lipsync): "Me hice los estudios del oído y salieron perfectos. Me dijeron que estaba todo bien, y yo seguía con el pitido en la garita. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 44 NO-TALKING NO-LIPSYNC just desde '¿Y fuiste' hasta 'era?'. MALE 47 TALKING just desde 'Me hice' hasta 'garita.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. MALE 44 NO-LIPSYNC
```

#### Bloque 3 · Semilla de consecuencia · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Posta._

```
[UGC, MALE, 47, ARGENTINIAN.] Audioline: hombre argentino de 47 años(perfect lipsync): "Ahí pensé que me iba a quedar así para siempre, con la radio prendida toda la guardia para no escucharlo, y llegando a casa sin poder dormir. Posta." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 4 · El estudio · 8,7 s (Veo 3.1)

_relleno (se corta al editar): Es así._

```
[UGC, MALE, 47, ARGENTINIAN.] Audioline: hombre argentino de 44 años(no-lipsync): "¿Y entonces de dónde sale?" hombre argentino de 47 años(perfect lipsync): "Que no aparezca en los estudios es buena noticia. Esos estudios miran si oís bien, no cuánta sangre le llega al oído. Es así." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 44 NO-TALKING NO-LIPSYNC just desde '¿Y entonces' hasta 'sale?'. MALE 47 TALKING just desde 'Que no' hasta 'oído.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. MALE 44 NO-LIPSYNC
```

#### Bloque 5 · Dónde nace · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Te juro._

```
[UGC, MALE, 47, ARGENTINIAN.] Audioline: hombre argentino de 47 años(perfect lipsync): "El pitido nace en unas venitas finísimas del oído interno. Cuando por ahí circula poco, la zona se queda corta y te avisa con ese ruido. Te juro." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 6 · Producto · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Es real._

```
[UGC, MALE, 47, ARGENTINIAN.] Audioline: hombre argentino de 44 años(no-lipsync): "¿Y qué usás?" hombre argentino de 47 años(perfect lipsync): "Mentra. El Ginkgo biloba que trae mejora esa circulación chiquita, y la Melisa me baja la cabeza después de doce horas despierto. Es real." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 44 NO-TALKING NO-LIPSYNC just desde '¿Y qué' hasta 'usás?'. MALE 47 TALKING just desde 'Mentra. El' hasta 'despierto.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. MALE 44 NO-LIPSYNC
```

#### Bloque 7 · Cómo se toma · 8,5 s (Veo 3.1)

```
[UGC, MALE, 47, ARGENTINIAN.] Audioline: hombre argentino de 47 años(perfect lipsync): "Son gotitas abajo de la lengua: el cuerpo lo absorbe yendo por la sangre sin pasar por el estómago. No hay nada que preparar, lo llevo en la mochila." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 8 · Prueba social · 8,9 s (Veo 3.1)

_relleno (se corta al editar): Tal cual._

```
[UGC, MALE, 47, ARGENTINIAN.] Audioline: hombre argentino de 47 años(perfect lipsync): "Al mes lo noté más bajo, y ahora cuando llego a casa a la mañana me quedo dormido enseguida. En el turno de noche ya lo usan varios compañeros míos. Tal cual." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 9 · Cierre · oferta · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es importante que lo sepas._

```
[UGC, MALE, 47, ARGENTINIAN.] Audioline: hombre argentino de 47 años(perfect lipsync): "Si a vos también te pita de noche, no sos el único y se puede encarar. Tenés el link abajo, con sesenta días de garantía. Es importante que lo sepas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

### B-ROLL A GENERAR · 6

**B-ROLL 1 · el compañero se toca el oído en la puerta de la garita · va en el BLOQUE 1 · ¿**A vos también te pita el oído de noche**?**

Nanobanana:
```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 44 años, sin canas, uniforme azul, de pie en la puerta de una garita de noche, tocándose la oreja con el dedo; mira a cámara, incómodo.
```
Veo:
```
Handheld shot. He touches his ear with two fingers and winces slightly, standing at the guardhouse door. Mouth closed. No dialogue.
```

**B-ROLL 2 · la curva de audiometría que da pareja · va en el BLOQUE 2**

Nanobanana:
```
Render 3d: una curva de audiometría trazada plana y pareja de punta a punta, sin picos ni caídas, flotando sobre fondo oscuro. no text.
```
Veo:
```
Travelling lateral. The camera glides slowly along the flat audiometry curve. No dialogue.
```

**B-ROLL 3 · la radio prendida sobre el escritorio de la garita · va en el BLOQUE 3 · Ahí pensé que me iba a quedar así para siempre, **con la radio prendida toda la guardia para no escucharlo**, y llegando a casa sin poder dormir.**

Nanobanana:
```
ugc, iphone shot. Close-up de una radio portátil prendida sobre el escritorio de una garita de noche, con el dial iluminado y el monitor de cámaras desenfocado detrás. nadie en cuadro. no text.
```
Veo:
```
Handheld shot. A small push toward the glowing radio dial while the camera monitor flickers behind. No dialogue.
```

**B-ROLL 4 · las venitas finísimas del oído interno · va en el BLOQUE 5 · El pitido nace en unas venitas finísimas del oído interno**.**

Nanobanana:
```
Render 3d cinematográfico, fondo en penumbra y dorado: un manojo flotando de venitas finísimas que llegan a un sector diminuto del oído interno, con una zona apagada en gris. plano cerrado. nadie en cuadro. Sin texto.
```
Veo:
```
Push in. The camera moves slowly toward the dim gray zone while golden particles thin out. No dialogue.
```

**B-ROLL 5 · las gotas bajo la lengua · va en el BLOQUE 7 · Son **gotitas abajo de la lengua**: el cuerpo lo absorbe yendo por la sangre sin pasar por el estómago.**

Nanobanana:
```
Render 3d: corte lateral de la lengua con gotas rosas que se absorben en el tejido de abajo y se meten en un vaso fino, fondo oscuro. no text.
```
Veo:
```
Push in. Pink droplets slowly soak into the tissue under the tongue and enter a thin vessel. No dialogue.
```

**B-ROLL 6 · el guardia llega a casa de mañana · va en el BLOQUE 8 · Al mes lo noté más bajo, **y ahora cuando llego a casa a la mañana** me quedo dormido enseguida. · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 47 años, sin canas, SIN ANTEOJOS, campera oscura, de pie en el recibidor de su casa de mañana, con la mochila al hombro; mira a cámara, aliviado.
```
Veo:
```
Handheld shot. He steps inside, closes the door behind him and lets out a relieved breath. Mouth closed. No dialogue.
```

**B-ROLL 7 · el guardia se duerme en su cama de mañana · va en el BLOQUE 8 · Al mes lo noté más bajo, y ahora cuando llego a casa a la mañana **me quedo dormido enseguida.** · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 47 años, sin canas, SIN ANTEOJOS, remera gris, acostado de costado en su cama de mañana, persiana baja con luz tenue que se filtra, la cara hacia cámara, ojos cerrados, relajado.
```
Veo:
```
Static shot. He sinks into the pillow, breathes out slowly and falls asleep. Mouth closed. No dialogue.
```

---

## H74 · c4 · 4 · VOX-POP · BOCAS · «¿Con qué tapás el pitido?»

Calca la forma de la ref **keWQ** · vox-pop · **CONVERGENCIA** · ~15 s. · **7 CLIPS**

7 bloques de unos 8,4 s · 7 madres y 0 derivadas

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | Mi ventilador. | Bocaventilador (madre 1) |
| 2 | Boca 2 · 8,6 s | Mi radio. | Bocaradio (madre 2) |
| 3 | Boca 3 · 8,4 s | Mi laburo. | Bocalaburo (madre 3) |
| 4 | Boca 4 · 8,4 s | Mis hijos. | Bocahijos (madre 4) |
| 5 | Boca 5 · 8,4 s | Mi «estoy bien». | Bocaestoybien (madre 5) |
| 6 | Boca 6 · 8,4 s | Mi suegra. | Bocasuegra (madre 6) |
| 7 | Todo · 8,4 s | Todo. | Bocatodo (madre 7) |

### Orden de trabajo

#### Paso 1 · madre — Bocaventilador (Nanobanana)

```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 45 años, sin canas. Super close-up en la boca, ojos off-screen: el cuadro corta justo debajo de la nariz, labios grandes al centro, mentón abajo; bigote corto, cuello de remera azul; cocina de mañana desenfocada; susurra sereno, labios entreabiertos, sin manos en cuadro. no text.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. Tal cual._

```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Mi ventilador. Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. Tal cual." Expresiones: susurra tranquilo, super close-up en la boca, ojos off-screen, sin manos en cuadro. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 2 · madre — Bocaradio (Nanobanana)

```
ugc, iphone shot. MISMA mujer de la foto adjunta PERO de 42 años, sin canas. Super close-up en la boca, ojos off-screen: el cuadro corta justo debajo de la nariz, labios grandes al centro, mentón abajo; labios con brillo rosado, pelo castaño; dormitorio con velador desenfocado; susurra serena, labios entreabiertos, sin manos en cuadro. no text.
```

#### Bloque 2 · Boca 2 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica. Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. Lo digo con total tranquilidad. Así es._

```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Mi radio. Es algo que casi nadie te explica. Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. Lo digo con total tranquilidad. Así es." Expresiones: susurra tranquilo, super close-up en la boca, ojos off-screen, sin manos en cuadro. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 3 · madre — Bocalaburo (Nanobanana)

```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 48 años, sin canas. Super close-up en la boca, ojos off-screen: el cuadro corta justo debajo de la nariz, labios grandes al centro, mentón abajo; barba de dos días, camisa gris; taller desenfocado; susurra sereno, labios entreabiertos, sin manos en cuadro. no text.
```

#### Bloque 3 · Boca 3 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Lo repito porque importa mucho. Y nadie te lo dice así de claro. Esto conviene tenerlo claro. Es algo que se repite muchísimo. De verdad._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Mi laburo. Lo repito porque importa mucho. Y nadie te lo dice así de claro. Esto conviene tenerlo claro. Es algo que se repite muchísimo. De verdad." Expresiones: susurra tranquilo, super close-up en la boca, ojos off-screen, sin manos en cuadro. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 4 · madre — Bocahijos (Nanobanana)

```
ugc, iphone shot. MISMA mujer de la foto adjunta PERO de 45 años, sin canas. Super close-up en la boca, ojos off-screen: el cuadro corta justo debajo de la nariz, labios grandes al centro, mentón abajo; labial coral, aro dorado; living con luz de tarde desenfocado; susurra serena, labios entreabiertos, sin manos en cuadro. no text.
```

#### Bloque 4 · Boca 4 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Mirá lo que te estoy diciendo. Es más común de lo que parece. Es importante que lo sepas. Por eso te lo quiero contar. No lo tomes a la ligera._

```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Mis hijos. Mirá lo que te estoy diciendo. Es más común de lo que parece. Es importante que lo sepas. Por eso te lo quiero contar. No lo tomes a la ligera." Expresiones: susurra tranquilo, super close-up en la boca, ojos off-screen, sin manos en cuadro. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 5 · madre — Bocaestoybien (Nanobanana)

```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 50 años, sin canas. Super close-up en la boca, ojos off-screen: el cuadro corta justo debajo de la nariz, labios grandes al centro, mentón abajo; bigote prolijo, camisa blanca; pasillo desenfocado; susurra sereno, labios entreabiertos, sin manos en cuadro. no text.
```

#### Bloque 5 · Boca 5 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Prestale atención a esto. Vale la pena que lo escuches. No hay que darle más vueltas. Escuchá bien lo que te digo. Seguime un segundo más._

```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Mi «estoy bien». Prestale atención a esto. Vale la pena que lo escuches. No hay que darle más vueltas. Escuchá bien lo que te digo. Seguime un segundo más." Expresiones: susurra tranquilo, super close-up en la boca, ojos off-screen, sin manos en cuadro. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 6 · madre — Bocasuegra (Nanobanana)

```
ugc, iphone shot. MISMA mujer de la foto adjunta PERO de 44 años, sin canas. Super close-up en la boca, ojos off-screen: el cuadro corta justo debajo de la nariz, labios grandes al centro, mentón abajo; labios al natural, mechón oscuro, blusa verde; comedor desenfocado; susurra serena, labios entreabiertos, sin manos en cuadro. no text.
```

#### Bloque 6 · Boca 6 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Te lo cuento tal cual es. Tenelo muy en cuenta. No es un detalle menor. Vale la pena saberlo. Y no lo digo por decir. Es exactamente así._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Mi suegra. Te lo cuento tal cual es. Tenelo muy en cuenta. No es un detalle menor. Vale la pena saberlo. Y no lo digo por decir. Es exactamente así." Expresiones: susurra tranquilo, super close-up en la boca, ojos off-screen, sin manos en cuadro. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 7 · madre — Bocatodo (Nanobanana)

```
ugc, iphone shot. MISMA mujer de la foto adjunta PERO de 55 años, sin canas. Super close-up en la boca, ojos off-screen: el cuadro corta justo debajo de la nariz, labios grandes al centro, mentón abajo; labial bordó, aros de perla; galería con plantas desenfocada; susurra serena, labios entreabiertos, sin manos en cuadro. no text.
```

#### Bloque 7 · Todo · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Todo. (2.º, de repuesto) Pensalo un segundo. Fijate bien en esto. Guardate este dato. Te lo digo en serio. Es un punto clave. Es así, de verdad. Quedate con esto._

```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Todo. Todo. Pensalo un segundo. Fijate bien en esto. Guardate este dato. Te lo digo en serio. Es un punto clave. Es así, de verdad. Quedate con esto." Expresiones: susurra tranquilo, super close-up en la boca, ojos off-screen, sin manos en cuadro. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

---

## H74 · c5 · 5 · TALKING-HEAD · cartel · «Tres cosas que dejé de hacer»

Tanda propia · talking-head + cartel · **DESCARTE** · ~62 s. · **9 CLIPS**

9 bloques de unos 8,5 s · 1 madres y 0 derivadas

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,5 s | Tres cosas que dejé de hacer y el pitido bajó. Las hacía todos los días, y esas tres cosas me dejaban igual o peor. | Mecanico en el taller (madre 1) |
| 2 | Dolor · uno · 8,4 s | La primera, poner la tele bien al palo hasta no escucharlo. En casa se quejaban todos, y apenas la apagaba el zumbido seguía ahí, intacto. | Mecanico en el taller (madre 1) |
| 3 | Dolor · dos · 8,4 s | La segunda, dormir con una aplicación de ruido blanco toda la noche. Sin ese ruido ya no me podía dormir, y el pitido no bajaba ni un poco. | Mecanico en el taller (madre 1) |
| 4 | Semilla de consecuencia · 8,8 s | Y la tercera, probar algo distinto cada mes. Gastaba en frascos que no apuntaban al oído, y cada fracaso me convencía de que me tenía que acostumbrar. | Mecanico en el taller (madre 1) |
| 5 | El gasto · 8,6 s | Si sumaba lo que se me iba en frascos, la tele al palo y las noches sin dormir, me salía carísimo. Y el pitido seguía en el mismo lugar de siempre. | Mecanico en el taller (madre 1) |
| 6 | El error · 8,5 s | Las tres tenían algo en común: tapaban el ruido y nada más. El ruido arranca en las venitas finas del oído, y ahí ninguna de las tres llegaba. | Mecanico en el taller (madre 1) |
| 7 | Producto · 8,4 s | Lo que sí llega ahí es Mentra. Con Ginkgo biloba, que hace circular mejor esa zona, y con B12 y B9, que le cuidan el nervio al oído. | Mecanico en el taller (madre 1) |
| 8 | Prueba social · 8,6 s | Lo uso hace dos meses, en gotas abajo de la lengua. Hoy laburo en el taller sin la radio al palo, y somos cada vez más los que dejamos de taparlo. | Mecanico en el taller (madre 1) |
| 9 | Cierre · oferta · 8,4 s | Si seguís haciendo alguna de las tres, ya sabés por dónde empezar. Tenés el link abajo, con sesenta días de garantía. | Mecanico en el taller (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Mecanico en el taller (Nanobanana)

_adjuntá la foto del frasco: `C:\Users\user\Downloads\AVATARS\productoMentra.png`_

```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 48 años, sin canas, mameluco gris, de pie en su taller, sostiene frasco de gotero Mentra al pecho, etiqueta a cámara. mira a cámara, tranquilo. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```

#### Bloque 1 · Hook · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Tres cosas que dejé de hacer y el pitido bajó. Las hacía todos los días, y esas tres cosas me dejaban igual o peor. Es algo que casi nadie te explica." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 2 · Dolor · uno · 8,4 s (Veo 3.1)

_relleno (se corta al editar): De verdad._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "La primera, poner la tele bien al palo hasta no escucharlo. En casa se quejaban todos, y apenas la apagaba el zumbido seguía ahí, intacto. De verdad." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 3 · Dolor · dos · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Así es._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "La segunda, dormir con una aplicación de ruido blanco toda la noche. Sin ese ruido ya no me podía dormir, y el pitido no bajaba ni un poco. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 4 · Semilla de consecuencia · 8,8 s (Veo 3.1)

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Y la tercera, probar algo distinto cada mes. Gastaba en frascos que no apuntaban al oído, y cada fracaso me convencía de que me tenía que acostumbrar." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 5 · El gasto · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Posta._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Si sumaba lo que se me iba en frascos, la tele al palo y las noches sin dormir, me salía carísimo. Y el pitido seguía en el mismo lugar de siempre. Posta." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 6 · El error · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Es así._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Las tres tenían algo en común: tapaban el ruido y nada más. El ruido arranca en las venitas finas del oído, y ahí ninguna de las tres llegaba. Es así." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 7 · Producto · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Ojo con esto._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Lo que sí llega ahí es Mentra. Con Ginkgo biloba, que hace circular mejor esa zona, y con B12 y B9, que le cuidan el nervio al oído. Ojo con esto." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 8 · Prueba social · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Te juro._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Lo uso hace dos meses, en gotas abajo de la lengua. Hoy laburo en el taller sin la radio al palo, y somos cada vez más los que dejamos de taparlo. Te juro." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 9 · Cierre · oferta · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es más común de lo que parece._

```
[UGC, MALE, 48, ARGENTINIAN.] Audioline: "Si seguís haciendo alguna de las tres, ya sabés por dónde empezar. Tenés el link abajo, con sesenta días de garantía. Es más común de lo que parece." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

### B-ROLL A GENERAR · 8

**B-ROLL 1 · las tres cosas sobre el banco de trabajo · va en el BLOQUE 1 · Tres cosas que dejé de hacer y el pitido bajó**.**

Nanobanana:
```
ugc, iphone shot. Plano cenital de un banco de taller con tres cosas en fila: el control remoto de una tele, un celular con una aplicación de ruido abierta y varios potes sin etiqueta. nadie en cuadro.
```
Veo:
```
Handheld shot. The camera slides slowly along the three objects lined up on the workbench. No dialogue.
```

**B-ROLL 2 · la tele al palo · va en el BLOQUE 2 · La primera, **poner la tele bien al palo hasta no escucharlo**.**

Nanobanana:
```
ugc, iphone shot. Close-up de una mano de hombre sosteniendo el control remoto y apretando el volumen frente a una tele prendida en un living; sólo la mano en cuadro. no text.
```
Veo:
```
Handheld POV. The thumb presses the volume button over and over while the TV image flickers. No dialogue.
```

**B-ROLL 3 · la aplicación de ruido blanco en la cama · va en el BLOQUE 3 · La segunda, **dormir con una aplicación de ruido blanco toda la noche**.**

Nanobanana:
```
ugc, iphone shot. Close-up de un celular apoyado sobre una almohada, con una aplicación de sonidos y ondas abierta en la pantalla; dormitorio con luz de velador. nadie en cuadro. no text.
```
Veo:
```
Handheld POV. A hand sets the phone on the pillow, the sound waves on the screen keep moving. No dialogue.
```

**B-ROLL 4 · frascos varios en un estante · va en el BLOQUE 4 · Gastaba en frascos que no apuntaban al oído**, y cada fracaso me convencía de que me tenía que acostumbrar.**

Nanobanana:
```
ugc, iphone shot. Plano detalle de un estante de cocina con una hilera de potes distintos, sin etiquetas legibles ni marcas, de varios tamaños y colores. nadie en cuadro. no text.
```
Veo:
```
Tracking shot. The camera glides along the row of pots on the shelf. No dialogue.
```

**B-ROLL 5 · la billetera casi vacía · va en el BLOQUE 5 · Si sumaba **lo que se me iba en frascos, la tele al palo y las noches sin dormir**, me salía carísimo.**

Nanobanana:
```
ugc, iphone shot. Close-up de las manos de un hombre abriendo una billetera casi vacía sobre el banco del taller, con un par de billetes arrugados; sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. The hands open the wallet and look inside, then close it slowly. No dialogue.
```

**B-ROLL 6 · la circulación del oído interno · va en el BLOQUE 6 · El ruido arranca en las venitas finas del oído**, y ahí ninguna de las tres llegaba.**

Nanobanana:
```
Render 3d: un corte del oído interno flotando con una red de venitas finas hasta un sector chico, con una zona apagada en gris de la que sale una onda roja, fondo oscuro. no text.
```
Veo:
```
Push in. The camera moves slowly toward the gray zone as the red wave pulses. No dialogue.
```

**B-ROLL 7 · las gotas debajo de la lengua · va en el BLOQUE 8 · Lo uso hace dos meses, **en gotas abajo de la lengua**.**

Nanobanana:
```
Render 3d: la zona bajo la lengua en corte, con gotas rosas que se disuelven en el tejido y dejan una estela hacia abajo, fondo oscuro. no text.
```
Veo:
```
Push in. Pink drops dissolve into the tissue and leave a faint trail. No dialogue.
```

**B-ROLL 8 · él laburando en el taller sin la radio · va en el BLOQUE 8 · Hoy laburo en el taller sin la radio al palo**, y somos cada vez más los que dejamos de taparlo. · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. MISMO hombre de la foto adjunta PERO de 48 años, sin canas, mameluco gris, de pie en su taller, apoyado en el motor abierto de un auto, radio apagada; mira a cámara, tranquilo.
```
Veo:
```
Handheld shot. He tightens a bolt on the open engine, calm, with the radio off on the bench. Mouth closed. No dialogue.
```

---

## H74 · c6 · 6 · PANTALLA PARTIDA · «Si el zumbido no te deja dormir, quedate»

Tanda propia · pantalla partida · **CRONOLÓGICA** · ~50 s. · **7 CLIPS**

7 bloques de unos 8,5 s · 1 madres y 0 derivadas

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | Si el zumbido no te deja dormir, quedate. Soy enfermera de guardia, duermo de día con el sol afuera, y aun así hoy me duermo enseguida. | Enfermera en el dormitorio (madre 1) |
| 2 | Dolor · 8,6 s | Llegaba a casa muerta, bajaba la persiana, y apenas apoyaba la cabeza aparecía el pitido. Daba vueltas dos horas con ese ruido metido en el oído. | Enfermera en el dormitorio (madre 1) |
| 3 | Semilla de consecuencia · 8,4 s | Y después volvía a la guardia sin haber dormido, con la cabeza pesada. Si eso se repite todas las semanas, el cuerpo te pasa la factura. | Enfermera en el dormitorio (madre 1) |
| 4 | Producto · 8,5 s | Una compañera del hospital me pasó Mentra. Me explicó que el zumbido sale de una zona del oído interno que recibe poca sangre. | Enfermera en el dormitorio (madre 1) |
| 5 | Cómo actúa · 8,5 s | Tiene Ginkgo biloba, que ayuda a que a esa zona le vuelva a llegar, y Melisa, que me afloja la tensión del turno. Y lo tomo en gotas, debajo de la lengua. | Enfermera en el dormitorio (madre 1) |
| 6 | Prueba social · 8,4 s | Ahora mi rutina es otra: llego, bajo la persiana, me pongo las gotitas y en un rato estoy dormida. Ya se lo pasé a media guardia del hospital. | Enfermera en el dormitorio (madre 1) |
| 7 | Cierre · oferta · 8,6 s | Si salís de un turno y no te podés dormir, probalo. Tenés el link abajo, con sesenta días de garantía. | Enfermera en el dormitorio (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Enfermera en el dormitorio (Nanobanana)

_adjuntá la foto del frasco: `C:\Users\user\Downloads\AVATARS\productoMentra.png`_

```
ugc, iphone shot. MISMA mujer de la foto adjunta PERO de 44 años, sin canas, ambo verde, sentada en su cama, dormitorio con persiana bajada, sostiene frasco de gotero Mentra al pecho, etiqueta a cámara. mira a cámara, agotada. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Ojo con esto._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Si el zumbido no te deja dormir, quedate. Soy enfermera de guardia, duermo de día con el sol afuera, y aun así hoy me duermo enseguida. Ojo con esto." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 2 · Dolor · 8,6 s (Veo 3.1)

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Llegaba a casa muerta, bajaba la persiana, y apenas apoyaba la cabeza aparecía el pitido. Daba vueltas dos horas con ese ruido metido en el oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 3 · Semilla de consecuencia · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Te juro._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Y después volvía a la guardia sin haber dormido, con la cabeza pesada. Si eso se repite todas las semanas, el cuerpo te pasa la factura. Te juro." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 4 · Producto · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Es así, de verdad._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Una compañera del hospital me pasó Mentra. Me explicó que el zumbido sale de una zona del oído interno que recibe poca sangre. Es así, de verdad." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 5 · Cómo actúa · 8,5 s (Veo 3.1)

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Tiene Ginkgo biloba, que ayuda a que a esa zona le vuelva a llegar, y Melisa, que me afloja la tensión del turno. Y lo tomo en gotas, debajo de la lengua." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 6 · Prueba social · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Así es._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Ahora mi rutina es otra: llego, bajo la persiana, me pongo las gotitas y en un rato estoy dormida. Ya se lo pasé a media guardia del hospital. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

#### Bloque 7 · Cierre · oferta · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Posta._

```
[UGC, FEMALE, 44, ARGENTINIAN.] Audioline: "Si salís de un turno y no te podés dormir, probalo. Tenés el link abajo, con sesenta días de garantía. Esto lo tendría que saber todo el mundo. Posta." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. The label keeps reading MENTRA LABS exactly as in the image; the letters never change.
```

### EN EDICIÓN

- **[HOOK]** SPLIT 50/50: arriba la persiana que baja con el sol filtrándose (b-roll c6-B01), abajo el a-roll. Se abre a full al terminar el bloque.

### B-ROLL A GENERAR · 5

**B-ROLL 1 · la persiana que baja con el sol filtrándose · va en el BLOQUE 1 · Si el zumbido no te deja dormir, quedate**.**

Nanobanana:
```
ugc, iphone shot. Plano abierto de una persiana de dormitorio bajando de día, con el sol filtrándose en rayas por las rendijas sobre la pared. nadie en cuadro. no text.
```
Veo:
```
Static shot. The blind slowly lowers while stripes of sunlight slide across the wall. No dialogue.
```

**B-ROLL 2 · la enfermera en la guardia del hospital · va en el BLOQUE 3 · Y después **volvía a la guardia sin haber dormido**, con la cabeza pesada. · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. MISMA mujer de la foto adjunta PERO de 44 años, sin canas, ambo verde, caminando por un pasillo de hospital con una carpeta bajo el brazo; mira a cámara, agotada.
```
Veo:
```
Handheld shot. She walks down the hospital corridor, rubs her eyes and keeps going. Mouth closed. No dialogue.
```

**B-ROLL 3 · dando vueltas en la cama · va en el BLOQUE 2 · Daba vueltas dos horas con ese ruido metido en el oído**. · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina de 44 años (la misma de la imagen adjunta), sin canas, acostada de costado en la cama del mismo dormitorio, con los ojos abiertos y la mano en la oreja; no mira a cámara, agobiada.
```
Veo:
```
Handheld shot. She turns over in bed, covers her ear with her hand and stares at the ceiling. Mouth closed. No dialogue.
```

**B-ROLL 4 · la zona del oído interno con poca circulación · va en el BLOQUE 4 · Me explicó que el zumbido sale de **una zona del oído interno que recibe poca sangre**.**

Nanobanana:
```
Render 3d: un corte del oído interno flotando, con unas venitas finas que se angostan hacia una zona chica apagada en gris y el resto encendido, fondo oscuro. no text.
```
Veo:
```
Push in. The camera moves toward the narrowed vessels as the gray zone dims. No dialogue.
```

**B-ROLL 5 · las gotas debajo de la lengua · va en el BLOQUE 5 · Y **lo tomo en gotas, debajo de la lengua**.**

Nanobanana:
```
Render 3d: vista lateral bajo la lengua con gotas rosas que caen y se esparcen en la mucosa, hilos de luz que viajan hacia afuera, fondo oscuro. no text.
```
Veo:
```
Push in. Pink drops spread across the surface and thin light threads travel away. No dialogue.
```

---

## ESTADO DE LOS CONTROLES

### qa_reno (12-11): todo en verde salvo qa_cruzado (frases del guión repetidas con tandas anteriores)

- **H74** — qa_tanda 8/8 · sync_bloques 38/38 · qa_prompts_imagen 37/37 · consistencia_reglas · qa_coherencia 6/6.
- **ROJO qa_cruzado**: «a las tres de la mañana», «en la circulación del oído interno», «nace en la circulación del oído», «del oído interno que es donde nace el ruido», «el nervio que lleva el sonido», «le abre el paso a esa», «la lengua y el cuerpo lo», «subirle el volumen a la tele», «a la que le llega poca». Son frases DICHAS del guión aprobado: no se reescriben (decide Leandro / el coordinador).
- Declarado en el guión: EXCEPCIÓN DECLARADA de largo y registro de c2 y c4, ARCO DECLARADO en c2 y c4, CAMBIO DECLARADO de edades en c4, CONTEXTO VISUAL en las seis.

---

## CHOQUES DECLARADOS

### Decididos por la coordinación (pieza · qué choca · qué se decidió)

- **c3** · el dualcast es únicamente mixto vs el guión con las dos voces de hombre · se decidió: `mismo_genero` declarado en el spec (guardia 47 + compañero 44); riesgo de timbres parecidos.
- **c1** · gotero real en cada madre vs pizarrón faceless · se decidió: gotero DIBUJADO sin letras (excepción que el coordinador consulta a Leandro).
- **c4** · gotero visible en cada madre vs bocas en macro de la ref · se decidió: sin gotero en las bocas (excepción que se consulta a Leandro).
- **c4** · (12-11, corregido tras la 1.ª generación: 13/14 con ojos, 10/14 con manos) madre y bloque dicen «super close-up en la boca, ojos off-screen», sin «mirada» ni «gesticula con manos»; «susurra tranquilo» en Expresiones · el generador ya lo hace solo con `off_screen` / `direccion_voz` en el spec (pendiente el OK de Leandro sobre `direccion_voz` vs «tono tranquilo, sin excepción»).
- **c2** y **c4** · piezas sin voz / bocas de una palabra · se decidió: van como `raw` (forma de R71 c1); las tarjetas no son bloques.
- **c5** · 8 inserts en ~62 s (7,7 por minuto, sobre el 5-7 de la base) · se decidió: cada una de las tres cosas se nombra y se muestra sobre su palabra.

