# MENTRA — R75 · doc de producción · MUESTRA numerada

Las **6 piezas** de R75 (renovada H19, t8–t13): winners de OTRAS marcas (LIPO, Tierra Fértil, Humedex) replicados plano a plano con el **texto del cliente verbatim**.

> Gemelo del PDF `MUESTRA-MENTRA-R75-PRODUCCION-NUMERADO.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — De cada referencia: el orden de los planos, su estilo (selfie, POV de manos, render 3d, pantalla dividida), encuadre y ritmo. El CONTENIDO de cada plano es lo que dice nuestro guión ahí; su producto pasa a **frasco de gotero Mentra**.

**Voz** — c1 (médico) y c2 (mujer con el frasco) HABLAN a cámara. c3-c6 son **voz en off**. **c3 y c4** (POV del dueño): **9 bloques a-roll = 9 planos POV de 8 s** (Veo 3.1 genera de 8 s; en la ref algunas tomas se ven más cortas porque se recortaron en edición), cada uno con **su propio audioline** de Veo (sin lipsync) y su acento; los demás planos van como b-roll mudo. c5 y c6: una lectura de ElevenLabs sobre el b-roll. Ningún prompt de b-roll pide texto en pantalla: carteles y subtítulos se ponen en edición.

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

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t8-endcard.jpg`_ — **B-ROLL 9** · endcard: placa de oferta (se recicla)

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

**B-ROLL 1 · mujer que se estira descansada en la cama de día · va en el BLOQUE 6 · ■ MISMA PERSONA: vuelve en B-ROLL 2, B-ROLL 5**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 48 años sentada en el borde de una cama hecha, se estira con los brazos arriba, aliviada, de perfil, no mira a cámara. Dormitorio luminoso de día, sábanas claras. no text.
```
Veo:
```
Static camera. She stretches her arms up, breathes in and smiles softly. No dialogue.
```

**B-ROLL 2 · pareja charlando en el living, ella sigue la conversación · va en el BLOQUE 7 · ■ MISMA PERSONA que B-ROLL 1**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 48 años sentada en el sillón del living charlando con su marido de 52, sonriente y relajada, de perfil, no mira a cámara. Luz cálida de día, plano medio. no text.
```
Veo:
```
Static camera. She listens to him, nods and laughs lightly without asking him to repeat. No dialogue.
```

**B-ROLL 3 · manos de mujer alisando las sábanas de una cama hecha · va en el BLOQUE 8**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie alisando las sábanas claras de una cama hecha, tranquila; no mira a cámara, sólo las manos en cuadro. Dormitorio con luz de día. no text.
```
Veo:
```
Static camera. The hands smooth the sheet and plump the pillow slowly. No dialogue.
```

**B-ROLL 4 · manos de mujer con una taza en la mesada, relajadas · va en el BLOQUE 8**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie sosteniendo una taza de té en la mesada de una cocina, relajada; no mira a cámara, sólo las manos en cuadro. Luz de ventana de día. no text.
```
Veo:
```
Static camera. The hands lift the cup, hold it warm against the chest and breathe out. No dialogue.
```

**B-ROLL 5 · dos amigas conversando, una le pregunta a la otra · va en el BLOQUE 8 · ■ MISMA PERSONA que B-ROLL 1**

Nanobanana:
```
ugc, iphone shot. Dos mujeres argentinas de 48 y 50 años sentadas en una mesa de cocina, una le pregunta a la otra con curiosidad, la otra sonriente; ninguna mira a cámara. Plano medio, luz de día. no text.
```
Veo:
```
Static camera. One woman leans in asking something; the other smiles and shrugs. No dialogue.
```

**B-ROLL 6 · mujer de pie en el living mostrando el frasco de gotero Mentra · va en el BLOQUE 9 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 48 años de pie en un living luminoso, sostiene un frasco de gotero Mentra en la mano izquierda a la altura del hombro, sonriente, mira a cámara. Plano medio, cardigan verde, luz de día.
```
Veo:
```
Static camera. She raises the bottle slightly, smiles and gives a small nod. No dialogue.
```

**B-ROLL 7 · mujer frente al espejo de cuerpo entero, satisfecha · va en el BLOQUE 10**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 55 años de pie frente a un espejo de cuerpo entero en un dormitorio de día, manos en las caderas, sonriente, mira su reflejo, no mira a cámara. Remera verde oliva, jean. no text.
```
Veo:
```
Static camera. She smooths her shirt, tilts her head and smiles at her reflection. No dialogue.
```

**B-ROLL 8 · mano abierta con el frasco de gotero Mentra en la mesada de la cocina · va en el BLOQUE 11 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up mano de mujer, palma abierta junto al frasco de gotero Mentra sobre una mesada de cocina, taza de café y tostada con palta; frasco llena medio cuadro; no mira a cámara. Luz de ventana de día.
```
Veo:
```
Static camera. The open hand stays still beside the bottle while soft sunlight shifts across the counter. No dialogue.
```

**B-ROLL 9 · endcard: placa de oferta (se recicla) · va en el BLOQUE 14 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 10** · render 3d del oído con la circulación que se enciende · va en el BLOQUE 5 | **DEL BANCO** (no se genera) — Una animación 3D del oído interno con una hoja de ginkgo que flota y sale del encuadre hacia la derecha. |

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
| 1 | ComedorFrasco | HOOK | **≈8,4 s** habla · 112 fonemas |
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

**1 · ≈8,4 s · HOOK**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Seguro antes de comprar Mentra dijiste: "¿Y si lo pido y no me baja el pitido en el oído?". Te lo contesto en treinta segundos. **Pensalo un segundo.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Escuchá: todavía no compraste por la única duda que te frena. Ya probaste cosas que no te hicieron nada, y no querés tirar la plata otra vez. **Te juro.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**3 · ≈8,7 s · DOLOR 2/2**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Para eso tenés 60 días de garantía: si no notás que el zumbido baja, te devuelven todo el dinero. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Ahora que sacamos esa duda, vamos a lo importante. Y mientras dudás, el pitido sigue ahí, y cada mes que pasa se instala un poco más. **Es un punto clave.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 1/3**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Son siete activos en un gotero que va debajo de la lengua: melisa, ginkgo, B6, B9, B12, vitamina C y selenio. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 2/3**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Quince gotas a la mañana y quince a la noche. **Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. No lo tomes a la ligera.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 3/3**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Las cápsulas de farmacia no te movieron la aguja porque traen un activo solo, y el zumbido tiene más de una cosa que lo sostiene. **Así de simple.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · PRODUCTO + PRUEBA SOCIAL + OFERTA**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Este los junta todos. Ya lo usan más de 5.000 personas en Argentina para bajarlo. Lo peor que te puede pasar es seguir igual. **Es así, de verdad.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 1/2**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Y te lo llevás así: dos por uno, envío gratis a todo el país, y los 60 días de garantía. **Es algo que casi nadie te explica. Fijate bien en esto.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

**10 · ≈8,6 s · OFERTA 2/2**
```
[UGC SELFIE SHOT, FEMALE, 48, ARGENTINIAN.] Audioline: "Y atento a este cupón: con el código ______ tenés un descuento extra arriba de todo. Sí, te lo estoy regalando para que lo uses ahora. El link está acá abajo." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 6

