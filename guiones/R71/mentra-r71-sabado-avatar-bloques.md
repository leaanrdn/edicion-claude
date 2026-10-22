# R71 SABADO 6 — imágenes y bloques

> **Guión:** `mentra-r71-sabado-6.md`.

## Cómo se llama cada cosa

| nombre | qué es | se pide así |
|---|---|---|
| **bloque Lalanne** | el tramo del arco (HOOK MIEDO · DOLOR · SEMILLA · PRODUCTO · PRUEBA · OFERTA). Puede abarcar **varios** clips. | «el bloque Lalanne de DOLOR» |
| **bloque de guión** | una línea `` `[ETIQUETA]` texto `` del `.md` del guión: **sólo lo que se dice**. Un bloque de guión = **un clip**. | «el bloque de guión de HOOK 1/2» |
| **bloque de producción** · *bloque Veo* · *bloque Veo 3.1* | el pegable completo: `[UGC, …]` + `Audioline:` + `Expresiones:` + `ACCENT:` (+ `At '…'` si lleva acción). **Los tres nombres son lo mismo.** | «el bloque de producción de c5» |
| **prompt de imagen** · *prompt Nanobanana* | el `ugc, iphone shot. …` que genera el **opening frame** del clip. | «el prompt de imagen de la c2» |
| **prompt de Veo** | el **movimiento** del clip, aparte del bloque de producción. | «el prompt de Veo del hook» |
| **audioline** | sólo la línea `Audioline: "…"` de adentro del bloque de producción. | «el audioline del CTA» |
| **relleno** | lo que va **después del `Corte.`** dentro del audioline: el motor lo dice y el trim lo corta. | «el relleno de PRUEBA SOCIAL» |

Doc de bloques de **R71** (RENOVADA 6 · G7-G12 · UGC con IA · videos visuales). Texto **verbatim** del `.docx` del cliente: **G7, G9, G10, G11 y G12 SIN voz** (textos en pantalla + música de su referencia); **sólo G8 CON voz**, cortada en bloques de **8 s** (formato silencio).

⚠ **Las 6 referencias son de la competencia (parche Tinicalm by Floravance):** en ningún prompt va el parche, el sobre ni el gesto de pegarlo detrás de la oreja — el producto es siempre el **frasco de gotero Mentra**. Fuera también el botón «Pídelo en Floravance.com» y el rótulo «Dr.MD.».

Planos, tiempos y estilo: la AUDITORÍA 02-10 (`Downloads/R71/_referencias/_auditoria/Gn.md`) para G7-G10; G11 y G12 sin auditoría → análisis del sistema (`_analisis/`) + lectura de cuadros por Gemini (03-10). Todos los cortes de las 6 son SECOS; ninguna lleva transiciones.

Fuera de la referencia: toda escena de NOCHE (la cama pasa a siesta de día) y los exteriores (sendero y jardín pasan a una galería o un pasillo con plantas).


---

## 1 · de G7 — Médico «Si tenés un zumbido en el oído, prestá atención» (sin voz, textos en pantalla)

> Referencia `G7`: **SIN voz**. 8 planos a pantalla completa, cortes SECOS: médico de quirófano se señala la oreja · el mismo en el consultorio con el frasco · imagen fundida gotero + oído en 3D · cabeza translúcida en 3D · siesta · camina feliz · el frasco en el living · endcard animada. Un texto del cliente por plano, con el estilo de G7 (Poppins negrita blanca, contorno negro, sin caja, altura por plano).

**LOS 8 PLANOS DE G7, UNO POR CLIP (plano a plano; planos, tiempos y estilo de la AUDITORÍA 02-10 `Downloads/R71/_referencias/_auditoria/G7.md`): 7 VIDEO a generar + 1 IMAGEN fija (la endcard)** — todos mudos, SIN voz: la pieza son los textos del cliente en pantalla + la música de G7. «Filmado por otro» = ACTING sin lipsync (los que miran a cámara, boca cerrada). Personas de la ref (sexo y edad del análisis), argentinas, de día y puertas adentro. Adaptado: el sobre y el parche Tinicalm pasan a «frasco de gotero Mentra»; el gesto de llevarse el parche detrás de la oreja pasa a mostrar el frasco o al gotero afuera junto al mentón (boca cerrada, cero gotas); la siesta reemplaza al sueño de noche; el sendero florido pasa a una galería vidriada con plantas.

> **Edición (de la referencia, auditoría 02-10):** **textos** en Poppins negrita BLANCA con contorno negro, sin caja, una frase por plano, quieta, 2 líneas; ALTURA por plano como en G7: y≈0,24 en los clips 01, 04 y 05 · y≈0,40 en el 03 (sobre la mano) · y≈0,68 en el 07 (bajo la cara); sin texto en el 02, el 06 ni la endcard. **Cortes:** los 7, SECOS (`fx --every 0 --solo-apertura`), sin zooms. **Música:** la de G7 (`_musica.json`), crece hacia el cierre.

### ▸ Clip **01 · el médico de quirófano se señala la oreja** — `[TEXTO 1]` — **VIDEO** · ref 0,00-3,10 s · estilo ref: filmado por otro, médico con gorro y ropa quirúrgica, de pie, de frente, mira a cámara, serio, se señala la oreja con el índice, quirófano al fondo · TEXTO EN PANTALLA: «Si tenés un zumbido en el oído, prestá atención.» (y≈0,24)

`Nanobanana Pro:` `ugc, iphone shot. Médico argentino 40 años, gorro y ambo quirúrgico celeste, de pie en un quirófano, mira a cámara, serio, se señala la oreja con el índice. Luz fría de día. Plano medio. no text.`

`Veo 3.1:` `Static camera. He points to his ear with his index finger, looking at the camera, serious. Mouth closed. No dialogue.`

