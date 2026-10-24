# MENTRA — H39 FOUNDER · prompts de B-ROLL

**34 clips** para generar a mano (Nanobanana Pro, después Veo 3.1): 15 de hooks y 19 del cuerpo.

> Gemelo del PDF `MENTRA-H39-FOUNDER-BROLL.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Cuántos clips** — **34 clips en total**: 15 de los 10 hooks (10 de arranque + 5 segundos clips) y 19 del cuerpo (el mismo cuerpo va en los 10 videos).

**Qué hace falta primero** — **PRIORIDAD 1**: los 10 arranques **H01-a a H10-a** (sin ellos el hook no arranca con b-roll). **PRIORIDAD 2**: los 5 segundos clips de hook (H02-b, H04-b, H05-b, H07-b, H10-b). **PRIORIDAD 3**: el cuerpo C01 a C19.

**Cómo se genera** — Cada clip son 2 pasos: la imagen en Nanobanana Pro (vertical 9:16) y después el video en Veo 3.1 (8 s) con esa imagen. Lo importante pasa en los primeros 2 s; en edición se usa lo que hace falta.

**Dónde guardarlos** — Carpeta **Downloads\FOUNDER\FOUNDER-H39-FIN-DE-ANIO-CRUDOS\BROLL\**. Nombre = el código: **H01-a.mp4**, **H02-a.mp4**, **H02-b.mp4**… y **C01.mp4** a **C19.mp4**.

**Personas** — Sólo el arranque **H03-a** (hombre en el dormitorio) y **H07-a** (familia en la mesa) llevan gente. Todo lo demás: objetos, lugares, manos y 3D. La onda roja del pitido va sólo en H03-a (en el cuerpo, los 3D de ondas sí).

**Frascos Mentra** — Los clips **C15, C16, C17 y C19** llevan el frasco o la caja: subí la foto de referencia del producto a Nanobanana junto con el prompt y no agregues «no text».

**Texto en el cuadro** — H01-a (DICIEMBRE y días), H02-a (números 2026), H05-b y C06 (hora), H08-a (libreta). Veo puede deformar letras: mirar el frame y quedarse con la toma que sale bien.

**Cuerpo: cuántos hacen falta** — Con 70-77 s de cuerpo, para que Gonza nunca quede más de 5 s solo alcanzan unos 11 clips repartidos; se entregan 19 para elegir con margen (split la mayor parte, pip de esquina/centro en 5, b-roll full sólo en C03 y C11).

## QUÉ CLIPS HAY

| video | clips | tema |
|---|---|---|
| HOOK 01 | H01-a | Otro fin de año |
| HOOK 02 | H02-a, H02-b | Se termina el 2026 |
| HOOK 03 | H03-a | Ocho años más |
| HOOK 04 | H04-a, H04-b | Diciembre el peor mes |
| HOOK 05 | H05-a, H05-b | Se vienen las fiestas |
| HOOK 06 | H06-a | Cansado y estresado |
| HOOK 07 | H07-a, H07-b | Mesa de Navidad |
| HOOK 08 | H08-a | Lo que sí cumplas |
| HOOK 09 | H09-a | Brindaste con el pitido |
| HOOK 10 | H10-a, H10-b | Vacaciones |
| CUERPO | C01-C19 | 19 clips |

**Cómo se lee cada clip** — Código del archivo · qué frase cubre · formato y encuadre · qué comunica · prompt de imagen · prompt de video.

---

## HOOK 01 · 1 · Otro fin de año · 5.00 s

Frase: «Llega el fin de año y otro año más llegando con el pitido en el oído al máximo.» · **1 CLIP**

### H01-a.mp4 · llega diciembre

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «Llega el fin de año…»
**Formato:** FULL, después Gonza · **Encuadre:** CERRADO

### H01-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de un calendario de pared de papel en una cocina, luz de mañana de verano; el título dice exactamente «DICIEMBRE» y la grilla muestra los números de los días del 1 al 31, ningún otro texto. Una mano con un fibrón rojo grueso ya tachó casi todos los días y está por tachar el siguiente. Vertical 9:16, cuadro completo. no ui. no blur.
```