**B-ROLL 1 · mujer preocupada de pie en la cocina con los anteojos en la mano · va en el BLOQUE 1 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, suéter beige, de pie en la puerta de una cocina de día, mirando los anteojos en la mano, de frente, preocupada. Plano medio.
```
Veo:
```
Static camera. She turns the glasses in her hand and sighs, worried. No dialogue.
```

**B-ROLL 2 · insert: la misma mujer del a-roll, selfie con el frasco junto a la ventana · va en el BLOQUE 3 · ■ MISMA PERSONA que el a-roll · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina 48 años, pelo castaño con canas, aros dorados, remera verde azulada, sentada en un living junto a una ventana, frasco de gotero Mentra en la mano izquierda. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. Selfie framing, she lifts the Mentra dropper bottle slightly toward the lens. Mouth closed. No dialogue.
```

**B-ROLL 3 · insert: la misma mujer, más cerca, gesticulando con el frasco · va en el BLOQUE 3 · ■ MISMA PERSONA que el a-roll · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina 48 años, pelo castaño con canas, aros dorados, remera verde azulada, sentada en el comedor, plano muy cercano al rostro, frasco de gotero Mentra a la izquierda del cuadro. Mira a cámara, sonriente.
```
Veo:
```
Static camera. Selfie framing, she tilts her head and smiles, the Mentra dropper bottle still in her hand. Mouth closed. No dialogue.
```

**B-ROLL 4 · render 3d: siete activos convergen en un gotero dentro del cuerpo · va en el BLOQUE 5**

Nanobanana:
```
Render 3D del torso translúcido de una mujer, siete chorros de líquido de colores distintos que convergen en un gotero de vidrio con líquido rosa al centro, fondo ámbar cálido. Nadie más en cuadro. no text.
```
Veo:
```
Slow push-in. The colored liquid streams spiral toward the glass dropper at the center. No dialogue.
```

**B-ROLL 5 · se vuelcan cápsulas de un pote blanco en el pastillero semanal · va en el BLOQUE 7**

Nanobanana:
```
ugc, iphone shot. Close-up manos: una mano vuelca un pote blanco de cápsulas azules y blancas en un pastillero semanal de plástico sobre una mesa de madera clara; luz de ventana. Sólo las manos en cuadro. no text.
```
Veo:
```
Static camera. The hand tips the white bottle and capsules fall into the pill organizer. No dialogue.
```

**B-ROLL 6 · se vuelcan pastillas de un pote ámbar en el mismo pastillero · va en el BLOQUE 7 · ■ DERIVADA de B-ROLL 5**

Nanobanana:
```
Sobre «B-ROLL 5»: la mano vuelca ahora un pote ámbar de pastillas amarillas, el pote blanco queda al fondo.
```
Veo:
```
Static camera. The hand tips the amber bottle and yellow pills fall toward the pill organizer. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 7** · manos de mujer con el frasco Mentra en la mesada · va en el BLOQUE 6 · **■ PRODUCTO MENTRA** | **DEL BANCO** (no se genera) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina |

---

## R75 · c3 · 3 · de t10 (Tierra Fértil) — POV dueño: «8 de la noche, este es el último que sale hoy» (VO sobre b-roll)

Referencia **t10** · VO del dueño. · **9 BLOQUES A-ROLL + 12 B-ROLL MUDO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t10.jpg`_ — t10 @ 1,2 s · close-up manos de persona cargan el último envío de cajas de TierraFertil en un almacén industrial (plano 1 de 12).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t10-P02-MANOS-APOYADAS.jpg`_ — **B-ROLL 1** · POV manos apoyadas sobre la caja ya cargada

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t10-P03-PILA.jpg`_ — **B-ROLL 2** · pallet con la pila de cajas del día

### BLOQUES A-ROLL (POV, con audioline) · 9

**BLOQUE 1 · hook: POV manos levantando una caja del pallet · HOOK**

Nanobanana:
```
ugc, POV: close-up manos de hombre argentino 45 años de pie levantando una caja de cartón de una pila en un depósito; no mira a cámara, sólo las manos. Portón abierto, luz de noche. no text.
```
Veo:
```
Handheld POV. The hands lift the cardboard box slightly from the stack and steady it. Audioline: hombre argentino de 45 años(no-lipsync): "Ocho de la noche. Este es el último que sale hoy. Todo lo que ves acá atrás ya está cargado y se va. Mañana arrancamos de cero con la pila de hoy. De verdad." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Ocho de' hasta 'hoy.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 2 · POV manos sosteniendo una caja y abriendo una mano · DOLOR 1/3 · ■ DERIVADA de BLOQUE 1**

