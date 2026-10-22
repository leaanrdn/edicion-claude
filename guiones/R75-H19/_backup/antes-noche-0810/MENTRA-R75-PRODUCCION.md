# MENTRA — R75 · doc de producción

Las **6 piezas** de R75 (renovada H19, t8–t13): winners de OTRAS marcas (LIPO, Tierra Fértil, Humedex) replicados plano a plano con el **texto del cliente verbatim**.

> Gemelo del PDF `MENTRA-R75-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — De cada referencia: el orden de los planos, su estilo (selfie, POV de manos, render 3d, pantalla dividida), encuadre y ritmo. El CONTENIDO de cada plano es lo que dice nuestro guión ahí; su producto pasa a **frasco de gotero Mentra**.

**Voz** — c1 (médico) y c2 (mujer con el frasco) HABLAN a cámara. c3-c6 son **voz en off**: igual se generan en bloques de 8 s con un avatar (c3/c4 «Deposito», c5/c6 «Locutor») y en edición se usa sólo su audio sobre el b-roll.

**Para completar al generar** — Los **«___»** quedan literales en el audioline: c3 DOLOR 1/3 (años y pedidos por día) · c2 OFERTA 2/2 (el código del cupón).

**Endcard** — Siempre RECICLADA (placa Mentra ya hecha): no se genera.

## LAS 6 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| R75 · c1 | t8 | médico ~40 en el consultorio (bata, estetoscopio) HABLA a cámara, card del comentario arriba, b-rolls cortos; placa de oferta al final (reciclada) | 14 bloques + 10 clips |
| R75 · c2 | t9 | mujer ~48 en selfie con el frasco en la mano, HABLA a cámara + b-rolls de manos | 10 bloques + 7 clips |
| R75 · c3 | t10 | POV del dueño en el depósito (manos con las cajas de envío), voz en off | 9 bloques + 19 clips |
| R75 · c4 | t11 | POV de la mesa de envasado en el taller de producción (frascos, cajas hechas; pantallas divididas con 3D), voz en off | 9 bloques + 33 clips |
| R75 · c5 | t12 | voz en off sobre 12 b-rolls (ginkgo, melisa, el gotero) | 7 bloques + 17 clips |
| R75 · c6 | t13 | voz en off sobre b-rolls + placas de producto (dos frascos, uno se cobra) | 6 bloques + 17 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## R75 · c1 · 1 · de t8 (LIPO) — Médico responde: «¿Cuánto tiempo tengo que tomarlo?» (talking-head)

Referencia **t8** · HABLA. · **14 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t8.jpg`_ — t8 @ 2,5 s · médico habla a cámara · sentado al escritorio · frente · mira a cámara · hombre (plano 1, 0,0-5,0 s): es nuestro a-roll.

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t8-endcard.jpg`_ — **c1-P16-ENDCARD** · endcard: placa de oferta (se recicla) · t8 @ 66,6 s (63,9-67,6 s)

### PROMPT DE IMAGEN (Nanobanana) — CONSULTORIO

```
ugc, iphone shot. Médico argentino 40 años, barba corta canosa, bata blanca sobre ambo negro, estetoscopio, sentado tras un escritorio de madera, ventana atrás; de frente, mira a cámara, sonriente. Luz de día. Plano medio. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — CONSULTORIOFRASCO · derivada

```
Sobre «Consultorio»: frasco de gotero Mentra en la mano izquierda, a la altura del pecho.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 14 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Consultorio | HOOK | **≈8,5 s** habla · 113 fonemas |
| 2 | Consultorio | HOOK + DOLOR | **≈8,4 s** habla · 112 fonemas |
| 3 | Consultorio | DOLOR + SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 4 | Consultorio | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,8 s** habla · 117 fonemas |
| 5 | Consultorio | PRODUCTO 1/6 | **≈8,7 s** habla · 116 fonemas |
| 6 | Consultorio | PRODUCTO 2/6 | **≈8,9 s** habla · 118 fonemas |
| 7 | Consultorio | PRODUCTO 3/6 | **≈8,4 s** habla · 112 fonemas |
| 8 | Consultorio | PRODUCTO 4/6 | **≈8,4 s** habla · 112 fonemas |
| 9 | Consultorio | PRODUCTO 5/6 | **≈8,5 s** habla · 113 fonemas |
| 10 | Consultorio | PRODUCTO 6/6 | **≈8,4 s** habla · 112 fonemas |
| 11 | Consultorio | PRODUCTO + PRUEBA SOCIAL | **≈8,6 s** habla · 114 fonemas |
| 12 | Consultorio | OFERTA 1/3 | **≈8,4 s** habla · 112 fonemas |
| 13 | Consultorio | OFERTA 2/3 | **≈8,5 s** habla · 113 fonemas |
| 14 | Consultorio | OFERTA 3/3 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,5 s · HOOK**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "¿Cuánto tiempo tengo que tomar Mentra para ver resultados? No me baja el pitido en el oído con nada. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · HOOK + DOLOR**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "La respuesta es tres meses, y te explico por qué. Y también te cuento qué pasa después, así matamos dos pájaros de un tiro. **Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Pero antes: si probaste de todo y nada te lo bajó, no es culpa tuya. Lo que pasa es que el zumbido tiene más de una cosa que lo sostiene. **Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,8 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Atacás una y el resto lo sigue sosteniendo. Y mientras tanto se instala, y cada mes cuesta más bajarlo. El primer mes es el mes del riego y de la calma." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,7 s · PRODUCTO 1/6**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Las gotas van debajo de la lengua y entran directo a la sangre: el ginkgo mejora la circulación que le llega al oído, y la melisa te baja la ansiedad." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,9 s · PRODUCTO 2/6**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Por eso lo primero que vas a notar, ya en las primeras dos semanas, es que dormís mejor y el pitido te tiene menos pendiente. Y al mes, la molestia afloja." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 3/6**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "El segundo mes vas a notar que seguís las charlas sin pedir que te repitan, y que el zumbido pasa a segundo plano durante el día. **Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · PRODUCTO 4/6**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "El tercer mes el pitido pesa cada vez menos, dormís de corrido, y la gente te pregunta qué estás haciendo distinto. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,5 s · PRODUCTO 5/6**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Después tenés dos caminos: podés mantener con buenos hábitos, o cada tanto lo volvés a tomar para sostener. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,4 s · PRODUCTO 6/6**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Son siete activos naturales, melisa, ginkgo, B6, B9, B12, vitamina C y selenio, y se puede sostener en el tiempo. **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈8,6 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Quince gotas a la mañana y quince a la noche. Más de 5.000 personas en Argentina ya lo usan para bajarlo. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈8,4 s · OFERTA 1/3 · imagen: ConsultorioFrasco**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. **Y te lo digo con conocimiento de causa. Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · ≈8,5 s · OFERTA 2/3 · imagen: ConsultorioFrasco**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Tiene 60 días de garantía: si no notás que baja, te devuelven todo el dinero. **Eso es lo que quiero que entiendas. Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**14 · ≈8,4 s · OFERTA 3/3 · imagen: ConsultorioFrasco**
```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Te dejo acá abajo el link de la tienda oficial: hoy está dos por uno con envío gratis. **Y esto le pasa a muchísima gente. Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 9

| plano | prompts |
|---|---|
| **c1-P07-MUJER-DESPIERTA** · mujer que se estira descansada en la cama de día · ACTING · entra en [PRODUCTO 2/6] | **Nanobanana:** ugc, iphone shot. Mujer argentina 48 años sentada en el borde de una cama hecha, se estira con los brazos arriba, aliviada, de perfil, no mira a cámara. Dormitorio luminoso de día, sábanas claras. no text. · **Veo:** Static camera. She stretches her arms up, breathes in and smiles softly. No dialogue. · _t8 plano 7 · 23,6-27,1 s · insert según el JSON de la ref (el cuadro del medio se ve a pantalla completa: confirmar con caja_sobre_aroll.py antes de editar) · VIDEO. En la ref: mujer de 45 que sonríe mirando sus jeans con un hombre sonriendo atrás, luz cálida; acá cubre «dormís mejor». La ref dura 6,9 s: dos clips (P07 y P07b)._ |
| **c1-P07b-CHARLA** · pareja charlando en el living, ella sigue la conversación · ACTING · entra en [PRODUCTO 3/6] | **Nanobanana:** ugc, iphone shot. Mujer argentina 48 años sentada en el sillón del living charlando con su marido de 52, sonriente y relajada, de perfil, no mira a cámara. Luz cálida de día, plano medio. no text. · **Veo:** Static camera. She listens to him, nods and laughs lightly without asking him to repeat. No dialogue. · _t8 plano 7 (2.ª parte) · 27,1-30,5 s · insert según el JSON de la ref (confirmar con caja_sobre_aroll.py) · VIDEO. Cubre «seguís las charlas sin pedir que te repitan». Misma mujer que P07 (misma ropa)._ |
| **c1-P09-MANOS-ALMOHADA** · manos de mujer alisando las sábanas de una cama hecha · ACTING · entra en [PRODUCTO 4/6] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie alisando las sábanas claras de una cama hecha, tranquila; no mira a cámara, sólo las manos en cuadro. Dormitorio con luz de día. no text. · **Veo:** Static camera. The hands smooth the sheet and plump the pillow slowly. No dialogue. · _t8 plano 9 · 32,9-36,0 s · pantalla completa · VIDEO. En la ref son manos acomodando el botón del jean (close-up de manos); acá cubre «el pitido pesa cada vez menos, dormís de corrido». La ref dura 9,3 s: tres clips (P09, P09b, P09c)._ |
| **c1-P09b-MANOS-TAZA** · manos de mujer con una taza en la mesada, relajadas · ACTING · entra en [PRODUCTO 4/6] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie sosteniendo una taza de té en la mesada de una cocina, relajada; no mira a cámara, sólo las manos en cuadro. Luz de ventana de día. no text. · **Veo:** Static camera. The hands lift the cup, hold it warm against the chest and breathe out. No dialogue. · _t8 plano 9 · 36,0-39,1 s · pantalla completa · VIDEO. Cubre «dormís de corrido» (mañana tranquila). Otra habitación que P09 (cocina), mismas manos._ |
| **c1-P09c-AMIGAS** · dos amigas conversando, una le pregunta a la otra · ACTING · entra en [PRODUCTO 4/6] | **Nanobanana:** ugc, iphone shot. Dos mujeres argentinas de 48 y 50 años sentadas en una mesa de cocina, una le pregunta a la otra con curiosidad, la otra sonriente; ninguna mira a cámara. Plano medio, luz de día. no text. · **Veo:** Static camera. One woman leans in asking something; the other smiles and shrugs. No dialogue. · _t8 plano 9 · 39,1-42,2 s · pantalla completa · VIDEO. Cubre «la gente te pregunta qué estás haciendo distinto». La mujer de la derecha = misma mujer de P07 (misma ropa)._ |
| **c1-P10-MUJER-FRASCO** · mujer de pie en el living mostrando el frasco de gotero Mentra · SELFIE · entra en [PRODUCTO 5/6] | **Nanobanana:** ugc, iphone shot. Mujer argentina 48 años de pie en un living luminoso, sostiene un frasco de gotero Mentra en la mano izquierda a la altura del hombro, sonriente, mira a cámara. Plano medio, cardigan verde, luz de día. · **Veo:** Static camera. She raises the bottle slightly, smiles and gives a small nod. No dialogue. · _t8 plano 10 · 42,2-44,7 s · pantalla completa · VIDEO. La ref lo marca a-roll pero es OTRA persona (mujer de cardigan verde con el frasco LIPO, living con sillón gris y plantas) mientras sigue la voz del médico: se trata como b-roll. Boca cerrada o casi. Sin «no text.» por el producto en cuadro._ |
| **c1-P11-ESPEJO** · mujer frente al espejo de cuerpo entero, satisfecha · ACTING · entra en [PRODUCTO 6/6] | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años de pie frente a un espejo de cuerpo entero en un dormitorio de día, manos en las caderas, sonriente, mira su reflejo, no mira a cámara. Remera verde oliva, jean. no text. · **Veo:** Static camera. She smooths her shirt, tilts her head and smiles at her reflection. No dialogue. · _t8 plano 11 · 44,7-48,7 s · insert según el JSON de la ref (el cuadro se ve a pantalla completa: confirmar con caja_sobre_aroll.py) · VIDEO. Cubre «siete activos naturales… se puede sostener en el tiempo». Otra mujer que P07/P10._ |
| **c1-P14-MANOS-FRASCO-COCINA** · mano abierta con el frasco de gotero Mentra en la mesada de la cocina · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Close-up mano de mujer, palma abierta junto al frasco de gotero Mentra sobre una mesada de cocina, taza de café y tostada con palta; frasco llena medio cuadro; no mira a cámara. Luz de ventana de día. · **Veo:** Static camera. The open hand stays still beside the bottle while soft sunlight shifts across the counter. No dialogue. · _t8 plano 14 · 59,8-62,0 s · pantalla completa · VIDEO. En la ref la mano muestra una cápsula rosa y el frasco LIPO; acá no hay cápsula: la mano abierta y el frasco Mentra (gotero cerrado, sin gotas). Cubre «quince gotas a la mañana». Sin «no text.» por el producto en cuadro._ |
| **c1-P16-ENDCARD** · endcard: placa de oferta (se recicla) · PRODUCT · entra en [OFERTA 3/3] | **Nanobanana:** ENDCARD RECICLADA (no se genera) · **Veo:** — **IMAGEN fija**, no se anima · _t8 plano 16 · 63,9-67,6 s · pantalla completa · endcard animada (dos frascos sobre pedestal con rayos dorados y placas 2x1 / ENVÍO GRATIS / 3 CUOTAS SIN INTERÉS / GARANTÍA 30 DÍAS). Se recicla una placa Mentra ya hecha (R68/ad7 animar_endcard_* con 60 días · 2x1 · envío gratis); declarar en diferencias_declaradas.json. Cubre «te dejo acá abajo el link de la tienda oficial: hoy está dos por uno con envío gratis»._ |

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **c1-P04-OIDO-CIRCULACION** · render 3d del oído con la circulación que se enciende · 3D DIGITAL · entra en [PRODUCTO 1/6] | **DEL BANCO (no se genera):** `oido/circulacion/r66-c3_blood-vessels-lighting-up.mp4` (6.0 s) — Una animación 3D del oído interno con una hoja de ginkgo que flota y sale del encuadre hacia la derecha. · _t8 plano 4 · 13,0-16,9 s · pantalla completa · VIDEO. En la ref es render 3d de células con luz naranja (AMPK) con el médico en off; acá cubre «entran directo a la sangre: el ginkgo mejora la circulación que le llega al oído». Sin rótulo escrito._ |

