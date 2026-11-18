# 17 · enmanuelovied
- url: https://x.com/enmanuelovied/status/2116011074449195431
- nota de Leandro: sin nota
- duración: 64,0 s · 720x1280 · explicador animado 100 % generado (motion graphics con mascota pixel-art «algoritmo»); no hay persona a cámara; sin voz visible, texto + animación.
- medición: hojas (A 0-4 s cada 0,25 s, B_01 4-23 s); se revisó hasta 23 s; B_02-B_03 (23-64 s) no revisadas cuadro a cuadro.

### R1 · ARRANQUE — título «Hola, soy el algoritmo.» con mascota que sube
- tipo: ARRANQUE
- cuándo: t=0 → 2,0 s.
- apertura (curva de entrada): MEDIDO a 30 fps (t=0,2-0,8 s): «Hola,» entero en t=0 (sin animación); la mascota asoma desde abajo en t≈0,47 s (sube desde fuera de cuadro; pop con overshoot ≈ 15 % hasta 0,5-0,6 s, vuelve a tamaño ≈ 0,75 s); «soy» fade-in desde t=0,55 s (~20 %) hasta 100 % en t≈0,70 s (≈ 5 cuadros, leve ascenso de ≈ 5 px); «el algoritmo.» entra igual desde t≈1,0 s (desenfocado → nítido en ≈ 6 cuadros).
- salida: a 2,25 s la escena entera hace crossfade a fondo lavanda (≈ 0,25 s) y arranca el contador.
- tempo: 3 palabras en 1,5 s; 1 palabra nueva cada 0,4-0,5 s.
- espacio: «Hola,» centro ≈ 17 % del alto, 50 % del ancho, ancho ≈ 26 %; «soy el algoritmo.» ≈ 21 % del alto, ancho ≈ 60 %; centrado; la mascota abajo (≈ 40 %) sin tocar el texto.
- tipografía: «Hola,» grotesca bold (Inter Bold) blanca, alto de mayúscula ≈ 2,6 % del alto; «soy el» sans regular blanca; «algoritmo.» serif cursiva amarilla-crema; sin caja ni borde, sombra suave sobre cielo.
- recorte: edicion/recortes/17_1_hola.png · edicion/recortes/17_7_mascota.png
- por qué sirve: saludo + personaje = anclaje emocional antes del dato; el cielo azul saturado contrasta con el texto blanco.

