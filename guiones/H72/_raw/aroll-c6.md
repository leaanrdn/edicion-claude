# H72 c6 (ref PR11) — a-roll y edición

PLANO FUERA: PR11 planos 1, 2, 3, 5, 6, 8, 9, 11, 13, 14, 15 — es nuestro a-roll (la médica habla en cuadro frente a la pizarra; el análisis marca 5 y 15 como «broll persona» pero se ven con ella hablando junto a la pizarra). Con entrada de b-roll: 4, 7, 10, 12 (`broll-c6.json`).

## Persona que habla (todos los planos)
- Mujer ~48 años (ref: 35-50; Gonza «unos cincuenta»; nuestro texto no dice edad y no hay «Para Mentra»). Pelo castaño oscuro en carré a la altura de la barbilla (en la ref, oscuro, sin canas: va castaño caoba teñido), sin lentes, aros de perla chicos. Guardapolvo blanco, estetoscopio al cuello, remera blanca debajo, birome azul y roja en el bolsillo.
- Lugar: sala clara de paredes blancas, sólo la pizarra blanca con marco gris a su lado. De pie, plano medio (cabeza a cintura), 3/4 con la pizarra a su izquierda de cuadro, mira a cámara; filmado por otro (cámara fija a la altura de la cara, no selfie). Ánimo didáctico, cercano, sonriente. Luz natural de día. No cambia de lugar ni de ropa; cambia el estado de la pizarra y el gesto.
- Manos: marcador rojo en la mano en casi todos los planos de la ref (señala la pizarra, gesticula con la otra). No hay producto en su mano: sin OBJETO EN MANO.
- Distinta de la Dra. Carolina de c5 (36, cola de caballo, sentada en consultorio con mate, remera azul): esta es de 48, de pie, carré, remera blanca, pizarra.

## Cómo se produce la pizarra (decisión)
La ref NO dibuja en vivo: cada plano es una toma de la médica frente a una pizarra YA dibujada (marcador en la mano, señalando; los estados cambian por corte seco: PANZA/KILOS → 3 MESES → MES 1 → ENERGÍA/MES 2 → MES 2 → MES 3 → DESPUÉS DE 3 MESES → oferta). Se copia así: UNA madre (A1, el hook) y 6 derivadas «Sobre A1», cada una con un estado distinto de la pizarra. Texto y dibujo van EN el prompt de imagen. Cada imagen se anima con Veo (médica hablando, `Handheld shot.`, pizarra quieta) o foto con zoom en edición; lo decide el editor. Cambio de estado = corte seco.
Reparto (función → función; la ref tiene 8 estados, nuestro guión 7): P1 (problema) → A1 · P2 («3 meses, mes 1, mes 2, mes 3, ¿y después?») → A2 · P3-P5 (arranque del mes 1) → A3 ACOSTUMBRATE + A4 MES 1 · P9 (mes 3) → A5 · P11-P14 (cierre, qué pasa después) → A6 prueba social · P15 (oferta dibujada) → A7. Los estados MES 2 de la ref no existen en nuestro guión (el cliente sólo da mes 1 y mes 3).

