# MENTRA — H76 · réplicas ANIMADO2 + NOTICIERO · doc de producción

Las **2 piezas** de H76: **réplicas** de 2 anuncios de la competencia (un electroestimulador abdominal, «Nubeo Ultra») — **ANIMADO2** y **NOTICIERO**. Calco renglón por renglón: el producto pasa a frasco de gotero Mentra y cada plano se traduce por su función. Renovada **PILOTO de Cola Flow**. Matriz aprobada por Leandro (13-11).

> Gemelo del PDF `MENTRA-H76-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — **c1** (de ANIMADO2, nivel problema): un esqueleto 3D estilo Pixar en su día, 21 clips · **c2** (de NOTICIERO, nivel producto): pronóstico del clima de 6 semanas para tus oídos, con zócalos de noticiero, 15 clips.

**Voz** — Las dos son **voz en off sobre b-roll mudo** (0 a-roll). c1 = hombre, registro tranquilo explicativo · c2 = mujer, registro de noticiero. Las graba Leandro en ElevenLabs, una lectura cada una, con la duración aproximada del doc.

**Qué cambia** — Producto EMS → frasco Mentra · mecanismo: circulación del oído interno (Ginkgo), melisa + B12/B9 · c1: el «salta con energía» de la ref pasa a «duerme tranquilo» · c2: el mismo hombre de 50 (h ROBERTO, adjunto) en las seis semanas, en vez de stock variado · la foto del producto de c2 es la oficial (0 Flow).

## LAS 2 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| H76 · c1 | ANIMADO2 | Esqueleto 3D animado con voz en off | 0 bloques + 21 clips |
| H76 · c2 | NOTICIERO | Noticiero / pronóstico del clima con voz en off | 0 bloques + 15 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

---

## H76 · c1 · 1 · de ANIMADO2 — Por qué a la noche suena más fuerte · NIVEL PROBLEMA (esqueleto 3D animado, VO sobre b-roll)

Referencia **ANIMADO2** · Problema. · **21 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h76/ANIMADO2.jpg`_ — ANIMADO2 @ 3,1 s · Esqueleto animado recostado en un sillón con aspecto exhausto (plano 1 de 22).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h76/ANIMADO2-P02-SIEN.jpg`_ — **B-ROLL 2** · el esqueleto se frota la sien · ANIMADO2 @ 8,7 s (6,2-11,2 s)

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 332 palabras · ≈ 104-128 s · termina en «Tocá el link de abajo para conocer más.»

```
¿Por qué a la noche el pitido suena más fuerte, aunque no hiciste nada distinto en todo el día?

No es que estés exagerando ni que te tengas que acostumbrar. Muchas veces tiene que ver con algo mucho más simple.

A tu oído interno le está llegando poca sangre, por venitas muy finitas que se cierran con el estrés del día. Y eso, con el tiempo, se escucha como un pitido constante. Ese ruido que ya está ahí incluso antes de que termine la tarde.

Cuando el Ginkgo biloba llega a la sangre, las venitas que van al oído interno se abren, mucho más de lo que se abren solas durante el día.

Esa apertura constante activa la circulación en todo el oído interno, y el nervio auditivo empieza a responder distinto. Y ese aumento de flujo no se queda solo ahí.

Con la melisa, que ayuda a bajar el cortisol, y las vitaminas B doce y B nueve, que cuidan el nervio, impacta en cómo te sentís en general. Menos pitido de noche, menos tensión, más facilidad para dormir enseguida.

Mentra junta esos siete activos en gotitas abajo de la lengua, y el cuerpo lo absorbe yendo por la sangre sin pasar por el estómago. No necesitás pastillas ni preparar nada.

Abrís el gotero, te ponés las gotitas abajo de la lengua y listo. Es chiquito, entra en cualquier bolsillo y lo podés tomar mientras hacés otra cosa. Mirando algo, trabajando, cocinando.