### R2 · TEXTO-DINAMICO — contador con anillo de progreso («Tengo 1,5 s para decidir si tu video existe.»)
- tipo: TEXTO-DINAMICO
- cuándo: t=2,25 → 5,5 s.
- apertura: anillo se dibuja desde las 12 h en sentido horario (≈ 2 s a 100 %); el número «1» aparece a 2,5 s, a 3,0 s pasa a «1,5» (los dígitos entran con blur → nítido, 4-6 cuadros), «s» a 3,25 s; luego la frase «para decidir si tu video existe.» entra por palabra con fade (3,25 «para», 3,5 «decidir» cursiva, 4,0 «si tu video», 5,0 «existe.» en azul).
- salida: blur + fade (≈ 0,3 s) a 5,0-5,5 s antes del siguiente tema.
- tempo: un elemento nuevo cada ~0,25-0,5 s; sincronía con el locutor de texto implícito.
- espacio: círculo centro ≈ 24 % del alto, 50 % del ancho, ancho ≈ 38 %; frase abajo ≈ 36 % del alto, a la izquierda ≈ 45 % del ancho.
- tipografía: dígitos Inter/SF Bold con degradado azul (#3E5CE6 → #8A9BF0), ≈ 6,5 % del alto; frase sans regular negro + serif cursiva en «decidir»; «existe.» azul; sobre fondo lavanda con gradiente suave; sin caja.
- recorte: edicion/recortes/17_2_contador.png
- por qué sirve: la cuenta regresiva convierte el dato en tensión.

### R3 · INSERT — mockup de teléfono con video que cambia y contador de tiempo arriba
- tipo: INSERT
- cuándo: t=6 → 13 s.
- apertura: el teléfono aparece de golpe (corte) con el contador «0,7 s» y sube la pantalla (la pantalla negra se llena con «TU LOGO» en 1,0 s; a 10 s se vuelve roja/«1,5 s» en rojo).
- salida: fade a fondo lavanda a 13 s.
- tempo: cada ~1 s cambia el contador y el texto de abajo.
- espacio: teléfono centro ≈ 60 % del alto, 50 % del ancho, ancho ≈ 40 %; contador arriba centro ≈ 8 % del alto; subtítulo ≈ 12 %.
- tipografía: contador Inter Bold negro ≈ 2,4 % (rojo a 1,5 s); sub sans regular + serif cursiva.
- recorte: edicion/recortes/17_3_mockup.png
- por qué sirve: el mockup muestra el video «real» sin mostrar contenido real; la cifra roja marca el fracaso.

### R4 · TEXTO-DINAMICO — pantalla de texto con flecha y apilado progresivo («Lo siento. / Para mí, tu video nunca pasó. / No se lo muestro a nadie más.»)
- tipo: TEXTO-DINAMICO
- cuándo: t=13 → 18 s.
- apertura: cada línea nueva entra con fade + sube ≈ 10 px (≈ 6 cuadros) con una flecha azul «→» a la izquierda que marca la línea activa; la línea anterior se difumina y sube a ~30 % de opacidad (queda como historial gris en la parte superior).
- salida: cuando la pantalla se llena, todo fade y empieza otra pantalla.
- tempo: línea nueva cada ~1,5 s.
- espacio: línea activa centro ≈ 22-23 % del alto, alineada a la izquierda (x ≈ 5-18 %); historial 3-5 % más arriba; ancho máx ≈ 60 %.
- tipografía: Inter Medium negro, ≈ 2,2 % del alto; palabra de acento en serif cursiva o azul («nadie» en azul bold); flecha azul.
- recorte: edicion/recortes/17_4_losiento.png · edicion/recortes/17_5_vistas.png
- por qué sirve: apilar con historial difuminado da sensación de conversación y marca la línea que se lee.

### R5 · INSERT — grilla de iconos de personas que se enciende
- tipo: STICKER/EMOJI/ICONO
- cuándo: t=21,5 → 23+ s.
- apertura: la grilla (7×5 siluetas grises) aparece con fade; a 23 s algunas se iluminan en azul (≈ 12-15 por 0,25 s, orden aleatorio).
- tempo: el encendido acompaña «Si se quedan, te muestro…».
- espacio: centro ≈ 90 % del alto (abajo), 50 % del ancho, ancho ≈ 55 %.
- recorte: edicion/recortes/17_6_grid.png
- por qué sirve: visualiza «gente que ve» sin foto de personas.

### R6 · INSERT — contador de vistas y teléfono con la app («2.418.903 vistas gratis.»)
- tipo: TEXTO-DINAMICO / INSERT
- cuándo: t≈35 → 37 s.
- apertura: un número entra sobre el cielo y se incrementa (1.739.474 → 2.058.393 → 2.418.903) con dígitos que cambian cada ~0,25 s (count-up sin easing visible); abajo asoma un teléfono con «Hola, soy el algoritmo» que sube desde las nubes.
- salida: fade a fondo lavanda (≈ 0,3 s) en 37 s.
- tempo: 3 números en ~1,5 s; 1 cambio cada 0,25-0,5 s.
- espacio: número centro ≈ 14 % del alto, 50 % del ancho, ancho ≈ 60 %; teléfono centro ≈ 70 % del alto.
- tipografía: sans bold blanca ≈ 5 % del alto; «vistas gratis.» sans regular + serif cursiva.
- recorte: edicion/recortes/17_8_vistas_contador.png
- por qué sirve: la cifra que sube transmite volumen sin explicarlo.

### R7 · TEXTO-DINAMICO — frase con keyword en caja azul de acento («cómo pienso.»)
- tipo: TEXTO-DINAMICO (con caja)
- cuándo: t≈32 → 35 s («Me encanta cuando alguien entiende cómo pienso.» sobre fondo azul noche con horizonte de planeta).
- apertura: las 4 primeras palabras entran por palabra con fade (≈ 6 cuadros cada una, cadencia 0,5-0,8 s); «cómo pienso.» entra al final dentro de una caja azul (#2D52E6) de esquinas redondeadas (radio ≈ 20 % del alto de la caja) con texto blanco.
- salida: corte a escena de nubes (35 s).
- tempo: frase de 8 palabras en 3 s.
- espacio: centro ≈ 52 % del alto, 50 % del ancho, ancho ≈ 75 %; 3 renglones centrados; caja de la keyword ≈ 56 % del ancho.
- tipografía: sans bold blanca ≈ 2,6 % del alto; keyword dentro de la caja ≈ 3,2 %; fondo azul marino con degradado.
- recorte: edicion/recortes/17_10_como_pienso.png · edicion/recortes/17_9_secreto.png
- por qué sirve: la keyword en caja es el único elemento con color: el ojo cae ahí.

### R8 · INSERT — mockup de tarjeta de producto con estrellas y chip «0 vistas»
- tipo: INSERT
- cuándo: t≈39 → 42 s.
- apertura: la tarjeta aparece con fade + sube ≈ 20 px (≈ 6 cuadros); estrellas amarillas aparecen en secuencia; en 41 s cae a gris con chip «0 vistas» debajo.
- salida: fade a lavanda.
- espacio: tarjeta centro ≈ 70 % del alto, 50 % del ancho, ancho ≈ 40 %.
- tipografía: UI en sans (Inter) negro/gris; chip blanco con ícono de ojo.
- recorte: edicion/recortes/17_11_producto_0vistas.png
- por qué sirve: ilustra «buen producto sin vistas» con un objeto que cualquiera reconoce.

### R9 · INSERT — mockup de línea de tiempo de edición («este video lo hizo y lo editó otra inteligencia artificial»)
- tipo: INSERT
- cuándo: t≈43 → 46 s.
- apertura: ventana de editor con pistas de colores que aparece con fade + ligero scale (≈ 95 → 100 %) en ≈ 6 cuadros; el cabezal rojo recorre la pista de izquierda a derecha (≈ 1 s); aparece una pastilla «IA editando».
- salida: fade a cielo azul (46 s).
- espacio: ventana centro ≈ 55 % del alto, ancho ≈ 70 %; titular encima (≈ 25 % del alto) en 2 renglones con cursiva en «lo editó».
- tipografía: titular Inter semibold + serif cursiva; pistas en morado/azul; texto monoespaciado chico en la barra de título.
- recorte: edicion/recortes/17_12_timeline_mockup.png
- por qué sirve: muestra «un editor» sin mostrar a nadie.

### R10 · INSERT — pila de tarjetas de «agentes» que se apilan una a una
- tipo: INSERT
- cuándo: t≈46 → 53 s («Una oficina de agentes»).
- apertura: cada tarjeta (ícono + nombre + descripción) entra con fade + sube ≈ 15 px (≈ 6 cuadros); una tarjeta nueva cada ~1 s (Analista, Guionista, Editor, Estratega); título «Una oficina de agentes» con «de agentes» en serif cursiva.
- salida: las tarjetas se desenfocan/fade en 52 s y se reemplazan por una nube de chips (53-55 s).
- espacio: pila centro ≈ 52 % del alto, ancho ≈ 80 %; título centro ≈ 14 % del alto.
- tipografía: Inter regular/semibold; tarjetas blancas con sombra suave, esquinas redondeadas (radio ≈ 14 % del alto de la tarjeta).
- recorte: edicion/recortes/17_13_oficina_agentes.png · edicion/recortes/17_14_chips_marca.png
- por qué sirve: enumera 4 funciones como una lista que crece; sirve para listas de síntomas/beneficios.

### R11 · TEXTO-DINAMICO — «IA hablando el idioma de la IA.» con chips de código
- tipo: TEXTO-DINAMICO
- cuándo: t≈56 → 58 s.
- apertura: dos chips con código monoespaciado (« { hook: 1.5s } », « { ok: ✓ } ») aparecen con pop + mascota; «IA hablando» entra con la «IA» en azul bold; «el idioma de la IA.» entra por palabra con fade.
- salida: fade a fondo lavanda.
- espacio: centro ≈ 45 % del alto, ancho ≈ 70 %.
- recorte: edicion/recortes/17_15_ia_hablando.png
- por qué sirve: la pantalla se arma como una escena (chip, mascota, titular) en 2 s.

### R12 · CARTEL — CTA «Comenta “IA” y te envío cómo.» con campo de comentario simulado
- tipo: CARTEL (CTA)
- cuándo: t≈59 → 64 s.
- apertura: «Comenta» (bold negro grande) entra con fade en 59 s; «“IA”» (azul, ≈ 8 % del alto) entra después; aparece una caja de comentario con cursor escribiendo («I» → «Añade un comentario…») y una burbuja de respuesta «Te envío cómo» con la mascota.
- salida: estático hasta el final (≈ 4 s).
- tempo: 4 estados en 4 s.
- espacio: «Comenta» centro ≈ 20 % del alto; campo de comentario ≈ 60 %; burbuja ≈ 74 %; ancho máx ≈ 80 %.
- tipografía: Inter Bold negro ≈ 4,5 %; «IA» azul ≈ 8 %; «cómo» serif cursiva gris.
- recorte: edicion/recortes/17_16_cta_comenta.png
- por qué sirve: el CTA de «comentá una palabra» se muestra simulado: el espectador ve el gesto exacto.

## Lo más robable
- Revelado por palabra con fade + blur→nítido en 4-6 cuadros y acento en serif cursiva: sirve para el título del hook sin pop.
- Contador numérico con anillo que dibuja a 12 h (2 s) y dígitos que pasan de «1» a «1,5»: ideal para «en X segundos» o «Ves cada día…» en Mentra.
- Línea activa con flecha + historial difuminado hacia arriba (R4): formato de lectura progresiva para listas de síntomas.
