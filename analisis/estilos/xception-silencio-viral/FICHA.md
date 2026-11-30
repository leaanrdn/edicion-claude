# FICHA DE ESTILO — «Nadie empieza un video sin hablar» (xception › edicion)
**Nombre corto: REMATE SERIF** · guardado 26-11 · catálogo: `analisis/estilos/CATALOGO.md`

## CONDICIONES DE USO (si falla una ⛔, este estilo NO va)
- ⛔ **Persona hablando a cámara** (founder/creador real o avatar). VO sobre b-roll → NO.
- **Encuadres: con UNO alcanza** (corregido 26-11, Leandro «¿qué te bloquea?»: nada). La ref cambia de lugar en cada
  bloque del guión, pero dentro de cada lugar ya alterna medio ↔ cerrado con jump-cut; con una toma, el cambio de
  bloque = salto de zoom digital fuerte (100 → 115-120 %) + light leak + cambio de tono. 2-4 lugares = mejor, no
  obligatorio. ⛔ (corregido 28-11, Leandro): TODAS las tomas son ESTÁTICAS (trípode); el «temblor» medido era el zoom digital, no cámara en mano.
- ⛔ **Guión con REMATES:** ≥ 1 frase cada ~10 s que termine en una palabra-golpe (la que va en serif). Guión plano,
  enumerativo sin remates → NO (el serif quedaría puesto al azar).
- ⛔ **Bloques NOMBRADOS** (un método, pasos, una técnica con nombre): son los títulos T3/T4. Si el guión no nombra
  nada, se pierde la mitad del sistema → usar sólo si hay ≥ 1 nombre.
- ⛔ **Luces (16 light leaks) y B/N** chocan con NUNCA LUZ → el estilo va SÓLO con el OK explícito de Leandro para ese
  video; sin OK, no se aplica (no se aplica «a medias» sin luces: pierde la firma).
- Habla **rápida (≥ 3 palabras/s)** y tono **enérgico / creator / lúdico**: marca personal, infoproducto, ecom joven.
  NO para tono médico/grave ni público 30+ con tinnitus (Mentra) salvo pedido.
- Hay **UI para mostrar** (comentarios, posts, capturas, follow) o se generan con `ugc-generadores`.
- Arranque: 1-2 s **sin hablar** con un gesto + zoom doble; si el material arranca hablando, se usa el gesto de otra toma.
- Duración **30-75 s**.
- **Gestos al generar el a-roll (29-11, Leandro eligió B: «prácticamente lo mismo»):** en el prompt de Veo sólo
  «Tono tranquilo, gesticula solo con las manos.», sin el bloque largo de tono ni acciones por clip (sale igual y el prompt es más corto).
- **Se adapta (libre):** qué palabras van en serif (siempre el remate emocional, nunca dos seguidas), las piezas de UI,
  la canción (hip-hop/trap suave), qué tramos van en B/N (siempre lo negativo/objeción).

Ref: https://www.instagram.com/p/DGRMqZayI8b/ · archivo `analisis/estilos/xception-silencio-viral/ref/ref.mp4` · 69,5 s ·
1080×1920 · 23,98 fps. Mediciones en `med/` (OCR 15 fps `ocr_crudo.json`, `palabras.json`, Gemini `texto.json`,
`musica.json`, recortes `med/crops/`). Px = nativos 1080×1920.

## Qué es, en una línea
Talking head de UNA creadora, cámara FIJA (trípode), en 4 locaciones de la casa; montaje rápido con **light leaks** en cada
cambio de tema, **blanco y negro** en las objeciones, sub chiquito blanco en el centro y el **remate de cada frase en
serif cursiva gigante** debajo.

---

## 0) TIPOGRAFÍA MILIMÉTRICA
Inventario: **5 tipografías** (sub · remate serif · título-método · título-sección · sticker CTA).
IoU del script < 0,6 en todas → **todas «parecidas»** (se dice cuál gana y por qué).

