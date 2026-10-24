# MENTRA LABS — CÓMO SE HACE EL B-ROLL

> Manual para armar la **mitad de abajo** de los cuerpos en pantalla dividida (CUERPO CTA MAÑANA / NOCHE) y el pool de clips de producto. Sale del desarme cuadro por cuadro del winner de Bálsamo de Tala y de las reglas de marca de Mentra. Corte: 2026-09-09.
>
> Este doc **decide el b-roll**: qué clips existen, cómo se prompean y cómo se cortan. No decide el guión ni el a-roll. Donde contradice al `mentra-doc-de-produccion` (lugares sin gente, manos genéricas, clips sin remate), es una decisión deliberada para el modelo de pantalla dividida, no un descuido.

---

## 0 · El principio

**El frasco es el 20 %. El otro 80 % es lo que tiene adentro, lo que no tiene, contra quién compite y qué le pasa a quien lo usa.**

En el winner de TALA el producto aparece en menos de un cuarto de los cortes. El trabajo de persuasión lo hacen la materia prima cruda, el enemigo en blanco y negro, la góndola del mercado y la persona que lo usa. Un pool de b-roll que sólo tiene el frasco en distintas mesas no sirve para montar un cuerpo entero.

---

## 1 · Las ocho familias de b-roll

| # | Familia | Qué transmite | Ejemplos Mentra |
|---|---|---|---|
| 1 | **PRODUCTO** | *Esto es, y lo tengo yo* | caja+frasco en mano · frasco entre dedos girando · gota ROSA colgando · pipeta a contraluz |
| 2 | **USO** | *Así se toma, es rutina* | toma sublingual (el molde) · frente al espejo · cargar la pipeta · tapar y seguir |
| 3 | **MATERIA PRIMA** | *Lo que tiene adentro es real* | hojas de ginkgo (macro + bolsa) · melisa (bolsa + mano) |
| 4 | **EL ENEMIGO** (B&N + prohibido) | *Lo que NO tiene / lo que hacen los otros* | cápsulas en blíster · polvo en cápsulas · línea industrial · azúcar, trigo, café, leche |
| 5 | **EL MERCADO** | *Te mienten en masa* | estante de farmacia · góndola de vitaminas · unboxing de cápsulas genéricas |
| 6 | **FÁBRICA PROPIA** (a color, cálida) | *Industria argentina, concentración real* | filas de frascos · llenado ROSA · tapado · encajado · control a contraluz |
| 7 | **AUTORIDAD** | *Un profesional lo indica* | médica entrega el frasco · muestra la pipeta · maqueta del oído · audiometría |
| 8 | **PERSONA** | *Le pasó a alguien como vos* | manos de clienta +45 con el frasco · selfie semana 1 · 4 · 6 · hija se lo da a la madre |

**Materia prima honesta:** sólo ginkgo y melisa tienen imagen cruda. Selenio, B6, B9, B12 y D3 no — una naranja para la B6 sería inventar la fuente. Cuando la voz los nombra, se sostiene la pipeta ROSA (el concentrado), no se fuerza un alimento.

**Antes/después no aplica.** El tinnitus no se ve. El equivalente de las cards de TALA son capturas de **comentarios reales** de clientes — nunca fabricados.

---

## 2 · Cómo se escribe un prompt

Cada clip lleva dos líneas: **Nanobanana Pro** (el primer frame) y **Veo 3.1** (lo que pasa en los 8 s).

### 2.1 · Nanobanana Pro

```
ugc, iPhone shot. <encuadre>. <sujeto y estado> <acción como estado> <superficie>, <luz>. <nadie en cuadro | sin cara en cuadro>. no text. no ui. no blur.
```

- **Nomenclatura fija:** abre con `ugc, iPhone shot.` (así escrito). Los selfies abren con `ugc, iPhone selfie shot.`
- **Encuadre después de la nomenclatura**, antes que todo lo demás: `close-up llenando el cuadro` · `macro llenando el cuadro` · `plano cerrado` · `plano cerrado de manos` · `plano medio` · `plano cenital cerrado` · `plano cerrado picado`. Si el encuadre va al final, el frasco sale chico.
- **El frasco se nombra, no se describe:** `frasco de gotero Mentra` + estado (`cerrado` · `empezado` · `abierto` · `todavía en la caja`). Sin ámbar, sin etiqueta, sin rótulo.
- **Pipeta afuera → líquido ROSA**, en imagen y en video. Con el frasco cerrado no aplica.
- **Distancia declarada:** `cerca de la cámara`. «Frente a la cámara» no dice a qué distancia y el motor lo aleja.
- **Superficie sí, fondo no** («sobre madera» sí; «fondo claro» no). Excepción: cuando el fondo es el pedido («la esquina de dos paredes lisas»).
- **Manos y personas: siempre +45 declarado** (`mano de hombre de 55`, `dedos de una mujer de 55`). Sin edad, el motor entrega manos de 30.
- **De día y puertas adentro.** «Luz de atardecer» está permitida como luz; la noche no.
- **Tope: 40 palabras.**
- **Consultorio:** luz cálida, madera, y dos negativos fijos: `sin luz fría, sin carteles.` Un cartel en la pared es texto inventado en inglés garantizado.
- **La toma sublingual, el molde:** `cabeza derecha, boca apenas entreabierta, el gotero Mentra debajo de la lengua, líquido ROSA en la pipeta, sin gotas`. Nunca lengua afuera ni cabeza atrás.

