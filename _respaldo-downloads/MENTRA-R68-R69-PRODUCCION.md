# MENTRA — R68 / R69 · doc de producción

Las **12 piezas con voz** de RENOVADA «REFERENCIAS 3» (jj1-jj6) y «REFERENCIAS 4» (f1-f6), UGC con IA, con su referencia: el frame del video original, el prompt adaptado a Mentra y **todos los bloques de producción**. Texto **verbatim** del `.docx` del cliente, en bloques de **8 s**.

> Gemelo del PDF `MENTRA-R68-R69-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**De dónde salen estos bloques** — Generados con `armar_bloques.py` desde el guión —nunca a mano— y parseados de ahí para este PDF. Cortados con `scripts/guion/partir_10s.py --clip 8`: **cada bloque termina en punto** y junta todas las oraciones enteras que entren (hasta ~115 fonemas). Excepción: las oraciones del cliente que solas no entran en 8 s, partidas en su pausa natural.

**Bloques de 8 s** — Clip de **8 s** con el cierre actual (`audio sin microfono, voz no aislada.`), sin «Corte.». Este motor **estira la voz hasta llenar el clip**, así que el bloque que no llega a **112 fonemas** lleva un relleno **corto, sólo hasta el mínimo** (en rojo), pegado al final; se corta en edición.

**Las referencias son de la COMPETENCIA** — Los 13 videos son anuncios de **Tinicalm** (parche detrás de la oreja). Dan formato, encuadre y ritmo; **el parche, la caja y el gesto de pegarlo no pasan**: el producto es siempre el frasco de gotero Mentra. Fuera también: las tomas de noche (pasan a día), la chicharra en el oído (jj3), el envase dibujado en la lámina (jj6) y el activo inventado «bimposetina» (f1, f3, f6).

**Réplica declarada** — Variedad, pares parecidos, largo, dosis, «riego», la lista de activos y las frases repetidas vienen del texto del cliente: van **declarados** (`EXCEPCIÓN DECLARADA` + `TEXTO DEL CLIENTE` + `LÉXICO DECLARADO`, Leandro 28-09). Los controles pasan e imprimen el motivo.

**Decisiones de Leandro (28-09)** — R68·c3 y R69·c2 van **VO sobre b-roll** como sus referencias · R68·c1 es **mujer**, como su referencia (texto «otorrinolaringóloga», Leandro 29-09) · R68·c2 Día 7 en la **cabina de su camioneta estacionada, de día** · «No promete eliminarlo: ayuda a reducirlo» (R69) va **verbatim, declarado**.

**Aparte** — El **slideshow de placas sin voz** (jj7) está en `guiones/R68/mentra-r68-lunes-placas.md`.

## LAS 12 PIEZAS

| pieza | referencia | formato | bloques |
|---|---|---|---|
| R68 · c1 | jj1 | Otorrino 52 a cámara · las 4 soluciones fallidas · frasco desde que nombra Mentra | 12 |
| R68 · c2 | jj2 | VO sobre b-roll · plano a plano de jj2 (cerebro 2D · selfie espejo en gimnasio · POV frasco · 3D pixar obrero · selfie en camión · perfil naranja sobre turquesa · 3D pixar · selfie living · endcard) | 9 clips + VO |
| R68 · c3 | jj3 | FACELESS · VO sobre b-roll de jj3 (55 planos, auditoría 02-10) con DESCANSO VISUAL: ráfagas de ≤3 clips + planos sostenidos; 19 planos fuera · foros de gente resignada · cerebros rojos/verdes en la imagen · split izquierda/derecha · placa de 0,7 s | 33 clips + VO (29 a generar · 4 del banco) |
| R68 · c4 | jj4 | FACELESS · VO sobre b-roll plano a plano de jj4 (render de fantasía · médico · 3D del mecanismo · testimonios · producto · endcard animada), todo a pantalla completa | 14 clips + VO |
| R68 · c5 | jj5 | Médico 38 a cámara · HOOK = 5 imágenes de síntomas a pantalla completa con el médico recortado abajo a la izquierda («uno… cinco» en el subtítulo) · después un solo plano | 8 + 5 imágenes |
| R68 · c6 | jj6 | Otorrino 68 a cámara · lámina «INFLAMACIÓN DEL NERVIO AUDITIVO» · b-roll sólo en los primeros ~38 s (inserts inferiores, flashbacks retro en color sepia, insert superior, consulta en b/n) | 11 + 9 b-roll |
| R68 · c7 | jj7 | Sin voz, textos en pantalla · 7 planos de VIDEO de jj7 (+2 para los textos sin plano) · cortes secos · endcard animada | 10 clips (1 del banco, 1 reusado) |
| R69 · c1 | f1 | FACELESS · VO sobre b-roll plano a plano de f1 (28 planos + insert del hook, auditoría 02-10) · los calmantes que no te llegan | 29 clips + VO |
| R69 · c2 | f2 | FACELESS · VO sobre b-roll plano a plano de f2 · «te mentí» · carteles tipo chat en edición | 39 clips + VO |
| R69 · c3 | f3 | PIP · médica real abajo a la DERECHA con el frasco + fondos (3D de la ref) · placas SEMANA 1/4/8 | 9 |
| R69 · c4 | f4 | Testimonio SELFIE · mujer 65 en el jardín · cold-open del doctor · frasco desde que nombra Mentra | 5 |
| R69 · c5 | f5 | AUTORIDAD ANIMADA EN LA ESQUINA · doctor 3D Pixar 35 con ambo azul · bruxismo | 9 |
| R69 · c6 | f6 | PIP · doctor 3D pixar de bata blanca sobre verde + fondos 3D (como f6) | 10 |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s**. La etiqueta lo ubica en el arco Lalanne; el relleno, cuando lo hay, va pegado al final del audioline y se corta en edición.

**Qué sigue** — Generar imágenes y clips. A GENERAR además del a-roll: R68·c6 el flashback (c6-FLASH), los clips de R68·c3 y c4 y los de las piezas faceless/PIP de R69. El resto del b-roll sale del banco en edición.

---

## R68 · c1 · 1 · de jj1 — Otorrino · las 4 soluciones fallidas (avatar médico)

Referencia **jj1** · clip de 8 s. · **12 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj1.jpg`_ — jj1 @ 4 s · otorrino a cámara, plano medio fijo (mujer, como en la referencia, Leandro 29-09).

### PROMPT DE IMAGEN (Nanobanana) — CONSULTORIO

```
ugc, iphone shot. Otorrinolaringóloga argentina 52 años, pelo castaño entrecano, camisa celeste bajo guardapolvo blanco, sentada, lapicera en la mano, consultorio de día, lámina del oído en la pared. Plano medio a la altura de los ojos. Mira a cámara. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — CONSULTORIOFRASCO · derivada

```
Sobre «Consultorio»: misma mujer, mismo encuadre y misma luz, ahora sostiene un frasco de gotero Mentra cerrado en la mano, a la altura del pecho. Mira a cámara.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 12 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Consultorio | HOOK 1/2 | **≈8,7 s** habla · 116 fonemas |
| 2 | Consultorio | HOOK 2/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Consultorio | DOLOR 1/2 | **≈8,6 s** habla · 115 fonemas |
| 4 | Consultorio | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 5 | Consultorio | DOLOR + SEMILLA DE CONSECUENCIA | **≈8,5 s** habla · 113 fonemas |
| 6 | Consultorio | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 7 | Consultorio | PRODUCTO 1/3 | **≈8,4 s** habla · 112 fonemas |
| 8 | Consultorio | PRODUCTO 2/3 | **≈8,4 s** habla · 112 fonemas |
| 9 | Consultorio | PRODUCTO 3/3 | **≈8,4 s** habla · 112 fonemas |
| 10 | Consultorio | PRUEBA SOCIAL | **≈8,5 s** habla · 113 fonemas |
| 11 | Consultorio | PRUEBA SOCIAL + OFERTA | **≈8,6 s** habla · 114 fonemas |
| 12 | Consultorio | OFERTA | **≈8,5 s** habla · 113 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,7 s · HOOK 1/2**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Ginkgo en pastillas, terapia de sonido, audífonos, betahistina: vi a pacientes probar las cuatro para el zumbido en el oído, y vi a las cuatro fallar." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · HOOK 2/2**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Te explico por qué. Soy otorrinolaringóloga, 22 años tratando el oído. **Esto lo tendría que saber todo el mundo. No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,6 s · DOLOR 1/2**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Uno: el ginkgo en pastilla, que se destruye en el estómago y al oído le llega menos del 5%. **Es una de esas cosas que conviene saber. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. At 'oído' señalar cartel de atrás. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR 2/2**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Dos: la terapia de sonido, que solo tapa el ruido. Tres: los audífonos, que compensan desde afuera. **Y te lo digo con conocimiento de causa. Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Cuatro: la betahistina, que sube la circulación pero no toca la inflamación. Las cuatro tienen algo en común: apuntan al lugar equivocado. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Y mientras el compuesto correcto no llegue a la zona, no importa cuánto gastes: el zumbido sigue igual. **Es algo que casi nadie te explica. Es real.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 1/3**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Por eso dejé de recomendar solo pastillas: la clave es llevar los activos por la vía correcta. **Eso es lo que quiero que entiendas. Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · PRODUCTO 2/3 · imagen: ConsultorioFrasco**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Mentra es un gotero sublingual, las gotas entran directo a la sangre sin perderse en el estómago, con 7 activos **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · PRODUCTO 3/3 · imagen: ConsultorioFrasco**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "ginkgo, melisa, B6, B9, B12, D3 y selenio, pensados para el riego del oído. **Y esto le pasa a muchísima gente. Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,5 s · PRUEBA SOCIAL · imagen: ConsultorioFrasco**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Lo que veo es que, con el tiempo, el zumbido baja de intensidad y la gente vuelve a dormir. **Lo digo con total tranquilidad. Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈8,6 s · PRUEBA SOCIAL + OFERTA · imagen: ConsultorioFrasco**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Más de 5.000 personas ya lo usan. 15 gotas a la mañana y 15 a la noche. **Lo repito porque importa mucho. Y nadie te lo dice así de claro. Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**12 · ≈8,5 s · OFERTA · imagen: ConsultorioFrasco**
```
[UGC, FEMALE, 52, ARGENTINIAN.] Audioline: "Con 60 días de garantía: si no notás que baja, te devolvemos el dinero. Y hoy va 2x1 con envío gratis. Enlace abajo. **Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 17

| plano | prompts |
|---|---|
| **c1-HOOK-GINKGO** · mano con un frasco de pastillas de ginkgo · ACTING · entra en [HOOK 1/2] | **Nanobanana:** ugc, iphone shot. Close-up de una mano que sostiene un frasco blanco liso de pastillas de ginkgo, sin marca, frente a una taza de café, mesa de madera, luz cálida de día. No mira a cámara. no text. · **Veo:** Static camera. The hand tilts the bottle slightly. No dialogue. · _jj1 plano 1: en la ref va en 0,0-1,6 s, sobre «Ginkgo en pastillas» · PANTALLA DIVIDIDA (b-roll en la franja de abajo, desde el 60 % de la altura: la acción va CENTRADA y grande) · VIDEO. La ref muestra el frasco del competidor: acá frasco blanco liso, sin marca. Agregado 01-10 (faltaba el prompt)._ |
| **c1-HOOK-SONIDO** · hombre con auriculares frente a la laptop · ACTING · entra en [HOOK 1/2] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, remera oscura, sentado de perfil frente a un escritorio con laptop, auriculares puestos, concentrado, luz cálida de día. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He adjusts the headphones and keeps listening. No dialogue. · _jj1 plano 2: en la ref va en 1,6-2,9 s, sobre «terapia de sonido» · PANTALLA DIVIDIDA (franja de abajo) · VIDEO. En la ref la habitación está en penumbra: acá de día. Agregado 01-10._ |
| **c1-HOOK-AUDIFONO** · hombre se coloca un audífono frente al espejo · ACTING · entra en [HOOK 1/2] | **Nanobanana:** ugc, iphone shot. Primer plano de un hombre argentino 60 años de pie frente al espejo del baño, se coloca un audífono en la oreja, resignado, luz neutra de día. No mira a cámara. no text. · **Veo:** Static camera. He fits the hearing aid into his ear. No dialogue. · _jj1 plano 3: en la ref va en 2,9-3,9 s, sobre «audífonos» · PANTALLA DIVIDIDA (franja de abajo) · VIDEO. Agregado 01-10._ |
| **c1-HOOK-BETAHISTINA** · manos con una caja y un blíster de comprimidos · ACTING · entra en [HOOK 1/2] | **Nanobanana:** ugc, iphone shot. Close-up de unas manos que sostienen una caja blanca lisa de medicamento y un blíster de comprimidos, sin marca, sobre una mesa con una taza de café, luz cálida de día. no text. · **Veo:** — **IMAGEN fija**, no se anima · _jj1 plano 4: en la ref va en 4,0-5,4 s, sobre «betahistina» · INSERT-IMAGEN centrado (x 21-84 %, y 52-70 % del cuadro) que entra con APERTURA (se abre en ~0,2 s), medido con `caja_sobre_aroll.py` · IMAGEN fija, no se anima. La ref muestra la caja de la marca (Serc): acá caja blanca lisa, sin marca. Agregado 01-10._ |
| **c1-MICROSCOPIO** · la otorrino mira una muestra al microscopio · ACTING · entra en [HOOK 2/2] | **Nanobanana:** ugc, iphone shot. Otorrinolaringóloga argentina 52 años, pelo castaño, guardapolvo blanco, sentada ante un escritorio, concentrada, mira una muestra por un microscopio y anota, laboratorio con luz de día clara. Plano medio de perfil. No mira a cámara. no text. · **Veo:** Static camera. She looks through the microscope, adjusts it and writes a note. No dialogue. · _jj1 plano 6: en la ref va en 10,5-14,7 s · pantalla completa · VIDEO (filmado por otro, mudo). Texto quemado de la ref «otorrinolaringóloga 22 años tratando enfermedades del oído» se pone en edición._ |
| **c1-PASTILLAS-COCINA** · hombre toma pastillas con agua en la cocina · ACTING · entra en [HOOK 2/2] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, chomba gris, sentado frente a la mesa de la cocina, resignado y cansado, toma pastillas con un vaso de agua, luz cálida tenue de día. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He swallows the pills and puts the glass down, tired. No dialogue. · _jj1 plano 7: en la ref va en 14,7-19,1 s · PANTALLA DIVIDIDA (otorrino arriba, b-roll en la franja de abajo) · VIDEO. Texto de la ref «por qué todo lo que has probado ha fallado, déjame repasar» en edición._ |
| **c1-CONSULTA** · la otorrino atiende a un paciente · ACTING · entra en [HOOK 2/2] | **Nanobanana:** ugc, iphone shot. Otorrinolaringóloga argentina 52 años, guardapolvo blanco, sentada ante su escritorio, atenta, explica señalando su oído a un paciente sentado frente a ella, consultorio con luz clara de día. Plano medio. No miran a cámara. no text. · **Veo:** Static camera. She explains pointing at her ear, the patient listens and nods. No dialogue. · _jj1 plano 8: en la ref va en 19,1-24,1 s · PANTALLA DIVIDIDA (franja de abajo) · VIDEO. Texto «las 4 soluciones que veo a pacientes probar una y otra vez…» en edición._ |
| **c1-GINKGO-PALMA** · pastillas de ginkgo volcadas en la palma · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** ugc, iphone shot. Close-up de una mano apoyada sobre una mesa de madera de día, vuelca pastillas de ginkgo sin marca desde un frasco blanco liso a la palma. No mira a cámara. no text. · **Veo:** Static camera. The pills roll into the palm and the hand closes slowly. No dialogue. · _jj1 plano 10: en la ref va en 26,6-29,4 s · PANTALLA DIVIDIDA (franja de abajo) · VIDEO. La ref lo marca COMPETIDOR (frasco con marca): acá frasco blanco liso, sin marca._ |
| **c1-MEDICO-BN** · médico mayor sentado en consultorio (foto en blanco y negro) · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** Foto retro de un médico argentino de 70 años, bata blanca y estetoscopio, sentado ante su escritorio con las manos entrelazadas, solemne, consultorio con cuadros anatómicos, luz de día. Plano medio. Mira a cámara. no text. · **Veo:** Static camera. The old doctor sits solemn at his desk with his hands clasped, blinks and nods slowly. Mouth closed. No dialogue. · _jj1 plano 11: en la ref va en 29,4-31,3 s · PANTALLA COMPLETA · VIDEO (Leandro 02-10: el médico mayor es video como en la ref; lleva prompt de imagen Y de Veo; blanco y negro → se pasa a b/n en edición). Texto «es lo primero que cualquier médico te recomienda» en edición._ |
| **c1-TECLEO-BN** · manos tecleando en la laptop (blanco y negro) · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** ugc, iphone shot. Close-up de unas manos que tipean rápido en una laptop sobre un escritorio, luz de día. No mira a cámara. no text. · **Veo:** Static camera. The hands type fast on the keyboard. No dialogue. · _jj1 plano 12: en la ref va en 31,3-33,4 s · PANTALLA COMPLETA · VIDEO (en blanco y negro: se pasa a b/n en edición, de DÍA). Texto «web cualquier foro de tinnitus toma ginkgo» en edición._ |
| **c1-PASTILLA-SIEN** · hombre toma una pastilla y se toca la sien · ACTING · entra en [DOLOR 2/2] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, saco negro, sentado frente a una mesa, de perfil, traga una pastilla con agua y se toca la sien, agotado, luz lateral de ventana. Primer plano. No mira a cámara. no text. · **Veo:** Static camera. He swallows the pill, then touches his temple, still bothered. No dialogue. · _jj1 plano 14: en la ref va en 37,8-40,9 s · PANTALLA DIVIDIDA (franja de abajo) · VIDEO (versión en blanco y negro en la ref: se decide en edición)._ |
| **c1-3D-DOLOR-OIDO** · 3D de un hombre con dolor en el oído · 3D DIGITAL · entra en [DOLOR + SEMILLA DE CONSECUENCIA] | **Nanobanana:** 3D render médico realista de un hombre de 50 años de pie y de perfil, sostiene la mano contra la oreja, el oído iluminado en rojo, fondo celeste liso. Plano medio. No mira a cámara. Sin texto. · **Veo:** Static camera. He winces and touches his ear, the red glow pulses. No dialogue. · _jj1 plano 15: en la ref va en 40,9-44,8 s · franja de ABAJO (medido: caja abajo a la derecha, x 50-100 %, y 63-100 %; sin confirmar si es a todo el ancho) · VIDEO (3D médico, fondo celeste, oído y nervios en naranja). Texto «su tinnitus sigue exactamente igual» en edición._ |
| **c1-3D-OREJA** · 3D de la oreja iluminada · 3D DIGITAL · entra en [DOLOR + SEMILLA DE CONSECUENCIA] | **Nanobanana:** Render 3D médico realista de una oreja humana en primer plano con el canal auditivo iluminado en naranja, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The orange light in the ear canal pulses slowly. No dialogue. · _jj1 plano 15 (43,7-44,7 s): franja de abajo · VIDEO. Texto «aquí está porque falla» en edición._ |
| **c1-3D-FLUJO** · 3D de glóbulos rojos en un vaso sanguíneo · 3D DIGITAL · entra en [DOLOR + SEMILLA DE CONSECUENCIA] | **Nanobanana:** Render 3D médico realista del interior de un vaso sanguíneo rojo con glóbulos rojos circulando y partículas doradas brillantes. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. Red cells flow through the vessel carrying golden particles. No dialogue. · _jj1 plano 16: en la ref va en 44,8-49,2 s · PANTALLA DIVIDIDA (franja de abajo; medido 01-10, antes decía pantalla completa) · VIDEO. Texto «el ginkgo mejora la microcirculación, eso es ciencia real» en edición. Puede ser del banco si hay uno que cuente lo mismo._ |
| **c1-3D-NERVIO** · 3D del nervio auditivo inflamado con descargas · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** Render 3D médico microscópico del nervio auditivo inflamado en rojo dentro del caracol, con descargas eléctricas azules, tejido coclear de fondo. Sin texto. · **Veo:** Static camera. Blue electric discharges run along the red inflamed nerve. No dialogue. · _jj1 plano 17: en la ref va en 49,2-53,1 s · PANTALLA COMPLETA · VIDEO. Texto «pero tu nervio auditivo no es un problema de circulación» en edición._ |
| **c1-3D-ESTOMAGO** · 3D de la pastilla en el estómago y el hígado · 3D DIGITAL · entra en [DOLOR 1/2] | **Nanobanana:** Render 3D médico realista de una pastilla que se disuelve en el estómago y pasa al hígado, ambos resaltados en amarillo brillante, órganos de fondo. Sin texto. · **Veo:** Static camera. The pill dissolves in the stomach and the yellow glow moves to the liver. No dialogue. · _jj1 plano 19: en la ref va en 56,1-61,1 s · PANTALLA DIVIDIDA (franja de abajo) · VIDEO. Texto «el ginkgo se destruye en el estómago, pasa por el hígado y al nervio auditivo le llega…» en edición. Puede ser del banco (pastilla en el estómago)._ |
| **c1-3D-DISOLUCION** · 3D dividido: pastilla disuelta arriba, nervio auditivo con poca sustancia abajo · 3D DIGITAL · entra en [DOLOR 1/2] | **Nanobanana:** Render 3D médico dividido en dos: arriba una pastilla disolviéndose en jugo gástrico; abajo un nervio auditivo microscópico que recibe muy pocas partículas, brillando en rojo. Sin texto. · **Veo:** Static camera. The pill dissolves above while only a few particles reach the nerve below. No dialogue. · _jj1 plano 20: en la ref va en 61,1-66,2 s · PANTALLA COMPLETA, split arriba/abajo · VIDEO. Texto «menos del 5%…» en edición._ |

---

## R68 · c2 · 2 · de jj2 — Diario en 1ª persona (VO sobre b-roll)

Referencia **jj2** · VO sobre b-roll (reescrita 30-09: jj2 es 0 % habla en cuadro) · clips mudos de 3-4 s. · **9 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj2.jpg`_ — jj2 @ 3 s · diario en selfie, el mismo hombre en lugares distintos según el día.