---

## R75 · c2 · 2 · de t9 (LIPO) — «¿Y si lo pido y no me baja?» (talking-head, objeción + garantía)

Referencia **t9** · HABLA. · **10 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t9.jpg`_ — t9 @ 1,0 s · persona habla a cámara · sentado · frente · mira a cámara · mujer (plano 1, 0,0-1,9 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — COMEDORFRASCO

```
ugc, iphone selfie shot. Mujer argentina 48 años, pelo castaño con canas, remera verde azulada, sentada a la mesa del comedor; frasco de gotero Mentra en mano izquierda; de frente, mira a cámara, sonriente. Luz de día. Plano cercano.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 10 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | ComedorFrasco | HOOK | **≈5,9 s** habla · 78 fonemas |
| 2 | ComedorFrasco | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | ComedorFrasco | DOLOR 2/2 | **≈8,7 s** habla · 116 fonemas |
| 4 | ComedorFrasco | DOLOR + SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 5 | ComedorFrasco | PRODUCTO 1/3 | **≈8,4 s** habla · 112 fonemas |
| 6 | ComedorFrasco | PRODUCTO 2/3 | **≈8,4 s** habla · 112 fonemas |
| 7 | ComedorFrasco | PRODUCTO 3/3 | **≈8,4 s** habla · 112 fonemas |
| 8 | ComedorFrasco | PRODUCTO + PRUEBA SOCIAL + OFERTA | **≈8,5 s** habla · 113 fonemas |
| 9 | ComedorFrasco | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 10 | ComedorFrasco | OFERTA 2/2 | **≈8,6 s** habla · 114 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈5,9 s · HOOK**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Seguro antes de comprar Mentra dijiste: "¿Y si lo pido y no me baja el pitido en el oído?". Te lo contesto en treinta segundos. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Escuchá: todavía no compraste por la única duda que te frena. Ya probaste cosas que no te hicieron nada, y no querés tirar la plata otra vez. **Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,7 s · DOLOR 2/2**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Para eso tenés 60 días de garantía: si no notás que el zumbido baja, te devuelven todo el dinero. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Ahora que sacamos esa duda, vamos a lo importante. Y mientras dudás, el pitido sigue ahí, y cada mes que pasa se instala un poco más. **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 1/3**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Son siete activos en un gotero que va debajo de la lengua: melisa, ginkgo, B6, B9, B12, vitamina C y selenio. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 2/3**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Quince gotas a la mañana y quince a la noche. **Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 3/3**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Las cápsulas de farmacia no te movieron la aguja porque traen un activo solo, y el zumbido tiene más de una cosa que lo sostiene. **Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · PRODUCTO + PRUEBA SOCIAL + OFERTA**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Este los junta todos. Ya lo usan más de 5.000 personas en Argentina para bajarlo. Lo peor que te puede pasar es seguir igual. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 1/2**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Y te lo llevás así: dos por uno, envío gratis a todo el país, y los 60 días de garantía. **Es algo que casi nadie te explica. Fijate bien en esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,6 s · OFERTA 2/2**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Y atento a este cupón: con el código ______ tenés un descuento extra arriba de todo. Sí, te lo estoy regalando para que lo uses ahora. El link está acá abajo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 6

| plano | prompts |
|---|---|
| **c2-P03-MUJER-DUDA** · mujer preocupada de pie en la cocina con los anteojos en la mano · ACTING · entra en [HOOK] · **= MISMA MUJER DEL A-ROLL («Comedorfrasco»)** | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, suéter beige, de pie en la puerta de una cocina de día, mirando los anteojos en la mano, de frente, preocupada. Plano medio. · **Veo:** Static camera. She turns the glasses in her hand and sighs, worried. No dialogue. · _t9 plano 3 · 9,3-10,93 s · pantalla completa · VIDEO. Es OTRA mujer, filmada por otro (no el avatar del a-roll). En la ref mira de frente, sin hablar, con luz cálida tenue; el subtítulo es el estándar de la casa. Nota: ACTING con persona de otra pieza SELFIE, mezcla de 4 y 5 que la ref hace._ |
| **c2-P04-SELFIE-FRASCO** · insert: la misma mujer del a-roll, selfie con el frasco junto a la ventana · SELFIE · entra en [DOLOR 2/2] · **= MISMA MUJER DEL A-ROLL («Comedorfrasco»)** | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 48 años, pelo castaño con canas, aros dorados, remera verde azulada, sentada en un living junto a una ventana, frasco de gotero Mentra en la mano izquierda. Mira a cámara, boca cerrada. · **Veo:** Static camera. Selfie framing, she lifts the Mentra dropper bottle slightly toward the lens. Mouth closed. No dialogue. · _t9 plano 4 (primera parte) · 10,93-14,35 s · insert sobre el a-roll, recuadro con la mujer · VIDEO. = MISMA MUJER DEL A-ROLL, pero en OTRO lugar (living con ventana en vez del comedor). En la ref es la misma selfie hablando; acá va mudo y el audio es el del a-roll._ |
| **c2-P04b-SELFIE-CERCA** · insert: la misma mujer, más cerca, gesticulando con el frasco · SELFIE · entra en [DOLOR 2/2] · **= MISMA MUJER DEL A-ROLL («Comedorfrasco»)** | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 48 años, pelo castaño con canas, aros dorados, remera verde azulada, sentada en el comedor, plano muy cercano al rostro, frasco de gotero Mentra a la izquierda del cuadro. Mira a cámara, sonriente. · **Veo:** Static camera. Selfie framing, she tilts her head and smiles, the Mentra dropper bottle still in her hand. Mouth closed. No dialogue. · _t9 plano 4 (segunda parte) · 14,35-17,77 s · insert sobre el a-roll · VIDEO. = MISMA MUJER DEL A-ROLL. Segundo clip para cubrir los 6,8 s del plano (tope 4 s por clip)._ |
| **c2-P05-RENDER-ACTIVOS** · render 3d: siete activos convergen en un gotero dentro del cuerpo · 3D DIGITAL · entra en [PRODUCTO 1/3] | **Nanobanana:** Render 3D del torso translúcido de una mujer, siete chorros de líquido de colores distintos que convergen en un gotero de vidrio con líquido rosa al centro, fondo ámbar cálido. Nadie más en cuadro. no text. · **Veo:** Slow push-in. The colored liquid streams spiral toward the glass dropper at the center. No dialogue. · _t9 plano 5 · 17,77-18,97 s · pantalla completa · VIDEO. En la ref un cartel dentro de la imagen dice «8 INGREDIENTES TRABAJANDO JUNTOS» (cápsulas): acá no se genera texto; si va un cartel con «siete activos», va en edición._ |
| **c2-P08-PASTILLERO-BLANCO** · se vuelcan cápsulas de un pote blanco en el pastillero semanal · PRODUCT · entra en [PRODUCTO 3/3] | **Nanobanana:** ugc, iphone shot. Close-up manos: una mano vuelca un pote blanco de cápsulas azules y blancas en un pastillero semanal de plástico sobre una mesa de madera clara; luz de ventana. Sólo las manos en cuadro. no text. · **Veo:** Static camera. The hand tips the white bottle and capsules fall into the pill organizer. No dialogue. · _t9 plano 8 · 23,07-25,23 s · pantalla completa · VIDEO. Es el producto de farmacia (sin marca, no es Mentra). En la ref sí hay un sello encima en 23,25-26,75 s (caja verde con texto oscuro) y otro de caja amarilla en 25,25-26,25 s; su texto no se lee en el análisis: se decide en edición._ |
| **c2-P09-PASTILLERO-AMBAR** · se vuelcan pastillas de un pote ámbar en el mismo pastillero · PRODUCT · entra en [PRODUCTO 3/3] · **= SOBRE LA IMAGEN «c2-P08-PASTILLERO-BLANCO»** | **Nanobanana:** Sobre «c2-P08-PASTILLERO-BLANCO»: la mano vuelca ahora un pote ámbar de pastillas amarillas, el pote blanco queda al fondo. · **Veo:** Static camera. The hand tips the amber bottle and yellow pills fall toward the pill organizer. No dialogue. · _t9 plano 9 · 25,23-26,57 s · pantalla completa · VIDEO. Mismo pastillero y misma mesa que plano 8; cambia el pote (ámbar) y las pastillas (amarillas)._ |

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **c2-P06-MANOS-GOTERO** · manos de mujer con el frasco Mentra en la mesada · PRODUCT · entra en [PRODUCTO 2/3] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` (6.0 s) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina · _t9 plano 6 · 18,97-20,23 s · pantalla completa · VIDEO. En la ref: dos dedos sostienen una cápsula blanca sobre una mesada con luz de sol. Para «quince gotas a la mañana y quince a la noche»._ |

---

## R75 · c3 · 3 · de t10 (Tierra Fértil) — POV dueño: «8 de la noche, este es el último que sale hoy» (VO sobre b-roll)

Referencia **t10** · VO del dueño. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t10.jpg`_ — t10 @ 1,2 s · close-up manos de persona cargan el último envío de cajas de TierraFertil en un almacén industrial (plano 1 de 12).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t10-P02-MANOS-APOYADAS.jpg`_ — **c3-P02-MANOS-APOYADAS** · POV manos apoyadas sobre la caja ya cargada · t10 @ 3,85 s (2,4-5,3 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t10-P03-PILA.jpg`_ — **c3-P03-PILA** · pallet con la pila de cajas del día · t10 @ 6,45 s (5,3-7,6 s)