### ▸ Clip **02 · el mismo médico, en el consultorio, con el frasco** — `[SIN TEXTO]` — **VIDEO** · ref 3,10-5,53 s · estilo ref: filmado por otro, el mismo médico en un consultorio de otorrino, de frente, mira a cámara, serio → sonrisa leve, con el parche y el sobre (acá el frasco; en la ref se lleva el parche detrás de la oreja: acá NO). Sin texto: el «Un parche que se coloca detrás de la oreja» de la ref no pasa.

`Nanobanana Pro:` `ugc, iphone shot. El mismo médico argentino 40 años, ahora con bata blanca, de pie en su consultorio de otorrino, mira a cámara, sonrisa leve; sostiene un frasco de gotero Mentra cerrado a la altura del pecho. Plano medio.`

`Veo 3.1:` `Static camera. He raises the Mentra bottle toward the camera with a slight smile. Mouth closed. No dialogue.`

### ▸ Clip **03 · el gotero y el oído que se calma (imagen fundida)** — `[TEXTO 2]` — **VIDEO** · ref 5,53-8,70 s · estilo ref: render 3d médico, UNA imagen fundida (foto arriba, anatomía abajo, sin costura): en la ref una mano presiona el parche detrás de la oreja (acá el gotero afuera junto al mentón); el nervio pasa de naranja inflamado a VERDE sano hacia 8,2 s · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (y≈0,40)

`Nanobanana Pro:` `Imagen fundida: arriba, hombre argentino 45 años sentado de perfil, tranquilo, no mira a cámara, sostiene el gotero de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada; abajo, render 3D del oído, nervio naranja inflamado.`

`Veo 3.1:` `Static camera. The orange inflamed nerve slowly turns healthy green while he holds the dropper still, mouth closed, no drops falling. No dialogue.`

### ▸ Clip **04 · la cabeza translúcida: la sangre sube al oído (3D)** — `[TEXTO 3]` — **VIDEO** · ref 8,70-11,87 s · estilo ref: render 3d médico, cabeza translúcida de perfil con el cerebro y el nervio en rojo, partículas de colores hacia el oído (en la ref nacen en un parche en el cuello: acá suben por los vasos) · TEXTO EN PANTALLA: «No lo elimina. Sí lo reduce.» (y≈0,24)

`Nanobanana Pro:` `Render 3D médico realista vertical: cabeza humana translúcida de perfil, cerebro y nervio auditivo en rojo, partículas de colores que suben por los vasos del cuello hacia el oído, fondo violeta oscuro. Sin texto.`

`Veo 3.1:` `Slow push-in as the colored particles flow up the neck vessels into the ear and the red nerve softens to a calm glow. No text, no dialogue.`

### ▸ Clip **05 · la siesta plácida** — `[TEXTO 4]` — **VIDEO** · ref 11,87-15,03 s · estilo ref: filmado por otro, close-up de un hombre durmiendo de costado, sereno, luz cálida tenue (en la ref de noche: acá siesta de día) · TEXTO EN PANTALLA: «¿Te imaginás todas tus noches en silencio?» (y≈0,24)

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 55 años, barba gris, acostado de costado, dormido, plácido, no mira a cámara; siesta de día, persiana a medio bajar, luz cálida. Close-up a la altura de la almohada. no text.`

`Veo 3.1:` `Static camera. He sleeps peacefully, breathing slowly. No dialogue.`

### ▸ Clip **06 · camina feliz hacia cámara** — `[SIN TEXTO]` — **VIDEO** · ref 15,03-19,10 s · estilo ref: filmado por otro, hombre con polo azul oscuro en un sendero florido, de frente, mira a cámara, feliz; baja la vista ~16 s y mira arriba ~18 s (el sendero pasa a una galería vidriada con plantas, puertas adentro). Sin texto: el «VOLVER A ESCUCHAR EL SILENCIO» de la ref no está en el texto del cliente de G7.

`Nanobanana Pro:` `ugc, iphone shot. El mismo hombre argentino 55 años, barba gris, polo azul oscuro, de pie, camina hacia cámara por una galería vidriada con plantas; mira a cámara, feliz. Luz de día. Plano americano. no text.`

`Veo 3.1:` `Static camera. He walks toward the camera, glances down, then looks up smiling. Mouth closed. No dialogue.`

### ▸ Clip **07 · el frasco en la mano, en el living** — `[TEXTO 5]` — **VIDEO** · ref 19,10-23,17 s · estilo ref: filmado por otro, hombre con polo negro de pie en el living, de frente, mira a cámara, muy feliz, con el parche en una mano y el sobre en la otra (acá el frasco) · TEXTO EN PANTALLA: «Tocá el botón de MÁS INFORMACIÓN y conseguí el tuyo.» (y≈0,68, bajo la cara)

`Nanobanana Pro:` `ugc, iphone shot. El mismo hombre argentino 55 años, barba gris, polo negro, de pie en el living, mira a cámara, muy feliz; sostiene un frasco de gotero Mentra cerrado a la altura del pecho. Plano medio.`

`Veo 3.1:` `Static camera. He raises the Mentra bottle slightly and smiles at the camera. Mouth closed. No dialogue.`

### ▸ Clip **08 · placa final con el producto (endcard)** — `[TEXTO 6]` — **IMAGEN fija** · ref 23,17-30,73 s (7,6 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque (fondo quieto; se mueven los textos y el producto): título dorado, lista con checks, botón y píldora con una mano que toca · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». El botón «Pídelo en Floravance.com» de la ref NO va.

> ⚠ Regla del endcard (01-10): ESA placa con los textos ADENTRO. Movimiento en EDICIÓN como en G7: título ~0,3 s, lista ~2,5-4 s, píldora con la mano ~5,5 s que toca.

`Nanobanana Pro:` `Placa de diseño gráfico 9:16: bosque verde con musgo y sol entre los troncos; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.`


---

## 2 · de G8 — Testimonio + Día 30 (selfies → selfie en la cocina)

> Referencia `G8` (auditoría 02-10): 0-7,23 s selfies MUDAS (en la cama con el producto · el gotero · acostado cansado, de NOCHE en la ref → de día); **7,23-17,30 s el mismo hombre HABLA en selfie, de pie en la cocina con alacenas de madera, taza de café en la mano** (es la VOZ del cliente: los dos bloques); endcard 17,30-24,87 s. **Carteles** (texto del cliente): «Lo que me ayudó a bajar el zumbido en el oído después de años.» blanco regular con contorno negro, sin caja, 2 líneas, arriba (y 0,19-0,28), FIJO de 0 a 7,1 s cruzando 3 cortes · «DÍA 30.» blanco NEGRITA grande con contorno negro, arriba de la cabeza (x 0,33-0,67, y 0,21-0,27), de 7,23 a 17,30 s. **Subtítulo** sólo sobre el a-roll: CAJA BLANCA redondeada con texto NEGRO, trozos de 1-2 líneas, sin karaoke, altura FIJA y≈0,78 (sobre la mano con la taza, nunca sobre la cara). Cortes SECOS. Música de G8 (tensa → cálida). Mismo texto que R70-c2 (G2): otro hombre, otra cocina.


### ▸ Imagen **CocinaTaza** (madre)

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino 48 años, camisa de jean, de pie en su cocina con alacenas de madera, mira a cámara, feliz, taza de café en la mano. Luz de día. Plano medio corto. no text.`