### CLIPS MUDOS A GENERAR · 9 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · cerebro 2D radiografía** · [HOOK] «Día 0.» — **IMAGEN fija** · ref 0,0-0,8 s (muy rápido) · estilo ref: 2D radiografía, fondo negro, un hemisferio rojo y el otro azul | **Nanobanana:** Ilustración 2D tipo radiografía de un cerebro humano visto desde arriba, plano medio, un hemisferio en rojo brillante y el otro en azul, fondo negro liso. Sin texto. · **Veo:** — **IMAGEN fija**, no se anima |
| **02 · Día 0, selfie espejo en el gimnasio** · [HOOK] «Seis años continuos escuchando este zumbido en el oído que no se calla ni de noche.» — **IMAGEN fija** · ref 0,8-5,2 s · estilo ref: selfie ESPEJO | **Nanobanana:** ugc, selfie mirror shot. Hombre argentino 42 años, pelo corto oscuro, ojeras marcadas, buzo gris con capucha, de pie en un gimnasio de día, luz fría, sostiene el smartphone frente al espejo. Mira al espejo, cansado. Plano medio. no text. · **Veo:** — **IMAGEN fija**, no se anima |
| **03 · el frasco en la mano (POV)** · [HOOK + DOLOR] «Ya probé de todo y nada. A ver si esto sirve.» — **VIDEO** · ref 5,2-8,0 s · estilo ref: POV mano, close-up, mesa de madera | **Nanobanana:** POV en primera persona: mi mano sostiene un frasco de gotero Mentra cerrado, close-up, sobre una mesa de madera, luz de día. Nadie más en cuadro. · **Veo:** Static camera. The hand turns the Mentra dropper bottle slowly toward the lens. No dialogue. |
| **04 · el obrero con pitido (3D pixar)** · [DOLOR + SEMILLA DE CONSECUENCIA] «Manejaba todo el día con ese pitido volviéndome loco. En el silencio era imposible. Estaba a un paso de resignarme, como todos los que me decían que me acostumbrara.» — **VIDEO** · ref 8,0-12,8 s · estilo ref: 3D PIXAR close-up, fábrica, el oído resaltado | **Nanobanana:** 3D pixar, close-up de un obrero de pie con casco y chaleco reflectante en una fábrica luminosa, gesto de dolor, se toca la oreja; destello rojo-naranja en el oído. Sin texto. · **Veo:** Static camera. The worker winces and touches his ear, a red glow pulses inside it, then he lowers his hand tired. No dialogue. |
| **05 · Día 7, en la cabina del camión (selfie)** · [PRODUCTO 1/2] «Empecé con Mentra, un gotero sublingual:» — **IMAGEN fija** · ref 12,8-15,7 s · estilo ref: selfie, cabina de camión, chaleco, producto en la mano | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 42 años, pelo corto oscuro, chaleco reflectante sobre buzo, sentado en la cabina luminosa de un camión de día, aliviado, sostiene un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** — **IMAGEN fija**, no se anima |
| **06 · del oído al cerebro, naranja (perfil)** · [PRODUCTO 1/2] «15 gotas a la mañana y 15 a la noche, directo a la sangre para trabajar el riego del oído.» — **VIDEO** · ref 15,7-18,3 s · estilo ref: 3D médico, perfil, fondo TURQUESA liso, dolor resaltado en NARANJA del oído al cerebro | **Nanobanana:** 3D render médico realista de un hombre argentino de pie y de perfil, torso desnudo, fondo turquesa liso; recorrido del oído al cerebro resaltado en naranja brillante. Plano medio. Mira hacia adelante. Sin texto. · **Veo:** Static camera. The orange glow travels slowly from the ear up to the brain and softens. No dialogue. |
| **07 · aplicando el producto (3D pixar, fondo turquesa)** · [PRUEBA SOCIAL] «Día 7: esta semana se calmó, manejar por fin se siente tranquilo.» — **VIDEO** · ref 18,3-20,7 s · estilo ref: 3D PIXAR, fondo turquesa liso, aplicando el producto con destello en el oído | **Nanobanana:** 3D pixar, hombre de 42 años de pie, torso desnudo, fondo turquesa liso, sostiene un frasco de gotero Mentra cerrado junto al mentón, mira a cámara aliviado; destello suave en su oído. Primer plano. · **Veo:** Static camera. He lifts the Mentra bottle, smiles relieved, a soft glow spreads around his ear. No dialogue. |
| **08 · Día 20, en el living (selfie)** · [PRUEBA SOCIAL] «Día 20: pensaba que ya no había nada que hacer… y mirá. Como yo, más de 5.000 personas ya lo usan para bajarlo.» — **IMAGEN fija** · ref 20,7-23,0 s · estilo ref: selfie, sala de estar, sonriendo, producto en la mano | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 42 años, pelo corto oscuro, remera beige, sentado en el sillón del living de día con luz cálida, sonríe y muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** — **IMAGEN fija**, no se anima |
| **09 · endcard del frasco** · [OFERTA] «15 a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Te dejo el link abajo.» — **IMAGEN fija** · ref 23,0-24,6 s · estilo ref (medido 01-10 con `endcard_referencia.py`): PLACA DE DISEÑO GRÁFICO, no una foto — fondo de bosque verde oscuro con destellos de sol, producto flotando arriba con un destello, titular grande amarillo y blanco, lista de beneficios con tildes amarillas abajo y barra blanca al pie. Los textos van EN la imagen (Leandro 01-10), con la oferta del cliente: la ref dice «Garantía de 30 días / Compra 2 y la tercera gratis / Pídelo en Floravance.com» → acá 60 días · 2x1 · envío gratis · link abajo. El ícono de la mano que hace clic se anima en edición. | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque frondoso verde oscuro con destellos de sol; arriba, frasco de gotero Mentra cerrado flotando con un destello de luz. Cartel con título grande amarillo y blanco «Recuperá tu silencio», lista con tildes amarillas «60 días de garantía», «Hoy 2x1», «Envío gratis» y barra blanca redondeada al pie «Link abajo», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 144 palabras · ≈ 45-55 s · termina en «Te dejo el link abajo.»

```
Día 0. Seis años continuos escuchando este zumbido en el oído que no se calla ni de noche. Ya probé de todo y nada. A ver si esto sirve. Manejaba todo el día con ese pitido volviéndome loco.

En el silencio era imposible. Estaba a un paso de resignarme, como todos los que me decían que me acostumbrara. Empecé con Mentra, un gotero sublingual: 15 gotas a la mañana y 15 a la noche, directo a la sangre para trabajar el riego del oído.

Día 7: esta semana se calmó, manejar por fin se siente tranquilo. Día 20: pensaba que ya no había nada que hacer… y mirá. Como yo, más de 5.000 personas ya lo usan para bajarlo.

15 a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Te dejo el link abajo.
```

**Al bajar el audio:** tiene que durar ≈ 45-55 s y terminar en «Te dejo el link abajo.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

---

## R68 · c3 · 3 · de jj3 — «Dejá de leer foros de gente resignada» (VO sobre b-roll)

Referencia **jj3** · faceless, VO corrida. · **33 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj3.jpg`_ — jj3 @ 5 s · VO sobre b-roll, corte cada ~3 s.

### CLIPS MUDOS A GENERAR · 33 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · los ratones científicos (3D pixar)** · [HOOK 1/2] «Mirá lo que le pasa a tu pitido en el oído» — **VIDEO** · ref 0,00-1,63 s · plano 1 · ≈2,8 s · estilo ref: 3D pixar, oreja gigante que gotea sobre un queso, dos ratones científicos, laboratorio cálido | **Nanobanana:** 3D pixar, plano medio: dos ratones científicos con guardapolvo examinan con lupas una oreja humana enorme apoyada sobre un queso, laboratorio luminoso. Sin texto. · **Veo:** Static camera. The mice lean in and inspect the ear with their magnifying glasses. No dialogue. |
| **02 · la cabeza con ondas (3D)** · [HOOK 1/2] «cuando dejás de leer» — **BANCO** · ref 1,63-3,40 s · plano 2 · ≈1,3 s · 3D médico translúcido: cabeza de perfil naranja con anillos concéntricos que salen del oído, fondo oscuro | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: cabeza translúcida de perfil con ondas/anillos que salen del oído, fondo oscuro (índice local, `[sin usar]`). |
| **03 · el hombre frustrado en el foro (render 3d pictórico)** · [HOOK 1/2] «a la gente resignada en los foros de tinnitus.» — **VIDEO** · ref 3,40-5,60 s · plano 3 · ≈3,1 s (SOSTENIDO; absorbe el plano 4) · estilo ref: render 3d pictórico OSCURO (no ilustración plana), movimiento leve · el GLOBO «¡EL TINNITUS NO TIENE CURA!» va en edición (ver arriba) · al salir: BARRA DE LUZ blanca izq.→der. | **Nanobanana:** Render 3d pictórico de tono oscuro: hombre argentino 55 años canoso con bata, sentado de perfil frente a un escritorio, teclea en la computadora, frustrado, post-its en la pared, humo tenue, luz del monitor. Sin texto. · **Veo:** Static camera. He types on the keyboard, then stops, frustrated; the smoke drifts slowly on the wall. No dialogue. |
| **05 · dolor de cabeza ante la compu (cerebro rojo)** · [HOOK 2/2] «Si pasaste noches leyendo» — **VIDEO** · ref 9,10-10,20 s · plano 7 · ≈0,85 s (ráfaga rápida) · estilo ref: acting, hombre ante el monitor, manos en las sienes, CEREBRO ROJO brillante con ondas sobre la cabeza | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul marino, sentado ante el monitor de día, luz cálida, se aprieta las sienes con dolor; cerebro rojo con ondas sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He presses his temples and closes his eyes, the red brain glow pulses above his head. No dialogue. |
| **08 · la mujer ante la laptop (blanco y negro)** · [HOOK 2/2] «Si pasaste noches leyendo» — **VIDEO** · ref 13,90-15,80 s · plano 10 · ≈0,85 s (ráfaga rápida) · estilo ref: acting en BLANCO Y NEGRO (se pasa a b/n en edición), mujer 55 con sweater en el sillón, mano en la frente, laptop y taza | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años, pelo corto canoso, sweater, sentada en un sillón de día con luz tenue, laptop encendida y una taza, mano en la frente, agobiada. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She keeps her hand on her forehead, sighs and stares at the laptop. No dialogue. |
| **10 · el remolino de comentarios (render 3d)** · [HOOK 2/2] «que 'no tiene cura, que es para siempre',» — **VIDEO** · ref 18,10-21,90 s · plano 12 · ≈2,8 s (SOSTENIDO) · estilo ref: render 3d ultrarrealista cinematográfico OSCURO (no pixar), busto con ojos rojos en un remolino de burbujas grises y rojas · al salir: DISOLVENCIA ~0,3 s | **Nanobanana:** Render 3d ultrarrealista cinematográfico oscuro: busto de un hombre calvo con ojos rojos brillantes en medio de un remolino de burbujas de comentario grises y rojas, sin letras. Sin texto. · **Veo:** Static camera. The comment bubbles swirl around the man and close in, his red eyes glow. No dialogue. |
| **11 · el foro en el celular (POV)** · [HOOK 2/2] «esto te interesa.» — **VIDEO** · ref 22,00-25,17 s · plano 13 · ≈1,1 s · estilo ref: POV acostado, celular vertical frente a cámara con el hilo de comentarios de un foro, mano a la derecha (la ref es de noche → de día) | **Nanobanana:** POV acostado en la cama de día, primer plano: la mano sostiene un celular vertical frente a cámara, en la pantalla un hilo de comentarios de foro sin texto legible, luz tenue azulada. no text. · **Veo:** Static camera. The thumb scrolls slowly through the comments. No dialogue. |
| **13 · los frascos de medicamentos** · [DOLOR 1/2] «El problema de esos foros no es que mientan:» — **VIDEO** · ref 29,23-33,60 s · plano 15 · ≈3,0 s (SOSTENIDO) · estilo ref: acting, hombre 50 en la mesa de la cocina con pastillas en la palma y varios frascos | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul, sentado a la mesa de la cocina, resignado, toma una pastilla con agua, varios frascos sin marca delante, luz cálida de día. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He swallows a pill with a sip of water. No dialogue. |
| **14 · el audífono** · [DOLOR 1/2] «es que están llenos de gente que probó» — **VIDEO** · ref 33,60-34,97 s · plano 16 · ≈2,6 s · estilo ref: acting, hombre 60 frente al espejo del baño, dedos en la oreja | **Nanobanana:** ugc, iphone shot. Hombre argentino 60 años, pelo gris, camisa clara, de pie en su baño de día con luz clara, serio, se coloca un audífono en el oído frente al espejo. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He fits the hearing aid into his ear and checks it in the mirror. No dialogue. |
| **15 · las gotas en la oreja (por detrás del hombro)** · [DOLOR 1/2] «las soluciones equivocadas» — **VIDEO** · ref 34,97-36,33 s · plano 17 · ≈1,7 s (ráfaga) · estilo ref: acting desde atrás del hombro, gotero sobre la oreja, su cara en el espejo del baño | **Nanobanana:** ugc, iphone shot. Por detrás del hombro: hombre argentino 55 años, canoso, camisa azul, de pie frente al espejo del baño de día, concentrado, se pone gotas en el oído con un gotero genérico. No mira a cámara. no text. · **Veo:** Static camera. He tilts his head and squeezes the dropper at his ear. No dialogue. |
| **18 · el médico explica al paciente** · [DOLOR 1/2] «y sacó la conclusión equivocada.» — **VIDEO** · ref 41,77-45,43 s · plano 20 · ≈2,1 s (ráfaga) · estilo ref: acting, médico de bata que explica con las manos a un paciente de perfil (sin brazos cruzados), consultorio frío | **Nanobanana:** ugc, iphone shot. Médico argentino 50 años sentado, bata blanca, explica sereno con las manos a un paciente sentado de perfil, consultorio de día, luz fría. Plano medio. No miran a cámara. no text. · **Veo:** Static camera. The doctor explains with his hands, the patient listens. No dialogue. |
| **21 · el ginkgo baja al estómago (render 3d)** · [DOLOR 2/2] «Ginkgo en pastilla que se destruye en el estómago,» — **VIDEO** · ref 55,53-58,87 s · plano 24 · ≈3,4 s (SOSTENIDO) · estilo ref: render 3d en UNA sola imagen sin costura (no es pantalla dividida): arriba mano con frasco de ginkgo y taza, un tubo luminoso baja hasta un estómago 3D, la pastilla cae y se disuelve | **Nanobanana:** Render 3d en una sola imagen sin división: arriba, una mano sostiene un frasco de ginkgo sin marca junto a una taza; un tubo amarillo brillante baja hasta un estómago 3D abajo donde cae una pastilla. Sin texto. · **Veo:** Static camera. The pill drops down the glowing tube, dissolves in the stomach and the glow runs through the intestine. No dialogue. |
| **22 · la terapia de sonido (POV)** · [DOLOR 2/2] «terapia de sonido que solo tapa, audífonos carísimos…» — **VIDEO** · ref 58,87-60,97 s · plano 25 · ≈3,4 s (SOSTENIDO; absorbe el plano 26) · estilo ref: POV, celular en el aire frente a cámara con una app de sonido (onda y botones), el dedo toca; living desenfocado | **Nanobanana:** POV en primer plano: la mano, sosteniendo un celular en el aire frente a cámara con una app de sonido, una onda y botones, sin texto legible; el dedo toca la pantalla, living de día desenfocado. no text. · **Veo:** Static camera. The finger taps play and slides the volume. No dialogue. |
| **24 · la circulación (3D)** · [DOLOR 2/2] «nadie estaba tratando el origen.» — **BANCO** · ref 63,83-65,63 s · plano 27 · ≈2,1 s · 3D glóbulos rojos con partículas doradas en un vaso | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: glóbulos rojos fluyendo por un vaso sanguíneo (índice local, `[sin usar]`). |
| **25 · el estrés en la oficina (cerebro rojo)** · [SEMILLA DE CONSECUENCIA] «Y cada uno que fracasa lo escribe,» — **VIDEO** · ref 65,63-67,27 s · plano 28 · ≈2,3 s · estilo ref: acting, hombre 40 de camisa azul en la oficina, se pellizca el puente de la nariz, CEREBRO ROJO con ondas sobre la cabeza | **Nanobanana:** ugc, iphone shot. Hombre argentino 40 años, camisa azul, sentado en una oficina de día, estresado, se pellizca la nariz con los ojos cerrados; cerebro rojo con ondas sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He pinches the bridge of his nose and exhales, the red brain glow pulses. No dialogue. |
| **26 · el nervio que estalla (3D)** · [SEMILLA DE CONSECUENCIA] «y el que llega después lee que no hay esperanza.» — **VIDEO** · ref 67,27-70,63 s · plano 29 · ≈3,3 s (SOSTENIDO) · estilo ref: 3D médico translúcido, cabeza y cuello de perfil, fondo turquesa, el nervio naranja estalla en una esfera | **Nanobanana:** Render 3d médico translúcido de una cabeza y cuello de perfil, el oído y el nervio en naranja que estallan en una esfera de luz, fondo turquesa liso. Sin texto. · **Veo:** Static camera. The orange nerve bursts into a glowing sphere that expands. No dialogue. |
| **27 · las descargas hacia el cerebro (3D)** · [SEMILLA DE CONSECUENCIA] «Así te convencen de que te resignes.» — **VIDEO** · ref 70,63-73,57 s · plano 30 · ≈2,4 s · estilo ref: 3D médico, médula y nervio de tejido marrón rojizo con descargas doradas y naranjas hacia un cerebro | **Nanobanana:** Render 3D médico realista de la médula y el nervio, tejido marrón rojizo, con descargas eléctricas doradas y naranjas que viajan hacia el cerebro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. Golden electric discharges race along the nerve toward the brain. No dialogue. |
| **29 · el nervio inflamado (3D)** · [SEMILLA DE CONSECUENCIA 2/2] «Pero el origen de la enorme mayoría de los casos es» — **VIDEO** · ref 76,30-79,20 s · plano 32 · ≈3,4 s (SOSTENIDO; absorbe el plano 33) · estilo ref: 3D médico, oído interno azul con el nervio rojo inflamado y una esfera que pulsa | **Nanobanana:** Render 3D médico realista del oído interno en azul, el nervio auditivo inflamado en rojo con una esfera de luz que pulsa, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The red sphere on the inflamed nerve pulses. No dialogue. |
| **28 · el flujo restringido (3D)** · [SEMILLA DE CONSECUENCIA 2/2] «la mala circulación al oído y el estrés.» — **BANCO** · ref 73,57-76,30 s · plano 31 · ≈2,6 s · 3D microcapilar con glóbulos rojos y partículas de colores | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: microcapilar del oído con flujo que se estrecha (índice local, `[sin usar]`; si no hay uno que cuente lo mismo, generarlo). |
| **30 · los ojos cansados ante la pantalla** · [PRODUCTO 1/3] «Por eso Mentra va justo ahí:» — **VIDEO** · ref 83,27-87,33 s · plano 34 · ≈1,9 s (ráfaga) · estilo ref: acting, ojos cansados iluminados por la pantalla del celular (la ref es de madrugada → de día) | **Nanobanana:** ugc, iphone shot. Close-up de los ojos cansados de un hombre canoso sentado ante una notebook, iluminados por la pantalla, living de día con luz tenue. No mira a cámara. no text. · **Veo:** Static camera. He blinks slowly, eyes tired, then looks away from the screen. No dialogue. |
| **31 · selfie con el frasco (mujer)** · [PRODUCTO 1/3] «un gotero sublingual con 7 activos» — **VIDEO** · ref 87,33-89,33 s · plano 35 · ≈2,3 s (ráfaga) · estilo ref: selfie, mujer 45 pelo recogido en un living claro con cuadros, plano medio de torso; sube el producto a la altura de la oreja y lo muestra | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 45 años, pelo castaño recogido, de pie en un living claro con cuadros de día, sonríe y sostiene un frasco de gotero Mentra cerrado. Plano medio de torso. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles, raises the closed Mentra bottle to ear height, then shows it to the lens. Mouth closed. No dialogue. |
| **32 · el hombre con el frasco** · [PRODUCTO 2/3] «—ginkgo, melisa y vitaminas—» — **VIDEO** · ref 89,33-91,43 s · plano 36 · ≈1,9 s (ráfaga) · estilo ref: acting, hombre que aprieta el parche detrás de la oreja → frasco cerrado en la mano (no se aplica) | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul, de pie en la cocina de día con luz cálida, tranquilo, sostiene un frasco de gotero Mentra cerrado y lo mira. Primer plano. No mira a cámara. · **Veo:** Static camera. He turns the closed Mentra bottle in his hand, reading it. No dialogue. |
| **35 · los nutrientes viajan al oído (3D)** · [PRODUCTO 2/3] «que ayudan a mejorar el riego y a calmar esa hiperactividad,» — **BANCO** · ref 97,53-105,63 s · planos 39+40 · ≈3,9 s (SOSTENIDO) · 3D: esferas de colores que bajan por un capilar hasta el oído interno (la cámara las sigue, ~6 s) + oído en corte con flujos de colores hacia la cóclea (~2 s) | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco, DOS clips seguidos (o uno de ≥8 s): (1) partículas de colores que viajan por la sangre hasta el oído interno siguiendo el flujo; (2) oído en corte con flujos de colores hacia la cóclea (índice local, `[sin usar]`). |
| **36 · pastilla contra gotas (3D partido izq./der.)** · [PRODUCTO 3/3] «sin pasar por el estómago.» — **VIDEO** · ref 105,63-110,07 s · plano 41 · ≈1,7 s (ráfaga) · estilo ref: 3D en PANTALLA DIVIDIDA VERTICAL (izquierda/derecha, costura al 50 %, sin separador); el subtítulo cruza la costura | **Nanobanana:** Render 3D dividido verticalmente al medio, sin separador: a la izquierda una pastilla blanca que se deshace en líquido gástrico dorado; a la derecha oreja y cuello de perfil con una aureola dorada y estelas de luz. Sin texto. · **Veo:** Static camera. The pill dissolves on the left while golden light trails rise along the neck on the right, turning orange. No dialogue. |
| **37 · la mujer en la oficina (cerebro verde)** · [PRUEBA SOCIAL] «Y a diferencia de lo que leíste,» — **VIDEO** · ref 110,07-112,07 s · plano 42 · ≈2,1 s (ráfaga) · estilo ref: acting, mujer 35 de coleta y blusa celeste tipeando de perfil en una oficina luminosa, CEREBRO HOLOGRÁFICO VERDE sobre la cabeza y nervio verde por oreja y cuello | **Nanobanana:** ugc, iphone shot. Mujer argentina 35 años, coleta, blusa celeste, sentada de perfil tipeando en una laptop, oficina luminosa de día, relajada; cerebro y nervio verdes holográficos sobre cabeza y cuello. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She types calmly, the green holographic brain glows softly. No dialogue. |
| **38 · del dolor al alivio (render 3d)** · [PRUEBA SOCIAL] «a la gente le baja de a poco:» — **VIDEO** · ref 112,07-115,97 s · plano 43 · ≈1,9 s (ráfaga) · estilo ref: render 3d ultrarrealista, hombre joven sin remera de perfil, mano junto al oído, fondo turquesa; el naranja pasa a VERDE y la mueca a sonrisa · al salir: DISOLVENCIA ~0,4 s (entra al 40) | **Nanobanana:** Render 3d ultrarrealista médico: hombre de 28 años sin remera, de perfil, mano en la mandíbula junto al oído, mueca de dolor, el oído y el cerebro iluminados en naranja, fondo turquesa liso. Sin texto. · **Veo:** Static camera. The orange glow in his ear and brain turns green and his grimace becomes a smile. No dialogue. |
| **40 · las ondas cerebrales se calman (3D)** · [PRUEBA SOCIAL] «más de 5.000 personas ya lo usan para bajarlo.» — **VIDEO** · ref 118,80-122,27 s · plano 45 · ≈3,0 s (SOSTENIDO) · estilo ref: 3D, cerebro con un rayo cian que se vuelve ondas calmas | **Nanobanana:** Render 3D médico realista de un cerebro con ondas eléctricas que se vuelven suaves y parejas, luz azul calma, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The brain waves slow down and smooth out in blue light. No dialogue. |
| **41 · el frasco en la mano (interior)** · [OFERTA] «15 gotas a la mañana y 15 a la noche.» — **VIDEO** · ref 122,27-124,73 s · plano 46 · ≈2,5 s · estilo ref: producto, mano con el sobre en un parque (aire libre → interior) | **Nanobanana:** Close-up de una mano apoyada en el marco de una ventana del living de día, sostiene un frasco de gotero Mentra cerrado. Nadie más en cuadro. · **Veo:** Static camera. The hand turns the closed Mentra bottle slowly toward the lens. No dialogue. |
| **42 · la mujer serena (cerebro verde)** · [OFERTA] «La próxima vez que abras ese foro,» — **VIDEO** · ref 124,73-127,10 s · plano 47 · ≈2,3 s · estilo ref: acting, mujer 50 de camisa blanca de perfil, CEREBRO VERDE holográfico, sube la mano a la frente (playa al atardecer → living de día) | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, camisa blanca, de pie y de perfil junto a la ventana del living luminoso de día, serena, cerebro holográfico verde sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She raises a hand to her forehead and smiles, the green brain glows. No dialogue. |
| **43 · la guitarra en casa (cerebro verde)** · [OFERTA] «que sea para contar tu propia historia.» — **VIDEO** · ref 127,10-129,77 s · plano 48 · ≈2,4 s · estilo ref: acting, hombre 65 tocando la guitarra en el living, CEREBRO VERDE y nervio sobre la cabeza | **Nanobanana:** ugc, iphone shot. Hombre argentino 65 años, pelo blanco, sweater gris, toca la guitarra sentado en el living de día, luz cálida, sereno; cerebro y nervio verdes holográficos sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He strums the guitar slowly, relaxed. No dialogue. |
| **46 · selfie con el frasco (45 años)** · [OFERTA] «60 días de garantía y hoy 2x1 con envío gratis.» — **VIDEO** · ref 133,77-136,83 s · plano 51 · ≈3,0 s (SOSTENIDO) · estilo ref: hombre 45 sonriente a cámara con el producto en la oficina | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 45 años, pelo corto oscuro, camisa celeste, sentado en una oficina luminosa de día, sonríe y sostiene un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles into the lens and lifts the Mentra bottle slightly. Mouth closed. No dialogue. |
| **49 · el frasco girando** · [OFERTA] «Link abajo.» — **VIDEO** · ref 139,80-143,87 s · plano 54 · ≈0,7 s de voz + cola hasta la placa (la ref lo sostiene 4,1 s) · estilo ref: producto 3D girando sobre su eje, fondo degradé durazno-celeste · el SELLO «60 DÍAS» dorado translúcido va en edición, abajo a la derecha del frasco | **Nanobanana:** Close-up, render 3D de un frasco de gotero Mentra cerrado girando lento sobre su eje, fondo degradé durazno a celeste con reflejos suaves. Nadie en cuadro. · **Veo:** Static camera. The Mentra bottle rotates slowly on its axis. No dialogue. |
| **50 · la placa final** · [OFERTA] «Link abajo.» — **IMAGEN fija** · ref 143,87-144,59 s · plano 55 · estilo ref (auditoría 02-10): PLACA DE DISEÑO GRÁFICO sobre foto de bosque, QUIETA, dura sólo 0,7 s — titular en sans condensada gruesa crema-dorada SIN cursiva, en 3 renglones arriba; producto al centro; lista con tildes verdes; botón píldora abajo con borde dorado y relleno oliva. El sello «60 DÍAS» NO va en la placa (va en el clip 49). Los textos van EN la imagen, con la oferta del cliente. | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque verde denso; al centro, frasco de gotero Mentra cerrado. Cartel con título grande crema dorado en letra sans condensada gruesa, sin cursiva, en tres renglones arriba «Recuperá tu silencio», lista con tildes verdes «60 días de garantía», «Hoy 2x1», «Envío gratis» y abajo un botón píldora con borde dorado y relleno verde oliva «Link abajo», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 222 palabras · ≈ 69-85 s · termina en «Link abajo.»

```
Mirá lo que le pasa a tu pitido en el oído cuando dejás de leer a la gente resignada en los foros de tinnitus. Si pasaste noches leyendo que 'no tiene cura, que es para siempre', esto te interesa.