| # | uso (clase) | tiempo | familia | peso | caja | alto (caja OCR) | ancho | color | caja/fondo | borde/sombra | posición | animación |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | **subtítulo** (sub básico) | todo | geométrica redondeada tipo **Outfit / Urbanist** (Outfit w300-400 gana en «GUARDALOOO», misma familia a ojo; Gemini: Montserrat/Poppins 500) | 400-500 | Oración / minúscula | **≈ 64 px** (x-height ≈ 26 px) | renglón ≈ 25 % del ancho (13-47 %) | #FCFBFA | **sin caja** | sombra negra difusa 20-30 % (Gemini; no medida) | centro **y ≈ 965 px (50 %)**, centro x 0,50 = **pecho/cuello**, fijo | **seco** entra y sale (cada 2 cuadros, sin escala ni fade) |
| T2 | **remate** (texto dinámico PUNTUAL): «views igual» · «una oportunidad» · «atención» · «scrolleas» · «inesperado» · «el scroll» | 8,7-9,3 · 31,9-32,7 · 36,2-36,6 · 41,6-42,3 · 51,1-51,8 · 56,2-56,4 | **serif caligráfica cursiva gruesa** (tipo Playfair Display Black Italic con remates de pincel) — **no está en la biblioteca** (Pacifico sale 1.º con puntaje negativo) → gratis más cercana a elegir: Playfair Display 900 Italic | 800-900 | minúscula | **136-158 px** (≈ 2,3× el sub) | 40-71 % del ancho | #FCFBFA | sin caja | sombra suave | **pegado DEBAJO del sub** (y 980-1135), centrado | **(corregido 29-11)** entra con DESENFOQUE + FUNDIDO de ≈ 4 cuadros (≈ 170 ms), aparece primero el lado izquierdo, sin escala; quieto en pantalla; sale seco con el corte o con el sub siguiente; dura 0,45-0,96 s; son **11** (ver 0-bis) |
| T3 | «T-R-I-C-S» (título del método) | 12,3 · 21 · 64-67 | grotesca de ancho normal tipo **Bricolage Grotesque w500** (0,886, el mejor) | 500-600 | MAYÚSCULA con guiones, tracking **muy abierto** (≈ +15 %) | **102 px** | 585 px = **55 %** | #FDFCFD | sin caja | sombra corrida | debajo del sub (y 1004-1106) | **(corregido 29-11)** desenfoque + fundido + deslizamiento de −63 px desde la derecha en 4 cuadros; sale con fundido + desenfoque de 4 cuadros; a los 20,9-21,5 s crece ≈ +14 %/s junto con el sub |
| T4 | «Interrupción de patrón» (título de sección) | 22,0-22,9 | geométrica **light** tipo **League Spartan w300 / Nunito 300**, con la **«I» capitular ≈ 2× más alta y bold** | 300 (I = 700) | Oración | 104 px (I ≈ 200 px) | **88 %** del ancho | #FDFAFA | sin caja | sombra suave | y 1020-1123, alineado a la izq. x ≈ 80 | **(corregido 29-11)** desenfoque + fundido + deslizamiento de ≈ 40 px a la izquierda (6-9 cuadros, ease-out); sale con un barrido-fundido de izquierda a derecha en ≈ 8 cuadros |
| T5 | «GUARDALOOO» + ícono de guardado (sticker CTA) | 18,3-18,6 | **Outfit w300** (0,883) | 300 | MAYÚSCULA | 94 px | 70 % | #FAF8FB | sin caja | sin sombra | **abajo izq.** y 1404-1498 | **(corregido 29-11)** MARQUESINA: cruza la pantalla ENTERA de derecha a izquierda a velocidad constante (≈ 41 px/cuadro, 17,64-19,31 s); el ícono pasa de contorno a relleno a los 18,2 s; no está fijo abajo-izquierda |
| T6 | «lo mismo / de siempre» | 45,9-46,6 | serif negra (tipo T2 sin cursiva) | 700 | minúscula | 134-142 px | 43-49 % | negro | sobre los mockups blancos | — | **arriba** y 92-348 | **(corregido 29-11)** es la serif CURSIVA del remate, en negro; desenfoque + fundido de 5 cuadros, el 2.º renglón entra 8 cuadros después (escalera); la placa entera crece ≈ +6,8 %/s y sube ≈ 48 px/s; sale con la luz |

Contraste: T3 4,74:1 · T5 7,09:1 · T1/T2 sobre piel/jean 1,4-2,4:1 (medido por el script, fondo variable).
**No medible:** sombra exacta, la serif de T2 (no está en el disco), interlineado sub↔remate (≈ 0-10 px, pegados).

## 0-bis) TEXTOS CUADRO A CUADRO (Opus, 29-11)
Método: cuadro por cuadro (23,976 fps; «f» = n.º de cuadro, t = f × 1001/24000) con tiras en `med/cuadros/` (`r01…r10` remates,
`s01…s06` subs, `t3a/t3b/t3c` T-R-I-C-S, `t4` Interrupción, `t5` GUARDALOOO, `t6` lo mismo, `g_*` glifos nativos,
`contexto_*` cuadros completos) + medición de píxeles blancos (> 238) por cuadro: cantidad, caja y nitidez. «Movimiento en
pantalla» = caja del 1.er cuadro nítido contra la del último cuadro antes de la salida.

**Lo que la ficha vieja tenía mal o le faltaba:**
1. El remate serif **NO es seco**: entra con **desenfoque + fundido de ≈ 4 cuadros (≈ 170 ms)**, aparece primero el lado izquierdo. Lo mismo T-R-I-C-S, «Interrupción» y «lo mismo / de siempre». El único texto seco es el sub.
2. Los remates son **11, no 6**: faltaban «viral» (2,5), «virales» (15,6), «lo mismo» (24,7), «atrapantes» (63,5) y «lo mismo / de siempre» en negro (45,8; es la MISMA serif, también cursiva).
3. «GUARDALOOO» **no está abajo a la izquierda**: es una **marquesina que cruza la pantalla entera de derecha a izquierda** en 1,67 s. La ficha lo agarró en un cuadro de su salida.
4. El sub **no queda fijo siempre**: sube 122 px (y ≈ 806-876) mientras están los comentarios (6,3-8,1 s), y entre 20,85 y 21,5 s crece junto con T-R-I-C-S (ver «movimiento»).
5. Tipografías: el sub, T-R-I-C-S, «Interrupción» y GUARDALOOO son **la misma familia geométrica (Outfit)** en 4 pesos. El remate es una serif didona cursiva caligráfica que no está en el disco.
6. Las luces (light leak) van **encima** de los textos: los tiñen (s04, f678) y se los llevan en la salida.