### H01-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slight push-in. In the first 2 seconds the hand draws a firm red cross over one more day of December, then slides the marker toward the 31. Natural room tone. No dialogue.
```

---

## HOOK 02 · 2 · Se termina el 2026 · 8.17 s

Frase: «Se termina el 2026. Y vos seguís escuchando el pitido en el oído que lo tenés hace mucho, mucho, mucho tiempo.» · **2 CLIPS**

### H02-a.mp4 · el 2026 se termina

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «Se termina el 2026.»
**Formato:** FULL ~2 s, después selfie desde abajo · **Encuadre:** CERRADO

### H02-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Globos metalizados dorados con forma de número que forman 2026 (dígitos 2, 0, 2, 6) flotando frente a una pared lisa clara en una fiesta de verano, el último globo (el 6) ya blando y caído, luces cálidas de fiesta. Nadie en cuadro. Los dígitos son el único texto. Vertical 9:16, cuadro completo. no ui. no blur.
```

### H02-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the gold balloon '6' visibly deflates, folds over and drops to the floor while the other three balloons stay up. Soft party room tone. No dialogue.
```

### H02-b.mp4 · mucho tiempo acumulado

**Cubre:** «…lo tenés hace mucho, mucho, mucho tiempo» (puesto hacia los 5-6 s; Gonza queda ≤5 s solo)
**Formato:** FULL (mismo formato del hook) · **Encuadre:** CERRADO

### H02-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de un reloj de arena de vidrio sobre una mesa de madera, casi toda la arena ya cayó al bulbo de abajo, luz de día brillante de verano, poca profundidad de campo. Nadie en cuadro. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H02-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slow push-in. In the first 2 seconds the last stream of sand keeps falling grain by grain into the full bottom bulb, sunlight glinting on the glass. No dialogue.
```

---

## HOOK 03 · 3 · Ocho años más · 4.33 s

Frase: «No quieras pasar 8 años más con un pitido en el oído insoportable.» · **1 CLIP**

### H03-a.mp4 · el pitido insoportable (ÚNICO arranque con onda roja)

**Cubre:** 0 s a la 1.ª minipausa (~2 s)
**Formato:** FULL ~2 s, después Gonza plano cerrado (+1 s de silencio) · **Encuadre:** ABIERTO

### H03-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano abierto de un dormitorio de noche, iluminado sólo por un velador cálido. Un hombre argentino de 55 años sentado al borde de la cama, una mano apretada contra la cabeza, ojos cerrados, con dolor. Una onda sonora roja brillante sale de su oído y llena el cuarto. Noche de verano, ventana apenas abierta. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H03-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slow push-in. In the first 2 seconds the red sound wave pulses outward from his ear in expanding rings across the room while he squeezes his temple. Faint high-pitched ringing ambience. No dialogue.
```

---

## HOOK 04 · 4 · Diciembre el peor mes · 10.73 s

Frase: «Para los que tienen pitido en el oído, diciembre ya saben que es el peor mes del año. Juntadas, fiestas, explosiones, fuegos artificiales. Es un lío.» · **2 CLIPS**

### H04-a.mp4 · explosiones / ruido de las fiestas

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «Para los que tienen pitido…»
**Formato:** SPLIT 50/50, mitad de ARRIBA (Gonza abajo) · **Encuadre:** ABIERTO

### H04-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Cielo nocturno sobre los techos de un barrio residencial argentino, varios fuegos artificiales estallando a la vez en dorado, rojo y verde, ventanas cálidas abajo, noche de verano. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### H04-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds a big firework bursts in the center of the sky followed by two more, light flashing on the rooftops. Distant firework booms and crackles. No dialogue.
```

### H04-b.mp4 · la explosión de cerca

**Cubre:** «Juntadas, fiestas, explosiones, fuegos artificiales. Es un lío.» (hacia los 6-8 s)
**Formato:** SPLIT 50/50, mitad de ARRIBA · **Encuadre:** CERRADO

### H04-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de una mano que enciende la mecha de un volcán de pirotecnia chico apoyado en las baldosas de un patio de noche, la llama recién prende, guirnalda de luces cálidas desenfocada atrás. Sólo la mano y la pirotecnia en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### H04-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the fuse sparks and the firework fountain erupts into a column of golden sparks while the hand pulls away fast. Loud crackling and hissing. No dialogue.
```

---

## HOOK 05 · 5 · Se vienen las fiestas · 7.40 s

Frase: «Si tenés zumbido en el oído, se vienen las fiestas y ya sabés lo que te espera. Ese interminable sonido que no te deja ni dormir.» · **2 CLIPS**

### H05-a.mp4 · llegan las fiestas

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «Si tenés zumbido en el oído…»
**Formato:** PIP CROMA ESQUINA (fondo) · **Encuadre:** ABIERTO

### H05-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Living decorado para Navidad al atardecer en un verano argentino: arbolito encendido a la izquierda, guirnaldas y luces titilando alrededor de una ventana abierta con luz dorada cálida, un ventilador de pie en la esquina. Nadie en cuadro. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no text. no ui. no blur.
```

