# MENTRA — H40 FOUNDER (Tapa vs. Baja) · prompts de B-ROLL

**31 clips** para generar a mano (Nanobanana Pro, después Veo 3.1): 14 de hooks y 17 del cuerpo.

> Gemelo del PDF `MENTRA-H40-FOUNDER-BROLL.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Cuántos clips** — **31 clips en total**: 14 de los 10 hooks (10 de arranque + 4 segundos clips) y 17 del cuerpo (el mismo cuerpo va en los 10 videos).

**Qué hace falta primero** — **PRIORIDAD 1**: los 10 arranques **H01-a a H10-a**. **PRIORIDAD 2**: los 3 segundos clips que hacen falta (H01-b, H02-b, H05-b) y los 13 del cuerpo marcados como mínimos. **PRIORIDAD 3 (margen)**: H09-b, C02, C06, C08, C17.

**Cómo se genera** — Cada clip son 2 pasos: la imagen en Nanobanana Pro (vertical 9:16) y después el video en Veo 3.1 (8 s) con esa imagen. Lo importante pasa en los primeros 2 s; en edición se usa lo que hace falta.

**Dónde guardarlos** — Carpeta **Downloads\FOUNDER\FOUNDER-H40-TAPA-VS-BAJA-CRUDOS\BROLL\**. Nombre = el código: **H01-a.mp4**, **H01-b.mp4**, **H02-a.mp4**… y **C01.mp4** a **C17.mp4**.

**Personas** — Sólo los arranques **H01-a, H03-a, H05-a, H07-a y H10-a** llevan una persona (uno por video). Todo lo demás: objetos, lugares, manos y 3D. En 01-05 la pregunta va escrita por encima (la pone la edición): la parte de arriba del cuadro queda libre. La onda roja del pitido va sólo en **H06-a y H07-a** (en el cuerpo, los 3D de ondas sí).

**Frascos Mentra** — Los clips **C14, C16 y C17** llevan el frasco: subí la foto de referencia del producto a Nanobanana junto con el prompt y no agregues «no text».

**Texto en el cuadro** — Ningún clip lleva letras: cajas, sobres, blíster, perillas y despertador van «sin ningún texto». Si Veo escribe algo, descartar la toma.

**Cuerpo: cuántos hacen falta** — Con ~53 s de cuerpo + CTA, para que Gonza nunca quede más de 5 s solo alcanzan **13 clips** (C01, C03, C04, C05, C07, C09, C10, C11, C12, C13, C14, C15, C16: split la mayor parte, pip de esquina en 4 y full sólo C09 y C12). Se entregan 17 para elegir con margen. La prueba social «más de 5.000 personas» va sin b-roll.

## QUÉ CLIPS HAY

| video | clips | tema |
|---|---|---|
| HOOK 01 | H01-a, H01-b | Todo lo que aprendí |
| HOOK 02 | H02-a, H02-b | Te sube al volver a casa |
| HOOK 03 | H03-a | Te lo digo de frente |
| HOOK 04 | H04-a | Las tres cosas lo tapan |
| HOOK 05 | H05-a, H05-b | No es tarde |
| HOOK 06 | H06-a | Nadie te lo explicó |
| HOOK 07 | H07-a | No es así |
| HOOK 08 | H08-a | Bajale el volumen |
| HOOK 09 | H09-a, H09-b* | Más dependés del ruido |
| HOOK 10 | H10-a | Sin audífonos ni pastillas |
| CUERPO | C01-C17 | 17 clips (13 mínimos, 4 de margen*) |

**Cómo se lee cada clip** — Código del archivo · qué frase cubre · formato y encuadre · qué comunica · prompt de imagen · prompt de video.

---

## HOOK 01 · 1 · Todo lo que aprendí · 5.97 s

Frase: «Si tenés zumbido en el oído, con todo lo que aprendí armando esta fórmula, te digo que sí, que sí se puede bajar.» · **2 CLIPS**

### H01-a.mp4 · dormitorio de día, no durmió

**Cubre:** 0 s a la 1.ª minipausa (~2 s) + la PREGUNTA encima: «Tengo pitido en el oído. ¿Hay una forma de bajarlo y poder dormir de noche?»
**Formato:** FULL ~2 s con la pregunta, después Gonza · **Encuadre:** ABIERTO
**Comunica:** no poder dormir (persona, de día)
**Persona:** es el ÚNICO clip con persona de este video.

### H01-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano abierto de un dormitorio de día con luz de mañana de primavera: una mujer argentina de unos 50 años sentada al borde de la cama deshecha, se frota los ojos, cansada, no durmió. El tercio de arriba del cuadro queda tranquilo y despejado (ahí la edición pone la pregunta en texto grande). Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H01-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slight push-in. In the first 2 seconds she rubs her eyes with both hands, lets out a tired breath and drops her hands to her lap. Soft morning room tone. No dialogue.
```