El problema de esos foros no es que mientan: es que están llenos de gente que probó las soluciones equivocadas y sacó la conclusión equivocada. Ginkgo en pastilla que se destruye en el estómago, terapia de sonido que solo tapa, audífonos carísimos… nadie estaba tratando el origen.

Y cada uno que fracasa lo escribe, y el que llega después lee que no hay esperanza. Así te convencen de que te resignes.

Pero el origen de la enorme mayoría de los casos es la mala circulación al oído y el estrés. Por eso Mentra va justo ahí: un gotero sublingual con 7 activos —ginkgo, melisa y vitaminas— que ayudan a mejorar el riego y a calmar esa hiperactividad, sin pasar por el estómago.

Y a diferencia de lo que leíste, a la gente le baja de a poco: más de 5.000 personas ya lo usan para bajarlo. 15 gotas a la mañana y 15 a la noche. La próxima vez que abras ese foro, que sea para contar tu propia historia. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo.
```

**Al bajar el audio:** tiene que durar ≈ 69-85 s y terminar en «Link abajo.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

---

## R68 · c4 · 4 · de jj4 — «Mirá lo que le ocurre a tu oído» (mecanismo · VO sobre b-roll)

Referencia **jj4** · faceless, VO corrida. · **14 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj4.jpg`_ — jj4 @ 5 s · VO sobre animación del mecanismo (el parche pasa a sublingual).

### CLIPS MUDOS A GENERAR · 14 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el líquido dorado llega al oído (render de fantasía)** · [HOOK] «Mirá lo que le ocurre a tu oído cuando por fin le llega lo que necesita para bajar el zumbido.» — **VIDEO** · ref 0,0-1,9 s · estilo ref: render 3d ultrarrealista cinematográfico de fantasía (no ugc): anciano con capucha burdeos bordada en oro, tetera antigua, joven de ojos cerrados que termina sonriendo, brillo naranja en el oído, fondo marrón oscuro cálido | **Nanobanana:** Render 3d ultrarrealista cinematográfico: anciano con capucha burdeos bordada en oro vierte líquido dorado de una tetera antigua en el oído de un joven de perfil, ojos cerrados, oído con brillo naranja, fondo marrón oscuro cálido. Sin texto. · **Veo:** Static camera. The golden liquid pours slowly into the ear, the young man keeps his eyes closed and ends up smiling. No dialogue. |
| **02 · el médico con el frasco** · [HOOK] — **VIDEO** · ref 1,9-3,9 s · estilo ref: filmado por otro, médico 50 de bata, plano medio-corto (se ven las dos manos), láminas de anatomía del oído y diplomas detrás, sonríe a cámara; a ~3,2 s mira el producto y vuelve a cámara | **Nanobanana:** ugc, iphone shot. Médico argentino 50 años, bata blanca, de pie en su consultorio de día con láminas del oído detrás, sonriente, sostiene un frasco de gotero Mentra cerrado al pecho. Plano medio corto. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles at the lens, glances down at the Mentra bottle and looks back at the lens. Mouth closed. No dialogue. |
| **03 · el paciente acostado y la mano del médico** · [DOLOR] «Porque el que convive con ese pitido probó de todo por afuera…» — **VIDEO** · ref 3,9-5,6 s · estilo ref: close-up, paciente acostado de perfil con los ojos cerrados; el médico, cortado arriba a la izquierda, con GUANTES AZULES le apoya la mano en la mandíbula (en la ref pega el parche: acá NO se aplica nada, el paciente no asiente) | **Nanobanana:** ugc, iphone shot. Close-up: paciente joven acostado de perfil, ojos cerrados, sereno; un médico con guantes azules, cortado arriba, le toca la mandíbula y sostiene un frasco de gotero Mentra cerrado. Consultorio de día, luz fría. No mira a cámara. · **Veo:** Static camera. The gloved hand rests on the patient's jaw, the patient keeps his eyes closed, calm. No dialogue. |
| **04 · se toca detrás de la oreja, aliviada** · [DOLOR] «…pero nada llegó a la zona donde nace el ruido.» — **VIDEO** · ref 5,6-8,1 s · estilo ref: filmado por otro (no selfie), plano medio, mujer de coleta negra alta, aros grandes y remera roja, de PERFIL en una cocina blanca con ventana, relajada; se toca detrás de la oreja, sonríe y cierra los ojos al final (en la ref señala el parche) | **Nanobanana:** ugc, iphone shot. Mujer argentina 40 años, coleta negra alta, aros grandes, remera roja, de pie y de perfil en su cocina blanca de día, relajada, se toca detrás de la oreja. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She touches the spot behind her ear, smiles and slowly closes her eyes, relieved. No dialogue. |
| **05 · la cabeza translúcida y el chorro hacia el oído (3D)** · [SEMILLA DE CONSECUENCIA] «Y esa es la clave: si el activo no llega al oído interno, el zumbido no se mueve.» — **BANCO** · ref 8,1-12,2 s · estilo ref: 3D, cabeza translúcida violeta-azul de perfil con el cerebro y el oído iluminados, chorro de partículas de colores que sube por el cuello hasta el oído (4,1 s) | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: cabeza humana translúcida de perfil con el oído y el cerebro iluminados y un chorro de partículas de colores que sube por el cuello hasta el oído (buscar por contenido en el índice local, `[sin usar]`; si no hay uno que cuente lo mismo, generarlo). |
| **06 · la gota bajo la lengua (3D sublingual)** · [PRODUCTO 1/2] «Con Mentra, las gotas van debajo de la lengua directo a la sangre,» — **BANCO** · ref 12,2-14,6 s · estilo ref: 3D médico microscópico de la absorción por la piel → pasa a sublingual | **DEL BANCO (no se genera):** 3D sublingual del banco (`sublingual/`, p. ej. `the_drops_absorb_und_1783638239184.mp4`): las gotas se absorben bajo la lengua y pasan a la sangre. |
| **07 · el oído interno recibe (3D)** · [PRODUCTO 1/2] «…y de ahí a la zona del oído,» — **BANCO** · ref 14,6-17,8 s · estilo ref: 3D médico, interior del oído, flujo multicolor | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: oído interno que se ilumina cuando le llega un flujo dorado (índice local, `[sin usar]`). |
| **08 · los microvasos se abren (3D)** · [PRODUCTO 2/2] «…ayudando a abrir la microcirculación que alimenta el oído interno.» — **BANCO** · ref 17,8-21,7 s · estilo ref: 3D médico microscópico, microvasos dilatándose, dorado y rosa | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: vasos finos que se abren y se llenan de flujo, tono dorado y rosa, alrededor del oído interno. |
| **09 · el frasco en la bandeja del avión (POV)** · [PRODUCTO 2/2] «7 activos, sin pasar por el estómago.» — **VIDEO** · ref 21,7-23,8 s · estilo ref: POV de pasajero, plano medio: mesa plegable con el producto ACOSTADO, respaldo gris, ventanilla arriba a la izquierda, rodillas con jean abajo, luz de día (casi quieto) | **Nanobanana:** POV de pasajero sentado en un avión de día, plano abierto: frasco de gotero Mentra cerrado acostado sobre la mesa plegable, respaldo gris adelante, ventanilla con luz de día, rodillas con jean abajo. · **Veo:** Static camera. Soft daylight shifts slowly across the bottle. No dialogue. |
| **10 · selfie en el living (60 años)** · [PRUEBA SOCIAL] «Con las semanas, el zumbido empieza a pesar cada vez menos.» — **VIDEO** · ref 23,8-26,2 s · estilo ref: selfie, mujer 58 con blusa floreada, sube el producto desde el pecho hasta el mentón, brazo del selfie visible abajo (ref: parque → interior) | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 60 años, blusa floreada, de pie en el living junto a la ventana, luz cálida de día, sonríe y sostiene un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles and raises the Mentra bottle from her chest up to her chin, her selfie arm visible at the bottom. Mouth closed. No dialogue. |
| **11 · selfie en la sala (35 años)** · [PRUEBA SOCIAL] «Más de 5.000 personas ya lo usan para bajarlo.» — **VIDEO** · ref 26,2-28,8 s · estilo ref: selfie, mujer 38 con musculosa verde, el producto GRANDE y cerca del lente a la izquierda del cuadro, ella a la derecha; mira a cámara y cierra los ojos al final (ref: jardín → interior) | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 35 años, musculosa verde, de pie en una sala luminosa con plantas de día, sonríe; adelante, cerca del lente, sostiene grande un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles with the Mentra bottle close to the lens, then closes her eyes. Mouth closed. No dialogue. |
| **12 · el frasco vuela hacia el cuello (3D)** · [OFERTA] «15 gotas a la mañana y 15 a la noche.» — **VIDEO** · ref 28,8-31,4 s · estilo ref: 3D, fondo crema-durazno, silueta translúcida de perfil mirando a la derecha con un orbe amarillo-naranja en el oído; el envase se acerca al cuello | **Nanobanana:** Render 3D, close-up: frasco de gotero Mentra cerrado flotando hacia el cuello de una silueta humana translúcida de perfil mirando a la derecha, con un orbe amarillo naranja en el oído, fondo crema durazno liso. · **Veo:** Static camera. The Mentra bottle glides toward the neck of the silhouette, the orb in the ear glows brighter. No dialogue. |
| **13 · el frasco girando** · [OFERTA] «60 días de garantía y hoy 2x1 con envío gratis.» — **VIDEO** · ref 31,4-34,9 s · estilo ref: producto rotando en 3D sobre durazno claro · el sello circular «60 días», MUY tenue, asoma ~0,6 s a la derecha del frasco y se va: en edición, no en la imagen | **Nanobanana:** Close-up, render 3D de un frasco de gotero Mentra cerrado girando lento sobre su eje, fondo durazno claro liso. Nadie en cuadro. · **Veo:** Static camera. The Mentra bottle rotates slowly on its axis. No dialogue. |
| **14 · endcard** · [OFERTA] «Tocá el botón de abajo.» — **IMAGEN fija** · ref 34,9-37,7 s (2,8 s) · estilo ref (auditoría 02-10): PLACA DE DISEÑO GRÁFICO **ANIMADA** sobre foto de bosque de árboles altos con sol — de arriba abajo: titular amarillo arena en serif gruesa («Recuperá / tu / silencio»), producto flotando al centro, óvalo translúcido con borde dorado, lista con tildes doradas, píldora inferior. Los textos van EN la imagen, con la oferta del cliente; en edición: el fondo queda quieto, el brillo recorre el producto y una MANITO hace clic sobre el óvalo con un anillo de onda. Sin subtítulo encima. | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque de árboles altos con sol entre las ramas; al centro, frasco de gotero Mentra cerrado flotando con un brillo. Cartel con título grande amarillo arena arriba «Recuperá tu silencio», óvalo translúcido de borde dorado «Tocá el botón de abajo», lista con tildes doradas «60 días de garantía», «Hoy 2x1», «Envío gratis» y píldora inferior «Link abajo», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 144 palabras · ≈ 45-55 s · termina en «Tocá el botón de abajo.»

```
Mirá lo que le ocurre a tu oído cuando por fin le llega lo que necesita para bajar el zumbido.

Porque el que convive con ese pitido probó de todo por afuera, pero nada llegó a la zona donde nace el ruido. Y esa es la clave: si el activo no llega al oído interno, el zumbido no se mueve.

Con Mentra, las gotas van debajo de la lengua directo a la sangre, y de ahí a la zona del oído, ayudando a abrir la microcirculación que alimenta el oído interno. 7 activos, sin pasar por el estómago.

Con las semanas, el zumbido empieza a pesar cada vez menos. Más de 5.000 personas ya lo usan para bajarlo.

15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Tocá el botón de abajo.
```

**Al bajar el audio:** tiene que durar ≈ 45-55 s y terminar en «Tocá el botón de abajo.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

---

## R68 · c5 · 5 · de jj5 — «¿Cuántas contaste?» · conteo de señales (avatar médico)

Referencia **jj5** · clip de 8 s. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj5.jpg`_ — jj5 @ 10 s · un solo plano sostenido, médico a cámara.

### PROMPT DE IMAGEN (Nanobanana) — MEDICO

```
ugc, iphone shot. Médico argentino 38 años, pelo oscuro rulado, barba corta, ambo celeste, sentado de día en una silla negra, consultorio de pared crema con otoscopios. Plano medio a la altura de los ojos. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Medico | HOOK | **≈8,9 s** habla · 118 fonemas |
| 2 | Medico | DOLOR 1/2 | **≈8,5 s** habla · 113 fonemas |
| 3 | Medico | DOLOR 2/2 | **≈8,5 s** habla · 113 fonemas |
| 4 | Medico | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 5 | Medico | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,4 s** habla · 112 fonemas |
| 6 | Medico | PRODUCTO | **≈9,4 s** habla · 125 fonemas |
| 7 | Medico | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 8 | Medico | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,9 s · HOOK**
```
[UGC, MALE, 38, ARGENTINIAN.] Audioline: "Uno, dos, tres, cuatro, cinco… ¿cuántas de estas señales tenés? Si son dos o más, hay un factor oculto que las conecta todas: la microcirculación de tu oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,5 s · DOLOR 1/2**
```
[UGC, MALE, 38, ARGENTINIAN.] Audioline: "Y hay una señal más que no podés ver: no aparece en el espejo ni en la piel. **Esto lo tendría que saber todo el mundo. Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,5 s · DOLOR 2/2**
```
[UGC, MALE, 38, ARGENTINIAN.] Audioline: "Pasa en los vasos más finos del oído interno, y la mayoría de los médicos la deja pasar. **Es una de esas cosas que conviene saber. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 38, ARGENTINIAN.] Audioline: "Ese bloqueo silencioso muestra qué ahogado está el nervio auditivo, no de hoy: desde hace meses. **Y te lo digo con conocimiento de causa. De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · SEMILLA DE CONSECUENCIA + PRODUCTO**
```
[UGC, MALE, 38, ARGENTINIAN.] Audioline: "Y muchos de los que empiezan con ese zumbido nunca lo bajan, porque atacan lo de afuera. El tema es de absorción local. **Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈9,4 s · PRODUCTO**
```
[UGC, MALE, 38, ARGENTINIAN.] Audioline: "Por eso Mentra es sublingual: entra directo a la sangre y ayuda a mejorar el riego en la zona del oído, con 7 activos que trabajan esa microcirculación." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC, MALE, 38, ARGENTINIAN.] Audioline: "Cuando el problema se ataca desde ahí, el zumbido empieza a bajar. Más de 5.000 personas ya lo usan para bajarlo. **Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA**
```
[UGC, MALE, 38, ARGENTINIAN.] Audioline: "15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 5

| plano | prompts |
|---|---|
| **c5-INS-OFICINA** · mujer en la oficina con la oreja encendida (filtro azul) · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Mujer argentina 48 años, camisa azul, sentada en una oficina con colegas desenfocados, molesta, mano en la mejilla, la oreja con un brillo naranja amarillo, filtro azul térmico. Plano medio corto. No mira a cámara. no text. · **Veo:** — **IMAGEN fija**, no se anima · _jj5 plano 1 (auditoría 02-10): en la ref va en 0,00-0,43 s, sobre «Uno» · IMAGEN fija a PANTALLA COMPLETA con el médico recortado encima en PIP abajo a la izquierda (x 3-52 %, y 57-100 %) · duotono azul/térmico. Faltaba (la nota vieja llamaba «plano 1» a la espalda)._ |
| **c5-INS-ESPALDA** · hombre junto al auto con dolor; columna y oído en naranja · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, campera gris, de pie junto al auto en el garaje de día, luz ámbar, dolorido, mano en la cintura; columna y oído en naranja. Plano medio. No mira a cámara. no text. · **Veo:** — **IMAGEN fija**, no se anima · _jj5 plano 2 (auditoría 02-10): en la ref va en 0,43-0,97 s, sobre «Dos» · IMAGEN fija a PANTALLA COMPLETA con el médico recortado encima en PIP abajo a la izquierda · tono ámbar. La ref es en la calle al atardecer, junto a la puerta abierta del auto: acá garaje de día._ |
| **c5-INS-CAMA** · hombre sin dormir al borde de la cama; cerebro y columna en rojo · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años sentado al borde de la cama de día, cortinas cerradas, una mujer duerme atrás, agotado; cerebro y columna dibujados con luz roja y rayos. Plano medio. No mira a cámara. no text. · **Veo:** — **IMAGEN fija**, no se anima · _jj5 plano 3 (auditoría 02-10): en la ref va en 0,97-1,43 s, sobre «Tres» · IMAGEN fija a PANTALLA COMPLETA con el médico recortado encima en PIP abajo a la izquierda. La ref es de NOCHE (insomnio, reloj despertador): acá de día con las cortinas cerradas. Faltaba._ |
| **c5-INS-AVION** · hombre sentado en el avión se toma la oreja · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Close-up de un hombre argentino 50 años sentado junto a la ventanilla de un avión de día con luz fría, se toma la oreja con molestia. No mira a cámara. no text. · **Veo:** — **IMAGEN fija**, no se anima · _jj5 plano 4 (auditoría 02-10): en la ref va en 1,43-1,97 s, sobre «Cuatro» · IMAGEN fija a PANTALLA COMPLETA con el médico recortado encima en PIP abajo a la izquierda (no recuadro)._ |
| **c5-INS-COCLEA** · 3D de la cóclea con el canal auditivo en rojo · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D médico realista de la cóclea y el oído interno en close-up, el canal auditivo resaltado en rojo brillante, fondo anatómico oscuro. Sin texto. · **Veo:** — **IMAGEN fija**, no se anima · _jj5 plano 5 (auditoría 02-10): en la ref va en 1,97-2,50 s, sobre «Cinco» · IMAGEN fija (render de 0,5 s, no video) a PANTALLA COMPLETA con el médico recortado encima en PIP abajo a la izquierda. En la ref: brasas rojas y chispas sobre fondo azul negro. A los 2,5 s el médico vuelve a pantalla completa y queda solo hasta el final._ |

---

## R68 · c6 · 6 · de jj6 — Otorrino 40 años · «por qué nada te lo bajó» (avatar médico)