Es un tratamiento progresivo, así que no es algo que tomás una vez y listo. Es un hábito simple que sumás a tu rutina diaria sin que te quite tiempo real. No es solo algo para el oído: es una forma de acompañar tu sistema nervioso entero, incluso en los días de más estrés.

Hoy Mentra está en tres por dos, con envío gratis y sesenta días de garantía. Si en ese tiempo no ves el cambio, te devolvemos cada peso.

Tocá el link de abajo para conocer más.
```

**Al bajar el audio:** tiene que durar ≈ 104-128 s y terminar en «Tocá el link de abajo para conocer más.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 21

**B-ROLL 1 · el esqueleto despierto en la cama de noche · HOOK · ¿**Por qué a la noche el pitido suena más fuerte**, aunque no hiciste nada distinto en todo el día?**

_adjuntá: nada (sólo texto)_ → renombrar «H76c1 B1»
Nanobanana:
```
Render 3d: personaje animado estilo Pixar, un esqueleto humano acostado boca arriba en la cama de noche, ojos abiertos, manos a los costados del cráneo, agobiado; dormitorio a oscuras, luz azul de luna. no text. NO BLUR, 9:16.
```
Veo:
```
Slow push in. The skeleton lies awake in bed and presses its hands to both sides of its skull, frustrated. No dialogue.
```

**B-ROLL 2 · el esqueleto se frota la sien · DOLOR 1/2 · No es que estés exagerando ni que te tengas que acostumbrar**. · ■ DERIVADA de B-ROLL 1**

_copia de «H76c1 B1»_ → renombrar «H76c1 B2»
Nanobanana:
```
Sobre «B-ROLL 1»: el mismo esqueleto animado, ahora sentado en el borde de la misma cama, primer plano, se frota la sien con una mano, cansado; la misma luz azul de luna. no text. NO BLUR, 9:16.
```
Veo:
```
Static close-up. The skeleton slowly rubs its temple with one hand, tired. No dialogue.
```

**B-ROLL 3 · el esqueleto encorvado en la oficina · DOLOR 2/2 · A tu oído interno le está llegando poca sangre**, por venitas muy finitas que se cierran con el estrés del día. · ■ DERIVADA de B-ROLL 1**

_copia de «H76c1 B1»_ → renombrar «H76c1 B3»
Nanobanana:
```
Sobre «B-ROLL 1»: el mismo esqueleto animado, ahora en una oficina de día, sentado encorvado frente a la computadora, con una mano en el costado del cráneo; escritorio con papeles y una taza, luz fría de tubo. no text. NO BLUR, 9:16.
```
Veo:
```
Static shot. The hunched skeleton types slowly, then rubs the side of its skull. No dialogue.
```

**B-ROLL 4 · el esqueleto al volante en el tráfico · DOLOR 2/2 · Y eso, con el tiempo, se escucha como un pitido constante**. · ■ DERIVADA de B-ROLL 1**

_copia de «H76c1 B1»_ → renombrar «H76c1 B4»
Nanobanana:
```
Sobre «B-ROLL 1»: el mismo esqueleto animado, ahora sentado al volante de un auto parado en el tráfico de la tarde, tocándose el costado del cráneo con una mano; luces rojas de los autos de adelante por el parabrisas. no text. NO BLUR, 9:16.
```
Veo:
```
Static shot from the passenger seat. The skeleton sighs at the wheel, touching the side of its skull, cars stuck ahead. No dialogue.
```

**B-ROLL 5 · el esqueleto se tapa un costado de la cabeza a la tarde · DOLOR 2/2 · Ese ruido que ya está ahí incluso antes de que termine la tarde**. · ■ DERIVADA de B-ROLL 3**

_copia de «H76c1 B3»_ → renombrar «H76c1 B5»
Nanobanana:
```
Sobre «B-ROLL 3»: el mismo esqueleto en la misma oficina, ahora con luz naranja de la tarde por la ventana, se tapa un costado del cráneo con la mano y cierra los ojos, cansado. no text. NO BLUR, 9:16.
```
Veo:
```
Slow push in. The skeleton covers one side of its skull with its hand and closes its eyes, weary. No dialogue.
```

**B-ROLL 6 · 3D: cóclea con venitas finitas y poco flujo · PRODUCTO 1/6 · Cuando el Ginkgo biloba llega a la sangre**, las venitas que van al oído interno se abren, mucho más de lo que se abren solas durante el día.**

_adjuntá: nada (sólo texto)_ → renombrar «H76c1 B6»
Nanobanana:
```
Render 3d: personaje animado estilo Pixar, perfil del cráneo del esqueleto en primer plano; adentro, la cóclea en espiral con venitas rojas finitas y cerradas, poco flujo de sangre; fondo azul oscuro. no text. NO BLUR, 9:16.
```
Veo:
```
Slow push in. Thin red vessels around the cochlea carry a weak, faint flow. No dialogue.
```

**B-ROLL 7 · 3D: las venitas se abren y llega el flujo · PRODUCTO 1/6 · Cuando el Ginkgo biloba llega a la sangre, **las venitas que van al oído interno se abren**, mucho más de lo que se abren solas durante el día. · ■ DERIVADA de B-ROLL 6**

_copia de «H76c1 B6»_ → renombrar «H76c1 B7»
Nanobanana:
```
Sobre «B-ROLL 6»: el mismo render 3D, el mismo cráneo y la misma cóclea, ahora las venitas rojas se ensanchan y llevan un flujo brillante de sangre hacia el oído interno. no text. NO BLUR, 9:16.
```
Veo:
```
Slow push in. The thin vessels widen and a bright red flow rushes toward the cochlea. No dialogue.
```

**B-ROLL 8 · 3D: la circulación del cuello al oído se ilumina · PRODUCTO 2/6 · Esa apertura constante** activa la circulación en todo el oído interno, y el nervio auditivo empieza a responder distinto. · ■ DERIVADA de B-ROLL 6**

_copia de «H76c1 B6»_ → renombrar «H76c1 B8»
Nanobanana:
```
Sobre «B-ROLL 6»: el mismo cráneo visto más de lejos, cabeza y cuello del esqueleto de perfil, con las arterias que suben del cuello al oído iluminadas en rojo brillante. no text. NO BLUR, 9:16.
```
Veo:
```
Slow pull-back. Red light pulses up the neck arteries into the ear. No dialogue.
```

**B-ROLL 9 · 3D: glóbulos rojos que aceleran dentro de un vaso · PRODUCTO 2/6 · Esa apertura constante **activa la circulación en todo el oído interno**, y el nervio auditivo empieza a responder distinto.**

_adjuntá: nada (sólo texto)_ → renombrar «H76c1 B9»
Nanobanana:
```
Render 3d: personaje animado estilo Pixar, interior de un vaso sanguíneo, glóbulos rojos que avanzan rápido en un flujo brillante, paredes rosadas, fondo rojo y azul oscuro. no text. NO BLUR, 9:16.
```
Veo:
```
Tracking shot forward inside the vessel. Red blood cells accelerate past the camera. No dialogue.
```

**B-ROLL 10 · el esqueleto de pie iluminado por el flujo · PRODUCTO 2/6 · Esa apertura constante activa la circulación en todo el oído interno, **y el nervio auditivo empieza a responder distinto**. · ■ DERIVADA de B-ROLL 1**

_copia de «H76c1 B1»_ → renombrar «H76c1 B10»
Nanobanana:
```
Sobre «B-ROLL 1»: el mismo esqueleto animado, ahora de pie en el medio de un living, iluminado por un flujo de luz roja y dorada que le recorre el cuerpo y sube hasta el oído, gesto aliviado. no text. NO BLUR, 9:16.
```
Veo:
```
Slow push in. A warm glow flows up through the standing skeleton to its ear; it relaxes its shoulders. No dialogue.
```

**B-ROLL 11 · el esqueleto duerme tranquilo · PRODUCTO 3/6 · Menos pitido de noche, menos tensión, más facilidad para dormir enseguida**. · ■ DERIVADA de B-ROLL 1**

_copia de «H76c1 B1»_ → renombrar «H76c1 B11»
Nanobanana:
```
Sobre «B-ROLL 1»: el mismo esqueleto animado en la misma cama de noche, ahora dormido tranquilo de costado, con una sonrisa; la misma luz azul de luna. no text. NO BLUR, 9:16.
```
Veo:
```
Static shot. The skeleton sleeps peacefully on its side, breathing slowly. No dialogue.
```

**B-ROLL 12 · el esqueleto mira el frasco Mentra · PRODUCTO 4/6 · Mentra junta esos siete activos en gotitas abajo de la lengua**, y el cuerpo lo absorbe yendo por la sangre sin pasar por el estómago. · ■ DERIVADA de B-ROLL 1 · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_copia de «H76c1 B1» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B12»
Nanobanana:
```
Sobre «B-ROLL 1»: el mismo esqueleto animado, ahora sentado en el sillón de un living de día, mira con curiosidad el frasco de gotero Mentra que sostiene en la mano. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia. NO BLUR, 9:16.
```
Veo:
```
Slow push in. The skeleton turns the Mentra bottle in its hand, curious. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 13 · el esqueleto acerca el gotero a la mandíbula · PRODUCTO 4/6 · Mentra junta esos siete activos en gotitas abajo de la lengua, **y el cuerpo lo absorbe yendo por la sangre sin pasar por el estómago**. · ■ DERIVADA de B-ROLL 12 · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_copia de «H76c1 B12» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B13»
Nanobanana:
```
Sobre «B-ROLL 12»: el mismo esqueleto en el mismo sillón, acerca el gotero del frasco Mentra a la mandíbula, cabeza derecha, boca apenas abierta, cero gotas a la vista. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia. NO BLUR, 9:16.
```
Veo:
```
Static shot. The skeleton brings the dropper to its jaw, head straight, with no visible drops. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 14 · primer plano: la mano abre el gotero · PRODUCTO 5/6 · Abrís el gotero, te ponés las gotitas abajo de la lengua y listo**. · ■ DERIVADA de B-ROLL 12 · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_copia de «H76c1 B12» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B14»
Nanobanana:
```
Sobre «B-ROLL 12»: primer plano de la mano huesuda del mismo esqueleto que abre el gotero del frasco Mentra sobre una mesa de madera, el frasco llena medio cuadro. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia. NO BLUR, 9:16.
```
Veo:
```
Static close-up. The bony hand unscrews the dropper cap of the Mentra bottle. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 15 · el esqueleto mira la tele con el frasco · PRODUCTO 5/6 · Mirando algo**, trabajando, cocinando. · ■ DERIVADA de B-ROLL 12 · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_copia de «H76c1 B12» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B15»
Nanobanana:
```
Sobre «B-ROLL 12»: el mismo esqueleto, ahora recostado en el sofá del mismo living de noche mirando la tele, con el frasco de gotero Mentra en la mano y la luz de la tele en la cara. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia. NO BLUR, 9:16.
```
Veo:
```
Static shot. The skeleton watches TV on the sofa, the Mentra bottle in hand, TV light flickering. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 16 · el esqueleto en la notebook con el frasco al lado · PRODUCTO 5/6 · Mirando algo, **trabajando**, cocinando. · ■ DERIVADA de B-ROLL 1 · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_copia de «H76c1 B1» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B16»
Nanobanana:
```
Sobre «B-ROLL 1»: el mismo esqueleto animado, ahora sentado frente a una notebook en la mesa del comedor de día, escribiendo, con el frasco de gotero Mentra al lado de la notebook. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia. NO BLUR, 9:16.
```
Veo:
```
Static shot. The skeleton types on the laptop, the Mentra bottle beside it. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 17 · el esqueleto cocina con el frasco en la mesada · PRODUCTO 5/6 · Mirando algo, trabajando, **cocinando**. · ■ DERIVADA de B-ROLL 1 · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_copia de «H76c1 B1» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B17»
Nanobanana:
```
Sobre «B-ROLL 1»: el mismo esqueleto animado, ahora en la cocina revolviendo una olla con una cuchara de madera, con el frasco de gotero Mentra sobre la mesada. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia. NO BLUR, 9:16.
```
Veo:
```
Static shot. The skeleton stirs a pot on the stove, the Mentra bottle on the counter. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 18 · el esqueleto toma mate en el balcón · PRODUCTO 6/6 · Es un hábito simple que sumás a tu rutina** diaria sin que te quite tiempo real. · ■ DERIVADA de B-ROLL 1 · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_copia de «H76c1 B1» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B18»
Nanobanana:
```
Sobre «B-ROLL 1»: el mismo esqueleto animado, ahora en el balcón de un departamento a la mañana, tomando mate, relajado, con el frasco de gotero Mentra sobre la baranda; plantas y la ciudad de fondo. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia. NO BLUR, 9:16.
```
Veo:
```
Static shot. The skeleton sips mate on the balcony, relaxed, in the morning light. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 19 · el esqueleto teclea derecho y tranquilo · PRODUCTO 6/6 · No es solo algo para el oído**: es una forma de acompañar tu sistema nervioso entero, incluso en los días de más estrés. · ■ DERIVADA de B-ROLL 3**

