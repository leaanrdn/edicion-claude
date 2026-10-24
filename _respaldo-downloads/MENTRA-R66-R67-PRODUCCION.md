# MENTRA — R66 / R67 · doc de producción

Las **12 piezas con voz** de RENOVADA 3 y RENOVADA 4 (renovadas 1 y 2 del lunes, UGC con IA), con su referencia del Drive: el frame del video original, el prompt adaptado a Mentra y **todos los bloques de producción**. Texto **verbatim** del `.docx` del cliente, en bloques de **8 s**.

> Gemelo del PDF `MENTRA-R66-R67-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**De dónde salen estos bloques** — Generados con `armar_bloques.py` desde el guión —nunca a mano— y parseados de ahí para este PDF. **95 bloques**: R66 47 · R67 48 (los de las dos piezas faceless marcan tramos de la voz corrida). Cortados con `scripts/guion/partir_10s.py --clip 8`: **cada bloque termina en punto** y junta todas las oraciones enteras que entren (hasta ~115 fonemas). Única excepción: 3 oraciones del cliente que solas no entran en 8 s (R67·c2, c3 y c5), partidas en su pausa natural.

**Bloques de 8 s, como antes (Leandro, 26-09)** — Clip de **8 s** con el cierre actual (`audio sin microfono, voz no aislada.`), sin «Corte.». **Relleno donde hace falta**: medido el 26-09, este motor **estira la voz hasta llenar el clip** (91 fonemas en 8 s = 11,9 fon/s, lento), así que el bloque que con sus oraciones enteras no llega a **105 fonemas** lleva un relleno **corto, sólo hasta completar el mínimo** (en rojo; ~30 fonemas de media), pegado al final. Lo que llena el bloque es el guión, no el relleno, que se corta en edición (en la llamada lo dice la voz del teléfono).

**Las referencias son de la COMPETENCIA** — Los 14 videos son anuncios de **Tinicalm** (parche detrás de la oreja). Dan formato, encuadre y ritmo; **el parche, la caja y el gesto de pegarlo no pasan**: en todas las tomas el producto es el frasco de gotero Mentra. Fuera también: la calle (j5, j6), las velas (j3 → herboristería de día) y el ángulo «diabético» (n6).

**Réplica declarada** — Variedad, pares parecidos, largo y frases repetidas vienen del texto del cliente: van **declarados** (`EXCEPCIÓN DECLARADA` + `TEXTO DEL CLIENTE`, Leandro 26-09). Los controles pasan e imprimen el motivo.

**Dos piezas sin avatar** — **R66·c3** (3D con VO) y **R67·c6** (VO del esposo sobre la esposa) son **faceless**: clips mudos + una lectura corrida; se editan con `/ugc-broll-ad`.

**Aparte** — Los dos **slideshows de placas sin voz** están en `mentra-r66-lunes-placas.md` y `mentra-r67-lunes-placas.md`.

## LAS 12 PIEZAS

| pieza | referencia | formato | bloques |
|---|---|---|---|
| R66 · c1 | n1 | Otorrinolaringóloga en consultorio · «no tiene cura» = mentira | 9 |
| R66 · c2 | n2 | Diario selfie · Día 0 gimnasio → Día 7 camioneta → Día 20 | 7 |
| R66 · c3 | n3 | FACELESS 3D · qué hace cada activo (VO) | 14 clips + VO |
| R66 · c4 | n4 | Testimonio junto a la ventana · te arruina el día | 8 |
| R66 · c5 | n5 | LLAMADA desde el depósito · 7 años y le dijeron que se resigne | 8 |
| R66 · c6 | n6 | Especialista de laboratorio · microcirculación | 8 |
| R67 · c1 | j1 | Selfie unboxing con humor · un gotero chiquito | 7 |
| R67 · c2 | j2 | Médica en su oficina · los sordos también lo tienen | 9 |
| R67 · c3 | j3 | Especialista mayor en herboristería de día · timeline de circulación | 9 |
| R67 · c4 | j4 | Doctora 3D Pixar en PIP sobre el paciente · día 0 / semana / día 20 | 8 |
| R67 · c5 | j5 | Especialista a cámara · nada lo calma más rápido | 9 |
| R67 · c6 | j6 | FACELESS · VO del esposo sobre la esposa · bruxismo | 12 clips + VO |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s**. La etiqueta lo ubica en el arco Lalanne; el relleno, cuando lo hay, va pegado al final del audioline y se corta en edición.

**Qué sigue** — Generar imágenes y clips. A GENERAR además del a-roll: los 5 actings del paciente de R67·c4 (fondos del PIP), los 14 clips 3D de R66·c3 y los 12 de R67·c6. El resto del b-roll sale del banco en edición.

---

## R66 · c1 · 1 · de n1 — Otorrinolaringóloga (avatar médico) · "no tiene cura = mentira"

Referencia **n1** · clip de 8 s. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/n1.jpg`_ — n1 @ 4 s · una sola toma fija de 2:38, talking-head puro.

### PROMPT DE IMAGEN (Nanobanana) — CONSULTORIO

