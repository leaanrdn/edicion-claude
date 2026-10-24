# MENTRA — R72 / R73 · doc de producción

Las **5 piezas** que replican los videos de referencia **«rehook 1-5»** de los zips de REHOOKS (anuncios de otra marca: parche de hierbas detrás de la oreja). R72 y R73 traen los **mismos 5 archivos** → 5 piezas en total. Los **hN** (winners ya rehookeados) no entran. Guión nuestro: calco de cada referencia cambiando sólo lo de Mentra.

> Gemelo del PDF `MENTRA-R72-R73-PRODUCCION.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Qué se replica** — Cada plano de la referencia = un clip nuestro, en su orden y con su estilo. El parche pasa a ser el **frasco de gotero Mentra** y el argumento de la referencia («la cápsula pasa primero por el estómago; detrás de la oreja la piel es finita») pasa a la **vía sublingual**. La pipeta nunca entra a la boca: gotero afuera junto al mentón o 3D sublingual. Lo nocturno, de día.

**c1, c2 y c3 = el mismo anuncio** — rehook 1, 3 y 4 son EL MISMO video con tres hooks. El cuerpo (5 bloques de voz y 13 clips) se genera **una sola vez** en c1; de c2 y c3 se generan sólo su hook (bloque + clip) y su cierre, con la misma mujer.

**Voz** — c1-c3: voz de la mujer 55 (a-roll generado; se la ve sólo 2 veces). c4: dos mujeres que hablan a cámara (la del auto y la señora de 62). c5: la médica que habla recortada abajo a la derecha (fondo verde croma).

**Sin endcard** — Ninguna de las 5 referencias tiene placa final: todas cierran con un plano del producto, y así quedan.

## LAS 5 PIEZAS

| pieza | referencia | formato | a generar |
|---|---|---|---|
| R72 · c1 | rehook 1 | VO de mujer 55 sobre b-roll (acting, producto, 2D, 3D, split) · se la ve 2 veces a cámara | 7 bloques + 13 clips |
| R72 · c2 | rehook 3 | el cuerpo de c1 con otro hook: mujer acostada con ondas rojas saliendo del oído | 2 bloques + 1 clip |
| R72 · c3 | rehook 4 | el cuerpo de c1 con otro hook: hombre que se pone un tapón en el oído | 2 bloques + 1 clip |
| R72 · c4 | rehook 2 | selfie de reacción en el auto + la señora 62 a cámara + 3D + cierre en el auto con el frasco | 9 bloques + 3 clips |
| R72 · c5 | rehook 5 | médica en PIP (croma) sobre 19 b-rolls con disolvencias · urgencia de promo | 7 bloques + 17 clips |

**Qué es un bloque** — Un bloque = **un clip de Veo de 8 s** con la voz. El relleno (en rojo) va pegado al final del audioline y se corta en edición.

**Qué es un clip** — Un clip = un plano de la referencia: prompt de imagen (Nanobanana) + prompt de Veo, MUDO. «DEL BANCO» no se genera.

**Qué sigue** — Generar imágenes y clips de las 5 piezas (c1 primero: su cuerpo lo usan c2 y c3).

---

## R72 · c1 · 1 · de rehook 1 — «Lo que por fin me funcionó» (VO sobre b-roll)

Referencia **rehook 1** · 35 s · VO sobre b-roll. · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r72/rehook 1.jpg`_ — rehook 1 @ 30 s · la mujer habla a cámara en la silla de oficina (plano 2, 3,4-3,9 s): es nuestro a-roll (su voz va sobre todo el b-roll).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (el a-roll recién entra a los 3,4 s): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r72/rehook 1-P01-OIDO-ROJO.jpg`_ — **c1-P01-OIDO-ROJO** · hook: perfil de mujer con el oído inflamado en rojo · rehook 1 @ 1,7 s (0-3,4 s)

### PROMPT DE IMAGEN (Nanobanana) — OFICINA

```
ugc, iphone shot. Mujer argentina 55 años, lentes finos negros, remera azul, sentada en silla de oficina negra, pared gris clara; de frente, mira a cámara, tranquila. Luz de día. Plano medio a la altura de los ojos. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Oficina | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Oficina | DOLOR | **≈8,4 s** habla · 112 fonemas |
| 3 | Oficina | MECANISMO | **≈8,4 s** habla · 112 fonemas |
| 4 | Oficina | LA PASTILLA + EL GOTERO | **≈8,4 s** habla · 112 fonemas |
| 5 | Oficina | ABSORCIÓN | **≈8,6 s** habla · 114 fonemas |
| 6 | Oficina | PRUEBA | **≈8,4 s** habla · 112 fonemas |
| 7 | Oficina | OFERTA | **≈8,5 s** habla · 113 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Esto es lo que por fin me bajó el tinnitus, después de años. **Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · DOLOR**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Probé el magnesio, el ginkgo en pastilla, media farmacia. Nada le hizo ni cosquillas. **Y te lo digo con conocimiento de causa. Tenelo muy en cuenta.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · MECANISMO**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Resulta que el pitido arranca en el oído interno: a los vasitos que rodean al nervio les falta sangre, y el nervio lo convierte en ruido. **Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · LA PASTILLA + EL GOTERO**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Una pastilla pasa primero por el estómago, y casi nada llega hasta ahí. Lo que me funcionó fue un gotero. Abajo de la lengua la piel es finita. **Es así.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,6 s · ABSORCIÓN**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "El ginkgo biloba, la melisa y otros cinco nutrientes llegan a la sangre por ahí, y el estómago ni se entera. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,4 s · PRUEBA**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Al mes y medio, volví a dormirme enseguida. Esa fue la prueba. **Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. Te lo digo en serio.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,5 s · OFERTA**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Se llama Mentra. Tenés el link abajo, con 60 días de garantía. **Lo digo con total tranquilidad. Lo repito porque importa mucho. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 14