### H05-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in. In the first 2 seconds the fairy lights on the garland and the tree start blinking in sequence while the sheer curtain moves in the warm breeze. No dialogue.
```

### H05-b.mp4 · no podés dormir

**Cubre:** «Ese interminable sonido que no te deja ni dormir.» (hacia los 5-6 s)
**Formato:** PIP CROMA ESQUINA (fondo) · **Encuadre:** CERRADO

### H05-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Macro de un despertador digital sobre una mesa de luz de noche que marca 03:14 en números blancos, un velador chico encendido al lado, el resto del dormitorio oscuro y desenfocado. Nadie en cuadro. Los dígitos son el único texto. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
```

### H05-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slow push-in. In the first 2 seconds the digits flip from 03:14 to 03:15 and the lamp flickers once. Silent room with a faint high ringing tone. No dialogue.
```

---

## HOOK 06 · 6 · Cansado y estresado · 5.37 s

Frase: «Llegás a diciembre cansado, estresado, y el pitido en el oído te suena 10 veces más fuerte.» · **1 CLIP**

### H06-a.mp4 · cansancio y estrés de diciembre

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «Llegás a diciembre cansado…»
**Formato:** FULL ~2 s, después Gonza · **Encuadre:** CERRADO

### H06-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Punto de vista desde el asiento del conductor, dos manos aferradas al volante, el parabrisas muestra un embotellamiento con luces de freno rojas adelante en una tarde calurosa de verano, aire vibrando sobre los autos, anteojos de sol sobre el tablero. No se ven caras. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H06-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the fingers drum impatiently on the wheel while the brake lights ahead flash red and the line of cars barely moves. Muffled car horns and engine idle. No dialogue.
```

---

## HOOK 07 · 7 · Mesa de Navidad · 8.13 s

Frase: «En la mesa de Navidad todos hablan, brindan, comparten. Y vos solo escuchás el zumbido en el oído, y totalmente los envidiás.» · **2 CLIPS**

### H07-a.mp4 · todos hablan y comparten (único clip con personas de este hook)

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «En la mesa de Navidad todos hablan…»
**Formato:** FULL ~2 s, después Gonza · **Encuadre:** ABIERTO

### H07-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano abierto de una mesa larga de cena de Navidad en el patio, de noche, en un verano argentino, guirnalda de luces arriba, una familia argentina numerosa de distintas edades hablando y riendo alrededor de la mesa, fuentes de comida, nadie levanta copas. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H07-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in. In the first 2 seconds people talk animatedly and two hands pass a large platter across the table while others laugh. Lively overlapping conversation and soft crickets. No dialogue.
```

### H07-b.mp4 · estar solo en medio de la fiesta (sin personas)

**Cubre:** «Y vos solo escuchás el zumbido… los envidiás» (hacia los 5-6 s)
**Formato:** FULL (mismo formato del hook) · **Encuadre:** CERRADO

### H07-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de una única silla vacía en la punta de una mesa de fiesta al aire libre de noche, un plato con cubiertos intacto delante, guirnalda de luces y el brillo desenfocado de la fiesta atrás, nadie en cuadro. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H07-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in on the chair. In the first 2 seconds the string lights flicker softly and a paper napkin on the plate lifts and settles in the breeze. Distant party chatter fading to a faint high ringing. No dialogue.
```

---

## HOOK 08 · 8 · Lo que sí cumplas · 5.70 s

Frase: «Este año prometiste muchas cosas: bajar el pitido en el oído. Puede ser que la cumplas.» · **1 CLIP**

### H08-a.mp4 · el propósito de año nuevo

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «Este año prometiste muchas cosas…»
**Formato:** FULL ~2 s, después selfie desde arriba · **Encuadre:** CERRADO

### H08-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up cenital de una mano con una lapicera sobre una libreta abierta en una mesa de madera; la página dice a mano exactamente «Propósitos» y debajo un solo renglón escrito a mano que dice exactamente «bajar el pitido», la lapicera por subrayarlo; el resto de la página en blanco. Ningún otro texto. Vertical 9:16, cuadro completo. no ui. no blur.
```

### H08-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static top-down camera. In the first 2 seconds the pen draws a steady underline beneath the line already written. Soft pen-on-paper sound. No dialogue.
```

