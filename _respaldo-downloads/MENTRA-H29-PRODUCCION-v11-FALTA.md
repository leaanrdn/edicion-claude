# MENTRA — H29 · lo que falta generar (v11)

La **v4 filtrada**: sólo lo que todavía hay que generar de las 7 piezas de H29. Los prompts son los de la v4 (sólo cambia la apertura de cámara).

> Gemelo del PDF `MENTRA-H29-PRODUCCION-v11-FALTA.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué es** — La v4 sin lo que ya está generado. Cada pieza: lo que ya está (✅), lo que se reusa del banco (no se genera) y lo que hay que generar.

**Cámara** — Apertura de cámara del prompt de video según las reglas del 29/31-10: «Handheld shot.» en persona/producto, «Push in.» en 3D; «Macro static shot.» y «Handheld POV.» quedan.

**Endcard** — Siempre RECICLADA (placa Mentra ya hecha): no se genera.

**Oración** — Cada clip lleva la ORACIÓN del guión donde entra, con el tramo que cubre en **azul**. v11: el tramo es el que cumple la MISMA FUNCIÓN que el plano de la ref (la excusa, el dolor, el alivio, el producto…), nunca cruza un punto; la nota de la fila dice «Función en la ref: X → acá: Y». La celda de prompts tiene SÓLO lo que se copia (Nanobanana + Veo).

## QUÉ FALTA GENERAR · POR PIEZA

| pieza | ya está | reusa del banco / de otro video | a generar |
|---|---|---|---|
| H29 · c1 | ✅ a-roll 12/13 · b-roll 10 de 11 | **P17** → REUSA `sublingual/3d/r70-ad5_pink-drops-soaking-under-tongue.mp4` | **1 bloque** |
| H29 · c2 | ✅ a-roll 11/11 · b-roll 14 de 19 (13 bajados el 03-11) | **P20** → REUSA `sublingual/3d/Pink_drop_sinking_into_vessels_202608260010_2.mp4` · **P12** → REUSA `c7-P14-MELISA` · **P27** → REUSA `c1-P08-DOS-FRASCOS-VENTANA` · **P29** → REUSA `c4-P07-FRASCO-FLORERO` · **P10** → REUSA `alivio/3d/ajeno-h29_red-wave-fading-to-blue.mp4` _(nuevo)_ | **nada** (todo ✅) |
| H29 · c3 | ✅ a-roll 8/8 · b-roll 0 de 20 | **P21** → REUSA `otros/varios/r66-c3_red-wave-thickens-slowly.mp4` · **P08** → REUSA `oido/circulacion/Vasos_pálidos_llenándose_lentamente_202608081556.mp4` _(nuevo)_ · **P20** → REUSA `oido/circulacion/r64-c7_vaso-se-abre.mp4` _(nuevo)_ | **17 b-roll** |
| H29 · c4 | ✅ a-roll 8/8 · b-roll 4 de 5 | **P11** → REUSA `c1-P08-DOS-FRASCOS-VENTANA` | **nada** (todo ✅) |
| H29 · c5 | ✅ a-roll 0/11 · b-roll 0 de 13 | — | **11 bloques + 13 b-roll** |
| H29 · c6 | ✅ a-roll 7/7 · b-roll 2 de 4 | **P08** → REUSA `c4-P09-ESPEJO-DORMITORIO` | **1 b-roll** |
| H29 · c7 | ✅ a-roll 0/9 · b-roll 2 de 20 (incluye P14, P29 de ad7) | **P10** → REUSA `c2-P09-OIDO-CIRCULACION` · **P11** → REUSA `c6-P06-RENDER-OIDO-NERVIOS` · **P15** → REUSA `otros/varios/r75-h19-ad5_camera-drifting-over-ginkgo-leaves.mp4` _(nuevo)_ | **9 bloques + 15 b-roll** |
| **TOTAL** |  | **14** reusos | **67** clips |

v11 = la v10 con los 46 b-roll pendientes (c3 17 · c5 13 · c6 1 · c7 15) traducidos por su FUNCIÓN en el guión (regla 03-11, Leandro: el b-roll de la ref está ahí por una razón — dolor, frustración, cotidiano, esfuerzo que no alcanza, resignación, alivio, producto en mano/en uso, oferta —; se busca dónde cumple esa función nuestro guión y una escena real de NUESTRO problema que la cumpla, con el encuadre de la ref: persona sí/no, cara, sólo manos, superficie, toma). Cada fila dice «Función en la ref: X → acá: Y». Cambiaron 17 prompts, 14 nombres y 21 ubicaciones (el tramo en azul ahora es el de la función, no la posición proporcional del plano). c2 sale de la lista: sus 13 b-roll se bajaron el 03-11. v10 = la v9 + «ugc, iphone shot.» al principio de los 9 prompts de imagen de b-roll PRODUCT realista de c2 que arrancaban directo con «Close-up…» / «Primer plano…» (regla 03-11: b-roll realista nunca pierde el prefijo; los 3D, el render de c7 y las derivadas «Sobre «X»» siguen sin prefijo). v9 = la v8 SIN CANAS (regla 03-11: ninguna persona con canas salvo REF completamente canosa — c3: fuera «con canas sutiles» en 7 prompts; c6 P04: la REF b36 la muestra con canas parciales → «pelo castaño») + AVATAR A ADJUNTAR EN FLOW en los b-roll ■ MISMA PERSONA cuyo a-roll ya se generó (c2: H29-AVATAR-c2-ComedorCaja.png en B-ROLL 1, 6 y 11 · c3: H29-AVATAR-c3-ParedLisa.png en B-ROLL 1, 6, 8, 11, 13, 14 y 15; en Downloads). c5 y c7 todavía no tienen a-roll: sus b-roll MISMA PERSONA se generan después, con el avatar que salga. v6 = la v5 + avatar a adjuntar en Flow en cada bloque a-roll faltante cuyo avatar ya se usó (c1 OFERTA 3/3: H29-AVATAR-c1-ComedorDosEnvases.png en Downloads; c5 y c7 todavía no tienen avatar: llevan el prompt de su imagen madre). v5 = la v4 SIN lo que ya está generado (Leandro 01-11). Los prompts van como en la v4; lo único que cambia es la apertura de cámara del prompt de video (31-10): la apertura de cámara fija pasa a «Handheld shot.» y la de empuje lento a «Push in.». ✅ = clip identificado en Downloads/H29 (28-10). REUSA = no se genera; ruta del banco BANCO CLIPS MENTRA LABS (reuso máx. 1/3 por video, primeros 9 s siempre con b-roll propio). Reusos «(nuevo)» elegidos el 01-11 por título/descripción del índice; si alguno no sirve al verlo, se genera con el prompt de la v4.

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO.

---

## H29 · c1 · 1 · "Me llegó Mentra y lo quiero comparar con lo que tenía en casa" · NIVEL PRODUCTO (avatar mujer 45-55, mesa de cocina, dos frascos adelante)

Referencia **b23** · HABLA (65 % en cuadro). · **1 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b23.jpg`_ — b23 @ 3,7 s · Mujer habla a cámara sosteniendo frasco violeta de Meno y frasco genérico blanco (plano 1, 0,0-7,4 s): es nuestro a-roll.

### ÍNDICE DE BLOQUES DE GUIÓN · 1 clip a generar

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 13 | ComedorDosEnvases | OFERTA 3/3 | **≈8,6 s** habla · 115 fonemas |

### AVATAR A ADJUNTAR EN FLOW · ComedorDosEnvases (la misma persona del a-roll de c1, ya generado)

_imagen: `C:/Users/user/Downloads/H29-AVATAR-c1-ComedorDosEnvases.png`_ — avatar a adjuntar en Flow · archivo: C:\Users\user\Downloads\H29-AVATAR-c1-ComedorDosEnvases.png (cuadro 0 limpio del a-roll ya generado de c1; adjuntarlo como imagen del BLOQUE 13 (OFERTA 3/3))

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