### PROMPT DE IMAGEN (Nanobanana) — DEPOSITO

```
ugc, iphone shot. Hombre argentino 45 años, barba corta, buzo azul oscuro, de pie en un depósito con cajas de envío apiladas; de frente, mira a cámara, tranquilo. Luz de día. Plano medio. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Deposito | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Deposito | DOLOR 1/3 | **≈8,4 s** habla · 112 fonemas |
| 3 | Deposito | DOLOR 2/3 | **≈8,4 s** habla · 112 fonemas |
| 4 | Deposito | DOLOR 3/3 | **≈8,4 s** habla · 112 fonemas |
| 5 | Deposito | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,7 s** habla · 116 fonemas |
| 6 | Deposito | PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 7 | Deposito | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 8 | Deposito | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 9 | Deposito | OFERTA 2/2 | **≈8,9 s** habla · 119 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Ocho de la noche. Este es el último que sale hoy. Todo lo que ves acá atrás ya está cargado y se va. Mañana arrancamos de cero con la pila de hoy. **De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/3**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y te cuento algo: hace ___ años esto era yo solo, embalando en el comedor de mi casa, con ___ pedidos por día. Hoy somos un equipo y no damos abasto. **Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/3**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "No cambió el marketing: cambió que la gente lo probó y le bajó el pitido. Y es por algo que casi nadie sabe. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR 3/3**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "El pitido en el oído casi siempre nace en la poca sangre que le llega al oído. Y desde ahí, por más que pruebes cosas, el zumbido sigue sonando. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,7 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y si no vas a eso, se instala: el cerebro se acostumbra a escucharlo y cada mes cuesta más bajarlo. El ginkgo mejora el riego que le llega al oído. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "La melisa te baja la ansiedad y te ayuda a dormir. Y la B6, la B9, la B12, la vitamina C y el selenio completan los siete. **Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Quince gotas debajo de la lengua a la mañana y quince a la noche. Hoy son más de 5.000 personas en Argentina las que lo usan para bajarlo. **Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 1/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. Si comprás ahora, entrás en la pila de mañana. **Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,9 s · OFERTA 2/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "El link está acá abajo: dos por uno con envío gratis, y 60 días de garantía. Si vos no notás que baja, te vamos a devolver todo el dinero, sin excusas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 18

| plano | prompts |
|---|---|
| **c3-P01-MANOS-CAJA** · hook: POV manos levantando una caja del pallet · ACTING · entra en [HOOK] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. POV: close-up manos de hombre argentino 45 años de pie levantando una caja de cartón de una pila en un depósito; no mira a cámara, sólo las manos. Portón abierto, luz de día. no text. · **Veo:** Handheld POV. The hands lift the cardboard box slightly from the stack and steady it. No dialogue. · _t10 plano 1 · 0,0-2,4 s · pantalla completa · VIDEO. POV de manos y antebrazos con manga negra, depósito con camión al fondo (en la ref es de noche: acá se cuenta, el plano va de día). En edición: cartel del hook arriba (texto del cliente, estilo de la ref: blanco con contorno negro, sin caja, 0-5,2 s)._ |
| **c3-P02-MANOS-APOYADAS** · POV manos apoyadas sobre la caja ya cargada · ACTING · entra en [HOOK] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. POV: close-up manos de hombre argentino 45 años de pie apoyadas sobre una caja de cartón en una pila; no mira a cámara, sólo las manos. Portón abierto, camión al fondo, luz de día. no text. · **Veo:** Handheld POV. The hands pat the top of the box twice, as if closing the day's last load. No dialogue. · _t10 plano 2 · 2,4-5,3 s · pantalla completa · VIDEO. Mismo depósito que P01, otro encuadre (más bajo, manos abiertas sobre la caja). El cartel del hook sigue encima (0-5,2 s)._ |
| **c3-P03-PILA** · pallet con la pila de cajas del día · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Pallet alto de cajas de cartón apiladas envueltas en film transparente en un depósito de envíos, plano general de frente, sin personas; estantes y escritorio al fondo, portón abierto con luz de día. no text. · **Veo:** Static camera. The wrapped pallet stands still; dust floats in the daylight from the open door. No dialogue. · _t10 plano 3 · 5,3-7,6 s · pantalla completa · VIDEO. Plano general del pallet, sin manos ni personas (la ref muestra la pila a la derecha, camión al fondo)._ |
| **c3-P04-MANOS-GESTO** · POV manos sosteniendo una caja y abriendo una mano · ACTING · entra en [DOLOR 1/3] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. POV: close-up manos de hombre argentino 45 años de pie, una mano sostiene una caja y la otra se abre en gesto de 'somos muchos'; no mira a cámara, sólo manos. Depósito de día. no text. · **Veo:** Handheld POV. One hand holds the box while the other opens palm-up in a small gesture. No dialogue. · _t10 plano 4 · 7,6-11,4 s · pantalla completa · VIDEO. En la ref el plano dura 7,6 s: acá van dos clips (P04 y P04b) para no pasar 4 s por clip._ |
| **c3-P04b-COMEDOR** · manos embalando una caja en la mesa del comedor · ACTING · entra en [DOLOR 1/3] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre argentino 45 años sentado cerrando con cinta una caja de cartón sobre la mesa de un comedor; no mira a cámara, sólo las manos. Luz de día de ventana. no text. · **Veo:** Static camera. The hands pull packing tape across the top of the box and press it flat. No dialogue. · _t10 plano 4 (2.ª mitad) · 11,4-15,2 s · pantalla completa · VIDEO. Cubre «esto era yo solo, embalando en el comedor de mi casa»; en la ref este tramo sigue siendo el depósito, acá se agrega el comedor porque nuestro guión lo dice. Mismo hombre (manos, manga negra)._ |
| **c3-P05-FRASCO-MANO** · mano sosteniendo el frasco de gotero Mentra en el depósito · PRODUCT · entra en [DOLOR 2/3] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. Close-up mano de hombre argentino 45 años sosteniendo un frasco de gotero Mentra, el frasco llena medio cuadro, de frente; no mira a cámara; depósito borroso atrás con pallets y portón abierto, luz de día. · **Veo:** Handheld POV. The hand holds the bottle steady and tilts it slightly toward the camera. No dialogue. · _t10 plano 5 · 15,2-19,0 s · pantalla completa · VIDEO. En la ref la mano sostiene el pote TierraFertil con el depósito atrás; el frasco de gotero Mentra entra acá porque la ref muestra el producto (regla réplica 02-10). Sin «no text.» por el producto en cuadro._ |
| **c3-P05b-ETIQUETA** · manos pegando una etiqueta de envío en una caja de goteros · ACTING · entra en [DOLOR 2/3] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre argentino 45 años de pie pegando una etiqueta de envío en una caja de cartón sobre un pallet; no mira a cámara, sólo las manos. Depósito, luz de día. no text. · **Veo:** Handheld POV. The hands smooth a shipping label onto the box and slide it toward the next one. No dialogue. · _t10 plano 5 (2.ª mitad) · 19,0-22,9 s · pantalla completa · VIDEO. Cubre «la gente lo probó y le bajó el pitido» (más pedidos); en la ref el plano es un solo tramo de 7,7 s con el pote._ |
| **c3-P06-ARRIBA-OREJA** · split arriba: POV mano que se toca la oreja en el depósito · ACTING · entra en [DOLOR 3/3] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. POV: close-up mano de hombre argentino 45 años de pie que se aprieta la oreja, cansado, no mira a cámara, sólo la mano y el antebrazo; pallets de cajas borrosos atrás, luz de día. no text. · **Veo:** Handheld POV. The hand presses behind the ear, rubs once, and drops. No dialogue. · _t10 plano 6 · 22,9-26,9 s · pantalla dividida arriba-abajo (mitad de arriba) · VIDEO. En la ref arriba una mano desmenuza tierra seca en una maceta dentro del depósito y abajo un macro de tierra agrietada: acá arriba va la mano en la oreja y abajo P06-ABAJO. Va junto con P06-ABAJO, mismos tiempos._ |
| **c3-P06-ABAJO-SANGRE** · split abajo: render 3d del oído con poca sangre llegando · 3D DIGITAL · entra en [DOLOR 3/3] | **Nanobanana:** Render 3d macro del oído interno, vasos capilares finos y casi vacíos, apenas un hilo de sangre rojo oscuro que llega, textura seca y tensa, fondo oscuro liso. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in. A thin thread of dark red blood barely moves through the narrow vessels, which stay tense and dry. No dialogue. · _t10 plano 6 · 22,9-26,9 s · pantalla dividida arriba-abajo (mitad de abajo, macro) · VIDEO. En la ref abajo hay el macro de tierra agrietada; acá el 3D del oído con poca sangre. Costura: degradé (regla del split)._ |
| **c3-P06c-CEREBRO** · render 3d del cerebro con una zona naranja que se instala · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** Render 3d de un cerebro humano de perfil con una zona naranja luminosa que crece y se fija en el área auditiva, fondo oscuro liso. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in. The orange zone pulses and widens slowly, locking into the auditory area. No dialogue. · _t10 plano 6 (cola) · 26,9-29,9 s · pantalla completa · VIDEO. Cubre «se instala: el cerebro se acostumbra a escucharlo». La ref no tiene un clip propio en este tramo (sigue el macro de la tierra); se agrega para cubrir nuestro guión más largo._ |
| **c3-P07-GINKGO-CAJA** · POV manos con una caja de envío abierta y hojas de ginkgo · ACTING · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. POV: close-up manos de hombre argentino de 45 años sosteniendo una caja de cartón abierta con hojas frescas de ginkgo biloba dentro; no mira a cámara, sólo las manos. Depósito de envíos, luz de día. no text. · **Veo:** Handheld POV. The hands tilt the open box so the green ginkgo leaves catch the light. No dialogue. · _t10 plano 7 · 29,9-31,9 s · pantalla completa · VIDEO. POV de manos con caja en el depósito, como la ref. Ginkgo nombrado: las hojas deben ser REALES (si no sale, usar clip real del banco `ingredientes/real/r20-ginkgo_*`)._ |
| **c3-P08b-SIETE** · render 3d de siete esferas de luz entrando a un capilar · 3D DIGITAL · entra en [PRODUCTO] | **Nanobanana:** Render 3d de siete esferas de luz de distintos colores que entran una a una a un vaso capilar translúcido y lo iluminan por dentro, fondo oscuro liso. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in. Seven glowing spheres flow one by one into the translucent vessel, lighting it from inside. No dialogue. · _t10 plano 8 (2.ª parte) · 34,4-36,8 s · pantalla completa · VIDEO. Cubre «B6, B9, B12, vitamina C y selenio completan los siete» sin enumerar los activos en imagen._ |
| **c3-P09-SUBLINGUAL** · 3D sublingual: las gotas se absorben debajo de la lengua · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** Render 3d de dos gotas rosas que caen sobre el tejido bajo la lengua y se absorben hacia los vasos finos, corte anatómico, fondo oscuro liso. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in. Two pink drops land on the tissue under the tongue and sink into the tiny vessels. No dialogue. · _t10 plano 9 · 36,8-38,7 s · pantalla completa · VIDEO. o DEL BANCO sublingual/ (p. ej. the_drops_absorb_und_*). La ref es POV con la caja; «debajo de la lengua» pide el 3D sublingual (la pipeta nunca va a la boca)._ |
| **c3-P10-ARGENTINA** · render 3d del mapa de Argentina con miles de puntos de luz · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** Render 3d del mapa de Argentina hecho de miles de puntos de luz cálidos que se encienden desde varias ciudades, fondo oscuro liso. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in. Thousands of warm points of light switch on across the map one after another. No dialogue. · _t10 plano 10 · 38,7-40,9 s · pantalla completa · VIDEO. Render 3d como el plano 10 de la ref (planta con líquido negro); cubre «más de 5.000 personas en Argentina». Sin número escrito en imagen._ |
| **c3-P11-PILA-MANANA** · POV manos acomodando una caja sobre la pila de mañana · ACTING · entra en [OFERTA 1/2] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. POV: close-up manos de hombre argentino 45 años de pie apoyando una caja arriba de una pila de cajas en un depósito; no mira a cámara, sólo las manos. Luz de día, portón abierto. no text. · **Veo:** Handheld POV. The hands set the box on top of the stack and press it into place. No dialogue. · _t10 plano 11 · 40,9-43,5 s · pantalla completa · VIDEO. La ref dura 7,3 s en un solo POV; acá tres clips (P11, P11c, P11b) para cubrir el guión sin pasar 4 s por clip._ |
| **c3-P11c-ESPERANDO** · manos que golpean los dedos sobre una caja esperando · ACTING · entra en [OFERTA 1/2] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre argentino 45 años apoyadas en una caja de cartón, los dedos golpean la tapa con impaciencia; no mira a cámara, sólo las manos. Depósito de envíos, luz de día. no text. · **Veo:** Static camera. The fingers tap on the box lid slowly, restless, then stop. No dialogue. · _t10 plano 11 (parte) · 43,5-46,0 s · pantalla completa · VIDEO. Cubre «si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido»; plano agregado, la ref no lo tiene._ |
| **c3-P11b-DOS-FRASCOS** · POV manos con una caja de envío y dos frascos de gotero Mentra · PRODUCT · entra en [OFERTA 2/2] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. POV: close-up manos de hombre argentino 45 años sosteniendo una caja de cartón abierta con dos frascos de gotero Mentra iguales adentro, los frascos llenan medio cuadro; no mira a cámara. Depósito, luz de día. · **Veo:** Handheld POV. The hands hold the open box steady so the two bottles stay in view. No dialogue. · _t10 plano 11 (cola) · 46,0-48,2 s · pantalla completa · VIDEO. Cubre «dos por uno con envío gratis». Sin «no text.» por el producto en cuadro. En edición: cartel «2x1» sólo si la ref lo tiene (no lo tiene)._ |
| **c3-P12-DEVUELVO** · POV manos que entregan la caja cerrada · ACTING · entra en [OFERTA 2/2] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. POV: close-up manos de hombre argentino 45 años de pie ofreciendo hacia cámara una caja cerrada, una mano la sostiene y la otra señala; no mira a cámara, sólo manos. Depósito, luz de día. no text. · **Veo:** Handheld POV. The hands extend the closed box toward the camera, then one hand makes a small reassuring gesture. No dialogue. · _t10 plano 12 · 48,2-50,7 s · pantalla completa · VIDEO. Último plano de la ref (no hay endcard en t10): cubre «te vamos a devolver todo el dinero, sin excusas». Un clip ≤ 2,6 s; si la VO sigue después, queda este plano o una placa Mentra reciclada declarada._ |

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **c3-P08-NEURONAS** · render 3d de neuronas que se calman con luz azul · 3D DIGITAL · entra en [PRODUCTO] | **DEL BANCO (no se genera):** `otros/varios/r66-c3_red-pulse-fades-to-blue.mp4` (6.0 s) — Una representación 3D de un cerebro humano muestra una zona de inflamación roja que cambia gradualmente a púrpura y finalmente a un azul calmante. · _t10 plano 8 · 31,9-34,4 s · pantalla completa · VIDEO. Render 3d como el plano 8 de la ref (raíz con microorganismos); acá cubre «la melisa te baja la ansiedad y te ayuda a dormir». Se acelera a 1,07× si la acción no entra._ |

---

## R75 · c4 · 4 · de t11 (Tierra Fértil) — POV: «Despachamos más rápido de lo que fabricamos» (VO sobre b-roll)

Referencia **t11** · VO del dueño. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t11.jpg`_ — t11 @ 0,8 s · close-up manos de persona muestran cajas de TierraFértil apiladas en un almacén industrial (plano 1 de 17).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t11-P02-MESA-DER.jpg`_ — **c4-P02-MESA-DER** · POV manos hacia la mesa con los frascos terminados · t11 @ 2,54 s (1,5-3,57 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t11-P03-PROBLEMA.jpg`_ — **c4-P03-PROBLEMA** · POV manos abiertas ante la línea de envasado · t11 @ 3,95 s (3,57-4,33 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t11-P04-DESPACHAMOS.jpg`_ — **c4-P04-DESPACHAMOS** · POV manos señalan la mesa de frascos y el fondo del taller · t11 @ 5,63 s (4,33-6,93 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t11-P05-NO-VENDER.jpg`_ — **c4-P05-NO-VENDER** · POV una mano señala los frascos en la mesa · t11 @ 7,48 s (6,93-8,03 s)

### PROMPT DE IMAGEN (Nanobanana) — DEPOSITO

```
ugc, iphone shot. Hombre argentino 45 años, barba corta, buzo azul oscuro, de pie en un depósito con cajas de envío apiladas; de frente, mira a cámara, tranquilo. Luz de día. Plano medio. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Deposito | HOOK + DOLOR | **≈8,4 s** habla · 112 fonemas |
| 2 | Deposito | DOLOR 1/3 | **≈8,4 s** habla · 112 fonemas |
| 3 | Deposito | DOLOR 2/3 | **≈8,7 s** habla · 116 fonemas |
| 4 | Deposito | DOLOR 3/3 | **≈8,4 s** habla · 112 fonemas |
| 5 | Deposito | DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 6 | Deposito | PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 7 | Deposito | PRODUCTO + PRUEBA SOCIAL | **≈8,8 s** habla · 117 fonemas |
| 8 | Deposito | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 9 | Deposito | OFERTA 2/2 | **≈8,9 s** habla · 119 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK + DOLOR**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Esta pila es lo que sale hoy, y esta otra es lo que tenemos hecho. Y acá está el problema. Despachamos más rápido de lo que podemos producir. **Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/3**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y no es por vender más: es porque esto lleva tiempo hacerlo. Cada tanda lleva los siete activos en su dosis, y eso no se acelera. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,7 s · DOLOR 2/3**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Si lo apurás, te queda un frasco que no sirve, y eso no lo vamos a mandar. Preferimos ir atrasados antes que mandarte algo que no te baje el pitido. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR 3/3**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "¿Y para qué sirve? El pitido en el oído casi siempre nace en la poca sangre que le llega al oído. **Esto lo tendría que saber todo el mundo. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y desde ahí, por más que te cuides, el zumbido no baja. Y cuanto más lo dejás, más se instala, y más cuesta bajarlo. Esto va justo ahí. **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "El ginkgo mejora el riego del oído, la melisa te baja la ansiedad y te ayuda a dormir, y las vitaminas B6, B9, B12, **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,8 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "C y el selenio completan la fórmula. Quince gotas debajo de la lengua a la mañana y quince a la noche. Ya lo usan más de 5.000 personas en Argentina." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 1/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. Lo que está hecho sale; lo demás tiene que esperar a la próxima tanda." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,9 s · OFERTA 2/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "El link está acá abajo: dos por uno con envío gratis, y 60 días de garantía. Si vos no notás que baja, te vamos a devolver todo el dinero, sin excusas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 32

| plano | prompts |
|---|---|
| **c4-P01-MESA-IZQ** · POV manos abiertas hacia la bandeja de frascos listos · ACTING · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. POV de un hombre de pie, plano medio: manos abiertas, palmas arriba, señalando a la izquierda una bandeja de frascos de gotero Mentra sobre una mesa de acero de envasado; no mira a cámara. Taller de día. · **Veo:** Static camera. The open hands sway slightly toward the tray of bottles. No dialogue. · _t11 plano 1 · 0,0-1,5 s · pantalla completa · VIDEO. POV filmado por el dueño, sector PRODUCCIÓN/ENVASADO (c3 es la pila de envíos). En edición: cartel «POV: …» redondeado blanco arriba, estilo de la ref._ |
| **c4-P02-MESA-DER** · POV manos hacia la mesa con los frascos terminados · ACTING · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. POV de un hombre: sus manos se abren hacia una mesa de acero con cinco frascos de gotero Mentra apilados, cajas de cartón debajo. Taller de día, luz de techo, plano medio, no mira a cámara. · **Veo:** Static camera. The hands gesture slowly toward the bottles on the steel table. No dialogue. · _t11 plano 2 · 1,5-3,57 s · pantalla completa · VIDEO. Mismo POV que P01 pero cámara girada a la mesa de frascos (diferenciar encuadre y acción)._ |
| **c4-P03-PROBLEMA** · POV manos abiertas ante la línea de envasado · ACTING · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. POV de un hombre de pie: manos abiertas, palmas arriba y gesto de mostrar, frente a una línea de envasado con frascos de gotero Mentra alineados en una cinta; no mira a cámara. Taller de día. · **Veo:** Static camera. Both open hands lift slightly as if asking. No dialogue. · _t11 plano 3 · 3,57-4,33 s · pantalla completa · VIDEO. Plano corto (0,8 s): manos abiertas, cámara a la altura del pecho._ |
| **c4-P04-DESPACHAMOS** · POV manos señalan la mesa de frascos y el fondo del taller · ACTING · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. POV de un hombre de pie: manos abiertas hacia una mesa de acero con cuatro frascos de gotero Mentra; al fondo, tanques y dos operarios envasando; no mira a cámara. Taller de día, luz de techo. · **Veo:** Static camera. The hands open wider toward the workshop. No dialogue. · _t11 plano 4 · 4,33-6,93 s · pantalla completa · VIDEO. Plano más abierto: se ve el taller entero._ |
| **c4-P05-NO-VENDER** · POV una mano señala los frascos en la mesa · ACTING · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. POV de un hombre caminando: su mano derecha señala a la derecha frascos de gotero Mentra apilados sobre una mesa de acero; un rollo de cinta junto a ellos; no mira a cámara. Taller de día. · **Veo:** Static camera. The right hand points toward the stacked bottles. No dialogue. · _t11 plano 5 · 6,93-8,03 s · pantalla completa · VIDEO. Se camina hacia la mesa; una sola mano señala._ |
| **c4-P06-LLEVA-TIEMPO** · POV la mano señala de cerca los frascos de la mesa · ACTING · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. POV de un hombre: su mano señala de cerca dos frascos de gotero Mentra en primer plano sobre una mesa de acero; al fondo, el taller de envasado desenfocado; no mira a cámara. Luz de día. · **Veo:** Static camera. The pointing hand taps the air toward the bottles. No dialogue. · _t11 plano 6 · 8,03-9,77 s · pantalla completa · VIDEO. Más cerca de la mesa que P05: los frascos ocupan el borde derecho del cuadro._ |
| **c4-P07-FRASCO-MANO** · arriba: mano sostiene el frasco de gotero Mentra en el taller · ACTING · entra en [DOLOR 1/3] | **Nanobanana:** ugc, iphone shot. POV: las manos de un hombre sostienen un frasco de gotero Mentra al pecho, sobre una mesa de acero; cajas de cartón detrás; no mira a cámara. Taller de día, plano a la altura del pecho. · **Veo:** Static camera. The hands turn the bottle slightly in the light. No dialogue. · _t11 plano 7 · 9,8-13,1 s · pantalla dividida arriba-abajo: este clip es la MITAD DE ARRIBA (pantalla de 9:8 aprox.). VIDEO. Abajo va P07b. El cartel de palabras clave de la ref va como subtítulo estándar._ |
| **c4-P07b-ACTIVOS-3D** · abajo: render 3d de hojas de ginkgo y melisa flotando · 3D DIGITAL · entra en [DOLOR 1/3] | **Nanobanana:** Render 3d de hojas de ginkgo y melisa flotando sobre fondo oscuro liso, con partículas verdes luminosas alrededor, vista cercana. Ultrarrealista, sin personas. no text. · **Veo:** Slow push-in. The leaves rotate gently and the green particles drift upward. No dialogue. · _t11 plano 7 · 9,8-13,1 s · MITAD DE ABAJO de la pantalla dividida (en la ref: bacterias/esferas en render 3d). VIDEO. Copia el estilo de la ref (render 3d); acá son los activos._ |
| **c4-P07c-FRASCO-MANO-2** · arriba: mano gira el frasco de gotero Mentra · ACTING · entra en [DOLOR 1/3] | **Nanobanana:** ugc, iphone shot. POV de un hombre de pie, plano cercano: su mano gira un frasco de gotero Mentra, cerca de la cámara, sobre fondo desenfocado de mesa de envasado y tanques; no mira a cámara. Luz de día. · **Veo:** Static camera. The hand lifts the bottle a little toward the lens. No dialogue. · _t11 plano 7 · 13,1-16,5 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA, segundo clip del plano 7 (≤4 s por clip). VIDEO. Abajo va P07d._ |
| **c4-P07d-ACTIVOS-3D-2** · abajo: render 3d de siete esferas luminosas (los activos) · 3D DIGITAL · entra en [DOLOR 1/3] | **Nanobanana:** Render 3d de siete esferas luminosas de colores cálidos flotando juntas sobre fondo oscuro liso, brillo suave, vista cercana. Ultrarrealista, sin personas. no text. · **Veo:** Slow push-in. The seven spheres orbit slowly around each other. No dialogue. · _t11 plano 7 · 13,1-16,5 s · MITAD DE ABAJO de la pantalla dividida, segundo clip. VIDEO._ |
| **c4-P08-ESO-NO-SE-ACELERA** · arriba: mano muestra el frasco de gotero Mentra a cámara · ACTING · entra en [DOLOR 1/3] | **Nanobanana:** ugc, iphone shot. POV de un hombre de pie, plano cercano: su mano muestra un frasco de gotero Mentra de frente a cámara, sobre mesa de envasado desenfocada; no mira a cámara. Taller de día, luz de techo. · **Veo:** Static camera. The hand holds the bottle steady in front of the lens. No dialogue. · _t11 plano 8 · 16,53-17,53 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA. VIDEO. Abajo repite el render 3d de P07d._ |
| **c4-P09-SELLAR-FRASCO** · arriba: el dueño de perfil sella un frasco · ACTING · entra en [DOLOR 2/3] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, barba corta, buzo azul, de pie, de perfil, no mira a cámara, serio, cierra con las manos la tapa de un frasco de gotero Mentra sobre una mesa de acero. Taller de día. · **Veo:** Static camera. He presses the cap of the bottle down firmly with both hands. No dialogue. · _t11 plano 9 · 17,53-18,33 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA. VIDEO. = MISMO HOMBRE DEL A-ROLL (misma ropa: buzo oscuro). Abajo va P09b._ |
| **c4-P09b-GOTERO-APAGADO-3D** · abajo: render 3d de gotas apagadas, sin brillo · 3D DIGITAL · entra en [DOLOR 2/3] | **Nanobanana:** Render 3d de una gota de líquido opaco y grisáceo cayendo de un gotero a un fondo oscuro liso, sin brillo, vista cercana. Ultrarrealista, sin personas. no text. · **Veo:** Slow push-in. The dull grey drop swells and falls without any glow. No dialogue. · _t11 planos 9 y 10 (de 17,53 a 19,0) · MITAD DE ABAJO de la pantalla dividida (en la ref: render 3d de un cúmulo de bacterias). VIDEO. Cubre «si lo apurás… te queda un frasco que no sirve»._ |
| **c4-P10-TE-QUEDA** · arriba: el dueño sella el frasco, plano más cercano · ACTING · entra en [DOLOR 2/3] · **= MISMO HOMBRE DEL A-ROLL («Deposito»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, barba, buzo azul, de pie, de perfil, no mira a cámara, serio, sostiene un frasco de gotero Mentra y lo aprieta con la otra mano, sobre una mesa de acero. Taller de día. · **Veo:** Static camera. He tightens the cap and lets go of the bottle. No dialogue. · _t11 plano 10 · 18,33-19,0 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA. VIDEO. = MISMO HOMBRE DEL A-ROLL; encuadre más cercano que P09._ |
| **c4-P11-FRASCO-VENTANA** · frasco de gotero Mentra sobre madera junto a la ventana · PRODUCT · entra en [DOLOR 2/3] | **Nanobanana:** ugc, iphone shot. Frasco de gotero Mentra de frente, apoyado, llenando medio cuadro, sobre un estante de madera junto a una ventana con luz de día; otro frasco desenfocado detrás. Primer plano a la altura del frasco. · **Veo:** Static camera. The bottle stays still while soft daylight shifts across the label. No dialogue. · _t11 plano 11 · 19,0-22,5 s · pantalla completa · VIDEO. En la ref es una foto de producto de IA con partículas en el aire. En edición: cartel «QUE NO FUNCIONE» tipo placa blanca sin caja (ref 24,25-25,75 s)._ |
| **c4-P11b-FRASCO-VENTANA-2** · dos frascos de gotero Mentra en el estante, ángulo lateral · PRODUCT · entra en [DOLOR 2/3] | **Nanobanana:** ugc, iphone shot. Dos frascos de gotero Mentra apoyados sobre un estante de madera, vistos de tres cuartos desde la derecha, luz de día cálida de ventana. Primer plano bajo, el frasco de adelante llena medio cuadro. · **Veo:** Static camera. Dust motes float slowly in the window light. No dialogue. · _t11 plano 11 · 22,5-26,0 s · pantalla completa · VIDEO. Segundo clip del plano 11 (≤4 s por clip), ángulo distinto al P11._ |
| **c4-P12-HOJAS-SECAS** · arriba: mano con hojas secas de ginkgo · ACTING · entra en [DOLOR 3/3] | **Nanobanana:** ugc, iphone shot. POV: una mano de hombre sostiene hojas de ginkgo secas y quebradizas sobre una mesa de acero; la otra mano apoyada al borde, plano cercano, no mira a cámara. Taller de envasado desenfocado, luz de día. · **Veo:** Static camera. The fingers crumble the dry leaves slowly. No dialogue. · _t11 plano 12 · 26,0-29,9 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA (en la ref: mano con tierra seca). VIDEO. Abajo va P12b._ |
| **c4-P12b-OIDO-POCA-SANGRE-3D** · abajo: render 3d del oído con pocos capilares finos · 3D DIGITAL · entra en [DOLOR 3/3] | **Nanobanana:** Render 3d en corte del oído interno con capilares finos y pálidos, casi sin sangre fluyendo, tonos fríos azulados, vista cercana. Ultrarrealista, sin personas. no text. · **Veo:** Slow push-in. The thin capillaries barely pulse with a weak trickle of blood. No dialogue. · _t11 plano 12 · 26,0-29,9 s · MITAD DE ABAJO de la pantalla dividida (en la ref: tierra seca agrietada en una maceta). VIDEO. Cubre «nace en la poca sangre que le llega al oído»._ |
| **c4-P12c-HOJAS-SECAS-2** · arriba: la mano deja caer el polvo de hojas secas · ACTING · entra en [DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** ugc, iphone shot. POV: una mano de hombre deja caer polvo de hojas secas sobre una mesa de acero del taller; cajas de cartón a un lado; no mira a cámara. Plano cercano, luz de día. · **Veo:** Static camera. The dust falls from the open hand onto the table. No dialogue. · _t11 plano 12 · 29,9-33,87 s · pantalla dividida arriba-abajo: MITAD DE ARRIBA, segundo clip. VIDEO. Abajo va P12d._ |
| **c4-P12d-ZUMBIDO-3D** · abajo: render 3d del oído con un halo naranja que se instala · 3D DIGITAL · entra en [DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** Render 3d de una cabeza humana de perfil, oído con un halo naranja pulsante y ondas finas alrededor, fondo oscuro liso, vista cercana. Ultrarrealista. no text. · **Veo:** Slow push-in. The orange halo pulses and the waves spread wider. No dialogue. · _t11 plano 12 · 29,9-33,87 s · MITAD DE ABAJO de la pantalla dividida, segundo clip. VIDEO. Cubre «el zumbido no baja… más se instala»._ |
| **c4-P13-ESTO-VA-AHI** · POV manos abiertas hacia la mesa de frascos · ACTING · entra en [DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** ugc, iphone shot. POV de un hombre: sus manos abiertas, palmas arriba, hacia una mesa de acero con frascos de gotero Mentra apilados y una caja de cartón debajo; plano medio, no mira a cámara. Taller de día. · **Veo:** Static camera. The open hands present the table of bottles. No dialogue. · _t11 plano 13 · 33,87-35,8 s · pantalla completa · VIDEO. Cubre «Esto va justo ahí»._ |
| **c4-P14b-GINKGO-MELISA-REAL** · hojas reales de ginkgo y ramita de melisa sobre madera · PRODUCT · entra en [PRODUCTO] | **Nanobanana:** ugc, iphone shot. Hojas verdes reales de ginkgo y una ramita de melisa sobre una mesa de madera, junto a un frasco de gotero Mentra, luz de ventana de día. Primer plano cenital. · **Veo:** Static camera. Soft daylight moves slowly across the leaves. No dialogue. · _t11 plano 14 · 39,0-41,6 s · pantalla completa · VIDEO. Ginkgo real (hojas), nunca 3D dorado. Cubre «el ginkgo… la melisa te baja la ansiedad»._ |
| **c4-P14c-MELISA-DORMIR** · mujer durmiendo tranquila en la cama de día · ACTING · entra en [PRODUCTO] | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, acostada de lado en una cama con sábanas claras, ojos cerrados, tranquila y relajada, no mira a cámara. Dormitorio de día con luz suave de ventana. · **Veo:** Static camera. She breathes slowly and settles deeper into the pillow. No dialogue. · _EXTRA para cubrir el guión («la melisa… te ayuda a dormir»). Estilo del plano 14, ref 35,8-41,6 s · pantalla completa · VIDEO. Persona de otra edad que el a-roll._ |
| **c4-P14d-VITAMINAS-3D** · render 3d de esferas luminosas de vitaminas y selenio · 3D DIGITAL · entra en [PRODUCTO] | **Nanobanana:** Render 3d de cinco esferas luminosas de distintos colores cálidos que se unen en una sola, fondo oscuro liso, brillo suave, vista cercana. Ultrarrealista, sin personas. no text. · **Veo:** Slow push-in. The spheres drift together and merge into a single glowing sphere. No dialogue. · _EXTRA para cubrir el guión («las vitaminas B6, B9, B12, C y el selenio completan la fórmula»). Estilo del plano 14, ref 35,8-41,6 s · pantalla completa · VIDEO._ |
| **c4-P14e-SUBLINGUAL-3D** · render 3d de gotas absorbiéndose debajo de la lengua · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** Render 3d en corte de la zona debajo de la lengua: gotas rosas que se absorben en el tejido y los vasos finos se iluminan, vista cercana. Ultrarrealista, sin personas. no text. · **Veo:** Slow push-in. The pink drops sink into the tissue and the thin vessels glow. No dialogue. · _EXTRA para cubrir «quince gotas debajo de la lengua» (la pipeta nunca va a la boca). Estilo del plano 14, ref 35,8-41,6 s · pantalla completa · VIDEO. O DEL BANCO sublingual/._ |
| **c4-P14f-FRASCOS-5000** · filas de frascos de gotero Mentra alineados en la mesa, vista alta · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Vista alta de muchas filas de frascos de gotero Mentra alineados sobre una mesa de acero de envasado, luz de techo de taller de día. Plano abierto, frascos en cuadro hasta los bordes. · **Veo:** Static camera. The rows of bottles stay still while the light flickers slightly. No dialogue. · _EXTRA para cubrir «ya lo usan más de 5.000 personas en Argentina». Estilo del plano 15, ref 41,6-45,1 s · pantalla completa · VIDEO._ |
| **c4-P15-FABRICADO-SALE** · POV manos abiertas hacia los frascos terminados · ACTING · entra en [OFERTA 1/2] | **Nanobanana:** ugc, iphone shot. POV de un hombre: sus manos abiertas, palmas arriba, hacia una mesa de acero con frascos de gotero Mentra apilados en tres filas; al fondo, tanques de acero; no mira a cámara. Taller de día. · **Veo:** Static camera. The open hands gesture toward the finished bottles. No dialogue. · _t11 plano 15 · 41,6-45,1 s · pantalla completa · VIDEO. Cubre «lo que está hecho sale; lo demás tiene que esperar a la próxima tanda»._ |
| **c4-P15b-MISMO-PITIDO** · hombre sentado en el borde de la cama, se toca el oído · ACTING · entra en [OFERTA 1/2] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, sentado en el borde de la cama, se toca la oreja con dos dedos, resignado, no mira a cámara. Dormitorio de día con luz de ventana. · **Veo:** Static camera. He presses his ear with two fingers and sighs. No dialogue. · _EXTRA para cubrir «si seguís esperando… mañana te levantás con el mismo pitido». Estilo del plano 15, ref 41,6-45,1 s · pantalla completa · VIDEO. Otro hombre que el a-roll._ |
| **c4-P15c-LINK-ABAJO** · POV una mano señala hacia abajo, frascos en la mesa · ACTING · entra en [OFERTA 2/2] | **Nanobanana:** ugc, iphone shot. POV de un hombre de pie: su mano señala hacia el piso de cemento, con la otra abierta; no mira a cámara; a la derecha, una mesa de acero con frascos de gotero Mentra. Taller de día. · **Veo:** Static camera. The hand points downward twice. No dialogue. · _t11 plano 15 · 45,1-48,97 s · pantalla completa · VIDEO. Segundo clip del plano 15 (≤4 s). Cubre «el link está acá abajo»._ |
| **c4-P15d-DOS-POR-UNO** · dos frascos de gotero Mentra junto a una caja de envío · PRODUCT · entra en [OFERTA 2/2] | **Nanobanana:** ugc, iphone shot. Dos frascos de gotero Mentra juntos sobre una mesa de acero, junto a una caja de cartón cerrada con cinta, primer plano. Taller de día, luz de techo. · **Veo:** Static camera. A hand sets the closed shipping box next to the bottles. No dialogue. · _EXTRA para cubrir «dos por uno con envío gratis». Estilo del plano 15, ref 45,1-48,97 s · pantalla completa · VIDEO._ |
| **c4-P16-SI-NO-FUNCIONA** · POV manos abiertas, gesto de «si no funciona» · ACTING · entra en [OFERTA 2/2] | **Nanobanana:** ugc, iphone shot. POV de un hombre de pie: ambas manos abiertas, palmas arriba, ante una mesa de acero con frascos de gotero Mentra; al fondo, un operario envasando; no mira a cámara. Taller de día, luz de techo. · **Veo:** Static camera. Both open hands lift slightly, as if shrugging. No dialogue. · _t11 plano 16 · 48,97-50,5 s · pantalla completa · VIDEO. Cubre «si vos no notás que baja, te vamos a devolver todo el dinero»._ |
| **c4-P17-LA-PLATA** · POV la mano se retira, quedan los frascos en la mesa · ACTING · entra en [OFERTA 2/2] | **Nanobanana:** ugc, iphone shot. POV de un hombre: una mano sale del cuadro por la derecha; queda una mesa de acero con frascos de gotero Mentra apilados y cajas debajo; no mira a cámara. Taller de envasado de día. · **Veo:** Static camera. The hand withdraws from the frame, leaving the bottles still. No dialogue. · _t11 plano 17 · 50,5-50,92 s · pantalla completa · VIDEO. Plano final de 0,4 s, sin endcard en la ref (se recicla una placa Mentra si el cierre lo pide)._ |

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **c4-P14-OIDO-FLUJO-3D** · render 3d del oído interno con la sangre volviendo a fluir · 3D DIGITAL · entra en [PRODUCTO] | **DEL BANCO (no se genera):** `oido/circulacion/r66-c3_blood-vessels-lighting-up.mp4` (6.0 s) — Una animación 3D del oído interno con una hoja de ginkgo que flota y sale del encuadre hacia la derecha. · _t11 plano 14 · 35,8-39,0 s · pantalla completa · VIDEO. En la ref: corte de suelo con raíces (render 3d). Cubre «El ginkgo mejora el riego del oído»._ |

---

## R75 · c5 · 5 · de t12 (Humedex) — «El ginkgo y la melisa en un solo gotero» (VO sobre b-roll)

Referencia **t12** · VO masculina. · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t12.jpg`_ — t12 @ 0,8 s · POV: cepillan una membrana verde sobre una superficie gris, con un fondo de pared (plano 1 de 12).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t12-P02-MELISA-RAMITA.jpg`_ — **c5-P02-MELISA-RAMITA** · ramita de melisa sobre la mesada · t12 @ 2,24 s (1,5-2,97 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t12-P03-FRASCO-MESA.jpg`_ — **c5-P03-FRASCO-MESA** · frasco de gotero Mentra de frente sobre la mesa · t12 @ 4,5 s (2,97-6,03 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t12-P04-FRASCO-GRANDE.jpg`_ — **c5-P04-FRASCO-GRANDE** · placa: el frasco Mentra llena el cuadro · t12 @ 7,65 s (6,03-9,27 s)

### PROMPT DE IMAGEN (Nanobanana) — LOCUTOR

```
ugc, iphone shot. Hombre argentino 45 años, pelo corto oscuro, camisa celeste, sentado en un living luminoso; de frente, mira a cámara, tranquilo. Luz de día. Plano medio a la altura de los ojos. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Locutor | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Locutor | HOOK + DOLOR | **≈8,4 s** habla · 112 fonemas |
| 3 | Locutor | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 4 | Locutor | PRODUCTO | **≈9,0 s** habla · 120 fonemas |
| 5 | Locutor | PRODUCTO + PRUEBA SOCIAL | **≈8,5 s** habla · 113 fonemas |
| 6 | Locutor | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | Locutor | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Seguro conocés el ginkgo para el pitido en el oído. Seguro conocés la melisa para dormir. **Esto lo tendría que saber todo el mundo. Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · HOOK + DOLOR**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Bueno, nosotros te traemos los dos en un solo gotero. Y si probaste uno solo, ya sabés que no alcanza: el zumbido sigue ahí. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y cuanto más lo dejás, más se instala. Mentra junta lo mejor de cada uno: el riego que el ginkgo le da al oído y la calma de la melisa. **Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈9,0 s · PRODUCTO**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y le suma lo que ninguno tiene solo: la B6, la B9, la B12, la vitamina C y el selenio, en gotas debajo de la lengua que entran directo a la sangre." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Quince gotas a la mañana, quince a la noche, y listo. Ya lo usan más de 5.000 personas en Argentina. **Es una de esas cosas que conviene saber. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · OFERTA 1/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Si no hacés nada, mañana te levantás con el mismo pitido. Tiene 60 días de garantía, y el segundo frasco te llega gratis a la puerta. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · OFERTA 2/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Tocá acá abajo: dos por uno y envío gratis a todo el país. **Y te lo digo con conocimiento de causa. Es algo que casi nadie te explica. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 17

| plano | prompts |
|---|---|
| **c5-P01-GINKGO-HOJAS** · hojas reales de ginkgo sobre la mesa · PRODUCT · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Vista cenital de hojas reales de ginkgo en forma de abanico, esparcidas sobre una mesa de madera clara, luz de ventana de día. Nadie en cuadro. no text. · **Veo:** Handheld POV. The camera drifts slowly over the scattered ginkgo leaves. No dialogue. · _t12 plano 1 · 0,0-1,5 s · pantalla completa · VIDEO. En la ref es un POV cenital de una escoba esparciendo membrana gris; acá hojas de ginkgo REAL (nunca el 3D dorado). Subtítulo de una palabra en la ref = subtítulo estándar de la casa._ |
| **c5-P02-MELISA-RAMITA** · ramita de melisa sobre la mesada · PRODUCT · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Primer plano de una ramita de melisa con hojas verdes y florcitas blancas sobre la mesada de una cocina, luz de día de ventana, fondo desenfocado. Nadie en cuadro. no text. · **Veo:** Static camera. A soft breeze moves the melisa leaves slightly. No dialogue. · _t12 plano 2 · 1,5-2,97 s · pantalla completa · VIDEO. En la ref: close-up de un rodillo aplicando membrana (sin manos); acá la melisa._ |
| **c5-P03-FRASCO-MESA** · frasco de gotero Mentra de frente sobre la mesa · PRODUCT · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. Frasco de gotero Mentra de frente sobre una mesa de madera junto a la ventana de un living, llena medio cuadro, de día, ventana desenfocada al fondo. Primer plano a la altura del frasco. · **Veo:** Static camera, the Mentra dropper bottle stays still; the window light shifts slightly. No dialogue. · _t12 plano 3 · 2,97-6,03 s · pantalla completa · VIDEO. La ref muestra el balde del producto de frente en una terraza (el balde llena el cuadro); acá el frasco Mentra puertas adentro. Dura 3 s: un solo clip._ |
| **c5-P03b-OIDO-ZUMBIDO** · render 3d: el oído con ondas rojas que no paran · 3D DIGITAL · entra en [HOOK + DOLOR] | **Nanobanana:** Render 3D de una cabeza humana de perfil, translúcida, con el oído interno resaltado en rojo y ondas rojas que salen sin parar, fondo oscuro liso. Nadie más en cuadro. no text. · **Veo:** Slow push-in. The red ear pulses and rings of sound waves ripple outward. No dialogue. · _t12 plano 3 (clip extra para cubrir «si probaste uno solo… el zumbido sigue ahí») · 2,97-6,03 s · pantalla completa · VIDEO. Va después de P03; nuestro guión es más largo que el de la ref._ |
| **c5-P04-FRASCO-GRANDE** · placa: el frasco Mentra llena el cuadro · PRODUCT · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** ugc, iphone shot. Frasco de gotero Mentra de frente muy cerca de la cámara, ocupa casi todo el cuadro, sobre una mesada de cocina, luz de día, fondo desenfocado. Primer plano. · **Veo:** Static camera. The Mentra dropper bottle stays still, light shifts slightly. No dialogue. · _t12 plano 4 · 6,03-9,27 s · pantalla completa · VIDEO. En la ref es una placa: el balde llena el cuadro y encima aparece ese mismo balde chico (zoom en edición). Acá: el frasco grande; en edición se superpone el frasco chico centrado arriba. Dura 3,2 s._ |
| **c5-P04b-ESPIRAL-SE-INSTALA** · render 3d: la espiral del pitido que crece · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** Render 3D de un primer plano del oído interno translúcido con una espiral naranja luminosa que va creciendo y ocupando más espacio, fondo oscuro liso. Nadie más en cuadro. no text. · **Veo:** Slow push-in. The orange spiral slowly grows and fills more of the inner ear. No dialogue. · _t12 plano 4 (clip extra para «cuanto más lo dejás, más se instala») · 6,03-9,27 s · pantalla completa · VIDEO. Va antes de P04 en la lectura del guión._ |
| **c5-P05-MANOS-FRASCO** · manos de mujer con el frasco Mentra · PRODUCT · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie sosteniendo un frasco de gotero Mentra frente a ella, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Cocina de día. · **Veo:** Static camera. The hands turn the Mentra dropper bottle slightly toward the light. No dialogue. · _t12 plano 5 · 9,27-11,47 s · pantalla completa · VIDEO. En la ref: hombre con guante lleva el balde (manos y balde). Acá las manos con el frasco._ |
| **c5-P05b-SANGRE-OIDO** · render 3d: la sangre fluye hacia el oído (ginkgo) y calma (melisa) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** Render 3D de capilares y vasos translúcidos con sangre roja que fluye hacia el oído interno, brillo cálido que se vuelve verde suave al llegar, fondo oscuro liso. Nadie más en cuadro. no text. · **Veo:** Slow push-in. Red blood flows along the vessels toward the ear and a soft green glow spreads. No dialogue. · _t12 plano 5 (clip extra para «el riego que el ginkgo le da al oído y la calma de la melisa») · 9,27-11,47 s · pantalla completa · VIDEO._ |
| **c5-P06-MUJER-ETIQUETA** · mujer de perfil lee el frasco en la cocina · ACTING · entra en [PRODUCTO] | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, de pie en una cocina de día, de perfil, mira el frasco de gotero Mentra que sostiene en la mano; no mira a cámara, serena. Plano medio. · **Veo:** Static camera. She reads the label of the Mentra dropper bottle and nods slightly. No dialogue. · _t12 plano 6 · 11,47-13,2 s · pantalla completa · VIDEO. En la ref: hombre ~30 de pie de perfil aplicando con rodillo. Persona distinta en cada plano._ |
| **c5-P06b-NUTRIENTES-3D** · render 3d: gota dorada con partículas de nutrientes · 3D DIGITAL · entra en [PRODUCTO] | **Nanobanana:** Render 3D de una gota dorada translúcida suspendida, con cinco partículas de colores distintos girando adentro, fondo oscuro liso con brillo cálido. Nadie en cuadro. no text. · **Veo:** Slow push-in. The golden drop rotates slowly while the colored particles orbit inside. No dialogue. · _t12 plano 6 (clip extra para «la B6, la B9, la B12, la vitamina C y el selenio») · 11,47-13,2 s · pantalla completa · VIDEO._ |
| **c5-P07-MUJER-PERFIL** · mujer de pie de perfil, frasco en la mano · ACTING · entra en [PRODUCTO] | **Nanobanana:** ugc, iphone shot. Mujer argentina 42 años, de pie en un living de día, de perfil, sostiene un frasco de gotero Mentra a la altura del pecho; no mira a cámara, tranquila. Plano medio, luz de ventana. · **Veo:** Static camera. She holds the Mentra dropper bottle and breathes out, relaxing her shoulders. No dialogue. · _t12 plano 7 (primera mitad) · 13,2-15,3 s · pantalla completa · VIDEO. En la ref: mujer 40 años de pie de perfil rodillando una terraza con el balde al lado. Persona distinta de P06 (otra edad, otro cuarto)._ |
| **c5-P07b-SUBLINGUAL-3D** · 3D sublingual: las gotas se absorben debajo de la lengua · 3D DIGITAL · entra en [PRODUCTO] | **Nanobanana:** Render 3D de corte de la boca: gotas rosas que se absorben debajo de la lengua y pasan a los vasos de sangre, fondo oscuro liso. Nadie más en cuadro. no text. · **Veo:** Slow push-in. The pink drops are absorbed under the tongue and flow into the blood vessels. No dialogue. · _t12 plano 7 (segunda mitad, para «gotas debajo de la lengua que entran directo a la sangre») · 15,3-17,43 s · pantalla completa · VIDEO. O DEL BANCO sublingual/. La pipeta NUNCA entra a la boca._ |
| **c5-P08-HOMBRE-MANANA** · hombre de perfil con el frasco, por la mañana · ACTING · entra en [PRODUCTO + PRUEBA SOCIAL] · **= MISMO HOMBRE DEL A-ROLL («Locutor»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, con gorra, de pie en una cocina de mañana con luz de ventana, de perfil, sostiene el frasco de gotero Mentra; no mira a cámara, serio. Plano medio. · **Veo:** Static camera. He looks at the Mentra dropper bottle and puts it on the counter. No dialogue. · _t12 plano 8 · 17,43-19,73 s · pantalla completa · VIDEO. En la ref: hombre con gorra y mameluco rodillando una terraza. Para «quince gotas a la mañana, quince a la noche»._ |
| **c5-P09-MUJER-ALIVIADA** · mujer mayor sentada, aliviada · ACTING · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Mujer argentina 60 años, sentada en un sillón del living de día con una taza, de perfil, no mira a cámara, aliviada y sonriente. Plano medio, luz de ventana. · **Veo:** Static camera. She smiles softly and takes a sip from the cup. No dialogue. · _t12 plano 9 · 19,73-21,3 s · pantalla completa · VIDEO. En la ref: hombre joven de perfil rodillando una chapa. Para «ya lo usan más de 5.000 personas en Argentina»._ |
| **c5-P10-MANOS-OIDO** · manos de mujer que se tapan el oído en la cama · ACTING · entra en [OFERTA 1/2] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer sentada en el borde de la cama de día que se tapan el oído; no mira a cámara, sólo las manos en cuadro, agobiada. · **Veo:** Static camera. The hands press against the ear and then slowly drop. No dialogue. · _t12 plano 10 · 21,3-22,73 s · pantalla completa · VIDEO. En la ref: close-up de manos con un cepillo aplicando membrana. Para «si no hacés nada, mañana te levantás con el mismo pitido»._ |
| **c5-P11-DOS-FRASCOS** · dos frascos Mentra sobre la mesa de madera · PRODUCT · entra en [OFERTA 1/2] | **Nanobanana:** ugc, iphone shot. Dos frascos de gotero Mentra juntos, de frente, sobre una mesa de madera rústica de un taller luminoso de día, llenan medio cuadro. Primer plano a la altura de los frascos. · **Veo:** Static camera, the two Mentra dropper bottles stay still. No dialogue. · _t12 plano 11 · 22,73-25,53 s · pantalla completa · VIDEO. En la ref: el balde sobre un banco de taller con herramientas (placa de producto; la ref lo anima con un cartel). Para «60 días de garantía y el segundo frasco gratis a la puerta»._ |
| **c5-P12-HOMBRE-PAQUETE** · hombre recibe el paquete en la puerta de casa · ACTING · entra en [OFERTA 2/2] · **= MISMO HOMBRE DEL A-ROLL («Locutor»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, de pie en la puerta de su casa de día, de perfil, recibe una caja de cartón; no mira a cámara, contento. Plano medio. · **Veo:** Static camera. He takes the cardboard box and smiles. No dialogue. · _t12 plano 12 · 25,53-29,28 s · pantalla completa · VIDEO. En la ref: hombre rodillando una pared con el balde al lado. Para «tocá acá abajo: dos por uno y envío gratis». La ref no trae endcard: el último plano es éste._ |

---

## R75 · c6 · 6 · de t13 (Humedex) — «Dos frascos llegan a tu casa, uno solo se cobra» (VO sobre b-roll + placas, promo 2x1)

Referencia **t13** · VO masculina. · **6 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t13.jpg`_ — t13 @ 1,0 s · voz en off sobre b-roll (plano 1 de 10). La voz la pone el avatar «Locutor», que no sale en cuadro.

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t13-P02-DOS-FRASCOS-OSCURO.jpg`_ — **c6-P02-DOS-FRASCOS-OSCURO** · dos frascos sobre fondo oscuro · t13 @ 3,65 s (1,9-5,4 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t13-P03-MANOS-DOS-FRASCOS.jpg`_ — **c6-P03-MANOS-DOS-FRASCOS** · dos frascos en las manos · t13 @ 6,55 s (5,4-7,7 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t13-endcard.jpg`_ — **c6-P10-ENDCARD** · endcard · t13 @ 27,68 s (26,47-28,68 s)

### PROMPT DE IMAGEN (Nanobanana) — LOCUTOR

```
ugc, iphone shot. Hombre argentino 45 años, pelo corto oscuro, camisa celeste, sentado en un living luminoso; de frente, mira a cámara, tranquilo. Luz de día. Plano medio a la altura de los ojos. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 6 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Locutor | HOOK | **≈8,7 s** habla · 116 fonemas |
| 2 | Locutor | DOLOR + SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 3 | Locutor | PRODUCTO 1/2 | **≈8,5 s** habla · 113 fonemas |
| 4 | Locutor | PRODUCTO 2/2 | **≈8,6 s** habla · 114 fonemas |
| 5 | Locutor | PRODUCTO + PRUEBA SOCIAL + OFERTA | **≈8,6 s** habla · 114 fonemas |
| 6 | Locutor | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,7 s · HOOK**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Dos frascos llegan a tu casa. Uno solo se cobra. Es la promo del gotero para el pitido en el oído, Mentra. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Para el que se levanta con el zumbido y se acuesta con el zumbido. Y cada mes que lo dejás pasar, se instala un poco más. **Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,5 s · PRODUCTO 1/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Comprás un frasco y el segundo va de regalo. El primero es tu primer mes: en dos semanas ya lo notás, y al mes la molestia afloja. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,6 s · PRODUCTO 2/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "El segundo es el que te lleva a que el zumbido pese cada vez menos. Siete activos, quince gotas debajo de la lengua a la mañana y quince a la noche. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · PRODUCTO + PRUEBA SOCIAL + OFERTA**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Dos meses al precio de uno. Ya lo usan más de 5.000 personas en Argentina. Si seguís esperando, mañana te levantás con el mismo pitido. **Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · OFERTA**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Tocá acá abajo y pedí el tuyo: envío gratis a todo el país y 60 días de garantía. Si no notás que baja, te devuelven todo el dinero. **Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 17

| plano | prompts |
|---|---|
| **c6-P01-HOMBRE-CAJA** · hombre con la caja en el pasillo · ACTING · entra en [HOOK] · **= MISMO HOMBRE DEL A-ROLL («Locutor»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, remera azul oscuro, de pie en el pasillo de su casa de día con una caja de cartón lisa bajo el brazo; de perfil, no mira a cámara, tranquilo. no text. · **Veo:** Static camera. He walks a few steps along the hallway carrying the box. No dialogue. · _t13 plano 1 · 0,0-1,9 s · pantalla completa · VIDEO. Placa «LLEGAN» y demás palabras = cartel de edición._ |
| **c6-P02-DOS-FRASCOS-OSCURO** · dos frascos sobre fondo oscuro · PRODUCT · entra en [HOOK] | **Nanobanana:** Dos frascos de gotero Mentra uno junto al otro sobre una superficie de piedra oscura, foco de luz lateral que marca el borde, fondo negro. Primer plano frontal, los frascos llenan el cuadro. · **Veo:** Static camera. Soft light slowly sweeps across the two bottles. No dialogue. · _t13 plano 2 · 1,9-5,4 s · pantalla completa · VIDEO. Fondo con frascos SIN texto; «PROMO · 2x1» va en edición._ |
| **c6-P04b-HOMBRE-CAMA** · se levanta con el zumbido · ACTING · entra en [DOLOR + SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, pijama gris, sentado al borde de la cama de día con luz de ventana, de perfil, se toca la oreja, no mira a cámara, agobiado. no text. · **Veo:** Static camera. He presses two fingers behind his ear and frowns slightly. No dialogue. · _t13 plano 4 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s._ |
| **c6-P07b-MUJER-OREJA-COCINA** · mano en la oreja en la cocina · ACTING · entra en [DOLOR + SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, buzo gris, de pie en la cocina de día junto a la ventana, de perfil, con una mano en la oreja, no mira a cámara, agobiada. no text. · **Veo:** Static camera. She lowers her hand from her ear and sighs. No dialogue. · _t13 plano 7 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s._ |
| **c6-P03-MANOS-DOS-FRASCOS** · dos frascos en las manos · PRODUCT · entra en [PRODUCTO 1/2] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sentado a una mesa de madera, sostienen un frasco de gotero Mentra y otro igual apoyado al lado; no mira a cámara, sólo las manos en cuadro. · **Veo:** Static camera. The hands lift the first bottle slightly and set it down. No dialogue. · _t13 plano 3 · 5,4-7,7 s · pantalla completa · VIDEO._ |
| **c6-P03b-MANOS-SEGUNDO-REGALO** · el segundo va de regalo · PRODUCT · entra en [PRODUCTO 1/2] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie en la mesada de la cocina, apoyan un segundo frasco de gotero Mentra junto al primero; no mira a cámara, sólo las manos en cuadro. · **Veo:** Static camera. One hand places the second bottle next to the first. No dialogue. · _t13 plano 3 · 7,7-10,0 s · pantalla completa · VIDEO._ |
| **c6-P04-HOMBRE-PRIMER-FRASCO** · el primero, tu primer mes · ACTING · entra en [PRODUCTO 1/2] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, camisa a cuadros, de pie junto a la mesada de la cocina de día, de perfil, mira el frasco de gotero Mentra en su mano, no mira a cámara, tranquilo. · **Veo:** Static camera. He turns the bottle slowly in his hand, calm. No dialogue. · _t13 plano 4 · 10,0-12,13 s · pantalla completa · VIDEO._ |
| **c6-P05-TECHO-CALMA** · el techo en calma · ACTING · entra en [PRODUCTO 1/2] | **Nanobanana:** ugc, iphone shot. Techo blanco liso de un living con cornisa y luz suave de ventana, contrapicado desde abajo mirando hacia arriba, ambiente en calma. Nadie en cuadro. no text. · **Veo:** Static camera. The window light shifts very gently across the ceiling. No dialogue. · _t13 plano 5 · 12,13-15,3 s · pantalla completa · VIDEO. Sin persona._ |
| **c6-P08-FRASCO-MESADA** · el segundo frasco en la mesada · PRODUCT · entra en [PRODUCTO 2/2] | **Nanobanana:** Frasco de gotero Mentra solo sobre una mesada de mármol claro de día, luz de ventana, pared de azulejos desenfocada atrás; primer plano frontal, el frasco llena medio cuadro. · **Veo:** Static camera. Soft daylight moves slowly over the bottle. No dialogue. · _t13 plano 8 · 21,43-24,4 s · pantalla completa · VIDEO._ |
| **c6-P06-SUBLINGUAL-3D** · gotas debajo de la lengua (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3d de la boca en corte, gotas de líquido rosa que caen debajo de la lengua y se absorben en los vasos de la zona, fondo oscuro con brillo dorado. no text. · **Veo:** Slow push-in. Pink drops fall under the tongue and are absorbed. No dialogue. · _t13 plano 6 · 15,3-18,37 s · pantalla completa · VIDEO. La pipeta NUNCA a la boca: 3D sublingual, o DEL BANCO sublingual/._ |
| **c6-P03c-MANOS-FRASCO-TAZA** · frasco y taza a la mañana · PRODUCT · entra en [PRODUCTO 2/2] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre de pie en la mesada de la cocina de mañana sostienen un frasco de gotero Mentra junto a una taza de café; no mira a cámara, sólo las manos en cuadro. · **Veo:** Static camera. One hand sets the bottle down beside the cup. No dialogue. · _t13 plano 3 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s._ |
| **c6-P02b-DOS-FRASCOS-CENITAL** · dos frascos desde arriba · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL + OFERTA] | **Nanobanana:** Dos frascos de gotero Mentra sobre una mesa de madera clara en plano cenital, junto a una libreta cerrada, luz de día de ventana; los frascos llenan medio cuadro. · **Veo:** Static camera. Gentle daylight shifts over the table. No dialogue. · _t13 plano 2 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s._ |
| **c6-P01b-CAJAS-APILADAS** · cajas de envío apiladas · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL + OFERTA] | **Nanobanana:** Pila de cajas de cartón lisas selladas con cinta, apiladas en el pasillo de un depósito de día con luz de ventana, plano general frontal. Nadie en cuadro. no text. · **Veo:** Static camera. Dust floats slowly in the window light over the stacked boxes. No dialogue. · _t13 plano 1 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. Sin persona. ≤ 4 s._ |
| **c6-P09-HOMBRE-SILLON** · el mismo pitido mañana · ACTING · entra en [PRODUCTO + PRUEBA SOCIAL + OFERTA] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, suéter gris, sentado en el sillón del living de día, de perfil, mano en la oreja, no mira a cámara, resignado. no text. · **Veo:** Static camera. He keeps his hand on his ear and looks down, resigned. No dialogue. · _t13 plano 9 · 24,4-26,47 s · pantalla completa · VIDEO._ |
| **c6-P01c-MANOS-RECIBEN-CAJA** · reciben la caja en la puerta · ACTING · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie en la puerta de su casa reciben una caja de cartón lisa que otra mano entrega; no mira a cámara, sólo las manos en cuadro. no text. · **Veo:** Static camera. The hands take the box from the other hand. No dialogue. · _t13 plano 1 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s._ |
| **c6-P03d-MANOS-ABREN-CAJA** · se abre la caja: dos frascos · PRODUCT · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sentado a la mesa del comedor abren una caja de cartón y dentro hay dos frascos de gotero Mentra; no mira a cámara, sólo las manos en cuadro. · **Veo:** Static camera. The hands open the flaps of the box and reveal the two bottles. No dialogue. · _t13 plano 3 (estilo, extra para cubrir el guión) · pantalla completa · VIDEO. ≤ 4 s._ |
| **c6-P10-ENDCARD** · endcard · PRODUCT · entra en [OFERTA] | **Nanobanana:** ENDCARD RECICLADA (no se genera) · **Veo:** — **IMAGEN fija**, no se anima · _t13 plano 10 · 26,47-28,68 s · pantalla completa · ENDCARD RECICLADA: placa Mentra ya hecha (R68/ad7/animar_endcard_*.mp4 o R68/ad4/Placa_publicitaria_*.mp4)._ |

---

## ESTADO DE LOS CONTROLES

### qa_reno (07-10): TANDA OK — los 5 controles en verde

- **R75** — qa_tanda 8/8 · qa_cruzado sin repetidas · sync_bloques 55/55 · qa_prompts_imagen 103/103 · guion_vs_cliente verbatim · planos_vs_prompts cada plano con su prompt · qa_coherencia 6/6.
- Declarado (texto del cliente): léxico (dosis, «riego», «más de 5.000 personas») · lista de activos en c5 · el «[CONFIRMAR CON DATO REAL]» de c3 no se dice (los «___» se completan al generar) · «este cupón» de c2 = cartel de edición.
- Banco: 4 clips casi idénticos al prompt (c1-P04, c2-P06, c3-P08, c4-P14), todos después de 9 s y ≤ 5 % de cada video.

