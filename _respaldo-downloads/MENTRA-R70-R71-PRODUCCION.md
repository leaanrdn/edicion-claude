# MENTRA — R70 / R71 · doc de producción

Las **12 piezas** de RENOVADA 5 (G1-G6 → R70) y RENOVADA 6 (G7-G12 → R71), «videos visuales» del cliente: casi todas son **textos en pantalla** sobre clips mudos. Con su referencia: el frame del video original, los prompts adaptados a Mentra y los bloques de voz donde los hay. Texto **verbatim** del `.docx` del cliente.

> Gemelo del PDF `MENTRA-R70-R71-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Con voz y sin voz** — El cliente marca cuáles llevan guion. **SIN voz** (textos en pantalla + música de su referencia): R70·c1, c3, c6 y R71·c1, c3, c4, c5, c6. **CON voz**: R70·c2, c4, c5 y R71·c2 — la voz es la de UNA persona que habla en un plano de la referencia (la selfie de la cocina, el médico que le habla al paciente, el testimonio en selfie), cortada en bloques de **8 s**.

**Plano a plano** — Cada plano de la referencia = un clip nuestro, en su orden y con su estilo (planos, tiempos y estilo de la **auditoría 02-10**; G11 y G12 no tienen auditoría: análisis del sistema + lectura de cuadros por Gemini). Al lado de cada clip va el **texto en pantalla** del cliente que cae sobre él y su altura.

**Las referencias son de la COMPETENCIA** — Los 12 videos son anuncios de **Tinicalm** (parche detrás de la oreja, by Floravance). Dan planos, encuadre, ritmo, carteles y endcard; **el parche, el sobre y el gesto de pegarlo no pasan**: el producto es siempre el frasco de gotero Mentra (gotero afuera junto al mentón, boca cerrada, nunca a la boca). Fuera también el botón «Pídelo en Floravance.com», «solo disponible en FLORAVANCE.COM» y el rótulo «Dr.MD.». Toda escena de noche pasa a **día** (siesta), y el sendero o el jardín, a un pasillo o una galería con plantas.

**Réplica declarada** — Variedad, pares parecidos (el cliente: «G4 y G6 son casi el mismo»; «G7, G9 y G12 son casi el mismo»), largo, dosis, «riego» y las frases repetidas vienen del texto del cliente: van declarados (`EXCEPCIÓN DECLARADA` + `TEXTO DEL CLIENTE` + `LÉXICO DECLARADO`). Las piezas con 1-2 bloques de voz, sin arco de 5 bloques ni bloque de oferta, van con `ARCO DECLARADO`.

**Edición (para después)** — Todos los cortes de las 12 referencias son **SECOS**: sin transiciones. Música de SU referencia (`_musica.json`). Textos en pantalla y subtítulo con el estilo de su referencia (ver cada pieza). Las endcards son una IMAGEN con los textos adentro y se animan en edición.

## LAS 12 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| R70 · c1 | G1 | SIN voz · textos en pantalla · médico con banda de luz roja y frasco · 3D del oído · 3D de la cabeza · siesta · camina feliz · living con el frasco · endcard | 7 clips |
| R70 · c2 | G2 | CON voz · cámara de seguridad B/N (el antes, de día) + selfies mudas con el frasco + **a-roll selfie en la cocina con la taza** · endcard | 2 bloques + 8 clips |
| R70 · c3 | G3 | SIN voz · POV en el avión: 5 pasajeros (dolor → frasco en la mesita → calma), sin endcard | 5 clips |
| R70 · c4 | G4 | CON voz · **el médico le habla al paciente** con el frasco · hombre en el sillón · pareja (foto) · endcard | 1 bloque + 3 clips |
| R70 · c5 | G5 | CON voz · **selfie hombre 58**: celular en la oreja (pitido) → el frasco · 3D sublingual del banco · relajado en el sillón | 2 bloques + 2 clips |
| R70 · c6 | G6 | SIN voz · médico y paciente · hombre en el sillón · pareja «DÍA 30» · endcard (A/B de G4) | 4 clips |
| R71 · c1 | G7 | SIN voz · médico de quirófano se señala la oreja · el mismo con el frasco · 3D del oído · 3D de la cabeza · siesta · camina · living · endcard | 8 clips |
| R71 · c2 | G8 | CON voz · selfies mudas en la cama con el frasco + **a-roll selfie en la cocina con la taza** · endcard (mismo texto que R70·c2) | 2 bloques + 4 clips |
| R71 · c3 | G9 | SIN voz · como G7 con otro médico · pantalla dividida gotero / 3D del oído · endcard | 9 clips |
| R71 · c4 | G10 | SIN voz · médico con banda de luz roja y frasco · pantalla dividida · 3D de la sangre al oído · pareja · endcard | 6 clips |
| R71 · c5 | G11 | SIN voz · médico con el frasco · médico y paciente · 3D absorción sublingual, sangre y oído · paciente en calma · endcard | 7 clips |
| R71 · c6 | G12 | SIN voz · médico en la sala de espera · el mismo con el frasco · hombre con el gotero · 3D · pareja · endcard | 6 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo), cuando lo hay, va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. La IMAGEN fija (endcards, la foto de la pareja de R70·c4) no lleva Veo. «DEL BANCO» no se genera.

**Qué sigue** — Generar imágenes y clips de las 12 piezas. Del banco sólo el 3D sublingual de R70·c5.

---

## R70 · c1 · 1 · de G1 — "Tiré a la basura todo lo que usaba" (sin voz, textos en pantalla)

Referencia **G1** · sin voz, textos en pantalla. · **7 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G1.jpg`_ — G1 @ 2 s · el médico con la banda de luz roja (plano 1 de 7).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G1-02.jpg`_ — **02 · el gotero y el oído que se calma (imagen fundida)** · G1 @ 6,38 s (4,78-7,97 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G1-endcard.jpg`_ — **07 · placa final con el producto (endcard)** · G1 @ 29,1 s (22,43-30,1 s)