### 2.2 · Veo 3.1

```
<Movimiento de cámara>. Handheld phone in one hand, that's where the camera is, slight natural movement, small drift and wrist micro-corrections, no extreme shake, no stabilization. <La acción, en el medio del clip>. <He/She does not speak.> Silent b-roll, no dialogue. no text. no ui.
```

- **El movimiento va primero** (`Slow push-in` · `Slow orbit` · `Slow travelling` · `Slow tilt down` · `Static framing`): el modelo pondera lo que está al principio.
- **La línea handheld, en tres capas:** dispositivo y posición física (`phone in one hand, that's where the camera is`) → causa del movimiento (`drift`, `wrist micro-corrections`) → tope (`slight`, `no extreme shake`). Sin tope, Veo se pasa de temblor. Si sale de más, el único ajuste es `slight` → `barely visible`.
- **POV:** `phone in the other hand`. **Selfie:** `phone at arm's length`.
- **Consultorio:** agregar `No cold clinical light, no hospital look.`
- **Nadie habla:** `She does not speak` cuando hay cara. Sin voz en off nunca.
- **La acción va en el medio, no al final.** Ver §3.4: los clips se cortan antes del remate, así que el Veo tiene que tener la acción ya empezada a los 2 s y todavía en curso a los 6 s.

### 2.3 · Generación

- El motor **ignora la toma sublingual** aunque el prompt esté bien: se generan varias y se elige por frame.
- La **etiqueta** es el defecto crónico: se inventa texto. Mirar con zoom cada clip y descartar. Los clips donde la etiqueta es protagonista (etiquetadora, frasco girando de frente) fallan más: preferir la etiqueta de canto o parcial.
- El **blanco y negro y el signo de prohibido se aplican en edición**. Los prompts van a color: si se genera en B&N no hay vuelta atrás.
- De un Veo de 8 s salen **3 o 4 cortes de lista** (0,5–1 s). El pool rinde más de lo que parece.
- Una misma cara en varios clips (selfie semana 1 · 4 · 6) se genera desde la **misma imagen madre** o salen tres personas distintas.

---

## 3 · Cómo se corta

Medido sobre el winner de TALA: 46 cortes en 80 s, mediana 1,8 s, distribución **bimodal** — un modo en 0,5 s (listas) y otro en 2,5–3,5 s (argumento). **No hay grilla de 3 s.** El corte lo manda la palabra.

### 3.1 · Seis layouts, y cambiar de layout es un corte

| Layout | Qué se ve | Cuándo |
|---|---|---|
| **A** | b-roll a pantalla completa, **el avatar recortado sin fondo, chico, abajo** | hook — el producto antes que la cara |
| **B** | avatar a pantalla completa con el frasco en sus manos | demo («yo lo formulé») — sólo si el a-roll se grabó con producto |
| **C** | split: avatar arriba, b-roll abajo | el cuerpo del argumento |
| **D** | testimonial a pantalla completa, **el avatar desaparece** | la prueba en el tiempo (semana 1 · 4 · 6) |
| **E** | avatar arriba, card abajo, banda de oferta | comentarios reales + oferta a la vez |
| **F** | avatar a pantalla completa con el frasco, 4 ángulos en ~4 s | CTA |

Los cambios de layout caen donde cambia la **función** del bloque: hook → demo → argumento → prueba → oferta → CTA.

### 3.2 · Los tres tempos

| Tempo | Duración | Cuándo | Cómo |
|---|---|---|---|
| **Ráfaga** | 0,2–1 s por clip | listas: activos, «sin», montaje de mercado | un clip por sustantivo, el corte cae **sobre** la palabra (±0,2 s) |
| **Argumento** | 2–4 s | explicación: mecanismo, villano, fábrica | micro-movimiento nativo (mano, pan) |
| **Sostén** | 5–8 s | hook, toma sublingual, cierre; o explicación abstracta sin sustantivo nuevo | **zoom lento digital** dentro del clip, no corte |

**Se alterna ráfaga y sostén.** Nunca dos ráfagas seguidas, nunca dos sostenes largos seguidos.

### 3.3 · Las condiciones de corte