Referencia **jj6** · clip de 8 s. · **11 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj6.jpg`_ — jj6 @ 6 s · otorrino mayor con lámina del nervio auditivo detrás.

### PROMPT DE IMAGEN (Nanobanana) — ESCRITORIO

```
ugc, iphone shot. Otorrino argentino 68 años, pelo y bigote canosos, anteojos, guardapolvo blanco, sentado tras un escritorio de madera de día, biblioteca detrás y una lámina del oído interno, con la cóclea y el nervio auditivo arriba a la derecha y el título INFLAMACIÓN DEL NERVIO AUDITIVO, sin comillas. Plano medio. Mira a cámara. TEXTO SIEMPRE EN ESPAÑOL.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 11 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Escritorio | HOOK 1/2 | **≈8,4 s** habla · 112 fonemas |
| 2 | Escritorio | HOOK 2/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Escritorio | DOLOR 1/2 | **≈8,5 s** habla · 113 fonemas |
| 4 | Escritorio | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 5 | Escritorio | SEMILLA DE CONSECUENCIA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 6 | Escritorio | SEMILLA DE CONSECUENCIA 2/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | Escritorio | PRODUCTO 1/2 | **≈8,5 s** habla · 113 fonemas |
| 8 | Escritorio | PRODUCTO 2/2 | **≈8,5 s** habla · 113 fonemas |
| 9 | Escritorio | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 10 | Escritorio | PRUEBA SOCIAL + OFERTA | **≈8,6 s** habla · 114 fonemas |
| 11 | Escritorio | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK 1/2**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Mirá bien lo que le pasa a tus oídos con el zumbido. **Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · HOOK 2/2**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Soy otorrinolaringólogo, 40 años tratando el tinnitus, y el problema no es la edad ni que tengas los oídos sucios. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,5 s · DOLOR 1/2**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Seguro escuchaste a alguien decir que su médico le dijo 'aprendé a vivir con ese zumbido'. **Y te lo digo con conocimiento de causa. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR 2/2**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Lo escuché cientos de veces, y sé lo que viene: años probando tratamientos que nunca llegan al origen. **Es algo que casi nadie te explica. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · SEMILLA DE CONSECUENCIA 1/2**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Porque el problema casi nunca está en el oído: está en el riego que le llega. **Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · SEMILLA DE CONSECUENCIA 2/2**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Y mientras no se toque eso, el nervio sigue mandando esa señal que escuchás como pitido. **Lo digo con total tranquilidad. Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,5 s · PRODUCTO 1/2**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Y te explico por qué nada de lo que compraste lo movió: el ginkgo en pastilla se degrada en el estómago, el magnesio igual, las vitaminas lo mismo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · PRODUCTO 2/2**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "No es que no sirvan: es la vía equivocada. Por eso Mentra es sublingual, entra directo a la sangre, con 7 activos para el riego del oído. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Lo que muchos reportan es que con el tiempo el pitido se vuelve más bajo, más manejable, y vuelven a dormir. **Lo repito porque importa mucho. Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,6 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Más de 5.000 personas ya lo usan. 15 gotas a la mañana y 15 a la noche. **Y nadie te lo dice así de claro. Esto conviene tenerlo claro. Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**11 · ≈8,4 s · OFERTA**
```
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Con 60 días de garantía: si no notás la diferencia, te devolvemos el dinero. Y hoy va 2x1 con envío gratis. Enlace abajo. **De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 9

| plano | prompts |
|---|---|
| **c6-FLASH** · flashback retro en color sepia: el otorrino joven revisa un oído con el otoscopio · ACTING · entra en [HOOK 2/2] | **Nanobanana:** Toma retro en color cálido sepia: otorrino argentino 38 años, pelo oscuro, bigote, anteojos, sentado de perfil, concentrado, revisa con un otoscopio el oído de un paciente de polo blanco. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He examines the patient's ear with the otoscope and takes a note. No dialogue. · _jj6 plano 10 (auditoría 02-10): en la ref va en 14,10-15,53 s, sobre «soy otorrinolaringólogo, 40 años tratando el tinnitus» (= nuestro HOOK 2/2) · PANTALLA COMPLETA · VIDEO mudo en COLOR cálido sepia, tipo años 80 (NO blanco y negro) · entra con una LUZ cálida de 0,2 s: la ÚNICA transición del video (el resto, cortes secos). Le sigue `c6-PONENCIA-RETRO`._ |
| **c6-INS-RATONES** · la oreja derretida y los ratones científicos (insert inferior) · 3D DIGITAL · entra en [HOOK 1/2] | **Nanobanana:** Render 3d: oreja humana gigante derretida que gotea miel sobre un queso gruyer, dos ratoncitos científicos con pinzas, imágenes de resonancia de cerebro a los costados, luz cálida. Sin texto. · **Veo:** — **IMAGEN fija**, no se anima · _jj6 plano 2 (auditoría 02-10): en la ref va en 0,47-2,43 s, sobre «Mirá bien lo que le pasa a tus oídos» · INSERT INFERIOR sin borde ni sombra, esquinas rectas (x 18-82 %, y 53-98 %): tapa torso y piernas del otorrino, nunca la cabeza ni la lámina · IMAGEN fija (si en la ref se mueve, no se ve claro). Faltaba._ |
| **c6-3D-CEREBRO** · 3D de la cabeza y el haz del nervio auditivo · 3D DIGITAL · entra en [HOOK 1/2] | **Nanobanana:** Render 3D médico de una cabeza translúcida de tres cuartos por detrás: arriba un haz de fibras del nervio rojo naranja con ondas concéntricas; partículas de colores suben por el cuello al oído; fondo marrón dorado. Sin texto. · **Veo:** Static camera. Colored particles rise along the neck to the ear while the nerve fibers pulse with concentric waves. No dialogue. · _jj6 plano 3 (auditoría 02-10): en la ref va en 2,43-4,57 s · PANTALLA COMPLETA · VIDEO mudo. En la ref las partículas salen de un parche en la mandíbula: acá sin producto._ |
| **c6-3D-CABEZA-ONDAS** · 3D de la cabeza transparente con ondas rojas · 3D DIGITAL · entra en [HOOK 1/2] | **Nanobanana:** Render 3D médico realista de una cabeza humana transparente de perfil, ondas sonoras rojas saliendo de la zona del oído, fondo marrón oscuro. Sin texto. · **Veo:** Static camera. Red sound waves pulse out of the ear. No dialogue. · _jj6 plano 5 (auditoría 02-10): en la ref va en 5,13-6,47 s · PANTALLA COMPLETA · VIDEO mudo (las ondas se intensifican hacia el final); entre 4,57 y 5,13 s, el otorrino solo. Puede ser del banco (cabeza translúcida de perfil con ondas rojas)._ |
| **c6-INS-DOLOR** · hombre canoso con dolor en el dormitorio (cerebro rojo, insert inferior) · ACTING · entra en [HOOK 2/2] | **Nanobanana:** ugc, iphone shot. Hombre argentino 58 años, canoso, de perfil, sentado en su dormitorio de día, lámpara encendida, dolorido, manos en la cabeza y el oído; cerebro rojo sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He holds his head and ear, wincing, the red brain glow pulses. No dialogue. · _jj6 plano 7 (auditoría 02-10): en la ref va en 7,13-9,03 s · INSERT INFERIOR sin borde ni sombra, esquinas rectas (x 14-85 %, y 57-90 %): tapa torso y piernas del otorrino, nunca la cabeza ni la lámina · VIDEO (en la ref casi fijo: no se ve claro). La ref es un dormitorio con la lámpara encendida: acá de día._ |
| **c6-INS-COCLEA** · 3D: viaje por el oído hasta la cóclea (insert inferior) · 3D DIGITAL · entra en [HOOK 2/2] | **Nanobanana:** Render 3D médico realista de una oreja humana en primer plano, piel marrón rosada, la entrada del conducto auditivo al centro, fondo oscuro. Sin texto. · **Veo:** Slow push-in through the ear: the camera travels from the outer ear down the red canal to the cochlea and golden ossicles on a black background, which slowly rotate. No dialogue. · _jj6 plano 8 (auditoría 02-10): en la ref va en 9,03-11,57 s · INSERT INFERIOR en el mismo lugar que el anterior (x 15-85 %, y 55-92 %), sin borde · VIDEO 3D con movimiento de cámara «viaje al interior»: oreja → conducto rojo → cóclea y huesecillos dorados que rotan. Sale con corte seco._ |
| **c6-PONENCIA-RETRO** · toma retro en color sepia: el otorrino joven da una ponencia · ACTING · entra en [HOOK 2/2] | **Nanobanana:** Toma retro en color cálido sepia: otorrino argentino 38 años, pelo oscuro, bigote, anteojos, bata beige y corbata, de pie tras un atril con micrófono, seguro; pantalla de proyección y cortinas oscuras. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. The doctor gestures at the lectern while speaking to the audience. No dialogue. · _jj6 plano 11 (auditoría 02-10): en la ref va en 15,53-16,97 s, justo DESPUÉS de `c6-FLASH` (los dos sobre «Soy otorrinolaringólogo, 40 años…», HOOK 2/2) · PANTALLA COMPLETA · VIDEO mudo en COLOR cálido sepia (NO blanco y negro). Antes se llamaba `c6-PONENCIA-BN`._ |
| **c6-INS-CELULAS** · 3D partido: cilios dañados y cilios sanos (insert superior) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** Render 3D médico microscópico dividido en dos por una línea blanca fina: a la izquierda cilios del oído interno oscuros con un punto rojo; a la derecha los mismos cilios rosados con luz cálida. Sin texto. · **Veo:** Static camera. The red dot on the dark cilia pulses, the pink cilia glow softly. No dialogue. · _jj6 plano 13 (auditoría 02-10): en la ref va en 23,40-25,67 s · INSERT SUPERIOR (x 9-91 %, y 18-52 %: en la ref tapa la lámina y la cara del otorrino) partido 50/50 con divisor blanco fino · entra ANIMADO (aparece a pantalla completa y borroso y baja a su caja en ~0,3 s) · VIDEO. El PROMPT va SIN texto. Los rótulos de la ref «Células Dañadas» (pastilla roja, abajo de la mitad izquierda) y «Células Reparadas» (pastilla verde, mitad derecha) son DEL insert: se agregan a la imagen generada en edición SÓLO si el guión de Mentra lo dice en ese momento; verificado 02-10: el bloque [SEMILLA DE CONSECUENCIA 1/2] dice «Porque el problema casi nunca está en el oído: está en el riego que le llega.» y no habla de células dañadas ni reparadas → NO se agregan rótulos (el insert va limpio). EDICIÓN: entra a PANTALLA COMPLETA desenfocado y baja a su caja en ~0,3 s (caja x 9-91 %, y 18-52 %). Que el insert tape la cara del que habla un instante va igual que en la ref (Leandro 02-10)._ |
| **c6-CONSULTA-BN** · consulta en blanco y negro: el paciente de brazos cruzados · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** Toma en blanco y negro: médico argentino 50 años, canoso, de perfil, sentado a un escritorio, explica con las dos manos a un paciente de camisa oscura, brazos cruzados, mirada baja, desanimado. Plano medio. No miran a cámara. no text. · **Veo:** Static camera. The doctor explains with both hands, the patient keeps his arms crossed and looks down. No dialogue. · _jj6 plano 15 (auditoría 02-10): en la ref va en 35,93-38,57 s, sobre «que su doctor le dijo que aprendiera a vivir con ese zumbido» (= nuestro DOLOR 1/2) · PANTALLA COMPLETA · VIDEO mudo en BLANCO Y NEGRO (el único b/n del video). El médico es OTRO (el que le dijo «aprendé a vivir con eso»), no nuestro otorrino._ |

---

## R68 · c7 · 7 · de jj7 — slideshow de placas sin voz (guiones/R68/mentra-r68-lunes-placas.md)

Referencia **jj7** · un video por placa, replicando el plano de jj7 que le corresponde. · **0 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj7.jpg`_ — jj7 @ 2 s · slideshow de placas sin voz (7 planos).

### B-ROLL A GENERAR · 10

| plano | prompts |
|---|---|
| **c7-P01-MEDICO** · el médico tira la banda de luz roja y muestra el frasco · ACTING · entra en [placa 1] | **Nanobanana:** ugc, iphone shot. Médico argentino 50 años, anteojos, bata blanca, de pie ante un póster del oído, de día, tira una banda de luz roja y muestra un frasco de gotero Mentra cerrado. Plano medio. Mira a cámara, boca cerrada. · **Veo:** Static camera. He tosses the red light band toward the lens, then brings the Mentra bottle close until it fills the frame. Mouth closed. No dialogue. · _jj7 plano 1 (auditoría 02-10): en la ref va en 0,00-4,80 s · pantalla completa · VIDEO (en la ref: estetoscopio y póster de anatomía del oído; tira la banda LED roja hacia cámara a ~2 s y acerca el producto hasta llenar el cuadro a ~3,5-4,8 s). Texto de la ref NO va: va el de la placa 1 del cliente, ABAJO (~58-69 %, sobre el pecho)._ |
| **c7-P02-GOTERO** · hombre de perfil con el gotero afuera (arriba del cuadro partido) · ACTING · entra en [placa 2] | **Nanobanana:** ugc, iphone shot. Close-up de perfil de un hombre argentino 50 años sentado, sereno, sostiene el gotero afuera de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada, fondo beige de día. No mira a cámara. · **Veo:** Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue. · _jj7 plano 2, mitad de ARRIBA (auditoría 02-10): en la ref va en 4,80-7,97 s · cuadro partido ARRIBA/ABAJO con la unión DIFUMINADA (~47-53 % de la altura, sin línea); abajo va `c7-P02-OIDO` · VIDEO. En la ref una mano apoya un parche detrás de la oreja: acá el gotero afuera, boca cerrada, nada se aplica (la pipeta nunca a la boca). Antes era un POV de la mano sobre una mesa (`c7-P02-POV-FRASCO`). Texto de la placa 2 sobre la unión._ |
| **c7-P02-OIDO** · 3D del oído en corte que pasa de naranja a verde (abajo del cuadro partido) · 3D DIGITAL · entra en [placa 2] | **Nanobanana:** Render 3D médico realista del oído en corte, con el tímpano, los huesecillos y el nervio auditivo inflamados en naranja, fondo beige claro. Sin texto. · **Veo:** Static camera. The orange inflamed tissue slowly turns healthy green. No dialogue. · _jj7 plano 2, mitad de ABAJO (auditoría 02-10): en la ref va en 4,80-7,97 s · abajo de `c7-P02-GOTERO`, unión difuminada · VIDEO: a ~2,2 s el interior pasa de naranja inflamado a VERDE sano. Se REUSA a pantalla completa en la placa 5 (`c7-P05-CORTE-OIDO`). Antes iba acá el 3D sublingual del banco._ |
| **c7-P03-SUBLINGUAL** · 3D sublingual a pantalla completa (placa 3) · 3D DIGITAL · entra en [placa 3] | **Nanobanana:** BANCO (sin prompt): 3D sublingual de `sublingual/`, p. ej. the_drops_absorb_und_1783638239184.mp4 · **Veo:** Static camera. BANCO: sin Veo, se busca el clip en el banco. · _Sin plano propio en jj7 (la ref tiene 7 planos y el cliente 10 textos): es la imagen de la placa 3 («Absorción sublingual: entra directo a la sangre.»), entre el cuadro partido (jj7 plano 2) y la cabeza 3D (jj7 plano 3) · pantalla completa · VIDEO del banco · ~3,2 s · texto donde haya espacio._ |
| **c7-P04-3D-NERVIO** · 3D de la cabeza transparente con la estela hacia el oído · 3D DIGITAL · entra en [placa 4] | **Nanobanana:** Render 3D médico realista de una cabeza transparente de perfil con el cerebro iluminado y una estela de luz de colores que sube por el cuello hasta el oído, fondo violeta degradado oscuro. Sin texto. · **Veo:** Static camera. The rainbow trail rises along the neck to the ear and the brain sparkles. No dialogue. · _jj7 plano 3 (auditoría 02-10): en la ref va en 7,97-11,13 s · pantalla completa · VIDEO. En la ref la estela sale de un parche en el cuello: acá sin producto. Texto de la placa 4 ARRIBA (~14-24 %, en el aire sobre la cabeza)._ |
| **c7-P05-CORTE-OIDO** · el oído en corte de naranja a verde, a pantalla completa (placa 5) · 3D DIGITAL · entra en [placa 5] | **Nanobanana:** MISMO CLIP que c7-P02-OIDO, no se genera: el render 3D del oído en corte que pasa de naranja a verde, ahora a pantalla completa. · **Veo:** — **IMAGEN fija**, no se anima · _Sin plano propio en jj7: la placa 5 del cliente («No lo elimina. Sí lo reduce.») va sobre el 3D del oído de la mitad de abajo del plano 2 (naranja → verde), a pantalla completa, como propone la auditoría 02-10 · ~3,2 s. Antes era un prompt aparte (rojo → azul)._ |
| **c7-P06-DURMIENDO** · hombre durmiendo tranquilo (de día) · ACTING · entra en [placa 6] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, pijama claro, acostado de costado y dormido plácidamente en su cama en un dormitorio luminoso, luz cálida suave de día. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He sleeps peacefully on his side, his chest rises and falls slowly. No dialogue. · _jj7 plano 4 (auditoría 02-10): en la ref va en 11,13-14,30 s · pantalla completa · VIDEO. La ref es de NOCHE (luz cálida baja): acá de día (la noche se cuenta en el texto). Texto de la placa 6 ARRIBA (~14-24 %)._ |
| **c7-P07-JARDIN** · hombre caminando sonriente en el jardín · ACTING · entra en [placa 7] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, chomba negra, de pie y sonriente en el sendero del jardín de su casa entre arbustos florecidos, de día con luz cálida. Plano medio. Mira a cámara, boca cerrada. no text. · **Veo:** Static camera. He walks toward the lens smiling, then looks up at the sky, calm. Mouth closed. No dialogue. · _jj7 plano 5 (auditoría 02-10): en la ref va en 14,30-18,37 s · pantalla completa · VIDEO: camina hacia cámara, mira a cámara y después hacia arriba. Jardín propio de día (exterior de la casa): confirmar con Leandro vs. «puertas adentro». Texto de la placa 7 ARRIBA y en MAYÚSCULA (~14-24 %, sobre los árboles)._ |
| **c7-P08-SALA-FRASCO** · hombre sonriente en la sala con el frasco · ACTING · entra en [placa 8] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, chomba negra, de pie en la sala de día, con mueble de madera y cortina, sonríe a cámara y muestra un frasco de gotero Mentra cerrado. Plano medio. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles into the lens and raises the Mentra bottle from his waist to his chest. Mouth closed. No dialogue. · _jj7 plano 6 (auditoría 02-10): en la ref va en 18,37-22,43 s · pantalla completa · VIDEO (el producto sube de la cintura al pecho). En la ref muestra el paquete y un parche: acá sólo el frasco. Texto de la placa 8 ABAJO (~64-76 %, sobre el pecho y el frasco)._ |
| **c7-P10-ENDCARD** · endcard ANIMADA: placa de diseño con el frasco sobre el musgo · PRODUCT · entra en [placa 10] | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque verde exuberante; al centro, frasco de gotero Mentra cerrado apoyado sobre una roca con musgo. Cartel con título grande dorado en relieve arriba «Recuperá tu silencio», lista con tildes verdes «60 días de garantía», «Hoy 2x1», «Envío gratis» y cartela blanca con letras negras «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _jj7 plano 7 (auditoría 02-10): en la ref va en 22,43-30,10 s (7,7 s) · ENDCARD ANIMADO · IMAGEN fija con los textos ADENTRO (placas 8, 9 y 10 del cliente: «Recuperá tu silencio» · «60 días de garantía» · «Hoy 2x1» · «Envío gratis» · «Tocá el botón de MÁS INFORMACIÓN»; ya no hay una placa aparte de «dos frascos») y la animación en edición, como la ref: el fondo de bosque queda quieto; el frasco sube desde el musgo y aparece el titular grande (~0,3 s), el titular sube y se acomoda arriba (~0,5-1,8 s), entran la 1ª y 2ª línea de la lista (~2,8 s), la 3ª (~3,8 s) y el botón con una MANITO que crece y brilla con onda de clic (~5,3-7,3 s) hasta el final. La píldora de la web del competidor no va. Sin palabras en rojo._ |

---

## R69 · c1 · 1 · de f1 — "Tenés los calmantes más potentes y no te llegan"