### H01-b.mp4 · armando la fórmula

**Cubre:** «…con todo lo que aprendí armando esta fórmula…» (hacia los 3-5 s; Gonza queda ≤5 s solo)
**Formato:** FULL (mismo formato del hook) · **Encuadre:** CERRADO
**Comunica:** se armó una fórmula, con método (manos, sin personas)

### H01-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano cenital cerrado de una gradilla con tres tubos de ensayo de vidrio sobre una mesada blanca de laboratorio, con líquidos transparentes; un gotero sostenido por una mano sobre el tubo del medio, con una gota rosa por caer. Sólo la mano y los tubos en cuadro. Luz de día. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H01-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static top-down camera. In the first 2 seconds the pink drop falls into the middle tube and blooms into soft pink swirls while the hand pulls away. Quiet lab room tone. No dialogue.
```

---

## HOOK 02 · 2 · Te sube cuando volvés a casa · 6.70 s

Frase: «Ese pitido insoportable en el oído sí se puede bajar. Y te cuento por qué te sube justo cuando volvés a casa.» · **2 CLIPS**

### H02-a.mp4 · llaves en la puerta al volver

**Cubre:** 0 s a la 1.ª minipausa (~2 s) + la PREGUNTA encima: «Cada vez que vuelvo del trabajo el pitido en el oído suena más fuerte. ¿Se puede bajar?»
**Formato:** FULL ~2 s con la pregunta, después Gonza · **Encuadre:** CERRADO
**Comunica:** volver del trabajo y que suba

### H02-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano cerrado desde ADENTRO de la casa: la puerta de entrada se abre hacia el hall y una mano con un llavero entra sosteniendo las llaves, el brazo y la mochila de trabajo al hombro en el borde del cuadro, luz cálida del atardecer de primavera entrando desde afuera. Sin caras. El tercio de arriba del cuadro queda tranquilo y despejado (ahí la edición pone la pregunta en texto grande). Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H02-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slight handheld feel. In the first 2 seconds the door swings open into the hall and the hand with the keys comes in and drops them on the hall table, warm dusk light spilling in behind. Door creak, quiet house. No dialogue.
```

### H02-b.mp4 · el interruptor, la casa en silencio

**Cubre:** «Y te cuento por qué te sube justo cuando volvés a casa.» (hacia los 4-6 s; Gonza queda ≤5 s solo)
**Formato:** FULL (mismo formato del hook) · **Encuadre:** CERRADO
**Comunica:** la casa en silencio que lo hace subir (sin personas)

### H02-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Primer plano de un interruptor de luz blanco en una pared de un pasillo, una mano apoyada sobre él; al fondo desenfocado un living vacío y en penumbra con un sillón. Sólo la mano en cuadro. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H02-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slow push-in. In the first 2 seconds the finger presses the switch and the empty living room lights up warm behind it; the house stays completely quiet. Faint high ringing tone. No dialogue.
```

---

## HOOK 03 · 3 · Te lo digo de frente · 3.70 s

Frase: «Con el zumbido en el oído hay algo para hacer, y ahora te lo digo de frente.» · **1 CLIP**

### H03-a.mp4 · sala de espera, el «acostumbrate»

**Cubre:** 0 s a la 1.ª minipausa (~2 s) + la PREGUNTA encima: «Me dijeron que me acostumbre. ¿De verdad no hay nada para hacer con el zumbido en el oído?»
**Formato:** FULL ~2 s con la pregunta, después Gonza · **Encuadre:** ABIERTO
**Comunica:** el «acostumbrate» que te dijeron (persona, resignada)
**Persona:** es el ÚNICO clip con persona de este video.

### H03-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano abierto de la sala de espera de un consultorio de día: una mujer argentina de unos 35 años sola, sentada en una silla, mirando el celular con gesto resignado (la pantalla no se ve), sillas vacías a los lados. El tercio de arriba del cuadro queda tranquilo y despejado (ahí la edición pone la pregunta en texto grande). Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H03-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slight push-in. In the first 2 seconds she scrolls slowly with her thumb, sighs and lets her shoulders drop. Quiet waiting-room ambience. No dialogue.
```