Nanobanana:
```
Sobre «BLOQUE 1»: una mano sostiene una caja y la otra se abre palma arriba en gesto de 'somos muchos'. Mismo depósito, misma luz.
```
Veo:
```
Handheld POV. One hand holds the box while the other opens palm-up in a small gesture. Audioline: hombre argentino de 45 años(no-lipsync): "Y te cuento algo: hace ___ años esto era yo solo, embalando en el comedor de mi casa, con ___ pedidos por día. Hoy somos un equipo y no damos abasto. Tal cual." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Y te' hasta 'abasto.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 3 · mano sosteniendo el frasco de gotero Mentra en el depósito · DOLOR 2/3 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: una mano sostiene ahora un frasco de gotero Mentra que llena medio cuadro, de frente; pallets borrosos atrás. Misma luz.
```
Veo:
```
Handheld POV. The hand holds the bottle steady and tilts it slightly toward the camera. Audioline: hombre argentino de 45 años(no-lipsync): "No cambió el marketing: cambió que la gente lo probó y le bajó el pitido. Y es por algo que casi nadie sabe. Esto lo tendría que saber todo el mundo." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'No cambió' hasta 'sabe.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 4 · POV mano que se toca la oreja en el depósito · DOLOR 3/3 · ■ DERIVADA de BLOQUE 1**

Nanobanana:
```
Sobre «BLOQUE 1»: una mano se aprieta la oreja, cansado; sólo la mano y el antebrazo, pallets borrosos atrás. Misma luz.
```
Veo:
```
Handheld POV. The hand presses behind the ear, rubs once, and drops. Audioline: hombre argentino de 45 años(no-lipsync): "El pitido en el oído casi siempre nace en la poca sangre que le llega al oído. Y desde ahí, por más que pruebes cosas, el zumbido sigue sonando. Así es." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'El pitido' hasta 'sonando.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 5 · POV manos con una caja de envío abierta y hojas de ginkgo · SEMILLA DE CONSECUENCIA + PRODUCTO · ■ DERIVADA de BLOQUE 1**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos sostienen una caja de cartón abierta con hojas frescas de ginkgo biloba adentro. Mismo depósito, misma luz.
```
Veo:
```
Handheld POV. The hands tilt the open box so the green ginkgo leaves catch the light. Audioline: hombre argentino de 45 años(no-lipsync): "Y si no vas a eso, se instala: el cerebro se acostumbra a escucharlo y cada mes cuesta más bajarlo. El ginkgo mejora el riego que le llega al oído. Posta." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Y si' hasta 'oído.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 6 · POV manos con el frasco de gotero Mentra y una caja contra el pecho · PRODUCTO · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos sostienen ahora un frasco de gotero Mentra y una caja cerrada contra el pecho. Mismo depósito, misma luz.
```
Veo:
```
Handheld POV. The hands turn the Mentra bottle slowly so the front of the bottle faces the lens. Audioline: hombre argentino de 45 años(no-lipsync): "La melisa te baja la ansiedad y te ayuda a dormir. Y la B6, la B9, la B12, la vitamina C y el selenio completan los siete. Clarísimo." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'La melisa' hasta 'siete.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 7 · POV manos con el frasco de gotero Mentra frente a una pila de cajas · PRODUCTO + PRUEBA SOCIAL · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos sostienen ahora un frasco de gotero Mentra frente a una pila de cajas de envío. Mismo depósito, misma luz.
```
Veo:
```
Handheld POV. One hand lifts the bottle toward the lens while the other rests on a stack of shipping boxes. Audioline: hombre argentino de 45 años(no-lipsync): "Quince gotas debajo de la lengua a la mañana y quince a la noche. Hoy son más de 5.000 personas en Argentina las que lo usan para bajarlo. Es así." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Quince gotas' hasta 'bajarlo.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 8 · POV manos apoyando una caja arriba de la pila de mañana · OFERTA 1/2 · ■ DERIVADA de BLOQUE 1**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos apoyan una caja arriba de una pila de cajas. Mismo depósito, misma luz.
```
Veo:
```
Handheld POV. The hands set the box on top of the stack and press it into place. Audioline: hombre argentino de 45 años(no-lipsync): "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. Si comprás ahora, entrás en la pila de mañana. Tenelo muy en cuenta." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Si seguís' hasta 'mañana.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 9 · POV manos con una caja abierta y dos frascos de gotero Mentra · OFERTA 2/2 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos sostienen una caja de cartón abierta con dos frascos de gotero Mentra iguales adentro, que llenan medio cuadro. Mismo depósito, misma luz.
```
Veo:
```
Handheld POV. The hands hold the open box steady so the two bottles stay in view. Audioline: hombre argentino de 45 años(no-lipsync): "El link está acá abajo: dos por uno con envío gratis, y 60 días de garantía. Si vos no notás que baja, te vamos a devolver todo el dinero, sin excusas." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'El link' hasta 'excusas.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

### B-ROLL MUDO (sin audioline) · 11

**B-ROLL 1 · POV manos apoyadas sobre la caja ya cargada · va en el BLOQUE 1 · ■ DERIVADA de BLOQUE 1**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos apoyadas sobre una caja de cartón en una pila; ahora un camión al fondo por el portón abierto. Mismo depósito, misma luz.
```
Veo:
```
Handheld POV. The hands pat the top of the box twice, as if closing the day's last load. No dialogue.
```

**B-ROLL 2 · pallet con la pila de cajas del día · va en el BLOQUE 1**

Nanobanana:
```
ugc, iphone shot. Pallet alto de cajas de cartón apiladas envueltas en film transparente en un depósito de envíos, plano general de frente, sin personas; estantes y escritorio al fondo, portón abierto con luz de noche. no text.
```
Veo:
```
Static camera. The wrapped pallet stands still; dust floats in the night light from the open door. No dialogue.
```

**B-ROLL 3 · manos embalando una caja en la mesa del comedor · va en el BLOQUE 2 · ■ MISMA PERSONA que BLOQUE 1**

Nanobanana:
```
ugc, POV: close-up manos de hombre argentino 45 años sentado cerrando con cinta una caja de cartón sobre la mesa de un comedor; no mira a cámara, sólo las manos. Comedor, luz de noche de lámpara. no text.
```
Veo:
```
Static camera. The hands pull packing tape across the top of the box and press it flat. No dialogue.
```

**B-ROLL 4 · manos pegando una etiqueta de envío en una caja de goteros · va en el BLOQUE 3 · ■ DERIVADA de BLOQUE 1**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos pegan una etiqueta de envío en una caja sobre un pallet. Mismo depósito, misma luz.
```
Veo:
```
Handheld POV. The hands smooth a shipping label onto the box and slide it toward the next one. No dialogue.
```

**B-ROLL 5 · split abajo: render 3d del oído con poca sangre llegando · va en el BLOQUE 4**

Nanobanana:
```
Render 3d macro del oído interno, vasos capilares finos y casi vacíos, apenas un hilo de sangre rojo oscuro que llega, textura seca y tensa, fondo oscuro liso. Nadie más en cuadro. Sin texto.
```
Veo:
```
Slow push-in. A thin thread of dark red blood barely moves through the narrow vessels, which stay tense and dry. No dialogue.
```

**B-ROLL 6 · render 3d del cerebro con una zona naranja que se instala · va en el BLOQUE 5**

Nanobanana:
```
Render 3d de un cerebro humano de perfil con una zona naranja luminosa que crece y se fija en el área auditiva, fondo oscuro liso. Nadie más en cuadro. Sin texto.
```
Veo:
```
Slow push-in. The orange zone pulses and widens slowly, locking into the auditory area. No dialogue.
```

**B-ROLL 7 · render 3d de siete esferas de luz entrando a un capilar · va en el BLOQUE 6**

Nanobanana:
```
Render 3d de siete esferas de luz de distintos colores que entran una a una a un vaso capilar translúcido y lo iluminan por dentro, fondo oscuro liso. Nadie más en cuadro. Sin texto.
```
Veo:
```
Slow push-in. Seven glowing spheres flow one by one into the translucent vessel, lighting it from inside. No dialogue.
```

**B-ROLL 8 · 3D sublingual: las gotas se absorben debajo de la lengua · va en el BLOQUE 7**

Nanobanana:
```
Render 3d de dos gotas rosas que caen sobre el tejido bajo la lengua y se absorben hacia los vasos finos, corte anatómico, fondo oscuro liso. Nadie más en cuadro. Sin texto.
```
Veo:
```
Slow push-in. Two pink drops land on the tissue under the tongue and sink into the tiny vessels. No dialogue.
```

**B-ROLL 9 · render 3d del mapa de Argentina con miles de puntos de luz · va en el BLOQUE 7**

Nanobanana:
```
Render 3d del mapa de Argentina hecho de miles de puntos de luz cálidos que se encienden desde varias ciudades, fondo oscuro liso. Nadie más en cuadro. Sin texto.
```
Veo:
```
Slow push-in. Thousands of warm points of light switch on across the map one after another. No dialogue.
```