_copia de «H76c1 B3»_ → renombrar «H76c1 B19»
Nanobanana:
```
Sobre «B-ROLL 3»: el mismo esqueleto en la misma oficina, ahora sentado derecho y tranquilo, tecleando con ganas en la computadora, con una sonrisa. no text. NO BLUR, 9:16.
```
Veo:
```
Static shot. The skeleton types energetically at the computer, upright and calm. No dialogue.
```

**B-ROLL 20 · el frasco Mentra en la mesa del living · OFERTA 1/2 · Hoy Mentra está en tres por dos**, con envío gratis y sesenta días de garantía. · ■ DERIVADA de B-ROLL 12 · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_copia de «H76c1 B12» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B20»
Nanobanana:
```
Sobre «B-ROLL 12»: sin el esqueleto, sólo el frasco de gotero Mentra parado sobre la mesa ratona del mismo living, el frasco llena medio cuadro, luz cálida de tarde. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia. NO BLUR, 9:16.
```
Veo:
```
Slow push in on the Mentra bottle on the coffee table. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

**B-ROLL 21 · el esqueleto hace pulgar arriba con el frasco · OFERTA 1/2 · Si en ese tiempo no ves el cambio, te devolvemos cada peso**. · ■ DERIVADA de B-ROLL 10 · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_copia de «H76c1 B10» + adjuntá `productoMentra.png`_ → renombrar «H76c1 B21»
Nanobanana:
```
Sobre «B-ROLL 10»: el mismo esqueleto de pie en el mismo living, sin el flujo de luz, sonríe y hace pulgar arriba a cámara con una mano, con el frasco de gotero Mentra en la otra. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia. NO BLUR, 9:16.
```
Veo:
```
Static shot. The skeleton smiles and gives a thumbs up, holding the Mentra bottle. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. No dialogue.
```

---

## H76 · c2 · 2 · de NOTICIERO — El pronóstico para tus oídos · NIVEL PRODUCTO (noticiero / pronóstico del clima, VO sobre b-roll)

Referencia **NOTICIERO** · Producto. · **15 CLIPS + VO**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h76/NOTICIERO.jpg`_ — NOTICIERO @ 2,4 s · Hombre mayor sentado en un sillón comiendo de un tazón (plano 1 de 16).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h76/NOTICIERO-P02-RUIDO-BLANCO.jpg`_ — **B-ROLL 2** · máquina de ruido blanco en la mesa de luz · NOTICIERO @ 6,25 s (4,8-7,7 s)

### EL VO — guión del DOC MADRE, verbatim · una sola lectura, corrida (sin «Corte.») · 161 palabras · ≈ 50-62 s · termina en «Mañana puede ser tu primer día.»

```
Último momento. Para todos los que alguna vez dijeron «el pitido ya se me va a pasar», llega un plan de seis semanas que no te pide aparatos de ruido ni pastillas para dormir.