1. **Aparece un sustantivo con imagen → corte.** Simultáneo con la palabra en las listas; anticipado 0,3–0,5 s sólo al arrancar una oración («y» antes de «colágeno», «eso» antes de «lo podés notar»).
2. **No hay sustantivo nuevo → no se corta.** El clip se sostiene y se mueve (zoom lento). El clip más largo de TALA son 5,6 s de una estantería con zoom.
3. **Un concepto dura más de ~1 s → cambia el ángulo, no el tema.** Ginkgo = hojas macro + hojas con gota. Frasco rojo = dos ángulos. Cada etapa del testimonial = 2–3 encuadres. El CTA = 4 ángulos del frasco.
4. **Cambia el bando → corte + cambio de paleta.** El «en cambio» es el corte más importante: de la línea industrial ajena a la clienta con el frasco, de frío a cálido. Tres temperaturas: B&N + prohibido sólo para la lista «sin»; frío/industrial para el mercado y el villano; cálido para lo propio.
5. **Flashes de 0,2 s como puntuación.** Un plano general de 6 cuadros antes del clip que importa (la fábrica ajena antes de los frascos). No se lee, se siente.
6. **Nunca se corta por tiempo.**

### 3.4 · El punto de entrada y de salida

- **Entra con la acción ya empezada.** La mano ya está en la bolsa, el pistón ya baja. Cero cuadros de preparación.
- **Sale antes del remate.** La tapa nunca termina de cerrarse, la gota nunca termina de caer. El remate es la palabra siguiente. Por eso el Veo lleva la acción en el medio (§2.2).
- **Corte seco siempre.** Ni fundidos ni slides. El único movimiento de edición es el zoom lento dentro de un clip largo.
- **El caption va por su cuenta:** palabra o frase corta, cambia cada ~1 s, no respeta los cortes. Dos ritmos que se cruzan.
- **Audio sin aire:** la voz del winner no tiene pausas mayores a 530 ms y el a-roll no tiene jump cuts. El b-roll pone la energía que la cara no pone.

### 3.5 · Mapa de corte — CUERPO CTA MAÑANA

| Frase | Layout | Clips y tempo |
|---|---|---|
| «Formulamos un gotero sublingual llamado Mentra Labs» | **A** | caja+frasco POV 1 s → frasco entre dedos 1,8 s → gota rosa 0,8 s |
| «con una sola condición… lo que realmente funciona» | C | manos de clienta destapando 2,6 s → producto con hojas alrededor, zoom lento 3,5 s |
| «Son solo siete activos:» | C | frasco con hojas 1 s |
| «melisa, ginkgo biloba,» | C — ráfaga | bolsa melisa 0,7 · hojas ginkgo macro 0,5 + hojas con gota 0,4 |
| «vitamina B12, B9, D3 y selenio» | C — sostén | pipeta ROSA a contraluz 2 s |
| «cada una cumple una función» | C | gota colgando 1,2 s |
| «sin diluyentes, sin relleno, nada está de más» | C — B&N + prohibido | flash fábrica ajena 0,2 → polvo en cápsulas 1,2 → blísters 1 → línea industrial 1,5 |
| «cuando lo empezás a usar… dos semanas» | C | toma sublingual en el espejo 2,5 s |
| «al primer mes… al tercer mes… menos zumbido» | **D** | selfie semana 1 (2 ángulos) → 4 (2) → 6 (2), ~1,6 s c/u |
| «quince gotas a la mañana y a la noche» *(si queda)* | C | cargar pipeta 1,5 → toma 1,5 |
| «sesenta días de garantía… te devolvemos» | **E** | 3 capturas de comentarios reales, 2 s c/u, banda de oferta |
| «Hoy está… te dejo el link» | **F** | frasco en manos: cerrado 1 → gira 1 → destapa 1 → pipeta rosa 0,8 |

> ⚠ Reportado sobre los cuerpos grabados, contra la ficha de marca: se dice la cantidad de gotas (no se dice nunca); se enumeran seis activos y falta la B6 (los siete no se enumeran); «dos semanas» y «tercer mes» contradicen el claim de semana 4–6; «dos por uno» no es la oferta de la ficha (pack 3×2). Se decide si se regraba o se corta en edición.

---

## 4 · El pool de prompts

Línea handheld abreviada en todos como **[HH]** = `Handheld phone in one hand, that's where the camera is, slight natural movement, small drift and wrist micro-corrections, no extreme shake, no stabilization.` Cierre de Veo en todos = `Silent b-roll, no dialogue. no text. no ui.`

### 4.1 · PRODUCTO y USO