---

## HOOK 09 · 9 · Brindaste con el pitido · 5.30 s

Frase: «Si el año pasado brindaste con ese zumbido en el oído que es insoportable, que este año no sea igual.» · **1 CLIP**

### H09-a.mp4 · el brindis

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «Si el año pasado brindaste…»
**Formato:** FULL, después Gonza · **Encuadre:** CERRADO

### H09-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Primerísimo primer plano de dos copas de sidra chocando de noche, sidra dorada con burbujas que suben, luces cálidas de fiesta desenfocadas atrás, sólo las copas y los dedos desenfocados en las bases, sin caras. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H09-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the two glasses clink and a few drops of cider splash up while bubbles race to the surface. Crisp glass clink and festive murmur. No dialogue.
```

---

## HOOK 10 · 10 · Vacaciones · 10.99 s

Frase: «Vos decís: me voy de vacaciones. Sí, pero el pitido en el oído se va con vos. Vos no podés descansar, no te podés dormir. No podés disfrutar, no podés escuchar una conversación, no podés hacer... nada.» · **2 CLIPS**

### H10-a.mp4 · las vacaciones

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «Vos decís: me voy de vacaciones.»
**Formato:** SPLIT 50/50, mitad de ARRIBA (Gonza abajo) · **Encuadre:** ABIERTO

### H10-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Playa de la costa atlántica argentina en enero: filas de sombrillas de colores sobre la arena, mar calmo, figuras diminutas lejanas caminando en la orilla, cielo soleado. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### H10-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds gentle waves roll in and foam slides up the sand while the umbrellas flutter in the breeze. Waves and distant seagulls. No dialogue.
```

### H10-b.mp4 · no podés descansar ni de vacaciones

**Cubre:** «Vos no podés descansar, no te podés dormir» (hacia los 6-8 s)
**Formato:** SPLIT 50/50, mitad de ARRIBA · **Encuadre:** CERRADO

### H10-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Dormitorio de una cabaña frente al mar de noche, cama tendida con la almohada intacta, ventilador de techo girando arriba, velador encendido, cortina entreabierta sobre una ventana oscura. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### H10-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in. In the first 2 seconds the ceiling fan keeps turning and the curtain sways while the bed stays untouched. Fan hum and a faint high ringing tone. No dialogue.
```

---

## CUERPO · CUERPO (el mismo en los 10 videos) · C01 a C19

Sin personas ni caras. Producto Mentra en C15, C16, C17, C19. · **19 CLIPS**

### C01.mp4 · acumulación de trabajo

**Cubre:** «Llega fin de año y todo se junta, más trabajo,»
**Formato:** SPLIT (arriba) · **Encuadre:** ABIERTO

### C01 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Escritorio de oficina de noche con pilas altas de carpetas y papeles al lado de un monitor encendido y una lámpara de escritorio, oficina vacía desenfocada atrás, noche de verano. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C01 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in. In the first 2 seconds a top folder slides and the whole stack of papers shifts and settles, the monitor light flickers. Quiet office hum. No dialogue.
```

### C02.mp4 · estrés

**Cubre:** «más cansancio, más estrés.»
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C02 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de una mano apretando una pelota antiestrés roja sobre un escritorio, nudillos tensos, una taza de café frío y un teclado desenfocados atrás. Sólo la mano en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C02 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the fingers squeeze the stress ball hard and release, the ball deforming each time. No dialogue.
```

### C03.mp4 · el pitido sube

**Cubre:** «Y con eso el pitido en el oído sube 10 veces más.» (1.ª mención del pitido)
**Formato:** FULL (una de las pocas) · **Encuadre:** CERRADO

### C03 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: corte transversal del oído humano, las ondas de sonido en el canal auditivo y el oído interno brillan en rojo, fondo azul oscuro. no text.
```

### C03 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow push-in. Red sound waves inside the inner ear grow bigger and brighter, pulsing faster. No dialogue.
```

### C04.mp4 · la comida de la fiesta

**Cubre:** «Vienen las fiestas, la mesa llena de gente,»
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C04 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up cenital de una mano que sirve con una cuchara rodajas de vitel toné en un plato sobre un mantel de fiesta, una ensaladera de ensalada rusa y una panera en los bordes. Sólo la mano en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C04 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static top-down camera. In the first 2 seconds the spoon lowers two slices of vitel toné onto the plate and sauce drips slowly. No dialogue.
```

