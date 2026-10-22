# R70 SABADO 6 — imágenes y bloques

> **Guión:** `mentra-r70-sabado-6.md`.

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

Doc de bloques de **R70** (RENOVADA 5 · G1-G6 · UGC con IA · videos visuales). Texto **verbatim** del `.docx` del cliente: **G1, G3 y G6 SIN voz** (textos en pantalla + música de su referencia); **G2, G4 y G5 CON voz**, cortada en bloques de **8 s** (formato silencio).

⚠ **Las 6 referencias son de la competencia (parche Tinicalm by Floravance):** en ningún prompt va el parche, el sobre ni el gesto de pegarlo detrás de la oreja — el producto es siempre el **frasco de gotero Mentra**. Fuera también el botón «Pídelo en Floravance.com» y «solo disponible en FLORAVANCE.COM».

Planos, tiempos y estilo de cada referencia: la AUDITORÍA 02-10 (`Downloads/R70/_referencias/_auditoria/Gn.md`), que manda sobre el análisis del sistema (`_analisis/Gn.md`). Todos los cortes de las 6 son SECOS; ninguna lleva transiciones.

Fuera de la referencia: toda escena de NOCHE (la cama pasa a siesta de día; la cámara de seguridad B/N, a cortinas cerradas de día) y el sendero exterior de G1 (pasa a un pasillo de la casa con plantas).


---

## 1 · de G1 — "Tiré a la basura todo lo que usaba" (sin voz, textos en pantalla)

> Referencia `G1`: **SIN voz** (el cliente: «solo texto en pantalla»). 7 planos a pantalla completa, cortes SECOS: médico con la banda de luz roja y el frasco · imagen fundida gotero + oído en 3D · cabeza translúcida en 3D · siesta · camina feliz · el frasco en el living · endcard animada. Un texto del cliente por plano, con el estilo de G1 (Poppins negrita blanca, contorno negro, sin caja, altura que cambia por plano).

**LOS 7 PLANOS DE G1, UNO POR CLIP (plano a plano; planos, tiempos y estilo de la AUDITORÍA 02-10 `Downloads/R70/_referencias/_auditoria/G1.md`): 6 VIDEO a generar + 1 IMAGEN fija (la endcard)** — todos mudos, SIN voz: la pieza son los textos del cliente en pantalla + la música de G1. Sin avatar hablante: «filmado por otro» = ACTING sin lipsync (los que miran a cámara, boca cerrada). Las personas son las de la ref (sexo y edad de la auditoría), argentinas, siempre de día y puertas adentro. Adaptado: el sobre y el parche Tinicalm pasan a «frasco de gotero Mentra»; el gesto de despegar/pegar el parche pasa al gotero afuera junto al mentón (boca cerrada, cero gotas; la pipeta nunca a la boca); la siesta reemplaza al sueño de noche; el sendero florido pasa a un pasillo de la casa con plantas.

> **Edición (de la referencia, auditoría 02-10):** **textos** en Poppins negrita BLANCA con contorno negro, sin caja, una frase por plano, quieta, 2-3 líneas centradas, sin palabras de color; la ALTURA cambia por plano como en G1: clip 01 y≈0,64 (sobre el frasco) · 02 y≈0,40 (sobre la unión) · 03 a 05 y≈0,24 (arriba de la cabeza) · 06 y≈0,69 (sobre el torso); el texto 4 va en MAYÚSCULA; sin texto en la endcard (los textos van ADENTRO de la placa). **Cortes:** los 6, SECOS (`fx --every 0 --solo-apertura`), sin zooms. **Música:** la de G1 (`_musica.json`), crece hacia el cierre.

### ▸ Clip **01 · el médico muestra el frasco** — `[TEXTO 1]` — **VIDEO** · ref 0,00-4,78 s · estilo ref: filmado por otro, médico con bata y estetoscopio, de pie, de frente, mira a cámara, serio; baja una banda de luz roja y acerca el producto (acá el frasco) hasta llenar el cuadro · TEXTO EN PANTALLA: «Tiré a la basura todo lo que usaba para mi zumbido en el oído.» (y≈0,64)

`Nanobanana Pro:` `ugc, iphone shot. Médico argentino 45 años, bata blanca, estetoscopio, de pie ante un póster del oído, mira a cámara, serio; sostiene una banda de luz roja y un frasco de gotero Mentra cerrado. Consultorio de día. Plano medio.`

`Veo 3.1:` `Static camera. He lowers the red light band and brings the Mentra bottle toward the lens until it fills the frame. Mouth closed. No dialogue.`

### ▸ Clip **02 · el gotero y el oído que se calma (imagen fundida)** — `[TEXTO 2]` — **VIDEO** · ref 4,78-7,97 s · estilo ref: render 3d médico, UNA imagen fundida sin costura: arriba close-up de perfil de un hombre (en la ref despega el parche detrás de la oreja: acá el gotero afuera junto al mentón), abajo el oído en corte; el nervio pasa de naranja inflamado a VERDE sano a ~7,2 s · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (y≈0,40)