**P1 — La toma sublingual (el molde)**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. mujer de 55 años argentina, cocina de día, cabeza derecha, boca apenas entreabierta, el gotero Mentra debajo de la lengua, líquido ROSA en la pipeta, sin gotas. no text. no ui. no blur.
Veo 3.1: Slow push-in on her face. [HH] Head straight, mouth barely open, the dropper tip goes under her tongue in one quick motion, no drops falling, pink liquid in the pipette, she closes the bottle and moves on. She does not speak.
```

**P2 — POV en mano, atardecer, esquina de dos paredes lisas**
```
Nanobanana Pro: ugc, iPhone shot. close-up llenando el cuadro. POV, mano de un hombre de 55 años sosteniendo un frasco de gotero Mentra cerrado cerca de la cámara, detrás la esquina de dos paredes lisas, luz naranja de atardecer en el vidrio. no text. no ui. no blur.
Veo 3.1: Slow push-in until the bottle fills the frame. POV, phone in the other hand, that's where the camera is, slight natural movement, no extreme shake, no stabilization. The hand holds the bottle close to the lens against the bare corner of two plain walls and tilts it slowly, orange sunset light flaring through the glass.
```

**P3 — Súper close-up destapando el gotero**
```
Nanobanana Pro: ugc, iPhone shot. macro llenando el cuadro. dedos de una mujer de 55 años en la tapa de un frasco de gotero Mentra sobre madera, la pipeta a medio salir, líquido ROSA adentro de la pipeta, luz de día pareja. no text. no ui. no blur.
Veo 3.1: Slow push-in on the cap. [HH] The fingers unscrew the cap and lift the dropper out, pink liquid visible inside the pipette, no drops falling.
```

**P4 — Persona mayor sacándolo de la caja**
```
Nanobanana Pro: ugc, iPhone shot. plano medio. hombre de 68 años argentino en la mesa del comedor de día, la caja de envío abierta, con el frasco de gotero Mentra en la mano, mirando el frasco. no text. no ui. no blur.
Veo 3.1: Slow push-in from the box to his hands. [HH] He lifts the bottle out of the kraft paper, turns it once to look at it, never looks at the lens. He does not speak.
```

**P5 — Cargando la pipeta**
```
Nanobanana Pro: ugc, iPhone shot. macro llenando el cuadro. dedos de un hombre de 60 años apretando la goma del gotero Mentra con la pipeta adentro del frasco abierto, luz lateral de día. no text. no ui. no blur.
Veo 3.1: Slow push-in on the fingers. [HH] The fingers squeeze the rubber bulb, lift the dropper out and the pipette comes up filled with pink liquid, no drops falling.
```

**P6 — Guardándolo en la cartera**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. manos de una mujer de 52 años argentina guardando un frasco de gotero Mentra cerrado en la cartera abierta sobre la mesa de entrada, luz de día pareja. no text. no ui. no blur.
Veo 3.1: Slow tilt down from the bag to the hands. [HH] She drops the bottle into the bag and zips it shut.
```

**P7 — Leyendo la etiqueta con anteojos**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. hombre de 62 años argentino con anteojos de lectura, living de día, sostiene un frasco de gotero Mentra cerrado cerca de la cara, leyéndolo, sin mirar a cámara. no text. no ui. no blur.
Veo 3.1: Slow push-in over his shoulder toward the bottle. [HH] He turns the bottle slowly to read the label, adjusts his glasses, never looks at the lens. He does not speak.
```

**P8 — Hija se lo entrega a la madre**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado de manos. una mano joven le entrega un frasco de gotero Mentra cerrado a la mano de una mujer mayor, mesa de cocina, luz pareja. sin caras en cuadro. no text. no ui. no blur.
Veo 3.1: Slow push-in on the two hands. [HH] The younger hand places the bottle in the older palm and the older fingers close around it.
```

**P9 — Lo saca del bolsillo antes del turno**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. hombre de 50 años argentino con campera de trabajo oscura sin inscripciones, en un vestuario, sacando un frasco de gotero Mentra cerrado del bolsillo, luz pareja. no text. no ui. no blur.
Veo 3.1: Slow push-in on the pocket. [HH] He pulls the bottle out of the jacket pocket and holds it a moment, never looks at the lens. He does not speak.
```

**P10 — Mirror selfie mostrándolo**
```
Nanobanana Pro: ugc, iPhone selfie shot. mujer de 55 años argentina, espejo del baño de día, con el celular en una mano y un frasco de gotero Mentra cerrado en la otra, mirando a cámara. no text. no ui. no blur.
Veo 3.1: Handheld mirror selfie, phone at arm's length, that's where the camera is, slight natural movement, small drift, no extreme shake, no stabilization. She raises the bottle next to her face and turns it toward the mirror, looking into the lens. She does not speak.
```

**P11 — Mirando cuánto queda, a contraluz**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. mano de una mujer de 58 años levanta un frasco de gotero Mentra cerrado contra la luz de la tarde, la silueta del nivel del líquido visible a contraluz, living. no text. no ui. no blur.
Veo 3.1: Slow tilt up with the hand. [HH] The hand lifts the bottle into the backlight and the liquid level shows as a dark line through the glass.
```

**P12 — Tapa, apoya y sigue con el desayuno**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. manos de una mujer de 55 años argentina enroscando la tapa de un frasco de gotero Mentra sobre la mesa del desayuno, una taza al lado, luz de mañana. no text. no ui. no blur.
Veo 3.1: Slow push-in on the hands. [HH] She screws the cap shut with one twist, sets the bottle down and reaches for the cup.
```

### 4.2 · RÉPLICA TALA — plano por plano

**T1 — Hook: caja + frasco en mano** *(plano cerrado, POV, living detrás)*
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. mano de hombre de 55 sosteniendo la caja de envío cerrada con un frasco de gotero Mentra cerrado apoyado encima, cerca de la cámara, living de día detrás. no text. no ui. no blur.
Veo 3.1: Slight push-in toward the bottle. Handheld phone in the other hand, that's where the camera is, slight natural movement, no extreme shake, no stabilization. The hand lifts the box and bottle a few centimeters toward the lens and holds.
```