---

## HOOK 04 · 4 · Las tres cosas lo tapan · 4.77 s

Frase: «Nada te baja el pitido en el oído porque estas tres cosas que probaste lo están tapando.» · **1 CLIP**

### H04-a.mp4 · la mesa de luz: apartan los tres objetos

**Cubre:** 0 s a la 1.ª minipausa (~2 s) + la PREGUNTA encima: «Probé ruido blanco, audífonos y pastillas. ¿Por qué nada me bajó el pitido en el oído?»
**Formato:** FULL ~2 s con la pregunta, después Gonza · **Encuadre:** CERRADO
**Comunica:** probé de todo y nada (manos, sin personas)
**Ojo:** cuerpo y 09 NO repiten este encuadre (manos apartando los tres objetos).

### H04-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano cenital cerrado de una mesa de luz de madera de día: dos manos empujan con bronca hacia los costados un parlante cilíndrico negro, un audífono para sordera retroauricular color beige y una caja de pastillas blanca lisa, sin ningún texto. Sólo las manos y los tres objetos. El tercio de arriba del cuadro queda tranquilo y despejado (ahí la edición pone la pregunta en texto grande). Vertical 9:16, cuadro completo. no ui. no blur.
```

### H04-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static top-down camera. In the first 2 seconds both hands shove the speaker, the hearing aid and the pill box sharply to the sides, the box tumbling, leaving the table empty. No dialogue.
```

---

## HOOK 05 · 5 · No es tarde · 5.30 s

Frase: «No es tarde para bajar el zumbido en el oído, porque muchos de los que nos escriben lo tienen hace años.» · **2 CLIPS**

### H05-a.mp4 · hombre mayor en el sillón

**Cubre:** 0 s a la 1.ª minipausa (~2 s) + la PREGUNTA encima: «Hace diez años que escucho el zumbido en el oído. ¿Ya es tarde para bajarlo?»
**Formato:** FULL ~2 s con la pregunta, después Gonza · **Encuadre:** CERRADO
**Comunica:** años conviviendo (la edad)
**Persona:** es el ÚNICO clip con persona de este video. Que se lea MAYOR (pelo canoso, manos arrugadas).

### H05-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano cerrado de un hombre argentino de unos 70 años, pelo canoso, sentado en un sillón de living con luz dorada de la tarde de primavera por una ventana; la mano arrugada apoyada contra su oreja, mirada perdida. El tercio de arriba del cuadro queda tranquilo y despejado (ahí la edición pone la pregunta en texto grande). Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H05-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slow push-in. In the first 2 seconds he presses his fingertips against his ear, closes his eyes for a moment and slowly lowers his hand. Quiet afternoon room tone. No dialogue.
```

### H05-b.mp4 · los sobres que llegan

**Cubre:** «…porque muchos de los que nos escriben lo tienen hace años.» (hacia los 3-5 s; Gonza queda ≤5 s solo)
**Formato:** FULL (mismo formato del hook) · **Encuadre:** CERRADO
**Comunica:** mucha gente escribe (cartas, sin personas)

### H05-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano cenital cerrado de una pila de sobres de carta de papel crema, todos cerrados y sin ningún texto ni sellos, sobre una mesa de madera clara con luz de ventana de primavera; una mano apoya un sobre más sobre la pila. Sólo la mano y los sobres. Vertical 9:16, cuadro completo. no ui. no blur.
```

