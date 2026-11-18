# MENTRA — H70 · réplicas de Lean · doc de producción

Las **7 piezas** de H70: réplicas de los winners de «Videos de Lean» (Gonza, P01 · P03 · S01 · S03 · S05 · S07 · S09), de OTRAS marcas, con el **texto del cliente verbatim**.

> Gemelo del PDF `MENTRA-H70-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — De cada referencia: el orden de los planos, su estilo (selfie, pizarra, animación 3D, médica a cámara, hombre con lista), encuadre, subtítulo, cortes y música. El CONTENIDO de cada plano es lo que dice nuestro guión ahí; su producto pasa a **frasco de gotero Mentra**.

**Voz** — c1 (mujer 58, auto), c3 (hombre 64, terraza), c6 (médica 48) y c7 (hombre 58) HABLAN a cámara. c4 son **tres voces**: el Frasco habla en cuadro (MALE 40); Ventilador (MALE 35) y Ginkgo (FEMALE 45) son voz sobre su plano animado. c2 (pizarra) y c5 (animación con narradora): **voz en off**, una lectura de ElevenLabs sobre el b-roll.

**Carteles y rótulos** — Ningún prompt de b-roll pide texto: carteles, números y lettering de pizarra se ponen en edición (c2 etiqueta roja y rótulos de marcador · c4 cartel naranja del hook y barra «2 semanas · 1 mes · 3 meses» · c6 cartel rojo del hook · c7 números «1», «2», «3»).

**Cuánto se genera** — c1 y c3: 7 bloques de a-roll cada una, 0 b-roll · c2: 19 clips de pizarra · c4: 7 bloques + 12 b-roll · c5: 18 clips · c6: 8 bloques + 24 b-roll · c7: 7 bloques + 21 b-roll (la endcard se recicla).

## LAS 7 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| H70 · c1 | P01 | UGC selfie en el auto | 7 bloques + 0 clips |
| H70 · c2 | P03 | Pizarra dibujada (whiteboard) | 0 bloques + 19 clips |
| H70 · c3 | S01 | Selfie a cámara al aire libre | 7 bloques + 0 clips |
| H70 · c4 | S03 | Animación 3D estilo Pixar | 7 bloques + 12 clips |
| H70 · c5 | S05 | Animación 3D con narradora | 0 bloques + 18 clips |
| H70 · c6 | S07 | Médica a cámara + 3D | 8 bloques + 24 clips |
| H70 · c7 | S09 | Hombre a cámara con lista | 7 bloques + 22 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## H70 · c1 · 1 · de P01 — Testimonio a cámara en el auto · NIVEL PROBLEMA (UGC selfie en el auto)

Referencia **P01** · Problema. · **7 CLIPS**

7 bloques de unos 8,5 s · 1 madres y 0 derivadas · referencia P01, nivel problema

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/P01.jpg`_ — P01 @ 24,6 s · persona habla a cámara · sentado · frente · mira a cámara · mujer (plano 1, 0,0-49,3 s): es nuestro a-roll.

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,7 s | Gente, por fin le gané a mi zumbido en el oído después de doce años de pitido, zumbido y silbido sin parar. En serio, es mucho más fácil de lo que pensás. | Autoselfie (madre 1) |
| 2 | Dolor · 8,4 s | Yo apagaba la luz y era lo único que se escuchaba. Ponía grillos de YouTube en el celular para poder dormirme. | Autoselfie (madre 1) |
| 3 | Dolor + semilla de consecuencia · 8,6 s | Y todos me decían que me tenía que acostumbrar. Y casi me resigno, eh. Pensé que iba a vivir con esto toda la vida. | Autoselfie (madre 1) |
| 4 | Prueba social 1/2 · 8,5 s | Ya sé que no me creés, yo tampoco me lo creía. Pero resulta que el zumbido en el oído se puede revertir, no te tenés que acostumbrar. | Autoselfie (madre 1) |
| 5 | Prueba social 2/2 · 8,4 s | Mi prima me pasó Mentra, y después me enteré de que más de cinco mil personas en Argentina ya lo usan para bajarlo. | Autoselfie (madre 1) |
| 6 | Prueba social + oferta · 8,5 s | Y anoche, por primera vez en años, me dormí sin los grillos. Mirá, si seguís igual, esta noche vas a volver a poner los grillos para no escucharlo. | Autoselfie (madre 1) |
| 7 | Oferta · 8,6 s | Así que tocá el link de acá abajo y después contame cómo te fue. | Autoselfie (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Autoselfie (Nanobanana)

```
ugc, iphone selfie shot. Mujer argentina 58 años sentada en un auto estacionado en una cochera techada, pelo castaño oscuro a media melena, buzo verde grisáceo; selfie, mira a cámara, sonriente y entusiasmada. no text.
```

#### Bloque 1 · Hook · 8,7 s (Veo 3.1)

```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "Gente, por fin le gané a mi zumbido en el oído después de doce años de pitido, zumbido y silbido sin parar. En serio, es mucho más fácil de lo que pensás." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 2 · Dolor · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica._

```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "Yo apagaba la luz y era lo único que se escuchaba. Ponía grillos de YouTube en el celular para poder dormirme. Es algo que casi nadie te explica." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 3 · Dolor + semilla de consecuencia · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo._

```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "Y todos me decían que me tenía que acostumbrar. Y casi me resigno, eh. Pensé que iba a vivir con esto toda la vida. Esto lo tendría que saber todo el mundo." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 4 · Prueba social 1/2 · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Es así, de verdad._

```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "Ya sé que no me creés, yo tampoco me lo creía. Pero resulta que el zumbido en el oído se puede revertir, no te tenés que acostumbrar. Es así, de verdad." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 5 · Prueba social 2/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es más común de lo que parece._

```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "Mi prima me pasó Mentra, y después me enteré de que más de cinco mil personas en Argentina ya lo usan para bajarlo. Es más común de lo que parece." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Prueba social + oferta · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Así es._

```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "Y anoche, por primera vez en años, me dormí sin los grillos. Mirá, si seguís igual, esta noche vas a volver a poner los grillos para no escucharlo. Así es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 7 · Oferta · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. Posta._

```
[UGC SELFIE SHOT, FEMALE, 58, ARGENTINIAN.] Audioline: "Así que tocá el link de acá abajo y después contame cómo te fue. Es una de esas cosas que conviene saber. Y te lo digo con conocimiento de causa. Posta." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

---

## H70 · c2 · 2 · de P03 — Cinco efectos dibujados en pizarra · NIVEL PROBLEMA (Pizarra dibujada (whiteboard))

Referencia **P03** · Problema. · **19 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/P03.jpg`_ — P03 @ 0,5 s · close-up manos de persona sosteniendo un círculo con bolígrafo blanco sobre superficie blanca, fondo blanco (plano 1 de 31).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/P03-P03-MUNECO-OREJA.jpg`_ — **B-ROLL 2** · muñequito de palitos con rayitas en la oreja · P03 @ 5,45 s (1,4-9,5 s)

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 185 palabras · ≈ 58-71 s · termina en «Así que tocá el link de acá abajo y fijate cómo lo hicieron.»

```
El zumbido en el oído te hace cinco cosas sin que lo sepas, dormir mal, saltar por cualquier cosa, perder el hilo de las charlas, todo tiene que ver con esto.

Te cuento qué está pasando adentro. El primero es que te despierta de madrugada. El segundo es que saltás por cualquier cosa.

El tercero es que en la mesa perdés el hilo de la charla. El cuarto es que no podés estar sin la tele prendida.

Y el quinto, que es el peor, es que te dijeron tantas veces que te acostumbres que casi te resignaste. Y ojo, que una cosa trae la otra.

Dormís mal, al otro día estás más nervioso, y así lo escuchás todavía más fuerte. Pero la buena noticia es que el zumbido en el oído se puede revertir.

Y ya hay más de cinco mil personas en Argentina que usan Mentra para bajarlo. Si no hacés nada, esta noche va a ser una más con ese pitido en el oído.

Pero no te tenés que acostumbrar. Así que tocá el link de acá abajo y fijate cómo lo hicieron.
```

**Al bajar el audio:** tiene que durar ≈ 58-71 s y terminar en «Así que tocá el link de acá abajo y fijate cómo lo hicieron.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 19

**B-ROLL 1 · mano empieza el muñequito en la pizarra · HOOK · ■ MISMO ESPACIO: vuelve en B-ROLL 2, B-ROLL 3, B-ROLL 4, B-ROLL 5, B-ROLL 6, B-ROLL 7, B-ROLL 8, B-ROLL 9, B-ROLL 10, B-ROLL 11, B-ROLL 12, B-ROLL 13, B-ROLL 14, B-ROLL 17**

Nanobanana:
```
Dibujo en pizarra blanca vacía, mano con marcador negro arriba al centro, a punto de dibujar la cabeza de un muñequito de palitos; plano cenital, nadie en cuadro; trazo rojo. no text.
```
Veo:
```
Macro static shot. The hand draws a small circle for a stick figure's head, then starts the body line. No dialogue.
```

**B-ROLL 2 · muñequito de palitos con rayitas en la oreja · HOOK · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca: muñequito de palitos de cuerpo entero con la cabeza redonda; mano con marcador negro junto a su oreja, a punto de dibujar rayitas; plano cenital, nadie en cuadro; rayitas en rojo. no text.
```
Veo:
```
Macro static shot. The hand draws short zigzag lines beside the stick figure's ear, then a few more around the head. No dialogue.
```

**B-ROLL 3 · el muñequito con rayitas y la mano a punto de escribir el cinco · HOOK · ■ DERIVADA de B-ROLL 2 · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Sobre «B-ROLL 2»: las rayitas de zumbido ya dibujadas junto a la oreja y la mano con el marcador arriba a la izquierda del muñequito, lista para escribir un número.
```
Veo:
```
Macro static shot. The hand draws a large number five at the top left, then four short arrows pointing at the stick figure. No dialogue.
```

**B-ROLL 4 · óvalo del efecto 1 y el muñequito despierto en la cama con la luna · HOOK + DOLOR · El primero es que **te despierta de madrugada**. · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca, arriba un óvalo grande vacío; la mano con marcador negro empieza abajo el marco de una cama, sin muñequito aún; plano cenital, nadie en cuadro; trazo rojo. no text.
```
Veo:
```
Macro static shot. The hand draws a bed, a stick figure lying awake with wide eyes under the blanket, and a crescent moon with stars. No dialogue.
```

**B-ROLL 5 · óvalo del efecto 2 y la carita enojada del muñequito · HOOK + DOLOR · El segundo es que **saltás por cualquier cosa**. · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca, la mano con marcador negro escribe arriba un óvalo grande vacío; abajo, nada aún, el marcador listo para un muñequito de palitos; plano cenital, nadie en cuadro; trazo rojo. no text.
```
Veo:
```
Macro static shot. The hand draws a stick figure with an angry face, fists up, and small zigzag lines above its head. No dialogue.
```

**B-ROLL 6 · óvalo del efecto 3 y la mesa con gente · DOLOR · El tercero es que **en la mesa perdés el hilo de la charla**. · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca, óvalo grande vacío arriba; la mano con marcador negro dibuja abajo el borde de una mesa redonda, sin personas aún; plano cenital, nadie en cuadro; trazo rojo. no text.
```
Veo:
```
Macro static shot. The hand draws three stick figures around the round table, one of them with its head turned away. No dialogue.
```

**B-ROLL 7 · globos de charla vacíos y el muñequito que no sigue · DOLOR · ■ DERIVADA de B-ROLL 6 · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Sobre «B-ROLL 6»: la mesa con los tres muñequitos ya dibujada y la mano con el marcador arriba de ellos, a punto de dibujar globos de diálogo.
```
Veo:
```
Macro static shot. The hand draws speech bubbles above two figures and a small zigzag line beside the third one's ear. No dialogue.
```

**B-ROLL 8 · óvalo del efecto 4 y el muñequito frente a la tele · DOLOR · El cuarto es que **no podés estar sin la tele prendida**. · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca, óvalo grande vacío arriba; la mano con marcador negro dibuja el marco de una televisión en el centro, pantalla vacía; plano cenital, nadie en cuadro; trazo rojo. no text.
```
Veo:
```
Macro static shot. The hand draws the TV screen with small sound waves, then a stick figure sitting in front of it. No dialogue.
```

**B-ROLL 9 · muñequito de palitos de perfil con la cabeza gacha · DOLOR + SEMILLA DE CONSECUENCIA · Y el quinto, que es el peor, es que te dijeron tantas veces que te acostumbres que **casi te resignaste**. · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca, la mano con marcador negro dibuja la cabeza de un muñequito de palitos de perfil, sentado, hombros apenas esbozados; plano cenital, nadie en cuadro; trazo rojo. no text.
```
Veo:
```
Macro static shot. The hand finishes the stick figure with drooping shoulders and bowed head, then adds a flat mouth. No dialogue.
```

**B-ROLL 10 · óvalo del efecto 5 y la carita resignada · DOLOR + SEMILLA DE CONSECUENCIA · Y **el quinto, que es el peor**, es que te dijeron tantas veces que te acostumbres que casi te resignaste. · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca, la mano con marcador negro dibuja arriba un óvalo grande vacío; abajo, un círculo vacío grande para una cara; plano cenital, nadie en cuadro; trazo rojo. no text.
```
Veo:
```
Macro static shot. The hand draws a resigned face with half-closed eyes and a flat mouth, then a small speech bubble beside it. No dialogue.
```

**B-ROLL 11 · la mano empieza una luna creciente y una flecha · DOLOR + SEMILLA DE CONSECUENCIA · Y ojo, que **una cosa trae la otra**. · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca vacía, la mano con marcador negro empieza a trazar arriba al centro el arco de una luna creciente; plano cenital, nadie en cuadro; trazo rojo. no text.
```
Veo:
```
Macro static shot. The hand draws a crescent moon, then a curved arrow starting below it. No dialogue.
```

**B-ROLL 12 · flechas en círculo entre la luna, la carita enojada y la oreja · SEMILLA DE CONSECUENCIA + PRUEBA SOCIAL · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca: luna creciente arriba y carita enojada abajo a la derecha, dentro de un círculo de flecha a medio trazar; la mano con marcador sigue el arco; plano cenital, nadie en cuadro; trazo rojo. no text.
```
Veo:
```
Macro static shot. The hand closes the circular arrow and draws a small ear with zigzag lines at the bottom left. No dialogue.
```

**B-ROLL 13 · los cinco íconos en fila · SEMILLA DE CONSECUENCIA + PRUEBA SOCIAL · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca: fila de cuadrados a marcador negro, el primero con una cama y la luna, los otros vacíos; la mano con marcador sobre el segundo; plano cenital, nadie en cuadro; trazo rojo. no text.
```
Veo:
```
Macro static shot. The hand fills the empty squares one by one with a face, a table, a TV and a resigned face. No dialogue.
```

**B-ROLL 14 · líneas desde los íconos hasta la oreja con zumbido · SEMILLA DE CONSECUENCIA + PRUEBA SOCIAL · ■ DERIVADA de B-ROLL 13 · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Sobre «B-ROLL 13»: la fila de cinco íconos completa y la mano con marcador debajo, a punto de trazar líneas hacia abajo que se juntan en el centro.
```
Veo:
```
Macro static shot. The hand draws five lines from the icons converging on a drawn ear with zigzag lines. No dialogue.
```

**B-ROLL 15 · el frasco Mentra sobre la pizarra con una flecha desde la oreja · PRUEBA SOCIAL + OFERTA · Y ya hay más de cinco mil personas en Argentina que usan **Mentra para bajarlo**. · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO: vuelve en B-ROLL 16, B-ROLL 18, B-ROLL 19**

Nanobanana:
```
Dibujo en pizarra blanca: el frasco de gotero Mentra en el centro; a la izquierda una oreja con flecha a medio trazar hacia el frasco, la mano con marcador; plano cenital, nadie en cuadro; flecha verde.
```
Veo:
```
Macro static shot. The hand finishes the arrow from the drawn ear to the dropper bottle. No dialogue.
```

**B-ROLL 16 · muñequitos sonrientes alrededor del frasco Mentra · PRUEBA SOCIAL + OFERTA · Y ya hay **más de cinco mil personas en Argentina** que usan Mentra para bajarlo. · ■ DERIVADA de B-ROLL 15 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 15**

Nanobanana:
```
Sobre «B-ROLL 15»: tres muñequitos de palitos sonrientes dibujados alrededor del frasco, el tercero a medio trazar, y la mano con el marcador a su lado.
```
Veo:
```
Macro static shot. The hand finishes the third smiling stick figure beside the dropper bottle. No dialogue.
```

**B-ROLL 17 · lista de cinco tildes dibujada · PRUEBA SOCIAL + OFERTA · ■ MISMO ESPACIO que B-ROLL 1**

Nanobanana:
```
Dibujo en pizarra blanca: columna de cinco casillas a marcador negro, las cuatro de arriba con tilde y la quinta vacía; la mano con marcador sobre la quinta; plano cenital, nadie en cuadro; tildes verdes. no text.
```
Veo:
```
Macro static shot. The hand draws a check mark in the fifth box, completing the list of five. No dialogue.
```

**B-ROLL 18 · muñequito sonriente de pie junto al frasco Mentra · OFERTA · Pero **no te tenés que acostumbrar**. · ■ DERIVADA de B-ROLL 15 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 15**

Nanobanana:
```
Sobre «B-ROLL 15»: un muñequito de palitos de pie, a medio dibujar, a la izquierda del frasco, sin la flecha ni la oreja; la mano con el marcador junto a su cabeza.
```
Veo:
```
Macro static shot. The hand draws a smiling face and open arms on the stick figure beside the dropper bottle. No dialogue.
```

**B-ROLL 19 · flecha grande hacia abajo junto al frasco Mentra · OFERTA · Así que **tocá el link de acá abajo** y fijate cómo lo hicieron. · ■ DERIVADA de B-ROLL 15 · ■ PRODUCTO MENTRA · ■ MISMO ESPACIO que B-ROLL 15**

Nanobanana:
```
Sobre «B-ROLL 15»: debajo del frasco una flecha grande hacia abajo a medio trazar, sin la oreja ni la flecha anterior, y la mano con el marcador en la punta.
```
Veo:
```
Macro static shot. The hand finishes the large downward arrow and draws a small storefront icon beside it. No dialogue.
```

---

## H70 · c3 · 3 · de S01 — Selfie de revancha en terraza · NIVEL SOLUCIÓN (Selfie a cámara al aire libre)

Referencia **S01** · Solución. · **7 CLIPS**

7 bloques de unos 8,4 s · 1 madres y 0 derivadas · referencia S01, nivel solución

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S01.jpg`_ — S01 @ 43,4 s · persona habla a cámara · de pie · frente · mira a cámara · hombre (plano 1, 0,0-86,7 s): es nuestro a-roll.

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | Los médicos se me rieron en la cara cuando les dije que el zumbido en el oído se podía revertir. | Terrazaselfie (madre 1) |
| 2 | Hook + dolor · 8,4 s | Pero cuando Mentra me devolvió el silencio total, se quedaron callados. Me despertaba y el pitido ya estaba ahí. | Terrazaselfie (madre 1) |
| 3 | Dolor · 8,6 s | Y todos me decían que me tenía que acostumbrar. Probé con ruido blanco, con la radio y hasta con pastillas, pero todo eso te lo tapa un rato y nada más. | Terrazaselfie (madre 1) |
| 4 | Producto 1/2 · 8,4 s | Y resulta que el zumbido en el oído se puede revertir, no te tenés que acostumbrar. A mí lo que me sirvió es Mentra. | Terrazaselfie (madre 1) |
| 5 | Producto 2/2 · 8,4 s | Tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así ese ruido molesto se va bajando. A las dos semanas ya dormía mucho mejor. | Terrazaselfie (madre 1) |
| 6 | Producto + oferta · 8,4 s | Al mes el zumbido me había aflojado muchísimo. Así que si seguís igual, esta noche te vas a acostar otra vez con el mismo pitido. | Terrazaselfie (madre 1) |
| 7 | Oferta · 8,5 s | Tocá el link de acá abajo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. | Terrazaselfie (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Terrazaselfie (Nanobanana)

```
ugc, iphone selfie shot. Hombre argentino 64 años, pelo castaño corto, barba corta, camisa azul, de pie en la terraza de su casa con plantas y baranda; selfie, de frente, mira a cámara, sonriente y seguro. no text.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Te juro._

```
[UGC SELFIE SHOT, MALE, 64, ARGENTINIAN.] Audioline: "Los médicos se me rieron en la cara cuando les dije que el zumbido en el oído se podía revertir. Esto lo tendría que saber todo el mundo. Te juro." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 2 · Hook + dolor · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Lo repito porque importa mucho._

```
[UGC SELFIE SHOT, MALE, 64, ARGENTINIAN.] Audioline: "Pero cuando Mentra me devolvió el silencio total, se quedaron callados. Me despertaba y el pitido ya estaba ahí. Lo repito porque importa mucho." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 3 · Dolor · 8,6 s (Veo 3.1)

```
[UGC SELFIE SHOT, MALE, 64, ARGENTINIAN.] Audioline: "Y todos me decían que me tenía que acostumbrar. Probé con ruido blanco, con la radio y hasta con pastillas, pero todo eso te lo tapa un rato y nada más." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 4 · Producto 1/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Eso es lo que quiero que entiendas._

```
[UGC SELFIE SHOT, MALE, 64, ARGENTINIAN.] Audioline: "Y resulta que el zumbido en el oído se puede revertir, no te tenés que acostumbrar. A mí lo que me sirvió es Mentra. Eso es lo que quiero que entiendas." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 5 · Producto 2/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es real._

```
[UGC SELFIE SHOT, MALE, 64, ARGENTINIAN.] Audioline: "Tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así ese ruido molesto se va bajando. A las dos semanas ya dormía mucho mejor. Es real." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Producto + oferta · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Te lo digo en serio._

```
[UGC SELFIE SHOT, MALE, 64, ARGENTINIAN.] Audioline: "Al mes el zumbido me había aflojado muchísimo. Así que si seguís igual, esta noche te vas a acostar otra vez con el mismo pitido. Te lo digo en serio." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

#### Bloque 7 · Oferta · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Es una de esas cosas que conviene saber. Así es._

```
[UGC SELFIE SHOT, MALE, 64, ARGENTINIAN.] Audioline: "Tocá el link de acá abajo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. Es una de esas cosas que conviene saber. Así es." Expresiones: tono tranquilo. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. siempre handheld camera. audio sin microfono, voz no aislada.
```

---

## H70 · c4 · 4 · de S03 — Personajes animados que se presentan · NIVEL SOLUCIÓN (Animación 3D estilo Pixar)

Referencia **S03** · Solución. · **7 CLIPS**

7 bloques de unos 8,6 s · 4 madres y 3 derivadas · referencia S03, nivel solución

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S03.jpg`_ — S03 @ 41,7 s · persona habla a cámara · frente · mujer (plano 12, 38,0-45,4 s): es nuestro a-roll.

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,5 s | Si alguien con zumbido en el oído tomara mi poderosa fórmula durante tres meses, esto es lo que pasaría. | Frasco (madre 1) |
| 2 | Dolor 1/2 · 8,4 s | Soy el ventilador, y lo único que hago es taparlo. Cuando me apagás, el pitido sigue ahí. | Ventilador (madre 2) |
| 3 | Dolor 2/2 · 8,4 s | Y yo soy el «acostumbrate». Soy lo que te dijeron todos cuando nada te sirvió, y te hago creer que es para siempre. | Nube (madre 3) |
| 4 | Producto 1/2 · 8,8 s | Y yo soy el ginkgo biloba, y vengo a decirte que el zumbido en el oído se puede revertir. Hago que le llegue más sangre al oído, y así ese ruido se va bajando. | Ginkgo (madre 4) |
| 5 | Producto 2/2 · 8,8 s | A las dos semanas ya dormís mucho mejor. Al mes el zumbido te afloja muchísimo, y a los tres meses la mayoría ya vive con mucho menos zumbido en el oído. | Ginkgo (madre 4) |
| 6 | Oferta 1/2 · 8,6 s | Así que no te tenés que acostumbrar. Si no hacés nada, esta noche vas a tener el mismo pitido de siempre. | Ginkgo (madre 4) |
| 7 | Oferta 2/2 · 8,4 s | Tocá el link de acá abajo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. | Ginkgo (madre 4) |

### Orden de trabajo

#### Paso 1 · madre — Frasco (Nanobanana)

_adjuntá la foto del frasco: `C:\Users\user\Downloads\AVATARS\productoMentra.png`_

```
Render 3d: personaje animado estilo Pixar, frasco de gotero Mentra ámbar con cara y bracitos sobre una mesa de madera, afiche del oído detrás, mira a cámara, sonriente, chispas doradas. perfect lipsync. NO BLUR, 9:16.
```

#### Bloque 1 · Hook · 8,5 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo._

```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Si alguien con zumbido en el oído tomara mi poderosa fórmula durante tres meses, esto es lo que pasaría. Esto lo tendría que saber todo el mundo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. At 'oído' señalar cartel de atrás. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 2 · derivada de Frasco — Frascocuenta (Nanobanana)

```
Sobre «Frasco»: misma mesa, mismo afiche, misma luz, el frasco igual; ahora levanta un bracito y cuenta con los deditos, entusiasmado, mira a cámara. perfect lipsync. NO BLUR, 9:16.
```

#### Paso 3 · derivada de Frasco — Frascoserio (Nanobanana)

```
Sobre «Frasco»: misma mesa, mismo afiche, misma luz, el frasco igual; ahora serio, se inclina hacia cámara con los bracitos abiertos. perfect lipsync. NO BLUR, 9:16.
```

#### Paso 4 · derivada de Frasco — Frascolink (Nanobanana)

```
Sobre «Frasco»: misma mesa, mismo afiche, misma luz, el frasco igual; sonriente, señala hacia abajo con un bracito, mira a cámara. perfect lipsync. NO BLUR, 9:16.
```

#### Paso 5 · madre — Ventilador (Nanobanana)

```
Render 3d: personaje animado estilo Pixar, un ventilador de pie con cara simpática y bracitos cruzados en el centro de un dormitorio de noche, de frente, mira a cámara, serio, fondo oscuro. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 2 · Dolor 1/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es una de esas cosas que conviene saber. Pensalo un segundo._

```
[UGC, MALE, 35, ARGENTINIAN.] Audioline: "Soy el ventilador, y lo único que hago es taparlo. Cuando me apagás, el pitido sigue ahí. Es una de esas cosas que conviene saber. Pensalo un segundo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 6 · madre — Nube (Nanobanana)

```
Render 3d: personaje animado estilo Pixar, una nube gris con cara aburrida y bracitos cruzados, flotando al pie de una cama deshecha en un dormitorio, plano medio, de frente, mira a cámara, resignada, fondo oscuro. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 3 · Dolor 2/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica._

```
[UGC, FEMALE, 60, ARGENTINIAN.] Audioline: "Y yo soy el «acostumbrate». Soy lo que te dijeron todos cuando nada te sirvió, y te hago creer que es para siempre. Es algo que casi nadie te explica." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 7 · madre — Ginkgo (Nanobanana)

```
Render 3d: personaje animado estilo Pixar, una hoja de ginkgo verde dorado con cara amable y bracitos, flotando de frente, mira a cámara, sonriente, brillo dorado, fondo oscuro. perfect lipsync. no text. NO BLUR, 9:16.
```

#### Bloque 4 · Producto 1/2 · 8,8 s (Veo 3.1)

```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Y yo soy el ginkgo biloba, y vengo a decirte que el zumbido en el oído se puede revertir. Hago que le llegue más sangre al oído, y así ese ruido se va bajando." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 5 · Producto 2/2 · 8,8 s (Veo 3.1)

```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "A las dos semanas ya dormís mucho mejor. Al mes el zumbido te afloja muchísimo, y a los tres meses la mayoría ya vive con mucho menos zumbido en el oído." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Oferta 1/2 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Y te lo digo con conocimiento de causa. Así es._

```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Así que no te tenés que acostumbrar. Si no hacés nada, esta noche vas a tener el mismo pitido de siempre. Y te lo digo con conocimiento de causa. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 7 · Oferta 2/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica. De verdad._

```
[UGC, MALE, 40, ARGENTINIAN.] Audioline: "Tocá el link de acá abajo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. Es algo que casi nadie te explica. De verdad." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### B-ROLL A GENERAR · 10

**B-ROLL 1 · el ventilador apagado y el pitido que sigue · va en el BLOQUE 2 · Soy el ventilador, **y lo único que hago es taparlo. Cuando me apagás, el pitido sigue ahí**.**

Nanobanana:
```
Render 3d: personaje animado estilo Pixar, el ventilador con cara y aspas paradas, gesto de culpa, junto a una almohada; ondas rojas de pitido flotan sobre ella; dormitorio de noche, fondo oscuro. no text. NO BLUR, 9:16.
```
Veo:
```
Push in. The fan's blades slow to a stop while red sound waves keep floating over the pillow. No dialogue.
```

**B-ROLL 2 · la nube se acomoda junto al oído · va en el BLOQUE 3 · Soy lo que te dijeron todos cuando nada te sirvió**, y te hago creer que es para siempre.**

Nanobanana:
```
Render 3d: oído humano en primer plano, una nube gris animada con cara se acomoda cómoda junto al canal del oído; ondas rojas de pitido a su alrededor, fondo oscuro. no text.
```
Veo:
```
Push in. The gray cloud settles comfortably beside the ear canal as red sound waves pulse around it. No dialogue.
```

**B-ROLL 3 · la nube dormida en el canal del oído · va en el BLOQUE 3 · Soy lo que te dijeron todos cuando nada te sirvió, **y te hago creer que es para siempre**.**

Nanobanana:
```
Render 3d: canal del oído visto por dentro, una nube gris animada con cara dormida flotando, un pulso azul débil y apagado, fondo oscuro. no text.
```
Veo:
```
Push in. The sleeping gray cloud drifts inside the ear canal, a faint blue pulse fading. No dialogue.
```

**B-ROLL 4 · la hoja de ginkgo empuja la nube fuera del oído · va en el BLOQUE 4 · Y yo soy el ginkgo biloba, y vengo a decirte que el zumbido en el oído se puede revertir**.**

Nanobanana:
```
Render 3d: personaje animado estilo Pixar, una hoja de ginkgo verde dorado con cara y bracitos empuja a una nube gris fuera de un oído; fondo oscuro. no text. NO BLUR, 9:16.
```
Veo:
```
Push in. The ginkgo leaf character pushes the gray cloud out of the ear with determined effort. No dialogue.
```

**B-ROLL 5 · primer plano de la hoja de ginkgo guiñando · va en el BLOQUE 4 · Hago que le llegue más sangre al oído**, y así ese ruido se va bajando.**

Nanobanana:
```
Render 3d: primer plano de una hoja de ginkgo animada con cara que guiña un ojo, brillo dorado alrededor y bracitos levantados, fondo oscuro. no text.
```
Veo:
```
Push in. The ginkgo leaf winks and sparkles of golden light bloom around it. No dialogue.
```

**B-ROLL 6 · los vasos del oído se llenan de rojo brillante · va en el BLOQUE 4 · Hago que le llegue más sangre al oído, **y así ese ruido se va bajando**.**

Nanobanana:
```
Render 3d: personaje animado estilo Pixar, una hoja de ginkgo con cara junto a una cóclea; los vasos sanguíneos del oído se llenan de sangre roja brillante; fondo oscuro. no text. NO BLUR, 9:16.
```
Veo:
```
Push in. Bright red blood fills the tiny vessels around the ginkgo leaf, glowing. No dialogue.
```

**B-ROLL 7 · la sangre fluye por un vaso del oído · va en el BLOQUE 5 · ■ MISMO ESPACIO: vuelve en B-ROLL 8**

Nanobanana:
```
Render 3d: primer plano de un vaso sanguíneo del oído interno por el que fluye sangre roja con destellos dorados y pequeñas partículas de luz, fondo oscuro. no text.
```
Veo:
```
Push in. Red blood flows steadily through the vessel with golden sparkles. No dialogue.
```

**B-ROLL 8 · el ginkgo sereno en un oído en calma · va en el BLOQUE 5 · A las dos semanas ya dormís mucho mejor. Al mes el zumbido te afloja muchísimo, y a los tres meses la mayoría ya vive con mucho menos zumbido en el oído**. · ■ MISMO ESPACIO que B-ROLL 7**

Nanobanana:
```
Render 3d: una hoja de ginkgo animada con cara serena flota dentro del oído interno en calma; las ondas rojas de pitido se desvanecen, vasos rojos tranquilos, fondo oscuro. no text.
```
Veo:
```
Push in. The red sound waves fade as the ginkgo leaf smiles calmly inside the ear. No dialogue.
```

**B-ROLL 9 · el ventilador y la nube resignados juntos · va en el BLOQUE 6 · Si no hacés nada, esta noche vas a tener el mismo pitido de siempre**.**

Nanobanana:
```
Render 3d: personajes animados estilo Pixar, un ventilador y una nube gris con cara, sentados juntos y resignados frente a una almohada; ondas rojas de pitido arriba, fondo oscuro. no text. NO BLUR, 9:16.
```
Veo:
```
Push in. The fan and the gray cloud sit together, shoulders slumped, red sound waves still pulsing. No dialogue.
```

**B-ROLL 10 · el ginkgo festeja con los vasos rojos · va en el BLOQUE 7 · Tocá el link de acá abajo, **y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas**.**

Nanobanana:
```
Render 3d: personaje animado estilo Pixar, una hoja de ginkgo con cara feliz abre los brazos junto a vasos rojos brillantes y un oído en silencio, destellos dorados, fondo oscuro. no text. NO BLUR, 9:16.
```
Veo:
```
Push in. The ginkgo leaf opens its arms happily as golden sparkles drift around the ear. No dialogue.
```

---

## H70 · c5 · 5 · de S05 — Historia animada de años con el zumbido · NIVEL SOLUCIÓN (Animación 3D con narradora)

Referencia **S05** · Solución. · **18 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S05.jpg`_ — S05 @ 357,8 s · persona habla a cámara · sentado · frente · mujer (plano 171, 356,4-359,2 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 356,4 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S05-P01-CONSULTORIO-OTOSCOPIO.jpg`_ — **B-ROLL 1** · médico revisa el oído de la narradora en el consultorio · S05 @ 2,15 s (0-4,3 s)

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 176 palabras · ≈ 55-68 s · termina en «Tocá el link de acá abajo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas.»

```
Me diagnosticaron zumbido en el oído a los treinta y cuatro. Hoy tengo cuarenta y ocho, y resulta que nunca me tuve que acostumbrar.

Pasé catorce años con el ventilador prendido toda la noche. Pasé catorce años sin querer quedarme sola en casa.

Y pasé catorce años escuchando que me tenía que acostumbrar, que era así. Hasta que mi vecina me dijo algo que nadie me había dicho.

Me dijo que el zumbido en el oído se puede revertir, que no me tenía que acostumbrar. Ella me pasó Mentra, que tiene ginkgo biloba.

El ginkgo hace que le llegue más sangre al oído. No lo tapa como el ventilador, y así ese ruido se va bajando de a poco.

A las dos semanas ya dormía mucho mejor, y al mes el zumbido me había aflojado muchísimo. No dejes pasar los años como yo.

Si seguís igual, esta noche vas a tener el mismo pitido. Tocá el link de acá abajo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas.
```

**Al bajar el audio:** tiene que durar ≈ 55-68 s y terminar en «Tocá el link de acá abajo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 17

**B-ROLL 1 · médico revisa el oído de la narradora en el consultorio · HOOK · Me diagnosticaron zumbido en el oído a los treinta y cuatro**.**

Nanobanana:
```
Animación 3D estilo Pixar, en un consultorio. Médico de pelo oscuro con guardapolvo acerca un otoscopio al oído de Mujer argentina 48 años sentada, pelo castaño, cárdigan marrón; no mira a cámara, preocupada. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. The doctor leans in with the otoscope as she tenses her shoulders, worried. No dialogue.
```

**B-ROLL 2 · la narradora en la cocina con la mano en la oreja y ondas rojas · HOOK · Hoy tengo cuarenta y ocho, y resulta que nunca me tuve que acostumbrar**.**

Nanobanana:
```
Animación 3D estilo Pixar, en la cocina. Mujer argentina 48 años de pie junto a la mesada con la mano en la oreja, pelo castaño, cárdigan marrón; no mira a cámara, agobiada. Ondas rojas salen del oído. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. She presses her hand to her ear and winces while red waves pulse from it. No dialogue.
```

**B-ROLL 3 · apoya el ventilador en la mesita de luz de noche · DOLOR · Pasé catorce años con el ventilador** prendido toda la noche. · ■ MISMO ESPACIO: vuelve en B-ROLL 4, B-ROLL 12**

Nanobanana:
```
Animación 3D estilo Pixar, en el dormitorio de noche. Mujer argentina 48 años sentada en el borde de la cama, pelo castaño, cárdigan marrón, sostiene un ventilador de mesa todavía en las manos; no mira a cámara, cansada. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. She sets the small fan on the nightstand and switches it on, shoulders slumped. No dialogue.
```

**B-ROLL 4 · acostada despierta con el ventilador encendido · DOLOR · Pasé catorce años con el ventilador **prendido toda la noche**. · ■ MISMO ESPACIO que B-ROLL 3**

Nanobanana:
```
Animación 3D estilo Pixar, en el dormitorio de noche. Mujer argentina 48 años acostada boca arriba con los ojos abiertos, pelo castaño, ventilador de mesa encendido en la mesita; no mira a cámara, agotada. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. Wide awake in bed, she blinks at the ceiling while the fan blades spin. No dialogue.
```

**B-ROLL 5 · sola en el living con la mano en la oreja · DOLOR · Pasé catorce años sin querer quedarme sola en casa**.**

Nanobanana:
```
Animación 3D estilo Pixar, en el living. Mujer argentina 48 años recostada sola en el sillón con la mano en la oreja, pelo castaño, cárdigan marrón; no mira a cámara, angustiada, el living vacío alrededor. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. She shifts on the empty couch, hand on her ear, glancing around the quiet room. No dialogue.
```

**B-ROLL 6 · el médico anota mientras ella se resigna · DOLOR + PRODUCTO · Y pasé catorce años escuchando que me tenía que acostumbrar, que era así**.**

Nanobanana:
```
Animación 3D estilo Pixar, en un consultorio. Mujer argentina 48 años sentada, mano en la frente, ojos cerrados, pelo castaño, cárdigan marrón; médico de pelo oscuro anota en una tablilla; no mira a cámara, resignada. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. The doctor keeps writing while she sighs, hand on her head, eyes closed. No dialogue.
```

**B-ROLL 7 · la vecina le habla con calma en el living · DOLOR + PRODUCTO · Hasta que mi vecina me dijo algo que nadie me había dicho**.**

Nanobanana:
```
Animación 3D estilo Pixar, en el living. Vecina argentina 50 años de pelo oscuro sentada en un sillón frente a Mujer argentina 48 años, pelo castaño, cárdigan marrón; la narradora no mira a cámara, esperanzada. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. The neighbor speaks gently and gestures; the woman listens, her expression turning hopeful. No dialogue.
```

**B-ROLL 8 · la vecina le apoya la mano en el hombro y el brillo rojo del oído baja · PRODUCTO 1/2 · Me dijo que el zumbido en el oído se puede revertir, que no me tenía que acostumbrar**.**

Nanobanana:
```
Animación 3D estilo Pixar, en la cocina. Mujer argentina 48 años sentada a la mesa, pelo castaño, cárdigan marrón, brillo rojo en la oreja; vecina oscura de pie, mano en su hombro; no mira a cámara, esperanzada. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. The neighbor rests a hand on her shoulder; the red glow at her ear softens. No dialogue.
```

**B-ROLL 9 · la vecina le pasa el frasco Mentra · PRODUCTO 1/2 · Ella me pasó Mentra, que tiene ginkgo biloba**. · ■ PRODUCTO MENTRA**

Nanobanana:
```
Animación 3D estilo Pixar, close-up manos de una vecina de pie ofreciendo el frasco de gotero Mentra a otras manos, en la cocina, el frasco llena medio cuadro; no mira a cámara, sólo las manos en cuadro. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. One hand passes the dropper bottle across to the other hand, which closes around it. No dialogue.
```

**B-ROLL 10 · arterias rojas llevando sangre a la cóclea · PRODUCTO 2/2 · El ginkgo hace que le llegue más sangre al oído**.**

Nanobanana:
```
Render 3d: oído interno visto en corte, arterias rojas llevando glóbulos rojos hasta la cóclea, que se ilumina; fondo oscuro. no text.
```
Veo:
```
Push in. Red blood cells flow along the arteries toward the cochlea, glowing brighter. No dialogue.
```

**B-ROLL 11 · ondas azules alrededor de la cóclea que se apagan · PRODUCTO 2/2 · No lo tapa como el ventilador, y así ese ruido se va bajando de a poco**.**

Nanobanana:
```
Render 3d: cóclea con ondas azules intensas alrededor, que se van apagando; fondo oscuro. no text.
```
Veo:
```
Push in. Blue sound waves around the cochlea fade and dim until almost still. No dialogue.
```

**B-ROLL 12 · duerme de costado, tranquila · PRODUCTO + OFERTA · A las dos semanas ya dormía mucho mejor**, y al mes el zumbido me había aflojado muchísimo. · ■ MISMO ESPACIO que B-ROLL 3**

Nanobanana:
```
Animación 3D estilo Pixar, en el dormitorio de noche. Mujer argentina 48 años acostada de costado con la mejilla en la almohada, pelo castaño, ojos cerrados; no mira a cámara, serena. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. She breathes slowly, asleep, a small smile forming as morning light creeps in. No dialogue.
```

**B-ROLL 13 · toma el café en la cocina, calma · PRODUCTO + OFERTA · A las dos semanas ya dormía mucho mejor, **y al mes el zumbido me había aflojado muchísimo**.**

Nanobanana:
```
Animación 3D estilo Pixar, en la cocina de mañana. Mujer argentina 48 años sentada a la mesa con una taza entre las manos, pelo castaño, cárdigan marrón; mira de costado, no mira a cámara, serena. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. She lifts the cup, listens to the quiet kitchen, and a relaxed smile appears. No dialogue.
```

**B-ROLL 14 · riega una planta en el patio y mira a cámara · PRODUCTO + OFERTA · No dejes pasar los años como yo**.**

Nanobanana:
```
Animación 3D estilo Pixar, en el patio de su casa. Mujer argentina 48 años de pie regando una planta, pelo castaño, cárdigan marrón; mira a cámara, seria y cálida. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. She waters the plant, turns to the lens and nods earnestly. No dialogue.
```

**B-ROLL 15 · de noche en el borde de la cama con el oído brillando rojo · OFERTA · Si seguís igual, esta noche vas a tener el mismo pitido**.**

Nanobanana:
```
Animación 3D estilo Pixar, en el dormitorio de noche. Mujer argentina 48 años sentada de frente en el borde de la cama, pelo castaño, cárdigan marrón, brillo rojo en la oreja; no mira a cámara, angustiada. no text. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. The red glow at her ear pulses as she stares into the dark. No dialogue.
```

**B-ROLL 16 · sonríe mirando el frasco Mentra en la mano · OFERTA · Tocá el link de acá abajo, **y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas**. · ■ PRODUCTO MENTRA**

Nanobanana:
```
Animación 3D estilo Pixar, en su cocina. Primer plano de Mujer argentina 48 años de pie sonriendo, pelo castaño, cárdigan marrón, mira el frasco de gotero Mentra en su mano; no mira a cámara, aliviada, el frasco llena medio cuadro. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. She turns the bottle in her hand and smiles, relieved. No dialogue.
```

**B-ROLL 17 · de pie en el living, el frasco Mentra en las dos manos, sonríe a cámara · OFERTA · Tocá el link de acá abajo**, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. · ■ PRODUCTO MENTRA**

Nanobanana:
```
Animación 3D estilo Pixar, en su living luminoso. Mujer argentina 48 años de pie, plano medio, pelo castaño, cárdigan marrón, sostiene el frasco de gotero Mentra con las dos manos a la altura del pecho; mira a cámara, sonriente. NO BLUR, 9:16.
```
Veo:
```
Handheld shot. She lifts the bottle slightly and smiles at the lens, nodding. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 18** · gotas doradas absorbidas bajo la lengua · PRODUCTO 2/2 | **DEL BANCO** (no se genera) — Una representación digital de un perfil lateral de una cabeza humana translúcida muestra una gota rosada bajo la lengua ascendiendo hacia los vasos sanguíneos brillantes  |

---

## H70 · c6 · 6 · de S07 — Médica explica con maqueta del oído · NIVEL SOLUCIÓN (Médica a cámara + 3D)

Referencia **S07** · Solución. · **8 CLIPS**

8 bloques de unos 8,4 s · 1 madres y 2 derivadas · referencia S07, nivel solución

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S07.jpg`_ — S07 @ 2,8 s · persona habla a cámara · de pie · frente · mira a cámara · mujer (plano 3, 2,3-3,2 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 2,3 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S07-P01-HOMBRE-LIVING-BN.jpg`_ — **B-ROLL 1** · hombre serio en el sillón de su living · S07 @ 0,9 s (0-1,8 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S07-P02-OIDO-PENUMBRA.jpg`_ — **B-ROLL 2** · primer plano del oído del hombre en penumbra · S07 @ 2,05 s (1,8-2,3 s)

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,4 s | Te muestro por qué tenés zumbido en el oído. Esta capa roja de acá son los vasitos que le llevan la sangre al oído. | Drapaula (madre 1) |
| 2 | Hook + dolor · 8,6 s | Y si la abrimos, ves abajo lo poquito que le llega. Seguro te dijeron que es la edad y que te tenés que acostumbrar. | Drapaula (madre 1) |
| 3 | Dolor · 8,6 s | Pero si fuera solo la edad, lo tendrían todos los de setenta. Y mientras tanto lo tapás con la radio o con el ventilador, y el ruido sigue ahí. | Drapaula (madre 1) |
| 4 | Dolor + producto · 8,4 s | Pero te quiero decir algo, el zumbido en el oído se puede revertir. Mentra no lo tapa. | Drapaula (madre 1) |
| 5 | Producto 1/2 · 8,4 s | Tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así el zumbido va bajando, tengas la edad que tengas. | Drapaula (madre 1) |
| 6 | Producto 2/2 · 8,4 s | En general, a las dos semanas ya notás que dormís mejor. Y al mes el zumbido afloja muchísimo. | Drapaula (madre 1) |
| 7 | Oferta 1/2 · 8,4 s | Si no hacés nada, esta noche te vas a acostar con el mismo pitido. | Drapaula (madre 1) |
| 8 | Oferta 2/2 · 8,4 s | Así que probalo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. Tocá el link de acá abajo. | Drapaula (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Drapaula (Nanobanana)

```
ugc, iphone shot. Mujer argentina 48 años médica sentada en su consultorio, guardapolvo blanco, estetoscopio al cuello, blusa celeste, pelo castaño claro largo suelto; manos sobre el escritorio; mira a cámara, serena. Plano medio. no text.
```

#### Bloque 1 · Hook · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Eso es lo que quiero que entiendas._

```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Te muestro por qué tenés zumbido en el oído. Esta capa roja de acá son los vasitos que le llevan la sangre al oído. Eso es lo que quiero que entiendas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 2 · Hook + dolor · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo._

```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Y si la abrimos, ves abajo lo poquito que le llega. Seguro te dijeron que es la edad y que te tenés que acostumbrar. Esto lo tendría que saber todo el mundo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 3 · Dolor · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Así es._

```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Pero si fuera solo la edad, lo tendrían todos los de setenta. Y mientras tanto lo tapás con la radio o con el ventilador, y el ruido sigue ahí. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 4 · Dolor + producto · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es una de esas cosas que conviene saber. Te lo digo en serio._

```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Pero te quiero decir algo, el zumbido en el oído se puede revertir. Mentra no lo tapa. Es una de esas cosas que conviene saber. Te lo digo en serio." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 5 · Producto 1/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Y esto le pasa a muchísima gente._

```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así el zumbido va bajando, tengas la edad que tengas. Y esto le pasa a muchísima gente." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Producto 2/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Y te lo digo con conocimiento de causa. Clarísimo._

```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "En general, a las dos semanas ya notás que dormís mejor. Y al mes el zumbido afloja muchísimo. Y te lo digo con conocimiento de causa. Clarísimo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 7 · Oferta 1/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es algo que casi nadie te explica. Lo digo con total tranquilidad. Así de simple._

```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Si no hacés nada, esta noche te vas a acostar con el mismo pitido. Es algo que casi nadie te explica. Lo digo con total tranquilidad. Así de simple." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 8 · Oferta 2/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Mirá lo que te estoy diciendo._

```
[UGC, FEMALE, 48, ARGENTINIAN.] Audioline: "Así que probalo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. Tocá el link de acá abajo. Mirá lo que te estoy diciendo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 2 · derivada de Drapaula — Drapaulamaqueta (Nanobanana)

```
Sobre «DraPaula»: maqueta del oído de colores en la mano izquierda, la señala.
```

#### Paso 3 · derivada de Drapaula — Drapaulafrasco (Nanobanana)

_adjuntá la foto del frasco: `C:\Users\user\Downloads\AVATARS\productoMentra.png`_

```
Sobre «DraPaula»: frasco de gotero Mentra en la mano izquierda.
```

### B-ROLL A GENERAR · 23

**B-ROLL 1 · hombre serio en el sillón de su living · va en el BLOQUE 1 · ■ MISMA PERSONA: vuelve en B-ROLL 4, B-ROLL 5, B-ROLL 6, B-ROLL 7, B-ROLL 10, B-ROLL 19**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 70 años sentado en el sillón de su living, mira hacia un costado, no mira a cámara, serio y preocupado. Pelo corto castaño oscuro teñido, buzo negro. no text.
```
Veo:
```
Handheld shot. He sits motionless looking aside, then slowly lifts a hand toward his ear. No dialogue.
```

**B-ROLL 2 · primer plano del oído del hombre en penumbra · va en el BLOQUE 1 · ■ DERIVADA de B-ROLL 1**

Nanobanana:
```
Sobre «B-ROLL 1»: primer plano del oído del hombre de perfil, en penumbra, el resto del cuadro oscuro.
```
Veo:
```
Handheld shot. Slow drift closer to the ear in dim light. No dialogue.
```

**B-ROLL 3 · 3D oído con vasitos finos y poca sangre · va en el BLOQUE 2**

Nanobanana:
```
Render 3d: corte del oído interno con vasitos rojos muy finos y angostos por los que pasa apenas un hilo de sangre, tejido beige, fondo oscuro. no text.
```
Veo:
```
Push in. Thin red vessels in the inner ear carry only a faint trickle of blood. No dialogue.
```

**B-ROLL 4 · hombre con la mano en la oreja, gesto de dolor · va en el BLOQUE 2 · ■ MISMA PERSONA que B-ROLL 1**

Nanobanana:
```
ugc, iphone shot. Primer plano de hombre argentino 70 años de perfil, sentado, con la mano contra la oreja y los ojos cerrados, molesto, mueca de dolor. Pelo corto castaño oscuro teñido, campera azul. Piel con arrugas. no text.
```
Veo:
```
Handheld shot. He presses his hand against his ear and winces. No dialogue.
```

**B-ROLL 5 · hombre acostado de costado con la oreja en la almohada · va en el BLOQUE 2 · ■ MISMA PERSONA que B-ROLL 1 · ■ MISMO ESPACIO: vuelve en B-ROLL 19**

Nanobanana:
```
ugc, iphone shot. Primer plano de hombre argentino 70 años acostado de costado en la cama de día, la oreja sobre la almohada, no mira a cámara, resignado y agotado. Remera gris. Piel con arrugas. no text.
```
Veo:
```
Handheld shot. He lies still on the pillow, eyes open, then blinks slowly. No dialogue.
```

**B-ROLL 6 · hombre de noche junto a la ventana con la mano en la oreja · va en el BLOQUE 2 · Seguro te dijeron que es la edad y que **te tenés que acostumbrar**. · ■ MISMA PERSONA que B-ROLL 1**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 70 años de pie junto a la ventana de su dormitorio de noche, mano en la oreja, no mira a cámara, angustiado; luz de velador. Remera gris. no text.
```
Veo:
```
Handheld shot. He stands by the window at night, hand over his ear, shoulders tense. No dialogue.
```

**B-ROLL 7 · hombre en el baño cepillándose con la mano en la oreja · va en el BLOQUE 3 · ■ MISMA PERSONA que B-ROLL 1**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 70 años de pie en el baño frente al espejo, se cepilla los dientes con una mano y con la otra se toca la oreja, agobiado, no mira a cámara. Remera gris. no text.
```
Veo:
```
Handheld shot. He brushes his teeth, presses his hand against his ear and frowns. No dialogue.
```

**B-ROLL 8 · manos encienden una radio · va en el BLOQUE 3 · Y mientras tanto **lo tapás con la radio** o con el ventilador, y el ruido sigue ahí.**

Nanobanana:
```
ugc, POV: close-up manos de mujer girando la perilla de una radio portátil apagada sobre la mesa de la cocina; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. A hand turns the knob and the radio lights up. No dialogue.
```

**B-ROLL 9 · dedo prende un ventilador en el velador de noche · va en el BLOQUE 3 · Y mientras tanto lo tapás con la radio **o con el ventilador**, y el ruido sigue ahí.**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer de pie en un dormitorio de noche, el dedo sobre el botón de un ventilador de mesa apagado en el velador; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. Her finger presses the button and the fan blades start spinning. No dialogue.
```

**B-ROLL 10 · hombre despierto en la cama de noche · va en el BLOQUE 3 · Y mientras tanto lo tapás con la radio o con el ventilador, **y el ruido sigue ahí**. · ■ MISMA PERSONA que B-ROLL 1 · ■ MISMO ESPACIO: vuelve en B-ROLL 16**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 70 años acostado boca arriba en la cama de noche, despierto, tapado hasta el pecho, mira a cámara, agobiado. Pelo corto castaño oscuro teñido, remera gris. no text.
```
Veo:
```
Handheld shot. He lies awake in bed, blinks slowly and exhales heavily. No dialogue.
```

**B-ROLL 11 · 3D cóclea con luz azul · va en el BLOQUE 4**

Nanobanana:
```
Render 3d: cóclea en espiral del oído con luz azul eléctrica brillante recorriéndola, tejido azul oscuro alrededor, fondo oscuro. no text.
```
Veo:
```
Push in. Blue electric light pulses through the coiled cochlea. No dialogue.
```

**B-ROLL 12 · hojas de ginkgo biloba con gotas · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Close-up de hojas de ginkgo biloba verdes en forma de abanico con gotas de rocío sobre una rama, luz natural, nadie en cuadro. no text.
```
Veo:
```
Macro static shot. Water droplets slide slowly down fan-shaped ginkgo leaves. No dialogue.
```

**B-ROLL 13 · 3D capilares llevando sangre hacia el oído · va en el BLOQUE 5 · Tiene ginkgo biloba, que **hace que le llegue más sangre al oído**, y así el zumbido va bajando, tengas la edad que tengas.**

Nanobanana:
```
Render 3d: capilares finos y ramificados junto a la cóclea con glóbulos rojos fluyendo hacia el oído interno, tonos anaranjados, fondo oscuro. no text.
```
Veo:
```
Push in. Red blood cells flow along the fine capillaries toward the inner ear. No dialogue.
```

**B-ROLL 14 · 3D torrente de sangre con partículas doradas · va en el BLOQUE 5 · Tiene ginkgo biloba, que hace que le llegue más sangre al oído, **y así el zumbido va bajando**, tengas la edad que tengas.**

Nanobanana:
```
Render 3d: arteria cortada a lo largo con glóbulos rojos y partículas doradas avanzando en el torrente de sangre, tono rojo y ámbar, fondo oscuro. no text.
```
Veo:
```
Push in. Red blood cells and golden particles stream forward through the artery. No dialogue.
```

**B-ROLL 15 · 3D cabeza en rayos X con el oído interno en rojo · va en el BLOQUE 5**

Nanobanana:
```
Render 3d: cabeza humana de perfil en rayos X azul traslúcido con el oído interno resaltado en rojo brillante que se aclara, fondo azul oscuro. no text.
```
Veo:
```
Push in. The red glow inside the ear fades gently as the head turns slightly. No dialogue.
```

**B-ROLL 16 · mujer durmiendo tranquila en la cama · va en el BLOQUE 6 · ■ MISMA PERSONA que B-ROLL 23 · ■ MISMO ESPACIO que B-ROLL 10**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 70 años acostada durmiendo tranquila en la cama de noche, de costado, ojos cerrados, tapada con el acolchado, no mira a cámara, serena. Pelo castaño claro teñido, pijama celeste. no text.
```
Veo:
```
Handheld shot. She sleeps peacefully, a slow breath moves the blanket. No dialogue.
```

**B-ROLL 17 · primer plano de mujer serena de perfil · va en el BLOQUE 6 · Y **al mes el zumbido afloja muchísimo**. · ■ MISMA PERSONA que B-ROLL 23**

Nanobanana:
```
ugc, iphone shot. Primer plano de mujer argentina 70 años de perfil, sentada, ojos hacia abajo, no mira a cámara, serena y tranquila. Pelo castaño claro teñido hasta los hombros, aros. Piel con arrugas. no text.
```
Veo:
```
Handheld shot. She breathes out slowly with a calm, peaceful expression. No dialogue.
```

**B-ROLL 18 · mujer relajada en el sillón con una manta · va en el BLOQUE 6 · ■ MISMA PERSONA que B-ROLL 23**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 70 años sentada en un sillón del living, tapada con una manta, mira hacia un costado, no mira a cámara, relajada y tranquila. Cárdigan beige. no text.
```
Veo:
```
Handheld shot. She sits quietly under the blanket, relaxed, her gaze drifting aside. No dialogue.
```

**B-ROLL 19 · hombre sentado al borde de la cama de noche con la mano en la oreja · va en el BLOQUE 7 · Si no hacés nada, **esta noche te vas a acostar con el mismo pitido**. · ■ MISMA PERSONA que B-ROLL 1 · ■ MISMO ESPACIO que B-ROLL 5**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 70 años sentado al borde de la cama de noche, mano en la oreja, mira a cámara, angustiado; luz de velador. Remera gris. no text.
```
Veo:
```
Handheld shot. He sits on the edge of the bed at night, hand over his ear, sighing. No dialogue.
```

**B-ROLL 20 · 3D cóclea rosa y azul (recuadro del frasco) · va en el BLOQUE 8**

Nanobanana:
```
Render 3d: cóclea en espiral con luz rosa y azul girando suavemente, tejido oscuro alrededor, fondo oscuro. no text.
```
Veo:
```
Push in. The cochlea spiral glows pink and blue and turns slowly. No dialogue.
```

**B-ROLL 21 · manos con un fajo de billetes · va en el BLOQUE 8 · Así que probalo, y si vos no notás que baja, **te vamos a devolver todo el dinero** sin excusas. · ■ MISMO ESPACIO: vuelve en B-ROLL 22**

Nanobanana:
```
ugc, iphone shot. Close-up manos de mujer sostienen un fajo de billetes de pesos argentinos sobre una mesa; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. Hands slowly fan out a stack of banknotes. No dialogue.
```

**B-ROLL 22 · billetes apilados y una mano que los acomoda · va en el BLOQUE 8 · Así que probalo, y si vos no notás que baja, te vamos a devolver todo el dinero **sin excusas**. · ■ MISMO ESPACIO que B-ROLL 21**

Nanobanana:
```
ugc, iphone shot. Macro de una pila de billetes de pesos argentinos sobre una mesa de madera, una mano los acomoda; no mira a cámara, sólo la mano en cuadro. no text.
```
Veo:
```
Macro static shot. A hand squares a small stack of banknotes on the table. No dialogue.
```

**B-ROLL 23 · mujer sentada mirando el frasco Mentra · va en el BLOQUE 8 · ■ MISMA PERSONA: vuelve en B-ROLL 16, B-ROLL 17, B-ROLL 18, B-ROLL 24 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de mujer argentina 70 años sentada a la mesa, sostiene el frasco de gotero Mentra y lo mira; el frasco llena medio cuadro, no mira a cámara, serena. Cárdigan beige.
```
Veo:
```
Handheld shot. She studies the Mentra bottle in her hand, then nods slightly. No dialogue.
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 24** · manos sostienen el frasco Mentra · va en el BLOQUE 8 · **■ MISMA PERSONA que B-ROLL 23** · **■ PRODUCTO MENTRA** | **DEL BANCO** (no se genera) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina |

---

## H70 · c7 · 7 · de S09 — Los tres errores, numerados · NIVEL SOLUCIÓN (Hombre a cámara con lista)

Referencia **S09** · Solución. · **7 CLIPS**

7 bloques de unos 8,6 s · 1 madres y 1 derivadas · referencia S09, nivel solución

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S09.jpg`_ — S09 @ 4,0 s · persona habla a cámara · de pie · frente · mira a cámara · hombre (plano 4, 3,0-5,1 s): es nuestro a-roll.

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (el a-roll recién entra a los 3 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S09-P01-OIDO-ROJO.jpg`_ — **B-ROLL 1** · 3D del oído con el zumbido en rojo · S09 @ 0,55 s (0-1,1 s)

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S09-P02-CAMA-TELE-NOCHE.jpg`_ — **B-ROLL 2** · mujer en la cama de noche con la tele prendida · S09 @ 1,65 s (1,1-2,2 s)

### ENDCARD · frame de la referencia

La placa final como queda en la referencia (estilo y textos; la oferta es la del cliente).

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/S09-endcard.jpg`_ — **B-ROLL 21** · endcard reciclada · S09 @ 159,9 s (153,6-160,9 s)

### El video, en orden

| # | parte · duración | lo que dice | imagen |
|---|---|---|---|
| 1 | Hook · 8,6 s | Si tu zumbido en el oído no mejora a pesar de la tele prendida y el ruido blanco, seguramente estás cometiendo uno de estos tres errores. | Hernan (madre 1) |
| 2 | Dolor 1/2 · 8,4 s | El primer error es taparlo con la tele o con el ventilador. El segundo es esperar que se vaya solo. | Hernan (madre 1) |
| 3 | Dolor 2/2 · 8,6 s | Y el tercero, que es el más común, es creer lo que te dijeron, que te tenés que acostumbrar y convivir con ese ruido siempre. | Hernan (madre 1) |
| 4 | Dolor + producto · 8,4 s | Y no es así, porque el zumbido en el oído se puede revertir. Para eso está Mentra, que no lo tapa. | Hernan (madre 1) |
| 5 | Producto · 8,9 s | Tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así ese ruido molesto va bajando. Por lo general, a las dos semanas ya notás que dormís mejor. | Hernan (madre 1) |
| 6 | Producto + oferta · 8,6 s | Y al mes el zumbido afloja muchísimo. Si no hacés nada, esta noche vas a volver a prender la tele para taparlo. | Hernan (madre 1) |
| 7 | Oferta · 8,4 s | Así que probalo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. Tocá el link de acá abajo. | Hernan (madre 1) |

### Orden de trabajo

#### Paso 1 · madre — Hernan (Nanobanana)

```
ugc, iphone shot. Hombre argentino 58 años sentado a la mesa de madera de un living, manos juntas, suéter azul de lana, pelo corto castaño oscuro, biblioteca y plantas detrás; mira a cámara, tranquilo. Plano medio. no text.
```

#### Bloque 1 · Hook · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Así es._

```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Si tu zumbido en el oído no mejora a pesar de la tele prendida y el ruido blanco, seguramente estás cometiendo uno de estos tres errores. Así es." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 2 · Dolor 1/2 · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Esto lo tendría que saber todo el mundo. Posta._

```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "El primer error es taparlo con la tele o con el ventilador. El segundo es esperar que se vaya solo. Esto lo tendría que saber todo el mundo. Posta." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 3 · Dolor 2/2 · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Es importante que lo sepas._

```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Y el tercero, que es el más común, es creer lo que te dijeron, que te tenés que acostumbrar y convivir con ese ruido siempre. Es importante que lo sepas." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 4 · Dolor + producto · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Es una de esas cosas que conviene saber. Clarísimo._

```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Y no es así, porque el zumbido en el oído se puede revertir. Para eso está Mentra, que no lo tapa. Es una de esas cosas que conviene saber. Clarísimo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 5 · Producto · 8,9 s (Veo 3.1)

```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así ese ruido molesto va bajando. Por lo general, a las dos semanas ya notás que dormís mejor." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 6 · Producto + oferta · 8,6 s (Veo 3.1)

_relleno (se corta al editar): Y te lo digo con conocimiento de causa._

```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Y al mes el zumbido afloja muchísimo. Si no hacés nada, esta noche vas a volver a prender la tele para taparlo. Y te lo digo con conocimiento de causa." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Bloque 7 · Oferta · 8,4 s (Veo 3.1)

_relleno (se corta al editar): Mirá lo que te estoy diciendo._

```
[UGC, MALE, 58, ARGENTINIAN.] Audioline: "Así que probalo, y si vos no notás que baja, te vamos a devolver todo el dinero sin excusas. Tocá el link de acá abajo. Mirá lo que te estoy diciendo." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

#### Paso 2 · derivada de Hernan — Hernanfrasco (Nanobanana)

_adjuntá la foto del frasco: `C:\Users\user\Downloads\AVATARS\productoMentra.png`_

```
Sobre «Hernan»: frasco de gotero Mentra en la mano derecha.
```

### B-ROLL A GENERAR · 21

**B-ROLL 1 · 3D del oído con el zumbido en rojo · va en el BLOQUE 1**

Nanobanana:
```
Render 3d: oído humano translúcido en corte con ondas rojas pulsando dentro del conducto, fondo oscuro, no text.
```
Veo:
```
Push in. Red pulses ripple inside the ear canal. No dialogue.
```

**B-ROLL 2 · mujer en la cama de noche con la tele prendida · va en el BLOQUE 1 · ■ MISMO ESPACIO: vuelve en B-ROLL 16**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 50 años acostada de lado en la cama de noche, la luz azul de la tele prendida sobre su cara, no mira a cámara, agobiada. no text.
```
Veo:
```
Handheld shot. She lies awake, eyes open, TV light flickering on her face. No dialogue.
```

**B-ROLL 3 · mujer sentada se tapa las orejas con las manos · va en el BLOQUE 2**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 48 años sentada en un sillón del living, tele prendida detrás, se tapa las dos orejas con las manos, ojos cerrados, no mira a cámara, agobiada. no text.
```
Veo:
```
Handheld shot. She presses her hands over both ears, frowns and exhales tensely. No dialogue.
```

**B-ROLL 4 · hombre al borde de la cama prende el ventilador · va en el BLOQUE 2 · ■ MISMA PERSONA que el a-roll · ■ MISMO ESPACIO: vuelve en B-ROLL 7**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 58 años sentado al borde de la cama de noche, prende con la mano un ventilador sobre la mesita, no mira a cámara, resignado. Suéter azul de lana. no text.
```
Veo:
```
Handheld shot. He presses the fan button on the nightstand, then sits motionless. No dialogue.
```

**B-ROLL 5 · manos quietas colgando entre las rodillas · va en el BLOQUE 2**

Nanobanana:
```
ugc, POV: close-up manos de hombre sentado al borde de la cama, manos juntas colgando entre las rodillas, quietas; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. The hands stay still, thumbs rub slowly together, nothing changes. No dialogue.
```

**B-ROLL 6 · consulta con la médica, paciente de espaldas · va en el BLOQUE 3**

Nanobanana:
```
ugc, iphone shot. Consultorio: médica argentina 45 años con guardapolvo blanco muestra una hoja a un paciente de espaldas, pelo castaño, sentados frente al escritorio; ella mira al paciente, seria. Plano medio. no text.
```
Veo:
```
Handheld shot. The doctor shakes her head slowly while holding the sheet toward the patient. No dialogue.
```

**B-ROLL 7 · primer plano del hombre mirando hacia abajo · va en el BLOQUE 3 · ■ MISMA PERSONA que el a-roll · ■ MISMO ESPACIO que B-ROLL 4**

Nanobanana:
```
ugc, iphone shot. Primer plano de hombre argentino 58 años sentado al borde de la cama de noche, luz del velador, mira hacia abajo, no mira a cámara, resignado. Suéter azul de lana. no text.
```
Veo:
```
Handheld shot. He lowers his gaze, presses his lips together and breathes out slowly. No dialogue.
```

**B-ROLL 8 · paciente mira hacia abajo frente a la médica · va en el BLOQUE 3 · ■ MISMA PERSONA que el a-roll**

Nanobanana:
```
ugc, iphone shot. Consultorio: hombre argentino 58 años de camisa azul oscura, pelo castaño, sentado frente a la médica de espaldas con guardapolvo, mira hacia abajo, resignado. Plano medio. no text.
```
Veo:
```
Handheld shot. He looks down, nods slightly and sinks his shoulders. No dialogue.
```

**B-ROLL 9 · 3D de la cóclea con ondas que se calman · va en el BLOQUE 4 · Y no es así, porque el zumbido en el oído **se puede revertir**.**

Nanobanana:
```
Render 3d: cóclea en espiral con ondas verde agua que se vuelven suaves y lentas, fondo oscuro, no text.
```
Veo:
```
Push in. The green waves inside the cochlea slow down and soften. No dialogue.
```

**B-ROLL 10 · frasco Mentra sobre la mesa · va en el BLOQUE 4 · Para eso está Mentra**, que no lo tapa. · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Frasco de gotero Mentra solo sobre una mesa de madera en el living, close-up, el frasco llena medio cuadro, de frente, con una biblioteca desenfocada detrás.
```
Veo:
```
Macro static shot. Soft daylight, the bottle stays still. No dialogue.
```

**B-ROLL 11 · mano sostiene una hoja de ginkgo · va en el BLOQUE 5 · Tiene ginkgo biloba**, que hace que le llegue más sangre al oído, y así ese ruido molesto va bajando.**

Nanobanana:
```
ugc, POV: close-up manos de hombre sosteniendo una hoja de ginkgo amarilla entre los dedos; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. The fingers turn the yellow ginkgo leaf slowly. No dialogue.
```

**B-ROLL 12 · 3D de capilares con sangre fluyendo · va en el BLOQUE 5 · Tiene ginkgo biloba, que hace que **le llegue más sangre al oído**, y así ese ruido molesto va bajando.**

Nanobanana:
```
Render 3d: capilares del oído interno rosa claro con glóbulos rojos fluyendo hacia una zona de tejido apagado que se enciende, fondo oscuro, no text.
```
Veo:
```
Push in. Red blood cells flow through the capillaries and the tissue brightens. No dialogue.
```

**B-ROLL 13 · 3D del nervio auditivo que se apaga · va en el BLOQUE 5 · Tiene ginkgo biloba, que hace que le llegue más sangre al oído, y así **ese ruido molesto va bajando**.**

Nanobanana:
```
Render 3d: nervio auditivo con destellos azul eléctrico que se debilitan camino al cerebro, fondo oscuro, no text.
```
Veo:
```
Push in. The electric blue sparks along the nerve fade out gradually. No dialogue.
```

**B-ROLL 14 · mujer durmiendo tranquila · va en el BLOQUE 5**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 50 años acostada de lado en la cama de día, ojos cerrados, abrazada a la almohada, tranquila, no mira a cámara. no text.
```
Veo:
```
Handheld shot. She sleeps peacefully and breathes slowly. No dialogue.
```

**B-ROLL 15 · señora leyendo tranquila en el sillón · va en el BLOQUE 6 · Y **al mes el zumbido afloja muchísimo**.**

Nanobanana:
```
ugc, iphone shot. Mujer argentina 62 años sentada en un sillón del living leyendo un libro, pelo castaño, no mira a cámara, tranquila. no text.
```
Veo:
```
Handheld shot. She turns a page and smiles calmly. No dialogue.
```

**B-ROLL 16 · hombre acostado de noche con la tele prendida · va en el BLOQUE 6 · Si no hacés nada, **esta noche vas a volver a prender la tele** para taparlo. · ■ MISMA PERSONA que el a-roll · ■ MISMO ESPACIO que B-ROLL 2**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 58 años acostado en la cama de noche, la luz de la tele prendida sobre su cara, no mira a cámara, resignado. Suéter azul de lana. no text.
```
Veo:
```
Handheld shot. He lies awake, TV light flickering on his face, then closes his eyes. No dialogue.
```

**B-ROLL 17 · mano toma el control remoto de noche · va en el BLOQUE 6**

Nanobanana:
```
ugc, POV: close-up manos de hombre acostado de noche tomando el control remoto de la mesita, luz tenue de velador; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. The hand picks up the remote and presses the power button. No dialogue.
```

**B-ROLL 18 · persona entrega un paquete al repartidor en el hall · va en el BLOQUE 7 · Así que probalo, y si vos no notás que baja, **te vamos a devolver todo el dinero** sin excusas.**

Nanobanana:
```
ugc, iphone shot. Hombre argentino 55 años de pie en el hall de un edificio entrega un paquete de cartón a un repartidor con gorra; no mira a cámara, tranquilo. no text.
```
Veo:
```
Handheld shot. He hands the cardboard box to the courier, who takes it. No dialogue.
```

**B-ROLL 19 · manos devuelven billetes sobre fondo negro · va en el BLOQUE 7 · Así que probalo, y si vos no notás que baja, **te vamos a devolver todo el dinero sin excusas**.**

Nanobanana:
```
ugc, POV: close-up manos de una persona de pie recibiendo billetes en pesos argentinos que otra mano le entrega, fondo negro; no mira a cámara, sólo las manos en cuadro. no text.
```
Veo:
```
Handheld POV. One hand passes a few banknotes into the other. No dialogue.
```

**B-ROLL 20 · mujer sonriente con el frasco Mentra · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. Close-up de mujer argentina 55 años de pie en la cocina sonriendo con el frasco de gotero Mentra en la mano, el frasco llena medio cuadro, mira a cámara, contenta.
```
Veo:
```
Handheld shot. She smiles and lifts the Mentra bottle toward the camera. No dialogue.
```

**B-ROLL 21 · endcard reciclada · va en el BLOQUE 7 · ■ PRODUCTO MENTRA**

Nanobanana:
```
ugc, iphone shot. ENDCARD RECICLADA (no se genera)
```
Veo:
```
— **IMAGEN fija**, no se anima
```

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **B-ROLL 22** · manos sostienen el frasco Mentra · va en el BLOQUE 7 · **■ PRODUCTO MENTRA** | **DEL BANCO** (no se genera) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina |

---

## ESTADO DE LOS CONTROLES

### qa_reno (06-11): TANDA OK — los 5 controles en verde

- **H70** — qa_tanda 8/8 · qa_cruzado sin repetidas · sync_bloques coincide en los 7 · qa_prompts_imagen sin incumplimientos · guion_vs_cliente verbatim · planos_vs_prompts cada plano con su prompt o declarado fuera (PLANO FUERA en c4-c7) · qa_coherencia 7/7.
- Declarado (texto del cliente): léxico, «más de cinco mil personas», oferta y garantía repetidas entre piezas a propósito.
- Banco: 3 clips casi idénticos al prompt (c5-P67 gotas bajo la lengua, c6-P79 y c7-P72 mano con el frasco en la cocina), cada uno ≤ 2 % del video.

---

## CHOQUES DECLARADOS

### Decididos con Gonza y la coordinación (una línea por choque: pieza · qué choca · qué se decidió)

- **c1 · P01** · la ref es un auto con la calle a la vista · se decidió: auto estacionado dentro de una cochera techada, sin calle.
- **c1 · P01** · edad: la ref tiene ~30 y Gonza pide 55-65 · se decidió: manda Gonza, mujer de 58; pelo castaño oscuro a media melena, nunca canas.
- **c1 · P01** · la ref dura 49 s y nuestro guión ~56 s · se decidió: se sigue la forma (toma única), no la duración; 0 b-roll.
- **c2 · P03** · los dibujos de la ref eran de cortisol (grasa, músculo, testosterona, cerebro) · se decidió: pizarra con las metáforas reemplazadas por los cinco efectos literales del guión (cama con luna, carita enojada, mesa con gente, tele, carita resignada); el lettering va en edición.
- **c2 · P03** · los planos 11-12 de la ref (pesa y batería) son metáforas · se decidió: no se copian; globos de charla vacíos.
- **c2 · P03** · 31 planos / 90 s de la ref vs 56 s nuestros · se decidió: 18 clips agrupados (+1 clip extra P03b); imágenes de pizarra 3D DIGITAL y clips con el frasco en PRODUCT.
- **c3 · S01** · terraza con la ciudad atrás (ref y toma de Gonza) vs «nunca la calle» · se decidió: terraza de su casa, sin calle a la vista (cielo, plantas, baranda).
- **c3 · S01** · edad: la ref tiene ~30 y Gonza pide 60-68 · se decidió: manda Gonza, hombre de 64; pelo castaño, nunca canas.
- **c3 · S01** · la ref dura 87 s y nuestro a-roll ~56 s · se decidió: se sigue la forma (una toma continua); 0 b-roll.
- **c4 · S03** · la ref es un narrador sobre personajes y nuestro texto son tres voces · se decidió: Frasco en cuadro (voz A), Ventilador y Ginkgo en off sobre su plano, la nube sin voz propia (la presta el ventilador).
- **c4 · S03** · el gate ANIMADO pide un personaje con lipsync e imagen por bloque · se decidió: no se aplica (VO sobre el plano animado); el título de la pieza dice «animación 3D estilo Pixar», no «animado». Punto abierto para Leandro.
- **c4 · S03** · la ref nombra 5 vitaminas · se decidió: sólo ginkgo (hoja con cara) + ventilador y nube; no se generan otros activos.
- **c4 · S03** · planos 1, 2, 15, 16 de la ref son a-roll animado y el 12 lo marcó como aroll el análisis · se decidió: el a-roll es el Frasco (personaje 3D); el 12 va como b-roll P12; planos largos recortados al renglón.
- **c4 · S03** · casting: la ref no tiene personas y Gonza no escribe «Para Mentra» · se decidió: Frasco con cara de gotero, producto en cuadro sin «no text.».
- **c5 · S05** · Gonza pide mujer de 60+ pero el texto dice 48 · se decidió: manda el texto, 48 años; pelo castaño sin las mechas claras de la ref, nunca canas.
- **c5 · S05** · la ref ancla en calle/vereda, línea de alta tensión y restaurante · se decidió: patio de la casa sin calle; sin línea ni restaurante.
- **c5 · S05** · la ref mezcla animación Pixar con anatomía 3D realista · se decidió: ambos 3D DIGITAL (el anatómico con «Render 3d:», fondo oscuro), con los 3D distintos entre sí (arterias rojas, gotas doradas, ondas azules).
- **c5 · S05** · el análisis marca insert/pip en varios planos pero no hay a-roll debajo · se decidió: todo a pantalla completa; la vecina reemplaza a la terapeuta/enfermera.
- **c6 · S07** · edades: la ref ~55 y Gonza pide señor/señora de 70 · se decidió: manda Gonza, b-roll de 70 años, castaño teñido, nunca canas.
- **c6 · S07** · calle: P01 era un jardín exterior y P10 mostraba la ciudad tras el vidrio · se decidió: living interior y dormitorio sin ciudad.
- **c6 · S07** · la ref no pone producto en la mano de la médica y Gonza lo pide («Médica a cámara + frasco») · se decidió: manda Gonza, maqueta del oído desde [HOOK] y frasco desde [OFERTA 2/2].
- **c6 · S07** · la ref encadena más de 3 b-roll (planos 44-48, 59-65, 80-82) · se decidió: se replica la racha (P45-P46-P44 en [DOLOR]); el pip y el insert circular van en edición con clips a pantalla completa.
- **c6 · S07** · 186 s / 94 planos de la ref vs 64 s nuestros · se decidió: 14 a-roll + 24 b-roll; se omiten ingredientes de otro producto, audífonos y escenas repetidas; euros del plano 80-82 pasan a pesos argentinos; subtítulo con caja negra no se copia.
- **c7 · S09** · casting: la ref muestra ~40 y Gonza escribe «Hombre de 58» · se decidió: manda Gonza, 58, castaño oscuro, nunca canas.
- **c7 · S09** · hook: Gonza pide caja blanca con titular pero el TITULAR del cliente dice «No lleva» · se decidió: manda el titular del cliente, sin caja.
- **c7 · S09** · la ref no lleva producto en la mano del presentador · se decidió: frasco desde [OFERTA] (Gonza y nuestro texto).
- **c7 · S09** · la ref dice que el ginkgo solo NO alcanza y nuestro guión lo usa como solución · se decidió: P6/P19 por función propia; P77 (escudo dorado) se omite porque 3D GOLDEN no se mezcla con 3D DIGITAL.
- **c7 · S09** · calle y lugares: P74 (repartidor en la puerta) y P11 (lago); P08 y P30 en consultorio · se decidió: hall de edificio y lago omitido; P08 y P30 sin «plano muy cercano, like snapshot low-angle».
- **c7 · S09** · la placa final «-33%» de P88 es de la ref · se decidió: endcard reciclada de Mentra; los números 1, 2, 3 van como cartel de edición.