**T2 — Frasco entre dos dedos, girando** *(plano cerrado, altura del pecho, cortina blanca)*
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. un frasco de gotero Mentra cerrado sostenido entre el índice y el pulgar de un hombre de 55, a la altura del pecho, cortina blanca detrás, luz pareja de día. no text. no ui. no blur.
Veo 3.1: Static framing on the bottle. Handheld phone in the other hand, that's where the camera is, slight natural movement, no extreme shake, no stabilization. The fingers rotate the bottle a quarter turn until the label faces the lens.
```

**T3 — Gota colgando de la pipeta** *(macro, ángulo a nivel)*
```
Nanobanana Pro: ugc, iPhone shot. macro llenando el cuadro, ángulo a nivel. la pipeta del gotero Mentra levantada sobre la boca del frasco abierto, una gota ROSA colgando de la punta, líquido ROSA en la pipeta, luz de día lateral. no text. no ui. no blur.
Veo 3.1: Slow push-in on the tip. [HH] The pink drop swells at the tip and falls back into the bottle.
```

**T4 — Materia prima: ginkgo** *(macro a nivel, apilado con gotas)*
```
Nanobanana Pro: ugc, iPhone shot. macro llenando el cuadro, ángulo a nivel. hojas de ginkgo biloba frescas apiladas, con gotas de agua, sobre madera clara, luz de día pareja. nadie en cuadro. no text. no ui. no blur.
Veo 3.1: Slow push-in on the leaves. [HH] A drop of water slides off the top leaf.
```

**T5 — Materia prima: melisa** *(cenital, mano abriendo la bolsa)*
```
Nanobanana Pro: ugc, iPhone shot. plano cenital cerrado. bolsa de papel abierta con hojas de melisa secas, mano de mujer de 55 abriéndola, sobre la mesa de la cocina, luz de día. no text. no ui. no blur.
Veo 3.1: Slow push-in from above. [HH] The hand pulls the bag open and a few dried leaves spill onto the table.
```

**T6 — Producto con los activos alrededor** *(plano producto a nivel de mesa, fondo oscuro)*
```
Nanobanana Pro: ugc, iPhone shot. plano producto a nivel de mesa. un frasco de gotero Mentra abierto, la pipeta apoyada al lado con líquido ROSA, hojas de ginkgo y melisa esparcidas alrededor, sobre piedra gris oscura, luz lateral suave. nadie en cuadro. no text. no ui. no blur.
Veo 3.1: Slow orbit around the bottle. [HH] The leaves stay still, the light slides across the glass.
```

**T7 — Manos de clienta destapando a cámara** *(plano cerrado frontal, living)*
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. manos de mujer de 55 con uñas prolijas destapando un frasco de gotero Mentra frente a la cámara, la pipeta a medio salir con líquido ROSA, living de día detrás. sin cara en cuadro. no text. no ui. no blur.
Veo 3.1: Static framing. [HH] She unscrews the cap, lifts the dropper to show the pink liquid, no drops, and lowers it back.
```

**T8 — Los «sin»: azúcar · gluten · cafeína · lactosa** *(plano cerrado, mesa de acero, mano con guante — B&N + prohibido en edición)*
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. mano con guante de nitrilo apoyando [un frasco de vidrio con terrones de azúcar / un bol de harina de trigo / un frasco con granos de café / una jarra de leche] sobre una mesa de acero, luz pareja de fábrica. no text. no ui. no blur.
Veo 3.1: Slow push-in. [HH] The gloved hand sets it down and slides it toward the lens.
```

**T9 — El villano: blísters de cápsulas** *(plano medio cerrado, manos con guantes)*
```
Nanobanana Pro: ugc, iPhone shot. plano medio cerrado. manos con guantes de nitrilo acomodando blísters de cápsulas sobre una mesa de acero, luz pareja de fábrica. no text. no ui. no blur.
Veo 3.1: Slow travelling along the table. [HH] The gloved hands stack the blisters one on another.
```

**T10 — Estante de farmacia** *(plano cerrado frontal)*
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado frontal. estante de farmacia lleno de frascos de suplementos en cápsulas, etiquetas desenfocadas, luz pareja de local. nadie en cuadro. no text. no ui. no blur.
Veo 3.1: Slow pan left to right along the shelf, shallow focus. [HH]
```

**T11 — Góndola de vitaminas** *(plano medio, pan)*
```
Nanobanana Pro: ugc, iPhone shot. plano medio. góndola de farmacia con cajas y frascos de vitaminas en varios estantes, etiquetas desenfocadas, luz pareja de local. nadie en cuadro. no text. no ui. no blur.
Veo 3.1: Slow pan across the aisle. [HH]
```