### H05-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static top-down camera. In the first 2 seconds a hand lays one more envelope on top of the stack, the pile shifts a little and settles. Soft paper sound. No dialogue.
```

---

## HOOK 06 · 6 · Nadie te lo explicó · 5.03 s

Frase: «El pitido en el oído sí se puede bajar, y te digo por qué nadie te lo explicó.» · **1 CLIP**

### H06-a.mp4 · 3D: la onda roja se calma (ONDA ROJA 1 de 2)

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «El pitido en el oído sí se puede bajar…»
**Formato:** FULL ~2 s, después Gonza plano cerrado · **Encuadre:** CERRADO
**Comunica:** se puede bajar (3D)
**Onda roja:** uno de los DOS arranques con onda roja (06 y 07).

### H06-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: corte transversal del oído humano visto de lado, una onda roja brillante del pitido pulsa fuerte en el canal auditivo, fondo azul oscuro. no text.
```

### H06-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow push-in. In the first 2 seconds the red wave pulses strongly, then calms ring by ring and fades out completely, leaving the ear in soft calm blue. No dialogue.
```

---

## HOOK 07 · 7 · No es así · 4.50 s

Frase: «¿Te dijeron que con el zumbido en el oído no había nada para hacer? Y no es así.» · **1 CLIP**

### H07-a.mp4 · cocina de noche, solo con el zumbido (ONDA ROJA 2 de 2)

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «¿Te dijeron que con el zumbido en el oído no había nada para hacer?»
**Formato:** FULL ~2 s, después selfie desde arriba · **Encuadre:** ABIERTO
**Comunica:** solo con el zumbido, «no hay nada para hacer» (persona)
**Persona:** es el ÚNICO clip con persona de este video. **Onda roja:** segundo y último arranque con onda roja.

### H07-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano abierto de una cocina de noche, a oscuras salvo la luz de la heladera abierta que le ilumina la cara: un hombre argentino de unos 50 años apoyado en la mesada con la mano en el oído; una onda sonora roja sutil sale de su oído. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H07-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slow push-in. In the first 2 seconds a faint red wave ripples out of his ear in slow rings while he presses his ear, the fridge light on his face. Quiet kitchen night and a faint high ringing. No dialogue.
```

---

## HOOK 08 · 8 · Bajale el volumen · 4.27 s

Frase: «Bajale el volumen al pitido en el oído desde adentro, sin taparlo con ruido.» · **1 CLIP**

### H08-a.mp4 · la perilla de volumen que baja

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «Bajale el volumen al pitido en el oído…»
**Formato:** PIP CROMA (fondo; Gonza recortado encima) · **Encuadre:** CERRADO
**Comunica:** bajar el volumen (control)
**Pip:** la perilla queda arriba; Gonza va en ESQUINA (ver observaciones).

### H08-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de la perilla de volumen lisa, sin números ni texto, de un amplificador de audio de metal cepillado, casi al máximo, luz indicadora cálida; una mano apoyada en ella. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no text. no ui. no blur.
```

### H08-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the hand turns the knob down smoothly, the indicator glow dims slightly and the hand lets go. Soft electronic hum fading. No dialogue.
```

---

## HOOK 09 · 9 · Más dependés del ruido · 5.43 s

Frase: «Cuanto más tapás el zumbido en el oído, más dependés del ruido, porque apenas lo apagás, vuelve igual.» · **2 CLIPS (el 2.º es margen)**

### H09-a.mp4 · dormitorio de noche, el parlante se apaga

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «Cuanto más tapás el zumbido en el oído, más dependés del ruido…»
**Formato:** FULL ~2 s, después Gonza · **Encuadre:** ABIERTO
**Comunica:** apagás el ruido y vuelve

