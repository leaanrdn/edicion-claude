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
| R68 · c3 | jj3 | FACELESS · VO sobre b-roll plano a plano de jj3 · los foros de gente resignada | 50 clips + VO |
| R68 · c4 | jj4 | FACELESS · VO sobre b-roll plano a plano de jj4 (remedio casero · médico · 3D del mecanismo · testimonios · producto) | 14 clips + VO |
| R68 · c5 | jj5 | Médico 38 a cámara, un solo plano · conteo 1-5 en edición | 8 |
| R68 · c6 | jj6 | Otorrino 68 a cámara · lámina «INFLAMACIÓN DEL NERVIO AUDITIVO» · flashback en video | 11 |
| R68 · c7 | jj7 | SLIDESHOW de placas sin voz · un video por placa | 10 b-roll |
| R69 · c1 | f1 | FACELESS · VO sobre b-roll plano a plano de f1 · los calmantes que no te llegan | 25 clips + VO |
| R69 · c2 | f2 | FACELESS · VO sobre b-roll plano a plano de f2 · «te mentí» · carteles tipo chat en edición | 39 clips + VO |
| R69 · c3 | f3 | PIP · médica real sobre verde + fondos · placas SEMANA 1/4/8 | 9 |
| R69 · c4 | f4 | Testimonio SELFIE · mujer 58 · frasco desde que nombra Mentra | 5 |
| R69 · c5 | f5 | AUTORIDAD ANIMADA EN LA ESQUINA · doctor 3D Pixar · bruxismo | 9 |
| R69 · c6 | f6 | PIP · presentador 2D sobre verde · placas DÍA 1 / SEMANA 1-3 / DÍA 30 | 10 |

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
| **c1-MEDICO-BN** · médico mayor sentado en consultorio (foto en blanco y negro) · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** Foto retro de un médico argentino de 70 años, bata blanca y estetoscopio, sentado ante su escritorio con las manos entrelazadas, solemne, consultorio con cuadros anatómicos, luz de día. Plano medio. Mira a cámara. no text. · **Veo:** — **IMAGEN fija**, no se anima · _jj1 plano 11: en la ref va en 29,4-31,3 s · PANTALLA COMPLETA · IMAGEN (foto fija, blanco y negro → se pasa a b/n en edición). Texto «es lo primero que cualquier médico te recomienda» en edición._ |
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

### EL VO — una sola lectura, corrida (sin «Corte.»)

```
Día 0. Seis años continuos escuchando este zumbido en el oído que no se calla ni de noche. Ya probé de todo y nada. A ver si esto sirve. Manejaba todo el día con ese pitido volviéndome loco.

En el silencio era imposible. Estaba a un paso de resignarme, como todos los que me decían que me acostumbrara. Empecé con Mentra, un gotero sublingual: 15 gotas a la mañana y 15 a la noche, directo a la sangre para trabajar el riego del oído.

Día 7: esta semana se calmó, manejar por fin se siente tranquilo. Día 20: pensaba que ya no había nada que hacer… y mirá. Como yo, más de 5.000 personas ya lo usan para bajarlo.

15 a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Te dejo el link abajo.
```

---

## R68 · c3 · 3 · de jj3 — «Dejá de leer foros de gente resignada» (VO sobre b-roll)

Referencia **jj3** · faceless, VO corrida. · **50 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj3.jpg`_ — jj3 @ 5 s · VO sobre b-roll, corte cada ~3 s.

### CLIPS MUDOS A GENERAR · 50 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · los ratones científicos (3D pixar)** · [HOOK 1/2] «Mirá lo que le pasa a tu pitido en el oído» — **VIDEO** · ref plano 1 (0,0-2,0 s) · estilo ref: 3D pixar, ratones científicos con una oreja sobre queso | **Nanobanana:** 3D pixar, plano medio: dos ratones científicos con guardapolvo examinan con lupas una oreja humana enorme apoyada sobre un queso, laboratorio luminoso. Sin texto. · **Veo:** Static camera. The mice lean in and inspect the ear with their magnifying glasses. No dialogue. |
| **02 · la cabeza con ondas (3D)** · [HOOK 1/2] «cuando dejás de leer» — **BANCO** · ref plano 2 (2,0-3,0 s) · 3D cabeza con ondas saliendo del oído | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: cabeza/oído con ondas que laten (índice local, `[sin usar]`). |
| **03 · el hombre frustrado en el foro (2D)** · [HOOK 1/2] «a la gente resignada en los foros de tinnitus.» — **IMAGEN fija** · ref plano 3 (3,0-6,0 s) · estilo ref: ilustración 2D (cartel «¡EL TINNITUS NO TIENE CURA!» en edición) | **Nanobanana:** Ilustración 2D plana, plano medio: un hombre canoso sentado, frustrado, mirando la pantalla, escribe en una laptop, líneas gruesas, colores planos, fondo liso claro. Sin texto. · **Veo:** — **IMAGEN fija**, no se anima |
| **04 · el frasco en la mano (acting)** · [HOOK 1/2] «a la gente resignada en los foros de tinnitus.» — **VIDEO** · ref plano 4 (6,0-7,0 s) · estilo ref: acting, parche detrás de la oreja → frasco | **Nanobanana:** Close-up de la mano de un hombre canoso apoyada junto a su oreja, sostiene un frasco de gotero Mentra cerrado, cocina de día. No mira a cámara. · **Veo:** Static camera. He holds the Mentra bottle still next to his ear, then lowers it. No dialogue. |
| **05 · dolor de cabeza ante la compu** · [HOOK 2/2] «Si pasaste noches leyendo» — **VIDEO** · ref plano 6 (8,7-10,0 s) · estilo ref: acting, hombre 50 | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul, sentado ante una notebook en el escritorio de día con luz cálida, se aprieta las sienes con dolor de cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He presses his temples and closes his eyes. No dialogue. |
| **06 · cabeza con nervios iluminados (3D)** · [HOOK 2/2] «Si pasaste noches leyendo» — **VIDEO** · ref plano 7 (10,0-11,7 s) · estilo ref: 3D médico, dolor de cabeza y nervios iluminados | **Nanobanana:** 3D render médico realista de una cabeza humana semitransparente de perfil, nervios del cuello y la cabeza iluminados en naranja, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The orange nerves pulse slowly across the head. No dialogue. |
| **07 · el celular en el sillón (de día)** · [HOOK 2/2] «Si pasaste noches leyendo» — **VIDEO** · ref plano 8 (11,7-13,7 s) · estilo ref: acting (en la ref: cama de noche → sillón de día) | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul, sentado en el sillón del living de día con luz suave, lee el celular con gesto preocupado. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He scrolls on his phone slowly, frowning. No dialogue. |
| **08 · la mujer ante la laptop** · [HOOK 2/2] «Si pasaste noches leyendo» — **VIDEO** · ref plano 9 (13,7-15,8 s) · estilo ref: acting, mujer 60 en el sillón | **Nanobanana:** ugc, iphone shot. Mujer argentina 60 años, pelo corto canoso, sentada en un sillón del living de día con luz tenue, con una laptop, gesto de sufrimiento. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She reads the screen, sighs and rubs her eyes. No dialogue. |
| **09 · se tapa los oídos** · [HOOK 2/2] «Si pasaste noches leyendo» — **VIDEO** · ref plano 10 (15,8-17,8 s) · estilo ref: acting (en la ref: sentado en la cama → sillón de día) | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul, sentado en el sillón del living de día con luz cálida, desesperado, se tapa los oídos con las manos, cerrando los ojos. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He covers his ears with both hands and shakes his head. No dialogue. |
| **10 · comentarios flotando (3D)** · [HOOK 2/2] «que 'no tiene cura, que es para siempre',» — **VIDEO** · ref plano 11 (17,8-21,8 s) · estilo ref: 3D, busto rodeado de comentarios flotantes | **Nanobanana:** 3D pixar, plano medio: busto de un hombre canoso de pie, mirando hacia abajo, rodeado de burbujas de comentarios flotantes vacías, sin letras, fondo azul oscuro liso. Sin texto. · **Veo:** Static camera. The empty comment bubbles drift and close in around the man. No dialogue. |
| **11 · los comentarios del foro (manos)** · [HOOK 2/2] «esto te interesa.» — **VIDEO** · ref plano 12 (21,8-24,7 s) · estilo ref: acting, manos pasando comentarios de un foro | **Nanobanana:** Close-up de manos apoyadas sobre una mesa de cocina de día, el pulgar desliza la pantalla de un celular con comentarios sin texto legible. No mira a cámara. no text. · **Veo:** Static camera. The thumb scrolls fast through the comments. No dialogue. |
| **12 · sepultado bajo los comentarios (3D)** · [HOOK 2/2] «esto te interesa.» — **VIDEO** · ref plano 13 (24,7-28,4 s) · estilo ref: 3D, hombre sepultado bajo comentarios | **Nanobanana:** 3D pixar, plano medio: un hombre canoso sentado, enterrado hasta el pecho bajo una pila de burbujas de comentarios vacías, mira hacia abajo agobiado, fondo azul oscuro liso. Sin texto. · **Veo:** Static camera. More empty bubbles fall and pile up over the man. No dialogue. |
| **13 · los frascos de medicamentos** · [DOLOR 1/2] «El problema de esos foros no es que mientan:» — **VIDEO** · ref plano 14 (28,4-33,7 s) · estilo ref: acting, hombre 55 con varios frascos | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul, sentado a la mesa de la cocina, resignado, toma una pastilla con agua, varios frascos sin marca delante, luz cálida de día. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He swallows a pill with a sip of water. No dialogue. |
| **14 · el audífono** · [DOLOR 1/2] «es que están llenos de gente que probó» — **VIDEO** · ref plano 15 (33,7-34,9 s) · estilo ref: acting, hombre 60 poniéndose un audífono | **Nanobanana:** ugc, iphone shot. Hombre argentino 60 años, pelo gris, camisa clara, de pie en su baño de día con luz clara, serio, se coloca un audífono en el oído frente al espejo. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He fits the hearing aid into his ear and checks it in the mirror. No dialogue. |
| **15 · las gotas en la oreja** · [DOLOR 1/2] «las soluciones equivocadas» — **VIDEO** · ref plano 16 (34,9-36,0 s) · estilo ref: acting, hombre poniéndose gotas en el oído | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul, sentado en el living, luz cálida de día, concentrado, inclina la cabeza, se pone gotas en el oído con un gotero genérico. Primer plano. No mira a cámara. no text. · **Veo:** Static camera. He tilts his head and squeezes the dropper at his ear. No dialogue. |
| **16 · la diadema de luces rojas** · [DOLOR 1/2] «y sacó» — **VIDEO** · ref plano 17 (36,0-37,3 s) · estilo ref: acting, manos con una diadema de luces rojas | **Nanobanana:** Close-up de unas manos que sostienen una diadema con luces rojas encendidas, sobre una mesa de madera de día. No mira a cámara. no text. · **Veo:** Static camera. The hands turn the red-light headband slowly. No dialogue. |
| **17 · el oído dañado (3D)** · [DOLOR 1/2] «la conclusión equivocada.» — **VIDEO** · ref plano 18 (37,3-41,5 s) · estilo ref: 3D, canal auditivo con la zona dañada | **Nanobanana:** Render 3D médico realista del canal auditivo y el oído interno en corte, la zona dañada resaltada en rojo, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The red damaged area pulses slowly inside the ear. No dialogue. |
| **18 · el médico y el paciente escéptico** · [DOLOR 1/2] «la conclusión equivocada.» — **VIDEO** · ref plano 19 (41,5-44,7 s) · estilo ref: acting, médico con paciente escéptico | **Nanobanana:** ugc, iphone shot. Médico argentino 50 años sentado, bata blanca, habla con un paciente sentado de brazos cruzados y gesto escéptico en un consultorio de día con luz fría. Plano medio. No miran a cámara. no text. · **Veo:** Static camera. The doctor explains, the patient shakes his head doubtful. No dialogue. |
| **19 · las manos con los medicamentos** · [DOLOR 1/2] «la conclusión equivocada.» — **VIDEO** · ref plano 20 (44,7-48,8 s) · estilo ref: acting, manos levantando muchos medicamentos | **Nanobanana:** Close-up de unas manos que levantan varios frascos y cajas de medicamentos sin marca sobre una mesa de cocina de día. No mira a cámara. no text. · **Veo:** Static camera. The hands lift the bottles one by one and put them down. No dialogue. |
| **20 · escribe y se queda pensando** · [DOLOR 1/2] «la conclusión equivocada.» — **VIDEO** · ref planos 21+22 AGRUPADOS (48,8-55,4 s) · estilo ref: acting, manos escribiendo rápido → hombre 55 reflexivo ante la laptop | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul, sentado ante una notebook en el escritorio de día con luz cálida, tipea rápido y después mira la pantalla pensativo. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He types fast, then stops and stares at the screen, pensive. No dialogue. |
| **21 · el ginkgo se disuelve en el estómago (2D)** · [DOLOR 2/2] «Ginkgo en pastilla que se destruye en el estómago,» — **IMAGEN fija** · ref plano 23 (55,4-58,2 s) · estilo ref: ilustración (confirmar si es imagen o video) | **Nanobanana:** Ilustración 2D plana de un estómago en corte con una pastilla de ginkgo disolviéndose en el jugo gástrico, líneas gruesas, colores planos, fondo liso claro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** — **IMAGEN fija**, no se anima |
| **22 · la terapia de sonido** · [DOLOR 2/2] «terapia de sonido que solo tapa,» — **VIDEO** · ref plano 24 (58,2-60,6 s) · estilo ref: acting, mano usando una app de terapia de sonido | **Nanobanana:** Close-up de una mano que toca la pantalla de un celular con una app de sonidos sin texto legible, auriculares sobre la mesa, living de día. No mira a cámara. no text. · **Veo:** Static camera. The finger taps play and slides the volume. No dialogue. |
| **23 · el audífono chico** · [DOLOR 2/2] «audífonos carísimos…» — **VIDEO** · ref plano 25 (60,6-63,4 s) · estilo ref: acting, mano con un audífono pequeño | **Nanobanana:** Close-up de una mano apoyada sobre una mesa, sostiene un audífono diminuto color piel en la palma, luz de día. No mira a cámara. no text. · **Veo:** Static camera. The palm tilts slightly showing the small hearing aid. No dialogue. |
| **24 · la circulación (3D)** · [DOLOR 2/2] «nadie estaba tratando el origen.» — **BANCO** · ref plano 26 (63,4-65,7 s) · 3D glóbulos rojos en un vaso | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: glóbulos rojos fluyendo por un vaso sanguíneo (índice local, `[sin usar]`). |
| **25 · el estrés en la oficina** · [SEMILLA DE CONSECUENCIA] «Y cada uno que fracasa lo escribe,» — **VIDEO** · ref plano 27 (65,7-66,9 s) · estilo ref: acting, hombre 40 estresado tocándose la frente | **Nanobanana:** ugc, iphone shot. Hombre argentino 40 años, camisa blanca, sentado ante un escritorio en una oficina de día con luz clara, estresado, se toca la frente. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He rubs his forehead and exhales, stressed. No dialogue. |
| **26 · la inflamación en oído y cuello (3D)** · [SEMILLA DE CONSECUENCIA] «y el que llega después lee que no hay esperanza. Así te convencen de que te resignes.» — **VIDEO** · ref plano 28 (66,9-70,7 s) · estilo ref: 3D médico, inflamación en la zona del oído y el cuello | **Nanobanana:** 3D render médico realista de la zona del oído y el cuello en corte, el tejido inflamado resaltado en rojo, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The red inflamed tissue swells and pulses slowly. No dialogue. |
| **27 · los impulsos nerviosos (3D)** · [SEMILLA DE CONSECUENCIA 2/2] «Pero el origen de la enorme mayoría de los casos es» — **VIDEO** · ref plano 29 (70,7-73,1 s) · estilo ref: 3D médico, impulsos nerviosos por el sistema auditivo | **Nanobanana:** Render 3D médico realista del sistema auditivo con impulsos nerviosos eléctricos azules viajando por el nervio hacia el cerebro, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. Electric impulses race along the nerve toward the brain. No dialogue. |
| **28 · el flujo restringido (3D)** · [SEMILLA DE CONSECUENCIA 2/2] «la mala circulación al oído» — **BANCO** · ref plano 30 (73,1-75,5 s) · 3D flujo restringido en un microcapilar del oído | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: microcapilar del oído con flujo que se estrecha (índice local, `[sin usar]`; si no hay uno que cuente lo mismo, generarlo). |
| **29 · el nervio inflamado se activa (3D)** · [SEMILLA DE CONSECUENCIA 2/2] «y el estrés.» — **VIDEO** · ref planos 31+32 AGRUPADOS (75,5-82,5 s) · estilo ref: 3D médico, nervio auditivo inflamado en el caracol → activado | **Nanobanana:** Render 3D médico realista del caracol del oído interno, el nervio auditivo inflamado en rojo y luego activado con destellos, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The inflamed nerve flares up and sparks run along it. No dialogue. |
| **30 · los ojos cansados ante la pantalla** · [PRODUCTO 1/3] «Por eso Mentra va justo ahí:» — **VIDEO** · ref plano 33 (82,5-86,9 s) · estilo ref: acting, ojos cansados iluminados por la pantalla (la ref es de madrugada → de día) | **Nanobanana:** ugc, iphone shot. Close-up de los ojos cansados de un hombre canoso sentado ante una notebook, iluminados por la pantalla, living de día con luz tenue. No mira a cámara. no text. · **Veo:** Static camera. He blinks slowly, eyes tired, then looks away from the screen. No dialogue. |
| **31 · selfie con el frasco (mujer)** · [PRODUCTO 1/3] «un gotero sublingual con 7 activos» — **VIDEO** · ref plano 34 (86,9-89,0 s) · estilo ref: selfie, mujer 45 sonriendo con el producto | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 45 años, pelo castaño, blusa clara, de pie en su cocina luminosa de día, sonríe y sostiene un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles into the lens and lifts the Mentra bottle slightly. Mouth closed. No dialogue. |
| **32 · el hombre con el frasco** · [PRODUCTO 2/3] «—ginkgo, melisa y vitaminas—» — **VIDEO** · ref plano 35 (89,0-90,9 s) · estilo ref: acting, hombre poniéndose el parche → frasco cerrado en la mano (no se aplica) | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul, de pie en la cocina de día con luz cálida, tranquilo, sostiene un frasco de gotero Mentra cerrado y lo mira. Primer plano. No mira a cámara. · **Veo:** Static camera. He turns the closed Mentra bottle in his hand, reading it. No dialogue. |
| **33 · la gota bajo la lengua (3D sublingual)** · [PRODUCTO 2/3] «que ayudan a mejorar el riego» — **BANCO** · ref plano 36 (90,9-94,6 s) · estilo ref: 3D, el parche libera activos → sublingual | **DEL BANCO (no se genera):** 3D sublingual del banco (`sublingual/`, p. ej. `the_drops_absorb_und_1783638239184.mp4`): las gotas se absorben bajo la lengua y pasan a la sangre. |
| **34 · las plantas y los ingredientes** · [PRODUCTO 2/3] «y a calmar» — **VIDEO** · ref plano 37 (94,6-97,4 s) · estilo ref: acting, manos con plantas e ingredientes | **Nanobanana:** Close-up de unas manos que sostienen hojas de ginkgo y de melisa sobre una mesa de madera de cocina, luz de día. No mira a cámara. no text. · **Veo:** Static camera. The hands turn the ginkgo and lemon balm leaves gently. No dialogue. |
| **35 · los nutrientes viajan al oído (3D)** · [PRODUCTO 2/3] «esa hiperactividad,» — **BANCO** · ref plano 38 (97,4-104,2 s) · 3D nutrientes viajando al sistema auditivo | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: partículas doradas que viajan por la sangre hasta el oído interno (índice local, `[sin usar]`). |
| **36 · la pastilla contra las gotas (3D)** · [PRODUCTO 3/3] «sin pasar por el estómago.» — **VIDEO** · ref plano 39 (104,2-109,7 s) · estilo ref: 3D, pastilla en el estómago vs parche → vs gotas sublinguales | **Nanobanana:** Render 3D dividido en dos: arriba una pastilla que se deshace en el estómago; abajo gotas doradas que pasan bajo la lengua directo a la sangre. Fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The pill dissolves in the stomach while the drops slide into the bloodstream. No dialogue. |
| **37 · la mujer relajada ante la compu** · [PRUEBA SOCIAL] «Y a diferencia de lo que leíste,» — **VIDEO** · ref plano 40 (109,7-111,9 s) · estilo ref: acting, mujer ante la compu con los nervios relajados resaltados en verde | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años, pelo castaño canoso, sentada ante una notebook de día con luz clara, relajada, las sienes y el cuello resaltados con un halo verde suave. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She relaxes her shoulders and exhales, the green glow fades softly. No dialogue. |
| **38 · del dolor al alivio (3D)** · [PRUEBA SOCIAL] «a la gente le baja de a poco:» — **VIDEO** · ref plano 41 (111,9-115,7 s) · estilo ref: 3D, modelo que pasa de dolor a alivio | **Nanobanana:** Render 3D médico realista de una cabeza semitransparente de perfil, el oído en rojo intenso que pasa a azul calmo, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The red glow in the ear turns slowly into a calm blue. No dialogue. |
| **39 · el flujo sano (3D)** · [PRUEBA SOCIAL] «más de 5.000 personas» — **BANCO** · ref plano 42 (115,7-118,5 s) · 3D flujo sanguíneo sano | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: flujo sanguíneo parejo y sano en el oído (índice local, `[sin usar]`). |
| **40 · las ondas cerebrales se calman (3D)** · [PRUEBA SOCIAL] «ya lo usan para bajarlo.» — **VIDEO** · ref plano 43 (118,5-121,5 s) · estilo ref: 3D, ondas cerebrales calmándose, luz azul | **Nanobanana:** Render 3D médico realista de un cerebro con ondas eléctricas que se vuelven suaves y parejas, luz azul calma, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The brain waves slow down and smooth out in blue light. No dialogue. |
| **41 · el frasco en la mano (interior)** · [OFERTA] «15 gotas a la mañana y 15 a la noche.» — **VIDEO** · ref plano 44 (121,5-124,9 s) · estilo ref: producto, mano con el sobre (aire libre → interior) | **Nanobanana:** Close-up de una mano apoyada en el marco de una ventana del living de día, sostiene un frasco de gotero Mentra cerrado. Nadie más en cuadro. · **Veo:** Static camera. The hand turns the closed Mentra bottle slowly toward the lens. No dialogue. |
| **42 · la mujer tranquila en casa** · [OFERTA] «La próxima vez que abras ese foro,» — **VIDEO** · ref plano 45 (124,9-126,7 s) · estilo ref: acting, mujer 55 paseando (playa → interior) | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años, pelo castaño canoso, de pie y sonriente en el living luminoso de su casa de día, con una taza en la mano. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She walks across the room smiling and sips from the cup. No dialogue. |
| **43 · la guitarra en casa** · [OFERTA] «que sea para contar» — **VIDEO** · ref plano 46 (126,7-129,6 s) · estilo ref: acting, hombre 65 tocando la guitarra | **Nanobanana:** ugc, iphone shot. Hombre argentino 65 años, pelo blanco, sweater gris, toca la guitarra sentado en el living de su casa de día con luz cálida, sereno. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He strums the guitar slowly, relaxed. No dialogue. |
| **44 · la abuela con las nietas** · [OFERTA] «tu propia» — **VIDEO** · ref plano 47 (129,6-131,8 s) · estilo ref: acting, abuela conversando con sus nietas | **Nanobanana:** ugc, iphone shot. Abuela argentina de 65 años, pelo blanco, sentada y sonriente en el sillón del living de día con luz cálida, conversa con dos nietas. Plano medio. No miran a cámara. no text. · **Veo:** Static camera. The grandmother talks and the girls laugh. No dialogue. |
| **45 · el auto estacionado (de día)** · [OFERTA] «historia.» — **VIDEO** · ref plano 48 (131,8-133,7 s) · estilo ref: acting, hombre manejando → sentado al volante con el auto estacionado | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, camisa azul, sentado al volante de un auto estacionado en una cochera, de día con luz suave, relajado. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He rests his hands on the wheel and smiles slightly. No dialogue. |
| **46 · selfie con el frasco (45 años)** · [OFERTA] «60 días de garantía» — **VIDEO** · ref plano 49 (133,7-136,8 s) · estilo ref: selfie, hombre 45 sonriente con el producto en la oficina | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 45 años, pelo corto oscuro, camisa celeste, sentado en una oficina luminosa de día, sonríe y sostiene un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles into the lens and lifts the Mentra bottle slightly. Mouth closed. No dialogue. |
| **47 · la reunión de trabajo** · [OFERTA] «y hoy 2x1» — **VIDEO** · ref plano 50 (136,8-139,0 s) · estilo ref: acting, hombre en una reunión de trabajo | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, camisa celeste, sentado en una reunión en una sala de oficina de día con luz clara, sonríe y asiente. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He listens, nods and smiles in the meeting. No dialogue. |
| **48 · la mujer meditando** · [OFERTA] «con envío gratis.» — **VIDEO** · ref plano 51 (139,0-140,1 s) · estilo ref: acting, mujer meditando en yoga | **Nanobanana:** ugc, iphone shot. Mujer argentina 45 años, ropa deportiva clara, medita sentada sobre una colchoneta en el living de día con luz cálida, serena, ojos cerrados. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She breathes in slowly with her eyes closed. No dialogue. |
| **49 · el frasco girando** · [OFERTA] «Link abajo.» — **VIDEO** · ref plano 52 (140,1-143,4 s) · estilo ref: producto, el paquete girando en 3D → frasco Mentra | **Nanobanana:** Close-up, render 3D de un frasco de gotero Mentra cerrado girando lento sobre fondo claro liso con reflejos suaves. Nadie en cuadro. · **Veo:** Static camera. The Mentra bottle rotates slowly on its axis. No dialogue. |
| **50 · la placa final** · [OFERTA] «Link abajo.» — **IMAGEN fija** · ref plano 53 (143,4-145,8 s) · estilo ref (medido 01-10 con `endcard_referencia.py`): PLACA DE DISEÑO GRÁFICO sobre foto de bosque — titular crema en cursiva arriba, producto flotando al centro con un sello dorado «30 DÍAS», lista de beneficios con tildes verdes abajo; estática. Los textos van EN la imagen, con la oferta del cliente (la ref: «Garantía de 30 días / Compra 2 y la tercera gratis»). | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque verde denso; al centro, frasco de gotero Mentra cerrado flotando, con un sello dorado redondo encima. Cartel con título grande color crema en cursiva arriba «Recuperá tu silencio», sello «60 DÍAS» y lista con tildes verdes abajo «60 días de garantía», «Hoy 2x1», «Envío gratis», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

### EL VO — una sola lectura, corrida (sin «Corte.»)

```
Mirá lo que le pasa a tu pitido en el oído cuando dejás de leer a la gente resignada en los foros de tinnitus. Si pasaste noches leyendo que 'no tiene cura, que es para siempre', esto te interesa.

