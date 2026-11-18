# MENTRA — H70-10S · prompts para Google Omni

Las mismas piezas del doc de 10 s, con **un prompt único por plano** (imagen + video) para generar en Omni.

> Gemelo del PDF `MENTRA-H70-10S-OMNI.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Cómo se usa** — Un prompt = un clip. **Adjuntar la foto del frasco Mentra** en todo prompt que lo nombre. A-roll con persona: el **bloque Veo 3.1 de 10 s** tal cual, sólo el prompt del avatar (sin imagen). Pizarra y b-roll: prompt Omni (imagen + video). Pizarra/a-roll: seguí los **PASOS** en orden: cada imagen y, enseguida, sus videos.

**Texto** — Lo que va entre comillas en el a-roll es el texto del cliente, verbatim; el relleno del final se corta en edición.

**No se genera** — El b-roll que sale del banco y las endcards (se reciclan).

---

## H70 · c2 · 2 · de P03 — Cinco efectos dibujados en pizarra · NIVEL PROBLEMA (PIZARRA FACELESS: sólo l

6 bloques de 10 s · 6 escenas · **OMNI**

### REFERENCIA

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/P03.jpg`_ — P03 @ 0,5 s · close-up manos de persona sosteniendo un círculo con bolígrafo blanco sobre superficie blanca, fondo blanco (plano 1 de 31).

### CLIPS SUPERIMPORTANTES · primeros 7 s, cargan el hook solos

Estos clips abren el video **solos** (la pieza no tiene a-roll que hable: el hook lo cargan ellos): todo el impacto de los primeros 7 s depende de ellos. Frame de la referencia de cada uno.

_imagen: `C:/Users/user/Downloads/EdicionClaude/analisis/_img-h70/P03-P03-MUNECO-OREJA.jpg`_ — **c2-P03-MUNECO-OREJA** · muñequito de palitos con rayitas en la oreja · P03 @ 5,45 s (1,4-9,5 s)

### GUIÓN · el orden del video · 6 bloques

Así queda el video, de arriba abajo (sin el relleno). Más abajo, los **PASOS en el orden en que se generan**: cada imagen y, enseguida, los videos que salen de ella.

| # | parte del guión | arranca de | lo que dice |
|---|---|---|---|
| **1** | **HOOK** | Pizarra en blanco (imagen madre) | El zumbido en el oído te hace cinco cosas sin que lo sepas, dormir mal, saltar por cualquier cosa, perder el hilo de las charlas, todo tiene que ver con esto. Te cuento qué está pasando adentro. |
| **2** | **DOLOR 1/2** | último cuadro del bloque 1 (lo sacás en Flow) | El primero es que te despierta de madrugada. El segundo es que saltás por cualquier cosa. El tercero es que en la mesa perdés el hilo de la charla. |
| **3** | **DOLOR 2/2** | último cuadro del bloque 2 (lo sacás en Flow) | El cuarto es que no podés estar sin la tele prendida. Y el quinto, que es el peor, es que te dijeron tantas veces que te acostumbres que casi te resignaste. |
| **4** | **SEMILLA DE CONSECUENCIA** | Pizarra en blanco (imagen madre) | Y ojo, que una cosa trae la otra. Dormís mal, al otro día estás más nervioso, y así lo escuchás todavía más fuerte. Pero la buena noticia es que el zumbido en el oído se puede revertir. |
| **5** | **PRUEBA SOCIAL + OFERTA** | Pizarra en blanco (imagen madre) | Y ya hay más de cinco mil personas en Argentina que usan Mentra para bajarlo. Si no hacés nada, esta noche va a ser una más con ese pitido en el oído. |
| **6** | **OFERTA** | Pizarra en blanco (imagen madre) | Pero no te tenés que acostumbrar. Así que tocá el link de acá abajo y fijate cómo lo hicieron. |

### PASO 1 · IMAGEN «Pizarra en blanco» → 4 video(s): bloque(s) 1, 4, 5, 6

