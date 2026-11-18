# Recursos de edición nuevos (XCEPTION) — resumen

Una clave en `_edicion.json[adN]`; sin la clave la pieza sale igual. Siempre anclados a lo que se DICE.

## Entrada del cartel (`cartel_entrada`)
- Ref: video 22
- Qué es: Cómo aparece un cartel: pop, blur, blur lento, sube del borde, asienta o desliza con blur.
- Cuándo: Cuando el cartel entra con una palabra que se dice; la entrada cambia entre piezas, nunca por reloj.
- Cómo se pide: Clave: "cartel_entrada": true (o el nombre del tipo).
- Decisión: Decisión: las 6 aprobadas; rotan entre piezas.

## Letterbox 1:1 (`letterbox`)
- Ref: video 35
- Qué es: Ventana cuadrada con una cita arriba y barras lisas, sin degradé. Fondo negro, blanco o desenfocado.
- Cuándo: Para destacar una frase o un tramo; el tramo va de la palabra donde arranca a la palabra donde termina.
- Cómo se pide: Clave: "letterbox": "TITULAR" o {cita, fondo, tramo:{por, hasta}}.
- Decisión: Decisión: las tres variantes valen y rotan entre piezas.

## Tachado y subrayado (`tachado / subrayado`)
- Ref: video 33
- Qué es: Un mito se tacha con una raya roja que se dibuja de izquierda a derecha y aparece la verdad abajo.
- Cuándo: Solo cuando se dice el mito y enseguida la verdad. El texto va igual a lo hablado.
- Cómo se pide: Clave: "tachado":[{texto, reemplazo, por}] (o "subrayado").
- Decisión: Decisión: la raya se dibuja como el subrayado, no seca; el 2.º renglón entra con animación. No debe tapar el frasco.

## Palabras clave en color (`keywords`)
- Ref: video 6
- Qué es: Solo las palabras importantes del sub van en color: dolor, producto, cifra o remate.
- Cuándo: Las elige quien lee el guión, según lo que se dice. Nada de una por bloque.
- Cómo se pide: Clave: "keywords": {palabras:[...]}.
- Decisión: Decisión: una por bloque fue rechazada (spam).

## Contador (`contador`)
- Ref: video 17
- Qué es: Una cifra que rueda hasta su valor, con anillo e insignia.
- Cuándo: Solo cifras de /marcas, cada una en el momento en que se dice (30, 60, 90).
- Cómo se pide: Clave: "contador": {valores, en_palabras, insignia?, anillo?}.
- Decisión: Decisión: los números ruedan con ease y asientan.

## Stickers y chips (`stickers / chips`)
- Ref: videos 35 y 9
- Qué es: Sticker: un emoji que aparece sobre la palabra. Chip: una píldora con texto (promo, lugar, marca).
- Cuándo: Solo en la palabra que lo justifica (dormís, oficina, garantía). Se ubican solos sin tapar cara ni frasco.
- Cómo se pide: Claves: "stickers":[{emoji, por}] y "chips":[{tipo, texto, por}].
- Decisión: Aprobado en la muestra; sin cadencia ni cuota.

## Collage (`collage`)
- Ref: video 37
- Qué es: 2-3 imágenes en triángulo invertido, superpuestas apenas, la izquierda más alta, centrado en X.
- Cuándo: Cuando se nombran varias cosas juntas. Va pegado justo debajo del sub, aunque tape un momento el frasco.
- Cómo se pide: Clave: "collage":[{img, por, ancho?}]. Ancho 22 % (mín 17, máx 35).
- Decisión: Decisión: agrupado alrededor de un foco, nunca disperso; v4 es la vigente.

## Burbuja de chat (`cartel_chat`)
- Ref: video 1
- Qué es: Un mensaje estilo iMessage, de un solo renglón.
- Cuándo: Cuando lo que se dice es una pregunta o un mensaje. Es un insert pegado a cabeza o cuello.
- Cómo se pide: Clave: "cartel_chat":[{texto, tipo:"burbuja", por}].
- Decisión: Decisión: «me gusta, es un insert de mensaje», no un cartel.

## Script en 2.º renglón (`dinamico_script`)
- Ref: video 28
- Qué es: El renglón 1 transcribe y el 2.º sale en letra script, más grande, entrando con blur.
- Cuándo: Solo donde se pide, sobre la palabra que merece el énfasis.
- Cómo se pide: Clave: "dinamico_script":[{r2, por, r1?}].
- Decisión: Va después de «textos»; r2 puede tapar el frasco.

## Apertura enfoque (`apertura: "enfoque"`)
- Ref: video 27
- Qué es: El video arranca borroso y se aclara en 12 cuadros; el texto siempre nítido.
- Cuándo: Solo en la apertura de la pieza.
- Cómo se pide: Clave: "apertura": "enfoque".
- Decisión: Decisión: el borroso dura un poco más y el texto no se borronea.

## Zoom por palabra (`zoom_palabra`)
- Ref: video 41
- Qué es: Un acercamiento seco o progresivo en la palabra que lo justifica.
- Cuándo: Solo anclado a una palabra del guión. Jamás por reloj.
- Cómo se pide: Clave: "zoom_palabra":[{por, tipo:"seco|progresivo|seguir", f?}].
- Decisión: Decisión: zooms alternados cada 0,7 s rechazados (spameaban).

## Zoom que sigue la cara (`zoom_palabra, tipo seguir`)
- Ref: video 41
- Qué es: El encuadre sigue la cara mientras se acerca (techo ×1,3).
- Cuándo: Para una frase cargada de emoción; los escalones van en palabras puntuales.
- Cómo se pide: Clave: {por, tipo:"seguir", saltos_en:[{por, f}]}.
- Decisión: Decisión: igual que el zoom; sin escalones por reloj.

## Texto: tipeo, justificado, tracking (`presets[] de texto`)
- Ref: videos 21 y 19
- Qué es: Tipeo (letra por letra), justificado al ancho, tracking (letras separadas) y línea activa.
- Cuándo: Cuando el texto acompaña la voz palabra por palabra.
- Cómo se pide: Clave: presets[] con entrada:{tipo:"tipeo"}, justificar, palabras_tracking, linea_activa.
- Decisión: Decisión: el tipeo vale también sobre la persona.

## Subs: color por tramo y karaoke (`colores_zonas / karaoke_escala`)
- Ref: video 19 de la colección
- Qué es: Color por tramo del sub, y palabra activa agrandada ×1,45.
- Cuándo: Cuando lo que se dice pide ese color o ese golpe, no por default.
- Cómo se pide: Claves opt-in de subs: colores_zonas y karaoke_escala.
- Decisión: Pendiente del consolidador: pasarlas a editar.py.

## Ken Burns (`kenburns`)
- Ref: video 20 de la colección
- Qué es: Una imagen fija que se acerca lento, de 100 % a 108 %.
- Cuándo: En inserts de imagen mientras se habla de ellos.
- Cómo se pide: No es clave de pieza: va en el spec de insert_pantalla_completa.py con "kenburns": 1.08.
- Decisión: Aprobado en la muestra.