El problema de esos foros no es que mientan: es que están llenos de gente que probó las soluciones equivocadas y sacó la conclusión equivocada. Ginkgo en pastilla que se destruye en el estómago, terapia de sonido que solo tapa, audífonos carísimos… nadie estaba tratando el origen.

Y cada uno que fracasa lo escribe, y el que llega después lee que no hay esperanza. Así te convencen de que te resignes.

Pero el origen de la enorme mayoría de los casos es la mala circulación al oído y el estrés. Por eso Mentra va justo ahí: un gotero sublingual con 7 activos —ginkgo, melisa y vitaminas— que ayudan a mejorar el riego y a calmar esa hiperactividad, sin pasar por el estómago.

Y a diferencia de lo que leíste, a la gente le baja de a poco: más de 5.000 personas ya lo usan para bajarlo. 15 gotas a la mañana y 15 a la noche. La próxima vez que abras ese foro, que sea para contar tu propia historia. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo.
```

---

## R68 · c4 · 4 · de jj4 — «Mirá lo que le ocurre a tu oído» (mecanismo · VO sobre b-roll)

Referencia **jj4** · faceless, VO corrida. · **14 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj4.jpg`_ — jj4 @ 5 s · VO sobre animación del mecanismo (el parche pasa a sublingual).

### CLIPS MUDOS A GENERAR · 14 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el líquido dorado llega al oído** · [HOOK] «Mirá lo que le ocurre a tu oído cuando por fin le llega lo que necesita para bajar el zumbido.» — **VIDEO** · ref 0,0-1,9 s · estilo ref: filmado por otro, close-up, fondo oscuro, jarra dorada | **Nanobanana:** ugc, iphone shot. Close-up: un hombre mayor con túnica, sereno, vuelca un líquido dorado de una jarra dorada en el oído de un joven acostado, fondo neutro oscuro, luz cálida. No mira a cámara. no text. · **Veo:** Static camera. The golden liquid pours slowly into the ear, the young man closes his eyes. No dialogue. |
| **02 · el médico con el frasco** · [HOOK] — **VIDEO** · ref 1,9-3,9 s · estilo ref: filmado por otro, médico con bata, plano medio, consultorio, producto en la mano | **Nanobanana:** ugc, iphone shot. Médico argentino 50 años de pie, bata blanca, en su consultorio de día con luz clara, amable, sostiene un frasco de gotero Mentra cerrado a la altura del pecho. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He raises the Mentra dropper bottle slightly toward the lens. Mouth closed. No dialogue. |
| **03 · el médico prepara el frasco junto al paciente** · [DOLOR] «Porque el que convive con ese pitido probó de todo por afuera…» — **VIDEO** · ref 3,9-5,6 s · estilo ref: filmado por otro, close-up, médico con guantes azules y paciente acostado (en la ref pega el parche: acá NO se aplica nada) | **Nanobanana:** ugc, iphone shot. Close-up: médico argentino 50 años con guantes azules, concentrado, sostiene un frasco de gotero Mentra cerrado junto a un paciente joven acostado, consultorio de día con luz fría. No mira a cámara. · **Veo:** Static camera. The doctor shows the closed Mentra bottle to the patient, who nods. No dialogue. |
| **04 · señala su oído** · [DOLOR] «…pero nada llegó a la zona donde nace el ruido.» — **VIDEO** · ref 5,6-8,1 s · estilo ref: filmado por otro, plano medio, cocina, remera roja (en la ref señala el parche) | **Nanobanana:** ugc, iphone shot. Mujer argentina 40 años, remera roja, de pie en su cocina de día con luz cálida, se señala con el dedo la zona detrás de su oreja, gesto serio. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She taps the spot behind her ear and shakes her head slowly. No dialogue. |
| **05 · los nutrientes hacia el cuello y el cerebro (3D)** · [SEMILLA DE CONSECUENCIA] «Y esa es la clave: si el activo no llega al oído interno, el zumbido no se mueve.» — **BANCO** · ref 8,1-12,2 s · estilo ref: 3D médico, modelo anatómico, fondo oscuro, ondas de luz multicolor | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: torrente que lleva partículas de luz hacia el cuello y el cerebro, fondo oscuro (buscar por contenido en el índice local, `[sin usar]`; si no hay uno que cuente lo mismo, generarlo). |
| **06 · la gota bajo la lengua (3D sublingual)** · [PRODUCTO 1/2] «Con Mentra, las gotas van debajo de la lengua directo a la sangre,» — **BANCO** · ref 12,2-14,6 s · estilo ref: 3D médico microscópico de la absorción por la piel → pasa a sublingual | **DEL BANCO (no se genera):** 3D sublingual del banco (`sublingual/`, p. ej. `the_drops_absorb_und_1783638239184.mp4`): las gotas se absorben bajo la lengua y pasan a la sangre. |
| **07 · el oído interno recibe (3D)** · [PRODUCTO 1/2] «…y de ahí a la zona del oído,» — **BANCO** · ref 14,6-17,8 s · estilo ref: 3D médico, interior del oído, flujo multicolor | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: oído interno que se ilumina cuando le llega un flujo dorado (índice local, `[sin usar]`). |
| **08 · los microvasos se abren (3D)** · [PRODUCTO 2/2] «…ayudando a abrir la microcirculación que alimenta el oído interno.» — **BANCO** · ref 17,8-21,7 s · estilo ref: 3D médico microscópico, microvasos dilatándose, dorado y rosa | **DEL BANCO (no se genera):** 3D DIGITAL REPRESENTATION del banco: vasos finos que se abren y se llenan de flujo, tono dorado y rosa, alrededor del oído interno. |
| **09 · el frasco en la bandeja del avión** · [PRODUCTO 2/2] «7 activos, sin pasar por el estómago.» — **VIDEO** · ref 21,7-23,8 s · estilo ref: producto, plano medio, mesa plegable de avión (interior de día) | **Nanobanana:** Close-up de un frasco de gotero Mentra cerrado sobre la mesa plegable de un avión, luz de día por la ventanilla. Nadie en cuadro. · **Veo:** Static camera. Soft daylight shifts slowly across the bottle. No dialogue. |
| **10 · selfie en el living (60 años)** · [PRUEBA SOCIAL] «Con las semanas, el zumbido empieza a pesar cada vez menos.» — **VIDEO** · ref 23,8-26,2 s · estilo ref: selfie, mujer 60 con blusa floreada (ref: parque → interior) | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 60 años, blusa floreada, de pie en el living junto a la ventana, luz cálida de día, sonríe y sostiene un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles into the lens and lifts the Mentra bottle slightly. Mouth closed. No dialogue. |
| **11 · selfie en la sala (35 años)** · [PRUEBA SOCIAL] «Más de 5.000 personas ya lo usan para bajarlo.» — **VIDEO** · ref 26,2-28,8 s · estilo ref: selfie, mujer 35 con musculosa verde (ref: jardín → interior) | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 35 años, musculosa verde, de pie en una sala luminosa con plantas de día, sonríe y sostiene un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles and shows the Mentra bottle to the lens. Mouth closed. No dialogue. |
| **12 · el frasco vuela hacia el cuello (3D)** · [OFERTA] «15 gotas a la mañana y 15 a la noche.» — **VIDEO** · ref 28,8-31,4 s · estilo ref: 3D médico, fondo beige claro, brillo dorado, el envase hacia el cuello de una silueta | **Nanobanana:** Render 3D, close-up: frasco de gotero Mentra cerrado flotando hacia el cuello de una silueta humana translúcida, fondo beige claro liso, brillo dorado alrededor. · **Veo:** Static camera. The Mentra bottle glides toward the neck of the silhouette, golden glow grows. No dialogue. |
| **13 · el frasco girando con sello de garantía** · [OFERTA] «60 días de garantía y hoy 2x1 con envío gratis.» — **VIDEO** · ref 31,4-34,9 s · estilo ref: producto rotando en 3D, degradado beige (el sello «60 días» se pone en edición) | **Nanobanana:** Close-up, render 3D de un frasco de gotero Mentra cerrado girando lento sobre degradado beige, al costado un sello circular dorado liso. Nadie en cuadro. · **Veo:** Static camera. The Mentra bottle rotates slowly on its axis, the golden seal shimmers. No dialogue. |
| **14 · endcard** · [OFERTA] «Tocá el botón de abajo.» — **IMAGEN fija** · ref 34,9-37,0 s · estilo ref (medido 01-10 con `endcard_referencia.py`): PLACA DE DISEÑO GRÁFICO sobre foto de bosque de árboles altos — titular amarillo arena arriba, producto flotando al centro con un brillo, botón en óvalo translúcido, lista de beneficios con tildes doradas abajo. Los textos van EN la imagen, con la oferta del cliente; el brillo que recorre el producto y la mano que hace clic se animan en edición. | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque de árboles altos con sol entre las ramas; al centro, frasco de gotero Mentra cerrado flotando con un brillo. Cartel con título grande amarillo arena arriba «Recuperá tu silencio», óvalo translúcido «Tocá el botón de abajo» y lista con tildes doradas abajo «60 días de garantía», «Hoy 2x1», «Envío gratis», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