No lleva ni dos minutos por día: gotitas abajo de la lengua, con siete activos que trabajan para tus oídos. Este es el pronóstico para tus oídos al usar Mentra durante las próximas seis semanas.

Semana uno. Probabilidad alta de noches más tranquilas, con la cabeza más quieta hacia el domingo. Semana dos. Mejor descanso y una rutina que ya sale sola, sin pensarla.

Semana tres. Las noches empiezan a sentirse distintas. Semana cuatro. El pitido empieza a bajar. Se esperan comentarios aislados del tipo «¿dormiste bien?».

Semana cinco. Cielo despejado a la hora de dormir. Semana seis. Pitido en segundo plano, sin dudar.

Condiciones de compra. Tres por dos, tres cuotas sin interés, envío gratis y sesenta días de garantía.

Mañana puede ser tu primer día.
```

**Al bajar el audio:** tiene que durar ≈ 50-62 s y terminar en «Mañana puede ser tu primer día.». Si dura bastante menos, ElevenLabs lo cortó: regenerar.

### B-ROLL A GENERAR · 15

**B-ROLL 1 · hombre de 50 en el sillón de noche se toca la oreja · HOOK · Último momento. Para todos los que alguna vez dijeron** «el pitido ya se me va a pasar», llega un plan de seis semanas que no te pide aparatos de ruido ni pastillas para dormir.**

_adjuntá: `h ROBERTO(9).png`_ → renombrar «H76c2 B1»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock: MISMO hombre de la foto adjunta PERO de 50 años, sin canas, buzo gris, sentado en el sillón de noche, luz de tele, se toca la oreja; no mira a cámara, cansado. no text.
```
Veo:
```
Static shot. He sits in the armchair, TV light on his face, and rubs his ear, tired. No dialogue.
```