| plano | prompts |
|---|---|
| **c1-P01-OIDO-ROJO** · hook: perfil de mujer con el oído inflamado en rojo · ACTING · entra en [HOOK] · **= MISMA MUJER DEL A-ROLL («Oficina»)** | **Nanobanana:** ugc, iphone shot. Primer plano de perfil: mujer argentina 55 años, lentes, sentada, mano junto a la oreja, molesta, no mira a cámara; detrás de la oreja, un brillo rojo inflamado. Living de día. no text. · **Veo:** Static camera. She presses her fingers near the ear and winces; the red glow behind the ear pulses softly. No dialogue. · _rehook 1 plano 1: de 0,0 a 3,4 · pantalla completa · VIDEO. En edición: rótulo «LO QUE POR FIN ME FUNCIONÓ PARA EL TINNITUS» arriba-centro (y≈0,16, 0-3,2 s, estilo de la ref) + flecha que señala el oído (centro-izq, 0-3,4 s)._ |
| **c1-P03-MAGNESIO** · frasco de magnesio en la mesada · PRODUCT · entra en [DOLOR] | **Nanobanana:** ugc, iphone shot. Pote blanco de cápsulas con etiqueta lisa que dice MAGNESIO, sobre la mesada de una cocina, de frente, llenando medio cuadro. Luz de día, tono neutro. Primer plano a la altura del pote. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera, the bottle stays still; light shifts slightly. No dialogue. · _rehook 1 plano 3: de 3,9 a 4,5 · pantalla completa · VIDEO. Ráfaga de 3 clips rápidos (03-04-05)._ |
| **c1-P04-GINKGO-PASTILLA** · frasco de ginkgo en pastillas en la mesada · PRODUCT · entra en [DOLOR] | **Nanobanana:** ugc, iphone shot. Pote ámbar de pastillas con etiqueta lisa que dice GINKGO, sobre la mesada de una cocina, de frente, llenando medio cuadro. Luz de día, tono neutro. Primer plano a la altura del pote. TEXTO SIEMPRE EN ESPAÑOL. · **Veo:** Static camera, the bottle stays still. No dialogue. · _rehook 1 plano 4: de 4,5 a 5,0 · pantalla completa · VIDEO._ |
| **c1-P05-ALACENA** · mano que abre la alacena llena de suplementos · ACTING · entra en [DOLOR] | **Nanobanana:** ugc, iphone shot. Close-up manos de mujer de pie abriendo una alacena repleta de frascos de suplementos; no mira a cámara, cansada, sólo las manos en cuadro. Luz de día, tono neutro. no text. · **Veo:** Static camera. A hand opens the cabinet door, revealing shelves crowded with supplement bottles. No dialogue. · _rehook 1 planos 5 y 6: de 5,0 a 6,9 · pantalla completa · VIDEO. En 5,9-6,9 (plano 6 de la ref) el mismo clip pasa a B/N con una CRUZ ROJA grande encima (sello, centro, en edición) sobre «Nada le hizo ni cosquillas»._ |
| **c1-P07-2D-OIDO-INTERNO** · infografía 2D: el pitido arranca en el oído interno · 3D DIGITAL · entra en [MECANISMO] | **Nanobanana:** Ilustración 2D plana de infografía: cabeza humana de perfil sobre fondo crema, cerebro en gris y el oído resaltado en rojo con ondas que salen; un rótulo con flecha: «OÍDO INTERNO». TEXTO SIEMPRE EN ESPAÑOL: el rótulo dice EXACTAMENTE eso, sin las comillas; nunca escribir riego, tinnitus, curar ni revertir. · **Veo:** Static camera, slight zoom in. Animated infographic: the red ear pulses and small sound waves ripple outward. No dialogue. · _rehook 1 plano 7: de 6,9 a 9,3 · pantalla completa · VIDEO (2D animado). En la ref la infografía tacha el cerebro; acá el mecanismo se dice por dónde SÍ pasa: se resalta el oído interno._ |
| **c1-P08-CAMA-OREJA-ROJA** · mujer acostada con la zona detrás de la oreja en rojo · ACTING · entra en [MECANISMO] · **= MISMA MUJER DEL A-ROLL («Oficina»)** | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años acostada de costado, de perfil, ojos abiertos, cansada, no mira a cámara; la zona del oído iluminada en rojo. Dormitorio de día, tono apagado. Plano medio cenital. no text. · **Veo:** Static camera. She lies still, blinking; the red glow around her ear pulses slowly. No dialogue. · _rehook 1 plano 8: de 9,3 a 11,3 · pantalla completa · VIDEO. En la ref es de noche → acá de día (la noche se cuenta)._ |
| **c1-P09-3D-NERVIO** · 3D: vasitos con poca sangre alrededor del nervio auditivo · 3D DIGITAL · entra en [MECANISMO] | **Nanobanana:** Render 3d médico: el nervio auditivo dentro del oído interno, rodeado de vasitos finos casi vacíos; el nervio emite chispas rojas. Fondo oscuro azulado, luz cálida. no text. · **Veo:** Slow push-in. Faint blood trickles through the thin vessels; the nerve fires red electrical pulses. No dialogue. · _rehook 1 plano 9: de 11,3 a 13,1 · pantalla completa · VIDEO. Entra con APERTURA (la única transición de la ref, en 11,3)._ |
| **c1-P10-3D-PASTILLA** · 3D: la pastilla baja al estómago y se disuelve · 3D DIGITAL · entra en [LA PASTILLA + EL GOTERO] | **Nanobanana:** Render 3d médico: una pastilla blanca bajando por el esófago translúcido hacia el estómago lleno de ácido burbujeante. Cuerpo semitransparente, fondo azul oscuro. no text. · **Veo:** Tracking shot down the esophagus: the pill drops into the stomach acid and dissolves into fizzing fragments. No dialogue. · _rehook 1 plano 10: de 13,1 a 17,2 · pantalla completa · VIDEO · 4,1 s en la ref → tope 4 s de b-roll: si no entra, acelerar hasta 1,07×._ |
| **c1-P12-GOTERO-MENTON** · hombre con el gotero afuera junto al mentón · ACTING · entra en [LA PASTILLA + EL GOTERO] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años de pie, de perfil, sostiene la pipeta de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada, cabeza derecha, sereno, no mira a cámara. Baño de día. Primer plano. · **Veo:** Static camera. He holds the pink-filled dropper beside his chin, mouth closed, head straight; no drops fall. No dialogue. · _rehook 1 plano 12: de 18,5 a 20,6 · pantalla completa · VIDEO · sobre «Abajo de la lengua la piel es finita». En la ref se pega el parche detrás de la oreja con flechas rojas → acá el gotero AFUERA junto al mentón (la pipeta nunca entra a la boca); flechas rojas en edición._ |
| **c1-P13-SPLIT-SUBLINGUAL** · split: arriba 3D sublingual, abajo la etiqueta del frasco · 3D DIGITAL · entra en [ABSORCIÓN] | **Nanobanana:** Render 3d médico: gotas rosas debajo de la lengua atraviesan la mucosa finita y entran a los vasos sanguíneos que brillan. Corte lateral de la boca, fondo azul oscuro. no text. · **Veo:** Slow push-in. Pink drops seep through the thin tissue under the tongue into glowing blood vessels. No dialogue. · _rehook 1 plano 13: de 20,6 a 26,7 · PANTALLA DIVIDIDA horizontal (mitad de arriba este 3D; mitad de abajo c1-P13b, la etiqueta). 6,1 s en la ref → cada mitad ≤4 s de un mismo clip: si no alcanza, la mitad de arriba encadena el 3D sublingual del banco (`sublingual/`)._ |
| **c1-P13b-ETIQUETA** · split abajo: manos que giran el frasco y muestran la etiqueta · PRODUCT · entra en [ABSORCIÓN] | **Nanobanana:** ugc, iphone shot. Close-up manos de persona girando un frasco de gotero Mentra para mostrar la etiqueta con la composición, sobre una mesa de madera clara. Luz de día. Cámara cenital cercana. · **Veo:** Static top-down camera. The hands slowly rotate the Mentra bottle to show the back label. No dialogue. · _rehook 1 plano 13 (mitad de abajo): de 20,6 a 26,7 · en la ref es el folleto de instrucciones del competidor; acá la etiqueta del frasco._ |
| **c1-P14-FRASCO-SONRIE** · mujer sonriente con el frasco junto a la cara · ACTING · entra en [PRUEBA] · **= MISMA MUJER DEL A-ROLL («Oficina»)** | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años, lentes finos, de pie en su living, de tres cuartos, sostiene un frasco de gotero Mentra junto a la cara, sonríe aliviada, no mira a cámara. Luz de día cálida. Plano medio corto. · **Veo:** Static camera. She smiles and gently shows the bottle near her cheek. No dialogue. · _rehook 1 plano 14: de 26,7 a 27,7 · pantalla completa · VIDEO · sobre «Al mes y medio». Círculo blanco alrededor del frasco en edición (en la ref, alrededor del parche)._ |
| **c1-P15-SIESTA** · mujer que duerme tranquila (siesta de día) · ACTING · entra en [PRUEBA] · **= MISMA MUJER DEL A-ROLL («Oficina»)** | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años dormida de costado en su cama, serena, ojos cerrados, no mira a cámara. Dormitorio de día con cortinas claras, luz suave, tono cálido. Plano medio desde el costado de la cama. no text. · **Veo:** Static camera. She sleeps peacefully, breathing slowly. No dialogue. · _rehook 1 plano 15: de 27,7 a 29,4 · pantalla completa · VIDEO · sobre «volví a dormirme enseguida». En la ref de noche → siesta de día._ |
| **c1-P17-POV-CIERRE** · cierre: POV manos con el frasco sobre la mesada · PRODUCT · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. POV de mujer de pie ante la mesada de mármol blanco: sostiene el frasco de gotero Mentra junto a su caja; plano abierto; no mira a cámara, contenta. Luz de día. · **Veo:** Handheld POV, slight sway. The hands lift the Mentra bottle next to its box and hold it toward the lens. No dialogue. · _rehook 1 plano 17: de 30,9 a 35,4 · pantalla completa · VIDEO · sobre el CTA. Cierra la pieza (la ref no tiene endcard). También es el cierre de c2 y c3._ |