Referencia **f1** · faceless, VO corrida. · **29 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f1.jpg`_ — f1 @ 5 s · VO sobre b-roll de stock (acá: un solo protagonista en acting).

### CLIPS MUDOS A GENERAR · 29 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · manos moliendo plantas** · [HOOK] — **VIDEO** · ref 0,0-1,9 s · estilo ref: close-up manos moliendo en un mortero de piedra, vista cenital, mesa de madera (en la ref hay un frasco de ungüento: acá NO, el frasco entra recién en el plano 18). Cartel del hook encima (texto del cliente) y, desde 0,97 s, el insert 01b. | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que muele hojas de ginkgo y melisa en un mortero de piedra, vista cenital, sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. no text. · **Veo:** Static camera. The hand grinds the green leaves slowly in the mortar. No dialogue. |
| **01b · insert: cabeza 3D con la espiral naranja** · [HOOK] — **IMAGEN fija (INSERT)** · ref 0,97-3,3 s · estilo ref: render 3d, cabeza con una espiral naranja en una forma circular con brillo. Va ENCIMA de los clips 01 y 02 (cruza el corte): recuadro SIN borde, x 27-78 %, y 62-92 % del cuadro; entra girando y desenfocado (apertura, en edición). Se genera (en la ref va sin borde sobre dos planos que cambian; si `inserts_referencia.py` la saca limpia, vale la misma). | **Nanobanana:** Render 3D de una cabeza humana de perfil con una espiral naranja luminosa en la zona del oído, dentro de una forma circular con brillo, fondo oscuro liso. Nadie más en cuadro. Sin texto. · **Veo:** — **IMAGEN fija**, no se anima |
| **02 · se frota detrás de la oreja** · [HOOK] — **VIDEO** · ref 1,9-4,7 s · estilo ref: filmado por otro, hombre mayor DE PERFIL con la mano en la oreja, luz dorada, exterior (en la ref tiene ungüento en la mejilla: acá NO se aplica nada) | **Nanobanana:** ugc, iphone shot. Hombre argentino 60 años, canoso, pulóver bordó, sentado junto a la ventana del living de día con luz cálida, se frota cerca de la oreja, molesto. Plano medio de perfil. No mira a cámara. no text. · **Veo:** Static camera. He rubs the spot near his ear with two fingers and frowns. No dialogue. |
| **03 · hojas de ginkgo en la mano** · [HOOK] — **VIDEO** · ref 4,7-6,5 s · estilo ref: close-up manos con hojas de ginkgo, campo verde (acá: mesada de cocina con luz de ventana) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano de hombre mayor que sostiene hojas frescas de ginkgo, mesada de cocina de día con luz de ventana, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand turns the ginkgo leaves slowly in the light. No dialogue. |
| **04 · una ramita de melisa** · [HOOK] — **VIDEO** · ref 6,5-7,5 s · estilo ref: close-up manos con una ramita de vinca de flor violeta (la vinca NO es un activo nuestro → ramita de melisa) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene una ramita de melisa con hojas verdes y florcitas blancas, mesada de cocina de día con luz de ventana. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand shows the lemon balm sprig and turns it slightly. No dialogue. |
| **04b · nueces de Brasil en la mano** · [HOOK] — **VIDEO** · ref 7,5-8,2 s · estilo ref: close-up manos de persona abierta con semillas, campo (las semillas NO son un activo nuestro → nueces de Brasil, la fuente del selenio; el campo pasa a mesada de cocina) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano abierta con un puñado de nueces de Brasil, mesada de cocina de día con luz de ventana, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The open hand tilts slightly and the nuts shift in the palm. No dialogue. |
| **05 · un puñado de hojas frescas** · [HOOK] — **VIDEO** · ref 8,2-9,0 s · estilo ref: close-up manos con un manojo de espinaca con raíces y tierra, campo (la espinaca NO es un activo nuestro → hojas de ginkgo y melisa) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene un puñado de hojas verdes frescas de ginkgo y melisa, luz de día de ventana, mesada de cocina desenfocada atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand lifts the fresh leaves slightly. No dialogue. |
| **06 · el mortero con plantas** · [DOLOR 1/2] — **VIDEO · ES EL MISMO CLIP QUE EL 01 (no se genera de nuevo)** · ref 9,0-11,2 s · estilo ref: close-up manos moliendo en el mortero, sin cartel ni insert. En la referencia es la MISMA toma del plano 1, repetida (medido 01-10 con `diferencia_planos.py`, confirmado por la auditoría 02-10): un clip, dos usos. | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que muele hojas de ginkgo y melisa en un mortero de piedra, vista cenital, sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. no text. · **Veo:** Static camera. The hand grinds the green leaves slowly in the mortar. No dialogue. |
| **07 · enciende la tele** · [DOLOR 1/2] — **VIDEO** · ref 11,2-13,4 s · estilo ref: close-up manos con el control remoto, tele encendida al fondo, ambiente oscuro casi monocromo azul-gris (acá: living de día con las cortinas a medio cerrar) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que apunta un control remoto hacia la tele encendida en un living de día con las cortinas a medio cerrar, luz tenue y fría. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The thumb presses the remote and the TV glows. No dialogue. |
| **08 · asiente sin entender en la mesa** · [DOLOR 1/2] — **VIDEO** · ref 13,4-16,6 s · estilo ref: filmado por otro, hombre ~50 con camisa a cuadros en la mesa de la cocina con un plato de sopa, serio; una mujer ríe a un lado; tono desaturado | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, camisa a cuadros, sentado a la mesa de la cocina con sopa, luz de día apagada, mientras una joven ríe; asiente serio, perdido. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. The woman laughs; he nods with a serious, lost look. No dialogue. |
| **09 · el pitido aparece en el silencio (cerebro resaltado)** · [DOLOR 2/2] — **VIDEO** · ref 16,6-19,8 s · estilo ref: filmado por otro (persona, no render), hombre ~50 sentado en la cama con las manos en la cabeza, cerebro 3D translúcido con ondas dentro de la imagen, tono sepia desaturado (dormitorio de noche → de día). Sale con DISOLVENCIA al 10. | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, sentado en la cama de día, con las manos en la cabeza, agobiado; cerebro 3D translúcido con ondas. Tono sepia desaturado. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He presses his head while the translucent brain pulses with waves. No dialogue. |
| **10 · el nervio auditivo (3D)** · [SEMILLA DE CONSECUENCIA 1/2] — **BANCO, no se genera** · ref 19,8-22,5 s · estilo ref: 3D médico, nervio auditivo naranja translúcido con fibras y anillos concéntricos, fondo naranja. Entra y sale con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (buscar por contenido en el índice local, `[sin usar]`). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 19,8-22,5 s · estilo ref: 3D médico, nervio auditivo naranja translúcido con fibras y anillos concéntricos, fondo naranja. Entra y sale con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (buscar por contenido en el índice local, `[sin usar]`). |
| **10b · el nervio inflamado (3D)** · [SEMILLA DE CONSECUENCIA 1/2] — **BANCO, no se genera** · ref 22,5-24,2 s · estilo ref: 3D médico, el nervio auditivo con una zona roja inflamada que lo aprieta, fondo azul verdoso. Sale con LUZ (destello) al 11. 3D DIGITAL REPRESENTATION del banco (índice local, `[sin usar]`). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 22,5-24,2 s · estilo ref: 3D médico, el nervio auditivo con una zona roja inflamada que lo aprieta, fondo azul verdoso. Sale con LUZ (destello) al 11. 3D DIGITAL REPRESENTATION del banco (índice local, `[sin usar]`). |
| **11 · el ramo de plantas** · [SEMILLA DE CONSECUENCIA 1/2] — **VIDEO** · ref 24,2-27,4 s · estilo ref: close-up manos con ginkgo, vinca y espinaca; abajo, manos moliendo en el mortero y una licuadora con jugo verde, mesa de cocina. Entra con LUZ y sale con DISOLVENCIA. | **Nanobanana:** ugc, iphone shot. Primer plano de manos que sostienen un ramo de ginkgo y melisa sobre un mortero, mesa de cocina de día, licuadora desenfocada atrás. Nadie en cuadro salvo las manos. no text. · **Veo:** Static camera. The hands lower the bouquet toward the mortar. No dialogue. |
| **12 · la circulación hacia la cabeza (3D)** · [SEMILLA DE CONSECUENCIA 1/2] — **BANCO, no se genera** · ref 27,4-30,1 s · estilo ref: 3D médico, cabeza humana de perfil con el cerebro y el cuello, nervio amarillo luminoso, fondo azul. Entra con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (la sangre llegando al cerebro y al oído). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 27,4-30,1 s · estilo ref: 3D médico, cabeza humana de perfil con el cerebro y el cuello, nervio amarillo luminoso, fondo azul. Entra con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (la sangre llegando al cerebro y al oído). |
| **13 · nervio dañado contra sano (3D, pantalla dividida)** · [SEMILLA DE CONSECUENCIA 1/2] — **VIDEO** · ref 30,1-32,1 s · estilo ref: 3D médico, dividido en vertical (costura x ≈ 50 %, línea blanca fina), células ciliadas dañadas (izq.) contra sanas (der.), fondo oscuro (la célula ciliada no se usa → nervio auditivo) | **Nanobanana:** Render 3D médico vertical 9:16, primer plano, pantalla dividida sobre fondo oscuro: a la izquierda un nervio auditivo inflamado en rojo, a la derecha el mismo nervio sano en verde. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red nerve throbs on the left and the green nerve glows steady on the right. No text, no dialogue. |
| **14 · el insomnio (cerebro resaltado)** · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 32,1-34,8 s · estilo ref: filmado por otro (persona, no render), mujer ~60 en la cama con la mano en la oreja, cerebro rojo 3D con ondas dentro de la imagen, luz azul de ventana (noche → de día) | **Nanobanana:** ugc, iphone shot. Mujer argentina 60 años, acostada en la cama de día con luz fría de ventana, la mano en la oreja, desvelada; cerebro 3D rojo con ondas. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She shifts restlessly, hand on her ear, while the red brain pulses. No dialogue. |
| **15 · no se concentra en la oficina (cerebro resaltado)** · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 34,8-37,9 s · estilo ref: filmado por otro (persona, no render), hombre ~45 con camisa azul en la oficina, se pellizca el puente de la nariz, cerebro rojo 3D con ondas sobre la cabeza | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, camisa azul, sentado frente al escritorio de su oficina de día, se pellizca el puente de la nariz, agotado; cerebro 3D rojo con ondas. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He pinches the bridge of his nose and sighs while the red brain pulses. No dialogue. |
| **16 · se toca detrás de la oreja** · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 37,9-40,4 s · estilo ref: filmado por otro, hombre ~55 con remera beige en el sillón, lámpara cálida (en la ref lleva el parche detrás de la oreja y el sobre en la mesa: acá NO) | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, pelo castaño, remera beige, sentado en el sillón del living de día con luz cálida, se toca detrás de la oreja con gesto de cansancio. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He touches behind his ear and sighs. No dialogue. |
| **17 · la pareja duerme (siesta)** · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 40,4-42,7 s · estilo ref: filmado por otro, pareja mayor durmiendo en la cama, luz cálida de cabecera (acá: siesta de día) | **Nanobanana:** ugc, iphone shot. Pareja argentina de 60 años, dormidos en una siesta plácida en la cama de su dormitorio de día, sábanas claras, luz cálida suave. Plano medio cenital. Ninguno mira a cámara. no text. · **Veo:** Static camera. The couple sleeps peacefully, a gentle breath moving the sheets. No dialogue. |
| **18 · el frasco en la mano (POV)** · [PRODUCTO 1/3] — **VIDEO** · ref 42,7-44,3 s · estilo ref: close-up manos con el sobre Tinicalm frente a un parque (acá: frasco de gotero Mentra, mesada de cocina de día) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene un frasco de gotero Mentra cerrado, mesada de cocina de día con luz de ventana, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. · **Veo:** Static camera. The hand turns the Mentra dropper bottle slightly toward the lens. No dialogue. |
| **19 · el médico muestra el frasco** · [PRODUCTO 1/3] — **VIDEO** · ref 44,3-45,6 s · estilo ref: filmado por otro, médico ~50 con bata blanca en el consultorio (diplomas y láminas del oído), sostiene un parche y el sobre (acá el frasco); el cuadro se acerca (en edición, zoom lento) | **Nanobanana:** ugc, iphone shot. Médico argentino 50 años, bata blanca, sentado ante el escritorio de su consultorio, luz clara de día, sonríe confiado, sostiene un frasco de gotero Mentra cerrado junto al pecho. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He holds up the Mentra dropper bottle toward the lens. Mouth closed. No dialogue. |
| **20 · escribe tranquilo con el cerebro en verde** · [PRODUCTO 1/3] — **VIDEO** · ref 45,6-47,1 s · estilo ref: filmado por otro (persona), hombre ~45 con camisa azul marino escribiendo en una mesa de oficina, DE PERFIL, cerebro verde luminoso 3D con un trazo hasta el cuello. A pantalla COMPLETA (antes iba como pantalla dividida con la mujer: en la ref son dos planos completos, 20 y 20b). | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, camisa azul marino, sentado a la mesa de su oficina de día, escribe tranquilo, de perfil; cerebro verde con un trazo al cuello. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He writes calmly while the green brain glows steadily. No dialogue. |
| **20b · serena con el cerebro en verde** · [PRODUCTO 1/3] — **VIDEO** · ref 47,1-48,2 s · estilo ref: filmado por otro (persona), mujer ~50 DE PERFIL en una playa al atardecer, cerebro verde luminoso 3D en la cabeza (acá: junto a la ventana del living con luz cálida de tarde, sin playa) | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, de pie junto a la ventana del living de día con luz cálida de tarde, de perfil, serena; cerebro verde luminoso. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She breathes in calmly while the green brain glows. No dialogue. |
| **21 · la vía de las gotas (3D médico, pantalla dividida)** · [PRODUCTO 2/3] — **VIDEO** · ref 48,2-50,0 s · estilo ref: 3D médico, dividido en vertical (x ≈ 50 %): izq. una pastilla en el jugo gástrico, der. el parche con haces dorados (acá: las gotas pasan directo a la sangre, sin gesto de aplicar nada). Sale con DISOLVENCIA al 22 (la mitad izquierda se disuelve primero). | **Nanobanana:** Render 3D médico, primer plano, pantalla dividida sobre fondo azul: a la izquierda estómago con una cápsula que se disuelve, a la derecha gotas bajo la lengua que pasan directo a un vaso del cuello. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the capsule dissolves on the left and the drops flow smoothly into the vessel on the right. No text, no dialogue. |
| **22 · absorción directo a los vasos (3D)** · [PRODUCTO 2/3] — **BANCO, no se genera** · ref 50,0-53,7 s (3,7 s) · estilo ref: 3D médico, viaje de la piel a un vaso sanguíneo y al oído interno con la cóclea, cuatro esferas de color (en la ref nace en el parche: acá en la sangre). Entra con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (vasos con glóbulos rojos hacia el oído). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 50,0-53,7 s (3,7 s) · estilo ref: 3D médico, viaje de la piel a un vaso sanguíneo y al oído interno con la cóclea, cuatro esferas de color (en la ref nace en el parche: acá en la sangre). Entra con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (vasos con glóbulos rojos hacia el oído). |
| **23 · debajo de la lengua (3D sublingual)** · [PRODUCTO 2/3] — **BANCO, no se genera** · ref 53,7-57,1 s · estilo ref: macro de la oreja de un hombre con el parche detrás, sus dedos lo ajustan → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA entra a la boca en UGC). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 53,7-57,1 s · estilo ref: macro de la oreja de un hombre con el parche detrás, sus dedos lo ajustan → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA entra a la boca en UGC). |
| **24 · selfie con el frasco** · [PRUEBA SOCIAL] — **VIDEO** · ref 57,1-60,2 s · estilo ref: selfie, hombre ~55 canoso con remera oscura, sonríe a cámara, sala cálida con biblioteca, plano muy cercano, el sobre abajo (acá el frasco) | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 55 años, canoso, remera negra, de pie y sonriente en el living de día con luz cálida, muestra un frasco de gotero Mentra cerrado junto al pecho. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles and lifts the Mentra dropper bottle toward the lens. Mouth closed. No dialogue. |
| **25 · placa final con el producto (endcard)** · [OFERTA] — **IMAGEN fija** · ref 60,2-65,9 s (5,7 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque (fondo quieto; se mueven los textos y el producto): título dorado arriba, el producto, lista de tres ítems con hojitas como viñetas, una píldora con una mano y un botón al pie. | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque verde denso con sol entre las hojas; al centro, dos frascos de gotero Mentra cerrados flotando. Cartel con título grande crema dorado arriba «Recuperá tu silencio», debajo del producto una píldora blanca con una mano «Conseguí el tuyo», lista con hojitas verdes como viñetas «60 días de garantía», «Hoy 2x1», «Envío gratis» y barra verde claro al pie «Link abajo», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 189 palabras · ≈ 59-73 s · termina en «Link abajo.»

```
Los calmantes más potentes de la naturaleza para el zumbido en el oído existen en un puñado de plantas… pero seguramente no te están llegando al oído.

Vos lo conocés: la tele encendida para poder dormirte, las charlas donde asentís sin haber entendido nada, ese pitido que aparece justo cuando todo se queda en silencio.

No es la edad: son los primeros síntomas de un nervio auditivo que se inflama por falta de riego. Y si no le llega lo que necesita, te sigue robando el sueño, la concentración y las conversaciones.

Por eso Mentra combina esos calmantes —ginkgo, melisa y vitaminas, 7 activos— en un gotero sublingual: van debajo de la lengua, directo a la sangre, para devolverle riego a la zona y ayudar a que el zumbido se calme. No promete eliminarlo: ayuda a reducirlo.

Son los mismos activos que miles ya usan para calmar su zumbido: más de 5.000 personas ya lo usan para bajarlo.

15 gotas a la mañana y 15 a la noche. Hoy 2x1 con envío gratis y 60 días de garantía. Conseguí el tuyo antes de que se agote. Link abajo.
```

**Al bajar el audio:** tiene que durar ≈ 59-73 s y terminar en «Link abajo.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

---

## R69 · c2 · 2 · de f2 — "Confesión: te mentí" (giro de oferta)

Referencia **f2** · faceless, VO corrida. · **39 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f2.jpg`_ — f2 @ 5 s · VO sobre b-roll con carteles tipo chat (caja blanca + emoji).