### EL VO — una sola lectura, corrida (sin «Corte.»)

```
Mirá lo que le ocurre a tu oído cuando por fin le llega lo que necesita para bajar el zumbido.

Porque el que convive con ese pitido probó de todo por afuera, pero nada llegó a la zona donde nace el ruido. Y esa es la clave: si el activo no llega al oído interno, el zumbido no se mueve.

Con Mentra, las gotas van debajo de la lengua directo a la sangre, y de ahí a la zona del oído, ayudando a abrir la microcirculación que alimenta el oído interno. 7 activos, sin pasar por el estómago.

Con las semanas, el zumbido empieza a pesar cada vez menos. Más de 5.000 personas ya lo usan para bajarlo.

15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Tocá el botón de abajo.
```

---

## R68 · c5 · 5 · de jj5 — «¿Cuántas contaste?» · conteo de señales (avatar médico)

Referencia **jj5** · clip de 8 s. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj5.jpg`_ — jj5 @ 10 s · un solo plano sostenido, médico a cámara.

### PROMPT DE IMAGEN (Nanobanana) — MEDICO

```
ugc, iphone shot. Médico argentino 38 años, pelo oscuro rulado, barba corta, ambo celeste, sentado de día frente a una pared clara lisa. Plano medio corto a la altura de los ojos. Mira a cámara, calmo. no text.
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

### B-ROLL A GENERAR · 3

| plano | prompts |
|---|---|
| **c5-INS-ESPALDA** · hombre con dolor de espalda; columna y oído en naranja · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, de pie en el living de día con luz cálida, mano apoyada en la zona lumbar con dolor; columna vertebral y oído resaltados en naranja brillante. Plano medio. No mira a cámara. · **Veo:** — **IMAGEN fija**, no se anima · _jj5 plano 1: en la ref va en 0,0-0,4 s · insert RECUADRO sobre el médico · IMAGEN fija (muy rápida). La ref es en la calle: acá puertas adentro. Placa de síntoma «1» en edición._ |
| **c5-INS-AVION** · hombre sentado en el avión se toma la oreja · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Close-up de un hombre argentino 50 años sentado junto a la ventanilla de un avión de día con luz fría, se toma la oreja con molestia. No mira a cámara. no text. · **Veo:** — **IMAGEN fija**, no se anima · _jj5 plano 2: en la ref va en 0,4-1,0 s · insert RECUADRO · IMAGEN fija (muy rápida). Placa de síntoma «2» en edición._ |
| **c5-INS-COCLEA** · 3D de la cóclea con el canal auditivo en rojo · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D médico realista de la cóclea y el oído interno en close-up, el canal auditivo resaltado en rojo brillante, fondo anatómico oscuro. Sin texto. · **Veo:** Static camera. The red light pulses slowly along the cochlear canal. No dialogue. · _jj5 plano 3: en la ref va en 1,0-2,8 s · insert RECUADRO · VIDEO (3D médico). Placa de síntoma «3» en edición._ |

---

## R68 · c6 · 6 · de jj6 — Otorrino 40 años · «por qué nada te lo bajó» (avatar médico)

Referencia **jj6** · clip de 8 s. · **11 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj6.jpg`_ — jj6 @ 6 s · otorrino mayor con lámina del nervio auditivo detrás.

### PROMPT DE IMAGEN (Nanobanana) — ESCRITORIO

```
ugc, iphone shot. Otorrino argentino 68 años, pelo y bigote canosos, anteojos, guardapolvo blanco, sentado tras un escritorio de madera de día, biblioteca detrás y una lámina del oído con el título INFLAMACIÓN DEL NERVIO AUDITIVO, sin comillas. Plano medio. Mira a cámara. TEXTO SIEMPRE EN ESPAÑOL.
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
[UGC, MALE, 68, ARGENTINIAN.] Audioline: "Y mientras no se toque eso, el nervio sigue mandando esa señal que escuchás como pitido. **Lo digo con total tranquilidad. Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. At 'nervio' señalar cartel de atrás. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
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

### B-ROLL A GENERAR · 8

| plano | prompts |
|---|---|
| **c6-FLASH** · flashback: el otorrino joven en una consulta · ACTING · entra en [DOLOR 2/2] | **Nanobanana:** ugc, iphone shot. Otorrino argentino 38 años, pelo oscuro y bigote, guardapolvo blanco, de pie, atento, revisa con un otoscopio el oído de un paciente sentado en un consultorio de día. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él examina el oído del paciente con el otoscopio y anota algo. No habla. Sin voz. · _jj6: flashback en BLANCO Y NEGRO de una consulta (VIDEO con movimiento → se genera, nunca foto congelada). Se pasa a b/n en edición. Entra sobre «Lo escuché cientos de veces», a pantalla completa, mudo._ |
| **c6-3D-CEREBRO** · 3D del cerebro y el nervio auditivo recibiendo señales · 3D DIGITAL · entra en [HOOK 1/2] | **Nanobanana:** Render 3D médico realista de un cerebro y el nervio auditivo recibiendo señales de luz desde la zona de la oreja, fondo marrón oscuro, nervio y cerebro en colores brillantes. Sin texto. · **Veo:** Static camera. Bright signals travel along the auditory nerve up to the brain. No dialogue. · _jj6 plano 1: en la ref va en 0,0-2,4 s (antes de que hable el médico) · PANTALLA COMPLETA · VIDEO. En la ref las señales vienen de un parche: acá sin producto._ |
| **c6-3D-CABEZA-ONDAS** · 3D de la cabeza transparente con ondas rojas · 3D DIGITAL · entra en [HOOK 1/2] | **Nanobanana:** Render 3D médico realista de una cabeza humana transparente de perfil, ondas sonoras rojas saliendo de la zona del oído, fondo marrón oscuro. Sin texto. · **Veo:** Static camera. Red sound waves pulse out of the ear. No dialogue. · _jj6 plano 2: en la ref va en 2,4-4,6 s · PANTALLA COMPLETA · VIDEO. Puede ser del banco (cabeza con ondas rojas)._ |
| **c6-INS-DOLOR** · hombre con dolor de cabeza y oído (zona en rojo) · ACTING · entra en [HOOK 2/2] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años sentado en el living de día con luz suave, se aprieta la sien y el oído con gesto de dolor, la zona resaltada en rojo. Plano medio. No mira a cámara. · **Veo:** Static camera. He presses his temple and ear and winces, the red glow pulses. No dialogue. · _jj6 plano 4: en la ref va en 6,5-9,0 s · insert RECUADRO inferior · VIDEO._ |
| **c6-INS-COCLEA** · 3D de la cóclea y el oído interno · 3D DIGITAL · entra en [HOOK 2/2] | **Nanobanana:** Render 3D médico realista de la cóclea y el oído interno en corte, estructuras en tonos rosados y dorados, fondo oscuro. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The cochlea slowly rotates a few degrees, light moves through it. No dialogue. · _jj6 plano 5: en la ref va en 9,0-12,0 s · insert RECUADRO inferior · VIDEO._ |
| **c6-PONENCIA-BN** · foto retro: médico en una ponencia (blanco y negro) · ACTING · entra en [DOLOR 2/2] | **Nanobanana:** Foto retro de un médico argentino de 38 años, pelo oscuro y bigote, guardapolvo blanco, de pie, seguro, da una ponencia frente a una pantalla en una sala de conferencias de día. Plano general. No mira a cámara. no text. · **Veo:** Static camera. The doctor gestures toward the screen while speaking to the audience. No dialogue. Sin voz. · _jj6 plano 8: en la ref va en 15,5-17,0 s, justo DESPUÉS del flashback c6-FLASH · PANTALLA COMPLETA · VIDEO¿? (la ref lo marca foto retro: confirmar imagen o video; Gemini VIDEO¿?) · blanco y negro en edición._ |
| **c6-INS-CELULAS** · gráfico: células dañadas en rojo y reparadas en verde · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** Render 3D médico dividido en dos: a la izquierda células del oído interno dañadas en rojo, a la derecha las mismas células reparadas en verde, fondo oscuro liso. Sin texto. · **Veo:** Static camera. The red damaged cells slowly turn healthy green. No dialogue. · _jj6 plano 10: en la ref va en 23,4-26,0 s · insert RECUADRO inferior · VIDEO. Los rótulos «Células Dañadas / Células Reparadas» van en edición (Veo no escribe). Ojo: «reparadas» promete reparación: confirmar con Leandro que se rotula distinto (p. ej. «Más calmadas»)._ |
| **c6-CONSULTA-BN** · foto en escala de grises: médico con paciente en consultorio · ACTING · entra en [PRODUCTO 1/2] | **Nanobanana:** Foto retro de un médico argentino de 38 años, pelo oscuro y bigote, guardapolvo blanco, sentado ante su escritorio, atento, conversa con un paciente sentado en un consultorio de día. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. The doctor listens and nods, the patient speaks. No dialogue. Sin voz. · _jj6 plano 12: en la ref va en 35,9-38,6 s · PANTALLA COMPLETA · VIDEO¿? (la ref lo marca foto en escala de grises: confirmar imagen o video) · blanco y negro en edición._ |

---

## R68 · c7 · 7 · de jj7 — slideshow de placas sin voz (guiones/R68/mentra-r68-lunes-placas.md)

Referencia **jj7** · un video por placa, replicando el plano de jj7 que le corresponde. · **0 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/jj7.jpg`_ — jj7 @ 2 s · slideshow de placas sin voz (7 planos).

### B-ROLL A GENERAR · 10

| plano | prompts |
|---|---|
| **c7-P01-MEDICO** · el médico descarta el aparato de luz roja y muestra el frasco · ACTING · entra en [placa 1] | **Nanobanana:** ugc, iphone shot. Médico argentino 50 años, bata blanca, de pie en su consultorio de día, serio, aparta un aparato de luz roja y muestra un frasco de gotero Mentra cerrado. Plano medio. Mira a cámara, boca cerrada. · **Veo:** Static camera. He puts the red-light device aside and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. · _jj7 plano 1: en la ref va en 0,0-4,8 s · pantalla completa · VIDEO. Texto de la ref «Tiré a la basura todo lo que usaba para mi tinnitus» NO va: el texto de la placa 1 es el del cliente. Ojo: la tabla de placas dice «figura que derrama un líquido dorado» (eso es de jj4): manda la medición de jj7._ |
| **c7-P02-POV-FRASCO** · POV: mano con el frasco, gotero afuera · PRODUCT · entra en [placa 2] | **Nanobanana:** POV en primera persona: mi mano apoyada sobre una mesa sostiene el gotero afuera de un frasco de gotero Mentra con líquido rosa, lejos de la boca, close-up, luz de día. Nadie más en cuadro. · **Veo:** Static camera. The hand holds the dropper steady above the bottle, no drops falling. No dialogue. · _jj7 plano 2 (arriba de la pantalla dividida): en la ref va en 4,8-8,0 s · PANTALLA DIVIDIDA (arriba POV mano, abajo el 3D de la placa 3) · VIDEO. En la ref pega un parche detrás de la oreja: acá NO se aplica nada. Texto «Aplicación transdérmica» → el de la placa 2 en edición._ |
| **c7-P03-SUBLINGUAL** · 3D sublingual (abajo de la pantalla dividida) · 3D DIGITAL · entra en [placa 3] | **Nanobanana:** BANCO (sin prompt): 3D sublingual de `sublingual/`, p. ej. the_drops_absorb_und_1783638239184.mp4 · **Veo:** Static camera. BANCO: sin Veo, se busca el clip en el banco. · _jj7 plano 2 (abajo): 4,8-8,0 s · va debajo del POV de la placa 2 en pantalla dividida · VIDEO. Resaltado de la ref: oído y nervios en amarillo y verde._ |
| **c7-P04-3D-NERVIO** · 3D del cerebro y el nervio auditivo iluminado · 3D DIGITAL · entra en [placa 4] | **Nanobanana:** Render 3D médico realista de una cabeza transparente con el trayecto del oído al cerebro y el nervio auditivo iluminados en colores brillantes, fondo negro. Sin texto. · **Veo:** Static camera. Bright light travels from the ear along the auditory nerve to the brain. No dialogue. · _jj7 plano 3: en la ref va en 8,0-11,1 s · pantalla completa · VIDEO. En la ref con un parche detrás de la cabeza: acá sin producto. Texto «Actúa directamente en el nervio auditivo» → el de la placa 4 en edición._ |
| **c7-P05-CORTE-OIDO** · corte 3D del oído interno con color · 3D DIGITAL · entra en [placa 5] | **Nanobanana:** Render 3D médico realista del oído interno en corte, los tonos pasan del rojo al azul calmo, fondo oscuro liso. Plano medio. Nadie en cuadro. Sin texto. · **Veo:** Static camera. The red tones in the inner ear soften into calm blue. No dialogue. · _No está en jj7 como plano propio: es la imagen que pide la tabla de placas (placa 5, «No lo elimina. Sí lo reduce.») · pantalla completa · VIDEO._ |
| **c7-P06-DURMIENDO** · hombre durmiendo tranquilo (de día) · ACTING · entra en [placa 6] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, pijama claro, acostado y dormido plácidamente en su cama en un dormitorio luminoso, luz de día por la ventana. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He sleeps peacefully, his chest rises and falls slowly. No dialogue. · _jj7 plano 4: en la ref va en 11,1-14,3 s · pantalla completa · VIDEO. La ref es de NOCHE: acá de día (la noche se cuenta en el texto). La tabla de placas dice «mujer»: manda la referencia (hombre 50)._ |
| **c7-P07-JARDIN** · hombre caminando sonriente en el jardín · ACTING · entra en [placa 7] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, chomba negra, de pie y sonriente entre las flores del jardín de su casa de día con luz cálida. Plano medio. Mira a cámara, boca cerrada. no text. · **Veo:** Static camera. He walks toward the lens through the flowers, smiling calmly. Mouth closed. No dialogue. · _jj7 plano 5: en la ref va en 14,3-18,4 s · pantalla completa · VIDEO. Jardín propio de día (exterior de la casa): confirmar con Leandro vs. «puertas adentro»._ |
| **c7-P08-SALA-FRASCO** · hombre sonriente en la sala con el frasco · ACTING · entra en [placa 8] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, chomba negra, de pie en la sala de estar de día con luz cálida, sonríe a cámara y muestra un frasco de gotero Mentra cerrado. Plano medio. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles into the lens and lifts the Mentra bottle slightly. Mouth closed. No dialogue. · _jj7 plano 6: en la ref va en 18,4-22,4 s · pantalla completa · VIDEO. En la ref muestra el paquete y un parche: acá sólo el frasco. Texto «HAZ CLICK EN EL BOTÓN…» no va (el de la placa 8 es el del cliente)._ |
| **c7-P09-DOS-FRASCOS** · dos frascos Mentra sobre la mesa · PRODUCT · entra en [placa 9] | **Nanobanana:** Close-up de dos frascos de gotero Mentra cerrados sobre una mesa de madera junto a una planta, luz de día. Nadie en cuadro. · **Veo:** Static camera. Soft daylight moves across the two bottles. No dialogue. · _No está en jj7 como plano propio: lo pide la tabla de placas (placa 9, «60 días de garantía · Hoy 2x1 · Envío gratis») · pantalla completa · VIDEO._ |
| **c7-P10-ENDCARD** · endcard: placa de diseño con el frasco sobre una roca con musgo · PRODUCT · entra en [placa 10] | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque verde exuberante; al centro, frasco de gotero Mentra cerrado apoyado sobre una roca con musgo. Cartel con título grande dorado en relieve arriba «Recuperá tu silencio», lista con tildes verdes «60 días de garantía», «Hoy 2x1», «Envío gratis» y cartela blanca con letras negras «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _jj7 plano 7: en la ref va en 22,4-29,8 s · ENDCARD · IMAGEN fija (medido 01-10 con `endcard_referencia.py`: placa de diseño gráfico sobre foto de bosque, producto sobre una roca con musgo, titular dorado en relieve, tildes verdes, cartela blanca). Los textos van EN la imagen (la placa 10 del cliente es «Tocá el botón de MÁS INFORMACIÓN.»: ya está adentro, no se vuelve a poner en edición); la entrada de los beneficios y el clic se animan en edición._ |

---

## R69 · c1 · 1 · de f1 — "Tenés los calmantes más potentes y no te llegan"

Referencia **f1** · faceless, VO corrida. · **25 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f1.jpg`_ — f1 @ 5 s · VO sobre b-roll de stock (acá: un solo protagonista en acting).

