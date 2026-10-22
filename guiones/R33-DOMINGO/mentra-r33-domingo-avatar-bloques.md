# MENTRA — R33 DOMINGO · BLOQUES DE PROMPTEO

> Compañero de `guiones/R33-DOMINGO/mentra-r33-domingo-10.md`. Todo listo para pegar en el motor.
> **Idioma del motor: Español (Argentina)** — nunca "Español" a secas. La línea `ACCENT` va en
> **todos** los bloques, incluida la voz en off. **QA obligatorio: escuchar cada clip y descartar el
> que salga neutro antes de editar.**
> Los prompts de imagen **no llevan el gotero** (Leandro lo agrega después) y cierran en `no ui.`

---

## ⚠️ EL ENCUADRE DE ESTA TANDA — leer antes de generar

Medido con `shot_analysis.py` sobre los once anuncios del corpus y sobre nuestro R32-c1:

| | primer plano extremo | primer plano | altura |
|---|---|---|---|
| A01 · A03 · A07 (los talking-head del corpus) | **80-100 %** | 0-20 % | ojos, centrado |
| **nuestro R32-c1** | 30 % | 70 % | ojos, centrado |

**Ellos filman al doble de cerca.** Nuestro `medium shot at eye level` por default deja a la avatar
lejos, y en el feed una cara chica se lee como anuncio. **En esta tanda los talking-head van en
primer plano:** cabeza y hombros llenan el cuadro.

**La línea de encuadre, textual, para los talking-head (1, 5, 6, 10):**
```
close-up framing, head and shoulders fill the frame, camera at eye level, subject centred,
handheld with almost no drift, no push-in
```
**El movimiento no está en la cara: está en el b-roll.** El detector no midió desplazamiento en
ninguno de los talking-head del corpus — son cámara en mano casi quieta. Nada de push-in ni paneo
sobre el avatar.

---

## 1 · Mujer 48 — el cuestionario de cuatro preguntas

### Imagen de A-ROLL — **Mujer principal**

`ugc, iphone selfie shot. Mujer argentina de 48 años, pelo castaño a los hombros con algunas canas, remera lisa gris, de pie en la cocina de su casa apoyada en la mesada, alacenas claras y una ventana desenfocada detrás, close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, natural light. no text. no ui.`

> **Una sola imagen para todos los bloques:** mismo sujeto, mismo lugar y misma acción de
> hablar a cámara. Todo lo demás que se ve es b-roll.

▸ **a-roll: Mujer principal**
**[HOOK]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "¿Es normal que aparezca el zumbido después de los cincuenta? Te hago cuatro preguntas rápidas. Si decís que sí a una sola, no es la edad: es el riego. Corte." Expresiones: Directa y práctica, como quien va a hacer un test rápido; sube la energía en cada pregunta. handheld with almost no drift, no push-in. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[UNA]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Primera. ¿El pitido apareció en la misma época que los calores? Si es así no es casualidad: los dos aparecen cuando la circulación más fina se vuelve irregular. Corte." Expresiones: Directa y práctica, como quien va a hacer un test rápido; sube la energía en cada pregunta. handheld with almost no drift, no push-in. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[DOS]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Segunda. ¿Te despertás de madrugada y ya está sonando antes de abrir los ojos? Eso es riego: de noche el cuerpo baja el caudal y el oído lo siente primero. Corte." Expresiones: Directa y práctica, como quien va a hacer un test rápido; sube la energía en cada pregunta. handheld with almost no drift, no push-in. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[TRES]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Tercera. ¿En una casa en silencio lo escuchás más fuerte? Si es así, el ruido no entra de afuera. Está saliendo de adentro y ningún volumen lo tapa. Corte." Expresiones: Directa y práctica, como quien va a hacer un test rápido; sube la energía en cada pregunta. handheld with almost no drift, no push-in. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[CUATRO]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Cuarta. ¿Te dijeron que era normal a tu edad? Si es así te pasó lo mismo que a la mayoría: te describieron el momento, no te explicaron la causa. Corte." Expresiones: Directa y práctica, como quien va a hacer un test rápido; sube la energía en cada pregunta. handheld with almost no drift, no push-in. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[EL RECUENTO]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Ahora contá cuántas veces dijiste que sí. Si fue una sola, ya hay algo del riego que se puede trabajar. Si dijiste que sí a las cuatro, es el cuadro completo. Corte." Expresiones: Directa y práctica, como quien va a hacer un test rápido; sube la energía en cada pregunta. handheld with almost no drift, no push-in. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[PRODUCTO]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "El Ginkgo va justo a ese riego del oído interno y a las tres semanas el pitido baja. Son treinta gotas por día, quince a la mañana y quince a la noche. Corte." Expresiones: Directa y práctica, como quien va a hacer un test rápido; sube la energía en cada pregunta. handheld with almost no drift, no push-in. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[OFERTA]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: Volvé a las cuatro preguntas. Y apurate, que cuando yo lo pedí quedaban pocas unidades. Corte." Expresiones: Directa y práctica, como quien va a hacer un test rápido; sube la energía en cada pregunta. handheld with almost no drift, no push-in. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

---

## 2 · Mujer 50 — la cronología de sesenta días
> **FACELESS: no hay avatar.** VO femenina de 50 sobre b-roll mudo. **Un plano por frase** —
> target 27+ cortes/min. Subs en cartel blanco redondeado con texto negro.

## VO COMPLETO — para ElevenLabs

> La pieza entera es voz en off: **se graba de una sola lectura** y el b-roll se monta
> encima. Los bloques de más abajo son los tramos de ESA lectura, para saber dónde corta
> cada plano — no se graban por separado.
> También suelto en `guiones/R33-DOMINGO/mentra-r33-domingo-VO-elevenlabs/c2.txt`.

Acá me preguntan en cuánto tiempo se nota esto. Te muestro qué pasa en sesenta días, semana por semana. Semana uno. El ruido no cambia todavía. Lo que cambia es que te dormís antes, porque dejás de pelearte con la almohada. Semana dos. Te seguís despertando, pero te volvés a dormir en minutos. Antes esa hora eran dos horas de techo. Semana cuatro. Una mañana te das cuenta de que no prendiste la radio al levantarte, y de que tampoco la extrañaste. Semana seis. Tu marido te pregunta desde cuándo dormís de corrido, y ahí te das cuenta vos también. Día sesenta. En la mesa del domingo te sentás en el medio, seguís la charla entera y no te inclinás una sola vez. Sesenta días. Treinta gotas por día, quince a la mañana y quince a la noche. Eso es todo lo que hay que hacer. Sesenta días y el pitido en segundo plano. La cuenta completa está en el link.

### ▸ [HOOK] — b-roll **la caja**

`ugc, iphone shot. Caja de cartón kraft cerrada, APOYADA sobre la mesa del comedor, con las manos de una mujer apoyadas al costado, luz de mañana. Plano cerrado cenital sobre la caja, sin cara en cuadro. Slow push-in. Silent b-roll, no dialogue. no text. no ui.`

**[HOOK]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Acá me preguntan en cuánto tiempo se nota esto. Te muestro qué pasa en sesenta días, semana por semana. Corte." Voz en off femenina, de reporte tranquilo, como quien lleva la cuenta. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [SEMANA UNO] — b-roll **la almohada**