### H09-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano abierto de un dormitorio de noche, cama deshecha vacía; en la mesa de luz un parlante de ruido blanco redondo con una lucecita blanca encendida, única luz del cuarto además del azul tenue de la ventana. Nadie en cuadro. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H09-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slow push-in. In the first 2 seconds the speaker's small light fades out and the room sinks into darkness except the faint blue of the window; the white noise stops. Faint high ringing tone appears. No dialogue.
```

### H09-b.mp4 · la vela que se vuelve a prender (MARGEN)

**Cubre:** «…porque apenas lo apagás, vuelve igual.» (hacia los 3-5 s; Gonza queda ≤4 s solo, el clip es margen)
**Formato:** FULL (mismo formato del hook) · **Encuadre:** CERRADO
**Comunica:** lo apagás y vuelve (sin personas)

### H09-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Primer plano de una vela de cumpleaños sobre el borde de una torta lisa en una mesa de cocina de día, la llama recién apagada con un hilo de humo y la mecha todavía al rojo vivo. Sólo la vela en cuadro. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H09-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the thread of smoke rises, then the wick glows brighter and the flame ignites again by itself back to full height. No dialogue.
```

---

## HOOK 10 · 10 · Sin audífonos ni pastillas · 5.91 s

Frase: «¿Sabías que podés bajar el pitido en el oído sin audífonos, sin ruido blanco y sin pastillas para dormir?» · **1 CLIP**

### H10-a.mp4 · patio a la tarde, la calma

**Cubre:** 0 s a la 1.ª minipausa (~2 s): «¿Sabías que podés bajar el pitido en el oído…?»
**Formato:** FULL ~2 s, después Gonza + íconos tachados (los arma la edición, no se generan) · **Encuadre:** ABIERTO
**Comunica:** la calma sin depender de nada (persona)
**Persona:** es el ÚNICO clip con persona de este video.

### H10-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Plano abierto del patio de una casa argentina a la tarde de primavera: un hombre argentino de unos 55 años leyendo un libro tranquilo en una reposera, sin audífonos ni auriculares, plantas en macetas y paredes encaladas atrás, luz suave. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### H10-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slow push-in. In the first 2 seconds he turns a page, a light breeze moves the potted plants and he looks up and relaxes his shoulders. Gentle patio ambience. No dialogue.
```

---

## CUERPO · CUERPO (el mismo en los 10 videos) · C01 a C17

Sin personas ni caras. 3D en 13 de 17 (sobre todo adentro del oído). Producto Mentra en C14, C16, C17. Tiempos «~» = estimados por palabras (cuerpo ~38 s + CTA ~14,5 s ≈ 53 s). · **17 CLIPS (13 mínimos)**

### C01.mp4 · 3D: la cápsula dorada que está vacía (cura no hay)

**Cubre:** «Cura no hay, y el que te promete eliminarlo te miente,» (~2-4 s del cuerpo)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO
**Comunica:** la promesa milagrosa que no cumple: la «cura» por dentro está vacía (3D)

### C01 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: una cápsula dorada brillante y perfecta, flotando sola y girando lento, con un reflejo de luz como si fuera milagrosa, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
```

### C01 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow orbit. In the first 2 seconds the golden capsule splits open into two halves: it is completely empty inside, only a few specks of dust drift out and its glow dims. No dialogue.
```

### C02.mp4 · 3D: la manta que tapa el hilo que vibra (MARGEN)

**Cubre:** «pero casi todo lo que probaste lo tapa.» (~4-6 s)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO
**Comunica:** taparlo no lo apaga (el pitido contado con textura: un hilo de metal que vibra)
**Ojo:** con H09-b (vela) son los dos «tapar/apagar»: sólo UNO en el mismo video.

### C02 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: un hilo fino de metal incandescente, blanco y tenso, que vibra suspendido en el aire como la cuerda de un instrumento; arriba, a punto de caer, una manta gruesa de lana gris, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
```

### C02 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the heavy wool blanket drops over the glowing wire and covers it, but the wire keeps vibrating underneath: the fabric trembles and its light still shines through the weave. Muffled high-pitched hum. No dialogue.
```

### C03.mp4 · 3D: la estática del ruido blanco tapa la onda adentro del oído

**Cubre:** «El ruido blanco lo tapa mientras esté prendido,» (~6-8 s)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO
**Comunica:** el ruido blanco tapa sólo mientras suena (3D adentro del oído; el ruido con textura de estática)
**Ojo:** otro encuadre que 04 (manos apartando) y 09 (dormitorio de noche, se apaga).

### C03 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: corte del oído interno, la cóclea en espiral con una onda sonora roja fina adentro, cubierta por una nube densa de granos grises de estática, como arena suspendida, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
```