### CLIPS MUDOS A GENERAR · 25 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · manos moliendo plantas** · [HOOK] — **VIDEO** · ref 0,0-1,9 s · estilo ref: POV mano, mesa de madera, mortero (en la ref hay un frasco de ungüento: acá NO, el frasco entra recién en el plano 18). Texto quemado «BAJA LOS ZUMBIDOS» en edición. | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que muele hojas verdes de ginkgo y melisa con un mazo en un mortero de piedra, sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. no text. · **Veo:** Static camera. The hand grinds the green leaves slowly in the mortar. No dialogue. |
| **02 · se frota detrás de la oreja** · [HOOK] — **VIDEO** · ref 1,9-4,7 s · estilo ref: filmado por otro, hombre 60, jardín (en la ref se aplica ungüento: acá NO se aplica nada) | **Nanobanana:** ugc, iphone shot. Hombre argentino 60 años, canoso, barba corta, pulóver bordó, sentado junto a la ventana del living de día con luz cálida, se frota cerca de la oreja, molesto. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He rubs the spot near his ear with two fingers and frowns. No dialogue. |
| **03 · hojas de ginkgo en la mano** · [HOOK] — **VIDEO** · ref 4,7-6,5 s · estilo ref: POV mano, hojas de ginkgo, campo verde (acá: mesada de cocina con luz de ventana) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano de hombre mayor que sostiene hojas frescas de ginkgo, mesada de cocina de día con luz de ventana, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand turns the ginkgo leaves slowly in the light. No dialogue. |
| **04 · una ramita de melisa** · [HOOK] — **VIDEO** · ref 6,5-7,5 s · estilo ref: POV mano, rama de vinca con flor morada (la vinca NO es un activo nuestro → ramita de melisa) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene una ramita de melisa con hojas verdes y florcitas blancas, mesada de cocina de día con luz de ventana. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand shows the lemon balm sprig and turns it slightly. No dialogue. |
| **05 · un puñado de hojas frescas** · [HOOK] — **VIDEO** · ref 7,5-8,2 s · estilo ref: POV mano, plantas de espinaca en el campo (la espinaca NO es un activo nuestro → hojas de ginkgo y melisa) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene un puñado de hojas verdes frescas de ginkgo y melisa, luz de día de ventana, mesada de cocina desenfocada atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand lifts the fresh leaves slightly. No dialogue. |
| **06 · el mortero con plantas** · [DOLOR 1/2] — **VIDEO · ES EL MISMO CLIP QUE EL 01 (no se genera de nuevo)** · ref 8,2-9,0 s · estilo ref: POV mano, mesa de madera, mortero de piedra (sin el frasco de ungüento). En la referencia es la MISMA toma del plano 1, repetida (medido 01-10 con `diferencia_planos.py`): un clip, dos usos. | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que muele hojas verdes de ginkgo y melisa con un mazo en un mortero de piedra, sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. no text. · **Veo:** Static camera. The hand grinds the green leaves slowly in the mortar. No dialogue. |
| **07 · enciende la tele** · [DOLOR 1/2] — **VIDEO** · ref 9,0-11,2 s · estilo ref: POV mano, control remoto, habitación en penumbra (acá: living de día con las cortinas a medio cerrar) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que apunta un control remoto hacia la tele encendida en un living de día con las cortinas a medio cerrar. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The thumb presses the remote and the TV glows. No dialogue. |
| **08 · asiente sin entender en la mesa** · [DOLOR 1/2] — **VIDEO** · ref 11,2-13,4 s · estilo ref: filmado por otro, hombre 60 con camisa a cuadros comiendo mientras una mujer 30 le habla, comedor | **Nanobanana:** ugc, iphone shot. Hombre argentino 60 años, canoso, barba corta, camisa a cuadros, come sentado a la mesa, luz de día apagada, mientras una mujer joven le habla; asiente perdido. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. The woman talks; he chews and nods with a lost look. No dialogue. |
| **09 · el pitido aparece en el silencio (3D médico)** · [DOLOR 2/2] — **VIDEO** · ref 13,4-16,6 s · estilo ref: 3D realista/médico, hombre 50, tomándose la cabeza, cerebro y oído resaltados en rojo (en la ref está en un dormitorio de noche → living de día) | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 50 años sentado en un living de día, con las manos sobre la cabeza por el dolor; cerebro y oído resaltados en rojo. Plano medio. No mira a cámara. Sin texto. · **Veo:** Slow push-in while the red glow pulses on the brain and ear and sound waves ripple. No text, no dialogue. |
| **10 · el nervio inflamado** · [SEMILLA DE CONSECUENCIA 1/2] — **BANCO, no se genera** · ref 16,6-24,1 s (7,5 s: el más largo de la ref) · estilo ref: 3D médico, animación del nervio auditivo inflamado con impulsos de zumbido. 3D DIGITAL REPRESENTATION del banco (buscar por contenido en el índice local, `[sin usar]`). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 16,6-24,1 s (7,5 s: el más largo de la ref) · estilo ref: 3D médico, animación del nervio auditivo inflamado con impulsos de zumbido. 3D DIGITAL REPRESENTATION del banco (buscar por contenido en el índice local, `[sin usar]`). |
| **11 · el ramo de plantas** · [SEMILLA DE CONSECUENCIA 1/2] — **VIDEO** · ref 24,1-27,1 s · estilo ref: POV mano, hombre 60, ramo de plantas sobre mortero y licuadora, mesa de cocina | **Nanobanana:** ugc, iphone shot. Primer plano de manos que sostienen un ramo de ginkgo y melisa sobre un mortero, mesa de cocina de día, licuadora desenfocada atrás. Nadie en cuadro salvo las manos. no text. · **Veo:** Static camera. The hands lower the bouquet toward the mortar. No dialogue. |
| **12 · la circulación hacia la cabeza (3D)** · [SEMILLA DE CONSECUENCIA 1/2] — **BANCO, no se genera** · ref 27,1-30,1 s · estilo ref: 3D médico, cabeza y cuello, circulación hacia cerebro y oído, fondo azul, nervios y cerebro en amarillo y verde. 3D DIGITAL REPRESENTATION del banco (la sangre llegando al cerebro y al oído). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 27,1-30,1 s · estilo ref: 3D médico, cabeza y cuello, circulación hacia cerebro y oído, fondo azul, nervios y cerebro en amarillo y verde. 3D DIGITAL REPRESENTATION del banco (la sangre llegando al cerebro y al oído). |
| **13 · nervio dañado contra sano (3D, pantalla dividida)** · [SEMILLA DE CONSECUENCIA 1/2] — **VIDEO** · ref 30,1-32,1 s · estilo ref: 3D médico, pantalla dividida, células ciliadas dañadas vs sanas, fondo oscuro (la célula ciliada no se usa → nervio auditivo) | **Nanobanana:** Render 3D médico vertical 9:16, primer plano, pantalla dividida sobre fondo oscuro: a la izquierda un nervio auditivo inflamado en rojo, a la derecha el mismo nervio sano en verde. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red nerve throbs on the left and the green nerve glows steady on the right. No text, no dialogue. |
| **14 · el insomnio (3D médico)** · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 32,1-34,8 s · estilo ref: 3D médico, mujer 60 acostada tocándose la cabeza, cerebro en rojo (dormitorio de noche → sillón de día) | **Nanobanana:** Render 3D realista vertical 9:16 de una mujer de 60 años recostada en un sillón de living de día, se toca la cabeza afectada; el cerebro resaltado en rojo. Plano medio. No mira a cámara. Sin texto. · **Veo:** Slow push-in while the red glow pulses on the brain and she shifts restlessly. No text, no dialogue. |
| **15 · no se concentra en la oficina (3D médico)** · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 34,8-37,9 s · estilo ref: 3D médico, hombre 40 con camisa azul en la oficina tapándose el rostro, cerebro en rojo | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 40 años con camisa azul sentado en su escritorio, con las manos sobre el rostro; cerebro resaltado en rojo. Plano medio. No mira a cámara. Sin texto. · **Veo:** Slow push-in while the red glow pulses on the brain and he rubs his face. No text, no dialogue. |
| **16 · se toca detrás de la oreja** · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 37,9-40,4 s · estilo ref: filmado por otro, hombre 50 con remera beige, sillón del living | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, pelo castaño, remera beige, sentado en el sillón del living de día con luz cálida, se toca detrás de la oreja con gesto de cansancio. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He touches behind his ear and sighs. No dialogue. |
| **17 · la pareja duerme (siesta)** · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 40,4-42,7 s · estilo ref: filmado por otro, hombre 60 y mujer 60 durmiendo en la cama (acá: siesta de día con luz de ventana) | **Nanobanana:** ugc, iphone shot. Pareja argentina de 60 años, dormidos en una siesta plácida en la cama de su dormitorio de día, sábanas claras, luz suave de ventana. Plano medio cenital. Ninguno mira a cámara. no text. · **Veo:** Static camera. The couple sleeps peacefully, a gentle breath moving the sheets. No dialogue. |
| **18 · el frasco en la mano (POV)** · [PRODUCTO 1/3] — **VIDEO** · ref 42,7-44,3 s · estilo ref: POV mano, empaque Tinicalm, parque (acá: frasco de gotero Mentra, mesada de cocina de día) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene un frasco de gotero Mentra cerrado, mesada de cocina de día con luz de ventana, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. · **Veo:** Static camera. The hand turns the Mentra dropper bottle slightly toward the lens. No dialogue. |
| **19 · el médico muestra el frasco** · [PRODUCTO 1/3] — **VIDEO** · ref 44,3-45,6 s · estilo ref: filmado por otro, médico 50 con bata blanca mirando a cámara, consultorio (en la ref muestra un parche y el empaque) | **Nanobanana:** ugc, iphone shot. Médico argentino 50 años, bata blanca, sentado ante el escritorio de su consultorio, luz clara de día, sonríe confiado, sostiene un frasco de gotero Mentra cerrado junto al pecho. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He holds up the Mentra dropper bottle toward the lens. Mouth closed. No dialogue. |
| **20 · personas con el cerebro en verde (3D médico)** · [PRODUCTO 1/3] — **VIDEO** · ref 45,6-47,1 s · estilo ref: 3D médico, hombre 40 y mujer 40, gráfico verde de cerebro y oído saludable, oficina y playa (acá: oficina y living) | **Nanobanana:** Render 3D realista, plano medio, pantalla dividida: arriba un hombre de 40 años sentado en su oficina, abajo una mujer de 40 sentada en su living, manos sobre las rodillas, cerebro en verde. Ninguno mira a cámara. Sin texto. · **Veo:** Slow push-in while the green glow spreads softly over both brains. No text, no dialogue. |
| **21 · la vía de las gotas (3D médico, pantalla dividida)** · [PRODUCTO 2/3] — **VIDEO** · ref 47,1-48,2 s · estilo ref: 3D médico, pantalla dividida, estómago vs cuello (en la ref pastilla vs parche; acá: las gotas pasan directo a la sangre, sin gesto de aplicar nada) | **Nanobanana:** Render 3D médico, primer plano, pantalla dividida sobre fondo azul: a la izquierda estómago con una cápsula que se disuelve, a la derecha gotas bajo la lengua que pasan directo a un vaso del cuello. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the capsule dissolves on the left and the drops flow smoothly into the vessel on the right. No text, no dialogue. |
| **22 · absorción directo a los vasos (3D)** · [PRODUCTO 2/3] — **BANCO, no se genera** · ref 48,2-53,7 s (5,5 s) · estilo ref: 3D médico, absorción de nutrientes directo a los vasos y al oído interno, esferas de colores. 3D DIGITAL REPRESENTATION del banco (vasos con glóbulos rojos hacia el oído). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 48,2-53,7 s (5,5 s) · estilo ref: 3D médico, absorción de nutrientes directo a los vasos y al oído interno, esferas de colores. 3D DIGITAL REPRESENTATION del banco (vasos con glóbulos rojos hacia el oído). |
| **23 · debajo de la lengua (3D sublingual)** · [PRODUCTO 2/3] — **BANCO, no se genera** · ref 53,7-57,1 s · estilo ref: filmado por otro, hombre 50 aplicándose el parche detrás de la oreja → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA entra a la boca en UGC). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 53,7-57,1 s · estilo ref: filmado por otro, hombre 50 aplicándose el parche detrás de la oreja → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA entra a la boca en UGC). |
| **24 · selfie con el frasco** · [PRUEBA SOCIAL] — **VIDEO** · ref 57,1-60,2 s · estilo ref: selfie, hombre 50 con remera negra mirando a cámara, living, paquete en la mano | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 50 años, remera negra, de pie y sonriente en el living de día con luz cálida, muestra un frasco de gotero Mentra cerrado junto a la cara. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles and lifts the Mentra dropper bottle toward the lens. Mouth closed. No dialogue. |
| **25 · placa final con el producto (endcard)** · [OFERTA] — **IMAGEN fija** · ref 60,2-65,1 s (4,9 s) · estilo ref: endcard, placa promocional con el producto sobre fondo de bosque (acá: mesa de madera junto a la ventana, sin bosque). Texto quemado «Recupera tu silencio» + oferta en edición con el texto del cliente; NO va al prompt. | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque verde denso con sol entre las hojas; arriba al centro, dos frascos de gotero Mentra cerrados flotando. Cartel con título grande crema dorado arriba «Recuperá tu silencio», lista con tildes abajo «60 días de garantía», «Hoy 2x1», «Envío gratis» y barra verde claro al pie «Link abajo», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

### EL VO — una sola lectura, corrida (sin «Corte.»)

```
Los calmantes más potentes de la naturaleza para el zumbido en el oído existen en un puñado de plantas… pero seguramente no te están llegando al oído.

Vos lo conocés: la tele encendida para poder dormirte, las charlas donde asentís sin haber entendido nada, ese pitido que aparece justo cuando todo se queda en silencio.

No es la edad: son los primeros síntomas de un nervio auditivo que se inflama por falta de riego. Y si no le llega lo que necesita, te sigue robando el sueño, la concentración y las conversaciones.

Por eso Mentra combina esos calmantes —ginkgo, melisa y vitaminas, 7 activos— en un gotero sublingual: van debajo de la lengua, directo a la sangre, para devolverle riego a la zona y ayudar a que el zumbido se calme. No promete eliminarlo: ayuda a reducirlo.

Son los mismos activos que miles ya usan para calmar su zumbido: más de 5.000 personas ya lo usan para bajarlo.

15 gotas a la mañana y 15 a la noche. Hoy 2x1 con envío gratis y 60 días de garantía. Conseguí el tuyo antes de que se agote. Link abajo.
```

---