**B-ROLL 10 · manos que golpean los dedos sobre una caja esperando · va en el BLOQUE 8 · ■ DERIVADA de BLOQUE 1**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos apoyadas en una caja de cartón, los dedos golpean la tapa con impaciencia. Mismo depósito, misma luz.
```
Veo:
```
Static camera. The fingers tap on the box lid slowly, restless, then stop. No dialogue.
```

**B-ROLL 11 · POV manos que entregan la caja cerrada · va en el BLOQUE 9 · ■ DERIVADA de BLOQUE 1**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos ofrecen hacia cámara una caja cerrada; una la sostiene y la otra señala. Mismo depósito, misma luz.
```
Veo:
```
Handheld POV. The hands extend the closed box toward the camera, then one hand makes a small reassuring gesture. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 12** · render 3d de neuronas que se calman con luz azul · va en el BLOQUE 6 | **DEL BANCO** (no se genera) — Una representación 3D de un cerebro humano muestra una zona de inflamación roja que cambia gradualmente a púrpura y finalmente a un azul calmante. |

---

## R75 · c4 · 4 · de t11 (Tierra Fértil) — POV: «Despachamos más rápido de lo que fabricamos» (VO sobre b-roll)

Referencia **t11** · VO del dueño. · **9 BLOQUES A-ROLL + 27 B-ROLL MUDO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t11.jpg`_ — t11 @ 0,8 s · close-up manos de persona muestran cajas de TierraFértil apiladas en un almacén industrial (plano 1 de 17).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t11-P02-MESA-DER.jpg`_ — **B-ROLL 1** · POV manos hacia la mesa con los frascos terminados

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t11-P03-PROBLEMA.jpg`_ — **B-ROLL 2** · POV manos abiertas ante la línea de envasado

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t11-P04-DESPACHAMOS.jpg`_ — **B-ROLL 3** · POV manos señalan la mesa de frascos y el fondo del taller

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t11-P05-NO-VENDER.jpg`_ — **B-ROLL 4** · POV una mano señala los frascos en la mesa

### BLOQUES A-ROLL (POV, con audioline) · 9

**BLOQUE 1 · POV manos abiertas señalando una bandeja de frascos sobre la mesa de acero · HOOK + DOLOR · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, POV: close-up manos de hombre argentino 45 años de pie, palmas arriba, señalando una bandeja de frascos de gotero Mentra sobre una mesa de acero; no mira a cámara, sólo las manos. Taller, luz de día.
```
Veo:
```
Static camera. The open hands sway slightly toward the tray of bottles. Audioline: hombre argentino de 45 años(no-lipsync): "Esta pila es lo que sale hoy, y esta otra es lo que tenemos hecho. Y acá está el problema. Despachamos más rápido de lo que podemos producir. Clarísimo." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Esta pila' hasta 'producir.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 2 · POV manos sosteniendo un frasco de gotero Mentra al pecho · DOLOR 1/3 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos sostienen un frasco de gotero Mentra al pecho; cajas de cartón detrás. Mismo taller, misma luz.
```
Veo:
```
Static camera. The hands turn the bottle slightly in the light. Audioline: hombre argentino de 45 años(no-lipsync): "Y no es por vender más: es porque esto lleva tiempo hacerlo. Cada tanda lleva los siete activos en su dosis, y eso no se acelera. Pensalo un segundo." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Y no' hasta 'acelera.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 3 · POV manos cerrando la tapa de un frasco de gotero Mentra · DOLOR 2/3 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos cierran con fuerza la tapa de un frasco de gotero Mentra sobre la mesa de acero; plano a la altura del pecho. Mismo taller.
```
Veo:
```
Static camera. The hands press the cap of the bottle down firmly and let it rest on the steel table. Audioline: hombre argentino de 45 años(no-lipsync): "Si lo apurás, te queda un frasco que no sirve, y eso no lo vamos a mandar. Preferimos ir atrasados antes que mandarte algo que no te baje el pitido. Así es." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Si lo' hasta 'pitido.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 4 · POV mano desmenuzando hojas de ginkgo secas · DOLOR 3/3 · ■ DERIVADA de BLOQUE 1**

Nanobanana:
```
Sobre «BLOQUE 1»: una mano sostiene hojas de ginkgo secas y quebradizas sobre la mesa de acero; la otra apoyada al borde. Mismo taller.
```
Veo:
```
Static camera. The fingers crumble the dry leaves slowly. Audioline: hombre argentino de 45 años(no-lipsync): "¿Y para qué sirve? El pitido en el oído casi siempre nace en la poca sangre que le llega al oído. Esto lo tendría que saber todo el mundo. Ojo con esto." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde '¿Y para' hasta 'oído.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 5 · POV manos abiertas hacia la mesa con frascos apilados · DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: manos abiertas, palmas arriba, hacia la mesa con frascos de gotero Mentra apilados y una caja de cartón debajo. Mismo taller.
```
Veo:
```
Static camera. The open hands present the table of bottles. Audioline: hombre argentino de 45 años(no-lipsync): "Y desde ahí, por más que te cuides, el zumbido no baja. Y cuanto más lo dejás, más se instala, y más cuesta bajarlo. Esto va justo ahí. Es un punto clave." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Y desde' hasta 'ahí.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 6 · POV manos con un frasco de gotero Mentra junto a hojas de ginkgo y melisa · PRODUCTO · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos sostienen un frasco de gotero Mentra junto a hojas verdes de ginkgo y una ramita de melisa sobre la mesa de acero. Mismo taller.
```
Veo:
```
Static camera. The hands set the bottle down beside the green leaves and open one palm toward them. Audioline: hombre argentino de 45 años(no-lipsync): "El ginkgo mejora el riego del oído, la melisa te baja la ansiedad y te ayuda a dormir, y las vitaminas B6, B9, B12, Es así, de verdad." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'El ginkgo' hasta 'B12,'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 7 · POV manos con un frasco de gotero Mentra frente a filas de frascos · PRODUCTO + PRUEBA SOCIAL · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos sostienen un frasco de gotero Mentra al pecho frente a varias filas de frascos alineados sobre la mesa de acero. Mismo taller.
```
Veo:
```
Static camera. The hands hold the bottle steady while the rows of bottles stay behind it. Audioline: hombre argentino de 45 años(no-lipsync): "C y el selenio completan la fórmula. Quince gotas debajo de la lengua a la mañana y quince a la noche. Ya lo usan más de 5.000 personas en Argentina." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'C y' hasta 'Argentina.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 8 · POV manos abiertas hacia los frascos terminados · OFERTA 1/2 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: manos abiertas hacia la mesa con frascos de gotero Mentra apilados en tres filas; al fondo, tanques de acero. Mismo taller.
```
Veo:
```
Static camera. The open hands gesture toward the finished bottles. Audioline: hombre argentino de 45 años(no-lipsync): "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. Lo que está hecho sale; lo demás tiene que esperar a la próxima tanda." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'Si seguís' hasta 'tanda.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

**BLOQUE 9 · POV mano que señala el piso y mesa con frascos a la derecha · OFERTA 2/2 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: una mano señala el piso de cemento y la otra se abre; a la derecha, la mesa con frascos de gotero Mentra. Mismo taller.
```
Veo:
```
Static camera. The hand points downward twice. Audioline: hombre argentino de 45 años(no-lipsync): "El link está acá abajo: dos por uno con envío gratis, y 60 días de garantía. Si vos no notás que baja, te vamos a devolver todo el dinero, sin excusas." ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 45 NO-TALKING NO-LIPSYNC just desde 'El link' hasta 'excusas.'. audio sin microfono, voz no aislada. MALE 45 NO-LIPSYNC
```