### C03 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow push-in. In the first 2 seconds the grey static grains swirl and cover the red wave completely; then the static thins out and the red wave is still there, pulsing exactly the same. Soft white-noise hiss. No dialogue.
```

### C04.mp4 · 3D: el volumen que entra desde afuera y no llega

**Cubre:** «los audífonos suben el volumen desde afuera» (~9-11 s)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO
**Comunica:** los audífonos meten sonido desde afuera y no llegan a la causa (3D adentro del oído)
**Ojo:** las ondas que entran son doradas (no la roja del pitido); no repite la estática del 03.

### C04 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: corte lateral del oído, el canal auditivo con el tímpano al fondo y, más adentro, la cóclea en espiral; anillos grandes de ondas sonoras doradas entrando desde afuera por el canal, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
```

### C04 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow lateral travelling. In the first 2 seconds bigger and bigger golden sound rings rush in from outside through the canal and slam against the eardrum, which shakes hard, but the rings stop there and never reach the cochlea deeper inside. No dialogue.
```

### C05.mp4 · 3D: el cerebro que se apaga

**Cubre:** «y las pastillas para dormir te duermen,» (~11-14 s)
**Formato:** PIP CROMA ESQUINA (fondo 3D) · **Encuadre:** CERRADO
**Comunica:** la pastilla te duerme a vos (3D adentro del cuerpo); el C06 remata: la onda del oído sigue

### C05 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: un cerebro translúcido azul visto de perfil, con muchas luces cálidas pequeñas encendidas en sus redes, flotando sobre un fondo azul oscuro. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no text.
```

### C05 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow push-in. In the first 2 seconds the warm lights across the brain dim one by one, like a city going to sleep, until it rests in a soft dark blue. No dialogue.
```

### C06.mp4 · 3D: la onda sigue pulsando (MARGEN)

**Cubre:** «pero el pitido sigue ahí.» (~14-16 s)
**Formato:** PIP CROMA ESQUINA (fondo 3D) · **Encuadre:** CERRADO
**Comunica:** dormís pero el pitido no se va (3D de la cóclea)
**Ojo:** la onda NO se apaga (el 06 sí); acá es lo contrario, persiste.

### C06 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: primer plano de la cóclea con una onda sonora roja fina que sigue pulsando, fondo azul oscuro. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no text.
```

### C06 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow orbit around the cochlea. The thin red wave keeps pulsing at the same strength from the first second to the last; it never fades. No dialogue.
```

### C07.mp4 · 3D: el capilar angosto (poca circulación)

**Cubre:** «trabaja sobre una causa real: la poca circulación del oído,» (~17-21 s)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO
**Comunica:** poca circulación en el oído (3D del mecanismo)

### C07 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: corte de un capilar del oído interno con glóbulos rojos avanzando lento por un tramo angosto y muy pocos pasando, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
```

### C07 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow travelling along the narrow section. In the first 2 seconds the red cells slow down and bunch up at the narrowing, only a few squeezing through. No dialogue.
```

### C08.mp4 · 3D: entrar desde adentro (MARGEN)

**Cubre:** «…desde adentro.» (~20-21 s)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO
**Comunica:** actuar desde adentro del oído (3D)

### C08 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: vista desde el canal auditivo hacia el oído interno, la cóclea en espiral al fondo de un túnel tenue, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
```

### C08 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow forward travelling. In the first 2 seconds the camera glides through the ear canal and the spiral cochlea grows larger ahead. No dialogue.
```

### C09.mp4 · 3D sublingual: las gotas bajo la lengua

**Cubre:** «Es un gotero sublingual con 7 activos,» (~21-24 s). Gonza ya tiene el gotero en mano en el a-roll.
**Formato:** FULL (una de las pocas) · SUBLINGUAL 3D · **Encuadre:** CERRADO
**Comunica:** el gotero va debajo de la lengua (3D, sin cara)

### C09 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: corte de la boca vista de lado, gotas rosadas que caen bajo la lengua y se absorben en los vasos sanguíneos pequeños, fondo oscuro. Sin cara. no text.
```