Generá esta imagen y, con ella adjunta, los videos de este paso. El bloque 6 lleva **además la imagen del gotero MENTRA LABS** como referencia del frasco real (la oficial: Downloads/AVATARS/productoMentra.png).

### PROMPT DE IMAGEN (Nanobanana) — PIZARRA EN BLANCO · la única imagen

```
Plano frontal cerrado de una pizarra blanca de pared, ocupando todo el cuadro, COMPLETAMENTE EN BLANCO: sin ningún dibujo, letra, número ni marca. Desde abajo a la derecha entra SOLO una mano de hombre de unos 50 años, con anillo de casamiento plateado y el puño de una camisa celeste, sosteniendo un marcador negro destapado con la punta apoyada en la pizarra, lista para dibujar; nadie en cuadro salvo la mano. En la bandeja de abajo, un marcador rojo y uno verde. Plano cerrado, frontal y perpendicular de la pizarra llenando el cuadro, luz pareja. no ui. no blur.
```

### VIDEO(S) DEL PASO 1 · bloque(s) 1, 4, 5, 6

**1 · HOOK · bloque 1 de 6 en el video · 1 escena(s) · PIZARRA:Pizarra en blanco (imagen madre)**

Omni:
```
Whiteboard, vertical 9:16, 10-second clip, one continuous take. Starting from the attached image: the blank whiteboard and the man&#x27;s hand (silver wedding ring, light-blue shirt cuff) holding a black marker. Fixed frontal framing of the whole board, no zoom, no cuts; only the same hand moves and draws, live, with marker strokes. (0-2.5 s) the black marker writes a big number &quot;5&quot; at the top of the board. (2.5-6 s) it draws a simple stick figure in the middle. (6-10 s) the hand takes the red marker from the tray and draws three zigzag lines coming out of the figure&#x27;s ear. At the end the board shows a big number &quot;5&quot; at the top and a stick figure in the middle with red zigzag lines coming out of its ear. Off-screen male voice-over, about 50, Argentinian Spanish (Rioplatense), voseo, calm; nobody on camera speaks; keep these words exactly: &quot;El zumbido en el oído te hace cinco cosas sin que lo sepas, dormir mal, saltar por cualquier cosa, perder el hilo de las charlas, todo tiene que ver con esto. Te cuento qué está pasando adentro.&quot; Audio without microphone, voice not isolated. The hand-drawn board labels are the only text allowed. No ui, no subtitles.
```

**4 · SEMILLA DE CONSECUENCIA · bloque 4 de 6 en el video · 1 escena(s) · PIZARRA:Pizarra en blanco (imagen madre)**

Omni:
```
Whiteboard, vertical 9:16, 10-second clip, one continuous take. Starting from the attached image: the blank whiteboard and the man&#x27;s hand (silver wedding ring, light-blue shirt cuff) holding a black marker. Fixed frontal framing of the whole board, no zoom, no cuts; only the same hand moves and draws, live, with marker strokes. (0-2.5 s) the black marker draws a bed with a crescent moon at the top of the board. (2.5-5 s) a curved arrow going down to the right and an angry face. (5-7.5 s) a curved arrow going to the lower left and an ear with zigzag lines. (7.5-10 s) the hand takes the red marker and draws a curved arrow from the ear back up to the bed, closing a circle. At the end the board shows the bed, the angry face and the ear joined in a circle by arrows, the last arrow in red. Off-screen male voice-over, about 50, Argentinian Spanish (Rioplatense), voseo, calm; nobody on camera speaks; keep these words exactly: &quot;Y ojo, que una cosa trae la otra. Dormís mal, al otro día estás más nervioso, y así lo escuchás todavía más fuerte. Pero la buena noticia es que el zumbido en el oído se puede revertir.&quot; Audio without microphone, voice not isolated. The hand-drawn board labels are the only text allowed. No ui, no subtitles.
```

**5 · PRUEBA SOCIAL + OFERTA · bloque 5 de 6 en el video · 1 escena(s) · PIZARRA:Pizarra en blanco (imagen madre)**

