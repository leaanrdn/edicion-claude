# MENTRA — R74 · bloques de 10 s (piezas sin generar)

Las **4 piezas** de R74 que todavía no tienen clips (c1, c4, c6, c7), re-partidas en **bloques de 10 s**. Mismo texto del cliente verbatim, mismas imágenes y b-roll; sólo cambia dónde se corta la voz. c2, c3 y c5 ya están generadas: quedan en el doc anterior (8 s).

> Gemelo del PDF `MENTRA-R74-10S-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — De cada referencia: el orden de los planos, su estilo (selfie, entrevista, render 3d, pizarra, ráfagas), encuadre y ritmo. El CONTENIDO de cada plano es lo que dice nuestro guión ahí (las refs venden otra cosa); su producto pasa a **frasco de gotero Mentra**.

**Voz** — c1 es **dualcast con los dos en cuadro**: el médico 58 y la entrevistadora ~28 sentados juntos, cada bloque dice quién habla. c7 HABLA a cámara. c4 es **voz en off**: igual se genera en bloques de 10 s con el avatar «Narrador» y en edición se usa sólo su audio sobre el b-roll. c6 es **pizarra faceless**: 12 imágenes de pizarra (madre + derivadas) donde sólo entra una mano que señala, voz en off de hombre y sin b-roll.

**Objeto en mano** — c1 el médico con el frasco desde «Mentra.» · c7 con el frasco desde que arranca el PRODUCTO.

**Endcard** — Siempre RECICLADA (placa Mentra ya hecha): no se genera.

## LAS 4 PIEZAS SIN GENERAR

| pieza | referencia | formato | a generar |
|---|---|---|---|
| R74 · c1 | t1 | médico 55-60 y entrevistadora ~28 sentados juntos en el consultorio, LOS DOS EN CUADRO, ella con micrófono; 3 render 3D + 3 selfies cortas con el frasco; carteles de puntaje | 17 bloques + 6 clips |
| R74 · c4 | t4 | voz en off sobre renders 3D + sticker de comentario + placas SEMANA/MES | 14 bloques + 46 clips |
| R74 · c6 | t6 | pizarra blanca: manos que dibujan con marcador, voz en off | 13 bloques + 52 clips |
| R74 · c7 | t7 | hombre calvo con barba a cámara en su cuarto (encuadre fijo, no selfie), testimonio mes a mes + b-rolls | 11 bloques + 33 clips |

**Qué es un bloque** — Un bloque = **un clip de 10 s** con la voz (todas las piezas, también c1). Cada bloque termina en punto y junta las oraciones enteras que entran (140-149 fonemas). El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## R74 · c1 · 1 · de Forte Max — Un médico puntúa del 1 al 10 lo que se toma para el pitido · NIVEL SOLUCIÓN (avatar médico hombre 50-60 + entrevistadora joven)

Referencia **t1** · DUALCAST (los dos hablan en cuadro). · **17 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t1.jpg`_ — t1 @ 16,7 s · el médico y el que pregunta sentados juntos (acá: una entrevistadora ~28), los dos hablan (plano 1, 0,0-33,4 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — ENTREVISTA

```
ugc, iphone shot. Médico argentino 58 años, calvo, guardapolvo blanco, sentado a la izquierda; a su derecha mujer argentina 28 años, blazer negro, sentada con micrófono en mano; cada uno mira a cámara, tranquilo. Consultorio. Plano medio. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — ENTREVISTAFRASCO · derivada

```
Sobre «Entrevista»: frasco de gotero Mentra en la mano del médico, a la altura del pecho.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 17 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Entrevista | HOOK | **≈10,7 s** habla · 142 fonemas |
| 2 | Entrevista | HOOK + DOLOR | **≈10,6 s** habla · 141 fonemas |
| 3 | Entrevista | DOLOR 1/4 | **≈10,5 s** habla · 140 fonemas |
| 4 | Entrevista | DOLOR 2/4 | **≈10,5 s** habla · 140 fonemas |
| 5 | Entrevista | DOLOR 3/4 | **≈10,6 s** habla · 141 fonemas |
| 6 | Entrevista | DOLOR 4/4 | **≈10,6 s** habla · 141 fonemas |
| 7 | Entrevista | SEMILLA DE CONSECUENCIA | **≈10,5 s** habla · 140 fonemas |
| 8 | Entrevista | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈10,5 s** habla · 140 fonemas |
| 9 | Entrevista | PRODUCTO 1/5 | **≈10,7 s** habla · 142 fonemas |
| 10 | Entrevista | PRODUCTO 2/5 | **≈10,6 s** habla · 141 fonemas |
| 11 | Entrevista | PRODUCTO 3/5 | **≈10,5 s** habla · 140 fonemas |
| 12 | Entrevista | PRODUCTO 4/5 | **≈10,5 s** habla · 140 fonemas |
| 13 | Entrevista | PRODUCTO 5/5 | **≈10,6 s** habla · 141 fonemas |
| 14 | Entrevista | PRODUCTO + PRUEBA SOCIAL | **≈10,8 s** habla · 143 fonemas |
| 15 | Entrevista | PRUEBA SOCIAL + OFERTA | **≈10,5 s** habla · 140 fonemas |
| 16 | Entrevista | OFERTA 1/2 | **≈10,6 s** habla · 141 fonemas |
| 17 | Entrevista | OFERTA 2/2 | **≈10,5 s** habla · 140 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈10,7 s · HOOK**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: mujer argentina de 28 años(perfect lipsync) DICE: "Doctor, ¿qué es mejor para el que tiene el pitido en el oído? ¿Los audífonos de ruido blanco o alguna pastilla de internet?" hombre argentino de 58 años(perfect lipsync): "Ninguno. De todo lo que se vende hoy, una sola cosa se lleva un diez." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 28 TALKING just desde 'Doctor, ¿qué' hasta 'internet?'. MALE 58 TALKING just desde 'Ninguno. De' hasta 'diez.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈10,6 s · HOOK + DOLOR**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Las otras son una porquería. Te las puntúo de una en una así entendés." mujer argentina de 28 años(perfect lipsync): "Doctor, le nombro lo que toma la gente con zumbido en el oído para que se le baje, y usted lo puntúa del uno al diez." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Las otras' hasta 'entendés.'. FEMALE 28 TALKING just desde 'Doctor, le' hasta 'diez.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈10,5 s · DOLOR 1/4**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Te adelanto que casi todos se llevan un aplazo." mujer argentina de 28 años(perfect lipsync): "Ok, empecemos. ¿Los audífonos de ruido blanco?" hombre argentino de 58 años(perfect lipsync): "Un dos. Te tapan el pitido un rato, sí, pero es un parche, no arreglan nada de fondo. **Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Te adelanto' hasta 'aplazo.'. FEMALE 28 TALKING just desde 'Ok, empecemos.' hasta 'blanco?'. MALE 58 TALKING just desde 'Un dos.' hasta 'fondo.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈10,5 s · DOLOR 2/4**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Te los sacás para dormir y el zumbido sigue ahí, igual que antes. Nunca van a la causa." mujer argentina de 28 años(perfect lipsync): "¿La cápsula de ginkgo de la farmacia?" hombre argentino de 58 años(perfect lipsync): "Un uno. Es un solo activo, solito, en una cápsula. **Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Te los' hasta 'causa.'. FEMALE 28 TALKING just desde '¿La cápsula' hasta 'farmacia?'. MALE 58 TALKING just desde 'Un uno.' hasta 'cápsula.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈10,6 s · DOLOR 3/4**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Lo único que vas a notar es que gastaste plata. Para el pitido, para dormir o para la ansiedad, no te mueve la aguja." mujer argentina de 28 años(perfect lipsync): "¿Y esos complejos de dos o tres vitaminas que dicen ser para el oído?" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Lo único' hasta 'aguja.'. FEMALE 28 TALKING just desde '¿Y esos' hasta 'oído?'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈10,6 s · DOLOR 4/4**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Un cuatro, siendo generoso. Queda lindo poner "para el oído" en la etiqueta, pero con dos o tres activos cubrís un frente y dejás los otros sin tocar. Muchas promesas, poca cobertura." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈10,5 s · SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: mujer argentina de 28 años(perfect lipsync): "¿Y qué pasa si uno sigue probando así, de a una cosa?" hombre argentino de 58 años(perfect lipsync): "Que mientras tanto el pitido se instala. El cerebro se acostumbra a escucharlo, y cada mes que pasa cuesta más bajarlo. **Sin vueltas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 28 TALKING just desde '¿Y qué' hasta 'cosa?'. MALE 58 TALKING just desde 'Que mientras' hasta 'bajarlo.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈10,5 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Por eso no da lo mismo esperar." mujer argentina de 28 años(perfect lipsync): "¿Y entonces qué sirve, doctor?" hombre argentino de 58 años(perfect lipsync): "Primero entendé de dónde viene. El pitido en el oído casi siempre nace en la poca sangre que le llega al oído. **Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Por eso' hasta 'esperar.'. FEMALE 28 TALKING just desde '¿Y entonces' hasta 'doctor?'. MALE 58 TALKING just desde 'Primero entendé' hasta 'oído.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈10,7 s · PRODUCTO 1/5**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Con los años, con el estrés y con el mal dormir, ese riego baja. Y si la sangre no llega bien, el oído se queja con ese zumbido. Ahí está la causa, y ahí hay que apuntar." mujer argentina de 28 años(perfect lipsync): "¿Y con qué se apunta ahí? **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Con los' hasta 'apuntar.'. FEMALE 28 TALKING just desde '¿Y con' hasta 'ahí?'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈10,6 s · PRODUCTO 2/5**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Con varios activos juntos, y cada uno hace lo suyo. El ginkgo mejora el riego del oído. La melisa te baja la ansiedad, para que el pitido no te domine la cabeza y puedas dormir. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈10,5 s · PRODUCTO 3/5**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "La B6, la B9 y la B12 acompañan a los nervios, y la vitamina C con el selenio cuidan como antioxidantes." mujer argentina de 28 años(perfect lipsync): "¿Y hay algo que junte todo eso bien hecho? **No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'La B6,' hasta 'antioxidantes.'. FEMALE 28 TALKING just desde '¿Y hay' hasta 'hecho?'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈10,5 s · PRODUCTO 4/5 · imagen: EntrevistaFrasco**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Sí, y es al único que le pongo un diez de diez. Mentra. Porque junta los siete activos en un gotero que va debajo de la lengua, así entra directo a la sangre. **Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · ≈10,6 s · PRODUCTO 5/5 · imagen: EntrevistaFrasco**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "No dos o tres para decorar la etiqueta: los que hacen falta para que el zumbido afloje. Ojo, no te lo elimina, eso no lo puede hacer nadie. Te lo baja. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**14 · ≈10,8 s · PRODUCTO + PRUEBA SOCIAL · imagen: EntrevistaFrasco**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Quince gotas a la mañana y quince a la noche. Diez de diez, sin dudarlo. Y fijate que más de 5.000 personas en Argentina ya lo usan para bajarlo. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**15 · ≈10,5 s · PRUEBA SOCIAL + OFERTA · imagen: EntrevistaFrasco**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Tienen muchísimas reseñas en su página. Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. **Y te lo digo con conocimiento de causa. Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**16 · ≈10,6 s · OFERTA 1/2 · imagen: EntrevistaFrasco**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Así que para todo el que esté escuchando: en el link de acá abajo hoy está dos por uno con envío gratis a todo el país, y tiene 60 días de garantía. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**17 · ≈10,5 s · OFERTA 2/2 · imagen: EntrevistaFrasco**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Si no notás que el zumbido baja, te devuelven todo el dinero. **Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. Lo digo con total tranquilidad. Seguime un segundo más.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 4

| plano | prompts |
|---|---|
| **c1-P06-VASO-3D** · render 3d: vaso sanguíneo del oído con poca sangre · 3D DIGITAL · entra en [PRODUCTO 1/5] | **Nanobanana:** Render 3d ultrarrealista: interior de un vaso sanguíneo del oído con pocos glóbulos rojos que pasan lentos, paredes rosadas, luz tenue. no text. · **Veo:** Slow push-in. A few red blood cells drift slowly through the narrow vessel. No dialogue. · _t1 plano 6 · 75,2-76,9 s · pantalla completa · VIDEO. Frase: «ese riego baja… si la sangre no llega bien»._ |
| **c1-P08-ESFERAS-3D** · render 3d: esferas de colores con estelas de luz · 3D DIGITAL · entra en [PRODUCTO 1/5] | **Nanobanana:** Render 3d: cuatro esferas luminosas de colores (azul, violeta, dorado, celeste) flotando con estelas de luz curvas sobre fondo oscuro. no text. · **Veo:** Slow push-in. The glowing spheres drift while light trails curve around them. No dialogue. · _t1 plano 8 · 86,8-89,8 s · pantalla completa · VIDEO. Frase: «Con varios activos juntos, y cada uno hace lo suyo»._ |
| **c1-P09-NUCLEO-DORADO-3D** · render 3d: siete esferas de luz convergen en un núcleo dorado · 3D GOLDEN · entra en [PRODUCTO 3/5] | **Nanobanana:** Render 3d: siete esferas de luz convergen en un núcleo cristalino dorado con anillos concéntricos luminosos, partículas azules y violetas, fondo oscuro. no text. · **Veo:** Slow push-in. Seven light spheres converge into the golden crystal core while the rings pulse outward. No dialogue. · _t1 plano 9 · 89,8-92,6 s · pantalla completa · VIDEO. Frase: «junta los siete activos en un gotero». Para «debajo de la lengua» puede ir además el 3D sublingual del banco (sublingual/)._ |
| **c1-P13-HOMBRE-FRASCO-COCINA** · selfie de hombre de barba con el frasco, ojos cerrados · SELFIE · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Selfie: hombre argentino 50 años, pelo despeinado, barba corta, sentado en una cocina, sostiene el frasco de gotero Mentra a la altura del pecho, ojos cerrados, no mira a cámara, sereno. · **Veo:** Static camera. He lifts the dropper bottle slightly, eyes closed, calm. No dialogue. · _t1 plano 13 · 132,4-133,3 s · pantalla completa · VIDEO. Frase: «ya lo usan». Cocina con heladera al fondo._ |

### B-ROLL DEL BANCO (no se genera) · 2

| plano | clip del banco |
|---|---|
| **c1-P12-HOMBRE-FRASCO-VENTANA** · selfie de hombre canoso con lentes y el frasco Mentra · SELFIE · entra en [PRODUCTO + PRUEBA SOCIAL] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_man-lifts-dropper-bottle.mp4` (6.0 s) — un hombre mayor con anteojos sonríe a la cámara mientras acerca un frasco de Mentra Labs hacia el lente en un interior. · _t1 plano 12 · 131,4-132,4 s · pantalla completa · VIDEO (persona de otra edad que el médico: no es el médico). Frase: «más de 5.000 personas en Argentina»._ |
| **c1-P14-HOMBRE-FRASCO-LADRILLO** · selfie de hombre de camisa azul, el frasco tapa media cara · SELFIE · entra en [PRODUCTO + PRUEBA SOCIAL] | **DEL BANCO (no se genera):** `frasco/real/r68-ad3_man-smiling-holding-bottle.mp4` (6.0 s) — Un hombre con camisa azul sonríe y muestra un frasco de Mentra Labs a la cámara en una oficina luminosa. · _t1 plano 14 · 133,3-134,0 s · pantalla completa · VIDEO. Frase: «para bajar el zumbido». En la ref es un patio con ladrillo: acá puertas adentro._ |

---

## R74 · c4 · 4 · de Forte Max — "Qué le pasa a tu cuerpo del día 1 al día 90" (respuesta a comentario) · NIVEL PRODUCTO (voz en off masculina, sin persona a cámara)

Referencia **t4** · VO masculina. · **14 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t4.jpg`_ — t4 @ 2,3 s · render_3d full · de pie · perfil · hombre (plano 1 de 39).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t4-P02-BANO-VASO.jpg`_ — **c4-P02-BANO-VASO** · esqueleto con pijama en el baño toma agua · t4 @ 6,6 s (4,6-8,6 s)

### PROMPT DE IMAGEN (Nanobanana) — NARRADOR

```
ugc, iphone shot. Hombre argentino 50 años, pelo corto canoso, camisa azul, sentado en un escritorio de su casa; de frente, mira a cámara, tranquilo. Luz de día. Plano medio. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 14 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Narrador | HOOK | **≈10,5 s** habla · 140 fonemas |
| 2 | Narrador | DOLOR | **≈10,5 s** habla · 140 fonemas |
| 3 | Narrador | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈10,6 s** habla · 141 fonemas |
| 4 | Narrador | PRODUCTO 1/8 | **≈11,0 s** habla · 146 fonemas |
| 5 | Narrador | PRODUCTO 2/8 | **≈10,7 s** habla · 142 fonemas |
| 6 | Narrador | PRODUCTO 3/8 | **≈10,5 s** habla · 140 fonemas |
| 7 | Narrador | PRODUCTO 4/8 | **≈10,7 s** habla · 142 fonemas |
| 8 | Narrador | PRODUCTO 5/8 | **≈10,7 s** habla · 142 fonemas |
| 9 | Narrador | PRODUCTO 6/8 | **≈10,5 s** habla · 140 fonemas |
| 10 | Narrador | PRODUCTO 7/8 | **≈10,8 s** habla · 143 fonemas |
| 11 | Narrador | PRODUCTO 8/8 | **≈10,6 s** habla · 141 fonemas |
| 12 | Narrador | PRODUCTO + PRUEBA SOCIAL | **≈10,5 s** habla · 140 fonemas |
| 13 | Narrador | PRUEBA SOCIAL + OFERTA | **≈10,5 s** habla · 140 fonemas |
| 14 | Narrador | OFERTA | **≈10,5 s** habla · 140 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈10,5 s · HOOK**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Si sos ansioso y preguntás en cuánto tiempo funciona el gotero para el pitido en el oído, te muestro qué le pasa a tu cuerpo del día uno al día noventa. **Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈10,5 s · DOLOR**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Arranquemos por cómo llegás: con el zumbido todo el día, durmiendo con la tele prendida para taparlo y levantándote más cansado que cuando te acostaste. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈10,6 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Y cada mes que lo dejás pasar, el cerebro se acostumbra a escucharlo y cuesta más bajarlo. Por eso importa cuándo arrancás. Semana uno. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈11,0 s · PRODUCTO 1/8**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Tu oído venía hace mucho con poco riego, y lo primero que pasa es que las gotas debajo de la lengua entran directo a la sangre. El ginkgo empieza a mejorar la circulación que le llega al oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈10,7 s · PRODUCTO 2/8**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Y la melisa te afloja la ansiedad: a la noche ya no te quedás tan pendiente del ruido. Semana dos. Una mañana te despertás y algo está distinto. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈10,5 s · PRODUCTO 3/8**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Te dormiste más rápido, y el pitido no es lo primero que escuchás. Ya se nota. Mes uno. La molestia afloja. En la cena volvés a seguir la charla sin pedir que te repitan todo. **Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈10,7 s · PRODUCTO 4/8**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Y a la noche apagás la tele antes de dormirte. Mes tres. La gente te pregunta qué estás haciendo distinto, porque el zumbido pesa cada vez menos. **Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈10,7 s · PRODUCTO 5/8**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Apagás la luz, y ya no es lo único que escuchás. Ojo, no te lo elimina, eso no lo puede hacer nadie. Te lo baja. Ahora, acá está lo que casi todos hacen mal. **Es algo que casi nadie te explica. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈10,5 s · PRODUCTO 6/8**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "La mayoría toma un solo activo, el ginkgo suelto en cápsula, y espera que haga todo. Pero el zumbido tiene más de una cosa que lo sostiene: el riego, la ansiedad, el mal dormir. **Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈10,8 s · PRODUCTO 7/8**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Atacás una sola y las otras lo siguen sosteniendo. Por eso lo suelto nunca te movió la aguja. Tu oído necesita varios activos trabajando juntos, porque cada uno hace algo distinto." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈10,6 s · PRODUCTO 8/8**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "El ginkgo para el riego del oído, la melisa para la ansiedad y el descanso, la B6, la B9 y la B12 para los nervios, y la vitamina C con el selenio como antioxidantes." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈10,5 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Mentra tiene los siete en un solo gotero. Quince gotas a la mañana y quince a la noche, debajo de la lengua. Más de 5.000 personas en Argentina ya lo usan para bajarlo. **De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · ≈10,5 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Mirá la cantidad de reseñas en su página. Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. **Eso es lo que quiero que entiendas. Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**14 · ≈10,5 s · OFERTA**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "En el link de acá abajo tenés dos por uno con envío gratis, y 60 días de garantía. Si no notás que el zumbido baja, no pagás nada: te devuelven todo el dinero. **Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 46

| plano | prompts |
|---|---|
| **c4-P01-ESPEJO** · esqueleto ansioso frente al espejo del dormitorio · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico con venas rojas y azules y pelo canoso, pantalón beige, de perfil frente a un espejo de pie en un dormitorio, mano en la oreja, no mira a cámara, ansioso. no text. · **Veo:** Static camera. The skeleton touches its ear and glances at its mirror reflection, uneasy. No dialogue. · _t4 plano 1 · 0,0-4,6 s · pantalla completa · VIDEO. En edición: sticker de comentario arriba del cuadro (card blanca centrada, y≈0,55): «Respondiendo a [EJEMPLO – reemplazar por comentario real]: "¿En cuánto tiempo funciona?"» desde 0 s, no se genera imagen. Protagonista = ESQUELETO CANOSO de pantalón beige: mismo personaje en todos los clips._ |
| **c4-P02-BANO-VASO** · esqueleto con pijama en el baño toma agua · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico con venas rojas y azules y pelo canoso, pijama y pantuflas, de pie en un baño, bebe un vaso de agua, no mira a cámara, cansado. Luz de luna por la ventana. no text. · **Veo:** Static camera. The skeleton lifts the glass, drinks and lowers it slowly. No dialogue. · _t4 plano 2 · 4,6-8,6 s · pantalla completa · VIDEO. En la ref es de noche con luna: acá también (08-10, la noche ya no está prohibida). Cubre «qué le pasa a tu cuerpo»._ |
| **c4-P03-CALENDARIO-DIAS** · esqueleto frente al calendario de pared en la cocina · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico con venas rojas y azules y pelo canoso, pantalón beige, de pie en una cocina de día junto a un calendario de pared sin números legibles, mira a cámara, curioso. no text. · **Veo:** Static camera. The skeleton taps the calendar page and looks at the lens. No dialogue. · _t4 plano 3 · 8,6-10,7 s · pantalla completa · VIDEO. En la ref: esqueleto de pie en cocina con pote blanco en la mesada. Acá cubre «del día uno al día noventa»._ |
| **c4-P04-ZUMBIDO-OIDO** · primer plano del cráneo con ondas rojas en el oído · 3D DIGITAL · entra en [DOLOR] | **Nanobanana:** render 3d ultrarrealista: primer plano del esqueleto anatómico canoso con venas rojas y azules, ondas rojas vibrando alrededor del oído, manos en las sienes, no mira a cámara, agobiado. Cocina de día. no text. · **Veo:** Slow push-in. Red sound waves pulse around the ear while the skeleton presses its temples. No dialogue. · _t4 plano 4 · 10,7-13,3 s · pantalla completa · VIDEO. En la ref: primer plano del torso con brillo rojo en las venas. Acá: el zumbido todo el día._ |
| **c4-P05-TELE-PRENDIDA** · esqueleto en la cama con la tele prendida · 3D DIGITAL · entra en [DOLOR] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, acostado en la cama de noche, la tele frente a él le ilumina la cara, control remoto en la mano, no mira a cámara, resignado. Plano medio. no text. · **Veo:** Static camera. The TV light flickers on the skeleton's skull as it stares at the screen. No dialogue. · _t4 plano 5 · 13,3-18,7 s · pantalla completa · VIDEO. En la ref dura 5,5 s: acá el clip es ≤ 4 s y el resto lo cubre el P06. Cubre «durmiendo con la tele prendida»._ |
| **c4-P06-LEVANTARSE-CANSADO** · esqueleto sentado al borde de la cama, cansado por la mañana · 3D DIGITAL · entra en [DOLOR] | **Nanobanana:** render 3d ultrarrealista: torso del esqueleto anatómico canoso con venas rojas y azules, sentado al borde de la cama de mañana, hombros caídos, mano en la frente, no mira a cámara, agotado. Luz de ventana. no text. · **Veo:** Static camera. The skeleton slumps forward and rubs its forehead. No dialogue. · _t4 plano 6 · 18,7-20,2 s · pantalla completa · VIDEO. En la ref: torso recortado de la cintura para arriba. Acá: «levantándote más cansado»._ |
| **c4-P07-CEREBRO-ACOSTUMBRA** · cráneo con el cerebro que se acostumbra al zumbido · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** render 3d ultrarrealista: primer plano del cráneo de un esqueleto canoso, el cerebro brilla tenue y ondas rojas llegan a él desde el oído, mira a cámara, resignado. Fondo de living borroso. no text. · **Veo:** Static camera. The brain glow dims as the red waves keep arriving. No dialogue. · _t4 plano 7 · 20,2-20,9 s · pantalla completa · VIDEO. En la ref: cara de sorpresa de frente, 0,7 s. Acá: el cerebro se acostumbra._ |
| **c4-P08-HOJAS-CALENDARIO** · esqueleto en el living mirando pasar las hojas del calendario · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules y pantalón beige, de pie en un living de día, hojas de calendario cayendo a su lado, mira a cámara, preocupado. no text. · **Veo:** Static camera. Calendar pages drift down beside the skeleton as it looks worried at the lens. No dialogue. · _t4 plano 8 · 20,9-24,3 s · pantalla completa · VIDEO. Cubre «cada mes que lo dejás pasar»._ |
| **c4-P08b-ARRANCAR-HOY** · esqueleto decidido guarda el calendario y sigue · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en una cocina de día, mano cerrada en el pecho, mira a cámara, decidido; reloj de pared detrás. no text. · **Veo:** Static camera. The skeleton nods once and straightens up, ready to start. No dialogue. · _t4 plano 8 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «por eso importa cuándo arrancás». En edición: placa «SEMANA 1» (cartel de edición, estilo de la ref) sobre este clip o el siguiente, no se genera._ |
| **c4-P09-OIDO-POCO-FLUJO** · render 3d del oído con poco flujo de sangre · 3D DIGITAL · entra en [PRODUCTO 1/8] | **Nanobanana:** render 3d ultrarrealista: primer plano del oído de un esqueleto canoso, vasos finos y pálidos con muy poco flujo de sangre hacia la cóclea, brillo azul apagado, cara de frente, ojos cerrados. no text. · **Veo:** Slow push-in. A thin pale flow trickles through the vessels toward the ear. No dialogue. · _t4 plano 9 · 24,3-26,5 s · pantalla completa · VIDEO. En la ref: cara de frente con ojos cerrados en el living. Acá: «tu oído venía con poco riego»._ |
| **c4-P10-SUBLINGUAL** · 3D sublingual: gotas rosas se absorben bajo la lengua · 3D DIGITAL · entra en [PRODUCTO 1/8] | **Nanobanana:** render 3d ultrarrealista: corte transversal de la boca de un esqueleto, gotas rosas bajo la lengua que pasan directo a los vasos de la sangre y avanzan brillando. no text. · **Veo:** Slow push-in. Pink drops sink under the tongue and flow into the glowing vessels. No dialogue. · _t4 plano 10 · 26,5-30,9 s · pantalla completa · VIDEO (o DEL BANCO sublingual/). «Debajo de la lengua» = 3D sublingual; la pipeta nunca entra a la boca. En la ref dura 4,4 s: acá ≤ 4 s._ |
| **c4-P11-CIRCULACION-OIDO** · render 3d: flujo de sangre rosa llega al oído · 3D DIGITAL · entra en [PRODUCTO 1/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso de pie en una cocina de día, la sangre rosa sube brillando por el cuello y llena los vasos del oído, mira a cámara, aliviado. no text. · **Veo:** Slow push-in. A pink glow rises along the neck vessels and reaches the ear. No dialogue. · _t4 plano 11 · 30,9-35,8 s · pantalla completa · VIDEO. En la ref dos esqueletos abrazados en una cocina; acá uno solo. Cubre «el ginkgo mejora la circulación que le llega al oído» (si el coordinador prefiere clip REAL de ginkgo para esa palabra, va como P27)._ |
| **c4-P12-MELISA-CALMA** · esqueleto sereno de lado en el dormitorio, sin ansiedad · 3D DIGITAL · entra en [PRODUCTO 1/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de perfil sentado en la cama de un dormitorio, respira hondo, no mira a cámara, sereno; ondas verdes suaves en el pecho. no text. · **Veo:** Static camera. The skeleton breathes in and out; the soft green waves in its chest slow down. No dialogue. · _t4 plano 12 · 35,8-39,1 s · pantalla completa · VIDEO. En la ref: dos esqueletos de perfil en un dormitorio. Cubre «la melisa te afloja la ansiedad»._ |
| **c4-P13-DESPERTAR-SEMANA2** · esqueleto se despierta descansado de mañana · 3D DIGITAL · entra en [PRODUCTO 2/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, acostado de perfil en la cama al amanecer, abre los ojos y se estira, no mira a cámara, tranquilo. Luz cálida. no text. · **Veo:** Static camera. The skeleton opens its eyes and stretches an arm, calm. No dialogue. · _t4 plano 13 · 39,1-41,6 s · pantalla completa · VIDEO. En la ref: esqueleto acostado preocupado con su pareja. Acá: «semana dos, una mañana te despertás y algo está distinto». En edición: placa «SEMANA 2»._ |
| **c4-P13b-DORMIR-RAPIDO** · esqueleto se duerme rápido, rostro relajado · 3D DIGITAL · entra en [PRODUCTO 2/8] | **Nanobanana:** render 3d ultrarrealista: primer plano del esqueleto anatómico canoso con venas rojas y azules, acostado de frente sobre una almohada azul, ojos cerrándose, relajado; la luz de la lámpara se apaga. no text. · **Veo:** Static camera. The skeleton's eyelids close and the bedside lamp dims. No dialogue. · _t4 plano 13 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «te dormiste más rápido»._ |
| **c4-P14-SILENCIO** · primer plano del esqueleto: el pitido ya no es lo primero · 3D DIGITAL · entra en [PRODUCTO 2/8] | **Nanobanana:** render 3d ultrarrealista: primer plano de frente del cráneo de un esqueleto canoso sobre una almohada, cuello con venas rojas y azules, ondas rojas pequeñas y lejanas cerca del oído, mira a cámara, sorprendido. no text. · **Veo:** Static camera, subtle motion. The tiny red waves fade slowly near the ear. No dialogue. · _t4 plano 14 · 41,6-42,3 s · pantalla completa · en la ref es FOTO (render 3d, primer plano de frente): igual VIDEO con movimiento mínimo, zoom en edición. 0,7 s._ |
| **c4-P15-CENA-CHARLA** · esqueleto cena y sigue la charla con su pareja · 3D DIGITAL · entra en [PRODUCTO 3/8] | **Nanobanana:** render 3d ultrarrealista: primer plano del esqueleto anatómico canoso con venas rojas y azules en la mesa de la cena, sonríe y escucha a otro esqueleto borroso que habla, el cerebro brilla cálido. no text. · **Veo:** Static camera. The skeleton nods and smiles, following the conversation. No dialogue. · _t4 plano 15 · 42,3-46,0 s · pantalla completa · VIDEO. En la ref: primer plano de la cabeza con el cerebro iluminado. Acá: «mes uno, en la cena volvés a seguir la charla». En edición: placa «MES 1»._ |
| **c4-P15b-NO-REPITAN** · esqueleto en la mesa no pide que le repitan · 3D DIGITAL · entra en [PRODUCTO 3/8] | **Nanobanana:** render 3d ultrarrealista: dos esqueletos con ropa de casa charlan en una mesa de comedor de día, el canoso con venas rojas y azules ríe y responde sin acercar la oreja, mira a su compañero, contento. no text. · **Veo:** Static camera. The gray-haired skeleton laughs and replies right away, no leaning in. No dialogue. · _t4 plano 15 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «sin pedir que te repitan todo»._ |
| **c4-P16-TELE-APAGADA** · esqueleto apaga la tele antes de dormirse · 3D DIGITAL · entra en [PRODUCTO 4/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con suéter verde, acostado en la cama de noche, velador cálido encendido, apaga la tele con el control remoto, no mira a cámara, tranquilo. Mano sobre el cobertor. no text. · **Veo:** Static camera, subtle motion. The skeleton clicks the remote and the TV goes dark. No dialogue. · _t4 plano 16 · 46,0-48,5 s · pantalla completa · VIDEO. En la ref: esqueleto con suéter verde durmiendo. Acá apaga la tele._ |
| **c4-P17-GENTE-PREGUNTA** · esqueleto con suéter verde en la cama, los amigos le preguntan · 3D DIGITAL · entra en [PRODUCTO 4/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con suéter verde sentado en un sillón de living de día, un esqueleto amigo le pregunta algo y él sonríe, mira a su amigo, contento. no text. · **Veo:** Static camera, subtle motion. The friend gestures a question and the gray-haired skeleton smiles. No dialogue. · _t4 plano 17 · 48,5-49,3 s · pantalla completa · en la ref es FOTO (render 3d, solo leve zoom/paneo): igual VIDEO con movimiento mínimo, zoom en edición. Cubre «la gente te pregunta qué estás haciendo distinto». En edición: placa «MES 3»._ |
| **c4-P18-ZUMBIDO-PESA-MENOS** · esqueleto en la cocina, las ondas rojas se achican · 3D DIGITAL · entra en [PRODUCTO 4/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en una cocina de día, junto al oído una onda roja que se achica hasta ser un punto, mira a cámara, aliviado. no text. · **Veo:** Static camera. The red wave beside the ear shrinks slowly to a tiny dot. No dialogue. · _t4 plano 18 · 49,3-55,8 s · pantalla completa · VIDEO. En la ref dura 6,4 s (esqueleto de pie con esqueleto mujer en la cocina): acá ≤ 4 s. Cubre «el zumbido pesa cada vez menos»._ |
| **c4-P19-LUZ-APAGADA** · esqueleto apaga la lámpara y ya no es lo único que oye · 3D DIGITAL · entra en [PRODUCTO 5/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado en la cama de noche, apaga la lámpara, queda luz tenue del pasillo; una onda roja chica cerca del oído, no mira a cámara, sereno. Dormitorio. no text. · **Veo:** Static camera. The skeleton switches off the lamp; the small red wave stays faint in the dim room. No dialogue. · _t4 plano 19 · 55,8-62,4 s · pantalla completa · VIDEO. En la ref dura 6,6 s (esqueleto mujer sobre el hombre en la cama): acá ≤ 4 s._ |
| **c4-P20-TE-LO-BAJA** · perilla de volumen 3D que baja pero no llega a cero · 3D DIGITAL · entra en [PRODUCTO 5/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en una cocina de día, gira una perilla de volumen grande hasta bajarla a la mitad, mira a cámara, tranquilo. no text. · **Veo:** Static camera. The skeleton turns the big knob down to half and nods. No dialogue. · _t4 plano 20 · 62,4-67,4 s · pantalla completa · VIDEO. En la ref dura 5 s (esqueleto con vaso en la cocina): acá ≤ 4 s. Cubre «no te lo elimina, te lo baja»._ |
| **c4-P21-UN-SOLO-ACTIVO** · esqueleto con una sola cápsula de ginkgo en la palma · 3D DIGITAL · entra en [PRODUCTO 5/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en una cocina de día, muestra una sola cápsula en la palma, mira a cámara, dudoso. Luz cálida. no text. · **Veo:** Static camera. The skeleton holds out the single capsule and tilts its skull. No dialogue. · _t4 plano 21 · 67,4-70,5 s · pantalla completa · VIDEO. En la ref: primer plano con el pecho rojo. Acá: «toma un solo activo, el ginkgo suelto en cápsula»._ |
| **c4-P22-ESPERA-TODO** · esqueleto sentado a la mesa esperando que la cápsula lo haga todo · 3D DIGITAL · entra en [PRODUCTO 5/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado a una mesa de madera, pote de cápsulas delante, mira el reloj de pared, no mira a cámara, impaciente. Cocina de día. no text. · **Veo:** Static camera. The skeleton glances at the clock, then at the capsule bottle, waiting. No dialogue. · _t4 plano 22 · 70,5-73,0 s · pantalla completa · VIDEO. Cubre «espera que haga todo»._ |
| **c4-P23-TRES-SOSTENES** · cráneo sostenido por tres columnas que lo mantienen · 3D DIGITAL · entra en [PRODUCTO 6/8] | **Nanobanana:** render 3d ultrarrealista: primer plano del cráneo de un esqueleto canoso, tres hilos de luz roja, amarilla y azul sujetan el oído desde abajo, mira a cámara, preocupado. Cocina de día. no text. · **Veo:** Slow push-in. Three glowing threads hold the ear steady and pulse softly. No dialogue. · _t4 plano 23 · 73,0-78,5 s · pantalla completa · VIDEO. En la ref dura 5,5 s (esqueleto con pote «magnesium»): acá ≤ 4 s. Cubre «el zumbido tiene más de una cosa que lo sostiene: el riego, la ansiedad, el mal dormir»._ |
| **c4-P24-ATACAS-UNA** · esqueleto corta un hilo y los otros siguen sosteniendo · 3D DIGITAL · entra en [PRODUCTO 6/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado a una mesa, corta un hilo de luz con unas tijeras y otros dos hilos siguen tensos, mira a cámara, frustrado. no text. · **Veo:** Static camera. The skeleton cuts one glowing thread; the other two stay taut. No dialogue. · _t4 plano 24 · 78,5-79,4 s · pantalla completa · VIDEO. 0,8 s. Cubre «atacás una sola y las otras lo siguen sosteniendo»._ |
| **c4-P25-AGUJA-QUIETA** · cápsula suelta y un medidor con la aguja quieta · 3D DIGITAL · entra en [PRODUCTO 7/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en un living, una cápsula suelta flota ante un medidor cuya aguja no se mueve, mira a cámara, resignado. no text. · **Veo:** Static camera. The capsule floats by the gauge; the needle barely trembles. No dialogue. · _t4 plano 25 · 79,4-80,7 s · pantalla completa · VIDEO. Cubre «lo suelto nunca te movió la aguja»._ |
| **c4-P26-VARIOS-ACTIVOS** · engranajes de luz de colores trabajando juntos · 3D DIGITAL · entra en [PRODUCTO 7/8] | **Nanobanana:** render 3d ultrarrealista: primer plano del oído de un esqueleto canoso, cinco engranajes de luz de colores distintos girando a la vez dentro de la cóclea, brillo cálido, de frente. no text. · **Veo:** Slow push-in. Five colored gears of light spin together inside the ear. No dialogue. · _t4 plano 26 · 80,7-82,1 s · pantalla completa · VIDEO. Cubre «tu oído necesita varios activos trabajando juntos»._ |
| **c4-P26b-CADA-UNO** · cada engranaje hace algo distinto, plano abierto · 3D DIGITAL · entra en [PRODUCTO 7/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en un living, de su cabeza salen cinco hilos de luz de colores hacia cinco engranajes distintos, mira a cámara, seguro. no text. · **Veo:** Static camera. Each colored thread lights its own gear in turn. No dialogue. · _t4 plano 26 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «porque cada uno hace algo distinto»._ |
| **c4-P27-GINKGO-REAL** · hoja de ginkgo real en la rama, macro · PRODUCT · entra en [PRODUCTO 8/8] | **Nanobanana:** ugc, iphone shot. Macro de hojas reales de ginkgo en abanico, verdes y doradas, sobre una rama junto a una ventana de día, de frente, llenando medio cuadro; nadie en cuadro. Luz natural. no text. · **Veo:** Macro static shot. A soft breeze moves the fan-shaped leaves slightly. No dialogue. · _t4 plano 27 · 82,1-84,6 s · pantalla completa · VIDEO (o DEL BANCO ingredientes/real/ ginkgo). Ginkgo nombrado = clip REAL, nunca 3D dorado. En la ref: esqueleto acostado con el pecho azul._ |
| **c4-P28-MELISA-DESCANSO** · esqueleto duerme profundo con brillo azul en el pecho · 3D DIGITAL · entra en [PRODUCTO 8/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con suéter verde, durmiendo profundo en la cama, hojas de melisa flotando sobre él, pecho con brillo azul suave, no mira a cámara, relajado. no text. · **Veo:** Static camera, subtle motion. Melissa leaves drift down over the sleeping skeleton. No dialogue. · _t4 plano 28 · 84,6-86,9 s · pantalla completa · en la ref es FOTO (render 3d, pecho azul luminoso, zoom/paneo leve): igual VIDEO con movimiento mínimo, zoom en edición. Cubre «la melisa para la ansiedad y el descanso»._ |
| **c4-P29-NERVIOS-B** · nervios del esqueleto se encienden en verde (B6, B9, B12) · 3D DIGITAL · entra en [PRODUCTO 8/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso de pie en un living de día, los nervios del brazo y del cuello se encienden en verde uno tras otro, mira a cámara, firme. no text. · **Veo:** Static camera. Green light runs along the nerves from neck to hand. No dialogue. · _t4 plano 29 · 86,9-90,6 s · pantalla completa · VIDEO. En la ref: brillo verde en el abdomen. Cubre «la B6, la B9 y la B12 para los nervios»._ |
| **c4-P30-ANTIOXIDANTES** · esqueleto sentado con escudo de moléculas naranjas · 3D DIGITAL · entra en [PRODUCTO 8/8] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado a una mesa en la cocina, moléculas naranjas forman un escudo alrededor del oído, mira a cámara, protegido. no text. · **Veo:** Static camera. Orange molecules form a shield around the ear. No dialogue. · _t4 plano 30 · 90,6-92,2 s · pantalla completa · VIDEO. Cubre «la vitamina C con el selenio como antioxidantes»._ |
| **c4-P31-SIETE-EN-UN-GOTERO** · siete orbes de luz entran en el frasco de gotero Mentra · PRODUCT · entra en [PRODUCTO 8/8] | **Nanobanana:** render 3d ultrarrealista: siete orbes de luz de colores entran uno a uno en un frasco de gotero Mentra sobre una mesa de madera, de frente, llenando medio cuadro. Living de día desenfocado. · **Veo:** Slow push-in. Seven colored orbs drop into the dropper bottle one by one. No dialogue. · _t4 plano 31 · 92,2-94,4 s · pantalla completa · VIDEO. En la ref: esqueleto de pie en la cocina. Cubre «Mentra tiene los siete en un solo gotero»._ |
| **c4-P32-ESQUELETO-FRASCO** · esqueleto con el frasco de Mentra en la mano · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en una cocina de día, sostiene en la mano el frasco de gotero Mentra y un vaso de agua en la otra, mira a cámara, contento. · **Veo:** Static camera. The skeleton raises the Mentra bottle toward the lens and nods. No dialogue. · _t4 plano 32 · 94,4-102,0 s · pantalla completa · VIDEO. En la ref dura 7,6 s (esqueleto con el pote del producto): acá ≤ 4 s y el resto lo cubren P32b y P33. Cubre «quince gotas a la mañana y quince a la noche»._ |
| **c4-P32b-DOS-MOMENTOS** · esqueleto en la cocina de mañana y en el dormitorio de noche con el frasco · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado en el borde de la cama con el frasco de gotero Mentra en la mesa de luz, sereno, no mira a cámara. Dormitorio de noche, velador cálido encendido. · **Veo:** Static camera. The skeleton sets the Mentra bottle on the nightstand and settles in. No dialogue. · _t4 plano 32 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «a la noche»._ |
| **c4-P33-SUBLINGUAL-2** · 3D sublingual: gotas bajo la lengua, segunda toma · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** render 3d ultrarrealista: vista frontal de la boca de un esqueleto con la lengua levantada, gotas rosas absorbiéndose en las venas de abajo, brillo cálido, ligera profundidad de campo. no text. · **Veo:** Macro static shot. Pink drops dissolve under the lifted tongue into the thin veins. No dialogue. · _t4 plano 33 · 102,0-103,4 s · pantalla completa · VIDEO (o DEL BANCO sublingual/, otro clip que el P10). La pipeta nunca entra a la boca. Cubre «debajo de la lengua»._ |
| **c4-P34-ABRE-CAJA** · manos abren la caja del frasco de Mentra · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre abriendo la caja y sacando el frasco de gotero Mentra sobre una mesa de madera; no mira a cámara, sólo las manos en cuadro. Luz de día. · **Veo:** Static camera. Hands open the box flap and lift the dropper bottle. No dialogue. · _t4 plano 34 · 103,4-104,2 s · pantalla completa · VIDEO. 0,8 s. Cubre «ya lo usan»._ |
| **c4-P34b-MAPA-ARGENTINA** · mapa 3D con puntos de luz por todo el país · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** render 3d ultrarrealista: mapa de Argentina en relieve, azul oscuro, miles de puntos de luz dorados que aparecen por todo el país y se encienden en cadena. no text. · **Veo:** Slow push-in. Golden dots light up across the map in waves. No dialogue. · _t4 plano 34 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «más de 5.000 personas en Argentina»._ |
| **c4-P35-RESENAS-FRASCO** · manos sostienen el frasco de Mentra, reseñas encima en edición · PRODUCT · entra en [PRUEBA SOCIAL + OFERTA] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sosteniendo el frasco de gotero Mentra de frente en la palma, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Living de día. · **Veo:** Static camera. The hands tilt the Mentra bottle toward the lens and hold it. No dialogue. · _t4 plano 35 · 104,2-106,2 s · pantalla completa · VIDEO. En edición: 3 capturas de reseñas apiladas arriba del cuadro (cards de comentario en edición, no se generan)._ |
| **c4-P36-RESENAS-ACERCA** · acercamiento al frasco, manos que lo giran · PRODUCT · entra en [PRUEBA SOCIAL + OFERTA] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre de pie girando el frasco de gotero Mentra para mostrar la etiqueta, llena casi todo el cuadro; no mira a cámara, sólo las manos en cuadro. Mesa de madera, luz de día. · **Veo:** Static camera. The hands slowly rotate the Mentra bottle to show the front. No dialogue. · _t4 plano 36 · 106,2-106,9 s · pantalla completa · VIDEO. 0,6 s. En edición: las mismas 3 capturas de reseñas encima (cards)._ |
| **c4-P36b-MISMO-PITIDO** · esqueleto se despierta con el mismo pitido · 3D DIGITAL · entra en [PRUEBA SOCIAL + OFERTA] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado en la cama de mañana, se tapa el oído, ondas rojas vibrando, no mira a cámara, agobiado. Dormitorio. no text. · **Veo:** Static camera. The skeleton covers its ear as the red waves pulse around it. No dialogue. · _t4 plano 36 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «mañana te levantás con el mismo pitido»._ |
| **c4-P37-FRASCO-MESA** · frasco de Mentra sobre la mesa del living, sin capturas · PRODUCT · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. Close-up del frasco de gotero Mentra sobre una mesa de madera de living, de frente, el frasco llena medio cuadro, una gotita rosa en la mesa; detrás, desenfocados, dos esqueletos abrazados en un sillón. Luz de día. · **Veo:** Static camera, subtle motion. A slow gentle zoom toward the bottle; nothing else moves. No dialogue. · _t4 plano 37 · 106,9-108,0 s · pantalla completa · en la ref es FOTO (render 3d: frasco sobre mesa con tres capturas de reseñas encima, solo zoom leve): igual VIDEO con movimiento mínimo; las capturas se superponen en edición (cards), este clip va SIN ellas._ |
| **c4-P38-ABRAZO-ALIVIO** · dos esqueletos abrazados en el sillón, aliviados · 3D DIGITAL · entra en [OFERTA] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, abrazado a un esqueleto de mujer de pelo castaño en un sillón de living de día, ojos cerrados, aliviados, no miran a cámara. no text. · **Veo:** Static camera. The two skeletons hold each other and breathe out, relieved. No dialogue. · _t4 plano 38 · 108,0-116,8 s · pantalla completa · VIDEO. En la ref dura 8,8 s: acá ≤ 4 s (edición reparte el resto con el P37 o el P39 reciclado). Cubre «te devuelven todo el dinero»._ |
| **c4-P39-ENDCARD** · endcard reciclada · PRODUCT · entra en [OFERTA] | **Nanobanana:** ENDCARD RECICLADA (no se genera) · **Veo:** — **IMAGEN fija**, no se anima · _t4 plano 39 · 116,8-117,1 s · pantalla completa. Placa final de 0,25 s (fundido sobre el abrazo); se RECICLA una placa Mentra ya hecha, no se genera._ |

---

## R74 · c6 · 6 · de MenLab — "Tu pitido en el oído no es solo la edad" (3 mentiras, pizarra) · NIVEL PROBLEMA (voz en off masculina + whiteboard animation (sin persona))

Referencia **t6** · VO masculina. · **13 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t6.jpg`_ — t6 @ 0,3 s · pizarra blanca: manos que dibujan con marcador (plano 1 de 58). Pizarra faceless: sólo una mano que señala, cámara estática, voz en off de hombre, sin b-roll.

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 1 · LA CABEZA

```
Plano frontal cerrado de una pizarra blanca de pared, ocupando todo el cuadro. En la pizarra, un DIBUJO grande a marcador negro: una cabeza de perfil de trazo simple con tres ondas saliendo del oído; alrededor, tres rótulos escritos a mano, cada uno tachado con una línea de MARCADOR ROJO: LA EDAD · ESTÁS LOCO · ACOSTUMBRARSE. Desde abajo a la derecha entra SOLO una mano de hombre con el dedo señalando, sin marcador; nadie en cuadro salvo la mano. Plano cerrado, frontal y perpendicular de la pizarra llenando el cuadro, luz pareja, sin renglones de texto. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 2 · EL ENCADENADO · derivada ← Mentiras 1 (cambio TOTAL

```
Sobre Mentiras 1: la misma pizarra blanca, marco, encuadre, luz y mano. LA PIZARRA ES LA MISMA pero quedó borrada y tiene un DIBUJO nuevo a marcador negro: un muñeco de palo de pie, con tres cadenas que lo atan al piso, cada una con un candado numerado 1, 2 y 3; arriba, un solo rótulo: 3 MENTIRAS. Desde abajo a la derecha entra SOLO una mano de hombre con el dedo señalando, sin marcador; nadie en cuadro salvo la mano. Plano cerrado, frontal y perpendicular de la pizarra llenando el cuadro, luz pareja, sin renglones de texto. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 3 · LA EDAD · derivada ← Mentiras 2 (cambio MÍNIMO

```
Sobre Mentiras 2: la misma pizarra, encuadre, luz y mano. EL DIBUJO NO SE REDIBUJA NI SE MUEVE. En la pizarra se suma SOLO esto: junto al candado 1, el rótulo LA EDAD y dos muñequitos chicos: uno viejito con bastón durmiendo con zzz, y uno joven en la cama con los ojos abiertos y ondas saliendo del oído. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 4 · LA EDAD TACHADA · derivada ← Mentiras 3 (cambio MÍNIMO

```
Sobre Mentiras 3: la misma pizarra, encuadre, luz y mano. EL DIBUJO NO SE REDIBUJA NI SE MUEVE. En la pizarra se suma SOLO esto: el rótulo LA EDAD aparece tachado con una cruz de MARCADOR ROJO. Nada nuevo escrito. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 5 · TU CABEZA · derivada ← Mentiras 4 (cambio MÍNIMO

```
Sobre Mentiras 4: la misma pizarra, encuadre, luz y mano. EL DIBUJO NO SE REDIBUJA NI SE MUEVE, y la cruz roja anterior queda idéntica. En la pizarra se suma SOLO esto: junto al candado 2, el rótulo TU CABEZA tachado con una cruz de MARCADOR ROJO. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 6 · LO QUE LO SUBE · derivada ← Mentiras 5 (cambio MÍNIMO

```
Sobre Mentiras 5: la misma pizarra, encuadre, luz y mano. EL DIBUJO NO SE REDIBUJA NI SE MUEVE, y las cruces rojas quedan idénticas. En la pizarra se suma SOLO esto: junto a la cabeza del muñeco, un rayito y una lunita dibujados, con una flecha de MARCADOR NARANJA hacia arriba. Nada nuevo escrito. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 7 · ACOSTUMBRARSE · derivada ← Mentiras 6 (cambio MÍNIMO

```
Sobre Mentiras 6: la misma pizarra, encuadre, luz y mano. EL DIBUJO NO SE REDIBUJA NI SE MUEVE. En la pizarra se suma SOLO esto: junto al candado 3, el rótulo ACOSTUMBRARSE, y tres flechitas negras que le llegan desde un estetoscopio, una casita y un celular dibujados chiquitos. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 8 · ACOSTUMBRARSE TACHADO · derivada ← Mentiras 7 (cambio MÍNIMO

```
Sobre Mentiras 7: la misma pizarra, encuadre, luz y mano. EL DIBUJO NO SE REDIBUJA NI SE MUEVE. En la pizarra se suma SOLO esto: el rótulo ACOSTUMBRARSE aparece tachado con una cruz de MARCADOR ROJO. Nada nuevo escrito. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 9 · TODO EL DÍA · derivada ← Mentiras 1 (cambio TOTAL

```
Sobre Mentiras 1: la misma pizarra blanca, marco, encuadre, luz y mano. LA PIZARRA ES LA MISMA pero quedó borrada y tiene un solo DIBUJO a marcador negro: un muñeco de palo acostado en una cama, con ondas saliendo del oído; un sol arriba a la izquierda y una luna arriba a la derecha, y una línea de MARCADOR ROJO que va del sol a la luna sin cortarse. Ningún rótulo. Desde abajo a la derecha entra SOLO una mano de hombre con el dedo señalando, sin marcador; nadie en cuadro salvo la mano. Plano cerrado, frontal y perpendicular de la pizarra llenando el cuadro, luz pareja, sin renglones de texto. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 10 · SE INSTALA · derivada ← Mentiras 9 (cambio MÍNIMO

```
Sobre Mentiras 9: la misma pizarra, encuadre, luz y mano. EL DIBUJO NO SE REDIBUJA NI SE MUEVE, y la línea roja queda idéntica. En la pizarra se suma SOLO esto: al costado de la cama, una flecha de MARCADOR ROJO en escalones que sube. Nada nuevo escrito. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 11 · LAS CADENAS CORTADAS · derivada ← Mentiras 2 (cambio TOTAL

```
Sobre Mentiras 2: la misma pizarra blanca, marco, encuadre, luz y mano. LA PIZARRA ES LA MISMA pero quedó borrada y tiene un solo DIBUJO de conclusión a marcador negro: el muñeco de palo de pie y libre, las tres cadenas cortadas en el piso, y las ondas del oído más chicas, con una flecha de MARCADOR VERDE hacia abajo. Sin frascos ni goteros dibujados. Ningún rótulo. Desde abajo a la derecha entra SOLO una mano de hombre con el dedo señalando, sin marcador; nadie en cuadro salvo la mano. Plano cerrado, frontal y perpendicular de la pizarra llenando el cuadro, luz pareja, sin renglones de texto. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### PROMPT DE IMAGEN (Nanobanana) — MENTIRAS 12 · EL FRASCO DEL COSTADO (CTA) · derivada ← Mentiras 11 (cambio MÍNIMO

```
Sobre Mentiras 11: la misma pizarra, encuadre, luz y mano. EL DIBUJO NO SE REDIBUJA NI SE MUEVE: las cadenas cortadas y la flecha VERDE quedan idénticas. En la pizarra se suma SOLO esto: abajo a la derecha, DIBUJADO a marcador negro igual que el resto, chiquito y a un costado, un frasco de gotero sin ninguna letra, sin que nada lo señale. Nada nuevo escrito. Rótulos exactos, sin comillas ni sinónimos. No escribir riego, tinnitus, curar ni revertir. texto solo en español, nunca traducir al inglés. no ui. no blur.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 13 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Mentiras 1 · la cabeza | HOOK | **≈10,5 s** habla · 140 fonemas |
| 2 | Mentiras 1 · la cabeza | HOOK + DOLOR | **≈10,5 s** habla · 140 fonemas |
| 3 | Mentiras 1 · la cabeza | DOLOR 1/6 | **≈10,5 s** habla · 140 fonemas |
| 4 | Mentiras 1 · la cabeza | DOLOR 2/6 | **≈10,5 s** habla · 140 fonemas |
| 5 | Mentiras 1 · la cabeza | DOLOR 3/6 | **≈10,6 s** habla · 141 fonemas |
| 6 | Mentiras 1 · la cabeza | DOLOR 4/6 | **≈10,7 s** habla · 142 fonemas |
| 7 | Mentiras 1 · la cabeza | DOLOR 5/6 | **≈10,5 s** habla · 140 fonemas |
| 8 | Mentiras 1 · la cabeza | DOLOR 6/6 | **≈10,6 s** habla · 141 fonemas |
| 9 | Mentiras 1 · la cabeza | DOLOR + SEMILLA DE CONSECUENCIA | **≈11,2 s** habla · 149 fonemas |
| 10 | Mentiras 1 · la cabeza | SEMILLA DE CONSECUENCIA | **≈10,5 s** habla · 140 fonemas |
| 11 | Mentiras 1 · la cabeza | PRODUCTO + PRUEBA SOCIAL | **≈10,5 s** habla · 140 fonemas |
| 12 | Mentiras 1 · la cabeza | OFERTA 1/2 | **≈10,5 s** habla · 140 fonemas |
| 13 | Mentiras 1 · la cabeza | OFERTA 2/2 | **≈11,2 s** habla · 149 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈10,5 s · HOOK**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Tu pitido en el oído no es solo la edad. No es que estás loco. No es que te tenés que acostumbrar. Te explico qué carajo pasa. **Esto lo tendría que saber todo el mundo. Pensalo un segundo.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala los tres rótulos tachados, de a uno. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈10,5 s · HOOK + DOLOR**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Te voy a destruir tres mentiras que tenés grabadas en la cabeza y que te están arruinando la vida. Mentira uno: es la edad. "Y bueno, tenés sesenta, ¿qué querés?". **Es importante que lo sepas.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala el muñeco encadenado y los tres candados. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈10,5 s · DOLOR 1/6**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Una mentira enorme. Hay gente de setenta que duerme tranquila, y hay gente de treinta y cinco que no pega un ojo por el zumbido. La edad sola no explica tu pitido. **Fijate bien en esto.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala los dos muñequitos, primero el viejito y después el joven. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈10,5 s · DOLOR 2/6**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "La edad es una excusa cómoda para que nadie te dé bola. Mentira dos: está en tu cabeza. "Es psicológico, no le des bola". Otra mentira. **Es una de esas cosas que conviene saber. Tal cual.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala la cruz roja sobre LA EDAD. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈10,6 s · DOLOR 3/6**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "El pitido es real: lo escuchás vos y nadie más, pero es real. Y no se va porque lo ignores. Lo que sí pasa es que el estrés y el mal dormir lo suben, y cuanto más lo sufrís, más fuerte lo sentís." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala la cruz roja sobre TU CABEZA y después el rayito y la lunita. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈10,7 s · DOLOR 4/6**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Mentira tres: no hay nada para hacer, acostumbrate. La más grande de todas. Te lo dijo el médico, te lo dijo tu familia, te lo dijo internet. **Y te lo digo con conocimiento de causa. Así es.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala el estetoscopio, la casita y el celular. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈10,5 s · DOLOR 5/6**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y la mitad es verdad: cura no tiene, y el que te promete eliminarlo te miente. Pero "no hay nada para hacer" es mentira, ni en pedo. Entonces, ¿qué carajo pasa? **Lo repito porque importa mucho.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala la cruz roja sobre ACOSTUMBRARSE. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈10,6 s · DOLOR 6/6**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Pasa que te mandaron a convivir con eso, y vos te lo creíste. Y el resultado es pitido todo el día. A la mañana, antes que el despertador. A la noche, cuando apagás la luz. **Es así, de verdad.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala la línea roja, del sol a la luna. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈11,2 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Aunque te cuides, aunque duermas con la tele prendida, aunque hagas todo bien. Y mientras te lo creés, el pitido se instala: el cerebro se acostumbra a escucharlo, y cada mes cuesta más bajarlo." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala el sol y después la luna. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈10,5 s · SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "¿Cómo puede ser que haya gente con zumbido hace veinte años que hoy duerme de corrido, y vos sigas dando vueltas hasta las tres? **Es algo que casi nadie te explica. No lo tomes a la ligera.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala el muñeco acostado en la cama. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈10,5 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Eliminarlo no se puede, bajarlo sí. Y miles lo bajan con un gotero sublingual: Mentra. Más de 5.000 personas en Argentina ya lo usan para bajarlo. **Por eso te lo quiero contar.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala las cadenas cortadas en el piso y la flecha verde. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈10,5 s · OFERTA 1/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "No es solo la edad, no es tu cabeza, y acostumbrarte no es la única salida. Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala las cadenas cortadas, una por una. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · ≈11,2 s · OFERTA 2/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Tiene 60 días de garantía: si no notás que baja, te devuelven todo el dinero. Y hoy está dos por uno con envío gratis. El link está acá abajo. Dejá de creer mentiras y andá al problema real." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. Cámara estática. Señala la flecha verde que baja. No modificar pizarra. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

---

## R74 · c7 · 7 · de MenLab — "Por qué son tres meses" (testimonio mes a mes) · NIVEL PRODUCTO (avatar hombre 35-50, calvo con barba, encuadre fijo en su cuarto)

Referencia **t7** · HABLA. · **11 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t7.jpg`_ — t7 @ 3,0 s · persona habla a cámara · de pie · frente · mira a cámara · hombre (plano 3, 2,7-3,4 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (el a-roll recién entra a los 2,7 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t7-P01-FRASCO-MANOS.jpg`_ — **c7-P01-FRASCO-MANOS** · hook: manos con el frasco Mentra sobre mármol · t7 @ 1,33 s (0-2,67 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t7-endcard.jpg`_ — **c7-P49-ENDCARD** · endcard reciclada (link) · t7 @ 66,57 s (65,87-67,57 s)

### PROMPT DE IMAGEN (Nanobanana) — CUARTO

```
ugc, iphone shot. no handheld camera, no selfie shot. encuadre fijo. Hombre argentino 45 años, calvo, barba corta entrecana, remera verde oliva, sentado en su cuarto, estantería de madera y cortina blanca atrás; de frente, mira a cámara, tranquilo. Luz de día. Plano cercano. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — CUARTOFRASCO · derivada

```
Sobre «Cuarto»: frasco de gotero Mentra en mano izquierda, abajo del cuadro.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 11 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Cuarto | HOOK + DOLOR | **≈10,5 s** habla · 140 fonemas |
| 2 | Cuarto | DOLOR + SEMILLA DE CONSECUENCIA | **≈10,5 s** habla · 140 fonemas |
| 3 | Cuarto | PRODUCTO 1/7 | **≈10,5 s** habla · 140 fonemas |
| 4 | Cuarto | PRODUCTO 2/7 | **≈10,5 s** habla · 140 fonemas |
| 5 | Cuarto | PRODUCTO 3/7 | **≈10,5 s** habla · 140 fonemas |
| 6 | Cuarto | PRODUCTO 4/7 | **≈10,5 s** habla · 140 fonemas |
| 7 | Cuarto | PRODUCTO 5/7 | **≈10,5 s** habla · 140 fonemas |
| 8 | Cuarto | PRODUCTO 6/7 | **≈10,5 s** habla · 140 fonemas |
| 9 | Cuarto | PRODUCTO 7/7 | **≈10,6 s** habla · 141 fonemas |
| 10 | Cuarto | PRUEBA SOCIAL + OFERTA | **≈10,5 s** habla · 140 fonemas |
| 11 | Cuarto | OFERTA | **≈10,5 s** habla · 140 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈10,5 s · HOOK + DOLOR**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Me preguntan cuántos meses hay que tomar Mentra para bajar el pitido en el oído. Tres meses. Te explico por qué. Bueno, vamos por partes, porque esto está bueno. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈10,5 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Yo venía con el zumbido todo el día, durmiendo mal y de mal humor. Y lo fui dejando, y cuanto más lo dejaba, más se instalaba. Por eso te digo que no esperes. **Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈10,5 s · PRODUCTO 1/7**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Las primeras dos semanas ya se nota. Las gotas van debajo de la lengua, así entran directo a la sangre, y el ginkgo y la melisa empiezan a trabajar. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈10,5 s · PRODUCTO 2/7**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Te dormís más rápido y estás menos ansioso. Es como que el cuerpo se empieza a acomodar. El primer mes, la molestia afloja. **Esto lo tendría que saber todo el mundo. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈10,5 s · PRODUCTO 3/7**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Ahí se nota que los siete activos vienen trabajando juntos: el ginkgo, la melisa, la B6, la B9, la B12, la vitamina C y el selenio. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈10,5 s · PRODUCTO 4/7**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Yo me acuerdo que ahí empecé a dormir de corrido y a despertarme descansado de verdad. El segundo mes ya se nota afuera. **Y te lo digo con conocimiento de causa. Fijate bien en esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈10,5 s · PRODUCTO 5/7**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "O sea, lo que venía pasando adentro ahora lo ven los demás: volvés a seguir las charlas y estás de mejor humor. El tercer mes mi mujer me dijo "che, ¿qué estás haciendo distinto?". **Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈10,5 s · PRODUCTO 6/7**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y bueno, ahí te das cuenta que va en serio. El pitido pesa cada vez menos; apagás la luz y ya no es lo único que escuchás. Ojo, no se va del todo, eso no te lo promete nadie, pero baja. **Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈10,6 s · PRODUCTO 7/7**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Así que por eso digo tres meses: es el tiempo que tu cuerpo necesita para que el zumbido baje de verdad, no de mentira. Quince gotas a la mañana y quince a la noche, y listo. **Quedate con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈10,5 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y no soy el único: ya lo usan más de 5.000 personas en Argentina. Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈10,5 s · OFERTA**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Tiene 60 días de garantía, así que si no te baja te devuelven todo el dinero. Y hoy está dos por uno con envío gratis. Les dejo acá abajo el link donde yo lo conseguí. **Sin vueltas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. no handheld camera, no selfie shot. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 32

| plano | prompts |
|---|---|
| **c7-P01-FRASCO-MANOS** · hook: manos con el frasco Mentra sobre mármol · PRODUCT · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sosteniendo el frasco de gotero Mentra sobre una mesa de mármol blanco, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Luz de día. · **Veo:** Static camera. The hands turn the bottle slightly toward the lens, then set it down on the marble. No dialogue. · _t7 planos 1, 2 (de 0,0 a 2,67) · pantalla completa · VIDEO. En la ref son 2 planos de manos abriendo la caja y tocando el frasco sobre mármol blanco; acá un solo clip (misma escena). En edición: subtítulo estándar de la casa (la ref lo pone en caja blanca)._ |
| **c7-P06-CAMA-AGOBIADO** · hombre agobiado con la mano en la oreja, borde de la cama · ACTING · entra en [HOOK + DOLOR] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años sentado en el borde de la cama de un cuarto, de día, mano en la oreja, agobiado, no mira a cámara; camiseta gris, barba corta. Luz suave de ventana. no text. · **Veo:** Static camera. He presses his ear, rubs his eyes and sighs heavily. No dialogue. · _t7 plano 6 · 5,93-7,57 s · pantalla completa · VIDEO. En la ref: hombre de remera gris mirándose la panza, gesto de fastidio (filmado por otro, plano medio). Acá el síntoma que cuenta nuestra frase (zumbido, mal humor). Otra persona que el a-roll (no es el calvo)._ |
| **c7-P07-SUBLINGUAL-3D** · 3D: gotas absorbidas debajo de la lengua · 3D DIGITAL · entra en [PRODUCTO 1/7] | **Nanobanana:** Render 3d: corte transversal de la boca con la lengua; gotas doradas se absorben por los vasos debajo de la lengua, brillo cálido, fondo oscuro. no text. · **Veo:** Slow push-in. Golden drops are absorbed into the vessels under the tongue, soft glow pulsing. No dialogue. · _t7 plano 7 · 7,57-8,4 s · pantalla completa · VIDEO · o DEL BANCO sublingual/ (la frase dice «debajo de la lengua»: 3D sublingual sí o sí; la pipeta nunca entra a la boca). En la ref es un close-up de cuchara con té verde en polvo: la forma (close-up real, 0,8 s) se reemplaza por lo que dice nuestra frase._ |
| **c7-P08-SANGRE-3D** · 3D: partículas doradas entrando al flujo de sangre · 3D DIGITAL · entra en [PRODUCTO 1/7] | **Nanobanana:** Render 3d: interior de un vaso sanguíneo, glóbulos rojos fluyendo y partículas doradas que se mezclan con la sangre, fondo oscuro rojizo. no text. · **Veo:** Slow push-in. Red cells flow while golden particles blend into the bloodstream. No dialogue. · _t7 plano 8 · 8,4-9,4 s · pantalla completa · VIDEO. En la ref: naranjas cortadas (comida). Acá «así entran directo a la sangre»._ |
| **c7-P09-GINKGO-MELISA** · hojas reales de ginkgo y melisa · PRODUCT · entra en [PRODUCTO 1/7] | **Nanobanana:** ugc, iphone shot. Macro hojas reales de ginkgo en abanico y ramita de melisa sobre tabla de madera clara, luz natural de ventana, fondo desenfocado; nadie en cuadro. no text. · **Veo:** Macro static shot. A light breeze moves the leaves slightly. No dialogue. · _t7 planos 9, 10 (de 9,4 a 11,1) · pantalla completa · VIDEO · o DEL BANCO ingredientes/real/r20-ginkgo (el ginkgo nombrado va con planta REAL, nunca el 3D dorado). En la ref son 2 planos render 3d de AMPK; acá la frase nombra ginkgo y melisa._ |
| **c7-P11-CAPILARES-3D** · 3D: capilares del oído con flujo dorado que se acelera · 3D DIGITAL · entra en [PRODUCTO 1/7] | **Nanobanana:** Render 3d: capilares del oído interno, flujo de sangre dorada que se acelera entre paredes translúcidas, brillo cálido, fondo oscuro verdoso. no text. · **Veo:** Slow push-in. The golden blood flow pulses and speeds along the capillaries. No dialogue. · _t7 planos 11, 12 (de 11,1 a 12,63) · pantalla completa · VIDEO. Ráfaga render 3d de la ref (esferas amarillas) → «empiezan a trabajar»._ |
| **c7-P13-DORMIRSE** · hombre que se duerme rápido en la cama · ACTING · entra en [PRODUCTO 2/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años acostado de lado en la cama, ojos cerrándose, tranquilo, no mira a cámara; almohada blanca, de noche, velador cálido tenue que le ilumina la cara. no text. · **Veo:** Static camera. His breathing slows as his eyes close and his face relaxes. No dialogue. · _t7 plano 13 · 12,63-14,1 s · PIP (el que habla achicado sobre el b-roll de fondo; la composición la midió el análisis: confirmar con caja_sobre_aroll antes de editar) · VIDEO. En la ref: hombre trotando en cinta. Acá «te dormís más rápido»._ |
| **c7-P14-TAZA-TE** · manos relajadas con una taza de té · ACTING · entra en [PRODUCTO 2/7] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sentado sosteniendo una taza de té humeante sobre una mesa de madera; no mira a cámara, sólo las manos en cuadro. Luz de día. no text. · **Veo:** Static camera. Steam rises as the hands relax around the cup. No dialogue. · _t7 plano 14 · 14,1-15,5 s · pantalla completa · VIDEO. En la ref: manos abrochando el cinturón (close-up manos). Acá «menos ansioso»._ |
| **c7-P16-OIDO-CALMA-3D** · 3D: oído con ondas rojas que pasan a azul calmo · 3D DIGITAL · entra en [PRODUCTO 2/7] | **Nanobanana:** Render 3d: oído humano translúcido con ondas rojas de molestia que se apagan y pasan a azul calmo, fondo negro. no text. · **Veo:** Slow push-in. The red waves fade and turn into a calm blue glow. No dialogue. · _t7 plano 16 · 17,03-18,83 s · pantalla completa · VIDEO. En la ref: render 3d de cuerpo humano con nervios fucsia y naranja sobre negro. Acá «el primer mes, la molestia afloja»._ |
| **c7-P18-NUECES-SEMILLAS** · nueces de Brasil y semillas sobre pizarra · PRODUCT · entra en [PRODUCTO 3/7] | **Nanobanana:** ugc, iphone shot. Close-up nueces de Brasil y semillas de girasol en un plato negro sobre una tabla de piedra oscura, fondo desenfocado, luz cálida de día. no text. · **Veo:** Macro static shot. Light shifts slowly across the seeds. No dialogue. · _t7 plano 18 · 19,97-20,4 s · pantalla completa · VIDEO. En la ref: semillas de calabaza y ostras sobre pizarra oscura con subtítulo en caja blanca. Acá activos (selenio, B6)._ |
| **c7-P19-NARANJA-ESPINACA** · naranja cortada y espinaca en un bol · PRODUCT · entra en [PRODUCTO 3/7] | **Nanobanana:** ugc, iphone shot. Close-up naranja cortada y hojas de espinaca en un bol blanco, luz de día, fondo claro; nadie en cuadro. no text. · **Veo:** Macro static shot. A droplet slides down the orange slice. No dialogue. · _t7 plano 19 · 20,4-20,97 s · pantalla completa · VIDEO. En la ref: espinaca y almendras en bol blanco. Acá activos (vitamina C, B9)._ |
| **c7-P20-ACTIVOS-3D** · 3D: siete moléculas doradas conectadas en red · 3D DIGITAL · entra en [PRODUCTO 3/7] | **Nanobanana:** Render 3d: siete moléculas doradas brillantes que se conectan entre sí en una red, glóbulos rojos desenfocados al fondo, ámbar oscuro. no text. · **Veo:** Slow push-in. The golden molecules link up one by one into a glowing network. No dialogue. · _t7 planos 20, 21 (de 20,97 a 23,23) · pantalla completa · VIDEO. En la ref: moléculas doradas sobre fondo rojo (testosterona). Acá «los siete activos trabajando juntos»._ |
| **c7-P23-DORMIDO** · hombre dormido de lado, plano medio · ACTING · entra en [PRODUCTO 4/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años dormido de lado en su cama, sereno, no mira a cámara, plano medio; sábanas claras, luz suave de mañana por la persiana. no text. · **Veo:** Static camera. He breathes slowly, deeply asleep, light creeping across the sheets. No dialogue. · _t7 plano 23 · 26,2-27,43 s · pantalla completa · VIDEO. En la ref: hombre de remera verde ajustándose el pantalón (panza que se achica). Acá «dormir de corrido»._ |
| **c7-P24-CAMINA-DESCANSADO** · hombre camina hacia cámara descansado · ACTING · entra en [PRODUCTO 4/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años caminando hacia cámara por el pasillo luminoso de su casa, sonriente, descansado, no mira a cámara; remera gris, campera verde abierta. Luz de día. no text. · **Veo:** Static camera. He walks toward the lens with a relaxed smile, getting closer. No dialogue. · _t7 plano 24 · 27,43-28,5 s · pantalla completa · VIDEO (la ref ya era render IA en video: camina hacia cámara; adentro de una casa en vez del parque, regla puertas adentro). Acá «despertarme descansado»._ |
| **c7-P25-ACOSTADO-SERENO** · primer plano acostado, sereno, mira al techo · ACTING · entra en [PRODUCTO 4/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Primer plano hombre argentino 45 años acostado de espaldas sobre almohada blanca, mira al techo, sereno, aliviado, no mira a cámara; luz cálida de mañana. no text. · **Veo:** Static camera. He opens his eyes slowly and a faint smile appears. No dialogue. · _t7 plano 25 · 28,5-29,67 s · pantalla completa · VIDEO. En la ref: primer plano de hombre acostado sonriendo (igual forma). Acá «dormir de corrido»._ |
| **c7-P26-DESPEREZARSE** · hombre desperezándose junto a la cama · ACTING · entra en [PRODUCTO 4/7] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años de pie junto a la cama, brazos arriba desperezándose, sonriente, no mira a cámara; remera gris, pijama a cuadros, ventana con cortinas, luz de mañana. no text. · **Veo:** Static camera. He stretches his arms up, sighs and smiles, rested. No dialogue. · _t7 plano 26 · 29,67-32,63 s · pantalla completa · VIDEO. Igual forma que la ref (desperezándose, 3 s). Acá «despertarme descansado de verdad»._ |
| **c7-P29-ESPEJO-CANSADO** · sobre el hombro, hombre cansado frente al espejo · ACTING · entra en [PRODUCTO 5/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Over the shoulder shot, hombre argentino 45 años de pie ante el espejo del baño, de perfil, no mira a cámara, cansado; remera azul oscuro. Luz tenue de día. no text. · **Veo:** Handheld POV. Over his shoulder, he exhales and lowers his gaze at his reflection. No dialogue. · _t7 plano 29 · 34,13-35,7 s · pantalla completa · VIDEO (foto/video dudoso en el análisis: se genera VIDEO; si en edición queda foto con zoom, igual sirve). En la ref: POV sobre el hombro de hombre gordo mirándose en el espejo, tono azul triste. Acá «lo que venía pasando adentro»._ |
| **c7-P30-COCINA-CHARLA** · sobre el hombro, hombre riendo con una mujer en la cocina · ACTING · entra en [PRODUCTO 5/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Over the shoulder shot, hombre argentino 45 años de pie en la cocina conversando con una mujer, de perfil, sonriente, no mira a cámara; luz de día. no text. · **Veo:** Static camera. He laughs and nods while the woman speaks, following the chat. No dialogue. · _t7 plano 30 · 35,7-36,57 s · PIP (b-roll de fondo con el que habla achicado; confirmar con caja_sobre_aroll) · VIDEO. En la ref: sobre el hombro, hombre sonriente en espejo con luz cálida. Acá «ahora lo ven los demás»._ |
| **c7-P31-LIVING-AMIGOS** · hombre riendo con amigos en el living · ACTING · entra en [PRODUCTO 5/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años sentado en un sillón del living con dos amigos, escucha atento y se ríe, no mira a cámara, sonriente; luz de día. no text. · **Veo:** Static camera. He listens, laughs and answers his friend easily. No dialogue. · _t7 plano 31 · 36,57-37,9 s · pantalla completa · VIDEO. En la ref: hombre de remera blanca sonriendo con el cinturón. Acá «volvés a seguir las charlas»._ |
| **c7-P32-ROSTRO-RELAJADO** · primer plano de rostro sonriente y relajado · ACTING · entra en [PRODUCTO 5/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Primer plano rostro de hombre argentino 45 años, sentado, barba corta, sonriente y relajado, no mira a cámara; fondo de living desenfocado, luz de día. no text. · **Veo:** Static camera. His face relaxes into a gentle, easy smile. No dialogue. · _t7 plano 32 · 37,9-39,9 s · pantalla completa · VIDEO. Igual forma que la ref (extreme close-up de rostro). Acá «estás de mejor humor»._ |
| **c7-P33-ESPEJO-SELFIE** · selfie en espejo del hombre del a-roll · SELFIE · entra en [PRODUCTO 5/7] | **Nanobanana:** ugc, iphone shot. selfie mirror shot. Hombre argentino 40 años calvo con barba, de pie en su cuarto frente al espejo, camiseta gris, celular en la mano, sonríe, no mira a cámara; piso de parqué. no text. · **Veo:** Static camera. He lowers the phone slightly, smiles at his reflection and nods. No dialogue. · _t7 plano 33 · 39,9-41,83 s · pantalla completa · VIDEO. = MISMO HOMBRE DEL A-ROLL (calvo con barba); en la ref cambia de cuarto y de ropa en este plano (selfie en espejo, de pie, parqué). Edición: cartel/cita «¿che, qué estás haciendo distinto?» según la ref._ |
| **c7-P37-LIVING-ALIVIADO** · hombre sentado en el living, aliviado · ACTING · entra en [PRODUCTO 6/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años sentado en un sillón del living, mano cerca de la oreja, tranquilo, aliviado, no mira a cámara, plano medio; luz suave de día. no text. · **Veo:** Static camera. He lowers his hand from his ear, breathes out and relaxes his shoulders. No dialogue. · _t7 plano 37 · 45,9-47,33 s · pantalla completa · VIDEO. En la ref: hombre de pie en gimnasio sonriendo, plano medio. Acá «el pitido pesa cada vez menos»._ |
| **c7-P38-APAGA-VELADOR** · hombre apaga el velador en su cuarto · ACTING · entra en [PRODUCTO 6/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años de pie en su cuarto de noche, persianas bajas, apaga el velador de la mesa de luz, entra la luz tenue del pasillo, tranquilo, no mira a cámara; remera blanca. no text. · **Veo:** Static camera. He switches off the bedside lamp and the room dims softly. No dialogue. · _t7 plano 38 · 47,33-49,23 s · pantalla completa · VIDEO (la ref era render IA en video, cámara que sigue al personaje). Acá «apagás la luz y ya no es lo único que escuchás»._ |
| **c7-P39-ONDA-BAJA-3D** · 3D: onda roja que baja a una línea fina · 3D DIGITAL · entra en [PRODUCTO 6/7] | **Nanobanana:** Render 3d: onda sonora roja que baja de altura hasta una línea fina sobre fondo negro, con un halo azul calmo alrededor. no text. · **Veo:** Slow push-in. The red sound wave shrinks into a thin line while the blue halo grows calm. No dialogue. · _t7 plano 39 · 49,23-51,5 s · pantalla completa · VIDEO. En la ref: sobre el hombro, hombre mirándose en espejo de gimnasio. Acá «no se va del todo, pero baja» (se reemplaza por render 3d: la frase es del mecanismo)._ |
| **c7-P42-VENTANA-SERENO** · hombre sereno junto a la ventana del living · ACTING · entra en [PRODUCTO 7/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años de pie junto a la ventana de su living, mira hacia afuera, sereno, no mira a cámara; remera azul, luz de día. no text. · **Veo:** Static camera. He gazes outside, takes a calm breath and nods slowly. No dialogue. · _t7 plano 42 · 54,57-56,17 s · pantalla completa · VIDEO. En la ref: torso de camisa celeste ajustándose el cinturón. Acá «es el tiempo que tu cuerpo necesita»._ |
| **c7-P43-OJOS-CERRADOS** · insert: hombre con los ojos cerrados en silencio · ACTING · entra en [PRODUCTO 7/7] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años sentado en el sillón, ojos cerrados y leve sonrisa, en silencio, tranquilo, no mira a cámara, plano cercano hombros para arriba; luz cálida de día. no text. · **Veo:** Static camera. He sits with closed eyes, a slow breath and a faint smile of calm. No dialogue. · _t7 plano 43 · 56,17-58,27 s · INSERT arriba (recuadro sobre el que habla, centrado arriba de la cabeza, sin tapar subs ni cara) · VIDEO. En la ref: hombre caminando en la playa, imagen en recuadro. Acá «para que el zumbido baje de verdad»._ |
| **c7-P44-FRASCO-CERRADO** · manos con el frasco Mentra cerrado sobre madera · PRODUCT · entra en [PRODUCTO 7/7] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sosteniendo el frasco de gotero Mentra cerrado sobre una mesa de madera clara, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro; camisa verde clara desenfocada. · **Veo:** Static camera. The hands tilt the bottle gently toward the lens. No dialogue. · _t7 plano 44 · 58,27-58,9 s · pantalla completa · VIDEO. Igual forma que la ref (manos con el producto sobre mesa de madera). Acá «quince gotas a la mañana»._ |
| **c7-P45-DESENROSCA-TAPA** · manos desenroscan la tapa del frasco, gotero con líquido rosa · PRODUCT · entra en [PRODUCTO 7/7] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre desenroscando la tapa del frasco de gotero Mentra sobre una mesa de madera, el frasco llena medio cuadro; el gotero sale con líquido rosa; no mira a cámara, sólo las manos. · **Veo:** Static camera. The hands unscrew the cap and lift the dropper, pink liquid visible. No dialogue. · _t7 plano 45 · 58,9-60,33 s · pantalla completa · VIDEO. En la ref: manos abren el frasco de cápsulas. Acá «y quince a la noche, y listo». Gotero afuera = líquido rosa; no se lleva a la boca._ |
| **c7-P46-BOLSA-KRAFT** · manos sacan el frasco de una bolsa de papel · PRODUCT · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sacando el frasco de gotero Mentra de una bolsa de papel kraft sobre una mesa gris claro, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. · **Veo:** Static camera. The hands pull the bottle out of the paper bag and hold it up. No dialogue. · _t7 plano 46 · 60,33-61,73 s · pantalla completa · VIDEO. En la ref: manos abren la caja sobre fondo gris. Acá «60 días de garantía». En edición: cartel «60 DÍAS DE GARANTÍA» según estilo de la ref._ |
| **c7-P47-FRASCO-GIRA** · manos giran el frasco Mentra, llena el cuadro · PRODUCT · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre de pie girando el frasco de gotero Mentra entre ambas manos, el frasco llena el cuadro; no mira a cámara, sólo las manos en cuadro; fondo gris claro desenfocado. Luz de día. · **Veo:** Static camera. The hands slowly rotate the bottle in front of the lens. No dialogue. · _t7 plano 47 · 61,73-63,7 s · pantalla completa · VIDEO. Igual forma que la ref (manos girando el frasco sobre fondo gris). Acá «te devuelven todo el dinero»._ |
| **c7-P48-DOS-FRASCOS** · dos frascos Mentra en la mesada, hombre desenfocado detrás · PRODUCT · entra en [OFERTA] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Close-up de dos frascos de gotero Mentra sobre una mesada blanca; detrás, desenfocado, un hombre argentino 45 años de camisa gris, tranquilo, extiende la mano, no mira a cámara; cocina luminosa, de día. · **Veo:** Static camera. The man in the background reaches out toward the two bottles. No dialogue. · _t7 plano 48 · 63,7-65,87 s · pantalla completa · VIDEO. Igual forma que la ref (producto adelante, hombre desenfocado extendiendo la mano). Acá «dos por uno con envío gratis»._ |
| **c7-P49-ENDCARD** · endcard reciclada (link) · PRODUCT · entra en [OFERTA] | **Nanobanana:** ENDCARD RECICLADA (no se genera) · **Veo:** — **IMAGEN fija**, no se anima · _t7 planos 49, 50 (de 65,87 a 67,57) · pantalla completa · VIDEO. En la ref es captura de la web scrolleando con el link («menlabargentina.com») en caja negra grande; foto/video dudoso del plano 50 resuelto como VIDEO (scroll). Acá: placa Mentra reciclada (R68/ad7/animar_endcard_* o R68/ad4/Placa_publicitaria_*); cartel del link en edición según el estilo de la ref._ |

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **c7-P34-FRASCO-EN-MANO** · frasco Mentra en la mano, torso al fondo · PRODUCT · entra en [PRODUCTO 5/7] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` (6.0 s) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina · _t7 plano 34 · 41,83-43,63 s · pantalla completa · VIDEO. En la ref: close-up de torso en movimiento. Acá «ahí te das cuenta que va en serio» con el producto._ |

---

## ESTADO DE LOS CONTROLES

### qa_reno (10-10): TANDA OK — los 5 controles en verde

- **R74 · 10 s** — re-partida por `scripts/guion/reclip.py`: el texto es el del docx (comparado palabra por palabra contra el guión de 8 s), imágenes y b-roll reasignados al bloque donde arranca cada uno.
- Declarado (texto del cliente): léxico, listas de activos y marcadores «___», igual que en el doc de 8 s.
- c6 pizarra: con 13 bloques, «Mentiras 5» queda como paso intermedio (se genera para derivar la 6, que ya trae la cruz de TU CABEZA).

