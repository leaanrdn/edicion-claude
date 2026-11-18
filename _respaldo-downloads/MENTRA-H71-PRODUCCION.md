# MENTRA — H71 · réplicas de Lean · doc de producción

Las **7 piezas** de H71: réplicas de los winners de «Videos de Lean» (Gonza, S11 · S13 · S15 · S17 · S19 · S21 · S23), de OTRAS marcas, con el **texto del cliente verbatim**.

> Gemelo del PDF `MENTRA-H71-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — De cada referencia: el orden de los planos, su estilo (entrevista, consulta, diario, comentarios, relato, médico con 3D, pizarra), encuadre, subtítulo, cortes y música. El CONTENIDO de cada plano es lo que dice nuestro guión ahí; su producto pasa a **frasco de gotero Mentra**.

**Voz** — c1 (entrevista): médico de 58 y entrevistadora de 30, **los dos en cuadro** con su propia voz. c2 (consulta): médico de 52 en cuadro; esposa (45) y paciente (48) en **voz en off** sobre b-roll mudo de su escena. c3 (hombre 56, selfie con 5 etapas), c4 (médica 42), c5 (hombre 63, selfie), c6 (médico 42) y c7 (médico 61 con 5 estados de pizarra) HABLAN a cámara.

**Carteles, cards y rótulos** — Los carteles (placas, «Día 1 / Semana 2 / Semana 4», placa roja fija de c6, placa amarilla de c7, «ME DIAGNOSTICARON» de c5) van en **edición**, con el texto del cliente verbatim. Las cards YA están generadas: Instagram en c1, WhatsApp en c3, 4 de TikTok en c4. Sólo la pizarra de c7 lleva texto en el prompt de imagen, porque es parte de la escena.

**Cuánto se genera** — 53 bloques de 8 s y 97 clips de b-roll; c7 es toda a-roll (0 b-roll, 5 imágenes de pizarra). Del banco entran 4 clips casi idénticos (≤ 3 % de cada video).

## LAS 7 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| H71 · c1 | S11 | Entrevista a médico | 8 bloques + 6 clips |
| H71 · c2 | S13 | Consulta médica en diálogo | 7 bloques + 18 clips |
| H71 · c3 | S15 | Diario de prueba | 8 bloques + 16 clips |
| H71 · c4 | S17 | Médica a cámara + comentarios | 8 bloques + 12 clips |
| H71 · c5 | S19 | Historia en primera persona | 7 bloques + 30 clips |
| H71 · c6 | S21 | 3D médico + médico a cámara | 7 bloques + 15 clips |
| H71 · c7 | S23 | Médico + pizarra dibujada | 8 bloques + 0 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## H71 · c1 · 1 · de S11 — Médico puntúa del 1 al 10 · NIVEL SOLUCIÓN (Entrevista a médico)

Referencia **S11** · Solución. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S11.jpg`_ — S11 @ 16,7 s · persona full · sentado · frente · no mira a cámara · hombre (plano 1 de 16).

### PROMPT DE IMAGEN (Nanobanana) — MEDICO

```
ugc, iphone shot. Hombre argentino 58 años, calvo, guardapolvo blanco, sentado en un consultorio junto a una mujer argentina de 30 años de blazer negro que le acerca un micrófono; él no mira a cámara, sereno. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — MEDICOFRASCO · derivada

```
Sobre «Medico»: frasco de gotero Mentra en su mano derecha, a la altura del pecho; la entrevistadora sin cambios.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Medico | HOOK 1/2 | **≈8,6 s** habla · 114 fonemas |
| 2 | Medico | HOOK 2/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Medico | DOLOR 1/2 | **≈8,9 s** habla · 119 fonemas |
| 4 | Medico | DOLOR 2/2 | **≈8,6 s** habla · 115 fonemas |
| 5 | Medico | PRODUCTO 1/2 | **≈8,6 s** habla · 115 fonemas |
| 6 | Medico | PRODUCTO 2/2 | **≈8,7 s** habla · 116 fonemas |
| 7 | Medico | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 8 | Medico | OFERTA 2/2 | **≈8,5 s** habla · 113 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK 1/2**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "VO: Doctor, ¿qué es mejor para el hombre que ya no se banca el zumbido en el oído? ¿La pastillita para dormir o algún ruido blanco de internet? **De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · HOOK 2/2**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Ninguno. De todo lo que se vende hoy en día, solo una cosa se lleva un diez. Las otras son una porquería. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,9 s · DOLOR 1/2**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "VO: ¿Y la pastillita para dormir? / A: A esa le doy un dos, porque te duerme, pero te despertás con el mismo pitido. **Es una de esas cosas que conviene saber. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,6 s · DOLOR 2/2**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "VO: ¿Y lo que te dicen todos, que te tenés que acostumbrar? / A: A eso le doy un cero, porque el zumbido en el oído se puede revertir. **Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · PRODUCTO 1/2**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "VO: ¿Y quién se lleva el diez? / A: El diez se lo lleva Mentra, porque tiene ginkgo biloba, que hace que le llegue más sangre al oído. **Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,7 s · PRODUCTO 2/2**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "A: Y así ese ruido se va bajando de a poco. / VO: ¿Y en cuánto tiempo se nota? / A: Por lo general, a las dos semanas ya estás durmiendo mucho mejor. **Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · OFERTA 1/2**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Y encima tenés sesenta días de garantía. Si vos no notás que baja, te van a devolver todo el dinero sin excusas. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · OFERTA 2/2**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Pero si no hacés nada, esta noche vas a apagar la luz con el mismo pitido en el oído. Tocá el link de acá abajo. **Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 5

**B-ROLL 1 · render 3D de sangre fluyendo por un vaso que llega al oído · va en el BLOQUE 5**

Nanobanana:
```
Render 3d: interior de un vaso sanguíneo que llega al oído interno, glóbulos rojos fluyendo hacia la cámara por una pared rosada y brillante, tonos rojos y rosados, fondo oscuro, no text.
```
Veo:
```
Push in. Red blood cells flow steadily through the vessel toward the camera, the wall pulsing gently. No dialogue.
```

**B-ROLL 2 · render 3D de la cóclea con ondas azules que se aquietan · va en el BLOQUE 6**

Nanobanana:
```
Render 3d: cóclea del oído interno vista de cerca, con ondas azules luminosas agitadas recorriendo las células ciliadas, tonos azul y violeta, fondo oscuro, no text.
```
Veo:
```
Push in. The agitated blue waves slowly settle into a calm smooth glow along the cochlea. No dialogue.
```

**B-ROLL 3 · render 3D del nervio auditivo con destellos dorados parejos · va en el BLOQUE 6**

Nanobanana:
```
Render 3d: fibra del nervio auditivo vista de cerca, con destellos dorados que pulsan de forma pareja, tonos dorado y ámbar, fondo oscuro, no text.
```
Veo:
```
Push in. Golden pulses travel smoothly along the nerve fiber, steady and calm. No dialogue.
```