## R69 · c2 · 2 · de f2 — "Confesión: te mentí" (giro de oferta)

Referencia **f2** · faceless, VO corrida. · **39 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f2.jpg`_ — f2 @ 5 s · VO sobre b-roll con carteles tipo chat (caja blanca + emoji).

### CLIPS MUDOS A GENERAR · 39 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el frasco sobre la mesa (POV)** · [HOOK] — **VIDEO** · ref 0,0-5,1 s · estilo ref: POV mano, sobre de Tinicalm, mesa de madera. Cartel «LO SIENTO, LES MENTÍ…🥺» en edición. | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene y muestra un frasco de gotero Mentra cerrado sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. · **Veo:** Static camera. The hand turns the Mentra dropper bottle slowly toward the lens. No dialogue. |
| **02 · el dolor de cabeza en la oficina** · [HOOK + DOLOR] — **VIDEO** · ref 5,1-6,8 s · estilo ref: filmado por otro, hombre 50, trabajando en la compu, cerebro con brillo rojo | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, camisa blanca, sentado frente a la computadora de su oficina, luz cálida de día, se agarra la cabeza con dolor; brillo rojo sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He grips his head and winces. No dialogue. |
| **03 · despierta alegre** · [HOOK + DOLOR] — **VIDEO** · ref 6,8-9,0 s · estilo ref: filmado por otro, el mismo hombre 50, se despierta alegre y estira los brazos, cerebro con brillo verde (✅ Apagan el Pitido en edición) | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 50 años, camisa blanca, sentado en su cama con luz de mañana, se estira con los brazos arriba, alegre; brillo verde suave sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He stretches his arms up and smiles, rested. No dialogue. |
| **04 · el canal de la señal mientras duerme (3D médico)** · [HOOK + DOLOR] — **VIDEO** · ref 9,0-11,9 s · estilo ref: 3D médico, perfil de hombre 50 durmiendo con parche detrás de la oreja, dormitorio oscuro, canal de señal cuello-cerebro en amarillo y verde (acá sin parche, dormitorio con luz suave de tarde) | **Nanobanana:** Render 3D realista vertical 9:16, plano medio, de un hombre de 50 años dormido de perfil en un dormitorio con luz suave de tarde; un canal luminoso amarillo y verde sube por el cuello hasta el cerebro. Sin texto. · **Veo:** Slow push-in while the yellow and green light travels up the neck to the brain. No text, no dialogue. |
| **05 · la niebla mental (3D)** · [DOLOR 1/2] — **VIDEO** · ref 11,9-14,0 s · estilo ref: 3D médico, busto neutro con humo en la cabeza, fondo abstracto con destellos | **Nanobanana:** Render 3D realista vertical 9:16, primer plano de un busto humano neutro centrado, sin cara, con humo gris espeso dentro de la cabeza (niebla mental), fondo abstracto oscuro con destellos. Sin texto. · **Veo:** Slow push-in while the gray smoke swirls inside the head. No text, no dialogue. |
| **06 · se toca la oreja para escuchar** · [DOLOR 1/2] — **VIDEO** · ref 14,0-16,0 s · estilo ref: filmado por otro, hombre 60 mirando a cámara, tocándose la oreja, comedor | **Nanobanana:** ugc, iphone shot. Hombre argentino 60 años, pelo canoso, camisa celeste, sentado en el comedor de día con luz cálida, preocupado, se lleva la mano a la oreja para escuchar mejor. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He cups his hand behind his ear, leaning in. Mouth closed. No dialogue. |
| **07 · ausente en la mesa familiar** · [DOLOR 1/2] — **VIDEO** · ref 16,0-19,5 s · estilo ref: filmado por otro, el mismo hombre 60 con parche brindando con vino en cena familiar (acá sin parche; ✅ Dejar de estar Ausente en edición) | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 60 años, camisa celeste, sentado a la mesa familiar del comedor de día con luz cálida, brinda con una copa de vino, sonriente y presente. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He clinks glasses with the family and laughs. No dialogue. |
| **08 · la oreja con presión** · [DOLOR 2/2] — **VIDEO** · ref 19,5-22,0 s · estilo ref: filmado por otro, hombre 40 en la oficina sujetándose la oreja con dolor, oreja en rojo | **Nanobanana:** ugc, iphone shot. Hombre argentino 40 años, pelo oscuro, camisa gris, sentado en su oficina de día, luz fría, se sujeta la oreja con expresión de dolor; la oreja con brillo rojo. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He holds his ear and grimaces. No dialogue. |
| **09 · el final del día sin tensión** · [DOLOR 2/2] — **VIDEO** · ref 22,0-23,7 s · estilo ref: filmado por otro, el mismo hombre 40 relajado con ojos cerrados en su lugar de trabajo, cerebro con brillo verde (✅ Menos Agotado en edición) | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 40 años, camisa gris, recostado en la silla de su oficina de día con luz clara, ojos cerrados, relajado; brillo verde suave sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He leans back, closes his eyes and exhales, relaxed. No dialogue. |
| **10 · el que ya se había rendido** · [SEMILLA DE CONSECUENCIA] — **VIDEO** · ref 23,7-25,7 s · estilo ref: filmado por otro, hombre 60 en el sillón, tocándose la oreja y mirando pensativo a cámara | **Nanobanana:** ugc, iphone shot. Hombre argentino 62 años, pelo canoso, cárdigan marrón, sentado en el sillón del living de día con luz suave, se toca la oreja, pensativo y resignado. Plano medio de perfil. No mira a cámara. no text. · **Veo:** Static camera. He touches his ear and gazes thoughtfully. Mouth closed. No dialogue. |
| **11 · la zona detrás de la oreja** · [SEMILLA DE CONSECUENCIA] — **VIDEO** · ref 25,7-27,4 s · estilo ref: filmado por otro, primer plano de la oreja de un hombre 60 colocándose el parche, junto a la ventana (acá NO se aplica nada: sólo se toca la zona) | **Nanobanana:** ugc, iphone shot. Primer plano centrado de la oreja de un hombre argentino 62 años, canoso, junto a una ventana con luz suave de día; un dedo toca la zona detrás de la oreja. No mira a cámara. no text. · **Veo:** Static camera. A finger touches gently behind the ear and rests there. No dialogue. |
| **12 · toca la guitarra relajado** · [SEMILLA DE CONSECUENCIA] — **VIDEO** · ref 27,4-29,6 s · estilo ref: filmado por otro, hombre 60 tocando una guitarra acústica en la sala, cerebro con brillo verde | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 62 años, cárdigan marrón, toca una guitarra acústica sentado en el living de día con luz cálida, sereno; brillo verde suave sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He strums the guitar calmly, smiling. No dialogue. |
| **13 · el frasco entre las plantas (3D)** · [PRODUCTO 1/2] — **VIDEO** · ref 29,6-31,6 s · estilo ref: 3D médico/render, empaque y parches rodeados de plantas medicinales, fondo abstracto celeste (✅ Ingredientes Naturales en edición) | **Nanobanana:** Render 3D realista vertical 9:16, primer plano de un frasco de gotero Mentra cerrado rodeado de hojas de ginkgo y ramitas de melisa, sobre fondo abstracto celeste con destellos suaves. Nadie en cuadro. · **Veo:** Slow push-in while the leaves sway lightly around the bottle. No text, no dialogue. |
| **14 · el sistema nervioso (3D)** · [PRODUCTO 1/2] — **BANCO, no se genera** · ref 31,6-33,6 s · estilo ref: 3D médico, esqueleto y sistema nervioso con impulsos, fondo azul oscuro tecnológico, nervios en azul y rojo (acá sin parche en la nuca). 3D DIGITAL REPRESENTATION del banco (sistema nervioso / flujo hacia cuello y cerebro; buscar por contenido, `[sin usar]`). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 31,6-33,6 s · estilo ref: 3D médico, esqueleto y sistema nervioso con impulsos, fondo azul oscuro tecnológico, nervios en azul y rojo (acá sin parche en la nuca). 3D DIGITAL REPRESENTATION del banco (sistema nervioso / flujo hacia cuello y cerebro; buscar por contenido, `[sin usar]`). |
| **15 · «sin pastillas»: la mano llena de pastillas (POV)** · [PRODUCTO 2/2] — **VIDEO** · ref 33,6-35,3 s · estilo ref: POV mano, pastillas y suplementos, estantería de remedios. Cartel «Sin Pastillas» en edición. | **Nanobanana:** ugc, iphone shot. Primer plano de una mano abierta llena de pastillas y suplementos de varios colores, estantería de frascos de remedios desenfocada atrás, living de día. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand tilts slightly so the pills roll in the palm. No dialogue. |
| **16 · la pastilla se destruye en el estómago (3D)** · [PRODUCTO 2/2] — **VIDEO** · ref 35,3-37,0 s · estilo ref: 3D médico, sistema digestivo, estómago brillante procesando | **Nanobanana:** Render 3D médico vertical 9:16, primer plano del sistema digestivo sobre un cuerpo humano anatómico, el estómago brillante con una cápsula que se disuelve en ácido. Fondo oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the capsule dissolves inside the glowing stomach. No text, no dialogue. |
| **17 · «sin terapias de sonido»: el teléfono (POV)** · [PRODUCTO 2/2] — **VIDEO** · ref 37,0-39,0 s · estilo ref: POV manos con teléfono y app de terapia de sonido, dormitorio nocturno (acá: sillón de día) | **Nanobanana:** ugc, iphone shot. Primer plano de manos que sostienen un teléfono con una app de sonidos relajantes, vista desde arriba, sillón de living de día. Nadie en cuadro salvo las manos. no text. · **Veo:** Static camera. A thumb scrolls the sound-therapy app on the phone. No dialogue. |
| **18 · «sin audífonos»: selfie espejo con el audífono** · [PRODUCTO 2/2] — **VIDEO** · ref 39,0-42,5 s · estilo ref: selfie ESPEJO, hombre 50 colocándose un dispositivo auditivo, baño | **Nanobanana:** ugc, iphone selfie mirror shot. Hombre argentino 50 años, remera gris, de pie frente al espejo del baño, luz clara, frustrado, con el teléfono en la mano, se coloca un audífono. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He fits the hearing aid into his ear while looking at the mirror. No dialogue. |
| **19 · debajo de la lengua (3D sublingual)** · [PRODUCTO + PRUEBA SOCIAL] — **BANCO, no se genera** · ref 42,5-45,4 s · estilo ref: 3D médico, capa de la piel recibiendo nutrientes del parche, partículas luminosas → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA a la boca). | **DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 42,5-45,4 s · estilo ref: 3D médico, capa de la piel recibiendo nutrientes del parche, partículas luminosas → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA a la boca). |
| **20 · el frasco sobre la mesa de madera (POV)** · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO · ES EL MISMO CLIP QUE EL 01 (no se genera de nuevo)** · ref 45,4-50,4 s (5 s) · estilo ref: POV mano mostrando el sobre sobre mesa de madera. En la referencia es la MISMA toma del plano 1, sin el cartel (medido 01-10 con `diferencia_planos.py`): un clip, dos usos. | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene y muestra un frasco de gotero Mentra cerrado sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. · **Veo:** Static camera. The hand turns the Mentra dropper bottle slowly toward the lens. No dialogue. |
| **21 · celebra con su equipo** · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO** · ref 50,4-52,9 s · estilo ref: filmado por otro, hombre 60 con traje celebrando en un almacén rodeado de su equipo, sobres en la mano, mira a cámara | **Nanobanana:** ugc, iphone shot. Hombre argentino 60 años con traje, de pie en un depósito de día con luz clara, sonriente, celebra rodeado de su equipo con un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He raises the Mentra bottle while the team applauds. Mouth closed. No dialogue. |
| **22 · entrega un frasco a su equipo** · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO** · ref 52,9-55,6 s · estilo ref: filmado por otro, el mismo hombre 60 con traje entregando el empaque a una integrante del equipo, depósito | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 60 años con traje, de pie en el depósito de día con luz clara, entrega un frasco de gotero Mentra cerrado a una empleada joven que sonríe. Primer plano. Ninguno mira a cámara. · **Veo:** Static camera. He hands the Mentra bottle to her and she smiles. No dialogue. |
| **23 · reparte frascos entre los que celebran** · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO** · ref 55,6-58,3 s · estilo ref: filmado por otro, el mismo hombre 60 con traje repartiendo sobres a los trabajadores que celebran | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 60 años con traje, de pie en el depósito de día con luz clara, sonriente, reparte frascos de gotero Mentra cerrados a los trabajadores que celebran. Primer plano. Ninguno mira a cámara. · **Veo:** Static camera. He hands out the Mentra bottles and the workers cheer. No dialogue. |
| **24 · selfie del camionero** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 58,3-59,3 s · estilo ref: selfie, hombre 40 con chaleco reflectante en la cabina de un camión, mostrando el parche (acá el frasco) | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 40 años, barba corta, chaleco reflectante naranja, sentado en la cabina luminosa de un camión de día, sonríe y muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. |
| **25 · el médico muestra el frasco al paciente** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 59,3-60,7 s · estilo ref: filmado por otro, médico 40 con túnica médica mostrando sobre y parche a un paciente, consultorio | **Nanobanana:** ugc, iphone shot. Médico argentino 40 años con túnica verde, sentado ante su escritorio, luz fría de día, serio, muestra un frasco de gotero Mentra cerrado a un paciente sentado enfrente. Primer plano. Ninguno mira a cámara. · **Veo:** Static camera. He shows the Mentra bottle to the patient, who nods. No dialogue. |
| **26 · selfie de la mujer en casa** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 60,7-62,1 s · estilo ref: selfie, mujer 40 en la sala sonriendo, sobre y parche en la mano | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 40 años, pelo castaño suelto, remera blanca, de pie y sonriente en el living de día con luz cálida, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles and shows the Mentra bottle to the lens. Mouth closed. No dialogue. |
| **27 · selfie en el auto** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 62,1-63,3 s · estilo ref: selfie, mujer 50 dentro de un automóvil sonriendo y mostrando el parche (acá el frasco, auto estacionado en un garage) | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 50 años, pelo rubio, blusa celeste, sentada en un auto estacionado en un garage de día, luz clara, sonríe y muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. |
| **28 · señala la zona detrás de la oreja (selfie)** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 63,3-65,0 s · estilo ref: selfie, mujer 40 en la cocina señalando el parche detrás de la oreja, no mira a cámara (acá se señala la zona vacía) | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 40 años, pelo recogido, remera roja, de pie en su cocina de día, luz clara, se señala con el dedo detrás de la oreja, serena. Primer plano. No mira a cámara. no text. · **Veo:** Static camera. She taps the spot behind her ear and nods. No dialogue. |
| **29 · el frasco en la ventana del living (POV)** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 65,0-67,0 s · estilo ref: POV mano sosteniendo el sobre al aire libre, parque/jardín (acá: junto a la ventana, plantas en maceta) | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene un frasco de gotero Mentra cerrado junto a una ventana luminosa de living, plantas en maceta desenfocadas atrás. Nadie en cuadro salvo la mano. · **Veo:** Static camera. The hand holds the Mentra bottle steady in the window light. No dialogue. |
| **30 · concentrada con el cerebro en verde** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 67,0-69,1 s · estilo ref: filmado por otro, mujer 30 trabajando concentrada en la computadora, gráfica de cerebro en verde | **Nanobanana:** ugc, iphone shot. Mujer argentina 30 años, pelo castaño, buzo claro, sentada, trabaja concentrada frente a la computadora en su casa de día con luz cálida; brillo verde suave sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She types, focused and calm. No dialogue. |
| **31 · al volante, en calma** · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 69,1-71,5 s · estilo ref: filmado por otro, hombre 40 conduciendo un auto con cerebro en verde (acá: auto estacionado en un garage, sin calle) | **Nanobanana:** ugc, iphone shot. Hombre argentino 40 años, camisa azul, sentado al volante de un auto estacionado en un garage de día, luz clara, sonríe tranquilo; brillo verde suave sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He rests his hands on the wheel and smiles, calm. No dialogue. |
| **32 · feliz con la ventana abierta** · [OFERTA] — **VIDEO** · ref 71,5-72,9 s · estilo ref: filmado por otro, mujer 40 caminando feliz por la playa, cerebro verde (acá: living luminoso, sin playa) | **Nanobanana:** ugc, iphone shot. Mujer argentina 40 años, pelo suelto, vestido claro, de pie en su living luminoso de día, abre las cortinas feliz; brillo verde suave sobre su cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She opens the curtains and breathes in, smiling. No dialogue. |
| **33 · el cirujano muestra el frasco** · [OFERTA] — **VIDEO** · ref 72,9-74,7 s · estilo ref: filmado por otro, hombre 50 con cofia médica y ambo en un quirófano, mira a cámara, parche y sobre | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años con cofia y ambo verde, de pie en una sala de operaciones con luz fría, sonriente, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He shows the Mentra bottle to the lens. Mouth closed. No dialogue. |
| **34 · selfie entre plantas de interior** · [OFERTA] — **VIDEO** · ref 74,7-76,4 s · estilo ref: selfie, mujer 30 sonriendo en un jardín con flores (acá: living con plantas en maceta) | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 30 años, pelo castaño, camisa blanca, de pie y sonriente en un living luminoso de día entre plantas en maceta, sostiene un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. |
| **35 · tres frascos entre hojas (3D)** · [OFERTA] — **VIDEO** · ref 76,4-81,5 s (5 s) · estilo ref: 3D/render, tres sobres sobre musgo y piedras en un bosque (acá: tres frascos sobre una mesa de madera con hojas de ginkgo y melisa) | **Nanobanana:** Render 3D realista vertical 9:16, primer plano de tres frascos de gotero Mentra cerrados sobre una mesa de madera con hojas de ginkgo, melisa y piedras lisas, luz cálida de ventana. Nadie en cuadro. · **Veo:** Slow push-in while soft light slides across the three bottles. No text, no dialogue. |
| **36 · destello en la zona del oído (3D)** · [OFERTA] — **VIDEO** · ref 81,5-84,5 s · estilo ref: 3D médico, cabeza transparente con parche detrás de la oreja y destello, fondo degradado amarillo/naranja (acá sin parche: el destello nace en la zona del oído) | **Nanobanana:** Render 3D transparente vertical 9:16, primer plano de una cabeza humana centrada de perfil con un destello luminoso suave detrás del oído, fondo degradado amarillo y naranja. Sin texto. · **Veo:** Slow push-in while the glow pulses gently behind the ear. No text, no dialogue. |
| **37 · la abuela con sus nietos** · [OFERTA] — **VIDEO** · ref 84,5-86,4 s · estilo ref: filmado por otro, mujer 60 conversando con sus nietos en el sillón | **Nanobanana:** ugc, iphone shot. Mujer argentina 60 años, canosa, cárdigan beige, sentada y sonriente en el sillón del living de día con luz cálida, manos sobre las piernas, conversa con sus dos nietos. Plano medio. Ninguno mira a cámara. no text. · **Veo:** Static camera. She chats with her grandchildren, laughing warmly. No dialogue. |
| **38 · juega con su perro** · [OFERTA] — **VIDEO** · ref 86,4-89,5 s · estilo ref: filmado por otro, hombre 40 lanzando la pelota a su perro en el parque (acá: living amplio, sin parche) | **Nanobanana:** ugc, iphone shot. Hombre argentino 40 años, remera azul, de pie en el living de día con luz cálida, alegre, lanza una pelota de tenis a su perro labrador. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He throws the ball and the dog runs after it, happy. No dialogue. |
| **39 · placa final con el producto (endcard)** · [OFERTA] — **IMAGEN fija** · ref 89,5-95,0 s (5,5 s) · estilo ref: endcard, placa final con el producto, características y llamados a la acción sobre fondo de bosque de pinos (acá: mesa de madera junto a la ventana). El texto quemado de la ref («Recupera tu silencio… ✅ Garantía… ✅ Envío gratis… Pídelo en…») se arma en edición con la oferta del cliente; NO va al prompt. | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque frondoso con musgo y sol entre las ramas; al centro, dos frascos de gotero Mentra cerrados de pie sobre el musgo. Cartel con título grande dorado brillante arriba «Recuperá tu silencio», lista con tildes verdes abajo «60 días de garantía», «Hoy 2x1», «Envío gratis» y al pie «Link abajo», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

### EL VO — una sola lectura, corrida (sin «Corte.»)

```
Le debo una disculpa a cada persona que probó Mentra para el zumbido en el oído. ¿Por qué? Porque les mentí en una cosa. Ya te la cuento.

