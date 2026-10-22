# MENTRA — R74 · doc de producción

Las **7 piezas** de R74 (renovada H16, t1–t7): winners de OTRAS marcas (Forte Max, MenLab) replicados plano a plano con el **texto del cliente verbatim**.

> Gemelo del PDF `MENTRA-R74-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — De cada referencia: el orden de los planos, su estilo (selfie, entrevista, render 3d, pizarra, ráfagas), encuadre y ritmo. El CONTENIDO de cada plano es lo que dice nuestro guión ahí (las refs venden otra cosa); su producto pasa a **frasco de gotero Mentra**.

**Voz** — c1 es **dualcast con los dos en cuadro**: el médico 58 y la entrevistadora ~28 sentados juntos, cada bloque dice quién habla. c2, c3, c5 y c7 HABLAN a cámara. c4 y c6 son **voz en off**: igual se generan en bloques de 8 s con un avatar («Narrador», «Profesor») y en edición se usa sólo su audio sobre el b-roll.

**Objeto en mano** — c1 el médico con el frasco desde «Mentra.» · c2 el hombre con el frasco todo el video · c3 paquete → caja → frasco (unboxing) · c7 con el frasco desde PRODUCTO 1/8.

**Endcard** — Siempre RECICLADA (placa Mentra ya hecha): no se genera.

## LAS 7 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| R74 · c1 | t1 | médico 55-60 y entrevistadora ~28 sentados juntos en el consultorio, LOS DOS EN CUADRO, ella con micrófono; 3 render 3D + 3 selfies cortas con el frasco; carteles de puntaje | 22 bloques + 6 clips |
| R74 · c2 | t2 | hombre ~48 en selfie sentado en un living luminoso, HABLA + b-rolls cortos | 11 bloques + 6 clips |
| R74 · c3 | t3 | mujer ~42 sentada, unboxing del gotero que le compró al marido, HABLA + b-rolls | 10 bloques + 5 clips |
| R74 · c4 | t4 | voz en off sobre renders 3D + sticker de comentario + placas SEMANA/MES | 18 bloques + 46 clips |
| R74 · c5 | t5 | mujer ~33 en selfie frente a la ventana, advertencia irónica, ráfagas de b-roll del marido | 14 bloques + 41 clips |
| R74 · c6 | t6 | pizarra blanca: manos que dibujan con marcador, voz en off | 16 bloques + 52 clips |
| R74 · c7 | t7 | hombre calvo con barba en selfie en su cuarto, testimonio mes a mes + b-rolls | 15 bloques + 33 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz — **salvo c1: bloques de 11 s** (14 bloques, cada uno termina en punto). El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## R74 · c1 · 1 · de Forte Max — Un médico puntúa del 1 al 10 lo que se toma para el pitido · NIVEL SOLUCIÓN (avatar médico hombre 50-60 + entrevistadora joven)

Referencia **t1** · DUALCAST (los dos hablan en cuadro). · **14 CLIPS**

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

### ÍNDICE DE BLOQUES DE GUIÓN · 14 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Entrevista | HOOK | **≈11,7 s** habla · 155 fonemas |
| 2 | Entrevista | HOOK + DOLOR | **≈11,6 s** habla · 154 fonemas |
| 3 | Entrevista | DOLOR 1/3 | **≈11,6 s** habla · 154 fonemas |
| 4 | Entrevista | DOLOR 2/3 | **≈11,6 s** habla · 154 fonemas |
| 5 | Entrevista | DOLOR 3/3 | **≈11,7 s** habla · 155 fonemas |
| 6 | Entrevista | DOLOR + SEMILLA DE CONSECUENCIA | **≈11,0 s** habla · 146 fonemas |
| 7 | Entrevista | DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO | **≈11,6 s** habla · 154 fonemas |
| 8 | Entrevista | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈11,7 s** habla · 155 fonemas |
| 9 | Entrevista | PRODUCTO 1/3 | **≈11,7 s** habla · 156 fonemas |
| 10 | Entrevista | PRODUCTO 2/3 | **≈12,3 s** habla · 163 fonemas |
| 11 | Entrevista | PRODUCTO 3/3 | **≈11,6 s** habla · 154 fonemas |
| 12 | Entrevista | PRODUCTO + PRUEBA SOCIAL | **≈12,2 s** habla · 162 fonemas |
| 13 | Entrevista | PRODUCTO + PRUEBA SOCIAL + OFERTA | **≈11,8 s** habla · 157 fonemas |
| 14 | Entrevista | OFERTA | **≈12,1 s** habla · 161 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈11,7 s · HOOK**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: mujer argentina de 28 años(perfect lipsync) DICE: "Doctor, ¿qué es mejor para el que tiene el pitido en el oído? ¿Los audífonos de ruido blanco o alguna pastilla de internet?" hombre argentino de 58 años(perfect lipsync): "Ninguno. De todo lo que se vende hoy, una sola cosa se lleva un diez. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 28 TALKING just desde 'Doctor, ¿qué' hasta 'internet?'. MALE 58 TALKING just desde 'Ninguno. De' hasta 'diez.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈11,6 s · HOOK + DOLOR**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Las otras son una porquería. Te las puntúo de una en una así entendés." mujer argentina de 28 años(perfect lipsync): "Doctor, le nombro lo que toma la gente con zumbido en el oído para que se le baje, y usted lo puntúa del uno al diez. **Quedate con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Las otras' hasta 'entendés.'. FEMALE 28 TALKING just desde 'Doctor, le' hasta 'diez.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈11,6 s · DOLOR 1/3**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Te adelanto que casi todos se llevan un aplazo." mujer argentina de 28 años(perfect lipsync): "Ok, empecemos. ¿Los audífonos de ruido blanco?" hombre argentino de 58 años(perfect lipsync): "Un dos. Te tapan el pitido un rato, sí, pero es un parche, no arreglan nada de fondo. **Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Te adelanto' hasta 'aplazo.'. FEMALE 28 TALKING just desde 'Ok, empecemos.' hasta 'blanco?'. MALE 58 TALKING just desde 'Un dos.' hasta 'fondo.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈11,6 s · DOLOR 2/3**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Te los sacás para dormir y el zumbido sigue ahí, igual que antes. Nunca van a la causa." mujer argentina de 28 años(perfect lipsync): "¿La cápsula de ginkgo de la farmacia?" hombre argentino de 58 años(perfect lipsync): "Un uno. Es un solo activo, solito, en una cápsula. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Te los' hasta 'causa.'. FEMALE 28 TALKING just desde '¿La cápsula' hasta 'farmacia?'. MALE 58 TALKING just desde 'Un uno.' hasta 'cápsula.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈11,7 s · DOLOR 3/3**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Lo único que vas a notar es que gastaste plata. Para el pitido, para dormir o para la ansiedad, no te mueve la aguja." mujer argentina de 28 años(perfect lipsync): "¿Y esos complejos de dos o tres vitaminas que dicen ser para el oído? **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Lo único' hasta 'aguja.'. FEMALE 28 TALKING just desde '¿Y esos' hasta 'oído?'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈11,0 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Un cuatro, siendo generoso. Queda lindo poner "para el oído" en la etiqueta, pero con dos o tres activos cubrís un frente y dejás los otros sin tocar. Muchas promesas, poca cobertura. **Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈11,6 s · DOLOR + SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: mujer argentina de 28 años(perfect lipsync): "¿Y qué pasa si uno sigue probando así, de a una cosa?" hombre argentino de 58 años(perfect lipsync): "Que mientras tanto el pitido se instala. El cerebro se acostumbra a escucharlo, y cada mes que pasa cuesta más bajarlo. Por eso no da lo mismo esperar." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 28 TALKING just desde '¿Y qué' hasta 'cosa?'. MALE 58 TALKING just desde 'Que mientras' hasta 'esperar.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈11,7 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: mujer argentina de 28 años(perfect lipsync): "¿Y entonces qué sirve, doctor?" hombre argentino de 58 años(perfect lipsync): "Primero entendé de dónde viene. El pitido en el oído casi siempre nace en la poca sangre que le llega al oído. Con los años, con el estrés y con el mal dormir, ese riego baja." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 28 TALKING just desde '¿Y entonces' hasta 'doctor?'. MALE 58 TALKING just desde 'Primero entendé' hasta 'baja.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈11,7 s · PRODUCTO 1/3**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: hombre argentino de 58 años(perfect lipsync): "Y si la sangre no llega bien, el oído se queja con ese zumbido. Ahí está la causa, y ahí hay que apuntar." mujer argentina de 28 años(perfect lipsync): "¿Y con qué se apunta ahí?" hombre argentino de 58 años(perfect lipsync): "Con varios activos juntos, y cada uno hace lo suyo. El ginkgo mejora el riego del oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. MALE 58 TALKING just desde 'Y si' hasta 'apuntar.'. FEMALE 28 TALKING just desde '¿Y con' hasta 'ahí?'. MALE 58 TALKING just desde 'Con varios' hasta 'oído.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈12,3 s · PRODUCTO 2/3**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "La melisa te baja la ansiedad, para que el pitido no te domine la cabeza y puedas dormir. La B6, la B9 y la B12 acompañan a los nervios, y la vitamina C con el selenio cuidan como antioxidantes." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈11,6 s · PRODUCTO 3/3 · imagen: EntrevistaFrasco**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: mujer argentina de 28 años(perfect lipsync): "¿Y hay algo que junte todo eso bien hecho?" hombre argentino de 58 años(perfect lipsync): "Sí, y es al único que le pongo un diez de diez. Mentra. Porque junta los siete activos en un gotero que va debajo de la lengua, así entra directo a la sangre. **De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 28 TALKING just desde '¿Y hay' hasta 'hecho?'. MALE 58 TALKING just desde 'Sí, y' hasta 'sangre.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈12,2 s · PRODUCTO + PRUEBA SOCIAL · imagen: EntrevistaFrasco**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "No dos o tres para decorar la etiqueta: los que hacen falta para que el zumbido afloje. Ojo, no te lo elimina, eso no lo puede hacer nadie. Te lo baja. Quince gotas a la mañana y quince a la noche. Diez de diez, sin dudarlo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · ≈11,8 s · PRODUCTO + PRUEBA SOCIAL + OFERTA · imagen: EntrevistaFrasco**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Y fijate que más de 5.000 personas en Argentina ya lo usan para bajarlo. Tienen muchísimas reseñas en su página. Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**14 · ≈12,1 s · OFERTA · imagen: EntrevistaFrasco**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Así que para todo el que esté escuchando: en el link de acá abajo hoy está dos por uno con envío gratis a todo el país, y tiene 60 días de garantía. Si no notás que el zumbido baja, te devuelven todo el dinero." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 4

| plano | prompts |
|---|---|
| **c1-P06-VASO-3D** · render 3d: vaso sanguíneo del oído con poca sangre · 3D DIGITAL · entra en [PRODUCTO 1/3] | **Nanobanana:** Render 3d ultrarrealista: interior de un vaso sanguíneo del oído con pocos glóbulos rojos que pasan lentos, paredes rosadas, luz tenue. no text. · **Veo:** Slow push-in. A few red blood cells drift slowly through the narrow vessel. No dialogue. · _t1 plano 6 · 75,2-76,9 s · pantalla completa · VIDEO. Frase: «ese riego baja… si la sangre no llega bien»._ |
| **c1-P08-ESFERAS-3D** · render 3d: esferas de colores con estelas de luz · 3D DIGITAL · entra en [PRODUCTO 1/3] | **Nanobanana:** Render 3d: cuatro esferas luminosas de colores (azul, violeta, dorado, celeste) flotando con estelas de luz curvas sobre fondo oscuro. no text. · **Veo:** Slow push-in. The glowing spheres drift while light trails curve around them. No dialogue. · _t1 plano 8 · 86,8-89,8 s · pantalla completa · VIDEO. Frase: «Con varios activos juntos, y cada uno hace lo suyo»._ |
| **c1-P09-NUCLEO-DORADO-3D** · render 3d: siete esferas de luz convergen en un núcleo dorado · 3D GOLDEN · entra en [PRODUCTO 3/3] | **Nanobanana:** Render 3d: siete esferas de luz convergen en un núcleo cristalino dorado con anillos concéntricos luminosos, partículas azules y violetas, fondo oscuro. no text. · **Veo:** Slow push-in. Seven light spheres converge into the golden crystal core while the rings pulse outward. No dialogue. · _t1 plano 9 · 89,8-92,6 s · pantalla completa · VIDEO. Frase: «junta los siete activos en un gotero». Para «debajo de la lengua» puede ir además el 3D sublingual del banco (sublingual/)._ |
| **c1-P13-HOMBRE-FRASCO-COCINA** · selfie de hombre de barba con el frasco, ojos cerrados · SELFIE · entra en [PRODUCTO + PRUEBA SOCIAL + OFERTA] | **Nanobanana:** ugc, iphone shot. Selfie: hombre argentino 50 años, pelo despeinado, barba corta, sentado en una cocina, sostiene el frasco de gotero Mentra a la altura del pecho, ojos cerrados, no mira a cámara, sereno. · **Veo:** Static camera. He lifts the dropper bottle slightly, eyes closed, calm. No dialogue. · _t1 plano 13 · 132,4-133,3 s · pantalla completa · VIDEO. Frase: «ya lo usan». Cocina con heladera al fondo._ |

### B-ROLL DEL BANCO (no se genera) · 2

| plano | clip del banco |
|---|---|
| **c1-P12-HOMBRE-FRASCO-VENTANA** · selfie de hombre canoso con lentes y el frasco Mentra · SELFIE · entra en [PRODUCTO + PRUEBA SOCIAL + OFERTA] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_man-lifts-dropper-bottle.mp4` (6.0 s) — un hombre mayor con anteojos sonríe a la cámara mientras acerca un frasco de Mentra Labs hacia el lente en un interior. · _t1 plano 12 · 131,4-132,4 s · pantalla completa · VIDEO (persona de otra edad que el médico: no es el médico). Frase: «más de 5.000 personas en Argentina»._ |
| **c1-P14-HOMBRE-FRASCO-LADRILLO** · selfie de hombre de camisa azul, el frasco tapa media cara · SELFIE · entra en [PRODUCTO + PRUEBA SOCIAL + OFERTA] | **DEL BANCO (no se genera):** `frasco/real/r68-ad3_man-smiling-holding-bottle.mp4` (6.0 s) — Un hombre con camisa azul sonríe y muestra un frasco de Mentra Labs a la cámara en una oficina luminosa. · _t1 plano 14 · 133,3-134,0 s · pantalla completa · VIDEO. Frase: «para bajar el zumbido». En la ref es un patio con ladrillo: acá puertas adentro._ |

---

## R74 · c2 · 2 · de Forte Max — "No compres Mentra si…" (psicología inversa) · NIVEL PRODUCTO (avatar hombre 45-55, living luminoso)

Referencia **t2** · HABLA. · **11 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t2.jpg`_ — t2 @ 2,6 s · persona habla a cámara · sentado · frente · mira a cámara · hombre (plano 1, 0,0-5,2 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — LIVINGFRASCO

```
ugc, iphone selfie shot. Hombre argentino 48 años, canoso, barba corta canosa, remera gris, sentado en un living con estantería blanca; frasco de gotero Mentra en mano izquierda; de frente, mira a cámara, serio. Luz de día. Plano cercano.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 11 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | LivingFrasco | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | LivingFrasco | DOLOR 1/3 | **≈8,7 s** habla · 116 fonemas |
| 3 | LivingFrasco | DOLOR 2/3 | **≈8,4 s** habla · 112 fonemas |
| 4 | LivingFrasco | DOLOR 3/3 | **≈7,5 s** habla · 100 fonemas |
| 5 | LivingFrasco | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 6 | LivingFrasco | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | LivingFrasco | PRODUCTO 2/2 | **≈8,4 s** habla · 112 fonemas |
| 8 | LivingFrasco | PRODUCTO + PRUEBA SOCIAL | **≈8,6 s** habla · 114 fonemas |
| 9 | LivingFrasco | OFERTA 1/3 | **≈8,4 s** habla · 112 fonemas |
| 10 | LivingFrasco | OFERTA 2/3 | **≈8,4 s** habla · 112 fonemas |
| 11 | LivingFrasco | OFERTA 3/3 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "No compres Mentra si no querés volver a dormir tranquilo como antes del pitido en el oído. **Esto lo tendría que saber todo el mundo. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,7 s · DOLOR 1/3**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "Te lo digo derecho: no compres Mentra si estás bien así. No lo compres si te gusta hacerte el que escucha en las charlas para que nadie se dé cuenta. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/3**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "No lo compres si estás cómodo durmiendo con la tele prendida para tapar el zumbido y levantándote cansado. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈7,5 s · DOLOR 3/3**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "No lo compres si ya te resignaste a que te dijeron "acostumbrate" y no querés volver atrás. **Es una de esas cosas que conviene saber. Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "Total, ya sabés cómo sigue: el cerebro se acostumbra a escucharlo, y cada año cuesta un poco más bajarlo. **Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 1/2**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "Ahora, si algo de todo eso te movió, entonces sí es para vos. Porque Mentra junta siete activos en un gotero que va debajo de la lengua. **Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 2/2**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "El ginkgo para el riego del oído, la melisa para la ansiedad y el descanso, y cinco más que no me da el tiempo de nombrarte. **Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,6 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "Quince gotas a la mañana y quince a la noche. Más de 5.000 personas en Argentina decidieron que no se querían resignar, y hoy lo usan para bajarlo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 1/3**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "Si no hacés nada, mañana te levantás con el mismo pitido. **Es algo que casi nadie te explica. Eso es lo que quiero que entiendas. Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,4 s · OFERTA 2/3**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "Hoy está dos por uno con envío gratis, y tenés 60 días de garantía: si no notás que baja, te devuelven todo el dinero. **No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈8,4 s · OFERTA 3/3**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "El link a la página oficial está acá abajo. **Y esto le pasa a muchísima gente. Lo digo con total tranquilidad. Y nadie te lo dice así de claro. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 5