### CLIPS MUDOS A GENERAR · 39 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el frasco sobre la mesa (POV)** · [HOOK] — **VIDEO** · ref 0,0-5,1 s · estilo ref: close-up manos con el sobre de Tinicalm abierto sobre una mesa de madera, lo gira. Cartel del hook encima (texto del cliente). | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene y muestra un frasco de gotero Mentra cerrado sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. · **Veo:** Static camera. The hand turns the Mentra dropper bottle slowly toward the lens. No dialogue. |
| **02 · el dolor de cabeza en la oficina** · [HOOK + DOLOR] — **VIDEO** · ref 5,1-7,1 s · estilo ref: filmado por otro, hombre ~55 con polo azul oscuro en el escritorio con la computadora, manos en las sienes, cerebro rojo brillante y una onda roja en el oído, interior cálido | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, polo azul oscuro, sentado frente a la computadora de día, luz cálida, manos en las sienes, dolorido; cerebro rojo y onda roja en el oído. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He presses his temples and winces while the red brain glows. No dialogue. |
| **03 · despierta alegre** · [HOOK + DOLOR] — **VIDEO** · ref 7,1-9,0 s · estilo ref: filmado por otro, el mismo hombre ~55 con remera beige se estira sentado en la cama, cerebro verde brillante, luz de mañana. Entra con BARRA DE LUZ (✅ Apagan el Pitido en edición). | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 55 años, remera beige, sentado en su cama con luz de mañana, se estira con los brazos arriba, alegre; cerebro verde brillante sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He stretches his arms up and smiles, rested. No dialogue. |
| **04 · el canal de la señal mientras duerme (3D médico)** · [HOOK + DOLOR] — **VIDEO** · ref 9,0-11,9 s · estilo ref: 3D, una cabeza transparente azul con el cerebro y un nervio dorado sobre un hombre que duerme abajo, fondo azul de noche (acá sin parche, dormitorio con luz suave de tarde) | **Nanobanana:** Render 3D realista vertical 9:16, plano medio: una cabeza humana transparente azul con el cerebro y un nervio dorado, sobre un hombre de 50 años dormido de perfil en un dormitorio con luz suave de tarde. Sin texto. · **Veo:** Slow push-in while the golden nerve glows inside the transparent head. No text, no dialogue. |
| **05 · la niebla mental (3D)** · [DOLOR 1/2] — **VIDEO** · ref 11,9-14,0 s · estilo ref: 3D, cabeza humana de perfil hecha de niebla gris y marrón (niebla mental), fondo beige difuminado | **Nanobanana:** Render 3D realista vertical 9:16, primer plano de una cabeza humana de perfil hecha de niebla gris y marrón, fondo beige difuminado. Sin texto. · **Veo:** Slow push-in while the gray and brown mist swirls inside the head. No text, no dialogue. |
| **06 · se toca la oreja para escuchar** · [DOLOR 1/2] — **VIDEO** · ref 14,0-16,5 s · estilo ref: filmado por otro, hombre ~65 canoso con barba y suéter negro, mano en la oreja (no oye), mesa de madera, biblioteca detrás | **Nanobanana:** ugc, iphone shot. Hombre argentino 65 años, canoso, barba, suéter negro, sentado a una mesa de madera de día con luz cálida, biblioteca detrás, preocupado, se lleva la mano a la oreja. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He cups his hand behind his ear, leaning in. Mouth closed. No dialogue. |
| **07 · ausente en la mesa familiar** · [DOLOR 1/2] — **VIDEO** · ref 16,5-19,5 s · estilo ref: filmado por otro, el mismo hombre mayor canoso DE PERFIL en una cena familiar, copa de vino en la mano, parche en la oreja (acá sin parche). Entra con BARRA DE LUZ (✅ Dejar de estar Ausente en edición). | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 65 años, suéter negro, sentado a la mesa familiar de día con luz cálida, de perfil, brinda con una copa de vino, sonriente y presente. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He clinks glasses with the family and laughs. No dialogue. |
| **08 · la oreja con presión** · [DOLOR 2/2] — **VIDEO** · ref 19,5-21,9 s · estilo ref: filmado por otro, hombre ~40 en la oficina, imagen virada a azul turquesa, mano en la sien, el oído brillante en naranja y rojo | **Nanobanana:** ugc, iphone shot. Hombre argentino 40 años, camisa azul marino, sentado en su oficina de día, luz fría turquesa, la mano en la sien, dolorido; el oído brilla en naranja y rojo. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He presses his temple and grimaces. No dialogue. |
| **09 · el final del día sin tensión** · [DOLOR 2/2] — **VIDEO** · ref 21,9-23,7 s · estilo ref: filmado por otro, el mismo hombre ~40 DE PERFIL con camisa azul marino, cerebro y nervio verdes brillantes, oficina luminosa. Entra con BARRA DE LUZ (✅ Menos Agotado en edición). | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 40 años, camisa azul marino, recostado en la silla de su oficina de día con luz clara, de perfil, relajado; cerebro y nervio verdes brillantes. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He leans back, closes his eyes and exhales, relaxed. No dialogue. |
| **10 · el que ya se había rendido** · [SEMILLA DE CONSECUENCIA] — **VIDEO** · ref 23,7-25,7 s · estilo ref: filmado por otro, hombre ~70 canoso con camisa de jean en el sillón, mira el fútbol en la tele, mano en la mejilla y la oreja | **Nanobanana:** ugc, iphone shot. Hombre argentino 70 años, canoso, camisa de jean, sentado en el sillón del living de día, mira la tele con la mano junto a la oreja, resignado. Plano medio de perfil. No mira a cámara. no text. · **Veo:** Static camera. He touches his ear and gazes thoughtfully. Mouth closed. No dialogue. |
| **11 · la zona detrás de la oreja** · [SEMILLA DE CONSECUENCIA] — **VIDEO** · ref 25,7-27,4 s · estilo ref: filmado por otro, primer plano de la oreja y el cuello de un hombre canoso, un dedo toca el parche detrás de la oreja, luz de ventana (acá NO se aplica nada: sólo se toca la zona) | **Nanobanana:** ugc, iphone shot. Primer plano centrado de la oreja de un hombre argentino 70 años, canoso, junto a una ventana con luz suave de día; un dedo toca la zona detrás de la oreja. No mira a cámara. no text. · **Veo:** Static camera. A finger touches gently behind the ear and rests there. No dialogue. |
| **12 · toca la guitarra relajado** · [SEMILLA DE CONSECUENCIA] — **VIDEO** · ref 27,4-29,6 s · estilo ref: filmado por otro, hombre mayor tocando una guitarra acústica en el sofá, cerebro verde 3D brillante con su nervio, sala luminosa | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 70 años, camisa de jean, toca una guitarra sentado en el sofá del living de día con luz cálida, sereno; cerebro verde con su nervio. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He strums the guitar calmly, smiling. No dialogue. |
| **13 · el frasco entre las plantas (3D)** · [PRODUCTO 1/2] — **VIDEO** · ref 29,6-31,6 s · estilo ref: render 3d, un anillo de hojas de ginkgo, lavanda y minerales sobre fondo crema y turquesa que gira y deja ver el producto en el centro (✅ Ingredientes Naturales en edición) | **Nanobanana:** Render 3D realista vertical 9:16, primer plano de un anillo de hojas de ginkgo, flores de melisa y minerales sobre fondo crema y turquesa; en el centro, un frasco de gotero Mentra cerrado. Nadie en cuadro. · **Veo:** Slow push-in while the ring of leaves turns around the Mentra bottle. No text, no dialogue. |
| **14 · la cabeza translúcida con el oído en rojo (3D)** · [PRODUCTO 1/2] — **BANCO, no se genera** · ref 31,6-33,6 s · estilo ref: 3D médico, cabeza humana translúcida azul con el cerebro, una zona roja en el oído y un nervio cian hacia el cuello (en la ref, hacia un parche: acá sin parche), fondo azul oscuro con partículas. 3D DIGITAL REPRESENTATION del banco (buscar por contenido, `[sin usar]`). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 31,6-33,6 s · estilo ref: 3D médico, cabeza humana translúcida azul con el cerebro, una zona roja en el oído y un nervio cian hacia el cuello (en la ref, hacia un parche: acá sin parche), fondo azul oscuro con partículas. 3D DIGITAL REPRESENTATION del banco (buscar por contenido, `[sin usar]`). |
| **15 · «sin pastillas»: la mano llena de pastillas (POV)** · [PRODUCTO 2/2] — **VIDEO** · ref 33,6-35,3 s · estilo ref: close-up manos abierta llena de cápsulas y pastillas de colores sobre una mesa de madera, frascos atrás. Cartel «Sin Pastillas» en edición. | **Nanobanana:** ugc, iphone shot. Primer plano de una mano abierta llena de pastillas y cápsulas de varios colores sobre una mesa de madera de día, frascos de remedios desenfocados atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand tilts slightly so the pills roll in the palm. No dialogue. |
| **16 · la pastilla se destruye en el estómago (3D)** · [PRODUCTO 2/2] — **VIDEO** · ref 35,3-37,1 s · estilo ref: 3D médico, el estómago y los intestinos en naranja con un líquido amarillo brillante, fondo anaranjado | **Nanobanana:** Render 3D médico vertical 9:16, primer plano del estómago y los intestinos en naranja, con un líquido amarillo brillante que disuelve una cápsula. Fondo anaranjado. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the capsule dissolves in the glowing yellow liquid. No text, no dialogue. |
| **17 · «sin terapias de sonido»: el teléfono (POV)** · [PRODUCTO 2/2] — **VIDEO** · ref 37,1-39,3 s · estilo ref: close-up manos de un hombre acostado en la cama con el celular que muestra una onda de sonido y el botón de play, auricular blanco, luz azul de noche (acá: de día). Entra con DESENFOQUE DE MOVIMIENTO (whip). | **Nanobanana:** ugc, iphone shot. Primer plano de las manos de alguien acostado en la cama de día con un celular que muestra una onda de sonido y el botón de play, auricular blanco. Nadie en cuadro salvo las manos. no text. · **Veo:** Static camera. A thumb taps play on the sound app. No dialogue. |
| **18 · «sin audífonos»: toma desde el hombro, el audífono** · [PRODUCTO 2/2] — **VIDEO** · ref 39,3-42,5 s · estilo ref: hombre ~60 sin remera frente al espejo del baño, se toca un audífono en la oreja, mira a cámara, tonos beige y grises | **Nanobanana:** ugc, iphone over the shoulder shot. Hombre argentino 60 años, sin remera, de pie frente al espejo del baño, tonos beige, frustrado, se coloca un audífono. Cámara detrás de su hombro. Plano medio. Mira a cámara, boca cerrada. · **Veo:** Static camera. He fits the hearing aid into his ear while looking at the lens. Mouth closed. No dialogue. |
| **19 · debajo de la lengua (3D sublingual)** · [PRODUCTO + PRUEBA SOCIAL] — **BANCO, no se genera** · ref 42,5-45,4 s · estilo ref: 3D médico, corte de la piel con el parche y partículas de colores que bajan a los capilares → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA a la boca). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 42,5-45,4 s · estilo ref: 3D médico, corte de la piel con el parche y partículas de colores que bajan a los capilares → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA a la boca). |
| **20 · el frasco sobre la mesa de madera (POV)** · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO · ES EL MISMO CLIP QUE EL 01 (no se genera de nuevo)** · ref 45,4-50,4 s (5 s) · estilo ref: close-up manos mostrando el sobre sobre la mesa de madera. En la referencia es la MISMA toma del plano 1, sin el cartel (medido 01-10 con `diferencia_planos.py`): un clip, dos usos. | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene y muestra un frasco de gotero Mentra cerrado sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. · **Veo:** Static camera. The hand turns the Mentra dropper bottle slowly toward the lens. No dialogue. |
| **21 · celebra con su equipo** · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO** · ref 50,4-52,9 s · estilo ref: filmado por otro, hombre mayor con saco en un almacén, caja abierta adelante, el personal aplaude; levanta los brazos con un sobre | **Nanobanana:** ugc, iphone shot. Hombre argentino 60 años con traje, de pie en un depósito de día con luz clara, sonriente, celebra rodeado de su equipo con un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He raises the Mentra bottle while the team applauds. Mouth closed. No dialogue. |
| **22 · entrega un frasco a su equipo** · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO** · ref 52,9-55,6 s · estilo ref: filmado por otro, el mismo hombre en el almacén entrega sobres a los empleados que aplauden, caja de cartón | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 60 años con traje, de pie en el depósito de día con luz clara, entrega un frasco de gotero Mentra cerrado a una empleada joven que sonríe. Primer plano. Ninguno mira a cámara. · **Veo:** Static camera. He hands the Mentra bottle to her and she smiles. No dialogue. |
| **23 · reparte frascos entre los que celebran** · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO** · ref 55,6-58,3 s · estilo ref: filmado por otro, el mismo almacén, plano más cerrado: abre la caja y entrega sobres a los empleados que sonríen | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 60 años con traje, de pie en el depósito de día con luz clara, sonriente, reparte frascos de gotero Mentra cerrados a los trabajadores que celebran. Primer plano. Ninguno mira a cámara. · **Veo:** Static camera. He hands out the Mentra bottles and the workers cheer. No dialogue. |
| **24 · selfie del camionero** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 58,3-59,3 s · estilo ref: selfie, camionero ~45 sonriente en la cabina, chaleco reflectivo amarillo, sostiene un parche, mira a cámara (acá el frasco) | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 45 años, barba corta, chaleco reflectante amarillo, sentado en la cabina luminosa de un camión de día, sonríe y muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. |
| **25 · el médico muestra el frasco al paciente** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 59,3-60,7 s · estilo ref: filmado por otro, doctor de bata blanca y anteojos en el consultorio muestra un parche y el sobre a un paciente de espaldas | **Nanobanana:** ugc, iphone shot. Médico argentino 40 años con bata blanca y anteojos, sentado ante su escritorio, luz fría de día, serio, muestra un frasco de gotero Mentra cerrado a un paciente de espaldas. Primer plano. Ninguno mira a cámara. · **Veo:** Static camera. He shows the Mentra bottle to the patient, who nods. No dialogue. |
| **26 · selfie de la mujer en casa** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 60,7-62,1 s · estilo ref: selfie, mujer ~50 castaña en la sala, sonríe a cámara, parche en una mano y el sobre abajo | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 50 años, pelo castaño suelto, remera blanca, de pie y sonriente en el living de día con luz cálida, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles and shows the Mentra bottle to the lens. Mouth closed. No dialogue. |
| **27 · selfie en el auto** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 62,1-63,3 s · estilo ref: selfie, mujer ~55 rubia con remera coral dentro de un auto, muestra el parche a cámara (acá el frasco, auto estacionado en un garage) | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 55 años, pelo rubio, remera coral, sentada en un auto estacionado en un garage de día, luz clara, sonríe y muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. |
| **28 · señala la zona detrás de la oreja** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 63,3-65,0 s · estilo ref: filmado por otro (no selfie), mujer ~40 morena de coleta y remera roja, DE PERFIL, dedo en la oreja con el parche, cocina blanca (acá se señala la zona vacía) | **Nanobanana:** ugc, iphone shot. Mujer argentina 40 años, pelo oscuro con coleta, remera roja, de pie en su cocina blanca de día, luz clara, de perfil, se señala detrás de la oreja, serena. Primer plano. No mira a cámara. no text. · **Veo:** Static camera. She taps the spot behind her ear and nods. No dialogue. |
| **29 · el frasco en la ventana del living (POV)** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 65,0-67,0 s · estilo ref: close-up manos con el sobre al aire libre, parque (acá: junto a la ventana, plantas en maceta) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene un frasco de gotero Mentra cerrado junto a una ventana luminosa de living, plantas en maceta desenfocadas atrás. Nadie en cuadro salvo la mano. · **Veo:** Static camera. The hand holds the Mentra bottle steady in the window light. No dialogue. |
| **30 · concentrada con el cerebro en verde** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 67,0-69,1 s · estilo ref: filmado por otro, mujer ~45 DE PERFIL con blusa celeste escribe en una laptop, cerebro verde brillante con su nervio y ondas, oficina luminosa | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, pelo castaño, blusa celeste, sentada, escribe concentrada en una laptop en una oficina luminosa de día, de perfil; cerebro verde brillante con su nervio. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She types, focused and calm. No dialogue. |
| **31 · al volante, en calma** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 69,1-71,5 s · estilo ref: filmado por otro, hombre ~50 manejando DE PERFIL, cerebro verde brillante y una onda verde en el oído, luz de atardecer (acá: auto estacionado en un garage, sin calle) | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, sentado al volante de un auto estacionado en un garage de día, de perfil, sonríe tranquilo; cerebro verde y onda verde en el oído. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He rests his hands on the wheel and smiles, calm. No dialogue. |
| **32 · feliz con la ventana abierta** · [OFERTA] — **VIDEO** · ref 71,5-72,9 s · estilo ref: filmado por otro, mujer ~50 DE PERFIL con camisa beige en la playa al atardecer, cerebro verde con su nervio (acá: living luminoso, sin playa) | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, camisa beige, de pie en su living luminoso de día con luz cálida, de perfil, abre las cortinas feliz; cerebro verde brillante con su nervio. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She opens the curtains and breathes in, smiling. No dialogue. |
| **33 · el cirujano muestra el frasco** · [OFERTA] — **VIDEO** · ref 72,9-74,7 s · estilo ref: filmado por otro, otorrino ~50 con gorro y ropa celeste en un quirófano, sostiene un parche y el sobre, mira a cámara | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años con cofia y ambo celeste, de pie en una sala de operaciones con luz fría, sonriente, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He shows the Mentra bottle to the lens. Mouth closed. No dialogue. |
| **34 · selfie entre plantas de interior** · [OFERTA] — **VIDEO** · ref 74,7-76,4 s · estilo ref: selfie, mujer ~40 en un jardín con flores, sonríe a cámara con el sobre junto a la cara, que se agranda hacia el lente (acá: living con plantas en maceta) | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 40 años, pelo castaño, camisa blanca, de pie y sonriente en un living luminoso de día entre plantas en maceta, sostiene un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. |
| **35 · tres frascos entre hojas (3D)** · [OFERTA] — **VIDEO** · ref 76,4-81,5 s (5 s) · estilo ref: producto, tres sobres inclinados sobre musgo en un bosque, luz dorada (acá: tres frascos sobre una mesa de madera con hojas de ginkgo y melisa) | **Nanobanana:** Render 3D realista vertical 9:16, primer plano de tres frascos de gotero Mentra cerrados sobre una mesa de madera con hojas de ginkgo, melisa y piedras lisas, luz cálida de ventana. Nadie en cuadro. · **Veo:** Slow push-in while soft light slides across the three bottles. No text, no dialogue. |
| **36 · el frasco junto al oído brillante (3D)** · [OFERTA] — **VIDEO** · ref 81,5-84,5 s · estilo ref: producto 3D, el sobre con un parche grande flotando sobre la silueta de una cabeza y un cuello con el oído brillante en naranja, fondo crema y naranja (acá: el frasco, sin parche) | **Nanobanana:** Render 3D vertical 9:16, primer plano de un frasco de gotero Mentra cerrado flotando junto a la silueta de una cabeza y un cuello humanos con el oído brillante en naranja, fondo crema y naranja. · **Veo:** Slow push-in while the Mentra bottle floats and the ear glows orange. No dialogue. |
| **37 · la abuela con sus nietos** · [OFERTA] — **VIDEO** · ref 84,5-86,4 s · estilo ref: filmado por otro, abuela de pelo gris con blusa naranja habla gesticulando a dos chicos en el sofá, luz cálida | **Nanobanana:** ugc, iphone shot. Mujer argentina 60 años, canosa, blusa naranja, sentada y sonriente en el sofá del living de día con luz cálida, conversa con sus dos nietos y gesticula. Plano medio. Ninguno mira a cámara. no text. · **Veo:** Static camera. She chats with her grandchildren, laughing warmly. No dialogue. |
| **38 · juega con su perro** · [OFERTA] — **VIDEO** · ref 86,4-89,5 s · estilo ref: filmado por otro, hombre ~45 con remera gris juega con un perro en un parque, se ríe, parche detrás de la oreja (acá: living amplio, sin parche) | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, remera gris, de pie en el living de día con luz cálida, alegre, se ríe y lanza una pelota de tenis a su perro labrador. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He throws the ball and the dog runs after it, happy. No dialogue. |
| **39 · placa final con el producto (endcard)** · [OFERTA] — **IMAGEN fija** · ref 89,5-95,9 s (6,4 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque (orden: título dorado · producto · tres ítems · botón · píldora con una mano); sin subtítulo encima. | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque frondoso con musgo y sol entre las ramas; al centro, dos frascos de gotero Mentra cerrados de pie sobre el musgo. Cartel con título grande dorado brillante arriba «Recuperá tu silencio», lista con tildes verdes «60 días de garantía», «Hoy 2x1», «Envío gratis», botón «Conseguí el tuyo» y al pie una píldora blanca con una mano «Link abajo», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 204 palabras · ≈ 64-78 s · termina en «Link abajo.»

```
Le debo una disculpa a cada persona que probó Mentra para el zumbido en el oído. ¿Por qué? Porque les mentí en una cosa. Ya te la cuento.

Es verdad que ayuda a calmar ese pitido para que vuelvas a escuchar tus noches en silencio. Es verdad que despeja la niebla mental para que dejes de perder el hilo de las charlas. Es verdad que baja esa presión en el oído para llegar al final del día sin esa tensión que agota.

Y es verdad que funciona en gente que creía que era 'solo la edad' y ya se había rendido. Todo eso es cierto.

Porque son 7 activos naturales que van directo por debajo de la lengua a la sangre —no pastillas que se destruyen en el estómago, ni terapias que solo tapan el ruido, ni audífonos carísimos que lo disimulan. No promete eliminarlo: ayuda a reducirlo.

Pero acá está mi mentira: te dije que no ibas a encontrar mejor oferta… y no era verdad. Más de 5.000 personas ya lo usan para bajarlo.

Porque hoy va 2x1 con envío gratis y 60 días de garantía. Si llevabas tiempo pensándolo, no esperes: conseguí el tuyo antes de que se agote. Link abajo.
```

**Al bajar el audio:** tiene que durar ≈ 64-78 s y terminar en «Link abajo.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

---

## R69 · c3 · 3 · de f3 — Timeline 8 semanas (plantas circulatorias · PIP + placas)

Referencia **f3** · clip de 8 s. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f3.jpg`_ — f3 @ 10 s · médica en PIP redondo abajo-izquierda sobre fondos que cambian.

### PROMPT DE IMAGEN (Nanobanana) — MEDICAPIP

```
ugc, iphone shot. Médica argentina 45 años, pelo castaño oscuro recogido, bata blanca, de pie sobre fondo verde liso. Plano medio a la altura de los ojos. Mira a cámara, cálida. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — MEDICAPIPFRASCO · derivada

```
Sobre «MedicaPip»: misma médica, mismo encuadre y misma luz, ahora sostiene un frasco de gotero Mentra cerrado en la mano, a la altura del pecho. Mira a cámara.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | MedicaPip | HOOK | **≈8,6 s** habla · 115 fonemas |
| 2 | MedicaPip | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | MedicaPip | DOLOR 2/2 | **≈9,2 s** habla · 123 fonemas |
| 4 | MedicaPip | SEMILLA DE CONSECUENCIA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 5 | MedicaPip | SEMILLA DE CONSECUENCIA 2/2 | **≈8,4 s** habla · 112 fonemas |
| 6 | MedicaPip | PRODUCTO 1/2 | **≈8,6 s** habla · 115 fonemas |
| 7 | MedicaPip | PRODUCTO 2/2 | **≈8,4 s** habla · 112 fonemas |
| 8 | MedicaPip | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 9 | MedicaPip | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Esto le pasa a tu zumbido en el oído cuando le das, cada día, las plantas que trabajan la circulación. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Semana uno: nada visible todavía, el pitido sigue de noche. **Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈9,2 s · DOLOR 2/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Pero por dentro algo cambia: el ginkgo empieza a mover años de mala circulación en la zona del nervio, y el oído recibe su primer riego real en mucho tiempo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · SEMILLA DE CONSECUENCIA 1/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Semana cuatro: ahí lo notás. Te das cuenta de que llevás un rato sin pensar en el pitido. **Es algo que casi nadie te explica. Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · SEMILLA DE CONSECUENCIA 2/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Más calma, menos presión, esa sensación pesada en la cabeza más liviana, y la tensión del final del día bajando. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,6 s · PRODUCTO 1/2 · imagen: MedicaPipFrasco**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Todo eso lo trabaja Mentra: un gotero sublingual con 7 activos que ayudan al riego y a calmar el nervio, entrando directo a la sangre. **Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 2/2 · imagen: MedicaPipFrasco**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Semana ocho: noches enteras sin pelear con el pitido; apagás la tele y te dormís sin ruido de fondo. **Eso es lo que quiero que entiendas. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · PRUEBA SOCIAL · imagen: MedicaPipFrasco**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Y esa cabeza liviana todo el día vuelve por primera vez en años. Más de 5.000 personas ya lo usan para bajarlo. **Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA · imagen: MedicaPipFrasco**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Tomalo cada día: 15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo. **Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 21

| plano | prompts |
|---|---|
| **c3-P01-OIDO-ONDAS** · oído interno con ondas sonoras en rojo (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D realista vertical 9:16 del oído interno visto en corte, con la cadena de huesecillos, ondas sonoras rojas concéntricas y fibras naranjas hacia el nervio, fondo azul oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red sound waves ripple and the orange fibers glow toward the nerve. No text, no dialogue. · _f3 plano 1: ref 0,0-2,3 s · pantalla completa detrás del PIP · VIDEO (3D médico). Sale con DISOLVENCIA (~1,9-2,7 s). En la ref la presentadora sostiene el paquete: acá la médica del PIP, con el frasco recién desde que la voz nombra Mentra._ |
| **c3-P01b-VASO-NERVIO** · vaso con grasa junto al nervio que se enciende (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D médico realista vertical 9:16 de un vaso sanguíneo con grasa amarilla y glóbulos rojos junto al nervio auditivo gris, fondo azul oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while red blood cells squeeze past the yellow fat and the grey auditory nerve slowly lights up orange. No text, no dialogue. · _f3 plano 2: ref 2,3-6,1 s · pantalla completa detrás del PIP · SE GENERA (arranca en el HOOK (< 7 s) y ningún clip libre del banco lo cubre; 04-10). Entra con DISOLVENCIA. La ref muestra células ciliadas que pasan de grises a naranja: no se usan, vale el nervio auditivo._ |
| **c3-P02-PERFIL-OIDO-CEREBRO** · perfil transparente: oído y cerebro con ondas (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D vertical 9:16 de una cabeza humana transparente de perfil con el oído interno y el cerebro resaltados en amarillo y naranja, ondas luminosas, fondo amarillo y marrón. Sin texto. · **Veo:** Slow push-in while the yellow and orange waves travel from the ear to the brain. No text, no dialogue. · _f3 plano 3: ref 6,1-9,4 s · pantalla completa detrás del PIP · VIDEO. Placa «SEMANA 1» (caja NARANJA, texto blanco) en edición (no va al prompt)._ |
| **c3-P03-CAMA-OIDO** · semana uno: el pitido sigue en la cama (3D) · 3D DIGITAL · entra en [DOLOR 1/2] | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 50 años acostado en la cama de día con luz tenue, junto a una lámpara; la cabeza transparente, con ondas rojas en el oído. Plano medio. Sin texto. · **Veo:** Slow push-in while the red waves pulse in his ear. No text, no dialogue. · _f3 plano 4: ref 9,4-13,9 s · pantalla completa detrás del PIP · VIDEO (3D, cabeza transparente). Reemplaza al acting c3-ACT0 (auditoría 02-10: en la ref es un render 3D, no una persona filmada). La noche de la ref pasa a día (la noche se cuenta). Sobre «el pitido sigue de noche»._ |
| **c3-P04-GINKGO-MANO** · mano con hojas de ginkgo (POV) · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene hojas frescas de ginkgo junto a una ventana luminosa de living de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand turns the ginkgo leaves slowly in the light. No dialogue. · _f3 plano 5: ref 13,9-17,2 s · pantalla completa detrás del PIP · VIDEO (close-up manos, fotorrealista). El pasto pasa a interior con ventana._ |
| **c3-P05-ARTERIA** · arteria que se descongestiona (3D) · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** Render 3D médico realista vertical 9:16 del interior de una arteria con placas de grasa amarilla pegadas a las paredes y glóbulos rojos que pasan apretados, fondo rojo oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in through the artery while the yellow fat plaques break away and the red blood flows freely. No text, no dialogue. · _f3 plano 6: ref 17,2-21,2 s (4 s) · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10). Sale con DISOLVENCIA (~20,9-21,5 s). Sobre «el ginkgo empieza a mover años de mala circulación»._ |
| **c3-P05b-GLOBULOS-DORADOS** · glóbulos rojos y gotitas doradas en el vaso (3D) · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** Render 3D médico realista vertical 9:16 del interior de un vaso sanguíneo con glóbulos rojos y gotitas doradas brillantes que fluyen juntas, fondo rojo. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in following the red blood cells and the bright golden droplets flowing together through the vessel. No text, no dialogue. · _f3 plano 7: ref 21,2-23,5 s · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10). Entra con DISOLVENCIA._ |
| **c3-P06-MELISA-MANO** · mano con una ramita de melisa (POV) · ACTING · entra en [DOLOR 2/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene una ramita de melisa con florcitas blancas junto a una ventana de living de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand holds the lemon balm sprig and turns it slightly. No dialogue. · _f3 plano 8: ref 23,5-25,0 s · pantalla completa detrás del PIP · VIDEO (close-up manos, fotorrealista). La vinca de flor violeta sobre el pasto pasa a melisa (activo de Mentra), en interior._ |
| **c3-P07-RAMIFICACION** · ramificación vascular que reactiva el flujo (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** Render 3D médico realista vertical 9:16 de un vaso sanguíneo que se abre en Y, estrecho y tapado de grasa amarilla, con sangre oscura y lenta, fondo oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the yellow blockage clears, the vessel widens and bright red blood with green particles flows through both branches. No text, no dialogue. · _f3 plano 9: ref 25,0-29,3 s · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10)._ |
| **c3-P08-VASO-CILIADAS** · el vaso lleva sangre oxigenada al nervio auditivo (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** Render 3D médico realista vertical 9:16 de un vaso sanguíneo transparente que lleva sangre roja brillante hasta el nervio auditivo, el flujo resaltado con luz, fondo azul oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in following the bright red blood along the transparent vessel until it reaches the auditory nerve. No text, no dialogue. · _f3 plano 10: ref 29,3-34,3 s (5 s) · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10). La ref muestra células ciliadas: no se usan, vale el nervio auditivo._ |
| **c3-P10-PIXAR-SILLON** · hombre mayor sereno, cerebro naranja y nervio verde (3D pixar) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** 3D pixar. Hombre animado de 60 años, anteojos y barba canosa, sentado y sonriendo tranquilo en un sillón de living de día con una biblioteca detrás; el cerebro en naranja y el nervio en verde. Plano medio. Sin texto. · **Veo:** Slow push-in while the orange brain and the green nerve glow softly and he smiles. No text, no dialogue. · _f3 plano 12: ref 37,8-40,3 s · pantalla completa detrás del PIP · VIDEO (3D pixar con el cerebro resaltado; la máquina leyó «3D pixar», Leandro confirma el estilo)._ |
| **c3-P11-PIXAR-AUTO** · hombre con barba al volante, cerebro en verde (3D pixar) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** 3D pixar. Hombre animado de 40 años con barba, sonriente al volante de una camioneta estacionada dentro de un depósito de día; el cerebro iluminado en verde y naranja. Plano medio. Sin texto. · **Veo:** Slow push-in while the green glow pulses calmly over his brain. No text, no dialogue. · _f3 plano 13: ref 40,3-43,1 s · pantalla completa detrás del PIP · VIDEO (3D pixar). Camioneta estacionada en el depósito, sin calle ni parche en el cuello._ |
| **c3-P12-CEREBRO-COLUMNA** · cerebro y columna con ondas de luz celeste (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** Render 3D médico realista vertical 9:16 de un cerebro en primer plano con una columna de luz celeste que baja y anillos de luz alrededor, una neurona abajo, fondo oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while rings of light blue light expand from the brain along the glowing column. No text, no dialogue. · _f3 plano 14: ref 43,1-46,0 s · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10)._ |
| **c3-P13-SUENO-CABEZA** · semana ocho: duerme sereno, cerebro celeste (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 55 años durmiendo de lado en la cama de día con luz suave; arriba, una cabeza transparente grande con el cerebro celeste e hilos dorados. Plano medio. Sin texto. · **Veo:** Slow push-in while the light blue brain and the golden threads glow calmly. No text, no dialogue. · _f3 plano 15: ref 46,0-51,1 s (5 s) · pantalla completa detrás del PIP · VIDEO (3D). Reemplaza al acting c3-ACT2 (auditoría 02-10: en la ref es un render 3D). La noche pasa a día (la noche se cuenta). Sobre «noches enteras sin pelear con el pitido»._ |
| **c3-P14-OIDO-VERDE** · el oído recibe ondas verdes (3D) · 3D DIGITAL · entra en [PRODUCTO 1/2] | **Nanobanana:** Render 3D médico realista vertical 9:16 de una oreja en primer plano, con el canal auditivo y el tímpano a la vista y ondas verdes suaves que entran, fondo verde oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while soft green waves flow into the ear canal toward the eardrum. No text, no dialogue. · _f3 plano 16: ref 51,1-54,3 s · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10). Placa «SEMANA 8» (caja VERDE, texto blanco) en edición._ |
| **c3-P15-PIXAR-JARDIN** · mujer mayor serena al sol, nervio en verde (3D pixar) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** 3D pixar. Mujer animada de 60 años, pelo canoso, sentada de perfil junto a la ventana soleada de su living, ojos cerrados, serena; el nervio del cuello iluminado en verde. Plano medio. Sin texto. · **Veo:** Slow push-in while the green nerve glows softly and she rests with her eyes closed. No text, no dialogue. · _f3 plano 17: ref 54,3-57,7 s · pantalla completa detrás del PIP · VIDEO (3D pixar). El banco al sol pasa a living con ventana; sin parche en el cuello._ |
| **c3-P16-HEMISFERIOS** · dos hemisferios: inflamado en rojo, sano en verde (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D médico vertical 9:16, pantalla dividida sobre fondo oscuro: a la izquierda un hemisferio cerebral inflamado en rojo, a la derecha el hemisferio sano en verde. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red hemisphere throbs and the green one glows steady. No text, no dialogue. · _f3 plano 18: ref 57,7-61,9 s (4,2 s) · pantalla completa detrás del PIP · VIDEO (3D médico: el cerebro visto desde arriba, la línea oscura al 50 % es parte de la imagen, no un split de edición)._ |
| **c3-P17-PIXAR-COCINA** · mujer en la cocina, cerebro naranja y nervio verde (3D pixar) · 3D DIGITAL · entra en [PRUEBA SOCIAL] | **Nanobanana:** 3D pixar. Mujer animada de 50 años con rodete, de perfil y sonriente en su cocina luminosa de día; el cerebro en naranja y el nervio en verde. Plano medio. Sin texto. · **Veo:** Slow push-in while the orange brain and the green nerve glow and she smiles. No text, no dialogue. · _f3 plano 19: ref 61,9-64,4 s · pantalla completa detrás del PIP · VIDEO (3D pixar). Sin parche en el cuello._ |
| **c3-P19-PIXAR-AZUL** · hombre sin remera se toca el cuello, la luz sube al cerebro (3D pixar) · 3D DIGITAL · entra en [PRUEBA SOCIAL] | **Nanobanana:** 3D pixar. Hombre animado de 45 años, sin remera, sobre fondo azul liso, se toca el cuello mientras una línea de luz sube hasta su cerebro, visible por transparencia. Plano medio. Sin texto. · **Veo:** Slow push-in while he touches his neck and the light travels up to his brain. No text, no dialogue. · _f3 plano 21: ref 67,6-73,7 s (6,1 s) · pantalla completa detrás del PIP · VIDEO (3D pixar; la cámara se acerca dentro del mismo clip). En la ref se toca el parche del cuello: acá NO hay parche._ |
| **c3-P20-FRASCO-MESA** · manos con el frasco sobre la mesa de madera · PRODUCT · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. Primer plano de manos que manipulan un frasco de gotero Mentra cerrado sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. · **Veo:** Static camera. The hands turn the Mentra dropper bottle on the wooden table. No dialogue. · _f3 plano 22: ref 73,7-76,8 s · pantalla completa detrás del PIP · VIDEO (close-up manos, lo gira)._ |
| **c3-P21-TRES-FRASCOS** · tres frascos sobre la mesa con hojas (producto) · PRODUCT · entra en [OFERTA] | **Nanobanana:** Close-up de tres frascos de gotero Mentra cerrados sobre una mesa de madera con hojas de ginkgo, melisa y piedras lisas, luz cálida de ventana, living de día. · **Veo:** Static camera. Soft light slides across the three bottles. No dialogue. · _f3 plano 23: ref 76,8-79,8 s · pantalla completa detrás del PIP · VIDEO (producto, último plano; zoom lento hacia adelante en edición). La ref NO tiene placa de endcard: cierra acá. La roca con helechos pasa a mesa de madera._ |

### B-ROLL DEL BANCO (no se genera) · 2

| plano | clip del banco |
|---|---|
| **c3-P09-PERFIL-VERDE** · semana cuatro: el cerebro pasa de naranja a verde (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **DEL BANCO (no se genera):** `alivio/3d/r68-ad3_man-glowing-ear-turning-green.mp4` (6.0 s) — Un hombre de perfil transiciona de una expresión de dolor con un diagrama cerebral y de oído en naranja a una expresión de enfoque con el diagrama en verde. · _f3 plano 11: ref 34,3-37,8 s · pantalla completa detrás del PIP · VIDEO (3D). Reemplaza al acting c3-ACT1 (auditoría 02-10: en la ref es un render 3D). Placa «SEMANA 4» (caja AMARILLA, texto negro) en edición. Sobre «Semana cuatro: ahí lo notás»._ |
| **c3-P18-FRASCO-MANO** · mano con el frasco de gotero Mentra (POV) · PRODUCT · entra en [PRUEBA SOCIAL] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` (6.0 s) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina · _f3 plano 20: ref 64,4-67,6 s · pantalla completa detrás del PIP · VIDEO (close-up manos). El paquete Tinicalm frente al parque pasa a frasco Mentra en interior._ |

---

## R69 · c4 · 4 · de f4 — Testimonio corto emotivo (avatar 1ª persona)

Referencia **f4** · clip de 8 s. · **5 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f4.jpg`_ — f4 @ 8 s · la mujer en selfie (4,3-13,6 s); el cold-open del hombre no va.

### PROMPT DE IMAGEN (Nanobanana) — VENTANA

```
ugc, iphone selfie shot. Mujer argentina 65 años, pelo gris corto, cárdigan azul, blusa blanca, sentada junto a la ventana de día, jardín con geranios detrás. Plano medio a la altura de los ojos. Mira a cámara, emocionada. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — VENTANAFRASCO · derivada

```
Sobre «Ventana»: misma mujer, mismo encuadre y misma luz, ahora sostiene un frasco de gotero Mentra cerrado en la mano, junto a la cara. Mira a cámara.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 5 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Ventana | HOOK + DOLOR | **≈8,5 s** habla · 113 fonemas |
| 2 | Ventana | DOLOR + SEMILLA DE CONSECUENCIA | **≈8,5 s** habla · 113 fonemas |
| 3 | Ventana | PRODUCTO | **≈9,0 s** habla · 120 fonemas |
| 4 | Ventana | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 5 | Ventana | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,5 s · HOOK + DOLOR**
```
[UGC SELFIE SHOT, FEMALE, 65, ARGENTINIAN.] Audioline: "No pierdas la esperanza. Mi pitido en el oído parecía no tener fin. Me sentía frustrada y triste. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,5 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC SELFIE SHOT, FEMALE, 65, ARGENTINIAN.] Audioline: "Convivía con ese ruido todo el día y ya no sabía qué hacer. Estaba a punto de resignarme, como cuando te dicen que te acostumbres. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈9,0 s · PRODUCTO · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 65, ARGENTINIAN.] Audioline: "Hasta que empecé con Mentra: unas gotas debajo de la lengua, 15 a la mañana y 15 a la noche, que van directo a la sangre para trabajar el riego del oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 65, ARGENTINIAN.] Audioline: "De a poco ese zumbido me empezó a pesar menos. Y no soy la única: más de 5.000 personas ya lo usan para bajarlo. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · OFERTA · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 65, ARGENTINIAN.] Audioline: "Si estás como estaba yo, no te resignes: hoy va 2x1 con envío gratis y 60 días de garantía. Probalo. **Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 2