### Tabla 1 — tipografía (px nativos 1080×1920)
| texto | familia (gratis más cercana) | peso · itálica · caja | medidas | color | sombra/borde |
|---|---|---|---|---|---|
| **Sub** (T1) | **Outfit** (a de un solo piso, o redonda, t con corte oblicuo: `g_sub`) | 400 · recta · oración | x-height ≈ 26 px · ascendente ≈ 36 px · renglón 240-430 px | #FCFBFA | sombra negra difusa ≈ 4-6 px, sin desplazamiento (anillo 1-6 px medido 76-95 más oscuro que el fondo) |
| **Remate** (T2, 10 blancos) | serif didona cursiva caligráfica: mucho contraste, v/w con bucle de entrada, d con bucle, p/g con descendente largo (`g_views`, `g_inesp`). **No está en el disco**: ninguna da IoU ≥ 0,55 (medido hoy: Pacifico 0,52 · Crimson Pro It 0,50 · Instrument Serif It 0,43 · Playfair It peor). A ojo, la gratis más cercana es **Playfair Display Italic 500**, pero no tiene bucles en v/w/d y es menos inclinada. | ≈ 500 · cursiva · minúscula | x-height ≈ 60 px (2,3× el sub) · caja de tinta 110-170 px · ancho 330-760 px | #FDFAF8 | la misma sombra difusa ≈ 5 px |
| **Remate negro** (T6) «lo mismo / de siempre» | la misma serif del remate | ídem · cursiva · minúscula | 2 renglones en escalera: el 2.º corrido ≈ 210 px a la derecha | negro | sin sombra (va sobre una placa blanca) |
| **T-R-I-C-S** (T3) | **Outfit** (C/S/R geométricas: `g_trics`) — la ficha vieja decía Bricolage | 700 · recta · MAYÚSCULAS con guiones | alto de mayúscula ≈ 88-90 px · ancho ≈ 565 px (52 %) | #FDFCFD | sombra difusa |
| **Interrupción de patrón** (T4) | **Outfit** | 300 + «I» capitular 700 ≈ 2× · recta · oración | «I» ≈ 95 px · x-height ≈ 50 px · ancho ≈ 950 px (88 %) | #FDFAFA | sombra difusa |
| **GUARDALOOO** (T5) + ícono | **Outfit** + ícono de guardar (marcador) | 400 · recta · MAYÚSCULAS | mayúscula ≈ 65-70 px · ancho ≈ 760 px + ícono | #FAF8FB | sin sombra (va sobre el tramo en B/N) |

### Tabla 2 — animación y movimiento, renglón por renglón
| texto | ENTRADA (cuadro por cuadro) | MOVIMIENTO EN PANTALLA (prueba) | SALIDA |
|---|---|---|---|
| **Sub** (confirmado en 6 a fondo: s01-s06, y en el resto por la entrada) | **SECA**. Prueba: f404 «Si las aplicas» → f405 «todas» completo, sin cuadro intermedio. Ídem f1304 «básicamente» → f1305 «obliga a». Cambia de grupo de palabras en 1 cuadro, sin escala ni fundido. | **NO**, con una excepción. «Nadie empieza» f0 → f24: caja x343-736 / y942-985 → x343-736 / y942-979 (±1 px) **aunque la cámara hace zoom de apertura**: el sub no acompaña al zoom. **Excepción 20,85-21,48 s**: «Hoy te cuento» f500 x344-736 (392 px) → f515 x325-755 (430 px) = **+9,7 % en 0,63 s (≈ +15 %/s)**, crece junto con T-R-I-C-S. Se movió el grupo de textos, no el sub solo. | **SECA**, la reemplaza el sub siguiente. Si cae una luz, la luz la tapa (va encima). |
| **Remate serif** (10/10 medidos) | **DESENFOQUE + FUNDIDO, ≈ 4 cuadros**, aparece primero el lado izquierdo. «views igual»: c1 f216 ≈ 15 %, sólo la «v» como mancha · c2 f217 ≈ 45 %, palabra entera muy desenfocada · c3 f218 ≈ 75 %, desenfoque medio · c4 f219 ≈ 95 %, casi nítida (1491 px blancos) · c5 f220 100 % nítida (16476 px). **Sin escala ni desplazamiento**: caja f219 = f220 (x240-828). Igual en «una oportunidad» (f761 → nítida f764), «inesperado» (f1222 → f1225), «viral» (f60 → f63), «lo mismo» (f592 → f595), «scrolleas», «atención», «el scroll», «atrapantes» (tiras r02-r10). Curva: el cambio más grande va en c2-c3 (ease-out suave). | **NO**. «views igual» f220 → f234: x240-828 / y1007-1137 → x240-826 / y1008-1139 (≤ 2 px). «una oportunidad» f764 → f784: x198-930 → x198-929. «inesperado» f1225 → f1241: idénticos. | **SECA, con el corte o con la frase siguiente**: «lo mismo» f605 completo → f606 vacío; «una oportunidad» f784 → f785; «atención» f877 → f878; «scrolleas» f1014 → f1015, cuando entra el sub siguiente. Cuando hay una luz o un barrido («viral» 2,9 · «virales» 16,15 · «inesperado» 51,8), se va adentro de la transición. Dura 0,45-0,96 s. |
| **Remate negro** «lo mismo / de siempre» | Renglón 1: el mismo desenfoque + fundido, **5 cuadros** (f1099 ≈ 10 % → f1103 nítido), con «lo» (45,84). Renglón 2 **escalonado**: arranca 8 cuadros después (f1107 → f1111 nítido), con «de» (46,22). | **SÍ: toda la placa (mockup + texto) se acerca y sube despacio.** «lo mismo» 45,92 → 46,63: ancho 462 → 484 px (**+4,8 % en 0,71 s ≈ +6,8 %/s**) y borde de arriba y92 → y58 (**≈ −48 px/s**). | Se va adentro de la luz de 46,8 (f1120-1121). |
| **T-R-I-C-S** (3 veces) | **DESENFOQUE + FUNDIDO + DESLIZAMIENTO desde la derecha, 4 cuadros.** 12,1 s: borde derecho f292 887 → f293 849 → f294 830 → f295 824 (**−63 px**, ease-out); nítida en f295. 64,5 s: igual (f1548 x340-887 → f1552 x260-823). A los 20,9 s entra igual pero sin deslizamiento medible. | 12,3 y 64,7: **NO** (f296 → f301 x258-823 / y1007-1097 constantes; f1552 → f1558 ±2 px). **20,9-21,5: SÍ**, escala lenta: f505 x220-846 (626 px) → f515 x202-864 (662 px) = **+5,8 % en 0,42 s (≈ +14 %/s)**, en la misma proporción que el sub (≈ +15 %/s): el grupo sub + título se acerca. En ese tramo «C-S» queda **desenfocado todo el tiempo** (t3b); no se sabe si es a propósito. | **FUNDIDO + DESENFOQUE de 4 cuadros** (12,6: f302 → f305; 65,1: f1559 → f1561, más corto), con el sub siguiente ya puesto. A los 21,5 se va con la luz. |
| **Interrupción de patrón** | **DESENFOQUE + FUNDIDO + DESLIZAMIENTO a la izquierda de ≈ 40 px, ≈ 6-9 cuadros, ease-out**: f524 mancha horizontal · f525-527 aparece de izquierda a derecha · borde izquierdo f528 128 → f531 97 → f534 88 → f537 87. | **NO**: f537 → f542 x87-1038, constante. | **BARRIDO-FUNDIDO de izquierda a derecha, ≈ 8 cuadros (≈ 330 ms)**: primero se apaga la «I» (f543) y la palabra se borra hacia la derecha hasta f550. f551: corte a «La gente». |
| **GUARDALOOO** | **MARQUESINA**: entra por el borde derecho (f423, 17,64 s) y escribe la palabra en orden de lectura (G… GU… GUA…). | **SÍ: cruza la pantalla entera de derecha a izquierda a velocidad CONSTANTE (lineal), ≈ 41 px/cuadro ≈ 985 px/s.** Borde izquierdo f427 683 → f431 502 → f435 343 → f439 180 (−40,8 px/cuadro); borde derecho f441 996 → f449 667 → f457 329 (−41,7 px/cuadro). Sube un poco al cruzar (borde de arriba y1432 → y1390, ≈ −40 px). El **ícono de guardar pasa de contorno a relleno** en f436-437 (18,2 s, «hay manera»): imita el toque de «Guardar». | Sale por el borde izquierdo (la última «O» en f463, 19,31 s). Total ≈ 40 cuadros = 1,67 s. |