**T12 — Unboxing de cápsulas genéricas** *(plano cerrado picado)*
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado picado. manos de mujer de 55 abriendo una caja de cartón blanca de cápsulas genéricas sobre la mesa, sacando un blíster, luz de día. no text. no ui. no blur.
Veo 3.1: Slow tilt down onto the box. [HH] She lifts the blister out and turns it over.
```

**T13 — «Diluidos al mínimo»** *(cenital cerrado, fondo azul, mano con guante)*
```
Nanobanana Pro: ugc, iPhone shot. plano cenital cerrado. mano con guante de nitrilo volcando polvo blanco con una cucharita en cápsulas vacías sobre una bandeja azul, luz pareja de fábrica. no text. no ui. no blur.
Veo 3.1: Slow push-in from above. [HH] The powder fills half the capsule and the hand moves to the next.
```

**T14 — Línea industrial ajena** *(plano medio, operarios con guantes azules)*
```
Nanobanana Pro: ugc, iPhone shot. plano medio. línea industrial de frascos plásticos blancos de cápsulas, dos operarios con guantes azules de espaldas, luz pareja de fábrica. no text. no ui. no blur.
Veo 3.1: Slow travelling along the line. [HH] The bottles advance and the gloved hands cap them one by one.
```

**T15 — Clienta sosteniendo el frasco a cámara** *(plano cerrado, dos manos)*
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. mujer de 55 años sosteniendo un frasco de gotero Mentra cerrado frente a la cámara con las dos manos, a la altura del pecho, living de día. no text. no ui. no blur.
Veo 3.1: Static framing. [HH] She tilts the bottle toward the lens and taps the cap once with a finger. She does not speak.
```

**T16 — Fábrica propia: las filas** *(cenital ligero, a color y cálido)*
```
Nanobanana Pro: ugc, iPhone shot. plano cenital ligero. filas de frascos de gotero recién llenados, todavía sin etiqueta y sin tapa, sobre una bandeja de acero, luz cálida pareja de fábrica. nadie en cuadro. no text. no ui. no blur.
Veo 3.1: Slow travelling over the rows. [HH]
```

**T17 — La toma frente al espejo del baño** *(plano medio a través del espejo)*
```
Nanobanana Pro: ugc, iPhone shot. plano medio a través del espejo del baño. mujer de 55 años argentina, cabeza derecha, boca apenas entreabierta, el gotero Mentra debajo de la lengua, líquido ROSA en la pipeta, sin gotas, el frasco sobre la mesada, luz de baño pareja. no text. no ui. no blur.
Veo 3.1: Static framing through the mirror. [HH] Head straight, mouth barely open, the dropper goes under her tongue in one quick motion, no drops, she caps the bottle and sets it on the counter. She does not speak.
```

**T18 — Línea de tiempo selfie: semana 1 · 4 · 6** *(selfie, plano cerrado de la cara, mano en la oreja; otra ropa y otro lugar cada una; el rótulo va en edición; misma imagen madre)*
```
SEMANA 1
Nanobanana Pro: ugc, iPhone selfie shot. plano cerrado de la cara. mujer de 55 años argentina, remera gris, living de día, la mano apretando la oreja, ceño fruncido, mirando a cámara. no text. no ui. no blur.
Veo 3.1: Handheld selfie, phone at arm's length, that's where the camera is, slight natural movement, no extreme shake. She presses her ear and winces slightly, looking into the lens. She does not speak.

SEMANA 4
Nanobanana Pro: ugc, iPhone selfie shot. plano cerrado de la cara. la misma mujer de 55, sweater bordó, cocina de día, la mano apoyada suave sobre la oreja, gesto neutro, mirando a cámara. no text. no ui. no blur.
Veo 3.1: Handheld selfie, phone at arm's length, that's where the camera is, slight natural movement, no extreme shake. She rests her hand on her ear, then lowers it halfway and pauses. She does not speak.

SEMANA 6
Nanobanana Pro: ugc, iPhone selfie shot. plano cerrado de la cara. la misma mujer de 55, camisa blanca, dormitorio de día, la mano bajando de la oreja, sonrisa leve, mirando a cámara. no text. no ui. no blur.
Veo 3.1: Handheld selfie, phone at arm's length, that's where the camera is, slight natural movement, no extreme shake. She takes her hand off her ear, lets it drop out of frame and smiles slightly. She does not speak.
```

**T19 — CTA: frasco abierto en mano** *(plano cerrado, pipeta a la vista)*
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. manos de hombre de 55 sosteniendo un frasco de gotero Mentra abierto frente a la cámara, la pipeta levantada con líquido ROSA, living de día. sin cara en cuadro. no text. no ui. no blur.
Veo 3.1: Slight push-in. [HH] He lifts the dropper out to show the pink liquid and holds it beside the bottle.
```

### 4.3 · FÁBRICA PROPIA (industria argentina, filmada con el celular)

**F1 — La fila de frascos vacíos**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. una fila de frascos de gotero vacíos, todavía sin etiqueta, avanzando sobre una cinta transportadora de acero, luz pareja de fábrica. nadie en cuadro. no text. no ui. no blur.
Veo 3.1: Slow travelling along the conveyor. [HH] The bottles advance one step and stop in rhythm.
```