### C05.mp4 · el estallido / ruido

**Cubre:** «el ruido,»
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C05 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de una botella de sidra sostenida por una mano sobre una mesa de patio de noche, el corcho a punto de saltar, guirnalda de luces desenfocada atrás. Sin caras. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C05 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the cork shoots out with a pop, foam gushes over the neck of the bottle. Loud cork pop and fizzing. No dialogue.
```

### C06.mp4 · contar las horas

**Cubre:** «y vos contando las horas para irte a dormir.»
**Formato:** PIP CROMA ESQUINA (fondo) · **Encuadre:** CERRADO

### C06 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Un celular boca arriba sobre una mesa junto a platos sucios y copas vacías de una fiesta, la pantalla encendida marca 23:40, la fiesta desenfocada atrás. Nadie en cuadro. Los dígitos son el único texto. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
```

### C06 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in. In the first 2 seconds the screen's digits change from 23:40 to 23:41. Muffled party noise. No dialogue.
```

### C07.mp4 · el silencio después de la fiesta

**Cubre:** «Sabiendo que cuando se haga silencio,»
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C07 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Pileta de la cocina de noche, llena de platos sucios y copas después de una fiesta, una canilla que gotea, una única luz tenue arriba, todo quieto. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C07 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slow push-in. In the first 2 seconds a single drop falls from the tap into the sink and ripples through the water. Total silence with only the drip. No dialogue.
```

### C08.mp4 · el zumbido que no se va

**Cubre:** «el zumbido en el oído va a estar ahí.»
**Formato:** PIP CROMA CENTRO (fondo 3D) · **Encuadre:** CERRADO

### C08 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: oído interno en un espacio oscuro y silencioso, ondas sonoras rojas finas que siguen pulsando desde la cóclea, fondo oscuro. no text.
```

### C08 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow push-in. Thin red sound waves keep pulsing from the cochlea in the dark, never fading. No dialogue.
```

### C09.mp4 · se guarda el año que pasó

**Cubre:** «Y ahí se te pasa otro año más, y cada año se nota un poco más.»
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C09 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de dos manos cerrando la tapa de una caja de cartón llena de adornos navideños y luces enredadas, un rollo de cinta al lado, el estante de un placard atrás. Sólo las manos en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C09 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the hands fold the lid shut and press a strip of tape across it. No dialogue.
```

### C10.mp4 · fiesta en calma

**Cubre:** «…este año van a llegar a las fiestas distinto.» (la carga «más de 5.000 personas» va sin b-roll)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C10 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de una mano que corta un pan dulce con un cuchillo de pan sobre una tabla de madera, se ven las frutas abrillantadas en la rodaja, luz brillante de mañana de verano. Sólo la mano y el pan dulce en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C10 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the knife cuts a slow, clean slice through the pan dulce and the slice falls over on the board. No dialogue.
```

### C11.mp4 · la vía sublingual

**Cubre:** «Por eso está Mentra, un gotero que va debajo de la lengua»
**Formato:** FULL (una de las pocas) · SUBLINGUAL 3D · **Encuadre:** CERRADO

### C11 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: corte de la boca, gotas rosadas que caen bajo la lengua y se absorben en los vasos sanguíneos pequeños, fondo oscuro. Sin cara. no text.
```

### C11 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow push-in. Pink drops fall under the tongue, sink in and merge into the bloodstream. No dialogue.
```

### C12.mp4 · las ondas BAJAN

**Cubre:** «y ayuda a bajar la intensidad del zumbido.»
**Formato:** PIP CROMA CENTRO (fondo 3D) · **Encuadre:** CERRADO

### C12 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: oído interno con grandes ondas sonoras rojas dentro de la cóclea, fondo azul oscuro. no text.
```

### C12 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow push-in. The big red sound waves shrink step by step and turn from red to soft calm blue. No dialogue.
```

### C13.mp4 · bajar el volumen sin apagarlo

**Cubre:** «No lo elimina, solo lo baja.»
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C13 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de la perilla de volumen de un amplificador hi-fi vintage casi al máximo, luz indicadora cálida, metal cepillado. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C13 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the knob turns down smoothly to a low but not zero position and the indicator glow dims slightly. No dialogue.
```

### C14.mp4 · brindar otra vez (se sirve la sidra, no choca)

**Cubre:** «Si no, nada. Vas a brindar otra vez con ese pitido en el oído de fondo.»
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C14 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de una botella de sidra que sirve sidra dorada en una copa flauta, burbujas que suben, luces cálidas de fiesta desenfocadas atrás, sólo el pico de la botella y la copa. Sin caras. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C14 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds cider pours into the flute and foam climbs to the rim as bubbles rise. Pouring and fizzing sound. No dialogue.
```