**B-ROLL 2 · máquina de ruido blanco en la mesa de luz · HOOK · Para todos los que alguna vez dijeron «el pitido ya se me va a pasar», llega un plan de seis semanas **que no te pide aparatos de ruido** ni pastillas para dormir.**

_adjuntá: nada (sólo texto)_ → renombrar «H76c2 B2»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock, plano detalle: una máquina de ruido blanco encendida sobre la mesa de luz de un dormitorio a oscuras, luz azul tenue, nadie en cuadro. no text.
```
Veo:
```
Slow dolly in on the white-noise machine glowing on the nightstand. No dialogue.
```

**B-ROLL 3 · blíster de pastillas para dormir · HOOK · Para todos los que alguna vez dijeron «el pitido ya se me va a pasar», llega un plan de seis semanas que no te pide aparatos de ruido **ni pastillas** para dormir.**

_adjuntá: nada (sólo texto)_ → renombrar «H76c2 B3»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock: primer plano de un blíster de pastillas para dormir sobre la mesa de luz, luz cálida tenue de velador. no text.
```
Veo:
```
— **IMAGEN fija**, no se anima
```

**B-ROLL 4 · tapones para los oídos sobre la almohada · HOOK · Para todos los que alguna vez dijeron «el pitido ya se me va a pasar», llega un plan de seis semanas que no te pide aparatos de ruido ni **pastillas para** dormir.**