```
ugc, iphone shot. Otorrinolaringóloga latina 58 años, pelo canoso recogido, anteojos de marco oscuro, ambo celeste y chaqueta blanca, sentada en su consultorio de día; lámina del oído discreta al borde, sin rótulos. Plano medio corto, cámara a la altura de los ojos. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Consultorio | HOOK | **≈7,9 s** habla · 105 fonemas |
| 2 | Consultorio | HOOK + DOLOR | **≈9,0 s** habla · 120 fonemas |
| 3 | Consultorio | DOLOR | **≈8,2 s** habla · 109 fonemas |
| 4 | Consultorio | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 5 | Consultorio | PRODUCTO 1/2 | **≈8,6 s** habla · 114 fonemas |
| 6 | Consultorio | PRODUCTO 2/2 | **≈10,5 s** habla · 139 fonemas |
| 7 | Consultorio | PRUEBA SOCIAL | **≈8,0 s** habla · 106 fonemas |
| 8 | Consultorio | PRUEBA SOCIAL + OFERTA | **≈10,4 s** habla · 138 fonemas |
| 9 | Consultorio | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈7,9 s · HOOK**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "'No tiene cura, aprendé a vivir con ello.' Si un médico te dijo eso sobre el zumbido en tu oído, necesito que veas esto. **Pensalo un segundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈9,0 s · HOOK + DOLOR**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Soy otorrinolaringóloga, 40 años tratando el oído. Esa frase le robó años de tranquilidad a miles de pacientes que no tenían por qué resignarse." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,2 s · DOLOR**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "El problema casi nunca está en el oído: está en la poca sangre que le llega. Y es peor de noche, en el silencio, cuando no hay nada que lo tape. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. At 'oído' señalar cartel de atrás. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Y mientras no se trabaje ese riego, el cerebro se acostumbra al ruido y le sube el volumen. Por eso llevás años durmiendo con la tele de fondo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Te explico por qué nada de lo que compraste lo movió: todo lo que tomás por la boca se degrada en el estómago y al oído le llega una fracción mínima." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈10,5 s · PRODUCTO 2/2**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Por eso Mentra es sublingual: las gotas entran directo a la sangre. Con 7 activos, melisa, ginkgo, B6, B9, B12, D3 y selenio, pensados para el riego del oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,0 s · PRUEBA SOCIAL**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Lo que muchos pacientes reportan es que con el tiempo el pitido se vuelve más bajo, más manejable, y que vuelven a dormir. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈10,4 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Más de 5.000 personas ya lo usan. 15 gotas a la mañana y 15 a la noche. Con 60 días de garantía: si no notás la diferencia, te devolvemos tu dinero, sin discusión." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA**
```
[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "Y hoy va 2x1 con envío gratis. No tenías por qué resignarte. Link abajo. **Esto lo tendría que saber todo el mundo. Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### LA ENVOLTURA

Cada bloque se pega en Veo así: `[UGC, FEMALE, 58, ARGENTINIAN.] Audioline: "<lo que dice> <relleno, si hace falta>" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.` Sin «Corte.». La línea completa está en el `.md`.

### OJO ⚠

Es casi el mismo guión que **R65·c3**: la doctora tiene que verse **distinta** (canosa, anteojos, ambo celeste). La lámina va mínima y sin rótulos; se señala en «oído».

---

## R66 · c2 · 2 · de n2 — Diario en 1ª persona (avatar que lo sufre)

Referencia **n2** · 3 imágenes (una por día) · clip de 8 s. · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/n2.jpg`_ — n2 @ 4 s · diario selfie: mismo encuadre, cambia el lugar y la ropa por día.

### PROMPT DE IMAGEN (Nanobanana) — GIMNASIO

```
ugc, iphone selfie mirror shot. Hombre argentino 38 años, barba corta, buzo amarillo, de pie en un gimnasio de día, con un frasco de gotero Mentra cerrado. Primer plano a la altura de la cara. Mira a cámara, cansado.
```

### PROMPT DE IMAGEN (Nanobanana) — CAMIONETA · derivada

```
ugc, iphone selfie shot. El mismo hombre de «Gimnasio», con chaleco reflectante, sentado al volante de su camioneta estacionada, de día. Primer plano, cámara a la altura de la cara. Mira a cámara, gesto tranquilo. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — GIMNASIOFIN · derivada

```
ugc, iphone selfie mirror shot. El mismo hombre de «Gimnasio», musculosa negra, de pie en el mismo gimnasio de día. Primer plano a la altura de la cara. Mira a cámara, sonríe aliviado. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Gimnasio | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Gimnasio | DOLOR | **≈8,0 s** habla · 107 fonemas |
| 3 | Gimnasio | SEMILLA DE CONSECUENCIA | **≈7,9 s** habla · 105 fonemas |
| 4 | Gimnasio | PRODUCTO 1/2 | **≈9,0 s** habla · 120 fonemas |
| 5 | Gimnasio | PRODUCTO 2/2 | **≈8,3 s** habla · 110 fonemas |
| 6 | Gimnasio | PRUEBA SOCIAL | **≈9,0 s** habla · 120 fonemas |
| 7 | Gimnasio | OFERTA | **≈10,1 s** habla · 134 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC SELFIE MIRROR SHOT, MALE, 38, ARGENTINIAN.] Audioline: "Día 0. Seis años continuos escuchando este zumbido en el oído que no se calla. De noche ya probé de todo y nada. A ver si esto sirve de algo. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,0 s · DOLOR**
```
[UGC SELFIE MIRROR SHOT, MALE, 38, ARGENTINIAN.] Audioline: "Manejaba todo el día con ese pitido volviéndome loco. En el silencio era imposible; me la pasaba buscando cómo taparlo. **Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈7,9 s · SEMILLA DE CONSECUENCIA**
```
[UGC SELFIE MIRROR SHOT, MALE, 38, ARGENTINIAN.] Audioline: "Estaba a un paso de resignarme, como todos los que me decían que me acostumbrara. **Esto lo tendría que saber todo el mundo. Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈9,0 s · PRODUCTO 1/2**
```
[UGC SELFIE SHOT, MALE, 38, ARGENTINIAN.] Audioline: "Empecé con Mentra, un gotero sublingual: 15 gotas a la mañana y 15 a la noche, directo a la sangre para trabajar el riego del oído. **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,3 s · PRODUCTO 2/2**
```
[UGC SELFIE SHOT, MALE, 38, ARGENTINIAN.] Audioline: "Día 7: esta semana se calmó; manejar por fin se siente tranquilo. **Es una de esas cosas que conviene saber. Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈9,0 s · PRUEBA SOCIAL**
```
[UGC SELFIE MIRROR SHOT, MALE, 38, ARGENTINIAN.] Audioline: "Día 20: pensaba que ya no había nada que hacer… y mirá. Y no soy solo yo: más de 5.000 personas ya lo usan para bajarlo. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈10,1 s · OFERTA**
```
[UGC SELFIE MIRROR SHOT, MALE, 38, ARGENTINIAN.] Audioline: "15 a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Te dejo el link abajo. **Y te lo digo con conocimiento de causa. Quedate con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### LA ENVOLTURA

`[UGC, MALE, 38, ARGENTINIAN.] Audioline: "<lo que dice> <relleno>" … audio sin microfono, voz no aislada.` Selfie: la cámara la sostiene él.

### OJO ⚠

Acá **manda el cambio de día**: un clip = una imagen = un día. Rótulos DÍA 0 / 7 / 20 y la banda roja (TEXTO HOOK del cliente) en edición; **2 s de silencio real** después de «y mirá».

---

## R66 · c3 · 3 · de n3 — "Esto es lo que pasaría" (mecanismo activo por activo · VO/animación)

Referencia **n3** · FACELESS: 14 clips 3D mudos + una lectura de VO. · **14 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/n3.jpg`_ — n3 @ 4 s · animación 3D con una figura anatómica translúcida.

### CLIPS MUDOS A GENERAR · 14 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · la figura con el oído encendido** · [HOOK] plano A | **Nanobanana:** Figura humana anatómica translúcida sentada en un sillón, plano medio, el oído interno encendido en rojo suave. Render 3D médico vertical 9:16, luz de estudio clara, fondo azul liso. Sin texto. · **Veo:** Slow push-in toward the glowing ear. No text, no dialogue. |
| **02 · el frasco que aparece** · [HOOK] plano B | **Nanobanana:** Close-up de un frasco de gotero Mentra sobre una mesa blanca junto a la misma figura anatómica translúcida, fuera de foco atrás. Render 3D médico vertical 9:16, luz de estudio clara. · **Veo:** Slow orbit around the bottle. No dialogue. |
| **03 · irritada todo el día** · [DOLOR] plano A | **Nanobanana:** La misma figura anatómica translúcida sentada en su escritorio de día, plano medio, se toma la sien con la mano, ondas de sonido rojas saliendo del oído. Render 3D médico vertical 9:16. Sin texto. · **Veo:** Static camera. The red sound waves pulse outward from the ear. No text, no dialogue. |
| **04 · suplementos que no mueven nada** · [DOLOR] plano B | **Nanobanana:** Un blíster de cápsulas y dos frascos de suplementos genéricos sin etiqueta sobre una mesada, plano medio; atrás, la misma figura translúcida de espaldas. Render 3D médico vertical 9:16. Sin texto. · **Veo:** Slow dolly across the supplements. No text, no dialogue. |
| **05 · la fórmula que no llega** · [SEMILLA DE CONSECUENCIA] plano A | **Nanobanana:** Corte 3D anatómico en plano medio: cápsulas que se deshacen en el estómago y apenas un hilo de partículas sube hasta el oído. Nadie en cuadro. Render 3D médico vertical 9:16, fondo azul liso. Sin texto. · **Veo:** Static camera. Particles dissolve and fade before reaching the ear. No text, no dialogue. |
| **06 · el ruido que se instala** · [SEMILLA DE CONSECUENCIA] plano B | **Nanobanana:** Primer plano del oído interno translúcido con una onda roja fija que se vuelve más gruesa. Nadie en cuadro. Render 3D médico vertical 9:16. Sin texto. · **Veo:** Slow push-in as the red wave thickens. No text, no dialogue. |
| **07 · el ginkgo lleva sangre** · [PRODUCTO 1/2] plano A | **Nanobanana:** Close-up del oído interno translúcido con sus vasos finos iluminándose en rojo a medida que entra la sangre; una hoja de ginkgo dorada flota al costado. Nadie en cuadro. Render 3D médico vertical 9:16, fondo azul liso. Sin texto. · **Veo:** Slow push-in while blood flow lights up the thin vessels one by one. No text, no dialogue. |
| **08 · la melisa baja el volumen** · [PRODUCTO 1/2] plano B | **Nanobanana:** La misma figura translúcida de pie en plano medio, con los hombros relajados; hojas de melisa verdes giran alrededor de la cabeza y las ondas rojas del oído se achican. Render 3D médico vertical 9:16. Sin texto. · **Veo:** Static camera. The red waves shrink as the leaves circle slowly. No text, no dialogue. |
| **09 · las vitaminas B cuidan el nervio** · [PRODUCTO 2/2] plano A | **Nanobanana:** Close-up del nervio auditivo translúcido que va del oído al cerebro, recubierto por un brillo azul que lo protege. Nadie en cuadro. Render 3D médico vertical 9:16, fondo azul liso. Sin texto. · **Veo:** Slow tracking along the nerve as a calm blue glow travels toward the brain. No text, no dialogue. |
| **10 · el cerebro deja de reaccionar** · [PRODUCTO 2/2] plano B | **Nanobanana:** Close-up de un cerebro translúcido con una zona que late en rojo y se va calmando a azul. Nadie en cuadro. Render 3D médico vertical 9:16. Sin texto. · **Veo:** Static camera. The red pulse fades into steady blue. No text, no dialogue. |
| **11 · directo a la sangre** · [PRODUCTO 2/2] plano C | **Nanobanana:** Close-up de un corte 3D translúcido de la boca: gotas color rosa bajo la lengua pasando a una red de vasos sanguíneos rojos. Nadie en cuadro. Render 3D médico vertical 9:16, fondo azul liso. Sin texto. · **Veo:** Slow push-in as pink particles flow from under the tongue into the vessels. No text, no dialogue. |
| **12 · leer sin ruido de fondo** · [PRUEBA SOCIAL] plano A | **Nanobanana:** La misma figura anatómica translúcida sentada en un sillón de día, plano medio, leyendo un libro tranquila, el oído en azul sereno. Render 3D médico vertical 9:16. Sin texto. · **Veo:** Static camera. She turns a page calmly. No text, no dialogue. |
| **13 · el frasco en primer plano** · [PRUEBA SOCIAL + OFERTA] plano A | **Nanobanana:** Close-up de un frasco de gotero Mentra con el gotero afuera y líquido rosa, sobre una mesa blanca con luz de día. Render 3D de producto vertical 9:16. · **Veo:** Slow push-in until the bottle fills the frame. No dialogue. |
| **14 · dos frascos, el 2x1** · [PRUEBA SOCIAL + OFERTA] plano B | **Nanobanana:** Close-up de dos frascos de gotero Mentra juntos llenando el cuadro, sobre una mesa blanca, luz de día suave. Render 3D de producto vertical 9:16. · **Veo:** Slow orbit around the two bottles. No dialogue. |

### EL VO — una sola lectura, corrida (sin «Corte.»)

```
Si una persona con un zumbido en el oído tomara Mentra todos los días, esto es exactamente lo que pasaría.

Porque la mayoría convive años con ese ruido constante que la tiene irritada todo el día, y prueba suplementos que no le mueven nada.

Y mientras la fórmula no llegue a donde tiene que llegar, no importa cuánto tomes: el ruido sigue y se instala.

En los primeros días, el ginkgo empieza a llevar más sangre a los vasos finos del oído. La melisa actúa como un botón de silencio, ayudando a que el pitido no se sienta tan fuerte cuando estás estresado.

Y las vitaminas B ayudan a cuidar el nervio, para que el cerebro deje de reaccionar de más. Todo en un gotero sublingual que entra directo a la sangre.

Lo que la gente empieza a notar es un silencio que hacía años no tenía: leer o quedarse dormido sin ese ruido de fondo.

Más de 5.000 personas ya lo usan. 15 a la mañana y 15 a la noche. Dejá de vivir con el ruido: 60 días de garantía y hoy 2x1 con envío gratis. Link abajo.
```

### LA ENVOLTURA

No es avatar: cada clip es `Nanobanana Pro` → `Veo 3.1` mudo (3-4 s). La voz (femenina, 40) se genera **entera de una vez**, sin «Corte.» ni relleno.

### OJO

Fuera de la referencia: el cartel de farmacia «El tinnitus desaparecerá» (promesa de cura) y el parche.

---

## R66 · c4 · 4 · de n4 — Testimonio en 1ª persona (avatar que lo sufre)

Referencia **n4** · clip de 8 s. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/n4.jpg`_ — n4 @ 4 s · talking-head fijo junto a una ventana.

### PROMPT DE IMAGEN (Nanobanana) — VENTANA

```
ugc, iphone selfie shot. Hombre argentino 33 años, pelo corto, remera blanca, sentado junto a la ventana de su departamento de día, luz de costado. Primer plano, cámara a la altura de la cara. Mira a cámara. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — VENTANAFRASCO · derivada

```
Sobre «Ventana»: mismo hombre, mismo encuadre y misma luz, ahora sostiene un frasco de gotero Mentra cerrado en la mano, a la altura del pecho. Mira a cámara.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Ventana | HOOK | **≈8,6 s** habla · 114 fonemas |
| 2 | Ventana | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Ventana | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | Ventana | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 5 | Ventana | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 6 | Ventana | PRODUCTO 2/2 | **≈8,6 s** habla · 115 fonemas |
| 7 | Ventana | PRUEBA SOCIAL | **≈8,5 s** habla · 113 fonemas |
| 8 | Ventana | PRUEBA SOCIAL + OFERTA | **≈8,5 s** habla · 113 fonemas |
| 9 | Ventana | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK**
```
[UGC SELFIE SHOT, MALE, 33, ARGENTINIAN.] Audioline: "Si nunca tuviste un zumbido en el oído constante, no tenés idea de cómo te arruina el día. **Esto lo tendría que saber todo el mundo. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC SELFIE SHOT, MALE, 33, ARGENTINIAN.] Audioline: "Un ruido que nunca se apaga: me arruinaba el sueño, no me dejaba concentrarme, y con el tiempo sentía que estaba perdiendo la cabeza. **Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC SELFIE SHOT, MALE, 33, ARGENTINIAN.] Audioline: "Ruido blanco, taparlo, ignorarlo… nada ayudaba de verdad. Me sentía impotente. **Es una de esas cosas que conviene saber. No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC SELFIE SHOT, MALE, 33, ARGENTINIAN.] Audioline: "Y cuanto más probaba y más fallaba, más me convencía de que no había nada que hacer. **Y te lo digo con conocimiento de causa. Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 1/2 · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, MALE, 33, ARGENTINIAN.] Audioline: "Hasta que empecé con Mentra: 15 gotas sublinguales que entran directo a la sangre y van al riego del oído. **Es algo que casi nadie te explica.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,6 s · PRODUCTO 2/2 · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, MALE, 33, ARGENTINIAN.] Audioline: "No es instantáneo: las primeras dos semanas casi no noté nada, pero con constancia empecé a dormir seguido y a sentir ese pitido menos intenso." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,5 s · PRUEBA SOCIAL · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, MALE, 33, ARGENTINIAN.] Audioline: "No es milagroso, y lo digo honesto: hace que ese zumbido sea mucho más fácil de sobrellevar. Y para el que lo vive, eso solo ya vale la pena. **Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · PRUEBA SOCIAL + OFERTA · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, MALE, 33, ARGENTINIAN.] Audioline: "Más de 5.000 personas ya lo usan. 15 a la mañana y 15 a la noche. **Es algo que casi nadie te explica. Eso es lo que quiero que entiendas. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA · imagen: VentanaFrasco**
```
[UGC SELFIE SHOT, MALE, 33, ARGENTINIAN.] Audioline: "60 días de garantía y hoy 2x1 con envío gratis. Si todavía hay stock, aprovechá. Link abajo. **Eso es lo que quiero que entiendas. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### LA ENVOLTURA

`[UGC, MALE, 33, ARGENTINIAN.] Audioline: "<lo que dice> <relleno>" … audio sin microfono, voz no aislada.`

### OJO

La referencia tiene un contraluz quemado con vista al mar: acá, **luz de costado** y un departamento común. Sin TEXTO HOOK del cliente → cartel ≤5 palabras.

---

## R66 · c5 · 5 · de n5 — "Hola Lupita" · conversación entre dos personas (avatares)

Referencia **n5** · LLAMADA: ella en cuadro, él por teléfono · clip de 8 s. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/n5.jpg`_ — n5 @ 4 s · al teléfono en el depósito; nunca mira a cámara.

