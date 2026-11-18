# MENTRA — H73 · réplicas de Lean · doc de producción

Las **5 piezas** de H73: réplicas de los winners de «Videos de Lean» (Gonza, O01 · O03 · O05 · O07 · O09), de OTRAS marcas, con el **texto del cliente verbatim**.

> Gemelo del PDF `MENTRA-H73-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — De cada referencia: el orden de los planos, su estilo (fundadora en escritorio, dueño y dueña en el depósito, libreta con cuentas, vasos SÍ/NO), encuadre, subtítulo, cortes y música. El CONTENIDO de cada plano es lo que dice nuestro guión ahí; su producto pasa a **frasco de gotero Mentra**.

**Voz** — Las 5 piezas HABLAN a cámara, una sola persona por pieza: Julieta (42, fundadora en su escritorio), Hernán (51, dueño en el depósito, frasco en la mano desde el hook), Marcela (47, dueña en otro depósito, con 3 imágenes: madre, caja y frasco), Lucía (45, libreta con 5 estados) y Silvia (49, mesa con vasos SÍ/NO, sin b-roll).

**Carteles, cards y rótulos** — Los carteles (hook de c1, c2 y c3 con el TEXTO HOOK del cliente en oración; rótulos «SÍ» / «NO» / «Mentra» y cartel de la oferta de c5) van en **edición**. c5 NO lleva cartel de hook: manda el titular del cliente. Las cards YA están generadas: stickers de c3, caja de preguntas y placa de c4, escudo «60 días» de c5; las de c1 las arma Claude. Llevan texto en el prompt: el cartel manuscrito de c2-P02 y la libreta de c4 (A2, A3 y A4), porque son parte de la escena.

**Cuánto se genera** — 39 bloques de 8 s y 27 clips de b-roll (c1: 4 · c2: 8 · c3: 8 · c4: 7 · c5: 0, toda a-roll). Del banco entra 1 clip casi idéntico (c4-P12, 2 % del video).

## LAS 5 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| H73 · c1 | O01 | Founder a cámara en escritorio | 8 bloques + 4 clips |
| H73 · c2 | O03 | Dueño a cámara | 7 bloques + 8 clips |
| H73 · c3 | O05 | Dueña en el depósito | 9 bloques + 8 clips |
| H73 · c4 | O07 | Caja de preguntas + cuentas | 9 bloques + 7 clips |
| H73 · c5 | O09 | Mujer + vasos SÍ/NO | 6 bloques + 0 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## H73 · c1 · 1 · de O01 — Fundador avisa que hay copias · NIVEL OFERTA (Founder a cámara en escritorio)

Referencia **O01** · Oferta. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h73/O01.jpg`_ — O01 @ 6,4 s · persona habla a cámara · sentado · frente · mira a cámara · mujer (plano 1, 0,0-12,8 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — JULIETA

```
ugc, iphone shot. Mujer argentina 42 años, pelo castaño ondulado a los hombros, camisa de lino verde salvia, sentada en su escritorio con laptop y biblioteca, mira a cámara, manos juntas sobre la mesa, serena, plano medio, no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Julieta | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Julieta | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Julieta | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | Julieta | PRODUCTO 1/3 | **≈8,4 s** habla · 112 fonemas |
| 5 | Julieta | PRODUCTO 2/3 | **≈8,4 s** habla · 112 fonemas |
| 6 | Julieta | PRODUCTO 3/3 | **≈8,7 s** habla · 116 fonemas |
| 7 | Julieta | OFERTA 1/2 | **≈8,5 s** habla · 113 fonemas |
| 8 | Julieta | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Si compraste Mentra en Mercado Libre, pará un momento, puede que no sea el nuestro. Somos el equipo de Mentra. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Grabamos este video porque nos están escribiendo personas que compraron una copia y no les hizo nada. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Y ahora se creen lo que les dijeron siempre, que se tienen que acostumbrar al pitido. **Es una de esas cosas que conviene saber. Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO 1/3**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Y yo te quiero decir que no te tenés que acostumbrar, porque el zumbido en el oído se puede revertir. **Y te lo digo con conocimiento de causa. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 2/3**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Si ya probaste de todo y tenés miedo de que no te funcione, probalo en la única tienda oficial, que es la del link de acá abajo. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,7 s · PRODUCTO 3/3**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Tenés sesenta días para probarlo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. **Eso es lo que quiero que entiendas. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,5 s · OFERTA 1/2**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Y hasta hoy tenés el tres por dos, con envío gratis y tres cuotas sin interés. Y eso una copia no te lo va a dar. **Y esto le pasa a muchísima gente. Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 2/2**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Si no hacés nada, esta noche te vas a acostar otra vez con el pitido en el oído. Tocá el link de acá abajo. **Lo digo con total tranquilidad. Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 4

**B-ROLL 1 · Manos de mujer abren el frasco Mentra · va en el BLOQUE 4 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, POV: close-up manos de mujer sentada a una mesa de cocina, una sostiene el frasco de gotero Mentra y la otra está sobre la tapa, cerrada; el frasco llena medio cuadro; no mira a cámara, sólo las manos.
```
Veo:
```
Handheld POV. The right hand unscrews the cap of the Mentra dropper bottle and lifts it slightly. No dialogue.
```

**B-ROLL 2 · Detalle macro del frasco original · va en el BLOQUE 5 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Plano detalle: macro del frasco de gotero Mentra apoyado sobre una superficie clara y lisa, el frasco llena casi todo el cuadro, la etiqueta de frente y el gotero arriba; sin personas.
```
Veo:
```
Macro static shot. The Mentra dropper bottle stays still while soft light slowly moves across the glass. No dialogue.
```

**B-ROLL 3 · Frasco original junto a un pote genérico · va en el BLOQUE 5 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Plano detalle: sobre un escritorio de madera, el frasco de gotero Mentra apoyado a la izquierda y a la derecha un pote blanco genérico sin etiqueta, uno al lado del otro y de frente; sin personas.
```
Veo:
```
Handheld shot. The camera drifts slowly sideways across both bottles on the desk. No dialogue.
```

**B-ROLL 4 · Manos de mujer sostienen el frasco · va en el BLOQUE 6 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, POV: close-up manos de mujer sentada en un escritorio sosteniendo el frasco de gotero Mentra en vertical a la altura del pecho; el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Handheld POV. The hand raises the Mentra dropper bottle a little and holds it still. No dialogue.
```

---

## H73 · c2 · 2 · de O03 — Dueño saca la última excusa · NIVEL OFERTA (Dueño a cámara)

Referencia **O03** · Oferta. · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h73/O03.jpg`_ — O03 @ 16,5 s · persona habla a cámara · de pie · frente · mira a cámara · hombre (plano 4, 15,5-17,6 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — HERNAN

```
ugc, iphone shot. Hombre argentino 51 años, pelo castaño corto, barba candado, remera gris con delantal azul y credencial, de pie en un depósito con estanterías y autoelevador atrás, mira a cámara, enérgico, frasco de gotero Mentra en la mano.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Hernan | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Hernan | DOLOR | **≈8,7 s** habla · 116 fonemas |
| 3 | Hernan | DOLOR + PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 4 | Hernan | PRODUCTO | **≈8,6 s** habla · 114 fonemas |
| 5 | Hernan | PRODUCTO + OFERTA | **≈8,6 s** habla · 115 fonemas |
| 6 | Hernan | OFERTA 1/2 | **≈8,6 s** habla · 115 fonemas |
| 7 | Hernan | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Hace meses que no se te baja el zumbido en el oído y seguís sin comprarlo. Te hablo yo, el dueño. Vengo a sacarte la última excusa. **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,7 s · DOLOR**
```
[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Ya sé cuál es tu excusa. Probaste de todo y te dijeron que es para siempre, que te tenés que acostumbrar. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR + PRODUCTO**
```
[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Y seguro pensás «¿y si lo pido y a mí no me funciona?». Mirá, no te tenés que acostumbrar, porque el zumbido en el oído se puede revertir. **Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,6 s · PRODUCTO**
```
[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Y para que no tengas más excusas, tenés sesenta días de garantía. Si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · PRODUCTO + OFERTA**
```
[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Acá el que se arriesga soy yo, no vos. Y hoy está tres por dos, así que te llevás tres frascos y pagás dos, que son justo los tres meses de tratamiento. **Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,6 s · OFERTA 1/2**
```
[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Y encima tenés envío gratis a sucursal y tres cuotas sin interés. **Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · OFERTA 2/2**
```
[UGC, MALE, 51, ARGENTINIAN.] Audioline: "Si no hacés nada, esta noche te vas a volver a acostar con el mismo pitido en el oído. La promo es hasta hoy, así que tocá el link de acá abajo. **Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 8

**B-ROLL 1 · Tres frascos con cartel escrito a mano · va en el BLOQUE 5 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Plano detalle: tres frascos de gotero Mentra apoyados en fila sobre una mesada de cocina de granito; delante, un cartel de cartulina blanca escrito a mano con marcador negro: 3X2, ENVÍO GRATIS, 3 CUOTAS. TEXTO SIEMPRE EN ESPAÑOL.
```
Veo:
```
Handheld shot. Slow drift toward the three bottles and the handwritten sign. No dialogue.
```

**B-ROLL 2 · Mano junto al frasco en la mesada · va en el BLOQUE 6 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer junto a un frasco de gotero Mentra sobre una mesada de cocina, los dedos señalan el frasco; el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Handheld shot. Fingers gently gesture toward the bottle on the counter. No dialogue.
```

**B-ROLL 3 · Pareja abrazada en el living · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Plano medio: mujer argentina 57 años, castaño oscuro teñido, y hombre argentino 60 años, castaño, de pie abrazados en el living, manos sobre la espalda del otro; los dos mirando hacia un costado, sonrientes, aliviados. no text.
```
Veo:
```
Handheld shot. The couple sways slightly in their hug, smiling and relaxed. No dialogue.
```

**B-ROLL 4 · Clienta mira el frasco en la mesa · va en el BLOQUE 4 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 5, B-ROLL 6**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 58 años, castaño teñido, sentada en el comedor luminoso, mesa de madera y ventana grande, mira sonriente el frasco de gotero Mentra que sostiene con las dos manos; no mira a cámara, tranquila.
```
Veo:
```
Handheld shot. She turns the bottle slowly in her hands, smiling. No dialogue.
```

**B-ROLL 5 · Clienta deja el frasco en la cocina · va en el BLOQUE 4 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 4**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 62 años, castaño claro teñido, de pie en el comedor luminoso, mesa de madera y ventana grande, apoya un frasco de gotero Mentra sobre la mesa; de perfil, no mira a cámara, serena.
```
Veo:
```
Handheld shot. She sets the bottle down on the table and relaxes her shoulders. No dialogue.
```

**B-ROLL 6 · Hombre duda con el frasco en la mesa · va en el BLOQUE 3 · ■ MISMA PERSONA que B-ROLL 7 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 4**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 56 años, castaño teñido, remera polo azul, sentado en el comedor luminoso, mesa de madera y ventana grande, mira el frasco de gotero Mentra que sostiene, no mira a cámara, pensativo.
```
Veo:
```
Handheld shot. He studies the bottle in his hands, hesitating, then tilts it slightly. No dialogue.
```

**B-ROLL 7 · Hombre en el baño de noche · va en el BLOQUE 7 · Si no hacés nada, **esta noche te vas a volver a acostar con el mismo pitido** en el oído. · ■ MISMA PERSONA: vuelve en B-ROLL 6 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 8**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 56 años, pijama a cuadros, de pie en el baño, lavatorio blanco y cortina de ducha clara, de noche, de perfil mira el frasco de gotero Mentra que sostiene, no mira a cámara, preocupado.
```
Veo:
```
Handheld shot. He holds the bottle at chest height, looking at it, pensive. No dialogue.
```

**B-ROLL 8 · Hombre abre el frasco · va en el BLOQUE 7 · ■ DERIVADA de B-ROLL 7 · ■ MISMO ESPACIO que B-ROLL 7**

Nanobanana:
```
Sobre «B-ROLL 7»: plano más cerrado en el baño, lavatorio blanco y cortina de ducha clara, el frasco con la tapa todavía cerrada y su mano encima; la otra mano lo sostiene; mira el frasco, no a cámara.
```
Veo:
```
Handheld shot. He unscrews the cap and lifts the dropper slightly, mouth closed. No dialogue.
```

---

## H73 · c3 · 3 · de O05 — Dueña eufórica anuncia el pack · NIVEL OFERTA (Dueña en el depósito)

Referencia **O05** · Oferta. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h73/O05.jpg`_ — O05 @ 33,5 s · persona habla a cámara · de pie · frente · mira a cámara · mujer (plano 10, 32,9-34,0 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — MARCELA

```
ugc, iphone shot. Mujer argentina 47 años, castaño oscuro teñido en colita, buzo azul marino, de pie en un depósito con estanterías naranjas y fardos negros, mira a cámara, entusiasmada, puño en alto. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — MARCELACAJA · derivada

```
Sobre «Marcela»: sostiene con los dos brazos una caja de cartón abierta con tres frascos de gotero Mentra, sonriente, sin el puño en alto.
```

### PROMPT DE IMAGEN (Nanobanana) — MARCELAFRASCO · derivada

```
Sobre «Marcela»: sostiene un frasco de gotero Mentra en la mano izquierda y señala hacia abajo con la derecha, sonriente.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Marcela | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Marcela | HOOK + DOLOR | **≈8,5 s** habla · 113 fonemas |
| 3 | Marcela | DOLOR 1/2 | **≈8,6 s** habla · 114 fonemas |
| 4 | Marcela | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 5 | Marcela | OFERTA 1/5 | **≈8,5 s** habla · 113 fonemas |
| 6 | Marcela | OFERTA 2/5 | **≈8,4 s** habla · 112 fonemas |
| 7 | Marcela | OFERTA 3/5 | **≈8,4 s** habla · 112 fonemas |
| 8 | Marcela | OFERTA 4/5 | **≈8,4 s** habla · 112 fonemas |
| 9 | Marcela | OFERTA 5/5 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Estamos a las piñas con las inspectoras, por Mentra, y hay que vaciar todo el depósito. **Esto lo tendría que saber todo el mundo. Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,5 s · HOOK + DOLOR**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Tenemos quince días para vaciarlo porque nos van a rescindir el contrato, se terminó el chiste. ¿Y cuál es el plan para vaciar el depósito? **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,6 s · DOLOR 1/2**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "¿Te acordás de Mentra? Más de cinco mil personas en Argentina ya la usan para bajar el zumbido en el oído. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR 2/2**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Y ya sé lo que estás pensando, porque a vos te dijeron que es para siempre. Seguro te preguntás «¿y si a mí no me funciona?». **Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · OFERTA 1/5**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Escuchame bien, que el zumbido en el oído se puede revertir y no te tenés que acostumbrar. **Y te lo digo con conocimiento de causa. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · OFERTA 2/5**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Y para que te quedes tranquilo, tenés sesenta días de garantía. Si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. **Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · OFERTA 3/5**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Así que hoy te llevás el pack de tres frascos y pagás dos, que son justo los tres meses de tratamiento. **Es algo que casi nadie te explica. De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 4/5 · imagen: MarcelaFrasco**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Y encima tenés envío gratis a sucursal y tres cuotas sin interés. **Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 5/5 · imagen: MarcelaFrasco**
```
[UGC, FEMALE, 47, ARGENTINIAN.] Audioline: "Si no hacés nada, vas a brindar a las doce con el mismo pitido en el oído. Es hasta hoy nada más, así que tocá el link de acá abajo. **No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 8

**B-ROLL 1 · Frasco Mentra en bodegón junto a la ventana · va en el BLOQUE 3 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Plano detalle: un frasco de gotero Mentra apoyado sobre una mesa de madera clara junto a una ventana con luz de día; el frasco llena medio cuadro.
```
Veo:
```
Macro static shot. Soft daylight shifts slowly across the bottle. No dialogue.
```

**B-ROLL 2 · Cóclea en 3D: células ciliadas irritadas · OFERTA 1/2**

Nanobanana:
```
Render 3d: cóclea del oído interno en primer plano con sus células ciliadas brillando naranja intenso, partículas luminosas alrededor, fondo oscuro. no text.
```
Veo:
```
Push in. The glowing hair cells slowly calm from bright orange to a soft dim glow. No dialogue.
```

**B-ROLL 3 · Manos sirviendo té en la cocina · OFERTA 2/2**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie en la cocina, una mano sostiene una taza y la otra una tetera inclinada sobre la taza todavía vacía; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld shot. She pours tea slowly into the cup, calm and unhurried. No dialogue.
```

**B-ROLL 4 · Señora tranquila en su living · OFERTA 2/2**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 64 años, castaño rojizo teñido, pelo corto, pulóver crudo y jeans, de pie en su living con plantas y una biblioteca, mira a cámara, sonriente, tranquila. no text.
```
Veo:
```
Handheld shot. She takes a slow step toward the camera, smiling calmly. No dialogue.
```

**B-ROLL 5 · Manos con el frasco en el baño · OFERTA 2/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie en el baño sosteniendo un frasco de gotero Mentra con la tapa cerrada sobre el lavatorio; el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Handheld shot. Her fingers turn the bottle slowly to show it. No dialogue.
```

**B-ROLL 6 · Manos con el frasco junto a un vaso de agua · va en el BLOQUE 6 · Si vos no notás que baja, **te vamos a devolver todo el dinero sin excusas**. · ■ DERIVADA de B-ROLL 5**

Nanobanana:
```
Sobre «B-ROLL 5»: un vaso de agua sobre el lavatorio, junto a las manos y al frasco con la tapa todavía cerrada.
```
Veo:
```
Handheld shot. She unscrews the cap of the bottle beside the glass, mouth out of frame. No dialogue.
```

**B-ROLL 7 · Manos sirviendo espumante en la mesa de fin de año · va en el BLOQUE 9**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sobre la mesa de fin de año, luces cálidas de fondo, una botella de espumante apoyada en el borde de una copa vacía; no mira a cámara, sólo las manos. no text.
```
Veo:
```
Handheld shot. Sparkling wine pours slowly into the glass, bubbles rising. No dialogue.
```

**B-ROLL 8 · Fondo dorado con tres frascos para la placa de oferta · va en el BLOQUE 8 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Plano detalle: tres frascos de gotero Mentra apoyados juntos sobre un pedestal blanco, fondo dorado cálido con rayos de luz que bajan desde arriba.
```
Veo:
```
Handheld shot. Slow drift toward the three bottles as the golden light rays shimmer. No dialogue.
```

---

## H73 · c4 · 4 · de O07 — Objeción «es caro» con cuentas · NIVEL OFERTA (Caja de preguntas + cuentas)

Referencia **O07** · Oferta. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h73/O07.jpg`_ — O07 @ 8,7 s · persona habla a cámara · sentado · frente · mira a cámara · mujer (plano 3, 8,1-9,2 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — LUCIA

```
ugc, iphone shot. Mujer argentina 45 años, castaño oscuro lacio suelto, campera negra, sentada al escritorio, frasco de gotero Mentra a la izquierda, libreta en blanco al frente y lapicera en la mano; mira a cámara; estantes atrás.
```

### PROMPT DE IMAGEN (Nanobanana) — LUCIACUENTA · derivada

```
Sobre «Lucia»: la libreta muestra escrito a mano en letras grandes $77.990 ÷ 90 días =; la lapicera apoyada en la hoja; ella mira a cámara. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — LUCIACAFE · derivada

```
Sobre «Lucia»: la libreta muestra escrito a mano $77.990 ÷ 90 días = menos de $900 por día, y debajo un dibujo a mano de una taza de café tachada con una X; ella mira a cámara. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — LUCIAGARANTIA · derivada

```
Sobre «Lucia»: la libreta muestra $77.990 ÷ 90 días = menos de $900 por día, la taza de café tachada y debajo escrito a mano 60 días encerrado en un círculo; ella mira a cámara, sonriente. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — LUCIABOTON · derivada

```
Sobre «Lucia»: libreta cerrada a un costado, ella mira a cámara, sonriente, y señala hacia abajo con la mano derecha; el frasco Mentra sigue a la izquierda.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Lucia | HOOK | **≈8,8 s** habla · 117 fonemas |
| 2 | Lucia | DOLOR 1/3 | **≈8,8 s** habla · 117 fonemas |
| 3 | Lucia | DOLOR 2/3 | **≈8,4 s** habla · 112 fonemas |
| 4 | Lucia | DOLOR 3/3 | **≈8,4 s** habla · 112 fonemas |
| 5 | Lucia | DOLOR + PRODUCTO | **≈8,6 s** habla · 114 fonemas |
| 6 | Lucia | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | Lucia | PRODUCTO 2/2 | **≈8,4 s** habla · 112 fonemas |
| 8 | Lucia | OFERTA 1/2 | **≈9,4 s** habla · 125 fonemas |
| 9 | Lucia | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,8 s · HOOK**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Me interesó comprar Mentra, pero me pareció caro el precio. Te entiendo, pero para que hagamos las cuentas juntas, porque cuando las ves cambia todo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,8 s · DOLOR 1/3**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Mirá, ya gastaste en la consulta, en el lavado de oídos y en la pastilla para dormir. Y encima te dijeron que es para siempre, que te tenés que acostumbrar." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/3**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Así que es normal que pienses que vas a tirar la plata otra vez. Pero hagamos las cuentas. **Esto lo tendría que saber todo el mundo. Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR 3/3**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Con el tres por dos te llevás tres frascos por setenta y siete mil novecientos noventa pesos, y te duran tres meses. **Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · DOLOR + PRODUCTO**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Eso te sale menos de novecientos pesos por día, menos que un café. Por eso tenés sesenta días de garantía. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. **Y te lo digo con conocimiento de causa. Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 2/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Y la verdad es que no te tenés que acostumbrar, porque el zumbido en el oído se puede revertir. **Es algo que casi nadie te explica. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈9,4 s · OFERTA 1/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Y acordate que pagás dos y te llevás tres, con envío gratis, y lo podés pagar en tres cuotas sin interés de veinticinco mil novecientos noventa y siete pesos." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 2/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Eso sí, la oferta es solo hasta hoy. Si no hacés nada, esta noche vas a seguir con el mismo pitido en el oído. Así que tocá el link de acá abajo. **Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 6

**B-ROLL 1 · Lo que ya compraste: pastillas, blíster y gotas · va en el BLOQUE 2**

Nanobanana:
```
ugc, iphone shot. Vista cenital sobre una mesa de madera: un pote blanco de pastillas para dormir, un blíster de cápsulas y un frasquito de gotas para los oídos, todo sin marca; no text.
```
Veo:
```
Handheld shot. Slow drift left over the pill tub, the blister pack and the ear drops. No dialogue.
```

**B-ROLL 2 · Mujer resignada en la cocina · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 55 años, castaño claro recogido, buzo gris, sentada a la mesa de la cocina de noche, mira el celular, no mira a cámara, resignada; una taza de té sin tocar.
```
Veo:
```
Handheld shot. She sighs, lowers the phone slowly and stares at the table. No dialogue.
```

**B-ROLL 3 · Manos comparando potes en la farmacia · va en el BLOQUE 3**

Nanobanana:
```
ugc, POV: close-up manos de mujer sosteniendo un pote blanco de pastillas y un blíster de cápsulas en una farmacia, comparándolos; no mira a cámara, sólo las manos en cuadro. no text. plano muy cercano, like snapshot low-angle.
```
Veo:
```
Handheld POV. The hands slowly tilt the pill tub and the blister pack to compare them. No dialogue.
```

**B-ROLL 4 · Manos muestran el frasco Mentra · va en el BLOQUE 5 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie en un dormitorio, sostienen con las dos manos un frasco Mentra frente a cámara, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Handheld shot. The hands turn the bottle slightly toward the camera. No dialogue.
```

**B-ROLL 5 · Células ciliadas de la cóclea recuperan brillo · va en el BLOQUE 7**

Nanobanana:
```
Render 3d: corte de la cóclea del oído interno, hileras de células ciliadas curvadas que recuperan un brillo ámbar y se enderezan, fondo oscuro, no text.
```
Veo:
```
Push in. The hair cells slowly regain their amber glow and straighten. No dialogue.
```

**B-ROLL 6 · Manos abren el frasco Mentra · va en el BLOQUE 7 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 7**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sobre una mesa de madera rústica, ventana desenfocada al fondo, una mano sostiene un frasco Mentra cerrado y la otra la tapa; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Handheld shot. One hand unscrews the cap and lifts it off. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 7** · Frasco Mentra y gotero en primer plano · va en el BLOQUE 7 · **■ PRODUCTO MENTRA** · **■ MISMO ESPACIO que B-ROLL 6** | **DEL BANCO** (no se genera) — Una mano sostiene un gotero y deja caer una gota de líquido transparente sobre una mesa de madera junto a un frasco de Mentra Labs. |

---

## H73 · c5 · 5 · de O09 — Ráfaga de preguntas sí o no · NIVEL OFERTA (Mujer + vasos SÍ/NO)

Referencia **O09** · Oferta. · **6 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h73/O09.jpg`_ — O09 @ 21,0 s · persona habla a cámara · sentado · frente · mira a cámara · mujer (plano 4, 17,4-24,5 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — SILVIA

```
ugc, iphone shot. Mujer argentina 49 años, castaño oscuro largo ondulado, musculosa lila, sentada a la mesa del comedor, mira a cámara, sonriente; ficha blanca sobre dos vasos, amarillo y rosa, y frasco Mentra en la mesa; reloj atrás.
```

### PROMPT DE IMAGEN (Nanobanana) — SILVIAFRASCO · derivada

```
Sobre «Silvia»: en lugar de la ficha, la mano derecha levanta el frasco Mentra a la altura del pecho; en la mesa ya no hay frasco.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 6 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Silvia | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Silvia | DOLOR | **≈8,4 s** habla · 112 fonemas |
| 3 | Silvia | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | Silvia | PRODUCTO 2/2 | **≈8,4 s** habla · 112 fonemas |
| 5 | Silvia | OFERTA 1/2 | **≈8,6 s** habla · 114 fonemas |
| 6 | Silvia | OFERTA 2/2 | **≈8,7 s** habla · 116 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "¿Ayuda a bajar el zumbido en el oído? Sí. ¿Tenés que hacer ejercicio? No. ¿Ayuda a dormir mejor? Sí. **Esto lo tendría que saber todo el mundo. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR**
```
[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "¿Ya probaste de todo y te dijeron que es para siempre? Sí, a mí también me lo dijeron. ¿Y si a vos tampoco te funciona? **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "Si vos no notás que baja en sesenta días, te vamos a devolver todo el dinero sin excusas. ¿Te tenés que acostumbrar al pitido? **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO 2/2**
```
[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "No, porque el zumbido en el oído se puede revertir. ¿Lo usan más de cinco mil personas en Argentina? Sí, y ya lo usan para bajarlo. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · OFERTA 1/2**
```
[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "¿Llevás tres y pagás dos? Sí, y te alcanza para los tres meses de tratamiento. ¿Tenés envío gratis y tres cuotas sin interés? Sí, las dos cosas. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,7 s · OFERTA 2/2**
```
[UGC, FEMALE, 49, ARGENTINIAN.] Audioline: "¿Vas a seguir acostándote con el mismo pitido en el oído? No, ya no. Así que esto es Mentra, y el tres por dos es solamente hasta hoy. Tocá el link de acá abajo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

---

## ESTADO DE LOS CONTROLES

### qa_reno (06-11): TANDA OK — los 5 controles en verde

- **H73** — qa_tanda (4 dinámicas distintas) · qa_cruzado sin repetidas · sync_bloques coincide en las 5 piezas · qa_prompts_imagen sin incumplimientos · guion_vs_cliente verbatim · planos_vs_prompts cada plano con su prompt o declarado fuera (PLANO FUERA) · qa_coherencia 5/5.
- Declarado: excepción de bases/dinámica/gemelos/largo/registro y texto del cliente (léxico repetido entre piezas a propósito); TEXTO EN B-ROLL DECLARADO en c2-P02 (cartel manuscrito) y en las imágenes de la libreta de c4.
- Banco: 1 clip casi idéntico al prompt (c4-P12, frasco Mentra con gotero afuera y gota rosa).

---

## CHOQUES DECLARADOS

### Decididos por la coordinación (una línea por choque: pieza · qué choca · qué se decidió)

- **c1 · O01** · tope de cartel vs texto del cliente verbatim (hook de 61 caracteres) · se decidió: manda el cliente, 3 renglones ≤22; la versión corta en mayúscula queda como alternativa.
- **c1 · O01** · la ref muestra cómo se hace el producto (diapasón, acero) · se decidió: traducido por función (original reconocible, original vs copia, garantía).
- **c1 · O01** · el sello de garantía cierra la ref; acá va en [PRODUCTO 3/3] · se decidió: el cierre queda en a-roll con la card de la tienda y «Tocá acá abajo»; inserts de la ref = cards, sin nombre de sitio ni Mercado Libre.
- **c1 · O01** · casting sin dato en el texto · se decidió: manda la ref, Julieta mujer de 42; si Gonza graba, el prompt de avatar se saltea.
- **c2 · O03** · Gemma marcó planos del dueño como b-roll · se decidió: mandan los cuadros (5 planos de a-roll).
- **c2 · O03** · garantía de 30 días en la ref vs 60 del cliente · se decidió: manda el cliente, 60 días.
- **c2 · O03** · cartel manuscrito vs «ningún prompt pide texto» · se decidió: el cartel «3X2 / ENVÍO GRATIS / 3 CUOTAS» va dentro de la imagen de P2 (declarado), sin «no text.».
- **c2 · O03** · pareja abrazada de la ref por tema sexual; hombre con canas; magnesio · se decidió: alivio del zumbido en pareja, hombre castaño teñido de 56 (el mismo en P9, P11 y P12), producto = frasco de gotero Mentra.
- **c3 · O05** · caja con 4 frascos al 12-19 s en la ref vs [OFERTA 3/5] del cliente con 3 · se decidió: manda el cliente (TOMA); manos libres el resto.
- **c3 · O05** · LiPo, ingredientes y «metabolismo»; placa «2x1» y garantía 30 días · se decidió: traducido por función (cóclea 3D, calma, brindis); placa «3X2» y «60 días».
- **c3 · O05** · P23 antes que P25 en la ref · se decidió: el brindis va después, en [OFERTA 5/5]; portón abierto sin calle a la vista.
- **c3 · O05** · hook de 4 renglones posible · se decidió: 3 renglones ≤22; versión corta en mayúscula como alternativa.
- **c4 · O07** · EN PANTALLA vs TEXTO HOOK · se decidió: manda el TEXTO HOOK dentro de la misma caja de preguntas (sin cartel aparte); el texto corto es la alternativa.
- **c4 · O07** · la pantalla del guión llegó cortada («7.990 ÷ 90 días = menos de 00») · se decidió: cifras de la voz del cliente ($77.990 · menos de $900 por día · 3 cuotas de $25.997).
- **c4 · O07** · la libreta se lee pero la ref no la muestra · se decidió: texto DENTRO de las imágenes A2, A3 y A4 (declarado), 5 imágenes con corte seco; el corte A3→A4 queda entre bloques.
- **c5 · O09** · titular del cliente vs cartel inicial del TEXTO HOOK · se decidió: manda el titular; en pantalla sólo «Mentra», «SÍ ✅» y «NO ❌».
- **c5 · O09** · gotero sobre los vasos en la ref; rótulos superpuestos · se decidió: ficha blanca (pedido del cliente), rótulos como carteles de edición, vasos sin texto.
- **c5 · O09** · casting «55+» de Gonza vs ~45 de la ref · se decidió: manda la ref, Silvia de 49; el cliente pone 6 fichas en ~65 s y las respuestas de [OFERTA] van sin ficha.
- **Tanda** · nombres y edades distintos entre piezas (Julieta 42 · Hernán 51 · Marcela 47 · Lucía 45 · Silvia 49; Norma 64 en el b-roll) · sin canas, sin calle.