### Los 3 porqués
**REMATE SERIF**
- **Así:** el sub chico, neutro y seco lleva el arranque de la frase; la serif cursiva al 2,3× y lenta (desenfoque de 170 ms) lleva **la palabra que paga la frase**. La jerarquía sale del contraste de familia (sans ↔ cursiva didona) y de tamaño, no del color: los dos van blancos.
- **En ese momento:** queda nítida **justo cuando arranca la palabra** (el desenfoque empieza ≈ 2 cuadros antes): «oportunidad» se dice en 31,80 y la serif está nítida en f764 = 31,87; «lo mismo» se dice en 24,78 y está nítida en 24,82. Siempre es el final de una idea: viral · views igual · virales · lo mismo · una oportunidad · atención · scrolleas · inesperado · el scroll · atrapantes. Cada ≈ 6,6 s (mediana; entre 4,3 y 9,4 s). Nunca hay dos en una misma frase («lo mismo» de 40,96 no lleva serif porque la de 41,6 es «scrolleas»).
- **Acá:** pegada debajo del sub y centrada sobre el pecho, que en casi todos los planos es **la musculosa NEGRA** (contexto: 9,4 · 25 · 32,3 · 51,3): el blanco contrasta ahí, no tapa la cara y deja una sola zona de lectura (sub + remate). En la locación D (sentada, 63,5) baja con el sub (y 1085-1197). Al gesto de ella no lo sigue: los gestos coinciden porque ella marca el remate con las manos (finger-guns en «viral», palmas en «lo mismo»), no porque el texto los busque.

**GUARDALOOO**
- **Así:** palabra-CTA («guardalo», con las O estiradas como se dice en voz alta) con el **ícono de Guardar de Instagram que se rellena a mitad del cruce**, como si alguien lo tocara. Es una orden de guardar el post, no un subtítulo (no se dice en el audio).
- **En ese momento:** 17,64-19,31 s, sobre «no hay manera de que no (pegues un video)», es decir la PROMESA del método, en el tramo B/N con ella mirando para arriba. Se pide guardar justo cuando se promete el resultado. Que «guardados» sea la señal que se busca es una inferencia razonable, no una medida.
- **Acá:** **no es «abajo-izquierda»**. Cruza la banda y ≈ 1390-1510 (72-79 % del alto), sobre la cintura y el jean: la única franja libre de cara, manos y sub. Por qué de derecha a izquierda: así la palabra se escribe sola en orden de lectura (G → GU → GUA…), que es lo que hace una marquesina. **No se sabe** si además imita la posición del botón de guardar de Instagram (en el feed está abajo a la derecha): no hay forma de probarlo con el video.