### C09 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow push-in. In the first 2 seconds pink drops fall under the tongue, sink in and merge into the tiny blood vessels. No dialogue.
```

### C10.mp4 · 3D: ginkgo y melisa que se vuelven luz y entran a la sangre

**Cubre:** «entre ellos está la melisa y el ginkgo biloba.» (~24-27 s)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO
**Comunica:** ingredientes naturales que llegan adentro (3D de las hojas + vaso sanguíneo)

### C10 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: una hoja de ginkgo biloba en abanico y una ramita de melisa, translúcidas, con las nervaduras brillando en dorado, flotando sobre un fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
```

### C10 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow push-in. In the first 2 seconds the ginkgo leaf and the melissa sprig dissolve into tiny golden particles that flow down into a glowing blood vessel below and travel along it. No dialogue.
```

### C11.mp4 · 3D: el sueño como terciopelo que respira (dormís mejor)

**Cubre:** «A las dos semanas se puede notar que dormís mejor.» (~27-30 s)
**Formato:** PIP CROMA ESQUINA (fondo 3D) · **Encuadre:** CERRADO
**Comunica:** dormir mejor, descanso (lo no tangible contado con textura)
**Ojo:** no repite el dormitorio con persona del arranque 01.

### C11 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: una superficie de terciopelo azul noche que ondula en olas anchas y lentas, como una respiración tranquila, con un brillo cálido suave sobre las crestas. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no text.
```

### C11 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Very gentle slow orbit. In the first 2 seconds the velvet waves slow down and grow smoother and wider, like breathing settling into deep sleep. No dialogue.
```

### C12.mp4 · 3D: las ondas BAJAN desde adentro

**Cubre:** «Al mes afloja el zumbido.» (~30-32 s)
**Formato:** FULL (una de las pocas) · 3D · **Encuadre:** CERRADO
**Comunica:** el zumbido afloja, baja de intensidad (3D)
**Ojo:** cinta que baja de tamaño y cambia de color, sin apagarse; no repite el 06.

### C12 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: una cinta de onda sonora roja, de grandes picos, flotando sobre un fondo azul oscuro. no text.
```

### C12 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow push-in. In the first 2 seconds the big peaks of the red wave shrink step by step from the inside, the ribbon turning from red to soft calm blue; the wave never disappears, it just gets small. No dialogue.
```

### C13.mp4 · 3D: el capilar que se abre de a poco (3 meses)

**Cubre:** «Y el tratamiento completo son 3 meses.» (~32-35 s)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO
**Comunica:** proceso de a poco, el tiempo (3D adentro del oído)
**Ojo:** remata el C07 (el capilar angosto): podés usar la imagen del C07 como base; acá se ensancha en tres pasos.

### C13 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: corte de un capilar del oído interno con un tramo angosto y glóbulos rojos que pasan con dificultad, fondo azul oscuro. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text.
```

### C13 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Slow travelling along the vessel. In the first 2 seconds the narrow section widens in three clear steps, a soft pulse of light at each step, and the red cells start flowing freely through it. No dialogue.
```

### C14.mp4 · el frasco Mentra: no perdés nada / garantía

**Cubre:** «Y si no te funciona, no perdés nada. Tenés 60 días de garantía.» (arranque del CTA, ~38-41 s)
**Formato:** PIP CROMA ESQUINA (fondo) · **Encuadre:** CERRADO
**Comunica:** producto Mentra con garantía
**Producto:** subir la foto de referencia del frasco; SIN «no text.»

### C14 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de un frasco de gotero Mentra, tal cual la imagen de referencia del producto adjunta, de pie sobre una mesa de madera clara, luz suave de día. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
```

### C14 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in on the bottle. In the first 2 seconds daylight shifts softly across the glass. Veo should keep the label unchanged. No dialogue.
```

### C15.mp4 · el sobre de plata que vuelve

**Cubre:** «Si vos no notás que baja, te vamos a devolver todo el dinero, sin excusas.» (~44-47 s)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO
**Comunica:** te devolvemos el dinero (manos)

### C15 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de una mano que apoya sobre un mostrador de madera un sobre abierto con billetes de pesos argentinos y lo desliza hacia la cámara. Sólo la mano, el sobre y los billetes, luz de día. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no text. no ui. no blur.
```