### PROMPT DE IMAGEN (Nanobanana) — DEPOSITO

```
ugc, iphone shot. Mujer argentina 40 años, pelo corto, remera roja, sentada en un depósito de día, teléfono al oído, portátil abierta y frascos de gotero Mentra sobre la mesa. Cámara a altura de mesa. No mira a cámara.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Deposito | HOOK | **≈8,6 s** habla · 114 fonemas |
| 2 | Deposito | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Deposito | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | Deposito | SEMILLA DE CONSECUENCIA | **≈8,6 s** habla · 114 fonemas |
| 5 | Deposito | PRODUCTO 1/2 | **≈9,2 s** habla · 123 fonemas |
| 6 | Deposito | PRODUCTO 2/2 | **≈8,5 s** habla · 113 fonemas |
| 7 | Deposito | PRUEBA SOCIAL | **≈8,5 s** habla · 113 fonemas |
| 8 | Deposito | OFERTA | **≈8,9 s** habla · 119 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK**
```
[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: mujer argentina de 40 años(perfect lipsync) DICE: "Vi que compraste un montón de frascos Mentra." hombre argentino de 30 años por teléfono(no-lipsync): "Sí. Y te soy honesto: al principio no me la creía, un gotero para el zumbido en el oído. Ajá, claro… **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 40 TALKING just desde 'Vi que' hasta 'Mentra.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Sí. Y' hasta 'claro…'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: mujer argentina de 40 años(perfect lipsync): "**Ajá, contame.**" hombre argentino de 30 años por teléfono(no-lipsync): "Pero yo llevaba 7 años con esto. Y lo peor era leer en internet que no había solución, que te tenías que resignar. **Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 40 TALKING just desde 'Ajá, contame.' hasta 'contame.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Pero yo' hasta 'resignar.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: mujer argentina de 40 años(perfect lipsync): "**Mirá vos.**" hombre argentino de 30 años por teléfono(no-lipsync): "Fui al médico y me condenó: 'aguantátelo'. Había probado de todo, pastillas, gotas, cosas carísimas, y nada. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 40 TALKING just desde 'Mirá vos.' hasta 'vos.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Fui al' hasta 'nada.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**4 · ≈8,6 s · SEMILLA DE CONSECUENCIA**
```
[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: mujer argentina de 40 años(perfect lipsync): "**Uf, claro.**" hombre argentino de 30 años por teléfono(no-lipsync): "Y cuando todos te dicen que te resignes, dejás de buscar, y el ruido se te queda para siempre. **Esto lo tendría que saber todo el mundo. Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 40 TALKING just desde 'Uf, claro.' hasta 'claro.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Y cuando' hasta 'siempre.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**5 · ≈9,2 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: mujer argentina de 40 años(perfect lipsync): "**¿En serio?**" hombre argentino de 30 años por teléfono(no-lipsync): "Probé Mentra sin nada de fe. Es un gotero sublingual, 15 gotas a la mañana y 15 a la noche, directo a la sangre para trabajar el riego del oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 40 TALKING just desde '¿En serio?' hasta 'serio?'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Probé Mentra' hasta 'oído.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**6 · ≈8,5 s · PRODUCTO 2/2**
```
[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: mujer argentina de 40 años(perfect lipsync): "**¿Y después?**" hombre argentino de 30 años por teléfono(no-lipsync): "Los primeros días, nada. Pero a la semana ya no necesitaba prender la tele para taparlo: estaba en silencio y no me molestaba. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 40 TALKING just desde '¿Y después?' hasta 'después?'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Los primeros' hasta 'molestaba.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**7 · ≈8,5 s · PRUEBA SOCIAL**
```
[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: mujer argentina de 40 años(perfect lipsync): "**Qué bueno.**" hombre argentino de 30 años por teléfono(no-lipsync): "Se me salieron las lágrimas. Terminé pidiendo más para mi mujer y mi hermana, que también tienen zumbido en el oído. **Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 40 TALKING just desde 'Qué bueno.' hasta 'bueno.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Se me' hasta 'oído.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

**8 · ≈8,9 s · OFERTA**
```
[UGC, FEMALE, 40, ARGENTINIAN.] Audioline: mujer argentina de 40 años(perfect lipsync): "**Te escucho.**" hombre argentino de 30 años por teléfono(no-lipsync): "Y como yo, más de 5.000 personas. 15 a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. FEMALE 40 TALKING just desde 'Te escucho.' hasta 'escucho.'. MALE 30 NO-TALKING NO-LIPSYNC just desde 'Y como' hasta 'abajo.'. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada. Woman with smartphone to her ear, like a phone call. MALE 30 NO-LIPSYNC
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### EN EDICIÓN

- **[HOOK]** Formato **LLAMADA** (n5, igual que R65-c2): **ella (la de la imagen) pregunta** —«Vi que compraste…»— y **la otra punta del teléfono contesta**; desde ahí ella escucha con la boca quieta y toda la pieza es la voz del cliente (**HOMBRE 30**, como R65-c2: el dualcast va de género mixto). El **filtro de teléfono** (banda 300-3400 Hz) va sobre TODA la voz del cliente.

### LA ENVOLTURA

Como R65·c2: `FEMALE 40 TALKING` sólo en su pregunta del hook; la voz del teléfono `MALE 30 NO-TALKING NO-LIPSYNC`. En los bloques con sólo la voz del teléfono, ella abre con un **relleno corto propio** (se corta en edición).

### OJO ⚠

La otra punta es **HOMBRE de 30** (dualcast de género mixto, igual que R65·c2): «honesta» → «honesto», «mi marido» → «mi mujer». Filtro de teléfono sobre toda su voz.

---

## R66 · c6 · 6 · de n6 — Especialista (avatar médico) · microcirculación · azúcar/diabetes eliminado por el cliente

Referencia **n6** · clip de 8 s. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/n6.jpg`_ — n6 @ 4 s · especialista de laboratorio con guantes azules.

### PROMPT DE IMAGEN (Nanobanana) — LABORATORIO

```
ugc, iphone selfie shot. Especialista en salud auditiva, mujer latina 38 años, pelo oscuro recogido, ambo azul y guantes azules, de pie en un laboratorio de día. Primer plano a la altura de la cara. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Laboratorio | HOOK | **≈8,6 s** habla · 114 fonemas |
| 2 | Laboratorio | DOLOR | **≈8,6 s** habla · 114 fonemas |
| 3 | Laboratorio | SEMILLA DE CONSECUENCIA 1/2 | **≈8,5 s** habla · 113 fonemas |
| 4 | Laboratorio | SEMILLA DE CONSECUENCIA 2/2 | **≈8,4 s** habla · 112 fonemas |
| 5 | Laboratorio | PRODUCTO 1/2 | **≈8,5 s** habla · 113 fonemas |
| 6 | Laboratorio | PRODUCTO 2/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | Laboratorio | PRUEBA SOCIAL | **≈8,6 s** habla · 114 fonemas |
| 8 | Laboratorio | OFERTA 1/2 | **≈8,4 s** habla · 112 fonemas |
| 9 | Laboratorio | OFERTA 2/2 | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK**
```
[UGC SELFIE SHOT, FEMALE, 38, ARGENTINIAN.] Audioline: "El zumbido en el oído no es 'la edad y listo'. Soy especialista en salud auditiva, y casi siempre empieza en la microcirculación del oído. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,6 s · DOLOR**
```
[UGC SELFIE SHOT, FEMALE, 38, ARGENTINIAN.] Audioline: "Un zumbido, un hormigueo, un pitido agudo al dormir que muchos ignoran… hasta que se vuelve constante. Y de noche, en el silencio, es cuando más se escucha." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,5 s · SEMILLA DE CONSECUENCIA 1/2**
```
[UGC SELFIE SHOT, FEMALE, 38, ARGENTINIAN.] Audioline: "Porque cuando al oído interno le llega menos sangre de la que necesita, esas células mandan una señal que el cerebro escucha como zumbido. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · SEMILLA DE CONSECUENCIA 2/2**
```
[UGC SELFIE SHOT, FEMALE, 38, ARGENTINIAN.] Audioline: "Y mientras no se trabaje ese riego, se instala. **Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · PRODUCTO 1/2**
```
[UGC SELFIE SHOT, FEMALE, 38, ARGENTINIAN.] Audioline: "Por eso recomiendo Mentra: un gotero sublingual con ginkgo, melisa y vitaminas, siete activos. **Y te lo digo con conocimiento de causa. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 2/2**
```
[UGC SELFIE SHOT, FEMALE, 38, ARGENTINIAN.] Audioline: "Ayudan a mejorar el riego al oído para que ese zumbido afloje. Abajo de la lengua, directo a la sangre, sin perderse en el estómago. **Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,6 s · PRUEBA SOCIAL**
```
[UGC SELFIE SHOT, FEMALE, 38, ARGENTINIAN.] Audioline: "Con el tiempo, lo que los pacientes cuentan es que el pitido se hace cada vez más bajo y vuelven a dormir. Más de 5.000 personas ya lo usan. **Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · OFERTA 1/2**
```
[UGC SELFIE SHOT, FEMALE, 38, ARGENTINIAN.] Audioline: "15 a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. **Es algo que casi nadie te explica. Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA 2/2**
```
[UGC SELFIE SHOT, FEMALE, 38, ARGENTINIAN.] Audioline: "Y si tenés alguna condición de base, seguí el control con tu médico. Link abajo. **Y te lo digo con conocimiento de causa. Te lo cuento tal cual es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### LA ENVOLTURA

`[UGC, FEMALE, 38, ARGENTINIAN.] Audioline: "<lo que dice> <relleno>" … audio sin microfono, voz no aislada.`

### OJO

El cartel «¡si eres diabético!» y la foto de oído inflamado de la referencia **no se reponen**. Sin TEXTO HOOK del cliente → cartel ≤5 palabras.

---

## R67 · c1 · 1 · de j1 — UGC humor / unboxing (avatar casual)

Referencia **j1** · selfie · clip de 8 s. · **12 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/j1.jpg`_ — j1 @ 4 s · selfie en el living, tono exagerado.

### CLIPS MUDOS A GENERAR · 12 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · la caja gigante** · [HOOK 1/2] plano A | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 50 años, pelo castaño ondulado corto, top lila, de pie en su living de día, junto a una caja gigante abierta llena de frascos de gotero Mentra. Sorprendida, boca cerrada. Mira a cámara. · **Veo:** Static handheld selfie framing. She widens her eyes in surprise, mouth closed. No dialogue. |
| **02 · ¡pum!, el frasco gigante** · [HOOK 1/2] plano B (Leandro 27-09: frasco de gotero Mentra Labs GIGANTE que ella rompe con un palo de escoba; celular apoyado frente a ella, se sigue grabando a sí misma) | **Nanobanana:** ugc, iphone shot, celular apoyado. Mujer argentina 50 años, pelo castaño ondulado corto, top lila, de pie en su living de día, levanta un palo de escoba sobre un frasco de gotero Mentra Labs gigante. Plano medio. Mira a cámara. · **Veo:** Static camera. She swings the broomstick down and smashes the giant bottle, which cracks open and spills small dropper bottles across the floor. No dialogue. |
| **03 · este frasquito chiquito** · [HOOK 2/2]  | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 50 años, pelo castaño ondulado corto, top lila, sentada en su living de día, muestra un frasco de gotero Mentra entre los dedos. Primer plano. Sonríe, boca cerrada. Mira a cámara. · **Veo:** Static handheld selfie framing. She holds the bottle steady toward the lens and smiles, mouth closed. No dialogue. |
| **04 · el pitido que no para** · [DOLOR] plano A | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 50 años, pelo castaño ondulado corto, top lila, uñas rojas, sentada en el sillón de su living de día, se toca el oído con fastidio, boca cerrada. Mira a cámara. Sin texto. · **Veo:** Static handheld selfie framing. She presses her ear and frowns, mouth closed. No dialogue. |
| **05 · la cabeza con ondas** · [DOLOR] plano B — **DEL BANCO, no se genera** (3D DIGITAL REPRESENTATION: cabeza/cerebro con ondas de calor concéntricas, como el insert de j1 ~seg 20) | **Nanobanana:**  · **Veo:**  |
| **06 · taparlo no sirve** · [SEMILLA DE CONSECUENCIA]  | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 50 años, pelo castaño ondulado corto, top lila, sentada en su living de día, se tapa el oído con la mano y niega con la cabeza, boca cerrada. Mira a cámara. Sin texto. · **Veo:** Static handheld selfie framing. She covers her ear and shakes her head slowly, mouth closed. No dialogue. |
| **07 · el gotero en la mano** · [PRODUCTO] plano A | **Nanobanana:** Close-up de una mano con uñas rojas que sostiene un frasco de gotero Mentra llenando el cuadro; nadie en cuadro salvo la mano, living de día fuera de foco atrás. · **Veo:** Static camera. The hand turns the bottle slightly toward the lens. No dialogue. |
| **08 · siete activos** · [PRODUCTO] plano B | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 50 años, pelo castaño ondulado corto, top lila, sentada en su living de día, sostiene un frasco de gotero Mentra junto a la cara y asiente convencida, boca cerrada. Mira a cámara. · **Veo:** Static handheld selfie framing. She nods confidently next to the bottle, mouth closed. No dialogue. |
| **09 · unas gotas debajo de la lengua** · [PRODUCTO + PRUEBA SOCIAL] plano A | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 50 años, pelo castaño ondulado corto, top lila, sentada en su living de día, gotero Mentra afuera con líquido rosa junto a la boca, cabeza derecha, boca cerrada, sin gotas cayendo. Mira a cámara. · **Veo:** Static handheld selfie framing. She lowers the dropper away from her closed mouth. No dialogue. |
| **10 · ya está** · [PRODUCTO + PRUEBA SOCIAL] plano B | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 50 años, pelo castaño ondulado corto, top lila, uñas rojas, sentada en el sillón de su living de día, sonríe aliviada con el pulgar arriba, boca cerrada. Mira a cámara. Sin texto. · **Veo:** Static handheld selfie framing. She gives a thumbs up and relaxes her shoulders, mouth closed. No dialogue. |
| **11 · link abajo** · [OFERTA] plano A | **Nanobanana:** ugc, iphone selfie shot. Mujer argentina 50 años, pelo castaño ondulado corto, top lila, uñas rojas, de pie en su living de día, señala hacia abajo con el índice, sonriente, boca cerrada. Mira a cámara. Sin texto. · **Veo:** Static handheld selfie framing. She points down with her index finger, mouth closed. No dialogue. |
| **12 · el 2x1** · [OFERTA] plano B (último plano: PRODUCT) | **Nanobanana:** Close-up de dos frascos de gotero Mentra juntos llenando el cuadro, sobre la mesa ratona de un living de día. · **Veo:** Static camera. Soft daylight moves across the two bottles. No dialogue. |

### EL VO — una sola lectura, corrida (sin «Corte.»)

```
Me llegó una caja gigante de Mentra y ¡pum!, se me desparramó toda la mesa.

Pero esperá, porque este frasquito chiquito es lo que ayuda con el zumbido en el oído.

Porque el que tiene ese pitido que no para sabe lo que jode: de día, de noche, esa molestia en el oído que no te suelta.

Y taparlo con ruido no sirve: si no vas a la causa, siempre vuelve.

Mentra es un gotero sublingual con 7 activos —ginkgo, melisa y vitaminas— que ayudan con el zumbido y la molestia en el oído, sin nada invasivo.

Unas gotas debajo de la lengua y ya está. Más de 5.000 personas ya lo usan para bajarlo.

15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo.
```

### LA ENVOLTURA

`[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "<lo que dice> <relleno>" … audio sin microfono, voz no aislada.`

### OJO

La bolsa del competidor que explota y tira parches → **caja gigante con frascos Mentra**; el frasquito del hook, en la mano.

---

## R67 · c2 · 2 · de j2 — VSL educativo "los sordos también lo tienen" (nervio auditivo)

Referencia **j2** · un solo plano fijo · clip de 8 s. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/j2.jpg`_ — j2 @ 4 s · médica en su oficina, plano medio fijo.

### PROMPT DE IMAGEN (Nanobanana) — OFICINA

```
ugc, iphone shot. Médica argentina 50 años, pelo oscuro largo lacio, bata blanca sobre top verde, sentada tras su escritorio, oficina de día, biblioteca y ventana detrás. Plano medio a la altura de los ojos. Mira a cámara. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — OFICINAFRASCO · derivada

```
Sobre «Oficina»: misma médica, mismo encuadre y misma luz, ahora sostiene un frasco de gotero Mentra cerrado en la mano, a la altura del pecho. Mira a cámara.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Oficina | HOOK | **≈8,5 s** habla · 113 fonemas |
| 2 | Oficina | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Oficina | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | Oficina | SEMILLA DE CONSECUENCIA 1/2 | **≈8,5 s** habla · 113 fonemas |
| 5 | Oficina | SEMILLA DE CONSECUENCIA 2/2 | **≈8,6 s** habla · 115 fonemas |
| 6 | Oficina | PRODUCTO 1/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | Oficina | PRODUCTO 2/2 | **≈8,4 s** habla · 112 fonemas |
| 8 | Oficina | PRUEBA SOCIAL | **≈8,5 s** habla · 113 fonemas |
| 9 | Oficina | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,5 s · HOOK**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "El zumbido en el oído no es un problema de audición. La prueba: hay personas sordas que también lo tienen. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "¿De dónde sale, entonces? De un nervio que va del oído al cerebro. **Es una de esas cosas que conviene saber. Es algo que casi nadie te explica. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Cuando ese nervio se irrita, manda señales de estática que el cerebro escucha como un pitido o zumbido constante. **Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,5 s · SEMILLA DE CONSECUENCIA 1/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "¿Y por qué se irrita? Muchas veces por falta de nutrientes que cuidan ese nervio, como las vitaminas B. **Es una de esas cosas que conviene saber. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · SEMILLA DE CONSECUENCIA 2/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Y las pastillas comunes no llegan: se disuelven en el estómago y pierden potencia antes de llegar al oído. **Y esto le pasa a muchísima gente. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 1/2 · imagen: OficinaFrasco**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Por eso Mentra es un gotero sublingual: las gotas entran directo a la sangre, sin pasar por el estómago, con 7 activos **Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 2/2 · imagen: OficinaFrasco**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "ginkgo, melisa, B6, B9, B12, D3 y selenio, que ayudan a mejorar el riego al oído y a cuidar ese nervio para que el zumbido afloje." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · PRUEBA SOCIAL**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Más de 5.000 personas ya lo usan; muchos cuentan que con el tiempo el zumbido les pesa cada vez menos. **Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### LA ENVOLTURA

`[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "<lo que dice> <relleno>" … audio sin microfono, voz no aislada.`

### OJO

El cliente pide apoyos del oído/nervio: **3D del banco** en los bloques de mecanismo. Sin TEXTO HOOK del cliente → cartel ≤5 palabras.

---

## R67 · c3 · 3 · de j3 — Especialista · timeline de circulación (avatar médico)

Referencia **j3** · clip de 8 s. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/j3.jpg`_ — j3 @ 4 s · la referencia va a la luz de velas: acá, DE DÍA.

### PROMPT DE IMAGEN (Nanobanana) — HERBORISTERIA

```
ugc, iphone shot. Especialista argentino 72 años, tez morena, canoso, camisa blanca, sentado, libro abierto y cuencos de barro delante. Detrás, ventana y estantes con frascos. Plano medio corto, altura de los ojos. Mira a cámara. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Herboristeria | HOOK | **≈9,2 s** habla · 122 fonemas |
| 2 | Herboristeria | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Herboristeria | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | Herboristeria | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 5 | Herboristeria | PRODUCTO 1/3 | **≈8,4 s** habla · 112 fonemas |
| 6 | Herboristeria | PRODUCTO 2/3 | **≈8,4 s** habla · 112 fonemas |
| 7 | Herboristeria | PRODUCTO 3/3 | **≈8,5 s** habla · 113 fonemas |
| 8 | Herboristeria | PRUEBA SOCIAL | **≈8,5 s** habla · 113 fonemas |
| 9 | Herboristeria | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈9,2 s · HOOK**
```
[UGC, MALE, 72, ARGENTINIAN.] Audioline: "Estudié la circulación del cuerpo durante décadas, y hay algo para el zumbido en el oído que ninguna pastilla, ningún masaje ni ningún aparato alcanzan." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, MALE, 72, ARGENTINIAN.] Audioline: "Porque ese pitido casi siempre viene de una zona del oído que quedó con poca circulación: **Esto lo tendría que saber todo el mundo. Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, MALE, 72, ARGENTINIAN.] Audioline: "años de inflamación, tensión atrapada, un nervio irritado que el ruido blanco y las terapias de sonido no tocan. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 72, ARGENTINIAN.] Audioline: "Y mientras esa zona siga sin buen riego, el nervio sigue disparado y el zumbido no afloja. **Esto lo tendría que saber todo el mundo. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · PRODUCTO 1/3**
```
[UGC, MALE, 72, ARGENTINIAN.] Audioline: "Mentra combina activos que ayudan a reactivar esa circulación, en un gotero sublingual que entra directo a la sangre. **Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 2/3**
```
[UGC, MALE, 72, ARGENTINIAN.] Audioline: "Para el día 10, muchos notan que esa presión en el oído empieza a bajar. **Es una de esas cosas que conviene saber. Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,5 s · PRODUCTO 3/3**
```
[UGC, MALE, 72, ARGENTINIAN.] Audioline: "Y a las tres semanas, las noches vuelven a ser noches, no una pelea contra el pitido hasta quedarte dormido. **Y te lo digo con conocimiento de causa.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,5 s · PRUEBA SOCIAL**
```
[UGC, MALE, 72, ARGENTINIAN.] Audioline: "Se acaban las tardes agotado y esa niebla mental. Más de 5.000 personas ya lo usan. **Es algo que casi nadie te explica. Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA**
```
[UGC, MALE, 72, ARGENTINIAN.] Audioline: "15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### LA ENVOLTURA

`[UGC, MALE, 72, ARGENTINIAN.] Audioline: "<lo que dice> <relleno>" … audio sin microfono, voz no aislada.`

### OJO ⚠

Mismo hombre y misma herboristería que la referencia, pero **de día, sin velas** (Leandro 26-09). La «noche tranquila» del b-roll → dormitorio de día.

---

## R67 · c4 · 4 · de j4 — Médico + caso de paciente (día 0 / semana / día 20)

Referencia **j4** · PIP croma + 5 actings a generar · clip de 8 s. · **8 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/j4.jpg`_ — j4 @ 4 s · doctora 3D Pixar en la esquina sobre el paciente.

### PROMPT DE IMAGEN (Nanobanana) — DOCTORAPIP

```
3D pixar. Doctora animada de 50 años, pelo castaño recogido, bata blanca, micrófono en la mano, de pie sobre fondo verde liso. Plano medio a la altura del pecho. Mira hacia un costado. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 8 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | DoctoraPip | HOOK | **≈8,6 s** habla · 115 fonemas |
| 2 | DoctoraPip | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | DoctoraPip | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | DoctoraPip | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 5 | DoctoraPip | PRODUCTO 1/2 | **≈8,5 s** habla · 113 fonemas |
| 6 | DoctoraPip | PRODUCTO 2/2 | **≈8,4 s** habla · 112 fonemas |
| 7 | DoctoraPip | PRODUCTO + PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 8 | DoctoraPip | PRUEBA SOCIAL + OFERTA | **≈8,8 s** habla · 117 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Este es el caso de uno de mis pacientes. Llevaba 6 años con un zumbido en el oído constante que no lo dejaba descansar ni de día ni de noche. **Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Había probado absolutamente de todo, sin resultados. **Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Día cero: llegó a mi consulta frustrado y escéptico, manejando todo el día con ese ruido retumbándole en la cabeza. **Escuchá bien lo que te digo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Ya pensaba que no había nada que hacer con su caso, como tantos que se resignan. **Y te lo digo con conocimiento de causa. Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Empezó con Mentra, un gotero sublingual que va directo a la sangre para trabajar el riego del oído. **Es algo que casi nadie te explica. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRODUCTO 2/2**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "A la semana, la estática se había calmado lo suficiente como para volver a manejar tranquilo. **Es algo que casi nadie te explica. Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Día 20: el zumbido le bajó a un nivel casi imperceptible. Recuperó el descanso que llevaba años buscando. Por eso hoy lo recomiendo. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,8 s · PRUEBA SOCIAL + OFERTA**
```
[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "Más de 5.000 personas ya lo usan. 15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 7

| plano | prompts |
|---|---|
| **c4-ACT0** · el paciente en el gimnasio · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, barba de pocos días, buzo gris con capucha, de pie en un gimnasio de día, detrás máquinas y pesas, celular en la mano, serio. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él baja el celular y se frota la oreja, serio. No habla. Sin voz. · _j4 0-2,3 s: el paciente en el gimnasio (VIDEO, persona que se mueve → se genera, nunca foto). Entra sobre «Este es el caso de uno de mis pacientes». En j4 es SELFIE EN ESPEJO con el celular; acá va ACTING porque SELFIE y ACTING no se mezclan en una pieza (decisión abierta para Leandro)._ |
| **c4-ACT1** · el paciente en el trabajo, con el ruido · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. El mismo hombre de c4-ACT0, ahora con camisa de trabajo gris, de pie en un taller de día, detrás máquinas y herramientas, se toca la oreja con gesto cansado. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él se aprieta la oreja y cierra los ojos un segundo, agobiado. No habla. Sin voz. · _j4: el paciente en la fábrica. Entra sobre «seis años con un zumbido en el oído constante»._ |
| **c4-ACT2** · la mesa de luz con pastillas · ACTING · entra en [DOLOR] | **Nanobanana:** ugc, iphone shot. El mismo hombre de c4-ACT0, sentado en el borde de su cama de día, mira varios frascos de pastillas sobre la mesa de luz. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él agarra un frasco de pastillas, lo mira y lo deja, resignado. No habla. Sin voz. · _j4: la mesa de luz con frascos. Sobre «había probado absolutamente de todo». DE DÍA (regla)._ |
| **c4-ACT2b** · día cero: en la consulta, frustrado · ACTING · entra en [DOLOR 2/2] | **Nanobanana:** ugc, iphone shot. El mismo hombre de c4-ACT0, con el buzo gris, sentado frente al escritorio de un consultorio de otorrino de día, detrás una camilla, brazos cruzados, frustrado y escéptico. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él niega apenas con la cabeza y cruza los brazos, escéptico. No habla. Sin voz. · _j4 17-19,6 s: el paciente en la consulta de otorrino (VIDEO, persona que se mueve → se genera). Faltaba en la lista. Sobre «Día cero: llegó a mi consulta frustrado y escéptico». El cartel de la puerta de la referencia no se copia (texto de otra marca)._ |
| **c4-ACT3** · manejando tranquilo · ACTING · entra en [PRODUCTO] | **Nanobanana:** ugc, iphone shot. El mismo hombre de c4-ACT0, sentado al volante de su auto de día, relajado, las dos manos en el volante. Plano medio desde el asiento del acompañante. No mira a cámara. no text. · **Veo:** Cámara fija. Él maneja tranquilo y afloja los hombros. No habla. Sin voz. · _j4: manejando. Sobre «volver a manejar tranquilo»._ |
| **c4-ACT4** · el almuerzo en familia · ACTING · entra en [PRUEBA SOCIAL] | **Nanobanana:** ugc, iphone shot. El mismo hombre de c4-ACT0, sentado a la mesa almorzando con su familia de día, se ríe. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él se ríe con los demás en la mesa. Nadie habla fuerte. Sin voz. · _j4: la cena en familia, pasada a ALMUERZO (nada de noche). Sobre «recuperó el descanso»._ |
| **c4-ACT5** · de viaje, tranquilo · ACTING · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. El mismo hombre de c4-ACT0, sentado en un avión de día, mira por la ventanilla tranquilo. Plano medio. No mira a cámara. no text. · **Veo:** Cámara fija. Él mira por la ventanilla, tranquilo, y apoya la cabeza en el respaldo. No habla. Sin voz. · _j4: el paciente en el avión. La caja del competidor que había en la bandeja NO se repone: el cierre ya lleva el close-up del frasco (PRODUCT del banco)._ |

### LA ENVOLTURA

`[UGC, FEMALE, 50, ARGENTINIAN.] Audioline: "<lo que dice> <relleno>" … audio sin microfono, voz no aislada.` La doctora se genera **sobre verde** para el croma (`/croma-pip`).

### OJO ⚠

Los fondos son el **acting del paciente** (c4-ACT0…5 + ACT2b, en «B-ROLL A GENERAR»; ACT0 el gimnasio y ACT2b la consulta, agregados el 27-09 porque en j4 son VIDEO): la cena pasa a **almuerzo** y la caja del competidor en el avión no se repone. Placas DÍA 0 / SEMANA 1 / DÍA 20 en edición.

---

## R67 · c5 · 5 · de j5 — Especialista "nada lo calma más rápido" (circulación + urgencia)

Referencia **j5** · clip de 8 s. · **10 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/j5.jpg`_ — j5 @ 4 s · especialista ~60 a cámara (camisa celeste, pared blanca con planta) con la caja del competidor en la mano → frasco Mentra desde que la voz lo nombra; b-roll 3D a pantalla completa + las cápsulas en la mano (c5-CAPS).

### PROMPT DE IMAGEN (Nanobanana) — ESPECIALISTA

```
ugc, iphone shot. Especialista argentino 60 años, pelo canoso corto, camisa celeste, de pie de día frente a una pared blanca con una planta colgante. Plano medio corto a la altura de los ojos. Mira a cámara, convencido. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — ESPECIALISTAFRASCO · derivada

```
Sobre «Especialista»: mismo hombre, mismo encuadre y misma luz, ahora sostiene un frasco de gotero Mentra cerrado en la mano, a la altura del pecho. Mira a cámara.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 10 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Especialista | HOOK | **≈8,6 s** habla · 115 fonemas |
| 2 | Especialista | DOLOR 1/2 | **≈8,4 s** habla · 112 fonemas |
| 3 | Especialista | DOLOR 2/2 | **≈8,4 s** habla · 112 fonemas |
| 4 | Especialista | SEMILLA DE CONSECUENCIA | **≈8,4 s** habla · 112 fonemas |
| 5 | Especialista | SEMILLA DE CONSECUENCIA + PRODUCTO | **≈8,6 s** habla · 114 fonemas |
| 6 | Especialista | PRODUCTO 1/2 | **≈8,5 s** habla · 113 fonemas |
| 7 | Especialista | PRODUCTO 2/2 | **≈8,7 s** habla · 116 fonemas |
| 8 | Especialista | PRUEBA SOCIAL | **≈8,4 s** habla · 112 fonemas |
| 9 | Especialista | PRUEBA SOCIAL + OFERTA | **≈8,7 s** habla · 116 fonemas |
| 10 | Especialista | OFERTA | **≈8,5 s** habla · 113 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,6 s · HOOK**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Nada calma el zumbido en el oído más rápido que un buen trabajo sobre la circulación, y te explico por qué. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR 1/2**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Porque ese pitido nace en una zona del oído que quedó cerrada, con poca oxigenación, un nervio sobreexcitado que lleva años disparado. **Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR 2/2**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Y ni las cápsulas ni las terapias de sonido llegan ahí. **Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. De verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · SEMILLA DE CONSECUENCIA**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "La mayoría de los suplementos para el oído vienen en cápsulas que pasan horas en el estómago y pierden la mitad de su potencia por el camino." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · SEMILLA DE CONSECUENCIA + PRODUCTO · imagen: EspecialistaFrasco**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Así no se mueve. Mentra se salta todo eso: es sublingual, entra por la mucosa directo a la sangre. **Y te lo digo con conocimiento de causa. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,5 s · PRODUCTO 1/2 · imagen: EspecialistaFrasco**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Con 7 activos, ginkgo, que ayuda a reabrir la circulación de la zona; melisa, que ayuda a relajar el nervio sobreexcitado; **Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,7 s · PRODUCTO 2/2 · imagen: EspecialistaFrasco**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "y vitaminas, en las proporciones justas. Unas gotas a la mañana y a la noche. **Es algo que casi nadie te explica. Eso es lo que quiero que entiendas. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · PRUEBA SOCIAL · imagen: EspecialistaFrasco**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Lo que veo en la gente que entiende que la clave es la circulación real del oído es que en unas semanas el zumbido les pesa cada vez menos. **Es real.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,7 s · PRUEBA SOCIAL + OFERTA · imagen: EspecialistaFrasco**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Más de 5.000 personas ya lo usan. 15 gotas a la mañana y 15 a la noche. **Y esto le pasa a muchísima gente. Lo digo con total tranquilidad. Posta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**10 · ≈8,5 s · OFERTA · imagen: EspecialistaFrasco**
```
[UGC, MALE, 55, ARGENTINIAN.] Audioline: "Hoy 2x1 con envío gratis y 60 días de garantía. La oferta se agota rápido: link abajo. **Lo digo con total tranquilidad. Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 1

| plano | prompts |
|---|---|
| **c5-CAPS** · las cápsulas que se pierden en el estómago · ACTING · entra en [SEMILLA DE CONSECUENCIA] | **Nanobanana:** ugc, iphone shot. Close-up de las manos de un hombre de 60 años volcando cápsulas de un frasco genérico sin etiqueta en la palma, sobre una mesa de madera de día. No mira a cámara. no text. · **Veo:** Cámara fija. Las cápsulas caen del frasco a la palma abierta. Sin voz. · _j5 ~72 s: las cápsulas volcadas en la mano (VIDEO, manos que se mueven → se genera, nunca foto). Faltaba en la lista. Sobre «vienen en cápsulas que pasan horas en el estómago». Frasco genérico, nunca el de la competencia._ |

### LA ENVOLTURA

`[UGC, MALE, 55, ARGENTINIAN.] Audioline: "<lo que dice> <relleno>" … audio sin microfono, voz no aislada.`

### OJO ⚠

El guión pide especialista (_«lo que veo en la gente»_): **manda el guión** y el 3D de la referencia entra como b-roll del banco. Fuera: la calle.

---

## R67 · c6 · 6 · de j6 — Testimonio del esposo · bruxismo / mandíbula

Referencia **j6** · FACELESS: 12 clips mudos + una lectura de VO. · **12 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r66-r67/j6.jpg`_ — j6 @ 4 s · la esposa en casa; el esposo sólo se oye.

### CLIPS MUDOS A GENERAR · 12 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · la mandíbula apretada** · [HOOK] plano A | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, sweater crema, sentada frente a la computadora de día, detrás una ventana y plantas, aprieta la mandíbula concentrada. Primer plano. No mira a cámara. no text. · **Veo:** Static camera. She clenches her jaw and rubs it with two fingers. No dialogue. |
| **02 · la mandíbula en 3D** · [HOOK] plano B | **Nanobanana:** Close-up 3D anatómico de la articulación de la mandíbula junto al oído, con un foco rojo en la articulación. Render 3D médico vertical 9:16, fondo oscuro liso. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in as the red spot pulses at the jaw joint. No text, no dialogue. |
| **03 · la cabeza entre las manos** · [DOLOR] plano A | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, sweater crema, ahora sentada en el sillón del living de día, manta tejida, detrás una lámpara, se toma la cabeza. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She presses her temples and closes her eyes. No dialogue. |
| **04 · se aísla de la charla** · [DOLOR] plano B | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, sweater crema, ahora sentada a la mesa del comedor con su familia de día, detrás un aparador, callada mientras charlan. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. The others talk and laugh; she stares at her plate, silent. No dialogue. |
| **05 · acostada de mal humor** · [SEMILLA DE CONSECUENCIA] plano A | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, sweater crema, ahora acostada en su cama de día, detrás la mesa de luz, fastidiada, mano en la oreja. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She turns over in bed, annoyed, hand on her ear. No dialogue. |
| **06 · el oído tenso en 3D** · [SEMILLA DE CONSECUENCIA] plano B | **Nanobanana:** Close-up 3D anatómico del oído y la mandíbula, la zona tensa en rojo. Render 3D médico vertical 9:16, fondo oscuro liso. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in toward the tense red area. No text, no dialogue. |
| **07 · el frasco en su mano** · [PRODUCTO] plano A | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, sweater crema, ahora de pie en la cocina de día, detrás alacenas, sostiene un frasco de gotero Mentra cerrado. Primer plano. No mira a cámara. · **Veo:** Static camera. She turns the closed bottle in her hand, reading it. No dialogue. |
| **08 · el riego que vuelve** · [PRODUCTO] plano B | **Nanobanana:** Close-up 3D anatómico del oído con un anillo verde brillante en los vasos que se abren. Render 3D médico vertical 9:16, fondo oscuro liso. Nadie en cuadro. Sin texto. · **Veo:** Slow push-in as the green ring brightens and the vessels open. No text, no dialogue. |
| **09 · concentrada otra vez** · [PRUEBA SOCIAL] plano A | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, sweater crema, de nuevo sentada frente a la computadora de día, detrás la ventana y plantas, trabaja tranquila y sonríe. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She types calmly and smiles to herself. No dialogue. |
| **10 · de vuelta en la charla** · [PRUEBA SOCIAL] plano B | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, sweater crema, de nuevo sentada a la mesa del comedor con su familia de día, detrás el aparador, se ríe. Plano medio. No mira a cámara. no text. · **Veo:** Static camera. She laughs and talks with her family. No dialogue. |
| **11 · sonríe con el frasco** · [PRUEBA SOCIAL + OFERTA] plano A | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño a los hombros, sweater crema, ahora sentada junto a la ventana del living de día, detrás una planta, sonríe con un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara. · **Veo:** Static camera. She smiles and lifts the bottle slightly toward the camera. No dialogue. |
| **12 · el frasco en primer plano** · [PRUEBA SOCIAL + OFERTA] plano B | **Nanobanana:** Close-up de un frasco de gotero Mentra con el gotero afuera y líquido rosa, sobre una mesa de madera con luz de día. Nadie en cuadro. · **Veo:** Static camera. Soft daylight moves across the bottle. No dialogue. |

### EL VO — una sola lectura, corrida (sin «Corte.»)

```
El estrés le pegó a mi esposa en el lugar menos pensado: la mandíbula. Apretaba los dientes sin darse cuenta, y eso le terminó desatando un zumbido en el oído.

Ese pitido constante la estaba volviendo loca. No podía concentrarse, se aislaba de las charlas, se le cayó la energía. Verla así, de un día para el otro, fue desesperante.

Y cuanta más tensión acumulaba, peor: la mandíbula apretada mantenía esa zona del oído tensa y el ruido no aflojaba.

Todo cambió cuando empezó con Mentra, un gotero sublingual con 7 activos que ayudan a relajar esa tensión y a mejorar el riego al oído. Unas gotas a la mañana y a la noche, directo a la sangre.

Con las semanas, ese pitido le fue bajando bastante, y recuperó la concentración, el buen humor y la tranquilidad. Volvió a ser la de antes.

Y como ella, más de 5.000 personas. 15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Tocá el link abajo.
```

### LA ENVOLTURA

No es avatar: la **esposa** en acting (misma persona escrita entera en cada prompt) + 3D de oído/mandíbula, todos mudos. La voz del **esposo** (55) se genera entera de una vez, sin «Corte.» ni relleno.

### OJO

Fuera: la calle de la referencia (pasa a interior) y el paquete del competidor (→ frasco Mentra).

---

## ESTADO DE LOS CONTROLES

### En verde (qa_reno, 26-09)

- **R66** — qa_tanda 8/8 · qa_cruzado · sync_bloques · qa_prompts_imagen 21/21 · qa_coherencia 6/6.
- **R67** — qa_tanda 8/8 · qa_cruzado · sync_bloques · qa_prompts_imagen 22/22 · qa_coherencia 6/6.
- Clip de 8 s declarado en el spec (`"clip_s": 8`): cada bloque termina en punto (salvo 3 oraciones que solas no entran en 8 s); el control exige relleno —sólo hasta el mínimo— en todo audioline de menos de 105 fonemas.
- Declarado y a la vista en cada corrida: `EXCEPCIÓN DECLARADA` (bases · dinámica · gemelos · largo), `TEXTO DEL CLIENTE`, `LÉXICO DECLARADO` (dosis, 5.000, «riego»).