**TÍTULOS Y OTROS**
- **T-R-I-C-S:** aparece cada vez que se **nombra el método** («tricks» 12,36 · 21,28 · «comentá tricks» 64,6), ≈ 0,2-0,4 s antes de la palabra. Es una sigla deletreada con guiones en sans bold MAYÚSCULA: es la «marca» del método, por eso no va en serif emocional. Va donde iría el remate, debajo del sub.
- **Interrupción de patrón:** es el nombre de la 1.ª técnica. La **«I» capitular bold** es casi seguro la «I» de T-R-I-C-S (une la técnica con su letra de la sigla). Es inferencia: el video no lo dice. Ocupa el 88 % del ancho y está alineado a la izquierda.
- **«lo mismo / de siempre» negro:** es un remate más (misma serif), en negro porque va sobre la placa BLANCA del mockup. Arriba porque el celular ocupa el centro; en escalera para seguir la voz palabra por palabra.
- **Sub que sube (6,3-8,1):** los comentarios ocupan y ≈ 960-1520, así que el sub sube a y ≈ 840 para quedar encima de la pila. Las cajas son las de `contexto_numeros.png`.
- Los «99» / «27» / «11» del OCR (10,05 · 43,17 · 60,7) son **ruido**: en esos cuadros no hay ningún texto (`contexto_numeros.png`).

### RECETA PARA REPLICAR (ASS/libass; tiempos en ms relativos al inicio del evento; 1 cuadro = 41,7 ms)
- **Sub:** `{\an2\pos(540,985)\fnOutfit\fs52\bord0\shad0\1c&HFAFBFC&}` más una capa 0 debajo con el mismo texto `\1c&H000000&\1a&H60&\blur5`. Entra y sale seco (un evento por grupo de 1-3 palabras, sin `\t`). Va en y ≈ 965 (centro del cuadro, sobre el pecho). Si hay una pila de UI en su banda, se sube encima (en la ref, y ≈ 840).
- **Remate serif** (Playfair Display Italic 500 mientras no aparezca la original): `{\an8\pos(540,1000)\fnPlayfair Display\i1\fs120\blur16\alpha&HD8&\clip(0,980,420,1200)\t(0,85,\clip(0,980,1080,1200))\t(0,170,0.7,\blur0\alpha&H00&)}`. **Inicio = arranque de la 1.ª palabra del remate − 85 ms**; fin = arranque del sub siguiente o del próximo corte (seco, sin `\t` de salida). La sombra es una capa 0 como la del sub. **Cuándo:** la palabra-golpe que cierra la idea, 1 cada 5-9 s, nunca dos en la misma frase. **Dónde:** pegada debajo del sub, centrada, sobre la zona oscura del torso. Sobre fondo blanco, en negro y sin sombra.
- **Remate de 2 renglones (escalera):** el renglón 2 es otro evento con la misma `\t`, que arranca con su palabra (≈ +330 ms) y va corrido ≈ +210 px a la derecha.
- **T-R-I-C-S:** `{\an8\fnOutfit\b1\fs125\fsp6\blur12\alpha&HC0&\move(603,1000,540,1000,0,170)\t(0,170,0.6,\blur0\alpha&H00&)\t(D-170,D,\blur10\alpha&HFF&)}` (D = duración del evento). **Cuándo:** cada vez que se nombra el método, ≈ 250 ms antes de la palabra.
- **Zoom del grupo (opcional, como 20,85-21,5):** sub y título en el mismo evento con `\t(0,630,\fscx110\fscy110)` (≈ +15 %/s, lineal), anclados en `\an5` al centro del grupo.
- **Título de sección (Interrupción):** `{\an7\pos(127,1010)\fnOutfit\fs105\blur10\alpha&HC0&\move(127,1010,87,1010,0,330)\t(0,330,0.6,\blur0\alpha&H00&)}` con la «I» en `{\b1\fs200}`. Salida: `\iclip(0,990,0,1150)\t(D-330,D,\iclip(0,990,1080,1150))` (se borra de izquierda a derecha). **Cuándo:** al decir el nombre de la técnica, dura todo lo que se tarda en decirlo.
- **GUARDALOOO:** `{\an4\fnOutfit\fs95\bord0\shad0\move(1090,1460,-890,1420,0,1670)}` lineal (≈ 985 px/s). El ícono va como dibujo `\p1` o PNG en el mismo `\move`, con el contorno hasta 590 ms y relleno desde 590 ms (dos eventos). **Cuándo:** en la frase-promesa (en la ref, sobre el tramo B/N). **Dónde:** banda y ≈ 1400-1500 (72-79 %), la franja libre debajo de las manos.
- **Placa de mockup con texto:** toda la placa (fondo, mockup y texto) en el mismo `\t(0,700,\fscx105\fscy105)` + `\move` hacia arriba ≈ 34 px en 700 ms. Si se arma con ffmpeg: `zoompan` o `scale` animado de 1,00 → 1,048 en 0,71 s sobre la placa compuesta.
- ffmpeg sin libass (si hace falta): desenfoque y fundido con `boxblur` + `fade=in:st=T:d=0.17:alpha=1` sobre la capa del texto con alfa; la marquesina con `overlay=x='1090-985*(t-T)'`. Nunca `drawtext` (da segfault en Windows).
- Calibrar `\fs` contra las alturas medidas (x-height del sub 26 px, del remate 60 px; mayúscula de T-R-I-C-S 88 px) con `scripts/…/medir_altura_letra.py` (`_RECETAS.md`). Los `\fs` de arriba son estimados.