### C15 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the hand slides the open envelope across the counter toward the lens and lifts away, the bills fanning slightly. No dialogue.
```

### C16.mp4 · tres frascos Mentra (3x2)

**Cubre:** «Hoy está 3x2 con envío gratis hasta el día de hoy.» (~47-51 s)
**Formato:** SPLIT (arriba) · **Encuadre:** CERRADO
**Comunica:** oferta 3x2, producto Mentra
**Producto:** subir la foto de referencia; SIN «no text.»

### C16 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de tres frascos de gotero Mentra idénticos en fila sobre una mesada oscura de cocina, tal cual la imagen de referencia del producto adjunta, etiqueta hacia la cámara, luz suave de día. Vertical 9:16; toda la acción en la banda del medio (25%-75% de la altura) para recortarla a la mitad de arriba 9:8 de un split 50/50. no ui. no blur.
```

### C16 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slow push-in. In the first 2 seconds light slowly sweeps across the three bottles from left to right. Veo should keep the bottle labels unchanged. No dialogue.
```

### C17.mp4 · frasco en mano hacia cámara (MARGEN)

**Cubre:** «Tocá el link acá abajo.» (~51-53 s, final)
**Formato:** PIP CROMA ESQUINA (fondo) · **Encuadre:** CERRADO
**Comunica:** llamado a la acción, producto Mentra
**Producto:** subir la foto de referencia; SIN «no text.»

### C17 · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de una mano que sostiene en alto hacia la cámara un frasco de gotero Mentra, tal cual la imagen de referencia del producto adjunta, un ambiente luminoso desenfocado atrás. Sólo la mano y el frasco. Vertical 9:16; el sujeto principal arriba a la izquierda, la esquina inferior derecha calma y vacía (ahí va una persona recortada). no ui. no blur.
```

### C17 · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. In the first 2 seconds the hand gently turns the bottle so the label faces the lens. Veo should keep the label unchanged. No dialogue.
```

---

## OBSERVACIONES

### Puntos que la tabla o una regla no cerró (no son cambios)

- Tabla ARRANQUE GENERADO respetada tal cual. Salvo el sexo/edad de la persona en 01 (mujer ~50), 03 (mujer ~35) y 10 (hombre ~55), que la tabla no fijaba: elegidos para que los cinco videos con persona no sean todos el mismo perfil.
- Segundos clips: Gonza queda ≤5 s solo si el arranque se superpone a su voz (06-10); si en 01-05 el arranque va ANTES de Gonza, 01 (5,97 s), 02 (6,70 s) y 05 (5,30 s) necesitan el 2.º clip. Por eso H01-b, H02-b y H05-b van como necesarios; H09-b (5,43 s) es margen. 10 no lleva 2.º: sus íconos tachados cubren esa parte.
- 08: la perilla queda arriba y la esquina inferior derecha vacía, así sirve con Gonza en esquina (la regla de pip centro sólo admite fondos 3D/unboxing/frasco Mentra). Con Gonza centrado tapa la perilla.
- (17-10, Leandro) Cuerpo en 3D: 13 de 17 (8 adentro del oído o del cuerpo, 3 de lo no tangible: el pitido, el sueño y la onda, 2 de objeto: la cápsula y las hojas). Reales sólo C14-C17 (frasco Mentra con su foto y el sobre del dinero). Cada 3D muestra algo que sucede, no una lista de cosas.
- El 3D de C06 (onda que persiste) y C12 (cinta que baja y cambia a azul) se distinguen del arranque 06 (onda que se calma y se apaga) por encuadre y por acción; si Leandro los ve parecidos, quedan C06 y C08 como los primeros en sacar (son margen).
- H09-b (vela) y C02 (almohadón sobre despertador) son dos metáforas de «tapar/apagar» en el mismo video: C02 es margen; si se usan los dos, elegir sólo uno.
- Tiempos del cuerpo (~): estimados por cantidad de palabras, no medidos. La edición recoloca cada clip según la voz.
- Prompts de imagen en castellano; prompts de video en inglés. Con producto Mentra sin «no text».