### C15.mp4 · 3x2: tres frascos

**Cubre:** «Hoy está 3x2 con envío gratis y termina hoy.»
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C15 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de tres frascos de gotero Mentra idénticos en fila sobre una mesada oscura de cocina, tal cual la imagen de referencia del producto adjunta, etiqueta hacia la cámara, luz suave de día. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no ui. no blur.
```

### C15 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in. In the first 2 seconds light slowly sweeps across the three bottles from left to right. Veo should keep the bottle labels unchanged. No dialogue.
```

### C16.mp4 · llega a tu casa

**Cubre:** «…con envío gratis»
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C16 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Una caja de cartón de envío con el logo Mentra (tomá el logo de la imagen de referencia del producto adjunta) en el umbral de una casa en un día soleado de verano, puerta de entrada y plantas atrás. Nadie en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no ui. no blur.
```

### C16 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in on the box. In the first 2 seconds a light breeze moves the leaves of the potted plant next to the box. No dialogue.
```

### C17.mp4 · producto con garantía

**Cubre:** «Tenés 60 días de garantía.»
**Formato:** PIP CROMA ESQUINA (fondo) · **Encuadre:** CERRADO

### C17 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de un frasco de gotero Mentra, tal cual la imagen de referencia del producto adjunta, de pie sobre una mesa de madera clara, luz suave de día. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
```

### C17 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in on the bottle. In the first 2 seconds daylight shifts softly across the glass. Veo should keep the label unchanged. No dialogue.
```

### C18.mp4 · te devolvemos el dinero

**Cubre:** «Si vos no notás que el zumbido en el oído baja, te vamos a devolver todo el dinero sin excusas.»
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO

### C18 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de una mano que desliza hacia la cámara un sobre lleno de billetes de pesos argentinos sobre una mesa de madera, luz de día brillante, nada más en cuadro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C18 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the hand pushes the envelope forward across the table and lifts away. No dialogue.
```

### C19.mp4 · producto en mano, llamado a la acción

**Cubre:** «Que este fin de año sea distinto. Tocá el link acá abajo.»
**Formato:** PIP CROMA ESQUINA (fondo) · **Encuadre:** CERRADO

### C19 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de una mano que sostiene en alto hacia la cámara un frasco de gotero Mentra, tal cual la imagen de referencia del producto adjunta, un ambiente luminoso desenfocado atrás. Sólo la mano y el frasco en cuadro. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
```

### C19 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the hand gently turns the bottle so the label faces the lens. Veo should keep the label unchanged. No dialogue.
```

---

## OBSERVACIONES

### Puntos que la tabla o una regla no cerró (no son cambios)

- Pip croma de los arranques generados (H05-a, H05-b, C06, C17, C19) va en ESQUINA: la regla de pantalla verde centro sólo admite fondos 3D / unboxing / frasco Mentra UGC; los 3D (C08, C12) quedan en centro.
- Prompts de imagen en castellano (convención de la casa); prompts de video en inglés. Con producto Mentra sin «no text».
- Texto en cuadro, escrito entero y exacto: H01-a («DICIEMBRE» y números de los días), H02-a (2026), H05-b y C06 (hora), H08-a («Propósitos» / «bajar el pitido»). Ningún otro clip lleva letras. Mirar el frame generado.
- C14 (servir sidra) está en el mismo mundo que H09-a (copas chocando) pero con otro encuadre (cuello de botella sirviendo, sin choque). Si Leandro lo ve repetido, cambiarlo por 3D de ondas.
- C04 son manos que sirven vitel toné desde arriba, no «pasando fuentes» (eso ya lo hace H07-a).
- Nocturnas (H03-a, H04-a, H09-a, C05, C07) llevan luz declarada. Regla «siempre de día» quitada 08-10; las escenas en calle no se usan.
- Hooks 01, 03, 06, 08, 09 no necesitan 2.º clip (tras el arranque Gonza queda ≤4 s solo). 02, 04, 05, 07 y 10 sí.
- En H04/H10 (split) el b-roll queda en la mitad de arriba: en edición se recorta la imagen 9:16 a 9:8 centrada; por eso la acción está en la banda del medio.