**B-ROLL 4 · cliente real en la cocina cierra los ojos y asiente con el frasco · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone selfie shot. Close-up de hombre argentino 50 años sentado a la mesa de una cocina, pelo castaño oscuro despeinado, barba corta, remera gris oscura; mira a cámara, tranquilo, el frasco de gotero Mentra llena medio cuadro.
```
Veo:
```
Handheld shot. He closes his eyes and nods slowly, holding the dropper bottle up. No dialogue.
```

**B-ROLL 5 · cliente real en una galería con pared de ladrillo muestra el frasco · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone selfie shot. Close-up de hombre argentino 48 años de pie en la galería techada de su casa, pared de ladrillo, pelo oscuro, barba candado, polo azul; mira a cámara, tranquilo, el frasco de gotero Mentra llena medio cuadro.
```
Veo:
```
Handheld shot. He lifts the dropper bottle beside his face and gives one small firm nod. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 6** · cliente real con lentes muestra el frasco a cámara · va en el BLOQUE 7 | **DEL BANCO** (no se genera) — Un hombre con camisa azul sonríe y muestra un frasco de Mentra Labs a la cámara en una oficina luminosa. |

---

## H71 · c2 · 2 · de S13 — Familiar lo lleva al médico · NIVEL SOLUCIÓN (Consulta médica en diálogo)

Referencia **S13** · Solución. · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S13.jpg`_ — S13 @ 23,7 s · persona habla a cámara · de pie · frente · mira a cámara · hombre (plano 7, 22,5-24,9 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 22,5 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S13-P01-LOS-TRES-CALLADOS.jpg`_ — **B-ROLL 1** · los tres en el consultorio, ella mira al médico, él se toca el cuello · S13 @ 3,95 s (0-7,9 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S13-endcard.jpg`_ — **B-ROLL 18** · placa final de la oferta · S13 @ 112,1 s (110,6-113,1 s)

### PROMPT DE IMAGEN (Nanobanana) — RAMIRO

```
ugc, iphone shot. Hombre argentino 52 años, médico de guardapolvo blanco y estetoscopio, pelo castaño claro y barba corta, sentado tras un escritorio en el consultorio, frente a una pareja sentada; no mira a cámara, seguro y sereno. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — RAMIROFRASCO · derivada

```
Sobre «Ramiro»: frasco de gotero Mentra apoyado sobre el escritorio, a su izquierda.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Ramiro | HOOK | **≈8,6 s** habla · 115 fonemas |
| 2 | Ramiro | DOLOR | **≈8,6 s** habla · 115 fonemas |
| 3 | Ramiro | DOLOR + PRODUCTO | **≈8,6 s** habla · 115 fonemas |
| 4 | Ramiro | PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 5 | Ramiro | PRODUCTO + OFERTA | **≈9,0 s** habla · 120 fonemas |
| 6 | Ramiro | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | Ramiro | OFERTA 2/2 | **≈8,7 s** habla · 116 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK**
```
[UGC, MALE, 52, ARGENTINIAN.] Audioline: "VO: Doctor, tiene un zumbido en el oído hace meses. Lo traje yo porque él solo no iba a venir. Hace meses que no se le va y no lo quiere hablar con nadie. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,6 s · DOLOR**
```
[UGC, MALE, 52, ARGENTINIAN.] Audioline: "A: ¿Qué probaron? / VO: Probó con la radio, con el ventilador y con pastillas para dormir. Y en todos lados le dijeron que se tiene que acostumbrar. **Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,6 s · DOLOR + PRODUCTO**
```
[UGC, MALE, 52, ARGENTINIAN.] Audioline: "VO: Yo ya me estaba resignando, doctor. / A: No, no se tiene que acostumbrar, porque el zumbido en el oído se puede revertir. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO**
```
[UGC, MALE, 52, ARGENTINIAN.] Audioline: "Lo que sirve es el ginkgo biloba, que hace que le llegue más sangre al oído, y así el ruido se va bajando. Y eso lo tiene Mentra. **Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈9,0 s · PRODUCTO + OFERTA**
```
[UGC, MALE, 52, ARGENTINIAN.] Audioline: "VO: ¿Y cuándo lo va a notar? / A: Por lo general, a las dos semanas ya está durmiendo mucho mejor. / VO: ¿Y si no me sirve? **Esto lo tendría que saber todo el mundo. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · OFERTA 1/2**
```
[UGC, MALE, 52, ARGENTINIAN.] Audioline: "Para eso tenés sesenta días de garantía. Si vos no notás que baja, te van a devolver todo el dinero sin excusas. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,7 s · OFERTA 2/2**
```
[UGC, MALE, 52, ARGENTINIAN.] Audioline: "Y si no hacés nada, esta noche vas a dar vueltas otra vez con el pitido en el oído. Tocá el link de acá abajo. **Es una de esas cosas que conviene saber. Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 18

**B-ROLL 1 · los tres en el consultorio, ella mira al médico, él se toca el cuello · va en el BLOQUE 1 · ■ MISMO ESPACIO que el A-ROLL**

Nanobanana:
```
ugc, iphone shot. Plano medio en un consultorio: mujer argentina 45 años sentada junto a su marido argentino de 48 que se toca el cuello, ambos mirando al médico de guardapolvo; manos de ella sobre las piernas, preocupados. no text.
```
Veo:
```
Handheld shot. The wife looks worriedly at the doctor while her husband rubs his neck. No dialogue.
```

**B-ROLL 2 · él despierto de madrugada con el ventilador prendido y la mano en el oído · va en el BLOQUE 2 · ■ MISMO ESPACIO: vuelve en B-ROLL 7, B-ROLL 11**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 48 años acostado de noche en la cama con un ventilador prendido en la mesa de luz, se lleva la mano al oído; no mira a cámara, agobiado. no text.
```
Veo:
```
Handheld shot. He turns restlessly in bed and presses his hand against his ear. No dialogue.
```

**B-ROLL 3 · 3D del oído con las ondas del zumbido · va en el BLOQUE 3**

Nanobanana:
```
Render 3d: cabeza humana transparente de perfil con el oído resplandeciendo en ámbar y ondas de sonido que entran al canal auditivo; fondo oscuro. no text.
```
Veo:
```
Push in. Camera glides from the glowing head profile into the ear canal as amber sound waves pulse. No dialogue.
```

**B-ROLL 4 · ella mira a su marido, él baja la vista; el médico escucha · va en el BLOQUE 2 · ■ MISMO ESPACIO que el A-ROLL**

Nanobanana:
```
ugc, iphone shot. Plano medio: mujer argentina 45 años sentada en el consultorio, mirando preocupada a su marido de 48, que baja la vista, manos sobre las piernas; al fondo el médico escucha. no text.
```
Veo:
```
Handheld shot. She glances at her husband with worry while he lowers his eyes. No dialogue.
```

**B-ROLL 5 · él agotado en la cocina con una taza de café · va en el BLOQUE 7**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 48 años sentado en la cocina frente a una taza de café, ojeras, mirada perdida; no mira a cámara, resignado y agotado. no text.
```
Veo:
```
Handheld shot. He stares blankly at the mug, then rubs his tired eyes slowly. No dialogue.
```

**B-ROLL 6 · él duda, mira al médico; ella a su lado · va en el BLOQUE 5 · ■ MISMO ESPACIO que el A-ROLL**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 48 años sentado en el consultorio con la mirada baja, luego mira al médico, su esposa Mujer argentina 45 años a su lado; no mira a cámara, dudoso y cansado. no text.
```
Veo:
```
Handheld shot. He lowers his gaze, hesitates, then looks up toward the doctor. No dialogue.
```

**B-ROLL 7 · él despierto de madrugada con la radio prendida · va en el BLOQUE 2 · Probó con la radio**, con el ventilador y con pastillas para dormir. · ■ MISMO ESPACIO que B-ROLL 2**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 48 años acostado de noche en la cama, mira el techo, una radio encendida en la mesa de luz y el velador prendido; no mira a cámara, desvelado. no text.
```
Veo:
```
Handheld shot. He reaches toward the glowing radio on the nightstand, then lies back awake. No dialogue.
```

**B-ROLL 8 · 3D del nervio auditivo con las señales que se apagan · va en el BLOQUE 4 · Lo que sirve es el ginkgo biloba, que hace que le llegue más sangre al oído, y **así el ruido se va bajando**.**

Nanobanana:
```
Render 3d: nervio auditivo azul eléctrico que sube desde el oído hasta el cerebro transparente, con señales luminosas que pulsan y se atenúan; fondo oscuro. no text.
```
Veo:
```
Push in. Blue electric signals travel along the auditory nerve toward the brain and fade softly. No dialogue.
```

**B-ROLL 9 · personaje animado agobiado tapándose los oídos · va en el BLOQUE 7 · Y si no hacés nada, **esta noche vas a dar vueltas otra vez con el pitido en el oído**.**

Nanobanana:
```
Render 3d: personaje animado estilo Pixar, hombre de 48 años con remera gris sentado en una silla de madera, se tapa los oídos con las manos, ojos muy abiertos, agobiado; fondo oscuro liso. no text. NO BLUR, 9:16.
```
Veo:
```
Push in. The animated man on the chair presses his hands over his ears and shakes his head. No dialogue.
```

**B-ROLL 10 · 3D de glóbulos rojos fluyendo por un vaso del oído interno · va en el BLOQUE 4 · Lo que sirve es el ginkgo biloba, que hace que **le llegue más sangre al oído**, y así el ruido se va bajando.**

Nanobanana:
```
Render 3d: interior de un vaso sanguíneo diminuto del oído interno, glóbulos rojos fluyendo hacia adelante entre paredes rosadas, cada vez más rápido; fondo oscuro. no text.
```
Veo:
```
Push in. Camera travels through the tiny vessel as red cells flow forward faster. No dialogue.
```

**B-ROLL 11 · él despierto de noche, ella lo mira desde su lado de la cama · va en el BLOQUE 3 · Yo ya me estaba resignando**, doctor. · ■ MISMO ESPACIO que B-ROLL 2**

Nanobanana:
```
ugc, iphone shot. Plano medio desde los pies de la cama: hombre argentino 48 años acostado de costado de noche, despierto, mirando al frente, resignado; a su lado mujer argentina 45 años mirándolo preocupada. no text.
```
Veo:
```
Handheld shot. He lies awake staring ahead while she turns toward him and watches him. No dialogue.
```

**B-ROLL 12 · manos con el pote de pastillas para dormir sobre la mesa de luz · va en el BLOQUE 2 · Probó con la radio, con el ventilador y con **pastillas para dormir**.**

Nanobanana:
```
ugc, POV: close-up manos de hombre sentado sosteniendo un pote de pastillas para dormir sobre la mesa de luz junto a un vaso de agua; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Macro static shot. A hand sets the pill bottle down beside the glass of water and lets go. No dialogue.
```

**B-ROLL 13 · el frasco Mentra solo sobre la mesada de la cocina · va en el BLOQUE 4 · Y eso lo tiene Mentra**. · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up del frasco de gotero Mentra de pie sobre la mesada de granito de la cocina, de frente, una cafetera borrosa detrás; el frasco llena medio cuadro.
```
Veo:
```
Macro static shot. Soft daylight shifts slowly across the Mentra bottle standing on the counter. No dialogue.
```

**B-ROLL 14 · él durmiendo tranquilo de noche · va en el BLOQUE 5 · Por lo general, **a las dos semanas ya está durmiendo mucho mejor**.**

Nanobanana:
```
ugc, iphone shot. Primer plano de hombre argentino 48 años dormido de costado en la cama de noche, la luz de un velador sobre su cara; aliviado y tranquilo. no text.
```
Veo:
```
Handheld shot. He sleeps deeply, his chest rising slowly, the room perfectly still. No dialogue.
```

**B-ROLL 15 · 3D de las arterias del cuello llevando sangre hacia la cabeza · va en el BLOQUE 4 · Lo que sirve es el ginkgo biloba, que hace **que le llegue más sangre** al oído, y así el ruido se va bajando.**

Nanobanana:
```
Render 3d: cuello transparente de perfil con las arterias rojas brillantes llevando sangre en pulsos desde el pecho hasta la cabeza, y venas azules tenues alrededor; fondo oscuro. no text.
```
Veo:
```
Push in. Red blood pulses upward through the neck arteries toward the head. No dialogue.
```

**B-ROLL 16 · ella pregunta al médico con interés; él escucha · va en el BLOQUE 5 · ■ MISMO ESPACIO que el A-ROLL**

Nanobanana:
```
ugc, iphone shot. Plano medio: mujer argentina 45 años sentada en el consultorio, inclinada hacia el médico, mirándolo serena, manos sobre las piernas; su marido de 48 a su lado escucha, sereno. no text.
```
Veo:
```
Handheld shot. She leans toward the doctor with an eager question while her husband listens. No dialogue.
```

**B-ROLL 17 · el frasco Mentra sobre una mesa de madera · va en el BLOQUE 6 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up del frasco de gotero Mentra de frente sobre una mesa de madera clara, living borroso detrás con luz de ventana; el frasco llena medio cuadro.
```
Veo:
```
Macro static shot. Soft window light flickers across the Mentra bottle on the wooden table. No dialogue.
```

**B-ROLL 18 · placa final de la oferta · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

---

## H71 · c3 · 3 · de S15 — Diario de prueba semana a semana · NIVEL SOLUCIÓN (Diario de prueba)

Referencia **S15** · Solución. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S15.jpg`_ — S15 @ 57,9 s · persona habla a cámara · de pie · frente · no mira a cámara · hombre (plano 32, 56,4-59,4 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 56,4 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S15-P02-FRASCO-MATE-COCINA.jpg`_ — **B-ROLL 1** · frasco y mate en la mesada de la cocina · S15 @ 2,3 s (1,7-2,9 s)

### PROMPT DE IMAGEN (Nanobanana) — COCINA

```
ugc, iphone selfie shot. Hombre argentino 56 años, pelo castaño corto, camisa a cuadros, de pie en su cocina; selfie, mira a cámara, escéptico y cercano. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — PATIO

```
ugc, iphone selfie shot. Hombre argentino 56 años, pelo castaño corto, buzo gris, de pie en el patio de su casa con una mesa y una radio al fondo; selfie, mira a cámara, resignado. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — LIVING

```
ugc, iphone selfie shot. Hombre argentino 56 años, pelo castaño corto, buzo negro, de pie en el living de su casa frente a unas cortinas; selfie, mira a cámara, serio y cercano. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — MESA

```
ugc, iphone selfie shot. Hombre argentino 56 años, pelo castaño corto, camisa azul de rayas, sentado a la mesa familiar con gente desenfocada atrás; selfie, mira a cámara, sonriente. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — CIERRE

```
ugc, iphone selfie shot. Hombre argentino 56 años, pelo castaño corto, remera azul, de pie en su cocina; selfie, mira a cámara, sereno y cercano. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — CIERREFRASCO · derivada

```
Sobre «Cierre»: frasco de gotero Mentra en la mano, a la altura del pecho.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Cocina | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Patio | DOLOR | **≈8,4 s** habla · 112 fonemas |
| 3 | Living | DOLOR + PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 4 | Living | PRODUCTO 1/2 | **≈8,6 s** habla · 115 fonemas |
| 5 | Living | PRODUCTO 2/2 | **≈8,4 s** habla · 112 fonemas |
| 6 | Mesa | PRODUCTO + OFERTA | **≈8,6 s** habla · 115 fonemas |
| 7 | Cierre | OFERTA 1/2 | **≈8,6 s** habla · 114 fonemas |
| 8 | Cierre | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC SELFIE SHOT, MALE, 56, ARGENTINIAN.] Audioline: "Día uno de la prueba, unas gotas de Mentra con el desayuno. Arranco escéptico, eh. Ya probé cosas y no me funcionó ninguna. **No lo tomes a la ligera.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR**
```
[UGC SELFIE SHOT, MALE, 56, ARGENTINIAN.] Audioline: "Hace años que tengo este zumbido en el oído y me dicen que me tengo que acostumbrar, que es por la edad. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR + PRODUCTO**
```
[UGC SELFIE SHOT, MALE, 56, ARGENTINIAN.] Audioline: "Probé dormir con la radio prendida y no me sirvió para nada. Bueno, ya voy por la semana dos y la verdad que ya no me levanto a la noche. **Clarísimo.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**4 · ≈8,6 s · PRODUCTO 1/2**
```
[UGC SELFIE SHOT, MALE, 56, ARGENTINIAN.] Audioline: "Te cuento que me lo pasó un amigo del club, y él me explicó que el zumbido en el oído se puede revertir. **Es una de esas cosas que conviene saber. Posta.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 2/2**
```
[UGC SELFIE SHOT, MALE, 56, ARGENTINIAN.] Audioline: "Me contó que el ginkgo biloba hace que le llegue más sangre al oído, y que así ese ruido molesto se va bajando. **Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**6 · ≈8,6 s · PRODUCTO + OFERTA**
```
[UGC SELFIE SHOT, MALE, 56, ARGENTINIAN.] Audioline: "Ya estoy en la semana cuatro y te digo que el pitido me aflojó muchísimo. Así que si estás como estaba yo, probalo, que tenés sesenta días de garantía." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**7 · ≈8,6 s · OFERTA 1/2**
```
[UGC SELFIE SHOT, MALE, 56, ARGENTINIAN.] Audioline: "Si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. **Es algo que casi nadie te explica. Eso es lo que quiero que entiendas. Es así.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 2/2 · imagen: CierreFrasco**
```
[UGC SELFIE SHOT, MALE, 56, ARGENTINIAN.] Audioline: "Si no hacés nada, esta noche te vas a acostar otra vez con ese pitido. Tocá el link de acá abajo. **Y esto le pasa a muchísima gente. Pensalo un segundo.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 15

**B-ROLL 1 · frasco y mate en la mesada de la cocina · va en el BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Frasco de gotero Mentra sobre la mesada clara de la cocina junto a un mate con yerba y bombilla y un vaso de agua, plano cenital, nadie en cuadro.
```
Veo:
```
Handheld shot. The camera drifts closer to the Mentra bottle beside the mate. No dialogue.
```

**B-ROLL 2 · médico se encoge de hombros en su consultorio · va en el BLOQUE 2**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 50 años, médico con guardapolvo blanco, sentado en su consultorio, se encoge de hombros con las palmas hacia arriba; mira a cámara, tranquilo y distante. no text.
```
Veo:
```
Handheld POV. The doctor shrugs and opens his palms as if saying get used to it. No dialogue.
```

**B-ROLL 3 · hombre de perfil resta importancia con la mano · va en el BLOQUE 2**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 60 años sentado a la mesa de la cocina de su casa, de perfil, mueve la mano restándole importancia; no mira a cámara, tranquilo. no text.
```
Veo:
```
Handheld shot. He waves a hand dismissively and shakes his head slowly. No dialogue.
```

**B-ROLL 4 · manos sobre la perilla de la radio en el patio · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Close-up manos de hombre sentado en el patio sobre la perilla de una radio vieja en la mesa, la radio todavía prendida; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld shot. His fingers turn the knob and switch the radio off. No dialogue.
```

**B-ROLL 5 · manos escriben en el celular · va en el BLOQUE 4**

Nanobanana:
```
ugc, POV: close-up manos de hombre sentado a una mesa escribiendo en el celular con los dos pulgares, una libreta al lado; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. His thumbs type a message on the phone. No dialogue.
```

**B-ROLL 6 · 3D capilar del oído con sangre que fluye · va en el BLOQUE 5**

Nanobanana:
```
Render 3d: capilar diminuto del oído interno que se ensancha mientras glóbulos rojos fluyen por dentro, fondo oscuro, no text.
```
Veo:
```
Push in. Red blood cells flow faster through the widening vessel. No dialogue.
```

**B-ROLL 7 · 3D cabeza translúcida con flujo hacia el oído · va en el BLOQUE 5**

Nanobanana:
```
Render 3d: cabeza humana de perfil translúcida azul, una red de vasos cian converge en el oído y lo ilumina, fondo oscuro, no text.
```
Veo:
```
Push in. Cyan streams travel through the head toward the ear, which glows brighter. No dialogue.
```

**B-ROLL 8 · manos tocan hojas de ginkgo · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Close-up manos de hombre apoyadas sobre hojas verdes en forma de abanico de un ginkgo en su patio; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld shot. His fingers gently turn a ginkgo leaf toward the light. No dialogue.
```

**B-ROLL 9 · hombre camina tranquilo por el pasillo · va en el BLOQUE 5 · Me contó que el ginkgo biloba hace que le llegue más sangre al oído, y que así **ese ruido molesto se va bajando**. · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 56 años caminando de frente por el pasillo de su casa, relajado, camisa celeste; no mira a cámara, tranquilo. no text.
```
Veo:
```
Tracking shot. He walks calmly down the hallway toward the camera. No dialogue.
```

**B-ROLL 10 · hombre respira hondo con los brazos arriba · va en el BLOQUE 5 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 56 años de espaldas en la galería de su casa, los brazos bajos, a punto de estirarlos hacia arriba; no mira a cámara, aliviado y sereno. Buzo gris. no text.
```
Veo:
```
Handheld shot. He raises his arms and takes a deep breath. No dialogue.
```

**B-ROLL 11 · torso de hombre con el frasco en la palma · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de torso de hombre sin la cara, camisa verde y cadena, en la cocina, sosteniendo el frasco de gotero Mentra en la palma, el frasco llena medio cuadro; no mira a cámara, sereno.
```
Veo:
```
Handheld shot. His other hand reaches in and holds the Mentra bottle steady. No dialogue.
```

**B-ROLL 12 · hombre de espaldas riega las plantas del patio · va en el BLOQUE 6 · Ya estoy en la semana cuatro y te digo que **el pitido me aflojó** muchísimo. · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 56 años de espaldas riega las plantas del patio con una regadera, relajado y sereno; no mira a cámara. Buzo gris. no text.
```
Veo:
```
Handheld shot. He tilts the watering can slowly over the plants. No dialogue.
```

**B-ROLL 13 · hombre sonriente de perfil en el hall · va en el BLOQUE 6 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Plano medio de hombre argentino 56 años de pie en el hall techado de su edificio, de perfil, sonriendo mirando hacia adelante; no mira a cámara, contento. Campera negra. no text.
```
Veo:
```
Handheld shot. He turns his face and smiles toward the light. No dialogue.
```

**B-ROLL 14 · hombre sonríe en la terraza con un vaso de agua · va en el BLOQUE 6 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Plano medio de hombre argentino 56 años de pie en la terraza de su casa con un vaso de agua en la mano, sonriente, mira hacia un costado, camisa negra. no text.
```
Veo:
```
Handheld shot. He smiles, glances aside and takes a calm sip of water. No dialogue.
```

**B-ROLL 15 · frasco en la mesada con el mate · va en el BLOQUE 8 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Frasco de gotero Mentra sobre la mesada oscura de la cocina, plano cercano frontal, junto a un mate con bombilla y un termo, nadie en cuadro.
```
Veo:
```
Macro static shot. Soft light shifts slowly across the Mentra bottle and the mate. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 16** · manos giran el frasco con la etiqueta a cámara · va en el BLOQUE 7 | **DEL BANCO** (no se genera) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina |

---

## H71 · c4 · 4 · de S17 — Médica responde preguntas en comentarios · NIVEL SOLUCIÓN (Médica a cámara + comentarios)

Referencia **S17** · Solución. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S17.jpg`_ — S17 @ 6,7 s · persona habla a cámara · de pie · frente · mira a cámara · mujer (plano 2, 4,6-8,9 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 4,6 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S17-P01-CELULAR-GRILLOS.jpg`_ — **B-ROLL 1** · manos con el celular reproduciendo un video de grillos · S17 @ 2,3 s (0-4,6 s)

### PROMPT DE IMAGEN (Nanobanana) — DRALUCIA

```
ugc, iphone shot. Mujer argentina 42 años, médica sentada en su consultorio, pelo negro hasta los hombros, lentes transparentes, guardapolvo blanco con estetoscopio, remera azul marino; mira a cámara, tranquila. Plano medio. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | DraLucia | HOOK 1/2 | **≈8,5 s** habla · 113 fonemas |
| 2 | DraLucia | HOOK 2/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | DraLucia | DOLOR | **≈8,6 s** habla · 115 fonemas |
| 4 | DraLucia | PRODUCTO 1/3 | **≈8,4 s** habla · 112 fonemas |
| 5 | DraLucia | PRODUCTO 2/3 | **≈8,7 s** habla · 116 fonemas |
| 6 | DraLucia | PRODUCTO 3/3 | **≈8,8 s** habla · 117 fonemas |
| 7 | DraLucia | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 8 | DraLucia | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,5 s · HOOK 1/2**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Si estuviste poniendo grillos de YouTube durante meses y el zumbido en el oído todavía no baja, **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · HOOK 2/2**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "soy otorrinolaringóloga y voy a responder las doce preguntas más frecuentes que recibo. Hoy te respondo las cuatro que más me hacen. **De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,6 s · DOLOR**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "La primera es por qué no les sirven los grillos. Y es porque los grillos solamente lo tapan. Cuando se termina el video, el pitido sigue ahí igual. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO 1/3**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "La segunda es si se tienen que acostumbrar. Mirá, a muchos les dijeron eso, pero el zumbido en el oído se puede revertir. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,7 s · PRODUCTO 2/3**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Mentra tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así de a poco el zumbido va bajando. La tercera es cuánto tarda en notarse. **Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,8 s · PRODUCTO 3/3**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Por lo general, a las dos semanas ya estás durmiendo mucho mejor. Y al mes el zumbido afloja muchísimo. **Es una de esas cosas que conviene saber. Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · OFERTA 1/2**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Y la cuarta es qué pasa si a vos no te funciona. Si vos no notás que baja en sesenta días, te vamos a devolver todo el dinero sin excusas. **Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 2/2**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Y si no hacés nada, esta noche vas a estar otra vez poniendo los grillos para poder dormirte. Tocá el link de acá abajo. **Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 11

**B-ROLL 1 · manos con el celular reproduciendo un video de grillos · va en el BLOQUE 1**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sentada en un sillón sosteniendo un celular con un video de grillos en la pantalla; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. The thumb taps the phone screen as the cricket video plays. No dialogue.
```

**B-ROLL 2 · mujer de noche con la mano en la oreja, el pitido sigue · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 60 años sentada al borde de la cama de noche, con la mano en la oreja y gesto de dolor; no mira a cámara, angustiada. Pelo castaño oscuro. Luz de velador. no text.
```
Veo:
```
Handheld shot. She presses her palm against her ear and closes her eyes, shoulders tense. No dialogue.
```

**B-ROLL 3 · celular con grillos apoyado en la mesa de luz de noche · va en el BLOQUE 3 · Y es porque **los grillos solamente lo tapan**.**

Nanobanana:
```
ugc, iphone shot. Plano detalle de un celular apoyado sobre una mesa de luz, de noche, con un video de grillos en la pantalla encendida, sin manos; al lado un vaso de agua. no text.
```
Veo:
```
Macro static shot. The phone screen glows softly as the cricket video keeps playing. No dialogue.
```

**B-ROLL 4 · manos con una hoja de ginkgo biloba · va en el BLOQUE 5 · Mentra tiene ginkgo biloba**, que hace que le llegue más sangre al oído, y así de a poco el zumbido va bajando.**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sentada sosteniendo una hoja de ginkgo biloba verde frente a una planta; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Macro static shot. Fingers gently turn the ginkgo leaf toward the light. No dialogue.
```

**B-ROLL 5 · render 3D de la cabeza con la sangre llegando al oído · va en el BLOQUE 5 · Mentra tiene ginkgo biloba, que **hace que le llegue más sangre al oído**, y así de a poco el zumbido va bajando.**

Nanobanana:
```
Render 3d: cabeza humana de perfil, translúcida, con sangre que fluye hacia el oído, que se ilumina en dorado; fondo oscuro. no text.
```
Veo:
```
Push in. Blood flows through the translucent head toward the glowing ear. No dialogue.
```

**B-ROLL 6 · render 3D de capilares con glóbulos rojos fluyendo · va en el BLOQUE 5**

Nanobanana:
```
Render 3d: capilares del oído interno con glóbulos rojos que fluyen y se multiplican, tonos rojos intensos; fondo oscuro. no text.
```
Veo:
```
Push in. Red blood cells stream through the narrow capillary. No dialogue.
```

**B-ROLL 7 · render 3D de células ciliadas de la cóclea · va en el BLOQUE 5**

Nanobanana:
```
Render 3d: células ciliadas de la cóclea que ondulan suavemente con un brillo violeta; fondo oscuro. no text.
```
Veo:
```
Push in. The hair cells sway gently as a soft violet glow spreads. No dialogue.
```

**B-ROLL 8 · mujer durmiendo tranquila de noche · va en el BLOQUE 6 · Por lo general, **a las dos semanas ya estás durmiendo mucho mejor**. · ■ MISMA PERSONA que B-ROLL 9 · ■ MISMA PERSONA: vuelve en B-ROLL 9, B-ROLL 10**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 56 años acostada de costado durmiendo en su cama de noche, tranquila, cara relajada; no mira a cámara. Pelo castaño claro. Luz tenue de velador. no text.
```
Veo:
```
Handheld shot. She breathes slowly, asleep, one hand resting on the pillow. No dialogue.
```

**B-ROLL 9 · mujer agobiada de noche en la cocina (mitad ANTES) · va en el BLOQUE 6 · Y **al mes el zumbido afloja muchísimo**. · ■ MISMA PERSONA que B-ROLL 8 · ■ MISMA PERSONA: vuelve en B-ROLL 8**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 56 años de pie en la cocina de noche, apoyada en la mesada con la mano en la oreja, no mira a cámara, agobiada. Pelo castaño claro, pijama celeste. no text.
```
Veo:
```
Handheld shot. She rubs her ear and sighs, leaning on the counter under the kitchen light. No dialogue.
```

**B-ROLL 10 · la misma mujer tranquila de día con una taza (mitad DESPUÉS) · va en el BLOQUE 6 · ■ MISMA PERSONA que B-ROLL 8**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 56 años de pie en la cocina de día, sonriente con una taza de té en la mano, mira a cámara, tranquila. Pelo castaño claro, remera blanca. no text.
```
Veo:
```
Handheld shot. She smiles and takes a calm sip from the cup. No dialogue.
```

**B-ROLL 11 · manos con el frasco de Mentra sobre la mesa, un dedo lo señala · va en el BLOQUE 7 · Si vos no notás que baja en sesenta días, te vamos a devolver todo el dinero **sin excusas**. · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sentada a una mesa sosteniendo el frasco de gotero Mentra y señalándolo con un dedo, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Handheld POV. The index finger taps the dropper bottle twice as the hands hold it steady. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 12** · una mano sostiene el frasco de Mentra frente a la ventana · va en el BLOQUE 7 · **■ PRODUCTO MENTRA** | **DEL BANCO** (no se genera) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina |

---

## H71 · c5 · 5 · de S19 — Relato: hice lo que me dijeron · NIVEL SOLUCIÓN (Historia en primera persona)

Referencia **S19** · Solución. · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S19.jpg`_ — S19 @ 9,9 s · persona habla a cámara · sentado · frente · mira a cámara · hombre (plano 7, 8,8-11,1 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 8,8 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S19-P01-AUDIOMETRIA.jpg`_ — **B-ROLL 1** · hoja de audiometría sobre el escritorio del médico · S19 @ 0,9 s (0-1,8 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S19-P03-RADIO-DORMITORIO.jpg`_ — **B-ROLL 2** · hombre apoya una radio en la mesa de luz · S19 @ 2,85 s (1,83-3,88 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S19-P04-ARREPENTIDO-VENTANA.jpg`_ — **B-ROLL 3** · hombre de pie junto a la ventana, arrepentido · S19 @ 4,9 s (3,88-5,92 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S19-P05-CAMA-DIA.jpg`_ — **B-ROLL 4** · hombre recostado en la cama mirando al vacío · S19 @ 6,4 s (5,92-6,88 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S19-P06-CELULAR-OFICINA.jpg`_ — **B-ROLL 5** · hombre escucha al médico por teléfono en la oficina · S19 @ 7,83 s (6,88-8,79 s)

### PROMPT DE IMAGEN (Nanobanana) — GALERIASELFIE

```
ugc, iphone selfie shot. Hombre argentino 63 años, pelo castaño corto, barba corta castaña, remera azul, de pie en la galería techada de su casa frente a una puerta de madera; selfie, mira a cámara, serio y cercano. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | GaleriaSelfie | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | GaleriaSelfie | DOLOR 1/2 | **≈8,6 s** habla · 114 fonemas |
| 3 | GaleriaSelfie | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | GaleriaSelfie | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 5 | GaleriaSelfie | PRODUCTO 2/2 | **≈8,4 s** habla · 112 fonemas |
| 6 | GaleriaSelfie | PRODUCTO + OFERTA | **≈8,4 s** habla · 112 fonemas |
| 7 | GaleriaSelfie | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC SELFIE SHOT, MALE, 63, ARGENTINIAN.] Audioline: "Me diagnosticaron zumbido en el oído y me dijeron que me acostumbrara. Hice exactamente lo que dijo el médico. Ojalá no lo hubiera hecho. **Te juro.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**2 · ≈8,6 s · DOLOR 1/2**
```
[UGC SELFIE SHOT, MALE, 63, ARGENTINIAN.] Audioline: "Un martes el médico me dijo que me tenía que acostumbrar, y yo le hice caso. Ponía la radio todo el día para no escucharlo, y así estuve dos años. **Así es.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC SELFIE SHOT, MALE, 63, ARGENTINIAN.] Audioline: "Hasta que una madrugada bajé a la cocina con una bronca bárbara, porque no podía dormir. **Esto lo tendría que saber todo el mundo. Es así, de verdad.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO 1/2**
```
[UGC SELFIE SHOT, MALE, 63, ARGENTINIAN.] Audioline: "Me puse a buscar en la computadora, y esa madrugada me enteré de que el zumbido en el oído se puede revertir. Así encontré Mentra. **Ojo con esto.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 2/2**
```
[UGC SELFIE SHOT, MALE, 63, ARGENTINIAN.] Audioline: "Tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así el zumbido se va bajando. A las dos semanas noté que dormía mucho mejor. **De verdad.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO + OFERTA**
```
[UGC SELFIE SHOT, MALE, 63, ARGENTINIAN.] Audioline: "Y al mes el zumbido había aflojado muchísimo. Si a vos también te dijeron que te acostumbres, no pierdas dos años con la radio prendida como yo." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · OFERTA**
```
[UGC SELFIE SHOT, MALE, 63, ARGENTINIAN.] Audioline: "Y si vos no notás que baja en sesenta días, te van a devolver todo el dinero sin excusas. Tocá el link de acá abajo. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 30

**B-ROLL 1 · hoja de audiometría sobre el escritorio del médico · va en el BLOQUE 1**

Nanobanana:
```
ugc, iphone shot. Plano detalle de hoja de audiometría con curvas azul y roja apoyada sobre el escritorio del consultorio, mano de médico sosteniendo una lapicera junto al gráfico; sin otras personas. no text.
```
Veo:
```
Handheld shot. The doctor's hand slides the audiogram forward and taps the curve with a pen. No dialogue.
```

**B-ROLL 2 · hombre apoya una radio en la mesa de luz · va en el BLOQUE 1 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años de pie en su dormitorio apoya una radio sobre la mesa de luz, la mano sobre el botón, todavía apagada; no mira a cámara, resignado. Remera azul. no text.
```
Veo:
```
Handheld shot. He presses the button, the radio lights up, he sits on the bed with a resigned sigh. No dialogue.
```

**B-ROLL 3 · hombre de pie junto a la ventana, arrepentido · va en el BLOQUE 1 · ■ MISMA PERSONA que el a-roll · ■ MISMO ESPACIO: vuelve en B-ROLL 7**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años de pie en la cocina junto a la ventana, la mano en la nuca, mira al piso; no mira a cámara, arrepentido y agobiado. Remera azul. no text.
```
Veo:
```
Handheld shot. He lowers his head, rubs the back of his neck, and sighs. No dialogue.
```

**B-ROLL 4 · hombre recostado en la cama mirando al vacío · va en el BLOQUE 1 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años recostado en la cama de día apoyado en almohadas, mira al vacío; no mira a cámara, agobiado. Remera azul. no text.
```
Veo:
```
Handheld shot. He stares blankly, then slowly closes his eyes and exhales. No dialogue.
```

**B-ROLL 5 · hombre escucha al médico por teléfono en la oficina · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años sentado en un escritorio de oficina con el celular en la oreja, escucha serio; no mira a cámara, angustiado. Camisa a cuadros. no text.
```
Veo:
```
Handheld shot. He listens on the phone, his face slowly drops. No dialogue.
```

**B-ROLL 6 · médico hablando por teléfono · va en el BLOQUE 2 · ■ MISMO ESPACIO: vuelve en B-ROLL 11**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 58 años, médico de ambo azul, pelo castaño claro, sentado en su escritorio de consultorio con el teléfono en la oreja, habla; no mira a cámara, serio. no text.
```
Veo:
```
Handheld shot. The doctor talks on the phone, glances at a paper, and nods. No dialogue.
```

**B-ROLL 7 · hombre lavando platos con la radio prendida · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll · ■ MISMO ESPACIO que B-ROLL 3**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años de pie de perfil en la cocina lavando platos, una radio encendida sobre la mesada; no mira a cámara, agobiado. Remera azul. no text.
```
Veo:
```
Handheld shot. He washes a plate while the radio plays beside him, jaw tense. No dialogue.
```

**B-ROLL 8 · hombre regando una planta con la radio al lado · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años de pie en la galería de su casa regando una planta, una radio portátil sobre una silla; no mira a cámara, cansado. Remera gris. no text.
```
Veo:
```
Tracking shot from the side. He waters the plant slowly while a radio sits on the chair beside him. No dialogue.
```

**B-ROLL 9 · hombre comiendo solo con la radio junto al plato · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Primer plano de hombre argentino 63 años sentado en el comedor comiendo con la mirada baja, una radio junto al plato; no mira a cámara, resignado. Remera azul. no text.
```
Veo:
```
Handheld shot. He eats slowly with lowered eyes while the radio plays beside the plate. No dialogue.
```

**B-ROLL 10 · hombre sentado en el sillón con la radio prendida · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años sentado en un sillón individual del living, manos entrelazadas, mirada baja, radio prendida sobre la mesa ratona; no mira a cámara, resignado. Remera azul. no text.
```
Veo:
```
Handheld shot. He sits motionless, eyes lowered, the radio glowing beside him, then rubs his forehead. No dialogue.
```

**B-ROLL 11 · hombre y médico en el consultorio · va en el BLOQUE 2 · Ponía la radio todo el día para no escucharlo, y **así estuve dos años**. · ■ MISMA PERSONA que el a-roll · ■ MISMO ESPACIO que B-ROLL 6**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años sentado en un consultorio frente a un médico de guardapolvo que le habla con las manos abiertas; el paciente no mira a cámara, resignado. Remera azul. no text.
```
Veo:
```
Handheld shot. The doctor gestures while explaining, the patient nods slowly, resigned. No dialogue.
```

**B-ROLL 12 · hombre sentado en el borde de la bañera de madrugada · va en el BLOQUE 3 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años en pijama sentado en el borde de la bañera de madrugada con luz tenue, codos sobre las rodillas, mira al piso; no mira a cámara, molesto. no text.
```
Veo:
```
Handheld shot. He pushes both hands through his hair and exhales, irritated. No dialogue.
```

**B-ROLL 13 · hombre acostado de noche con los ojos abiertos · va en el BLOQUE 3 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Primer plano de hombre argentino 63 años acostado de lado en la cama de noche, ojos abiertos, luz tenue del celular sobre la almohada; no mira a cámara, agobiado. no text.
```
Veo:
```
Handheld shot. He shifts on the pillow, eyes open in the dark, then turns over. No dialogue.
```

**B-ROLL 14 · hombre baja la escalera en pijama · va en el BLOQUE 3 · Hasta que una madrugada **bajé a la cocina con una bronca bárbara**, porque no podía dormir. · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años en pijama de pie en lo alto de la escalera de su casa de madrugada, luz tenue, mira hacia abajo; no mira a cámara, molesto. no text.
```
Veo:
```
Handheld shot. He walks down the stairs in the dim light, holding the rail. No dialogue.
```

**B-ROLL 15 · reloj de pared marcando las 2:47 · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Plano detalle de un reloj de pared redondo, colgado en la cocina a oscuras con las agujas marcando las dos y cuarenta y siete, luz tenue de la heladera; sin personas. no text.
```
Veo:
```
Macro static shot. The second hand of the wall clock ticks in the dark kitchen. No dialogue.
```

**B-ROLL 16 · hombre buscando en la notebook en la cocina · va en el BLOQUE 4 · ■ MISMA PERSONA que el a-roll · ■ MISMO ESPACIO: vuelve en B-ROLL 17, B-ROLL 18**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años en pijama sentado en la cocina a oscuras frente a una notebook abierta, su cara iluminada por la pantalla; mira la pantalla, no mira a cámara, cansado. no text.
```
Veo:
```
Handheld shot. He scrolls on the laptop, face lit by the screen, leaning closer. No dialogue.
```

**B-ROLL 17 · hombre leyendo con la mano en la boca · va en el BLOQUE 4 · ■ MISMA PERSONA que el a-roll · ■ MISMO ESPACIO que B-ROLL 16**

Nanobanana:
```
ugc, iphone shot. Primer plano de hombre argentino 63 años en pijama sentado en la cocina, mano sobre la boca, mirando la notebook con ojos abiertos, entusiasmado. no text.
```
Veo:
```
Handheld shot. He looks at the screen, slowly lowers his hand from his mouth, eyebrows rising. No dialogue.
```

**B-ROLL 18 · por encima del hombro tipeando en la notebook · va en el BLOQUE 4 · ■ MISMA PERSONA que el a-roll · ■ MISMO ESPACIO que B-ROLL 16**

Nanobanana:
```
ugc, iphone shot. Plano medio de hombre argentino 63 años en pijama, de espaldas y sentado, manos sobre el teclado de una notebook en la cocina de madrugada, mirando la pantalla, cansado. no text.
```
Veo:
```
Handheld shot over his shoulder. His fingers type fast on the laptop in the dim kitchen. No dialogue.
```

**B-ROLL 19 · 3D de la cabeza con la sangre llegando al oído · va en el BLOQUE 5**

Nanobanana:
```
Render 3d: cabeza humana de perfil translúcida, la sangre roja fluye por las arterias del cuello y la cabeza hasta llegar al oído interno, fondo oscuro, no text.
```
Veo:
```
Push in. Red blood flows through the arteries toward the ear. No dialogue.
```

**B-ROLL 20 · 3D de la cóclea con células ciliadas azules · va en el BLOQUE 5**

Nanobanana:
```
Render 3d: cóclea del oído interno en corte, con diminutas células ciliadas alineadas en espiral que se encienden en azul una tras otra, fondo oscuro, no text.
```
Veo:
```
Push in. The tiny hair cells glow blue one after another. No dialogue.
```

**B-ROLL 21 · gota rosa en la punta del gotero · va en el BLOQUE 5 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Macro de una gota rosa colgada de la punta del gotero sobre el frasco de gotero Mentra, que llena medio cuadro; fondo claro.
```
Veo:
```
Macro static shot. A pink drop swells slowly at the dropper tip, light glinting. No dialogue.
```

**B-ROLL 22 · 3D sublingual, el líquido pasa a la sangre · va en el BLOQUE 5**

Nanobanana:
```
Render 3d: corte debajo de la lengua con capilares finos, un líquido rosa se absorbe por la mucosa y pasa a la sangre, fondo oscuro, no text.
```
Veo:
```
Push in. Pink liquid is absorbed under the tongue and flows into the capillaries. No dialogue.
```

**B-ROLL 23 · hombre durmiendo la siesta con la radio apagada · va en el BLOQUE 5 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años dormido de día acostado en el sofá del living, cabeza apoyada en un almohadón, radio apagada sobre la mesa ratona; no mira a cámara, sereno. Remera azul. no text.
```
Veo:
```
Handheld shot. He sleeps soundly, chest rising slowly, a faint smile. No dialogue.
```

**B-ROLL 24 · hombre con el frasco Mentra junto a la taza · va en el BLOQUE 6 · ■ MISMA PERSONA que el a-roll · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de hombre argentino 63 años en la cocina de mañana sosteniendo el frasco de gotero Mentra junto a una taza de café, mirando el frasco, tranquilo; el frasco llena medio cuadro. Remera azul.
```
Veo:
```
Handheld shot. He turns the Mentra bottle in his hand, glances at it, calm. No dialogue.
```

**B-ROLL 25 · hombre sonriendo en la galería con un café · va en el BLOQUE 6 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años sentado en la galería de su casa con una taza de café, ojos cerrados, sonriente, disfrutando el silencio; no mira a cámara. Remera azul. no text.
```
Veo:
```
Handheld shot. He breathes in, opens his eyes slowly, and smiles at the garden. No dialogue.
```

**B-ROLL 26 · 3D del nervio auditivo con pulsos verdes parejos · va en el BLOQUE 6**

Nanobanana:
```
Render 3d: nervio auditivo en primer plano, fibras translúcidas recorridas por impulsos luminosos verdes suaves y parejos que avanzan hacia el cerebro, fondo oscuro, no text.
```
Veo:
```
Push in. Soft green pulses travel steadily along the auditory nerve. No dialogue.
```

**B-ROLL 27 · hombre mirando fijo la mesa con la radio prendida · va en el BLOQUE 6 · Si a vos también te dijeron que te acostumbres, **no pierdas dos años con la radio prendida** como yo. · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 63 años sentado a la mesa de la cocina de noche, radio prendida al lado, mira fijo la mesa; no mira a cámara, resignado. Remera gris oscura. no text.
```
Veo:
```
Handheld shot. He stares at the table, the radio plays beside him, shoulders slumped. No dialogue.
```

**B-ROLL 28 · manos sosteniendo el frasco Mentra · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de hombre sosteniendo el frasco de gotero Mentra con el gotero afuera, líquido rosa; el frasco llena medio cuadro; no mira a cámara, sólo las manos.
```
Veo:
```
Handheld shot. The hands lift the Mentra bottle toward the camera, dropper tip glistening. No dialogue.
```

**B-ROLL 29 · tres frascos Mentra sobre la mesada · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de hombre sostienen un frasco de gotero Mentra frente a otros dos frascos Mentra sobre una mesada de granito; el frasco llena medio cuadro; no mira a cámara, sólo las manos.
```
Veo:
```
Handheld shot. A hand lifts one Mentra bottle from a row of three, tilting it slightly. No dialogue.
```

**B-ROLL 30 · gotero sobre el frasco en una mesa de la galería · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de frasco de gotero Mentra sobre una mesa de la galería junto a un vasito, una mano sostiene el gotero lleno de líquido rosa sobre el frasco; sólo la mano en cuadro.
```
Veo:
```
Handheld shot. A hand lowers the dropper into the Mentra bottle, pink liquid glinting in sunlight. No dialogue.
```

---

## H71 · c6 · 6 · de S21 — «Si te pasa esto, es…» ×3 · NIVEL SOLUCIÓN (3D médico + médico a cámara)

Referencia **S21** · Solución. · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S21.jpg`_ — S21 @ 22,3 s · persona habla a cámara · sentado · frente · mira a cámara · hombre (plano 11, 21,3-23,2 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 21,3 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S21-P01-3D-ONDAS-CONDUCTO.jpg`_ — **B-ROLL 1** · 3D cian: ondas de sonido entrando por el conducto hacia la cóclea · S21 @ 1,1 s (0-2,2 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S21-P02-MANOS-VELADOR.jpg`_ — **B-ROLL 2** · manos apagando el velador de la mesa de luz · S21 @ 2,85 s (2,2-3,5 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S21-P03-3D-COCLEA-AMBAR.jpg`_ — **B-ROLL 3** · 3D ámbar: la cóclea late con anillos de luz · S21 @ 4,05 s (3,5-4,6 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S21-P04-HOMBRE-ACOSTADO.jpg`_ — **B-ROLL 4** · hombre acostado de lado de noche con la mano en la oreja · S21 @ 5,55 s (4,6-6,5 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S21-P05-3D-NERVIO-VIOLETA.jpg`_ — **B-ROLL 5** · 3D violeta: impulsos eléctricos por el nervio del oído · S21 @ 7,05 s (6,5-7,6 s)

### PROMPT DE IMAGEN (Nanobanana) — DRMARTIN

```
ugc, iphone shot. Hombre argentino 42 años, médico sentado en su consultorio con los brazos cruzados, pelo y barba castaño oscuro, lentes de marco negro, ambo azul marino, sillón negro; mira a cámara, sonriente. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | DrMartin | HOOK 1/2 | **≈8,4 s** habla · 112 fonemas |
| 2 | DrMartin | HOOK 2/2 | **≈8,8 s** habla · 117 fonemas |
| 3 | DrMartin | DOLOR | **≈8,4 s** habla · 112 fonemas |
| 4 | DrMartin | PRODUCTO 1/2 | **≈8,6 s** habla · 115 fonemas |
| 5 | DrMartin | PRODUCTO 2/2 | **≈8,5 s** habla · 113 fonemas |
| 6 | DrMartin | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | DrMartin | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK 1/2**
```
[UGC, MALE, 42, ARGENTINIAN.] Audioline: "Si te zumba cuando apagás la luz, es zumbido en el oído. Si escuchás un pitido cuando todo se calla, es zumbido en el oído. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,8 s · HOOK 2/2**
```
[UGC, MALE, 42, ARGENTINIAN.] Audioline: "Si acostarte se siente como un castigo, es zumbido en el oído. ¿Cómo pretendés solucionarlo si ni siquiera entendés qué es lo que realmente lo causa?" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR**
```
[UGC, MALE, 42, ARGENTINIAN.] Audioline: "Seguro probaste con la tele prendida, que te sirve unas horas y nada más. Y encima te dijeron que te tenés que acostumbrar. **No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,6 s · PRODUCTO 1/2**
```
[UGC, MALE, 42, ARGENTINIAN.] Audioline: "Pero mirá, el zumbido en el oído se puede revertir. Mentra tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así el zumbido se va bajando." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · PRODUCTO 2/2**
```
[UGC, MALE, 42, ARGENTINIAN.] Audioline: "En general, a las dos semanas ya se nota que dormís mucho mejor. Y al mes el zumbido afloja muchísimo. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · OFERTA 1/2**
```
[UGC, MALE, 42, ARGENTINIAN.] Audioline: "Si no hacés nada, esta noche, cuando apagues la luz, va a volver el pitido. **Es una de esas cosas que conviene saber. Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · OFERTA 2/2**
```
[UGC, MALE, 42, ARGENTINIAN.] Audioline: "Y si vos no notás que baja en sesenta días, te vamos a devolver todo el dinero sin excusas. Tocá el link de acá abajo. **Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 14

**B-ROLL 1 · 3D cian: ondas de sonido entrando por el conducto hacia la cóclea · va en el BLOQUE 1**

Nanobanana:
```
Render 3d: Corte del oído interno con la cóclea en espiral, ondas de sonido cian entrando por el conducto auditivo y viajando hacia adentro, brillo suave, fondo oscuro. no text.
```
Veo:
```
Push in. The cyan sound waves travel through the ear canal into the spiral cochlea. No dialogue.
```

**B-ROLL 2 · manos apagando el velador de la mesa de luz · va en el BLOQUE 1 · Si escuchás un pitido cuando todo se calla**, es zumbido en el oído.**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sentada en la cama, una mano sobre el velador encendido a punto de apagarlo; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. A finger presses the lamp switch and the room goes dark. No dialogue.
```

**B-ROLL 3 · 3D ámbar: la cóclea late con anillos de luz · va en el BLOQUE 1 · Si te zumba cuando apagás la luz, **es zumbido en el oído**.**

Nanobanana:
```
Render 3d: Corte del oído interno, la cóclea en espiral llena de líquido ámbar vibra y late desde adentro con anillos de luz naranja, brillo cálido, fondo oscuro. no text.
```
Veo:
```
Push in. The amber fluid inside the cochlea pulses in slow rings. No dialogue.
```

**B-ROLL 4 · hombre acostado de lado de noche con la mano en la oreja · va en el BLOQUE 2 · Si acostarte se siente como un castigo**, es zumbido en el oído.**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 32 años acostado de lado en la cama de noche, de perfil, no mira a cámara, con la mano en la oreja, agobiado. Pelo castaño corto. Luz de velador. no text.
```
Veo:
```
Handheld shot. He turns onto his back and presses his ear into the pillow, eyes open. No dialogue.
```

**B-ROLL 5 · 3D violeta: impulsos eléctricos por el nervio del oído · va en el BLOQUE 2 · Si acostarte se siente como un castigo, **es zumbido en el oído**.**

Nanobanana:
```
Render 3d: Nervio auditivo saliendo de la cóclea, impulsos eléctricos violeta corren por la fibra hacia el cerebro, brillo suave, fondo oscuro. no text.
```
Veo:
```
Push in. Violet electric pulses race along the auditory nerve. No dialogue.
```

**B-ROLL 6 · 3D blanco azulado: cabeza translúcida con el oído latiendo · va en el BLOQUE 2 · ¿**Cómo pretendés solucionarlo** si ni siquiera entendés qué es lo que realmente lo causa?**

Nanobanana:
```
Render 3d: Cabeza humana de perfil translúcida, el oído por dentro brilla en blanco azulado y late como un pulso, silueta apenas visible, fondo oscuro. no text.
```
Veo:
```
Push in. The glow inside the translucent ear pulses and grows brighter. No dialogue.
```

**B-ROLL 7 · 3D rosado: viaje por dentro del conducto auditivo · va en el BLOQUE 2 · ¿Cómo pretendés solucionarlo **si ni siquiera entendés qué es lo que realmente lo causa**?**

Nanobanana:
```
Render 3d: Vista desde adentro del conducto auditivo, paredes rosadas y húmedas que se estrechan hacia el fondo, luz tenue al final, fondo oscuro. no text.
```
Veo:
```
Push in. The camera glides down the pink ear canal toward the dim light at the end. No dialogue.
```

**B-ROLL 8 · televisor prendido en el cuarto a oscuras · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Plano general de un televisor prendido con un paisaje en la pantalla en un cuarto a oscuras, el control remoto apoyado sobre el sillón de al lado, sin personas. no text.
```
Veo:
```
Handheld POV. A slow drift toward the glowing TV screen in the dark room. No dialogue.
```

**B-ROLL 9 · hombre en el sillón con la tele prendida, resignado · va en el BLOQUE 3 · Seguro probaste con la tele prendida, **que te sirve unas horas y nada más**.**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 45 años sentado en un sillón con la tele prendida de fondo, mira a cámara, resignado. Pelo y barba corta castaño oscuro. no text.
```
Veo:
```
Handheld shot. He glances at the TV, then back at the camera and sighs. No dialogue.
```

**B-ROLL 10 · mujer sentada al borde de la cama de noche, resignada · va en el BLOQUE 3 · Y encima te dijeron que te tenés que acostumbrar**.**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 30 años sentada al borde de la cama de noche, mira a cámara, resignada. Pelo castaño atado. Luz de velador. no text.
```
Veo:
```
Handheld shot. She lowers her eyes and shakes her head slowly. No dialogue.
```

**B-ROLL 11 · 3D rojo: glóbulos rojos fluyendo por un vaso hacia el oído interno · va en el BLOQUE 4 · Mentra tiene ginkgo biloba, **que hace que le llegue más sangre al oído**, y así el zumbido se va bajando.**

Nanobanana:
```
Render 3d: Arteria pequeña del oído interno, glóbulos rojos brillantes fluyen con fuerza por el vaso hacia la cóclea, fondo oscuro. no text.
```
Veo:
```
Push in. Red blood cells flow steadily along the vessel toward the inner ear. No dialogue.
```

**B-ROLL 12 · 3D dorado: capilares finos de la cóclea llenándose de sangre · va en el BLOQUE 4 · Mentra tiene ginkgo biloba, que hace que le llegue **más sangre al oído**, y así el zumbido se va bajando.**

Nanobanana:
```
Render 3d: Red de capilares finísimos alrededor de la cóclea, se llenan de sangre con destellos dorados, vasos translúcidos, fondo oscuro. no text.
```
Veo:
```
Push in. Golden-red blood fills the thin capillaries around the cochlea. No dialogue.
```

**B-ROLL 13 · 3D verde: las ondas dentro de la cóclea se aplanan y se calman · va en el BLOQUE 4 · Mentra tiene ginkgo biloba, que hace que le llegue más sangre al oído, **y así el zumbido se va bajando**.**

Nanobanana:
```
Render 3d: Cóclea en espiral con ondas verdes suaves que se van aplanando y calmando poco a poco, brillo tranquilo, fondo oscuro. no text.
```
Veo:
```
Push in. The green waves inside the cochlea slowly flatten and calm down. No dialogue.
```

**B-ROLL 14 · 3D naranja: las ondas vuelven a pulsar en la cóclea a oscuras · va en el BLOQUE 6 · Si no hacés nada, **esta noche, cuando apagues la luz, va a volver el pitido**.**

Nanobanana:
```
Render 3d: Oído interno en corte a oscuras, ondas naranja intenso vuelven a pulsar dentro de la cóclea, brillo creciente, fondo oscuro. no text.
```
Veo:
```
Push in. Bright orange waves flare up again inside the dark cochlea. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 15** · manos con el frasco de gotero Mentra frente a una planta · va en el BLOQUE 4 · **■ PRODUCTO MENTRA** | **DEL BANCO** (no se genera) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina |

---

## H71 · c7 · 7 · de S23 — Médico con pizarra: apunta mal · NIVEL SOLUCIÓN (Médico + pizarra dibujada)

Referencia **S23** · Solución. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h71/S23.jpg`_ — S23 @ 109,5 s · persona habla a cámara · de pie · frente · mira a cámara · hombre (plano 9, 105,5-113,4 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — HORACIO

```
ugc, iphone shot. Médico argentino 61 años, castaño teñido, lentes, camisa verde, de pie junto a una pizarra blanca, plano medio, mira a cámara, manos al frente. Dibujo: OBJETIVO EQUIVOCADO, flecha a TAPAR, X roja. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — HORACIOGRILLOS · derivada

```
Sobre «Horacio»: pizarra con dibujo de un celular con grillos sobre una onda de pitido roja que sigue igual; médico de pie, mira a cámara, plano medio, manos al frente.
```

### PROMPT DE IMAGEN (Nanobanana) — HORACIOSANGRE · derivada

```
Sobre «Horacio»: pizarra con dibujo de un oído con sus vasos y una flecha verde y MÁS SANGRE; médico de pie, mira a cámara, plano medio, manos al frente. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — HORACIOSEMANAS · derivada

```
Sobre «Horacio»: pizarra con 2 SEMANAS · 1 MES y trazos verdes; médico de pie, mira a cámara, plano medio, manos al frente. TEXTO SIEMPRE EN ESPAÑOL.
```

### PROMPT DE IMAGEN (Nanobanana) — HORACIOBAJARLO · derivada

```
Sobre «Horacio»: pizarra con ACOSTUMBRARTE tachado en rojo y debajo BAJARLO con tilde verde; médico de pie, mira a cámara, plano medio, manos al frente. TEXTO SIEMPRE EN ESPAÑOL.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Horacio | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Horacio | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Horacio | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | Horacio | PRODUCTO 1/3 | **≈8,6 s** habla · 115 fonemas |
| 5 | Horacio | PRODUCTO 2/3 | **≈8,4 s** habla · 112 fonemas |
| 6 | Horacio | PRODUCTO 3/3 | **≈8,4 s** habla · 112 fonemas |
| 7 | Horacio | PRODUCTO + OFERTA | **≈8,5 s** habla · 113 fonemas |
| 8 | Horacio | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, MALE, 61, ARGENTINIAN.] Audioline: "Hay una razón por la que los grillos de YouTube no te están funcionando. Están tratando el problema equivocado. **Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, MALE, 61, ARGENTINIAN.] Audioline: "Mirá, los grillos ponen un ruido más fuerte arriba del pitido que tenés en el oído. **Esto lo tendría que saber todo el mundo. No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, MALE, 61, ARGENTINIAN.] Audioline: "Pero cuando se termina el video, el zumbido sigue igual que antes. Y como no te baja, te terminan diciendo que te tenés que acostumbrar. **De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,6 s · PRODUCTO 1/3**
```
[UGC, MALE, 61, ARGENTINIAN.] Audioline: "Pero el zumbido en el oído se puede revertir. Lo que pasa es que estabas apuntando al lugar equivocado. **Es una de esas cosas que conviene saber. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 2/3**
```
[UGC, MALE, 61, ARGENTINIAN.] Audioline: "Mentra tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así ese ruido molesto se va bajando. **Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 3/3**
```
[UGC, MALE, 61, ARGENTINIAN.] Audioline: "Por lo general, a las dos semanas ya vas a estar durmiendo mucho mejor. **Es algo que casi nadie te explica. Y esto le pasa a muchísima gente. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,5 s · PRODUCTO + OFERTA**
```
[UGC, MALE, 61, ARGENTINIAN.] Audioline: "Y al mes el zumbido afloja muchísimo. Si no hacés nada, esta noche vas a buscar otra vez los grillos. **Lo digo con total tranquilidad. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA**
```
[UGC, MALE, 61, ARGENTINIAN.] Audioline: "Y si vos no notás que baja en sesenta días, te vamos a devolver todo el dinero sin excusas. Tocá el link de acá abajo. **Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. No escribe, solo señala. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

---

## ESTADO DE LOS CONTROLES

### qa_reno (06-11): TANDA OK — los 5 controles en verde

- **H71** — qa_tanda · qa_cruzado sin repetidas · sync_bloques coincide en las 7 piezas · qa_prompts_imagen sin incumplimientos · guion_vs_cliente verbatim · planos_vs_prompts cada plano con su prompt o declarado fuera (PLANO FUERA) · qa_coherencia 7/7.
- Declarado (texto del cliente): léxico («se puede revertir», «más de cinco mil personas», oferta y garantía repetidas entre piezas a propósito), «no se le va» en c2, «Te cuento» en c3 y «zumba» en c6, todo verbatim.
- Banco: 4 clips casi idénticos al prompt (c1-P12 cliente con el frasco en la oficina; c3-P23, c4-P72 y c6-P33 mano con el frasco).

---

## CHOQUES DECLARADOS

### Decididos por la coordinación (una línea por choque: pieza · qué choca · qué se decidió)

- **c1 · S11** · la ref trae un comentario de Facebook y el generador no tiene Facebook · se decidió: la card va de Instagram (ya generada).
- **c1 · S11** · la entrevistadora es `VO:` en el guión pero la toma del cliente y la ref la ponen en cuadro · se decidió: en cuadro con su propia voz; el `VO:` es sólo su turno.
- **c1 · S11** · sin «Para Mentra» de sexo/edad · se decidió: manda la ref (médico ~58, entrevistadora ~30); calvo, selfies de clientes en castaño oscuro, nunca canas.
- **c1 · S11** · P14 al aire libre; 3D P07+P08 suman 6 s sin persona; 6 b-roll en 2,2 min vs ~1 min nuestro · se decidió: galería techada sin calle; manda la ref en el 3D; 3 renders + 3 selfies comprimidos.
- **c1 · S11** · placa roja y subtítulo con caja de la ref · se decidió: la placa roja se copia con los textos del cliente (2/10, 0/10, 10/10); el sub es el estándar de la casa.
- **c2 · S13** · consulta con 3 personas · se decidió: médico en cuadro (A), esposa y paciente en VO sobre b-roll mudo de su escena; los planos 1, 6, 8 y 30 de la ref (habla ella en cuadro) pasan a b-roll mudo.
- **c2 · S13** · la ref vende potencia sexual y magnesio (vejiga, nervios, erección) · se decidió: traducido por función a oído, nervio auditivo y sangre al oído.
- **c2 · S13** · 3D circulatorio repetido; sin momento de uso del producto en la ref · se decidió: se diferencia por escala y composición; frasco sólo apoyado, sin 3D sublingual.
- **c2 · S13** · P14 Pixar de fondo claro; P25 con calle por la ventana; P33 placa manuscrita · se decidió: fondo oscuro por la regla de 3D; cortina cerrada; P33 = endcard reciclada y P31 frasco en primer plano en la garantía.
- **c3 · S15** · edad ~40 en la ref vs «cincuenta y pico» del cliente · se decidió: manda el cliente, hombre de 56 castaño teñido, sin canas.
- **c3 · S15** · el análisis da la ref como VO con b-roll, pero se ve al hombre hablando a cámara · se decidió: a-roll selfie con 5 imágenes por etapa (cocina, patio, living, mesa familiar, cocina de cierre).
- **c3 · S15** · mate en la mano (ref) vs mate y frasco en la mesada (cliente); radio que no está en la ref; «Semana 4» con espejo en la ref · se decidió: manda el cliente; mate en el insert P02, radio en P09 y de fondo, mesa familiar.
- **c3 · S15** · card de chat: el PNG es la pantalla completa del teléfono · se decidió: en edición se recorta o se hace zoom a las burbujas; «Día 1 / Semana 2 / Semana 4» son carteles de edición, el «Semana 8» no se copia.
- **c3 · S15** · calle y playa en la ref; mecanismo de enzimas y grasa; P18 en split · se decidió: interiores (cocina, pasillo, galería, terraza, hall techado); 3D de oído y circulación; P18 a pantalla completa.
- **c4 · S17** · la ref usa caja blanca de comentario con likes y «Reply»; el generador hace el sticker de TikTok «Responde al comentario de…» · se decidió: se usa el del generador (4 cards ya generadas).
- **c4 · S17** · cartel rojo del hook de 48 caracteres vs tope de cartel · se decidió: manda el texto del cliente verbatim en oración, 3 renglones; la versión en mayúscula queda como alternativa en la nota.
- **c4 · S17** · racha de 4 síntomas (P17-20) y serie de placas/pote (P24-33) de la ref; hook partido en la coma (149 fonemas) · se decidió: no se replican (nuestro guión no tiene síntomas ni compara marcas); hook en 2 bloques.
- **c4 · S17** · «médica señala abajo» del cliente vs ref que sólo gesticula · se decidió: manda el cliente, es acción del clip (flecha en edición si hace falta).
- **c5 · S19** · edad ~45 con canas en la ref vs hombre de 63 de la toma del cliente · se decidió: manda el cliente (63), castaño teñido, nunca canas.
- **c5 · S19** · el hook de la ref no arranca en selfie; el EN PANTALLA del cliente pide audiometría con placa y selfie · se decidió: el hook abre con la audiometría y el cartel «ME DIAGNOSTICARON»; el selfie entra a más tardar en «Hice exactamente lo que dijo el médico».
- **c5 · S19** · 221 s / 89 planos vs ~70 s; calle en P11, P20 y P86 · se decidió: 30 planos traducidos por función; los demás sin frase equivalente; todo a interiores sin calle.
- **c5 · S19** · P07-08 y P10 mal clasificados por Gemma; P36 (reloj) está al minuto 75 de la ref · se decidió: manda lo que se ve (médico al teléfono = b-roll P07, selfie P10 = a-roll); el reloj sube a [DOLOR 2/2] porque la toma del cliente lo pone en «Lo que ya probé».
- **c5 · S19** · overlays de la ref con cifras (ALT) y cartel «MIGUEL»; cardo/NAC/hígado · se decidió: no se copian; 3D del oído y la circulación con un 3D sublingual (P73).
- **c6 · S21** · TEXTO HOOK de 56 caracteres vs tope de cartel; placa fija en todo el video vs «cartel del hook en una altura» · se decidió: manda el cliente (placa en oración, 3 renglones, fija en todos los planos, subs debajo); la versión corta queda como alternativa.
- **c6 · S21** · el cliente pide 3D en cada frase del hook y la ref intercala planos con persona · se decidió: 3D distinto en cada frase (P01 cian, P03 ámbar, P05 violeta) con cortes breves de persona y manos dentro de la frase.
- **c6 · S21** · racha P01-P07 (11,8 s) y P33-P28-P29-P30 de b-roll a pantalla completa · se decidió: manda la ref; los clips largos (P07, P30) se acortan a ≤2,2 s.
- **c6 · S21** · insertos del cliente «tele prendida · médico de brazos cruzados» vs ref sin insertos; «médico señala abajo» vs ref sin gesto · se decidió: la tele es b-roll P14, el médico de brazos cruzados es el a-roll; el gesto lo pide Gonza y es acción del clip.
- **c6 · S21** · P15/P16 selfie en la ref; P35 3D de resultado; producto Zent · se decidió: ACTING para no mezclar con SELFIE; P35 pasa a la consecuencia («va a volver el pitido»); frasco de gotero Mentra en P33.
- **c7 · S23** · casting: la ref es un hombre calvo con barba y pelo canos · se decidió: nunca canas, castaño teñido; edad 61 (c1 ya es un médico de 58, c2 se llama Ramiro).
- **c7 · S23** · la ref NO dibuja en vivo (12 fotos con la pizarra ya dibujada) · se decidió: 5 estados = 1 madre + 4 derivadas; el texto y el dibujo van en el prompt de imagen (parte de la escena); 0 b-roll.
- **c7 · S23** · placa del hook de ~80 caracteres vs tope de cartel; la ref a y≈0,58 vs «arriba» del cliente · se decidió: manda el cliente, texto verbatim en oración (4 renglones) arriba; la versión corta queda como alternativa.
- **c7 · S23** · 12 planos de ~11 s vs ~60 s nuestros; P11 «90 DÍAS» sin pizarra propia; P1 de perfil · se decidió: 5 estados (los de Gonza), cierre ACOSTUMBRARTE → BAJARLO; A1 de frente a cámara y zoom lento en edición.
- **c7 · S23** · la 1.ª frase de [PRODUCTO + OFERTA] («Y al mes…») cae en el estado de las semanas y el bloque lleva una sola imagen · se decidió: la imagen es la última pizarra y el editor corta a ella en «Si no hacés nada…».
- **Todas** · las refs son winners de otras marcas (tinnitus, en inglés) · se decidió: se copia la FORMA; el contenido de cada plano es el de nuestro guión; producto = frasco de gotero Mentra; la noche vale, la calle no; endcard siempre reciclada.