### B-ROLL DEL BANCO (no se genera) · 1

| plano | clip del banco |
|---|---|
| **c1-P11-POV-FRASCO** · POV: manos con el frasco Mentra en la cocina · PRODUCT · entra en [LA PASTILLA + EL GOTERO] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` (6.0 s) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina · _rehook 1 plano 11: de 17,2 a 18,5 · pantalla completa · VIDEO · sobre «Lo que me funcionó fue un gotero». Flecha blanca que señala el frasco en edición (centro, como la ref)._ |

---

## R72 · c2 · 2 · de rehook 3 — «¿Por qué nadie me dijo esto antes?» (VO sobre b-roll, cuerpo de c1)

Referencia **rehook 3** · 34 s · el cuerpo de c1. · **2 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r72/rehook 3.jpg`_ — rehook 3 @ 29 s · la misma mujer a cámara (plano 2, 2,1-2,5 s): es el a-roll de c1 (imagen «Oficina»).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r72/rehook 3-P01-ONDAS-ROJAS.jpg`_ — **c2-P01-ONDAS-ROJAS** · hook: mujer acostada con ondas rojas que salen del oído · rehook 3 @ 1,05 s (0-2,1 s)

### PROMPT DE IMAGEN (Nanobanana) — OFICINA

```
ugc, iphone shot. Mujer argentina 55 años, lentes finos negros, remera azul, sentada en silla de oficina negra, pared gris clara; de frente, mira a cámara, tranquila. Luz de día. Plano medio a la altura de los ojos. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 2 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Oficina | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Oficina | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "¿Por qué nadie me dijo esto antes? **Esto lo tendría que saber todo el mundo. Es una de esas cosas que conviene saber. Eso es lo que quiero que entiendas.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · OFERTA**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Tenés el link abajo. 60 días de garantía. Probá un frasco. **Y te lo digo con conocimiento de causa. Es algo que casi nadie te explica. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 1