### B-ROLL MUDO (sin audioline) · 26

**B-ROLL 1 · POV manos hacia la mesa con los frascos terminados · va en el BLOQUE 1 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: las manos se abren ahora hacia una mesa de acero con cinco frascos de gotero Mentra apilados y cajas de cartón debajo. Mismo taller, misma luz.
```
Veo:
```
Static camera. The hands gesture slowly toward the bottles on the steel table. No dialogue.
```

**B-ROLL 2 · POV manos abiertas ante la línea de envasado · va en el BLOQUE 1 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: manos abiertas, palmas arriba, frente a una línea de envasado con frascos de gotero Mentra alineados en una cinta. Mismo taller.
```
Veo:
```
Static camera. Both open hands lift slightly as if asking. No dialogue.
```

**B-ROLL 3 · POV manos señalan la mesa de frascos y el fondo del taller · va en el BLOQUE 1 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: manos abiertas hacia una mesa de acero con cuatro frascos de gotero Mentra; al fondo, tanques y dos operarios envasando. Mismo taller, misma luz.
```
Veo:
```
Static camera. The hands open wider toward the workshop. No dialogue.
```

**B-ROLL 4 · POV una mano señala los frascos en la mesa · va en el BLOQUE 1 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: caminando, la mano derecha señala frascos de gotero Mentra apilados sobre la mesa; un rollo de cinta al lado. Mismo taller.
```
Veo:
```
Static camera. The right hand points toward the stacked bottles. No dialogue.
```

**B-ROLL 5 · POV la mano señala de cerca los frascos de la mesa · va en el BLOQUE 1 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: la mano señala de cerca dos frascos de gotero Mentra en primer plano; taller de envasado desenfocado al fondo. Misma luz.
```
Veo:
```
Static camera. The pointing hand taps the air toward the bottles. No dialogue.
```

**B-ROLL 6 · abajo: render 3d de hojas de ginkgo y melisa flotando · va en el BLOQUE 2**

Nanobanana:
```
Render 3d de hojas de ginkgo y melisa flotando sobre fondo oscuro liso, con partículas verdes luminosas alrededor, vista cercana. Ultrarrealista, sin personas. no text.
```
Veo:
```
Slow push-in. The leaves rotate gently and the green particles drift upward. No dialogue.
```

**B-ROLL 7 · arriba: mano gira el frasco de gotero Mentra · va en el BLOQUE 2 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: una mano gira un frasco de gotero Mentra cerca de la cámara; mesa de envasado y tanques desenfocados. Mismo taller.
```
Veo:
```
Static camera. The hand lifts the bottle a little toward the lens. No dialogue.
```

**B-ROLL 8 · abajo: render 3d de siete esferas luminosas (los activos) · va en el BLOQUE 2**

Nanobanana:
```
Render 3d de siete esferas luminosas de colores cálidos flotando juntas sobre fondo oscuro liso, brillo suave, vista cercana. Ultrarrealista, sin personas. no text.
```
Veo:
```
Slow push-in. The seven spheres orbit slowly around each other. No dialogue.
```

**B-ROLL 9 · arriba: mano muestra el frasco de gotero Mentra a cámara · va en el BLOQUE 2 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: una mano muestra un frasco de gotero Mentra de frente a cámara; mesa de envasado desenfocada. Mismo taller.
```
Veo:
```
Static camera. The hand holds the bottle steady in front of the lens. No dialogue.
```

**B-ROLL 10 · arriba: el dueño de perfil sella un frasco · va en el BLOQUE 3 · ■ MISMA PERSONA que BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 45 años, barba corta, buzo azul, de pie, de perfil, no mira a cámara, serio, cierra con las manos la tapa de un frasco de gotero Mentra sobre una mesa de acero. Taller de día.
```
Veo:
```
Static camera. He presses the cap of the bottle down firmly with both hands. No dialogue.
```

**B-ROLL 11 · abajo: render 3d de gotas apagadas, sin brillo · va en el BLOQUE 3**

Nanobanana:
```
Render 3d de una gota de líquido opaco y grisáceo cayendo de un gotero a un fondo oscuro liso, sin brillo, vista cercana. Ultrarrealista, sin personas. no text.
```
Veo:
```
Slow push-in. The dull grey drop swells and falls without any glow. No dialogue.
```

**B-ROLL 12 · arriba: el dueño sella el frasco, plano más cercano · va en el BLOQUE 3 · ■ DERIVADA de B-ROLL 10 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «B-ROLL 10»: sostiene un frasco de gotero Mentra y lo aprieta con la otra mano, plano más cercano. Mismo hombre, mismo taller.
```
Veo:
```
Static camera. He tightens the cap and lets go of the bottle. No dialogue.
```

**B-ROLL 13 · frasco de gotero Mentra sobre madera junto a la ventana · va en el BLOQUE 3 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Frasco de gotero Mentra de frente, apoyado, llenando medio cuadro, sobre un estante de madera junto a una ventana con luz de día; otro frasco desenfocado detrás. Primer plano a la altura del frasco.
```
Veo:
```
Static camera. The bottle stays still while soft daylight shifts across the label. No dialogue.
```

**B-ROLL 14 · dos frascos de gotero Mentra en el estante, ángulo lateral · va en el BLOQUE 3 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Dos frascos de gotero Mentra apoyados sobre un estante de madera, vistos de tres cuartos desde la derecha, luz de día cálida de ventana. Primer plano bajo, el frasco de adelante llena medio cuadro.
```
Veo:
```
Static camera. Dust motes float slowly in the window light. No dialogue.
```

**B-ROLL 15 · abajo: render 3d del oído con pocos capilares finos · va en el BLOQUE 4**

Nanobanana:
```
Render 3d en corte del oído interno con capilares finos y pálidos, casi sin sangre fluyendo, tonos fríos azulados, vista cercana. Ultrarrealista, sin personas. no text.
```
Veo:
```
Slow push-in. The thin capillaries barely pulse with a weak trickle of blood. No dialogue.
```

**B-ROLL 16 · arriba: la mano deja caer el polvo de hojas secas · va en el BLOQUE 5 · ■ DERIVADA de BLOQUE 1**

Nanobanana:
```
Sobre «BLOQUE 1»: una mano deja caer polvo de hojas secas sobre la mesa de acero; cajas de cartón a un lado. Mismo taller.
```
Veo:
```
Static camera. The dust falls from the open hand onto the table. No dialogue.
```

**B-ROLL 17 · abajo: render 3d del oído con un halo naranja que se instala · va en el BLOQUE 5**

Nanobanana:
```
Render 3d de una cabeza humana de perfil, oído con un halo naranja pulsante y ondas finas alrededor, fondo oscuro liso, vista cercana. Ultrarrealista. no text.
```
Veo:
```
Slow push-in. The orange halo pulses and the waves spread wider. No dialogue.
```

**B-ROLL 18 · hojas reales de ginkgo y ramita de melisa sobre madera · va en el BLOQUE 6 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Hojas verdes reales de ginkgo y una ramita de melisa sobre una mesa de madera, junto a un frasco de gotero Mentra, luz de ventana de día. Primer plano cenital.
```
Veo:
```
Static camera. Soft daylight moves slowly across the leaves. No dialogue.
```