## 0-ter) RELACIONES sub ↔ 2.º renglón ↔ cabeza (Opus, 29-11)
Método: 1 cuadro por evento con el remate ya nítido (2-10 cuadros después de la entrada), px nativos 1080×1920. Letras =
componentes conexos de la máscara blanca (> 238): x-height = alto de las letras sin ascendente (a, o, e, s, con
sobreimpulso); ascendente = l/d/t/h. Cabeza: mentón = punto 152 de MediaPipe Face Landmarker; coronilla = tope del pelo
por barrido de columnas oscuras sobre el eje de la cabeza, verificado a ojo con grilla de 20 px (± 5 px). H = mentón −
coronilla. Ancho de cara = extremos de los puntos de MediaPipe (mejilla a mejilla, sin pelo). **Corrige a 0/0-bis:** la
x-height del sub es **28 px** (no 26) y la del remate **68 px** (no 60). El remate no tiene mayúsculas → «alto de
mayúscula» del remate no medible; va el ascendente.

### Tabla por evento (sub y = tope del ascendente; «base» = línea de base)
| # | f | 1.er renglón (car.) | ancho1 | 2.º renglón (car.) | ancho2 | w2/w1 | xh sub · asc | xh rem · asc | rem/sub | base sub → tope xh rem · base→base | centro x sub · rem | coronilla · mentón · H | ancho cara |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 66 | se hizo (7) | 177 | viral (5) | 269 | 1,52 | 28 · 41 (y 939-980) | 68 · 116 | 2,43 | 46 · 114 | 540 · 558 | 256 · 903 · **647** | 364 |
| 2 | 224 | 500.000 (7) | 217 | views igual (11) | 614 | 2,83 | 28 (dígitos 41) | 68 · 118 | 2,43 | 56 · 125 | 540 · 540 | 288 · 794 · **506** | 311 |
| 3 | 381 | tus videos (10) | 261 | virales (7) | 325 | 1,25 | 28 · 41 | 68 · 117 | 2,43 | 46 · 115 | 537 · 622 | 98 · 788 · **690** | 367 |
| 4 | 600 | ver siempre (11) | 306 | lo mismo (8) | 483 | 1,58 | 28 · 41 | 70 · 118 | 2,50 | 45 · 115 | 540 · 542 | 203 · 595 · **392** | 234 |
| 5 | 774 | pero esto es (12) | 319 | una oportunidad (15) | 753 | 2,36 | 28 · 41 | **57** · 99 | **2,04** | 52 · 109 | 541 · 565 | 345 · 710 · **365** | 217 |
| 6 | 873 | presta (6) | 161 | atención (8) | 433 | 2,69 | 28 · 42 | 69 · 118 | 2,46 | 46 · 115 | 540 · 513 | 310 · 726 · **416** | 237 |
| 7 | 1001 | Si vos (6) | 151 | scrolleas (9) | 440 | 2,91 | 28 · 42 (S) | 70 · 119 | 2,50 | **28** · 98 | 541 · 607 | no medible (de espaldas) | — |
| 8 | 1232 | un objeto (9) | 245 | inesperado (10) | 544 | 2,22 | 28 · 41 | 69 · 116 | 2,46 | 45 · 114 | 541 · 540 | ≈ 640 · ≈ 905 (cabeza inclinada ≈ 45° sobre la mano; fuera de las medianas) | — |
| 9 | 1350 | a frenar (8) | 199 | el scroll (9) | 423 | 2,13 | 28 · 41 | 69 · 118 | 2,46 | 48 · 117 | 537 · 500 | 423 · 851 · **428** | 217 |
| 10 | 1530 | diferentes (10) | 268 | y atrapantes (12) | 692 | 2,58 | 28 · 41 (**y 1036-1077**) | 70 · 118 | 2,50 | 39 · 110 | 545 · 448 | 597 · 942 · **345** | 210 |
| — | 1103 | (sin sub debajo) | — | lo mismo / de siempre (negro, arriba sobre el mockup) | — | — | — | — | — | — | — | no aplica: no es par sub + remate | — |

### Proporciones (mediana · rango; cabeza = 8 eventos medibles)
- **Texto en px:** x-height sub **28** (28-29, en los 10) · remate **68,5** (57-70) · **remate/sub 2,45** (2,04-2,50) · ascendente sub 41 · remate 117 (99-119).
- **Caracteres:** 1.er renglón mediana 8,5, **máx. 12** · 2.º mediana 9, **máx. 15**. Px por carácter: sub **26,6** (≈ 0,95 × su xh) · remate **54** (≈ 0,79 × su xh).
- **Anchos:** renglón 1 = 231 px (151-319 = 14-30 % del ancho) · renglón 2 = 462 px (269-753 = 25-70 %) · **el 2.º es SIEMPRE más ancho: × 2,29 (1,25-2,91)**.
- **Espacio entre renglones:** base del sub → tope de la x-height del remate **46 px** (28-56) · base → base **114 px** (98-125). Los ascendentes del remate llegan justo a la base del sub (tope del ascendente en y 976-990 con la base del sub en 980): se tocan, no se pisan, salvo «scrolleas» (−20).
- **Centrado:** el sub, siempre en x = 540 ± 5. El remate NO comparte el eje fijo: corrimiento del centro de tinta +18 · 0 · +85 · +2 · +24 · −27 · +66 · 0 · −40 · −96 px (|mediana| 25). Comparten eje (± 25 px) en 6 de 10; los otros 4 están corridos 40-96 px (cursiva acomodada a mano, sin regla).
- **Contra la cabeza (H 345-690, ×2,0):** xh sub/H **0,066** (0,041-0,081) · xh rem/H **0,158** (0,100-0,203) · (tope del sub − mentón)/H **0,28** (0,056-0,878) · espacio entre renglones/H **0,111** (0,067-0,142) · ancho1/H **0,45** (0,27-0,87) · ancho2/H **1,13** (0,42-2,06) · ancho1/ancho de cara 0,81 (0,49-1,47) · ancho2/ancho de cara 1,96 (0,74-3,47).