| plano | prompts |
|---|---|
| **c2-P01-ONDAS-ROJAS** · hook: mujer acostada con ondas rojas que salen del oído · ACTING · entra en [HOOK] · **= MISMA MUJER DEL A-ROLL («Oficina»)** | **Nanobanana:** ugc, iphone shot. Mujer argentina 55 años acostada boca arriba, de perfil, ojos abiertos, agobiada, no mira a cámara; ondas sonoras rojas salen de su oído. Dormitorio de día, cortinas cerradas, tono apagado. Plano medio desde arriba. no text. · **Veo:** Static camera. Red sound-wave rings pulse out of her ear while she stares at the ceiling. No dialogue. · _rehook 3 plano 1: de 0,0 a 2,1 · pantalla completa · VIDEO. En la ref, el hook va como texto arriba (y≈0,12) con el estilo del subtítulo de la ref: «¿POR QUÉ NADIE ME DIJO ESTO ANTES?». Después sigue el cuerpo de c1 (desde el a-roll «Probé»)._ |

---

## R72 · c3 · 3 · de rehook 4 — «Para los que la pelean» (VO sobre b-roll, cuerpo de c1)

Referencia **rehook 4** · 37 s · el cuerpo de c1. · **2 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r72/rehook 4.jpg`_ — rehook 4 @ 30 s · la misma mujer a cámara (plano 2, 3,3-3,7 s): es el a-roll de c1 (imagen «Oficina»).

### CLIPS SUPERIMPORTANTES · primeros 7 s, el a-roll todavía NO narra

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r72/rehook 4-P01-TAPON.jpg`_ — **c3-P01-TAPON** · hook: hombre que se pone un tapón en el oído, molesto · rehook 4 @ 1,65 s (0-3,3 s)

### PROMPT DE IMAGEN (Nanobanana) — OFICINA

```
ugc, iphone shot. Mujer argentina 55 años, lentes finos negros, remera azul, sentada en silla de oficina negra, pared gris clara; de frente, mira a cámara, tranquila. Luz de día. Plano medio a la altura de los ojos. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 2 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Oficina | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Oficina | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Para los que la pelean con este zumbido en el oído, esto es lo que a mí me ayudó. **Esto lo tendría que saber todo el mundo. Es más común de lo que parece.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · OFERTA**
```
[UGC, FEMALE, 55, ARGENTINIAN.] Audioline: "Se llama Mentra. Tiene 60 días de garantía, y por eso me animé a probarlo. El link está abajo. **Es una de esas cosas que conviene saber. Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 1

| plano | prompts |
|---|---|
| **c3-P01-TAPON** · hook: hombre que se pone un tapón en el oído, molesto · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Hombre argentino 55 años sentado en el sillón del living, de perfil, se mete un tapón rojo en el oído, ceño fruncido, molesto, no mira a cámara. Luz de día, tono apagado. Primer plano. no text. · **Veo:** Static camera. He pushes a red earplug into his ear with a pained frown. No dialogue. · _rehook 4 plano 1: de 0,0 a 3,3 · pantalla completa · VIDEO. Flecha al oído en edición (centro, 0-3,3 s, como la ref); el hook va como texto arriba (y≈0,16): «PARA LOS QUE LA PELEAN CON EL ZUMBIDO EN EL OÍDO». Después sigue el cuerpo de c1._ |

---

## R72 · c4 · 4 · de rehook 2 — «Señora, si te encuentro, te doy el abrazo más grande» (talking-head)

Referencia **rehook 2** · 55 s · dos mujeres que hablan. · **9 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r72/rehook 2.jpg`_ — rehook 2 @ 3 s · la mujer del auto reacciona y habla, con la señora en el recuadro de abajo (plano 1): es nuestro a-roll «Auto».

### REFERENCIA · la señora

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r72/rehook 2-senora.jpg`_ — rehook 2 @ 10 s · la señora de 62 habla a cámara a la mesa (plano 2, 6,2-15,8 s): es nuestro a-roll «Mesa».