Omni:
```
Whiteboard, vertical 9:16, 10-second clip, one continuous take. Starting from the attached image: the blank whiteboard and the man&#x27;s hand (silver wedding ring, light-blue shirt cuff) holding a black marker. Fixed frontal framing of the whole board, no zoom, no cuts; only the same hand moves and draws, live, with marker strokes. (0-2 s) the black marker writes &quot;+5.000&quot; big at the top of the board. (2-4 s) it draws five small stick figures in a row below it. (4-7 s) under the figures it draws a dropper bottle with a rectangular label on it, and on the label it writes &quot;MENTRA&quot; and, smaller below, &quot;LABS&quot;. (7-8.5 s) the hand takes the green marker and draws a ginkgo leaf (fan-shaped, with a short stem) next to the bottle. (8.5-10 s) with the green marker, it draws a tick over each stick figure. At the end the board shows &quot;+5.000&quot;, five stick figures with green ticks, the dropper bottle with its &quot;MENTRA&quot; &quot;LABS&quot; label and the green ginkgo leaf next to it. Off-screen male voice-over, about 50, Argentinian Spanish (Rioplatense), voseo, calm; nobody on camera speaks; keep these words exactly: &quot;Y ya hay más de cinco mil personas en Argentina que usan Mentra para bajarlo. Si no hacés nada, esta noche va a ser una más con ese pitido en el oído. Es una de esas cosas que conviene saber.&quot; Audio without microphone, voice not isolated. The hand-drawn board labels are the only text allowed. No ui, no subtitles.
```

**6 · OFERTA · bloque 6 de 6 en el video · 1 escena(s) · PIZARRA:Pizarra en blanco (imagen madre) · + ADJUNTÁ LA IMAGEN DEL GOTERO MENTRA LABS**

Omni:
```
Whiteboard, vertical 9:16, 10-second clip, one continuous take. Two attached images: the blank whiteboard with the man&#x27;s hand (silver wedding ring, light-blue shirt cuff) holding a black marker is the starting frame; the MENTRA LABS dropper bottle image is the reference for the real bottle that appears at the end: take its shape, colors and label exactly from that image. Fixed frontal framing of the whole board, no zoom, no cuts; only the same hand moves and draws, live, with marker strokes. (0-2 s) the black marker writes the word &quot;ACOSTUMBRATE&quot; big in the upper half of the board. (2-3 s) the hand takes the red marker and crosses the word out with a big X. (3-4 s) with the same red marker, it draws a big arrow pointing down under the word. (4-5 s) the hand leaves the marker on the tray, picks up the real MENTRA LABS dropper bottle from the bottom edge of the frame and holds it up next to the arrow, label facing the camera. (5-10 s) the hand keeps the bottle still in that place, label facing the camera. The label keeps reading MENTRA LABS exactly as in the image; the letters never change. At the end the board shows &quot;ACOSTUMBRATE&quot; crossed out in red and the big red arrow pointing down, and the same hand holds the real MENTRA LABS dropper bottle next to them. Off-screen male voice-over, about 50, Argentinian Spanish (Rioplatense), voseo, calm; nobody on camera speaks; keep these words exactly: &quot;Pero no te tenés que acostumbrar. Así que tocá el link de acá abajo y fijate cómo lo hicieron. Y te lo digo con conocimiento de causa. Es algo que casi nadie te explica. Es así, de verdad.&quot; Audio without microphone, voice not isolated. The hand-drawn board labels and the bottle&#x27;s own label are the only text allowed. No ui, no subtitles.
```

### PASO 2 · ÚLTIMO CUADRO DEL BLOQUE 1 → 1 video(s): bloque(s) 2

No se genera imagen: en Flow sacá el **último cuadro del bloque 1** y arrancá desde ahí el video de este paso.

### VIDEO(S) DEL PASO 2 · bloque(s) 2

**2 · DOLOR 1/2 · bloque 2 de 6 en el video · 1 escena(s) · PIZARRA:último cuadro del bloque 1 (lo sacás en Flow)**