**F2 — El llenado (el rosa entrando)**
```
Nanobanana Pro: ugc, iPhone shot. close-up llenando el cuadro. la boquilla de una llenadora, un chorro de líquido ROSA entrando por la boca de un frasco de gotero abierto, luz pareja de fábrica. nadie en cuadro. no text. no ui. no blur.
Veo 3.1: Slow push-in on the nozzle. [HH] The pink liquid pours in, stops, and the bottle moves on.
```

**F3 — Tapado a mano**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. manos con guantes de nitrilo enroscando la tapa gotero en un frasco lleno, sobre una mesa de acero, luz pareja de fábrica. no text. no ui. no blur.
Veo 3.1: Slow push-in on the hands. [HH] The gloved fingers screw the dropper cap on with two quick turns and set the bottle in the row with the others.
```

**F4 — La etiqueta Mentra envolviendo el frasco** *(alto riesgo de etiqueta: preferir de canto)*
```
Nanobanana Pro: ugc, iPhone shot. close-up llenando el cuadro. una etiquetadora envolviendo la etiqueta Mentra alrededor de un frasco de gotero que gira, la etiqueta a medio pegar, luz pareja de fábrica. nadie en cuadro. no text. no ui. no blur.
Veo 3.1: Slow push-in on the bottle. [HH] The bottle spins once and the label wraps around it and seals flat.
```

**F5 — Control a contraluz**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. una mano con guante de nitrilo levanta un frasco de gotero Mentra cerrado contra una luz blanca pareja, la silueta del nivel visible, sala de producción. no text. no ui. no blur.
Veo 3.1: Slow tilt up with the hand. [HH] The gloved hand lifts the bottle into the light, turns it once, and sets it in the approved row.
```

**F6 — Encajado**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado desde arriba. manos con guantes colocando frascos de gotero Mentra cerrados en una caja de cartón con divisiones, casi llena, luz pareja de fábrica. no text. no ui. no blur.
Veo 3.1: Slow push-in from above. [HH] The hands drop the last bottle into the empty slot and the box is full.
```

**F7 — Materia prima: el ginkgo en bandeja**
```
Nanobanana Pro: ugc, iPhone shot. close-up llenando el cuadro. hojas de ginkgo secas sobre una bandeja de acero, una mano con guante tomando un puñado, luz pareja de fábrica. no text. no ui. no blur.
Veo 3.1: Slow push-in on the tray. [HH] The gloved hand lifts a handful of dried ginkgo leaves and lets them fall back onto the tray.
```

**F8 — Las pipetas antes del armado**
```
Nanobanana Pro: ugc, iPhone shot. close-up llenando el cuadro. una bandeja de pipetas de vidrio con goma, ordenadas en fila antes del armado, sobre acero, luz pareja de fábrica. nadie en cuadro. no text. no ui. no blur.
Veo 3.1: Slow travelling along the tray. [HH] A gloved hand enters and picks one pipette from the row.
```

**F9 — Sellando la caja de envío**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. manos de una mujer de 50 años cerrando con cinta una caja de envío, un frasco de gotero Mentra adentro, mesa de despacho, luz pareja. sin etiqueta de envío. no text. no ui. no blur.
Veo 3.1: Slow push-in on the box. [HH] The hands fold the flaps over the bottle, run the tape across in one pass and press it down.
```

**F10 — Las cajas listas para salir**
```
Nanobanana Pro: ugc, iPhone shot. plano medio. cajas de envío cerradas apiladas en un depósito, listas para salir, una mano de hombre de 55 años apoyando la última arriba, luz pareja de día. no text. no ui. no blur.
Veo 3.1: Slow tilt up along the stack. [HH] The hand sets the last box on top and pats it once.
```

### 4.4 · AUTORIDAD / CONSULTORIO

Negativos fijos: `sin luz fría, sin carteles.` en imagen · `No cold clinical light, no hospital look.` en video. Si el clip entra en una pieza con avatar de autoridad, la médica es «la misma mujer de 50» de esa pieza.