`ugc, iphone shot. Almohada hundida y sábanas revueltas en un dormitorio con la persiana entrecerrada, nadie en cuadro. Slow drift to the right. Silent b-roll, no dialogue. no text. no ui.`

**[SEMANA UNO]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Semana uno. El ruido no cambia todavía. Lo que cambia es que te dormís antes, porque dejás de pelearte con la almohada. Corte." Voz en off femenina, de reporte tranquilo, como quien lleva la cuenta. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [SEMANA DOS] — b-roll **el techo**

`ugc, iphone shot. Techo de un dormitorio a oscuras con la sombra de la ventana proyectada, visto desde la cama. Plano general contrapicado, cámara quieta, nadie en cuadro. Very slow push-in. Silent b-roll, no dialogue. no text. no ui.`

**[SEMANA DOS]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Semana dos. Te seguís despertando, pero te volvés a dormir en minutos. Antes esa hora eran dos horas de techo. Corte." Voz en off femenina, de reporte tranquilo, como quien lleva la cuenta. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [SEMANA CUATRO] — b-roll **la radio apagada**

*(en banco: `Woman_turns_radio_knob_202608020605.mp4`)*

**[SEMANA CUATRO]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Semana cuatro. Una mañana te das cuenta de que no prendiste la radio al levantarte, y de que tampoco la extrañaste. Corte." Voz en off femenina, de reporte tranquilo, como quien lleva la cuenta. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [SEMANA SEIS] — b-roll **el despertador**

*(en banco: `Clock_flips_from_3_10_to_202608020527.mp4`)*

**[SEMANA SEIS]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Semana seis. Tu marido te pregunta desde cuándo dormís de corrido, y ahí te das cuenta vos también. Corte." Voz en off femenina, de reporte tranquilo, como quien lleva la cuenta. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [DÍA SESENTA] — b-roll **la mesa del domingo**

*(en banco: `Woman_leans_forward_smiles_202608020549.mp4`)*

**[DÍA SESENTA]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Día sesenta. En la mesa del domingo te sentás en el medio, seguís la charla entera y no te inclinás una sola vez. Corte." Voz en off femenina, de reporte tranquilo, como quien lleva la cuenta. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [PRODUCTO y OFERTA] — b-roll **el gotero**

*(pendiente: la toma correcta sigue sin generarse)*

**[PRODUCTO]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Sesenta días. Treinta gotas por día, quince a la mañana y quince a la noche. Eso es todo lo que hay que hacer. Corte." Voz en off femenina, de reporte tranquilo, como quien lleva la cuenta. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

**[OFERTA]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Sesenta días y el pitido en segundo plano. La cuenta completa está en el link. Corte." Voz en off femenina, de reporte tranquilo, como quien lleva la cuenta. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

---

## 3 · Doctora clínica 48 — los efectos secundarios

### Imagen de A-ROLL — **Doctora principal**

`ugc, iphone tripod shot. Doctora clínica argentina de 48 años, guardapolvo blanco sobre camisa celeste, pelo recogido, sentada al escritorio de su consultorio con una lámina anatómica del oído en la pared detrás, close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, natural light. no text. no ui.`

> **Una sola imagen para los ocho bloques.** La doctora modula en todos; la voz en off de dos de
> ellos **no aparece en cuadro**, así que no suma imagen. Todo lo demás que se ve es b-roll.