**B-ROLL 19 · mujer durmiendo tranquila en la cama de noche · va en el BLOQUE 6**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 50 años, acostada de lado en una cama con sábanas claras, ojos cerrados, tranquila y relajada, no mira a cámara. Dormitorio de noche, velador cálido tenue que le ilumina la cara.
```
Veo:
```
Static camera. She breathes slowly and settles deeper into the pillow. No dialogue.
```

**B-ROLL 20 · render 3d de esferas luminosas de vitaminas y selenio · va en el BLOQUE 6**

Nanobanana:
```
Render 3d de cinco esferas luminosas de distintos colores cálidos que se unen en una sola, fondo oscuro liso, brillo suave, vista cercana. Ultrarrealista, sin personas. no text.
```
Veo:
```
Slow push-in. The spheres drift together and merge into a single glowing sphere. No dialogue.
```

**B-ROLL 21 · render 3d de gotas absorbiéndose debajo de la lengua · va en el BLOQUE 7**

Nanobanana:
```
Render 3d en corte de la zona debajo de la lengua: gotas rosas que se absorben en el tejido y los vasos finos se iluminan, vista cercana. Ultrarrealista, sin personas. no text.
```
Veo:
```
Slow push-in. The pink drops sink into the tissue and the thin vessels glow. No dialogue.
```

**B-ROLL 22 · filas de frascos de gotero Mentra alineados en la mesa, vista alta · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Vista alta de muchas filas de frascos de gotero Mentra alineados sobre una mesa de acero de envasado, luz de techo de taller de día. Plano abierto, frascos en cuadro hasta los bordes.
```
Veo:
```
Static camera. The rows of bottles stay still while the light flickers slightly. No dialogue.
```

**B-ROLL 23 · hombre sentado en el borde de la cama, se toca el oído · va en el BLOQUE 8**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 55 años, sentado en el borde de la cama, se toca la oreja con dos dedos, resignado, no mira a cámara. Dormitorio de día con luz de ventana.
```
Veo:
```
Static camera. He presses his ear with two fingers and sighs. No dialogue.
```

**B-ROLL 24 · dos frascos de gotero Mentra junto a una caja de envío · va en el BLOQUE 9 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Dos frascos de gotero Mentra juntos sobre una mesa de acero, junto a una caja de cartón cerrada con cinta, primer plano. Taller de día, luz de techo.
```
Veo:
```
Static camera. A hand sets the closed shipping box next to the bottles. No dialogue.
```

**B-ROLL 25 · POV manos abiertas, gesto de «si no funciona» · va en el BLOQUE 9 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: ambas manos abiertas, palmas arriba, ante la mesa con frascos de gotero Mentra; al fondo, un operario envasando. Mismo taller.
```
Veo:
```
Static camera. Both open hands lift slightly, as if shrugging. No dialogue.
```

**B-ROLL 26 · POV la mano se retira, quedan los frascos en la mesa · va en el BLOQUE 9 · ■ DERIVADA de BLOQUE 1 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «BLOQUE 1»: una mano sale del cuadro por la derecha; queda la mesa con frascos de gotero Mentra apilados y cajas debajo. Mismo taller.
```
Veo:
```
Static camera. The hand withdraws from the frame, leaving the bottles still. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 27** · render 3d del oído interno con la sangre volviendo a fluir · va en el BLOQUE 6 | **DEL BANCO** (no se genera) — Una animación 3D del oído interno con una hoja de ginkgo que flota y sale del encuadre hacia la derecha. |

---

## R75 · c5 · 5 · de t12 (Humedex) — «El ginkgo y la melisa en un solo gotero» (VO sobre b-roll)

Referencia **t12** · VO masculina. · **17 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t12.jpg`_ — t12 @ 0,8 s · POV: cepillan una membrana verde sobre una superficie gris, con un fondo de pared (plano 1 de 12).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t12-P02-MELISA-RAMITA.jpg`_ — **B-ROLL 2** · ramita de melisa sobre la mesada

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t12-P03-FRASCO-MESA.jpg`_ — **B-ROLL 3** · frasco de gotero Mentra de frente sobre la mesa

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t12-P04-FRASCO-GRANDE.jpg`_ — **B-ROLL 5** · placa: el frasco Mentra llena el cuadro

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 162 palabras · ≈ 51-62 s · termina en «Tocá acá abajo: dos por uno y envío gratis a todo el país.»

```
Seguro conocés el ginkgo para el pitido en el oído. Seguro conocés la melisa para dormir.

Bueno, nosotros te traemos los dos en un solo gotero. Y si probaste uno solo, ya sabés que no alcanza: el zumbido sigue ahí.

Y cuanto más lo dejás, más se instala. Mentra junta lo mejor de cada uno: el riego que el ginkgo le da al oído y la calma de la melisa.

Y le suma lo que ninguno tiene solo: la B6, la B9, la B12, la vitamina C y el selenio, en gotas debajo de la lengua que entran directo a la sangre.

Quince gotas a la mañana, quince a la noche, y listo. Ya lo usan más de 5.000 personas en Argentina.

Si no hacés nada, mañana te levantás con el mismo pitido. Tiene 60 días de garantía, y el segundo frasco te llega gratis a la puerta.

Tocá acá abajo: dos por uno y envío gratis a todo el país.
```

**Al bajar el audio:** tiene que durar ≈ 51-62 s y terminar en «Tocá acá abajo: dos por uno y envío gratis a todo el país.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 17

**B-ROLL 1 · hojas reales de ginkgo sobre la mesa · HOOK**

Nanobanana:
```
ugc, iphone shot. Vista cenital de hojas reales de ginkgo en forma de abanico, esparcidas sobre una mesa de madera clara, luz de ventana de día. Nadie en cuadro. no text.
```
Veo:
```
Handheld POV. The camera drifts slowly over the scattered ginkgo leaves. No dialogue.
```

**B-ROLL 2 · ramita de melisa sobre la mesada · HOOK**

Nanobanana:
```
ugc, iphone shot. Primer plano de una ramita de melisa con hojas verdes y florcitas blancas sobre la mesada de una cocina, luz de día de ventana, fondo desenfocado. Nadie en cuadro. no text.
```
Veo:
```
Static camera. A soft breeze moves the melisa leaves slightly. No dialogue.
```

**B-ROLL 3 · frasco de gotero Mentra de frente sobre la mesa · HOOK + DOLOR · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Frasco de gotero Mentra de frente sobre una mesa de madera junto a la ventana de un living, llena medio cuadro, de día, ventana desenfocada al fondo. Primer plano a la altura del frasco.
```
Veo:
```
Static camera, the Mentra dropper bottle stays still; the window light shifts slightly. No dialogue.
```

**B-ROLL 4 · render 3d: el oído con ondas rojas que no paran · HOOK + DOLOR**