_adjuntá: nada (sólo texto)_ → renombrar «H76c2 B4»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock: primer plano de unos tapones para los oídos de espuma naranja apoyados sobre una almohada blanca, luz de mañana, nadie en cuadro. no text.
```
Veo:
```
— **IMAGEN fija**, no se anima
```

**B-ROLL 5 · taza de té de tilo en la mesa de luz · HOOK · Para todos los que alguna vez dijeron «el pitido ya se me va a pasar», llega un plan de seis semanas que no te pide aparatos de ruido ni pastillas **para dormir**.**

_adjuntá: nada (sólo texto)_ → renombrar «H76c2 B5»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock: primer plano de una taza de té de tilo humeante sobre la mesa de luz de noche, luz cálida de velador. no text.
```
Veo:
```
— **IMAGEN fija**, no se anima
```

**B-ROLL 6 · 3D: gotitas abajo de la lengua pasan a la sangre · PRODUCTO 1/4 · No lleva ni dos minutos por día: gotitas abajo de la lengua**, con siete activos que trabajan para tus oídos.**

_adjuntá: nada (sólo texto)_ → renombrar «H76c2 B6»
Nanobanana:
```
Render 3d: animación médica, corte de perfil de la boca, gotitas abajo de la lengua que pasan a los vasos sanguíneos y suben por la sangre en un flujo rojo brillante; fondo azul oscuro. no text.
```
Veo:
```
Slow push in. Drops absorb under the tongue into the vessels and a red flow rises into the bloodstream. No dialogue.
```