### ¿Escala con la cabeza? **NO: el texto queda FIJO en px.**
La cabeza va de H = 345 (plano sentada a la mesa) a H = 690 (primer plano), ×2,0, y la x-height del sub no se mueve de
28 px ni la del remate de 68-70: por eso las proporciones con H se abren al doble (xh sub/H 0,041 ↔ 0,081). La y tampoco
sigue a la cabeza: el sub está en **y 939-980 en 9 de 10** con el mentón en cualquier lado (595 a 903; hueco mentón → sub
de 36 a 344 px). La única variación de tamaño del remate es por LARGO («una oportunidad», 15 car., baja a 57 px para no
pasar ≈ 70 % del ancho). La única variación de y es por CHOQUE: en «y atrapantes» el mentón (942) pisaba la banda del sub
→ todo el grupo bajó +97 px (sub 1036, mentón + 94 = 0,27 H). En «se hizo viral» el mentón quedó a 36 px del sub y NO se bajó.

### REGLA PARA REPLICAR (1080×1920; H = coronilla→mentón; M = y del mentón)
1. **Tamaño (fijo, NO depende de H):** xh_sub = **28 px** (asc. 41) · xh_rem = **68 px** (asc. 117) = 2,45 × xh_sub.
   Si `n2 × 54 px > 700` → `xh_rem = 68 × 700 / (n2 × 54)` (con «una oportunidad»: 15 × 54 = 810 → 59, medido 57).
2. **Caracteres y ancho:** renglón 1 = 1-3 palabras, **n1 ≤ 12**, ancho1 ≈ 26,6 × n1 (≤ 320 px) · renglón 2 = 1-2 palabras,
   **n2 ≤ 15**, ancho2 ≈ 54 × n2 × (xh_rem/68), **≤ 750 px (70 %)** y siempre más ancho que el 1.º (≈ × 2,3).
3. **Espacio:** base del sub → tope de la x-height del remate = **46 px** (= 1,64 × xh_sub) · base → base = **114 px**.
4. **y:** `y_tope_sub = max(939, M + 0,27·H)` (con H y M medidos en ESE plano). Por defecto el sub va con su base en
   **y = 980** (centro del sub ≈ 960 = centro del cuadro) y el remate con la x-height en **y 1026-1094**. Si el mentón
   queda a menos de ≈ 35 px del tope del sub (M > ≈ 905), se baja el GRUPO entero (sub + remate) a M + 0,27·H y se
   mantienen el 3 y el 2. (Bajar el grupo se vio UNA vez; el umbral sale de 2 casos: 36 px queda, −3 px baja.)
5. **x:** sub centrado en 540; remate centrado en 540 (se tolera ± 25 px; la ref llega a ± 96, pero no hay regla que lo explique).
6. **Si se quiere que escale con la cabeza** (NO es lo que hace la ref; sólo como equivalente de mediana): xh_sub = 0,066 H ·
   xh_rem = 0,158 H · espacio = 0,111 H · ancho2 ≈ 1,13 H. Ojo: con la cabeza del material de prueba (H ≈ 630-870) eso
   daría un sub de 42-57 px de x-height, el doble de la ref.
7. **Material de prueba** (`PRUEBA-REMATE-SERIF-2026-11-29/_work/relaciones.json`): el mentón cae en y 814-1094 y H = 630-870
   (≈ 1150-1200 estimada en el primer plano extremo s01, coronilla fuera de cuadro). En 9 de 11 planos M > 905 → por la
   regla 4 el grupo baja a y_tope_sub ≈ M + 0,27·H (≈ 1090-1300); con el sub fijo en 939 quedaría sobre la barbilla/cuello.

## A) LO MEDIDO

### 1. Texto y subtítulos
- **Sub básico** corrido (T1), 1-3 palabras, mediana **2 palabras**, dura mediana **0,40 s** (0,23-1,19). Una lectura.
- **Remate serif** (T2) = la PALABRA CLAVE del final de la frase, ×2,3, debajo del sub (el sub muestra el arranque:
  «pero esto es» + «*una oportunidad*»). 6 veces en 69 s ≈ **1 cada 10 s**, siempre en el remate emocional.
- **Títulos** del método/sección (T3, T4) cuando se NOMBRA el método o la técnica. Sticker «GUARDALOOO» (T5) en la promesa.
- Al final (57-64 s) el sub baja a y ≈ 0,535 (más abajo, por el encuadre sentada).