`Nanobanana Pro:` `Imagen fundida: arriba, hombre argentino 50 años sentado de perfil, sereno, no mira a cámara, sostiene el gotero de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada; abajo, render 3D del oído, nervio naranja inflamado.`

`Veo 3.1:` `Static camera. The orange inflamed nerve slowly turns healthy green while he holds the dropper still, mouth closed, no drops falling. No dialogue.`

### ▸ Clip **03 · la cabeza translúcida: la sangre sube al oído (3D)** — `[TEXTO 3]` — **VIDEO** · ref 7,97-11,13 s · estilo ref: render 3d médico, cabeza translúcida de perfil con el cerebro y el nervio en rojo, partículas de colores que suben hacia el oído (en la ref nacen en un parche en el cuello: acá suben por los vasos, sin parche) · TEXTO EN PANTALLA: «No lo elimina. Sí lo reduce.» (y≈0,24)

`Nanobanana Pro:` `Render 3D médico realista vertical: cabeza humana translúcida de perfil, cerebro y nervio auditivo en rojo, partículas de colores que suben por los vasos del cuello hacia el oído, fondo azul oscuro. Nadie más en cuadro. Sin texto.`

`Veo 3.1:` `Slow push-in as the colored particles flow up the neck vessels into the ear and the red nerve softens to a calm glow. No text, no dialogue.`

### ▸ Clip **04 · la siesta tranquila** — `[SIN TEXTO]` — **VIDEO** · ref 11,13-14,30 s · estilo ref: filmado por otro, close-up de un hombre mayor dormido de costado, sereno, luz cálida tenue (en la ref de noche: acá siesta de día con la cortina corrida). Sin texto: el «¿Te imaginás todas tus noches en silencio?» de la ref no está en el texto del cliente de G1.

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 60 años, canoso, acostado de costado, dormido, sereno, no mira a cámara; siesta de día, cortina corrida, luz cálida suave. Close-up a la altura de la almohada. no text.`

`Veo 3.1:` `Static camera. He sleeps peacefully, breathing slowly. No dialogue.`

### ▸ Clip **05 · camina feliz hacia cámara** — `[TEXTO 4]` — **VIDEO** · ref 14,30-18,33 s · estilo ref: filmado por otro, hombre con polo azul camina hacia cámara, de frente, mira a cámara, feliz; baja la vista ~16 s y la sube ~17,2 s (el sendero florido de la ref pasa a un pasillo de la casa con plantas, puertas adentro) · TEXTO EN PANTALLA: «VOLVER A ESCUCHAR EL SILENCIO.» (MAYÚSCULA, y≈0,24)

`Nanobanana Pro:` `ugc, iphone shot. El mismo hombre argentino 60 años, canoso, polo azul, de pie, camina hacia cámara por un pasillo luminoso con plantas; de frente, mira a cámara, feliz. Luz de día. Plano americano. no text.`

`Veo 3.1:` `Static camera. He walks toward the camera, glances down, then looks up smiling. Mouth closed. No dialogue.`

### ▸ Clip **06 · el frasco en la mano, en el living** — `[TEXTO 5]` — **VIDEO** · ref 18,33-22,43 s · estilo ref: filmado por otro, hombre mayor de pie en el living, de frente, mira a cámara, muy feliz, con el parche en una mano y el sobre en la otra (acá: el frasco Mentra en una mano) · TEXTO EN PANTALLA: «Tocá el botón de MÁS INFORMACIÓN y conseguí el tuyo.» (y≈0,69, sobre el torso, sin tapar la cara)

`Nanobanana Pro:` `ugc, iphone shot. El mismo hombre argentino 60 años, canoso, polo azul, de pie en el living, mira a cámara, muy feliz; sostiene un frasco de gotero Mentra cerrado a la altura del pecho. Luz de día. Plano medio.`

`Veo 3.1:` `Static camera. He raises the Mentra bottle slightly and smiles at the camera. Mouth closed. No dialogue.`

### ▸ Clip **07 · placa final con el producto (endcard)** — `[TEXTO 6]` — **IMAGEN fija** · ref 22,43-30,10 s (7,7 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque (fondo quieto; se mueven los textos y el producto): el producto sobre musgo entra desde abajo a la derecha, título dorado grande que sube y se achica, lista con checks, botón al pie y una píldora con una mano que toca · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días de garantía · Hoy 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». El botón «Pídelo en Floravance.com» de la ref NO va.

> ⚠ Regla del endcard (01-10): se replica ESA placa con los textos ADENTRO de la imagen y la oferta del cliente. El movimiento va en EDICIÓN como en G1: los frascos entran desde abajo a la derecha y se asientan (~0,6 s), el título entra grande y bajo y sube achicándose (~1,5 s), la lista ~2,6 s, la píldora con la mano ~5 s, crece y suelta ondas de toque.

`Nanobanana Pro:` `Placa de diseño gráfico 9:16: bosque verde soleado; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días de garantía», «Hoy 2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.`


---

## 2 · de G2 — Testimonio + Día 30 (cámara de seguridad → selfie en la cocina)

> Referencia `G2` (auditoría 02-10, manda sobre el análisis que la dio toda VO): 0-23,3 s b-roll MUDO con carteles (6 planos de cámara de seguridad B/N, de NOCHE en la ref → cortinas cerradas de día; selfies con el producto); **23,3-33,4 s el mismo hombre HABLA en selfie, de pie en la cocina con una taza de café** (es la VOZ del cliente: los dos bloques); endcard 33,4-42,1 s. **Subtítulo** sólo sobre el a-roll: CAJA BLANCA redondeada con texto NEGRO en minúscula, 1-2 líneas, por frase (sin karaoke), altura FIJA y≈0,77 (sobre la mano y la taza, nunca sobre la cara). **Carteles** (texto del cliente): blancos, fuente tipo TikTok sin negrita, sombra suave, sin caja, 2-3 líneas centradas, y 0,21-0,35, uno por plano y entran con el corte. Cortes SECOS. Música de G2 (tensa → cálida).


### ▸ Imagen **Cocina** (madre)

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino 45 años, camiseta gris, de pie en su cocina, mira a cámara, aliviado y contento, taza de café en la mano. Luz de día. Plano medio corto. no text.`