## PROMPTS AVATAR (7 imágenes de a-roll)
AVATAR Dra. Mercedes A1 · [HOOK 1/2]: genero FEMALE · edad 48 · prompt: ugc, iphone shot. Médica argentina 48 años, castaño caoba en carré, guardapolvo y estetoscopio, de pie junto a pizarra blanca, mira a cámara, plano medio, sonriente, marcador rojo en la mano. Pizarra a mano: oreja con ondas, ZUMBIDO EN EL OÍDO en óvalo rojo, flecha verde a 3 MESES. TEXTO SIEMPRE EN ESPAÑOL.
AVATAR Dra. Mercedes A2 (derivada de A1) · [HOOK 2/2]: genero FEMALE · edad 48 · prompt: Sobre «AVATAR Dra. Mercedes A1»: pizarra con 3 MESES en óvalo rojo, flecha a MES 1 → MES 3 y debajo ¿Y DESPUÉS? subrayado en rojo; médica de pie, mira a cámara, plano medio, una mano abierta gesticulando. TEXTO SIEMPRE EN ESPAÑOL.
AVATAR Dra. Mercedes A3 (derivada de A1) · [PRODUCTO 1/2] y el comienzo de [PRODUCTO 2/2] hasta «te lo va bajando de a poco»: genero FEMALE · edad 48 · prompt: Sobre «AVATAR Dra. Mercedes A1»: pizarra con ACOSTUMBRATE tachado con una X roja y al lado un frasco de gotero dibujado con tilde verde; médica de pie, mira a cámara, plano medio, marcador señalando la pizarra. TEXTO SIEMPRE EN ESPAÑOL.
AVATAR Dra. Mercedes A4 (derivada de A1) · desde «Ahora vamos con lo que vas a ir notando» de [PRODUCTO 2/2] y «Al mes…» de [PRODUCTO + PRUEBA SOCIAL]: genero FEMALE · edad 48 · prompt: Sobre «AVATAR Dra. Mercedes A1»: pizarra con MES 1 en óvalo rojo, flecha a DORMÍS MEJOR con una persona durmiendo dibujada y AFLOJA con una oreja de ondas chicas en trazo verde; médica de pie, mira a cámara, marcador en mano. TEXTO SIEMPRE EN ESPAÑOL.
AVATAR Dra. Mercedes A5 (derivada de A1) · «Y a los tres meses…» de [PRODUCTO + PRUEBA SOCIAL]: genero FEMALE · edad 48 · prompt: Sobre «AVATAR Dra. Mercedes A1»: pizarra con MES 3 en óvalo rojo, flecha a MUCHO MENOS con una oreja de una sola onda chica y tilde verde; médica de pie, mira a cámara, sonriente, marcador tocando la pizarra. TEXTO SIEMPRE EN ESPAÑOL.
AVATAR Dra. Mercedes A6 (derivada de A1) · «Y esto no lo digo solo yo» de [PRODUCTO + PRUEBA SOCIAL] y «Ya lo usan más de cinco mil personas…» de [PRUEBA SOCIAL + OFERTA]: genero FEMALE · edad 48 · prompt: Sobre «AVATAR Dra. Mercedes A1»: pizarra con +5.000 en Argentina en óvalo rojo y el mapa de Argentina dibujado con tilde verde; médica de pie, mira a cámara, plano medio, marcador señalando el mapa. TEXTO SIEMPRE EN ESPAÑOL.
AVATAR Dra. Mercedes A7 (derivada de A1) · desde «Hoy está el tres por dos…» de [PRUEBA SOCIAL + OFERTA] hasta el final de [OFERTA 2/2]: genero FEMALE · edad 48 · prompt: Sobre «AVATAR Dra. Mercedes A1»: pizarra con 3x2 en óvalo rojo, camión ENVÍO GRATIS con tilde verde, 3 CUOTAS SIN INTERÉS con tarjeta y 60 DÍAS DE GARANTÍA con escudo, flecha roja a TIENDA; médica de pie, mira a cámara, marcador en mano. TEXTO SIEMPRE EN ESPAÑOL.

## Edición de la ref
- Carteles de la ref (caja blanca, texto negro): «1 CÁPSULA DÍA» (51,8-56,2), «DESPUÉS DE MESES» y «BUENOS HÁBITOS» (57,8-64,8). NO se replican: son del contenido de su producto (cápsula diaria, hábitos) y nuestro guión no lo dice. Hook de la ref: sin cartel (el texto está en la pizarra). El titular del cliente «ZUMBIDO EN EL OÍDO → 3 MESES → MES 1 → MES 3 → ¿Y DESPUÉS?» va como pizarra (dentro de A1/A2), no como cartel.
- Subtítulos de la ref: blancos chicos sin caja en el centro (y≈0,54); vale el estándar de la casa. Transiciones: cortes secos. Música: sí, de fondo (la ref la tiene). Endcard: no hay; cierra en a-roll (P15).

CHOQUES:
- Pizarra: ref y cliente = pizarra ya dibujada, no se dibuja en vivo; el texto/dibujo va en el prompt (declarado, como H71 c7), por eso A1-A7 no terminan en «no text.» y superan 40 palabras.
- Casting: ref mujer 35-50, pelo oscuro; elegí 48 con castaño caoba (nunca canas); nuestro texto no da edad, sin «Para Mentra».
- Planos 5 y 15 del análisis figuran como b-roll «persona»; se ven como a-roll (habla junto a la pizarra): sin entrada de b-roll. P15 en la ref está de perfil mirando la pizarra; A7 va a cámara (la voz cierra con «tocá el link»).
- El cliente pide b-roll «señora despertándose tranquila» (cara, cama); la ref en ese tramo (P7) es sólo manos en la cintura: manda el cliente en el sujeto, se conserva el plano corto (~2 s, full).
- Ref de 73 s con estados MES 1 / MES 2 / MES 3 y bloque «después»; nuestro guión sólo MES 1 y MES 3, sin «dos caminos»: se omiten MES 2, P11-P14 y sus carteles.
- Dibujos literales (oreja, persona durmiendo, mapa, frasco, camión): sin analogías; la balanza/panza/café de la ref no tienen equivalente.
- La pieza mezcla ACTING (P07) + PRODUCT (P12) + 3D DIGITAL, como la ref (persona, manos y 3D); no hay SELFIE.
- Ningún 3D sublingual: no hay pipeta en boca en la ref ni en nuestro guión (4 b-roll, copia de la ref).