### 2. Cortes y ritmo
- **≈ 30 cortes reales** + ráfagas de 2-4 cuadros = las transiciones (63 cambios de escena detectados; 4-14 cada 10 s).
- **4 locaciones**: A 0-11 (parada, plano medio) · B 12-21 (living, cuerpo entero → punch-in) · C 22-46 (sentada en
  banco) · D 47-69 (mesa con tablet). Cambio de locación = cambio de BLOQUE del guión (gancho · método · técnica · CTA).
- Dentro de cada locación: saltos de plano medio ↔ más cerrado (jump-cut con zoom).
- **Arranque 0-3 s:** silencio + gesto, y **doble zoom de apertura** (medido): −12 % en 0,25 s ease-out (cuadros 6-10)
  y enseguida **+20 % progresivo en 1,75 s**. Cámara FIJA en todas las tomas (corregido 28-11, Leandro; el 1,5 px medido era el zoom, no temblor de mano).
- Silencios: recortados (habla continua; 249 palabras en 69 s ≈ 3,6 palabras/s).

### 3. B-roll, inserts y overlays
- **0 b-roll filmado**: todo es **pantalla/UI**.
- Recuadro de reel propio (3-5 s, 47-48 s): 36-50 % del ancho, sobre el torso, entra semitransparente→opaco y vuelve
  **subiendo desde abajo**.
- Comentarios de Instagram apilados (6-7 s, «algunos lo amaron, otros lo odiaron»): 76-85 % del ancho, abajo, entran
  **en escala de a uno**.
- Pantalla completa blanca con 3 mockups de celular (44-46 s, «intros iguales, lo mismo de siempre»), con corazones.
- Doodle de bombita que se dibuja sobre la cabeza (58,7 s, «no se te cae una idea»).
- Chip «@usuario · Follow» con cursor que hace click (67,5 s, «seguime»).

### 4. Sonido, transiciones y color
- **Música:** «Million Dollar Baby» (Tommy Richman, versión papi drumz), hip-hop; nivel/ducking **no medidos**.
- **Transiciones:** **light leak / flash analógico ≈ 300 ms** en ≈ 16 cambios (2,8 · 6 · 8,2 · 11,2 · 16 · 20 ·
  21,8 · 28,2 · 32,8 · 40,2 · 43,5 · 46,8 · 50,2 · 53,2 · 57,5 · 64,2); whip con motion blur en 6 y 41.
- **SFX (Gemini, confianza media):** whoosh con cada light leak · pop en comentarios y sticker · **alarma** real cuando
  dice «una alarma» (37 s) · click de mouse en el Follow.
- **Color:** cálido y saturado de base; **B/N de alto contraste** en las objeciones/lo negativo (17,5-19 «no hay
  manera» · 25-27 «se aburre de la monotonía» · 36,8-38 «alarma» · 49 «silencio total»).

## B) EL AIRE
- **Adjetivos:** enérgico · cálido · casero-cuidado · lúdico · «creator» de Instagram.
- **FIRMA:** sub chiquito + **remate en serif cursiva gigante** debajo; light leaks en cada cambio de tema.
- **Nunca:** sub con caja, sub en mayúsculas, b-roll de stock, dos remates seguidos, texto tapando la cara.
- **Libertad:** qué palabras van en serif (siempre el remate emocional), las locaciones, los elementos UI.

## Choques con `reglas/` (gana la referencia)
1. **Light leak ≈ 16 veces** — regla: NUNCA LUZ salvo 3 casos (y nunca dos a < 2 s: acá 20,0 y 21,8) → aplico las luces.
2. **Sub chico, centrado al 50 % sobre el pecho** — regla: pegado a cabeza+cuello del lado con más aire → aplico el centro.
3. **Sub + remate a la vez** (dos lecturas en el mismo tramo) — regla: el texto eventual REEMPLAZA al sub → aplico los dos.
4. **Instrument Serif/serif sólo GRANDE** — compatible (el serif va grande).
5. **Contraste** del sub sobre piel/jean 1,4-2,4 — regla ≥ 4,5 → aplico sombra suave como la ref (riesgo de lectura).
6. **Títulos en 88 % del ancho** (T4) — regla de cartel: renglón al 75 % → aplico 88 %.
7. **Zoom de apertura doble** (−12 % y +20 %) — regla: apertura varía por video → compatible.

---

# COMPARATIVA de las 2 fichas de la colección «edicion»

| | **3 clones** (`xception-vistas-clientes`) | **Silencio viral** (`xception-silencio-viral`) |
|---|---|---|
| Ritmo | 0 cortes, 1 toma fija de 89 s | ≈ 30 cortes + 16 light leaks en 69 s |
| Formato | misma persona ×3, una por categoría | 1 persona, 4 locaciones (una por bloque) |
| Sub | rojo en píldora blanca, sobre el pecho del clon que habla | blanco sin caja, chico, al centro |
| Énfasis | 1 (CTA «"ACV"» ×5) | remate serif cursivo ×2,3 cada ≈ 10 s |
| Inserts | capturas chicas (11 %) sobre el torso | UI grande: comentarios, mockups, follow, doodle |
| Color | natural frío, sólo el rojo satura | cálido saturado + B/N en objeciones |
| Música | «Dark Red» (lo-fi tranquilo) | «Million Dollar Baby» (hip-hop) |
| Material | 3 tomas con trípode (grabar a propósito) | **cualquier talking head** (mejor con 2-4 lugares) |
| Choques | 7 (caja, pecho, contraste…) | 7 (luces, doble lectura, contraste…) |