Nanobanana:
```
Render 3D de una cabeza humana de perfil, translúcida, con el oído interno resaltado en rojo y ondas rojas que salen sin parar, fondo oscuro liso. Nadie más en cuadro. no text.
```
Veo:
```
Slow push-in. The red ear pulses and rings of sound waves ripple outward. No dialogue.
```

**B-ROLL 5 · placa: el frasco Mentra llena el cuadro · SEMILLA DE CONSECUENCIA + PRODUCTO · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Frasco de gotero Mentra de frente muy cerca de la cámara, ocupa casi todo el cuadro, sobre una mesada de cocina, luz de día, fondo desenfocado. Primer plano.
```
Veo:
```
Static camera. The Mentra dropper bottle stays still, light shifts slightly. No dialogue.
```

**B-ROLL 6 · render 3d: la espiral del pitido que crece · SEMILLA DE CONSECUENCIA + PRODUCTO**

Nanobanana:
```
Render 3D de un primer plano del oído interno translúcido con una espiral naranja luminosa que va creciendo y ocupando más espacio, fondo oscuro liso. Nadie más en cuadro. no text.
```
Veo:
```
Slow push-in. The orange spiral slowly grows and fills more of the inner ear. No dialogue.
```

**B-ROLL 7 · manos de mujer con el frasco Mentra · SEMILLA DE CONSECUENCIA + PRODUCTO · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie sosteniendo un frasco de gotero Mentra frente a ella, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Cocina de día.
```
Veo:
```
Static camera. The hands turn the Mentra dropper bottle slightly toward the light. No dialogue.
```

**B-ROLL 8 · render 3d: la sangre fluye hacia el oído (ginkgo) y calma (melisa) · SEMILLA DE CONSECUENCIA + PRODUCTO**

Nanobanana:
```
Render 3D de capilares y vasos translúcidos con sangre roja que fluye hacia el oído interno, brillo cálido que se vuelve verde suave al llegar, fondo oscuro liso. Nadie más en cuadro. no text.
```
Veo:
```
Slow push-in. Red blood flows along the vessels toward the ear and a soft green glow spreads. No dialogue.
```

**B-ROLL 9 · mujer de perfil lee el frasco en la cocina · PRODUCTO · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, de pie en una cocina de día, de perfil, mira el frasco de gotero Mentra que sostiene en la mano; no mira a cámara, serena. Plano medio.
```
Veo:
```
Static camera. She looks closely at the Mentra dropper bottle in her hand and nods slightly. No dialogue.
```

**B-ROLL 10 · render 3d: gota dorada con partículas de nutrientes · PRODUCTO**

Nanobanana:
```
Render 3D de una gota dorada translúcida suspendida, con cinco partículas de colores distintos girando adentro, fondo oscuro liso con brillo cálido. Nadie en cuadro. no text.
```
Veo:
```
Slow push-in. The golden drop rotates slowly while the colored particles orbit inside. No dialogue.
```

**B-ROLL 11 · mujer de pie de perfil, frasco en la mano · PRODUCTO · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 42 años, de pie en un living de día, de perfil, sostiene un frasco de gotero Mentra a la altura del pecho; no mira a cámara, tranquila. Plano medio, luz de ventana.
```
Veo:
```
Static camera. She holds the Mentra dropper bottle and breathes out, relaxing her shoulders. No dialogue.
```

**B-ROLL 12 · 3D sublingual: las gotas se absorben debajo de la lengua · PRODUCTO**

Nanobanana:
```
Render 3D de corte de la boca: gotas rosas que se absorben debajo de la lengua y pasan a los vasos de sangre, fondo oscuro liso. Nadie más en cuadro. no text.
```
Veo:
```
Slow push-in. The pink drops are absorbed under the tongue and flow into the blood vessels. No dialogue.
```

**B-ROLL 13 · hombre de perfil con el frasco, por la mañana · PRODUCTO + PRUEBA SOCIAL · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 45 años, con gorra, de pie en una cocina de mañana con luz de ventana, de perfil, sostiene el frasco de gotero Mentra; no mira a cámara, serio. Plano medio.
```
Veo:
```
Static camera. He looks at the Mentra dropper bottle and puts it on the counter. No dialogue.
```

**B-ROLL 14 · mujer mayor sentada, aliviada · PRODUCTO + PRUEBA SOCIAL**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 60 años, sentada en un sillón del living de día con una taza, de perfil, no mira a cámara, aliviada y sonriente. Plano medio, luz de ventana.
```
Veo:
```
Static camera. She smiles softly and takes a sip from the cup. No dialogue.
```

**B-ROLL 15 · manos de mujer que se tapan el oído en la cama · OFERTA 1/2**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sentada en el borde de la cama de día que se tapan el oído; no mira a cámara, sólo las manos en cuadro, agobiada.
```
Veo:
```
Static camera. The hands press against the ear and then slowly drop. No dialogue.
```

**B-ROLL 16 · dos frascos Mentra sobre la mesa de madera · OFERTA 1/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Dos frascos de gotero Mentra juntos, de frente, sobre una mesa de madera rústica de un taller luminoso de día, llenan medio cuadro. Primer plano a la altura de los frascos.
```
Veo:
```
Static camera, the two Mentra dropper bottles stay still. No dialogue.
```

**B-ROLL 17 · hombre recibe el paquete en la puerta de casa · OFERTA 2/2**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 45 años, de pie en la puerta de su casa de día, de perfil, recibe una caja de cartón; no mira a cámara, contento. Plano medio.
```
Veo:
```
Static camera. He takes the cardboard box and smiles. No dialogue.
```

---

## R75 · c6 · 6 · de t13 (Humedex) — «Dos frascos llegan a tu casa, uno solo se cobra» (VO sobre b-roll + placas, promo 2x1)

Referencia **t13** · VO masculina. · **17 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t13.jpg`_ — t13 @ 1,0 s · voz en off sobre b-roll (plano 1 de 10). La voz la pone el avatar «Locutor», que no sale en cuadro.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t13-P02-DOS-FRASCOS-OSCURO.jpg`_ — **B-ROLL 2** · dos frascos sobre fondo oscuro

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t13-P03-MANOS-DOS-FRASCOS.jpg`_ — **B-ROLL 5** · dos frascos en las manos

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r75/t13-endcard.jpg`_ — **B-ROLL 17** · endcard

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 160 palabras · ≈ 50-62 s · termina en «Si no notás que baja, te devuelven todo el dinero.»

```
Dos frascos llegan a tu casa. Uno solo se cobra. Es la promo del gotero para el pitido en el oído, Mentra.

Para el que se levanta con el zumbido y se acuesta con el zumbido. Y cada mes que lo dejás pasar, se instala un poco más.

Comprás un frasco y el segundo va de regalo. El primero es tu primer mes: en dos semanas ya lo notás, y al mes la molestia afloja.

El segundo es el que te lleva a que el zumbido pese cada vez menos. Siete activos, quince gotas debajo de la lengua a la mañana y quince a la noche.

Dos meses al precio de uno. Ya lo usan más de 5.000 personas en Argentina. Si seguís esperando, mañana te levantás con el mismo pitido.