▸ **a-roll: CocinaTaza**
**[DOLOR + PRUEBA]** `[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "De noche, ese zumbido en el oído se hacía más fuerte y no me dejaba dormir. 30 días con Mentra y por fin descanso como hacía años que no. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: CocinaTaza**
**[PRODUCTO + OFERTA]** `[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "Es un gotero sublingual; te dejo el link abajo. Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Es un punto clave." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.`

### B-ROLL de la pieza (4)

**▸ c2-P01-SELFIE-CAMA · selfie en la cama acercando el frasco** (madre) — entra en [DOLOR + PRUEBA]

> **estilo:** SELFIE

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino 48 años, remera blanca, sentado en la cama, mira a cámara, serio, boca cerrada; acerca un frasco de gotero Mentra cerrado al lente. Dormitorio de día con televisor. Plano cercano.`

`Veo 3.1:` `Static camera. He brings the Mentra bottle close to the lens, then pulls it back, serious. Mouth closed. No dialogue.`

> ⚠ G8 plano 1 (auditoría 02-10): en la ref va en 0,00-2,40 s · pantalla completa · VIDEO selfie (en la ref muestra el sobre con el parche: acá el frasco). Cartel «Lo que me ayudó a bajar el zumbido en el oído después de años.» de 0 a 7,1 s (cruza los 3 primeros planos).

**▸ c2-P02-SELFIE-GOTERO · selfie: el gotero afuera con el líquido rosa** (derivada de c2-P01-SELFIE-CAMA) — entra en [DOLOR + PRUEBA]

> **estilo:** SELFIE

`Nanobanana Pro:` `Sobre «c2-P01-SELFIE-CAMA»: gotero de Mentra con líquido rosa en la mano, junto al mentón.`

`Veo 3.1:` `Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue.`

> ⚠ G8 plano 2 (auditoría 02-10): en la ref va en 2,40-4,07 s · VIDEO selfie (en la ref se lleva el parche detrás de la oreja: acá el gotero afuera, nada se aplica; la pipeta nunca a la boca). El cartel del hook sigue encima.

**▸ c2-P03-CANSADO · acostado, se frota la cara y los ojos** (madre) — entra en [DOLOR + PRUEBA]

> **estilo:** SELFIE

`Nanobanana Pro:` `ugc, iphone shot. El mismo hombre argentino 48 años, remera blanca, acostado boca arriba, cansado y molesto, se frota la cara y los ojos, no mira a cámara. Dormitorio de día, cortinas cerradas, luz tenue. Plano cercano cenital. no text.`

`Veo 3.1:` `Static camera. He rubs his face and eyes, tired and annoyed. No dialogue.`

> ⚠ G8 plano 3 (auditoría 02-10): en la ref va en 4,07-7,23 s · VIDEO (en la ref de NOCHE y con el parche detrás de la oreja: acá de día con las cortinas cerradas, sin parche). El cartel del hook sigue encima hasta 7,1 s.

**▸ c2-P05-ENDCARD · placa final con el producto (endcard)** (madre) — entra en [PRODUCTO + OFERTA]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Placa de diseño gráfico 9:16: bosque verde con sol entre las hojas; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.`

> ⚠ G8 plano 5 (auditoría 02-10): en la ref va en 17,30-24,87 s · IMAGEN fija: endcard ANIMADA en edición (la misma que G7: título ~0,4 s, lista ~2,4-3,9 s, botón ~4,4 s, píldora con la mano ~5,4 s). Textos del cliente ADENTRO; el botón «Pídelo en Floravance.com» NO va.


---

## 3 · de G9 — Médico «Si tenés un pitido en el oído, prestá atención» (sin voz, textos en pantalla)

> Referencia `G9`: **SIN voz**. 8 planos (el 3 en pantalla dividida arriba/abajo, costura difuminada a y≈0,53) + endcard, cortes SECOS. Casi el mismo video que G7 (c1): otro médico, otro paciente.

**LOS 8 PLANOS DE G9, UNO POR CLIP (plano a plano; planos, tiempos y estilo de la AUDITORÍA 02-10 `Downloads/R71/_referencias/_auditoria/G9.md`): 8 VIDEO a generar (el plano 3 es PANTALLA DIVIDIDA = 2 clips) + 1 IMAGEN fija (la endcard)** — todos mudos, SIN voz: textos del cliente en pantalla + la música de G9. «Filmado por otro» = ACTING sin lipsync (boca cerrada). Casi el mismo video que G7 (c1): acá OTRO médico (55, canoso, bata → ambo verde) y OTRO paciente (65, calvo). Adaptado: sobre y parche Tinicalm → «frasco de gotero Mentra»; el parche detrás de la oreja → el gotero afuera junto al mentón (boca cerrada, cero gotas); la siesta reemplaza la noche; el jardín pasa a un pasillo con macetas.

> **Edición (de la referencia, auditoría 02-10):** **textos** (frase propia por plano) en Poppins negrita BLANCA con contorno negro, sin caja: y≈0,24 en 01, 04 y 05 · y≈0,40 en el 03 (ARRIBA de la costura, sin cruzarla) · y≈0,69 en el 07 (sobre el torso); sin texto en el 02, el 06 ni la endcard. **Plano 3 = pantalla dividida ARRIBA/ABAJO**, costura a y≈0,53 DIFUMINADA (sin línea): arriba 03a, abajo 03b. **Cortes:** los 7, SECOS, sin zooms. **Música:** la de G9 (`_musica.json`).

### ▸ Clip **01 · el médico de bata con el frasco en alto** — `[TEXTO 1]` — **VIDEO** · ref 0,00-3,10 s · estilo ref: filmado por otro, médico con bata blanca en el consultorio, de frente, mira a cámara, serio → sonrisa leve; sube el parche con una mano y tiene el sobre en la otra (acá: sube el frasco) · TEXTO EN PANTALLA: «Si tenés un pitido en el oído, prestá atención.» (y≈0,24)

`Nanobanana Pro:` `ugc, iphone shot. Médico argentino 55 años, pelo canoso corto, bata blanca, de pie en su consultorio, mira a cámara, serio; sostiene en alto un frasco de gotero Mentra cerrado. Luz fría de día. Plano medio.`

`Veo 3.1:` `Static camera. He lifts the Mentra bottle a little higher and his serious face turns into a slight smile. Mouth closed. No dialogue.`

### ▸ Clip **02 · el mismo médico, en el quirófano, con el frasco** — `[SIN TEXTO]` — **VIDEO** · ref 3,10-5,53 s · estilo ref: filmado por otro, el mismo médico con ropa quirúrgica VERDE en un quirófano, de frente, mira a cámara, serio → sonrisa; se pone el parche detrás de la oreja (acá NO: muestra el frasco). Sin texto: el «Un parche que se coloca detrás de la oreja» de la ref no pasa.

`Nanobanana Pro:` `ugc, iphone shot. El mismo médico argentino 55 años, ahora con ambo quirúrgico verde, de pie en un quirófano, mira a cámara, sonríe; muestra un frasco de gotero Mentra cerrado en la mano. Plano medio.`

`Veo 3.1:` `Static camera. He shows the Mentra bottle to the camera and smiles. Mouth closed. No dialogue.`

### ▸ Clip **03a · el gotero junto al mentón (arriba del split)** — `[TEXTO 2]` — **VIDEO** · ref 5,53-8,70 s · estilo ref: mitad de ARRIBA, una mano pega el parche detrás de la oreja (acá: hombre de perfil con el gotero afuera junto al mentón, boca cerrada, nada se aplica) · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (y≈0,40, arriba de la costura)

`Nanobanana Pro:` `ugc, iphone shot. Close-up de perfil de un hombre argentino 50 años, sentado, sereno, no mira a cámara; sostiene el gotero de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada. Fondo beige de día.`

`Veo 3.1:` `Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue.`

### ▸ Clip **03b · el oído de naranja a verde (abajo del split)** — `[TEXTO 2]` — **VIDEO** · ref 5,53-8,70 s · estilo ref: render 3d médico, mitad de ABAJO: corte anatómico del oído, el nervio pasa de naranja inflamado a VERDE sano hacia 7,9 s

`Nanobanana Pro:` `Render 3D médico realista del oído en corte, con el tímpano, los huesecillos y el nervio auditivo inflamados en naranja, fondo beige claro. Sin texto.`

`Veo 3.1:` `Static camera. The orange inflamed tissue slowly turns healthy green. No text, no dialogue.`

### ▸ Clip **04 · la cabeza translúcida: la sangre sube al oído (3D)** — `[TEXTO 3]` — **VIDEO** · ref 8,70-11,87 s · estilo ref: render 3d médico, cabeza translúcida de perfil con cerebro y nervio en rojo, partículas de colores (en la ref desde un parche en el cuello: acá suben por la sangre) · TEXTO EN PANTALLA: «No lo elimina. Sí lo reduce.» (y≈0,24)

`Nanobanana Pro:` `Render 3D médico realista: cabeza humana translúcida de perfil, cerebro y nervio auditivo en rojo, partículas doradas que suben por la sangre del cuello hacia el oído, fondo azul petróleo. Sin texto.`

`Veo 3.1:` `Slow push-in as golden particles rise through the neck into the ear and the red nerve calms to a soft glow. No text, no dialogue.`

### ▸ Clip **05 · la siesta** — `[TEXTO 4]` — **VIDEO** · ref 11,87-15,03 s · estilo ref: filmado por otro, close-up de un hombre mayor durmiendo, sereno, luz cálida (en la ref de noche: acá siesta de día) · TEXTO EN PANTALLA: «¿Te imaginás todas tus noches en silencio?» (y≈0,24)

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 65 años, calvo, acostado boca arriba, dormido, plácido, no mira a cámara; siesta de día, luz cálida entre las cortinas. Close-up desde el costado de la cama. no text.`

`Veo 3.1:` `Static camera. He sleeps deeply, breathing slowly. No dialogue.`

### ▸ Clip **06 · camina feliz hacia cámara** — `[SIN TEXTO]` — **VIDEO** · ref 15,03-19,10 s · estilo ref: filmado por otro, hombre con polo azul oscuro camina hacia cámara en un jardín florido, de frente, mira a cámara, feliz (el jardín pasa a un pasillo con macetas, puertas adentro). Sin texto: el «VOLVER A ESCUCHAR EL SILENCIO» de la ref no está en el texto del cliente de G9.

`Nanobanana Pro:` `ugc, iphone shot. El mismo hombre argentino 65 años, calvo, polo azul oscuro, de pie, camina hacia cámara por el pasillo de su casa con macetas florecidas; mira a cámara, feliz. Luz de día. Plano americano. no text.`

`Veo 3.1:` `Static camera. He walks toward the camera smiling. Mouth closed. No dialogue.`

### ▸ Clip **07 · el frasco en la mano, en el living** — `[TEXTO 5]` — **VIDEO** · ref 19,10-23,17 s · estilo ref: filmado por otro, el mismo hombre en el living, de frente, mira a cámara, muy feliz, con el parche y el sobre (acá el frasco) · TEXTO EN PANTALLA: «Tocá el botón de MÁS INFORMACIÓN y conseguí el tuyo.» (y≈0,69)

`Nanobanana Pro:` `ugc, iphone shot. El mismo hombre argentino 65 años, calvo, polo azul oscuro, de pie en el living, mira a cámara, muy feliz; sostiene un frasco de gotero Mentra cerrado junto al pecho. Luz de día. Plano medio.`

`Veo 3.1:` `Static camera. He holds up the Mentra bottle and laughs softly at the camera. Mouth closed. No dialogue.`

### ▸ Clip **08 · placa final con el producto (endcard)** — `[TEXTO 6]` — **IMAGEN fija** · ref 23,17-30,90 s (7,7 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque (fondo quieto; se mueven los textos y el producto) · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». El botón «Pídelo en Floravance.com» de la ref NO va.

> ⚠ Regla del endcard (01-10): ESA placa con los textos ADENTRO. Movimiento en EDICIÓN como en G9: título grande y bajo ~0,4 s que sube y se achica ~2,5 s; lista ~2,5-4 s; píldora con la mano ~5,1 s, crece y suelta ondas.

`Nanobanana Pro:` `Placa de diseño gráfico 9:16: claro de bosque con helechos y luz de mañana; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.`


---

## 4 · de G10 — «Me dijeron que aprenda a vivir con esto» + noches tranquilas (sin voz, textos en pantalla)

> Referencia `G10`: **SIN voz**. 5 planos (el 2 en pantalla dividida arriba/abajo, costura difuminada a y≈0,50) + endcard, cortes SECOS. Texto del hook en AMARILLO abajo, como la ref.

**LOS 5 PLANOS DE G10, UNO POR CLIP (plano a plano; planos, tiempos y estilo de la AUDITORÍA 02-10 `Downloads/R71/_referencias/_auditoria/G10.md`): 5 VIDEO a generar (el plano 2 es PANTALLA DIVIDIDA = 2 clips) + 1 IMAGEN fija (la endcard)** — todos mudos, SIN voz: textos del cliente en pantalla + la música de G10. «Filmado por otro» = ACTING sin lipsync (boca cerrada). Adaptado: sobre y parche Tinicalm → «frasco de gotero Mentra»; el parche detrás de la oreja → el gotero afuera junto al mentón; la pareja de noche → siesta de día.

> **Edición (de la referencia, auditoría 02-10):** **textos** (frase propia por plano) en tipografía CONDENSADA negrita con contorno negro, sin caja: texto 1 en AMARILLO, 3 líneas, ABAJO (y≈0,78, sobre el torso y el frasco, la cara libre) de 0 a 5,07 s · texto 3 BLANCO en lista, ARRIBA de la pareja (y≈0,26), entra y sale con el corte · texto 2 (en la ref el plano 3 no lleva texto) con el mismo estilo blanco, ARRIBA (y≈0,24). **Plano 2 = pantalla dividida ARRIBA/ABAJO**, costura a y≈0,50 DIFUMINADA: arriba 02a, abajo 02b, sin texto. **Cortes:** los 4, SECOS, sin zooms. **Música:** la de G10 (calma).

### ▸ Clip **01 · el médico con la banda de luz roja y el frasco** — `[TEXTO 1]` — **VIDEO** · ref 0,00-5,07 s · estilo ref: filmado por otro, médico con anteojos, bata y estetoscopio, de frente, mira a cámara, serio → sonrisa leve; sostiene una banda LED roja frente a cámara (la aparta ~2,7 s) y acerca el producto (acá el frasco), toma continua · TEXTO EN PANTALLA: «“Me dijeron que tenía que aprender a vivir con mi zumbido en el oído.”» (AMARILLO, abajo)

`Nanobanana Pro:` `ugc, iphone shot. Médico argentino 60 años, anteojos, bata blanca y estetoscopio, de pie en su consultorio, mira a cámara, serio; sostiene una banda de luz roja frente al lente y un frasco de gotero Mentra cerrado. Plano medio.`

`Veo 3.1:` `Static camera. He moves the red light band aside and brings the Mentra bottle close to the lens, with a slight smile. Mouth closed. No dialogue.`

### ▸ Clip **02a · el gotero junto al mentón (arriba del split)** — `[SIN TEXTO]` — **VIDEO** · ref 5,07-9,10 s · estilo ref: mitad de ARRIBA, una mano pega el parche detrás de la oreja (acá: hombre de perfil con el gotero afuera junto al mentón, boca cerrada, nada se aplica)

`Nanobanana Pro:` `ugc, iphone shot. Close-up de perfil de un hombre argentino 58 años, barba canosa, sentado, sereno, no mira a cámara; sostiene el gotero de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada. Fondo crema.`

`Veo 3.1:` `Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue.`

### ▸ Clip **02b · el oído de naranja a verde (abajo del split)** — `[SIN TEXTO]` — **VIDEO** · ref 5,07-9,10 s · estilo ref: render 3d médico, mitad de ABAJO: corte anatómico, el nervio pasa de naranja a VERDE hacia 7,9 s

`Nanobanana Pro:` `Render 3D médico realista del oído en corte, la cóclea y el nervio auditivo inflamados en naranja, fondo gris azulado. Sin texto.`

`Veo 3.1:` `Static camera. The orange inflamed cochlea and nerve slowly turn healthy green. No text, no dialogue.`

### ▸ Clip **03 · la sangre llega a la cóclea (3D)** — `[TEXTO 2]` — **VIDEO** · ref 9,10-12,37 s · estilo ref: render 3d médico, oreja y cuello en anatomía azul, partículas doradas hacia la cóclea en espiral (en la ref desde un parche celeste: acá por los vasos) · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (en la ref este plano no lleva texto)

`Nanobanana Pro:` `Render 3D médico realista: oreja y cuello en anatomía azul translúcida, partículas doradas que viajan por los vasos hacia la cóclea en espiral, fondo azul oscuro. Sin texto.`

`Veo 3.1:` `Slow push-in as golden particles travel through the vessels and swirl into the cochlea. No text, no dialogue.`

### ▸ Clip **04 · la pareja duerme abrazada, vista desde arriba (siesta)** — `[TEXTO 3]` — **VIDEO** · ref 12,37-17,43 s · estilo ref: filmado por otro, pareja mayor durmiendo abrazada, plano desde arriba, serenos (en la ref de noche: acá siesta de día) · TEXTO EN PANTALLA: «¿Te imaginás noches más tranquilas? · Con el pitido más bajo · Simplemente CALMA.» (arriba, y≈0,26)

`Nanobanana Pro:` `ugc, iphone shot. Pareja argentina de 70 años acostada, dormida abrazada, plácidos, ojos cerrados, no miran a cámara; siesta de día, sábanas blancas, luz suave. Plano cenital desde arriba de la cama. no text.`

`Veo 3.1:` `Static overhead camera. The couple sleeps peacefully, breathing slowly. No dialogue.`

### ▸ Clip **05 · placa final con el producto (endcard)** — `[TEXTO 4]` — **IMAGEN fija** · ref 17,43-25,10 s (7,7 s) · estilo ref: endcard ANIMADA (igual que G9) — placa de diseño gráfico sobre bosque · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». El botón «Pídelo en Floravance.com» de la ref NO va.

> ⚠ Regla del endcard (01-10): ESA placa con los textos ADENTRO. Movimiento en EDICIÓN como en G10: título grande y bajo ~0,6 s que sube y se achica ~2,6 s; lista ~2,6-3,8 s; píldora con la mano ~5,1 s, crece y suelta ondas.

`Nanobanana Pro:` `Placa de diseño gráfico 9:16: bosque de pinos con luz dorada de tarde; abajo, un frasco de gotero Mentra cerrado sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.`


---

## 5 · de G11 — «Pensé que sería para siempre» + absorción (sin voz, textos en pantalla)

> Referencia `G11` (SIN auditoría: análisis del sistema + lectura de cuadros por Gemini 03-10): **SIN voz**. 7 planos + endcard, cortes SECOS: médico examina el frasco · médico y paciente en la camilla · tres 3D (absorción sublingual · la sangre · el oído) · paciente en calma · endcard.

**LOS 7 PLANOS DE G11, UNO POR CLIP (plano a plano; G11 NO tiene auditoría: planos y tiempos del análisis del sistema `Downloads/R71/_referencias/_analisis/G11.md`, lo que se ve en cada uno de la lectura de cuadros por Gemini del 03-10 `_referencias/_f/g1112/_leer_frames.json`): 6 VIDEO a generar + 1 IMAGEN fija (la endcard)** — todos mudos, SIN voz: textos del cliente en pantalla + la música de G11. «Filmado por otro» = ACTING sin lipsync. Adaptado: el parche que el médico coloca y el que emite partículas pasan a las GOTAS debajo de la lengua (el texto del cliente: «Absorción sublingual»); el frasco de gotero Mentra reemplaza al sobre; nadie se pone nada detrás de la oreja.

> **Edición (de la referencia, medido por el sistema):** texto 1 BLANCO con contorno, sin caja, centrado a media altura (y≈0,64), 0-4,75 s · texto 2 en CAJAS NARANJAS por palabra (como el «Absorción transdérmica» de la ref), centrado (y≈0,50), 8,25-13,25 s · texto 3 (en la ref ese tramo no tiene cartel) blanco con contorno, y≈0,50 · texto 4 en MAYÚSCULA, blanco con contorno, y≈0,64, 17,25-22,75 s. El rótulo «Dr.MD.» de la ref NO va. **Cortes:** los 6, SECOS, sin zooms. **Música:** la de G11 (`_musica.json`), crece.

### ▸ Clip **01 · el médico examina el frasco** — `[TEXTO 1]` — **VIDEO** · ref 0,00-4,53 s · estilo ref: filmado por otro, médico con bata y estetoscopio, de pie, mira hacia abajo lo que tiene en las manos, póster de anatomía del oído detrás, luz fría de consultorio · TEXTO EN PANTALLA: «Pensé que mi zumbido en el oído sería para siempre…» (y≈0,64)

`Nanobanana Pro:` `ugc, iphone shot. Médico argentino 50 años, barba prolija, bata blanca y estetoscopio, de pie ante un póster del oído, mira hacia abajo, concentrado, no mira a cámara; examina un frasco de gotero Mentra en sus manos. Plano medio.`

`Veo 3.1:` `Static camera. He turns the Mentra bottle in his hands, reading the label, focused. Mouth closed. No dialogue.`

### ▸ Clip **02 · el médico le muestra el frasco al paciente en la camilla** — `[SIN TEXTO]` — **VIDEO** · ref 4,53-8,37 s · estilo ref: filmado por otro, el médico con guantes azules coloca un parche detrás de la oreja de un paciente ~42 recostado de perfil en el consultorio (acá NO se coloca nada: le muestra el frasco). Sin texto: el «Un parche al día detrás de la oreja» de la ref no pasa.

`Nanobanana Pro:` `ugc, iphone shot. El mismo médico argentino 50 años, guantes azules, de pie junto a un paciente acostado de perfil en la camilla; le muestra un frasco de gotero Mentra, atento; el paciente, tranquilo, no mira a cámara. Plano medio.`

`Veo 3.1:` `Static camera. The doctor shows the Mentra bottle to the patient, who nods calmly. No dialogue.`

### ▸ Clip **03 · las gotas debajo de la lengua pasan a la sangre (3D)** — `[TEXTO 2]` — **VIDEO** · ref 8,37-11,10 s · estilo ref: render 3d médico, un parche emite partículas brillantes que atraviesan las capas de la piel (acá: las gotas debajo de la lengua atraviesan la mucosa hacia la sangre) · TEXTO EN PANTALLA: «Absorción sublingual: entra directo a la sangre.» (cajas naranjas por palabra)

`Nanobanana Pro:` `Render 3D médico realista en corte: gotas rosadas debajo de la lengua que atraviesan la mucosa y entran a los vasos sanguíneos como partículas brillantes, fondo azul oscuro. Sin texto.`

`Veo 3.1:` `Slow push-in as the pink drops seep through the tissue under the tongue and glowing particles enter the blood vessels. No text, no dialogue.`

### ▸ Clip **04 · la sangre lleva los activos (3D)** — `[TEXTO 2]` — **VIDEO** · ref 11,10-13,40 s · estilo ref: render 3d médico, glóbulos rojos y partículas luminosas circulando dentro de un vaso sanguíneo (el texto 2 sigue encima) · SE GENERA (04-10, prompt vs prompt: el clip r64-c7 es un corte de oído con partículas multicolor hacia la cóclea, no el interior de un vaso con glóbulos y partículas doradas)

`Nanobanana Pro:` `Render 3D médico realista: interior de un vaso sanguíneo con glóbulos rojos y pequeñas partículas doradas luminosas que circulan, fondo rojo profundo. Sin texto.`

`Veo 3.1:` `Slow push-in along the vessel as red blood cells and golden particles flow past. No text, no dialogue.`


### ▸ Clip **05 · la sangre llega al oído (3D)** — `[TEXTO 3]` — **VIDEO** · ref 13,40-17,47 s · estilo ref: render 3d médico, cabeza transparente de perfil con el oído interno y los nervios, un flujo luminoso que nace en un parche detrás de la oreja (acá sube por los vasos del cuello) · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (en la ref este tramo no tiene cartel)

`Nanobanana Pro:` `Render 3D médico realista: cabeza transparente de perfil con el oído interno y el nervio auditivo, un flujo de luz dorada que sube por los vasos del cuello hasta el oído, fondo azul. Sin texto.`

`Veo 3.1:` `Slow push-in as the golden light flows up the neck vessels and fills the inner ear. No text, no dialogue.`

### ▸ Clip **06 · el paciente en calma** — `[TEXTO 4]` — **VIDEO** · ref 17,47-22,53 s · estilo ref: filmado por otro, hombre ~42 sentado y recostado en un sillón blanco de consultorio, cabeza hacia atrás, ojos cerrados, de perfil, tranquilo, «disfrutando del silencio» · TEXTO EN PANTALLA: «VOLVER A ESCUCHAR EL SILENCIO DE NUEVO.» (MAYÚSCULA, y≈0,64)

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 42 años, sentado y recostado en un sillón blanco de consultorio, cabeza hacia atrás, ojos cerrados, aliviado, de perfil, no mira a cámara. Luz de día. Plano medio. no text.`

`Veo 3.1:` `Static camera. He breathes out slowly with his eyes closed, relaxed. No dialogue.`

### ▸ Clip **07 · placa final con el producto (endcard)** — `[TEXTO 5]` — **IMAGEN fija** · ref 22,53-30,25 s (7,7 s) · estilo ref: endcard ANIMADA — el producto centrado sobre un bosque verde soleado con los textos publicitarios · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». Fuera «Tinicalm by Floravance», «Pérdida auditiva», «Efectivo y seguro».

> ⚠ Regla del endcard (01-10): ESA placa con los textos ADENTRO. Movimiento en EDICIÓN como las demás de la tanda (título, lista, píldora con la mano).

`Nanobanana Pro:` `Placa de diseño gráfico 9:16: bosque verde soleado con un arroyo; al centro, un frasco de gotero Mentra cerrado sobre una piedra con musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.`


---

## 6 · de G12 — Médico «Miles de personas hablan de esto» (sin voz, textos en pantalla)

> Referencia `G12` (SIN auditoría: análisis del sistema + lectura de cuadros por Gemini 03-10): **SIN voz**. 6 planos + endcard, cortes SECOS; todos los textos arriba, a la misma altura.

**LOS 6 PLANOS DE G12, UNO POR CLIP (plano a plano; G12 NO tiene auditoría: planos y tiempos del análisis del sistema `Downloads/R71/_referencias/_analisis/G12.md`, lo que se ve en cada uno de la lectura de cuadros por Gemini del 03-10 `_referencias/_f/g1112/_leer_frames.json`): 5 VIDEO a generar + 1 IMAGEN fija (la endcard)** — todos mudos, SIN voz: textos del cliente en pantalla + la música de G12. «Filmado por otro» = ACTING sin lipsync (boca cerrada). Casi el mismo video que G7 (c1): acá OTRO médico (50, en la sala de espera) y OTRO paciente. Adaptado: el disco del parche y el sobre → «frasco de gotero Mentra»; el hombre que se aplica el parche → el gotero afuera junto al mentón (boca cerrada, cero gotas); la pareja de noche → siesta de día.

> **Edición (de la referencia, medido por el sistema):** **textos** blancos, sin caja (los dos primeros sin contorno, el resto con contorno negro), 2 líneas centradas, TODOS ARRIBA a la misma altura (y≈0,24), uno por plano; sin texto en el clip 03 ni en la endcard. **Cortes:** los 5, SECOS, sin zooms. **Música:** la de G12 (`_musica.json`).

### ▸ Clip **01 · el médico se señala la oreja en la sala de espera** — `[TEXTO 1]` — **VIDEO** · ref 0,00-3,10 s · estilo ref: filmado por otro, hombre ~50 con bata blanca señala su oreja con el índice, mira a cámara, en la sala de espera de una clínica con pacientes sentados detrás · TEXTO EN PANTALLA: «Si tenés un zumbido en el oído, prestá atención.» (y≈0,24)

`Nanobanana Pro:` `ugc, iphone shot. Médico argentino 50 años, bata blanca, de pie en la sala de espera de una clínica con pacientes sentados detrás, mira a cámara, serio, se señala la oreja con el índice. Plano medio. no text.`

`Veo 3.1:` `Static camera. He points to his ear with his index finger, looking at the camera. Mouth closed. No dialogue.`

### ▸ Clip **02 · el mismo médico con el frasco** — `[TEXTO 2]` — **VIDEO** · ref 3,10-8,20 s · estilo ref: filmado por otro, el mismo médico en el consultorio, mira a cámara, sostiene un disco (el parche) cerca de la oreja y el sobre (acá: el frasco a la altura del hombro) · TEXTO EN PANTALLA: «Miles de personas ya están hablando de esto.» (y≈0,24)

`Nanobanana Pro:` `ugc, iphone shot. El mismo médico argentino 50 años, bata blanca, de pie en su consultorio, mira a cámara, seguro; muestra un frasco de gotero Mentra cerrado a la altura del hombro. Luz de día. Plano medio.`

`Veo 3.1:` `Static camera. He holds the Mentra bottle up near his shoulder and nods at the camera. Mouth closed. No dialogue.`

### ▸ Clip **03 · el hombre con el gotero junto al mentón** — `[SIN TEXTO]` — **VIDEO** · ref 8,20-11,30 s · estilo ref: filmado por otro, hombre ~55 que se aplica un parche detrás de la oreja, no mira a cámara (acá: el gotero afuera junto al mentón, boca cerrada, nada se aplica). Sin texto: el «Aplicación transdérmica» de la ref no pasa.

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 55 años, canoso, sentado en su living, de perfil, tranquilo, no mira a cámara; sostiene el gotero de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada. Plano medio corto.`

`Veo 3.1:` `Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue.`

### ▸ Clip **04 · la cabeza translúcida vista desde atrás (3D)** — `[TEXTO 3]` — **VIDEO** · ref 11,30-14,50 s · estilo ref: render 3d médico, cabeza y cuello translúcidos de espaldas/perfil, el cerebro, un parche circular detrás de la oreja y estelas de luz multicolor por el cuello (acá sin parche: las estelas suben por los vasos) · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (y≈0,24) · SE GENERA (04-10, prompt vs prompt: el clip r68-ad7 es de PERFIL con fondo violeta; el nuestro, de espaldas con fondo oscuro)

`Nanobanana Pro:` `Render 3D médico realista: cabeza y cuello translúcidos vistos desde atrás, el cerebro visible y estelas de luz multicolor que suben por los vasos del cuello hacia el oído, fondo oscuro. Sin texto.`

`Veo 3.1:` `Slow orbit as multicolored light trails rise through the neck vessels toward the ear. No text, no dialogue.`


### ▸ Clip **05 · la pareja duerme abrazada (siesta)** — `[TEXTO 4]` — **VIDEO** · ref 14,50-17,90 s · estilo ref: filmado por otro, pareja ~55 duerme abrazada en la cama, luz tenue de cabecera (en la ref de noche: acá siesta de día) · TEXTO EN PANTALLA: «¿Te imaginás todas tus noches en silencio?» (y≈0,24)

`Nanobanana Pro:` `ugc, iphone shot. Pareja argentina de 55 años acostada de costado, dormida, ella lo abraza; serenos, ojos cerrados, no miran a cámara; siesta de día, luz cálida de ventana. Plano medio a la altura de la cama. no text.`

`Veo 3.1:` `Static camera. The couple sleeps peacefully, breathing slowly. No dialogue.`

### ▸ Clip **06 · placa final con el producto (endcard)** — `[TEXTO 5]` — **IMAGEN fija** · ref 17,90-25,70 s (7,8 s) · estilo ref: endcard ANIMADA — el producto sobre un bosque frondoso con los textos publicitarios · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». Fuera «Tinicalm by Floravance», «Pérdida auditiva», «Efectivo y seguro».

> ⚠ Regla del endcard (01-10): ESA placa con los textos ADENTRO. Movimiento en EDICIÓN como las demás de la tanda (título, lista, píldora con la mano).

`Nanobanana Pro:` `Placa de diseño gráfico 9:16: bosque frondoso con troncos altos y luz verde; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.`


**Qué se genera:** c1 7 VIDEO + 1 IMAGEN · c2 2 bloques a-roll + 3 VIDEO (1 derivada) + 1 IMAGEN · c3 8 VIDEO + 1 IMAGEN · c4 5 VIDEO + 1 IMAGEN · c5 6 VIDEO + 1 IMAGEN · c6 5 VIDEO + 1 IMAGEN.

**Edición:** cortes SECOS en las 6 (`fx --every 0 --solo-apertura`), música de SU referencia (`Downloads/R71/_referencias/_musica.json`), carteles y subtítulo con el estilo de su referencia; las endcards se animan en edición.