Es verdad que ayuda a calmar ese pitido para que vuelvas a escuchar tus noches en silencio. Es verdad que despeja la niebla mental para que dejes de perder el hilo de las charlas. Es verdad que baja esa presión en el oído para llegar al final del día sin esa tensión que agota.

Y es verdad que funciona en gente que creía que era 'solo la edad' y ya se había rendido. Todo eso es cierto.

Porque son 7 activos naturales que van directo por debajo de la lengua a la sangre —no pastillas que se destruyen en el estómago, ni terapias que solo tapan el ruido, ni audífonos carísimos que lo disimulan. No promete eliminarlo: ayuda a reducirlo.

Pero acá está mi mentira: te dije que no ibas a encontrar mejor oferta… y no era verdad. Más de 5.000 personas ya lo usan para bajarlo.

Porque hoy va 2x1 con envío gratis y 60 días de garantía. Si llevabas tiempo pensándolo, no esperes: conseguí el tuyo antes de que se agote. Link abajo.
```

---

## R69 · c3 · 3 · de f3 — Timeline 8 semanas (plantas circulatorias · PIP + placas)

Referencia **f3** · clip de 8 s. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f3.jpg`_ — f3 @ 10 s · médica en PIP redondo abajo-izquierda sobre fondos que cambian.

### PROMPT DE IMAGEN (Nanobanana) — MEDICAPIP

```
ugc, iphone shot. Médica argentina 50 años, pelo castaño oscuro recogido, bata blanca, de pie sobre fondo verde liso. Plano medio a la altura de los ojos. Mira a cámara, cálida. no text.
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
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Esto le pasa a tu zumbido en el oído cuando le das, cada día, las plantas que trabajan la circulación. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Semana uno: nada visible todavía, el pitido sigue de noche. **Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈9,2 s · DOLOR 2/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Pero por dentro algo cambia: el ginkgo empieza a mover años de mala circulación en la zona del nervio, y el oído recibe su primer riego real en mucho tiempo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · SEMILLA DE CONSECUENCIA 1/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Semana cuatro: ahí lo notás. Te das cuenta de que llevás un rato sin pensar en el pitido. **Es algo que casi nadie te explica. Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · SEMILLA DE CONSECUENCIA 2/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Más calma, menos presión, esa sensación pesada en la cabeza más liviana, y la tensión del final del día bajando. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,6 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Todo eso lo trabaja Mentra: un gotero sublingual con 7 activos que ayudan al riego y a calmar el nervio, entrando directo a la sangre. **Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 2/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Semana ocho: noches enteras sin pelear con el pitido; apagás la tele y te dormís sin ruido de fondo. **Eso es lo que quiero que entiendas. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Y esa cabeza liviana todo el día vuelve por primera vez en años. Más de 5.000 personas ya lo usan para bajarlo. **Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Tomalo cada día: 15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo. **Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 21

| plano | prompts |
|---|---|
| **c3-ACT0** · semana uno: el pitido sigue · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, pelo entrecano, buzo azul marino, recostado en el sillón del living de día, detrás una ventana, se aprieta la oreja cansado. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él se aprieta la oreja y cierra los ojos, cansado. No habla. Sin voz. · _f3: el hombre en la cama de NOCHE → sillón de DÍA (la noche se cuenta). Fondo del PIP sobre «el pitido sigue de noche»._ |
| **c3-ACT1** · semana cuatro: un rato sin pensar en el pitido · ACTING · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** ugc, iphone shot. El mismo hombre de c3-ACT0, sentado a la mesa de la cocina de día con un mate, lee el diario tranquilo y relajado, detrás una ventana luminosa. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él da vuelta la página y toma un sorbo de mate, relajado. No habla. Sin voz. · _Sobre «Semana cuatro: ahí lo notás»._ |
| **c3-ACT2** · semana ocho: apaga la tele y descansa · ACTING · entra en [PRODUCTO 2/2] | **Nanobanana:** ugc, iphone shot. El mismo hombre de c3-ACT0, sentado en el sillón del living de día, apaga la tele con el control remoto y se acomoda en silencio, sereno. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él apaga la tele con el control, lo deja y apoya la cabeza en el respaldo, sereno. No habla. Sin voz. · _Sobre «apagás la tele y te dormís sin ruido de fondo» — DE DÍA (la noche se cuenta)._ |
| **c3-P01-OIDO-ONDAS** · oído interno con ondas sonoras en rojo (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D realista vertical 9:16 del oído interno visto en corte, con ondas sonoras que vibran en rojo hacia la cóclea, fondo oscuro. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red sound waves vibrate through the inner ear. No text, no dialogue. · _f3 plano 1: ref 0,0-6,1 s · pantalla completa detrás del PIP · VIDEO (3D médico). En la ref la presentadora sostiene el paquete: acá el PIP de la médica queda como está._ |
| **c3-P02-PERFIL-OIDO-CEREBRO** · perfil transparente: oído y cerebro con ondas (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D vertical 9:16 de una cabeza humana transparente de perfil con el oído interno y el cerebro resaltados en amarillo y naranja, ondas luminosas, fondo amarillo y marrón. Sin texto. · **Veo:** Slow push-in while the yellow and orange waves travel from the ear to the brain. No text, no dialogue. · _f3 plano 2: ref 6,1-9,4 s · pantalla completa detrás del PIP · VIDEO. Placa «SEMANA 1» en edición (no va al prompt)._ |
| **c3-P04-GINKGO-MANO** · mano con hojas de ginkgo (POV) · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene hojas frescas de ginkgo junto a una ventana luminosa de living de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand turns the ginkgo leaves slowly in the light. No dialogue. · _f3 plano 4: ref 13,9-17,2 s · pantalla completa detrás del PIP · VIDEO (POV mano). El parque pasa a interior con ventana._ |
| **c3-P05-ARTERIA** · arteria que se descongestiona (3D) · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION de la vista interna de un vaso sanguíneo con placas e inflamación que dejan fluir los glóbulos rojos (buscar por contenido en el índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f3 plano 5: ref 17,2-23,5 s (6,3 s) · pantalla completa detrás del PIP · DEL BANCO. Sobre «el ginkgo empieza a mover años de mala circulación»._ |
| **c3-P06-MELISA-MANO** · mano con una ramita de melisa (POV) · ACTING · entra en [DOLOR 2/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene una ramita de melisa con florcitas blancas junto a una ventana de living de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand holds the lemon balm sprig and turns it slightly. No dialogue. · _f3 plano 6: ref 23,5-25,0 s · pantalla completa detrás del PIP · VIDEO (POV mano). La planta de flores violetas del campo pasa a melisa (activo de Mentra), en interior._ |
| **c3-P07-RAMIFICACION** · ramificación vascular que reactiva el flujo (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION de la ramificación de arterias que reactivan el flujo hacia el tejido auditivo, flujo en rojo y amarillo (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f3 plano 7: ref 25,0-29,3 s · pantalla completa detrás del PIP · DEL BANCO._ |
| **c3-P08-VASO-CILIADAS** · el vaso lleva sangre oxigenada al nervio auditivo (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION de un vaso transparente que lleva sangre oxigenada hasta el nervio auditivo, flujo de sangre resaltado (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f3 plano 8: ref 29,3-34,3 s (5 s) · pantalla completa detrás del PIP · DEL BANCO. La ref muestra células ciliadas: no se usan, vale el nervio auditivo._ |
| **c3-P10-PIXAR-SILLON** · hombre mayor sereno, cerebro en verde (3D pixar) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** 3D pixar. Hombre animado de 60 años, pelo canoso, sentado y sonriendo tranquilo en un sillón de living de día; cerebro y nervios iluminados en verde. Plano medio. Sin texto. · **Veo:** Slow push-in while the green light glows steadily over his brain and he smiles. No text, no dialogue. · _f3 plano 10: ref 37,8-40,3 s · pantalla completa detrás del PIP · VIDEO (3D pixar con cerebro resaltado en verde; la máquina leyó «3D pixar», Leandro confirma el estilo)._ |
| **c3-P11-PIXAR-AUTO** · hombre sonriente al volante, cerebro en verde (3D pixar) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** 3D pixar. Hombre animado de 40 años, sonriente al volante de un auto estacionado en un garage de día; el cerebro iluminado en verde. Plano medio. Sin texto. · **Veo:** Slow push-in while the green glow pulses calmly over his brain. No text, no dialogue. · _f3 plano 11: ref 40,3-43,1 s · pantalla completa detrás del PIP · VIDEO (3D pixar). Auto estacionado, sin calle ni parche en el cuello._ |
| **c3-P12-CEREBRO-COLUMNA** · cerebro y columna con ondas de luz azul y verde (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION de cerebro y columna vertebral que emiten ondas de luz azul y verde, fondo oscuro (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f3 plano 12: ref 43,1-46,0 s · pantalla completa detrás del PIP · DEL BANCO._ |
| **c3-P14-OIDO-VERDE** · el oído recibe flujo verde tranquilizante (3D) · 3D DIGITAL · entra en [PRODUCTO 1/2] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION de un oído humano que recibe un flujo de energía verde por el canal auditivo (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f3 plano 14: ref 51,1-54,3 s · pantalla completa detrás del PIP · DEL BANCO. Placa «SEMANA 8» en edición._ |
| **c3-P15-PIXAR-JARDIN** · mujer mayor disfruta su té, cerebro en verde (3D pixar) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** 3D pixar. Mujer animada de 60 años, pelo blanco, toma un té sonriente junto a la ventana soleada de su living; cerebro y columna iluminados en verde. Plano medio. Sin texto. · **Veo:** Slow push-in while the green light glows over her brain and she sips her tea. No text, no dialogue. · _f3 plano 15: ref 54,3-57,7 s · pantalla completa detrás del PIP · VIDEO (3D pixar). El jardín soleado pasa a living con ventana._ |
| **c3-P16-HEMISFERIOS** · dos hemisferios: inflamado en rojo, sano en verde (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D médico vertical 9:16, pantalla dividida sobre fondo oscuro: a la izquierda un hemisferio cerebral inflamado en rojo, a la derecha el hemisferio sano en verde. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red hemisphere throbs and the green one glows steady. No text, no dialogue. · _f3 plano 16: ref 57,7-61,9 s (4,2 s) · pantalla completa detrás del PIP · VIDEO (3D médico, pantalla dividida)._ |
| **c3-P17-PIXAR-COCINA** · mujer en la cocina con energía verde al cerebro (3D pixar) · 3D DIGITAL · entra en [PRUEBA SOCIAL] | **Nanobanana:** 3D pixar. Mujer animada de 50 años, sonriente en su cocina de día; una energía verde fluye hacia su cerebro. Plano medio. Sin texto. · **Veo:** Slow push-in while the green energy flows into her brain and she smiles. No text, no dialogue. · _f3 plano 17: ref 61,9-64,4 s · pantalla completa detrás del PIP · VIDEO (3D pixar)._ |
| **c3-P18-FRASCO-MANO** · mano con el frasco de gotero Mentra (POV) · PRODUCT · entra en [PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene un frasco de gotero Mentra cerrado frente a una ventana luminosa de living, plantas desenfocadas atrás. Nadie más en cuadro. · **Veo:** Static camera. The hand holds the Mentra dropper bottle steady in the light. No dialogue. · _f3 plano 18: ref 64,4-67,6 s · pantalla completa detrás del PIP · VIDEO (POV mano). El paquete Tinicalm frente al paisaje pasa a frasco Mentra en interior._ |
| **c3-P19-PIXAR-AZUL** · hombre con la luz constante hacia el cerebro (3D pixar) · 3D DIGITAL · entra en [PRUEBA SOCIAL] | **Nanobanana:** 3D pixar. Hombre animado de 30 años, sonriente sobre fondo azul liso; una línea de luz constante conecta su cuello con el cerebro. Plano medio. Sin texto. · **Veo:** Slow push-in while the light flows steadily from his neck to his brain. No text, no dialogue. · _f3 plano 19: ref 67,6-73,7 s (6,1 s) · pantalla completa detrás del PIP · VIDEO (3D pixar). En la ref lleva un parche en el cuello: acá NO, sólo la línea de luz._ |
| **c3-P20-FRASCO-MESA** · manos con el frasco sobre la mesa de madera · PRODUCT · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. Primer plano de manos que manipulan un frasco de gotero Mentra cerrado sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. · **Veo:** Static camera. The hands turn the Mentra dropper bottle on the wooden table. No dialogue. · _f3 plano 20: ref 73,7-76,8 s · pantalla completa detrás del PIP · VIDEO (POV mano)._ |
| **c3-P21-TRES-FRASCOS** · tres frascos sobre la mesa con hojas (producto) · PRODUCT · entra en [OFERTA] | **Nanobanana:** Close-up de tres frascos de gotero Mentra cerrados sobre una mesa de madera con hojas de ginkgo, melisa y piedras lisas, luz cálida de ventana, living de día. · **Veo:** Static camera. Soft light slides across the three bottles. No dialogue. · _f3 plano 21: ref 76,8-79,0 s · pantalla completa · VIDEO (producto, último plano). Naturaleza con rocas pasa a mesa de madera._ |

---

## R69 · c4 · 4 · de f4 — Testimonio corto emotivo (avatar 1ª persona)

Referencia **f4** · clip de 8 s. · **5 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f4.jpg`_ — f4 @ 8 s · la mujer en selfie (4,3-13,6 s); el cold-open del hombre no va.