Tocá acá abajo y pedí el tuyo: envío gratis a todo el país y 60 días de garantía. Si no notás que baja, te devuelven todo el dinero.
```

**Al bajar el audio:** tiene que durar ≈ 50-62 s y terminar en «Si no notás que baja, te devuelven todo el dinero.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 17

**B-ROLL 1 · hombre con la caja en el pasillo · HOOK**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 45 años, remera azul oscuro, de pie en el pasillo de su casa de día con una caja de cartón lisa bajo el brazo; de perfil, no mira a cámara, tranquilo. no text.
```
Veo:
```
Static camera. He walks a few steps along the hallway carrying the box. No dialogue.
```

**B-ROLL 2 · dos frascos sobre fondo oscuro · HOOK · ■ PRODUCTO MENTRA**

Nanobanana:
```
Dos frascos de gotero Mentra uno junto al otro sobre una superficie de piedra oscura, foco de luz lateral que marca el borde, fondo negro. Primer plano frontal, los frascos llenan el cuadro.
```
Veo:
```
Static camera. Soft light slowly sweeps across the two bottles. No dialogue.
```

**B-ROLL 3 · se levanta con el zumbido · DOLOR + SEMILLA DE CONSECUENCIA**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 50 años, pijama gris, sentado al borde de la cama de día con luz de ventana, de perfil, se toca la oreja, no mira a cámara, agobiado. no text.
```
Veo:
```
Static camera. He presses two fingers behind his ear and frowns slightly. No dialogue.
```

**B-ROLL 4 · mano en la oreja en la cocina · DOLOR + SEMILLA DE CONSECUENCIA**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 50 años, buzo gris, de pie en la cocina de día junto a la ventana, de perfil, con una mano en la oreja, no mira a cámara, agobiada. no text.
```
Veo:
```
Static camera. She lowers her hand from her ear and sighs. No dialogue.
```

**B-ROLL 5 · dos frascos en las manos · PRODUCTO 1/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de hombre sentado a una mesa de madera, sostienen un frasco de gotero Mentra y otro igual apoyado al lado; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Static camera. The hands lift the first bottle slightly and set it down. No dialogue.
```

**B-ROLL 6 · el segundo va de regalo · PRODUCTO 1/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie en la mesada de la cocina, apoyan un segundo frasco de gotero Mentra junto al primero; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Static camera. One hand places the second bottle next to the first. No dialogue.
```

**B-ROLL 7 · el primero, tu primer mes · PRODUCTO 1/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 50 años, camisa a cuadros, de pie junto a la mesada de la cocina de día, de perfil, mira el frasco de gotero Mentra en su mano, no mira a cámara, tranquilo.
```
Veo:
```
Static camera. He turns the bottle slowly in his hand, calm. No dialogue.
```

**B-ROLL 8 · el techo en calma · PRODUCTO 1/2**

Nanobanana:
```
ugc, iphone shot. Techo blanco liso de un living con cornisa y luz suave de ventana, contrapicado desde abajo mirando hacia arriba, ambiente en calma. Nadie en cuadro. no text.
```
Veo:
```
Static camera. The window light shifts very gently across the ceiling. No dialogue.
```

**B-ROLL 9 · el segundo frasco en la mesada · PRODUCTO 2/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Frasco de gotero Mentra solo sobre una mesada de mármol claro de día, luz de ventana, pared de azulejos desenfocada atrás; primer plano frontal, el frasco llena medio cuadro.
```
Veo:
```
Static camera. Soft daylight moves slowly over the bottle. No dialogue.
```

**B-ROLL 10 · gotas debajo de la lengua (3D) · PRODUCTO 2/2**

Nanobanana:
```
Render 3d de la boca en corte, gotas de líquido rosa que caen debajo de la lengua y se absorben en los vasos de la zona, fondo oscuro con brillo dorado. no text.
```
Veo:
```
Slow push-in. Pink drops fall under the tongue and are absorbed. No dialogue.
```

**B-ROLL 11 · frasco y taza a la mañana · PRODUCTO 2/2 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de hombre de pie en la mesada de la cocina de mañana sostienen un frasco de gotero Mentra junto a una taza de café; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Static camera. One hand sets the bottle down beside the cup. No dialogue.
```

**B-ROLL 12 · dos frascos desde arriba · PRODUCTO + PRUEBA SOCIAL + OFERTA · ■ PRODUCTO MENTRA**

Nanobanana:
```
Dos frascos de gotero Mentra sobre una mesa de madera clara en plano cenital, junto a una libreta cerrada, luz de día de ventana; los frascos llenan medio cuadro.
```
Veo:
```
Static camera. Gentle daylight shifts over the table. No dialogue.
```

**B-ROLL 13 · cajas de envío apiladas · PRODUCTO + PRUEBA SOCIAL + OFERTA**

Nanobanana:
```
Pila de cajas de cartón lisas selladas con cinta, apiladas en el pasillo de un depósito de día con luz de ventana, plano general frontal. Nadie en cuadro. no text.
```
Veo:
```
Static camera. Dust floats slowly in the window light over the stacked boxes. No dialogue.
```

**B-ROLL 14 · el mismo pitido mañana · PRODUCTO + PRUEBA SOCIAL + OFERTA**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 55 años, suéter gris, sentado en el sillón del living de día, de perfil, mano en la oreja, no mira a cámara, resignado. no text.
```
Veo:
```
Static camera. He keeps his hand on his ear and looks down, resigned. No dialogue.
```

**B-ROLL 15 · reciben la caja en la puerta · OFERTA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie en la puerta de su casa reciben una caja de cartón lisa que otra mano entrega; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Static camera. The hands take the box from the other hand. No dialogue.
```

**B-ROLL 16 · se abre la caja: dos frascos · OFERTA · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up manos de hombre sentado a la mesa del comedor abren una caja de cartón y dentro hay dos frascos de gotero Mentra; no mira a cámara, sólo las manos en cuadro.
```
Veo:
```
Static camera. The hands open the flaps of the box and reveal the two bottles. No dialogue.
```

**B-ROLL 17 · endcard · OFERTA · ■ PRODUCTO MENTRA**

Nanobanana:
```
ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

---

## ESTADO DE LOS CONTROLES

### qa_reno (12-10): TANDA OK — los 5 controles en verde

- **R75** — qa_tanda 8/8 · qa_cruzado sin repetidas · sync_bloques 24/24 (c1 + c2; c3–c6 sin bloques de avatar: c3 y c4 = POV con la voz de Veo en el audioline de cada plano POV, 9 tramos de 8 s c/u; c5 y c6 = VO de ElevenLabs) · qa_prompts_imagen 94/94 · guion_vs_cliente verbatim · planos_vs_prompts cada plano con su prompt · qa_coherencia 6/6.
- Declarado (texto del cliente): léxico (dosis, «riego», «más de 5.000 personas») · lista de activos en c5 · el «[CONFIRMAR CON DATO REAL]» de c3 no se dice (los «___» se completan al generar) · «este cupón» de c2 = cartel de edición.
- Banco: 4 clips casi idénticos al prompt (c1-P04, c2-P06, c3-P08, c4-P14), todos después de 9 s y ≤ 5 % de cada video.

