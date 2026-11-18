# H71 c7 (ref S23) — a-roll y edición

PLANO FUERA: S23 planos 1-12 — es nuestro a-roll (el médico habla en cuadro en los 12; la pizarra cambia detrás). Pieza a-roll, sin b-roll: `broll-c7.json` = lista vacía. El plano 5 (el análisis lo da como split_v «ilustración 2D») es en realidad el médico frente a la pizarra con el dibujo sano/agrandada: también a-roll.

## Persona que habla (todos los planos)
- Hombre ~60 años en la ref (análisis 50-65), calvo arriba, pelo y barba corta canos, lentes de marco fino. Camisa verde azulada de cuadritos, pantalón gris oscuro, cinturón negro. Sin guardapolvo.
- Lugar: estudio-consultorio, biblioteca llena de libros y una planta colgante, mesa de madera con taza y cuadernos y un marcador negro.
- De pie, plano medio-largo (cabeza a muslos), al lado de una pizarra blanca con marco negro; en P1 de perfil mirando la pizarra, desde P2 de frente o 3/4 a cámara. Foto fija con zoom lento (medio = foto), no filmado en vivo.
- Gesticula con las manos abiertas; marcador en la mano en P2, P5-P10, P12. Ánimo serio, didáctico. Luz de día suave (P3 más cálida). Cambia de encuadre y de lado de la pizarra entre planos, no de ropa ni de lugar.
- En la mano: marcador (no hay producto). Nuestro guión no muestra el frasco: no hay OBJETO EN MANO.

## Cómo se produce la pizarra (decisión)
La ref NO dibuja en vivo: cada plano es una foto del médico frente a una pizarra YA dibujada (5 estados = 5 imágenes). Se copia así: UNA madre (A1, el hook) y 4 derivadas «Sobre A1» que sólo cambian lo dibujado. El texto y el dibujo van EN el prompt de imagen (son parte de la escena). La placa amarilla de arriba es cartel de edición. Cada imagen se anima con Veo (médico hablando, `Handheld shot.`, pizarra quieta) o se usa como foto con zoom en edición, como la ref; lo decide el editor. Cambio de estado = corte seco entre imágenes.
Reparto (función → función): P1 pizarra del hook (objetivo equivocado) → A1; P2-P4 explican el problema → A2; P5-P8 solución/comparación → A3; P9-P10 ingredientes y semanas → A4; P11-P12 garantía y frase tachada con reemplazo → A5.

## PROMPTS AVATAR (5 imágenes de a-roll)
AVATAR Dr. Horacio A1 · bloque [HOOK]: genero MALE · edad 61 · prompt: ugc, iphone shot. Médico argentino 61 años, pelo castaño teñido, lentes, camisa verde, de pie junto a una pizarra blanca en consultorio, mira a cámara, plano medio, manos al frente. Dibujo a mano: «OBJETIVO EQUIVOCADO», flecha a «TAPAR», X roja.
AVATAR Dr. Horacio A2 (derivada de A1) · [DOLOR 1/2] y [DOLOR 2/2]: genero MALE · edad 61 · prompt: Sobre «AVATAR Dr. Horacio A1»: pizarra con dibujo a mano de un celular con grillos sobre una onda de pitido en rojo que sigue igual; médico de pie, mira a cámara, plano medio, manos al frente.
AVATAR Dr. Horacio A3 (derivada de A1) · [PRODUCTO 1/3] y [PRODUCTO 2/3]: genero MALE · edad 61 · prompt: Sobre «AVATAR Dr. Horacio A1»: pizarra con dibujo a mano de un oído con sus vasos y una flecha verde «MÁS SANGRE»; médico de pie, mira a cámara, plano medio, manos al frente.
AVATAR Dr. Horacio A4 (derivada de A1) · [PRODUCTO 3/3] y la 1.ª frase de [PRODUCTO + OFERTA] («Y al mes…»): genero MALE · edad 61 · prompt: Sobre «AVATAR Dr. Horacio A1»: pizarra con dibujo a mano «2 SEMANAS · 1 MES» con trazos verdes; médico de pie, mira a cámara, plano medio, manos al frente.
AVATAR Dr. Horacio A5 (derivada de A1) · desde «Si no hacés nada…» de [PRODUCTO + OFERTA] y todo [OFERTA]: genero MALE · edad 61 · prompt: Sobre «AVATAR Dr. Horacio A1»: pizarra con dibujo a mano «ACOSTUMBRARTE» tachado en rojo y debajo «BAJARLO» con tilde verde; médico de pie, mira a cámara, plano medio, manos al frente.

## Edición de la ref
- Placa amarilla (ref 0-6,2 s): caja amarilla redondeada, texto negro en negrita, 2 renglones centrados → «Un otorrino explica qué está haciendo que tu zumbido en el oído suene más fuerte» (TEXTO HOOK del cliente, verbatim), sólo en [HOOK]. Posición: arriba (cliente).
- Subtítulos de la ref: blancos, serif con contorno, centrados y≈0,50 (Gonza: «blancos con serif, centrados»). Vale el estándar de la casa; lo decide el coordinador.
- Transiciones: cortes secos entre estados de pizarra. Música: ninguna. Endcard: no hay (cierra en a-roll P12).

CHOQUES:
- Casting: la ref es un hombre calvo con barba y pelo CANOS. Regla (y orden del coordinador): nunca canas → castaño teñido. Edad 61 (coordinador: c1 ya es un médico de 58 y c2 se llama Ramiro; la ref ronda los 60) (nuestro texto no dice edad; Gonza no pone «Para Mentra»; la ref 50-65).
- Prompt de pizarra: la regla general dice que ningún prompt lleva texto; acá el texto/dibujo de la pizarra va en el prompt por pedido expreso (es parte de la escena) y por eso no termina en «no text.». Sólo la placa va en edición.
- Placa del hook: ref a y≈0,58 (sobre el pecho), Gonza «arriba»: manda el cliente. Son ~80 caracteres: excede el tope de cartel (≤22 en oración, ≤3 renglones); texto verbatim en 2-3 renglones, lo resuelve el coordinador.
- Ref de 12 planos (~11 s c/u) contra nuestra pieza de ~60 s: 5 estados (los de Gonza) en vez de 12; P11 (garantía «90 DÍAS») no tiene pizarra propia: nuestro cierre es ACOSTUMBRARTE→BAJARLO (cliente).
- Derivadas con pose/mirada/encuadre/manos repetidos y acento de color (pedido del gate de pizarras), aunque la regla de derivadas sólo permite lo agregado.
- P1 de la ref es de perfil mirando la pizarra; A1 va de frente a cámara (la voz abre a cámara). En edición, zoom lento sobre la pizarra.
- Dibujos literales (celular, onda de pitido, oído con vasos): sin analogías.