### PROMPT DE IMAGEN (Nanobanana) — VENTANA

```
ugc, iphone selfie shot. Mujer argentina 58 años, pelo gris corto, cárdigan celeste, sentada junto a la ventana de su casa de día, jardín detrás. Primer plano a la altura de los ojos. Mira a cámara, emocionada. no text.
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
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "No pierdas la esperanza. Mi pitido en el oído parecía no tener fin. Me sentía frustrada y triste. **Esto lo tendría que saber todo el mundo. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,5 s · DOLOR + SEMILLA DE CONSECUENCIA**
```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "Convivía con ese ruido todo el día y ya no sabía qué hacer. Estaba a punto de resignarme, como cuando te dicen que te acostumbres. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈9,0 s · PRODUCTO · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "Hasta que empecé con Mentra: unas gotas debajo de la lengua, 15 a la mañana y 15 a la noche, que van directo a la sangre para trabajar el riego del oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "De a poco ese zumbido me empezó a pesar menos. Y no soy la única: más de 5.000 personas ya lo usan para bajarlo. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · OFERTA · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "Si estás como estaba yo, no te resignes: hoy va 2x1 con envío gratis y 60 días de garantía. Probalo. **Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 2

| plano | prompts |
|---|---|
| **c4-P01-DOCTOR-BANDEJA** · el doctor destapa la bandeja metálica · ACTING · entra en [HOOK + DOLOR] | **Nanobanana:** ugc, iphone shot. Doctor argentino 60 años, anteojos, bata blanca, de pie, sonríe en su consultorio de día con luz clara frente a una bandeja metálica cubierta con una tela, la mano lista para destaparla. Plano medio. Mira a cámara. · **Veo:** Static camera. He smiles, lifts the cloth off the tray and reveals a Mentra dropper bottle. Mouth closed. No dialogue. · _f4 plano 1: ref 0,0-4,3 s · pantalla completa · VIDEO (filmado por otro, mira a cámara, sin hablar). En nuestra versión destapa y aparece el frasco de gotero Mentra (el paquete del competidor no pasa). Cartel del hook encima, en edición (texto del cliente verbatim, no va al prompt). Antes del selfie de c4; la lámina «EAR ANATOMY» sigue afuera._ |
| **c4-P03-ENDCARD** · placa final con el frasco (endcard) · PRODUCT · entra en [OFERTA] | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque verde desenfocado y luminoso; al centro, frasco de gotero Mentra cerrado flotando con sombra leve. Cartel con título grande dorado en relieve arriba «Recuperá tu silencio», botón «Probalo» y lista con tildes blancas abajo «60 días de garantía», «Hoy 2x1», «Envío gratis», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _⚠ 01-10 regla del endcard (medido con `endcard_referencia.py`): placa de DISEÑO GRÁFICO con los textos ADENTRO; lo que sigue sobre «texto en edición» queda superado.f4 plano 3: ref 13,7-25,8 s (12 s) · pantalla completa · IMAGEN fija (endcard; en la ref, empaque y parche sobre musgo en el bosque con textos y botón → acá mesa de madera). Texto «Recupera tu silencio» + oferta en edición con el texto del cliente._ |

---

## R69 · c5 · 5 · de f5 — Bruxismo / mandíbula (autoridad animada en la esquina)

Referencia **f5** · clip de 8 s. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f5.jpg`_ — f5 @ 20 s · doctor 3D Pixar en PIP abajo-izquierda.

### PROMPT DE IMAGEN (Nanobanana) — DOCTORPIXAR

```
3D pixar. Doctor animado de 55 años, pelo canoso corto, bata azul médica, estetoscopio al cuello, de pie sobre fondo verde liso. Plano medio a la altura del pecho. Mira a cámara. no text.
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
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "El zumbido constante en el oído muchas veces no empieza en el oído: empieza en tu mandíbula. **Esto lo tendría que saber todo el mundo. De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "La mayoría culpa a los oídos y toma pastillas esperando un milagro. Pero si te pasás el día apretando los dientes por el estrés **Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "bruxismo, esa tensión termina afectando la zona del nervio auditivo, que pasa justo al lado de la mandíbula. **Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,7 s · SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Esa tensión y la falta de oxígeno en la zona es lo que alimenta el pitido. Y tapar el ruido de fondo no relaja ese nervio: por eso seguís igual. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · PRODUCTO 1/2**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Por eso Mentra va a la zona por otra vía: un gotero sublingual con 7 activos, a diferencia de las cápsulas que se destruyen en el estómago," Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,6 s · PRODUCTO 2/2**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "que ayudan a relajar esa tensión y a mejorar el riego del oído. No promete eliminarlo: ayuda a reducirlo. **Es una de esas cosas que conviene saber.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Imaginate despertar a la mañana con el ruido mucho más bajo. Más de 5.000 personas ya lo usan para bajarlo. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 1/2**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "15 gotas a la mañana y 15 a la noche. Con 60 días de garantía: si el zumbido no baja, te devolvemos cada peso. **Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 2/2**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Y hoy va 2x1 con envío gratis. Tocá el botón de abajo. **Y te lo digo con conocimiento de causa. Es algo que casi nadie te explica. Así nomás.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 20