### PROMPT DE IMAGEN (Nanobanana) — AUTO

```
ugc, iphone selfie shot. Mujer argentina 40 años, buzo blanco con capucha, sentada en el asiento de un auto estacionado, cinturón puesto; de frente, mira a cámara, emocionada y sonriente. Luz de día. Plano cercano, brazo extendido. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — MESA

```
ugc, iphone shot. Mujer argentina 62 años, lentes finos, pelo corto canoso, suéter beige, sentada a la mesa del comedor; de frente, mira a cámara, serena. Luz de día. Plano medio, lente a la altura de los ojos. no text.
```

### PROMPT DE IMAGEN (Nanobanana) — MESAFRASCO · derivada

```
Sobre «Mesa»: frasco de gotero Mentra en mano.
```

### PROMPT DE IMAGEN (Nanobanana) — AUTOFRASCO · derivada

```
Sobre «Auto»: frasco de gotero Mentra en mano.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 9 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | Auto | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | Mesa | LA EDAD | **≈8,7 s** habla · 116 fonemas |
| 3 | Mesa | DOLOR | **≈8,4 s** habla · 112 fonemas |
| 4 | Mesa | LA NOCHE + RESIGNACIÓN | **≈8,5 s** habla · 113 fonemas |
| 5 | Mesa | EL GIRO | **≈8,4 s** habla · 112 fonemas |
| 6 | Mesa | LA VÍA | **≈8,8 s** habla · 117 fonemas |
| 7 | Mesa | PRODUCTO | **≈8,6 s** habla · 115 fonemas |
| 8 | Mesa | REMATE | **≈8,4 s** habla · 112 fonemas |
| 9 | Mesa | OFERTA | **≈8,7 s** habla · 116 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC SELFIE SHOT, FEMALE, 40, ARGENTINIAN.] Audioline: "Escuchá lo que dijo esta señora sobre el tinnitus. Señora, si algún día te encuentro, te doy el abrazo más grande. **Lo repito porque importa mucho.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,7 s · LA EDAD**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "Tengo 62. Hace tres años que me sonaba un pitido en los dos oídos que ningún médico me podía apagar. **Esto lo tendría que saber todo el mundo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,4 s · DOLOR**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "El otorrino no me pudo ayudar. Probé suplementos, magnesio, ginkgo en pastilla, de todo. **Es una de esas cosas que conviene saber. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,5 s · LA NOCHE + RESIGNACIÓN**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "Me quedaba despierta a las dos de la mañana, esperando que amaneciera. En algún momento dejás de buscar. Te decís: bueno, ahora es así. **Ojo con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,4 s · EL GIRO**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "Hasta que me enteré de que lo único que nunca había probado no era una pastilla. **Y te lo digo con conocimiento de causa. Mirá lo que te estoy diciendo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,8 s · LA VÍA**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "La piel de abajo de la lengua es muy fina. Pasa directo a la sangre, sin digestión de por medio y sin demora. Y trabaja mientras vos seguís con tu vida." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,6 s · PRODUCTO**
```
[UGC, FEMALE, 62, ARGENTINIAN.] Audioline: "No sabía que eso existía. Es un gotero de nutrientes naturales. Te ponés unas gotitas abajo de la lengua y listo. Ese es el camino. Se llama Mentra." Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**8 · ≈8,4 s · REMATE**
```
[UGC SELFIE SHOT, FEMALE, 40, ARGENTINIAN.] Audioline: "Este es el gotero del que habla ella. Unas gotitas abajo de la lengua, y se absorbe por la sangre sin pasar por el estómago. **No lo tomes a la ligera.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

**9 · ≈8,7 s · OFERTA**
```
[UGC SELFIE SHOT, FEMALE, 40, ARGENTINIAN.] Audioline: "Si algo de esto te suena, tenés el link abajo. **Es algo que casi nadie te explica. Eso es lo que quiero que entiendas. Y esto le pasa a muchísima gente. Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. SIEMPRE camara sostenido con mano izquierda. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 3

| plano | prompts |
|---|---|
| **c4-P03-DESPIERTA** · la señora despierta en la cama, sin poder dormir · ACTING · entra en [LA NOCHE + RESIGNACIÓN] · **= MISMA MUJER DEL A-ROLL («Mesa»)** | **Nanobanana:** ugc, iphone shot. Mujer argentina 62 años, pelo corto canoso, acostada boca arriba con los ojos abiertos, cansada, mira al techo, no mira a cámara. Dormitorio de día con cortinas cerradas, penumbra cálida. Plano medio desde arriba. no text. · **Veo:** Static camera. She lies awake, sighs and turns her head toward the window. No dialogue. · _rehook 2 plano 3: de 15,8 a 19,2 · pantalla completa · VIDEO · entra y sale con DISOLVENCIA (15,5 y 19,0, como la ref). En la ref de noche → cortinas cerradas de día (la noche se cuenta)._ |
| **c4-P05-3D-SUBLINGUAL** · 3D: gotas abajo de la lengua que pasan a la sangre · 3D DIGITAL · entra en [LA VÍA] | **Nanobanana:** Render 3d médico: corte lateral de la boca, gotas rosas debajo de la lengua atraviesan la mucosa finita y entran a los vasos sanguíneos. Fondo azul oscuro, luz cálida. no text. · **Veo:** Slow push-in. Pink drops seep through the thin tissue under the tongue into the bloodstream. No dialogue. · _rehook 2 plano 5 (1.ª mitad): de 27,4 a 31,5 · pantalla completa · VIDEO. La ref sostiene el 3D 8,3 s → dos clips de ≤4 s (P05 + P05b)._ |
| **c4-P05b-3D-SANGRE** · 3D: los nutrientes viajan por la sangre hasta el oído · 3D DIGITAL · entra en [LA VÍA] | **Nanobanana:** Render 3d médico: partículas rosas viajan por un vaso sanguíneo luminoso hasta el oído interno, que se ilumina suave. Cuerpo semitransparente, fondo azul oscuro. no text. · **Veo:** Tracking shot along the glowing vessel, following pink particles up to the inner ear. No dialogue. · _rehook 2 plano 5 (2.ª mitad): de 31,5 a 35,7 · pantalla completa · VIDEO._ |

---

## R72 · c5 · 5 · de rehook 5 — «Más de 50 y no para: última oportunidad» (médica en PIP sobre b-roll)

Referencia **rehook 5** · 44 s · médica en PIP sobre b-roll. · **7 CLIPS**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-r72/rehook 5.jpg`_ — rehook 5 @ 1,5 s · la médica recortada abajo a la derecha sobre el b-roll (plano 1): es nuestro a-roll «MedicaCroma» (fondo verde para recortarla).