| plano | prompts |
|---|---|
| **c4-P01-DOCTOR-BANDEJA** · el doctor destapa la bandeja metálica · ACTING · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. Doctor argentino 55 años, bata blanca y corbata azul, de pie, sonríe en su consultorio de día frente a una bandeja metálica cubierta con una tela, la mano lista para destaparla. Plano medio. Mira a cámara. · **Veo:** Static camera. He smiles, lifts the cloth off the tray and reveals a Mentra dropper bottle. Mouth closed. No dialogue. · _f4 plano 1: ref 0,0-4,3 s · pantalla completa · VIDEO (mira a cámara; si habla no está determinado: va mudo). En nuestra versión destapa y aparece el frasco de gotero Mentra (el paquete y los parches del competidor no pasan). Cartel del hook encima, en edición (texto del cliente verbatim, no va al prompt; en la ref al medio del cuadro, y 49-57 %). Antes del selfie de c4; la lámina «EAR ANATOMY» sigue afuera._ |
| **c4-P03-ENDCARD** · placa final con el frasco (endcard) · PRODUCT · entra en [OFERTA] | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque verde con musgo, desenfocado y luminoso; al centro, frasco de gotero Mentra cerrado flotando con sombra leve. Cartel con título grande dorado en relieve arriba «Recuperá tu silencio», debajo del frasco una píldora blanca con una mano «Probalo» y lista con tildes blancas abajo «60 días de garantía», «Hoy 2x1», «Envío gratis», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _f4 plano 3: ref 13,7-25,9 s (12,2 s) · pantalla completa · endcard ANIMADA (regla del endcard 01-10 + auditoría 02-10): IMAGEN fija con los textos ADENTRO; en edición entran uno a uno como en la ref (el producto → el título, que empieza grande al centro y sube → los tres ítems → la píldora con la mano, que crece y suelta ondas de toque). El botón al pie de la ref («Pídelo en Floravance.com», la web del competidor) no pasa: el cierre del bloque OFERTA es uno solo («Probalo»)._ |

---

## R69 · c5 · 5 · de f5 — Bruxismo / mandíbula (autoridad animada en la esquina)

Referencia **f5** · clip de 8 s. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f5.jpg`_ — f5 @ 20 s · doctor 3D Pixar en PIP abajo-izquierda.

### PROMPT DE IMAGEN (Nanobanana) — DOCTORPIXAR

```
3D pixar. Doctor animado de 35 años, pelo corto, ambo quirúrgico azul, estetoscopio al cuello, de pie sobre fondo verde liso. Plano medio a la altura del pecho. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | DoctorPixar | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | DoctorPixar | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | DoctorPixar | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | DoctorPixar | SEMILLA DE CONSECUENCIA | **≈8,7 s** habla · 116 fonemas |
| 5 | DoctorPixar | PRODUCTO 1/2 | **≈8,5 s** habla · 113 fonemas |
| 6 | DoctorPixar | PRODUCTO 2/2 | **≈8,6 s** habla · 114 fonemas |
| 7 | DoctorPixar | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 8 | DoctorPixar | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 9 | DoctorPixar | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, MALE, 35, ARGENTINIAN.] Audioline: "El zumbido constante en el oído muchas veces no empieza en el oído: empieza en tu mandíbula. **Esto lo tendría que saber todo el mundo. De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, MALE, 35, ARGENTINIAN.] Audioline: "La mayoría culpa a los oídos y toma pastillas esperando un milagro. Pero si te pasás el día apretando los dientes por el estrés **Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, MALE, 35, ARGENTINIAN.] Audioline: "bruxismo, esa tensión termina afectando la zona del nervio auditivo, que pasa justo al lado de la mandíbula. **Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,7 s · SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 35, ARGENTINIAN.] Audioline: "Esa tensión y la falta de oxígeno en la zona es lo que alimenta el pitido. Y tapar el ruido de fondo no relaja ese nervio: por eso seguís igual. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · PRODUCTO 1/2**
```
[UGC, MALE, 35, ARGENTINIAN.] Audioline: "Por eso Mentra va a la zona por otra vía: un gotero sublingual con 7 activos, a diferencia de las cápsulas que se destruyen en el estómago," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,6 s · PRODUCTO 2/2**
```
[UGC, MALE, 35, ARGENTINIAN.] Audioline: "que ayudan a relajar esa tensión y a mejorar el riego del oído. No promete eliminarlo: ayuda a reducirlo. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC, MALE, 35, ARGENTINIAN.] Audioline: "Imaginate despertar a la mañana con el ruido mucho más bajo. Más de 5.000 personas ya lo usan para bajarlo. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 1/2**
```
[UGC, MALE, 35, ARGENTINIAN.] Audioline: "15 gotas a la mañana y 15 a la noche. Con 60 días de garantía: si el zumbido no baja, te devolvemos cada peso. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 2/2**
```
[UGC, MALE, 35, ARGENTINIAN.] Audioline: "Y hoy va 2x1 con envío gratis. Tocá el botón de abajo. **Y te lo digo con conocimiento de causa. Es algo que casi nadie te explica. Así nomás.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 19