| plano | prompts |
|---|---|
| **c2-P03-TELE-PRENDIDA** · hombre de pie en el dormitorio con la tele prendida · ACTING · entra en [DOLOR 2/3] · **= MISMO HOMBRE DEL A-ROLL («Livingfrasco»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 48 años de pie en un dormitorio de día, plano entero, tele encendida de fondo, control remoto en la mano; no mira a cámara, agotado. Remera azul. no text. · **Veo:** Static camera. He stands staring at the lit TV, then lowers the remote with a tired sigh. No dialogue. · _t2 plano 3 · 12,8-14,7 s · pantalla completa · VIDEO. = MISMO HOMBRE DEL A-ROLL (otro cuarto, otra ropa: remera azul; el a-roll lleva remera gris). En la ref es el mismo actor corriendo, plano entero de frente; acá no corre: tele prendida para tapar el zumbido._ |
| **c2-P04-CANSADO-CAMA** · primer plano del hombre cansado al borde de la cama · ACTING · entra en [DOLOR 2/3] · **= MISMO HOMBRE DEL A-ROLL («Livingfrasco»)** | **Nanobanana:** ugc, iphone shot. Primer plano de hombre argentino 48 años sentado al borde de la cama de día, se frota los ojos, no mira a cámara, cansado. Remera azul, luz de ventana. no text. · **Veo:** Static camera. He rubs his eyes and exhales, shoulders heavy, morning light on his face. No dialogue. · _t2 plano 4 · 14,7-15,9 s · pantalla completa · VIDEO. = MISMO HOMBRE DEL A-ROLL (misma ropa que el P03, otra que el a-roll). En la ref es primer plano del mismo actor con gesto de molestia; acá: cansancio al levantarse._ |
| **c2-P06-RESIGNADO-SILLON** · hombre mayor resignado en un sillón · ACTING · entra en [DOLOR 3/3] | **Nanobanana:** ugc, iphone shot. Hombre argentino 62 años sentado en un sillón gris de living, manos sobre las rodillas, mira a cámara, resignado. Cárdigan azul sobre remera blanca, pared gris. no text. · **Veo:** Static camera. He stays still, looks down at his hands and back to the lens with a resigned sigh. No dialogue. · _t2 plano 6 · 20,1-22,1 s · insert (según análisis; el cuadro extraído se ve lleno: confirmar con caja_sobre_aroll) · en la ref es FOTO (zoom leve): igual VIDEO, zoom en edición. Otra persona (no el del a-roll). Cuadro sin cartel._ |
| **c2-P09-ABRE-CAJA** · manos abren la caja de Mentra · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sentado abriendo la caja y sacando el frasco de gotero Mentra sobre una mesa de madera; no mira a cámara, sólo las manos en cuadro. Luz de día. · **Veo:** Static camera. Hands lift the flap of the box and pull the dropper bottle halfway out. No dialogue. · _t2 plano 9 · 37,2-41,6 s · el análisis dice pip, el cuadro se ve a pantalla completa (medir con caja_sobre_aroll) · VIDEO. Unboxing de las manos del que habla; cae 4,4 s en la ref: acá ≤4 s._ |
| **c2-P11-CAJA-Y-FRASCO** · caja abierta y frasco de Mentra sobre la mesa · PRODUCT · entra en [OFERTA 2/3] | **Nanobanana:** ugc, iphone shot. Close-up sobre una mesa de madera, la caja abierta de Mentra y al lado el frasco de gotero Mentra, a la altura de la mesa, sin manos. Luz de día, living desenfocado detrás. · **Veo:** Static camera. A hand enters from the side and sets the dropper bottle next to the open box. No dialogue. · _t2 plano 11 · 42,6-43,6 s · pantalla completa · VIDEO. Corte rápido de 1 s. Distinto del P10: plano abierto con la caja y sin manos al inicio._ |

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **c2-P10-FRASCO-MANOS** · frasco de Mentra entre las manos, lleno el cuadro · PRODUCT · entra en [OFERTA 1/3] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` (6.0 s) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina · _t2 plano 10 · 41,6-42,6 s · pantalla completa · VIDEO. Corte rápido de 1 s._ |

---

## R74 · c3 · 3 · de Forte Max — "Se lo compré a mi marido sin que me lo pida" (unboxing) · NIVEL PRODUCTO (avatar mujer ~40, cocina o living)

Referencia **t3** · HABLA. · **10 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t3.jpg`_ — t3 @ 2,9 s · persona habla a cámara · sentado · frente · mira a cámara · mujer (plano 1, 0,0-5,7 s): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — MESAPAQUETE

```
ugc, iphone shot. Mujer argentina 42 años, pelo castaño largo, musculosa negra, sentada a una mesa de madera con un paquete de envío cerrado en las manos; de frente, mira a cámara, seria. Luz de día. Plano medio.
```

### PROMPT DE IMAGEN (Nanobanana) — MESACAJA · derivada

```
Sobre «MesaPaquete»: caja abierta del gotero Mentra en las manos y el frasco de gotero Mentra sobre la mesa; sin el paquete.
```

### PROMPT DE IMAGEN (Nanobanana) — MESAFRASCO · derivada

```
Sobre «MesaPaquete»: frasco de gotero Mentra en la mano derecha, la caja sobre la mesa; sin el paquete.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 10 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | MesaPaquete | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | MesaPaquete | HOOK + DOLOR | **≈8,4 s** habla · 112 fonemas |
| 3 | MesaPaquete | DOLOR | **≈7,4 s** habla · 99 fonemas |
| 4 | MesaPaquete | SEMILLA DE CONSECUENCIA | **≈8,7 s** habla · 116 fonemas |
| 5 | MesaPaquete | PRODUCTO 1/3 | **≈8,4 s** habla · 112 fonemas |
| 6 | MesaPaquete | PRODUCTO 2/3 | **≈8,4 s** habla · 112 fonemas |
| 7 | MesaPaquete | PRODUCTO 3/3 | **≈8,4 s** habla · 112 fonemas |
| 8 | MesaPaquete | PRUEBA SOCIAL + OFERTA | **≈8,5 s** habla · 113 fonemas |
| 9 | MesaPaquete | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 10 | MesaPaquete | OFERTA 2/2 | **≈8,5 s** habla · 113 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Me llegó Mentra, el gotero que le compré a mi marido para el pitido en el oído. **Esto lo tendría que saber todo el mundo. Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · HOOK + DOLOR**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Lo abro y te muestro. Se lo compré yo sin que me lo pida, porque él jamás iba a dar el paso. **Es una de esas cosas que conviene saber. Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈7,4 s · DOLOR**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Le gana el "ya fue, es lo que hay". Hace meses que no duerme de corrido por el zumbido, y me cansé de esperar. **Y te lo digo con conocimiento de causa. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,7 s · SEMILLA DE CONSECUENCIA**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Cada vez sube más la tele, y en las comidas ya casi no participa de las charlas. Si sigue esperando, se va a terminar acostumbrando a vivir así. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 1/3**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Mirá, viene la caja, y adentro el frasco con el gotero. Son quince gotas debajo de la lengua a la mañana y quince a la noche. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 2/3**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Tiene siete activos, como el ginkgo y la melisa, para ayudar a bajar el zumbido y a dormir mejor. **Es algo que casi nadie te explica. Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 3/3 · imagen: MesaFrasco**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Se lo voy a dejar en la mesita de luz, sin drama, y en unas semanas les cuento cómo nos fue. **Eso es lo que quiero que entiendas. No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · PRUEBA SOCIAL + OFERTA · imagen: MesaFrasco**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "Vi que ya lo usan más de 5.000 personas en Argentina, así que vamos a ver. Lo peor que le puede pasar es seguir igual. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 1/2 · imagen: MesaFrasco**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "En la página oficial está el dos por uno con envío gratis, y tiene 60 días de garantía: si no le baja, te devuelven todo el dinero. **Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,5 s · OFERTA 2/2 · imagen: MesaFrasco**
```
[UGC, FEMALE, 42, ARGENTINIAN.] Audioline: "El link está acá abajo. Si estás como estaba yo, da vos el primer paso. **Y esto le pasa a muchísima gente. Lo digo con total tranquilidad. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 5

| plano | prompts |
|---|---|
| **c3-P03-MARIDO-DESVELADO** · el marido al borde de la cama, sin dormir · ACTING · entra en [DOLOR] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años sentado al borde de la cama de día, manos juntas, mirada al piso, de perfil, no mira a cámara, desanimado; hombro de una mujer de espaldas en primer plano. Dormitorio. · **Veo:** Static camera. He rubs his clasped hands and lets out a long tired breath while the woman beside him stays still. No dialogue. · _t3 plano 3 · 11,0-13,8 s · pantalla completa · VIDEO. Otra persona (el marido); la mujer del hombro puede ser la del a-roll. En la ref: mismo cuadro, hombre de ~45 con canas, remera gris. Acá: no duerme de corrido por el zumbido. Mirada baja = «no mira a cámara»._ |
| **c3-P03b-TELE-FUERTE** · el marido sube el volumen de la tele · ACTING · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años sentado en un sillón de living de día, remera gris, control remoto en la mano apuntando a la tele encendida; no mira a cámara, resignado. Plano medio, de perfil. · **Veo:** Static camera. He presses the remote and the TV glows brighter; he leans back, resigned. No dialogue. · _t3 plano 3 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. = MISMO HOMBRE DEL P03 (marido), mismo ropa gris, otro cuarto y otro encuadre (living, sentado en sillón, perfil). Cubre «cada vez sube más la tele»._ |
| **c3-P03c-MESA-SIN-CHARLA** · el marido callado en la mesa de comidas · ACTING · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años sentado a una mesa de comedor durante el almuerzo, de día, mirando su plato; no mira a cámara, resignado. Dos personas borrosas charlan a su lado. Plano medio frontal. · **Veo:** Static camera. He eats in silence, eyes on the plate, while the blurred people beside him talk. No dialogue. · _t3 plano 3 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. = MISMO HOMBRE DEL P03 (marido). Cubre «en las comidas ya casi no participa de las charlas»._ |
| **c3-P06-GOTA-ACTIVOS** · render 3d: gota rosa con siete orbes de luz girando · 3D DIGITAL · entra en [PRODUCTO 2/3] | **Nanobanana:** render 3d ultrarrealista: una gran gota rosa translúcida flotando sobre fondo azul oscuro, siete orbes de luz dorados giran a su alrededor en órbitas luminosas, rayos de luz suave. no text. · **Veo:** Slow push-in. The seven glowing orbs orbit the pink drop as light rays sweep behind. No dialogue. · _t3 plano 6 · 19,6-20,6 s · pantalla completa · VIDEO. En la ref: cápsula dorada con átomos «Mg» girando; acá la gota Mentra con siete activos (sin letras). Ginkgo/melisa nombrados en la voz: si el coordinador prefiere clip REAL de ginkgo para el siguiente corte, va como P07._ |
| **c3-P07-OIDO-CALMA** · render 3d: oído con ondas que se calman y orbes entrando · 3D DIGITAL · entra en [PRODUCTO 2/3] | **Nanobanana:** render 3d ultrarrealista: oído interno translúcido sobre fondo azul oscuro, ondas rojas que se aquietan hasta volverse azules, siete orbes de luz dorados entran y rodean el oído con órbitas luminosas. no text. · **Veo:** Slow push-in. The red waves around the inner ear slowly turn blue while golden orbs circle it. No dialogue. · _t3 plano 7 · 20,6-21,9 s · pantalla completa · VIDEO. En la ref: orbes «Mg» orbitando la cápsula con grilla en el piso; acá el oído con el zumbido que baja (mecanismo = render 3d)._ |

---

## R74 · c4 · 4 · de Forte Max — "Qué le pasa a tu cuerpo del día 1 al día 90" (respuesta a comentario) · NIVEL PRODUCTO (voz en off masculina, sin persona a cámara)

Referencia **t4** · VO masculina. · **18 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t4.jpg`_ — t4 @ 2,3 s · render_3d full · de pie · perfil · hombre (plano 1 de 39).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t4-P02-BANO-VASO.jpg`_ — **c4-P02-BANO-VASO** · esqueleto con pijama en el baño toma agua · t4 @ 6,6 s (4,6-8,6 s)

### PROMPT DE IMAGEN (Nanobanana) — NARRADOR

```
ugc, iphone shot. Hombre argentino 50 años, pelo corto canoso, camisa azul, sentado en un escritorio de su casa; de frente, mira a cámara, tranquilo. Luz de día. Plano medio. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 18 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Narrador | HOOK | **≈8,9 s** habla · 119 fonemas |
| 2 | Narrador | DOLOR | **≈9,1 s** habla · 121 fonemas |
| 3 | Narrador | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 4 | Narrador | PRODUCTO 1/11 | **≈8,4 s** habla · 112 fonemas |
| 5 | Narrador | PRODUCTO 2/11 | **≈8,6 s** habla · 115 fonemas |
| 6 | Narrador | PRODUCTO 3/11 | **≈8,4 s** habla · 112 fonemas |
| 7 | Narrador | PRODUCTO 4/11 | **≈8,7 s** habla · 116 fonemas |
| 8 | Narrador | PRODUCTO 5/11 | **≈8,7 s** habla · 116 fonemas |
| 9 | Narrador | PRODUCTO 6/11 | **≈8,6 s** habla · 115 fonemas |
| 10 | Narrador | PRODUCTO 7/11 | **≈8,4 s** habla · 112 fonemas |
| 11 | Narrador | PRODUCTO 8/11 | **≈8,7 s** habla · 116 fonemas |
| 12 | Narrador | PRODUCTO 9/11 | **≈8,4 s** habla · 112 fonemas |
| 13 | Narrador | PRODUCTO 10/11 | **≈8,4 s** habla · 112 fonemas |
| 14 | Narrador | PRODUCTO 11/11 | **≈8,4 s** habla · 112 fonemas |
| 15 | Narrador | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 16 | Narrador | PRUEBA SOCIAL + OFERTA | **≈8,4 s** habla · 112 fonemas |
| 17 | Narrador | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 18 | Narrador | OFERTA 2/2 | **≈8,7 s** habla · 116 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,9 s · HOOK**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Si sos ansioso y preguntás en cuánto tiempo funciona el gotero para el pitido en el oído, te muestro qué le pasa a tu cuerpo del día uno al día noventa." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈9,1 s · DOLOR**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Arranquemos por cómo llegás: con el zumbido todo el día, durmiendo con la tele prendida para taparlo y levantándote más cansado que cuando te acostaste." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Y cada mes que lo dejás pasar, el cerebro se acostumbra a escucharlo y cuesta más bajarlo. Por eso importa cuándo arrancás. Semana uno. **Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO 1/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Tu oído venía hace mucho con poco riego, y lo primero que pasa es que las gotas debajo de la lengua entran directo a la sangre. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · PRODUCTO 2/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "El ginkgo empieza a mejorar la circulación que le llega al oído. Y la melisa te afloja la ansiedad: a la noche ya no te quedás tan pendiente del ruido." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 3/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Semana dos. Una mañana te despertás y algo está distinto. Te dormiste más rápido, y el pitido no es lo primero que escuchás. **Fijate bien en esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,7 s · PRODUCTO 4/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Ya se nota. Mes uno. La molestia afloja. En la cena volvés a seguir la charla sin pedir que te repitan todo. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,7 s · PRODUCTO 5/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Y a la noche apagás la tele antes de dormirte. Mes tres. La gente te pregunta qué estás haciendo distinto, porque el zumbido pesa cada vez menos. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,6 s · PRODUCTO 6/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Apagás la luz, y ya no es lo único que escuchás. Ojo, no te lo elimina, eso no lo puede hacer nadie. Te lo baja. **Es una de esas cosas que conviene saber. Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,4 s · PRODUCTO 7/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Ahora, acá está lo que casi todos hacen mal. La mayoría toma un solo activo, el ginkgo suelto en cápsula, y espera que haga todo. **No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈8,7 s · PRODUCTO 8/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Pero el zumbido tiene más de una cosa que lo sostiene: el riego, la ansiedad, el mal dormir. Atacás una sola y las otras lo siguen sosteniendo. **Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈8,4 s · PRODUCTO 9/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Por eso lo suelto nunca te movió la aguja. Tu oído necesita varios activos trabajando juntos, porque cada uno hace algo distinto. **Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · ≈8,4 s · PRODUCTO 10/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "El ginkgo para el riego del oído, la melisa para la ansiedad y el descanso, la B6, la B9 y la B12 para los nervios, **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**14 · ≈8,4 s · PRODUCTO 11/11**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "y la vitamina C con el selenio como antioxidantes. Mentra tiene los siete en un solo gotero. **Y te lo digo con conocimiento de causa. Es real.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**15 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Quince gotas a la mañana y quince a la noche, debajo de la lengua. Más de 5.000 personas en Argentina ya lo usan para bajarlo. **Quedate con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**16 · ≈8,4 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Mirá la cantidad de reseñas en su página. Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**17 · ≈8,4 s · OFERTA 1/2**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "En el link de acá abajo tenés dos por uno con envío gratis, y 60 días de garantía. **Es algo que casi nadie te explica. Seguime un segundo más.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**18 · ≈8,7 s · OFERTA 2/2**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Si no notás que el zumbido baja, no pagás nada: te devuelven todo el dinero. **Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 46

| plano | prompts |
|---|---|
| **c4-P01-ESPEJO** · esqueleto ansioso frente al espejo del dormitorio · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico con venas rojas y azules y pelo canoso, pantalón beige, de perfil frente a un espejo de pie en un dormitorio, mano en la oreja, no mira a cámara, ansioso. no text. · **Veo:** Static camera. The skeleton touches its ear and glances at its mirror reflection, uneasy. No dialogue. · _t4 plano 1 · 0,0-4,6 s · pantalla completa · VIDEO. En edición: sticker de comentario arriba del cuadro (card blanca centrada, y≈0,55): «Respondiendo a [EJEMPLO – reemplazar por comentario real]: "¿En cuánto tiempo funciona?"» desde 0 s, no se genera imagen. Protagonista = ESQUELETO CANOSO de pantalón beige: mismo personaje en todos los clips._ |
| **c4-P02-BANO-VASO** · esqueleto con pijama en el baño toma agua · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico con venas rojas y azules y pelo canoso, pijama y pantuflas, de pie en un baño, bebe un vaso de agua, no mira a cámara, cansado. Luz de ventana. no text. · **Veo:** Static camera. The skeleton lifts the glass, drinks and lowers it slowly. No dialogue. · _t4 plano 2 · 4,6-8,6 s · pantalla completa · VIDEO. En la ref es de noche con luna (render 3d exento); acá luz de ventana. Cubre «qué le pasa a tu cuerpo»._ |
| **c4-P03-CALENDARIO-DIAS** · esqueleto frente al calendario de pared en la cocina · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico con venas rojas y azules y pelo canoso, pantalón beige, de pie en una cocina de día junto a un calendario de pared sin números legibles, mira a cámara, curioso. no text. · **Veo:** Static camera. The skeleton taps the calendar page and looks at the lens. No dialogue. · _t4 plano 3 · 8,6-10,7 s · pantalla completa · VIDEO. En la ref: esqueleto de pie en cocina con pote blanco en la mesada. Acá cubre «del día uno al día noventa»._ |
| **c4-P04-ZUMBIDO-OIDO** · primer plano del cráneo con ondas rojas en el oído · 3D DIGITAL · entra en [DOLOR] | **Nanobanana:** render 3d ultrarrealista: primer plano del esqueleto anatómico canoso con venas rojas y azules, ondas rojas vibrando alrededor del oído, manos en las sienes, no mira a cámara, agobiado. Cocina de día. no text. · **Veo:** Slow push-in. Red sound waves pulse around the ear while the skeleton presses its temples. No dialogue. · _t4 plano 4 · 10,7-13,3 s · pantalla completa · VIDEO. En la ref: primer plano del torso con brillo rojo en las venas. Acá: el zumbido todo el día._ |
| **c4-P05-TELE-PRENDIDA** · esqueleto en la cama con la tele prendida · 3D DIGITAL · entra en [DOLOR] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, acostado en una cama de día, tele encendida frente a él, control remoto en la mano, no mira a cámara, resignado. Plano medio. no text. · **Veo:** Static camera. The TV light flickers on the skeleton's skull as it stares at the screen. No dialogue. · _t4 plano 5 · 13,3-18,7 s · pantalla completa · VIDEO. En la ref dura 5,5 s: acá el clip es ≤ 4 s y el resto lo cubre el P06. Cubre «durmiendo con la tele prendida»._ |
| **c4-P06-LEVANTARSE-CANSADO** · esqueleto sentado al borde de la cama, cansado por la mañana · 3D DIGITAL · entra en [DOLOR] | **Nanobanana:** render 3d ultrarrealista: torso del esqueleto anatómico canoso con venas rojas y azules, sentado al borde de la cama de mañana, hombros caídos, mano en la frente, no mira a cámara, agotado. Luz de ventana. no text. · **Veo:** Static camera. The skeleton slumps forward and rubs its forehead. No dialogue. · _t4 plano 6 · 18,7-20,2 s · pantalla completa · VIDEO. En la ref: torso recortado de la cintura para arriba. Acá: «levantándote más cansado»._ |
| **c4-P07-CEREBRO-ACOSTUMBRA** · cráneo con el cerebro que se acostumbra al zumbido · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** render 3d ultrarrealista: primer plano del cráneo de un esqueleto canoso, el cerebro brilla tenue y ondas rojas llegan a él desde el oído, mira a cámara, resignado. Fondo de living borroso. no text. · **Veo:** Static camera. The brain glow dims as the red waves keep arriving. No dialogue. · _t4 plano 7 · 20,2-20,9 s · pantalla completa · VIDEO. En la ref: cara de sorpresa de frente, 0,7 s. Acá: el cerebro se acostumbra._ |
| **c4-P08-HOJAS-CALENDARIO** · esqueleto en el living mirando pasar las hojas del calendario · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules y pantalón beige, de pie en un living de día, hojas de calendario cayendo a su lado, mira a cámara, preocupado. no text. · **Veo:** Static camera. Calendar pages drift down beside the skeleton as it looks worried at the lens. No dialogue. · _t4 plano 8 · 20,9-24,3 s · pantalla completa · VIDEO. Cubre «cada mes que lo dejás pasar»._ |
| **c4-P08b-ARRANCAR-HOY** · esqueleto decidido guarda el calendario y sigue · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA + PRODUCTO] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en una cocina de día, mano cerrada en el pecho, mira a cámara, decidido; reloj de pared detrás. no text. · **Veo:** Static camera. The skeleton nods once and straightens up, ready to start. No dialogue. · _t4 plano 8 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «por eso importa cuándo arrancás». En edición: placa «SEMANA 1» (cartel de edición, estilo de la ref) sobre este clip o el siguiente, no se genera._ |
| **c4-P09-OIDO-POCO-FLUJO** · render 3d del oído con poco flujo de sangre · 3D DIGITAL · entra en [PRODUCTO 1/11] | **Nanobanana:** render 3d ultrarrealista: primer plano del oído de un esqueleto canoso, vasos finos y pálidos con muy poco flujo de sangre hacia la cóclea, brillo azul apagado, cara de frente, ojos cerrados. no text. · **Veo:** Slow push-in. A thin pale flow trickles through the vessels toward the ear. No dialogue. · _t4 plano 9 · 24,3-26,5 s · pantalla completa · VIDEO. En la ref: cara de frente con ojos cerrados en el living. Acá: «tu oído venía con poco riego»._ |
| **c4-P10-SUBLINGUAL** · 3D sublingual: gotas rosas se absorben bajo la lengua · 3D DIGITAL · entra en [PRODUCTO 1/11] | **Nanobanana:** render 3d ultrarrealista: corte transversal de la boca de un esqueleto, gotas rosas bajo la lengua que pasan directo a los vasos de la sangre y avanzan brillando. no text. · **Veo:** Slow push-in. Pink drops sink under the tongue and flow into the glowing vessels. No dialogue. · _t4 plano 10 · 26,5-30,9 s · pantalla completa · VIDEO (o DEL BANCO sublingual/). «Debajo de la lengua» = 3D sublingual; la pipeta nunca entra a la boca. En la ref dura 4,4 s: acá ≤ 4 s._ |
| **c4-P11-CIRCULACION-OIDO** · render 3d: flujo de sangre rosa llega al oído · 3D DIGITAL · entra en [PRODUCTO 2/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso de pie en una cocina de día, la sangre rosa sube brillando por el cuello y llena los vasos del oído, mira a cámara, aliviado. no text. · **Veo:** Slow push-in. A pink glow rises along the neck vessels and reaches the ear. No dialogue. · _t4 plano 11 · 30,9-35,8 s · pantalla completa · VIDEO. En la ref dos esqueletos abrazados en una cocina; acá uno solo. Cubre «el ginkgo mejora la circulación que le llega al oído» (si el coordinador prefiere clip REAL de ginkgo para esa palabra, va como P27)._ |
| **c4-P12-MELISA-CALMA** · esqueleto sereno de lado en el dormitorio, sin ansiedad · 3D DIGITAL · entra en [PRODUCTO 2/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de perfil sentado en la cama de un dormitorio, respira hondo, no mira a cámara, sereno; ondas verdes suaves en el pecho. no text. · **Veo:** Static camera. The skeleton breathes in and out; the soft green waves in its chest slow down. No dialogue. · _t4 plano 12 · 35,8-39,1 s · pantalla completa · VIDEO. En la ref: dos esqueletos de perfil en un dormitorio. Cubre «la melisa te afloja la ansiedad»._ |
| **c4-P13-DESPERTAR-SEMANA2** · esqueleto se despierta descansado de mañana · 3D DIGITAL · entra en [PRODUCTO 3/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, acostado de perfil en la cama al amanecer, abre los ojos y se estira, no mira a cámara, tranquilo. Luz cálida. no text. · **Veo:** Static camera. The skeleton opens its eyes and stretches an arm, calm. No dialogue. · _t4 plano 13 · 39,1-41,6 s · pantalla completa · VIDEO. En la ref: esqueleto acostado preocupado con su pareja. Acá: «semana dos, una mañana te despertás y algo está distinto». En edición: placa «SEMANA 2»._ |
| **c4-P13b-DORMIR-RAPIDO** · esqueleto se duerme rápido, rostro relajado · 3D DIGITAL · entra en [PRODUCTO 3/11] | **Nanobanana:** render 3d ultrarrealista: primer plano del esqueleto anatómico canoso con venas rojas y azules, acostado de frente sobre una almohada azul, ojos cerrándose, relajado; la luz de la lámpara se apaga. no text. · **Veo:** Static camera. The skeleton's eyelids close and the bedside lamp dims. No dialogue. · _t4 plano 13 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «te dormiste más rápido»._ |
| **c4-P14-SILENCIO** · primer plano del esqueleto: el pitido ya no es lo primero · 3D DIGITAL · entra en [PRODUCTO 3/11] | **Nanobanana:** render 3d ultrarrealista: primer plano de frente del cráneo de un esqueleto canoso sobre una almohada, cuello con venas rojas y azules, ondas rojas pequeñas y lejanas cerca del oído, mira a cámara, sorprendido. no text. · **Veo:** Static camera, subtle motion. The tiny red waves fade slowly near the ear. No dialogue. · _t4 plano 14 · 41,6-42,3 s · pantalla completa · en la ref es FOTO (render 3d, primer plano de frente): igual VIDEO con movimiento mínimo, zoom en edición. 0,7 s._ |
| **c4-P15-CENA-CHARLA** · esqueleto cena y sigue la charla con su pareja · 3D DIGITAL · entra en [PRODUCTO 4/11] | **Nanobanana:** render 3d ultrarrealista: primer plano del esqueleto anatómico canoso con venas rojas y azules en la mesa de la cena, sonríe y escucha a otro esqueleto borroso que habla, el cerebro brilla cálido. no text. · **Veo:** Static camera. The skeleton nods and smiles, following the conversation. No dialogue. · _t4 plano 15 · 42,3-46,0 s · pantalla completa · VIDEO. En la ref: primer plano de la cabeza con el cerebro iluminado. Acá: «mes uno, en la cena volvés a seguir la charla». En edición: placa «MES 1»._ |
| **c4-P15b-NO-REPITAN** · esqueleto en la mesa no pide que le repitan · 3D DIGITAL · entra en [PRODUCTO 4/11] | **Nanobanana:** render 3d ultrarrealista: dos esqueletos con ropa de casa charlan en una mesa de comedor de día, el canoso con venas rojas y azules ríe y responde sin acercar la oreja, mira a su compañero, contento. no text. · **Veo:** Static camera. The gray-haired skeleton laughs and replies right away, no leaning in. No dialogue. · _t4 plano 15 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «sin pedir que te repitan todo»._ |
| **c4-P16-TELE-APAGADA** · esqueleto apaga la tele antes de dormirse · 3D DIGITAL · entra en [PRODUCTO 5/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con suéter verde, acostado en la cama de día, apaga la tele con el control remoto, no mira a cámara, tranquilo. Mano sobre el cobertor. no text. · **Veo:** Static camera, subtle motion. The skeleton clicks the remote and the TV goes dark. No dialogue. · _t4 plano 16 · 46,0-48,5 s · pantalla completa · VIDEO. En la ref: esqueleto con suéter verde durmiendo. Acá apaga la tele._ |
| **c4-P17-GENTE-PREGUNTA** · esqueleto con suéter verde en la cama, los amigos le preguntan · 3D DIGITAL · entra en [PRODUCTO 5/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con suéter verde sentado en un sillón de living de día, un esqueleto amigo le pregunta algo y él sonríe, mira a su amigo, contento. no text. · **Veo:** Static camera, subtle motion. The friend gestures a question and the gray-haired skeleton smiles. No dialogue. · _t4 plano 17 · 48,5-49,3 s · pantalla completa · en la ref es FOTO (render 3d, solo leve zoom/paneo): igual VIDEO con movimiento mínimo, zoom en edición. Cubre «la gente te pregunta qué estás haciendo distinto». En edición: placa «MES 3»._ |
| **c4-P18-ZUMBIDO-PESA-MENOS** · esqueleto en la cocina, las ondas rojas se achican · 3D DIGITAL · entra en [PRODUCTO 5/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en una cocina de día, junto al oído una onda roja que se achica hasta ser un punto, mira a cámara, aliviado. no text. · **Veo:** Static camera. The red wave beside the ear shrinks slowly to a tiny dot. No dialogue. · _t4 plano 18 · 49,3-55,8 s · pantalla completa · VIDEO. En la ref dura 6,4 s (esqueleto de pie con esqueleto mujer en la cocina): acá ≤ 4 s. Cubre «el zumbido pesa cada vez menos»._ |
| **c4-P19-LUZ-APAGADA** · esqueleto apaga la lámpara y ya no es lo único que oye · 3D DIGITAL · entra en [PRODUCTO 6/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado en la cama junto a una lámpara que apaga; una onda roja chica cerca del oído, no mira a cámara, sereno. Dormitorio. no text. · **Veo:** Static camera. The skeleton switches off the lamp; the small red wave stays faint in the dim room. No dialogue. · _t4 plano 19 · 55,8-62,4 s · pantalla completa · VIDEO. En la ref dura 6,6 s (esqueleto mujer sobre el hombre en la cama): acá ≤ 4 s._ |
| **c4-P20-TE-LO-BAJA** · perilla de volumen 3D que baja pero no llega a cero · 3D DIGITAL · entra en [PRODUCTO 6/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en una cocina de día, gira una perilla de volumen grande hasta bajarla a la mitad, mira a cámara, tranquilo. no text. · **Veo:** Static camera. The skeleton turns the big knob down to half and nods. No dialogue. · _t4 plano 20 · 62,4-67,4 s · pantalla completa · VIDEO. En la ref dura 5 s (esqueleto con vaso en la cocina): acá ≤ 4 s. Cubre «no te lo elimina, te lo baja»._ |
| **c4-P21-UN-SOLO-ACTIVO** · esqueleto con una sola cápsula de ginkgo en la palma · 3D DIGITAL · entra en [PRODUCTO 7/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en una cocina de día, muestra una sola cápsula en la palma, mira a cámara, dudoso. Luz cálida. no text. · **Veo:** Static camera. The skeleton holds out the single capsule and tilts its skull. No dialogue. · _t4 plano 21 · 67,4-70,5 s · pantalla completa · VIDEO. En la ref: primer plano con el pecho rojo. Acá: «toma un solo activo, el ginkgo suelto en cápsula»._ |
| **c4-P22-ESPERA-TODO** · esqueleto sentado a la mesa esperando que la cápsula lo haga todo · 3D DIGITAL · entra en [PRODUCTO 7/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado a una mesa de madera, pote de cápsulas delante, mira el reloj de pared, no mira a cámara, impaciente. Cocina de día. no text. · **Veo:** Static camera. The skeleton glances at the clock, then at the capsule bottle, waiting. No dialogue. · _t4 plano 22 · 70,5-73,0 s · pantalla completa · VIDEO. Cubre «espera que haga todo»._ |
| **c4-P23-TRES-SOSTENES** · cráneo sostenido por tres columnas que lo mantienen · 3D DIGITAL · entra en [PRODUCTO 8/11] | **Nanobanana:** render 3d ultrarrealista: primer plano del cráneo de un esqueleto canoso, tres hilos de luz roja, amarilla y azul sujetan el oído desde abajo, mira a cámara, preocupado. Cocina de día. no text. · **Veo:** Slow push-in. Three glowing threads hold the ear steady and pulse softly. No dialogue. · _t4 plano 23 · 73,0-78,5 s · pantalla completa · VIDEO. En la ref dura 5,5 s (esqueleto con pote «magnesium»): acá ≤ 4 s. Cubre «el zumbido tiene más de una cosa que lo sostiene: el riego, la ansiedad, el mal dormir»._ |
| **c4-P24-ATACAS-UNA** · esqueleto corta un hilo y los otros siguen sosteniendo · 3D DIGITAL · entra en [PRODUCTO 8/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado a una mesa, corta un hilo de luz con unas tijeras y otros dos hilos siguen tensos, mira a cámara, frustrado. no text. · **Veo:** Static camera. The skeleton cuts one glowing thread; the other two stay taut. No dialogue. · _t4 plano 24 · 78,5-79,4 s · pantalla completa · VIDEO. 0,8 s. Cubre «atacás una sola y las otras lo siguen sosteniendo»._ |
| **c4-P25-AGUJA-QUIETA** · cápsula suelta y un medidor con la aguja quieta · 3D DIGITAL · entra en [PRODUCTO 9/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en un living, una cápsula suelta flota ante un medidor cuya aguja no se mueve, mira a cámara, resignado. no text. · **Veo:** Static camera. The capsule floats by the gauge; the needle barely trembles. No dialogue. · _t4 plano 25 · 79,4-80,7 s · pantalla completa · VIDEO. Cubre «lo suelto nunca te movió la aguja»._ |
| **c4-P26-VARIOS-ACTIVOS** · engranajes de luz de colores trabajando juntos · 3D DIGITAL · entra en [PRODUCTO 9/11] | **Nanobanana:** render 3d ultrarrealista: primer plano del oído de un esqueleto canoso, cinco engranajes de luz de colores distintos girando a la vez dentro de la cóclea, brillo cálido, de frente. no text. · **Veo:** Slow push-in. Five colored gears of light spin together inside the ear. No dialogue. · _t4 plano 26 · 80,7-82,1 s · pantalla completa · VIDEO. Cubre «tu oído necesita varios activos trabajando juntos»._ |
| **c4-P26b-CADA-UNO** · cada engranaje hace algo distinto, plano abierto · 3D DIGITAL · entra en [PRODUCTO 9/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en un living, de su cabeza salen cinco hilos de luz de colores hacia cinco engranajes distintos, mira a cámara, seguro. no text. · **Veo:** Static camera. Each colored thread lights its own gear in turn. No dialogue. · _t4 plano 26 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «porque cada uno hace algo distinto»._ |
| **c4-P27-GINKGO-REAL** · hoja de ginkgo real en la rama, macro · PRODUCT · entra en [PRODUCTO 10/11] | **Nanobanana:** ugc, iphone shot. Macro de hojas reales de ginkgo en abanico, verdes y doradas, sobre una rama junto a una ventana de día, de frente, llenando medio cuadro; nadie en cuadro. Luz natural. no text. · **Veo:** Macro static shot. A soft breeze moves the fan-shaped leaves slightly. No dialogue. · _t4 plano 27 · 82,1-84,6 s · pantalla completa · VIDEO (o DEL BANCO ingredientes/real/ ginkgo). Ginkgo nombrado = clip REAL, nunca 3D dorado. En la ref: esqueleto acostado con el pecho azul._ |
| **c4-P28-MELISA-DESCANSO** · esqueleto duerme profundo con brillo azul en el pecho · 3D DIGITAL · entra en [PRODUCTO 10/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con suéter verde, durmiendo profundo en la cama, hojas de melisa flotando sobre él, pecho con brillo azul suave, no mira a cámara, relajado. no text. · **Veo:** Static camera, subtle motion. Melissa leaves drift down over the sleeping skeleton. No dialogue. · _t4 plano 28 · 84,6-86,9 s · pantalla completa · en la ref es FOTO (render 3d, pecho azul luminoso, zoom/paneo leve): igual VIDEO con movimiento mínimo, zoom en edición. Cubre «la melisa para la ansiedad y el descanso»._ |
| **c4-P29-NERVIOS-B** · nervios del esqueleto se encienden en verde (B6, B9, B12) · 3D DIGITAL · entra en [PRODUCTO 10/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso de pie en un living de día, los nervios del brazo y del cuello se encienden en verde uno tras otro, mira a cámara, firme. no text. · **Veo:** Static camera. Green light runs along the nerves from neck to hand. No dialogue. · _t4 plano 29 · 86,9-90,6 s · pantalla completa · VIDEO. En la ref: brillo verde en el abdomen. Cubre «la B6, la B9 y la B12 para los nervios»._ |
| **c4-P30-ANTIOXIDANTES** · esqueleto sentado con escudo de moléculas naranjas · 3D DIGITAL · entra en [PRODUCTO 11/11] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado a una mesa en la cocina, moléculas naranjas forman un escudo alrededor del oído, mira a cámara, protegido. no text. · **Veo:** Static camera. Orange molecules form a shield around the ear. No dialogue. · _t4 plano 30 · 90,6-92,2 s · pantalla completa · VIDEO. Cubre «la vitamina C con el selenio como antioxidantes»._ |
| **c4-P31-SIETE-EN-UN-GOTERO** · siete orbes de luz entran en el frasco de gotero Mentra · PRODUCT · entra en [PRODUCTO 11/11] | **Nanobanana:** render 3d ultrarrealista: siete orbes de luz de colores entran uno a uno en un frasco de gotero Mentra sobre una mesa de madera, de frente, llenando medio cuadro. Living de día desenfocado. · **Veo:** Slow push-in. Seven colored orbs drop into the dropper bottle one by one. No dialogue. · _t4 plano 31 · 92,2-94,4 s · pantalla completa · VIDEO. En la ref: esqueleto de pie en la cocina. Cubre «Mentra tiene los siete en un solo gotero»._ |
| **c4-P32-ESQUELETO-FRASCO** · esqueleto con el frasco de Mentra en la mano · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, de pie en una cocina de día, sostiene en la mano el frasco de gotero Mentra y un vaso de agua en la otra, mira a cámara, contento. · **Veo:** Static camera. The skeleton raises the Mentra bottle toward the lens and nods. No dialogue. · _t4 plano 32 · 94,4-102,0 s · pantalla completa · VIDEO. En la ref dura 7,6 s (esqueleto con el pote del producto): acá ≤ 4 s y el resto lo cubren P32b y P33. Cubre «quince gotas a la mañana y quince a la noche»._ |
| **c4-P32b-DOS-MOMENTOS** · esqueleto en la cocina de mañana y en el dormitorio de noche con el frasco · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado en el borde de la cama con el frasco de gotero Mentra en la mesa de luz, sereno, no mira a cámara. Dormitorio. · **Veo:** Static camera. The skeleton sets the Mentra bottle on the nightstand and settles in. No dialogue. · _t4 plano 32 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «a la noche»._ |
| **c4-P33-SUBLINGUAL-2** · 3D sublingual: gotas bajo la lengua, segunda toma · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** render 3d ultrarrealista: vista frontal de la boca de un esqueleto con la lengua levantada, gotas rosas absorbiéndose en las venas de abajo, brillo cálido, ligera profundidad de campo. no text. · **Veo:** Macro static shot. Pink drops dissolve under the lifted tongue into the thin veins. No dialogue. · _t4 plano 33 · 102,0-103,4 s · pantalla completa · VIDEO (o DEL BANCO sublingual/, otro clip que el P10). La pipeta nunca entra a la boca. Cubre «debajo de la lengua»._ |
| **c4-P34-ABRE-CAJA** · manos abren la caja del frasco de Mentra · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre abriendo la caja y sacando el frasco de gotero Mentra sobre una mesa de madera; no mira a cámara, sólo las manos en cuadro. Luz de día. · **Veo:** Static camera. Hands open the box flap and lift the dropper bottle. No dialogue. · _t4 plano 34 · 103,4-104,2 s · pantalla completa · VIDEO. 0,8 s. Cubre «ya lo usan»._ |
| **c4-P34b-MAPA-ARGENTINA** · mapa 3D con puntos de luz por todo el país · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** render 3d ultrarrealista: mapa de Argentina en relieve, azul oscuro, miles de puntos de luz dorados que aparecen por todo el país y se encienden en cadena. no text. · **Veo:** Slow push-in. Golden dots light up across the map in waves. No dialogue. · _t4 plano 34 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «más de 5.000 personas en Argentina»._ |
| **c4-P35-RESENAS-FRASCO** · manos sostienen el frasco de Mentra, reseñas encima en edición · PRODUCT · entra en [PRUEBA SOCIAL + OFERTA] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sosteniendo el frasco de gotero Mentra de frente en la palma, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Living de día. · **Veo:** Static camera. The hands tilt the Mentra bottle toward the lens and hold it. No dialogue. · _t4 plano 35 · 104,2-106,2 s · pantalla completa · VIDEO. En edición: 3 capturas de reseñas apiladas arriba del cuadro (cards de comentario en edición, no se generan)._ |
| **c4-P36-RESENAS-ACERCA** · acercamiento al frasco, manos que lo giran · PRODUCT · entra en [PRUEBA SOCIAL + OFERTA] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre de pie girando el frasco de gotero Mentra para mostrar la etiqueta, llena casi todo el cuadro; no mira a cámara, sólo las manos en cuadro. Mesa de madera, luz de día. · **Veo:** Static camera. The hands slowly rotate the Mentra bottle to show the front. No dialogue. · _t4 plano 36 · 106,2-106,9 s · pantalla completa · VIDEO. 0,6 s. En edición: las mismas 3 capturas de reseñas encima (cards)._ |
| **c4-P36b-MISMO-PITIDO** · esqueleto se despierta con el mismo pitido · 3D DIGITAL · entra en [PRUEBA SOCIAL + OFERTA] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, sentado en la cama de mañana, se tapa el oído, ondas rojas vibrando, no mira a cámara, agobiado. Dormitorio. no text. · **Veo:** Static camera. The skeleton covers its ear as the red waves pulse around it. No dialogue. · _t4 plano 36 (estilo) · clip extra: el guión es más largo · pantalla completa · VIDEO. Cubre «mañana te levantás con el mismo pitido»._ |
| **c4-P37-FRASCO-MESA** · frasco de Mentra sobre la mesa del living, sin capturas · PRODUCT · entra en [OFERTA 1/2] | **Nanobanana:** ugc, iphone shot. Close-up del frasco de gotero Mentra sobre una mesa de madera de living, de frente, el frasco llena medio cuadro, una gotita rosa en la mesa; detrás, desenfocados, dos esqueletos abrazados en un sillón. Luz de día. · **Veo:** Static camera, subtle motion. A slow gentle zoom toward the bottle; nothing else moves. No dialogue. · _t4 plano 37 · 106,9-108,0 s · pantalla completa · en la ref es FOTO (render 3d: frasco sobre mesa con tres capturas de reseñas encima, solo zoom leve): igual VIDEO con movimiento mínimo; las capturas se superponen en edición (cards), este clip va SIN ellas._ |
| **c4-P38-ABRAZO-ALIVIO** · dos esqueletos abrazados en el sillón, aliviados · 3D DIGITAL · entra en [OFERTA 2/2] | **Nanobanana:** render 3d ultrarrealista: esqueleto anatómico canoso con venas rojas y azules, abrazado a un esqueleto de mujer de pelo castaño en un sillón de living de día, ojos cerrados, aliviados, no miran a cámara. no text. · **Veo:** Static camera. The two skeletons hold each other and breathe out, relieved. No dialogue. · _t4 plano 38 · 108,0-116,8 s · pantalla completa · VIDEO. En la ref dura 8,8 s: acá ≤ 4 s (edición reparte el resto con el P37 o el P39 reciclado). Cubre «te devuelven todo el dinero»._ |
| **c4-P39-ENDCARD** · endcard reciclada · PRODUCT · entra en [OFERTA 2/2] | **Nanobanana:** ENDCARD RECICLADA (no se genera) · **Veo:** — **IMAGEN fija**, no se anima · _t4 plano 39 · 116,8-117,1 s · pantalla completa. Placa final de 0,25 s (fundido sobre el abrazo); se RECICLA una placa Mentra ya hecha, no se genera._ |

---

## R74 · c5 · 5 · de MenLab — "Tengo que advertirte algo antes de dárselo a tu marido" (advertencia irónica) · NIVEL PRODUCTO (avatar mujer 30-40, primer plano)

Referencia **t5** · HABLA (casi todo sobre b-roll). · **14 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t5.jpg`_ — t5 @ 8,6 s · persona habla a cámara · sentado · frente · mira a cámara · mujer (plano 7, 7,9-9,4 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (el a-roll recién entra a los 7,9 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t5-P01-FRASCO-HOOK.jpg`_ — **c5-P01-FRASCO-HOOK** · hook: mano que muestra el frasco Mentra (mitad de arriba del split) · t5 @ 1,9 s (0-3,8 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t5-P03-MANOS-FRASCO.jpg`_ — **c5-P03-MANOS-FRASCO** · manos que sostienen el frasco frente a cámara · t5 @ 4,45 s (3,8-5,1 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t5-P05-FRASCO-MESADA-MANO.jpg`_ — **c5-P05-FRASCO-MESADA-MANO** · frasco sobre la mesada con una mano al costado · t5 @ 6,75 s (6,2-7,3 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t5-endcard.jpg`_ — **c5-P53-ENDCARD** · endcard reciclada · t5 @ 68,1 s (67,1-69,1 s)

### PROMPT DE IMAGEN (Nanobanana) — VENTANA

```
ugc, iphone selfie shot. Mujer argentina 33 años, pelo castaño claro atado, blusa blanca sobre remera negra, sentada frente a una ventana con persiana; de frente, mira a cámara, seria. Luz de día. Plano cercano. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 14 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Ventana | HOOK | **≈8,5 s** habla · 113 fonemas |
| 2 | Ventana | HOOK + DOLOR | **≈8,9 s** habla · 118 fonemas |
| 3 | Ventana | DOLOR 1/4 | **≈8,4 s** habla · 112 fonemas |
| 4 | Ventana | DOLOR 2/4 | **≈8,3 s** habla · 110 fonemas |
| 5 | Ventana | DOLOR 3/4 | **≈8,4 s** habla · 112 fonemas |
| 6 | Ventana | DOLOR 4/4 | **≈8,4 s** habla · 112 fonemas |
| 7 | Ventana | DOLOR + SEMILLA DE CONSECUENCIA | **≈8,5 s** habla · 113 fonemas |
| 8 | Ventana | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 9 | Ventana | PRODUCTO 1/3 | **≈8,5 s** habla · 113 fonemas |
| 10 | Ventana | PRODUCTO 2/3 | **≈8,4 s** habla · 112 fonemas |
| 11 | Ventana | PRODUCTO 3/3 | **≈8,5 s** habla · 113 fonemas |
| 12 | Ventana | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 13 | Ventana | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 14 | Ventana | OFERTA 2/2 | **≈8,6 s** habla · 115 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,5 s · HOOK**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Tengo que advertirte algo antes de que le des Mentra a tu marido para el pitido en el oído. Es importante. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,9 s · HOOK + DOLOR**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Escuchame bien, porque esto es una advertencia. Si le das Mentra a tu marido, pueden pasar cosas muy graves. Primero, puede empezar a dormir de corrido." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 1/4**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Sí, toda la noche, sin levantarse a las tres a dar vueltas por la casa. Segundo, puede empezar a escuchar lo que le decís en la mesa. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,3 s · DOLOR 2/4**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Se terminó el "¿qué?", y ahora se entera de todo lo que hablás con tu hermana. Es agotador. Tercero, se puede animar a apagar la tele para dormir. **Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · DOLOR 3/4**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "¿Te imaginás el silencio? Aterrador. Cuarto, puede dejar de levantarse de mal humor y tener ganas de hacer cosas a la mañana. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · DOLOR 4/4**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Sí, a la mañana. Y quinto, el más grave de todos: le pueden volver las ganas de salir, de juntarse con amigos, de ir a lugares con gente. **Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,5 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Y vas a tener que acompañarlo. Así que esta es mi advertencia: si no estás preparada para todo esto, no se lo des. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Total, ya sabés cómo sigue: cada año la tele un poco más fuerte, y él cada vez más acostumbrado a vivir con ese pitido. **Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,5 s · PRODUCTO 1/3**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Ahora, si estás dispuesta a sufrir las consecuencias, te cuento. **Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,4 s · PRODUCTO 2/3**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Mentra tiene ginkgo para el riego del oído, melisa para la ansiedad y el descanso, B6, B9 y B12, vitamina C y selenio. **Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈8,5 s · PRODUCTO 3/3**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Va debajo de la lengua: quince gotas a la mañana y quince a la noche. No te lo elimina, eso no lo hace nadie. **Eso es lo que quiero que entiendas. Sin vueltas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Se lo baja. Ya lo usan más de 5.000 personas en Argentina para bajar el zumbido. **Y esto le pasa a muchísima gente. Por eso te lo quiero contar.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · ≈8,4 s · OFERTA 1/2**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Si no hacés nada, mañana va a estar igual, con la tele fuerte otra vez. Tiene 60 días de garantía: si no le baja, te devuelven todo el dinero." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**14 · ≈8,6 s · OFERTA 2/2**
```
[UGC SELFIE SHOT, FEMALE, 33, ARGENTINIAN.] Audioline: "Y hoy está dos por uno con envío gratis. El link está acá abajo, en la tienda oficial. Pero acordate: yo te avisé. **Lo digo con total tranquilidad. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 39

| plano | prompts |
|---|---|
| **c5-P01-FRASCO-HOOK** · hook: mano que muestra el frasco Mentra (mitad de arriba del split) · PRODUCT · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Close-up mano de mujer de pie sosteniendo el frasco de gotero Mentra de frente, la etiqueta al centro, llenando medio cuadro; no mira a cámara, sólo la mano en cuadro. Cocina de día desenfocada. · **Veo:** Static camera. The hand turns the dropper bottle slowly to show the label, then tilts it back to the front. No dialogue. · _t5 planos 1, 2 (de 0,0 a 3,8) · pantalla dividida arriba-abajo: el frasco ocupa la MITAD DE ARRIBA y nuestro a-roll (la mujer en selfie) la de abajo; plano 1 etiqueta de frente, plano 2 etiqueta girada. En edición, sobre la costura del medio: caja blanca «debo advertirte esto» + caja roja «sobre Mentra!!» (texto hook del cliente: «Pitido en el oído: debo advertirte esto sobre Mentra»), 0-3,3 s._ |
| **c5-P03-MANOS-FRASCO** · manos que sostienen el frasco frente a cámara · PRODUCT · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie sosteniendo el frasco de gotero Mentra frente a cámara, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Cocina de día desenfocada. · **Veo:** Static camera. The hands hold the dropper bottle steady and move it slightly closer to the lens. No dialogue. · _t5 plano 3 · 3,8-5,1 s · pantalla completa · VIDEO. Frase: «Escuchame bien, porque esto es una advertencia». Manos de la MISMA MUJER DEL A-ROLL._ |
| **c5-P05-FRASCO-MESADA-MANO** · frasco sobre la mesada con una mano al costado · PRODUCT · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. Close-up del frasco de gotero Mentra de pie sobre una mesada oscura, de frente, llenando el cuadro; una mano de mujer lo toma; no mira a cámara, sólo la mano en cuadro. Cocina blanca desenfocada. · **Veo:** Static camera. The hand slides in from the right and rests on the dropper bottle. No dialogue. · _t5 plano 5 · 6,2-7,3 s · pantalla completa · VIDEO. Frase: «Si le das Mentra…»._ |
| **c5-P06-FRASCO-CLOSE-INCLINADO** · close-up del frasco inclinado en la mano · PRODUCT · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. Close-up del frasco de gotero Mentra inclinado en la mano derecha de una mujer, visto desde arriba, la etiqueta llena el cuadro; no mira a cámara, sólo la mano en cuadro; living de día desenfocado. · **Veo:** Static camera. The hand tilts the dropper bottle a little more toward the lens. No dialogue. · _t5 plano 6 · 7,3-7,9 s · pantalla completa · VIDEO. Frase: «…a tu marido». Plano de 0,6 s: va seguido del 5._ |
| **c5-P09-MARIDO-DUERME** · el marido duerme profundo de lado · ACTING · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, barba corta, acostado de lado en la cama, durmiendo profundo, sereno; no mira a cámara. Dormitorio de día, cortinas claras, lámpara de mesa, luz suave. no text. · **Veo:** Static camera. He breathes slowly, asleep, and shifts his head slightly on the pillow. No dialogue. · _t5 plano 9 · 9,9-10,6 s · pantalla completa · VIDEO. Frase: «puede empezar a dormir de corrido». EL MARIDO = hombre 45 con barba corta, el mismo en todos los clips que lo muestran; en la ref es otro hombre._ |
| **c5-P10-MARIDO-DESPIERTA** · el marido se despierta descansado y se estira · ACTING · entra en [DOLOR 1/4] | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, barba corta, sentado al borde de la cama estirando los brazos hacia arriba, descansado y sonriente; no mira a cámara. Dormitorio luminoso de mañana, cortinas claras. no text. · **Veo:** Static camera. He sits on the edge of the bed and stretches both arms up, smiling, rested. No dialogue. · _t5 plano 10 · 10,6-11,5 s · pantalla completa · VIDEO. Frase: «Sí, toda la noche…». Ráfaga con 9, 11 y 12._ |
| **c5-P11-MARIDO-PERFIL-VENTANA** · perfil del marido junto a la ventana, respira hondo · ACTING · entra en [DOLOR 1/4] | **Nanobanana:** ugc, iphone shot. Primer plano de perfil: hombre argentino 45 años, barba corta, de pie junto a una ventana con cortina clara, ojos cerrados, respira hondo, relajado; de perfil, no mira a cámara. Luz de mañana. no text. · **Veo:** Static camera. He lifts his chin slightly and breathes in deeply, relaxed, eyes closed. No dialogue. · _t5 plano 11 · 11,5-12,8 s · pantalla completa · VIDEO. Frase: «sin levantarse a las tres…»._ |
| **c5-P12-DESPERTADOR** · reloj despertador sin sonar en la mesita · ACTING · entra en [DOLOR 1/4] | **Nanobanana:** ugc, iphone shot. Close-up de un reloj despertador analógico de agujas sobre una mesita de luz, junto a un vaso de agua; la luz de la mañana entra por la cortina clara; nadie en cuadro. no text. · **Veo:** Static camera. Morning light slowly brightens across the alarm clock; nothing else moves. No dialogue. · _t5 plano 12 · 12,8-14,4 s · pantalla completa · VIDEO. Frase: «…a dar vueltas por la casa» (la noche se cuenta, no se muestra). El plano 12 de la ref es el marido taladrando madera; ese contenido va en c5-P27._ |
| **c5-P15-OIDO-3D** · render 3d: ondas de sonido entrando al oído · 3D DIGITAL · entra en [DOLOR 1/4] | **Nanobanana:** Render 3d: sección del oído humano, ondas de sonido luminosas que entran por el canal auditivo hasta el oído interno, fondo oscuro azulado. no text. · **Veo:** Slow push-in. Glowing sound waves travel along the ear canal toward the inner ear. No dialogue. · _t5 plano 15 · 15,8-17,4 s · INSERT sobre nuestro a-roll (en la ref: recuadro a ~33-65 % de alto y ~13-89 % de ancho, debajo del mentón, sobre el pecho de la mujer; la frase es «Segundo, puede empezar a escuchar…») · VIDEO._ |
| **c5-P17-HERMANA-MESA** · dos mujeres charlan en la mesa y el marido escucha al fondo · ACTING · entra en [DOLOR 2/4] | **Nanobanana:** ugc, iphone shot. Mujer argentina 40 años y su hermana conversan sentadas a la mesa del comedor; al fondo, un hombre argentino 45 años escucha atento; nadie mira a cámara, animados. Living de día, luz de ventana. no text. · **Veo:** Static camera. The two women chat animatedly; the man in the background turns his head toward them, listening. No dialogue. · _t5 plano 17 · 18,8-20,1 s · pantalla completa · VIDEO (el detector dice pip; el cuadro muestra pantalla completa). Frase: «…lo que hablás con tu hermana»._ |
| **c5-P18-MARIDO-ATENTO** · primer plano del marido escuchando atento en la mesa · ACTING · entra en [DOLOR 2/4] | **Nanobanana:** ugc, iphone shot. Primer plano: hombre argentino 45 años, barba corta, sentado a la mesa, la cabeza ladeada escuchando atento con una sonrisa; no mira a cámara, content. Comedor de día. no text. · **Veo:** Static camera. He tilts his head, listening closely, and smiles at what he hears. No dialogue. · _t5 plano 18 · 20,1-21,1 s · pantalla completa · VIDEO. Frase: «Se terminó el «¿qué?»…»._ |
| **c5-P21-MARIDO-APAGA-TELE** · el marido apunta el control a la tele y la apaga · ACTING · entra en [DOLOR 2/4] | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, barba corta, sentado en el sillón del living apuntando el control remoto a la tele, que queda apagada; no mira a cámara, tranquilo. Luz de día por la ventana. no text. · **Veo:** Static camera. He points the remote at the TV; the screen turns off and he relaxes into the couch. No dialogue. · _t5 plano 21 · 23,0-24,5 s · pantalla completa · VIDEO. Frase: «se puede animar a apagar la tele para dormir»._ |
| **c5-P22-MANO-CONTROL** · close-up de la mano que aprieta el botón rojo del control · ACTING · entra en [DOLOR 2/4] | **Nanobanana:** Close-up manos de hombre sentado apretando el botón rojo de un control remoto; no mira a cámara, sólo las manos en cuadro. Living de día desenfocado. no text. · **Veo:** Static camera. A thumb presses the red button on the remote and holds it for a moment. No dialogue. · _t5 plano 22 · 24,5-27,0 s · pantalla completa · VIDEO. Plano de 2,5 s en la ref; acá cubre el final de la frase de la tele apagada._ |
| **c5-P23-LIVING-SILENCIO** · living en silencio, el marido lee con la tele apagada · ACTING · entra en [DOLOR 3/4] | **Nanobanana:** ugc, iphone shot. Plano medio del living de día: hombre argentino 45 años, barba corta, sentado en el sillón leyendo un libro, tele apagada al fondo; no mira a cámara, sereno. no text. · **Veo:** Static camera. He turns a page of the book, calm; dust floats in the window light. No dialogue. · _t5 plano 23 · 27,0-28,9 s · pantalla completa · VIDEO. Frase: «¿Te imaginás el silencio? Aterrador»._ |
| **c5-P25-MAL-HUMOR-DIVIDIDO** · dividido en dos: mal humor al despertar / sonriente · ACTING · entra en [DOLOR 3/4] | **Nanobanana:** ugc, iphone shot. Imagen dividida en dos mitades verticales por una línea blanca: izquierda, hombre argentino 45 años acostado, ceño fruncido y molesto; derecha, el mismo hombre sentado en la cama, sonriente y estirándose. No mira a cámara. no text. · **Veo:** Static camera. Both halves move at once: on the left he grumbles in bed, on the right he sits up smiling. No dialogue. · _t5 plano 25 · 29,8-31,2 s · pantalla completa · VIDEO, dos paneles verticales (antes/después) con línea blanca al medio (en la ref: torso con panza antes/después). Frase: «puede dejar de levantarse de mal humor»._ |
| **c5-P27-MARIDO-TALADRA** · el marido taladra una tabla con ganas, de mañana · ACTING · entra en [DOLOR 3/4] | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, barba corta, de pie taladrando una tabla en la mesa de trabajo del garaje de su casa, sonriente y concentrado; no mira a cámara. Luz de mañana por la ventana. no text. · **Veo:** Static camera. He drills into the plank with a smile, sawdust falling, then checks his work. No dialogue. · _t5 plano 27 · 33,6-34,8 s · pantalla completa · VIDEO. Frase: «y tener ganas de hacer cosas a la mañana». Contenido tomado del plano 12 de la ref (taladro), ubicado acá por nuestra frase._ |
| **c5-P28-MARIDO-CAFE** · el marido sonríe con la taza de café en la cocina · ACTING · entra en [DOLOR 4/4] | **Nanobanana:** ugc, iphone shot. Primer plano: hombre argentino 45 años, barba corta, de pie, sonriendo con una taza de café en la cocina, un hombro desenfocado en primer plano; no mira a cámara, content. Luz de mañana. no text. · **Veo:** Static camera, subtle motion. He smiles and lifts the cup a little. No dialogue. · _t5 plano 28 · 34,8-35,8 s · pantalla completa · VIDEO. En la ref es FOTO con zoom leve: el zoom va en edición. Frase: «Sí, a la mañana»._ |
| **c5-P30-MANOS-LLAVES** · manos que toman las llaves junto a la puerta · ACTING · entra en [DOLOR 4/4] | **Nanobanana:** Close-up manos de hombre de pie tomando las llaves de un gancho junto a la puerta de entrada; no mira a cámara, sólo las manos en cuadro. Interior de día. no text. · **Veo:** Static camera. A hand lifts the keys from the hook and closes around them. No dialogue. · _t5 plano 30 · 37,4-38,7 s · pantalla completa · VIDEO (el detector dice pip; el cuadro muestra pantalla completa). Frase: «le pueden volver las ganas de salir»._ |
| **c5-P31-MATE-HUMEANTE** · mate humeante que se pasan los amigos · ACTING · entra en [DOLOR 4/4] | **Nanobanana:** ugc, iphone shot. Close-up de un mate humeante con bombilla sobre la mesa del living; al fondo desenfocado, manos de amigos que se pasan el mate. Luz cálida de día. no text. · **Veo:** Static camera. Steam rises from the mate while a hand reaches in and takes it. No dialogue. · _t5 plano 31 · 38,7-39,9 s · pantalla completa · VIDEO. Frase: «de juntarse con amigos»._ |
| **c5-P32-MARIDO-RIE-AMIGOS** · primer plano del marido riéndose entre amigos · ACTING · entra en [DOLOR 4/4] | **Nanobanana:** ugc, iphone shot. Primer plano: hombre argentino 45 años, barba corta, sentado, riéndose de lado, rodeado de amigos desenfocados en un living; de perfil, no mira a cámara, content. Luz cálida de día. no text. · **Veo:** Static camera. He laughs warmly and turns his head toward a friend off-frame. No dialogue. · _t5 plano 32 · 39,9-41,3 s · pantalla completa · VIDEO. Frase: «de ir a lugares con gente». Plano muy cercano, cálido._ |
| **c5-P35-FRASCO-CENTRADO** · frasco Mentra solo sobre la mesada, centrado · PRODUCT · entra en [DOLOR + SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Close-up del frasco de gotero Mentra solo, de pie y centrado sobre una mesada oscura de granito, cámara a la altura del frasco, sin manos; una planta verde desenfocada detrás. Luz de día. · **Veo:** Static camera. The dropper bottle stays still; the plant behind sways very slightly. No dialogue. · _t5 plano 35 · 45,0-46,4 s · pantalla completa · VIDEO. Frase: «si no estás preparada para todo esto»._ |
| **c5-P36-MANOS-GIRAN-FRASCO** · manos que giran el frasco entre ambas manos · PRODUCT · entra en [DOLOR + SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie girando el frasco de gotero Mentra entre ambas manos sobre una mesada oscura; no mira a cámara, sólo las manos en cuadro. · **Veo:** Static camera. Both hands turn the dropper bottle slowly, then set it down. No dialogue. · _t5 plano 36 · 46,4-47,5 s · INSERT en la ref (el cuadro muestra pantalla completa; confirmar con el análisis) · VIDEO. Frase: «no se lo des». Manos de la MISMA MUJER DEL A-ROLL._ |
| **c5-P36b-TELE-FUERTE** · el marido sube el volumen de la tele · ACTING · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, barba corta, sentado en el sillón mirando la tele y subiendo el volumen con el control remoto, tele encendida; no mira a cámara, resignado. Living de día. no text. · **Veo:** Static camera. He presses the remote to raise the volume and leans back with a tired look. No dialogue. · _t5 plano 36 (estilo) · clip extra: el guión es más largo que la ref. Frase: «cada año la tele un poco más fuerte»._ |
| **c5-P36c-MARIDO-TOCA-OREJA** · el marido se toca la oreja, agobiado · ACTING · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Primer plano de perfil: hombre argentino 45 años, barba corta, sentado, toca su oreja con dos dedos, agobiado; de perfil, no mira a cámara. Living de día. no text. · **Veo:** Static camera. He touches his ear with two fingers, frowns and sighs. No dialogue. · _t5 plano 18 (estilo, primer plano de él) · clip extra: el guión es más largo que la ref. Frase: «él cada vez más acostumbrado a vivir con ese pitido»._ |
| **c5-P38-FRASCO-BURBUJAS** · frasco Mentra envuelto en plástico de burbujas, vista desde arriba · PRODUCT · entra en [PRODUCTO 2/3] | **Nanobanana:** ugc, iphone shot. Vista cenital: frasco de gotero Mentra envuelto en plástico de burbujas sobre una mesa de madera clara; hojas verdes en la esquina. Luz de día. · **Veo:** Static camera. The wrapped dropper bottle rests still; a leaf at the corner trembles slightly. No dialogue. · _t5 plano 38 · 50,4-50,8 s · pantalla completa · VIDEO. Frase: «Mentra tiene…». Plano de 0,4 s._ |
| **c5-P39-GINKGO-REAL** · manos con hojas de ginkgo biloba reales · ACTING · entra en [PRODUCTO 2/3] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie sosteniendo hojas de ginkgo biloba verdes en forma de abanico, sobre una mesa de madera clara; no mira a cámara, sólo las manos en cuadro. no text. · **Veo:** Static camera. The hands turn the ginkgo leaves gently toward the light. No dialogue. · _t5 plano 39 · 50,8-52,0 s · INSERT en la ref (manos) · VIDEO. Frase: «ginkgo para el riego del oído». Ginkgo nombrado: clip REAL; o DEL BANCO ingredientes/real/ (hoja de ginkgo real), nunca el 3D dorado._ |
| **c5-P41-MELISA-MANOS** · manos con hojas frescas de melisa · ACTING · entra en [PRODUCTO 2/3] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie sosteniendo hojas frescas de melisa sobre una mesa de madera clara; no mira a cámara, sólo las manos en cuadro. Luz de día. no text. · **Veo:** Static camera. The hands rub a melissa leaf lightly between the fingers. No dialogue. · _t5 plano 41 · 53,0-54,6 s · pantalla completa · VIDEO. Frase: «melisa para la ansiedad y el descanso». Distinto del 39: acá hojas de melisa, sobre madera, plano más abierto._ |
| **c5-P42-NERVIOS-3D** · render 3d: neuronas y fibras nerviosas con impulsos azules · 3D DIGITAL · entra en [PRODUCTO 2/3] | **Nanobanana:** Render 3d: neuronas y fibras nerviosas luminosas conectadas, impulsos azules que viajan por los nervios, sobre fondo oscuro. no text. · **Veo:** Slow push-in. Blue impulses travel along the glowing nerve fibers between the neurons. No dialogue. · _t5 plano 42 · 54,6-55,8 s · pantalla completa · VIDEO. Frase: «B6, B9 y B12» (en la ref, 3D del estómago con moléculas)._ |
| **c5-P43-ANTIOXIDANTES-3D** · render 3d: esferas azules protegiendo el flujo de sangre · 3D DIGITAL · entra en [PRODUCTO 2/3] | **Nanobanana:** Render 3d: glóbulos rojos en un vaso sanguíneo con esferas azules brillantes que recorren el flujo y lo protegen, tonos rojos. no text. · **Veo:** Slow push-in. Blue glowing spheres drift through the red blood cells in the vessel. No dialogue. · _t5 plano 43 · 55,8-57,8 s · pantalla completa · VIDEO. Frase: «vitamina C y selenio»._ |
| **c5-P44-SUBLINGUAL-3D** · render 3d sublingual: gotas que se absorben debajo de la lengua · 3D DIGITAL · entra en [PRODUCTO 3/3] | **Nanobanana:** Render 3d: sección de la boca, gotas rosadas que se absorben debajo de la lengua y pasan a la sangre, fondo oscuro. no text. · **Veo:** Slow push-in. Pink drops sink under the tongue and merge into the bloodstream. No dialogue. · _t5 plano 44 (estilo, mano con cápsula en la ref) · 57,8-58,9 s · pantalla completa · VIDEO. Frase: «Va debajo de la lengua». La pipeta nunca entra a la boca: o DEL BANCO sublingual/._ |
| **c5-P44b-GOTERO-ROSA** · macro del gotero afuera con líquido rosa · PRODUCT · entra en [PRODUCTO 3/3] | **Nanobanana:** ugc, iphone shot. Macro: mano de mujer de pie sosteniendo el gotero de Mentra afuera del frasco, líquido rosa en la pipeta, sin gotas cayendo; no mira a cámara, sólo la mano; el frasco llena medio cuadro detrás, desenfocado. · **Veo:** Macro static shot. The hand holds the dropper still, the pink liquid shimmers in the light. No dialogue. · _t5 plano 44 (macro de mano con el producto) · clip extra: el guión es más largo. Frase: «quince gotas a la mañana y quince a la noche». Manos de la MISMA MUJER DEL A-ROLL._ |
| **c5-P45b-MARIDO-TRANQUILO** · el marido tranquilo en el sillón con una taza · ACTING · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, barba corta, sentado en el sillón con la tele a bajo volumen y una taza en la mano, tranquilo y sonriente; no mira a cámara. Living de día. no text. · **Veo:** Static camera. He takes a sip from the cup, calm, the TV murmuring softly. No dialogue. · _t5 plano 45 (cierre de la lista de beneficios) · clip extra: el guión es más largo. Frase: «Se lo baja»._ |
| **c5-P45c-FRASCO-DESAYUNO** · frasco Mentra en la mesa del desayuno · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Close-up del frasco de gotero Mentra sobre la mesa del comedor, junto a dos tazas de café, de frente, llenando medio cuadro. Luz de mañana por la ventana. · **Veo:** Static camera. Steam rises from the cups beside the dropper bottle. No dialogue. · _t5 plano 44 (estilo producto) · clip extra: el guión es más largo. Frase: «más de 5.000 personas en Argentina»._ |
| **c5-P45d-MANO-VOLUMEN** · mano que sube el volumen del control, tele de fondo · ACTING · entra en [OFERTA 1/2] | **Nanobanana:** Close-up manos de hombre sentado subiendo el volumen con el control remoto; la tele encendida desenfocada al fondo; no mira a cámara, sólo las manos en cuadro. Living de día. no text. · **Veo:** Static camera. A thumb presses the volume button repeatedly. No dialogue. · _t5 plano 22 (estilo, manos con control) · clip extra: el guión es más largo. Frase: «mañana va a estar igual, con la tele fuerte otra vez»._ |
| **c5-P46-FRASCO-NEGRO** · frasco Mentra sobre fondo negro, giro lento · PRODUCT · entra en [OFERTA 1/2] | **Nanobanana:** Close-up del frasco de gotero Mentra de pie, de frente sobre fondo negro, apenas girado, reflejo en el piso oscuro, iluminación de estudio; llena medio cuadro. · **Veo:** Static camera, the dropper bottle rotates slowly; soft rim light. No dialogue. · _t5 planos 46, 47 (de 59,9 a 61,7) · pantalla completa · VIDEO. Frase: «Tiene 60 días de garantía». En el plano 47 de la ref entra un sello metálico «GARANTÍA 30 DÍAS · DEVOLUCIÓN» arriba a la derecha: en edición «60 DÍAS» (no se genera)._ |
| **c5-P48-MANOS-ABREN-CAJA** · manos que abren la tapa de una caja Mentra · PRODUCT · entra en [OFERTA 1/2] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer abriendo la tapa de una caja negra de Mentra sobre una mesa clara; no mira a cámara, sólo las manos en cuadro. Luz de día. · **Veo:** Static camera. A finger lifts the box flap open. No dialogue. · _t5 plano 48 · 61,7-62,8 s · pantalla completa · VIDEO (el detector dice pip; el cuadro muestra pantalla completa). Frase: «si no le baja…»._ |
| **c5-P50-DOS-FRASCOS** · dos frascos Mentra juntos sobre la mesada oscura · PRODUCT · entra en [OFERTA 2/2] | **Nanobanana:** ugc, iphone shot. Close-up de dos frascos de gotero Mentra juntos sobre una mesada oscura, de frente, llenando el cuadro; una mano de mujer apoya uno; no mira a cámara, sólo la mano en cuadro. Cocina de día desenfocada. · **Veo:** Static camera. The hand rests on one of the two dropper bottles. No dialogue. · _t5 plano 50 · 63,8-64,8 s · pantalla completa · VIDEO. Frase: «hoy está dos por uno con envío gratis»._ |
| **c5-P51-FRASCO-CLOSE-BAJO** · close-up del frasco en ambas manos, ángulo bajo · PRODUCT · entra en [OFERTA 2/2] | **Nanobanana:** ugc, iphone shot. Close-up de ambas manos de mujer sosteniendo el frasco de gotero Mentra recto, la etiqueta llena el cuadro, ángulo bajo; no mira a cámara, sólo las manos en cuadro; ventana luminosa desenfocada detrás. · **Veo:** Static camera. The hands hold the dropper bottle steady, the label facing the lens. No dialogue. · _t5 plano 51 · 64,8-65,5 s · pantalla completa · VIDEO. Frase: «en la tienda oficial»._ |
| **c5-P53-ENDCARD** · endcard reciclada · PRODUCT · entra en [OFERTA 2/2] | **Nanobanana:** ENDCARD RECICLADA (no se genera) · **Veo:** — **IMAGEN fija**, no se anima · _t5 plano 53 · 67,1-69,1 s · pantalla completa · endcard: frasco sobre negro con «MENLAB.COM / EXCLUSIVO PARA HOMBRES» abajo. Se recicla una placa Mentra ya hecha (R68 ad7/ad4) con la oferta; no se genera._ |

### B-ROLL DEL BANCO (no se genera) · 2

| plano | clip del banco |
|---|---|
| **c5-P40-OIDO-CAPILARES-3D** · render 3d: sangre que llega al oído interno · 3D DIGITAL · entra en [PRODUCTO 2/3] | **DEL BANCO (no se genera):** `oido/circulacion/r66-c3_blood-vessels-lighting-up.mp4` (6.0 s) — Una animación 3D del oído interno con una hoja de ginkgo que flota y sale del encuadre hacia la derecha. · _t5 plano 40 · 52,0-53,0 s · pantalla completa · VIDEO. Frase: «…para el riego del oído» (en la ref, 3D del cuerpo con puntos azules)._ |
| **c5-P49-FRASCO-MANO-CAJA** · mano que sostiene el frasco inclinado, caja negra al fondo · PRODUCT · entra en [OFERTA 1/2] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` (6.0 s) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina · _t5 plano 49 · 62,8-63,8 s · pantalla completa · VIDEO. Frase: «te devuelven todo el dinero». Manos de la MISMA MUJER DEL A-ROLL._ |

---

## R74 · c6 · 6 · de MenLab — "Tu pitido en el oído no es solo la edad" (3 mentiras, pizarra) · NIVEL PROBLEMA (voz en off masculina + whiteboard animation (sin persona))

Referencia **t6** · VO masculina. · **16 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t6.jpg`_ — t6 @ 0,3 s · pizarra blanca: manos que dibujan con marcador (plano 1 de 58). La voz la pone el avatar «Profesor», que no sale en cuadro.

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t6-P02-LA-EDAD-TACHADA.jpg`_ — **c6-P02-LA-EDAD-TACHADA** · hook: «LA EDAD» tachada sobre la cabeza dibujada · t6 @ 1,8 s (0,6-3 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t6-P03-NO-ESTAS-LOCO.jpg`_ — **c6-P03-NO-ESTAS-LOCO** · hook: se suman «NO ESTÁS LOCO» y «ACOSTUMBRARSE» tachado · t6 @ 4,05 s (3-5,1 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t6-P04-TRES-MENTIRAS-INICIO.jpg`_ — **c6-P04-TRES-MENTIRAS-INICIO** · pizarra «3 MENTIRAS» y la mano termina el globo del muñeco · t6 @ 5,75 s (5,1-6,4 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r74/t6-P05-MUNECO-ENCADENADO.jpg`_ — **c6-P05-MUNECO-ENCADENADO** · muñeco de palo encadenado con globo de pensamiento · t6 @ 8,25 s (6,4-10,1 s)

### PROMPT DE IMAGEN (Nanobanana) — PROFESOR

```
ugc, iphone shot. Hombre argentino 45 años, barba corta, buzo gris, de pie en una oficina luminosa; de frente, mira a cámara, serio. Luz de día. Plano medio. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 16 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Profesor | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Profesor | HOOK + DOLOR | **≈7,1 s** habla · 94 fonemas |
| 3 | Profesor | DOLOR 1/8 | **≈8,4 s** habla · 112 fonemas |
| 4 | Profesor | DOLOR 2/8 | **≈8,4 s** habla · 112 fonemas |
| 5 | Profesor | DOLOR 3/8 | **≈1,8 s** habla · 24 fonemas |
| 6 | Profesor | DOLOR 4/8 | **≈8,4 s** habla · 112 fonemas |
| 7 | Profesor | DOLOR 5/8 | **≈8,4 s** habla · 112 fonemas |
| 8 | Profesor | DOLOR 6/8 | **≈7,2 s** habla · 96 fonemas |
| 9 | Profesor | DOLOR 7/8 | **≈8,4 s** habla · 112 fonemas |
| 10 | Profesor | DOLOR 8/8 | **≈8,4 s** habla · 112 fonemas |
| 11 | Profesor | SEMILLA DE CONSECUENCIA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 12 | Profesor | SEMILLA DE CONSECUENCIA 2/2 | **≈8,4 s** habla · 112 fonemas |
| 13 | Profesor | PRODUCTO + PRUEBA SOCIAL | **≈8,9 s** habla · 119 fonemas |
| 14 | Profesor | OFERTA 1/3 | **≈8,8 s** habla · 117 fonemas |
| 15 | Profesor | OFERTA 2/3 | **≈8,4 s** habla · 112 fonemas |
| 16 | Profesor | OFERTA 3/3 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Tu pitido en el oído no es solo la edad. No es que estás loco. No es que te tenés que acostumbrar. Te explico qué carajo pasa. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈7,1 s · HOOK + DOLOR**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Te voy a destruir tres mentiras que tenés grabadas en la cabeza y que te están arruinando la vida. Mentira uno: es la edad. "Y bueno, tenés sesenta, ¿qué querés?"." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 1/8**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Una mentira enorme. Hay gente de setenta que duerme tranquila, y hay gente de treinta y cinco que no pega un ojo por el zumbido. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR 2/8**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "La edad sola no explica tu pitido. La edad es una excusa cómoda para que nadie te dé bola. Mentira dos: está en tu cabeza. **Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈1,8 s · DOLOR 3/8**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: ""Es psicológico, no le des bola". Otra mentira. El pitido es real: lo escuchás vos y nadie más, pero es real. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · DOLOR 4/8**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y no se va porque lo ignores. Lo que sí pasa es que el estrés y el mal dormir lo suben, y cuanto más lo sufrís, más fuerte lo sentís. **Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · DOLOR 5/8**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Mentira tres: no hay nada para hacer, acostumbrate. La más grande de todas. Te lo dijo el médico, te lo dijo tu familia, te lo dijo internet. **Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈7,2 s · DOLOR 6/8**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y la mitad es verdad: cura no tiene, y el que te promete eliminarlo te miente. Pero "no hay nada para hacer" es mentira, ni en pedo. **Fijate bien en esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · DOLOR 7/8**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Entonces, ¿qué carajo pasa? Pasa que te mandaron a convivir con eso, y vos te lo creíste. Y el resultado es pitido todo el día. **No es un detalle menor.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,4 s · DOLOR 8/8**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "A la mañana, antes que el despertador. A la noche, cuando apagás la luz. Aunque te cuides, aunque duermas con la tele prendida, aunque hagas todo bien." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈8,4 s · SEMILLA DE CONSECUENCIA 1/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y mientras te lo creés, el pitido se instala: el cerebro se acostumbra a escucharlo, y cada mes cuesta más bajarlo. **Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈8,4 s · SEMILLA DE CONSECUENCIA 2/2**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "¿Cómo puede ser que haya gente con zumbido hace veinte años que hoy duerme de corrido, y vos sigas dando vueltas hasta las tres? **Vale la pena saberlo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · ≈8,9 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Eliminarlo no se puede, bajarlo sí. Y miles lo bajan con un gotero sublingual: Mentra. Más de 5.000 personas en Argentina ya lo usan para bajarlo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**14 · ≈8,8 s · OFERTA 1/3**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "No es solo la edad, no es tu cabeza, y acostumbrarte no es la única salida. Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**15 · ≈8,4 s · OFERTA 2/3**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Tiene 60 días de garantía: si no notás que baja, te devuelven todo el dinero. **Es una de esas cosas que conviene saber. Y no lo digo por decir.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**16 · ≈8,4 s · OFERTA 3/3**
```
[UGC, MALE, 45, ARGENTINIAN.] Audioline: "Y hoy está dos por uno con envío gratis. El link está acá abajo. Dejá de creer mentiras y andá al problema real. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 52

| plano | prompts |
|---|---|
| **c6-P01-OREJA-ONDAS** · hook: cabeza de perfil con ondas saliendo de la oreja · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca una cabeza de perfil con tres líneas ondeadas saliendo de la oreja; no mira a cámara, sólo las manos en cuadro. Rótulo «PITIDO»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws a new wavy line next to the ear on the whiteboard. No dialogue. · _t6 plano 1 · 0,0-0,6 s · pantalla completa: la pizarra llena el cuadro vertical, el antebrazo entra desde abajo-derecha (el análisis lo marca insert, el cuadro no tiene recuadro) · VIDEO: dibujo en vivo, la mano traza una línea nueva (en la ref torso con panza dibujado en línea fina; acá cabeza de perfil con oreja)._ |
| **c6-P02-LA-EDAD-TACHADA** · hook: «LA EDAD» tachada sobre la cabeza dibujada · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca una cabeza de perfil con oreja, y encima el rótulo tachado con una X grande; no mira a cámara, sólo las manos en cuadro. Rótulo «LA EDAD»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand crosses out the written words with a big X and moves to the right. No dialogue. · _t6 plano 2 · 0,6-3,0 s · pantalla completa (pizarra llena el cuadro, mano entra desde la derecha) · VIDEO. En la ref: torso con panza y «LA EDAD» tachada arriba de la cabeza; la mano termina un trazo. Subtítulo del estándar de la casa (no copiar la caja blanca de la ref)._ |
| **c6-P03-NO-ESTAS-LOCO** · hook: se suman «NO ESTÁS LOCO» y «ACOSTUMBRARSE» tachado · 3D DIGITAL · entra en [HOOK] · **= SOBRE LA IMAGEN «c6-P02-LA-EDAD-TACHADA»** | **Nanobanana:** Sobre «c6-P02-LA-EDAD-TACHADA»: la mano escribe a la izquierda el rótulo «NO ESTÁS LOCO» y a la derecha «ACOSTUMBRARSE» tachado con X. TEXTO SIEMPRE EN ESPAÑOL; los rótulos dicen EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. · **Veo:** Static camera. The hand writes the words on both sides of the drawn head. No dialogue. · _t6 plano 3 · 3,0-5,1 s · pantalla completa · VIDEO: la misma pizarra que avanza; en la ref suma «LA COMIDA» y «LA GENÉTICA» tachadas a los lados del torso._ |
| **c6-P04-TRES-MENTIRAS-INICIO** · pizarra «3 MENTIRAS» y la mano termina el globo del muñeco · 3D DIGITAL · entra en [HOOK + DOLOR] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca limpia el título grande y un muñeco de palo sonriente con globo de pensamiento; no mira a cámara, sólo las manos en cuadro. Rótulo «3 MENTIRAS»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws icons inside the thought bubble above the stick figure. No dialogue. · _t6 plano 4 · 5,1-6,4 s · pantalla completa · VIDEO: en la ref el muñeco de palo ya está y la mano dibuja reloj, ADN y cubiertos en el globo._ |
| **c6-P05-MUNECO-ENCADENADO** · muñeco de palo encadenado con globo de pensamiento · 3D DIGITAL · entra en [HOOK + DOLOR] · **= SOBRE LA IMAGEN «c6-P04-TRES-MENTIRAS-INICIO»** | **Nanobanana:** Sobre «c6-P04-TRES-MENTIRAS-INICIO»: el muñeco de palo atado con cadenas y tres candados, con un globo de pensamiento con reloj, cabeza con signo de pregunta y señal de prohibido. Rótulos «3 MENTIRAS» y «ARRUINANDO TU VIDA»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand writes the label under the chained figure. No dialogue. · _t6 plano 5 · 6,4-10,1 s · pantalla completa (el análisis lo marca insert; el cuadro es la pizarra entera) · VIDEO, 3,7 s. En la ref: muñeco con cadenas y candados, «ARRUINANDO TU VIDA» escrito abajo, la mano termina de escribir._ |
| **c6-P06-PIZARRA-LIMPIA-OVALO** · pizarra limpia: la mano empieza el óvalo de «MENTIRA 1» · 3D DIGITAL · entra en [HOOK + DOLOR] | **Nanobanana:** Pizarra blanca limpia llena el cuadro; el antebrazo de un hombre de pie entra desde la derecha y traza con marcador rojo el dibujo de un arco ovalado grande arriba; no mira a cámara, sólo la mano en cuadro. no text. · **Veo:** Static camera. The hand starts drawing a large oval on the clean whiteboard. No dialogue. · _t6 plano 6 · 10,1-11,0 s · pantalla completa · VIDEO. En la ref ya se ve «MENTIRA 1» escrito y la mano abre el óvalo alrededor; en edición el texto «MENTIRA 1» se arma con el clip siguiente._ |
| **c6-P07-MENTIRA-1** · pizarra «MENTIRA 1» con reloj y «ES LA EDAD» · 3D DIGITAL · entra en [HOOK + DOLOR] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un óvalo con un título, un reloj de pared y una flecha hacia un texto; no mira a cámara, sólo las manos en cuadro. Rótulos «MENTIRA 1» y «ES LA EDAD»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the clock hands, then writes the second label. No dialogue. · _t6 plano 7 · 11,0-12,1 s · pantalla completa (el análisis lo marca insert; el cuadro es pizarra entera) · VIDEO: la mano dibuja el reloj en A y escribe «ES LA EDAD» en B._ |
| **c6-P08-SESENTA-ANIOS** · globo grande tachado y muñeco de palo con rayitas «60 AÑOS» · 3D DIGITAL · entra en [HOOK + DOLOR] · **= SOBRE LA IMAGEN «c6-P07-MENTIRA-1»** | **Nanobanana:** Sobre «c6-P07-MENTIRA-1»: debajo, un globo de diálogo grande con la frase «Y BUENO, ¿QUÉ QUERÉS?» tachado con una X, y un muñeco de palo con rayitas alrededor. Rótulo «60 AÑOS»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand crosses out the speech bubble with a big X. No dialogue. · _t6 plano 8 · 12,1-15,1 s (mitad de 6 s; el plano dura más de 4 s) · pantalla completa · VIDEO. En la ref: sobre la pizarra de «MENTIRA 1» se suma el globo «Y BUENO, TENÉS 40, ¿QUÉ QUERÉS?» tachado y el muñeco «50 AÑOS»._ |
| **c6-P08b-QUE-QUERES** · muñeco de palo encogido de hombros con rayitas · 3D DIGITAL · entra en [HOOK + DOLOR] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un muñeco de palo encogido de hombros con rayitas alrededor y dos signos de pregunta; no mira a cámara, sólo las manos en cuadro. Rótulo «¿QUÉ QUERÉS?»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the shrugging figure and writes the label. No dialogue. · _t6 plano 8 · 15,1-18,1 s · 2.º clip del mismo plano (tope 4 s) · pantalla completa · VIDEO._ |
| **c6-P09-SETENTA-Y-TREINTA-Y-CINCO** · dos muñecos: uno de 70 durmiendo, otro de 35 despierto con ondas · 3D DIGITAL · entra en [DOLOR 1/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca dos muñecos de palo sonrientes: uno durmiendo con zzz y otro sentado, ojos abiertos, ondas en la oreja; no mira a cámara, sólo las manos en cuadro. Rótulos «70» y «35»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the second figure beside the first one. No dialogue. · _t6 planos 9, 10 (de 18,1 a 20,6) · ráfaga de 2 planos de la misma pizarra: «35 AÑOS» con el muñeco de palo y la mano que dibuja un reloj al lado · pantalla completa · VIDEO._ |
| **c6-P11-EDAD-NO-EXPLICA** · reloj tachado y frase «LA EDAD NO EXPLICA TU PITIDO» · 3D DIGITAL · entra en [DOLOR 2/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un muñeco de palo, un reloj tachado con X grande y debajo una frase en dos renglones; no mira a cámara, sólo las manos en cuadro. Rótulo «LA EDAD NO EXPLICA TU PITIDO»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand finishes writing the sentence under the crossed clock. No dialogue. · _t6 plano 11 · 20,6-22,4 s · pantalla completa · VIDEO. En la ref: «LA EDAD NO DETERMINA TU PANZA» en dos renglones debajo del muñeco y el reloj tachado._ |
| **c6-P12-EXCUSA-COMODA** · sillón «EXCUSA CÓMODA» con flecha hacia abajo · 3D DIGITAL · entra en [DOLOR 2/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un muñeco de palo feliz con rayitas arriba, un sillón dibujado y una flecha doble hacia abajo; no mira a cámara, sólo las manos en cuadro. Rótulos «EXCUSA CÓMODA» y «PARA QUE NADIE TE DÉ BOLA»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the armchair and the double arrow. No dialogue. · _t6 plano 12 · 22,4-25,1 s (mitad de 5,4 s) · pantalla completa (el análisis lo marca insert; el cuadro es pizarra entera) · VIDEO. En la ref: muñeco de 45 años con rayitas, otro de 30 triste, sillón «EXCUSA CÓMODA» y «PARA NO HACER» con flecha curva._ |
| **c6-P12b-NADIE-TE-DA-BOLA** · muñeco solo con otros de espaldas · 3D DIGITAL · entra en [DOLOR 2/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un muñeco de palo triste solo a la izquierda y tres muñecos de espaldas a la derecha; no mira a cámara, sólo las manos en cuadro. Rótulo «SOLO»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the three figures turning their backs. No dialogue. · _t6 plano 12 · 25,1-27,8 s · 2.º clip del mismo plano (tope 4 s) · pantalla completa · VIDEO._ |
| **c6-P13-MENTIRA-2-EN-TU-CABEZA** · óvalo «MENTIRA 2» y cabeza con «ESTÁ EN TU CABEZA» · 3D DIGITAL · entra en [DOLOR 2/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca limpia un óvalo con un título y debajo el ícono de una cabeza con un rayo; no mira a cámara, sólo las manos en cuadro. Rótulos «MENTIRA 2» y «ESTÁ EN TU CABEZA»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand closes the oval, then draws the head icon and writes the second label. No dialogue. · _t6 planos 13, 14 (de 27,8 a 30,3) · plano 13 pizarra limpia con el óvalo «MENTIRA 2» (la mano lo cierra), plano 14 ya con el ícono del ADN y «ES GENÉTICO» · pantalla completa · VIDEO._ |
| **c6-P15-NO-LE-DES-BOLA** · cabeza con globo grande «ES PSICOLÓGICO» · 3D DIGITAL · entra en [DOLOR 3/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un óvalo con un título, una cabeza y tres muñecos de palo en fila con un globo; no mira a cámara, sólo las manos en cuadro. Rótulos «MENTIRA 2» y «ES PSICOLÓGICO»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the third figure and its bubble. No dialogue. · _t6 plano 15 · 30,3-33,2 s · pantalla completa (el análisis lo marca insert; el cuadro es pizarra entera) · VIDEO. En la ref: «MENTIRA 2», ADN «ES GENÉTICO» y un árbol de muñecos (abuelo, padre, hijo) unidos a otro ADN._ |
| **c6-P16-OTRA-MENTIRA** · cabeza tachada con flecha hacia «NO LE DES BOLA» · 3D DIGITAL · entra en [DOLOR 3/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca limpia el ícono de una cabeza tachado con dos trazos gruesos y una flecha gruesa a la derecha; no mira a cámara, sólo las manos en cuadro. Rótulo «NO LE DES BOLA»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand writes the first letters next to the arrow. No dialogue. · _t6 plano 16 · 33,2-34,4 s · pantalla completa · VIDEO. En la ref: ADN tachado, flecha gruesa y «HÁBITOS» que se escribe._ |
| **c6-P17-PITIDO-ES-REAL** · oreja con ondas grandes «ES REAL» · 3D DIGITAL · entra en [DOLOR 3/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca una oreja grande con ondas gruesas, un muñeco de palo que la escucha solo y una luna; no mira a cámara, sólo las manos en cuadro. Rótulo «ES REAL»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand thickens the sound waves with the marker. No dialogue. · _t6 plano 17 · 34,4-38,1 s · pantalla completa · VIDEO. En la ref: ADN tachado, «HÁBITOS» y un muñeco viejo con luna, rayo y pulso dibujados._ |
| **c6-P18-IGNORARLO** · muñeco tapándose la oreja y las ondas siguen · 3D DIGITAL · entra en [DOLOR 4/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un muñeco de palo que se tapa la oreja con la mano y ondas que siguen saliendo; no mira a cámara, sólo las manos en cuadro. Rótulo «IGNORARLO»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand adds waves leaking past the covering hand. No dialogue. · _t6 planos 18, 19 (de 38,1 a 41,0) · ráfaga de 2 planos de la misma pizarra: «VIEJO» con muñeco, luna y rayo, y la mano suma una gráfica · pantalla completa · VIDEO._ |
| **c6-P20-ESTRES-Y-MAL-DORMIR** · rayo «ESTRÉS» y luna con zzz «MAL DORMIR» junto a la oreja · 3D DIGITAL · entra en [DOLOR 4/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un rayo grande, una luna con zzz y una oreja con ondas, y una flecha gruesa hacia arriba; no mira a cámara, sólo las manos en cuadro. Rótulos «ESTRÉS» y «MAL DORMIR»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the arrow pushing upward. No dialogue. · _t6 planos 20, 21 (de 41,0 a 44,7) · dos planos de la misma pizarra (gráfica «CORTISOL ALTO» y «COPIASTE ESTOS PATRONES») · pantalla completa · VIDEO._ |
| **c6-P22-MENTIRA-3-ACOSTUMBRATE** · pizarra limpia: óvalo «MENTIRA 3», piedra y «ACOSTUMBRATE» · 3D DIGITAL · entra en [DOLOR 5/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca limpia un óvalo con un título, un ícono de piedra pesada y una frase escrita al lado; no mira a cámara, sólo las manos en cuadro. Rótulos «MENTIRA 3» y «ACOSTUMBRATE»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand writes the title first, then draws the stone and the phrase. No dialogue. · _t6 planos 22, 23 (de 44,7 a 47,4) · plano 22 pizarra limpia donde se escribe «MENTIRA», plano 23 ya el óvalo «MENTIRA 3» con ícono de cubiertos y «ES QUE COMÉS MUCHO» · pantalla completa · VIDEO._ |
| **c6-P24-MEDICO-FAMILIA-INTERNET** · tres muñecos con globos de diálogo y subrayado · 3D DIGITAL · entra en [DOLOR 5/8] · **= SOBRE LA IMAGEN «c6-P22-MENTIRA-3-ACOSTUMBRATE»** | **Nanobanana:** Sobre «c6-P22-MENTIRA-3-ACOSTUMBRATE»: debajo, tres muñecos de palo en fila con globo de diálogo y una línea subrayada. Rótulos «MÉDICO», «FAMILIA» e «INTERNET»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the three figures one after another and underlines. No dialogue. · _t6 planos 24, 25 (de 47,4 a 50,0) · mismo pizarrón que avanza: en la ref «LA MÁS GRANDE DE TODAS» subrayado, después otra pizarra con muñeco · pantalla completa · VIDEO._ |
| **c6-P26-MITAD-VERDAD** · vendedor de palo con globo «ELIMINARLO» tachado · 3D DIGITAL · entra en [DOLOR 6/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un vendedor de palo con sombrero que sostiene un plato, y un globo con la palabra tachada; no mira a cámara, sólo las manos en cuadro. Rótulos «MITAD VERDAD» y «ELIMINARLO»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand crosses out the word in the vendor's bubble. No dialogue. · _t6 planos 26, 27 (de 50,0 a 53,3) · en la ref muñeco de palo con plato y pajarito «COMO UN PAJARITO» y flecha «PANZA DE BARRIL» · pantalla completa · VIDEO._ |
| **c6-P28-NADA-PARA-HACER-TACHADO** · «NADA PARA HACER» escrito a mano y tachado · 3D DIGITAL · entra en [DOLOR 6/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca brillante una frase escrita en dos renglones, y una flecha a la derecha; no mira a cámara, sólo las manos en cuadro. Rótulo «NADA PARA HACER»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand writes the sentence and draws the arrow. No dialogue. · _t6 plano 28 · 53,3-54,6 s · pantalla completa: pizarra brillante con reflejos, sólo texto escrito a mano («SI FUERA SOLO LA COMIDA → TODOS FLACOS») · VIDEO._ |
| **c6-P29-SI-HAY-SALIDA** · fila de muñecos de palo y puerta abierta «SÍ HAY SALIDA» · 3D DIGITAL · entra en [DOLOR 6/8] · **= SOBRE LA IMAGEN «c6-P28-NADA-PARA-HACER-TACHADO»** | **Nanobanana:** Sobre «c6-P28-NADA-PARA-HACER-TACHADO»: debajo, la mano dibuja una puerta abierta con una flecha de salida y una fila de tres muñecos de palo; escribe «SÍ HAY SALIDA». TEXTO SIEMPRE EN ESPAÑOL; el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. · **Veo:** Static camera. The hand draws the open door and the arrow. No dialogue. · _t6 plano 29 · 54,6-57,6 s · pantalla completa · VIDEO. En la ref la mano dibuja una fila de muñecos de palo con comida debajo del texto._ |
| **c6-P30-QUE-PASA** · texto grande escrito a mano «¿QUÉ PASA ENTONCES?» · 3D DIGITAL · entra en [DOLOR 7/8] | **Nanobanana:** Close-up manos de hombre de pie escriben con marcador negro sobre pizarra blanca limpia una pregunta grande en la parte de arriba, en dos renglones, sin dibujos; no mira a cámara, sólo las manos en cuadro. Rótulos «¿QUÉ PASA» y «ENTONCES?»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand writes the question in large letters. No dialogue. · _t6 planos 30, 31 (de 57,6 a 60,4) · dos planos de la misma pizarra: «¿QUÉ CARAJO ES ENTONCES?» escrito a mano grande y debajo «SON LAS HORMONAS» · pantalla completa · VIDEO._ |
| **c6-P32-A-CONVIVIR** · gráfico de picos con oreja y flecha «A CONVIVIR» · 3D DIGITAL · entra en [DOLOR 7/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca una línea de picos que sube, una oreja con ondas y un muñeco de palo atado a ella; no mira a cámara, sólo las manos en cuadro. Rótulo «A CONVIVIR»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the rising line and writes the label. No dialogue. · _t6 plano 32 · 60,4-61,8 s · pantalla completa (el análisis lo marca insert; el cuadro es pizarra entera: gráfica de picos «CORTISOL ALTO» a la izquierda) · VIDEO._ |
| **c6-P33-TODO-EL-DIA** · reloj de pared cubierto de ondas «TODO EL DÍA» · 3D DIGITAL · entra en [DOLOR 7/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un reloj grande de pared cubierto por líneas ondeadas, y una flecha gruesa hacia un rótulo; no mira a cámara, sólo las manos en cuadro. Rótulo «TODO EL DÍA»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand fills the clock with wavy lines. No dialogue. · _t6 plano 33 · 61,8-64,6 s · pantalla completa · VIDEO. En la ref: la gráfica con flecha gruesa hacia un torso y «GUARDÁ TODO COMO GRASA ACÁ»._ |
| **c6-P34-DESPERTADOR** · despertador y cama con ondas · 3D DIGITAL · entra en [DOLOR 8/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un despertador con timbres sobre una cama deshecha, con una oreja y ondas; no mira a cámara, sólo las manos en cuadro. Rótulo «MAÑANA»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the alarm bells vibrating. No dialogue. · _t6 plano 34 · 64,6-66,6 s · pantalla completa (el análisis lo marca insert; el cuadro es pizarra entera, la ref suma una gráfica de «TESTOSTERONA BAJA»)· VIDEO._ |
| **c6-P35-APAGAS-LA-LUZ** · velador apagado y muñeco acostado con ondas · 3D DIGITAL · entra en [DOLOR 8/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un velador apagado y un muñeco de palo acostado con ondas saliendo de la oreja, en línea fina; no mira a cámara, sólo las manos en cuadro. Rótulo «APAGÁS LA LUZ»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the waves above the lying figure. No dialogue. · _t6 plano 35 · 66,6-70,4 s · pantalla completa · VIDEO. En la ref: torso masculino de perfil en línea fina con flechas y un plato._ |
| **c6-P36-TODO-BIEN** · televisor con ondas y tilde «TODO BIEN» · 3D DIGITAL · entra en [DOLOR 8/8] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un televisor encendido, una oreja con ondas al lado, íconos chicos y una tilde grande; no mira a cámara, sólo las manos en cuadro. Rótulo «TODO BIEN»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the big check mark. No dialogue. · _t6 plano 36 · 70,4-74,6 s (4,2 s: acelerar hasta 1,07× si no entra) · pantalla completa · VIDEO. En la ref: «EL RESULTADO» arriba, torso de perfil con panza e íconos de pesas y plato con flechas._ |
| **c6-P37-SE-INSTALA** · cronómetro tachado y pitido que se instala «SE INSTALA» · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca limpia una cabeza de perfil con raíces que crecen desde la oreja hacia adentro, con ícono de cronómetro; no mira a cámara, sólo las manos en cuadro. Rótulo «SE INSTALA»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws roots growing inward from the ear. No dialogue. · _t6 planos 37, 38 (de 74,6 a 77,9) · dos planos de manos: cronómetro con «NO ES LA EDAD» tachado, y luego se suman ADN y plato tachados («NO ES LA GENÉTICA») en fila de íconos · pantalla completa · VIDEO._ |
| **c6-P39-SE-ACOSTUMBRA** · fila de tres íconos tachados y cerebro «SE ACOSTUMBRA» · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca una fila de tres íconos tachados (reloj, cabeza, piedra), una línea y debajo un cerebro con ondas; no mira a cámara, sólo las manos en cuadro. Rótulo «SE ACOSTUMBRA»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the brain under the line of icons. No dialogue. · _t6 plano 39 · 77,9-81,0 s · pantalla completa · VIDEO. En la ref: tres íconos tachados con rótulos «NO ES LA EDAD / LA GENÉTICA / LA COMIDA», línea y «SON LAS HORMONAS» en letra grande._ |
| **c6-P40-CADA-MES** · rayo grande y luna con zzz, escalera «CADA MES» · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca una escalera empinada con un muñeco de palo subiendo con esfuerzo, una luna con zzz al lado; no mira a cámara, sólo las manos en cuadro. Rótulos «CADA MES» y «MÁS CUESTA»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the next step of the staircase. No dialogue. · _t6 plano 40 · 81,0-82,4 s · pantalla completa (el análisis lo marca insert; el cuadro es pizarra entera: rayo «ESTRÉS» arriba, luna con zzz y «MAL SUEÑO» abajo) · VIDEO._ |
| **c6-P41b-VEINTE-ANIOS-DUERME** · muñeco que duerme con «20 AÑOS» y ondas chicas · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un muñeco de palo sonriente durmiendo de corrido en una cama, con ondas muy chicas y un calendario; no mira a cámara, sólo las manos en cuadro. Rótulos «20 AÑOS» y «DUERME»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the sleeping figure and the small calendar. No dialogue. · _t6 estilo de los planos 8 y 9 · clip extra: el guión es más largo (la ref no tiene este tramo) · 3 s · pantalla completa · VIDEO._ |
| **c6-P41c-VOS-DANDO-VUELTAS** · muñeco que da vueltas en la cama con flecha circular · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** Close-up manos de hombre de pie dibujan con marcador negro sobre pizarra blanca un muñeco de palo triste dando vueltas en la cama con flechas circulares y un reloj; no mira a cámara, sólo las manos en cuadro. Rótulo «¿Y VOS?»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The hand draws the circular arrows around the figure. No dialogue. · _t6 estilo de los planos 9 y 35 · clip extra: el guión es más largo · 3 s · pantalla completa · VIDEO._ |
| **c6-P42-BAJARLO-SI** · frasco Mentra grande y óvalo «BAJARLO SÍ» escrito encima · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** Close-up de pizarra blanca de frente. Frasco de gotero Mentra grande centrado, llenando medio cuadro; arriba, la mano de un hombre tranquilo traza con marcador verde un óvalo dibujado con la frase; no mira a cámara, sólo la mano. Rótulo «BAJARLO SÍ»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand writes the phrase inside the oval above it. No dialogue. · _t6 planos 41, 42, 43 (de 82,4 a 83,8) · tres planos cortos de la misma imagen: el frasco ya está compuesto en el centro de la pizarra desde el plano 41, el título «MENLAB ARREGLA LAS HORMONAS» se escribe y la mano lo encierra en un óvalo · pantalla completa · VIDEO (frasco quieto, la mano dibuja)._ |
| **c6-P44-GOTERO-SUBLINGUAL** · frasco Mentra con óvalo «GOTERO SUBLINGUAL» y flechas · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] · **= SOBRE LA IMAGEN «c6-P42-BAJARLO-SI»** | **Nanobanana:** Sobre «c6-P42-BAJARLO-SI»: arriba un óvalo con el rótulo «GOTERO SUBLINGUAL», una flecha curva hacia la izquierda con una oreja con ondas dibujada. TEXTO SIEMPRE EN ESPAÑOL; el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. · **Veo:** Static camera. The bottle stays still while the hand draws the curved arrow and the ear. No dialogue. · _t6 plano 44 · 83,8-85,8 s · pantalla completa · VIDEO. En la ref: óvalo «MENLAB ARREGLA LAS HORMONAS» con flechas a «MAGNESIO» y «ZINC» a los costados del frasco._ |
| **c6-P45-FRASCO-MENTRA** · frasco Mentra con oreja de ondas grandes «PITIDO ALTO» · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** Close-up de pizarra blanca de frente. Frasco de gotero Mentra centrado llenando medio cuadro; a la izquierda un dibujo a marcador de oreja con ondas rojas grandes y una flecha verde hacia el frasco; la mano dibuja a la derecha. Rótulo «PITIDO ALTO»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws beside it. No dialogue. · _t6 plano 45 · 85,8-88,1 s (mitad de 4,6 s) · pantalla completa · VIDEO. En la ref: frasco al centro con dibujos a ambos lados («COR TISOL ↓ DEJA DE GUARDAR TODO» / «VUELVE LA ENERGÍA»), la mano grande tapa parte del frasco._ |
| **c6-P45b-DEBAJO-DE-LA-LENGUA** · frasco Mentra con boca de perfil y flecha debajo de la lengua · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] · **= SOBRE LA IMAGEN «c6-P45-FRASCO-MENTRA»** | **Nanobanana:** Sobre «c6-P45-FRASCO-MENTRA»: a la derecha, un dibujo de una boca de perfil abierta con la lengua y una flecha que apunta debajo de ella. Rótulo «DEBAJO DE LA LENGUA»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws the arrow under the tongue. No dialogue. · _t6 plano 45 · 88,1-90,4 s · 2.º clip del mismo plano (tope 4 s) · pantalla completa · VIDEO. Sin pipeta en la boca; si se prefiere, o DEL BANCO sublingual/._ |
| **c6-P46-CINCO-MIL-PERSONAS** · frasco Mentra con filas de muñecos «+5.000 PERSONAS» · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] · **= SOBRE LA IMAGEN «c6-P45-FRASCO-MENTRA»** | **Nanobanana:** Sobre «c6-P45-FRASCO-MENTRA»: a la izquierda, tres filas de muñecos de palo sonrientes dibujados a marcador; la mano dibuja más. Rótulos «+5.000 PERSONAS» y «ARGENTINA»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws more small figures. No dialogue. · _t6 plano 46 · 90,4-94,4 s (mitad de 8 s) · pantalla completa (el análisis lo marca insert; el cuadro es frasco sobre pizarra con ícono de llama y «TÉ VERDE + NARANJA AMARGA») · VIDEO._ |
| **c6-P46b-BAJA-EL-PITIDO** · frasco Mentra con dos orejas, ondas que se achican · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] · **= SOBRE LA IMAGEN «c6-P45-FRASCO-MENTRA»** | **Nanobanana:** Sobre «c6-P45-FRASCO-MENTRA»: a la derecha, dos orejas dibujadas, una con ondas grandes y otra con ondas chicas, unidas por una flecha hacia abajo. Rótulo «BAJA EL PITIDO»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws the second ear. No dialogue. · _t6 plano 46 · 94,4-98,4 s · 2.º clip del mismo plano (tope 4 s) · pantalla completa · VIDEO._ |
| **c6-P47-FRASCO-Y-TACHADOS** · frasco Mentra con tres dibujos tachados · PRODUCT · entra en [OFERTA 1/3] · **= SOBRE LA IMAGEN «c6-P45-FRASCO-MENTRA»** | **Nanobanana:** Sobre «c6-P45-FRASCO-MENTRA»: en la parte de abajo, tres dibujos a marcador de reloj, cabeza y piedra pesada, cada uno tachado con X, y una flecha hacia arriba a la derecha. Rótulos «EDAD», «CABEZA», «ACOSTUMBRARSE»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand crosses out each drawing. No dialogue. · _t6 plano 47 · 98,4-100,1 s · pantalla completa (el análisis lo marca insert; el cuadro es frasco a la izquierda, flechas y rótulos a la derecha, y tres íconos tachados abajo) · VIDEO._ |
| **c6-P48-MANANA-IGUAL** · frasco Mentra y reloj con flecha «MAÑANA IGUAL» · PRODUCT · entra en [OFERTA 1/3] · **= SOBRE LA IMAGEN «c6-P45-FRASCO-MENTRA»** | **Nanobanana:** Sobre «c6-P45-FRASCO-MENTRA»: a la derecha la mano dibuja un reloj con una flecha circular y una oreja con ondas grandes. Rótulo «MAÑANA IGUAL»: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws the clock and the arrow. No dialogue. · _t6 planos 48, 49 (de 100,1 a 102,2) · plano 48 frasco con dibujos y la mano; plano 49 frasco centrado sobre superficie blanca brillante con reflejo y un ícono de cápsula · pantalla completa · VIDEO (frasco quieto)._ |
| **c6-P50-SESENTA-DIAS** · frasco Mentra con calendario «60 DÍAS» y escudo · PRODUCT · entra en [OFERTA 2/3] · **= SOBRE LA IMAGEN «c6-P45-FRASCO-MENTRA»** | **Nanobanana:** Sobre «c6-P45-FRASCO-MENTRA»: a los lados, la mano dibuja un calendario con muchas casillas a la izquierda y un escudo a la derecha. Rótulos «60 DÍAS» y «GARANTÍA»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws the calendar. No dialogue. · _t6 plano 50 · 102,2-104,8 s (mitad de 5,2 s) · pantalla completa · VIDEO. En la ref: frasco fijo al centro sobre superficie blanca, líneas de tiempo «EN SEMANAS» a los lados y la mano que dibuja._ |
| **c6-P50b-DEVOLUCION-TOTAL** · frasco Mentra con billetes que vuelven «DEVOLUCIÓN TOTAL» · PRODUCT · entra en [OFERTA 2/3] · **= SOBRE LA IMAGEN «c6-P45-FRASCO-MENTRA»** | **Nanobanana:** Sobre «c6-P45-FRASCO-MENTRA»: a la derecha, la mano dibuja billetes que vuelven con una flecha curva hacia una mano abierta, y a la izquierda una persona de palo aliviada. Rótulo «DEVOLUCIÓN TOTAL»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws the curved arrow. No dialogue. · _t6 plano 50 · 104,8-107,4 s · 2.º clip del mismo plano · VIDEO. En la ref: muñeco asustado dentro de un círculo grande, reloj tachado en rojo y «ERA MENTIRA TODO ESTE TIEMPO»._ |
| **c6-P51-DOS-POR-UNO** · dos frascos Mentra lado a lado «2X1» · PRODUCT · entra en [OFERTA 3/3] | **Nanobanana:** Close-up de pizarra blanca de frente. Dos frascos de gotero Mentra iguales lado a lado centrados llenando medio cuadro, y una mano que traza con marcador verde un dibujo de círculo alrededor de los dos. Rótulo «2X1»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottles stay still while the hand draws a circle. No dialogue. · _t6 plano 51 · 107,4-108,9 s · pantalla completa (el análisis lo marca insert; el cuadro es frasco sobre pizarra con dibujos alrededor) · VIDEO._ |
| **c6-P52-ENVIO-GRATIS** · frasco Mentra con caja y camión «ENVÍO GRATIS» · PRODUCT · entra en [OFERTA 3/3] · **= SOBRE LA IMAGEN «c6-P45-FRASCO-MENTRA»** | **Nanobanana:** Sobre «c6-P45-FRASCO-MENTRA»: a la izquierda, la mano dibuja una caja de cartón y un camión de reparto con una flecha hacia el frasco. Rótulo «ENVÍO GRATIS»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws the truck. No dialogue. · _t6 plano 52 · 108,9-111,8 s · pantalla completa · VIDEO. En la ref: frasco a la derecha, escudo «GARANTÍA 30 DÍAS» a la izquierda con flechas hacia el frasco y la mano que dibuja un casillero._ |
| **c6-P53-LINK-ABAJO** · frasco Mentra con flecha grande «LINK ABAJO» · PRODUCT · entra en [OFERTA 3/3] · **= SOBRE LA IMAGEN «c6-P45-FRASCO-MENTRA»** | **Nanobanana:** Sobre «c6-P45-FRASCO-MENTRA»: a la izquierda, la mano dibuja una flecha gruesa hacia abajo con un puntero de clic y otra flecha hacia el frasco. Rótulo «LINK ABAJO»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws the arrow. No dialogue. · _t6 planos 53, 54 (de 111,8 a 113,8) · frasco con tres íconos y flechas (ANMAT, GARANTÍA, 3 CUOTAS) y un círculo grande que se traza alrededor · pantalla completa · VIDEO._ |
| **c6-P55-PERSONA-ALIVIADA** · frasco Mentra con persona de palo aliviada y flecha circular · PRODUCT · entra en [OFERTA 3/3] · **= SOBRE LA IMAGEN «c6-P45-FRASCO-MENTRA»** | **Nanobanana:** Sobre «c6-P45-FRASCO-MENTRA»: a la derecha, una persona de palo sonriente con una tilde grande, y una flecha circular que rodea el frasco. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws the circular arrow. No dialogue. · _t6 plano 55 · 113,8-115,1 s · pantalla completa (el análisis lo marca insert; el cuadro es frasco con íconos a la izquierda y un muñeco a la derecha) · VIDEO._ |
| **c6-P56-TIENDA** · frasco Mentra sobre superficie blanca con tienda y flecha hacia abajo · PRODUCT · entra en [OFERTA 3/3] | **Nanobanana:** Close-up de superficie blanca brillante con reflejo suave; frasco de gotero Mentra centrado llenando medio cuadro; abajo a la derecha, la mano dibuja una flecha hacia abajo y un local con toldo. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand draws the arrow and the shop. No dialogue. · _t6 plano 56 · 115,1-118,3 s · pantalla completa · VIDEO. En la ref: frasco centrado sobre superficie blanca con reflejo, la mano dibuja «ABAJO» y una tienda con toldo; 3,2 s._ |
| **c6-P57-DEJA-DE-CREER** · frasco Mentra abajo a la izquierda y «DEJÁ DE CREER MENTIRAS» · PRODUCT · entra en [OFERTA 3/3] | **Nanobanana:** Close-up de superficie blanca brillante; frasco de gotero Mentra de pie abajo a la izquierda; arriba, la mano escribe una frase en dos renglones; a la derecha, tres íconos tachados. Rótulos «DEJÁ DE CREER» y «MENTIRAS»: el cartel dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera. The bottle stays still while the hand writes the sentence. No dialogue. · _t6 plano 57 · 118,3-119,7 s · pantalla completa · VIDEO. En la ref: «DEJÁ DE CREER MENTIRAS» arriba, tres íconos tachados (edad, ADN, plato) a la derecha, frasco abajo a la izquierda._ |
| **c6-P58-ENDCARD** · cierre: endcard reciclada · PRODUCT · entra en [OFERTA 3/3] | **Nanobanana:** ENDCARD RECICLADA (no se genera) · **Veo:** — **IMAGEN fija**, no se anima · _t6 plano 58 · 119,7-120,1 s · en la ref es un cuadro negro de 0,4 s (final a negro) · se RECICLA una placa Mentra ya hecha (R68/ad7 animar_endcard o R68/ad4 Placa_publicitaria), declarada en diferencias_declaradas.json._ |

---

## R74 · c7 · 7 · de MenLab — "Por qué son tres meses" (testimonio mes a mes) · NIVEL PRODUCTO (avatar hombre 35-50, calvo con barba, selfie en su cuarto)

Referencia **t7** · HABLA. · **15 CLIPS**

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
ugc, iphone selfie shot. Hombre argentino 45 años, calvo, barba corta entrecana, remera verde oliva, sentado en su cuarto, estantería de madera y cortina blanca atrás; de frente, mira a cámara, tranquilo. Luz de día. Plano cercano. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — CUARTOFRASCO · derivada

```
Sobre «Cuarto»: frasco de gotero Mentra en mano izquierda, abajo del cuadro.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 15 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Cuarto | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Cuarto | DOLOR | **≈8,4 s** habla · 112 fonemas |
| 3 | Cuarto | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 4 | Cuarto | PRODUCTO 1/8 | **≈8,4 s** habla · 112 fonemas |
| 5 | Cuarto | PRODUCTO 2/8 | **≈8,4 s** habla · 112 fonemas |
| 6 | Cuarto | PRODUCTO 3/8 | **≈8,6 s** habla · 114 fonemas |
| 7 | Cuarto | PRODUCTO 4/8 | **≈8,4 s** habla · 112 fonemas |
| 8 | Cuarto | PRODUCTO 5/8 | **≈8,5 s** habla · 113 fonemas |
| 9 | Cuarto | PRODUCTO 6/8 | **≈6,8 s** habla · 90 fonemas |
| 10 | Cuarto | PRODUCTO 7/8 | **≈8,4 s** habla · 112 fonemas |
| 11 | Cuarto | PRODUCTO 8/8 | **≈8,4 s** habla · 112 fonemas |
| 12 | Cuarto | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 13 | Cuarto | OFERTA 1/3 | **≈8,4 s** habla · 112 fonemas |
| 14 | Cuarto | OFERTA 2/3 | **≈8,4 s** habla · 112 fonemas |
| 15 | Cuarto | OFERTA 3/3 | **≈8,5 s** habla · 113 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Me preguntan cuántos meses hay que tomar Mentra para bajar el pitido en el oído. Tres meses. Te explico por qué. **Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Bueno, vamos por partes, porque esto está bueno. Yo venía con el zumbido todo el día, durmiendo mal y de mal humor. **Y esto le pasa a muchísima gente.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Y lo fui dejando, y cuanto más lo dejaba, más se instalaba. Por eso te digo que no esperes. Las primeras dos semanas ya se nota. **Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO 1/8**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Las gotas van debajo de la lengua, así entran directo a la sangre, y el ginkgo y la melisa empiezan a trabajar. **Lo digo con total tranquilidad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 2/8**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Te dormís más rápido y estás menos ansioso. Es como que el cuerpo se empieza a acomodar. El primer mes, la molestia afloja. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,6 s · PRODUCTO 3/8**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Ahí se nota que los siete activos vienen trabajando juntos: el ginkgo, la melisa, la B6, la B9, la B12, la vitamina C y el selenio. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 4/8**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Yo me acuerdo que ahí empecé a dormir de corrido y a despertarme descansado de verdad. El segundo mes ya se nota afuera. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · PRODUCTO 5/8**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "O sea, lo que venía pasando adentro ahora lo ven los demás: volvés a seguir las charlas y estás de mejor humor. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈6,8 s · PRODUCTO 6/8**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "El tercer mes mi mujer me dijo "che, ¿qué estás haciendo distinto?". Y bueno, ahí te das cuenta que va en serio. **Es una de esas cosas que conviene saber. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,4 s · PRODUCTO 7/8**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "El pitido pesa cada vez menos; apagás la luz y ya no es lo único que escuchás. Ojo, no se va del todo, eso no te lo promete nadie, pero baja. **Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈8,4 s · PRODUCTO 8/8**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Así que por eso digo tres meses: es el tiempo que tu cuerpo necesita para que el zumbido baje de verdad, no de mentira. **Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Quince gotas a la mañana y quince a la noche, y listo. Y no soy el único: ya lo usan más de 5.000 personas en Argentina. **Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**13 · ≈8,4 s · OFERTA 1/3**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Si seguís esperando que se vaya solo, mañana te levantás con el mismo pitido. **Y te lo digo con conocimiento de causa. Por eso te lo quiero contar.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**14 · ≈8,4 s · OFERTA 2/3**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Tiene 60 días de garantía, así que si no te baja te devuelven todo el dinero. **Es algo que casi nadie te explica. Prestale atención a esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**15 · ≈8,5 s · OFERTA 3/3**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Y hoy está dos por uno con envío gratis. Les dejo acá abajo el link donde yo lo conseguí. **Lo repito porque importa mucho. Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 32

| plano | prompts |
|---|---|
| **c7-P01-FRASCO-MANOS** · hook: manos con el frasco Mentra sobre mármol · PRODUCT · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sosteniendo el frasco de gotero Mentra sobre una mesa de mármol blanco, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. Luz de día. · **Veo:** Static camera. The hands turn the bottle slightly toward the lens, then set it down on the marble. No dialogue. · _t7 planos 1, 2 (de 0,0 a 2,67) · pantalla completa · VIDEO. En la ref son 2 planos de manos abriendo la caja y tocando el frasco sobre mármol blanco; acá un solo clip (misma escena). En edición: subtítulo estándar de la casa (la ref lo pone en caja blanca)._ |
| **c7-P06-CAMA-AGOBIADO** · hombre agobiado con la mano en la oreja, borde de la cama · ACTING · entra en [DOLOR] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años sentado en el borde de la cama de un cuarto, de día, mano en la oreja, agobiado, no mira a cámara; camiseta gris, barba corta. Luz suave de ventana. no text. · **Veo:** Static camera. He presses his ear, rubs his eyes and sighs heavily. No dialogue. · _t7 plano 6 · 5,93-7,57 s · pantalla completa · VIDEO. En la ref: hombre de remera gris mirándose la panza, gesto de fastidio (filmado por otro, plano medio). Acá el síntoma que cuenta nuestra frase (zumbido, mal humor). Otra persona que el a-roll (no es el calvo)._ |
| **c7-P07-SUBLINGUAL-3D** · 3D: gotas absorbidas debajo de la lengua · 3D DIGITAL · entra en [PRODUCTO 1/8] | **Nanobanana:** Render 3d: corte transversal de la boca con la lengua; gotas doradas se absorben por los vasos debajo de la lengua, brillo cálido, fondo oscuro. no text. · **Veo:** Slow push-in. Golden drops are absorbed into the vessels under the tongue, soft glow pulsing. No dialogue. · _t7 plano 7 · 7,57-8,4 s · pantalla completa · VIDEO · o DEL BANCO sublingual/ (la frase dice «debajo de la lengua»: 3D sublingual sí o sí; la pipeta nunca entra a la boca). En la ref es un close-up de cuchara con té verde en polvo: la forma (close-up real, 0,8 s) se reemplaza por lo que dice nuestra frase._ |
| **c7-P08-SANGRE-3D** · 3D: partículas doradas entrando al flujo de sangre · 3D DIGITAL · entra en [PRODUCTO 1/8] | **Nanobanana:** Render 3d: interior de un vaso sanguíneo, glóbulos rojos fluyendo y partículas doradas que se mezclan con la sangre, fondo oscuro rojizo. no text. · **Veo:** Slow push-in. Red cells flow while golden particles blend into the bloodstream. No dialogue. · _t7 plano 8 · 8,4-9,4 s · pantalla completa · VIDEO. En la ref: naranjas cortadas (comida). Acá «así entran directo a la sangre»._ |
| **c7-P09-GINKGO-MELISA** · hojas reales de ginkgo y melisa · PRODUCT · entra en [PRODUCTO 1/8] | **Nanobanana:** ugc, iphone shot. Macro hojas reales de ginkgo en abanico y ramita de melisa sobre tabla de madera clara, luz natural de ventana, fondo desenfocado; nadie en cuadro. no text. · **Veo:** Macro static shot. A light breeze moves the leaves slightly. No dialogue. · _t7 planos 9, 10 (de 9,4 a 11,1) · pantalla completa · VIDEO · o DEL BANCO ingredientes/real/r20-ginkgo (el ginkgo nombrado va con planta REAL, nunca el 3D dorado). En la ref son 2 planos render 3d de AMPK; acá la frase nombra ginkgo y melisa._ |
| **c7-P11-CAPILARES-3D** · 3D: capilares del oído con flujo dorado que se acelera · 3D DIGITAL · entra en [PRODUCTO 1/8] | **Nanobanana:** Render 3d: capilares del oído interno, flujo de sangre dorada que se acelera entre paredes translúcidas, brillo cálido, fondo oscuro verdoso. no text. · **Veo:** Slow push-in. The golden blood flow pulses and speeds along the capillaries. No dialogue. · _t7 planos 11, 12 (de 11,1 a 12,63) · pantalla completa · VIDEO. Ráfaga render 3d de la ref (esferas amarillas) → «empiezan a trabajar»._ |
| **c7-P13-DORMIRSE** · hombre que se duerme rápido en la cama · ACTING · entra en [PRODUCTO 2/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años acostado de lado en la cama, ojos cerrándose, tranquilo, no mira a cámara; almohada blanca, luz tenue de tarde por la persiana. no text. · **Veo:** Static camera. His breathing slows as his eyes close and his face relaxes. No dialogue. · _t7 plano 13 · 12,63-14,1 s · PIP (el que habla achicado sobre el b-roll de fondo; la composición la midió el análisis: confirmar con caja_sobre_aroll antes de editar) · VIDEO. En la ref: hombre trotando en cinta. Acá «te dormís más rápido»._ |
| **c7-P14-TAZA-TE** · manos relajadas con una taza de té · ACTING · entra en [PRODUCTO 2/8] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sentado sosteniendo una taza de té humeante sobre una mesa de madera; no mira a cámara, sólo las manos en cuadro. Luz de día. no text. · **Veo:** Static camera. Steam rises as the hands relax around the cup. No dialogue. · _t7 plano 14 · 14,1-15,5 s · pantalla completa · VIDEO. En la ref: manos abrochando el cinturón (close-up manos). Acá «menos ansioso»._ |
| **c7-P16-OIDO-CALMA-3D** · 3D: oído con ondas rojas que pasan a azul calmo · 3D DIGITAL · entra en [PRODUCTO 2/8] | **Nanobanana:** Render 3d: oído humano translúcido con ondas rojas de molestia que se apagan y pasan a azul calmo, fondo negro. no text. · **Veo:** Slow push-in. The red waves fade and turn into a calm blue glow. No dialogue. · _t7 plano 16 · 17,03-18,83 s · pantalla completa · VIDEO. En la ref: render 3d de cuerpo humano con nervios fucsia y naranja sobre negro. Acá «el primer mes, la molestia afloja»._ |
| **c7-P18-NUECES-SEMILLAS** · nueces de Brasil y semillas sobre pizarra · PRODUCT · entra en [PRODUCTO 3/8] | **Nanobanana:** ugc, iphone shot. Close-up nueces de Brasil y semillas de girasol en un plato negro sobre una tabla de piedra oscura, fondo desenfocado, luz cálida de día. no text. · **Veo:** Macro static shot. Light shifts slowly across the seeds. No dialogue. · _t7 plano 18 · 19,97-20,4 s · pantalla completa · VIDEO. En la ref: semillas de calabaza y ostras sobre pizarra oscura con subtítulo en caja blanca. Acá activos (selenio, B6)._ |
| **c7-P19-NARANJA-ESPINACA** · naranja cortada y espinaca en un bol · PRODUCT · entra en [PRODUCTO 3/8] | **Nanobanana:** ugc, iphone shot. Close-up naranja cortada y hojas de espinaca en un bol blanco, luz de día, fondo claro; nadie en cuadro. no text. · **Veo:** Macro static shot. A droplet slides down the orange slice. No dialogue. · _t7 plano 19 · 20,4-20,97 s · pantalla completa · VIDEO. En la ref: espinaca y almendras en bol blanco. Acá activos (vitamina C, B9)._ |
| **c7-P20-ACTIVOS-3D** · 3D: siete moléculas doradas conectadas en red · 3D DIGITAL · entra en [PRODUCTO 3/8] | **Nanobanana:** Render 3d: siete moléculas doradas brillantes que se conectan entre sí en una red, glóbulos rojos desenfocados al fondo, ámbar oscuro. no text. · **Veo:** Slow push-in. The golden molecules link up one by one into a glowing network. No dialogue. · _t7 planos 20, 21 (de 20,97 a 23,23) · pantalla completa · VIDEO. En la ref: moléculas doradas sobre fondo rojo (testosterona). Acá «los siete activos trabajando juntos»._ |
| **c7-P23-DORMIDO** · hombre dormido de lado, plano medio · ACTING · entra en [PRODUCTO 4/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años dormido de lado en su cama, sereno, no mira a cámara, plano medio; sábanas claras, luz suave de mañana por la persiana. no text. · **Veo:** Static camera. He breathes slowly, deeply asleep, light creeping across the sheets. No dialogue. · _t7 plano 23 · 26,2-27,43 s · pantalla completa · VIDEO. En la ref: hombre de remera verde ajustándose el pantalón (panza que se achica). Acá «dormir de corrido»._ |
| **c7-P24-CAMINA-DESCANSADO** · hombre camina hacia cámara descansado · ACTING · entra en [PRODUCTO 4/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años caminando hacia cámara por el pasillo luminoso de su casa, sonriente, descansado, no mira a cámara; remera gris, campera verde abierta. Luz de día. no text. · **Veo:** Static camera. He walks toward the lens with a relaxed smile, getting closer. No dialogue. · _t7 plano 24 · 27,43-28,5 s · pantalla completa · VIDEO (la ref ya era render IA en video: camina hacia cámara; adentro de una casa en vez del parque, regla puertas adentro). Acá «despertarme descansado»._ |
| **c7-P25-ACOSTADO-SERENO** · primer plano acostado, sereno, mira al techo · ACTING · entra en [PRODUCTO 4/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Primer plano hombre argentino 45 años acostado de espaldas sobre almohada blanca, mira al techo, sereno, aliviado, no mira a cámara; luz cálida de mañana. no text. · **Veo:** Static camera. He opens his eyes slowly and a faint smile appears. No dialogue. · _t7 plano 25 · 28,5-29,67 s · pantalla completa · VIDEO. En la ref: primer plano de hombre acostado sonriendo (igual forma). Acá «dormir de corrido»._ |
| **c7-P26-DESPEREZARSE** · hombre desperezándose junto a la cama · ACTING · entra en [PRODUCTO 4/8] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años de pie junto a la cama, brazos arriba desperezándose, sonriente, no mira a cámara; remera gris, pijama a cuadros, ventana con cortinas, luz de mañana. no text. · **Veo:** Static camera. He stretches his arms up, sighs and smiles, rested. No dialogue. · _t7 plano 26 · 29,67-32,63 s · pantalla completa · VIDEO. Igual forma que la ref (desperezándose, 3 s). Acá «despertarme descansado de verdad»._ |
| **c7-P29-ESPEJO-CANSADO** · sobre el hombro, hombre cansado frente al espejo · ACTING · entra en [PRODUCTO 5/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Over the shoulder shot, hombre argentino 45 años de pie ante el espejo del baño, de perfil, no mira a cámara, cansado; remera azul oscuro. Luz tenue de día. no text. · **Veo:** Handheld POV. Over his shoulder, he exhales and lowers his gaze at his reflection. No dialogue. · _t7 plano 29 · 34,13-35,7 s · pantalla completa · VIDEO (foto/video dudoso en el análisis: se genera VIDEO; si en edición queda foto con zoom, igual sirve). En la ref: POV sobre el hombro de hombre gordo mirándose en el espejo, tono azul triste. Acá «lo que venía pasando adentro»._ |
| **c7-P30-COCINA-CHARLA** · sobre el hombro, hombre riendo con una mujer en la cocina · ACTING · entra en [PRODUCTO 5/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Over the shoulder shot, hombre argentino 45 años de pie en la cocina conversando con una mujer, de perfil, sonriente, no mira a cámara; luz de día. no text. · **Veo:** Static camera. He laughs and nods while the woman speaks, following the chat. No dialogue. · _t7 plano 30 · 35,7-36,57 s · PIP (b-roll de fondo con el que habla achicado; confirmar con caja_sobre_aroll) · VIDEO. En la ref: sobre el hombro, hombre sonriente en espejo con luz cálida. Acá «ahora lo ven los demás»._ |
| **c7-P31-LIVING-AMIGOS** · hombre riendo con amigos en el living · ACTING · entra en [PRODUCTO 5/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años sentado en un sillón del living con dos amigos, escucha atento y se ríe, no mira a cámara, sonriente; luz de día. no text. · **Veo:** Static camera. He listens, laughs and answers his friend easily. No dialogue. · _t7 plano 31 · 36,57-37,9 s · pantalla completa · VIDEO. En la ref: hombre de remera blanca sonriendo con el cinturón. Acá «volvés a seguir las charlas»._ |
| **c7-P32-ROSTRO-RELAJADO** · primer plano de rostro sonriente y relajado · ACTING · entra en [PRODUCTO 5/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Primer plano rostro de hombre argentino 45 años, sentado, barba corta, sonriente y relajado, no mira a cámara; fondo de living desenfocado, luz de día. no text. · **Veo:** Static camera. His face relaxes into a gentle, easy smile. No dialogue. · _t7 plano 32 · 37,9-39,9 s · pantalla completa · VIDEO. Igual forma que la ref (extreme close-up de rostro). Acá «estás de mejor humor»._ |
| **c7-P33-ESPEJO-SELFIE** · selfie en espejo del hombre del a-roll · SELFIE · entra en [PRODUCTO 6/8] | **Nanobanana:** ugc, iphone shot. selfie mirror shot. Hombre argentino 40 años calvo con barba, de pie en su cuarto frente al espejo, camiseta gris, celular en la mano, sonríe, no mira a cámara; piso de parqué. no text. · **Veo:** Static camera. He lowers the phone slightly, smiles at his reflection and nods. No dialogue. · _t7 plano 33 · 39,9-41,83 s · pantalla completa · VIDEO. = MISMO HOMBRE DEL A-ROLL (calvo con barba); en la ref cambia de cuarto y de ropa en este plano (selfie en espejo, de pie, parqué). Edición: cartel/cita «¿che, qué estás haciendo distinto?» según la ref._ |
| **c7-P37-LIVING-ALIVIADO** · hombre sentado en el living, aliviado · ACTING · entra en [PRODUCTO 7/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años sentado en un sillón del living, mano cerca de la oreja, tranquilo, aliviado, no mira a cámara, plano medio; luz suave de día. no text. · **Veo:** Static camera. He lowers his hand from his ear, breathes out and relaxes his shoulders. No dialogue. · _t7 plano 37 · 45,9-47,33 s · pantalla completa · VIDEO. En la ref: hombre de pie en gimnasio sonriendo, plano medio. Acá «el pitido pesa cada vez menos»._ |
| **c7-P38-APAGA-VELADOR** · hombre apaga el velador en su cuarto · ACTING · entra en [PRODUCTO 7/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años de pie en su cuarto con persianas bajas, de día, apaga el velador de la mesa de luz, tranquilo, no mira a cámara; remera blanca. no text. · **Veo:** Static camera. He switches off the bedside lamp and the room dims softly. No dialogue. · _t7 plano 38 · 47,33-49,23 s · pantalla completa · VIDEO (la ref era render IA en video, cámara que sigue al personaje). Acá «apagás la luz y ya no es lo único que escuchás»._ |
| **c7-P39-ONDA-BAJA-3D** · 3D: onda roja que baja a una línea fina · 3D DIGITAL · entra en [PRODUCTO 7/8] | **Nanobanana:** Render 3d: onda sonora roja que baja de altura hasta una línea fina sobre fondo negro, con un halo azul calmo alrededor. no text. · **Veo:** Slow push-in. The red sound wave shrinks into a thin line while the blue halo grows calm. No dialogue. · _t7 plano 39 · 49,23-51,5 s · pantalla completa · VIDEO. En la ref: sobre el hombro, hombre mirándose en espejo de gimnasio. Acá «no se va del todo, pero baja» (se reemplaza por render 3d: la frase es del mecanismo)._ |
| **c7-P42-VENTANA-SERENO** · hombre sereno junto a la ventana del living · ACTING · entra en [PRODUCTO 8/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años de pie junto a la ventana de su living, mira hacia afuera, sereno, no mira a cámara; remera azul, luz de día. no text. · **Veo:** Static camera. He gazes outside, takes a calm breath and nods slowly. No dialogue. · _t7 plano 42 · 54,57-56,17 s · pantalla completa · VIDEO. En la ref: torso de camisa celeste ajustándose el cinturón. Acá «es el tiempo que tu cuerpo necesita»._ |
| **c7-P43-OJOS-CERRADOS** · insert: hombre con los ojos cerrados en silencio · ACTING · entra en [PRODUCTO 8/8] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años sentado en el sillón, ojos cerrados y leve sonrisa, en silencio, tranquilo, no mira a cámara, plano cercano hombros para arriba; luz cálida de día. no text. · **Veo:** Static camera. He sits with closed eyes, a slow breath and a faint smile of calm. No dialogue. · _t7 plano 43 · 56,17-58,27 s · INSERT arriba (recuadro sobre el que habla, centrado arriba de la cabeza, sin tapar subs ni cara) · VIDEO. En la ref: hombre caminando en la playa, imagen en recuadro. Acá «para que el zumbido baje de verdad»._ |
| **c7-P44-FRASCO-CERRADO** · manos con el frasco Mentra cerrado sobre madera · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sosteniendo el frasco de gotero Mentra cerrado sobre una mesa de madera clara, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro; camisa verde clara desenfocada. · **Veo:** Static camera. The hands tilt the bottle gently toward the lens. No dialogue. · _t7 plano 44 · 58,27-58,9 s · pantalla completa · VIDEO. Igual forma que la ref (manos con el producto sobre mesa de madera). Acá «quince gotas a la mañana»._ |
| **c7-P45-DESENROSCA-TAPA** · manos desenroscan la tapa del frasco, gotero con líquido rosa · PRODUCT · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre desenroscando la tapa del frasco de gotero Mentra sobre una mesa de madera, el frasco llena medio cuadro; el gotero sale con líquido rosa; no mira a cámara, sólo las manos. · **Veo:** Static camera. The hands unscrew the cap and lift the dropper, pink liquid visible. No dialogue. · _t7 plano 45 · 58,9-60,33 s · pantalla completa · VIDEO. En la ref: manos abren el frasco de cápsulas. Acá «y quince a la noche, y listo». Gotero afuera = líquido rosa; no se lleva a la boca._ |
| **c7-P46-BOLSA-KRAFT** · manos sacan el frasco de una bolsa de papel · PRODUCT · entra en [OFERTA 2/3] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre sacando el frasco de gotero Mentra de una bolsa de papel kraft sobre una mesa gris claro, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. · **Veo:** Static camera. The hands pull the bottle out of the paper bag and hold it up. No dialogue. · _t7 plano 46 · 60,33-61,73 s · pantalla completa · VIDEO. En la ref: manos abren la caja sobre fondo gris. Acá «60 días de garantía». En edición: cartel «60 DÍAS DE GARANTÍA» según estilo de la ref._ |
| **c7-P47-FRASCO-GIRA** · manos giran el frasco Mentra, llena el cuadro · PRODUCT · entra en [OFERTA 2/3] | **Nanobanana:** ugc, iphone shot. Close-up manos de hombre de pie girando el frasco de gotero Mentra entre ambas manos, el frasco llena el cuadro; no mira a cámara, sólo las manos en cuadro; fondo gris claro desenfocado. Luz de día. · **Veo:** Static camera. The hands slowly rotate the bottle in front of the lens. No dialogue. · _t7 plano 47 · 61,73-63,7 s · pantalla completa · VIDEO. Igual forma que la ref (manos girando el frasco sobre fondo gris). Acá «te devuelven todo el dinero»._ |
| **c7-P48-DOS-FRASCOS** · dos frascos Mentra en la mesada, hombre desenfocado detrás · PRODUCT · entra en [OFERTA 3/3] · **= MISMO HOMBRE DEL A-ROLL («Cuarto»)** | **Nanobanana:** ugc, iphone shot. Close-up de dos frascos de gotero Mentra sobre una mesada blanca; detrás, desenfocado, un hombre argentino 45 años de camisa gris, tranquilo, extiende la mano, no mira a cámara; cocina luminosa, de día. · **Veo:** Static camera. The man in the background reaches out toward the two bottles. No dialogue. · _t7 plano 48 · 63,7-65,87 s · pantalla completa · VIDEO. Igual forma que la ref (producto adelante, hombre desenfocado extendiendo la mano). Acá «dos por uno con envío gratis»._ |
| **c7-P49-ENDCARD** · endcard reciclada (link) · PRODUCT · entra en [OFERTA 3/3] | **Nanobanana:** ENDCARD RECICLADA (no se genera) · **Veo:** — **IMAGEN fija**, no se anima · _t7 planos 49, 50 (de 65,87 a 67,57) · pantalla completa · VIDEO. En la ref es captura de la web scrolleando con el link («menlabargentina.com») en caja negra grande; foto/video dudoso del plano 50 resuelto como VIDEO (scroll). Acá: placa Mentra reciclada (R68/ad7/animar_endcard_* o R68/ad4/Placa_publicitaria_*); cartel del link en edición según el estilo de la ref._ |

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **c7-P34-FRASCO-EN-MANO** · frasco Mentra en la mano, torso al fondo · PRODUCT · entra en [PRODUCTO 6/8] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` (6.0 s) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina · _t7 plano 34 · 41,83-43,63 s · pantalla completa · VIDEO. En la ref: close-up de torso en movimiento. Acá «ahí te das cuenta que va en serio» con el producto._ |

---

## ESTADO DE LOS CONTROLES

### qa_reno (07-10): TANDA OK — los 5 controles en verde

- **R74** — qa_tanda 8/8 · qa_cruzado sin repetidas · sync_bloques 106/106 · qa_prompts_imagen 145/145 · guion_vs_cliente verbatim · planos_vs_prompts cada plano con su prompt · qa_coherencia 7/7.
- Declarado (texto del cliente): léxico (dosis, «riego», «más de 5.000 personas») · lista de activos en c1 y c4 · el plano 2 de t5 lo cubre el mismo clip c5-P01 (split).
- Banco: 6 clips casi idénticos al prompt (c1-P12, c1-P14, c2-P10, c5-P40, c5-P49, c7-P34), todos después de 9 s y ≤ 2 % de cada video.