### PROMPT DE IMAGEN (Nanobanana) — MEDICACROMA

```
ugc, iphone shot. Médica argentina 45 años, lentes finos, guardapolvo blanco, de pie ante pared lisa verde croma; de frente, mira a cámara, sonriente. Luz pareja. Plano medio de la cintura para arriba. no text.
```

### ÍNDICE DE BLOQUES DE GUIÓN · 7 clips

| # | lo dice | etiqueta | duración |
|---|---|---|---|
| 1 | MedicaCroma | HOOK | **≈8,4 s** habla · 112 fonemas |
| 2 | MedicaCroma | LA PROMO | **≈8,4 s** habla · 112 fonemas |
| 3 | MedicaCroma | ÚLTIMA OPORTUNIDAD | **≈8,5 s** habla · 113 fonemas |
| 4 | MedicaCroma | DOLOR | **≈8,4 s** habla · 112 fonemas |
| 5 | MedicaCroma | LA VÍA | **≈8,5 s** habla · 113 fonemas |
| 6 | MedicaCroma | URGENCIA | **≈8,5 s** habla · 113 fonemas |
| 7 | MedicaCroma | OFERTA | **≈8,4 s** habla · 112 fonemas |

### BLOQUES DE PRODUCCIÓN (= bloque Veo 3.1) · listos para copiar

**1 · ≈8,4 s · HOOK**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Si tenés más de 50 y ese zumbido en el oído no para, no sigas de largo. Esto vale la pena. **Esto lo tendría que saber todo el mundo. Tal cual.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**2 · ≈8,4 s · LA PROMO**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "La promo de Mentra termina en unos minutos, y todavía estás a tiempo de aprovecharla. **Esto lo tendría que saber todo el mundo. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**3 · ≈8,5 s · ÚLTIMA OPORTUNIDAD**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Puede ser tu última oportunidad de conseguir la mejor oferta que tuvimos en el gotero. **Y te lo digo con conocimiento de causa. Es así, de verdad.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**4 · ≈8,4 s · DOLOR**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Si ese zumbido constante no te deja dormir o te cuesta concentrarte de día, sé lo frustrante que es. **Es algo que casi nadie te explica. Te juro.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**5 · ≈8,5 s · LA VÍA**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Se toma en gotas, debajo de la lengua, como parte de tu rutina de todos los días. Si estabas buscando algo para probar, este es el momento. **Así es.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**6 · ≈8,5 s · URGENCIA**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "La oferta sigue unas horas más, así que aprovechala mientras puedas. No dejes que otra noche con ese pitido te quite la tranquilidad. **Quedate con esto.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

**7 · ≈8,4 s · OFERTA**
```
[UGC, FEMALE, 45, ARGENTINIAN.] Audioline: "Estamos en la cuenta regresiva. Tocá el link de abajo y pedilo antes de que termine la promo. **Es una de esas cosas que conviene saber. Clarísimo.**" Expresiones: tono tranquilo, gesticula activamente con manos. ACCENT: Argentinian Spanish (Rioplatense), voseo, acento porteño natural. encuadre fijo. misma imagen exacta. audio sin microfono, voz no aislada.
```

### RELLENO

Lo que va en **rojo** es **relleno**: el motor lo dice para no estirar la voz y **se corta en edición**. No es guión: no se sube a subtítulos ni queda en el video.

### B-ROLL A GENERAR · 17