| plano | prompts |
|---|---|
| **c5-P01-CRANEO-ONDAS** · cabeza transparente con ondas naranjas saliendo del oído (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D médico vertical 9:16 de una cabeza humana transparente de perfil con ondas sonoras concéntricas naranjas que salen del oído, fondo rojo liso. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the orange sound waves radiate out of the ear. No text, no dialogue. · _f5 plano 1: ref 0,0-1,5 s · pantalla completa SIN el PIP (el doctor entra recién a los 3,0 s) · VIDEO (3D médico, fondo rojo)._ |
| **c5-P02-PIXAR-CUELLO** · hombre 3D sin remera se toca el cuello (3D pixar) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** 3D pixar. Hombre animado de 45 años, sin remera, sobre fondo azul liso, se toca el costado del cuello debajo de la oreja con gesto de molestia. Plano medio. Sin texto. · **Veo:** Slow push-in while he presses the side of his neck, wincing. No text, no dialogue. · _f5 plano 2: ref 1,5-3,0 s · pantalla completa SIN el PIP · VIDEO (3D pixar). No es el doctor del PIP (auditoría 02-10: es otro personaje). En la ref se toca el parche del cuello y sostiene la caja del competidor: acá sin parche ni caja (Mentra todavía no se nombró)._ |
| **c5-P03-OIDO-ONDAS-ROJAS** · el oído interno recibe ondas rojas (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D médico realista vertical 9:16 del oído interno en corte, con el caracol y los canales, que recibe ondas de sonido rojas, fondo azul marino. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while red sound waves hit the inner ear and ripple through the cochlea. No text, no dialogue. · _f5 plano 3: ref 3,0-5,2 s · pantalla completa detrás del PIP (el doctor entra acá, abajo a la izquierda) · SE GENERA (arranca en el HOOK (< 7 s) y ningún clip libre del banco lo cubre; 04-10)._ |
| **c5-P04-PASTILLAS-BASURA** · mano tira frascos de pastillas al tacho (POV) · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que tira frascos de pastillas naranjas a un tacho blanco, vista cenital, cocina de día con luz de ventana. Nadie más en cuadro. no text. · **Veo:** Static camera. The hand drops the pill bottles into the trash bin. No dialogue. · _f5 plano 4: ref 5,2-7,4 s · pantalla completa detrás del PIP · VIDEO (close-up manos, vista cenital). Sobre «toma pastillas esperando un milagro»._ |
| **c5-ACT0** · se toma la mandíbula y bosteza · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años, pelo canoso, camisa blanca, sentada en el living de día con luz cálida, biblioteca detrás, se toma la mandíbula con dolor y bosteza, cansada. Primer plano. No mira a cámara. no text. · **Veo:** Cámara fija. Ella se toma la mandíbula, bosteza y se la frota con dos dedos, cansada. No habla. Sin voz. · _f5 plano 5: ref 7,4-9,8 s · pantalla completa detrás del PIP · VIDEO (fotorrealista). Sobre «apretando los dientes por el estrés»._ |
| **c5-RX** · radiografía mandíbula-oído · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** Primer plano. Render 3D médico vertical 9:16 de un cráneo de perfil tipo radiografía celeste, con la articulación de la mandíbula y el oído resaltados en rojo, unidos por un nervio brillante. Fondo oscuro liso. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red jaw joint pulses and the glow travels along the nerve to the ear. No text, no dialogue. · _f5 plano 6: ref 9,8-13,0 s · pantalla completa detrás del PIP · VIDEO (3D, cráneo en rayos X con ondas). Entra con APERTURA (desenfoque de movimiento/zoom, ~9,8 s). Sobre «la zona del nervio auditivo, que pasa justo al lado de la mandíbula»._ |
| **c5-P07-NERVIO-MANDIBULA** · el nervio auditivo une mandíbula y cóclea (3D) · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** Render 3D médico realista vertical 9:16 del oído interno con los canales y el caracol, y un rayo de luz naranja que va de la mandíbula al nervio auditivo, fondo azul oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while an orange beam of light travels from the jaw up to the auditory nerve. No text, no dialogue. · _f5 plano 7: ref 13,0-17,4 s (4,4 s) · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10). El plano 6 de la ref (cráneo con la mandíbula en rojo) es c5-RX._ |
| **c5-P07b-RX-COLUMNA** · radiografía de perfil: la mandíbula en naranja y la columna · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** Sobre «c5-RX»: el mismo cráneo de perfil en rayos X celeste, plano más abierto que muestra la columna; la mandíbula brilla en naranja. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the orange glow pulses on the jaw. No text, no dialogue. · _f5 plano 8: ref 17,4-19,1 s · pantalla completa detrás del PIP · VIDEO (3D, cráneo en rayos X)._ |
| **c5-P08-NERVIO-INFLAMADO** · el nervio auditivo inflamado en rojo (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** Render 3D médico realista vertical 9:16, primer plano del nervio auditivo inflamado en rojo intenso junto a la cóclea azul, fondo azul oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in toward the intensely red inflamed nerve as it pulses next to the blue cochlea. No text, no dialogue. · _f5 plano 9: ref 19,1-22,4 s (3,3 s) · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10)._ |
| **c5-P09-HOMBRE-CELULAR** · hombre desvelado mirando el celular · ACTING · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, pelo corto, remera gris, acostado en la cama de día, luz tenue con las cortinas a medio cerrar, mira el celular cansado. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He scrolls on his phone in bed and rubs his eyes, tired. No dialogue. · _f5 plano 10: ref 22,4-24,8 s · pantalla completa detrás del PIP · VIDEO (fotorrealista). La noche desvelado (despertador a las 3:00) pasa a día: la noche se cuenta._ |
| **c5-P10-SELFIE-MUJER-ESPIA** · selfie de mujer con el frasco · SELFIE · entra en [PRODUCTO 1/2] | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 45 años, pelo castaño, camisa celeste, de pie y sonriente en su habitación de día con luz cálida, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. · _f5 plano 11: ref 24,8-26,3 s · pantalla completa SIN el PIP · VIDEO (selfie). Sale con LUZ (destello cálido, ~26,0-26,5 s) al plano siguiente. En la ref muestra el parche y el sobre: acá sólo el frasco, desde que la voz nombra Mentra._ |
| **c5-P11-SELFIE-MUJER-SALA** · la misma mujer con el frasco en el living · SELFIE · entra en [PRODUCTO 1/2] | **Nanobanana:** Sobre «c5-P10»: misma mujer, ahora con musculosa verde, de pie en el living de su casa de día con luz clara junto a hortensias en maceta, frasco de gotero Mentra cerrado junto a la cara. Mira a cámara, boca cerrada. · **Veo:** Static camera. She holds the Mentra bottle up and smiles. Mouth closed. No dialogue. · _f5 plano 12: ref 26,3-29,2 s · pantalla completa SIN el PIP · VIDEO (selfie). Entra con LUZ. El jardín con hortensias pasa a living con hortensias en maceta._ |
| **c5-P14-ABSORCION-CABEZA** · absorción continua de nutrientes en la cabeza (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D médico realista vertical 9:16 de una cabeza translúcida vista desde atrás, con esferitas de colores que flotan y entran a los vasos de la nuca, fondo marrón. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in while small colored spheres drift in and enter the blood vessels of the neck toward the head. No text, no dialogue. · _f5 plano 15: ref 36,2-40,3 s (4,1 s) · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10). La ref lo origina en un parche en el cuello: acá, en la sangre._ |
| **c5-P15-NERVIO-VERDE** · cerebro rosado y nervio celeste que se ilumina (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D médico vertical 9:16 de una cabeza transparente de perfil con el cerebro rosado atravesado por una línea verde y el nervio auditivo celeste que se ilumina, fondo claro. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in while the light blue nerve lights up and the green line glows calmly. No text, no dialogue. · _f5 plano 17: ref 43,0-47,3 s (4,3 s) · pantalla completa detrás del PIP · VIDEO (3D médico)._ |
| **c5-P16-HOMBRE-DESPIERTA** · hombre despierta y se estira feliz · ACTING · entra en [PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, pelo corto, pijama gris, acostado en su cama a la mañana con luz de sol por la ventana, se estira feliz con los brazos arriba. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He stretches his arms up and smiles, rested. No dialogue. · _f5 plano 18: ref 47,3-49,9 s · pantalla completa detrás del PIP · VIDEO (fotorrealista). Sobre «Imaginate despertar a la mañana con el ruido mucho más bajo». La ref es un HOMBRE ~45 (auditoría 02-10): sale c5-ACT1, la mujer que despertaba._ |
| **c5-P17-SELFIE-HOMBRE** · selfie de hombre con el frasco en la sala · SELFIE · entra en [PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 60 años, canoso, camisa blanca, sentado y sonriente en su sala de estar de día con luz cálida, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. · _f5 plano 19: ref 49,9-52,6 s · pantalla completa detrás del PIP · VIDEO (selfie). Entra con APERTURA: desenfoque con acercamiento a la cara (~49,8-50,0 s). En la ref muestra el sobre de Tinicalm._ |
| **c5-P18-MUJER-CAFE** · mujer disfruta un café tranquila · ACTING · entra en [PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo ondulado, cárdigan claro, sentada, toma un café tranquila en la mesa de madera de su living de día, luz suave de ventana. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She sips her coffee and sighs contentedly. No dialogue. · _f5 plano 20: ref 52,6-54,8 s · pantalla completa detrás del PIP · VIDEO (fotorrealista). El jardín con flores pasa a living con ventana._ |
| **c5-P19-FRASCO-GARANTIA** · el frasco flotando sobre fondo durazno · PRODUCT · entra en [OFERTA 1/2] | **Nanobanana:** Render 3D de un frasco de gotero Mentra cerrado flotando sobre un fondo durazno liso, con espacio libre alrededor. Nadie en cuadro. · **Veo:** Slow push-in while the Mentra bottle floats and turns from front to edge. No dialogue. · _f5 plano 21: ref 54,8-56,8 s · pantalla completa detrás del PIP · VIDEO (producto animado: gira de frente a canto justo antes de la placa). El sello «garantía de 30 días» de la ref va en edición como «60 días de garantía» del cliente; NO al prompt._ |
| **c5-P20-ENDCARD** · placa final con el frasco (endcard) · PRODUCT · entra en [OFERTA 2/2] | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque verde oscuro desenfocado; al centro, dos frascos de gotero Mentra cerrados flotando. Cartel con título grande crema arriba «Recuperá tu silencio», debajo de los frascos un botón verde oscuro con borde amarillo y una mano «Tocá el botón de abajo» y lista con tildes verdes abajo «60 días de garantía», «Hoy 2x1», «Envío gratis», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _f5 plano 22: ref 56,8-59,8 s (2,9 s) · pantalla completa SIN el PIP ni subtítulo · endcard ANIMADA (regla del endcard 01-10 + auditoría 02-10): IMAGEN fija con los textos ADENTRO; en edición el botón crece y pulsa y la mano suelta ondas de toque al final, como la ref. La píldora al pie de la ref («Pídelo en Floravance.com», la web del competidor) no pasa: el cierre del bloque OFERTA es uno solo («Tocá el botón de abajo»)._ |

### B-ROLL DEL BANCO (no se genera) · 3

| plano | clip del banco |
|---|---|
| **c5-P12-ESTOMAGO-CAPSULAS** · las cápsulas se destruyen en el estómago (3D) · 3D DIGITAL · entra en [PRODUCTO 1/2] | **DEL BANCO (no se genera):** `pastillas/genericas/r68-ad1_pill-dissolves-in-stomach.mp4` (4.0 s) — un modelo anatómico 3D del sistema digestivo muestra la expansión de partículas doradas brillantes y la presencia de cápsulas a través de los órganos abdominales · _f5 plano 13: ref 29,2-31,8 s · pantalla completa detrás del PIP · VIDEO (3D médico). Sobre «a diferencia de las cápsulas que se destruyen en el estómago»._ |
| **c5-P13-SUBLINGUAL** · gotas bajo la lengua (3D sublingual) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **DEL BANCO (no se genera):** `sublingual/3d/r64-c4_viaje-lengua-vaso-coclea.mp4` (5.0 s) · _f5 plano 14: ref 31,8-36,2 s (4,4 s) · pantalla completa SIN el PIP · DEL BANCO (04-10). En la ref una mujer ~35 de cola alta y remera roja, de perfil en una cocina blanca, se toca detrás de la oreja (el parche): acá corte al 3D sublingual._ |
| **c5-P14b-HEBRAS-NERVIO** · hebras de colores entran por el cuello al nervio (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **DEL BANCO (no se genera):** `oido/cerebro-nervio/r68-ad7_rainbow-trail-rises-to-brain.mp4` (6.0 s) — Una animación 3D de un perfil humano transparente donde una energía brillante recorre el cerebro y la médula espinal, culminando en una explosión de partículas luminosas  · _f5 plano 16: ref 40,3-43,0 s · pantalla completa detrás del PIP · VIDEO (3D médico). Entra con APERTURA (desenfoque de movimiento, ~40,2-40,4 s). En la ref las hebras salen de un parche en el cuello: acá sin parche._ |

---

## R69 · c6 · 6 · de f6 — Timeline 30 días, activo por activo (presentador 2D en PIP + placas)

Referencia **f6** · clip de 8 s. · **10 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f6.jpg`_ — f6 @ 15 s · presentador ilustrado 2D en PIP chico sobre 3D.

### PROMPT DE IMAGEN (Nanobanana) — DOCTORBATA

```
3D pixar. Doctor animado de 50 años, pelo castaño corto, bata blanca, de pie sobre fondo verde liso. Plano medio a la altura del pecho. Mira a cámara, sonriente, gesticula con las manos. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 10 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | DoctorBata | HOOK | **≈8,5 s** habla · 113 fonemas |
| 2 | DoctorBata | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | DoctorBata | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | DoctorBata | SEMILLA DE CONSECUENCIA 1/2 | **≈8,5 s** habla · 113 fonemas |
| 5 | DoctorBata | SEMILLA DE CONSECUENCIA 2/2 | **≈8,4 s** habla · 112 fonemas |
| 6 | DoctorBata | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | DoctorBata | PRODUCTO 2/2 | **≈8,7 s** habla · 116 fonemas |
| 8 | DoctorBata | PRODUCTO + PRUEBA SOCIAL | **≈8,6 s** habla · 114 fonemas |
| 9 | DoctorBata | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 10 | DoctorBata | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,5 s · HOOK**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Esto es lo que le pasa al zumbido en el oído de una persona que lo trabaja todos los días durante 30 días. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Desde el primer día, el oído empieza a recibir el descanso que le faltaba: **Esto lo tendría que saber todo el mundo. Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "el ginkgo reactiva la circulación de la zona y baja la tensión, y se levanta con más energía. **Es una de esas cosas que conviene saber. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,5 s · SEMILLA DE CONSECUENCIA 1/2**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "A la semana, el pitido molesta menos durante el día y se concentra mejor. **Y te lo digo con conocimiento de causa. Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · SEMILLA DE CONSECUENCIA 2/2**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "A las dos semanas, la melisa ayuda a calmar el nervio que llevaba años sobreexcitado: duerme antes y se despierta menos veces. **Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 1/2**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "Todo eso lo hace Mentra: un gotero sublingual con 7 activos que van directo a la sangre. **Eso es lo que quiero que entiendas. Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,7 s · PRODUCTO 2/2**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "A las tres semanas, las vitaminas y el selenio ayudan a proteger la zona para que el pitido no vuelva a subir; **Y esto le pasa a muchísima gente. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,6 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "la cabeza se siente liviana y el ruido, cada vez más lejos. Al día 30, duerme de corrido y ya no piensa en el pitido a toda hora. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "No cambió nada de su vida: solo calmó el nervio. Más de 5.000 personas ya lo usan para bajarlo. **Lo digo con total tranquilidad. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,4 s · OFERTA**
```
[UGC, MALE, 50, ARGENTINIAN.] Audioline: "15 gotas a la mañana y 15 a la noche. Probalo sin riesgo: 60 días de garantía y hoy 2x1 con envío gratis. Link abajo. **De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 24

| plano | prompts |
|---|---|
| **c6-P01-FABRICA** · obrero con el pitido en la fábrica (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 40 años con casco y chaleco amarillo en una fábrica de día, la mano en la oreja, dolorido; cabeza transparente, cerebro rojo y anillos en el oído. Plano medio. Sin texto. · **Veo:** Slow push-in while the red rings pulse around his ear. No text, no dialogue. · _f6 plano 1: ref 0,0-2,0 s · pantalla completa detrás del PIP · VIDEO (3D). Cartel de la ref «Cuando los pitidos te están robando el silencio ‼️» NO: el cartel es el texto del cliente, en edición._ |
| **c6-P02-CAMA-DOLOR** · hombre en la cama, el oído en rojo (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 40 años acostado en la cama de día con luz tenue de ventana, junto a una lámpara; la cabeza transparente, con el oído en rojo y anillos. Plano medio. Sin texto. · **Veo:** Slow push-in while the red rings pulse in his ear. No text, no dialogue. · _f6 plano 2: ref 2,0-3,75 s · pantalla completa detrás del PIP · VIDEO (3D). Sale con LUZ (destello cálido, ~3,6-3,95 s). El dormitorio de noche pasa a día._ |
| **c6-P03-PIXAR-OREJA** · hombre 3D sin remera se toca detrás de la oreja (3D pixar) · 3D DIGITAL · entra en [DOLOR 1/2] | **Nanobanana:** 3D pixar. Hombre animado de 40 años, sin remera, sobre fondo azul liso, se toca detrás de la oreja con un dedo; su cerebro se vuelve translúcido. Plano medio. Sin texto. · **Veo:** Slow push-in while he touches behind his ear and his brain turns translucent. No text, no dialogue. · _f6 plano 3: ref 3,75-7,8 s (4 s) · pantalla completa detrás del PIP · VIDEO (3D pixar). Entra con LUZ. En la ref sostiene la caja del competidor y se toca el parche: acá sin caja ni parche (Mentra todavía no se nombró). Antes era el 3D sublingual del banco: la voz acá no habla de la vía (auditoría 02-10)._ |
| **c6-P04-NERVIO-ALIVIO** · perfil: el cerebro pasa de naranja a cian (3D) · 3D DIGITAL · entra en [DOLOR 1/2] | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 40 años de perfil, close-up; el cerebro pasa de naranja a cian y un nervio dorado baja hasta detrás de la oreja. Fondo azul liso. Sin texto. · **Veo:** Slow push-in while the brain shifts from orange to cyan and the golden nerve glows. No text, no dialogue. · _f6 plano 4: ref 7,8-10,4 s · pantalla completa detrás del PIP · VIDEO (3D realista). Sale con DISOLVENCIA (~9,9-10,9 s). En la ref el nervio llega a un parche: acá sin parche._ |
| **c6-P04b-OIDO-CORTE** · corte del oído con el nervio rojo-naranja (3D) · 3D DIGITAL · entra en [DOLOR 1/2] | **Nanobanana:** Render 3D médico realista vertical 9:16 de un corte anatómico del oído con el nervio auditivo rojo anaranjado y partículas de colores alrededor, fondo marrón. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while colored particles drift around the red-orange auditory nerve. No text, no dialogue. · _f6 plano 5: ref 10,4-12,1 s · pantalla completa detrás del PIP · SE GENERA (arranca antes de 7 s y ningún clip libre del banco lo cubre; 04-10). Entra con DISOLVENCIA._ |
| **c6-P05-GINKGO** · mano con hojas de ginkgo (POV) · ACTING · entra en [DOLOR 2/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano de hombre que sostiene hojas frescas de ginkgo junto a una ventana luminosa de cocina de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand holds the ginkgo leaves and turns them slowly. No dialogue. · _f6 plano 6: ref 12,1-13,2 s · pantalla completa detrás del PIP · VIDEO (close-up manos, imagen realista). Sobre «el ginkgo reactiva la circulación»._ |
| **c6-P06-VASO-CIRCULACION** · el vaso reactiva la circulación (3D) · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** Render 3D médico realista vertical 9:16, primer plano del interior de una arteria con una placa de grasa amarilla que estrecha el paso de la sangre roja, fondo oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the yellow plaque clears away and the red blood flows freely through the artery. No text, no dialogue. · _f6 plano 7: ref 13,2-16,1 s · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10)._ |
| **c6-P07-OJOS-CERRADOS** · hombre con los ojos cerrados siente alivio (3D médico) · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** Render 3D médico vertical 9:16 de un hombre de 40 años de perfil con los ojos cerrados, sonriente, sobre fondo azul liso; el cerebro cian translúcido. Plano medio. Sin texto. · **Veo:** Slow push-in while the cyan glow spreads calmly over his brain. No text, no dialogue. · _f6 plano 8: ref 16,1-18,7 s · pantalla completa detrás del PIP · VIDEO (3D médico). En la ref lleva el parche en el cuello: acá NO._ |
| **c6-P08-SIESTA** · hombre duerme, arriba la cabeza transparente con el cerebro cian (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** Render 3D médico vertical 9:16 de un hombre de 40 años durmiendo una siesta en la cama con luz suave de tarde; arriba, una cabeza transparente con el cerebro cian y un nervio dorado. Plano medio. Sin texto. · **Veo:** Slow push-in while the cyan brain and the golden nerve glow calmly. No text, no dialogue. · _f6 plano 9: ref 18,7-21,2 s · pantalla completa detrás del PIP · VIDEO (3D médico). El dormitorio de noche pasa a siesta de día. Se REPITE en el plano 19 (c6-P18)._ |
| **c6-P09-MELISA** · mano con una ramita de melisa (POV) · ACTING · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene una ramita de melisa con florcitas blancas junto a una ventana de cocina de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand holds the lemon balm sprig and turns it slightly. No dialogue. · _f6 plano 10: ref 21,2-23,3 s · pantalla completa detrás del PIP · VIDEO (close-up manos, imagen realista). La vinca del pasto pasa a melisa (activo de Mentra, y es la que nombra el guión en esa frase), en interior._ |
| **c6-P10-HAZ-VERDE** · el remolino naranja se vuelve el oído interno (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** Render 3D médico realista vertical 9:16, primer plano de un remolino de luz naranja con la forma del oído interno y la cóclea, partículas verdes alrededor, fondo oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the orange swirl settles into the inner ear and green particles glow around the cochlea. No text, no dialogue. · _f6 plano 11: ref 23,3-28,1 s (4,8 s) · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10)._ |
| **c6-P11-AUTO-VERDE** · hombre con barba al volante, cerebro en verde (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 40 años con barba, de perfil, sonriente al volante de una camioneta estacionada en un garage de día; la cabeza transparente con el cerebro verde. Plano medio. Sin texto. · **Veo:** Slow push-in while the green glow pulses calmly over his brain. No text, no dialogue. · _f6 plano 12: ref 28,1-30,1 s · pantalla completa detrás del PIP · VIDEO (3D). La ruta pasa a camioneta estacionada en un garage; sin parche en el cuello._ |
| **c6-P12-VITAMINAS-MANO** · mano con cápsulas de vitaminas (POV) · ACTING · entra en [PRODUCTO 1/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano de hombre que sostiene cápsulas amarillas translúcidas de vitaminas, mesada de cocina de día con luz de ventana. Nadie más en cuadro. no text. · **Veo:** Static camera. The hand tilts so the capsules glint in the light. No dialogue. · _f6 plano 13: ref 30,1-31,8 s · pantalla completa detrás del PIP · VIDEO (close-up manos, imagen realista). La espinaca NO es un activo nuestro → vitaminas (B6, B12, D3)._ |
| **c6-P13-NERVIO-DIVIDIDO** · nervio sobreexcitado en rojo contra nervio calmo en verde (3D) · 3D DIGITAL · entra en [PRODUCTO 1/2] | **Nanobanana:** Render 3D médico vertical 9:16, pantalla dividida sobre fondo abstracto: a la izquierda un nervio sobreexcitado en rojo, a la derecha el nervio calmándose en verde. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red nerve flickers and the green one glows steadily. No text, no dialogue. · _f6 plano 14: ref 31,8-33,9 s · pantalla completa detrás del PIP · VIDEO (3D médico; la línea al 50 % es parte de la imagen, no un split de edición)._ |
| **c6-P14-ESCANEO-OIDO** · cabeza azul translúcida con ondas hacia el oído (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D transparente vertical 9:16 de una cabeza azul translúcida de perfil, con ondas de luz que van hacia el oído, fondo azul médico. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while waves of light travel toward the ear. No text, no dialogue. · _f6 plano 15: ref 33,9-36,1 s · pantalla completa detrás del PIP · VIDEO (3D, cráneo translúcido). En la ref las ondas salen de un parche: acá NO hay parche._ |
| **c6-P15-SELENIO-MANO** · mano con nueces de Brasil, fuente de selenio (POV) · ACTING · entra en [PRODUCTO 2/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano de hombre que sostiene un puñado de nueces de Brasil, mesada de cocina de día con luz de ventana. Nadie más en cuadro. no text. · **Veo:** Static camera. The hand turns the Brazil nuts slowly in the light. No dialogue. · _f6 plano 16: ref 36,1-37,8 s · pantalla completa detrás del PIP · VIDEO (close-up manos, imagen realista). Las semillas de zapallo NO son un activo nuestro → el selenio (el guión lo nombra en esa frase) se muestra con su fuente natural._ |
| **c6-P16-PARTICULAS-VERDES** · el nervio rojo se vuelve verde (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D médico realista vertical 9:16 del nervio auditivo en rojo con chispas y humo naranja junto a la espiral del oído interno, fondo oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red nerve calms down to a soft green glow and the sparks fade. No text, no dialogue. · _f6 plano 17: ref 37,8-41,2 s (3,4 s) · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10). NO se promete reparación: es calma y protección._ |
| **c6-P17-CEREBRO-DIVIDIDO** · cerebro con estrés a la izquierda, aliviado en verde a la derecha (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D médico vertical 9:16, pantalla dividida sobre espacio oscuro: a la izquierda un cerebro rojo con rayos de estrés, a la derecha el cerebro aliviado en verde. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red lightning flickers on the left and the green glow stays calm on the right. No text, no dialogue. · _f6 plano 18: ref 41,2-44,0 s · pantalla completa detrás del PIP · VIDEO (3D médico: corte axial; la línea al 50 % es parte de la imagen)._ |
| **c6-P18-SIESTA-REPITE** · hombre duerme, cabeza transparente con el cerebro cian — ES EL MISMO CLIP QUE c6-P08 (no se genera de nuevo) · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** Render 3D médico vertical 9:16 de un hombre de 40 años durmiendo una siesta en la cama con luz suave de tarde; arriba, una cabeza transparente con el cerebro cian y un nervio dorado. Plano medio. Sin texto. · **Veo:** Slow push-in while the cyan brain and the golden nerve glow calmly. No text, no dialogue. · _f6 plano 19: ref 44,0-49,1 s (5,1 s) · pantalla completa detrás del PIP · la MISMA imagen del plano 9 repetida (auditoría 02-10): un clip, dos usos — no se genera de nuevo._ |
| **c6-P19-ANTEOJOS-VERDE** · hombre mayor con anteojos, cerebro naranja y nervio verde (3D) · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** Render 3D médico vertical 9:16 de un hombre de 60 años con anteojos y barba canosa, de perfil, descansando feliz en su living de día con libros; cerebro naranja y nervio verde. Plano medio. Sin texto. · **Veo:** Slow push-in while the orange brain and the green nerve glow calmly. No text, no dialogue. · _f6 plano 20: ref 49,1-54,1 s (5 s) · pantalla completa detrás del PIP · VIDEO (3D). Sin parche en el cuello._ |
| **c6-P20-ESCANEO-NUCA** · cabeza violeta translúcida, partículas de colores por el nervio (3D) · 3D DIGITAL · entra en [PRUEBA SOCIAL] | **Nanobanana:** Escaneo 3D transparente vertical 9:16 de una cabeza violeta translúcida vista desde atrás, con el nervio en rojo y partículas de colores que lo recorren hasta el oído. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in while the rainbow particles run along the red nerve. No text, no dialogue. · _f6 plano 21: ref 54,1-57,4 s (3,3 s) · pantalla completa detrás del PIP · VIDEO (3D). Sale con DISOLVENCIA (~57,0-57,8 s). En la ref un parche beige origina la energía: acá NO hay parche._ |
| **c6-P20b-CEREBRO-CIAN** · cerebro y nervio cian brillante (3D) · 3D DIGITAL · entra en [PRUEBA SOCIAL] | **Nanobanana:** Render 3D médico realista vertical 9:16 de un cerebro y un nervio en cian brillante, con una neurona abajo, fondo oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the brain and the nerve glow bright cyan. No text, no dialogue. · _f6 plano 22: ref 57,4-59,4 s · pantalla completa detrás del PIP · SE GENERA (ningún clip LIBRE del banco lo cubre; 04-10). Entra con DISOLVENCIA._ |
| **c6-P23-TRES-FRASCOS** · tres frascos flotando sobre fondo crema y naranja (producto) · PRODUCT · entra en [OFERTA] | **Nanobanana:** Render 3D de tres frascos de gotero Mentra cerrados flotando sobre un fondo crema y naranja liso, con espacio libre alrededor. Nadie en cuadro. · **Veo:** Slow push-in while the three Mentra bottles float and rotate gently. No dialogue. · _f6 plano 25: ref 64,5-68,5 s (4 s) · pantalla completa detrás del PIP · VIDEO (producto animado, rotan). Tres sobres → tres frascos._ |
| **c6-P24-ENDCARD** · placa final con el frasco (endcard) · PRODUCT · entra en [OFERTA] | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque soleado en verdes y dorados; al centro, dos frascos de gotero Mentra cerrados flotando. Cartel con título grande dorado claro arriba «Recuperá tu silencio», debajo de los frascos un botón con una mano «Probalo sin riesgo», lista con tildes «60 días de garantía», «Hoy 2x1», «Envío gratis» y banner blanco al pie «Link abajo», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _f6 plano 26: ref 68,5-73,5 s (5 s) · pantalla completa · endcard ANIMADA casi fija (regla del endcard 01-10 + auditoría 02-10): IMAGEN con los textos ADENTRO; en edición el botón entra ~1 s después, crece con la mano y suelta una onda de toque. El PIP del doctor y el subtítulo siguen los primeros ~1,9 s de la placa y salen._ |

### B-ROLL DEL BANCO (no se genera) · 2

| plano | clip del banco |
|---|---|
| **c6-P21-FRASCO-POV** · mano con el frasco junto a la ventana (POV) · PRODUCT · entra en [PRUEBA SOCIAL] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` (6.0 s) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina · _f6 plano 23: ref 59,4-61,9 s · pantalla completa detrás del PIP · VIDEO (close-up manos; el producto crece hacia cámara). El parque pasa a interior; el sobre de Tinicalm, a frasco Mentra._ |
| **c6-P22-HOMBRE-FRASCO** · selfie del hombre con el frasco en el living · SELFIE · entra en [OFERTA] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_man-lifts-dropper-bottle.mp4` (6.0 s) — un hombre mayor con anteojos sonríe a la cámara mientras acerca un frasco de Mentra Labs hacia el lente en un interior. · _f6 plano 24: ref 61,9-64,5 s · pantalla completa detrás del PIP · VIDEO (selfie, mira a cámara, sin hablar)._ |

---

## ESTADO DE LOS CONTROLES

### En verde (qa_reno, 28-09)

- **R68** — qa_tanda 8/8 · qa_cruzado · sync_bloques 38/38 · qa_prompts_imagen 24/24 · qa_coherencia 6/6.
- **R69** — qa_tanda 8/8 · qa_cruzado · sync_bloques 33/33 · qa_prompts_imagen 38/38 · qa_coherencia 6/6. «No promete eliminarlo: ayuda a reducirlo» (c1, c2, c5) va verbatim bajo `LÉXICO DECLARADO`.
- Clip de 8 s declarado en el spec (`"clip_s": 8`): cada bloque termina en punto; relleno —sólo hasta el mínimo— en todo audioline de menos de 112 fonemas.
- Declarado y a la vista en cada corrida: `EXCEPCIÓN DECLARADA`, `TEXTO DEL CLIENTE`, `LÉXICO DECLARADO`, `LISTA DECLARADA` (R68·c1) y `CONTEXTO VISUAL` (R68·c5: las señales son las 5 imágenes de síntomas del hook).