**B-ROLL 7 · 3D: las venitas del oído interno se abren · PRODUCTO 1/4 · No lleva ni dos minutos por día: gotitas abajo de la lengua, **con siete activos que trabajan para tus oídos**.**

_adjuntá: nada (sólo texto)_ → renombrar «H76c2 B7»
Nanobanana:
```
Render 3d: animación médica, el oído interno con la cóclea en espiral y venitas rojas finitas que se abren y llevan más sangre, flujo rojo brillante; fondo azul oscuro. no text.
```
Veo:
```
Slow push in. The thin vessels around the cochlea widen and fill with a bright red flow. No dialogue.
```

**B-ROLL 8 · gráfico de pronóstico del clima de 6 semanas · PRODUCTO 1/4 · Este es el pronóstico para tus oídos al usar Mentra durante las próximas seis semanas**.**

_adjuntá: nada (sólo texto)_ → renombrar «H76c2 B8»
Nanobanana:
```
Gráfico animado de pronóstico del clima de noticiero, plano general centrado: globo terráqueo azul a la izquierda, seis íconos de clima en columna a la derecha, de lluvia a sol; fondo azul de estudio de TV. no text.
```
Veo:
```
Static shot. The globe spins slowly while the six weather icons light up one by one, from rain clouds to sun. No dialogue.
```

**B-ROLL 9 · semana 1: él relajado en el sofá · PRODUCTO 2/4 · Semana uno. Probabilidad alta de noches más tranquilas**, con la cabeza más quieta hacia el domingo.**

_adjuntá: `h ROBERTO(9).png`_ → renombrar «H76c2 B9»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock: MISMO hombre de la foto adjunta PERO de 50 años, sin canas, plano medio, buzo gris, recostado en el sofá del living de noche, ojos cerrados, una mano sobre el pecho, tranquilo. no text.
```
Veo:
```
Static shot. He rests on the sofa with his eyes closed, breathing slowly, calm. No dialogue.
```

**B-ROLL 10 · semana 2: él sale al laburo con energía · PRODUCTO 2/4 · Semana dos. Mejor descanso y una rutina que ya sale sola**, sin pensarla.**

_adjuntá: `h ROBERTO(9).png`_ → renombrar «H76c2 B10»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock, plano medio: MISMO hombre de la foto adjunta PERO de 50 años, sin canas, camisa celeste, de pie bajando la escalera a la mañana, saco en la mano, contento; no mira a cámara. no text.
```
Veo:
```
Tracking shot. He walks down the stairs with energy, putting on his jacket. No dialogue.
```