| plano | prompts |
|---|---|
| **c5-P01-SOFA-OIDOS** · mujer en el sofá tapándose los oídos · ACTING · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. Mujer argentina 58 años sentada en el sofá del living, de frente, se tapa los oídos con las dos manos, ojos cerrados, angustiada, no mira a cámara. Luz de día, tono frío. Plano medio. no text. · **Veo:** Static camera. She presses both hands over her ears and shakes her head slowly. No dialogue. · _rehook 5 plano 1: de 0,0 a 3,2 · pantalla completa · VIDEO · la médica en PIP encima, abajo a la derecha (todos los planos de c5)._ |
| **c5-P02-SACA-FRASCO** · POV: manos que sacan el frasco de la caja · PRODUCT · entra en [HOOK] | **Nanobanana:** ugc, iphone shot. POV de mujer sentada en el sofá: sus manos sacan un frasco de gotero Mentra de la caja abierta sobre su falda; no mira a cámara, contenta. Living de día, tono cálido. · **Veo:** Handheld POV. The hands slide the Mentra bottle out of its box. No dialogue. · _rehook 5 plano 2: de 3,2 a 4,8 · VIDEO · disolvencia corta de entrada (como la ref)._ |
| **c5-P03-GOTERO-MENTON** · mujer con el gotero afuera junto al mentón · ACTING · entra en [LA PROMO] | **Nanobanana:** ugc, iphone shot. Mujer argentina 58 años de pie, de perfil, sostiene la pipeta de un frasco de gotero Mentra con líquido rosa junto al mentón, boca cerrada, cabeza derecha, tranquila, no mira a cámara. Baño de día. Primer plano. · **Veo:** Static camera. She holds the pink-filled dropper beside her chin, mouth closed; no drops fall. No dialogue. · _rehook 5 plano 3: de 4,8 a 6,9 · VIDEO. En la ref se pega el parche → acá el gotero afuera (la pipeta nunca entra a la boca)._ |
| **c5-P04-VARIOS-FRASCOS** · manos que sacan varios frascos de una caja · PRODUCT · entra en [LA PROMO] | **Nanobanana:** ugc, iphone shot. Close-up manos de persona sacando tres frascos de gotero Mentra de una caja de envío sobre una mesa de madera. Luz de día, tono cálido. Cámara cenital cercana. · **Veo:** Static top-down camera. The hands take three Mentra bottles out of a shipping box and line them up. No dialogue. · _rehook 5 plano 4: de 6,9 a 9,1 · VIDEO. En la ref vuelcan los parches del paquete._ |
| **c5-P05-GOTA-ROSA** · close-up: la pipeta con una gota rosa en la punta · PRODUCT · entra en [LA PROMO] | **Nanobanana:** ugc, iphone shot. Macro: mano de mujer de pie sostiene la pipeta de un frasco de gotero Mentra con una gota rosa en la punta; no mira a cámara, tranquila, sólo la mano en cuadro. Luz de día. · **Veo:** Macro static shot. The pink drop swells at the tip of the dropper and catches the light. No dialogue. · _rehook 5 plano 5: de 9,1 a 10,9 · VIDEO._ |
| **c5-P06-CENITAL-FRASCOS** · cenital: frascos y cajas Mentra en la mesa · PRODUCT · entra en [ÚLTIMA OPORTUNIDAD] | **Nanobanana:** ugc, iphone shot. Plano cenital: tres frascos de gotero Mentra con sus cajas sobre una mesa de madera clara. Luz de día, tono cálido. · **Veo:** Slow push-in from above over the bottles. No dialogue. · _rehook 5 plano 6: de 10,9 a 15,4 · VIDEO · 4,5 s en la ref → tope 4 s: acelerar hasta 1,07× o cortar en 4 s._ |
| **c5-P07-HOMBRE-CAMA** · hombre acostado que no puede dormir · ACTING · entra en [DOLOR] | **Nanobanana:** ugc, iphone shot. Hombre argentino 60 años acostado boca arriba con los ojos abiertos, cansado, mano en la frente, no mira a cámara. Dormitorio de día con cortinas cerradas, tono apagado. Plano medio desde arriba. no text. · **Veo:** Static camera. He lies awake, rubs his forehead and exhales. No dialogue. · _rehook 5 plano 7: de 15,4 a 18,0 · VIDEO. En la ref de noche → cortinas cerradas de día._ |
| **c5-P08-VENTANA-OREJA** · hombre en la ventana tocándose la oreja, molesto · ACTING · entra en [DOLOR] | **Nanobanana:** ugc, iphone shot. El mismo hombre argentino 60 años de pie junto a la ventana del living, de perfil, se toca la oreja, molesto, no mira a cámara. Luz de día, tono frío. Plano medio. no text. · **Veo:** Static camera. He rubs his ear and looks out the window, annoyed. No dialogue. · _rehook 5 plano 8: de 18,0 a 20,0 · VIDEO · mismo hombre del clip 07, otro lugar de la casa (prompt completo)._ |
| **c5-P10-3D-SUBLINGUAL** · 3D: gotas abajo de la lengua · 3D DIGITAL · entra en [LA VÍA] | **Nanobanana:** Render 3d médico: corte lateral de la boca, gotas rosas caen debajo de la lengua y entran a los vasos sanguíneos que brillan. Fondo azul oscuro. no text. · **Veo:** Slow push-in. Pink drops land under the tongue and seep into glowing vessels. No dialogue. · _rehook 5 plano 10: de 21,7 a 25,0 · VIDEO · sobre «unas gotitas abajo de la lengua». En la ref, la demostración del parche detrás de la oreja → el 3D sublingual (el banco tiene `sublingual/the_drops_absorb_und_1783638239184.mp4`)._ |
| **c5-P11-PAREJA-SIESTA** · pareja que duerme tranquila (siesta) · ACTING · entra en [LA VÍA] | **Nanobanana:** ugc, iphone shot. Pareja argentina de 60 años dormida en su cama, él de costado sereno junto a ella, ojos cerrados, no miran a cámara. Dormitorio de día con cortinas claras, luz suave, tono cálido. Plano medio. no text. · **Veo:** Static camera. The couple sleeps peacefully, breathing slowly. No dialogue. · _rehook 5 plano 11: de 25,0 a 26,9 · VIDEO. En la ref de noche → siesta de día._ |
| **c5-P12-DEJA-FRASCO** · manos que dejan el frasco sobre la mesa · PRODUCT · entra en [LA VÍA] | **Nanobanana:** ugc, iphone shot. Vista lateral a ras de la mesa: mano de mujer de pie apoya un frasco de gotero Mentra junto a su caja abierta, mesa de madera oscura; no mira a cámara, tranquila. Luz de tarde. · **Veo:** Static camera. The hands set the Mentra bottle down next to its box. No dialogue. · _rehook 5 plano 12: de 26,9 a 28,7 · VIDEO._ |
| **c5-P14-PRODUCTO** · producto: el frasco Mentra llenando el cuadro · PRODUCT · entra en [URGENCIA] | **Nanobanana:** Close-up de producto: frasco de gotero Mentra de pie sobre una superficie clara, llenando el cuadro, de frente al lente, fondo cálido desenfocado. Luz de estudio suave. · **Veo:** Slow orbit around the bottle. No dialogue. · _rehook 5 plano 14: de 29,6 a 32,7 · VIDEO._ |
| **c5-P15-MUJER-FRASCO** · mujer sonriente que muestra el frasco a cámara · ACTING · entra en [URGENCIA] | **Nanobanana:** ugc, iphone shot. Close-up: mujer argentina 58 años de pie en su living, de frente, sonríe contenta y acerca un frasco de gotero Mentra al lente, el frasco llena medio cuadro; mira a cámara. Luz de día cálida. · **Veo:** Static camera. She smiles and lifts the bottle toward the lens, mouth closed. No dialogue. · _rehook 5 plano 15: de 32,7 a 34,4 · VIDEO. Mira a cámara pero NO habla (boca cerrada)._ |
| **c5-P16-CAMA-FRUSTRADO** · hombre sentado en la cama, frustrado · ACTING · entra en [URGENCIA] · **= SOBRE LA IMAGEN «c5-P07-HOMBRE-CAMA»** | **Nanobanana:** Sobre «c5-P07-HOMBRE-CAMA»: el mismo hombre sentado en el borde de la cama, se frota la cara con las dos manos, frustrado. · **Veo:** Static camera. He sits on the edge of the bed and rubs his face, frustrated. No dialogue. · _rehook 5 plano 16: de 34,4 a 36,3 · VIDEO · mismo dormitorio y hombre del clip 07._ |
| **c5-P17-SILLON-RELAJADA** · mujer relajada en un sillón junto a la ventana · ACTING · entra en [URGENCIA] | **Nanobanana:** ugc, iphone shot. Mujer argentina 58 años sentada relajada en un sillón junto a una ventana con plantas, de perfil, ojos cerrados, en calma, no mira a cámara. Luz de día cálida. Plano medio. no text. · **Veo:** Static camera. She breathes deeply with eyes closed; curtains sway gently. No dialogue. · _rehook 5 plano 17: de 36,3 a 37,8 · VIDEO. En la ref, un banco junto a un lago → interior (nada de exteriores)._ |
| **c5-P18-MESA-MADERA** · frasco y caja Mentra sobre la mesa de madera · PRODUCT · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. Frasco de gotero Mentra junto a su caja sobre una mesa de madera, de frente, fondo de comedor desenfocado. Luz de día, tono cálido. Primer plano a la altura de la mesa. · **Veo:** Slow push-in toward the bottle and box. No dialogue. · _rehook 5 plano 18: de 37,8 a 39,4 · VIDEO._ |
| **c5-P19-MARMOL** · cierre: frasco Mentra sobre la mesada de mármol · PRODUCT · entra en [OFERTA] | **Nanobanana:** ugc, iphone shot. Frasco de gotero Mentra con su caja sobre una mesada de mármol blanco, de frente, cocina luminosa desenfocada detrás. Luz de día. Primer plano a la altura de la mesada. · **Veo:** Slow push-in toward the bottle. No dialogue. · _rehook 5 plano 19: de 39,4 a 43,8 · VIDEO · cierra la pieza (la ref no tiene endcard); 4,4 s → tope 4 s._ |

