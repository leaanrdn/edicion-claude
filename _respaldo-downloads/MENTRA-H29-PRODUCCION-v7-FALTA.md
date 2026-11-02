# MENTRA — H29 · lo que falta generar (v7)

La **v4 filtrada**: sólo lo que todavía hay que generar de las 7 piezas de H29. Los prompts son los de la v4 (sólo cambia la apertura de cámara).

> Gemelo del PDF `MENTRA-H29-PRODUCCION-v7-FALTA.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué es** — La v4 sin lo que ya está generado. Cada pieza: lo que ya está (✅), lo que se reusa del banco (no se genera) y lo que hay que generar.

**Cámara** — Apertura de cámara del prompt de video según las reglas del 29/31-10: «Handheld shot.» en persona/producto, «Push in.» en 3D; «Macro static shot.» y «Handheld POV.» quedan.

**Endcard** — Siempre RECICLADA (placa Mentra ya hecha): no se genera.

**Oración** — v7: cada clip lleva la ORACIÓN del guión donde entra, con las palabras que cubre en **azul** (naranja = Nanobanana, morado = Veo). Las palabras exactas se calculan por la posición del plano en la referencia: son aproximadas; la oración y la sección son seguras.

## QUÉ FALTA GENERAR · POR PIEZA

| pieza | ya está | reusa del banco / de otro video | a generar |
|---|---|---|---|
| H29 · c1 | ✅ a-roll 12/13 · b-roll 10 de 11 | **P17** → REUSA `sublingual/3d/r70-ad5_pink-drops-soaking-under-tongue.mp4` | **1 bloque** |
| H29 · c2 | ✅ a-roll 11/11 · b-roll 1 de 19 | **P20** → REUSA `sublingual/3d/Pink_drop_sinking_into_vessels_202608260010_2.mp4` · **P12** → REUSA `c7-P14-MELISA` · **P27** → REUSA `c1-P08-DOS-FRASCOS-VENTANA` · **P29** → REUSA `c4-P07-FRASCO-FLORERO` · **P10** → REUSA `alivio/3d/ajeno-h29_red-wave-fading-to-blue.mp4` _(nuevo)_ | **13 b-roll** |
| H29 · c3 | ✅ a-roll 8/8 · b-roll 0 de 20 | **P21** → REUSA `otros/varios/r66-c3_red-wave-thickens-slowly.mp4` · **P08** → REUSA `oido/circulacion/Vasos_pálidos_llenándose_lentamente_202608081556.mp4` _(nuevo)_ · **P20** → REUSA `oido/circulacion/r64-c7_vaso-se-abre.mp4` _(nuevo)_ | **17 b-roll** |
| H29 · c4 | ✅ a-roll 8/8 · b-roll 4 de 5 | **P11** → REUSA `c1-P08-DOS-FRASCOS-VENTANA` | **nada** (todo ✅) |
| H29 · c5 | ✅ a-roll 0/11 · b-roll 0 de 13 | — | **11 bloques + 13 b-roll** |
| H29 · c6 | ✅ a-roll 7/7 · b-roll 2 de 4 | **P08** → REUSA `c4-P09-ESPEJO-DORMITORIO` | **1 b-roll** |
| H29 · c7 | ✅ a-roll 0/9 · b-roll 2 de 20 (incluye P14, P29 de ad7) | **P10** → REUSA `c2-P09-OIDO-CIRCULACION` · **P11** → REUSA `c6-P06-RENDER-OIDO-NERVIOS` · **P15** → REUSA `otros/varios/r75-h19-ad5_camera-drifting-over-ginkgo-leaves.mp4` _(nuevo)_ | **9 bloques + 15 b-roll** |
| **TOTAL** |  | **14** reusos | **80** clips |

v6 = la v5 + avatar a adjuntar en Flow en cada bloque a-roll faltante cuyo avatar ya se usó (c1 OFERTA 3/3: H29-AVATAR-c1-ComedorDosEnvases.png en Downloads; c5 y c7 todavía no tienen avatar: llevan el prompt de su imagen madre). v5 = la v4 SIN lo que ya está generado (Leandro 01-11). Los prompts van como en la v4; lo único que cambia es la apertura de cámara del prompt de video (31-10): la apertura de cámara fija pasa a «Handheld shot.» y la de empuje lento a «Push in.». ✅ = clip identificado en Downloads/H29 (28-10). REUSA = no se genera; ruta del banco BANCO CLIPS MENTRA LABS (reuso máx. 1/3 por video, primeros 9 s siempre con b-roll propio). Reusos «(nuevo)» elegidos el 01-11 por título/descripción del índice; si alguno no sirve al verlo, se genera con el prompt de la v4.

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

### AVATAR A ADJUNTAR EN FLOW · ComedorDosEnvases (la misma mujer de c1, ya usada)

_imagen: `C:/Users/user/Downloads/H29-AVATAR-c1-ComedorDosEnvases.png`_ — avatar a adjuntar en Flow · archivo: C:\Users\user\Downloads\H29-AVATAR-c1-ComedorDosEnvases.png (cuadro 0 limpio del a-roll ya generado de c1; adjuntarlo como imagen del bloque OFERTA 3/3)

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

### B-ROLL A GENERAR · 13

| plano | oración | prompts |
|---|---|---|
| **B-ROLL 1** · POV manos abren la caja del frasco · SEMILLA DE CONSECUENCIA + PRODUCTO · **■ MISMA PERSONA que el a-roll** · **■ PRODUCTO MENTRA** | **Oración:** «**Porque mientras uno espera, el pitido se** instala, y cada mes cuesta más bajarlo.» | **Nanobanana:** ugc, POV: close-up manos de mujer argentina 45 años sentada abriendo la caja de cartón del frasco de gotero Mentra sobre la mesa; no mira a cámara, sólo las manos. Comedor, luz de día. · **Veo:** Handheld POV. Her hands lift the flaps of the cardboard box and open it slowly. No dialogue. · _b37 plano 2 · 4,1-7,2 s · pantalla completa · VIDEO. Manos abriendo la caja (en la ref, caja morada). Termina en disolvencia a 7,2 s._ |
| **B-ROLL 2** · el frasco sobre la mesa del comedor · PRODUCTO 1/4 · **■ PRODUCTO MENTRA** | **Oración:** «**Adentro viene el frasco, muy** lindo, se ve premium.» | **Nanobanana:** Close-up del frasco de gotero Mentra de pie sobre la mesa de un comedor, luz de día, fondo desenfocado con heladera plateada; el frasco llena medio cuadro. · **Veo:** Handheld shot. Soft daylight shifts slowly across the glass of the bottle. No dialogue. · _b37 plano 4 · 10,3-12,1 s · pantalla completa · VIDEO. Toma de producto (en la ref, frasco violeta)._ |
| **B-ROLL 3** · frasco recostado con el gotero afuera · PRODUCTO 1/4 · **■ PRODUCTO MENTRA** | **Oración:** «**Adentro viene el frasco, muy lindo, se ve premium.**» | **Nanobanana:** Close-up del frasco de gotero Mentra recostado sobre una mesa de madera clara, el gotero afuera con líquido rosa en la punta; el frasco llena medio cuadro, luz de día. · **Veo:** Handheld shot. The pink liquid glistens at the dropper tip while the bottle stays still. No dialogue. · _b37 plano 6 · 14,0-16,1 s · pantalla completa · VIDEO. En la ref el frasco recostado deja caer cápsulas; acá sin cápsulas ni gotas cayendo._ |
| **B-ROLL 4** · fila de cajas del frasco en una estantería · PRODUCTO 2/4 · **■ PRODUCTO MENTRA** | **Oración:** «**En la etiqueta te muestra** todo: oídos, equilibrio, descanso.» | **Nanobanana:** Primer plano frontal de una estantería iluminada de una tienda con una fila de cajas de cartón del frasco de gotero Mentra apiladas, fondo desenfocado; las cajas llenan el cuadro. · **Veo:** Handheld shot. Soft shop light flickers slightly along the row of boxes. No dialogue. · _b37 plano 8 · 18,7-21,6 s · pantalla completa · VIDEO. En la ref, fila de cajas moradas en estantería de tienda._ |
| **B-ROLL 5** · ráfaga: hojas de ginkgo en un cuenco · PRODUCTO 3/4 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, **ginkgo,** vitamina B6, B9, B12, vitamina C y selenio.» | **Nanobanana:** Hojas reales de ginkgo amarillo-verdosas cayendo dentro de un cuenco de cerámica blanca sobre una mesa, plano cenital, luz natural. no text. · **Veo:** Handheld shot. Ginkgo leaves fall into the ceramic bowl one by one. No dialogue. · _b37 plano 13 · 27,9-28,9 s · pantalla completa · VIDEO. Ráfaga (<1 s); en la ref, maníes cayendo en un tazón. 2.º del texto: ginkgo._ |
| **B-ROLL 6** · ráfaga: manos pelan una banana (B6) · PRODUCTO 3/4 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, **vitamina B6,** B9, B12, vitamina C y selenio.» | **Nanobanana:** ugc, POV: close-up manos de mujer argentina 45 años de pie pelando una banana madura; no mira a cámara, sólo las manos. Cocina, luz de día. no text. · **Veo:** Handheld POV. Her hands peel back the banana skin slowly. No dialogue. · _b37 plano 14 · 28,9-29,7 s · pantalla completa · VIDEO. Ráfaga (<1 s); igual que la ref (POV mano pelando banana). 3.º del texto: vitamina B6._ |
| **B-ROLL 7** · ráfaga: legumbres (B9) · PRODUCTO 3/4 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, **B9,** B12, vitamina C y selenio.» | **Nanobanana:** Lentejas y garbanzos crudos en montoncitos sobre una mesa de madera rústica, luz natural, plano cenital. no text. · **Veo:** Handheld shot. A few lentils roll gently across the rustic wooden table. No dialogue. · _b37 plano 15 · 29,7-30,5 s · pantalla completa · VIDEO. Ráfaga (<1 s); en la ref, almendras y semillas sobre madera. 4.º del texto: B9._ |
| **B-ROLL 8** · ráfaga: huevos (B12) · PRODUCTO 3/4 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, B9, **B12,** vitamina C y selenio.» | **Nanobanana:** Primer plano de dos huevos marrones enteros sobre una tabla de madera rústica, luz natural lateral, fondo de cocina desenfocado. no text. · **Veo:** Handheld shot. One egg rolls slightly and settles against the other. No dialogue. · _b37 plano 16 · 30,5-31,0 s · pantalla completa · VIDEO. Ráfaga (<1 s); en la ref, raíces de maca sobre superficie rústica. 5.º del texto: B12._ |
| **B-ROLL 9** · ráfaga: naranja y nueces de Brasil (C y selenio) · PRODUCTO 3/4 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, B9, B12, **vitamina C y selenio.**» | **Nanobanana:** Una naranja cortada por la mitad y nueces de Brasil sobre una tabla de madera, luz natural, plano cenital. no text. · **Veo:** Handheld shot. A drop of juice slides down the orange half. No dialogue. · _b37 plano 17 · 31,0-31,6 s · pantalla completa · VIDEO. Ráfaga (<1 s); en la ref es foto (hongo reishi) con zoom: zoom en edición. 6.º y 7.º del texto: vitamina C y selenio._ |
| **B-ROLL 10** · manos desenroscan el frasco · PRODUCTO 4/4 · **■ PRODUCTO MENTRA** | **Oración:** «Son quince **gotas debajo de la** lengua a la mañana y quince a la noche y listo, así de simple.» | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie desenroscando la tapa del frasco de gotero Mentra en una cocina; no mira a cámara, sólo las manos en cuadro; el frasco llena medio cuadro. · **Veo:** Handheld shot. Her hands twist off the cap of the bottle and lift the dropper slightly. No dialogue. · _b37 plano 19 · 33,2-34,1 s · pantalla completa · VIDEO. En la ref, persona sacando una cápsula del frasco. Boca fuera de cuadro, gotero sin ir a la boca._ |
| **B-ROLL 11** · POV manos con el frasco en el desayuno · PRODUCTO 4/4 · **■ MISMA PERSONA que el a-roll** · **■ PRODUCTO MENTRA** | **Oración:** «Son quince gotas debajo de la lengua a la mañana y **quince a la noche** y listo, así de simple.» | **Nanobanana:** ugc, POV: close-up manos de mujer argentina 45 años sentada sosteniendo el frasco de gotero Mentra junto a una taza de té y una tostada; no mira a cámara, sólo las manos. Mesa del desayuno, luz de mañana. · **Veo:** Handheld POV. Her hands set the bottle down beside the cup and tostada. No dialogue. · _b37 plano 21 · 34,9-35,9 s · pantalla completa · VIDEO. POV manos como la ref (manos con una palta cortada, 'desayuno y listo'); la palta se omite: queda en la ráfaga de ingredientes sólo lo del texto._ |
| **B-ROLL 12** · caja y frasco junto a lavanda con destellos · PRUEBA SOCIAL · **■ PRODUCTO MENTRA** | **Oración:** «Lo pedí en la página **oficial. Tardó unos días en llegarme, me pasaron el seguimiento y todo.**» | **Nanobanana:** Primer plano de la caja de cartón y el frasco de gotero Mentra sobre una mesa blanca junto a ramitas de lavanda, destellos de luz suaves, fondo claro desenfocado. · **Veo:** Handheld shot. Soft sparkles of light drift over the box, the bottle and the lavender. No dialogue. · _b37 plano 24 · 39,0-43,5 s · pantalla completa · VIDEO. Entra con disolvencia en 39,0. Clip de 4,5 s: se corta en edición._ |
| **B-ROLL 13** · frasco recostado sobre el paquete de envío · PRUEBA SOCIAL · **■ PRODUCTO MENTRA** | **Oración:** «Tardó unos **días en llegarme, me pasaron el seguimiento y todo.**» | **Nanobanana:** Close-up del frasco de gotero Mentra recostado sobre un paquete de envío de cartón, el gotero al lado con líquido rosa; el frasco llena medio cuadro, luz de día. · **Veo:** Handheld shot. The bottle stays still while the pink liquid glistens at the dropper tip. No dialogue. · _b37 plano 25 · 43,5-45,2 s · pantalla completa · VIDEO. En la ref, frasco recostado derramando cápsulas; acá sin cápsulas ni gotas cayendo. Disolvencia en 45,5 al a-roll._ |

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

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b24-P02-DESPERTADOR.jpg`_ — **B-ROLL 2** · manos apagando el despertador · b24 @ 3,4 s (2,7-4,1 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b24-P03-POV-TECHO.jpg`_ — **B-ROLL 3** · POV desde la cama mirando el techo · b24 @ 4,8 s (4,1-5,5 s)

### B-ROLL A GENERAR · 17

| plano | oración | prompts |
|---|---|---|
| **B-ROLL 1** · mujer acostada despierta, mano al oído · HOOK + DOLOR · **■ MISMA PERSONA que el a-roll** | **Oración:** «**Durante años me levanté con el pitido en el oído y me dije** lo mismo.» | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, acostada de costado en la cama, mano junto al oído, no mira a cámara, cansada. Dormitorio, luz suave de mañana. no text. · **Veo:** Handheld shot. She shifts on the pillow and touches her ear, eyes tired. No dialogue. · _b24 plano 1 · 0,0-2,7 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En edición: rótulo de 2 líneas centrado (y≈0,41 y y≈0,56, 1,1-2,8 s) con el texto del cliente (ANTES / AHORA según el beat)._ |
| **B-ROLL 2** · manos apagando el despertador · HOOK + DOLOR | **Oración:** «Durante años me levanté con el pitido en el oído y me dije **lo mismo. Habré dormido mal.**» | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer sentada apagando un despertador sobre la mesita de luz, junto a un vaso de agua; no mira a cámara, sólo las manos en cuadro. Luz de mañana. no text. · **Veo:** Handheld shot. A hand reaches in, switches off the alarm clock and rests on the nightstand. No dialogue. · _b24 plano 2 · 2,7-4,1 s · pantalla completa · VIDEO. En la ref es una mano con comida; acá = la escena equivalente de «habré dormido mal»._ |
| **B-ROLL 3** · POV desde la cama mirando el techo · HOOK + DOLOR | **Oración:** «**Ayer dormí poco, por eso** me zumba.» | **Nanobanana:** ugc, POV desde la cama, plano abierto: se ve el techo del dormitorio y la persiana entreabierta, una mano sobre la sábana arrugada. Luz gris de mañana, almohada hundida. no text. · **Veo:** Handheld POV. The view drifts slightly toward the blinds while the hand tightens on the sheet. No dialogue. · _b24 plano 3 · 4,1-5,5 s · pantalla completa · VIDEO. En la ref cuchara con sal; acá = «ayer dormí poco». Corte a nuestro a-roll en 5,5._ |
| **B-ROLL 4** · manos acomodando la almohada · DOLOR 1/4 | **Oración:** «Hoy me voy **a acostar más temprano. Dormir poco no tiene** que ser necesariamente la causa.» | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie acomodando la almohada y alisando el acolchado de una cama, dormitorio ordenado; no mira a cámara, sólo las manos en cuadro. Luz cálida de tarde. no text. · **Veo:** Handheld shot. The hands plump the pillow and smooth the quilt. No dialogue. · _b24 plano 5 · 6,7-8,7 s · pantalla completa · VIDEO. En la ref manos cortando pepino; acá = «hoy me voy a acostar más temprano»._ |
| **B-ROLL 5** · POV sentada en el borde de la cama · DOLOR 1/4 | **Oración:** «Dormir poco no tiene **que ser necesariamente la causa.**» | **Nanobanana:** ugc, POV, plano abierto, de una mujer sentada en el borde de la cama: manos sobre los muslos, pies descalzos en la alfombra, mirando hacia abajo. Dormitorio, luz de día. no text. · **Veo:** Handheld POV. The hands press on the knees, a tired sigh makes the frame sink slightly. No dialogue. · _b24 plano 6 · 8,7-10,8 s · pantalla completa · VIDEO. En la ref cuchara removiendo sal; acá = «dormir poco no tiene que ser la causa». Apertura (transición) en 8,7._ |
| **B-ROLL 6** · mujer en bata frente al espejo del baño · DOLOR 2/4 · **■ MISMA PERSONA que el a-roll** | **Oración:** «De madrugada sube el cortisol y le llega menos sangre **al oído. Por eso aparece el pitido al despertarte.**» | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, en bata de baño, de pie en el baño frente al espejo, mano junto al oído, no mira a cámara, preocupada. Luz de mañana. no text. · **Veo:** Handheld shot. She studies herself in the mirror and presses her fingers near the ear. No dialogue. · _b24 plano 10 · 16,1-18,1 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref se aplica crema; acá = «por eso aparece el pitido al despertarte»._ |
| **B-ROLL 7** · cafetera goteando café · DOLOR 3/4 | **Oración:** «Tampoco es solo **el café. La causa puede estar relacionada con** lo que pasa por adentro.» | **Nanobanana:** ugc, iphone shot. Close-up de una cafetera de filtro goteando café en la jarra, sobre la mesada de una cocina, sin personas en cuadro. Luz de tarde, tono cálido. no text. · **Veo:** Handheld shot. Coffee drips steadily into the glass pot as steam rises. No dialogue. · _b24 plano 11 · 18,1-19,7 s · pantalla completa · VIDEO. En la ref se sirve agua; acá = «voy a tomar menos café antes de dormir»._ |
| **B-ROLL 8** · mujer durmiendo con la lámpara encendida · DOLOR 3/4 · **■ MISMA PERSONA que el a-roll** | **Oración:** «La causa puede estar relacionada con **lo que pasa por** adentro.» | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, acostada en la cama durmiendo, ojos cerrados, no mira a cámara, cansada. Lámpara de mesita encendida, luz cálida en la cara. no text. · **Veo:** Handheld shot. Her chest rises slowly while the lamp glows. No dialogue. · _b24 plano 12 · 19,7-21,0 s · pantalla completa · en la ref es FOTO (medio dudoso: manda la medición): igual VIDEO, zoom en edición. = MISMA MUJER DEL A-ROLL._ |
| **B-ROLL 9** · manos tomando una taza junto a un vaso de agua · DOLOR 3/4 | **Oración:** «La causa puede estar relacionada con lo que pasa por **adentro.**» | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer agarrando una taza de café junto a un vaso de agua sobre la mesa del comedor; no mira a cámara, sólo las manos en cuadro. Luz de día. no text. · **Veo:** Handheld shot. The hand slides the cup away from the glass of water. No dialogue. · _b24 plano 13 · 21,0-23,1 s · pantalla completa · VIDEO. En la ref botella de agua; acá = «tampoco es solo el café»._ |
| **B-ROLL 10** · render 3d de glóbulos rojos hacia el oído · DOLOR 4/4 | **Oración:** «Tener el cortisol alto de noche puede hacer que le llegue menos sangre al oído, independientemente de **lo que tomes. Supongo que es la edad y** hay que aceptarlo.» | **Nanobanana:** Render 3d: pocos glóbulos rojos circulan lentamente por un capilar fino hacia el oído interno, con partículas doradas de cortisol alrededor; fondo oscuro azulado. no text. · **Veo:** Push in. Render 3d: red blood cells drift slowly through the capillary while golden particles swirl around them. No dialogue. · _b24 plano 15 · 25,8-28,0 s · pantalla completa · VIDEO. Render 3d de la ref (glóbulos y partículas doradas) → mismo estilo hacia el oído; «cortisol alto de noche, menos sangre al oído»._ |
| **B-ROLL 11** · mujer de pie en la cocina con una taza · DOLOR 4/4 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Supongo que es la edad y **hay que aceptarlo.**» | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, de pie en la cocina sosteniendo una taza con ambas manos, no mira a cámara, resignada. Luz de día. no text. · **Veo:** Handheld shot. She lifts the cup, hesitates and lowers it again. No dialogue. · _b24 plano 16 · 28,0-30,0 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref hace ejercicio; acá = «independientemente de lo que tomes»._ |
| **B-ROLL 12** · manos sirviendo té de una tetera · DOLOR 4/4 | **Oración:** «Supongo que es la **edad y hay que aceptarlo.**» | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer sirviendo té de una tetera de vidrio en una taza sobre la mesa de la cocina; no mira a cámara, sólo las manos en cuadro. Luz de día. no text. · **Veo:** Handheld shot. Tea pours into the cup and steam curls upward. No dialogue. · _b24 plano 18 · 30,9-32,3 s · pantalla completa · VIDEO. En la ref ensalada; acá = «de lo que tomes»._ |
| **B-ROLL 13** · mujer resignada en el sillón · DOLOR 4/4 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Tener el cortisol alto de noche puede hacer que le llegue menos sangre al oído, independientemente de lo que **tomes. Supongo que es la edad y hay que aceptarlo.**» | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, recostada en el sillón del living, se incorpora con esfuerzo, no mira a cámara, resignada. Luz de tarde. no text. · **Veo:** Handheld shot. She pushes herself up from the couch with a heavy sigh. No dialogue. · _b24 plano 19 · 32,3-35,3 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. «Supongo que es la edad y hay que aceptarlo»._ |
| **B-ROLL 14** · mujer en el borde de la cama tapándose el oído · DOLOR + SEMILLA DE CONSECUENCIA · **■ MISMA PERSONA que el a-roll** | **Oración:** «Y mientras tanto el pitido se **instala, y cada mes cuesta más bajarlo.**» | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, sentada en el borde de la cama, se tapa el oído con la mano, no mira a cámara, angustiada. Luz de día. no text. · **Veo:** Handheld shot. She presses her hand over her ear and lowers her head. No dialogue. · _b24 plano 22 · 39,1-40,6 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref se agarra el abdomen; acá = «el pitido se instala»._ |
| **B-ROLL 15** · mujer despertando tranquila y estirándose · PRODUCTO · **■ MISMA PERSONA que el a-roll** | **Oración:** «El pitido al despertarme pesa **cada vez menos. Quince** gotas a la mañana y quince a la noche.» | **Nanobanana:** ugc, iphone shot. Mujer argentina 47 años, pelo castaño oscuro con canas sutiles, acostada en la cama estirándose al despertar, sonriente, no mira a cámara, tranquila. Luz de ventana, dormitorio. no text. · **Veo:** Handheld shot. She stretches her arms, smiles and relaxes into the pillow. No dialogue. · _b24 plano 23 · 40,6-42,4 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. «Me levanto diferente»._ |
| **B-ROLL 16** · frasco Mentra en toma de estudio · PRODUCTO · **■ PRODUCTO MENTRA** | **Oración:** «Quince gotas a la mañana y quince a la **noche. Sin cafeína ni estimulantes.**» | **Nanobanana:** ugc, iphone shot. Close-up del frasco de gotero Mentra apoyado sobre fondo oscuro con luz lateral suave, de frente, el frasco llena medio cuadro. · **Veo:** Macro static shot. Soft light slides across the bottle while it stays still. No dialogue. · _b24 plano 25 · 44,1-46,7 s · pantalla completa · VIDEO. Toma de estudio del frasco morado Meno → frasco Mentra. «Quince gotas a la mañana y quince a la noche»._ |
| **B-ROLL 17** · manos mostrando la caja del frasco · PRODUCTO · **■ PRODUCTO MENTRA** | **Oración:** «Quince gotas a la mañana y quince **a la noche. Sin cafeína ni estimulantes.**» | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer sosteniendo la caja de cartón del frasco de gotero Mentra, girándola de frente; no mira a cámara, sólo las manos en cuadro. Mesa de madera. · **Veo:** Handheld POV. The hands tilt the box toward the camera and turn it slowly. No dialogue. · _b24 plano 26 · 46,7-49,1 s · pantalla completa · VIDEO. Caja de Meno → caja de cartón del frasco Mentra (sin describir diseño). «Sin cafeína ni estimulantes»._ |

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

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b41-P02-BORDE-CAMA-SONRIENTE.jpg`_ — **B-ROLL 2** · mujer rubia sentada en la cama, descansada · b41 @ 3,9 s (2,8-5 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b41-P03-FRENTE-OIDOS-TAPADOS.jpg`_ — **B-ROLL 3** · mujer rubia de frente tapándose los oídos · b41 @ 6,8 s (5-8,6 s)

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
| **B-ROLL 1** · mujer rubia de perfil con la mano en el oído · va en el BLOQUE 1 · **■ MISMA PERSONA que el a-roll** | **Oración:** «**Logré bajar el pitido en el oído en solo dos meses y por fin** vuelvo a dormir de corrido.» | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie y de perfil junto a la ventana del dormitorio, mano en el oído, no mira a cámara, cansada. no text. · **Veo:** Handheld shot. She stands in profile and presses her fingers against her ear, tired. No dialogue. · _b41 plano 1 · 0,0-2,8 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref muestra la panza de perfil; acá = el «antes» (pitido)._ |
| **B-ROLL 2** · mujer rubia sentada en la cama, descansada · va en el BLOQUE 1 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Logré bajar el pitido en el oído en solo dos meses y por fin **vuelvo a dormir de corrido.**» | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, sentada en el borde de la cama, estira los brazos, sonriente, no mira a cámara, tranquila. Dormitorio, luz de mañana. no text. · **Veo:** Handheld shot. She stretches her arms, smiles and exhales, rested. No dialogue. · _b41 plano 2 · 2,8-5,0 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref se pone un sweater; acá = «por fin vuelvo a dormir de corrido». Zoom (transición) en 2,8 y 4,9._ |
| **B-ROLL 3** · mujer rubia de frente tapándose los oídos · va en el BLOQUE 2 · **■ MISMA PERSONA que el a-roll** | **Oración:** «A partir de los 40 empecé **a escuchar el zumbido muchísimo más fuerte, sobre todo de noche.**» | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie y de frente en el dormitorio, se tapa ambos oídos con las manos, no mira a cámara, agobiada. no text. · **Veo:** Handheld shot. She presses both hands over her ears and squeezes her eyes shut. No dialogue. · _b41 plano 3 · 5,0-8,6 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref intenta cerrar el jean; acá = «el zumbido más fuerte, sobre todo de noche». Corte a nuestro a-roll en 8,6._ |
| **B-ROLL 4** · POV mesita de luz con ruido blanco y un pote · va en el BLOQUE 3 | **Oración:** «Dormía con ruido blanco y hasta tomaba ginkgo de **farmacia, pero este pitido en el oído no se** me iba con nada.» | **Nanobanana:** ugc, iphone shot. Close-up POV: parlante redondo de ruido blanco apoyado sobre una mesita de luz, una mano lo enciende, junto a un pote de cápsulas sin marca y una lámpara de mimbre. Luz tenue. no text. · **Veo:** Handheld POV. The hand sets the speaker down beside the tub of capsules. No dialogue. · _b41 plano 5 · 9,7-11,7 s · pantalla completa · VIDEO. En la ref POV preparando tostadas; acá = «dormía con ruido blanco y hasta tomaba ginkgo de farmacia» (pote = competencia, sin marca). Zoom en 9,7._ |
| **B-ROLL 5** · selfie en espejo de cuerpo entero, mano en el oído · va en el BLOQUE 3 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Dormía con ruido blanco y hasta tomaba ginkgo de farmacia, pero este pitido en el oído no se **me iba con nada.**» | **Nanobanana:** ugc, iphone shot, selfie mirror shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie frente a un espejo de cuerpo entero, mano en el oído, no mira a cámara, cansada. no text. · **Veo:** Handheld shot. She studies her reflection and touches her ear, defeated. No dialogue. · _b41 plano 6 · 11,7-14,1 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref muestra el abdomen con top celeste; acá = «este pitido no se me iba con nada». Zoom en 11,7._ |
| **B-ROLL 6** · mujer rubia de perfil frotándose las sienes · va en el BLOQUE 4 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Ya no seguía las charlas y me sentía de **mal humor todo el tiempo. Mi cuerpo simplemente dejó de responder.**» | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie y de perfil frente al ropero, se frota las sienes, no mira a cámara, molesta. Dormitorio de día. no text. · **Veo:** Handheld shot. She rubs her temples and shakes her head, irritated. No dialogue. · _b41 plano 7 · 14,1-16,7 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref panza de perfil; acá = «ya no seguía las charlas y estaba de mal humor». Corte a nuestro a-roll en 16,7._ |
| **B-ROLL 7** · mujer rubia con la mano en el pecho, aliviada · va en el BLOQUE 6 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Hasta que una amiga me dijo que no **era culpa mía sino de la poca sangre que le llega** al oído.» | **Nanobanana:** ugc, iphone shot. Plano medio: mujer argentina 45 años, rubia lisa con corte bob, top deportivo negro, de pie en el dormitorio, mano en el pecho, no mira a cámara, aliviada. Luz de día. no text. · **Veo:** Handheld shot. She lets out a long breath, hand on her chest, relieved. No dialogue. · _b41 plano 9 · 19,8-21,8 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref se abrocha un pantalón; acá = «no era culpa mía». Apertura en 19,8 (zoom)._ |
| **B-ROLL 8** · mujer rubia durmiendo serena de costado · va en el BLOQUE 8 · **■ MISMA PERSONA que el a-roll** | **Oración:** «Dormía **muchísimo mejor, tenía menos ansiedad y bastante más** calma mental.» | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, acostada de costado en la cama durmiendo, ojos cerrados, no mira a cámara, serena. Dormitorio con lámpara de mimbre apagada. no text. · **Veo:** Handheld shot. Her breathing is slow and steady as the morning light grows. No dialogue. · _b41 plano 11 · 25,0-27,4 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref se pone zapatillas; acá = «dormía muchísimo mejor». Corte a nuestro a-roll en 27,4._ |
| **B-ROLL 9** · mujer rubia de perfil escuchando el silencio · va en el BLOQUE 9 · **■ MISMA PERSONA que el a-roll** | **Oración:** «A las pocas semanas **ya lo empecé a notar** en el silencio, el pitido estaba más bajo y la molestia por fin empezaba a aflojar.» | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie y de perfil en el living, ojos cerrados, no mira a cámara, serena. Luz de día. no text. · **Veo:** Handheld shot. She closes her eyes and breathes in, a calm smile forming. No dialogue. · _b41 plano 13 · 28,8-29,8 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL, ropa azul como la ref. En la ref muestra el vientre plano; acá = «lo empecé a notar en el silencio». Apertura en 28,8._ |
| **B-ROLL 10** · mujer rubia sonriendo a cámara en el living · va en el BLOQUE 9 · **■ MISMA PERSONA que el a-roll** | **Oración:** «A las pocas semanas ya lo empecé a notar **en el silencio, el pitido estaba más bajo** y la molestia por fin empezaba a aflojar.» | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie junto a la ventana del living, sonriente, mira a cámara, tranquila. Luz de día. no text. · **Veo:** Handheld shot. She smiles softly to the camera and nods slightly. No dialogue. · _b41 plano 14 · 29,8-31,0 s · pantalla completa · en la ref es FOTO (medición): igual VIDEO, zoom en edición. = MISMA MUJER DEL A-ROLL. «El pitido estaba más bajo»._ |
| **B-ROLL 11** · mujer rubia leyendo en el sillón, living silencioso · va en el BLOQUE 9 · **■ MISMA PERSONA que el a-roll** | **Oración:** «A las pocas semanas ya lo empecé a notar en el silencio, el pitido estaba más bajo **y la molestia por fin empezaba a aflojar.**» | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, sentada en el sillón de un living leyendo un libro, no mira a cámara, relajada. Luz suave de tarde. no text. · **Veo:** Handheld shot. She turns a page and looks up with a calm smile. No dialogue. · _b41 plano 15 · 31,0-34,0 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref se pone un sweater; acá = el «después»: «la molestia por fin empezaba a aflojar». Zoom en 31,0._ |
| **B-ROLL 12** · mujer rubia con una taza mirando por la ventana · va en el BLOQUE 10 · **■ MISMA PERSONA que el a-roll** | **Oración:** «**Así que si vos también querés bajar el pitido en** el oído tenés que probar estas gotas sí o sí.» | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, rubia lisa con corte bob, remera deportiva azul, de pie en la cocina con una taza de té, mirando por la ventana, no mira a cámara, tranquila. Luz de día. no text. · **Veo:** Handheld shot. She sips from the cup and gazes out the window, at ease. No dialogue. · _b41 plano 16 · 34,0-35,4 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref se ajusta el jean; acá = «hoy, a los 2 meses, pesa cada vez menos»._ |
| **B-ROLL 13** · manos abriendo las cortinas del dormitorio · va en el BLOQUE 10 | **Oración:** «**Así que si vos también querés** bajar el pitido en el oído tenés que probar estas gotas sí o sí.» | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie abriendo las cortinas de un dormitorio por la mañana, luz entrando; no mira a cámara, sólo las manos en cuadro. no text. · **Veo:** Handheld shot. The hands draw the curtains open and sunlight floods in. No dialogue. · _b41 plano 17 · 35,4-36,7 s · pantalla completa · VIDEO. En la ref muestra la cintura suelta; acá = «todo esto sin cambiar nada más». Corte a nuestro a-roll (oferta) en 36,7._ |

---

## H29 · c6 · 6 · "Hace unos meses me hacía la misma pregunta todos los días" · NIVEL PRODUCTO (avatar mujer 45-55, casual, en la cocina con el mate a la vista)

Referencia **b36** · HABLA (60 % en cuadro). · **1 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h29/b36.jpg`_ — b36 @ 2,2 s · Mujer en la cocina hablando a cámara y sosteniendo el frasco del producto (plano 1, 0,0-4,5 s): es nuestro a-roll.

### B-ROLL A GENERAR · 1

| plano | oración | prompts |
|---|---|---|
| **B-ROLL 1** · mujer en el sillón se tapa el oído por el zumbido · PRODUCTO 1/2 | **Oración:** «**Está formulado específicamente para el zumbido en el oído y** trabaja sobre el riego del oído.» | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años, pelo canoso, blusa blanca, sentada en un sillón, ojos cerrados, se tapa el oído con la mano; no mira a cámara, molesta. no text. · **Veo:** Handheld shot. She covers her ear with her palm and winces, eyes closed. No dialogue. · _b36 plano 4 · 10,7-13,3 s · pantalla completa · VIDEO. En la ref se abanica con sofocos en el sillón; acá el zumbido. OTRA mujer (no la hablante). Corte seco._ |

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
| **B-ROLL 1** · celular con un grupo de Facebook de mujeres que recomiendan · va en el BLOQUE 1 | **Oración:** «Me lo recomendó mi amiga, me lo recomendó mi cuñada, me lo recomendó hasta una desconocida **en un grupo de Facebook. Así que lo pedí.**» | **Nanobanana:** ugc, iphone shot. Close-up de pantalla de celular con un grupo de Facebook, mensajes de mujeres recomendando, sostenido por una mano en una cocina; sin cara en cuadro. Luz de día. no text. · **Veo:** Handheld shot. A thumb scrolls slowly through the group feed on the phone. No dialogue. · _b40 plano 2 · 3,4-5,3 s · pantalla completa · VIDEO. En la ref es una pantalla de computadora navegando Facebook; acá celular. El texto de la pantalla se pone en edición._ |
| **B-ROLL 2** · POV manos abriendo la caja del frasco · va en el BLOQUE 3 · **■ MISMA PERSONA que el a-roll** · **■ PRODUCTO MENTRA** | **Oración:** «**Llegó bien,** sin golpes y sellado.» | **Nanobanana:** ugc, POV: close-up manos de mujer argentina 46 años sentada abriendo la caja de cartón del frasco de gotero Mentra; no mira a cámara, sólo las manos. Mesa de madera de cocina-comedor, luz de día. · **Veo:** Handheld POV. Her hands lift the lid of the cardboard box and open it to reveal the bottle inside. No dialogue. · _b40 plano 5 · 9,2-12,6 s · pantalla completa · VIDEO. POV de manos abriendo la caja (en la ref morada). Mismas manos de la MISMA MUJER DEL A-ROLL (suéter beige)._ |
| **B-ROLL 3** · POV manos girando el frasco para mostrar el tamaño · va en el BLOQUE 3 · **■ DERIVADA de B-ROLL 2** · **■ PRODUCTO MENTRA** | **Oración:** «Adentro viene el **frasco. Muy lindo, se ve premium. Trae sesenta mililitros, que** te duran un mes completo.» | **Nanobanana:** Sobre «c7-P05-CAJA-ABIERTA»: la caja ya está abierta y las manos sostienen el frasco de gotero Mentra sacado de la caja, a la altura del pecho. · **Veo:** Handheld POV. Her hands slowly turn the bottle to show its size, then set it on the wooden table. No dialogue. · _b40 plano 7 · 15,1-17,6 s · pantalla completa · VIDEO. En la ref caen cápsulas del frasco sobre la mesa; acá no cae nada (cero gotas): se muestra el frasco entero (60 ml, dura un mes)._ |
| **B-ROLL 4** · plano detalle publicitario del frasco · va en el BLOQUE 4 · **■ PRODUCTO MENTRA** | **Oración:** «**Bastante bien. En la etiqueta te muestra todo: oídos,** equilibrio, descanso.» | **Nanobanana:** ugc, iphone shot. Primer plano publicitario del frasco de gotero Mentra de frente sobre una mesa blanca iluminada, fondo suave desenfocado de cocina; el frasco llena medio cuadro. Luz de estudio cálida. · **Veo:** Macro static shot. The bottle stays still while a soft light slides across its label. No dialogue. · _b40 plano 9 · 19,3-22,8 s · pantalla completa · VIDEO. Detalle de la etiqueta de frente (texto de la etiqueta real, no se pide)._ |
| **B-ROLL 5** · render 3d de una silueta de mujer con el oído en calma · va en el BLOQUE 4 | **Oración:** «Acompaña el riego del oído y te ayuda a **descansar.**» | **Nanobanana:** Render 3d de una silueta de mujer de frente, semitransparente, con la zona de los oídos iluminada en azul tranquilo y los hombros relajados, fondo oscuro. no text. · **Veo:** Push in. The ear areas glow softly and the silhouette's shoulders relax slightly. No dialogue. · _b40 plano 12 · 25,8-27,2 s · pantalla completa · VIDEO. En la ref es render 3d de cuerpo completo de frente mostrando grasa; acá el cuerpo que descansa («te ayuda a descansar»)._ |
| **B-ROLL 6** · ráfaga: bananas (vitamina B6) · va en el BLOQUE 5 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, **vitamina B6,** B9, B12, vitamina C y selenio.» | **Nanobanana:** ugc, iphone shot. Close-up de dos bananas maduras sobre una mesada de cocina, de frente, luz de día. no text. · **Veo:** Handheld shot. The bananas stay still while the light shifts slightly. No dialogue. · _b40 plano 16 · 29,2-29,7 s · pantalla completa · VIDEO. Ráfaga: B6 como alimento real (en la ref banana, garbanzos y pollo)._ |
| **B-ROLL 7** · ráfaga: lentejas en cuenco (vitamina B9) · va en el BLOQUE 5 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, **B9,** B12, vitamina C y selenio.» | **Nanobanana:** ugc, iphone shot. Close-up de un cuenco de cerámica lleno de lentejas crudas sobre una mesa de madera clara, de arriba, luz de día. no text. · **Veo:** Handheld shot. A hand drags a spoon through the lentils. No dialogue. · _b40 plano 17 · 29,7-30,2 s · pantalla completa · VIDEO. Ráfaga: B9 como alimento real (en la ref, tubérculos de maca)._ |
| **B-ROLL 8** · ráfaga: huevos en un cuenco (vitamina B12) · va en el BLOQUE 5 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, B9, **B12,** vitamina C y selenio.» | **Nanobanana:** ugc, iphone shot. Close-up de huevos marrones dentro de un cuenco de cerámica sobre una mesa de cocina, de frente, luz de día. no text. · **Veo:** Handheld shot. A hand sets one more egg gently into the bowl. No dialogue. · _b40 plano 18 · 30,2-30,7 s · pantalla completa · VIDEO. Ráfaga: B12 como alimento real (en la ref, maní cayendo en un cuenco)._ |
| **B-ROLL 9** · ráfaga: naranja y nueces de Brasil (vitamina C y selenio) · va en el BLOQUE 5 | **Oración:** «Acá te muestra lo que tiene adentro: melisa, ginkgo, vitamina B6, B9, B12, **vitamina C y selenio.**» | **Nanobanana:** ugc, iphone shot. Close-up de una naranja partida al medio junto a nueces de Brasil sobre una tabla de cocina, de frente, luz de día. no text. · **Veo:** Handheld shot. The cut orange glistens while the light shifts slightly. No dialogue. · _b40 plano 19 · 30,7-31,2 s · pantalla completa · VIDEO. Ráfaga: C y selenio como alimento real (en la ref, hongos reishi)._ |
| **B-ROLL 10** · render 3d del frasco girando · va en el BLOQUE 5 · **■ PRODUCTO MENTRA** | **Oración:** «Sin cafeína ni **estimulantes.**» | **Nanobanana:** Render 3d publicitario del frasco de gotero Mentra girando sobre una superficie reflectante, fondo degradé oscuro con luz suave; el frasco llena medio cuadro. · **Veo:** Push in. The bottle rotates slowly, light gliding over its glass. No dialogue. · _b40 plano 20 · 31,2-32,8 s · pantalla completa · VIDEO. Animación 3D del frasco rotando («sin cafeína ni estimulantes»)._ |
| **B-ROLL 11** · mujer desayunando con el frasco junto a la taza · va en el BLOQUE 6 · **■ MISMA PERSONA que el a-roll** · **■ PRODUCTO MENTRA** | **Oración:** «Son quince gotas **debajo de la lengua a la mañana y quince a la** noche y listo, así de simple.» | **Nanobanana:** ugc, iphone shot. Mujer argentina 46 años sentada a la mesa de la cocina, desayuna con una taza de café, frasco de gotero Mentra junto a la taza, no mira a cámara, tranquila. Luz de día. · **Veo:** Handheld shot. She sips her coffee calmly and sets the cup down beside the bottle. No dialogue. · _b40 plano 21 · 32,8-34,6 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL (suéter beige). En la ref come tortilla y ensalada; acá desayuna (a la mañana). Pipeta NO entra a la boca: las gotas, si se muestran, van con el 3D sublingual del banco._ |
| **B-ROLL 12** · frasco con el gotero afuera sobre la mesa, de arriba · va en el BLOQUE 6 · **■ PRODUCTO MENTRA** | **Oración:** «**Lo pedí en la página oficial.**» | **Nanobanana:** ugc, iphone shot. Plano cenital del frasco de gotero Mentra sobre una mesa de madera con el gotero afuera, apoyado en un plato blanco, líquido rosa; el frasco llena medio cuadro. Luz de día. · **Veo:** Handheld shot. The bottle stays still while soft daylight shifts across the table. No dialogue. · _b40 plano 23 · 36,1-38,9 s · pantalla completa · VIDEO. En la ref caen cápsulas del frasco invertido («lo pedí en la tienda oficial»); acá el frasco con el gotero afuera, sin gotas cayendo._ |
| **B-ROLL 13** · caja y frasco sobre la mesa iluminada del comedor · va en el BLOQUE 7 · **■ PRODUCTO MENTRA** | **Oración:** «Si seguís esperando **que se vaya solo, llegás a las fiestas con** el mismo pitido.» | **Nanobanana:** ugc, iphone shot. Close-up de la caja de cartón del frasco de gotero Mentra y el frasco al lado, sobre la mesa de madera de un comedor con ventanal; el frasco llena medio cuadro. Luz de día. · **Veo:** Handheld shot. Daylight shifts slowly across the box and the bottle, which stay still. No dialogue. · _b40 plano 25 · 41,5-43,7 s · pantalla completa · VIDEO. Caja y frasco presentados sobre una mesa iluminada («me pasaron el seguimiento y todo»)._ |
| **B-ROLL 14** · dos frascos y caja sobre un podio (2x1) · va en el BLOQUE 8 · **■ PRODUCTO MENTRA** | **Oración:** «Y **lo pedí con el dos por uno y** envío gratis.» | **Nanobanana:** Close-up, render publicitario de dos frascos de gotero Mentra y su caja de cartón sobre un podio de piedra clara, fondo liso suave, luz de estudio; los frascos llenan medio cuadro. · **Veo:** Handheld shot. A soft light sweeps slowly across the two bottles on the pedestal. No dialogue. · _b40 plano 27 · 49,0-51,2 s · pantalla completa · VIDEO. Render del pack sobre podio (en la ref, morado); el 2x1 y el envío gratis se cuentan en edición con cartel, no se piden acá._ |
| **B-ROLL 15** · mujer tranquila con un vaso de agua y el frasco en la mesa · va en el BLOQUE 9 · **■ PRODUCTO MENTRA** | **Oración:** «**Ahora a probarlo, en unas semanas les cuento cómo** me fue.» | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer sentada a la mesa sosteniendo un vaso de agua, frasco de gotero Mentra sobre la mesa, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Luz de día. · **Veo:** Handheld shot. She lifts the glass of water slowly, glancing at the bottle on the table. No dialogue. · _b40 plano 28 · 51,2-53,7 s · pantalla completa · VIDEO. = MISMA MUJER DEL A-ROLL. En la ref se toma una cápsula con agua; acá el vaso de agua y el frasco (la pipeta NO entra a la boca)._ |

### REUSA DEL BANCO · 3 (no se generan)

| plano | oración y clip del banco |
|---|---|
| **c7-P10** · render 3d de la circulación que llega al oído | **Oración:** «En la etiqueta te muestra todo: oídos, **equilibrio, descanso. Acompaña el riego** del oído y te ayuda a descansar.» · **REUSA** `c2-P09-OIDO-CIRCULACION` (no se genera) |
| **c7-P11** · render 3d de la cóclea con ondas rojas que se calman | **Oración:** «Acompaña el riego **del oído y te ayuda a** descansar.» · **REUSA** `c6-P06-RENDER-OIDO-NERVIOS` (no se genera) |
| **c7-P15** · ráfaga: hojas de ginkgo | **Oración:** «Acá te muestra lo que tiene adentro: melisa, **ginkgo,** vitamina B6, B9, B12, vitamina C y selenio.» · **REUSA** `otros/varios/r75-h19-ad5_camera-drifting-over-ginkgo-leaves.mp4` (no se genera) |