**B-ROLL 11 · semana 3: él apaga el velador y se acuesta tranquilo · PRODUCTO 3/4 · Semana tres. Las noches empiezan a sentirse distintas**.**

_adjuntá: `h ROBERTO(9).png`_ → renombrar «H76c2 B11»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock: MISMO hombre de la foto adjunta PERO de 50 años, sin canas, pijama azul, sentado en la cama de su dormitorio de noche, apaga el velador y se acuesta tranquilo; no mira a cámara. no text.
```
Veo:
```
Static shot. He switches off the bedside lamp and lies down calmly. No dialogue.
```

**B-ROLL 12 · semana 4: él charla con un compañero y sonríen · PRODUCTO 3/4 · Semana cuatro. El pitido empieza a bajar**.**

_adjuntá: `h ROBERTO(9).png`_ → renombrar «H76c2 B12»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock, plano medio: MISMO hombre de la foto adjunta PERO de 50 años, sin canas, camisa clara, de pie en una oficina, café en la mano, charla con un compañero; contentos, mirándose, no a cámara. no text.
```
Veo:
```
Static medium shot. He chats with a coworker in the office, both smiling. No dialogue.
```

**B-ROLL 13 · semana 5: él frente al espejo a la mañana, descansado · PRODUCTO 4/4 · Semana cinco. Cielo despejado a la hora de dormir**.**

_adjuntá: `h ROBERTO(9).png`_ → renombrar «H76c2 B13»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock, plano medio: MISMO hombre de la foto adjunta PERO de 50 años, sin canas, remera blanca, de pie frente al espejo a la mañana, manos apoyadas en el lavatorio, mirando su reflejo, sonriente. no text.
```
Veo:
```
Static shot. He looks at himself in the bathroom mirror, rested, and smiles. No dialogue.
```

**B-ROLL 14 · semana 6: él se ríe en la mesa con sus hijos · PRODUCTO 4/4 · Semana seis. Pitido en segundo plano**, sin dudar.**

_adjuntá: `h ROBERTO(9).png`_ → renombrar «H76c2 B14»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock, plano medio: MISMO hombre de la foto adjunta PERO de 50 años, sin canas, camisa a cuadros, sentado a la mesa al mediodía, riéndose con sus dos hijos adolescentes, feliz; no mira a cámara. no text.
```
Veo:
```
Static medium shot. He laughs at the family table with his two teenage kids. No dialogue.
```

**B-ROLL 15 · celular con la alarma «TU PRIMER DÍA» y el frasco · OFERTA 2/2 · Mañana puede ser tu primer día**. · ■ PRODUCTO MENTRA · adjuntá la foto del frasco**

_adjuntá: `productoMentra.png`_ → renombrar «H76c2 B15»
Nanobanana:
```
ugc, iphone shot. Plano cinematográfico de stock: primer plano de un celular apoyado en la mesa de luz con la alarma de las 07:00 y el texto «TU PRIMER DÍA» (sin las comillas), al lado el frasco de gotero Mentra, luz de mañana. TEXTO SIEMPRE EN ESPAÑOL. La etiqueta del frasco se lee tal cual la foto adjunta, sin comillas: «MENTRA» (M-E-N-T-R-A), «LABS», «SUPLEMENTO ALIMENTARIO LÍQUIDO», «OÍDOS · EQUILIBRIO · DESCANSO», «60 ml», «INDUSTRIA ARGENTINA»; ninguna letra cambia.
```
Veo:
```
— **IMAGEN fija**, no se anima
```

---

## ESTADO DE LOS CONTROLES

### Última corrida de qa_reno (13-11)

- **H76** — TANDA OK, los 5 controles en verde: qa_tanda 8/8 · qa_cruzado sin frases repetidas · qa_prompts_imagen 34/34 · planos_vs_prompts (cada plano de las refs tiene su prompt) · qa_coherencia 2/2. sync_bloques n/a (las 2 piezas son VO).