▸ **a-roll: Doctora principal**
**[HOOK]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: Voz en off hombre argentino(no-lipsync): "Me preguntan, ¿el gotero da sueño o el cuerpo se acostumbra?" Mujer(perfect lipsync): "Te cuento los efectos secundarios que tuvieron mis pacientes. Son cuatro. Corte." Expresiones: Clínica y cercana, cuenta casos ajenos sin dramatizar; se afloja en el bloque cuatro. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Doctora principal**
**[EFECTO UNO]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: Mujer(perfect lipsync): "Efecto secundario número uno. Se duermen en la mitad de tiempo. No porque el gotero dé sueño, sino porque dejan de pelear con un ruido a la madrugada. Corte." Expresiones: Clínica y cercana, cuenta casos ajenos sin dramatizar; se afloja en el bloque cuatro. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Doctora principal**
**[EFECTO DOS]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: Mujer(perfect lipsync): "Efecto secundario número dos. A las cuatro semanas apagan el ventilador que tenían todo el año. Varias me lo contaron sin que yo preguntara. Corte." Expresiones: Clínica y cercana, cuenta casos ajenos sin dramatizar; se afloja en el bloque cuatro. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Doctora principal**
**[EFECTO TRES]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: Mujer(perfect lipsync): "Efecto secundario número tres. Se enteran de que no era la edad. Y eso les cambia la cara más que cualquier otra cosa que yo les diga. Corte." Expresiones: Clínica y cercana, cuenta casos ajenos sin dramatizar; se afloja en el bloque cuatro. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Doctora principal**
**[EFECTO CUATRO]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: Mujer(perfect lipsync): "Efecto secundario número cuatro. Vuelven a las mesas largas. Dejan de sentarse en la punta para escuchar y se sientan donde quieren. Corte." Expresiones: Clínica y cercana, cuenta casos ajenos sin dramatizar; se afloja en el bloque cuatro. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Doctora principal**
**[LOS NEGATIVOS]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: Voz en off hombre argentino(no-lipsync): "¿Y efectos negativos?" Mujer(perfect lipsync): "Ninguno de los que me preguntan. No da sueño, no acostumbra y no hay que subir la dosis con el tiempo. Es una planta, no un sedante. Corte." Expresiones: Clínica y cercana, cuenta casos ajenos sin dramatizar; se afloja en el bloque cuatro. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Doctora principal**
**[PRODUCTO]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: Mujer(perfect lipsync): "El Ginkgo trabaja sobre la circulación del oído interno, que es donde nace el ruido. Treinta gotas por día, quince y quince, abajo de la lengua. Corte." Expresiones: Clínica y cercana, cuenta casos ajenos sin dramatizar; se afloja en el bloque cuatro. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Doctora principal**
**[OFERTA]** `[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: Mujer(perfect lipsync): "Está en el link. Ojo que la última tanda se agotó y muchas quedaron esperando. Corte." Expresiones: Clínica y cercana, cuenta casos ajenos sin dramatizar; se afloja en el bloque cuatro. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

---

## 4 · Sin avatar — la advertencia
> **FACELESS, 7 bloques, la pieza más corta de la tanda (≈25 s).** VO femenina sobre b-roll
> lifestyle. **30 cortes/min.** Réplica de A06 con el hook exacto: negativa + «a menos que» +
> dos síntomas, tres promesas encadenadas cada vez más cortas, y el ESPEJO al final.
> Los bloques son cortos a propósito — es una sola lectura de VO, el corte lo da el b-roll.
> **NO HAY A-ROLL: nadie habla en cámara.** Es una voz en off sobre b-roll mudo, así que
> todas las imágenes de abajo son **b-roll**.

## VO COMPLETO — para ElevenLabs

> La pieza entera es voz en off: **se graba de una sola lectura** y el b-roll se monta
> encima. Los bloques de más abajo son los tramos de ESA lectura, para saber dónde corta
> cada plano — no se graban por separado.
> También suelto en `guiones/R33-DOMINGO/mentra-r33-domingo-VO-elevenlabs/c4.txt`.

No uses Mentra Labs, a menos que tengas un pitido en el oído y estés durmiendo con la tele prendida para taparlo. Si lo usás, el pitido va a empezar a aflojar más rápido de lo que te dijeron que era posible. Vas a volver a escuchar el silencio de tu casa. Vas a apagar la tele y te vas a dormir enseguida. Y te avisamos que, una vez que arranques con las treinta gotas por día, quince a la mañana y quince a la noche, no vas a querer dejarlas. A menos que prefieras seguir subiéndole el volumen a todo. Acá abajo está el enlace. No queda mucho stock, así que apurate.

> **Opening frames — Veo 3.1 arranca cada clip desde una imagen.** Cada bloque declara la suya.
> **`Ix`** es una imagen **madre** (prompt completo, se genera de cero). **`Ix.n ← Ix`** es una
> **derivada**: se genera **desde la madre**, con la orden de qué cambiar y la instrucción de no
> tocar nada más. Nunca dos encuadres distintos con el mismo ID, y nunca una variante escrita como
> prompt nuevo: así el personaje, el fondo y la luz siguen siendo los mismos toda la pieza.

| Bloque | Clips | Imagen(es) |
|---|---|---|
| **[HOOK]** | 1 | **Mujer de espaldas con la tele** (madre) |
| **[SI LO USÁS]** | 1 | **banco** (del banco) |
| **[EL SILENCIO]** | 1 | **banco** (del banco) |
| **[LA NOCHE]** | 1 | **Mano apagando la tele** (derivada ← Mujer de espaldas con la tele) |
| **[LA ADVERTENCIA]** | 1 | **Toma del gotero** (madre) |
| **[EL ESPEJO]** | 1 | **Mujer de espaldas con la tele** (repetida) |
| **[OFERTA]** | 1 | **Caja con los frascos** (madre) |

### ▸ [HOOK] — imagen **Mujer de espaldas con la tele** (madre): la mujer de espaldas con la tele prendida

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina de 50 años SENTADA en el borde de la cama y DE ESPALDAS a cámara (no se le ve la cara), en un dormitorio a oscuras, la luz azulada de un televisor encendido iluminándole la espalda. Plano cerrado, de la cintura para arriba. no text. no ui.`
`Veo 3.1:` `She lowers her head slightly and rubs the back of her neck once. Handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

**[HOOK]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "No uses Mentra Labs, a menos que tengas un pitido en el oído y estés durmiendo con la tele prendida para taparlo. Corte." Voz en off femenina, tono de advertencia con media sonrisa, como quien está haciendo el chiste al revés; las tres promesas del medio se dicen cada vez más rápido y más corto. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [SI LO USÁS] — **del banco**: capilar del oído — el plano fijo, como el «antes/después» de A06 · `2_MECANISMO/OIDO_MICROCIRCULACION/Capillary_cross-section_red_bloo…_202608020520.mp4`

**[SI LO USÁS]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Si lo usás, el pitido va a empezar a aflojar más rápido de lo que te dijeron que era posible. Corte." Voz en off femenina, tono de advertencia con media sonrisa, como quien está haciendo el chiste al revés; las tres promesas del medio se dicen cada vez más rápido y más corto. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [EL SILENCIO] — **del banco**: el pasillo a oscuras · `1_PROBLEMA/INSOMNIO_NOCHE/CCTV-Z5_pasillo-a-las-tres.mp4`

**[EL SILENCIO]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Vas a volver a escuchar el silencio de tu casa. Corte." Voz en off femenina, tono de advertencia con media sonrisa, como quien está haciendo el chiste al revés; las tres promesas del medio se dicen cada vez más rápido y más corto. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [LA NOCHE] — imagen **Mano apagando la tele** (derivada ← Mujer de espaldas con la tele): la mano apagando la tele *(+ el ventilador del banco)*

`Nanobanana Pro:` `ugc, iphone shot. Mano de una mujer de 50 años sosteniendo un control remoto y apuntando a un televisor encendido, en un dormitorio a oscuras donde la luz azulada del televisor es la única fuente, la cama desarmada desenfocada al costado. Primer plano cerrado de la mano, sin cara en cuadro. no text. no ui.`
`Veo 3.1:` `The thumb presses the button and the television goes black; the room falls dark. Slow push-in. Silent b-roll, no dialogue. no text. no ui.`

**[LA NOCHE]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Vas a apagar la tele y te vas a dormir enseguida. Corte." Voz en off femenina, tono de advertencia con media sonrisa, como quien está haciendo el chiste al revés; las tres promesas del medio se dicen cada vez más rápido y más corto. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [LA ADVERTENCIA] — imagen **Toma del gotero** (madre): la toma del gotero · ⚠️ **BLOQUEANTE, tercer intento**

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina de 50 años DE PIE en la cocina de su casa, sosteniendo el Gotero MentraLabs(imagen de referencia) a la altura del pecho, cabeza derecha MIRANDO A CÁMARA, boca cerrada, gesto cotidiano y relajado, luz natural de ventana. Plano cercano: cabeza, hombros y la mano con el frasco entran en cuadro. no text. no ui.`
`Veo 3.1:` `head upright and still, the dropper tip is INSIDE the mouth with the lips almost closed around it, jaw barely opens, tongue never visible, no drops falling or spilling, quick everyday gesture of two seconds, then closes the mouth and lowers the hand. Slow push-in. Silent b-roll, no dialogue. no text. no ui.`

**[LA ADVERTENCIA]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Y te avisamos que, una vez que arranques con las treinta gotas por día, quince a la mañana y quince a la noche, no vas a querer dejarlas. Corte." Voz en off femenina, tono de advertencia con media sonrisa, como quien está haciendo el chiste al revés; las tres promesas del medio se dicen cada vez más rápido y más corto. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [EL ESPEJO] — imagen **Mujer de espaldas con la tele** (repetida): el mismo frame del HOOK — el espejo del guión también es visual

*(la imagen «Mujer de espaldas con la tele» ya está más arriba — se reusa el archivo, no se vuelve a generar)*

**[EL ESPEJO]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "A menos que prefieras seguir subiéndole el volumen a todo. Corte." Voz en off femenina, tono de advertencia con media sonrisa, como quien está haciendo el chiste al revés; las tres promesas del medio se dicen cada vez más rápido y más corto. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [OFERTA] — imagen **Caja con los frascos** (madre): la caja con los frascos, el último plano de A06

`Nanobanana Pro:` `ugc, iphone shot. Caja de cartón abierta sobre una mesa con varios Gotero MentraLabs(imagen de referencia) PARADOS adentro, luz de depósito. Plano cerrado cenital en diagonal, nadie en cuadro. no text. no ui.`
`Veo 3.1:` `A hand enters and lifts one bottle out of the box. Slow tilt down over the remaining bottles. Silent b-roll, no dialogue. no text. no ui.`

