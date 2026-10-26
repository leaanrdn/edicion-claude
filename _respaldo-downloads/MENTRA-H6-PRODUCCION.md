# MENTRA — H6 REF · doc de producción

Las **6 piezas** de H6 RENOVADA 4 («REFERENCIAS 4», f1-f6), UGC con IA, con su referencia: el frame del video original, el prompt adaptado a Mentra y **todos los bloques de producción**. Texto **verbatim** del docx del cliente, en bloques de **8 s**. Rehecho el 25-10 sobre el doc de R69 (04-10) con las reglas de hoy.

> Gemelo del PDF `MENTRA-H6-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**De dónde salen estos bloques** — Generados con `armar_bloques.py` desde el guión —nunca a mano— y parseados de ahí para este PDF. Cortados con `scripts/guion/partir_10s.py --clip 8`: **cada bloque termina en punto** y junta todas las oraciones enteras que entren. Excepción: las oraciones del cliente que solas no entran en 8 s (c5, c6), partidas en su pausa natural (raya, dos puntos, punto y coma).

**Bloques de 8 s** — Clip de **8 s** con el cierre actual (`audio sin microfono, voz no aislada.`), sin «Corte.». El bloque que no llega a **112 fonemas** lleva un relleno **corto, sólo hasta el mínimo** (en rojo), pegado al final; se corta en edición.

**Las referencias son de la COMPETENCIA** — Los 6 videos son anuncios de **Tinicalm** (parche detrás de la oreja). Dan formato, encuadre y ritmo; **el parche, la caja y el gesto de pegarlo no pasan**: el producto es siempre el frasco de gotero Mentra. Fuera también el activo inventado «bimposetina» (f1, f3, f6) y la lámina en inglés de f4.

**Qué cambió contra el doc de R69 (04-10)** — Prompts de b-roll sin «vertical 9:16» (19-10) · las **5 endcards se RECICLAN**, no se generan (05-10): placa Mentra de R68/ad7 o R68/ad4 · c4: el bloque [PRODUCTO] vuelve a ir **verbatim entero** (en R69 se recortó en edición porque el clip salió largo) · todos los controles de hoy en verde.

**Réplica declarada** — Variedad, pares parecidos, largo, dosis, «riego», la lista de activos y las frases repetidas vienen del texto del cliente: van **declarados** (`EXCEPCIÓN DECLARADA` + `TEXTO DEL CLIENTE` + `LÉXICO DECLARADO`). «No promete eliminarlo: ayuda a reducirlo» va **verbatim**. c1 y c2 van **VO sobre b-roll** como sus referencias.

## LAS 6 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| H6 · c1 | f1 | VO sobre b-roll plano a plano (los 28 planos de f1): manos con plantas, personas con el cerebro resaltado, 3D del nervio y de la vía; cierra la endcard reciclada | VO + 29 clips |
| H6 · c2 | f2 | VO sobre b-roll plano a plano (los 39 planos de f2): personas con el cerebro resaltado, 3D, selfies con el frasco; carteles tipo chat (caja blanca + emoji) en edición | VO + 39 clips |
| H6 · c3 | f3 | PIP: médica real bata blanca recortada abajo (sobre VERDE, croma; el frasco en la mano desde que nombra Mentra) + fondos 3D y manos con plantas que cambian; placas SEMANA 1 / 4 / 8 | 9 bloques + 23 clips |
| H6 · c4 | f4 | Testimonio: doctor de bata (b-roll) → mujer 65 pelo gris, cárdigan azul, SELFIE con luz de ventana; el frasco en la mano desde que nombra Mentra; endcard reciclada | 5 bloques + 2 clips |
| H6 · c5 | f5 | AUTORIDAD ANIMADA EN LA ESQUINA: doctor 3D Pixar 35 con ambo azul en PIP abajo-izquierda (sobre VERDE) + radiografía mandíbula-oído, 3D del nervio, acting y selfies | 9 bloques + 22 clips |
| H6 · c6 | f6 | PIP chico: doctor 3D Pixar de bata blanca (sobre VERDE) abajo-izquierda sobre b-roll casi todo 3D | 10 bloques + 26 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» y «ENDCARD RECICLADA» no se generan.

---

## H6 · c1 · 1 · de f1 — "Tenés los calmantes más potentes y no te llegan"

Referencia **f1** · faceless. · **29 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f1.jpg`_ — f1 @ 5 s · VO sobre b-roll (planos de personas, plantas y 3D).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f1-01.jpg`_ — **01 · manos moliendo plantas** · f1 @ 0,95 s (0-1,9 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f1-01b.jpg`_ — **01b · insert: cabeza 3D con la espiral naranja** · f1 @ 2,13 s (0,97-3,3 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f1-02.jpg`_ — **02 · se frota detrás de la oreja** · f1 @ 3,3 s (1,9-4,7 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f1-04.jpg`_ — **04 · una ramita de melisa** · f1 @ 7 s (6,5-7,5 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f1-endcard.jpg`_ — **25 · placa final con el producto (endcard)** · f1 @ 64,9 s (60,2-65,9 s)

### CLIPS MUDOS A GENERAR · 23 (Nanobanana → Veo, 3-4 s) + 6 DEL BANCO (no se generan)

**01 · manos moliendo plantas · [HOOK] — **VIDEO** · ref 0,0-1,9 s · estilo ref: close-up manos moliendo en un mortero de piedra, vista cenital, mesa de madera (en la ref hay un frasco de ungüento: acá NO, el frasco entra recién en el plano 18). Cartel del hook encima (texto del cliente) y, desde 0,97 s, el insert 01b.**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que muele hojas de ginkgo y melisa en un mortero de piedra, vista cenital, sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. no text.
```
Veo:
```
Static camera. The hand grinds the green leaves slowly in the mortar. No dialogue.
```

**01b · insert: cabeza 3D con la espiral naranja · [HOOK] — **IMAGEN fija (INSERT)** · ref 0,97-3,3 s · estilo ref: render 3d, cabeza con una espiral naranja en una forma circular con brillo. Va ENCIMA de los clips 01 y 02 (cruza el corte): recuadro SIN borde, x 27-78 %, y 62-92 % del cuadro; entra girando y desenfocado (apertura, en edición). Se genera (en la ref va sin borde sobre dos planos que cambian; si `inserts_referencia.py` la saca limpia, vale la misma).**

Nanobanana:
```
Render 3D de una cabeza humana de perfil con una espiral naranja luminosa en la zona del oído, dentro de una forma circular con brillo, fondo oscuro liso. Nadie más en cuadro. Sin texto.
```
Veo:
```
— **IMAGEN fija**, no se anima
```

**02 · se frota detrás de la oreja · [HOOK] — **VIDEO** · ref 1,9-4,7 s · estilo ref: filmado por otro, hombre mayor DE PERFIL con la mano en la oreja, luz dorada, exterior (en la ref tiene ungüento en la mejilla: acá NO se aplica nada)**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 60 años, canoso, pulóver bordó, sentado junto a la ventana del living de día con luz cálida, se frota cerca de la oreja, molesto. Plano medio de perfil. No mira a cámara. no text.
```
Veo:
```
Static camera. He rubs the spot near his ear with two fingers and frowns. No dialogue.
```

**03 · hojas de ginkgo en la mano · [HOOK] — **VIDEO** · ref 4,7-6,5 s · estilo ref: close-up manos con hojas de ginkgo, campo verde (acá: mesada de cocina con luz de ventana)**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano de hombre mayor que sostiene hojas frescas de ginkgo, mesada de cocina de día con luz de ventana, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text.
```
Veo:
```
Static camera. The hand turns the ginkgo leaves slowly in the light. No dialogue.
```

**04 · una ramita de melisa · [HOOK] — **VIDEO** · ref 6,5-7,5 s · estilo ref: close-up manos con una ramita de vinca de flor violeta (la vinca NO es un activo nuestro → ramita de melisa)**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que sostiene una ramita de melisa con hojas verdes y florcitas blancas, mesada de cocina de día con luz de ventana. Nadie en cuadro salvo la mano. no text.
```
Veo:
```
Static camera. The hand shows the lemon balm sprig and turns it slightly. No dialogue.
```

**04b · nueces de Brasil en la mano · [HOOK] — **VIDEO** · ref 7,5-8,2 s · estilo ref: close-up manos de persona abierta con semillas, campo (las semillas NO son un activo nuestro → nueces de Brasil, la fuente del selenio; el campo pasa a mesada de cocina)**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano abierta con un puñado de nueces de Brasil, mesada de cocina de día con luz de ventana, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text.
```
Veo:
```
Static camera. The open hand tilts slightly and the nuts shift in the palm. No dialogue.
```

**05 · un puñado de hojas frescas · [HOOK] — **VIDEO** · ref 8,2-9,0 s · estilo ref: close-up manos con un manojo de espinaca con raíces y tierra, campo (la espinaca NO es un activo nuestro → hojas de ginkgo y melisa)**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que sostiene un puñado de hojas verdes frescas de ginkgo y melisa, luz de día de ventana, mesada de cocina desenfocada atrás. Nadie en cuadro salvo la mano. no text.
```
Veo:
```
Static camera. The hand lifts the fresh leaves slightly. No dialogue.
```

**06 · el mortero con plantas · [DOLOR 1/2] — **VIDEO · ES EL MISMO CLIP QUE EL 01 (no se genera de nuevo)** · ref 9,0-11,2 s · estilo ref: close-up manos moliendo en el mortero, sin cartel ni insert. En la referencia es la MISMA toma del plano 1, repetida (medido 01-10 con `diferencia_planos.py`, confirmado por la auditoría 02-10): un clip, dos usos.**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que muele hojas de ginkgo y melisa en un mortero de piedra, vista cenital, sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro. no text.
```
Veo:
```
Static camera. The hand grinds the green leaves slowly in the mortar. No dialogue.
```

**07 · enciende la tele · [DOLOR 1/2] — **VIDEO** · ref 11,2-13,4 s · estilo ref: close-up manos con el control remoto, tele encendida al fondo, ambiente oscuro casi monocromo azul-gris (acá: living de día con las cortinas a medio cerrar)**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que apunta un control remoto hacia la tele encendida en un living de día con las cortinas a medio cerrar, luz tenue y fría. Nadie en cuadro salvo la mano. no text.
```
Veo:
```
Static camera. The thumb presses the remote and the TV glows. No dialogue.
```

**08 · asiente sin entender en la mesa · [DOLOR 1/2] — **VIDEO** · ref 13,4-16,6 s · estilo ref: filmado por otro, hombre ~50 con camisa a cuadros en la mesa de la cocina con un plato de sopa, serio; una mujer ríe a un lado; tono desaturado**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 50 años, camisa a cuadros, sentado a la mesa de la cocina con sopa, luz de día apagada, mientras una joven ríe; asiente serio, perdido. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. The woman laughs; he nods with a serious, lost look. No dialogue.
```

**09 · el pitido aparece en el silencio (cerebro resaltado) · [DOLOR 2/2] — **VIDEO** · ref 16,6-19,8 s · estilo ref: filmado por otro (persona, no render), hombre ~50 sentado en la cama con las manos en la cabeza, cerebro 3D translúcido con ondas dentro de la imagen, tono sepia desaturado (dormitorio de noche → de día). Sale con DISOLVENCIA al 10.**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 50 años, sentado en la cama de día, con las manos en la cabeza, agobiado; cerebro 3D translúcido con ondas. Tono sepia desaturado. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He presses his head while the translucent brain pulses with waves. No dialogue.
```

**10 · el nervio auditivo (3D) · [SEMILLA DE CONSECUENCIA 1/2] — **BANCO, no se genera** · ref 19,8-22,5 s · estilo ref: 3D médico, nervio auditivo naranja translúcido con fibras y anillos concéntricos, fondo naranja. Entra y sale con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (buscar por contenido en el índice local, `[sin usar]`).**

**DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 19,8-22,5 s · estilo ref: 3D médico, nervio auditivo naranja translúcido con fibras y anillos concéntricos, fondo naranja. Entra y sale con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (buscar por contenido en el índice local, `[sin usar]`).

**10b · el nervio inflamado (3D) · [SEMILLA DE CONSECUENCIA 1/2] — **BANCO, no se genera** · ref 22,5-24,2 s · estilo ref: 3D médico, el nervio auditivo con una zona roja inflamada que lo aprieta, fondo azul verdoso. Sale con LUZ (destello) al 11. 3D DIGITAL REPRESENTATION del banco (índice local, `[sin usar]`).**

**DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 22,5-24,2 s · estilo ref: 3D médico, el nervio auditivo con una zona roja inflamada que lo aprieta, fondo azul verdoso. Sale con LUZ (destello) al 11. 3D DIGITAL REPRESENTATION del banco (índice local, `[sin usar]`).

**11 · el ramo de plantas · [SEMILLA DE CONSECUENCIA 1/2] — **VIDEO** · ref 24,2-27,4 s · estilo ref: close-up manos con ginkgo, vinca y espinaca; abajo, manos moliendo en el mortero y una licuadora con jugo verde, mesa de cocina. Entra con LUZ y sale con DISOLVENCIA.**

Nanobanana:
```
ugc, iphone shot. Primer plano de manos que sostienen un ramo de ginkgo y melisa sobre un mortero, mesa de cocina de día, licuadora desenfocada atrás. Nadie en cuadro salvo las manos. no text.
```
Veo:
```
Static camera. The hands lower the bouquet toward the mortar. No dialogue.
```

**12 · la circulación hacia la cabeza (3D) · [SEMILLA DE CONSECUENCIA 1/2] — **BANCO, no se genera** · ref 27,4-30,1 s · estilo ref: 3D médico, cabeza humana de perfil con el cerebro y el cuello, nervio amarillo luminoso, fondo azul. Entra con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (la sangre llegando al cerebro y al oído).**

**DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 27,4-30,1 s · estilo ref: 3D médico, cabeza humana de perfil con el cerebro y el cuello, nervio amarillo luminoso, fondo azul. Entra con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (la sangre llegando al cerebro y al oído).

**13 · nervio dañado contra sano (3D, pantalla dividida) · [SEMILLA DE CONSECUENCIA 1/2] — **VIDEO** · ref 30,1-32,1 s · estilo ref: 3D médico, dividido en vertical (costura x ≈ 50 %, línea blanca fina), células ciliadas dañadas (izq.) contra sanas (der.), fondo oscuro (la célula ciliada no se usa → nervio auditivo)**

Nanobanana:
```
Render 3D médico, primer plano, pantalla dividida sobre fondo oscuro: a la izquierda un nervio auditivo inflamado en rojo, a la derecha el mismo nervio sano en verde. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the red nerve throbs on the left and the green nerve glows steady on the right. No text, no dialogue.
```

**14 · el insomnio (cerebro resaltado) · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 32,1-34,8 s · estilo ref: filmado por otro (persona, no render), mujer ~60 en la cama con la mano en la oreja, cerebro rojo 3D con ondas dentro de la imagen, luz azul de ventana (noche → de día)**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 60 años, acostada en la cama de día con luz fría de ventana, la mano en la oreja, desvelada; cerebro 3D rojo con ondas. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. She shifts restlessly, hand on her ear, while the red brain pulses. No dialogue.
```

**15 · no se concentra en la oficina (cerebro resaltado) · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 34,8-37,9 s · estilo ref: filmado por otro (persona, no render), hombre ~45 con camisa azul en la oficina, se pellizca el puente de la nariz, cerebro rojo 3D con ondas sobre la cabeza**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 45 años, camisa azul, sentado frente al escritorio de su oficina de día, se pellizca el puente de la nariz, agotado; cerebro 3D rojo con ondas. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He pinches the bridge of his nose and sighs while the red brain pulses. No dialogue.
```

**16 · se toca detrás de la oreja · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 37,9-40,4 s · estilo ref: filmado por otro, hombre ~55 con remera beige en el sillón, lámpara cálida (en la ref lleva el parche detrás de la oreja y el sobre en la mesa: acá NO)**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 55 años, pelo castaño, remera beige, sentado en el sillón del living de día con luz cálida, se toca detrás de la oreja con gesto de cansancio. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He touches behind his ear and sighs. No dialogue.
```

**17 · la pareja duerme (siesta) · [SEMILLA DE CONSECUENCIA 2/2] — **VIDEO** · ref 40,4-42,7 s · estilo ref: filmado por otro, pareja mayor durmiendo en la cama, luz cálida de cabecera (acá: siesta de día)**

Nanobanana:
```
ugc, iphone shot. Pareja argentina de 60 años, dormidos en una siesta plácida en la cama de su dormitorio de día, sábanas claras, luz cálida suave. Plano medio cenital. Ninguno mira a cámara. no text.
```
Veo:
```
Static camera. The couple sleeps peacefully, a gentle breath moving the sheets. No dialogue.
```

**18 · el frasco en la mano (POV) · [PRODUCTO 1/3] — **VIDEO** · ref 42,7-44,3 s · estilo ref: close-up manos con el sobre Tinicalm frente a un parque (acá: frasco de gotero Mentra, mesada de cocina de día)**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que sostiene un frasco de gotero Mentra cerrado, mesada de cocina de día con luz de ventana, plantas desenfocadas atrás. Nadie en cuadro salvo la mano.
```
Veo:
```
Static camera. The hand turns the Mentra dropper bottle slightly toward the lens. No dialogue.
```

**19 · el médico muestra el frasco · [PRODUCTO 1/3] — **VIDEO** · ref 44,3-45,6 s · estilo ref: filmado por otro, médico ~50 con bata blanca en el consultorio (diplomas y láminas del oído), sostiene un parche y el sobre (acá el frasco); el cuadro se acerca (en edición, zoom lento)**

Nanobanana:
```
ugc, iphone shot. Médico argentino 50 años, bata blanca, sentado ante el escritorio de su consultorio, luz clara de día, sonríe confiado, sostiene un frasco de gotero Mentra cerrado junto al pecho. Primer plano. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. He holds up the Mentra dropper bottle toward the lens. Mouth closed. No dialogue.
```

**20 · escribe tranquilo con el cerebro en verde · [PRODUCTO 1/3] — **VIDEO** · ref 45,6-47,1 s · estilo ref: filmado por otro (persona), hombre ~45 con camisa azul marino escribiendo en una mesa de oficina, DE PERFIL, cerebro verde luminoso 3D con un trazo hasta el cuello. A pantalla COMPLETA (antes iba como pantalla dividida con la mujer: en la ref son dos planos completos, 20 y 20b).**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 45 años, camisa azul marino, sentado a la mesa de su oficina de día, escribe tranquilo, de perfil; cerebro verde con un trazo al cuello. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He writes calmly while the green brain glows steadily. No dialogue.
```

**20b · serena con el cerebro en verde · [PRODUCTO 1/3] — **VIDEO** · ref 47,1-48,2 s · estilo ref: filmado por otro (persona), mujer ~50 DE PERFIL en una playa al atardecer, cerebro verde luminoso 3D en la cabeza (acá: junto a la ventana del living con luz cálida de tarde, sin playa)**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 50 años, de pie junto a la ventana del living de día con luz cálida de tarde, de perfil, serena; cerebro verde luminoso. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. She breathes in calmly while the green brain glows. No dialogue.
```

**21 · la vía de las gotas (3D médico, pantalla dividida) · [PRODUCTO 2/3] — **VIDEO** · ref 48,2-50,0 s · estilo ref: 3D médico, dividido en vertical (x ≈ 50 %): izq. una pastilla en el jugo gástrico, der. el parche con haces dorados (acá: las gotas pasan directo a la sangre, sin gesto de aplicar nada). Sale con DISOLVENCIA al 22 (la mitad izquierda se disuelve primero).**

Nanobanana:
```
Render 3D médico, primer plano, pantalla dividida sobre fondo azul: a la izquierda estómago con una cápsula que se disuelve, a la derecha gotas bajo la lengua que pasan directo a un vaso del cuello. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the capsule dissolves on the left and the drops flow smoothly into the vessel on the right. No text, no dialogue.
```

**22 · absorción directo a los vasos (3D) · [PRODUCTO 2/3] — **BANCO, no se genera** · ref 50,0-53,7 s (3,7 s) · estilo ref: 3D médico, viaje de la piel a un vaso sanguíneo y al oído interno con la cóclea, cuatro esferas de color (en la ref nace en el parche: acá en la sangre). Entra con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (vasos con glóbulos rojos hacia el oído).**

**DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 50,0-53,7 s (3,7 s) · estilo ref: 3D médico, viaje de la piel a un vaso sanguíneo y al oído interno con la cóclea, cuatro esferas de color (en la ref nace en el parche: acá en la sangre). Entra con DISOLVENCIA. 3D DIGITAL REPRESENTATION del banco (vasos con glóbulos rojos hacia el oído).

**23 · debajo de la lengua (3D sublingual) · [PRODUCTO 2/3] — **BANCO, no se genera** · ref 53,7-57,1 s · estilo ref: macro de la oreja de un hombre con el parche detrás, sus dedos lo ajustan → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA entra a la boca en UGC).**

**DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 53,7-57,1 s · estilo ref: macro de la oreja de un hombre con el parche detrás, sus dedos lo ajustan → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA entra a la boca en UGC).

**24 · selfie con el frasco · [PRUEBA SOCIAL] — **VIDEO** · ref 57,1-60,2 s · estilo ref: selfie, hombre ~55 canoso con remera oscura, sonríe a cámara, sala cálida con biblioteca, plano muy cercano, el sobre abajo (acá el frasco)**

Nanobanana:
```
ugc, iphone selfie shot. Hombre argentino 55 años, canoso, remera negra, de pie y sonriente en el living de día con luz cálida, muestra un frasco de gotero Mentra cerrado junto al pecho. Primer plano. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. He smiles and lifts the Mentra dropper bottle toward the lens. Mouth closed. No dialogue.
```

**25 · placa final con el producto (endcard) · [OFERTA] — **ENDCARD RECICLADA · DEL BANCO, no se genera** · ref 60,2-65,9 s (5,7 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque. Se recicla la placa Mentra ya hecha (regla 05-10: la endcard se recicla siempre): `R68/ad7/animar_endcard_20261004005542.mp4` (60 días · 2x1 · envío gratis); alternativa `R68/ad4/Placa_publicitaria_de_gotero_Mentra_20261003232528.mp4`.**

**DEL BANCO (no se genera):** — **ENDCARD RECICLADA · DEL BANCO, no se genera** · ref 60,2-65,9 s (5,7 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque. Se recicla la placa Mentra ya hecha (regla 05-10: la endcard se recicla siempre): `R68/ad7/animar_endcard_20261004005542.mp4` (60 días · 2x1 · envío gratis); alternativa `R68/ad4/Placa_publicitaria_de_gotero_Mentra_20261003232528.mp4`.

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

## H6 · c2 · 2 · de f2 — "Confesión: te mentí" (giro de oferta)

Referencia **f2** · faceless. · **39 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f2.jpg`_ — f2 @ 5 s · VO sobre b-roll con carteles tipo chat (caja blanca + emoji).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f2-02.jpg`_ — **02 · el dolor de cabeza en la oficina** · f2 @ 6,1 s (5,1-7,1 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f2-endcard.jpg`_ — **39 · placa final con el producto (endcard)** · f2 @ 94,9 s (89,5-95,9 s)

### CLIPS MUDOS A GENERAR · 36 (Nanobanana → Veo, 3-4 s) + 3 DEL BANCO (no se generan)

**01 · el frasco sobre la mesa (POV) · [HOOK] — **VIDEO** · ref 0,0-5,1 s · estilo ref: close-up manos con el sobre de Tinicalm abierto sobre una mesa de madera, lo gira. Cartel del hook encima (texto del cliente).**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que sostiene y muestra un frasco de gotero Mentra cerrado sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro.
```
Veo:
```
Static camera. The hand turns the Mentra dropper bottle slowly toward the lens. No dialogue.
```

**02 · el dolor de cabeza en la oficina · [HOOK + DOLOR] — **VIDEO** · ref 5,1-7,1 s · estilo ref: filmado por otro, hombre ~55 con polo azul oscuro en el escritorio con la computadora, manos en las sienes, cerebro rojo brillante y una onda roja en el oído, interior cálido**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 55 años, polo azul oscuro, sentado frente a la computadora de día, luz cálida, manos en las sienes, dolorido; cerebro rojo y onda roja en el oído. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He presses his temples and winces while the red brain glows. No dialogue.
```

**03 · despierta alegre · [HOOK + DOLOR] — **VIDEO** · ref 7,1-9,0 s · estilo ref: filmado por otro, el mismo hombre ~55 con remera beige se estira sentado en la cama, cerebro verde brillante, luz de mañana. Entra con BARRA DE LUZ (✅ Apagan el Pitido en edición).**

Nanobanana:
```
ugc, iphone shot. El mismo hombre argentino 55 años, remera beige, sentado en su cama con luz de mañana, se estira con los brazos arriba, alegre; cerebro verde brillante sobre su cabeza. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He stretches his arms up and smiles, rested. No dialogue.
```

**04 · el canal de la señal mientras duerme (3D médico) · [HOOK + DOLOR] — **VIDEO** · ref 9,0-11,9 s · estilo ref: 3D, una cabeza transparente azul con el cerebro y un nervio dorado sobre un hombre que duerme abajo, fondo azul de noche (acá sin parche, dormitorio con luz suave de tarde)**

Nanobanana:
```
Render 3D realista, plano medio: una cabeza humana transparente azul con el cerebro y un nervio dorado, sobre un hombre de 50 años dormido de perfil en un dormitorio con luz suave de tarde. Sin texto.
```
Veo:
```
Slow push-in while the golden nerve glows inside the transparent head. No text, no dialogue.
```

**05 · la niebla mental (3D) · [DOLOR 1/2] — **VIDEO** · ref 11,9-14,0 s · estilo ref: 3D, cabeza humana de perfil hecha de niebla gris y marrón (niebla mental), fondo beige difuminado**

Nanobanana:
```
Render 3D realista, primer plano de una cabeza humana de perfil hecha de niebla gris y marrón, fondo beige difuminado. Sin texto.
```
Veo:
```
Slow push-in while the gray and brown mist swirls inside the head. No text, no dialogue.
```

**06 · se toca la oreja para escuchar · [DOLOR 1/2] — **VIDEO** · ref 14,0-16,5 s · estilo ref: filmado por otro, hombre ~65 canoso con barba y suéter negro, mano en la oreja (no oye), mesa de madera, biblioteca detrás**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 65 años, canoso, barba, suéter negro, sentado a una mesa de madera de día con luz cálida, biblioteca detrás, preocupado, se lleva la mano a la oreja. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He cups his hand behind his ear, leaning in. Mouth closed. No dialogue.
```

**07 · ausente en la mesa familiar · [DOLOR 1/2] — **VIDEO** · ref 16,5-19,5 s · estilo ref: filmado por otro, el mismo hombre mayor canoso DE PERFIL en una cena familiar, copa de vino en la mano, parche en la oreja (acá sin parche). Entra con BARRA DE LUZ (✅ Dejar de estar Ausente en edición).**

Nanobanana:
```
ugc, iphone shot. El mismo hombre argentino 65 años, suéter negro, sentado a la mesa familiar de día con luz cálida, de perfil, brinda con una copa de vino, sonriente y presente. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He clinks glasses with the family and laughs. No dialogue.
```

**08 · la oreja con presión · [DOLOR 2/2] — **VIDEO** · ref 19,5-21,9 s · estilo ref: filmado por otro, hombre ~40 en la oficina, imagen virada a azul turquesa, mano en la sien, el oído brillante en naranja y rojo**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 40 años, camisa azul marino, sentado en su oficina de día, luz fría turquesa, la mano en la sien, dolorido; el oído brilla en naranja y rojo. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He presses his temple and grimaces. No dialogue.
```

**09 · el final del día sin tensión · [DOLOR 2/2] — **VIDEO** · ref 21,9-23,7 s · estilo ref: filmado por otro, el mismo hombre ~40 DE PERFIL con camisa azul marino, cerebro y nervio verdes brillantes, oficina luminosa. Entra con BARRA DE LUZ (✅ Menos Agotado en edición).**

Nanobanana:
```
ugc, iphone shot. El mismo hombre argentino 40 años, camisa azul marino, recostado en la silla de su oficina de día con luz clara, de perfil, relajado; cerebro y nervio verdes brillantes. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He leans back, closes his eyes and exhales, relaxed. No dialogue.
```

**10 · el que ya se había rendido · [SEMILLA DE CONSECUENCIA] — **VIDEO** · ref 23,7-25,7 s · estilo ref: filmado por otro, hombre ~70 canoso con camisa de jean en el sillón, mira el fútbol en la tele, mano en la mejilla y la oreja**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 70 años, canoso, camisa de jean, sentado en el sillón del living de día, mira la tele con la mano junto a la oreja, resignado. Plano medio de perfil. No mira a cámara. no text.
```
Veo:
```
Static camera. He touches his ear and gazes thoughtfully. Mouth closed. No dialogue.
```

**11 · la zona detrás de la oreja · [SEMILLA DE CONSECUENCIA] — **VIDEO** · ref 25,7-27,4 s · estilo ref: filmado por otro, primer plano de la oreja y el cuello de un hombre canoso, un dedo toca el parche detrás de la oreja, luz de ventana (acá NO se aplica nada: sólo se toca la zona)**

Nanobanana:
```
ugc, iphone shot. Primer plano centrado de la oreja de un hombre argentino 70 años, canoso, junto a una ventana con luz suave de día; un dedo toca la zona detrás de la oreja. No mira a cámara. no text.
```
Veo:
```
Static camera. A finger touches gently behind the ear and rests there. No dialogue.
```

**12 · toca la guitarra relajado · [SEMILLA DE CONSECUENCIA] — **VIDEO** · ref 27,4-29,6 s · estilo ref: filmado por otro, hombre mayor tocando una guitarra acústica en el sofá, cerebro verde 3D brillante con su nervio, sala luminosa**

Nanobanana:
```
ugc, iphone shot. El mismo hombre argentino 70 años, camisa de jean, toca una guitarra sentado en el sofá del living de día con luz cálida, sereno; cerebro verde con su nervio. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He strums the guitar calmly, smiling. No dialogue.
```

**13 · el frasco entre las plantas (3D) · [PRODUCTO 1/2] — **VIDEO** · ref 29,6-31,6 s · estilo ref: render 3d, un anillo de hojas de ginkgo, lavanda y minerales sobre fondo crema y turquesa que gira y deja ver el producto en el centro (✅ Ingredientes Naturales en edición)**

Nanobanana:
```
Render 3D realista, primer plano de un anillo de hojas de ginkgo, flores de melisa y minerales sobre fondo crema y turquesa; en el centro, un frasco de gotero Mentra cerrado. Nadie en cuadro.
```
Veo:
```
Slow push-in while the ring of leaves turns around the Mentra bottle. No text, no dialogue.
```

**14 · la cabeza translúcida con el oído en rojo (3D) · [PRODUCTO 1/2] — **BANCO, no se genera** · ref 31,6-33,6 s · estilo ref: 3D médico, cabeza humana translúcida azul con el cerebro, una zona roja en el oído y un nervio cian hacia el cuello (en la ref, hacia un parche: acá sin parche), fondo azul oscuro con partículas. 3D DIGITAL REPRESENTATION del banco (buscar por contenido, `[sin usar]`).**

**DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 31,6-33,6 s · estilo ref: 3D médico, cabeza humana translúcida azul con el cerebro, una zona roja en el oído y un nervio cian hacia el cuello (en la ref, hacia un parche: acá sin parche), fondo azul oscuro con partículas. 3D DIGITAL REPRESENTATION del banco (buscar por contenido, `[sin usar]`).

**15 · «sin pastillas»: la mano llena de pastillas (POV) · [PRODUCTO 2/2] — **VIDEO** · ref 33,6-35,3 s · estilo ref: close-up manos abierta llena de cápsulas y pastillas de colores sobre una mesa de madera, frascos atrás. Cartel «Sin Pastillas» en edición.**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano abierta llena de pastillas y cápsulas de varios colores sobre una mesa de madera de día, frascos de remedios desenfocados atrás. Nadie en cuadro salvo la mano. no text.
```
Veo:
```
Static camera. The hand tilts slightly so the pills roll in the palm. No dialogue.
```

**16 · la pastilla se destruye en el estómago (3D) · [PRODUCTO 2/2] — **VIDEO** · ref 35,3-37,1 s · estilo ref: 3D médico, el estómago y los intestinos en naranja con un líquido amarillo brillante, fondo anaranjado**

Nanobanana:
```
Render 3D médico, primer plano del estómago y los intestinos en naranja, con un líquido amarillo brillante que disuelve una cápsula. Fondo anaranjado. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the capsule dissolves in the glowing yellow liquid. No text, no dialogue.
```

**17 · «sin terapias de sonido»: el teléfono (POV) · [PRODUCTO 2/2] — **VIDEO** · ref 37,1-39,3 s · estilo ref: close-up manos de un hombre acostado en la cama con el celular que muestra una onda de sonido y el botón de play, auricular blanco, luz azul de noche (acá: de día). Entra con DESENFOQUE DE MOVIMIENTO (whip).**

Nanobanana:
```
ugc, iphone shot. Primer plano de las manos de alguien acostado en la cama de día con un celular que muestra una onda de sonido y el botón de play, auricular blanco. Nadie en cuadro salvo las manos. no text.
```
Veo:
```
Static camera. A thumb taps play on the sound app. No dialogue.
```

**18 · «sin audífonos»: toma desde el hombro, el audífono · [PRODUCTO 2/2] — **VIDEO** · ref 39,3-42,5 s · estilo ref: hombre ~60 sin remera frente al espejo del baño, se toca un audífono en la oreja, mira a cámara, tonos beige y grises**

Nanobanana:
```
ugc, iphone over the shoulder shot. Hombre argentino 60 años, sin remera, de pie frente al espejo del baño, tonos beige, frustrado, se coloca un audífono. Cámara detrás de su hombro. Plano medio. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. He fits the hearing aid into his ear while looking at the lens. Mouth closed. No dialogue.
```

**19 · debajo de la lengua (3D sublingual) · [PRODUCTO + PRUEBA SOCIAL] — **BANCO, no se genera** · ref 42,5-45,4 s · estilo ref: 3D médico, corte de la piel con el parche y partículas de colores que bajan a los capilares → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA a la boca).**

**DEL BANCO (no se genera):** — **BANCO, no se genera** · ref 42,5-45,4 s · estilo ref: 3D médico, corte de la piel con el parche y partículas de colores que bajan a los capilares → corte al 3D sublingual del banco `sublingual/` (p. ej. `the_drops_absorb_und_1783638239184.mp4`; la pipeta NUNCA a la boca).

**20 · el frasco sobre la mesa de madera (POV) · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO · ES EL MISMO CLIP QUE EL 01 (no se genera de nuevo)** · ref 45,4-50,4 s (5 s) · estilo ref: close-up manos mostrando el sobre sobre la mesa de madera. En la referencia es la MISMA toma del plano 1, sin el cartel (medido 01-10 con `diferencia_planos.py`): un clip, dos usos.**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que sostiene y muestra un frasco de gotero Mentra cerrado sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro.
```
Veo:
```
Static camera. The hand turns the Mentra dropper bottle slowly toward the lens. No dialogue.
```

**21 · celebra con su equipo · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO** · ref 50,4-52,9 s · estilo ref: filmado por otro, hombre mayor con saco en un almacén, caja abierta adelante, el personal aplaude; levanta los brazos con un sobre**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 60 años con traje, de pie en un depósito de día con luz clara, sonriente, celebra rodeado de su equipo con un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. He raises the Mentra bottle while the team applauds. Mouth closed. No dialogue.
```

**22 · entrega un frasco a su equipo · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO** · ref 52,9-55,6 s · estilo ref: filmado por otro, el mismo hombre en el almacén entrega sobres a los empleados que aplauden, caja de cartón**

Nanobanana:
```
ugc, iphone shot. El mismo hombre argentino 60 años con traje, de pie en el depósito de día con luz clara, entrega un frasco de gotero Mentra cerrado a una empleada joven que sonríe. Primer plano. Ninguno mira a cámara.
```
Veo:
```
Static camera. He hands the Mentra bottle to her and she smiles. No dialogue.
```

**23 · reparte frascos entre los que celebran · [PRODUCTO + PRUEBA SOCIAL] — **VIDEO** · ref 55,6-58,3 s · estilo ref: filmado por otro, el mismo almacén, plano más cerrado: abre la caja y entrega sobres a los empleados que sonríen**

Nanobanana:
```
ugc, iphone shot. El mismo hombre argentino 60 años con traje, de pie en el depósito de día con luz clara, sonriente, reparte frascos de gotero Mentra cerrados a los trabajadores que celebran. Primer plano. Ninguno mira a cámara.
```
Veo:
```
Static camera. He hands out the Mentra bottles and the workers cheer. No dialogue.
```

**24 · selfie del camionero · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 58,3-59,3 s · estilo ref: selfie, camionero ~45 sonriente en la cabina, chaleco reflectivo amarillo, sostiene un parche, mira a cámara (acá el frasco)**

Nanobanana:
```
ugc, iphone selfie shot. Hombre argentino 45 años, barba corta, chaleco reflectante amarillo, sentado en la cabina luminosa de un camión de día, sonríe y muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. He smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue.
```

**25 · el médico muestra el frasco al paciente · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 59,3-60,7 s · estilo ref: filmado por otro, doctor de bata blanca y anteojos en el consultorio muestra un parche y el sobre a un paciente de espaldas**

Nanobanana:
```
ugc, iphone shot. Médico argentino 40 años con bata blanca y anteojos, sentado ante su escritorio, luz fría de día, serio, muestra un frasco de gotero Mentra cerrado a un paciente de espaldas. Primer plano. Ninguno mira a cámara.
```
Veo:
```
Static camera. He shows the Mentra bottle to the patient, who nods. No dialogue.
```

**26 · selfie de la mujer en casa · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 60,7-62,1 s · estilo ref: selfie, mujer ~50 castaña en la sala, sonríe a cámara, parche en una mano y el sobre abajo**

Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina 50 años, pelo castaño suelto, remera blanca, de pie y sonriente en el living de día con luz cálida, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. She smiles and shows the Mentra bottle to the lens. Mouth closed. No dialogue.
```

**27 · selfie en el auto · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 62,1-63,3 s · estilo ref: selfie, mujer ~55 rubia con remera coral dentro de un auto, muestra el parche a cámara (acá el frasco, auto estacionado en un garage)**

Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina 55 años, pelo rubio, remera coral, sentada en un auto estacionado en un garage de día, luz clara, sonríe y muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. She smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue.
```

**28 · señala la zona detrás de la oreja · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 63,3-65,0 s · estilo ref: filmado por otro (no selfie), mujer ~40 morena de coleta y remera roja, DE PERFIL, dedo en la oreja con el parche, cocina blanca (acá se señala la zona vacía)**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 40 años, pelo oscuro con coleta, remera roja, de pie en su cocina blanca de día, luz clara, de perfil, se señala detrás de la oreja, serena. Primer plano. No mira a cámara. no text.
```
Veo:
```
Static camera. She taps the spot behind her ear and nods. No dialogue.
```

**29 · el frasco en la ventana del living (POV) · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 65,0-67,0 s · estilo ref: close-up manos con el sobre al aire libre, parque (acá: junto a la ventana, plantas en maceta)**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que sostiene un frasco de gotero Mentra cerrado junto a una ventana luminosa de living, plantas en maceta desenfocadas atrás. Nadie en cuadro salvo la mano.
```
Veo:
```
Static camera. The hand holds the Mentra bottle steady in the window light. No dialogue.
```

**30 · concentrada con el cerebro en verde · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 67,0-69,1 s · estilo ref: filmado por otro, mujer ~45 DE PERFIL con blusa celeste escribe en una laptop, cerebro verde brillante con su nervio y ondas, oficina luminosa**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 45 años, pelo castaño, blusa celeste, sentada, escribe concentrada en una laptop en una oficina luminosa de día, de perfil; cerebro verde brillante con su nervio. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. She types, focused and calm. No dialogue.
```

**31 · al volante, en calma · [PRUEBA SOCIAL + OFERTA] — **VIDEO** · ref 69,1-71,5 s · estilo ref: filmado por otro, hombre ~50 manejando DE PERFIL, cerebro verde brillante y una onda verde en el oído, luz de atardecer (acá: auto estacionado en un garage, sin calle)**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 50 años, sentado al volante de un auto estacionado en un garage de día, de perfil, sonríe tranquilo; cerebro verde y onda verde en el oído. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He rests his hands on the wheel and smiles, calm. No dialogue.
```

**32 · feliz con la ventana abierta · [OFERTA] — **VIDEO** · ref 71,5-72,9 s · estilo ref: filmado por otro, mujer ~50 DE PERFIL con camisa beige en la playa al atardecer, cerebro verde con su nervio (acá: living luminoso, sin playa)**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 50 años, camisa beige, de pie en su living luminoso de día con luz cálida, de perfil, abre las cortinas feliz; cerebro verde brillante con su nervio. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. She opens the curtains and breathes in, smiling. No dialogue.
```

**33 · el cirujano muestra el frasco · [OFERTA] — **VIDEO** · ref 72,9-74,7 s · estilo ref: filmado por otro, otorrino ~50 con gorro y ropa celeste en un quirófano, sostiene un parche y el sobre, mira a cámara**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 50 años con cofia y ambo celeste, de pie en una sala de operaciones con luz fría, sonriente, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. He shows the Mentra bottle to the lens. Mouth closed. No dialogue.
```

**34 · selfie entre plantas de interior · [OFERTA] — **VIDEO** · ref 74,7-76,4 s · estilo ref: selfie, mujer ~40 en un jardín con flores, sonríe a cámara con el sobre junto a la cara, que se agranda hacia el lente (acá: living con plantas en maceta)**

Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina 40 años, pelo castaño, camisa blanca, de pie y sonriente en un living luminoso de día entre plantas en maceta, sostiene un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. She smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue.
```

**35 · tres frascos entre hojas (3D) · [OFERTA] — **VIDEO** · ref 76,4-81,5 s (5 s) · estilo ref: producto, tres sobres inclinados sobre musgo en un bosque, luz dorada (acá: tres frascos sobre una mesa de madera con hojas de ginkgo y melisa)**

Nanobanana:
```
Render 3D realista, primer plano de tres frascos de gotero Mentra cerrados sobre una mesa de madera con hojas de ginkgo, melisa y piedras lisas, luz cálida de ventana. Nadie en cuadro.
```
Veo:
```
Slow push-in while soft light slides across the three bottles. No text, no dialogue.
```

**36 · el frasco junto al oído brillante (3D) · [OFERTA] — **VIDEO** · ref 81,5-84,5 s · estilo ref: producto 3D, el sobre con un parche grande flotando sobre la silueta de una cabeza y un cuello con el oído brillante en naranja, fondo crema y naranja (acá: el frasco, sin parche)**

Nanobanana:
```
Render 3D, primer plano de un frasco de gotero Mentra cerrado flotando junto a la silueta de una cabeza y un cuello humanos con el oído brillante en naranja, fondo crema y naranja.
```
Veo:
```
Slow push-in while the Mentra bottle floats and the ear glows orange. No dialogue.
```

**37 · la abuela con sus nietos · [OFERTA] — **VIDEO** · ref 84,5-86,4 s · estilo ref: filmado por otro, abuela de pelo gris con blusa naranja habla gesticulando a dos chicos en el sofá, luz cálida**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 60 años, canosa, blusa naranja, sentada y sonriente en el sofá del living de día con luz cálida, conversa con sus dos nietos y gesticula. Plano medio. Ninguno mira a cámara. no text.
```
Veo:
```
Static camera. She chats with her grandchildren, laughing warmly. No dialogue.
```

**38 · juega con su perro · [OFERTA] — **VIDEO** · ref 86,4-89,5 s · estilo ref: filmado por otro, hombre ~45 con remera gris juega con un perro en un parque, se ríe, parche detrás de la oreja (acá: living amplio, sin parche)**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 45 años, remera gris, de pie en el living de día con luz cálida, alegre, se ríe y lanza una pelota de tenis a su perro labrador. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He throws the ball and the dog runs after it, happy. No dialogue.
```

**39 · placa final con el producto (endcard) · [OFERTA] — **ENDCARD RECICLADA · DEL BANCO, no se genera** · ref 89,5-95,9 s (6,4 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque; sin subtítulo encima. Se recicla la placa Mentra ya hecha (regla 05-10: la endcard se recicla siempre): `R68/ad4/Placa_publicitaria_de_gotero_Mentra_20261003232528.mp4`; alternativa `R68/ad7/animar_endcard_20261004005542.mp4` (60 días · 2x1 · envío gratis).**

**DEL BANCO (no se genera):** — **ENDCARD RECICLADA · DEL BANCO, no se genera** · ref 89,5-95,9 s (6,4 s) · estilo ref: endcard ANIMADA — placa de diseño gráfico sobre bosque; sin subtítulo encima. Se recicla la placa Mentra ya hecha (regla 05-10: la endcard se recicla siempre): `R68/ad4/Placa_publicitaria_de_gotero_Mentra_20261003232528.mp4`; alternativa `R68/ad7/animar_endcard_20261004005542.mp4` (60 días · 2x1 · envío gratis).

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

## H6 · c3 · 3 · de f3 — Timeline 8 semanas (plantas circulatorias · PIP + placas)

Referencia **f3** · talking-head. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f3.jpg`_ — f3 @ 10 s · médica en PIP abajo sobre fondos que cambian.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f3-P01-OIDO-ONDAS.jpg`_ — **B-ROLL 1** · oído interno con ondas sonoras en rojo (3D) · f3 @ 1,15 s (0-2,3 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f3-P01b-VASO-NERVIO.jpg`_ — **B-ROLL 2** · vaso con grasa junto al nervio que se enciende (3D) · f3 @ 4,2 s (2,3-6,1 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f3-P02-PERFIL-OIDO-CEREBRO.jpg`_ — **B-ROLL 3** · perfil transparente: oído y cerebro con ondas (3D) · f3 @ 7,75 s (6,1-9,4 s)

### PROMPT DE IMAGEN (Nanobanana) — MEDICAPIP

```
ugc, iphone shot. Médica argentina 45 años, pelo castaño oscuro recogido, bata blanca, de pie sobre fondo verde liso. Plano medio a la altura de los ojos. Mira a cámara, cálida. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — MEDICAPIPFRASCO · derivada

```
Sobre «MedicaPip»: frasco de gotero Mentra cerrado en mano, a la altura del pecho.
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

**6 · ≈8,6 s · PRODUCTO 1/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Todo eso lo trabaja Mentra: un gotero sublingual con 7 activos que ayudan al riego y a calmar el nervio, entrando directo a la sangre. **Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · PRODUCTO 2/2**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Semana ocho: noches enteras sin pelear con el pitido; apagás la tele y te dormís sin ruido de fondo. **Eso es lo que quiero que entiendas. Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · PRUEBA SOCIAL**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Y esa cabeza liviana todo el día vuelve por primera vez en años. Más de 5.000 personas ya lo usan para bajarlo. **Es importante que lo sepas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,4 s · OFERTA**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Tomalo cada día: 15 gotas a la mañana y 15 a la noche. 60 días de garantía y hoy 2x1 con envío gratis. Link abajo. **Así de simple.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 21

**B-ROLL 1 · oído interno con ondas sonoras en rojo (3D) · va en el BLOQUE 1**

Nanobanana:
```
Render 3D realista del oído interno visto en corte, con la cadena de huesecillos, ondas sonoras rojas concéntricas y fibras naranjas hacia el nervio, fondo azul oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the red sound waves ripple and the orange fibers glow toward the nerve. No text, no dialogue.
```

**B-ROLL 2 · vaso con grasa junto al nervio que se enciende (3D) · va en el BLOQUE 1**

Nanobanana:
```
Render 3D médico realista de un vaso sanguíneo con grasa amarilla y glóbulos rojos junto al nervio auditivo gris, fondo azul oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while red blood cells squeeze past the yellow fat and the grey auditory nerve slowly lights up orange. No text, no dialogue.
```

**B-ROLL 3 · perfil transparente: oído y cerebro con ondas (3D) · va en el BLOQUE 1**

Nanobanana:
```
Render 3D de una cabeza humana transparente de perfil con el oído interno y el cerebro resaltados en amarillo y naranja, ondas luminosas, fondo amarillo y marrón. Sin texto.
```
Veo:
```
Slow push-in while the yellow and orange waves travel from the ear to the brain. No text, no dialogue.
```

**B-ROLL 4 · semana uno: el pitido sigue en la cama (3D) · va en el BLOQUE 2**

Nanobanana:
```
Render 3D realista de un hombre de 50 años acostado en la cama de día con luz tenue, junto a una lámpara; la cabeza transparente, con ondas rojas en el oído. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the red waves pulse in his ear. No text, no dialogue.
```

**B-ROLL 5 · mano con hojas de ginkgo (POV) · va en el BLOQUE 2**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que sostiene hojas frescas de ginkgo junto a una ventana luminosa de living de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text.
```
Veo:
```
Static camera. The hand turns the ginkgo leaves slowly in the light. No dialogue.
```

**B-ROLL 6 · arteria que se descongestiona (3D) · va en el BLOQUE 3**

Nanobanana:
```
Render 3D médico realista del interior de una arteria con placas de grasa amarilla pegadas a las paredes y glóbulos rojos que pasan apretados, fondo rojo oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in through the artery while the yellow fat plaques break away and the red blood flows freely. No text, no dialogue.
```

**B-ROLL 7 · glóbulos rojos y gotitas doradas en el vaso (3D) · va en el BLOQUE 3**

Nanobanana:
```
Render 3D médico realista del interior de un vaso sanguíneo con glóbulos rojos y gotitas doradas brillantes que fluyen juntas, fondo rojo. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in following the red blood cells and the bright golden droplets flowing together through the vessel. No text, no dialogue.
```

**B-ROLL 8 · mano con una ramita de melisa (POV) · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que sostiene una ramita de melisa con florcitas blancas junto a una ventana de living de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text.
```
Veo:
```
Static camera. The hand holds the lemon balm sprig and turns it slightly. No dialogue.
```

**B-ROLL 9 · ramificación vascular que reactiva el flujo (3D) · va en el BLOQUE 4**

Nanobanana:
```
Render 3D médico realista de un vaso sanguíneo que se abre en Y, estrecho y tapado de grasa amarilla, con sangre oscura y lenta, fondo oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the yellow blockage clears, the vessel widens and bright red blood with green particles flows through both branches. No text, no dialogue.
```

**B-ROLL 10 · el vaso lleva sangre oxigenada al nervio auditivo (3D) · va en el BLOQUE 4**

Nanobanana:
```
Render 3D médico realista de un vaso sanguíneo transparente que lleva sangre roja brillante hasta el nervio auditivo, el flujo resaltado con luz, fondo azul oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in following the bright red blood along the transparent vessel until it reaches the auditory nerve. No text, no dialogue.
```

**B-ROLL 11 · hombre mayor sereno, cerebro naranja y nervio verde (3D pixar) · va en el BLOQUE 5**

Nanobanana:
```
3D pixar. Hombre animado de 60 años, anteojos y barba canosa, sentado y sonriendo tranquilo en un sillón de living de día con una biblioteca detrás; el cerebro en naranja y el nervio en verde. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the orange brain and the green nerve glow softly and he smiles. No text, no dialogue.
```

**B-ROLL 12 · hombre con barba al volante, cerebro en verde (3D pixar) · va en el BLOQUE 5**

Nanobanana:
```
3D pixar. Hombre animado de 40 años con barba, sonriente al volante de una camioneta estacionada dentro de un depósito de día; el cerebro iluminado en verde y naranja. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the green glow pulses calmly over his brain. No text, no dialogue.
```

**B-ROLL 13 · cerebro y columna con ondas de luz celeste (3D) · va en el BLOQUE 5**

Nanobanana:
```
Render 3D médico realista de un cerebro en primer plano con una columna de luz celeste que baja y anillos de luz alrededor, una neurona abajo, fondo oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while rings of light blue light expand from the brain along the glowing column. No text, no dialogue.
```

**B-ROLL 14 · semana ocho: duerme sereno, cerebro celeste (3D) · va en el BLOQUE 7**

Nanobanana:
```
Render 3D realista de un hombre de 55 años durmiendo de lado en la cama de día con luz suave; arriba, una cabeza transparente grande con el cerebro celeste e hilos dorados. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the light blue brain and the golden threads glow calmly. No text, no dialogue.
```

**B-ROLL 15 · el oído recibe ondas verdes (3D) · va en el BLOQUE 6**

Nanobanana:
```
Render 3D médico realista de una oreja en primer plano, con el canal auditivo y el tímpano a la vista y ondas verdes suaves que entran, fondo verde oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while soft green waves flow into the ear canal toward the eardrum. No text, no dialogue.
```

**B-ROLL 16 · mujer mayor serena al sol, nervio en verde (3D pixar) · va en el BLOQUE 7**

Nanobanana:
```
3D pixar. Mujer animada de 60 años, pelo canoso, sentada de perfil junto a la ventana soleada de su living, ojos cerrados, serena; el nervio del cuello iluminado en verde. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the green nerve glows softly and she rests with her eyes closed. No text, no dialogue.
```

**B-ROLL 17 · dos hemisferios: inflamado en rojo, sano en verde (3D) · va en el BLOQUE 7**

Nanobanana:
```
Render 3D médico, pantalla dividida sobre fondo oscuro: a la izquierda un hemisferio cerebral inflamado en rojo, a la derecha el hemisferio sano en verde. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the red hemisphere throbs and the green one glows steady. No text, no dialogue.
```

**B-ROLL 18 · mujer en la cocina, cerebro naranja y nervio verde (3D pixar) · va en el BLOQUE 8**

Nanobanana:
```
3D pixar. Mujer animada de 50 años con rodete, de perfil y sonriente en su cocina luminosa de día; el cerebro en naranja y el nervio en verde. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the orange brain and the green nerve glow and she smiles. No text, no dialogue.
```

**B-ROLL 19 · hombre sin remera se toca el cuello, la luz sube al cerebro (3D pixar) · va en el BLOQUE 8**

Nanobanana:
```
3D pixar. Hombre animado de 45 años, sin remera, sobre fondo azul liso, se toca el cuello mientras una línea de luz sube hasta su cerebro, visible por transparencia. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while he touches his neck and the light travels up to his brain. No text, no dialogue.
```

**B-ROLL 20 · manos con el frasco sobre la mesa de madera · va en el BLOQUE 9 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Primer plano de manos que manipulan un frasco de gotero Mentra cerrado sobre una mesa de madera, luz de día de ventana. Nadie más en cuadro.
```
Veo:
```
Static camera. The hands turn the Mentra dropper bottle on the wooden table. No dialogue.
```

**B-ROLL 21 · tres frascos sobre la mesa con hojas (producto) · va en el BLOQUE 9 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Close-up de tres frascos de gotero Mentra cerrados sobre una mesa de madera con hojas de ginkgo, melisa y piedras lisas, luz cálida de ventana, living de día.
```
Veo:
```
Static camera. Soft light slides across the three bottles. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 2

| plano | clip del banco |
|---|---|
| **B-ROLL 22** · semana cuatro: el cerebro pasa de naranja a verde (3D) · va en el BLOQUE 4 | **DEL BANCO** (no se genera) — Un hombre de perfil transiciona de una expresión de dolor con un diagrama cerebral y de oído en naranja a una expresión de enfoque con el diagrama en verde. |
| **B-ROLL 23** · mano con el frasco de gotero Mentra (POV) · va en el BLOQUE 8 · **■ PRODUCTO MENTRA** | **DEL BANCO** (no se genera) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina |

---

## H6 · c4 · 4 · de f4 — Testimonio corto emotivo (avatar 1ª persona)

Referencia **f4** · talking-head. · **5 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f4.jpg`_ — f4 @ 8 s · la mujer en selfie (4,3-13,7 s), nuestro a-roll; el doctor del arranque es b-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f4-P01-DOCTOR-BANDEJA.jpg`_ — **B-ROLL 1** · el doctor destapa la bandeja metálica · f4 @ 2,15 s (0-4,3 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f4-endcard.jpg`_ — **B-ROLL 2** · placa final con el frasco (endcard) · f4 @ 24,9 s (13,7-25,9 s)

### PROMPT DE IMAGEN (Nanobanana) — VENTANA

```
ugc, iphone selfie shot. Mujer argentina 65 años, pelo gris corto, cárdigan azul, blusa blanca, sentada junto a la ventana de día, jardín con geranios detrás. Plano medio a la altura de los ojos. Mira a cámara, emocionada. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — VENTANAFRASCO · derivada

```
Sobre «Ventana»: frasco de gotero Mentra cerrado en mano, junto a la cara.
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

**3 · ≈9,0 s · PRODUCTO**
```
[UGC SELFIE SHOT, FEMALE, 65, ARGENTINIAN.] Audioline: "Hasta que empecé con Mentra: unas gotas debajo de la lengua, 15 a la mañana y 15 a la noche, que van directo a la sangre para trabajar el riego del oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · PRODUCTO + PRUEBA SOCIAL**
```
[UGC SELFIE SHOT, FEMALE, 65, ARGENTINIAN.] Audioline: "De a poco ese zumbido me empezó a pesar menos. Y no soy la única: más de 5.000 personas ya lo usan para bajarlo. **Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · OFERTA**
```
[UGC SELFIE SHOT, FEMALE, 65, ARGENTINIAN.] Audioline: "Si estás como estaba yo, no te resignes: hoy va 2x1 con envío gratis y 60 días de garantía. Probalo. **Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 2

**B-ROLL 1 · el doctor destapa la bandeja metálica · va en el BLOQUE 1**

Nanobanana:
```
ugc, iphone shot. Doctor argentino 55 años, bata blanca y corbata azul, de pie, sonríe en su consultorio de día frente a una bandeja metálica cubierta con una tela, la mano lista para destaparla. Plano medio. Mira a cámara.
```
Veo:
```
Static camera. He smiles, lifts the cloth off the tray and reveals a Mentra dropper bottle. Mouth closed. No dialogue.
```

**B-ROLL 2 · placa final con el frasco (endcard) · va en el BLOQUE 5 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

---

## H6 · c5 · 5 · de f5 — Bruxismo / mandíbula (autoridad animada en la esquina)

Referencia **f5** · animado. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f5.jpg`_ — f5 @ 20 s · doctor 3D Pixar en PIP abajo-izquierda.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f5-P01-CRANEO-ONDAS.jpg`_ — **B-ROLL 1** · cabeza transparente con ondas naranjas saliendo del oído (3D) · f5 @ 0,75 s (0-1,5 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f5-P02-PIXAR-CUELLO.jpg`_ — **B-ROLL 2** · hombre 3D sin remera se toca el cuello (3D pixar) · f5 @ 2,25 s (1,5-3 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f5-P03-OIDO-ONDAS-ROJAS.jpg`_ — **B-ROLL 3** · el oído interno recibe ondas rojas (3D) · f5 @ 4,1 s (3-5,2 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f5-P04-PASTILLAS-BASURA.jpg`_ — **B-ROLL 4** · mano tira frascos de pastillas al tacho (POV) · f5 @ 6,3 s (5,2-7,4 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f5-endcard.jpg`_ — **B-ROLL 19** · placa final con el frasco (endcard) · f5 @ 58,8 s (56,8-59,8 s)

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

**B-ROLL 1 · cabeza transparente con ondas naranjas saliendo del oído (3D) · va en el BLOQUE 1**

Nanobanana:
```
Render 3D médico de una cabeza humana transparente de perfil con ondas sonoras concéntricas naranjas que salen del oído, fondo rojo liso. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the orange sound waves radiate out of the ear. No text, no dialogue.
```

**B-ROLL 2 · hombre 3D sin remera se toca el cuello (3D pixar) · va en el BLOQUE 1**

Nanobanana:
```
3D pixar. Hombre animado de 45 años, sin remera, sobre fondo azul liso, se toca el costado del cuello debajo de la oreja con gesto de molestia. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while he presses the side of his neck, wincing. No text, no dialogue.
```

**B-ROLL 3 · el oído interno recibe ondas rojas (3D) · va en el BLOQUE 1**

Nanobanana:
```
Render 3D médico realista del oído interno en corte, con el caracol y los canales, que recibe ondas de sonido rojas, fondo azul marino. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while red sound waves hit the inner ear and ripple through the cochlea. No text, no dialogue.
```

**B-ROLL 4 · mano tira frascos de pastillas al tacho (POV) · va en el BLOQUE 2**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que tira frascos de pastillas naranjas a un tacho blanco, vista cenital, cocina de día con luz de ventana. Nadie más en cuadro. no text.
```
Veo:
```
Static camera. The hand drops the pill bottles into the trash bin. No dialogue.
```

**B-ROLL 5 · se toma la mandíbula y bosteza · va en el BLOQUE 2**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 55 años, pelo canoso, camisa blanca, sentada en el living de día con luz cálida, biblioteca detrás, se toma la mandíbula con dolor y bosteza, cansada. Primer plano. No mira a cámara. no text.
```
Veo:
```
Cámara fija. Ella se toma la mandíbula, bosteza y se la frota con dos dedos, cansada. No habla. Sin voz.
```

**B-ROLL 6 · radiografía mandíbula-oído · va en el BLOQUE 3**

Nanobanana:
```
Primer plano. Render 3D médico de un cráneo de perfil tipo radiografía celeste, con la articulación de la mandíbula y el oído resaltados en rojo, unidos por un nervio brillante. Fondo oscuro liso. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the red jaw joint pulses and the glow travels along the nerve to the ear. No text, no dialogue.
```

**B-ROLL 7 · el nervio auditivo une mandíbula y cóclea (3D) · va en el BLOQUE 3**

Nanobanana:
```
Render 3D médico realista del oído interno con los canales y el caracol, y un rayo de luz naranja que va de la mandíbula al nervio auditivo, fondo azul oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while an orange beam of light travels from the jaw up to the auditory nerve. No text, no dialogue.
```

**B-ROLL 8 · radiografía de perfil: la mandíbula en naranja y la columna · va en el BLOQUE 4 · ■ DERIVADA de B-ROLL 6**

Nanobanana:
```
Sobre «B-ROLL 6»: el mismo cráneo de perfil en rayos X celeste, plano más abierto que muestra la columna; la mandíbula brilla en naranja. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the orange glow pulses on the jaw. No text, no dialogue.
```

**B-ROLL 9 · el nervio auditivo inflamado en rojo (3D) · va en el BLOQUE 4**

Nanobanana:
```
Render 3D médico realista, primer plano del nervio auditivo inflamado en rojo intenso junto a la cóclea azul, fondo azul oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in toward the intensely red inflamed nerve as it pulses next to the blue cochlea. No text, no dialogue.
```

**B-ROLL 10 · hombre desvelado mirando el celular · va en el BLOQUE 4**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 55 años, pelo corto, remera gris, acostado en la cama de día, luz tenue con las cortinas a medio cerrar, mira el celular cansado. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He scrolls on his phone in bed and rubs his eyes, tired. No dialogue.
```

**B-ROLL 11 · selfie de mujer con el frasco · va en el BLOQUE 5 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone selfie shot. Mujer argentina 45 años, pelo castaño, camisa celeste, de pie y sonriente en su habitación de día con luz cálida, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. She smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue.
```

**B-ROLL 12 · la misma mujer con el frasco en el living · va en el BLOQUE 5 · ■ DERIVADA de B-ROLL 11 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Sobre «B-ROLL 11»: misma mujer, ahora con musculosa verde, de pie en el living de su casa de día con luz clara junto a hortensias en maceta, frasco de gotero Mentra cerrado junto a la cara. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. She holds the Mentra bottle up and smiles. Mouth closed. No dialogue.
```

**B-ROLL 13 · absorción continua de nutrientes en la cabeza (3D) · va en el BLOQUE 6**

Nanobanana:
```
Render 3D médico realista de una cabeza translúcida vista desde atrás, con esferitas de colores que flotan y entran a los vasos de la nuca, fondo marrón. Nadie más en cuadro. Sin texto.
```
Veo:
```
Slow push-in while small colored spheres drift in and enter the blood vessels of the neck toward the head. No text, no dialogue.
```

**B-ROLL 14 · cerebro rosado y nervio celeste que se ilumina (3D) · va en el BLOQUE 6**

Nanobanana:
```
Render 3D médico de una cabeza transparente de perfil con el cerebro rosado atravesado por una línea verde y el nervio auditivo celeste que se ilumina, fondo claro. Nadie más en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the light blue nerve lights up and the green line glows calmly. No text, no dialogue.
```

**B-ROLL 15 · hombre despierta y se estira feliz · va en el BLOQUE 7**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 45 años, pelo corto, pijama gris, acostado en su cama a la mañana con luz de sol por la ventana, se estira feliz con los brazos arriba. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. He stretches his arms up and smiles, rested. No dialogue.
```

**B-ROLL 16 · selfie de hombre con el frasco en la sala · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone selfie shot. Hombre argentino 60 años, canoso, camisa blanca, sentado y sonriente en su sala de estar de día con luz cálida, muestra un frasco de gotero Mentra cerrado. Primer plano. Mira a cámara, boca cerrada.
```
Veo:
```
Static camera. He smiles and lifts the Mentra bottle toward the lens. Mouth closed. No dialogue.
```

**B-ROLL 17 · mujer disfruta un café tranquila · va en el BLOQUE 7**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 50 años, pelo ondulado, cárdigan claro, sentada, toma un café tranquila en la mesa de madera de su living de día, luz suave de ventana. Plano medio. No mira a cámara. no text.
```
Veo:
```
Static camera. She sips her coffee and sighs contentedly. No dialogue.
```

**B-ROLL 18 · el frasco flotando sobre fondo durazno · va en el BLOQUE 8 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Render 3D de un frasco de gotero Mentra cerrado flotando sobre un fondo durazno liso, con espacio libre alrededor. Nadie en cuadro.
```
Veo:
```
Slow push-in while the Mentra bottle floats and turns from front to edge. No dialogue.
```

**B-ROLL 19 · placa final con el frasco (endcard) · va en el BLOQUE 9 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

### B-ROLL DEL BANCO (no se genera) · 3

| plano | clip del banco |
|---|---|
| **B-ROLL 20** · las cápsulas se destruyen en el estómago (3D) · va en el BLOQUE 5 | **DEL BANCO** (no se genera) — un modelo anatómico 3D del sistema digestivo muestra la expansión de partículas doradas brillantes y la presencia de cápsulas a través de los órganos abdominales |
| **B-ROLL 21** · gotas bajo la lengua (3D sublingual) · va en el BLOQUE 6 | **DEL BANCO** (no se genera) — `sublingual/3d/r64-c4_viaje-lengua-vaso-coclea.mp4` (5.0 s) |
| **B-ROLL 22** · hebras de colores entran por el cuello al nervio (3D) · va en el BLOQUE 6 | **DEL BANCO** (no se genera) — Una animación 3D de un perfil humano transparente donde una energía brillante recorre el cerebro y la médula espinal, culminando en una explosión de partículas luminosas  |

---

## H6 · c6 · 6 · de f6 — Timeline 30 días, activo por activo (presentador 2D en PIP + placas)

Referencia **f6** · animado. · **10 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f6.jpg`_ — f6 @ 15 s · presentador en PIP chico abajo-izquierda sobre 3D.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f6-P01-FABRICA.jpg`_ — **B-ROLL 1** · obrero con el pitido en la fábrica (3D) · f6 @ 1 s (0-2 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f6-P02-CAMA-DOLOR.jpg`_ — **B-ROLL 2** · hombre en la cama, el oído en rojo (3D) · f6 @ 2,88 s (2-3,75 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f6-P03-PIXAR-OREJA.jpg`_ — **B-ROLL 3** · hombre 3D sin remera se toca detrás de la oreja (3D pixar) · f6 @ 5,78 s (3,75-7,8 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h6/f6-endcard.jpg`_ — **B-ROLL 24** · placa final con el frasco (endcard) · f6 @ 72,5 s (68,5-73,5 s)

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

**B-ROLL 1 · obrero con el pitido en la fábrica (3D) · va en el BLOQUE 1**

Nanobanana:
```
Render 3D realista de un hombre de 40 años con casco y chaleco amarillo en una fábrica de día, la mano en la oreja, dolorido; cabeza transparente, cerebro rojo y anillos en el oído. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the red rings pulse around his ear. No text, no dialogue.
```

**B-ROLL 2 · hombre en la cama, el oído en rojo (3D) · va en el BLOQUE 1**

Nanobanana:
```
Render 3D realista de un hombre de 40 años acostado en la cama de día con luz tenue de ventana, junto a una lámpara; la cabeza transparente, con el oído en rojo y anillos. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the red rings pulse in his ear. No text, no dialogue.
```

**B-ROLL 3 · hombre 3D sin remera se toca detrás de la oreja (3D pixar) · va en el BLOQUE 2**

Nanobanana:
```
3D pixar. Hombre animado de 40 años, sin remera, sobre fondo azul liso, se toca detrás de la oreja con un dedo; su cerebro se vuelve translúcido. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while he touches behind his ear and his brain turns translucent. No text, no dialogue.
```

**B-ROLL 4 · perfil: el cerebro pasa de naranja a cian (3D) · va en el BLOQUE 2**

Nanobanana:
```
Render 3D realista de un hombre de 40 años de perfil, close-up; el cerebro pasa de naranja a cian y un nervio dorado baja hasta detrás de la oreja. Fondo azul liso. Sin texto.
```
Veo:
```
Slow push-in while the brain shifts from orange to cyan and the golden nerve glows. No text, no dialogue.
```

**B-ROLL 5 · corte del oído con el nervio rojo-naranja (3D) · va en el BLOQUE 2**

Nanobanana:
```
Render 3D médico realista de un corte anatómico del oído con el nervio auditivo rojo anaranjado y partículas de colores alrededor, fondo marrón. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while colored particles drift around the red-orange auditory nerve. No text, no dialogue.
```

**B-ROLL 6 · mano con hojas de ginkgo (POV) · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano de hombre que sostiene hojas frescas de ginkgo junto a una ventana luminosa de cocina de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text.
```
Veo:
```
Static camera. The hand holds the ginkgo leaves and turns them slowly. No dialogue.
```

**B-ROLL 7 · el vaso reactiva la circulación (3D) · va en el BLOQUE 3**

Nanobanana:
```
Render 3D médico realista, primer plano del interior de una arteria con una placa de grasa amarilla que estrecha el paso de la sangre roja, fondo oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the yellow plaque clears away and the red blood flows freely through the artery. No text, no dialogue.
```

**B-ROLL 8 · hombre con los ojos cerrados siente alivio (3D médico) · va en el BLOQUE 3**

Nanobanana:
```
Render 3D médico de un hombre de 40 años de perfil con los ojos cerrados, sonriente, sobre fondo azul liso; el cerebro cian translúcido. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the cyan glow spreads calmly over his brain. No text, no dialogue.
```

**B-ROLL 9 · hombre duerme, arriba la cabeza transparente con el cerebro cian (3D) · va en el BLOQUE 4**

Nanobanana:
```
Render 3D médico de un hombre de 40 años durmiendo una siesta en la cama con luz suave de tarde; arriba, una cabeza transparente con el cerebro cian y un nervio dorado. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the cyan brain and the golden nerve glow calmly. No text, no dialogue.
```

**B-ROLL 10 · mano con una ramita de melisa (POV) · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano que sostiene una ramita de melisa con florcitas blancas junto a una ventana de cocina de día, plantas desenfocadas atrás. Nadie en cuadro salvo la mano. no text.
```
Veo:
```
Static camera. The hand holds the lemon balm sprig and turns it slightly. No dialogue.
```

**B-ROLL 11 · el remolino naranja se vuelve el oído interno (3D) · va en el BLOQUE 5**

Nanobanana:
```
Render 3D médico realista, primer plano de un remolino de luz naranja con la forma del oído interno y la cóclea, partículas verdes alrededor, fondo oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the orange swirl settles into the inner ear and green particles glow around the cochlea. No text, no dialogue.
```

**B-ROLL 12 · hombre con barba al volante, cerebro en verde (3D) · va en el BLOQUE 5**

Nanobanana:
```
Render 3D realista de un hombre de 40 años con barba, de perfil, sonriente al volante de una camioneta estacionada en un garage de día; la cabeza transparente con el cerebro verde. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the green glow pulses calmly over his brain. No text, no dialogue.
```

**B-ROLL 13 · mano con cápsulas de vitaminas (POV) · va en el BLOQUE 6**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano de hombre que sostiene cápsulas amarillas translúcidas de vitaminas, mesada de cocina de día con luz de ventana. Nadie más en cuadro. no text.
```
Veo:
```
Static camera. The hand tilts so the capsules glint in the light. No dialogue.
```

**B-ROLL 14 · nervio sobreexcitado en rojo contra nervio calmo en verde (3D) · va en el BLOQUE 6**

Nanobanana:
```
Render 3D médico, pantalla dividida sobre fondo abstracto: a la izquierda un nervio sobreexcitado en rojo, a la derecha el nervio calmándose en verde. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the red nerve flickers and the green one glows steadily. No text, no dialogue.
```

**B-ROLL 15 · cabeza azul translúcida con ondas hacia el oído (3D) · va en el BLOQUE 7**

Nanobanana:
```
Render 3D transparente de una cabeza azul translúcida de perfil, con ondas de luz que van hacia el oído, fondo azul médico. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while waves of light travel toward the ear. No text, no dialogue.
```

**B-ROLL 16 · mano con nueces de Brasil, fuente de selenio (POV) · va en el BLOQUE 7**

Nanobanana:
```
ugc, iphone shot. Primer plano de una mano de hombre que sostiene un puñado de nueces de Brasil, mesada de cocina de día con luz de ventana. Nadie más en cuadro. no text.
```
Veo:
```
Static camera. The hand turns the Brazil nuts slowly in the light. No dialogue.
```

**B-ROLL 17 · el nervio rojo se vuelve verde (3D) · va en el BLOQUE 7**

Nanobanana:
```
Render 3D médico realista del nervio auditivo en rojo con chispas y humo naranja junto a la espiral del oído interno, fondo oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the red nerve calms down to a soft green glow and the sparks fade. No text, no dialogue.
```

**B-ROLL 18 · cerebro con estrés a la izquierda, aliviado en verde a la derecha (3D) · va en el BLOQUE 7**

Nanobanana:
```
Render 3D médico, pantalla dividida sobre espacio oscuro: a la izquierda un cerebro rojo con rayos de estrés, a la derecha el cerebro aliviado en verde. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the red lightning flickers on the left and the green glow stays calm on the right. No text, no dialogue.
```

**B-ROLL 19 · hombre duerme, cabeza transparente con el cerebro cian — ES EL MISMO CLIP QUE c6-P08 (no se genera de nuevo) · va en el BLOQUE 8**

Nanobanana:
```
Render 3D médico de un hombre de 40 años durmiendo una siesta en la cama con luz suave de tarde; arriba, una cabeza transparente con el cerebro cian y un nervio dorado. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the cyan brain and the golden nerve glow calmly. No text, no dialogue.
```

**B-ROLL 20 · hombre mayor con anteojos, cerebro naranja y nervio verde (3D) · va en el BLOQUE 8**

Nanobanana:
```
Render 3D médico de un hombre de 60 años con anteojos y barba canosa, de perfil, descansando feliz en su living de día con libros; cerebro naranja y nervio verde. Plano medio. Sin texto.
```
Veo:
```
Slow push-in while the orange brain and the green nerve glow calmly. No text, no dialogue.
```

**B-ROLL 21 · cabeza violeta translúcida, partículas de colores por el nervio (3D) · va en el BLOQUE 9**

Nanobanana:
```
Escaneo 3D transparente de una cabeza violeta translúcida vista desde atrás, con el nervio en rojo y partículas de colores que lo recorren hasta el oído. Nadie más en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the rainbow particles run along the red nerve. No text, no dialogue.
```

**B-ROLL 22 · cerebro y nervio cian brillante (3D) · va en el BLOQUE 9**

Nanobanana:
```
Render 3D médico realista de un cerebro y un nervio en cian brillante, con una neurona abajo, fondo oscuro. Nadie en cuadro. Sin texto.
```
Veo:
```
Slow push-in while the brain and the nerve glow bright cyan. No text, no dialogue.
```

**B-ROLL 23 · tres frascos flotando sobre fondo crema y naranja (producto) · va en el BLOQUE 10 · ■ PRODUCTO MENTRA**

Nanobanana:
```
Render 3D de tres frascos de gotero Mentra cerrados flotando sobre un fondo crema y naranja liso, con espacio libre alrededor. Nadie en cuadro.
```
Veo:
```
Slow push-in while the three Mentra bottles float and rotate gently. No dialogue.
```

**B-ROLL 24 · placa final con el frasco (endcard) · va en el BLOQUE 10 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

### B-ROLL DEL BANCO (no se genera) · 2

| plano | clip del banco |
|---|---|
| **B-ROLL 25** · mano con el frasco junto a la ventana (POV) · va en el BLOQUE 9 | **DEL BANCO** (no se genera) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina |
| **B-ROLL 26** · selfie del hombre con el frasco en el living · va en el BLOQUE 10 | **DEL BANCO** (no se genera) — un hombre mayor con anteojos sonríe a la cámara mientras acerca un frasco de Mentra Labs hacia el lente en un interior. |

---

## ESTADO DE LOS CONTROLES

### qa_reno.py guiones/H6/ · 25-10

- **H6** — verde en los 8 controles: qa_tanda 8/8 · qa_cruzado sin repetidas · sync_bloques 33/33 · qa_prompts_imagen 128/128 · consistencia_reglas · guion_vs_cliente verbatim · planos_vs_prompts (todo plano con prompt) · qa_coherencia 6/6.
- Amarillo (no corta): 14 bloques CORTOS (llevan relleno hasta el mínimo) · c3~c6 pareja casi gemela y frases repetidas del cliente: declaradas (réplica pedida por el cliente).