### CLIPS MUDOS A GENERAR · 7 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el médico muestra el frasco** · [TEXTO 1] — **VIDEO** · ref 0,00-4,78 s · estilo ref: filmado por otro, médico con bata y estetoscopio, de pie, de frente, mira a cámara, serio; baja una banda de luz roja y acerca el producto (acá el frasco) hasta llenar el cuadro · TEXTO EN PANTALLA: «Tiré a la basura todo lo que usaba para mi zumbido en el oído.» (y≈0,64) | **Nanobanana:** ugc, iphone shot. Médico argentino 45 años, bata blanca, estetoscopio, de pie ante un póster del oído, mira a cámara, serio; sostiene una banda de luz roja y un frasco de gotero Mentra cerrado. Consultorio de día. Plano medio. · **Veo:** Static camera. He lowers the red light band and brings the Mentra bottle toward the lens until it fills the frame. Mouth closed. No dialogue. |
| **02 · el gotero y el oído que se calma (imagen fundida)** · [TEXTO 2] — **VIDEO** · ref 4,78-7,97 s · estilo ref: render 3d médico, UNA imagen fundida sin costura: arriba close-up de perfil de un hombre (en la ref despega el parche detrás de la oreja: acá el gotero afuera junto al mentón), abajo el oído en corte; el nervio pasa de naranja inflamado a VERDE sano a ~7,2 s · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (y≈0,40) | **Nanobanana:** Imagen fundida: arriba, hombre argentino 50 años sentado de perfil, sereno, no mira a cámara, sostiene el gotero de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada; abajo, render 3D del oído, nervio naranja inflamado. · **Veo:** Static camera. The orange inflamed nerve slowly turns healthy green while he holds the dropper still, mouth closed, no drops falling. No dialogue. |
| **03 · la cabeza translúcida: la sangre sube al oído (3D)** · [TEXTO 3] — **VIDEO** · ref 7,97-11,13 s · estilo ref: render 3d médico, cabeza translúcida de perfil con el cerebro y el nervio en rojo, partículas de colores que suben hacia el oído (en la ref nacen en un parche en el cuello: acá suben por los vasos, sin parche) · TEXTO EN PANTALLA: «No lo elimina. Sí lo reduce.» (y≈0,24) | **Nanobanana:** Render 3D médico realista vertical: cabeza humana translúcida de perfil, cerebro y nervio auditivo en rojo, partículas de colores que suben por los vasos del cuello hacia el oído, fondo azul oscuro. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in as the colored particles flow up the neck vessels into the ear and the red nerve softens to a calm glow. No text, no dialogue. |
| **04 · la siesta tranquila** · [SIN TEXTO] — **VIDEO** · ref 11,13-14,30 s · estilo ref: filmado por otro, close-up de un hombre mayor dormido de costado, sereno, luz cálida tenue (en la ref de noche: acá siesta de día con la cortina corrida). Sin texto: el «¿Te imaginás todas tus noches en silencio?» de la ref no está en el texto del cliente de G1. | **Nanobanana:** ugc, iphone shot. Hombre argentino 60 años, canoso, acostado de costado, dormido, sereno, no mira a cámara; siesta de día, cortina corrida, luz cálida suave. Close-up a la altura de la almohada. no text. · **Veo:** Static camera. He sleeps peacefully, breathing slowly. No dialogue. |
| **05 · camina feliz hacia cámara** · [TEXTO 4] — **VIDEO** · ref 14,30-18,33 s · estilo ref: filmado por otro, hombre con polo azul camina hacia cámara, de frente, mira a cámara, feliz; baja la vista ~16 s y la sube ~17,2 s (el sendero florido de la ref pasa a un pasillo de la casa con plantas, puertas adentro) · TEXTO EN PANTALLA: «VOLVER A ESCUCHAR EL SILENCIO.» (MAYÚSCULA, y≈0,24) | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 60 años, canoso, polo azul, de pie, camina hacia cámara por un pasillo luminoso con plantas; de frente, mira a cámara, feliz. Luz de día. Plano americano. no text. · **Veo:** Static camera. He walks toward the camera, glances down, then looks up smiling. Mouth closed. No dialogue. |
| **06 · el frasco en la mano, en el living** · [TEXTO 5] — **VIDEO** · ref 18,33-22,43 s · estilo ref: filmado por otro, hombre mayor de pie en el living, de frente, mira a cámara, muy feliz, con el parche en una mano y el sobre en la otra (acá: el frasco Mentra en una mano) · TEXTO EN PANTALLA: «Tocá el botón de MÁS INFORMACIÓN y conseguí el tuyo.» (y≈0,69, sobre el torso, sin tapar la cara) | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 60 años, canoso, polo azul, de pie en el living, mira a cámara, muy feliz; sostiene un frasco de gotero Mentra cerrado a la altura del pecho. Luz de día. Plano medio. · **Veo:** Static camera. He raises the Mentra bottle slightly and smiles at the camera. Mouth closed. No dialogue. |
| **07 · placa final con el producto (endcard)** · [TEXTO 6] — **IMAGEN fija** · ref 22,43-30,10 s (7,7 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque (fondo quieto; se mueven los textos y el producto): el producto sobre musgo entra desde abajo a la derecha, título dorado grande que sube y se achica, lista con checks, botón al pie y una píldora con una mano que toca · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días de garantía · Hoy 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». El botón «Pídelo en Floravance.com» de la ref NO va. | **Nanobanana:** Placa de diseño gráfico 9:16: bosque verde soleado; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días de garantía», «Hoy 2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

---

## R70 · c2 · 2 · de G2 — Testimonio + Día 30 (cámara de seguridad → selfie en la cocina)

Referencia **G2** · clip de 8 s. · **2 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G2.jpg`_ — G2 @ 28 s · el hombre habla en selfie en la cocina (plano 11, 23,3-33,4 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (el a-roll recién entra a los 23,3 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G2-P01-SEGURIDAD.jpg`_ — **c2-P01-SEGURIDAD** · cámara de seguridad: duerme, se sienta y toma el celular · G2 @ 1,32 s (0-2,65 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G2-P03-SEGURIDAD-TELE.jpg`_ — **c2-P03-SEGURIDAD-TELE** · cámara de seguridad: enciende la tele y vuelve a la cama · G2 @ 3,98 s (2,65-5,31 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G2-P05-SEGURIDAD-OIDO.jpg`_ — **c2-P05-SEGURIDAD-OIDO** · cámara de seguridad: acostado con la tele, se tapa el oído · G2 @ 6,88 s (5,31-8,45 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G2-endcard.jpg`_ — **c2-P12-ENDCARD** · placa final con el producto (endcard) · G2 @ 41,1 s (33,36-42,1 s)

### PROMPT DE IMAGEN (Nanobanana) — COCINA

```
ugc, iphone selfie shot. Hombre argentino 45 años, camiseta gris, de pie en su cocina, mira a cámara, aliviado y contento, taza de café en la mano. Luz de día. Plano medio corto. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 2 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Cocina | DOLOR + PRUEBA | **≈8,4 s** habla · 112 fonemas |
| 2 | Cocina | PRODUCTO + OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · DOLOR + PRUEBA**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "De noche, ese zumbido en el oído se hacía más fuerte y no me dejaba dormir. 30 días con Mentra y por fin descanso como hacía años que no. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · PRODUCTO + OFERTA**
```
[UGC SELFIE SHOT, MALE, 45, ARGENTINIAN.] Audioline: "Es un gotero sublingual; te dejo el link abajo. **Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 8

| plano | prompts |
|---|---|
| **c2-P01-SEGURIDAD** · cámara de seguridad: duerme, se sienta y toma el celular · ACTING · entra en [DOLOR + PRUEBA] · **= MISMO HOMBRE DEL A-ROLL («Cocina»)** | **Nanobanana:** Cámara de seguridad en blanco y negro desde una esquina alta: dormitorio de día con cortinas cerradas, hombre argentino 45 años acostado de costado, dormido, sereno, no mira a cámara; televisor apagado. Gran angular. no text. · **Veo:** Static security camera. He sleeps, then sits up on the edge of the bed and picks up his phone. No dialogue. · _G2 planos 1 y 2 (auditoría 02-10): de 0,00 a 2,65 · pantalla completa · VIDEO en B/N (cámara de seguridad; en la ref de NOCHE: acá cortinas cerradas de día). Un clip para los dos planos: en la ref son saltos de tiempo de la misma toma. Sin cartel (el «Así se ven 7 años…» de la ref no está en el texto del cliente)._ |
| **c2-P03-SEGURIDAD-TELE** · cámara de seguridad: enciende la tele y vuelve a la cama · ACTING · entra en [DOLOR + PRUEBA] · **= SOBRE LA IMAGEN «c2-P01-SEGURIDAD»** | **Nanobanana:** Sobre «c2-P01-SEGURIDAD»: misma cámara, mismo dormitorio y misma luz; el hombre de pie junto al televisor, de espaldas a cámara, acomodando las sábanas. · **Veo:** Static security camera. He turns on the TV, crouches, then walks back to the bed with the blanket. No dialogue. · _G2 planos 3 y 4 (auditoría 02-10): de 2,65 a 5,31 · B/N · VIDEO. Un clip para los dos planos. Cartel «El zumbido en mi oído es insoportable y tengo que prender la tele para dormir…» desde 2,65 hasta 8,45 (en la ref, de 4,0 a 8,45; acá entra con el clip de la tele)._ |
| **c2-P05-SEGURIDAD-OIDO** · cámara de seguridad: acostado con la tele, se tapa el oído · ACTING · entra en [DOLOR + PRUEBA] · **= SOBRE LA IMAGEN «c2-P01-SEGURIDAD»** | **Nanobanana:** Sobre «c2-P01-SEGURIDAD»: misma cámara, mismo dormitorio y misma luz; el hombre acostado boca arriba con el televisor encendido, una mano tapándose el oído. · **Veo:** Static security camera. Lying in bed with the TV on, he covers his ear; then the TV goes off and he keeps his hand on the ear. No dialogue. · _G2 planos 5 y 6 (auditoría 02-10): de 5,31 a 8,45 · B/N · VIDEO. Un clip para los dos planos. El cartel del dolor sigue encima._ |
| **c2-P07-SELFIE-FRASCO** · selfie en la cama mostrando el frasco · SELFIE · entra en [DOLOR + PRUEBA] · **= MISMO HOMBRE DEL A-ROLL («Cocina»)** | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 45 años, camiseta azul, sentado en la cama, mira a cámara, serio, boca cerrada; muestra un frasco de gotero Mentra cerrado cerca del lente. Dormitorio de día. Plano cercano. · **Veo:** Static camera. He holds the Mentra bottle up to the lens, then lowers it, looking at the camera. Mouth closed. No dialogue. · _G2 plano 7 (auditoría 02-10): en la ref va en 8,45-11,88 s · pantalla completa · VIDEO selfie (en la ref el sobre con un parche: acá el frasco). Sin cartel (el «Hoy es mi primer día de terapia transdérmica…» de la ref no está en el texto del cliente)._ |
| **c2-P08-SELFIE-GOTERO** · selfie: el gotero afuera con el líquido rosa · SELFIE · entra en [DOLOR + PRUEBA] · **= SOBRE LA IMAGEN «c2-P07-SELFIE-FRASCO»** | **Nanobanana:** Sobre «c2-P07-SELFIE-FRASCO»: mismo hombre, mismo encuadre y misma luz; ahora sostiene el gotero afuera del frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada, mira a cámara. · **Veo:** Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue. · _G2 plano 8 (auditoría 02-10): en la ref va en 11,88-15,05 s · VIDEO selfie. En la ref HABLA y se lleva el parche detrás de la oreja: acá MUDO (el cliente da ese momento como cartel) y el gotero afuera, sin aplicarse nada (la pipeta nunca a la boca). Cartel «15 gotas debajo de la lengua, a la mañana y a la noche.»_ |
| **c2-P09-ALMOHADA** · acostado, cansado, se frota la cara · SELFIE · entra en [DOLOR + PRUEBA] · **= MISMO HOMBRE DEL A-ROLL («Cocina»)** | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, camiseta azul, acostado de costado en la almohada, cansado, se frota los ojos, no mira a cámara. Dormitorio de día, cortinas a medio cerrar. Cámara sobre la almohada, plano cercano. no text. · **Veo:** Static camera. He rubs his face and eyes, tired, then lets his hand fall. No dialogue. · _G2 plano 9 (auditoría 02-10): en la ref va en 15,05-18,22 s · VIDEO (en la ref de noche y con el parche detrás de la oreja: acá de día, sin parche). Sin cartel (el «VOLVEMOS EN 30 DÍAS…» de la ref no está en el texto del cliente)._ |
| **c2-P10-SEGURIDAD-PLACIDO** · cámara de seguridad: duerme plácido (día 30) · ACTING · entra en [DOLOR + PRUEBA] · **= SOBRE LA IMAGEN «c2-P01-SEGURIDAD»** | **Nanobanana:** Sobre «c2-P01-SEGURIDAD»: misma cámara, mismo dormitorio y misma luz; el hombre dormido boca arriba, relajado, brazos sueltos, el televisor apagado. · **Veo:** Static security camera. He sleeps deeply and peacefully, then turns slowly onto his side. No dialogue. · _G2 plano 10 (auditoría 02-10): en la ref va en 18,22-23,28 s · B/N · VIDEO. Cartel «DÍA 30. Ahora mis noches se ven así: SILENCIO.»_ |
| **c2-P12-ENDCARD** · placa final con el producto (endcard) · PRODUCT · entra en [PRODUCTO + OFERTA] | **Nanobanana:** Placa de diseño gráfico 9:16: bosque verde soleado; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _G2 plano 12 (auditoría 02-10): en la ref va en 33,36-42,10 s · IMAGEN fija: endcard ANIMADA en edición (la misma de G1: frascos que entran, título dorado que sube, lista, píldora con la mano desde ~5,4 s). Textos del cliente ADENTRO de la placa; el botón «Pídelo en Floravance.com» NO va._ |

---

## R70 · c3 · 3 · de G3 — POV en el avión (sin voz, textos en pantalla)

Referencia **G3** · sin voz, textos en pantalla. · **5 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G3.jpg`_ — G3 @ 1 s · la pasajera con la mano en la oreja (plano 1 de 5).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G3-02.jpg`_ — **02 · el hombre con la mano en la mejilla** · G3 @ 3,02 s (2,05-4 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G3-03.jpg`_ — **03 · ella, con el frasco en la mesita** · G3 @ 5,31 s (4-6,63 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G3-04.jpg`_ — **04 · él, con la mano en la sien y el frasco en la mesita** · G3 @ 7,31 s (6,63-8 s)

### CLIPS MUDOS A GENERAR · 5 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · la mujer con la mano en la oreja** · [TEXTO 1] — **VIDEO** · ref 0,00-2,05 s · estilo ref: filmado por otro, mujer ~50 sentada junto a la ventanilla del avión, mano en la oreja, mueca de dolor y bostezo, no mira a cámara · TEXTO EN PANTALLA: «POV: zumbido constante en el oído durante todo el vuelo.» (y≈0,28) | **Nanobanana:** ugc, iphone shot. Mujer argentina 50 años, pelo castaño recogido, cárdigan azul, sentada junto a la ventanilla de un avión, mano en la oreja, dolorida, no mira a cámara. Luz de día. Plano medio. no text. · **Veo:** Static camera. She presses her hand to her ear and winces, then yawns to ease the pressure. No dialogue. |
| **02 · el hombre con la mano en la mejilla** · [TEXTO 1] — **VIDEO** · ref 2,05-4,00 s · estilo ref: filmado por otro, hombre ~45 sentado en el avión, mano en la mejilla, mueca y bostezo, no mira a cámara (el texto 1 sigue encima) | **Nanobanana:** ugc, iphone shot. Hombre argentino 45 años, barba corta, camisa celeste, sentado en el pasillo de un avión, mano en la mejilla, molesto, no mira a cámara. Luz fría de cabina. Plano medio. no text. · **Veo:** Static camera. He rubs his cheek near the ear, grimaces and yawns. No dialogue. |
| **03 · ella, con el frasco en la mesita** · [TEXTO 2] — **VIDEO** · ref 4,00-6,63 s · estilo ref: filmado por otro, la mujer DE PERFIL, manos en la cara, preocupada, el producto en la mesa rebatible (acá el frasco; en la ref lleva el parche detrás de la oreja: acá NO) · TEXTOS EN PANTALLA: «Por eso siempre viajo con Mentra.» (y≈0,22) + «Ayuda a bajar la presión y a calmar ese zumbido.» (y≈0,535) | **Nanobanana:** ugc, iphone shot. La misma mujer argentina 50 años, cárdigan azul, sentada de perfil en el avión, manos en la cara, preocupada, no mira a cámara; frasco de gotero Mentra cerrado en la mesita rebatible. Plano medio. · **Veo:** Static camera. She lowers her hands from her face and looks at the Mentra bottle on the tray. No dialogue. |
| **04 · él, con la mano en la sien y el frasco en la mesita** · [TEXTO 2] — **VIDEO** · ref 6,63-8,00 s · estilo ref: filmado por otro, hombre DE PERFIL, mano en la cara, serio, el producto en la mesa (acá el frasco; en la ref lleva un parche en la mejilla: acá NO) · los textos 2 y 3 siguen encima | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 45 años, camisa celeste, sentado de perfil en el pasillo, mano en la sien, serio, no mira a cámara; frasco de gotero Mentra cerrado en su mesita. Luz fría. Plano medio corto. · **Veo:** Static camera. He holds his temple, sighs, and glances down at the bottle on the tray. No dialogue. |
| **05 · ella, reclinada y en calma** · [TEXTO 4] — **VIDEO** · ref 8,00-10,30 s · estilo ref: filmado por otro, mujer con cárdigan azul, ojos cerrados, reclinada en el asiento, de perfil, en calma · TEXTO EN PANTALLA: «Tocá el botón de más información.» (y≈0,23) | **Nanobanana:** ugc, iphone shot. La misma mujer argentina 50 años, cárdigan azul, sentada reclinada en el avión, ojos cerrados, en calma, sonrisa leve, de perfil, no mira a cámara. Luz de día suave. Plano medio. no text. · **Veo:** Static camera. She rests with her eyes closed, breathing calmly, a slight smile. No dialogue. |

---

## R70 · c4 · 4 · de G4 — «Si tenés un zumbido en el oído, mirá esto» (médico + noches tranquilas)

Referencia **G4** · clip de 8 s. · **1 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G4.jpg`_ — G4 @ 2 s · el médico le habla al paciente (plano 1): es nuestro a-roll.

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G4-endcard.jpg`_ — **c4-P04-ENDCARD** · placa final con el producto (endcard) · G4 @ 17,6 s (10,85-18,6 s)

### PROMPT DE IMAGEN (Nanobanana) — CONSULTA

```
ugc, iphone shot. Médico argentino 58 años, canoso, bata blanca, sentado frente a un paciente de camisa amarilla de espaldas, le muestra un frasco de gotero Mentra; mira al paciente, no mira a cámara, tranquilo. Láminas del oído. Plano medio.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 1 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Consulta | PRODUCTO | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · PRODUCTO**
```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Tomá Mentra: 15 gotas a la mañana y 15 a la noche, debajo de la lengua. **Esto lo tendría que saber todo el mundo. Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 3

| plano | prompts |
|---|---|
| **c4-P02-SILLON** · hombre en el sillón junto a la ventana mira el frasco · ACTING · entra en [PRODUCTO] | **Nanobanana:** ugc, iphone shot. Hombre argentino 62 años, canoso, cárdigan gris, sentado en un sillón verde junto a la ventana, mano detrás de la oreja, preocupado, mira el frasco de gotero Mentra en su mano, no mira a cámara. Plano medio. · **Veo:** Static camera. He keeps his hand behind his ear and looks down at the Mentra bottle, worried. No dialogue. · _G4 plano 2 (auditoría 02-10): en la ref va en 4,05-7,43 s · pantalla completa · VIDEO (en la ref mira un parche y el sobre está en la mesa: acá el frasco, nadie se pone nada). Sin texto._ |
| **c4-P03-PAREJA** · la pareja duerme abrazada (siesta) · ACTING · entra en [PRODUCTO] | **Nanobanana:** ugc, iphone shot. Pareja argentina de 62 años acostada, dormida, ella lo abraza; serenos, ojos cerrados, no miran a cámara. Siesta de día, cortina corrida, luz tenue cálida. Plano medio cenital. no text. · **Veo:** — **IMAGEN fija**, no se anima · _G4 plano 3 (auditoría 02-10): en la ref va en 7,43-10,85 s · IMAGEN fija (en la ref es una foto casi estática; en la ref de noche: acá siesta de día). Cartel «¿Te imaginás noches más tranquilas? · Con el pitido más bajo · Simplemente CALMA.» en lista, arriba (x 17-83 %, y 13-37 %)._ |
| **c4-P04-ENDCARD** · placa final con el producto (endcard) · PRODUCT · entra en [PRODUCTO] | **Nanobanana:** Placa de diseño gráfico 9:16: bosque verde con haces de luz; al centro, un frasco de gotero Mentra cerrado sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _G4 plano 4 (auditoría 02-10): en la ref va en 10,85-18,60 s · IMAGEN fija: endcard ANIMADA en edición (el producto ya está al entrar; título dorado grande y bajo ~0,5 s que se achica y sube ~2 s; lista ~2,2-3,6 s; píldora con la mano ~5,1 s, crece y toca ~6,7 s). El botón «Pídelo en Floravance.com» NO va._ |

---

## R70 · c5 · 5 · de G5 — Testimonio «si escuchás pitidos, necesitás esto» (selfie)

Referencia **G5** · clip de 8 s. · **2 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G5.jpg`_ — G5 @ 2 s · selfie con el celular junto a la oreja (plano 1): es nuestro a-roll.

### PROMPT DE IMAGEN (Nanobanana) — SELFIE

```
ugc, iphone selfie shot. Hombre argentino 58 años, remera amarilla, sentado en su living, pared turquesa con un cuadro; mira a cámara, ojos entrecerrados de molestia, otro celular junto a la oreja. Luz cálida. Plano cercano. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — SELFIEFRASCO · derivada

```
Sobre «Selfie»: mismo hombre, mismo encuadre y misma luz; ya sin el celular, sostiene un frasco de gotero Mentra cerrado a la altura del pecho, mira a cámara, sereno.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 2 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Selfie | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Selfie | PRODUCTO | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC SELFIE SHOT, MALE, 58, ARGENTINIAN.] Audioline: "¿Escuchás esto? Es lo que oigo todo el día por el tinnitus. **Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · PRODUCTO**
```
[UGC SELFIE SHOT, MALE, 58, ARGENTINIAN.] Audioline: "Pero Mentra me cambió la vida: unas gotas debajo de la lengua, y por fin puedo relajarme. **Y te lo digo con conocimiento de causa. Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 2

| plano | prompts |
|---|---|
| **c5-P03-SUBLINGUAL** · 3D sublingual: las gotas debajo de la lengua · 3D DIGITAL · entra en [PRODUCTO] | **Nanobanana:** Render 3D médico realista vertical 9:16, corte de perfil de una boca: gotas de líquido rosa debajo de la lengua que atraviesan la mucosa hacia los vasos sanguíneos, fondo azul oscuro. Nadie más en cuadro. Sin texto. · **Veo:** Slow push-in as the pink drops soak in under the tongue and glowing particles travel into the blood vessels. No text, no dialogue. · _G5 plano 3 (auditoría 02-10): en la ref va en 6,00-8,97 s · pantalla completa · en la ref es un macro de la oreja con el parche y los dedos que lo presionan: acá corta al 3D sublingual GENERADO (no del banco) justo cuando la voz dice «unas gotas debajo de la lengua» (la pipeta nunca a la boca en UGC). Subtítulo en caja blanca: «Mentra · gotero sublingual, unas gotas debajo de la lengua.» · SE GENERA (arranca a 6,0 s (< 7 s) y los 3D sublinguales del banco ya están usados; 04-10)_ |
| **c5-P05-SILLON** · relajado en el sillón gris, ojos cerrados · ACTING · entra en [PRODUCTO] · **= MISMO HOMBRE DEL A-ROLL («Selfie»)** | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 58 años, remera amarilla, sentado, recostado en un sillón gris ante una pared azul con un cuadro; ojos cerrados, relajado, sonríe, no mira a cámara. Luz cálida de día. Plano abierto. no text. · **Veo:** Static camera. He leans back, breathes out slowly and smiles with his eyes closed. Mouth closed. No dialogue. · _G5 plano 5 (auditoría 02-10): en la ref va en 11,10-15,18 s · VIDEO, plano más abierto (en la ref la boca se mueve como un suspiro, sin subtítulo: acá mudo). Cartel «Tocá el botón de MÁS INFORMACIÓN y conseguí los tuyos.» (y 22-35 %); el «solo disponible en FLORAVANCE.COM» de la ref NO va._ |

---

## R70 · c6 · 6 · de G6 — "Lo que me ayudó después de años" + Día 30 (sin voz, textos en pantalla)

Referencia **G6** · sin voz, textos en pantalla. · **4 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G6.jpg`_ — G6 @ 1,2 s · el médico le muestra el producto al paciente (plano 1 de 4).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G6-02.jpg`_ — **02 · el hombre en el sillón mira el frasco** · G6 @ 4,15 s (2,57-5,73 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G6-03.jpg`_ — **03 · la pareja duerme abrazada (siesta)** · G6 @ 7,45 s (5,73-9,17 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G6-endcard.jpg`_ — **04 · placa final con el producto (endcard)** · G6 @ 15,88 s (9,17-16,88 s)

### CLIPS MUDOS A GENERAR · 4 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el médico le muestra el frasco al paciente** · [TEXTO 1] — **VIDEO** · ref 0,00-2,57 s · estilo ref: filmado por otro, doctor de bata blanca en el consultorio muestra el producto (acá el frasco) a un paciente de remera amarilla; no mira a cámara (en la ref mueve la boca: acá mudo, boca cerrada) · TEXTOS EN PANTALLA: «Lo que me ayudó a bajar el zumbido en el oído después de años.» (arriba) + «15 gotas debajo de la lengua, a la mañana y a la noche.» (caja blanca, abajo) | **Nanobanana:** ugc, iphone shot. Médico argentino 42 años, pelo oscuro, bata blanca, sentado al escritorio, le muestra un frasco de gotero Mentra a un paciente de remera amarilla de espaldas; mira al paciente, no mira a cámara, amable. Plano medio. · **Veo:** Static camera. The doctor holds the Mentra bottle toward the patient and nods kindly. Mouth closed. No dialogue. |
| **02 · el hombre en el sillón mira el frasco** · [TEXTO 1] — **VIDEO** · ref 2,57-5,73 s · estilo ref: filmado por otro, hombre mayor en un sillón con luz de lámpara, mano en la oreja, cabizbajo, mira el producto (en la ref se coloca el parche: acá NO se aplica nada) · el texto 1 sigue encima | **Nanobanana:** ugc, iphone shot. Hombre argentino 65 años, canoso, sentado en un sillón de cuero marrón junto a una lámpara, mano en la oreja, pensativo, mira el frasco de gotero Mentra en su otra mano, no mira a cámara. Plano medio. · **Veo:** Static camera. He keeps a hand on his ear and turns the Mentra bottle in his fingers, pensive. No dialogue. |
| **03 · la pareja duerme abrazada (siesta)** · [TEXTO 3] — **VIDEO** · ref 5,73-9,17 s · estilo ref: filmado por otro, pareja mayor durmiendo abrazada, de perfil, luz tenue (en la ref de noche y con el parche detrás de la oreja de él: acá siesta de día, sin parche) · TEXTO EN PANTALLA: «DÍA 30.» | **Nanobanana:** ugc, iphone shot. Pareja argentina de 65 años acostada, dormida abrazada, serenos, ojos cerrados, de perfil, no miran a cámara; siesta de día, cortina corrida, luz cálida. Plano medio desde el pie de la cama. no text. · **Veo:** Static camera. The couple sleeps peacefully, breathing slowly. No dialogue. |
| **04 · placa final con el producto (endcard)** · [TEXTO 4] — **IMAGEN fija** · ref 9,17-16,88 s (7,7 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque (fondo quieto; se mueven los textos y el producto): título dorado que sube desde abajo y se asienta arriba, lista con checks, botón y píldora con una mano que toca · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». El botón «Pídelo en Floravance.com» de la ref NO va. | **Nanobanana:** Placa de diseño gráfico 9:16: bosque frondoso con luz de sol; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

---

## R71 · c1 · 1 · de G7 — Médico «Si tenés un zumbido en el oído, prestá atención» (sin voz, textos en pantalla)

Referencia **G7** · sin voz, textos en pantalla. · **8 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G7.jpg`_ — G7 @ 1,5 s · el médico de quirófano se señala la oreja (plano 1 de 8).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G7-02.jpg`_ — **02 · el mismo médico, en el consultorio, con el frasco** · G7 @ 4,32 s (3,1-5,53 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G7-03.jpg`_ — **03 · el gotero y el oído que se calma (imagen fundida)** · G7 @ 7,12 s (5,53-8,7 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G7-endcard.jpg`_ — **08 · placa final con el producto (endcard)** · G7 @ 29,73 s (23,17-30,73 s)

### CLIPS MUDOS A GENERAR · 8 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el médico de quirófano se señala la oreja** · [TEXTO 1] — **VIDEO** · ref 0,00-3,10 s · estilo ref: filmado por otro, médico con gorro y ropa quirúrgica, de pie, de frente, mira a cámara, serio, se señala la oreja con el índice, quirófano al fondo · TEXTO EN PANTALLA: «Si tenés un zumbido en el oído, prestá atención.» (y≈0,24) | **Nanobanana:** ugc, iphone shot. Médico argentino 40 años, gorro y ambo quirúrgico celeste, de pie en un quirófano, mira a cámara, serio, se señala la oreja con el índice. Luz fría de día. Plano medio. no text. · **Veo:** Static camera. He points to his ear with his index finger, looking at the camera, serious. Mouth closed. No dialogue. |
| **02 · el mismo médico, en el consultorio, con el frasco** · [SIN TEXTO] — **VIDEO** · ref 3,10-5,53 s · estilo ref: filmado por otro, el mismo médico en un consultorio de otorrino, de frente, mira a cámara, serio → sonrisa leve, con el parche y el sobre (acá el frasco; en la ref se lleva el parche detrás de la oreja: acá NO). Sin texto: el «Un parche que se coloca detrás de la oreja» de la ref no pasa. | **Nanobanana:** ugc, iphone shot. El mismo médico argentino 40 años, ahora con bata blanca, de pie en su consultorio de otorrino, mira a cámara, sonrisa leve; sostiene un frasco de gotero Mentra cerrado a la altura del pecho. Plano medio. · **Veo:** Static camera. He raises the Mentra bottle toward the camera with a slight smile. Mouth closed. No dialogue. |
| **03 · el gotero y el oído que se calma (imagen fundida)** · [TEXTO 2] — **VIDEO** · ref 5,53-8,70 s · estilo ref: render 3d médico, UNA imagen fundida (foto arriba, anatomía abajo, sin costura): en la ref una mano presiona el parche detrás de la oreja (acá el gotero afuera junto al mentón); el nervio pasa de naranja inflamado a VERDE sano hacia 8,2 s · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (y≈0,40) | **Nanobanana:** Imagen fundida: arriba, hombre argentino 45 años sentado de perfil, tranquilo, no mira a cámara, sostiene el gotero de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada; abajo, render 3D del oído, nervio naranja inflamado. · **Veo:** Static camera. The orange inflamed nerve slowly turns healthy green while he holds the dropper still, mouth closed, no drops falling. No dialogue. |
| **04 · la cabeza translúcida: la sangre sube al oído (3D)** · [TEXTO 3] — **VIDEO** · ref 8,70-11,87 s · estilo ref: render 3d médico, cabeza translúcida de perfil con el cerebro y el nervio en rojo, partículas de colores hacia el oído (en la ref nacen en un parche en el cuello: acá suben por los vasos) · TEXTO EN PANTALLA: «No lo elimina. Sí lo reduce.» (y≈0,24) | **Nanobanana:** Render 3D médico realista vertical: cabeza humana translúcida de perfil, cerebro y nervio auditivo en rojo, partículas de colores que suben por los vasos del cuello hacia el oído, fondo violeta oscuro. Sin texto. · **Veo:** Slow push-in as the colored particles flow up the neck vessels into the ear and the red nerve softens to a calm glow. No text, no dialogue. |
| **05 · la siesta plácida** · [TEXTO 4] — **VIDEO** · ref 11,87-15,03 s · estilo ref: filmado por otro, close-up de un hombre durmiendo de costado, sereno, luz cálida tenue (en la ref de noche: acá siesta de día) · TEXTO EN PANTALLA: «¿Te imaginás todas tus noches en silencio?» (y≈0,24) | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, barba gris, acostado de costado, dormido, plácido, no mira a cámara; siesta de día, persiana a medio bajar, luz cálida. Close-up a la altura de la almohada. no text. · **Veo:** Static camera. He sleeps peacefully, breathing slowly. No dialogue. |
| **06 · camina feliz hacia cámara** · [SIN TEXTO] — **VIDEO** · ref 15,03-19,10 s · estilo ref: filmado por otro, hombre con polo azul oscuro en un sendero florido, de frente, mira a cámara, feliz; baja la vista ~16 s y mira arriba ~18 s (el sendero pasa a una galería vidriada con plantas, puertas adentro). Sin texto: el «VOLVER A ESCUCHAR EL SILENCIO» de la ref no está en el texto del cliente de G7. | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 55 años, barba gris, polo azul oscuro, de pie, camina hacia cámara por una galería vidriada con plantas; mira a cámara, feliz. Luz de día. Plano americano. no text. · **Veo:** Static camera. He walks toward the camera, glances down, then looks up smiling. Mouth closed. No dialogue. |
| **07 · el frasco en la mano, en el living** · [TEXTO 5] — **VIDEO** · ref 19,10-23,17 s · estilo ref: filmado por otro, hombre con polo negro de pie en el living, de frente, mira a cámara, muy feliz, con el parche en una mano y el sobre en la otra (acá el frasco) · TEXTO EN PANTALLA: «Tocá el botón de MÁS INFORMACIÓN y conseguí el tuyo.» (y≈0,68, bajo la cara) | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 55 años, barba gris, polo negro, de pie en el living, mira a cámara, muy feliz; sostiene un frasco de gotero Mentra cerrado a la altura del pecho. Plano medio. · **Veo:** Static camera. He raises the Mentra bottle slightly and smiles at the camera. Mouth closed. No dialogue. |
| **08 · placa final con el producto (endcard)** · [TEXTO 6] — **IMAGEN fija** · ref 23,17-30,73 s (7,6 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque (fondo quieto; se mueven los textos y el producto): título dorado, lista con checks, botón y píldora con una mano que toca · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». El botón «Pídelo en Floravance.com» de la ref NO va. | **Nanobanana:** Placa de diseño gráfico 9:16: bosque verde con musgo y sol entre los troncos; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

---

## R71 · c2 · 2 · de G8 — Testimonio + Día 30 (selfies → selfie en la cocina)

Referencia **G8** · clip de 8 s. · **2 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G8.jpg`_ — G8 @ 12 s · el hombre habla en selfie en la cocina (plano 4, 7,2-17,3 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (el a-roll recién entra a los 7,2 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G8-P01-SELFIE-CAMA.jpg`_ — **c2-P01-SELFIE-CAMA** · selfie en la cama acercando el frasco · G8 @ 1,2 s (0-2,4 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G8-P02-SELFIE-GOTERO.jpg`_ — **c2-P02-SELFIE-GOTERO** · selfie: el gotero afuera con el líquido rosa · G8 @ 3,24 s (2,4-4,07 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G8-P03-CANSADO.jpg`_ — **c2-P03-CANSADO** · acostado, se frota la cara y los ojos · G8 @ 5,65 s (4,07-7,23 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G8-endcard.jpg`_ — **c2-P05-ENDCARD** · placa final con el producto (endcard) · G8 @ 23,87 s (17,3-24,87 s)

### PROMPT DE IMAGEN (Nanobanana) — COCINATAZA

```
ugc, iphone selfie shot. Hombre argentino 48 años, camisa de jean, de pie en su cocina con alacenas de madera, mira a cámara, feliz, taza de café en la mano. Luz de día. Plano medio corto. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 2 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | CocinaTaza | DOLOR + PRUEBA | **≈8,4 s** habla · 112 fonemas |
| 2 | CocinaTaza | PRODUCTO + OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · DOLOR + PRUEBA**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "De noche, ese zumbido en el oído se hacía más fuerte y no me dejaba dormir. 30 días con Mentra y por fin descanso como hacía años que no. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · PRODUCTO + OFERTA**
```
[UGC SELFIE SHOT, MALE, 48, ARGENTINIAN.] Audioline: "Es un gotero sublingual; te dejo el link abajo. **Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Es un punto clave.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 4

| plano | prompts |
|---|---|
| **c2-P01-SELFIE-CAMA** · selfie en la cama acercando el frasco · SELFIE · entra en [DOLOR + PRUEBA] · **= MISMO HOMBRE DEL A-ROLL («Cocinataza»)** | **Nanobanana:** ugc, iphone selfie shot. Hombre argentino 48 años, remera blanca, sentado en la cama, mira a cámara, serio, boca cerrada; acerca un frasco de gotero Mentra cerrado al lente. Dormitorio de día con televisor. Plano cercano. · **Veo:** Static camera. He brings the Mentra bottle close to the lens, then pulls it back, serious. Mouth closed. No dialogue. · _G8 plano 1 (auditoría 02-10): en la ref va en 0,00-2,40 s · pantalla completa · VIDEO selfie (en la ref muestra el sobre con el parche: acá el frasco). Cartel «Lo que me ayudó a bajar el zumbido en el oído después de años.» de 0 a 7,1 s (cruza los 3 primeros planos)._ |
| **c2-P02-SELFIE-GOTERO** · selfie: el gotero afuera con el líquido rosa · SELFIE · entra en [DOLOR + PRUEBA] · **= SOBRE LA IMAGEN «c2-P01-SELFIE-CAMA»** | **Nanobanana:** Sobre «c2-P01-SELFIE-CAMA»: gotero de Mentra con líquido rosa en la mano, junto al mentón. · **Veo:** Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue. · _G8 plano 2 (auditoría 02-10): en la ref va en 2,40-4,07 s · VIDEO selfie (en la ref se lleva el parche detrás de la oreja: acá el gotero afuera, nada se aplica; la pipeta nunca a la boca). El cartel del hook sigue encima._ |
| **c2-P03-CANSADO** · acostado, se frota la cara y los ojos · SELFIE · entra en [DOLOR + PRUEBA] · **= MISMO HOMBRE DEL A-ROLL («Cocinataza»)** | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 48 años, remera blanca, acostado boca arriba, cansado y molesto, se frota la cara y los ojos, no mira a cámara. Dormitorio de día, cortinas cerradas, luz tenue. Plano cercano cenital. no text. · **Veo:** Static camera. He rubs his face and eyes, tired and annoyed. No dialogue. · _G8 plano 3 (auditoría 02-10): en la ref va en 4,07-7,23 s · VIDEO (en la ref de NOCHE y con el parche detrás de la oreja: acá de día con las cortinas cerradas, sin parche). El cartel del hook sigue encima hasta 7,1 s._ |
| **c2-P05-ENDCARD** · placa final con el producto (endcard) · PRODUCT · entra en [PRODUCTO + OFERTA] | **Nanobanana:** Placa de diseño gráfico 9:16: bosque verde con sol entre las hojas; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima · _G8 plano 5 (auditoría 02-10): en la ref va en 17,30-24,87 s · IMAGEN fija: endcard ANIMADA en edición (la misma que G7: título ~0,4 s, lista ~2,4-3,9 s, botón ~4,4 s, píldora con la mano ~5,4 s). Textos del cliente ADENTRO; el botón «Pídelo en Floravance.com» NO va._ |

---

## R71 · c3 · 3 · de G9 — Médico «Si tenés un pitido en el oído, prestá atención» (sin voz, textos en pantalla)

Referencia **G9** · sin voz, textos en pantalla. · **9 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G9.jpg`_ — G9 @ 1,5 s · el médico de bata con el producto (plano 1 de 8).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G9-02.jpg`_ — **02 · el mismo médico, en el quirófano, con el frasco** · G9 @ 4,32 s (3,1-5,53 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G9-03a.jpg`_ — **03a · el gotero junto al mentón (arriba del split)** · G9 @ 7,12 s (5,53-8,7 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G9-endcard.jpg`_ — **08 · placa final con el producto (endcard)** · G9 @ 29,9 s (23,17-30,9 s)

### CLIPS MUDOS A GENERAR · 9 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el médico de bata con el frasco en alto** · [TEXTO 1] — **VIDEO** · ref 0,00-3,10 s · estilo ref: filmado por otro, médico con bata blanca en el consultorio, de frente, mira a cámara, serio → sonrisa leve; sube el parche con una mano y tiene el sobre en la otra (acá: sube el frasco) · TEXTO EN PANTALLA: «Si tenés un pitido en el oído, prestá atención.» (y≈0,24) | **Nanobanana:** ugc, iphone shot. Médico argentino 55 años, pelo canoso corto, bata blanca, de pie en su consultorio, mira a cámara, serio; sostiene en alto un frasco de gotero Mentra cerrado. Luz fría de día. Plano medio. · **Veo:** Static camera. He lifts the Mentra bottle a little higher and his serious face turns into a slight smile. Mouth closed. No dialogue. |
| **02 · el mismo médico, en el quirófano, con el frasco** · [SIN TEXTO] — **VIDEO** · ref 3,10-5,53 s · estilo ref: filmado por otro, el mismo médico con ropa quirúrgica VERDE en un quirófano, de frente, mira a cámara, serio → sonrisa; se pone el parche detrás de la oreja (acá NO: muestra el frasco). Sin texto: el «Un parche que se coloca detrás de la oreja» de la ref no pasa. | **Nanobanana:** ugc, iphone shot. El mismo médico argentino 55 años, ahora con ambo quirúrgico verde, de pie en un quirófano, mira a cámara, sonríe; muestra un frasco de gotero Mentra cerrado en la mano. Plano medio. · **Veo:** Static camera. He shows the Mentra bottle to the camera and smiles. Mouth closed. No dialogue. |
| **03a · el gotero junto al mentón (arriba del split)** · [TEXTO 2] — **VIDEO** · ref 5,53-8,70 s · estilo ref: mitad de ARRIBA, una mano pega el parche detrás de la oreja (acá: hombre de perfil con el gotero afuera junto al mentón, boca cerrada, nada se aplica) · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (y≈0,40, arriba de la costura) | **Nanobanana:** ugc, iphone shot. Close-up de perfil de un hombre argentino 50 años, sentado, sereno, no mira a cámara; sostiene el gotero de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada. Fondo beige de día. · **Veo:** Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue. |
| **03b · el oído de naranja a verde (abajo del split)** · [TEXTO 2] — **VIDEO** · ref 5,53-8,70 s · estilo ref: render 3d médico, mitad de ABAJO: corte anatómico del oído, el nervio pasa de naranja inflamado a VERDE sano hacia 7,9 s | **Nanobanana:** Render 3D médico realista del oído en corte, con el tímpano, los huesecillos y el nervio auditivo inflamados en naranja, fondo beige claro. Sin texto. · **Veo:** Static camera. The orange inflamed tissue slowly turns healthy green. No text, no dialogue. |
| **04 · la cabeza translúcida: la sangre sube al oído (3D)** · [TEXTO 3] — **VIDEO** · ref 8,70-11,87 s · estilo ref: render 3d médico, cabeza translúcida de perfil con cerebro y nervio en rojo, partículas de colores (en la ref desde un parche en el cuello: acá suben por la sangre) · TEXTO EN PANTALLA: «No lo elimina. Sí lo reduce.» (y≈0,24) | **Nanobanana:** Render 3D médico realista: cabeza humana translúcida de perfil, cerebro y nervio auditivo en rojo, partículas doradas que suben por la sangre del cuello hacia el oído, fondo azul petróleo. Sin texto. · **Veo:** Slow push-in as golden particles rise through the neck into the ear and the red nerve calms to a soft glow. No text, no dialogue. |
| **05 · la siesta** · [TEXTO 4] — **VIDEO** · ref 11,87-15,03 s · estilo ref: filmado por otro, close-up de un hombre mayor durmiendo, sereno, luz cálida (en la ref de noche: acá siesta de día) · TEXTO EN PANTALLA: «¿Te imaginás todas tus noches en silencio?» (y≈0,24) | **Nanobanana:** ugc, iphone shot. Hombre argentino 65 años, calvo, acostado boca arriba, dormido, plácido, no mira a cámara; siesta de día, luz cálida entre las cortinas. Close-up desde el costado de la cama. no text. · **Veo:** Static camera. He sleeps deeply, breathing slowly. No dialogue. |
| **06 · camina feliz hacia cámara** · [SIN TEXTO] — **VIDEO** · ref 15,03-19,10 s · estilo ref: filmado por otro, hombre con polo azul oscuro camina hacia cámara en un jardín florido, de frente, mira a cámara, feliz (el jardín pasa a un pasillo con macetas, puertas adentro). Sin texto: el «VOLVER A ESCUCHAR EL SILENCIO» de la ref no está en el texto del cliente de G9. | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 65 años, calvo, polo azul oscuro, de pie, camina hacia cámara por el pasillo de su casa con macetas florecidas; mira a cámara, feliz. Luz de día. Plano americano. no text. · **Veo:** Static camera. He walks toward the camera smiling. Mouth closed. No dialogue. |
| **07 · el frasco en la mano, en el living** · [TEXTO 5] — **VIDEO** · ref 19,10-23,17 s · estilo ref: filmado por otro, el mismo hombre en el living, de frente, mira a cámara, muy feliz, con el parche y el sobre (acá el frasco) · TEXTO EN PANTALLA: «Tocá el botón de MÁS INFORMACIÓN y conseguí el tuyo.» (y≈0,69) | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 65 años, calvo, polo azul oscuro, de pie en el living, mira a cámara, muy feliz; sostiene un frasco de gotero Mentra cerrado junto al pecho. Luz de día. Plano medio. · **Veo:** Static camera. He holds up the Mentra bottle and laughs softly at the camera. Mouth closed. No dialogue. |
| **08 · placa final con el producto (endcard)** · [TEXTO 6] — **IMAGEN fija** · ref 23,17-30,90 s (7,7 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque (fondo quieto; se mueven los textos y el producto) · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». El botón «Pídelo en Floravance.com» de la ref NO va. | **Nanobanana:** Placa de diseño gráfico 9:16: claro de bosque con helechos y luz de mañana; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

---

## R71 · c4 · 4 · de G10 — «Me dijeron que aprenda a vivir con esto» + noches tranquilas (sin voz, textos en pantalla)

Referencia **G10** · sin voz, textos en pantalla. · **6 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G10.jpg`_ — G10 @ 2 s · el médico con la banda de luz roja (plano 1 de 5), texto amarillo abajo.

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G10-02a.jpg`_ — **02a · el gotero junto al mentón (arriba del split)** · G10 @ 7,08 s (5,07-9,1 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G10-endcard.jpg`_ — **05 · placa final con el producto (endcard)** · G10 @ 24,1 s (17,43-25,1 s)

### CLIPS MUDOS A GENERAR · 6 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el médico con la banda de luz roja y el frasco** · [TEXTO 1] — **VIDEO** · ref 0,00-5,07 s · estilo ref: filmado por otro, médico con anteojos, bata y estetoscopio, de frente, mira a cámara, serio → sonrisa leve; sostiene una banda LED roja frente a cámara (la aparta ~2,7 s) y acerca el producto (acá el frasco), toma continua · TEXTO EN PANTALLA: «“Me dijeron que tenía que aprender a vivir con mi zumbido en el oído.”» (AMARILLO, abajo) | **Nanobanana:** ugc, iphone shot. Médico argentino 60 años, anteojos, bata blanca y estetoscopio, de pie en su consultorio, mira a cámara, serio; sostiene una banda de luz roja frente al lente y un frasco de gotero Mentra cerrado. Plano medio. · **Veo:** Static camera. He moves the red light band aside and brings the Mentra bottle close to the lens, with a slight smile. Mouth closed. No dialogue. |
| **02a · el gotero junto al mentón (arriba del split)** · [SIN TEXTO] — **VIDEO** · ref 5,07-9,10 s · estilo ref: mitad de ARRIBA, una mano pega el parche detrás de la oreja (acá: hombre de perfil con el gotero afuera junto al mentón, boca cerrada, nada se aplica) | **Nanobanana:** ugc, iphone shot. Close-up de perfil de un hombre argentino 58 años, barba canosa, sentado, sereno, no mira a cámara; sostiene el gotero de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada. Fondo crema. · **Veo:** Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue. |
| **02b · el oído de naranja a verde (abajo del split)** · [SIN TEXTO] — **VIDEO** · ref 5,07-9,10 s · estilo ref: render 3d médico, mitad de ABAJO: corte anatómico, el nervio pasa de naranja a VERDE hacia 7,9 s | **Nanobanana:** Render 3D médico realista del oído en corte, la cóclea y el nervio auditivo inflamados en naranja, fondo gris azulado. Sin texto. · **Veo:** Static camera. The orange inflamed cochlea and nerve slowly turn healthy green. No text, no dialogue. |
| **03 · la sangre llega a la cóclea (3D)** · [TEXTO 2] — **VIDEO** · ref 9,10-12,37 s · estilo ref: render 3d médico, oreja y cuello en anatomía azul, partículas doradas hacia la cóclea en espiral (en la ref desde un parche celeste: acá por los vasos) · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (en la ref este plano no lleva texto) | **Nanobanana:** Render 3D médico realista: oreja y cuello en anatomía azul translúcida, partículas doradas que viajan por los vasos hacia la cóclea en espiral, fondo azul oscuro. Sin texto. · **Veo:** Slow push-in as golden particles travel through the vessels and swirl into the cochlea. No text, no dialogue. |
| **04 · la pareja duerme abrazada, vista desde arriba (siesta)** · [TEXTO 3] — **VIDEO** · ref 12,37-17,43 s · estilo ref: filmado por otro, pareja mayor durmiendo abrazada, plano desde arriba, serenos (en la ref de noche: acá siesta de día) · TEXTO EN PANTALLA: «¿Te imaginás noches más tranquilas? · Con el pitido más bajo · Simplemente CALMA.» (arriba, y≈0,26) | **Nanobanana:** ugc, iphone shot. Pareja argentina de 70 años acostada, dormida abrazada, plácidos, ojos cerrados, no miran a cámara; siesta de día, sábanas blancas, luz suave. Plano cenital desde arriba de la cama. no text. · **Veo:** Static overhead camera. The couple sleeps peacefully, breathing slowly. No dialogue. |
| **05 · placa final con el producto (endcard)** · [TEXTO 4] — **IMAGEN fija** · ref 17,43-25,10 s (7,7 s) · estilo ref: endcard ANIMADA (igual que G9) — placa de diseño gráfico sobre bosque · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». El botón «Pídelo en Floravance.com» de la ref NO va. | **Nanobanana:** Placa de diseño gráfico 9:16: bosque de pinos con luz dorada de tarde; abajo, un frasco de gotero Mentra cerrado sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

---

## R71 · c5 · 5 · de G11 — «Pensé que sería para siempre» + absorción (sin voz, textos en pantalla)

Referencia **G11** · sin voz, textos en pantalla · sin auditoría. · **7 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G11.jpg`_ — G11 @ 2,2 s · el médico mira lo que tiene en las manos (plano 1 de 7).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G11-02.jpg`_ — **02 · el médico le muestra el frasco al paciente en la camilla** · G11 @ 6,45 s (4,53-8,37 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G11-endcard.jpg`_ — **07 · placa final con el producto (endcard)** · G11 @ 29,25 s (22,53-30,25 s)

### CLIPS MUDOS A GENERAR · 7 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el médico examina el frasco** · [TEXTO 1] — **VIDEO** · ref 0,00-4,53 s · estilo ref: filmado por otro, médico con bata y estetoscopio, de pie, mira hacia abajo lo que tiene en las manos, póster de anatomía del oído detrás, luz fría de consultorio · TEXTO EN PANTALLA: «Pensé que mi zumbido en el oído sería para siempre…» (y≈0,64) | **Nanobanana:** ugc, iphone shot. Médico argentino 50 años, barba prolija, bata blanca y estetoscopio, de pie ante un póster del oído, mira hacia abajo, concentrado, no mira a cámara; examina un frasco de gotero Mentra en sus manos. Plano medio. · **Veo:** Static camera. He turns the Mentra bottle in his hands, reading the label, focused. Mouth closed. No dialogue. |
| **02 · el médico le muestra el frasco al paciente en la camilla** · [SIN TEXTO] — **VIDEO** · ref 4,53-8,37 s · estilo ref: filmado por otro, el médico con guantes azules coloca un parche detrás de la oreja de un paciente ~42 recostado de perfil en el consultorio (acá NO se coloca nada: le muestra el frasco). Sin texto: el «Un parche al día detrás de la oreja» de la ref no pasa. | **Nanobanana:** ugc, iphone shot. El mismo médico argentino 50 años, guantes azules, de pie junto a un paciente acostado de perfil en la camilla; le muestra un frasco de gotero Mentra, atento; el paciente, tranquilo, no mira a cámara. Plano medio. · **Veo:** Static camera. The doctor shows the Mentra bottle to the patient, who nods calmly. No dialogue. |
| **03 · las gotas debajo de la lengua pasan a la sangre (3D)** · [TEXTO 2] — **VIDEO** · ref 8,37-11,10 s · estilo ref: render 3d médico, un parche emite partículas brillantes que atraviesan las capas de la piel (acá: las gotas debajo de la lengua atraviesan la mucosa hacia la sangre) · TEXTO EN PANTALLA: «Absorción sublingual: entra directo a la sangre.» (cajas naranjas por palabra) | **Nanobanana:** Render 3D médico realista en corte: gotas rosadas debajo de la lengua que atraviesan la mucosa y entran a los vasos sanguíneos como partículas brillantes, fondo azul oscuro. Sin texto. · **Veo:** Slow push-in as the pink drops seep through the tissue under the tongue and glowing particles enter the blood vessels. No text, no dialogue. |
| **04 · la sangre lleva los activos (3D)** · [TEXTO 2] — **VIDEO** · ref 11,10-13,40 s · estilo ref: render 3d médico, glóbulos rojos y partículas luminosas circulando dentro de un vaso sanguíneo (el texto 2 sigue encima) · SE GENERA (04-10, prompt vs prompt: el clip r64-c7 es un corte de oído con partículas multicolor hacia la cóclea, no el interior de un vaso con glóbulos y partículas doradas) | **Nanobanana:** Render 3D médico realista: interior de un vaso sanguíneo con glóbulos rojos y pequeñas partículas doradas luminosas que circulan, fondo rojo profundo. Sin texto. · **Veo:** Slow push-in along the vessel as red blood cells and golden particles flow past. No text, no dialogue. |
| **05 · la sangre llega al oído (3D)** · [TEXTO 3] — **VIDEO** · ref 13,40-17,47 s · estilo ref: render 3d médico, cabeza transparente de perfil con el oído interno y los nervios, un flujo luminoso que nace en un parche detrás de la oreja (acá sube por los vasos del cuello) · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (en la ref este tramo no tiene cartel) | **Nanobanana:** Render 3D médico realista: cabeza transparente de perfil con el oído interno y el nervio auditivo, un flujo de luz dorada que sube por los vasos del cuello hasta el oído, fondo azul. Sin texto. · **Veo:** Slow push-in as the golden light flows up the neck vessels and fills the inner ear. No text, no dialogue. |
| **06 · el paciente en calma** · [TEXTO 4] — **VIDEO** · ref 17,47-22,53 s · estilo ref: filmado por otro, hombre ~42 sentado y recostado en un sillón blanco de consultorio, cabeza hacia atrás, ojos cerrados, de perfil, tranquilo, «disfrutando del silencio» · TEXTO EN PANTALLA: «VOLVER A ESCUCHAR EL SILENCIO DE NUEVO.» (MAYÚSCULA, y≈0,64) | **Nanobanana:** ugc, iphone shot. Hombre argentino 42 años, sentado y recostado en un sillón blanco de consultorio, cabeza hacia atrás, ojos cerrados, aliviado, de perfil, no mira a cámara. Luz de día. Plano medio. no text. · **Veo:** Static camera. He breathes out slowly with his eyes closed, relaxed. No dialogue. |
| **07 · placa final con el producto (endcard)** · [TEXTO 5] — **IMAGEN fija** · ref 22,53-30,25 s (7,7 s) · estilo ref: endcard ANIMADA — el producto centrado sobre un bosque verde soleado con los textos publicitarios · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». Fuera «Tinicalm by Floravance», «Pérdida auditiva», «Efectivo y seguro». | **Nanobanana:** Placa de diseño gráfico 9:16: bosque verde soleado con un arroyo; al centro, un frasco de gotero Mentra cerrado sobre una piedra con musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

---

## R71 · c6 · 6 · de G12 — Médico «Miles de personas hablan de esto» (sin voz, textos en pantalla)

Referencia **G12** · sin voz, textos en pantalla · sin auditoría. · **6 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G12.jpg`_ — G12 @ 1,5 s · el médico se señala la oreja en la sala de espera (plano 1 de 6).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G12-02.jpg`_ — **02 · el mismo médico con el frasco** · G12 @ 5,65 s (3,1-8,2 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r70-r71/G12-endcard.jpg`_ — **06 · placa final con el producto (endcard)** · G12 @ 24,7 s (17,9-25,7 s)

### CLIPS MUDOS A GENERAR · 6 (Nanobanana → Veo, 3-4 s)

| clip | prompts |
|---|---|
| **01 · el médico se señala la oreja en la sala de espera** · [TEXTO 1] — **VIDEO** · ref 0,00-3,10 s · estilo ref: filmado por otro, hombre ~50 con bata blanca señala su oreja con el índice, mira a cámara, en la sala de espera de una clínica con pacientes sentados detrás · TEXTO EN PANTALLA: «Si tenés un zumbido en el oído, prestá atención.» (y≈0,24) | **Nanobanana:** ugc, iphone shot. Médico argentino 50 años, bata blanca, de pie en la sala de espera de una clínica con pacientes sentados detrás, mira a cámara, serio, se señala la oreja con el índice. Plano medio. no text. · **Veo:** Static camera. He points to his ear with his index finger, looking at the camera. Mouth closed. No dialogue. |
| **02 · el mismo médico con el frasco** · [TEXTO 2] — **VIDEO** · ref 3,10-8,20 s · estilo ref: filmado por otro, el mismo médico en el consultorio, mira a cámara, sostiene un disco (el parche) cerca de la oreja y el sobre (acá: el frasco a la altura del hombro) · TEXTO EN PANTALLA: «Miles de personas ya están hablando de esto.» (y≈0,24) | **Nanobanana:** ugc, iphone shot. El mismo médico argentino 50 años, bata blanca, de pie en su consultorio, mira a cámara, seguro; muestra un frasco de gotero Mentra cerrado a la altura del hombro. Luz de día. Plano medio. · **Veo:** Static camera. He holds the Mentra bottle up near his shoulder and nods at the camera. Mouth closed. No dialogue. |
| **03 · el hombre con el gotero junto al mentón** · [SIN TEXTO] — **VIDEO** · ref 8,20-11,30 s · estilo ref: filmado por otro, hombre ~55 que se aplica un parche detrás de la oreja, no mira a cámara (acá: el gotero afuera junto al mentón, boca cerrada, nada se aplica). Sin texto: el «Aplicación transdérmica» de la ref no pasa. | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años, canoso, sentado en su living, de perfil, tranquilo, no mira a cámara; sostiene el gotero de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada. Plano medio corto. · **Veo:** Static camera. He holds the dropper still near his chin, mouth closed, no drops falling. No dialogue. |
| **04 · la cabeza translúcida vista desde atrás (3D)** · [TEXTO 3] — **VIDEO** · ref 11,30-14,50 s · estilo ref: render 3d médico, cabeza y cuello translúcidos de espaldas/perfil, el cerebro, un parche circular detrás de la oreja y estelas de luz multicolor por el cuello (acá sin parche: las estelas suben por los vasos) · TEXTO EN PANTALLA: «Trabaja el riego del oído, de donde nace el zumbido.» (y≈0,24) · SE GENERA (04-10, prompt vs prompt: el clip r68-ad7 es de PERFIL con fondo violeta; el nuestro, de espaldas con fondo oscuro) | **Nanobanana:** Render 3D médico realista: cabeza y cuello translúcidos vistos desde atrás, el cerebro visible y estelas de luz multicolor que suben por los vasos del cuello hacia el oído, fondo oscuro. Sin texto. · **Veo:** Slow orbit as multicolored light trails rise through the neck vessels toward the ear. No text, no dialogue. |
| **05 · la pareja duerme abrazada (siesta)** · [TEXTO 4] — **VIDEO** · ref 14,50-17,90 s · estilo ref: filmado por otro, pareja ~55 duerme abrazada en la cama, luz tenue de cabecera (en la ref de noche: acá siesta de día) · TEXTO EN PANTALLA: «¿Te imaginás todas tus noches en silencio?» (y≈0,24) | **Nanobanana:** ugc, iphone shot. Pareja argentina de 55 años acostada de costado, dormida, ella lo abraza; serenos, ojos cerrados, no miran a cámara; siesta de día, luz cálida de ventana. Plano medio a la altura de la cama. no text. · **Veo:** Static camera. The couple sleeps peacefully, breathing slowly. No dialogue. |
| **06 · placa final con el producto (endcard)** · [TEXTO 5] — **IMAGEN fija** · ref 17,90-25,70 s (7,8 s) · estilo ref: endcard ANIMADA — el producto sobre un bosque frondoso con los textos publicitarios · TEXTOS ADENTRO DE LA PLACA (cliente): «Recuperá tu silencio · 60 días · 2x1 · Envío gratis» + el CTA «Tocá el botón de MÁS INFORMACIÓN». Fuera «Tinicalm by Floravance», «Pérdida auditiva», «Efectivo y seguro». | **Nanobanana:** Placa de diseño gráfico 9:16: bosque frondoso con troncos altos y luz verde; abajo, dos frascos de gotero Mentra cerrados sobre musgo. Arriba título dorado «Recuperá tu silencio»; lista con checks «60 días», «2x1», «Envío gratis»; al pie píldora blanca con una mano «Tocá el botón de MÁS INFORMACIÓN», sin las comillas. TEXTO SIEMPRE EN ESPAÑOL, exactamente esos textos, sin reemplazar ninguna palabra. · **Veo:** — **IMAGEN fija**, no se anima |

---

## ESTADO DE LOS CONTROLES

### En verde (qa_reno, 03-10)

- **R70** — qa_tanda 8/8 · qa_cruzado · sync_bloques 5/5 · qa_prompts_imagen 29/29 · guion_vs_cliente · qa_coherencia 3/3 · planos_vs_prompts: los 37 planos de G1-G6 con su prompt o declarados (los del a-roll).
- **R71** — qa_tanda 8/8 · qa_cruzado · sync_bloques 2/2 · qa_prompts_imagen 41/41 · guion_vs_cliente · qa_coherencia 1/1 · planos_vs_prompts: los 39 planos de G7-G12 con su prompt o declarados.
- Clip de 8 s declarado en el spec (`"clip_s": 8`): cada bloque de voz termina en punto; el que no llega a 112 fonemas lleva relleno sólo hasta el piso, que se corta en edición.