**[OFERTA]** `Audioline: Voz en off mujer argentina de 50 años(no-lipsync): "Acá abajo está el enlace. No queda mucho stock, así que apurate. Corte." Voz en off femenina, tono de advertencia con media sonrisa, como quien está haciendo el chiste al revés; las tres promesas del medio se dicen cada vez más rápido y más corto. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

---
## 5 · Mujer 49 — el unboxing de las almohadas

### Imagen de A-ROLL — **Mujer principal**

`ugc, iphone tripod shot. Mujer argentina de 49 años, pelo lacio castaño hasta los hombros, buzo liso color crudo, sentada en el sillón del living, mirando a cámara, sosteniendo con las dos manos una caja de cartón kraft sin abrir sobre las piernas, biblioteca desenfocada detrás, close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, natural light. no text. no ui.`

> **Una sola imagen para todos los bloques:** mismo sujeto, mismo lugar y misma acción de
> hablar a cámara. Todo lo demás que se ve es b-roll.

▸ **a-roll: Mujer principal**
**[HOOK]** `[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "Acá me preguntan si todavía queda stock. Yo llegué a comprarlo la semana pasada de pedo, mirá lo que me llegó hoy. Corte." Expresiones: De clienta que muestra lo suyo, no de vendedora; entusiasmo contenido. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[LAS ALMOHADAS]** `[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "Antes compré cuatro almohadas: cervical, viscoelástica, de plumas. Ninguna hizo nada, el ruido no estaba en el cuello. Corte." Expresiones: De clienta que muestra lo suyo, no de vendedora; entusiasmo contenido. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[EL UNBOXING]** `[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "Te lo muestro para que veas exactamente lo que llega a tu casa. El frasco sellado, el gotero adentro y nada más. Corte." Expresiones: De clienta que muestra lo suyo, no de vendedora; entusiasmo contenido. Abre la caja y saca el frasco mientras habla. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[LA TOMA]** `[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "Son treinta gotas por día, quince a la mañana y quince a la noche. Se hace en diez segundos, abajo de la lengua, y seguís. Corte." Expresiones: De clienta que muestra lo suyo, no de vendedora; entusiasmo contenido. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[EL MECANISMO]** `[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "Y trabaja donde ninguna almohada iba a llegar nunca: adentro, en la sangre que le tiene que llegar a esos vasitos. Corte." Expresiones: De clienta que muestra lo suyo, no de vendedora; entusiasmo contenido. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[PRUEBA]** `[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "Tardé dos años en entender que compraba cosas para el cuello. A las tres semanas de esto el pitido ya estaba más bajo. Corte." Expresiones: De clienta que muestra lo suyo, no de vendedora; entusiasmo contenido. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[OFERTA]** `[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "Si estás en la misma, corré: la vez pasada se agotó y un montón quedaron afuera. Corte." Expresiones: De clienta que muestra lo suyo, no de vendedora; entusiasmo contenido. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

---

## 6 · Mujer 51 docente — las veinticuatro horas

### Imagen de A-ROLL — **Mujer principal**

`ugc, iphone selfie shot. Mujer argentina de 51 años, pelo corto oscuro, camisa lisa azul, sentada a la mesa del comedor de su casa con una carpeta cerrada y una taza al lado, aparador de madera detrás, close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, natural light. no text. no ui.`

> **Una sola imagen para todos los bloques:** mismo sujeto, mismo lugar y misma acción de
> hablar a cámara. Todo lo demás que se ve es b-roll.

▸ **a-roll: Mujer principal**
**[HOOK]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Quedan veinticuatro horas y este gotero vuelve a su precio normal. Después ya no está ni el envío sin cargo. Corte." Expresiones: Apurada pero cálida, como quien avisa algo a una amiga antes de que se le pase. handheld with almost no drift. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[LA SEÑAL]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Si venís viendo este video hace días y no te decidiste, esta es la señal. No va a haber otra más clara. Corte." Expresiones: Apurada pero cálida, como quien avisa algo a una amiga antes de que se le pase. handheld with almost no drift. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[POR QUÉ AHORA]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Yo doy clases después de noches de tres horas. Lo postergué todo un verano y conseguí un verano más así. Corte." Expresiones: Apurada pero cálida, como quien avisa algo a una amiga antes de que se le pase. handheld with almost no drift. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[QUÉ ES]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Son gotas con Ginkgo abajo de la lengua. Van a los vasos finos del oído, que es lo que suena cuando les falta sangre. Corte." Expresiones: Apurada pero cálida, como quien avisa algo a una amiga antes de que se le pase. handheld with almost no drift. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[LA DOSIS]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Treinta gotas por día: quince a la mañana y quince a la noche, abajo de la lengua. No hay que hacer nada más. Corte." Expresiones: Apurada pero cálida, como quien avisa algo a una amiga antes de que se le pase. handheld with almost no drift. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[OFERTA]** `[UGC, FEMALE, 51, ARGENTINIAN.] Audioline: "Mañana a esta hora ya vuelve el precio de siempre, así que fijate hoy mismo. Tenés el link acá abajo. Corte." Expresiones: Apurada pero cálida, como quien avisa algo a una amiga antes de que se le pase. handheld with almost no drift. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

---

## 7 · Mujer de guardias nocturnas — la simulación
> **FACELESS: no hay avatar y el personaje NUNCA habla.** VO femenina sobre b-roll de su vida
> + anatomía 3D + los activos como comida. **39 cortes/min**, la más cortada y la más larga
> (≈70 s). Réplica de A09 con el hook exacto en condicional y el eco en presente.
> **NO HAY A-ROLL: el personaje nunca habla en cámara.** Es una voz en off sobre b-roll
> mudo de su vida, así que todas las imágenes de abajo son **b-roll**.

## VO COMPLETO — para ElevenLabs

> La pieza entera es voz en off: **se graba de una sola lectura** y el b-roll se monta
> encima. Los bloques de más abajo son los tramos de ESA lectura, para saber dónde corta
> cada plano — no se graban por separado.
> También suelto en `guiones/R33-DOMINGO/mentra-r33-domingo-VO-elevenlabs/c7.txt`.

Esto es lo que le pasaría al oído de una mujer que hace guardias de noche si empezara a tomar Mentra Labs todos los días durante tres semanas. Esto le pasa al oído de una mujer que duerme de día cuando arranca con Mentra Labs. Después de las primeras quince gotas no siente nada distinto, y está bien. Lo que empieza es que el riego del oído recibe algo que le venía faltando. El Ginkgo y la Hesperidina empiezan a abrir el riego de esos vasitos finos del oído. Puede que note la cabeza más liviana desde el primer día. Después de una semana nota que el pitido está, pero más lejos, y que ya no lo escucha apenas apoya la cabeza en la almohada. Eso es porque a esos vasitos les está llegando más sangre y la señal que sube al cerebro deja de llegar tan cruda. A las dos semanas se duerme más rápido cuando vuelve de la guardia, y se despierta menos veces antes de que sea de día. La Vitamina B12 está sosteniendo el nervio auditivo y la L-Teanina le baja el nivel de alerta, sin dejarla dormida al otro día. Para la tercera semana el pitido pasó a segundo plano y el silencio de la casa dejó de molestarle. Nota que se queda en una mesa larga sin perderse la mitad de lo que dicen, y que a la noche se acuesta sin buscar un ruido de fondo. Incluso puede notar que descansa mejor, que se levanta con menos ruido en la cabeza y con más ganas de todo. Probalo sin riesgo. Si no te funciona te devuelven la plata, y el link está acá abajo.

> **Opening frames — Veo 3.1 arranca cada clip desde una imagen.** Cada bloque declara la suya.
> **`Ix`** es una imagen **madre** (prompt completo, se genera de cero). **`Ix.n ← Ix`** es una
> **derivada**: se genera **desde la madre**, con la orden de qué cambiar y la instrucción de no
> tocar nada más. Nunca dos encuadres distintos con el mismo ID, y nunca una variante escrita como
> prompt nuevo: así el personaje, el fondo y la luz siguen siendo los mismos toda la pieza.

| Bloque | Clips | Imagen(es) |
|---|---|---|
| **[HOOK]** | 1 | **Enfermera con el mate** (madre) |
| **[EL ECO]** | 1 | **Pasillo de hospital** (madre) |
| **[LA PRIMERA]** | 1 | **banco** (del banco) |
| **[LOS ACTIVOS UNO]** | 1 | **Naranja cortada** (madre) |
| **[SEMANA UNO]** | 1 | **Cartel de la semana uno** (madre) |
| **[POR QUÉ]** | 1 | **banco** (del banco) |
| **[SEMANA DOS]** | 1 | **Cartel de la semana dos** (derivada ← Cartel de la semana uno) |
| **[LOS ACTIVOS DOS]** | 1 | **banco** (del banco) |
| **[SEMANA TRES]** | 1 | **Cartel de la semana tres** (derivada ← Cartel de la semana uno) |
| **[EL DETALLE]** | 1 | **banco** (del banco) |
| **[EL REMATE]** | 1 | **Enfermera durmiendo de día** (derivada ← Enfermera con el mate) |
| **[OFERTA]** | 1 | **banco** (del banco) |

### ▸ [HOOK] — imagen **Enfermera con el mate** (madre): el mate antes de salir — **define la cara de la enfermera**

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina de 48 años con ambo de enfermera SENTADA en la mesa de su cocina de noche, cebándose un mate y MIRANDO EL MATE (no a cámara), bolso apoyado en la silla de al lado, luz cálida de la lámpara. Plano cerrado, de la cintura para arriba. no text. no ui.`
`Veo 3.1:` `She takes one sip and sets the mate down on the table. Handheld micro-movement. Silent b-roll, no dialogue. no text. no ui.`

**[HOOK]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "Esto es lo que le pasaría al oído de una mujer que hace guardias de noche si empezara a tomar Mentra Labs todos los días durante tres semanas. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [EL ECO] — imagen **Pasillo de hospital** (madre): el pasillo de hospital de noche

`Nanobanana Pro:` `ugc, iphone shot. Pasillo de hospital de noche con luz fluorescente fría, camillas vacías contra la pared y una puerta doble al fondo. Plano general centrado en el pasillo, cámara a la altura del pecho, nadie en cuadro. no text. no ui.`
`Veo 3.1:` `Slow forward travelling down the empty corridor toward the double door. Silent b-roll, no dialogue. no text. no ui.`

**[EL ECO]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "Esto le pasa al oído de una mujer que duerme de día cuando arranca con Mentra Labs. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [LA PRIMERA] — **del banco**: glóbulos que se frenan · `2_MECANISMO/MICROCIRCULACION_SANGRE/Red_cells_slow_down_vessel_202608020502.mp4`

**[LA PRIMERA]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "Después de las primeras quince gotas no siente nada distinto, y está bien. Lo que empieza es que el riego del oído recibe algo que le venía faltando. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [LOS ACTIVOS UNO] — imagen **Naranja cortada** (madre): la naranja cortada *(+ la hoja de ginkgo del banco)*

`Nanobanana Pro:` `ugc, iphone shot. Naranja recién cortada al medio, APOYADA sobre una tabla de madera en la mesada de una cocina argentina, gotas de jugo sobre la tabla, luz natural de ventana. Plano macro cerrado y cenital, sin manos ni caras en cuadro. no text. no ui.`
`Veo 3.1:` `A hand presses down on the half orange and a drop of juice runs onto the board. Slow macro push-in. Silent b-roll, no dialogue. no text. no ui.`

**[LOS ACTIVOS UNO]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "El Ginkgo y la Hesperidina empiezan a abrir el riego de esos vasitos finos del oído. Puede que note la cabeza más liviana desde el primer día. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [SEMANA UNO] — imagen **Cartel de la semana uno** (madre): el cartel con el «1»

`Nanobanana Pro:` `3d render, minimal. Reloj de números tipo flip-clock APOYADO de frente sobre fondo negro, mostrando un único número grande en blanco, luz cálida lateral y reflejo suave en la base. Plano cerrado y centrado sobre el cartel, cámara fija, nadie en cuadro. texto solo en español, nunca traducir al inglés. no ui.`
`Veo 3.1:` `The flap turns over once and settles on the number. Static camera, no movement. Silent b-roll, no dialogue. no ui.`

**[SEMANA UNO]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "Después de una semana nota que el pitido está, pero más lejos, y que ya no lo escucha apenas apoya la cabeza en la almohada. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [POR QUÉ] — **del banco**: el punto rojo que suena · `1_PROBLEMA/PITIDO/Orbit_around_spiral_red_point_202608020521.mp4`

**[POR QUÉ]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "Eso es porque a esos vasitos les está llegando más sangre y la señal que sube al cerebro deja de llegar tan cruda. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [SEMANA DOS] — imagen **Cartel de la semana dos** (derivada ← Cartel de la semana uno): el cartel con el «2»

**[SEMANA DOS]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "A las dos semanas se duerme más rápido cuando vuelve de la guardia, y se despierta menos veces antes de que sea de día. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [LOS ACTIVOS DOS] — **del banco**: el nervio auditivo · `2_MECANISMO/NEURONAS_NERVIO_VIAJAN/Neural_dendrites_growing_back_to…_202606152135.mp4`

**[LOS ACTIVOS DOS]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "La Vitamina B12 está sosteniendo el nervio auditivo y la L-Teanina le baja el nivel de alerta, sin dejarla dormida al otro día. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [SEMANA TRES] — imagen **Cartel de la semana tres** (derivada ← Cartel de la semana uno): el cartel con el «3»

**[SEMANA TRES]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "Para la tercera semana el pitido pasó a segundo plano y el silencio de la casa dejó de molestarle. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [EL DETALLE] — **del banco**: ella en la mesa larga · `5_BIENESTAR/BIENESTAR_ALIVIO/Woman_laughing_gesturing_with_hand_202608020616.mp4`

**[EL DETALLE]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "Nota que se queda en una mesa larga sin perderse la mitad de lo que dicen, y que a la noche se acuesta sin buscar un ruido de fondo. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [EL REMATE] — imagen **Enfermera durmiendo de día** (derivada ← Enfermera con el mate): dormir de día *(+ «Enfermera saliendo de guardia», la salida de guardia, de segundo plano)*

`Nanobanana Pro:` `ugc, iphone shot. La MISMA mujer argentina de 48 años de la imagen de referencia —misma cara, mismo pelo—, dormida en su cama a media mañana, con la persiana baja y una franja de luz cruzando la sábana, sin el ambo puesto, dormitorio de casa argentina. Plano medio desde arriba, se ve la cama entera y ella en diagonal. no text. no ui.`
`Veo 3.1:` `The strip of light widens slowly across the sheet. Static camera. Silent b-roll, no dialogue. no text. no ui.`

**[EL REMATE]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "Incluso puede notar que descansa mejor, que se levanta con menos ruido en la cabeza y con más ganas de todo. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### ▸ [OFERTA] — **del banco**: el frasco saliendo de la caja · `4_PRODUCTO/UNBOXING/Hands_lift_dropper_from_box_202608020633.mp4`

**[OFERTA]** `Audioline: Voz en off mujer argentina de 48 años(no-lipsync): "Probalo sin riesgo. Si no te funciona te devuelven la plata, y el link está acá abajo. Corte." Voz en off femenina, explicativa y neutra, como quien narra un caso ajeno paso a paso; el eco de la segunda línea se dice más rápido que el hook. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

### Los dos que NO abren bloque (cruzan por debajo)
**«Calendario tachado» · el calendario tachado** — cruza bajo el HOOK y el ECO, que es donde el original dice
*«todos los días durante tres semanas»*. · **«Enfermera saliendo de guardia» ← Enfermera con el mate · la salida de guardia** — segundo plano
del REMATE. Prompts en el paquete de producción, §3.4.

---

---
## 8 · El gotero — la presentación de los activos
> **ANIMADO 3D.** El gotero es el narrador; cada activo entra en cuadro y habla.
> Cinco voces: ninguna vecina comparte género, y donde se repite hay 20+ años de diferencia.
> **Cada activo dice el DAÑO que causa su ausencia, no el beneficio** — así lo hace A10.

## Imágenes de A-ROLL — 7 para 9 bloques

**El test:** ¿habla alguien en ese plano? Entonces es a-roll y necesita imagen. ¿No habla nadie?
Es b-roll, aunque sea del mismo mundo animado.

Cada activo que entra es un personaje nuevo en cuadro → imagen propia. **«Gotero principal» va
neutro** (sin la mano levantada): contar con los dedos pasa DURANTE el clip, eso lo hace Veo, y así
la misma imagen sirve para el HOOK, EL GENÉRICO y la OFERTA. Las seis restantes se piden **como la
modificación sobre la referencia**, diciendo siempre qué se mantiene.

| Imagen | Origen | Qué cambia | Bloques |
|---|---|---|---|
| **Gotero principal** | madre | — | HOOK · EL GENÉRICO · OFERTA |
| **Gotero con el Ginkgo** | ← Gotero principal | entra un personaje | EL GINKGO |
| **Gotero con la Hesperidina** | ← Gotero principal | cambia el personaje | LA HESPERIDINA |
| **Gotero con la B12** | ← Gotero principal | cambia el personaje | LA B12 |
| **Gotero con la L-Teanina** | ← Gotero principal | cambia el personaje y baja la luz | LA TEANINA |
| **Elenco completo** | ← Gotero con el Ginkgo | entran los otros tres | ¿LO VES? |
| **Los cuatro entrando al frasco** | ← Elenco completo | cambia la acción | LAS CUATRO |

**Gotero principal** — madre
`3d character animation, Pixar style. Frasco gotero ámbar de Mentra Labs con ojos grandes y expresivos, brazos y piernas de dibujo animado, parado de frente sobre la mesada de mármol de una cocina argentina luminosa, mirando a cámara con los brazos a los costados, plantas desenfocadas al fondo, luz natural de ventana desde la izquierda. Plano cerrado: el frasco ocupa la mitad alta del cuadro. no text. no ui.`

**Gotero con el Ginkgo** — ← Gotero principal · entra un personaje
`Sobre «Gotero principal»: el frasco mira hacia su derecha. A su derecha, parado sobre la mesada, un personaje con forma de hoja de ginkgo verde brillante, ojos grandes, brazos y piernas finos de dibujo animado, con los brazos abiertos. Mismo encuadre, misma mesada de mármol, mismo fondo de cocina y misma luz natural de ventana desde la izquierda. no text. no ui.`

**Gotero con la Hesperidina** — ← Gotero principal · cambia el personaje
`Sobre «Gotero principal»: a la derecha del frasco, parado sobre la mesada, un personaje con forma de gajo de naranja color naranja cálido, ojos grandes y expresión cuidadosa, con una mano apoyada en el frasco. Mismo encuadre, misma mesada de mármol, mismo fondo de cocina y misma luz natural de ventana desde la izquierda. no text. no ui.`

**Gotero con la B12** — ← Gotero principal · cambia el personaje
`Sobre «Gotero principal»: a la derecha del frasco, parado sobre la mesada, un personaje con forma de cristal alargado rojo rubí, ojos grandes y postura firme, señalando hacia arriba con una mano. Mismo encuadre, misma mesada de mármol, mismo fondo de cocina y misma luz natural de ventana desde la izquierda. no text. no ui.`

**Gotero con la L-Teanina** — ← Gotero principal · cambia el personaje y baja la luz
`Sobre «Gotero principal»: a la derecha del frasco, parado sobre la mesada, un personaje con forma de hoja de té verde pálido, ojos entrecerrados y expresión calma. Mismo encuadre, misma mesada de mármol y mismo fondo de cocina, pero con luz cálida de fin de tarde en vez de la luz de mediodía. no text. no ui.`

**Elenco completo** — ← Gotero con el Ginkgo · entran los otros tres
`Sobre «Gotero con el Ginkgo»: el frasco abre los dos brazos hacia su derecha. Alineados a la derecha del Ginkgo y sobre la misma mesada, otros tres personajes con ojos grandes: un gajo de naranja, un cristal alargado rojo rubí y una hoja de té verde pálido. Mismo encuadre, misma mesada de mármol, mismo fondo de cocina y misma luz natural de ventana desde la izquierda. no text. no ui.`

**Los cuatro entrando al frasco** — ← Elenco completo · cambia la acción
`Sobre «Elenco completo»: el frasco tiene la tapa abierta y los cuatro personajes están en fila hacia él, el primero en el aire saltando hacia adentro del frasco. Mismo encuadre, misma mesada de mármol, mismo fondo de cocina y misma luz natural de ventana desde la izquierda. no text. no ui.`

## B-ROLL — clips SIN voz ni lipsync, van por encima en la edición
> *Mudo es el clip, no el video:* la voz del a-roll **sigue corriendo por debajo** del insert.

**El frasco genérico** *(sobre EL GENÉRICO — así lo hace A10: el frasco blanco SOLO en cuadro, el personaje no aparece)*
`ugc, iphone shot. Frasco blanco de farmacia sostenido por una mano a la altura del pecho, con una etiqueta simple que dice «GINKGO», sobre el fondo desenfocado de una cocina, luz fría. Plano cerrado del frasco, sin cara ni persona en cuadro. texto solo en español, nunca traducir al inglés. no ui.`
`Veo 3.1:` `The hand turns the bottle slightly to show the label. Slow push-in. Silent b-roll, no dialogue. no ui.`

**El oído por dentro** `3d medical animation. Corte del oído interno translúcido, centrado sobre fondo negro, la zona de los capilares encendida en verde y glóbulos rojos avanzando lento por el vaso. Plano cerrado del corte, cámara fija. no text. no ui.`

**La mujer despierta en la cama** *(real y MUDA, como el b-roll humano de A10)* `ugc, iphone shot. Mujer argentina de 55 años ACOSTADA de costado en la cama a la noche, despierta, los ojos abiertos MIRANDO EL TECHO (nunca a cámara), la lámpara del pasillo entrando por la puerta entreabierta. Plano cerrado desde el costado, de la cintura para arriba. no text. no ui.`

## Bloques

▸ **a-roll: Gotero principal**
**[HOOK]** `Audioline: Voz del gotero, mujer argentina de 49 años(perfect lipsync): "Soy Mentra Labs. Esas cuatro cosas que te fueron faltando después de los cincuenta las tengo todas acá adentro mío. Corte." El frasco animado mira a cámara, se toca el pecho y levanta cuatro dedos. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Gotero con el Ginkgo**
**[EL GINKGO]** `Audioline: Voz del Ginkgo, hombre argentino de 30 años(perfect lipsync): "Mirá, yo soy el Ginkgo. Abro el riego de los vasos más finos del oído. Cada vez te llega menos sangre ahí, y ahí es donde arranca el pitido. Corte." El personaje-hoja entra en cuadro de un salto y abre los brazos. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Gotero con la Hesperidina**
**[LA HESPERIDINA]** `Audioline: Voz de la Hesperidina, mujer argentina de 62 años(perfect lipsync): "Yo soy la Hesperidina. Sin mí esa pared finita se endurece y lo que el Ginkgo abre se vuelve a cerrar a los pocos días. Yo la cuido. Corte." El personaje-gajo se apoya en el frasco y sostiene una pared imaginaria. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Gotero con la B12**
**[LA B12]** `Audioline: Voz de la B12, mujer argentina de 28 años(perfect lipsync): "Yo soy la Vitamina B12. Sostengo el nervio que le lleva la señal al cerebro. Cuando falto, esa señal llega sucia y se escucha como un pitido. Corte." El personaje-cristal se para firme y señala hacia arriba, hacia el nervio. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Gotero con la L-Teanina**
**[LA TEANINA]** `Audioline: Voz de la L-Teanina, hombre argentino de 55 años(perfect lipsync): "Y yo soy la L-Teanina. Te bajo el nivel de alerta de la noche para que te duermas enseguida, sin dejarte dormida a la mañana siguiente. Corte." El personaje-hoja de té bosteza y baja los brazos despacio. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Elenco completo**
**[¿LO VES?]** `Audioline: Voz del gotero, mujer argentina de 49 años(perfect lipsync): "¿Lo ves? Comprarlas por separado sale caro y complicado, y ninguna sola alcanza para lo que te está pasando en el oído. Corte." El frasco abre los brazos hacia los cuatro personajes alineados a su lado. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Los cuatro entrando al frasco**
**[LAS CUATRO]** `Audioline: Voz del gotero, mujer argentina de 49 años(perfect lipsync): "Por eso las tengo a las cuatro adentro mío. Son treinta gotas por día, quince a la mañana y quince a la noche, todos los días. Corte." Los cuatro personajes entran de un salto adentro del frasco, uno detrás del otro. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Gotero principal** *(repetida — el frasco blanco entra como b-roll)*
**[EL GENÉRICO]** `Audioline: Voz del gotero, mujer argentina de 49 años(perfect lipsync): "No soy el frasco blanco de la farmacia, que se toma con agua y se pierde en el estómago. Yo entro derecho a la sangre del oído. Corte." El frasco ámbar mira de reojo al frasco blanco que está solo al costado. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Gotero principal** *(repetida)*
**[OFERTA]** `Audioline: Voz del gotero, mujer argentina de 49 años(perfect lipsync): "Sesenta días de respaldo: si no notás la diferencia, te devuelven todo. El link está abajo, y quedan pocas unidades. Corte." El frasco animado saluda con una mano y señala hacia abajo con la otra. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

---
## 9 · Mujer 55 y la sangre de su oído — «y es culpa tuya»
> **CALCO de A11.** Mixto por montaje: ella habla desde su cocina, corta, y el personaje le
> contesta. **Nunca comparten cuadro.** El personaje va al frente y el riego de fondo.
> **El personaje es EL QUE RESUELVE**, no el culpable: su trabajo es llegar al oído, y con los
> años llega menos. Se presenta con la palabra llana y explica su trabajo en la línea siguiente.
> **Contraste de voz:** mujer real 55 + personaje hombre 45.

## Las 3 imágenes de A-ROLL

Son **tres**, y con eso se generan los once clips. Todo lo demás que se ve es b-roll.

**Mujer principal**
`ugc, iphone selfie shot. Mujer argentina de 55 años, pelo recogido con canas, remera lisa clara, DE PIE en la cocina de su casa MIRANDO A CÁMARA, con un vaso de agua en la mano libre apoyado sobre la mesada, alacenas y una ventana desenfocadas detrás, close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, natural light. no text. no ui.`

**Riego personaje**
`3d character animation, Pixar style. Personaje con forma de gota de sangre roja translúcida y luminosa, con brillo interno que lo despega del fondo, ojos grandes y expresión resignada pero firme, brazos y piernas de dibujo animado, PARADO de frente, AL FRENTE y centrado, mirando a cámara. Plano cerrado: ocupa la mitad del cuadro. DE FONDO, desenfocado: el interior de un vaso sanguíneo de paredes rosadas en penumbra con glóbulos rojos oscuros pasando, y la espiral dorada de la cóclea al fondo del todo. no text. no ui.`

**Riego con MentraLabs** *(ya creada — el personaje con el producto en la mano)*

## B-ROLL — clips SIN voz ni lipsync, van por encima en la edición
> *Mudo es el clip, no el video:* la voz del a-roll **sigue corriendo por debajo** del insert.

Del banco, no hay que generar nada:
`Red_cells_slow_down_vessel_202608020502.mp4` (el flujo que se frena) ·
`Ear_capillary_opens_blood_flows_202607152323.mp4` (el capilar que se abre) ·
`PTS-O2_espiral-coclea-t2.mp4` (la cóclea) ·
`Capillary_cross-section_red_bloo…_202608020520.mp4` (el capilar por dentro)

## Bloques

▸ **a-roll: Mujer principal**
**[HOOK · 1/2 + LA EDAD · 2/2 + POR SEPARADO · 2/3]** `Audioline: Mujer argentina de 55 años(perfect lipsync): "Porque el pitido no se me apaga nunca. Corte." (pausa larga) "Yo pensé que era la edad, que ya estaba, que me tenía que resignar. Corte." (pausa larga) "¿Y los tengo que comprar a todos por separado? Corte." Expresiones: cansada y sin dramatizar, como quien ya lo contó mil veces; entre frase y frase deja una pausa larga, para poder cortar limpio. SELFIE SHOT: ella misma sostiene el teléfono con el brazo estirado, handheld with almost no drift, no push-in. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Riego personaje**
**[HOOK · 2/2]** `Audioline: Voz de la sangre, hombre argentino de 45 años(perfect lipsync): "Soy la sangre que le llega a tu oído, y es culpa tuya. Escuchame, mi trabajo es llenar unos vasos más finos que un pelo. Corte." El personaje 3D está al frente y habla a cámara; el riego del fondo se mueve solo. Cámara quieta, sin cortes. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Riego personaje**
**[LA EDAD · 1/2]** `Audioline: Voz de la sangre, hombre argentino de 45 años(perfect lipsync): "Pero después de los cincuenta te llego cada vez menos y el oído se pone a sonar solo. Corte." El personaje 3D está al frente y habla a cámara; el riego del fondo se mueve solo. Cámara quieta, sin cortes. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Riego personaje**
**[EL GINKGO]** `Audioline: Voz de la sangre, hombre argentino de 45 años(perfect lipsync): "Esa es la mentira que te contaste. El problema es que te quedaste sin Ginkgo, y el Ginkgo me vuelve a abrir el paso. Pero no soy la única que cayó. Corte." El personaje 3D está al frente y habla a cámara; el riego del fondo se mueve solo. Cámara quieta, sin cortes. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Riego personaje**
**[LOS OTROS]** `Audioline: Voz de la sangre, hombre argentino de 45 años(perfect lipsync): "La pared de esos vasitos también se puso rígida, y cada vez más. La Hesperidina la vuelve a cuidar. La B12 te sostiene el nervio que lleva la señal. Corte." El personaje 3D está al frente y habla a cámara; el riego del fondo se mueve solo. Cámara quieta, sin cortes. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Riego personaje**
**[LA NOCHE]** `Audioline: Voz de la sangre, hombre argentino de 45 años(perfect lipsync): "Para que la señal llegue limpia en vez de llegar como un pitido. Y la L-Teanina te baja la alerta de la noche y te hace dormir enseguida. Corte." El personaje 3D está al frente y habla a cámara; el riego del fondo se mueve solo. Cámara quieta, sin cortes. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Riego personaje**
**[POR SEPARADO · 1/3]** `Audioline: Voz de la sangre, hombre argentino de 45 años(perfect lipsync): "Así el oído descansa y al otro día lo escuchás bastante menos. Corte." El personaje 3D está al frente y habla a cámara; el riego del fondo se mueve solo. Cámara quieta, sin cortes. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Riego personaje**
**[POR SEPARADO · 3/3]** `Audioline: Voz de la sangre, hombre argentino de 45 años(perfect lipsync): "No, sale caro y es un quilombo. Corte." El personaje 3D está al frente y habla a cámara; el riego del fondo se mueve solo. Cámara quieta, sin cortes. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Riego con MentraLabs**
**[LOS CUATRO]** `Audioline: Voz de la sangre, hombre argentino de 45 años(perfect lipsync): "Por eso estamos los cuatro juntos en Mentra Labs, en treinta gotas por día. Sin el frasco de farmacia, que se pierde en el estómago. Corte." El personaje 3D está al frente y habla a cámara; el riego del fondo se mueve solo. Cámara quieta, sin cortes. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Riego con MentraLabs**
**[LA GARANTÍA]** `Audioline: Voz de la sangre, hombre argentino de 45 años(perfect lipsync): "Miles de argentinas ya nos están tomando. El envío es sin cargo y tenés sesenta días de garantía. Si no cambia nada, te devuelven cada peso. Corte." El personaje 3D está al frente y habla a cámara; el riego del fondo se mueve solo. Cámara quieta, sin cortes. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Riego con MentraLabs**
**[OFERTA]** `Audioline: Voz de la sangre, hombre argentino de 45 años(perfect lipsync): "El link está abajo. Quedan pocas unidades. Así que fijate si tenés suerte. Corte." El personaje 3D está al frente y habla a cámara; el riego del fondo se mueve solo. Cámara quieta, sin cortes. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

---
## 10 · Instructora de yoga 50 — no compres cualquiera

### Imagen de A-ROLL — **Mujer principal**

`ugc, iphone tripod shot. Mujer argentina de 50 años, pelo recogido con canas, remera deportiva lisa, sentada con las piernas cruzadas en una sala de yoga de paredes claras con mats enrollados y una planta detrás, close-up framing, head and shoulders fill the frame, camera at eye level, subject centred, natural light. no text. no ui.`

> **Una sola imagen para todos los bloques:** mismo sujeto, mismo lugar y misma acción de
> hablar a cámara. Todo lo demás que se ve es b-roll.

▸ **a-roll: Mujer principal**
**[HOOK]** `[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "No compres Mentra Labs en cualquier lado. Están apareciendo copias y no quiero que pagues por algo que no es el nuestro. Corte." Expresiones: Serena y didáctica, de instructora que explica sin apurar; firme cuando marca la diferencia. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[EL PROBLEMA]** `[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Como se hizo conocido, empezaron a aparecer goteros que se hacen pasar por el nuestro. Te lo digo para cuidarte, no para venderte. Corte." Expresiones: Serena y didáctica, de instructora que explica sin apurar; firme cuando marca la diferencia. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[POR QUÉ SUBLINGUAL]** `[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Abajo de la lengua entra directo. Por eso el gotero se toma así y no con agua, y por eso son treinta gotas por día repartidas en dos. Corte." Expresiones: Serena y didáctica, de instructora que explica sin apurar; firme cuando marca la diferencia. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[LO QUE MIRO]** `[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "El original es este: frasco ámbar, con su etiqueta y su caja. Si lo que te ofrecen no es así, no es el nuestro y no sé qué tiene adentro. Corte." Expresiones: Serena y didáctica, de instructora que explica sin apurar; firme cuando marca la diferencia. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[MI CASO]** `[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "A mí me empezaron a decir a los cuarenta y ocho que era la edad. Doy clases de respiración hace veinte años: sé cuándo algo es mío y cuándo no. Corte." Expresiones: Serena y didáctica, de instructora que explica sin apurar; firme cuando marca la diferencia. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[EL MECANISMO]** `[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "El pitido sale del riego de unos vasos finísimos del oído. Eso es lo que el Ginkgo trabaja, y no lo trabaja cualquier presentación. Corte." Expresiones: Serena y didáctica, de instructora que explica sin apurar; firme cuando marca la diferencia. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

▸ **a-roll: Mujer principal**
**[OFERTA]** `[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Acá abajo te dejo el que tomo yo. Fijate hoy, que la última vez se agotó en dos días. Corte." Expresiones: Serena y didáctica, de instructora que explica sin apurar; firme cuando marca la diferencia. static camera on tripod, no handheld. ACCENT: Rioplatense Argentino, estilo Palermo, con un voseo('sh') natural, marcado y fluído.`

---

## Checklist antes de generar

1. Idioma del motor en **Español (Argentina)** en las 10 piezas.
2. Todos los bloques cierran con **`Corte.`** (ancla de trim).
3. Ningún prompt de imagen lleva el gotero; todos cierran en `no ui.`
4. **ENCUADRE:** los cuatro talking-head (1, 5, 6, 10) y la doctora (3) van en `close-up framing,
   head and shoulders fill the frame` — **no `medium shot`**. Cámara en mano casi quieta, sin push-in.
5. **Contraste de voz:** el 3 lleva VO hombre + doctora mujer ✓ · el 9 lleva mujer 53 + voz
   masculina 45 ✓ · el 8 tiene cinco voces, revisar que el Ginkgo (35) y el gotero (49) se
   distingan al escuchar.
6. **La toma del gotero** de cualquier b-roll: cabeza derecha, boca apenas abierta, el gotero entra
   y descarga bajo la lengua, **cero gotas cayendo**. El banco sigue sin ninguna usable.
7. **Los cuatro overlays de comentario** (1, 2, 3, 5) llevan texto distinto y ninguno se repite.