| plano | prompts |
|---|---|
| **c5-ACT0** · aprieta los dientes frente a la compu · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño lacio a los hombros, camisa blanca, sentada frente a la computadora de día, detrás una biblioteca, aprieta la mandíbula tensa. Primer plano. No mira a cámara. no text. · **Veo:** Cámara fija. Ella aprieta la mandíbula y se la frota con dos dedos, tensa. No habla. Sin voz. · _f5: la mujer tocándose el cuello/mandíbula. Fondo del PIP sobre «apretando los dientes por el estrés»._ |
| **c5-ACT1** · se despierta descansada · ACTING · entra en [PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. La misma mujer de c5-ACT0, con pijama celeste, sentada en su cama a la mañana, luz de sol por la ventana, se estira sonriente y descansada. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Ella se estira con los brazos arriba y sonríe, descansada. No habla. Sin voz. · _Sobre «Imaginate despertar a la mañana con el ruido mucho más bajo». Mañana, de día._ |
| **c5-RX** · radiografía mandíbula-oído · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** Primer plano. Render 3D médico vertical 9:16 de un cráneo de perfil tipo radiografía azul, con la articulación de la mandíbula y el oído resaltados en rojo, unidos por un nervio brillante. Fondo oscuro liso. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red jaw joint pulses and the glow travels along the nerve to the ear. No text, no dialogue. · _f5: la radiografía de cráneo con la zona roja. Sobre «la zona del nervio auditivo, que pasa justo al lado de la mandíbula»._ |
| **c5-P01-CRANEO-ONDAS** · cráneo con ondas sonoras naranjas saliendo del oído (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D médico vertical 9:16 de un cráneo y cerebro de perfil con ondas sonoras concéntricas naranjas que salen del oído, fondo rojo liso. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the orange sound waves radiate out of the ear. No text, no dialogue. · _f5 plano 1: ref 0,0-1,5 s · pantalla completa · VIDEO (3D médico, fondo rojo). El plano 2 de la ref es el doctor 3D a pantalla completa (señala detrás de su oreja y sostiene la caja): ese plano es el presentador de c5 en grande, no un b-roll (en edición el PIP crece a full en 1,5-3,0 s, sin parche ni caja)._ |
| **c5-P03-OIDO-ONDAS-ROJAS** · el oído interno recibe ondas rojas (3D) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION del oído interno que recibe ondas de sonido rojas, fondo azul oscuro (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f5 plano 3: ref 3,0-5,2 s · pantalla completa detrás del PIP · DEL BANCO._ |
| **c5-P04-PASTILLAS-BASURA** · mano tira frascos de pastillas al tacho (POV) · ACTING · entra en [DOLOR 1/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que tira frascos de medicamentos a un tacho de basura, cocina de día con luz de ventana. Nadie más en cuadro. no text. · **Veo:** Static camera. The hand drops the pill bottles into the trash bin. No dialogue. · _f5 plano 4: ref 5,2-7,4 s · pantalla completa detrás del PIP · VIDEO (POV mano). Sobre «toma pastillas esperando un milagro»._ |
| **c5-P07-NERVIO-MANDIBULA** · el nervio auditivo une mandíbula y cóclea (3D) · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION del nervio auditivo que conecta la zona de la mandíbula con la cóclea, impulsos de tensión en amarillo luminoso, fondo azul oscuro (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f5 plano 7: ref 13,0-17,4 s (4,4 s) · pantalla completa detrás del PIP · DEL BANCO. El plano 6 de la ref (cráneo con la mandíbula en rojo y amarillo) es c5-RX._ |
| **c5-P08-NERVIO-INFLAMADO** · el nervio auditivo inflamado en rojo (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION del acercamiento al nervio auditivo inflamado en rojo intenso cerca del oído interno (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f5 plano 8: ref 17,4-22,4 s (5 s) · pantalla completa detrás del PIP · DEL BANCO._ |
| **c5-P09-HOMBRE-CELULAR** · hombre desvelado mirando el celular · ACTING · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, pelo corto, remera gris, sentado en el borde de la cama de día, luz tenue con las cortinas a medio cerrar, mira el celular cansado. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He scrolls on his phone and rubs his eyes, tired. No dialogue. · _f5 plano 9: ref 22,4-24,8 s · pantalla completa detrás del PIP · VIDEO (filmado por otro). La noche desvelado pasa a día (la noche se cuenta)._ |
| **c5-P10-SELFIE-MUJER-ESPIA** · selfie de mujer con el frasco · SELFIE · entra en [PRODUCTO 1/2] | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 45 años, pelo castaño, camisa celeste, de pie y sonriente en su habitación de día con luz cálida, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. She smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. · _f5 plano 10: ref 24,8-25,8 s · pantalla completa detrás del PIP · VIDEO (selfie). En la ref muestra el parche y el sobre: acá sólo el frasco, desde que la voz nombra Mentra._ |
| **c5-P11-SELFIE-MUJER-SALA** · la misma mujer con el frasco en el living · SELFIE · entra en [PRODUCTO 1/2] | **Nanobanana:** Sobre «c5-P10»: misma mujer, ahora de pie en el living de su casa de día con luz clara entre plantas en maceta, frasco de gotero Mentra cerrado junto a la cara. Mira a cámara, boca cerrada. · **Veo:** Static camera. She holds the Mentra bottle up and smiles. Mouth closed. No dialogue. · _f5 plano 11: ref 25,8-29,2 s · pantalla completa detrás del PIP · VIDEO (selfie). El jardín con flores pasa a living con plantas._ |
| **c5-P12-ESTOMAGO-CAPSULAS** · las cápsulas se destruyen en el estómago (3D) · 3D DIGITAL · entra en [PRODUCTO 1/2] | **Nanobanana:** Render 3D médico vertical 9:16 del sistema digestivo con el estómago brillante y una cápsula oral que se disuelve en ácido, fondo de órganos internos. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the capsule dissolves in the stomach acid. No text, no dialogue. · _f5 plano 12: ref 29,2-31,8 s · pantalla completa detrás del PIP · VIDEO (3D médico). Sobre «a diferencia de las cápsulas que se destruyen en el estómago»._ |
| **c5-P13-SUBLINGUAL** · gotas bajo la lengua (3D sublingual) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** BANCO (sin prompt): 3D sublingual de `sublingual/`, p. ej. the_drops_absorb_und_1783638239184.mp4. · **Veo:** — **IMAGEN fija**, no se anima · _f5 plano 13: ref 31,8-36,2 s (4,4 s) · pantalla completa detrás del PIP · DEL BANCO. En la ref una mujer 40 con remera roja se aplica el parche detrás de la oreja: acá corte al 3D sublingual._ |
| **c5-P14-ABSORCION-CABEZA** · absorción continua de nutrientes en la cabeza (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION de una cabeza transparente de perfil con cápsulas de ingredientes y flujo de luz multicolor que llega al cerebro, absorción continua desde la sangre (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f5 plano 14: ref 36,2-43,0 s (6,8 s) · pantalla completa detrás del PIP · DEL BANCO. La ref lo origina en el parche: acá, en la sangre._ |
| **c5-P15-NERVIO-VERDE** · cerebro y nervio auditivo aliviándose en verde (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D médico vertical 9:16 de una cabeza transparente de perfil; el nervio auditivo y el cerebro se iluminan en verde neón, calmos. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in while the nerve and brain glow green and settle calmly. No text, no dialogue. · _f5 plano 15: ref 43,0-47,3 s (4,3 s) · pantalla completa detrás del PIP · VIDEO (3D médico, verde neón)._ |
| **c5-P16-HOMBRE-DESPIERTA** · hombre despierta y se estira feliz · ACTING · entra en [PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, pelo corto, pijama gris, sentado en su cama a la mañana con luz de sol por la ventana, se estira feliz con los brazos arriba. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. He stretches his arms up and smiles, rested. No dialogue. · _f5 plano 16: ref 47,3-49,8 s · pantalla completa detrás del PIP · VIDEO (filmado por otro). La ref es un HOMBRE 50; c5-ACT1 (mujer 50 despertando) queda por ahora, ver duda._ |
| **c5-P17-SELFIE-HOMBRE** · selfie de hombre con el frasco en la sala · SELFIE · entra en [PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 50 años, pelo corto, camisa blanca, sentado y sonriente en su sala de estar de día con luz cálida, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue. · _f5 plano 17: ref 49,8-52,6 s · pantalla completa detrás del PIP · VIDEO (selfie). En la ref muestra la caja de Tinicalm._ |
| **c5-P18-MUJER-CAFE** · mujer disfruta un café tranquila · ACTING · entra en [PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo corto, cárdigan claro, sentada, toma un café tranquila en la mesa de su living de día, luz suave de ventana. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She sips her coffee and sighs contentedly. No dialogue. · _f5 plano 18: ref 52,6-54,8 s · pantalla completa detrás del PIP · VIDEO (filmado por otro). El jardín exterior pasa a living con ventana._ |
| **c5-P19-FRASCO-GARANTIA** · el frasco flotando sobre fondo beige · PRODUCT · entra en [OFERTA 1/2] | **Nanobanana:** Render 3D de un frasco de gotero Mentra cerrado flotando sobre un fondo beige claro y liso, con espacio libre alrededor. Nadie en cuadro. · **Veo:** Slow push-in while the Mentra bottle floats and turns gently. No dialogue. · _f5 plano 19: ref 54,8-56,8 s · pantalla completa · VIDEO (producto animado). El sello «garantía de 30 días» de la ref va en edición como «60 días de garantía» del cliente; NO al prompt._ |
| **c5-P20-ENDCARD** · placa final con el frasco (endcard) · PRODUCT · entra en [OFERTA 2/2] | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque verde desenfocado con sol; al centro, dos frascos de gotero Mentra cerrados flotando. Cartel con título grande blanco con sombra negra arriba «Recuperá tu silencio», botón verde oscuro con borde amarillo «Tocá el botón de abajo» y lista con tildes verdes abajo «60 días de garantía», «Hoy 2x1», «Envío gratis», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _⚠ 01-10 regla del endcard (medido con `endcard_referencia.py`): placa de DISEÑO GRÁFICO con los textos ADENTRO; lo que sigue sobre «texto en edición» queda superado.f5 plano 20: ref 56,8-59,9 s · pantalla completa · IMAGEN fija (endcard; bosque → mesa de madera). Texto «Recupera tu silencio» + «Tocá el botón» + oferta del cliente en edición, no al prompt._ |

---

## R69 · c6 · 6 · de f6 — Timeline 30 días, activo por activo (presentador 2D en PIP + placas)

Referencia **f6** · clip de 8 s. · **10 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r68-r69/f6.jpg`_ — f6 @ 15 s · presentador ilustrado 2D en PIP chico sobre 3D.

### PROMPT DE IMAGEN (Nanobanana) — PRESENTADOR2D

```
Ilustración 2D plana. Médico dibujado de 50 años, trazo simple, pelo castaño corto, bata blanca, de pie sobre fondo verde liso. Plano medio a la altura del pecho. Mira a cámara, sonriente. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 10 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Presentador2D | HOOK | **≈8,5 s** habla · 113 fonemas |
| 2 | Presentador2D | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Presentador2D | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | Presentador2D | SEMILLA DE CONSECUENCIA 1/2 | **≈8,5 s** habla · 113 fonemas |
| 5 | Presentador2D | SEMILLA DE CONSECUENCIA 2/2 | **≈8,4 s** habla · 112 fonemas |
| 6 | Presentador2D | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | Presentador2D | PRODUCTO 2/2 | **≈8,7 s** habla · 116 fonemas |
| 8 | Presentador2D | PRODUCTO + PRUEBA SOCIAL | **≈8,6 s** habla · 114 fonemas |
| 9 | Presentador2D | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 10 | Presentador2D | OFERTA | **≈8,4 s** habla · 112 fonemas |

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

### B-ROLL A GENERAR · 27

| plano | prompts |
|---|---|
| **c6-ACT0** · se levanta con energía · ACTING · entra en [DOLOR 2/2] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, anteojos, remera gris, sentado en el borde de la cama, sol de mañana por la ventana, se pone de pie contento, con energía. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él se sienta en la cama, se estira y se pone de pie con energía. No habla. Sin voz. · _f6: hombre con anteojos en su casa. Sobre «y se levanta con más energía»._ |
| **c6-ACT1** · concentrado en el trabajo · ACTING · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** ugc, iphone shot. El mismo hombre de c6-ACT0, con camisa celeste, trabaja concentrado en la computadora de su escritorio de día, detrás una ventana y una planta. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él escribe en el teclado, concentrado y tranquilo. No habla. Sin voz. · _Sobre «se concentra mejor»._ |
| **c6-ACT2** · la cabeza liviana · ACTING · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. El mismo hombre de c6-ACT0, con la remera gris, sentado en el sillón del living de día junto a la ventana, cierra los ojos relajado y sonríe. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él respira hondo, relajado, y sonríe con los ojos cerrados. No habla. Sin voz. · _f6: el hombre durmiendo en el sofá → descanso de DÍA. Sobre «la cabeza se siente liviana y el ruido, cada vez más lejos»._ |
| **c6-P01-FABRICA** · obrero con el pitido en la fábrica (3D médico) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 40 años con casco y chaleco de seguridad en una fábrica interior de día, con gesto de dolor; oído y cerebro resaltados en rojo. Plano medio. Sin texto. · **Veo:** Slow push-in while the red glow pulses on his ear and brain. No text, no dialogue. · _f6 plano 1: ref 0,0-2,0 s · pantalla completa detrás del PIP · VIDEO (3D médico). Cartel «Cuando los pitidos te están robando el silencio !!» NO: el cartel es el texto del cliente, en edición._ |
| **c6-P02-CAMA-DOLOR** · hombre con dolor de cabeza y oído en la cama (3D médico) · 3D DIGITAL · entra en [HOOK] | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 40 años sentado en el borde de la cama de día con luz tenue de ventana, se toma la cabeza con dolor; cabeza y oído resaltados en rojo. Sin texto. · **Veo:** Slow push-in while the red glow pulses on his head and ear. No text, no dialogue. · _f6 plano 2: ref 2,0-3,7 s · pantalla completa detrás del PIP · VIDEO (3D médico). Dormitorio oscuro pasa a día._ |
| **c6-P03-SUBLINGUAL** · gotas bajo la lengua (3D sublingual) · 3D DIGITAL · entra en [DOLOR 1/2] | **Nanobanana:** BANCO (sin prompt): 3D sublingual de `sublingual/`, p. ej. the_drops_absorb_und_1783638239184.mp4. · **Veo:** — **IMAGEN fija**, no se anima · _f6 plano 3: ref 3,7-7,8 s (4,1 s) · pantalla completa detrás del PIP · DEL BANCO. En la ref un hombre 40 sin remera se coloca el parche detrás de la oreja sobre fondo azul liso (conexión al cerebro en blanco y rojo): acá corte al 3D sublingual._ |
| **c6-P04-NERVIO-ALIVIO** · perfil: el nervio auditivo se alivia en amarillo (3D) · 3D DIGITAL · entra en [DOLOR 1/2] | **Nanobanana:** Render 3D médico vertical 9:16 de un hombre de 40 años de perfil, close-up; el nervio auditivo y el cerebro se iluminan en amarillo, aliviándose. Fondo azul liso. Sin texto. · **Veo:** Slow push-in while the yellow glow settles over the auditory nerve. No text, no dialogue. · _f6 plano 4: ref 7,8-12,1 s (4,3 s) · pantalla completa detrás del PIP · VIDEO (3D médico, fondo azul liso)._ |
| **c6-P05-GINKGO** · mano con hojas de ginkgo (POV) · ACTING · entra en [DOLOR 2/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano de hombre que sostiene hojas frescas de ginkgo junto a una ventana luminosa de cocina de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand holds the ginkgo leaves and turns them slowly. No dialogue. · _f6 plano 5: ref 12,1-13,2 s · pantalla completa detrás del PIP · VIDEO (POV mano). Sobre «el ginkgo reactiva la circulación»._ |
| **c6-P06-VASO-CIRCULACION** · el vaso reactiva la circulación (3D) · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION del interior de un vaso sanguíneo que reactiva la circulación y reduce la inflamación, close-up (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f6 plano 6: ref 13,2-16,1 s · pantalla completa detrás del PIP · DEL BANCO._ |
| **c6-P07-OJOS-CERRADOS** · hombre con los ojos cerrados siente alivio (3D médico) · 3D DIGITAL · entra en [DOLOR 2/2] | **Nanobanana:** Render 3D médico vertical 9:16 de un hombre de 40 años con los ojos cerrados, aliviado, sobre fondo azul liso; el cerebro resaltado en azul claro. Plano medio. Sin texto. · **Veo:** Slow push-in while the light blue glow spreads calmly over his brain. No text, no dialogue. · _f6 plano 7: ref 16,1-18,7 s · pantalla completa detrás del PIP · VIDEO (3D médico). En la ref lleva el parche aplicado: acá NO._ |
| **c6-P08-SIESTA** · hombre duerme una siesta, cerebro en amarillo (3D médico) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 1/2] | **Nanobanana:** Render 3D médico vertical 9:16 de un hombre de 40 años durmiendo una siesta en la cama con luz suave de tarde; cerebro y tallo cerebral resaltados en amarillo. Plano medio. Sin texto. · **Veo:** Slow push-in while a soft yellow glow pulses calmly in his brain. No text, no dialogue. · _f6 plano 8: ref 18,7-21,2 s · pantalla completa detrás del PIP · VIDEO (3D médico). Dormitorio de noche pasa a siesta de día._ |
| **c6-P09-MELISA** · mano con una ramita de melisa (POV) · ACTING · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene una ramita de melisa con florcitas blancas junto a una ventana de cocina de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text. · **Veo:** Static camera. The hand holds the lemon balm sprig and turns it slightly. No dialogue. · _f6 plano 9: ref 21,2-23,3 s · pantalla completa detrás del PIP · VIDEO (POV mano). La flor de Vinca del campo pasa a melisa (activo de Mentra, y es la que nombra el guión en esa frase), en interior._ |
| **c6-P10-HAZ-VERDE** · el haz verde lleva oxígeno al oído interno (3D) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION de un haz verde que lleva oxígeno al oído interno y la cóclea, close-up (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f6 plano 10: ref 23,3-28,1 s (4,8 s) · pantalla completa detrás del PIP · DEL BANCO._ |
| **c6-P11-AUTO-VERDE** · hombre sonriente al volante, cerebro en verde (3D médico) · 3D DIGITAL · entra en [SEMILLA DE CONSECUENCIA 2/2] | **Nanobanana:** Render 3D realista vertical 9:16 de un hombre de 40 años sonriente al volante de un auto estacionado en un garage de día; el cerebro iluminado en verde. Plano medio. Sin texto. · **Veo:** Slow push-in while the green glow pulses calmly over his brain. No text, no dialogue. · _f6 plano 11: ref 28,1-30,1 s · pantalla completa detrás del PIP · VIDEO (3D médico). Camión/ruta pasa a auto estacionado en un garage._ |
| **c6-P12-VITAMINAS-MANO** · mano con cápsulas de vitaminas (POV) · ACTING · entra en [PRODUCTO 1/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano de hombre que sostiene cápsulas amarillas translúcidas de vitaminas, mesada de cocina de día con luz de ventana. Nadie más en cuadro. no text. · **Veo:** Static camera. The hand tilts so the capsules glint in the light. No dialogue. · _f6 plano 12: ref 30,1-31,8 s · pantalla completa detrás del PIP · VIDEO (POV mano). La espinaca de la plantación NO es un activo nuestro → vitaminas (B6, B12, D3)._ |
| **c6-P13-NERVIO-DIVIDIDO** · nervio sobreexcitado en rojo contra nervio calmo en verde (3D) · 3D DIGITAL · entra en [PRODUCTO 1/2] | **Nanobanana:** Render 3D médico vertical 9:16, pantalla dividida sobre fondo abstracto: a la izquierda un nervio sobreexcitado en rojo, a la derecha el nervio calmándose en verde. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red nerve flickers and the green one glows steadily. No text, no dialogue. · _f6 plano 13: ref 31,8-33,9 s · pantalla completa detrás del PIP · VIDEO (3D médico, pantalla dividida)._ |
| **c6-P14-ESCANEO-OIDO** · escaneo transparente del oído con pulsos (radiografía) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D transparente vertical 9:16, escaneo del oído interno visto de costado, con pulsos de luz roja y amarilla que se calman, fondo azul médico. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red and yellow pulses fade into a calm glow. No text, no dialogue. · _f6 plano 14: ref 33,9-36,1 s · pantalla completa detrás del PIP · VIDEO (estilo ref: radiografía/escaneo). En la ref un parche libera los pulsos: acá NO hay parche._ |
| **c6-P15-SELENIO-MANO** · mano con nueces de Brasil, fuente de selenio (POV) · ACTING · entra en [PRODUCTO 2/2] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano de hombre que sostiene un puñado de nueces de Brasil, mesada de cocina de día con luz de ventana. Nadie más en cuadro. no text. · **Veo:** Static camera. The hand turns the Brazil nuts slowly in the light. No dialogue. · _f6 plano 15: ref 36,1-37,8 s · pantalla completa detrás del PIP · VIDEO (POV mano). Las semillas de calabaza NO son un activo nuestro → el selenio (el guión lo nombra en esa frase) se muestra con su fuente natural._ |
| **c6-P16-PARTICULAS-VERDES** · partículas verdes protegen la zona (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** BANCO (sin prompt): 3D DIGITAL REPRESENTATION del interior de un vaso sanguíneo con partículas verdes que protegen la zona del oído y calman la señal (índice local, [sin usar]). · **Veo:** — **IMAGEN fija**, no se anima · _f6 plano 16: ref 37,8-41,2 s (3,4 s) · pantalla completa detrás del PIP · DEL BANCO. La ref dice «reparando la zona»: NO se promete reparación, es protección._ |
| **c6-P17-CEREBRO-DIVIDIDO** · cerebro con estrés a la izquierda, aliviado en verde a la derecha (3D) · 3D DIGITAL · entra en [PRODUCTO 2/2] | **Nanobanana:** Render 3D médico vertical 9:16, pantalla dividida sobre espacio oscuro: a la izquierda un cerebro rojo con rayos de estrés, a la derecha el cerebro aliviado en verde. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in while the red lightning flickers on the left and the green glow stays calm on the right. No text, no dialogue. · _f6 plano 17: ref 41,2-44,0 s · pantalla completa detrás del PIP · VIDEO (3D médico, pantalla dividida)._ |
| **c6-P18-SIESTA-TELE** · hombre duerme plácido con la tele apagada (3D médico) · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** Render 3D médico vertical 9:16 de un hombre de 40 años que duerme plácido en el sillón del living de día, con la tele apagada; el cerebro resaltado en azul y amarillo. Plano medio. Sin texto. · **Veo:** Slow push-in while the blue and yellow glow pulses gently in his brain. No text, no dialogue. · _f6 plano 18: ref 44,0-49,1 s (5,1 s) · pantalla completa detrás del PIP · VIDEO (3D médico). Dormitorio de noche pasa a siesta de día (la noche se cuenta)._ |
| **c6-P19-ANTEOJOS-VERDE** · hombre mayor descansa feliz, sistema nervioso en verde (3D médico) · 3D DIGITAL · entra en [PRODUCTO + PRUEBA SOCIAL] | **Nanobanana:** Render 3D médico vertical 9:16 de un hombre de 50 años con anteojos, descansando feliz en su living de día; cerebro y columna resaltados en verde calmo. Plano medio. Sin texto. · **Veo:** Slow push-in while the green glow spreads calmly along his brain and spine. No text, no dialogue. · _f6 plano 19: ref 49,1-54,1 s (5 s) · pantalla completa detrás del PIP · VIDEO (3D médico). Se parece a c6-ACT2 (acting real): ver duda._ |
| **c6-P20-ESCANEO-NUCA** · cabeza transparente de atrás con la energía por el nervio (escaneo) · 3D DIGITAL · entra en [PRUEBA SOCIAL] | **Nanobanana:** Escaneo 3D transparente vertical 9:16 de una cabeza vista desde atrás, con energía de colores que recorre el nervio hasta el oído, fondo azul médico. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in while the colorful energy runs along the nerve. No text, no dialogue. · _f6 plano 20: ref 54,1-59,4 s (5,3 s) · pantalla completa detrás del PIP · VIDEO (estilo ref: radiografía/escaneo). En la ref un parche origina la energía: acá NO hay parche._ |
| **c6-P21-FRASCO-POV** · mano con el frasco junto a la ventana (POV) · PRODUCT · entra en [PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. Primer plano de una mano que sostiene un frasco de gotero Mentra cerrado junto a una ventana luminosa de living, plantas en maceta desenfocadas atrás. Nadie más en cuadro. · **Veo:** Static camera. The hand holds the Mentra bottle steady in the window light. No dialogue. · _f6 plano 21: ref 59,4-61,9 s · pantalla completa · VIDEO (POV mano). El parque pasa a interior; el sobre de Tinicalm, a frasco Mentra._ |
| **c6-P22-HOMBRE-FRASCO** · hombre sonriente con el frasco en el living · ACTING · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. Hombre argentino 50 años, pelo corto canoso, camisa celeste, de pie, sonríe en el living de día con luz cálida y sostiene un frasco de gotero Mentra cerrado. Plano medio. Mira a cámara, boca cerrada. · **Veo:** Static camera. He smiles and lifts the Mentra dropper bottle toward the lens. Mouth closed. No dialogue. · _f6 plano 22: ref 61,9-64,5 s · pantalla completa · VIDEO (filmado por otro, mira a cámara, sin hablar). Va a pantalla completa (la placa final no lleva PIP)._ |
| **c6-P23-TRES-FRASCOS** · tres frascos flotando sobre fondo amarillo claro (producto) · PRODUCT · entra en [OFERTA] | **Nanobanana:** Render 3D de tres frascos de gotero Mentra cerrados flotando sobre un fondo amarillo claro liso y limpio, con espacio libre alrededor. Nadie en cuadro. · **Veo:** Slow push-in while the three Mentra bottles float and turn gently. No dialogue. · _f6 plano 23: ref 64,5-68,5 s (4 s) · pantalla completa · VIDEO (producto animado, fondo amarillo claro). Tres sobres → tres frascos._ |
| **c6-P24-ENDCARD** · placa final con el frasco (endcard) · PRODUCT · entra en [OFERTA] | **Nanobanana:** Placa publicitaria de diseño gráfico vertical 9:16: fondo de bosque soleado en verdes y dorados; al centro, dos frascos de gotero Mentra cerrados flotando. Cartel con título grande dorado claro arriba «Recuperá tu silencio», lista con tildes abajo «60 días de garantía», «Hoy 2x1», «Envío gratis» y banner blanco al pie «Link abajo», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _⚠ 01-10 regla del endcard (medido con `endcard_referencia.py`): placa de DISEÑO GRÁFICO con los textos ADENTRO; lo que sigue sobre «texto en edición» queda superado.f6 plano 24: ref 68,5-71,3 s · pantalla completa · IMAGEN fija (endcard; bosque → mesa de madera). Texto «Recupera tu silencio» + oferta del cliente en edición. El PIP NO sigue sobre esta placa._ |

---

## ESTADO DE LOS CONTROLES

### En verde (qa_reno, 28-09)

- **R68** — qa_tanda 8/8 · qa_cruzado · sync_bloques 38/38 · qa_prompts_imagen 24/24 · qa_coherencia 6/6.
- **R69** — qa_tanda 8/8 · qa_cruzado · sync_bloques 33/33 · qa_prompts_imagen 38/38 · qa_coherencia 6/6. «No promete eliminarlo: ayuda a reducirlo» (c1, c2, c5) va verbatim bajo `LÉXICO DECLARADO`.
- Clip de 8 s declarado en el spec (`"clip_s": 8`): cada bloque termina en punto; relleno —sólo hasta el mínimo— en todo audioline de menos de 112 fonemas.
- Declarado y a la vista en cada corrida: `EXCEPCIÓN DECLARADA`, `TEXTO DEL CLIENTE`, `LÉXICO DECLARADO`, `LISTA DECLARADA` (R68·c1) y `CONTEXTO VISUAL` (R68·c5: las señales son placas de edición).