### B-ROLL DEL BANCO (no se genera) · 2

| plano | clip del banco |
|---|---|
| **c5-P09-FRASCO-FRENTE** · mano con el frasco de frente a cámara · PRODUCT · entra en [DOLOR] | **DEL BANCO (no se genera):** `frasco/real/r69-ad1_hand-turning-dropper-bottle.mp4` (6.0 s) — una mano sostiene un frasco ámbar de suplemento Mentra Labs frente a un fondo de plantas en una cocina · _rehook 5 plano 9: de 20,0 a 21,7 · VIDEO._ |
| **c5-P13-COCINA-FRASCO** · manos con el frasco en la cocina · PRODUCT · entra en [LA VÍA] | **DEL BANCO (no se genera):** `otros/varios/r67-c6_7asd.mp4` (6.016 s) — una mujer de mediana edad examina la etiqueta de un pequeño frasco ámbar con gotero en una cocina · _rehook 5 plano 13: de 28,7 a 29,6 · VIDEO._ |

---

## ESTADO DE LOS CONTROLES

### En verde (qa_reno, 05-10)

- **R72** — qa_tanda 8/8 · qa_cruzado · sync_bloques 27/27 · qa_prompts_imagen · consistencia_reglas · planos_vs_prompts (cada plano de rehook 1-5 con su prompt o declarado) · qa_coherencia 5/5.