▸ **a-roll: Cocina**
**[DOLOR + PRUEBA]** `[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "De noche, ese zumbido en el oído se hacía más fuerte y no me dejaba dormir. 30 días con Mentra y por fin descanso como hacía años que no. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: Cocina**
**[PRODUCTO + OFERTA]** `[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Es un gotero sublingual; te dejo el link abajo. Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Es un punto clave." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.`

### B-ROLL de la pieza (8)

**▸ c2-P01-SEGURIDAD · cámara de seguridad: duerme, se sienta y toma el celular** (madre) — entra en [DOLOR + PRUEBA]

> **estilo:** ACTING

`Nanobanana Pro:` `Cámara de seguridad en blanco y negro desde una esquina alta: dormitorio de día con cortinas cerradas, hombre argentino 45 años acostado de costado, dormido, sereno, no mira a cámara; televisor apagado. Gran angular. no text.`

`Veo 3.1:` `Static security camera. He sleeps, then sits up on the edge of the bed and picks up his phone. No dialogue.`

> ⚠ G2 planos 1 y 2 (auditoría 02-10): de 0,00 a 2,65 · pantalla completa · VIDEO en B/N (cámara de seguridad; en la ref de NOCHE: acá cortinas cerradas de día). Un clip para los dos planos: en la ref son saltos de tiempo de la misma toma. Sin cartel (el «Así se ven 7 años…» de la ref no está en el texto del cliente).

**▸ c2-P03-SEGURIDAD-TELE · cámara de seguridad: enciende la tele y vuelve a la cama** (derivada de c2-P01-SEGURIDAD) — entra en [DOLOR + PRUEBA]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c2-P01-SEGURIDAD»: misma cámara, mismo dormitorio y misma luz; el hombre de pie junto al televisor, de espaldas a cámara, acomodando las sábanas.`

`Veo 3.1:` `Static security camera. He turns on the TV, crouches, then walks back to the bed with the blanket. No dialogue.`

> ⚠ G2 planos 3 y 4 (auditoría 02-10): de 2,65 a 5,31 · B/N · VIDEO. Un clip para los dos planos. Cartel «El zumbido en mi oído es insoportable y tengo que prender la tele para dormir…» desde 2,65 hasta 8,45 (en la ref, de 4,0 a 8,45; acá entra con el clip de la tele).

**▸ c2-P05-SEGURIDAD-OIDO · cámara de seguridad: acostado con la tele, se tapa el oído** (derivada de c2-P01-SEGURIDAD) — entra en [DOLOR + PRUEBA]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c2-P01-SEGURIDAD»: misma cámara, mismo dormitorio y misma luz; el hombre acostado boca arriba con el televisor encendido, una mano tapándose el oído.`

`Veo 3.1:` `Static security camera. Lying in bed with the TV on, he covers his ear; then the TV goes off and he keeps his hand on the ear. No dialogue.`

> ⚠ G2 planos 5 y 6 (auditoría 02-10): de 5,31 a 8,45 · B/N · VIDEO. Un clip para los dos planos. El cartel del dolor sigue encima.

**▸ c2-P07-SELFIE-FRASCO · selfie en la cama mostrando el frasco** (madre) — entra en [DOLOR + PRUEBA]

> **estilo:** SELFIE

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino 45 años, camiseta azul, sentado en la cama, mira a cámara, serio, boca cerrada; muestra un frasco de gotero Mentra cerrado cerca del lente. Dormitorio de día. Plano cercano.`

`Veo 3.1:` `Static camera. He holds the Mentra bottle up to the lens, then lowers it, looking at the camera. Mouth closed. No dialogue.`

> ⚠ G2 plano 7 (auditoría 02-10): en la ref va en 8,45-11,88 s · pantalla completa · VIDEO selfie (en la ref el sobre con un parche: acá el frasco). Sin cartel (el «Hoy es mi primer día de terapia transdérmica…» de la ref no está en el texto del cliente).

**▸ c2-P08-SELFIE-GOTERO · selfie: el gotero afuera con el líquido rosa** (derivada de c2-P07-SELFIE-FRASCO) — entra en [DOLOR + PRUEBA]

> **estilo:** SELFIE

`Nanobanana Pro:` `Sobre «c2-P07-SELFIE-FRASCO»: mismo hombre, mismo encuadre y misma luz; ahora sostiene el gotero afuera del frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada, mira a cámara.`

`Veo 3.1:` `Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue.`

> ⚠ G2 plano 8 (auditoría 02-10): en la ref va en 11,88-15,05 s · VIDEO selfie. En la ref HABLA y se lleva el parche detrás de la oreja: acá MUDO (el cliente da ese momento como cartel) y el gotero afuera, sin aplicarse nada (la pipeta nunca a la boca). Cartel «15 gotas debajo de la lengua, a la mañana y a la noche.»

**▸ c2-P09-ALMOHADA · acostado, cansado, se frota la cara** (madre) — entra en [DOLOR + PRUEBA]

> **estilo:** SELFIE

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 45 años, camiseta azul, acostado de costado en la almohada, cansado, se frota los ojos, no mira a cámara. Dormitorio de día, cortinas a medio cerrar. Cámara sobre la almohada, plano cercano. no text.`

`Veo 3.1:` `Static camera. He rubs his face and eyes, tired, then lets his hand fall. No dialogue.`

> ⚠ G2 plano 9 (auditoría 02-10): en la ref va en 15,05-18,22 s · VIDEO (en la ref de noche y con el parche detrás de la oreja: acá de día, sin parche). Sin cartel (el «VOLVEMOS EN 30 DÍAS…» de la ref no está en el texto del cliente).

**▸ c2-P10-SEGURIDAD-PLACIDO · cámara de seguridad: duerme plácido (día 30)** (derivada de c2-P01-SEGURIDAD) — entra en [DOLOR + PRUEBA]

> **estilo:** ACTING

`Nanobanana Pro:` `Sobre «c2-P01-SEGURIDAD»: misma cámara, mismo dormitorio y misma luz; el hombre dormido boca arriba, relajado, brazos sueltos, el televisor apagado.`

`Veo 3.1:` `Static security camera. He sleeps deeply and peacefully, then turns slowly onto his side. No dialogue.`

> ⚠ G2 plano 10 (auditoría 02-10): en la ref va en 18,22-23,28 s · B/N · VIDEO. Cartel «DÍA 30. Ahora mis noches se ven así: SILENCIO.»

**▸ c2-P12-ENDCARD · placa final con el producto (endcard)** (madre) — entra en [PRODUCTO + OFERTA]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Placa de diseño gráfico 9:16: bosque verde soleado; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.`

> ⚠ G2 plano 12 (auditoría 02-10): en la ref va en 33,36-42,10 s · IMAGEN fija: endcard ANIMADA en edición (la misma de G1: frascos que entran, título dorado que sube, lista, píldora con la mano desde ~5,4 s). Textos del cliente ADENTRO de la placa; el botón «Pídelo en Floravance.com» NO va.


---

## 3 · de G3 — POV en el avión (sin voz, textos en pantalla)

> Referencia `G3`: **SIN voz**. 5 planos de VIDEO dentro de un avión (de día), cortes SECOS, ritmo ágil (~2 s por plano), sin endcard: el CTA va en el texto del último plano. Textos del cliente blancos finos con sombra, sin caja.

**LOS 5 PLANOS DE G3, UNO POR CLIP (plano a plano; planos, tiempos y estilo de la AUDITORÍA 02-10 `Downloads/R70/_referencias/_auditoria/G3.md`): 5 VIDEO a generar, sin endcard (como la ref: el CTA va en el texto del último plano)** — todos mudos, SIN voz: la pieza son los textos del cliente en pantalla + la música de G3. «Filmado por otro» = ACTING sin lipsync. Dentro de un avión, de día. La misma mujer en los clips 01, 03 y 05 (dolor → el frasco → calma); un hombre en el 02 y el 04. Adaptado: el sobre Tinicalm y el parche (detrás de la oreja, en la mejilla) pasan a «frasco de gotero Mentra» cerrado en la mesita rebatible; nadie lleva parche.

> **Edición (de la referencia, auditoría 02-10):** **textos** blancos FINOS, sin caja, con sombra negra, 2 líneas centradas (x 8-92 %); texto 1 y≈0,28 de 0 a 4,0 s (cruza el corte de 2,05) · textos 2 (y≈0,22) y 3 (y≈0,535) JUNTOS de 4,0 a 8,0 s · texto 4 y≈0,23 de 8,0 al final. **Cortes:** los 4, SECOS, sin zooms. **Ritmo ágil** (2 s por plano de media). **Música:** la de G3 (`_musica.json`).

### ▸ Clip **01 · la mujer con la mano en la oreja** — `[TEXTO 1]` — **VIDEO** · ref 0,00-2,05 s · estilo ref: filmado por otro, mujer ~50 sentada junto a la ventanilla del avión, mano en la oreja, mueca de dolor y bostezo, no mira a cámara · TEXTO EN PANTALLA: «POV: zumbido constante en el oído durante todo el vuelo.» (y≈0,28)

`Nanobanana Pro:` `ugc, iphone shot. Mujer argentina 50 años, pelo castaño recogido, cárdigan azul, sentada junto a la ventanilla de un avión, mano en la oreja, dolorida, no mira a cámara. Luz de día. Plano medio. no text.`

`Veo 3.1:` `Static camera. She presses her hand to her ear and winces, then yawns to ease the pressure. No dialogue.`

### ▸ Clip **02 · el hombre con la mano en la mejilla** — `[TEXTO 1]` — **VIDEO** · ref 2,05-4,00 s · estilo ref: filmado por otro, hombre ~45 sentado en el avión, mano en la mejilla, mueca y bostezo, no mira a cámara (el texto 1 sigue encima)

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 45 años, barba corta, camisa celeste, sentado en el pasillo de un avión, mano en la mejilla, molesto, no mira a cámara. Luz fría de cabina. Plano medio. no text.`

`Veo 3.1:` `Static camera. He rubs his cheek near the ear, grimaces and yawns. No dialogue.`

### ▸ Clip **03 · ella, con el frasco en la mesita** — `[TEXTO 2]` — **VIDEO** · ref 4,00-6,63 s · estilo ref: filmado por otro, la mujer DE PERFIL, manos en la cara, preocupada, el producto en la mesa rebatible (acá el frasco; en la ref lleva el parche detrás de la oreja: acá NO) · TEXTOS EN PANTALLA: «Por eso siempre viajo con Mentra.» (y≈0,22) + «Ayuda a bajar la presión y a calmar ese zumbido.» (y≈0,535)

`Nanobanana Pro:` `ugc, iphone shot. La misma mujer argentina 50 años, cárdigan azul, sentada de perfil en el avión, manos en la cara, preocupada, no mira a cámara; frasco de gotero Mentra cerrado en la mesita rebatible. Plano medio.`

`Veo 3.1:` `Static camera. She lowers her hands from her face and looks at the Mentra bottle on the tray. No dialogue.`

### ▸ Clip **04 · él, con la mano en la sien y el frasco en la mesita** — `[TEXTO 2]` — **VIDEO** · ref 6,63-8,00 s · estilo ref: filmado por otro, hombre DE PERFIL, mano en la cara, serio, el producto en la mesa (acá el frasco; en la ref lleva un parche en la mejilla: acá NO) · los textos 2 y 3 siguen encima

`Nanobanana Pro:` `ugc, iphone shot. El mismo hombre argentino 45 años, camisa celeste, sentado de perfil en el pasillo, mano en la sien, serio, no mira a cámara; frasco de gotero Mentra cerrado en su mesita. Luz fría. Plano medio corto.`

`Veo 3.1:` `Static camera. He holds his temple, sighs, and glances down at the bottle on the tray. No dialogue.`

### ▸ Clip **05 · ella, reclinada y en calma** — `[TEXTO 4]` — **VIDEO** · ref 8,00-10,30 s · estilo ref: filmado por otro, mujer con cárdigan azul, ojos cerrados, reclinada en el asiento, de perfil, en calma · TEXTO EN PANTALLA: «Tocá el botón de más información.» (y≈0,23)

`Nanobanana Pro:` `ugc, iphone shot. La misma mujer argentina 50 años, cárdigan azul, sentada reclinada en el avión, ojos cerrados, en calma, sonrisa leve, de perfil, no mira a cámara. Luz de día suave. Plano medio. no text.`

`Veo 3.1:` `Static camera. She rests with her eyes closed, breathing calmly, a slight smile. No dialogue.`


---

## 4 · de G4 — «Si tenés un zumbido en el oído, mirá esto» (médico + noches tranquilas)

> Referencia `G4` (auditoría 02-10): **el médico le HABLA al paciente, no a cámara** (en la ref, el único subtítulo es lo que él dice en ese plano) → la VOZ del cliente es SU bloque, 0-4,05 s. Después, mudos: el hombre en el sillón (4,05-7,43) · la pareja que duerme, FOTO casi quieta (7,43-10,85) · endcard 10,85-18,6. **Cartel del hook** (texto del cliente, estilo de G4): «SI TENÉS UN ZUMBIDO EN EL OÍDO, MIRÁ ESTO…» blanco negrita con contorno negro, sin caja, 2 líneas, arriba (y≈0,22, x 10-90 %), 0-4,05 s. **Subtítulo** de la voz: CAJA BLANCA redondeada, texto NEGRO en minúscula, por frase, abajo y≈0,78, sólo en el plano 1 (sin tapar la cara del médico). Cartel en lista sobre la pareja. Cortes SECOS. Música de G4 (calma).

### ▸ Imagen **Consulta** (madre) — la única del creativo

`Nanobanana Pro:` `ugc, iphone shot. Médico argentino 58 años, canoso, bata blanca, sentado frente a un paciente de camisa amarilla de espaldas, le muestra un frasco de gotero Mentra; mira al paciente, no mira a cámara, tranquilo. Láminas del oído. Plano medio.`


▸ **a-roll: Consulta**
**[PRODUCTO]** `[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Tomá Mentra: 15 gotas a la mañana y 15 a la noche, debajo de la lengua. Esto lo tendría que saber todo el mundo. Mirá lo que te estoy diciendo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.`

### B-ROLL de la pieza (3)

**▸ c4-P02-SILLON · hombre en el sillón junto a la ventana mira el frasco** (madre) — entra en [PRODUCTO]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 62 años, canoso, cárdigan gris, sentado en un sillón verde junto a la ventana, mano detrás de la oreja, preocupado, mira el frasco de gotero Mentra en su mano, no mira a cámara. Plano medio.`

`Veo 3.1:` `Static camera. He keeps his hand behind his ear and looks down at the Mentra bottle, worried. No dialogue.`

> ⚠ G4 plano 2 (auditoría 02-10): en la ref va en 4,05-7,43 s · pantalla completa · VIDEO (en la ref mira un parche y el sobre está en la mesa: acá el frasco, nadie se pone nada). Sin texto.

**▸ c4-P03-PAREJA · la pareja duerme abrazada (siesta)** (madre) — entra en [PRODUCTO]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. Pareja argentina de 62 años acostada, dormida, ella lo abraza; serenos, ojos cerrados, no miran a cámara. Siesta de día, cortina corrida, luz tenue cálida. Plano medio cenital. no text.`

> ⚠ G4 plano 3 (auditoría 02-10): en la ref va en 7,43-10,85 s · IMAGEN fija (en la ref es una foto casi estática; en la ref de noche: acá siesta de día). Cartel «¿Te imaginás noches más tranquilas? · Con el pitido más bajo · Simplemente CALMA.» en lista, arriba (x 17-83 %, y 13-37 %).

**▸ c4-P04-ENDCARD · placa final con el producto (endcard)** (madre) — entra en [PRODUCTO]

> **estilo:** PRODUCT

`Nanobanana Pro:` `Placa de diseño gráfico 9:16: bosque verde con haces de luz; al centro, un frasco de gotero Mentra cerrado sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.`

> ⚠ G4 plano 4 (auditoría 02-10): en la ref va en 10,85-18,60 s · IMAGEN fija: endcard ANIMADA en edición (el producto ya está al entrar; título dorado grande y bajo ~0,5 s que se achica y sube ~2 s; lista ~2,2-3,6 s; píldora con la mano ~5,1 s, crece y toca ~6,7 s). El botón «Pídelo en Floravance.com» NO va.


---

## 5 · de G5 — Testimonio «si escuchás pitidos, necesitás esto» (selfie)

> Referencia `G5` (auditoría 02-10): **selfie, HABLA a cámara** en 0-6,0 y 8,97-11,1 s; b-roll en 6,0-8,97 (el macro del parche → 3D sublingual del banco) y 11,1-15,18 (relajado en el sillón). Sin endcard: el CTA va en cartel. **En «¿Escuchás esto?» suena el pitido desde el celular** (SFX sutil de pitido agudo, ~1,5 s, bajo la voz). **Cartel del hook** (cliente): «Si escuchás pitidos y zumbidos en el oído, necesitás esto…» + dos emojis (👂 y 💧, en la ref oreja y parche), blanco con contorno negro, sin caja, 2 líneas, arriba (y 22-32 %), FIJO de 0 a 11,1 s. **Subtítulo** de la voz: CAJA BLANCA redondeada con texto NEGRO, 1-2 líneas, por frase, y≈0,77 fija, 0-11,1 s. Desde 11,1: «Tocá el botón de MÁS INFORMACIÓN y conseguí los tuyos.» (blanco contorno negro, 3 líneas, y 22-35 %) y ya sin subtítulo. Cortes SECOS (el de 4,07 es el salto a la derivada con el frasco). Música de G5.


### ▸ Imagen **Selfie** (madre)

`Nanobanana Pro:` `ugc, iphone selfie shot. Hombre argentino 58 años, remera amarilla, sentado en su living, pared turquesa con un cuadro; mira a cámara, ojos entrecerrados de molestia, otro celular junto a la oreja. Luz cálida. Plano cercano. no text.`


### ▸ Imagen **SelfieFrasco** (derivada)

`Nanobanana Pro:` `Sobre «Selfie»: mismo hombre, mismo encuadre y misma luz; ya sin el celular, sostiene un frasco de gotero Mentra cerrado a la altura del pecho, mira a cámara, sereno.`


▸ **a-roll: Selfie**
**[HOOK]** `[UGC SELFIE SHOT, MALE, 58, ARGENTINIAN.] Audioline: "¿Escuchás esto? Es lo que oigo todo el día por el tinnitus. Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Tal cual." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.`

▸ **a-roll: SelfieFrasco**
**[PRODUCTO]** `[UGC SELFIE SHOT, MALE, 58, ARGENTINIAN.] Audioline: "Pero Mentra me cambió la vida: unas gotas debajo de la lengua, y por fin puedo relajarme. Y te lo digo con conocimiento de causa. Así de simple." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.`

### B-ROLL de la pieza (2)

**▸ c5-P03-SUBLINGUAL · 3D sublingual: las gotas debajo de la lengua** (madre) — entra en [PRODUCTO]

> **estilo:** 3D DIGITAL

`Nanobanana Pro:` `Render 3D médico realista vertical 9:16, corte de perfil de una boca: gotas de líquido rosa debajo de la lengua que atraviesan la mucosa hacia los vasos sanguíneos, fondo azul oscuro. Nadie más en cuadro. Sin texto.`

`Veo 3.1:` `Slow push-in as the pink drops soak in under the tongue and glowing particles travel into the blood vessels. No text, no dialogue.`

> ⚠ G5 plano 3 (auditoría 02-10): en la ref va en 6,00-8,97 s · pantalla completa · en la ref es un macro de la oreja con el parche y los dedos que lo presionan: acá corta al 3D sublingual GENERADO (no del banco) justo cuando la voz dice «unas gotas debajo de la lengua» (la pipeta nunca a la boca en UGC). Subtítulo en caja blanca: «Mentra · gotero sublingual, unas gotas debajo de la lengua.» · SE GENERA (arranca a 6,0 s (< 7 s) y los 3D sublinguales del banco ya están usados; 04-10)

**▸ c5-P05-SILLON · relajado en el sillón gris, ojos cerrados** (madre) — entra en [PRODUCTO]

> **estilo:** ACTING

`Nanobanana Pro:` `ugc, iphone shot. El mismo hombre argentino 58 años, remera amarilla, sentado, recostado en un sillón gris ante una pared azul con un cuadro; ojos cerrados, relajado, sonríe, no mira a cámara. Luz cálida de día. Plano abierto. no text.`

`Veo 3.1:` `Static camera. He leans back, breathes out slowly and smiles with his eyes closed. Mouth closed. No dialogue.`

> ⚠ G5 plano 5 (auditoría 02-10): en la ref va en 11,10-15,18 s · VIDEO, plano más abierto (en la ref la boca se mueve como un suspiro, sin subtítulo: acá mudo). Cartel «Tocá el botón de MÁS INFORMACIÓN y conseguí los tuyos.» (y 22-35 %); el «solo disponible en FLORAVANCE.COM» de la ref NO va.


---

## 6 · de G6 — "Lo que me ayudó después de años" + Día 30 (sin voz, textos en pantalla)

> Referencia `G6`: **SIN voz**. 3 planos de VIDEO + endcard animada, cortes SECOS. Casi el mismo video que G4 (c4): otro médico, otro sillón, otra pareja.

**LOS 4 PLANOS DE G6, UNO POR CLIP (plano a plano; planos, tiempos y estilo de la AUDITORÍA 02-10 `Downloads/R70/_referencias/_auditoria/G6.md`): 3 VIDEO a generar + 1 IMAGEN fija (la endcard)** — todos mudos, SIN voz: la pieza son los textos del cliente en pantalla + la música de G6. «Filmado por otro» = ACTING sin lipsync. Es casi el mismo video que G4 (c4 de esta tanda): acá OTRO médico (más joven, pelo oscuro, en el escritorio), OTRO sillón (cuero marrón, lámpara de pie) y OTRA pareja (de perfil, desde el pie de la cama). Adaptado: el sobre y el parche Tinicalm pasan a «frasco de gotero Mentra» (nadie se pone nada); la pareja de noche pasa a una siesta de día.

> **Edición (de la referencia, auditoría 02-10):** **textos** blancos con contorno negro, sin caja: texto 1 en 2 líneas ARRIBA (x 7-93 %, y 20-28 %) de 0 a 5,73 s (cruza el corte de 2,57) · texto 2 en CAJA BLANCA con texto NEGRO, ABAJO (y≈0,78), de 0 a 2,57 s (en la ref es el subtítulo de ese plano) · texto 3 «DÍA 30.» centrado arriba (x 32-68 %, y 20-28 %), entra con el corte de 5,73 · sin texto en la endcard (va ADENTRO de la placa). **Cortes:** los 3, SECOS, sin zooms. **Música:** la de G6 (`_musica.json`), crece.

### ▸ Clip **01 · el médico le muestra el frasco al paciente** — `[TEXTO 1]` — **VIDEO** · ref 0,00-2,57 s · estilo ref: filmado por otro, doctor de bata blanca en el consultorio muestra el producto (acá el frasco) a un paciente de remera amarilla; no mira a cámara (en la ref mueve la boca: acá mudo, boca cerrada) · TEXTOS EN PANTALLA: «Lo que me ayudó a bajar el zumbido en el oído después de años.» (arriba) + «15 gotas debajo de la lengua, a la mañana y a la noche.» (caja blanca, abajo)

`Nanobanana Pro:` `ugc, iphone shot. Médico argentino 42 años, pelo oscuro, bata blanca, sentado al escritorio, le muestra un frasco de gotero Mentra a un paciente de remera amarilla de espaldas; mira al paciente, no mira a cámara, amable. Plano medio.`

`Veo 3.1:` `Static camera. The doctor holds the Mentra bottle toward the patient and nods kindly. Mouth closed. No dialogue.`

### ▸ Clip **02 · el hombre en el sillón mira el frasco** — `[TEXTO 1]` — **VIDEO** · ref 2,57-5,73 s · estilo ref: filmado por otro, hombre mayor en un sillón con luz de lámpara, mano en la oreja, cabizbajo, mira el producto (en la ref se coloca el parche: acá NO se aplica nada) · el texto 1 sigue encima

`Nanobanana Pro:` `ugc, iphone shot. Hombre argentino 65 años, canoso, sentado en un sillón de cuero marrón junto a una lámpara, mano en la oreja, pensativo, mira el frasco de gotero Mentra en su otra mano, no mira a cámara. Plano medio.`

`Veo 3.1:` `Static camera. He keeps a hand on his ear and turns the Mentra bottle in his fingers, pensive. No dialogue.`

### ▸ Clip **03 · la pareja duerme abrazada (siesta)** — `[TEXTO 3]` — **VIDEO** · ref 5,73-9,17 s · estilo ref: filmado por otro, pareja mayor durmiendo abrazada, de perfil, luz tenue (en la ref de noche y con el parche detrás de la oreja de él: acá siesta de día, sin parche) · TEXTO EN PANTALLA: «DÍA 30.»

`Nanobanana Pro:` `ugc, iphone shot. Pareja argentina de 65 años acostada, dormida abrazada, serenos, ojos cerrados, de perfil, no miran a cámara; siesta de día, cortina corrida, luz cálida. Plano medio desde el pie de la cama. no text.`

`Veo 3.1:` `Static camera. The couple sleeps peacefully, breathing slowly. No dialogue.`

### ▸ Clip **04 · placa final con el producto (endcard)** — `[TEXTO 4]` — **IMAGEN fija** · ref 9,17-16,88 s (7,7 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque (fondo quieto; se mueven los textos y el producto): título dorado que sube desde abajo y se asienta arriba, lista con checks, botón y píldora con una mano que toca · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». El botón «Pídelo en Floravance.com» de la ref NO va.

> ⚠ Regla del endcard (01-10): ESA placa con los textos ADENTRO. Movimiento en EDICIÓN como en G6: título sube desde abajo (~0,3-1,2 s), lista ~2,5 s, píldora con la mano ~5 s, crece y toca.

`Nanobanana Pro:` `Placa de diseño gráfico 9:16: bosque frondoso con luz de sol; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra.`


**Qué se genera:** c1 6 VIDEO + 1 IMAGEN · c2 2 bloques a-roll + 7 VIDEO (3 de ellos derivadas de la cámara de seguridad) + 1 IMAGEN · c3 5 VIDEO · c4 1 bloque a-roll + 1 VIDEO + 2 IMAGEN · c5 2 bloques a-roll + 1 VIDEO (+1 del banco) · c6 3 VIDEO + 1 IMAGEN.

**Edición:** cortes SECOS en las 6 (`fx --every 0 --solo-apertura`), música de SU referencia (`Downloads/R70/_referencias/_musica.json`), carteles y subtítulo con el estilo de su referencia; las endcards se animan en edición.