| # | oración | bloque completo |
|---|---|---|
| **13** · **≈8,6 s** · OFERTA 3/3 | **Oración:** «**En unas semanas les cuento cómo me fue. Les dejo el link donde yo lo conseguí en la página oficial acá abajo.**» | [UGC, FEMALE, 48, ARGENTINIAN.] · Audioline: "En unas semanas les cuento cómo me fue. Les dejo el link donde yo lo conseguí en la página oficial acá abajo. **Eso es lo que quiero que entiendas. Te juro.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### REUSA DEL BANCO · 1 (no se generan)

| plano | oración y clip del banco |
|---|---|
| **c1-P17** · render 3d de las gotas bajo la lengua | **Oración:** «Son quince gotas debajo de la **lengua a la mañana y quince a la noche. Más simple,** imposible.» · **REUSA** `sublingual/3d/r70-ad5_pink-drops-soaking-under-tongue.mp4` (no se genera) |

---

## H29 · c2 · 2 · "Ustedes me preguntaron mil veces qué estoy tomando para el pitido en el oído" · NIVEL PRODUCTO (avatar mujer 45-55, casual, selfie en el living)

Referencia **b37** · HABLA (45 % en cuadro, resto su voz sobre b-roll). · **13 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b37.jpg`_ — b37 @ 2,0 s · Mujer hablando a cámara sosteniendo la caja de cartón de Meno (plano 1, 0,0-4,1 s): es nuestro a-roll.

### REUSA DEL BANCO · 5 (no se generan)

| plano | oración y clip del banco |
|---|---|
| **c2-P20** · 3D: gotas rosas bajo la lengua | **Oración:** «Son quince gotas debajo de la **lengua a la mañana y** quince a la noche y listo, así de simple.» · **REUSA** `sublingual/3d/Pink_drop_sinking_into_vessels_202608260010_2.mp4` (no se genera) |
| **c2-P12** · ráfaga: hojas de melisa | **Oración:** «Acá te muestra lo que tiene adentro: **melisa,** ginkgo, vitamina B6, B9, B12, vitamina C y selenio.» · **REUSA** `c7-P14-MELISA` (no se genera) |
| **c2-P27** · detalle de dos frascos en un estante | **Oración:** «Y lo pedí **con el dos por uno y** envío gratis, ahora a probarlo.» · **REUSA** `c1-P08-DOS-FRASCOS-VENTANA` (no se genera) |
| **c2-P29** · primer plano del frasco sobre la mesa | **Oración:** «**Les dejo el link donde yo lo conseguí en** la página oficial acá abajo.» · **REUSA** `c4-P07-FRASCO-FLORERO` (no se genera) |
| **c2-P10** · render 3d del oído: las ondas rojas se apagan | **Oración:** «**Acompaña el riego del oído y te** ayuda a descansar.» · **REUSA** `alivio/3d/ajeno-h29_red-wave-fading-to-blue.mp4` (no se genera) |

---

## H29 · c3 · 3 · "Durante años me levanté con el pitido en el oído y me dije lo mismo" · NIVEL PROBLEMA (avatar mujer 45-55, pelo castaño, blusa de color, primer plano en su casa)

Referencia **b24** · HABLA (22 % en cuadro, resto su voz sobre b-roll). · **17 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b24.jpg`_ — b24 @ 6,1 s · Mujer de blusa verde hablando directamente a cámara (plano 4, 5,5-6,7 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 5,5 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b24-P01-ACOSTADA-DESPIERTA.jpg`_ — **B-ROLL 1** · mujer acostada despierta, mano al oído · b24 @ 1,35 s (0-2,7 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b24-P02-DESPERTADOR.jpg`_ — **B-ROLL 2** · mano agarrando el celular de la mesita, de noche · b24 @ 3,4 s (2,7-4,1 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b24-P03-POV-TECHO.jpg`_ — **B-ROLL 3** · mano apagando la tele con el control, de noche · b24 @ 4,8 s (4,1-5,5 s)

### AVATAR A ADJUNTAR EN FLOW · ParedLisa (la misma persona del a-roll de c3, ya generado)

_imagen: `C:/Users/user/Downloads/H29-AVATAR-c3-ParedLisa.png`_ — avatar a adjuntar en Flow · archivo: C:\Users\user\Downloads\H29-AVATAR-c3-ParedLisa.png (cuadro 0 limpio del a-roll ya generado de c3; adjuntarlo en los B-ROLL 1, 6, 8, 11, 13, 14 y 15 (MISMA PERSONA))

### B-ROLL A GENERAR · 17

| plano | oración | prompts |
|---|---|---|
| **B-ROLL 1** · mujer acostada despierta, mano al oído · HOOK + DOLOR · **■ MISMA PERSONA que el a-roll** · **■ ADJUNTAR H29-AVATAR-c3-ParedLisa.png** | **Oración:** «**Durante años me levanté con el pitido en el oído y me dije lo mismo.**» · _Función en la ref: el momento del dolor al despertar (acostada, desanimada) → acá: se despierta con el pitido._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro, acostada de costado en la cama, mano junto al oído, no mira a cámara, cansada. Dormitorio, luz suave de mañana. no text. · **Veo:** Handheld shot. She shifts on the pillow and touches her ear, eyes tired. No dialogue. |
| **B-ROLL 2** · mano agarrando el celular de la mesita, de noche · HOOK + DOLOR | **Oración:** «**Habré dormido mal.**» · _Función en la ref: la 1.ª excusa hecha objeto, en la mano (comida frita: «debo haber comido algo») → acá: la culpable de «habré dormido mal», el celular de noche. POV, sólo la mano, sobre la mesita._ | **Nanobanana:** ugc, POV: close-up mano de mujer agarrando el celular de la mesita de luz en el dormitorio a oscuras, la luz de la pantalla le ilumina la mano; sólo la mano en cuadro. no text. · **Veo:** Handheld POV. The hand picks up the glowing phone from the nightstand. No dialogue. |
| **B-ROLL 3** · mano apagando la tele con el control, de noche · HOOK + DOLOR | **Oración:** «**Ayer dormí poco,** por eso me zumba.» · _Función en la ref: la 2.ª excusa hecha objeto (sal: «ayer comí mucha sal») → acá: la culpable de «ayer dormí poco», la tele hasta tarde. POV, sólo la mano._ | **Nanobanana:** ugc, POV: close-up mano de mujer apuntando el control remoto a la tele, de noche, living a oscuras iluminado sólo por la pantalla; sólo la mano en cuadro. no text. · **Veo:** Handheld POV. The thumb presses the remote and the TV glow goes dark. No dialogue. |
| **B-ROLL 4** · manos abriendo la cama temprano · DOLOR 1/4 | **Oración:** «**Hoy me voy a acostar más temprano.**» · _Función en la ref: lo que hace para arreglarlo (manos cortando pepino: «voy a cenar más liviano») → acá: prepara la cama temprano, todavía de tarde._ | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie acomodando la almohada y alisando el acolchado de una cama, dormitorio ordenado; no mira a cámara, sólo las manos en cuadro. Luz cálida de tarde. no text. · **Veo:** Handheld shot. The hands plump the pillow and smooth the quilt. No dialogue. |
| **B-ROLL 5** · mano apagando la lámpara de la mesita, temprano · DOLOR 1/4 | **Oración:** «**Dormir poco no tiene que ser necesariamente la causa.**» · _Función en la ref: la excusa otra vez en primer plano mientras la voz la descarta (sal removida: «la sal no tiene que ser la causa») → acá: apaga la luz temprano (durmió sus horas) mientras dice que dormir poco no es la causa. Sólo la mano. Apertura (transición) en 8,7._ | **Nanobanana:** ugc, POV: close-up mano de mujer apagando la lámpara de la mesita de luz, la cama abierta al lado, por la ventana todavía atardece; sólo la mano en cuadro. no text. · **Veo:** Handheld POV. The fingers switch off the lamp and the room dims softly. No dialogue. |
| **B-ROLL 6** · mujer en bata poniéndose crema, el pitido la frena · DOLOR 2/4 · **■ MISMA PERSONA que el a-roll** · **■ ADJUNTAR H29-AVATAR-c3-ParedLisa.png** | **Oración:** «**Por eso aparece el pitido al despertarte.**» · _Función en la ref: la rutina de la mañana cortada por el síntoma (en bata, se pone crema y se mira preocupada) → acá: se está poniendo crema y el pitido la frena._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro, en bata de baño frente al espejo, se pasa crema y se frena, mano junto al oído, no mira a cámara, preocupada. Luz de mañana. no text. · **Veo:** Handheld shot. She stops spreading the cream and presses her fingers near her ear. No dialogue. |
| **B-ROLL 7** · mano sirviendo café en una taza, de noche · DOLOR 3/4 | **Oración:** «**Voy a tomar menos café** antes de dormir.» · _Función en la ref: la 3.ª excusa, la bebida que culpa, servida en POV (agua: «voy a tomar menos agua antes») → acá: el café de la noche._ | **Nanobanana:** ugc, POV: close-up mano de mujer sirviendo café de una cafetera en una taza sobre la mesada de la cocina, de noche, luz cálida; sólo la mano en cuadro. no text. · **Veo:** Handheld POV. Coffee pours into the cup and steam rises. No dialogue. |
| **B-ROLL 8** · mujer durmiendo con la lámpara encendida · DOLOR 3/4 · **■ MISMA PERSONA que el a-roll** · **■ ADJUNTAR H29-AVATAR-c3-ParedLisa.png** | **Oración:** «Voy a tomar menos café **antes de dormir.**» · _Función en la ref: el momento al que apunta la excusa, la noche (duerme con la lámpara: «…antes de dormir») → acá: igual, «antes de dormir»._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro, acostada en la cama durmiendo, ojos cerrados, no mira a cámara, cansada. Lámpara de mesita encendida, luz cálida en la cara. no text. · **Veo:** Handheld shot. Her chest rises slowly while the lamp glows. No dialogue. |
| **B-ROLL 9** · mano apartando la taza de café · DOLOR 3/4 | **Oración:** «**Tampoco es solo el café.**» · _Función en la ref: la bebida culpada otra vez mientras la voz la descarta (botella de agua: «tampoco es simplemente el agua») → acá: aparta la taza de café._ | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer agarrando una taza de café junto a un vaso de agua sobre la mesa del comedor; no mira a cámara, sólo las manos en cuadro. Luz de día. no text. · **Veo:** Handheld shot. The hand slides the cup away from the glass of water. No dialogue. |
| **B-ROLL 10** · render 3d de glóbulos rojos hacia el oído · DOLOR 4/4 | **Oración:** «**Tener el cortisol alto de noche** puede hacer que le llegue menos sangre al oído, independientemente de lo que tomes.» · _Función en la ref: explicar la causa de adentro (3d de glóbulos y partículas doradas) → acá: el cortisol alto de noche y menos sangre al oído, mismo estilo._ | **Nanobanana:** Render 3d: pocos glóbulos rojos circulan lentamente por un capilar fino hacia el oído interno, con partículas doradas de cortisol alrededor; fondo oscuro azulado. no text. · **Veo:** Push in. Render 3d: red blood cells drift slowly through the capillary while golden particles swirl around them. No dialogue. |
| **B-ROLL 11** · mujer haciendo su rutina de estiramiento en el living · DOLOR 4/4 · **■ MISMA PERSONA que el a-roll** · **■ ADJUNTAR H29-AVATAR-c3-ParedLisa.png** | **Oración:** «Tener el cortisol alto de noche **puede hacer que le llegue menos sangre al oído,** independientemente de lo que tomes.» · _Función en la ref: hace todo bien y no alcanza (ejercicio con mancuernas en casa) → acá: hace su rutina para bajar el estrés y el pitido sigue._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro, ropa deportiva, sentada sobre una colchoneta en el living, estira los brazos en una rutina de respiración, no mira a cámara, concentrada. Luz de día. no text. · **Veo:** Handheld shot. She stretches her arms overhead and breathes out slowly. No dialogue. |
| **B-ROLL 12** · manos sacando una pastilla del blíster, vaso de agua al lado · DOLOR 4/4 | **Oración:** «Tener el cortisol alto de noche puede hacer que le llegue menos sangre al oído, **independientemente de lo que tomes.**» · _Función en la ref: hace todo bien y no alcanza (POV mezclando una ensalada: «…de lo que cenes») → acá: prueba cosas para el pitido y sigue («…de lo que tomes»). Prepara la resignación del plano 19._ | **Nanobanana:** ugc, POV: close-up manos de mujer sacando una pastilla de un blíster sin marca junto a un vaso de agua, sobre la mesa de cocina; sólo las manos en cuadro, no mira a cámara. Luz cálida de noche. no text. · **Veo:** Handheld POV. Her fingers press a pill out of the blister and reach for the glass of water. No dialogue. |
| **B-ROLL 13** · mujer resignada en el sillón · DOLOR 4/4 · **■ MISMA PERSONA que el a-roll** · **■ ADJUNTAR H29-AVATAR-c3-ParedLisa.png** | **Oración:** «**Supongo que es la edad y hay que aceptarlo.**» · _Función en la ref: la resignación (se levanta cansada del sillón: «supongo que es la edad») → acá: igual._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro, recostada en el sillón del living, se incorpora con esfuerzo, no mira a cámara, resignada. Luz de tarde. no text. · **Veo:** Handheld shot. She pushes herself up from the couch with a heavy sigh. No dialogue. |
| **B-ROLL 14** · mujer en el borde de la cama tapándose el oído · DOLOR + SEMILLA DE CONSECUENCIA · **■ MISMA PERSONA que el a-roll** · **■ ADJUNTAR H29-AVATAR-c3-ParedLisa.png** | **Oración:** «La poca sangre que le llega al oído puede influir **en el zumbido y en el descanso.**» · _Función en la ref: el síntoma en el cuerpo mientras la voz lo nombra (se agarra la panza: «…y la retención de líquidos») → acá: se tapa el oído en el borde de la cama («…en el zumbido y en el descanso»)._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro, sentada en el borde de la cama, se tapa el oído con la mano, no mira a cámara, angustiada. Luz de día. no text. · **Veo:** Handheld shot. She presses her hand over her ear and lowers her head. No dialogue. |
| **B-ROLL 15** · mujer despertando tranquila y estirándose · PRODUCTO · **■ MISMA PERSONA que el a-roll** · **■ ADJUNTAR H29-AVATAR-c3-ParedLisa.png** | **Oración:** «**Me levanto diferente.**» · _Función en la ref: el alivio, el después (se despierta feliz y se estira: «me levanto diferente») → acá: igual._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro, acostada en la cama estirándose al despertar, sonriente, no mira a cámara, tranquila. Luz de ventana, dormitorio. no text. · **Veo:** Handheld shot. She stretches her arms, smiles and relaxes into the pillow. No dialogue. |
| **B-ROLL 16** · frasco Mentra en toma de estudio · PRODUCTO · **■ PRODUCTO MENTRA** | **Oración:** «**Quince gotas a la mañana y quince a la noche.**» · _Función en la ref: el producto en primer plano mientras se dice la dosis (frasco Meno en estudio: «una cápsula por día») → acá: frasco Mentra con «quince gotas…»._ | **Nanobanana:** ugc, iphone shot. Close-up del frasco de gotero Mentra apoyado sobre fondo oscuro con luz lateral suave, de frente, el frasco llena medio cuadro. · **Veo:** Macro static shot. Soft light slides across the bottle while it stays still. No dialogue. |
| **B-ROLL 17** · manos mostrando la caja del frasco · PRODUCTO · **■ PRODUCTO MENTRA** | **Oración:** «**Sin cafeína ni estimulantes.**» · _Función en la ref: el producto en la mano mientras se dice lo que no tiene (caja de Meno: «natural sin hormonas sintéticas») → acá: caja de Mentra con «sin cafeína ni estimulantes» (sin describir diseño)._ | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer sosteniendo la caja de cartón del frasco de gotero Mentra, girándola de frente; no mira a cámara, sólo las manos en cuadro. Mesa de madera. · **Veo:** Handheld POV. The hands tilt the box toward the camera and turn it slowly. No dialogue. |

### REUSA DEL BANCO · 3 (no se generan)

| plano | oración y clip del banco |
|---|---|
| **c3-P21** · render 3d del oído con ondas rojas del zumbido | **Oración:** «Y mientras tanto el pitido se instala, y cada **mes cuesta más bajarlo.**» · **REUSA** `otros/varios/r66-c3_red-wave-thickens-slowly.mp4` (no se genera) |
| **c3-P08** · render 3d del oído con poca sangre llegando | **Oración:** «De madrugada sube el cortisol y le llega menos sangre **al oído. Por eso aparece el pitido al despertarte.**» · **REUSA** `oido/circulacion/Vasos_pálidos_llenándose_lentamente_202608081556.mp4` (no se genera) |
| **c3-P20** · render 3d de arteria con poco flujo hacia el oído | **Oración:** «Y mientras tanto el **pitido se instala, y cada** mes cuesta más bajarlo.» · **REUSA** `oido/circulacion/r64-c7_vaso-se-abre.mp4` (no se genera) |

---

## H29 · c4 · 4 · de b29 — «Hoy vamos a hablar de lo que nadie te dice, lo que todos te ocultan» (testimonio en el patio)

Referencia **b29** · todo ✅ en Downloads: sólo se reusa un clip del banco. · **0 CLIPS**

### REUSA DEL BANCO · 1 (no se generan)

| plano | oración y clip del banco |
|---|---|
| **c4-P11** · dos frascos Mentra sobre mármol | **Oración:** «**Y hoy tenemos** el dos por uno con envío gratis.» · **REUSA** `c1-P08-DOS-FRASCOS-VENTANA` (no se genera) |

---

## H29 · c5 · 5 · "Logré bajar el pitido en el oído en solo dos meses" · NIVEL PROBLEMA (avatar mujer rubia 45-55, a cámara en su casa)

Referencia **b41** · HABLA (33 % en cuadro, resto su voz sobre b-roll). · **24 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b41.jpg`_ — b41 @ 9,2 s · Mujer rubia en top negro hablando a cámara en su habitación (plano 4, 8,6-9,7 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 8,6 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b41-P01-PERFIL-VENTANA.jpg`_ — **B-ROLL 1** · mujer rubia de perfil con la mano en el oído · b41 @ 1,4 s (0-2,8 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b41-P02-BORDE-CAMA-SONRIENTE.jpg`_ — **B-ROLL 2** · mujer rubia vistiéndose a la mañana, descansada · b41 @ 3,9 s (2,8-5 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b41-P03-FRENTE-OIDOS-TAPADOS.jpg`_ — **B-ROLL 3** · mujer rubia de frente, de noche, se aprieta el oído · b41 @ 6,8 s (5-8,6 s)

### PROMPT DE IMAGEN (Nanobanana) — DORMITORIORUBIA

```
ugc, iphone shot. Mujer argentina 45 años, rubia de pelo corto tipo bob, top deportivo negro, de pie en un dormitorio con cama y lámpara de mimbre; manos vacías; mira a cámara. Luz de día. Plano medio.
```

### PROMPT DE IMAGEN (Nanobanana) — DORMITORIOFRASCO · derivada

```
Sobre «DormitorioRubia»: frasco de gotero Mentra en la mano derecha, a la altura del pecho, sonriente.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 11 clips a generar

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | DormitorioRubia | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | DormitorioRubia | DOLOR 1/3 | **≈8,4 s** habla · 112 fonemas |
| 3 | DormitorioRubia | DOLOR 2/3 | **≈8,4 s** habla · 112 fonemas |
| 4 | DormitorioRubia | DOLOR 3/3 | **≈8,5 s** habla · 113 fonemas |
| 5 | DormitorioRubia | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 6 | DormitorioRubia | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | DormitorioRubia | PRODUCTO 2/2 | **≈8,6 s** habla · 115 fonemas |
| 8 | DormitorioRubia | PRUEBA SOCIAL 1/2 | **≈8,5 s** habla · 113 fonemas |
| 9 | DormitorioRubia | PRUEBA SOCIAL 2/2 | **≈8,4 s** habla · 112 fonemas |
| 10 | DormitorioRubia | PRUEBA SOCIAL + OFERTA | **≈8,7 s** habla · 116 fonemas |
| 11 | DormitorioRubia | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

| # | oración | bloque completo |
|---|---|---|
| **1** · **≈8,4 s** · HOOK | **Oración:** «**Logré bajar el pitido en el oído en solo dos meses y por fin vuelvo a dormir de corrido.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "Logré bajar el pitido en el oído en solo dos meses y por fin vuelvo a dormir de corrido. **Esto lo tendría que saber todo el mundo. Es así, de verdad.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |
| **2** · **≈8,4 s** · DOLOR 1/3 | **Oración:** «**A partir de los 40 empecé a escuchar el zumbido muchísimo más fuerte, sobre todo de noche.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "A partir de los 40 empecé a escuchar el zumbido muchísimo más fuerte, sobre todo de noche. **Es una de esas cosas que conviene saber. Te juro.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |
| **3** · **≈8,4 s** · DOLOR 2/3 | **Oración:** «**Dormía con ruido blanco y hasta tomaba ginkgo de farmacia, pero este pitido en el oído no se me iba con nada.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "Dormía con ruido blanco y hasta tomaba ginkgo de farmacia, pero este pitido en el oído no se me iba con nada. **Es algo que casi nadie te explica.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |
| **4** · **≈8,5 s** · DOLOR 3/3 | **Oración:** «**Ya no seguía las charlas y me sentía de mal humor todo el tiempo. Mi cuerpo simplemente dejó de responder.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "Ya no seguía las charlas y me sentía de mal humor todo el tiempo. Mi cuerpo simplemente dejó de responder. **Y te lo digo con conocimiento de causa.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |
| **5** · **≈8,4 s** · SEMILLA DE CONSECUENCIA | **Oración:** «**Y mientras tanto el pitido se instala, y cada mes cuesta más bajarlo.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "Y mientras tanto el pitido se instala, y cada mes cuesta más bajarlo. **Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. Tal cual.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |
| **6** · **≈8,4 s** · PRODUCTO 1/2 | **Oración:** «**Hasta que una amiga me dijo que no era culpa mía sino de la poca sangre que le llega al oído.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "Hasta que una amiga me dijo que no era culpa mía sino de la poca sangre que le llega al oído. **Lo digo con total tranquilidad. Escuchá bien lo que te digo.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |
| **7** · **≈8,6 s** · PRODUCTO 2/2 · **DormitorioFrasco** | **Oración:** «**Me recomendó estas gotas de Mentra y a las dos semanas ya noté la diferencia.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "Me recomendó estas gotas de Mentra y a las dos semanas ya noté la diferencia. **Lo repito porque importa mucho. Y nadie te lo dice así de claro. Así es.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |
| **8** · **≈8,5 s** · PRUEBA SOCIAL 1/2 · **DormitorioFrasco** | **Oración:** «**Dormía muchísimo mejor, tenía menos ansiedad y bastante más calma mental.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "Dormía muchísimo mejor, tenía menos ansiedad y bastante más calma mental. **Esto conviene tenerlo claro. Es algo que se repite muchísimo. Posta.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |
| **9** · **≈8,4 s** · PRUEBA SOCIAL 2/2 · **DormitorioFrasco** | **Oración:** «**A las pocas semanas ya lo empecé a notar en el silencio, el pitido estaba más bajo y la molestia por fin empezaba a aflojar.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "A las pocas semanas ya lo empecé a notar en el silencio, el pitido estaba más bajo y la molestia por fin empezaba a aflojar. **Es un punto clave.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |
| **10** · **≈8,7 s** · PRUEBA SOCIAL + OFERTA · **DormitorioFrasco** | **Oración:** «**Hoy, a los 2 meses, pesa cada vez menos, y todo esto sin cambiar nada más. Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "Hoy, a los 2 meses, pesa cada vez menos, y todo esto sin cambiar nada más. Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido." · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |
| **11** · **≈8,4 s** · OFERTA · **DormitorioFrasco** | **Oración:** «**Así que si vos también querés bajar el pitido en el oído tenés que probar estas gotas sí o sí.**» | [UGC, FEMALE, 45, ARGENTINIAN.] · Audioline: "Así que si vos también querés bajar el pitido en el oído tenés que probar estas gotas sí o sí. **Mirá lo que te estoy diciendo. No lo tomes a la ligera.**" · Expresiones: tono tranquilo, gesticula activamente con manos. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. |

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 13

| plano | oración | prompts |
|---|---|---|
| **B-ROLL 1** · mujer rubia de perfil con la mano en el oído · va en el BLOQUE 1 · **■ MISMA PERSONA que el a-roll** | **Oración:** «**Logré bajar el pitido en el oído en solo dos meses** y por fin vuelvo a dormir de corrido.» · _Función en la ref: el «antes» mostrado en el cuerpo mientras el hook dice el logro (panza de perfil) → acá: de perfil con la mano en el oído._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie y de perfil junto a la ventana del dormitorio, mano en el oído, no mira a cámara, cansada. no text. · **Veo:** Handheld shot. She stands in profile and presses her fingers against her ear, tired. No dialogue. |
| **B-ROLL 2** · mujer rubia vistiéndose a la mañana, descansada · va en el BLOQUE 1 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Logré bajar el pitido en el oído en solo dos meses **y por fin vuelvo a dormir de corrido.**» · _Función en la ref: lo que recuperó, el premio del hook (se pone su sweater favorito y posa sonriente) → acá: se levanta descansada y se viste («por fin vuelvo a dormir de corrido»). Zoom (transición) en 2,8 y 4,9._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie en el dormitorio poniéndose un sweater de lana, sonriente, no mira a cámara, descansada. Luz de mañana. no text. · **Veo:** Handheld shot. She pulls the sweater on, smooths it down and smiles, rested. No dialogue. |
| **B-ROLL 3** · mujer rubia de frente, de noche, se aprieta el oído · va en el BLOQUE 2 · **■ MISMA PERSONA que el a-roll** | **Oración:** «**A partir de los 40 empecé a escuchar el zumbido muchísimo más fuerte, sobre todo de noche.**» · _Función en la ref: el momento del día en que el problema pega (no le cierra el jean) → acá: de noche en el dormitorio, el zumbido sube («sobre todo de noche»)._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de frente en el dormitorio de noche, se aprieta el oído y cierra los ojos, no mira a cámara, agobiada. Luz de lámpara. no text. · **Veo:** Handheld shot. She presses her ear and squeezes her eyes shut in the lamp light. No dialogue. |
| **B-ROLL 4** · POV mesita de luz con ruido blanco y un pote · va en el BLOQUE 3 | **Oración:** «**Dormía con ruido blanco y hasta tomaba ginkgo de farmacia,** pero este pitido en el oído no se me iba con nada.» · _Función en la ref: lo que hacía para arreglarlo (POV preparando un plato liviano: «comía menos y me movía más») → acá: el ruido blanco y el ginkgo (pote = competencia, sin marca). Zoom en 9,7._ | **Nanobanana:** ugc, iphone shot. Close-up POV: parlante redondo de ruido blanco apoyado sobre una mesita de luz, una mano lo enciende, junto a un pote de cápsulas sin marca y una lámpara de mimbre. Luz tenue. no text. · **Veo:** Handheld POV. The hand sets the speaker down beside the tub of capsules. No dialogue. |
| **B-ROLL 5** · selfie en espejo de cuerpo entero, mano en el oído · va en el BLOQUE 3 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Dormía con ruido blanco y hasta tomaba ginkgo de farmacia, **pero este pitido en el oído no se me iba con nada.**» · _Función en la ref: se revisa y el problema sigue ahí (selfie en el espejo mostrando la panza: «no se me iba con nada») → acá: frente al espejo con la mano en el oído, vencida. Zoom en 11,7._ | **Nanobanana:** ugc, iphone shot, selfie mirror shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie frente a un espejo de cuerpo entero, mano en el oído, no mira a cámara, cansada. no text. · **Veo:** Handheld shot. She studies her reflection and touches her ear, defeated. No dialogue. |
| **B-ROLL 6** · mujer rubia de perfil al celular, no llega a escuchar · va en el BLOQUE 4 · **■ MISMA PERSONA que el a-roll** | **Oración:** «**Ya no seguía las charlas y me sentía de mal humor todo el tiempo.**» · _Función en la ref: la consecuencia en el día a día (de perfil, la ropa ya no le queda) → acá: no puede seguir una charla («ya no seguía las charlas»)._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de perfil en el dormitorio, celular al oído, se tapa el otro oído y frunce el ceño, no mira a cámara, molesta. no text. · **Veo:** Handheld shot. She holds the phone to her ear, frowns and covers her other ear, straining to follow. No dialogue. |
| **B-ROLL 7** · mujer rubia en la cama se masajea detrás de la oreja · va en el BLOQUE 6 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Hasta que una amiga me dijo **que no era culpa mía sino de la poca sangre que le llega al oído.**» · _Función en la ref: el síntoma otra vez mientras se nombra la causa real (intenta abrocharse el pantalón: «…no era culpa mía, sino de mis hormonas») → acá: se masajea detrás de la oreja («…sino de la poca sangre que le llega al oído»). Apertura en 19,8 (zoom)._ | **Nanobanana:** ugc, iphone shot. Plano medio: mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, sentada en el borde de la cama, se masajea detrás de la oreja con los dedos, no mira a cámara, cansada. no text. · **Veo:** Handheld shot. She rubs behind her ear with two fingers and sighs. No dialogue. |
| **B-ROLL 8** · mujer rubia sentada en la cama poniéndose zapatillas · va en el BLOQUE 8 · **■ MISMA PERSONA que el a-roll** | **Oración:** «**Dormía muchísimo mejor, tenía menos ansiedad** y bastante más calma mental.» · _Función en la ref: el beneficio en acción (se sienta en la cama a ponerse zapatillas: «más energía, más motivación») → acá: durmió bien y arranca el día._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, ropa deportiva, sentada en la cama poniéndose zapatillas, sonriente, no mira a cámara, con energía. Dormitorio, luz de mañana. no text. · **Veo:** Handheld shot. She ties her sneakers quickly and stands up, smiling. No dialogue. |
| **B-ROLL 9** · mujer rubia de perfil escuchando el silencio · va en el BLOQUE 9 · **■ MISMA PERSONA que el a-roll** | **Oración:** «**A las pocas semanas ya** lo empecé a notar en el silencio, el pitido estaba más bajo y la molestia por fin empezaba a aflojar.» · _Función en la ref: el resultado en el cuerpo, de perfil (vientre plano) → acá: de perfil, ojos cerrados, escucha el silencio. Apertura en 28,8._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie y de perfil en el living, ojos cerrados, no mira a cámara, serena. Luz de día. no text. · **Veo:** Handheld shot. She closes her eyes and breathes in, a calm smile forming. No dialogue. |
| **B-ROLL 10** · mujer rubia sonriendo a cámara en el living · va en el BLOQUE 9 · **■ MISMA PERSONA que el a-roll** | **Oración:** «A las pocas semanas ya **lo empecé a notar en el silencio,** el pitido estaba más bajo y la molestia por fin empezaba a aflojar.» · _Función en la ref: la satisfacción, sonríe a cámara («lo empecé a ver en el espejo») → acá: igual («lo empecé a notar en el silencio»)._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie junto a la ventana del living, sonriente, mira a cámara, tranquila. Luz de día. no text. · **Veo:** Handheld shot. She smiles softly to the camera and nods slightly. No dialogue. |
| **B-ROLL 11** · mujer rubia leyendo en el sillón, living silencioso · va en el BLOQUE 9 · **■ MISMA PERSONA que el a-roll** | **Oración:** «A las pocas semanas ya lo empecé a notar en el silencio, **el pitido estaba más bajo y la molestia por fin empezaba a aflojar.**» · _Función en la ref: el después, el resultado y la vida que vuelve (cintura fina, se pone el sweater) → acá: lee tranquila en el living en silencio («la molestia por fin empezaba a aflojar»). Zoom en 31,0._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, sentada en el sillón de un living leyendo un libro, no mira a cámara, relajada. Luz suave de tarde. no text. · **Veo:** Handheld shot. She turns a page and looks up with a calm smile. No dialogue. |
| **B-ROLL 12** · mujer rubia apaga el ruido blanco y se acuesta tranquila · va en el BLOQUE 10 · **■ MISMA PERSONA que el a-roll** | **Oración:** «**Hoy, a los 2 meses, pesa cada vez menos,** y todo esto sin cambiar nada más.» · _Función en la ref: la prueba con el objeto que antes fallaba (se ajusta el jean que ahora le sobra: «ya bajé 12 kilos») → acá: ya no necesita el ruido blanco para dormir («hoy, a los 2 meses, pesa cada vez menos»)._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, sentada en la cama de noche, velador prendido, apaga el parlante de ruido blanco y se acuesta, no mira a cámara, serena. no text. · **Veo:** Handheld shot. She switches off the speaker, lies back on the pillow and closes her eyes, calm. No dialogue. |
| **B-ROLL 13** · manos guardando el parlante de ruido blanco en el cajón · va en el BLOQUE 10 | **Oración:** «Hoy, a los 2 meses, pesa cada vez menos, **y todo esto sin cambiar nada más.**» · _Función en la ref: la prueba otra vez, en detalle (muestra la cintura suelta del jean: «…sin hacer dieta») → acá: guarda el parlante que ya no usa («…sin cambiar nada más»)._ | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer guardando un parlante redondo de ruido blanco en el cajón de la mesita de luz y cerrándolo; no mira a cámara, sólo las manos en cuadro. Luz de mañana. no text. · **Veo:** Handheld shot. The hands place the speaker in the drawer and slide it shut. No dialogue. |

---

## H29 · c6 · 6 · "Hace unos meses me hacía la misma pregunta todos los días" · NIVEL PRODUCTO (avatar mujer 45-55, casual, en la cocina con el mate a la vista)

Referencia **b36** · HABLA (60 % en cuadro). · **1 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b36.jpg`_ — b36 @ 2,2 s · Mujer en la cocina hablando a cámara y sosteniendo el frasco del producto (plano 1, 0,0-4,5 s): es nuestro a-roll.

### B-ROLL A GENERAR · 1

| plano | oración | prompts |
|---|---|---|
| **B-ROLL 1** · mujer en el sillón se masajea la oreja por el zumbido · PRODUCTO 1/2 | **Oración:** «Está formulado específicamente **para el zumbido en el oído y trabaja sobre el riego del oído.**» · _Función en la ref: el síntoma para el que está hecho el producto, mientras la voz lo nombra (se abanica por los sofocos en el sillón) → acá: en el sillón se masajea la oreja por el zumbido. OTRA mujer (no la hablante). Corte seco._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años, pelo castaño, blusa blanca, sentada en un sillón del living, ojos cerrados, se masajea alrededor de la oreja con los dedos; no mira a cámara, molesta. no text. · **Veo:** Handheld shot. She rubs around her ear with her fingertips and winces, eyes closed. No dialogue. |

### REUSA DEL BANCO · 1 (no se generan)

| plano | oración y clip del banco |
|---|---|
| **c6-P08** · mujer aliviada se acomoda el pelo tras la oreja | **Oración:** «En las primeras semanas, el pitido empieza a bajar, **la molestia empieza a aflojarse, el zumbido empieza a ceder de a poco.**» · **REUSA** `c4-P09-ESPEJO-DORMITORIO` (no se genera) |

---

## H29 · c7 · 7 · "Me lo recomendó mi amiga, mi cuñada, hasta una desconocida en Facebook" (unboxing) · NIVEL PRODUCTO (avatar mujer 45-55, selfie en su casa con la caja en la mano)

Referencia **b40** · HABLA (42 % en cuadro, resto su voz sobre b-roll). · **24 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b40.jpg`_ — b40 @ 1,7 s · Mujer hablando a cámara en su cocina señalando la caja de Meno (plano 1, 0,0-3,4 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — COCINACAJA

```
ugc, iphone selfie shot. Mujer argentina 46 años, pelo castaño con mechas, suéter beige, sentada a una mesa en una cocina; caja de cartón de Mentra cerrada sobre la mesa; mira a cámara, sonriente. Luz de día. Plano medio corto.
```

### PROMPT DE IMAGEN (Nanobanana) — MESAFRASCO · derivada

```
Sobre «CocinaCaja»: frasco de gotero Mentra en la mano derecha, a la altura del pecho; la caja queda abierta sobre la mesa.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips a generar

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | CocinaCaja | HOOK + DOLOR | **≈8,4 s** habla · 112 fonemas |
| 2 | CocinaCaja | DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 3 | CocinaCaja | PRODUCTO 1/3 | **≈8,4 s** habla · 112 fonemas |
| 4 | CocinaCaja | PRODUCTO 2/3 | **≈8,4 s** habla · 112 fonemas |
| 5 | CocinaCaja | PRODUCTO 3/3 | **≈8,5 s** habla · 113 fonemas |
| 6 | CocinaCaja | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 7 | CocinaCaja | PRUEBA SOCIAL + OFERTA | **≈8,5 s** habla · 113 fonemas |
| 8 | CocinaCaja | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 9 | CocinaCaja | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

| # | oración | bloque completo |
|---|---|---|
| **1** · **≈8,4 s** · HOOK + DOLOR | **Oración:** «**Me lo recomendó mi amiga, me lo recomendó mi cuñada, me lo recomendó hasta una desconocida en un grupo de Facebook. Así que lo pedí.**» | [UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] · Audioline: "Me lo recomendó mi amiga, me lo recomendó mi cuñada, me lo recomendó hasta una desconocida en un grupo de Facebook. Así que lo pedí. **Ojo con esto.**" · Expresiones: tono tranquilo. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada. |
| **2** · **≈8,4 s** · DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO | **Oración:** «**Vamos a abrirlo. Porque mientras uno espera, el pitido se instala, y cada mes cuesta más bajarlo. Bueno, acá está el paquete.**» | [UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] · Audioline: "Vamos a abrirlo. Porque mientras uno espera, el pitido se instala, y cada mes cuesta más bajarlo. Bueno, acá está el paquete. **Pensalo un segundo.**" · Expresiones: tono tranquilo. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada. |
| **3** · **≈8,4 s** · PRODUCTO 1/3 · **MesaFrasco** | **Oración:** «**Llegó bien, sin golpes y sellado. Adentro viene el frasco. Muy lindo, se ve premium. Trae sesenta mililitros, que te duran un mes completo.**» | [UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] · Audioline: "Llegó bien, sin golpes y sellado. Adentro viene el frasco. Muy lindo, se ve premium. Trae sesenta mililitros, que te duran un mes completo. **Te juro.**" · Expresiones: tono tranquilo. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada. |
| **4** · **≈8,4 s** · PRODUCTO 2/3 · **MesaFrasco** | **Oración:** «**Bastante bien. En la etiqueta te muestra todo: oídos, equilibrio, descanso. Acompaña el riego del oído y te ayuda a descansar.**» | [UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] · Audioline: "Bastante bien. En la etiqueta te muestra todo: oídos, equilibrio, descanso. Acompaña el riego del oído y te ayuda a descansar. **Es un punto clave.**" · Expresiones: tono tranquilo. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada. |
| **5** · **≈8,5 s** · PRODUCTO 3/3 · **MesaFrasco** | **Oración:** «**Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, B9, B12, vitamina C y selenio. Sin cafeína ni estimulantes.**» | [UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] · Audioline: "Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, B9, B12, vitamina C y selenio. Sin cafeína ni estimulantes. **Así es.**" · Expresiones: tono tranquilo. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada. |
| **6** · **≈8,4 s** · PRODUCTO + PRUEBA SOCIAL · **MesaFrasco** | **Oración:** «**Son quince gotas debajo de la lengua a la mañana y quince a la noche y listo, así de simple. Lo pedí en la página oficial.**» | [UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] · Audioline: "Son quince gotas debajo de la lengua a la mañana y quince a la noche y listo, así de simple. Lo pedí en la página oficial. **Es importante que lo sepas.**" · Expresiones: tono tranquilo. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada. |
| **7** · **≈8,5 s** · PRUEBA SOCIAL + OFERTA · **MesaFrasco** | **Oración:** «**Tardó unos días en llegarme. Me pasaron el seguimiento y todo. Si seguís esperando que se vaya solo, llegás a las fiestas con el mismo pitido.**» | [UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] · Audioline: "Tardó unos días en llegarme. Me pasaron el seguimiento y todo. Si seguís esperando que se vaya solo, llegás a las fiestas con el mismo pitido. **Posta.**" · Expresiones: tono tranquilo. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada. |
| **8** · **≈8,4 s** · OFERTA 1/2 · **MesaFrasco** | **Oración:** «**Está bueno porque si no notás que baja, tenés 60 días para pedir que te devuelvan todo el dinero. Y lo pedí con el dos por uno y envío gratis.**» | [UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] · Audioline: "Está bueno porque si no notás que baja, tenés 60 días para pedir que te devuelvan todo el dinero. Y lo pedí con el dos por uno y envío gratis." · Expresiones: tono tranquilo. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada. |
| **9** · **≈8,4 s** · OFERTA 2/2 · **MesaFrasco** | **Oración:** «**Ahora a probarlo, en unas semanas les cuento cómo me fue. Les dejo el link donde yo lo conseguí en la página oficial acá abajo.**» | [UGC SELFIE SHOT, FEMALE, 46, ARGENTINIAN.] · Audioline: "Ahora a probarlo, en unas semanas les cuento cómo me fue. Les dejo el link donde yo lo conseguí en la página oficial acá abajo. **Te lo digo en serio.**" · Expresiones: tono tranquilo. · ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada. |

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 15

| plano | oración | prompts |
|---|---|---|
| **B-ROLL 1** · notebook abierta en un grupo de mujeres de una red social · va en el BLOQUE 1 | **Oración:** «Me lo recomendó mi amiga, me lo recomendó mi cuñada, me lo recomendó **hasta una desconocida en un grupo de Facebook.**» · _Función en la ref: de dónde vino la recomendación (pantalla de computadora navegando el grupo de Facebook) → acá: igual, en la notebook de la cocina; sin personas en cuadro, como la ref. El texto de la pantalla se pone en edición._ | **Nanobanana:** ugc, iphone shot. Close-up de la pantalla de una notebook sobre la mesa de la cocina, abierta en un grupo de una red social con publicaciones y fotos de mujeres; sin personas en cuadro. Luz de día. no text. · **Veo:** Handheld shot. The feed on the laptop screen scrolls slowly down. No dialogue. |
| **B-ROLL 2** · POV manos abriendo la caja del frasco · va en el BLOQUE 3 · **■ MISMA PERSONA que el a-roll** · **■ PRODUCTO MENTRA** | **Oración:** «**Llegó bien, sin golpes y sellado.**» · _Función en la ref: el unboxing, el producto llega a la mano (POV abriendo la caja) → acá: igual, con la caja de Mentra._ | **Nanobanana:** ugc, POV: close-up manos de mujer argentina 46 años sentada abriendo la caja de cartón del frasco de gotero Mentra; no mira a cámara, sólo las manos. Mesa de madera de cocina-comedor, luz de día. · **Veo:** Handheld POV. Her hands lift the lid of the cardboard box and open it to reveal the bottle inside. No dialogue. |
| **B-ROLL 3** · POV manos girando el frasco para mostrar el tamaño · va en el BLOQUE 3 · **■ DERIVADA de B-ROLL 2** · **■ PRODUCTO MENTRA** | **Oración:** «**Trae sesenta mililitros, que te duran un mes completo.**» · _Función en la ref: mostrar lo que trae y cuánto dura (cápsulas cayendo sobre la mesa: «trae 60 cápsulas») → acá: gira el frasco entero para mostrar el tamaño (60 ml, dura un mes); cero gotas._ | **Nanobanana:** Sobre «c7-P05-CAJA-ABIERTA»: la caja ya está abierta y las manos sostienen el frasco de gotero Mentra sacado de la caja, a la altura del pecho. · **Veo:** Handheld POV. Her hands slowly turn the bottle to show its size, then set it on the wooden table. No dialogue. |
| **B-ROLL 4** · plano detalle publicitario del frasco · va en el BLOQUE 4 · **■ PRODUCTO MENTRA** | **Oración:** «**En la etiqueta te muestra todo: oídos, equilibrio, descanso.**» · _Función en la ref: la etiqueta en primer plano mientras dice qué muestra (detalle publicitario del frasco) → acá: igual (texto de la etiqueta real, no se pide)._ | **Nanobanana:** ugc, iphone shot. Primer plano publicitario del frasco de gotero Mentra de frente sobre una mesa blanca iluminada, fondo suave desenfocado de cocina; el frasco llena medio cuadro. Luz de estudio cálida. · **Veo:** Macro static shot. The bottle stays still while a soft light slides across its label. No dialogue. |
| **B-ROLL 5** · render 3d de una silueta de mujer con el oído en calma · va en el BLOQUE 4 | **Oración:** «Acompaña el riego del oído **y te ayuda a descansar.**» · _Función en la ref: el cuerpo donde actúa (3d de cuerpo entero con la grasa localizada) → acá: la silueta con el oído en calma («te ayuda a descansar»)._ | **Nanobanana:** Render 3d de una silueta de mujer de frente, semitransparente, con la zona de los oídos iluminada en azul tranquilo y los hombros relajados, fondo oscuro. no text. · **Veo:** Push in. The ear areas glow softly and the silhouette's shoulders relax slightly. No dialogue. |
| **B-ROLL 6** · ráfaga: bananas (vitamina B6) · va en el BLOQUE 5 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, **vitamina B6,** B9, B12, vitamina C y selenio.» · _Función en la ref: la lista de activos, cada uno con su fuente natural (banana, garbanzos y pollo = B6) → acá: B6 = bananas._ | **Nanobanana:** ugc, iphone shot. Close-up de dos bananas maduras sobre una mesada de cocina, de frente, luz de día. no text. · **Veo:** Handheld shot. The bananas stay still while the light shifts slightly. No dialogue. |
| **B-ROLL 7** · ráfaga: lentejas en cuenco (vitamina B9) · va en el BLOQUE 5 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, **B9,** B12, vitamina C y selenio.» · _Función en la ref: igual, un activo y su fuente (tubérculos de maca) → acá: B9 = lentejas._ | **Nanobanana:** ugc, iphone shot. Close-up de un cuenco de cerámica lleno de lentejas crudas sobre una mesa de madera clara, de arriba, luz de día. no text. · **Veo:** Handheld shot. A hand drags a spoon through the lentils. No dialogue. |
| **B-ROLL 8** · ráfaga: huevos en un cuenco (vitamina B12) · va en el BLOQUE 5 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, B9, **B12,** vitamina C y selenio.» · _Función en la ref: igual (maní cayendo en un cuenco) → acá: B12 = huevos._ | **Nanobanana:** ugc, iphone shot. Close-up de huevos marrones dentro de un cuenco de cerámica sobre una mesa de cocina, de frente, luz de día. no text. · **Veo:** Handheld shot. A hand sets one more egg gently into the bowl. No dialogue. |
| **B-ROLL 9** · ráfaga: naranja y nueces de Brasil (vitamina C y selenio) · va en el BLOQUE 5 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, B9, B12, **vitamina C y selenio.**» · _Función en la ref: igual (hongos reishi) → acá: C y selenio = naranja y nueces de Brasil._ | **Nanobanana:** ugc, iphone shot. Close-up de una naranja partida al medio junto a nueces de Brasil sobre una tabla de cocina, de frente, luz de día. no text. · **Veo:** Handheld shot. The cut orange glistens while the light shifts slightly. No dialogue. |
| **B-ROLL 10** · render 3d del frasco girando · va en el BLOQUE 5 · **■ PRODUCTO MENTRA** | **Oración:** «**Sin cafeína ni estimulantes.**» · _Función en la ref: el producto girando mientras dice lo que no tiene («sin estimulantes agresivos») → acá: «sin cafeína ni estimulantes»._ | **Nanobanana:** Render 3d publicitario del frasco de gotero Mentra girando sobre una superficie reflectante, fondo degradé oscuro con luz suave; el frasco llena medio cuadro. · **Veo:** Push in. The bottle rotates slowly, light gliding over its glass. No dialogue. |
| **B-ROLL 11** · mujer desayunando con el frasco junto a la taza · va en el BLOQUE 6 · **■ MISMA PERSONA que el a-roll** · **■ PRODUCTO MENTRA** | **Oración:** «**Son quince gotas debajo de la lengua a la mañana y quince a la noche** y listo, así de simple.» · _Función en la ref: el momento del día en que se toma (desayuna: «una cápsula por día con el desayuno») → acá: desayuna con el frasco junto a la taza («a la mañana»). Pipeta NO entra a la boca: las gotas, si se muestran, van con el 3D sublingual del banco._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 46 años sentada a la mesa de la cocina, desayuna con una taza de café, frasco de gotero Mentra junto a la taza, no mira a cámara, tranquila. Luz de día. · **Veo:** Handheld shot. She sips her coffee calmly and sets the cup down beside the bottle. No dialogue. |
| **B-ROLL 12** · frasco con el gotero afuera sobre la mesa, de arriba · va en el BLOQUE 6 · **■ PRODUCTO MENTRA** | **Oración:** «**Lo pedí en la página oficial.**» · _Función en la ref: el producto en uso, en detalle, mientras dice dónde lo compró (cápsulas cayendo del frasco: «lo pedí en la tienda oficial») → acá: el frasco con el gotero afuera, sin gotas cayendo._ | **Nanobanana:** ugc, iphone shot. Plano cenital del frasco de gotero Mentra sobre una mesa de madera con el gotero afuera, apoyado en un plato blanco, líquido rosa; el frasco llena medio cuadro. Luz de día. · **Veo:** Handheld shot. The bottle stays still while soft daylight shifts across the table. No dialogue. |
| **B-ROLL 13** · caja y frasco sobre la mesa iluminada del comedor · va en el BLOQUE 7 · **■ PRODUCTO MENTRA** | **Oración:** «**Me pasaron el seguimiento y todo.**» · _Función en la ref: el pedido completo sobre la mesa mientras cuenta el envío (caja y frasco presentados: «me pasaron el seguimiento y todo») → acá: igual._ | **Nanobanana:** ugc, iphone shot. Close-up de la caja de cartón del frasco de gotero Mentra y el frasco al lado, sobre la mesa de madera de un comedor con ventanal; el frasco llena medio cuadro. Luz de día. · **Veo:** Handheld shot. Daylight shifts slowly across the box and the bottle, which stay still. No dialogue. |
| **B-ROLL 14** · dos frascos y caja sobre un podio (2x1) · va en el BLOQUE 8 · **■ PRODUCTO MENTRA** | **Oración:** «**Y lo pedí con el dos por uno y envío gratis.**» · _Función en la ref: la oferta hecha pack (render del pack sobre podio, en la ref morado) → acá: dos frascos + caja = el dos por uno; el 2x1 y el envío gratis se cuentan en edición con cartel, no se piden acá._ | **Nanobanana:** Close-up, render publicitario de dos frascos de gotero Mentra y su caja de cartón sobre un podio de piedra clara, fondo liso suave, luz de estudio; los frascos llenan medio cuadro. · **Veo:** Handheld shot. A soft light sweeps slowly across the two bottles on the pedestal. No dialogue. |
| **B-ROLL 15** · mujer a la mesa con el frasco y un vaso de agua, por probarlo · va en el BLOQUE 9 · **■ MISMA PERSONA que el a-roll** · **■ PRODUCTO MENTRA** | **Oración:** «**Ahora a probarlo, en unas semanas les cuento cómo me fue.**» · _Función en la ref: la primera toma (se toma una cápsula con un vaso de agua: «ahora a probarlo») → acá: agarra el frasco por primera vez, con el vaso de agua al lado; la pipeta NO entra a la boca._ | **Nanobanana:** ugc, iphone shot. Mujer argentina 46 años, suéter beige, sentada a la mesa de la cocina, sostiene el frasco de gotero Mentra y lo mira sonriente, vaso de agua al lado, no mira a cámara, entusiasmada. Luz de día. · **Veo:** Handheld shot. She picks up the bottle, looks at it with a smile and reaches for the glass of water. No dialogue. |

### REUSA DEL BANCO · 3 (no se generan)

| plano | oración y clip del banco |
|---|---|
| **c7-P10** · render 3d de la circulación que llega al oído | **Oración:** «En la etiqueta te muestra todo: oídos, **equilibrio, descanso. Acompaña el riego** del oído y te ayuda a descansar.» · **REUSA** `c2-P09-OIDO-CIRCULACION` (no se genera) |
| **c7-P11** · render 3d de la cóclea con ondas rojas que se calman | **Oración:** «Acompaña el riego **del oído y te ayuda a** descansar.» · **REUSA** `c6-P06-RENDER-OIDO-NERVIOS` (no se genera) |
| **c7-P15** · ráfaga: hojas de ginkgo | **Oración:** «Acá te muestra lo que tiene adentro: melisa, **ginkgo,** vitamina B6, B9, B12, vitamina C y selenio.» · **REUSA** `otros/varios/r75-h19-ad5_camera-drifting-over-ginkgo-leaves.mp4` (no se genera) |