**C1 — La médica le entrega el frasco**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. médica de 50 años con guardapolvo entregándole un frasco de gotero Mentra cerrado a un paciente de 60, escritorio de madera, consultorio, luz cálida pareja. sin luz fría, sin carteles. no text. no ui. no blur.
Veo 3.1: Slow push-in on the two hands. [HH] She hands him the bottle across the desk and he turns it once to look at it, neither looks at the lens, nobody speaks. No cold clinical light, no hospital look.
```

**C2 — Mostrando la pipeta (el rosa)**
```
Nanobanana Pro: ugc, iPhone shot. close-up llenando el cuadro. manos de médica de 50 sosteniendo la pipeta del gotero Mentra, líquido ROSA adentro, el frasco abierto sobre madera, luz cálida. sin luz fría, sin carteles. no text. no ui. no blur.
Veo 3.1: Slow push-in on the pipette. [HH] She lifts the dropper to show the pink liquid inside, no drops falling, then lowers it back into the bottle. No cold clinical light, no hospital look.
```

**C3 — La paciente escucha con el frasco entre las manos**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado de manos. mujer de 62 años sentada en el consultorio, con un frasco de gotero Mentra cerrado entre las manos, escuchando, luz cálida pareja. sin luz fría, sin carteles. no text. no ui. no blur.
Veo 3.1: Slow push-in on her hands. [HH] Her thumbs turn the bottle slowly while she listens, she nods once, never looks at the lens, does not speak. No cold clinical light, no hospital look.
```

**C4 — El frasco junto a la maqueta del oído**
```
Nanobanana Pro: ugc, iPhone shot. close-up llenando el cuadro. un frasco de gotero Mentra cerrado sobre escritorio de madera, consultorio, junto a una maqueta del oído, luz cálida. nadie en cuadro. sin luz fría, sin carteles. no text. no ui. no blur.
Veo 3.1: Slow travelling from the ear model to the bottle. [HH] Ends centered on the bottle. No cold clinical light, no hospital look.
```

**C5 — Señalando la maqueta, el frasco al lado**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. mano de médica de 50 con guardapolvo señalando una maqueta del oído, un frasco de gotero Mentra cerrado al lado, sobre madera, luz cálida. sin luz fría, sin carteles. no text. no ui. no blur.
Veo 3.1: Slow push-in on the ear model. [HH] Her finger traces the inner ear once and comes to rest beside the bottle. No cold clinical light, no hospital look.
```

**C6 — Cabina de audiometría**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. un frasco de gotero Mentra cerrado en una cabina de audiometría, junto a los auriculares, mano de fonoaudióloga de 48 apoyándolo, luz cálida. sin luz fría, sin carteles. no text. no ui. no blur.
Veo 3.1: Slow push-in on the bottle. [HH] The hand sets the bottle down next to the headphones and withdraws. No cold clinical light, no hospital look.
```

**C7 — El paciente se va con el frasco**
```
Nanobanana Pro: ugc, iPhone shot. plano medio de espaldas. hombre de 65 años en la sala de espera, con un frasco de gotero Mentra cerrado en la mano, luz cálida. sin luz fría, sin carteles. no text. no ui. no blur.
Veo 3.1: Slow tracking behind him. [HH] He walks toward the door with the bottle in his hand, slips it into his jacket pocket on the way, never turns to the lens. No cold clinical light, no hospital look.
```

**C8 — Apretón de manos, el frasco entre los dos**
```
Nanobanana Pro: ugc, iPhone shot. plano cerrado. apretón de manos entre médica de 50 con guardapolvo y paciente mayor, escritorio, un frasco de gotero Mentra cerrado al lado, luz cálida. sin luz fría, sin carteles. no text. no ui. no blur.
Veo 3.1: Slow push-in on the handshake. [HH] The hands shake once and let go, the bottle stays in frame between them. No cold clinical light, no hospital look.
```

---

## 5 · Lo que falta generar para montar un cuerpo completo

- **Segundo ángulo de ginkgo y de melisa** (la ráfaga de activos necesita dos por sustantivo): T4 + F7 cubren ginkgo; a melisa le falta un macro de hojas.
- **Los cuatro ángulos del CTA como clips separados**: cerrado en mano → gira → destapa → pipeta rosa (T2, T7, T19 + uno de «gira»).
- **Capturas de comentarios reales** para el layout E (no se prompean: captura de referencia + el prompt de formato del `qa-comentario`).
- **El avatar recortado sin fondo** para el layout A: se resuelve en edición sobre el a-roll, no es b-roll.

---

## 6 · Checklist antes de generar

- [ ] Cada clip abre con `ugc, iPhone shot.` (o `ugc, iPhone selfie shot.`) y el encuadre va segundo
- [ ] Frasco nombrado, no descrito; estado declarado
- [ ] Pipeta afuera → ROSA en imagen y en video
- [ ] Manos y personas con edad +45 declarada (salvo la mano joven de P8, a propósito)
- [ ] De día y puertas adentro; consultorio con `sin luz fría, sin carteles.`
- [ ] Nanobanana ≤ 40 palabras · cierra en `no text. no ui. no blur.`
- [ ] Veo: movimiento primero · línea handheld con tope · acción en el medio del clip · `does not speak` si hay cara · cierra en `Silent b-roll, no dialogue. no text. no ui.`
- [ ] Toma sublingual con el molde completo
- [ ] B&N y prohibido reservados para edición; prompts a color
- [ ] Tres selfies de la misma mujer desde la misma imagen madre
- [ ] Etiqueta revisada con zoom en cada clip generado
