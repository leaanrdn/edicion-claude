# MENTRA — H72 · réplicas de Lean · doc de producción

Las **7 piezas** de H72: réplicas de los winners de «Videos de Lean» (Gonza, PR01 · PR03 · PR05 · PR07 · PR09 · PR11 · PR13), de OTRAS marcas, con el **texto del cliente verbatim**.

> Gemelo del PDF `MENTRA-H72-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — De cada referencia: el orden de los planos, su estilo (VO lifestyle, entrevista, voz en off cinematográfica, médico con micrófono, médica con placas de pregunta, médica con pizarra, presentador con testimonios), encuadre, cortes y música. El CONTENIDO de cada plano es lo que dice nuestro guión ahí; su producto pasa a **frasco de gotero Mentra**.

**Voz** — c1 (narradora Marcela, 52) y c3 (narrador aparte; Elsa, 63, sólo aparece en los planos) son **voz en off** sobre b-roll mudo. c2: señora de 62 y entrevistador de 40, **los dos en cuadro** con su propia voz. c4 (Dr. Sergio, 55), c5 (Dra. Carolina, 36), c6 (Dra. Mercedes, 48) y c7 (Ricardo, 54, con 4 testimonios: Norma 57, Osvaldo 68, Teresa 61, Rubén 65) HABLAN a cámara.

**Carteles, cards y rótulos** — Los carteles (placas «3x2 · envío gratis…», carteles de hook, placas de pregunta de c5, «+5.000», cuotas, sello de garantía) van en **edición**, con el texto del cliente verbatim. Cards ya generadas (c7, TikTok y placas) en `Downloads/H72-LEAN/cards-c7-PR13/`; la captura de garantía de c3 la arma Claude. Llevan texto en el prompt sólo lo que es parte de la escena: pizarras de c6 y el despertador «03:15» y el cartel a mano de c5.

**Cuánto se genera** — 43 bloques de 8 s y 111 clips de b-roll; del banco entran 3 clips casi idénticos (c4-P02, c4-P04, c5-P63).

## LAS 7 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| H72 · c1 | PR01 | UGC lifestyle con voz en off | 0 bloques + 28 clips |
| H72 · c2 | PR03 | Entrevista en la calle | 9 bloques + 0 clips |
| H72 · c3 | PR05 | Voz en off cinematográfica | 0 bloques + 33 clips |
| H72 · c4 | PR07 | Médico con micrófono | 7 bloques + 7 clips |
| H72 · c5 | PR09 | Médica a cámara | 8 bloques + 12 clips |
| H72 · c6 | PR11 | Médica + pizarrón | 8 bloques + 4 clips |
| H72 · c7 | PR13 | Disculpa + varios testimonios | 11 bloques + 27 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## H72 · c1 · 1 · de PR01 — La peor compra del año · NIVEL PRODUCTO (UGC lifestyle con voz en off)

Referencia **PR01** · Producto. · **28 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR01.jpg`_ — PR01 @ 0,7 s · close-up manos de persona muestra una máscara negra de la marca Soovera sobre un fondo neutro (plano 1 de 25).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR01-P02-SERIA-CON-FRASCO.jpg`_ — **B-ROLL 2** · mujer seria mira el frasco · PR01 @ 2,2 s (1,4-3 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR01-P03-SONRIE-CON-FRASCO.jpg`_ — **B-ROLL 3** · mujer sonríe con el frasco · PR01 @ 4,55 s (3-6,1 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR01-P04-RESIGNADA-SILLON.jpg`_ — **B-ROLL 4** · resignada bajo la manta en el sillón · PR01 @ 7,2 s (6,1-8,3 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR01-endcard.jpg`_ — **B-ROLL 28** · placa final de oferta · PR01 @ 48,1 s (44,3-49,1 s)

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 161 palabras · ≈ 50-62 s · termina en «Tocá el link de acá abajo.»

```
Mentra fue la peor compra que hice el año pasado. ¿Por qué? Porque el zumbido en el oído casi desapareció.

Durante años me dijeron que me tenía que acostumbrar, y yo ya me había resignado.

Hasta que probé Mentra, que es un tratamiento natural para bajar el zumbido en el oído. Y resulta que el zumbido en el oído se puede revertir.

A las dos semanas ya dormía de corrido, y al mes me había aflojado muchísimo. Así que este fin de año me quedo hasta el brindis.

Y no soy la única. Más de cinco mil personas en Argentina ya lo usan para bajarlo. Así que no te tenés que acostumbrar.

Si seguís esperando, esta noche te vas a acostar con el mismo pitido. Hasta hoy está el tres por dos, así que pagás dos y llevás tres meses de tratamiento.

Además tenés envío gratis, tres cuotas sin interés y sesenta días de garantía. Tocá el link de acá abajo.
```

**Al bajar el audio:** tiene que durar ≈ 50-62 s y terminar en «Tocá el link de acá abajo.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 28

**B-ROLL 1 · manos sostienen el frasco Mentra · HOOK · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, POV: close-up manos de mujer sosteniendo un frasco de gotero Mentra en el living, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Handheld POV. The hand tilts the Mentra bottle slightly toward the camera. No dialogue.
```

**B-ROLL 2 · mujer seria mira el frasco · HOOK · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de mujer argentina 52 años, pelo castaño, buzo azul, sentada en el sillón del living, mira el frasco de gotero Mentra en sus manos, no mira a cámara, tranquila, gesto serio, el frasco llena medio cuadro.
```
Veo:
```
Handheld shot. She studies the Mentra bottle in her hands with a serious face. No dialogue.
```

**B-ROLL 3 · mujer sonríe con el frasco · HOOK · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de mujer argentina 52 años, pelo castaño, buzo azul marino, sentada en el sillón del living, sostiene el frasco de gotero Mentra, mira a cámara, sonriente y aliviada, el frasco llena medio cuadro.
```
Veo:
```
Handheld shot. She smiles softly and lifts the Mentra bottle slightly toward the camera. No dialogue.
```

**B-ROLL 4 · resignada bajo la manta en el sillón · PRODUCTO 1/3 · ■ MISMO ESPACIO: vuelve en B-ROLL 7, B-ROLL 12, B-ROLL 14**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, buzo rosa, acostada de costado bajo una manta, en el living, sillón gris y persianas blancas, ojos cerrados, no mira a cámara, resignada. no text.
```
Veo:
```
Handheld shot. She lies still under the blanket, then lets out a tired sigh. No dialogue.
```

**B-ROLL 5 · consultorio, la médica le habla · PRODUCTO 1/3**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, de espaldas sentada frente a una médica con guardapolvo blanco en el consultorio; la médica habla y la paciente no mira a cámara, resignada. no text.
```
Veo:
```
Handheld shot. The doctor speaks calmly and shrugs while the patient listens from behind. No dialogue.
```

**B-ROLL 6 · prueba cápsulas que no hacen nada · PRODUCTO 1/3**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, buzo rosa, de pie en la cocina, sostiene un blíster de cápsulas todavía cerrado y lo mira con duda; no mira a cámara, resignada. no text.
```
Veo:
```
Handheld shot. She pops a capsule from the blister and looks at it doubtfully. No dialogue.
```

**B-ROLL 7 · mira por la ventana de la cocina · PRODUCTO 1/3 · ■ MISMO ESPACIO que B-ROLL 4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, buzo rosa, sentada de perfil frente a una taza sin tocar, en el living, sillón gris y persianas blancas, mira por la ventana, no mira a cámara, resignada. no text.
```
Veo:
```
Handheld shot. She stares ahead and slowly lowers her head. No dialogue.
```

**B-ROLL 8 · sostiene el frasco, empieza Mentra · PRODUCTO 2/3 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 22**

Nanobanana:
```
ugc, iphone shot. Close-up de mujer argentina 52 años, pelo castaño, buzo rosa, sentada en el living, sillón gris con manta blanca, sostiene el frasco de gotero Mentra boca cerrada, mira a cámara, tranquila, el frasco llena medio cuadro.
```
Veo:
```
Handheld shot. She raises the Mentra bottle toward the camera and nods. No dialogue.
```

**B-ROLL 9 · frasco sobre el mueble · PRODUCTO 2/3 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Frasco de gotero Mentra apoyado sobre la madera de un mueble junto a un almohadón floreado, plano detalle, el frasco llena medio cuadro, nadie en cuadro.
```
Veo:
```
Macro static shot. Soft light moves slowly across the Mentra bottle. No dialogue.
```

**B-ROLL 10 · 3D sublingual: gotas al tejido bajo la lengua · PRODUCTO 2/3**

Nanobanana:
```
Render 3d: corte de la lengua con el tejido de abajo absorbiendo gotas rosas hacia vasos finos que se iluminan, color rosa suave, fondo oscuro, no text.
```
Veo:
```
Push in. Pink drops sink into the tissue under the tongue and the thin vessels glow. No dialogue.
```

**B-ROLL 11 · 3D oído interno con zumbido · PRODUCTO 2/3**

Nanobanana:
```
Render 3d: oído interno en corte translúcido, la cóclea en espiral con ondas de zumbido rojas que vibran sobre su superficie, fondo oscuro, no text.
```
Veo:
```
Push in. Red pulses vibrate across the cochlea. No dialogue.
```

**B-ROLL 12 · antes: sillón con manta, mano en la oreja · PRODUCTO 3/3 · ■ MISMO ESPACIO que B-ROLL 4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, buzo rosa, sentada con una manta sobre las piernas y la mano en la oreja, en el living, sillón gris y persianas blancas, no mira a cámara, agobiada. no text.
```
Veo:
```
Handheld shot. She rubs her ear and closes her eyes. No dialogue.
```

**B-ROLL 13 · duerme de corrido de noche · PRODUCTO 3/3 · A las dos semanas ya dormía de corrido**, y al mes me había aflojado muchísimo.**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, con pijama claro, acostada de costado y dormida en la cama de noche con la luz tenue de un velador, no mira a cámara, tranquila. no text.
```
Veo:
```
Handheld shot. She breathes slowly, asleep, as the blanket rises and falls. No dialogue.
```

**B-ROLL 14 · sillón tranquila con una taza · PRODUCTO 3/3 · A las dos semanas ya dormía de corrido, y **al mes me había aflojado muchísimo**. · ■ MISMO ESPACIO que B-ROLL 4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, buzo gris, sentada con una taza de té y un libro abierto en las piernas, en el living, sillón gris y persianas blancas, no mira a cámara, serena. no text.
```
Veo:
```
Handheld shot. She lifts the cup and takes a calm sip. No dialogue.
```

**B-ROLL 15 · después: poniendo la mesa y riéndose · PRODUCTO 3/3**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, blusa azul marino, de pie en el comedor con un plato en la mano junto a la mesa, de perfil, no mira a cámara, entusiasmada y riéndose. no text.
```
Veo:
```
Handheld shot. She sets the plate on the table and laughs. No dialogue.
```

**B-ROLL 16 · brinda en la mesa de fin de año · PRODUCTO 3/3 · Así que este fin de año **me quedo hasta el brindis**.**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, blusa azul marino, sentada a la mesa de fin de año en el comedor con una copa en la mano y la familia desenfocada, mira a cámara, sonriente. no text.
```
Veo:
```
Handheld shot. She raises the glass in a toast and laughs. No dialogue.
```

**B-ROLL 17 · otra usuaria con el frasco · PRUEBA SOCIAL + OFERTA · Y **no soy la única**. · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de mujer argentina 63 años, pelo castaño claro, cárdigan verde, de pie en su cocina con el frasco de gotero Mentra en la mano, mira a cámara, sonriente, el frasco llena medio cuadro.
```
Veo:
```
Handheld shot. She smiles and shows the Mentra bottle to the camera. No dialogue.
```

**B-ROLL 18 · de pie, manos en los oídos · PRUEBA SOCIAL + OFERTA · Así que **no te tenés que acostumbrar**.**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, blusa azul marino, de pie en el living con las dos manos a los lados de la cabeza, mira a cámara, resignada. no text.
```
Veo:
```
Handheld shot. She lowers her hands from her ears and shakes her head no. No dialogue.
```

**B-ROLL 19 · 3D nervio auditivo se calma · PRUEBA SOCIAL + OFERTA**

Nanobanana:
```
Render 3d: nervio auditivo amarillo que sale de la cóclea rosada, con ondas rojas agitadas que recorren todo el nervio hacia el cerebro, fondo oscuro, no text.
```
Veo:
```
Push in. The red pulses fade into calm blue along the nerve. No dialogue.
```

**B-ROLL 20 · 3D flujo verde llega al oído · PRUEBA SOCIAL + OFERTA**

Nanobanana:
```
Render 3d: cabeza de perfil en corte translúcido con flujo de sangre verde luminosa que llega al oído por arterias finas, fondo oscuro, no text.
```
Veo:
```
Push in. Green light flows through the thin arteries toward the ear. No dialogue.
```

**B-ROLL 21 · de noche con la mano en la oreja · OFERTA 1/2 · Si seguís esperando, **esta noche te vas a acostar con el mismo pitido**.**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, con pijama claro, acostada de costado en la cama de noche con la luz de un velador y la mano en la oreja, no mira a cámara, angustiada. no text.
```
Veo:
```
Handheld shot. She presses her hand against her ear and winces. No dialogue.
```

**B-ROLL 22 · recostada, alivio · OFERTA 1/2 · ■ MISMO ESPACIO que B-ROLL 8**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, buzo rosa, recostada en el living, sillón gris con manta blanca, con la mano detrás de la cabeza y los ojos cerrados, no mira a cámara, aliviada. no text.
```
Veo:
```
Handheld shot. She exhales and relaxes her shoulders with a faint smile. No dialogue.
```

**B-ROLL 23 · cabeza atrás, ojos cerrados · OFERTA 1/2 · Hasta hoy está el tres por dos, así que **pagás dos y llevás tres meses de tratamiento**. · ■ MISMO ESPACIO: vuelve en B-ROLL 27**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años, pelo castaño, buzo gris, sentada en el living, sillón gris y cuadros con edificios en la pared, con la cabeza hacia atrás y los ojos cerrados, no mira a cámara, aliviada. no text.
```
Veo:
```
Handheld shot. She breathes out slowly with a relieved smile. No dialogue.
```

**B-ROLL 24 · sonríe mostrando el frasco · OFERTA 1/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de mujer argentina 52 años, pelo castaño, blusa azul marino, de pie en la cocina con el frasco de gotero Mentra frente al pecho, mira a cámara, sonriente, el frasco llena medio cuadro.
```
Veo:
```
Handheld shot. She smiles and shows the Mentra bottle to the camera. No dialogue.
```

**B-ROLL 25 · tres frascos sobre la mesa · OFERTA 1/2 · Hasta hoy está el tres por dos, así que **pagás dos y llevás tres meses** de tratamiento. · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Dos frascos de gotero Mentra alineados sobre la mesa de la cocina y una mano de mujer que sostiene el tercero; plano cenital, sólo la mano en cuadro, no mira a cámara.
```
Veo:
```
Handheld POV. A hand places the third Mentra bottle beside the other two. No dialogue.
```

**B-ROLL 26 · manos muestran el frasco · OFERTA 2/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, POV: close-up manos de mujer abriendo la tapa de un frasco de gotero Mentra sobre la mesa del comedor, caja de cartón abierta a un costado; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Handheld POV. The hands unscrew the dropper cap of the Mentra bottle and lift it toward the camera. No dialogue.
```

**B-ROLL 27 · sonríe con el frasco, garantía · OFERTA 2/2 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 23**

Nanobanana:
```
ugc, iphone shot. Plano medio de mujer argentina 52 años, pelo castaño, buzo gris, sentada en el living, sillón gris y cuadros con edificios en la pared, con el frasco Mentra entre las dos manos, mira a cámara, sonriente.
```
Veo:
```
Handheld shot. She nods warmly and holds the Mentra bottle toward the camera. No dialogue.
```

**B-ROLL 28 · placa final de oferta · OFERTA 2/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

---

## H72 · c2 · 2 · de PR03 — Entrevista callejera con micrófono · NIVEL PRODUCTO (Entrevista en la calle)

Referencia **PR03** · Producto. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR03.jpg`_ — PR03 @ 1,9 s · persona full · de pie · perfil · no mira a cámara · hombre (plano 1 de 41).

### PROMPT DE IMAGEN (Nanobanana) — SENORA

```
ugc, iphone shot. Mujer argentina 62 años, pelo castaño claro, anteojos de sol, campera azul, cartera cruzada, de pie en galería techada con plantas junto a un hombre argentino 40 años con micrófono; no mira a cámara, sonriente. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — SENORAFRASCO · derivada

```
Sobre «Senora»: frasco de gotero Mentra en su mano libre, a la altura del pecho; el entrevistador sin cambios.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Senora | HOOK | **≈8,8 s** habla · 117 fonemas |
| 2 | Senora | HOOK + DOLOR | **≈8,7 s** habla · 116 fonemas |
| 3 | Senora | DOLOR | **≈8,5 s** habla · 113 fonemas |
| 4 | Senora | PRODUCTO 1/2 | **≈8,9 s** habla · 119 fonemas |
| 5 | Senora | PRODUCTO 2/2 | **≈8,4 s** habla · 112 fonemas |
| 6 | Senora | PRUEBA SOCIAL 1/2 | **≈8,6 s** habla · 115 fonemas |
| 7 | Senora | PRUEBA SOCIAL 2/2 | **≈8,4 s** habla · 112 fonemas |
| 8 | Senora | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 9 | Senora | OFERTA 2/2 | **≈8,5 s** habla · 113 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,8 s · HOOK**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "VO: A ver si entendí. ¿Usaste estas gotas cuatro semanas y me estás diciendo que el zumbido en el oído se te fue? **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,7 s · HOOK + DOLOR**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "A: Ah, sí. / VO: ¿Y cómo era antes? / A: Mirá, hacía años que me decían que me tenía que acostumbrar, que era la edad. **Es una de esas cosas que conviene saber. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,5 s · DOLOR**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "En la mesa del domingo me sentaba en la punta con el pitido, y al final me quedaba callada. **Y te lo digo con conocimiento de causa. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,9 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "VO: ¿Y qué es? / A: Es Mentra, un tratamiento natural para bajar el zumbido en el oído. **Es algo que casi nadie te explica. Eso es lo que quiero que entiendas. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 2/2**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "A las dos semanas ya dormía mucho mejor, y a las cuatro el zumbido me había aflojado muchísimo. Y este domingo pude seguir toda la charla. **Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,6 s · PRUEBA SOCIAL 1/2**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "VO: ¿Lo recomendarías? / A: Sí, totalmente. Mirá, más de cinco mil personas en Argentina ya lo usan para bajarlo. **Y esto le pasa a muchísima gente. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRUEBA SOCIAL 2/2**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "A mí me decían que me acostumbre, y resulta que el zumbido en el oído se puede revertir. **Lo digo con total tranquilidad. Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 1/2**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "Si no hacés nada, el domingo te vas a volver a quedar callada. Hasta hoy está el tres por dos, así que pagás dos y llevás tres. **Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,5 s · OFERTA 2/2**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "Y encima tenés envío gratis, tres cuotas sin interés y sesenta días de garantía. Tocá el link de acá abajo. **Lo repito porque importa mucho. Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

---

## H72 · c3 · 3 · de PR05 — Narrador cuenta su cambio día a día · NIVEL PRODUCTO (Voz en off cinematográfica)

Referencia **PR05** · Producto. · **33 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR05.jpg`_ — PR05 @ 2,4 s · persona full · sentado · perfil · no mira a cámara · hombre (plano 1 de 57).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR05-P02-FRASCO-MANOS-MESADA.jpg`_ — **B-ROLL 3** · manos con el frasco Mentra · PR05 @ 6,25 s (4,7-7,8 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR05-endcard.jpg`_ — **B-ROLL 33** · endcard reciclada · PR05 @ 125,3 s (122,9-126,3 s)

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 173 palabras · ≈ 54-67 s · termina en «Tocá el link de acá abajo.»

```
En el momento en que Mentra toca la lengua de Elsa, algo cambia. Durante años a Elsa le dijeron que se tenía que acostumbrar, que era la edad.

Y ella casi se resigna. Hace mucho que se duerme con grillos de YouTube para no escuchar el pitido.

Hasta que se entera de que el zumbido en el oído se puede revertir, y empieza con Mentra, que no tapa el ruido, lo va bajando.

A las dos semanas ya duerme mucho mejor. Y al mes el zumbido ya está muchísimo más bajo.

Hasta que una noche apaga los grillos, porque el silencio de la pieza ya no le da miedo.

Como ella, más de cinco mil personas en Argentina ya lo usan para bajarlo. Hasta hoy tenés el tres por dos, con envío gratis y tres cuotas sin interés.

Y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas.

Si no hacés nada, esta noche vas a volver a buscar los grillos. Tocá el link de acá abajo.
```

**Al bajar el audio:** tiene que durar ≈ 54-67 s y terminar en «Tocá el link de acá abajo.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 33

**B-ROLL 1 · Elsa seria en el living (hook) · HOOK + PRODUCTO**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, sentada en el sillón del living, mira a cámara, seria y expectante, manos juntas sobre las rodillas. no text.
```
Veo:
```
Handheld shot. She takes a slow breath, eyes on the camera. No dialogue.
```

**B-ROLL 2 · 3D bajo la lengua, gotas que se absorben · HOOK + PRODUCTO**

Nanobanana:
```
Render 3d: corte de la boca con la lengua levantada, gotas rosas que se absorben bajo la lengua y la zona brilla en dorado suave, fondo oscuro, no text.
```
Veo:
```
Push in. Pink drops sink under the tongue and the area glows warm gold. No dialogue.
```

**B-ROLL 3 · manos con el frasco Mentra · HOOK + PRODUCTO · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, POV: close-up manos de mujer mayor sosteniendo un frasco de gotero Mentra sobre la mesada de la cocina, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Handheld POV. The hands turn the Mentra bottle slowly toward the light. No dialogue.
```

**B-ROLL 4 · 3D nervio auditivo irritado · HOOK + PRODUCTO**

Nanobanana:
```
Render 3d: nervio auditivo enredado que vibra con pulsos irregulares y chispas amarillas, fondo oscuro, no text.
```
Veo:
```
Push in. The tangled nerve pulses with irregular yellow sparks. No dialogue.
```

**B-ROLL 5 · Elsa mira por la ventana, resignada · HOOK + PRODUCTO · ■ MISMO ESPACIO: vuelve en B-ROLL 22, B-ROLL 30**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, de pie en el living, junto a la ventana grande, con una taza en las manos, de perfil, no mira a cámara, resignada. no text.
```
Veo:
```
Handheld shot. She stares through the window and lets out a tired sigh, holding the cup. No dialogue.
```

**B-ROLL 6 · Elsa se tapa el oído, de noche · PRODUCTO 1/4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, pijama celeste, sentada al borde de la cama de noche con la luz del velador, se tapa un oído con la mano, no mira a cámara, molesta. no text.
```
Veo:
```
Handheld shot. She presses a hand to her ear and winces. No dialogue.
```

**B-ROLL 7 · Elsa en la cama con el celular, frasco en la mesita · PRODUCTO 1/4 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 8, B-ROLL 18**

Nanobanana:
```
ugc, iphone shot. Plano cercano de mujer argentina 63 años, pelo castaño teñido, pijama celeste, semisentada en el living, sillón gris con almohadones, con el celular en las manos mirando un video de grillos; frasco Mentra en la mesita lateral.
```
Veo:
```
Handheld shot. She watches the phone screen in the dark, eyelids heavy. No dialogue.
```

**B-ROLL 8 · cara de Elsa iluminada por el celular · PRODUCTO 1/4 · ■ MISMO ESPACIO que B-ROLL 7**

Nanobanana:
```
ugc, iphone shot. Close-up de mujer argentina 63 años, pelo castaño teñido, recostada de noche en el living, sillón gris con almohadones, el celular ilumina su cara, mira la pantalla, no mira a cámara, cansada. no text.
```
Veo:
```
Handheld shot. Her eyes follow the screen as she exhales tiredly. No dialogue.
```

**B-ROLL 9 · 3D oído con ondas del pitido · PRODUCTO 1/4**

Nanobanana:
```
Render 3d: caracol del oído en corte con ondas rojas que se repiten sin parar dentro, fondo oscuro, no text.
```
Veo:
```
Push in. Red waves keep repeating inside the cochlea. No dialogue.
```

**B-ROLL 10 · 3D cilios de la cóclea · PRODUCTO 2/4**

Nanobanana:
```
Render 3d: macro de las células ciliadas de la cóclea, cilios blancos que se enderezan con luz azul suave, fondo oscuro, no text.
```
Veo:
```
Push in. White hair cells straighten slowly under soft blue light. No dialogue.
```

**B-ROLL 11 · mano toma el frasco de la mesita · PRODUCTO 2/4 · Hasta que se entera de que el zumbido en el oído se puede revertir, y **empieza con Mentra**, que no tapa el ruido, lo va bajando. · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, POV: close-up manos de mujer mayor junto a una mesita de luz, la mano apoyada en la mesita apenas toca un frasco de gotero Mentra, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Handheld POV. The hand lifts the Mentra bottle off the nightstand. No dialogue.
```

**B-ROLL 12 · 3D cabeza con el oído que se ilumina · PRODUCTO 2/4**

Nanobanana:
```
Render 3d: cabeza de perfil en líneas finas translúcidas, la zona del oído se ilumina de a poco en naranja cálido, fondo oscuro, no text.
```
Veo:
```
Push in. The ear area slowly lights up in warm orange. No dialogue.
```

**B-ROLL 13 · 3D capilar con sangre que fluye · PRODUCTO 2/4**

Nanobanana:
```
Render 3d: capilar del oído interno con glóbulos rojos que fluyen cada vez más rápido y luz turquesa alrededor, fondo oscuro, no text.
```
Veo:
```
Push in. Red cells flow faster through the capillary. No dialogue.
```

**B-ROLL 14 · 3D cerebro zona auditiva se calma · PRODUCTO 2/4 · Hasta que se entera de que el zumbido en el oído se puede revertir, y empieza con Mentra, que no tapa el ruido, **lo va bajando**.**

Nanobanana:
```
Render 3d: cerebro de perfil con la zona auditiva que parpadea en rojo y se va apagando a verde suave, fondo oscuro, no text.
```
Veo:
```
Push in. The flickering red zone fades into calm green light. No dialogue.
```

**B-ROLL 15 · Elsa duerme serena · PRODUCTO 3/4 · A las dos semanas ya duerme mucho mejor**.**

Nanobanana:
```
ugc, iphone shot. Close-up de mujer argentina 63 años, pelo castaño teñido, acostada de costado y dormida en la cama con el velador tenue, ojos cerrados, no mira a cámara, serena y sonriente. no text.
```
Veo:
```
Handheld shot. She breathes deeply in her sleep with a faint smile. No dialogue.
```

**B-ROLL 16 · Elsa despierta descansada · PRODUCTO 3/4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, pijama celeste, sentada en la cama por la mañana estirando los brazos, mira al frente, no mira a cámara, descansada y contenta. no text.
```
Veo:
```
Handheld shot. She stretches her arms and smiles softly at the morning. No dialogue.
```

**B-ROLL 17 · 3D oído medio que vibra más suave · PRODUCTO 3/4 · Y **al mes el zumbido ya está muchísimo más bajo**.**

Nanobanana:
```
Render 3d: tímpano y huesecillos del oído medio que vibran cada vez más suave con destellos violeta, fondo oscuro, no text.
```
Veo:
```
Push in. The tiny ear bones vibrate more gently with violet glow. No dialogue.
```

**B-ROLL 18 · Elsa relajada en el sillón · PRODUCTO 3/4 · ■ MISMO ESPACIO que B-ROLL 7**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, recostada en el living, sillón gris con almohadones, bajo una manta, de día, no mira a cámara, tranquila y relajada. no text.
```
Veo:
```
Handheld shot. She sinks into the sofa and lets her shoulders drop. No dialogue.
```

**B-ROLL 19 · Elsa sonríe a cámara en la cocina · PRODUCTO 3/4 · Y **al mes el zumbido ya está muchísimo más bajo**.**

Nanobanana:
```
ugc, iphone shot. Primer plano de mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, de pie en la cocina, mira a cámara, sonriente y aliviada. no text.
```
Veo:
```
Handheld shot. She gives a small relieved smile to the camera. No dialogue.
```

**B-ROLL 20 · Elsa con el celular antes de apagarlo · PRODUCTO 4/4 · ■ MISMO ESPACIO: vuelve en B-ROLL 21**

Nanobanana:
```
ugc, iphone shot. Plano medio de mujer argentina 63 años, pelo castaño teñido, pijama celeste, acostada en la cama, de noche, almohadas y sábanas, sostiene el celular con grillos, el pulgar sobre el botón lateral, mirando la pantalla. no text.
```
Veo:
```
Handheld shot. Her thumb presses the side button and the screen goes dark. No dialogue.
```

**B-ROLL 21 · insert: celular con video de grillos · PRODUCTO 4/4 · ■ MISMO ESPACIO que B-ROLL 20**

Nanobanana:
```
ugc, POV: close-up manos de mujer mayor acostada en la cama, de noche, almohadas y sábanas, sosteniendo un celular que muestra un video de grillos, el pulgar sobre el botón de apagado; sin cara, sólo las manos. no text.
```
Veo:
```
Handheld POV. The thumb presses the button and the crickets screen turns black. No dialogue.
```

**B-ROLL 22 · Elsa apaga la luz, serena · PRODUCTO 4/4 · Hasta que una noche apaga los grillos, porque **el silencio de la pieza ya no le da miedo**. · ■ MISMO ESPACIO que B-ROLL 5**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, pijama celeste y bata, de pie en el living, junto a la ventana grande, la mano en el interruptor de la luz, no mira a cámara, serena. no text.
```
Veo:
```
Handheld shot. She switches off the light and stands calmly in the quiet room. No dialogue.
```

**B-ROLL 23 · antes: Elsa con la mano en el oído · PRODUCTO 4/4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, sentada en el sillón del living con un diario en el regazo, la mano en el oído, ojos cerrados, no mira a cámara, agobiada. no text.
```
Veo:
```
Handheld shot. She presses her hand against her ear and grimaces. No dialogue.
```

**B-ROLL 24 · después: Elsa toma mate tranquila · PRODUCTO 4/4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, sentada en la terraza de su casa con un mate en la mano, de perfil, no mira a cámara, tranquila y serena. no text.
```
Veo:
```
Handheld shot. She sips her mate and breathes out with a calm smile. No dialogue.
```

**B-ROLL 25 · Elsa cuida las plantas · PRUEBA SOCIAL + OFERTA · Como ella, más de cinco mil personas** en Argentina ya lo usan para bajarlo. · ■ MISMO ESPACIO: vuelve en B-ROLL 26**

Nanobanana:
```
ugc, iphone shot. Plano medio de mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, de pie en la terraza, macetas con plantas verdes, regando con una regadera, no mira a cámara, contenta. no text.
```
Veo:
```
Handheld shot. She gently tends the plants, smiling to herself. No dialogue.
```

**B-ROLL 26 · Elsa en la cocina de mañana · PRUEBA SOCIAL + OFERTA · ■ MISMO ESPACIO que B-ROLL 25**

Nanobanana:
```
ugc, iphone shot. Primer plano de mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, sentada en un banquito en la terraza, macetas con plantas verdes, cebando un mate, de perfil, mirando el mate, descansada. no text.
```
Veo:
```
Handheld shot. She pours water into the mate and smiles softly. No dialogue.
```

**B-ROLL 27 · Elsa muestra el frasco a cámara · PRUEBA SOCIAL + OFERTA · Hasta hoy tenés el tres por dos**, con envío gratis y tres cuotas sin interés. · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 28**

Nanobanana:
```
ugc, iphone shot. Close-up de mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, sentada en el living, sillón y biblioteca con libros de colores, mira a cámara, sonriente, levanta un frasco Mentra, el frasco llena medio cuadro.
```
Veo:
```
Handheld shot. She raises the Mentra bottle toward the camera with both hands, smiling. No dialogue.
```

**B-ROLL 28 · Elsa con el frasco en el comedor · PRUEBA SOCIAL + OFERTA · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 27**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, sentada en el living, sillón y biblioteca con libros de colores, mira a cámara, contenta, sostiene un frasco de gotero Mentra junto a su cara, plano medio.
```
Veo:
```
Handheld shot. She tilts the Mentra bottle toward the camera with a bright smile. No dialogue.
```

**B-ROLL 29 · Elsa come en paz en la cocina · OFERTA 1/2**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, sentada a la mesa de la cocina con un plato, sonríe con los ojos cerrados, no mira a cámara, aliviada. no text.
```
Veo:
```
Handheld shot. She lifts the fork and smiles with her eyes closed. No dialogue.
```

**B-ROLL 30 · Elsa serena con mate junto a la ventana · OFERTA 1/2 · ■ MISMO ESPACIO que B-ROLL 5**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, sentada en un sillón en el living, junto a la ventana grande, con un mate, de tres cuartos, no mira a cámara, serena y aliviada. no text.
```
Veo:
```
Handheld shot. She sips her mate by the window and relaxes her shoulders. No dialogue.
```

**B-ROLL 31 · Elsa se tapa los oídos, de noche · OFERTA 2/2 · Si no hacés nada, esta noche vas a volver a buscar los grillos**.**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, pijama celeste, sentada en el sillón de noche con las dos manos tapando los oídos, ojos cerrados, no mira a cámara, angustiada; un celular sobre la mesa. no text.
```
Veo:
```
Handheld shot. She presses both hands over her ears and clenches her eyes. No dialogue.
```

**B-ROLL 32 · Elsa de espaldas junto a la ventana · OFERTA 2/2**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 63 años, pelo castaño teñido, cárdigan verde oliva, de pie y de espaldas junto a la ventana del living con cortinas claras, no mira a cámara, tranquila. no text.
```
Veo:
```
Handheld shot. She stands still with her back to the camera, looking out the window. No dialogue.
```

**B-ROLL 33 · endcard reciclada · OFERTA 2/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

---

## H72 · c4 · 4 · de PR07 — Médico de podcast, uno por uno · NIVEL PRODUCTO (Médico con micrófono)

Referencia **PR07** · Producto. · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR07.jpg`_ — PR07 @ 8,0 s · persona habla a cámara · de pie · frente · mira a cámara · hombre (plano 1, 0,0-15,9 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — SERGIO

```
ugc, iphone shot. Hombre argentino 55 años, médico sentado en estudio oscuro frente a un micrófono de podcast, guardapolvo blanco, estetoscopio, anteojos negros, barba corta castaña, mira a cámara, tranquilo. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — SERGIOFRASCO · derivada

```
Sobre «Sergio»: frasco de gotero Mentra en sus dos manos delante del pecho; sobre la mesa, pastillas para dormir en blíster, un aparato de ruido blanco y tapones.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Sergio | HOOK | **≈8,5 s** habla · 113 fonemas |
| 2 | Sergio | PRODUCTO 1/4 | **≈8,6 s** habla · 115 fonemas |
| 3 | Sergio | PRODUCTO 2/4 | **≈8,4 s** habla · 112 fonemas |
| 4 | Sergio | PRODUCTO 3/4 | **≈8,9 s** habla · 118 fonemas |
| 5 | Sergio | PRODUCTO 4/4 | **≈8,5 s** habla · 113 fonemas |
| 6 | Sergio | PRUEBA SOCIAL + OFERTA | **≈8,8 s** habla · 117 fonemas |
| 7 | Sergio | OFERTA | **≈8,9 s** habla · 118 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,5 s · HOOK**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Si ya no dormís como antes por el zumbido en el oído, es porque te faltan tres cosas, te las muestro una por una. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,6 s · PRODUCTO 1/4**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Seguro te dijeron que es la edad y que te tenés que acostumbrar. Pero el zumbido en el oído se puede revertir. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · PRODUCTO 2/4**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Así que antes de comprar otra cosa, mirá esto. Esto es Mentra, que no lo tapa, lo va bajando. **Es una de esas cosas que conviene saber. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,9 s · PRODUCTO 3/4**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Lo primero que te falta es el sueño, y con Mentra a las dos semanas ya dormís mejor. Lo segundo es el silencio, porque al mes el zumbido afloja muchísimo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · PRODUCTO 4/4**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Y lo tercero es la calma, que vuelve cuando el pitido deja de ser lo primero que escuchás a la mañana. **Y te lo digo con conocimiento de causa. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,8 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Ya son más de cinco mil personas en Argentina las que lo usan para bajarlo. Hasta hoy tenés el tres por dos, con envío gratis y tres cuotas sin interés." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,9 s · OFERTA**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. Si no hacés nada, esta noche el pitido va a estar igual. Tocá el link de acá abajo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 5

**B-ROLL 1 · despertador digital sobre la mesa de luz marcando 03:15 · va en el BLOQUE 4 · ■ MISMO ESPACIO: vuelve en B-ROLL 2**

Nanobanana:
```
ugc, iphone shot. Close-up de un despertador digital sobre la mesa de luz, en el dormitorio de noche, cama de sábanas blancas y mesa de luz, el visor rojo marca 03:15, un vaso de agua al lado. no text.
```
Veo:
```
Macro static shot. The red digits glow steady in the dark while a hand slowly reaches toward the clock. No dialogue.
```

**B-ROLL 2 · hombre acostado de perfil despierto con las manos en la oreja · va en el BLOQUE 4 · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
ugc, iphone shot. Plano medio de hombre argentino 52 años acostado de perfil, en el dormitorio de noche, cama de sábanas blancas y mesa de luz, las manos junto a la oreja; no mira a cámara, agobiado. no text.
```
Veo:
```
Handheld shot. He presses both hands against his ear, winces and turns his head on the pillow. No dialogue.
```

**B-ROLL 3 · 3D del cerebro con la zona auditiva verde que se apaga de a poco · va en el BLOQUE 4**

Nanobanana:
```
Render 3d: cerebro translúcido dentro de una cabeza de perfil, con la zona auditiva brillando verde intenso, fondo oscuro. no text.
```
Veo:
```
Push in. The green glow over the auditory area slowly dims until the brain looks calm. No dialogue.
```

**B-ROLL 4 · personaje 3D animado sentado en una silla que suelta los hombros aliviado · va en el BLOQUE 5 · Y lo tercero **es la calma, que vuelve** cuando el pitido deja de ser lo primero que escuchás a la mañana. · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
Render 3d estilo Pixar: hombre animado de 55 años, pelo castaño y barba corta, sentado en una silla de madera con hombros tensos y ceño fruncido, mira a cámara; fondo gris claro liso. no text. NO BLUR, 9:16.
```
Veo:
```
Push in. He exhales, his shoulders drop and a relieved smile appears. No dialogue.
```

**B-ROLL 5 · pareja de 65 durmiendo abrazados en la cama · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Plano medio: hombre y mujer argentinos de 65 años acostados durmiendo abrazados en su cama de noche; no miran a cámara, serenos. Los dos con pelo castaño. Luz de velador. no text.
```
Veo:
```
Handheld shot. They breathe slowly asleep, her head resting on his shoulder. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 2

| plano | clip del banco |
|---|---|
| **B-ROLL 6** · 3D del nervio auditivo con impulsos celestes que se aquietan · va en el BLOQUE 2 | **DEL BANCO** (no se genera) — Una animación médica en 3D muestra impulsos eléctricos azules viajando a través del nervio auditivo desde la cóclea hacia el tronco encefálico. |
| **B-ROLL 7** · 3D sublingual, las gotas rosas bajo la lengua · va en el BLOQUE 3 | **DEL BANCO** (no se genera) — Se observa una sección transversal macroscópica de tejido bajo la lengua. |

---

## H72 · c5 · 5 · de PR09 — Médica con preguntas en placas · NIVEL PRODUCTO (Médica a cámara)

Referencia **PR09** · Producto. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR09.jpg`_ — PR09 @ 4,4 s · persona full · de pie · frente · mira a cámara · mujer (plano 1 de 66).

### PROMPT DE IMAGEN (Nanobanana) — DRACAROLINA

```
ugc, iphone shot. Mujer argentina 36 años, médica sentada en consultorio con un mate en el escritorio, pelo castaño oscuro en cola de caballo, guardapolvo blanco, estetoscopio, remera azul marino, mira a cámara, tranquila. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — DRACAROLINAFRASCO · derivada

```
Sobre «DraCarolina»: frasco de gotero Mentra en su mano, a la altura del pecho.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | DraCarolina | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | DraCarolina | HOOK + DOLOR | **≈8,4 s** habla · 112 fonemas |
| 3 | DraCarolina | DOLOR | **≈8,4 s** habla · 112 fonemas |
| 4 | DraCarolina | PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 5 | DraCarolina | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 6 | DraCarolina | PRUEBA SOCIAL + OFERTA | **≈8,4 s** habla · 112 fonemas |
| 7 | DraCarolina | OFERTA 1/2 | **≈8,6 s** habla · 115 fonemas |
| 8 | DraCarolina | OFERTA 2/2 | **≈8,6 s** habla · 115 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 36, ARGENTINIAN.] Audioline: "Si se te sube el zumbido en el oído a mitad de la noche y no se lo contaste a nadie, escuchame. **Esto lo tendría que saber todo el mundo. Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · HOOK + DOLOR**
```
[UGC, FEMALE, 36, ARGENTINIAN.] Audioline: "Soy médica y te contesto las trece preguntas que no te animás a hacer, mirá. La primera pregunta es si te tenés que acostumbrar, como te dijeron." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR**
```
[UGC, FEMALE, 36, ARGENTINIAN.] Audioline: "Y no, porque el zumbido en el oído se puede revertir. Para eso está Mentra, que no te tapa el ruido, te lo va bajando de a poco. **No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO**
```
[UGC, FEMALE, 36, ARGENTINIAN.] Audioline: "La segunda es si vas a volver a dormir de corrido. Y sí, por lo general a las dos semanas ya estás durmiendo mucho mejor. **Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, FEMALE, 36, ARGENTINIAN.] Audioline: "Y la tercera es qué pasa con el zumbido. Al mes ese ruido ya afloja muchísimo. La cuarta es si lo usa alguien más. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, FEMALE, 36, ARGENTINIAN.] Audioline: "Y sí, más de cinco mil personas en Argentina ya lo usan para bajarlo. La quinta es cómo lo pedís. **Es una de esas cosas que conviene saber. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,6 s · OFERTA 1/2**
```
[UGC, FEMALE, 36, ARGENTINIAN.] Audioline: "Hoy está tres por dos, y tenés envío gratis a sucursal, tres cuotas sin interés y sesenta días de garantía. **Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,6 s · OFERTA 2/2**
```
[UGC, FEMALE, 36, ARGENTINIAN.] Audioline: "Pero si no hacés nada, esta noche te vas a despertar a las tres con el pitido en el oído. Tocá el link de acá abajo. **Eso es lo que quiero que entiendas. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 11

**B-ROLL 1 · mujer despierta de noche en el living con la mano en la oreja · va en el BLOQUE 2 · ■ MISMO ESPACIO: vuelve en B-ROLL 9, B-ROLL 11**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 52 años sentada de noche en el dormitorio, cama con acolchado beige y cabecera de madera, mano en la oreja y gesto de molestia; no mira a cámara, agobiada. Pelo castaño. no text.
```
Veo:
```
Handheld shot. She presses her palm against her ear and winces, then lowers her gaze. No dialogue.
```

**B-ROLL 2 · 3D del oído con ondas de zumbido que se van apagando · va en el BLOQUE 3**

Nanobanana:
```
Render 3d: oído humano en corte transversal con ondas de sonido naranjas intensas dentro del canal, fondo oscuro. no text.
```
Veo:
```
Push in. The orange sound waves pulse strongly, then slowly fade and calm down. No dialogue.
```

**B-ROLL 3 · 3D sublingual, las gotas rosas bajo la lengua · va en el BLOQUE 3**

Nanobanana:
```
Render 3d: corte de la boca abierta con la lengua levantada y gotas rosas que se absorben debajo de la lengua, fondo oscuro. no text.
```
Veo:
```
Push in. Pink droplets slowly spread and soak into the tissue under the tongue. No dialogue.
```

**B-ROLL 4 · señora durmiendo de corrido boca arriba · va en el BLOQUE 4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 58 años acostada boca arriba en su cama, durmiendo profundo; no mira a cámara, serena. Pelo castaño claro. Luz tenue de velador. no text.
```
Veo:
```
Handheld shot. She breathes slowly asleep and shifts a little on the pillow. No dialogue.
```

**B-ROLL 5 · mujer descansada abre las cortinas a la mañana · va en el BLOQUE 4 · Y sí, por lo general **a las dos semanas ya estás durmiendo mucho mejor**.**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 55 años de pie en el dormitorio abriendo las cortinas por la mañana, de espaldas, no mira a cámara, descansada y tranquila. Pelo castaño. Luz de mañana. no text.
```
Veo:
```
Handheld shot. She pulls the curtains wide open and stretches her arms in the morning light. No dialogue.
```

**B-ROLL 6 · 3D del nervio auditivo, los impulsos violetas se calman · va en el BLOQUE 5 · Al mes ese ruido ya afloja muchísimo**.**

Nanobanana:
```
Render 3d: nervio auditivo con impulsos eléctricos violetas muy agitados que se van apagando, fondo oscuro. no text.
```
Veo:
```
Push in. The violet impulses along the nerve flicker wildly, then settle into a slow calm glow. No dialogue.
```

**B-ROLL 7 · mujer en la cocina con el frasco en la mano, tranquila · va en el BLOQUE 5 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 8**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 60 años, blusa blanca, sentada en la cocina, mesa de madera y ventana con plantas, con un frasco de gotero Mentra en la mano, mira a cámara, sonriente. Close-up, el frasco llena medio cuadro.
```
Veo:
```
Handheld shot. She turns the bottle in her hand and gives a small calm smile at the camera. No dialogue.
```

**B-ROLL 8 · hombre en el living con el frasco en la mano, aliviado · va en el BLOQUE 6 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 7**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 62 años, camisa celeste, sentado en la cocina, mesa de madera y ventana con plantas, levanta el frasco Mentra hacia la cámara, mira a cámara, aliviado y sonriente. Primer plano, el frasco llena medio cuadro.
```
Veo:
```
Handheld shot. He lifts the bottle toward the camera and nods with a relieved smile. No dialogue.
```

**B-ROLL 9 · mujer en el sillón mirando el celular para pedirlo · va en el BLOQUE 6 · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 50 años sentada de día en el dormitorio, cama con acolchado beige y cabecera de madera, con el celular en las manos mirando la pantalla; no mira a cámara, atenta. Pelo castaño. no text.
```
Veo:
```
Handheld shot. She scrolls on her phone and taps the screen with her thumb. No dialogue.
```

**B-ROLL 10 · frasco Mentra sobre la mesada con el cartel escrito a mano · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Plano detalle: frasco de gotero Mentra sobre la mesada de la cocina, apoyado contra un cartel de cartulina blanca escrito a mano con marcador negro: «3x2 · ENVÍO GRATIS · 3 CUOTAS». TEXTO SIEMPRE EN ESPAÑOL.
```
Veo:
```
Handheld shot. The camera pushes in slowly toward the bottle and the handwritten sign. No dialogue.
```

**B-ROLL 11 · hombre despierto de madrugada en la cama, mano en la oreja · va en el BLOQUE 8 · Pero **si no hacés nada, esta noche te vas a despertar a las tres con el pitido** en el oído. · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
ugc, iphone shot. Plano medio de hombre argentino 58 años sentado de madrugada, en el dormitorio, cama con acolchado beige y cabecera de madera, con la mano sobre la oreja, no mira a cámara, agobiado. Pelo castaño oscuro. no text.
```
Veo:
```
Handheld shot. He rubs his ear, shakes his head and sighs in the dark room. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 12** · manos sostienen el frasco Mentra frente a la cámara · va en el BLOQUE 7 · **■ PRODUCTO MENTRA** | **DEL BANCO** (no se genera) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina |

---

## H72 · c6 · 6 · de PR11 — Médica explica mes por mes · NIVEL PRODUCTO (Médica + pizarrón)

Referencia **PR11** · Producto. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR11.jpg`_ — PR11 @ 3,1 s · persona habla a cámara · de pie · frente · mira a cámara · mujer (plano 1, 0,0-6,1 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — MERCEDES

```
ugc, iphone shot. Médica argentina 48 años, castaño caoba en carré, guardapolvo, de pie junto a pizarra blanca, plano medio, mira a cámara, sonriente, marcador en mano. Dibujo: oreja con ondas, ZUMBIDO EN EL OÍDO en óvalo rojo, flecha verde a 3 MESES. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — MERCEDESTRESMESES · derivada

```
Sobre «Mercedes»: pizarra con 3 MESES en óvalo rojo, flecha verde a MES 1 → MES 3 y ¿Y DESPUÉS? subrayado en rojo; médica de pie, mira a cámara, plano medio, marcador en mano. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — MERCEDESACOSTUMBRATE · derivada

```
Sobre «Mercedes»: pizarra con ACOSTUMBRATE tachado con X roja y un frasco de gotero dibujado con tilde verde; médica de pie, mira a cámara, plano medio, marcador en mano. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — MERCEDESMES1 · derivada

```
Sobre «Mercedes»: pizarra con MES 1 en óvalo rojo, flecha verde a DORMÍS MEJOR con persona durmiendo dibujada y AFLOJA; médica de pie, mira a cámara, plano medio, marcador en mano. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — MERCEDESMES3 · derivada

```
Sobre «Mercedes»: pizarra con MES 3 en óvalo rojo, flecha verde a MUCHO MENOS con oreja de una onda chica y tilde; médica de pie, mira a cámara, plano medio, marcador en mano. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — MERCEDESPRUEBA · derivada

```
Sobre «Mercedes»: pizarra con +5.000 en Argentina en óvalo rojo y el mapa de Argentina dibujado con tilde verde; médica de pie, mira a cámara, plano medio, marcador en mano. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — MERCEDESOFERTA · derivada

```
Sobre «Mercedes»: pizarra con 3x2 en óvalo rojo, camión ENVÍO GRATIS con tilde verde, 3 CUOTAS, 60 DÍAS DE GARANTÍA, flecha a TIENDA; médica de pie, mira a cámara, plano medio, marcador en mano. TEXTO SIEMPRE EN ESPAÑOL.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Mercedes | HOOK 1/2 | **≈8,4 s** habla · 112 fonemas |
| 2 | Mercedes | HOOK 2/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Mercedes | PRODUCTO 1/2 | **≈8,7 s** habla · 116 fonemas |
| 4 | Mercedes | PRODUCTO 2/2 | **≈8,7 s** habla · 116 fonemas |
| 5 | Mercedes | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 6 | Mercedes | PRUEBA SOCIAL + OFERTA | **≈8,6 s** habla · 114 fonemas |
| 7 | Mercedes | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 8 | Mercedes | OFERTA 2/2 | **≈8,6 s** habla · 115 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK 1/2**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Me preguntan, ¿qué pasa si tomo Mentra tres meses, quiero bajar el zumbido en el oído? **Esto lo tendría que saber todo el mundo. Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · HOOK 2/2**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Vamos con la explicación de qué hace Mentra tomándolo tres meses y también qué pasa después, así dejamos dos dudas resueltas. **Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,7 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Lo primero que te quiero decir es que a muchos les dijeron que se tienen que acostumbrar, y no es así, porque el zumbido en el oído se puede revertir. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,7 s · PRODUCTO 2/2**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Y Mentra justamente no lo tapa, sino que te lo va bajando de a poco. Ahora vamos con lo que vas a ir notando. A las dos semanas ya dormís mucho mejor. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Al mes vas a ver que el zumbido afloja muchísimo. Y a los tres meses la mayoría ya lo escucha mucho menos. Y esto no lo digo solo yo. **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,6 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Ya lo usan más de cinco mil personas en Argentina para bajarlo. Hoy está el tres por dos, así que tenés los tres meses pagando dos. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · OFERTA 1/2**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Además tenés envío gratis, tres cuotas sin interés y sesenta días de garantía. **Es una de esas cosas que conviene saber. Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,6 s · OFERTA 2/2**
```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Si no hacés nada, mañana te vas a despertar otra vez con ese pitido en el oído. Así que tocá el link de acá abajo. **Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 4

**B-ROLL 1 · 3D del oído interno con ondas de zumbido que se van aplacando · va en el BLOQUE 4**

Nanobanana:
```
Render 3d: oído interno en corte con la cóclea y ondas naranjas de zumbido intensas recorriéndola, fondo oscuro. no text.
```
Veo:
```
Push in. The orange sound waves inside the cochlea pulse, then slowly weaken and calm down. No dialogue.
```

**B-ROLL 2 · señora que despierta tranquila en su cama por la mañana · va en el BLOQUE 4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 56 años acostada en su cama por la mañana, con los ojos cerrados apenas despertando, cabeza en la almohada; no mira a cámara, tranquila. Pelo castaño. no text.
```
Veo:
```
Handheld shot. She slowly opens her eyes, takes a calm breath and smiles softly. No dialogue.
```

**B-ROLL 3 · 3D del nervio auditivo con impulsos verdes calmos · va en el BLOQUE 5 · Y **a los tres meses la mayoría ya lo escucha mucho menos**.**

Nanobanana:
```
Render 3d: nervio auditivo humano saliendo del oído interno, con pocos impulsos verdes suaves recorriendo la fibra, fondo oscuro. no text.
```
Veo:
```
Push in. A few soft green impulses travel calmly along the auditory nerve fiber. No dialogue.
```

**B-ROLL 4 · manos de mujer con el frasco Mentra sobre la mesada · va en el BLOQUE 6 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie sosteniendo el frasco de gotero Mentra sobre la mesada de la cocina; no mira a cámara, sólo las manos en cuadro, el frasco llena medio cuadro.
```
Veo:
```
Handheld POV. The hand turns the bottle slightly toward the light. No dialogue.
```

---

## H72 · c7 · 7 · de PR13 — «Les pido perdón» + mensajes de clientes · NIVEL PRODUCTO (Disculpa + varios testimonios)

Referencia **PR13** · Producto. · **11 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR13.jpg`_ — PR13 @ 43,5 s · persona habla a cámara · de pie · frente · mira a cámara · hombre (plano 29, 42,8-44,2 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 42,8 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR13-P02-SENOR-FRASCO.jpg`_ — **B-ROLL 1** · el señor del hook con el frasco Mentra en las manos, mirándolo · PR13 @ 1,95 s (1,2-2,7 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR13-P03-MANOS-FRASCO-TAPA.jpg`_ — **B-ROLL 2** · manos de hombre con el frasco Mentra cerrado, los dedos en la tapa · PR13 @ 3,15 s (2,7-3,6 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR13-P05-COMPRADOR-FRASCO.jpg`_ — **B-ROLL 3** · señor que acaba de recibir su pedido y saca el frasco Mentra de la caja · PR13 @ 5,6 s (4,6-6,6 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR13-P06-SENORA-ALIVIADA.jpg`_ — **B-ROLL 4** · señora tranquila y sonriente en su living, la persona que ya lo logró · PR13 @ 7,65 s (6,6-8,7 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h72/PR13-endcard.jpg`_ — **B-ROLL 27** · endcard reciclada · PR13 @ 71,5 s (70,7-72,5 s)

### PROMPT DE IMAGEN (Nanobanana) — RICARDO

```
ugc, iphone selfie shot. Hombre argentino 54 años, castaño oscuro, barba corta, anteojos negros gruesos, remera negra, de pie en su living, mira a cámara, serio, gesticula con las manos. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — RICARDOFRASCO · derivada

```
Sobre «Ricardo»: sostiene el frasco de gotero Mentra con una mano a la altura del pecho.
```

### PROMPT DE IMAGEN (Nanobanana) — NORMA

```
ugc, iphone selfie shot. Mujer argentina 57 años, castaño teñido, blusa floreada, en su cocina, de pie, mira a cámara, resignada. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — OSVALDO

```
ugc, iphone selfie shot. Hombre argentino 68 años, castaño, bigote prolijo, camisa celeste, sentado en su sillón del living, mira a cámara, cansado. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — TERESA

```
ugc, iphone selfie shot. Mujer argentina 61 años, castaño oscuro, bata, de pie en el pasillo de su casa de noche con luz tenue, mira a cámara, aliviada. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — RUBEN

```
ugc, iphone selfie shot. Hombre argentino 65 años, castaño, remera azul, acostado de costado en su cama con la luz de un velador, mira a cámara, aliviado. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 11 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Ricardo | HOOK 1/2 | **≈8,6 s** habla · 114 fonemas |
| 2 | Ricardo | HOOK 2/2 | **≈8,5 s** habla · 113 fonemas |
| 3 | Norma | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 4 | Osvaldo | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 5 | Teresa | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 6 | Ruben | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 7 | Ricardo | PRODUCTO 1/3 | **≈8,4 s** habla · 112 fonemas |
| 8 | Ricardo | PRODUCTO 2/3 | **≈8,4 s** habla · 112 fonemas |
| 9 | Ricardo | PRODUCTO 3/3 | **≈8,4 s** habla · 112 fonemas |
| 10 | Ricardo | OFERTA 1/2 | **≈8,5 s** habla · 113 fonemas |
| 11 | Ricardo | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK 1/2**
```
[UGC SELFIE SHOT, MALE, 54, ARGENTINIAN.] Audioline: "Mirá acá que me preguntan acá, ¿cuánto tarda Mentra en hacer efecto? **Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**2 · ≈8,5 s · HOOK 2/2**
```
[UGC SELFIE SHOT, MALE, 54, ARGENTINIAN.] Audioline: "Y les tengo que pedir perdón a los ochocientos que compraron esta semana, porque les dije que tardaba dos meses, escuchá la verdad. **Es así, de verdad.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC SELFIE SHOT, FEMALE, 57, ARGENTINIAN.] Audioline: "«Me dijeron que me tenía que acostumbrar y yo ya me había resignado.» «Ahora me levanto al baño a las tres y me vuelvo a dormir enseguida.» **Ojo con esto.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC SELFIE SHOT, MALE, 68, ARGENTINIAN.] Audioline: "«Me dijeron que me tenía que acostumbrar y yo ya me había resignado.» «Ahora me levanto al baño a las tres y me vuelvo a dormir enseguida.» **Ojo con esto.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC SELFIE SHOT, FEMALE, 61, ARGENTINIAN.] Audioline: "«Me dijeron que me tenía que acostumbrar y yo ya me había resignado.» «Ahora me levanto al baño a las tres y me vuelvo a dormir enseguida.» **Ojo con esto.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC SELFIE SHOT, MALE, 65, ARGENTINIAN.] Audioline: "«Me dijeron que me tenía que acostumbrar y yo ya me había resignado.» «Ahora me levanto al baño a las tres y me vuelvo a dormir enseguida.» **Ojo con esto.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 1/3**
```
[UGC SELFIE SHOT, MALE, 54, ARGENTINIAN.] Audioline: "Mirá, no te tenés que acostumbrar, porque el zumbido en el oído se puede revertir. Mentra no lo tapa, sino que te lo va bajando de a poco. **Clarísimo.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · PRODUCTO 2/3**
```
[UGC SELFIE SHOT, MALE, 54, ARGENTINIAN.] Audioline: "Y ya lo usan más de cinco mil personas en Argentina. Y acá va la verdad que les debía. Lo primero que cambia no es el zumbido, es el sueño. **De verdad.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · PRODUCTO 3/3**
```
[UGC SELFIE SHOT, MALE, 54, ARGENTINIAN.] Audioline: "A las dos semanas ya dormís mucho mejor, y recién al mes el zumbido afloja muchísimo. **Y te lo digo con conocimiento de causa. Te lo digo en serio.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**10 · ≈8,5 s · OFERTA 1/2**
```
[UGC SELFIE SHOT, MALE, 54, ARGENTINIAN.] Audioline: "Hoy está el tres por dos, con envío gratis y tres cuotas sin interés, y además tenés sesenta días de garantía. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**11 · ≈8,4 s · OFERTA 2/2**
```
[UGC SELFIE SHOT, MALE, 54, ARGENTINIAN.] Audioline: "Si no hacés nada, esta noche te vas a levantar a las tres con el mismo pitido. Así que tocá el link de acá abajo. **Eso es lo que quiero que entiendas. Así es.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### EN EDICIÓN

- **[PRUEBA SOCIAL]** Montaje de 4 personas, una por tramo: Norma «Me dijeron que me tenía que acostumbrar» · Osvaldo «y yo ya me había resignado.» · Teresa «Ahora me levanto al baño a las tres» · Rubén «y me vuelvo a dormir enseguida.» Se corta de una imagen a la otra en cada frase.

### B-ROLL A GENERAR · 27

**B-ROLL 1 · el señor del hook con el frasco Mentra en las manos, mirándolo · va en el BLOQUE 1 · ■ MISMA PERSONA que el a-roll · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 54 años, castaño oscuro, barba corta, anteojos negros gruesos, remera negra, de pie en su living, sostiene el frasco de gotero Mentra frente al pecho y lo mira; no mira a cámara, tranquilo.
```
Veo:
```
Handheld shot. He turns the bottle slightly in his hands, looking down at it. No dialogue.
```

**B-ROLL 2 · manos de hombre con el frasco Mentra cerrado, los dedos en la tapa · va en el BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de hombre de pie sosteniendo el frasco de gotero Mentra cerrado, una mano toma la tapa; no mira a cámara, sólo las manos en cuadro, el frasco llena medio cuadro.
```
Veo:
```
Handheld POV. The fingers grip the bottle cap and tilt the bottle toward the camera. No dialogue.
```

**B-ROLL 3 · señor que acaba de recibir su pedido y saca el frasco Mentra de la caja · va en el BLOQUE 2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 61 años, castaño, buzo verde claro, sentado a la mesa del comedor con una caja de cartón abierta, la mano dentro por sacar el frasco de gotero Mentra; de perfil, no mira a cámara, tranquilo.
```
Veo:
```
Handheld shot. He lifts the bottle out of the box and looks at it closely. No dialogue.
```

**B-ROLL 4 · señora tranquila y sonriente en su living, la persona que ya lo logró · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 59 años, castaño, blusa clara, de pie en su living junto a la ventana, brazos cruzados y sonriendo; mira a cámara, aliviada. no text.
```
Veo:
```
Handheld shot. She relaxes her shoulders and smiles calmly at the camera. No dialogue.
```

**B-ROLL 5 · señor que vuelve hacia el dormitorio por el pasillo, de noche · va en el BLOQUE 3 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 65 años, castaño, pijama, de pie, camina descalzo por el pasillo de su casa de noche con la luz tenue de un velador, volviendo al dormitorio; de perfil, no mira a cámara, tranquilo. no text.
```
Veo:
```
Handheld shot. He walks slowly down the dim hallway toward the bedroom. No dialogue.
```

**B-ROLL 6 · mano del presentador acercando el frasco Mentra a cámara · va en el BLOQUE 7 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 14**

Nanobanana:
```
ugc, iphone shot. Close-up mano de hombre sosteniendo el frasco de gotero Mentra frente a cámara, en la cocina, mesada clara desenfocada; no mira a cámara, sólo la mano en cuadro, el frasco llena medio cuadro.
```
Veo:
```
Handheld POV. The hand lifts the bottle slightly toward the camera and steadies it. No dialogue.
```

**B-ROLL 7 · frasco Mentra solo sobre la mesa de madera del comedor · va en el BLOQUE 7 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 19**

Nanobanana:
```
ugc, iphone shot. Plano detalle: frasco de gotero Mentra de pie sobre la mesa de madera del comedor, estantería desenfocada al fondo, de frente, etiqueta hacia cámara; sin personas.
```
Veo:
```
Macro static shot. Soft daylight shifts slowly across the bottle label. No dialogue.
```

**B-ROLL 8 · 3D de las gotas absorbiéndose bajo la lengua · va en el BLOQUE 7**

Nanobanana:
```
Render 3d: vista bajo la lengua con gotas rosas absorbiéndose en los vasos sublinguales, fondo oscuro. no text.
```
Veo:
```
Push in. Pink drops spread into the vessels under the tongue. No dialogue.
```

**B-ROLL 9 · 3D de la cóclea con ondas naranjas que se debilitan · va en el BLOQUE 7**

Nanobanana:
```
Render 3d: cóclea del oído interno con ondas naranjas intensas recorriéndola, fondo oscuro. no text.
```
Veo:
```
Push in. The orange waves inside the cochlea pulse and slowly grow weaker. No dialogue.
```

**B-ROLL 10 · 3D del nervio auditivo con impulsos violetas que se suavizan · va en el BLOQUE 7**

Nanobanana:
```
Render 3d: nervio auditivo violeta con impulsos de luz recorriendo la fibra desde el oído, fondo oscuro. no text.
```
Veo:
```
Push in. Violet light impulses travel along the auditory nerve and soften. No dialogue.
```

**B-ROLL 11 · 3D de los huesecillos del oído medio vibrando suave · va en el BLOQUE 8**

Nanobanana:
```
Render 3d: oído medio con los tres huesecillos dorados vibrando suave, fondo oscuro. no text.
```
Veo:
```
Push in. The three golden ossicles vibrate gently and settle. No dialogue.
```

**B-ROLL 12 · 3D del cerebro con ondas lentas azules, el sueño · va en el BLOQUE 8**

Nanobanana:
```
Render 3d: cerebro humano visto de costado con ondas lentas azules recorriéndolo, fondo oscuro. no text.
```
Veo:
```
Push in. Slow blue brain waves roll calmly across the brain. No dialogue.
```

**B-ROLL 13 · manos de mujer que toman el frasco Mentra de la mesada de la cocina · va en el BLOQUE 8 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie en la cocina tomando el frasco de gotero Mentra de la mesada; no mira a cámara, sólo las manos en cuadro, el frasco llena medio cuadro.
```
Veo:
```
Handheld POV. The hand picks up the bottle from the counter. No dialogue.
```

**B-ROLL 14 · manos de hombre que empiezan a destapar el frasco Mentra · va en el BLOQUE 8 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 6**

Nanobanana:
```
ugc, iphone shot. Close-up manos de hombre sentado en la cocina, mesada clara desenfocada, sosteniendo el frasco Mentra cerrado, una mano sobre la tapa por girar; no mira a cámara, sólo las manos en cuadro, el frasco llena medio cuadro.
```
Veo:
```
Handheld POV. The fingers twist the cap and start to unscrew it. No dialogue.
```

**B-ROLL 15 · señora que vuelve a la cama de madrugada y se duerme · va en el BLOQUE 8 · ■ MISMA PERSONA: vuelve en B-ROLL 16**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 66 años, castaño, camisón claro, sentada al borde de la cama de madrugada con la luz tenue de un velador, por acostarse; no mira a cámara, cansada. no text.
```
Veo:
```
Handheld shot. She lies back, pulls the blanket up, closes her eyes and falls asleep. No dialogue.
```

**B-ROLL 16 · la misma señora se estira por la mañana, descansada · va en el BLOQUE 8 · ■ MISMA PERSONA que B-ROLL 15**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 66 años, castaño, camisón claro, acostada boca arriba en su cama por la mañana con luz dorada, ojos entreabiertos, brazos junto al cuerpo; no mira a cámara, aliviada. no text.
```
Veo:
```
Handheld shot. She stretches her arms up with a soft smile. No dialogue.
```

**B-ROLL 17 · señor aliviado tomando algo caliente en su cocina · va en el BLOQUE 9 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 56 años, castaño, remera gris, de pie en su cocina con una taza en la mano, sonríe mirando hacia un costado; no mira a cámara, aliviado. no text.
```
Veo:
```
Handheld shot. He smiles softly and takes a calm sip from the cup. No dialogue.
```

**B-ROLL 18 · señora frente al espejo del hall, sonriendo tranquila · va en el BLOQUE 9 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Plano medio de mujer argentina 55 años, castaño, remera verde oliva, de pie, manos sobre las caderas, frente al espejo del hall de su casa; mira al espejo, no a cámara, sonriente. no text.
```
Veo:
```
Handheld shot. She tilts her head, looks at herself in the mirror and smiles. No dialogue.
```

**B-ROLL 19 · frasco Mentra solo sobre la mesada de mármol de la cocina · va en el BLOQUE 9 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 7**

Nanobanana:
```
ugc, iphone shot. Plano detalle: frasco de gotero Mentra de pie sobre la mesa de madera del comedor, estantería desenfocada al fondo, girado de tres cuartos, luz lateral suave, con la caja Mentra al lado; sin personas.
```
Veo:
```
Macro static shot. Light slides softly over the glass bottle. No dialogue.
```

**B-ROLL 20 · 3D de las células ciliadas de la cóclea meciéndose calmas · va en el BLOQUE 9**

Nanobanana:
```
Render 3d: células ciliadas de la cóclea, pelitos verdes meciéndose suave, fondo oscuro. no text.
```
Veo:
```
Push in. The green hair cells sway gently in a calm rhythm. No dialogue.
```

**B-ROLL 21 · 3D de vasos sanguíneos con glóbulos rojos fluyendo hacia el oído · va en el BLOQUE 9**

Nanobanana:
```
Render 3d: vasos sanguíneos con glóbulos rojos fluyendo hacia el oído, fondo oscuro. no text.
```
Veo:
```
Push in. Red blood cells flow steadily through the vessel. No dialogue.
```

**B-ROLL 22 · 3D del conducto auditivo y el tímpano con ondas turquesas que se calman · va en el BLOQUE 9**

Nanobanana:
```
Render 3d: conducto auditivo y tímpano con ondas turquesas entrando y calmándose, fondo oscuro. no text.
```
Veo:
```
Push in. Turquoise waves enter the ear canal and fade at the eardrum. No dialogue.
```

**B-ROLL 23 · manos de mujer con tres frascos Mentra juntos sobre la mesa del living · va en el BLOQUE 10 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sosteniendo tres frascos de gotero Mentra juntos sobre la mesa del living; no mira a cámara, sólo las manos en cuadro, los frascos llenan medio cuadro.
```
Veo:
```
Handheld POV. The hands lift the three bottles slightly toward the camera. No dialogue.
```

**B-ROLL 24 · mano de hombre que camina por el pasillo con el frasco Mentra colgando · va en el BLOQUE 10 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up mano de hombre de pie que baja el brazo con el frasco de gotero Mentra, en el pasillo de su casa; no mira a cámara, sólo la mano en cuadro, el frasco llena medio cuadro.
```
Veo:
```
Tracking shot. The hand swings the bottle gently while walking down the hallway. No dialogue.
```

**B-ROLL 25 · frasco Mentra sobre piedra oscura, con la placa blanca de las cuotas encima · va en el BLOQUE 10 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 26**

Nanobanana:
```
ugc, iphone shot. Plano detalle: frasco de gotero Mentra apoyado sobre una superficie negra brillante, fondo oscuro liso, ligeramente girado y más cerca de cámara, luz de borde en el vidrio; sin personas.
```
Veo:
```
Macro static shot. The bottle rotates a few degrees under soft rim light. No dialogue.
```

**B-ROLL 26 · frasco Mentra de pie sobre negro con chispas doradas y el sello de garantía · va en el BLOQUE 10 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 25**

Nanobanana:
```
ugc, iphone shot. Plano detalle: frasco de gotero Mentra de pie sobre una superficie negra brillante, fondo oscuro liso, con reflejo y chispas doradas suspendidas; sin personas.
```
Veo:
```
Macro static shot. Golden sparks drift slowly behind the bottle. No dialogue.
```

**B-ROLL 27 · endcard reciclada · va en el BLOQUE 11 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

---

## ESTADO DE LOS CONTROLES

### qa_reno (06-11): TANDA OK — los 5 controles en verde

- **H72** — qa_tanda · qa_cruzado sin repetidas · sync_bloques coincide en las 7 piezas · qa_prompts_imagen sin incumplimientos · guion_vs_cliente verbatim · planos_vs_prompts cada plano con su prompt o declarado fuera (PLANO FUERA) · qa_coherencia 7/7.
- Declarado: léxico («se puede revertir», «más de cinco mil personas», oferta y garantía repetidas entre piezas a propósito), «mirá esto» de c4, «este domingo» de c2 (CONTEXTO VISUAL), texto en b-roll de c4 (despertador 03:15) y c5 (cartel a mano de P65).
- Banco: 3 clips casi idénticos (c4-P02 nervio auditivo 3D, c4-P04 sublingual 3D, c5-P63 manos con el frasco).

---

## CHOQUES DECLARADOS

### Decididos por la coordinación (pieza · qué choca · qué se decidió)

- **c1 · PR01** · la ref vende máscara térmica y mezcla 4 mujeres · se decidió: planos traducidos por función al frasco y al zumbido; una sola narradora de 52, castaña teñida, sin canas.
- **c1 · PR01** · rachas de 3D (15-16, 18-19), plano 6 como split, calle en el plano 8 · se decidió: manda la ref en las rachas; pantalla completa; comedor en vez de lago.
- **c1 · PR01** · placa del cliente (3x2, envío, cuotas, garantía) y hook de 56 caracteres · se decidió: placa con lista ✅ como la ref; hook verbatim en oración, 3 renglones; alternativa corta en la nota.
- **c2 · PR03** · el entrevistador es `VO:` en el guión pero la toma y la ref lo ponen en cuadro · se decidió: en cuadro con su voz (voces + multi_avatar); sin b-roll ni endcard.
- **c2 · PR03** · vereda arbolada · se decidió: galería techada con plantas; anteojos de sol todo el video; señora castaño claro teñido, sin canas.
- **c2 · PR03** · «este domingo» sin cosa en cuadro · se decidió: CONTEXTO VISUAL (referencia de tiempo que cuenta ella).
- **c3 · PR05** · ref 126 s vs nuestro guión ~64 s · se decidió: 32 clips; quedan fuera los 3D repetidos y los planos de relleno; racha de 3 renders 3D (P10, P12, P17) declarada (la ref encadena 9).
- **c3 · PR05** · la ref narra un hombre; el cliente pide señora de 63 · se decidió: Elsa, castaño teñido, sin canas; narrador aparte (sexo a definir por Leandro, default masculino).
- **c3 · PR05** · captura de garantía y calle · se decidió: card de 3 s armada por Claude entre P50 y P53; terraza, cocina y dormitorio sin calle.
- **c4 · PR07** · casting sin edad, ref canosa · se decidió: Dr. Sergio 55, castaño teñido; frasco desde [PRODUCTO 2/4] como pide el cliente.
- **c4 · PR07** · hook sin cartel en la ref · se decidió: cartel inicial verbatim, 3 renglones; despertador «03:15» texto en b-roll declarado; subtítulo estándar de la casa (no la píldora amarilla).
- **c5 · PR09** · ref de 200 s con 13 preguntas vs 5 de nuestro guión · se decidió: planos por posición en el arco; placa 1 del cliente verbatim, placas 2 a 5 PROPUESTAS con la voz del cliente.
- **c5 · PR09** · TEXTO HOOK de 52 caracteres vs tope de cartel · se decidió: verbatim en oración (3 renglones); la versión corta en mayúscula queda de alternativa.
- **c5 · PR09** · P65 de 5,4 s con el cartel a mano vs tope 2,2 s · se decidió: ≤2,2 s con P63 y la médica cubriendo el resto; texto del cartel en la escena (declarado).
- **c6 · PR11** · pizarra ya dibujada · se decidió: 1 madre + 6 derivadas con texto y dibujo en el prompt; hook del cliente como pizarra, no como cartel; sin sublingual 3D (la ref y el guión no lo tienen).
- **c6 · PR11** · estados MES 2 y bloque «después» de la ref · se decidió: se omiten; b-roll «señora despertándose tranquila» manda el cliente.
- **c7 · PR13** · EN PANTALLA vs TEXTO HOOK · se decidió: manda el TEXTO HOOK dentro de la misma burbuja de TikTok, sin cartel aparte; el texto corto queda como alternativa.
- **c7 · PR13** · P21 era un 3D de fondo sin parte del cuerpo · se decidió: sale de los clips y pasa a card de edición a pantalla completa («+5.000 / EN ARGENTINA»).
- **c7 · PR13** · la ref muestra hombres sin camisa; 4 personas y 2 frases del cliente · se decidió: 4 testimonios (57-68 años) con las frases cortadas en 4 tramos verbatim; racha 3D P33-P38 manda la ref; subtítulo estándar SIN caja.