Omni:
```
Whiteboard, vertical 9:16, 10-second clip, one continuous take. Starting from the attached image, the last frame of the previous clip: the board already shows a big number &quot;5&quot; at the top and a stick figure in the middle with red zigzag lines coming out of its ear. Everything already drawn stays exactly as it is and nothing is erased. Fixed frontal framing of the whole board, no zoom, no cuts; only the same hand moves and draws, live, with marker strokes. (0-3 s) with the black marker, the hand draws an oval at the upper left of the figure, numbers it &quot;1&quot; and draws a bed with a crescent moon inside. (3-6 s) an oval at the upper right numbered &quot;2&quot; with an angry face inside. (6-10 s) an oval at the left numbered &quot;3&quot; with a table and three small people inside. At the end the board shows a big number &quot;5&quot; at the top and a stick figure in the middle with red zigzag lines coming out of its ear, plus three numbered ovals around the figure: &quot;1&quot; with a bed and a crescent moon, &quot;2&quot; with an angry face and &quot;3&quot; with a table and three small people. Off-screen male voice-over, about 50, Argentinian Spanish (Rioplatense), voseo, calm; nobody on camera speaks; keep these words exactly: &quot;El primero es que te despierta de madrugada. El segundo es que saltás por cualquier cosa. El tercero es que en la mesa perdés el hilo de la charla. Esto lo tendría que saber todo el mundo.&quot; Audio without microphone, voice not isolated. The hand-drawn board labels are the only text allowed. No ui, no subtitles.
```

### PASO 3 · ÚLTIMO CUADRO DEL BLOQUE 2 → 1 video(s): bloque(s) 3

No se genera imagen: en Flow sacá el **último cuadro del bloque 2** y arrancá desde ahí el video de este paso.

### VIDEO(S) DEL PASO 3 · bloque(s) 3

**3 · DOLOR 2/2 · bloque 3 de 6 en el video · 1 escena(s) · PIZARRA:último cuadro del bloque 2 (lo sacás en Flow)**

Omni:
```
Whiteboard, vertical 9:16, 10-second clip, one continuous take. Starting from the attached image, the last frame of the previous clip: the board already shows a big number &quot;5&quot; at the top and a stick figure in the middle with red zigzag lines coming out of its ear, plus three numbered ovals around the figure: &quot;1&quot; with a bed and a crescent moon, &quot;2&quot; with an angry face and &quot;3&quot; with a table and three small people. Everything already drawn stays exactly as it is and nothing is erased. Fixed frontal framing of the whole board, no zoom, no cuts; only the same hand moves and draws, live, with marker strokes. (0-3.5 s) with the black marker, the hand draws an oval at the right numbered &quot;4&quot; with a switched-on TV inside. (3.5-7 s) an oval at the bottom numbered &quot;5&quot; with a resigned face inside. (7-10 s) it writes the word &quot;ACOSTUMBRATE&quot; under oval &quot;5&quot;. At the end the board shows the big &quot;5&quot;, the figure with red zigzag lines, five numbered ovals around it (&quot;1&quot; to &quot;5&quot;) and the word &quot;ACOSTUMBRATE&quot;. Off-screen male voice-over, about 50, Argentinian Spanish (Rioplatense), voseo, calm; nobody on camera speaks; keep these words exactly: &quot;El cuarto es que no podés estar sin la tele prendida. Y el quinto, que es el peor, es que te dijeron tantas veces que te acostumbres que casi te resignaste. Lo repito porque importa mucho.&quot; Audio without microphone, voice not isolated. The hand-drawn board labels are the only text allowed. No ui, no subtitles.
```

### B-ROLL

Va adentro de cada bloque (escenas). Las endcards se reciclan.

---

## CONTROL

### omni_desde_bloques.py: OK

- Cada bloque tiene su imagen en inglés; cada b-roll a generar tiene su prompt con el estilo y el cierre de la casa (con el frasco en cuadro, sin «no text»).

