# MENTRA — H30 REHOOK · prompts de B-ROLL

**8 clips** para generar a mano (Nanobanana Pro, después Veo 3.1): **2 en render 3D** (lo de adentro del oído), **2 con otra representación** (radiografía y cámara térmica) y **4 reales**.

> Gemelo del PDF `MENTRA-H30-REHOOK-3D.pdf`, generado por `pdf_auditoria.py` desde el mismo config. No se edita a mano: se regenera con el PDF.

**Cuántos clips** — **8 clips**: h1-a, h2-a, h2-b, h3-a, h4-a, h4-b, h6-a y h6-b. Cada uno cubre la primera frase de su winner (0 a 3 s).

**Cómo se hace cada uno** — **Render 3D** (adentro del oído): h3-a, h6-b. **Otra representación**: h1-a radiografía, h6-a cámara térmica. **Real**: h2-a ecualizador, h2-b osciloscopio, h4-a frascos Mentra, h4-b hoja de ginkgo. Los objetos conocidos NO van en render 3D.

**Cómo se genera** — Cada clip son 2 pasos: la imagen en Nanobanana Pro (vertical 9:16) y después el video en Veo 3.1 (8 s). En edición se usa sólo 1 a 2,3 s.

**Lo importante pasa rápido** — **Lo que sucede tiene que pasar en el primer segundo y medio** (los clips más cortos se usan 1,2 a 1,5 s). Si en la toma generada la acción llega tarde, descartarla y generar otra.

**Cuál lleva producto** — Sólo **h4-a** lleva el frasco Mentra: subí la foto de referencia a Nanobanana junto con el prompt y no agregues «no text». Ningún clip lleva personas ni caras reconocibles.

**Dónde guardarlos** — Carpeta **Downloads\H30-REHOOK\BROLL\**. Nombre = el código: **h1-a.mp4**, **h2-a.mp4**, **h2-b.mp4**, **h3-a.mp4**, **h4-a.mp4**, **h4-b.mp4**, **h6-a.mp4**, **h6-b.mp4**.

**Onda roja** — Sólo en **h2-b** (línea roja del osciloscopio) y **h6-a** (el oído late en la cámara térmica). h6-b son luces de alarma y h2-a son barras de LED: no son ondas.

## QUÉ CLIPS HAY

| clip | tramo (s) | cómo | comunica |
|---|---|---|---|
| h1-a | 0 - 2,30 | radiografía | revertir: de dañado a sano |
| h2-a | 0 - 1,96 | real | se puede frenar / bajar |
| h2-b | 1,96 - 3,16 | real (pantalla) | resignarse = para siempre |
| h3-a | 0 - 2,20 | render 3D | el daño crónico adentro |
| h4-a | 0 - 2,26 | real (producto) | el más elegido |
| h4-b | 2,26 - 3,52 | real | vuelve la circulación |
| h6-a | 0 - 1,54 | cámara térmica | el pitido que quema / invade |
| h6-b | 1,54 - 2,84 | render 3D | sin tregua |

**Cómo se lee cada clip** — Código y archivo · winner y frase que cubre con su tramo · largo útil · qué comunica · cómo se hace · encuadre · prompt de imagen (castellano) · prompt de video (inglés, 8 s, sin diálogo, sin personas).

**Cartel arriba** — En h3, h4 y h6 va un cartel en la franja de arriba: el sujeto 3D está en el centro y la mitad de abajo, la franja de arriba queda libre. h1 y h2 no llevan cartel.

---

## h1 · h1 · «¿El tinitus crónico se puede revertir?» · 2,30 s

Un clip. Se distingue de h3 (misma frase): acá el oído entero se rompe y se arregla; en h3 el daño está adentro, en los pelitos. · **1 CLIP**

### h1-a.mp4 · radiografía: el oído brilla rojo y se apaga hasta quedar sano

**Archivo:** BROLL\h1-a.mp4 · **Cubre:** 0 a 2,30 s: «¿El tinitus crónico se puede revertir?»
**Cómo:** RADIOGRAFÍA · **Largo útil:** 2,30 s (rojo intenso al arrancar, apagado y sano a los ~2,1 s)
**Comunica:** revertir: de dañado a sano · **Encuadre:** ABIERTO (cabeza de perfil entera) · **Paleta:** azul y blanco de rayos X, rojo sólo en el oído

### h1-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Radiografía (rayos X) en azul y blanco de una cabeza humana de perfil, sólo cráneo y silueta, sin rasgos de cara reconocibles; el oído interno brilla en rojo intenso, inflamado, en el centro del cuadro. Vertical 9:16. no text. no ui. no blur.
```

### h1-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, X-ray look. From the first frame the red glow inside the ear pulses and then fades out steadily, turning from red to cool blue-white, until the ear looks clean and healthy by 2 seconds. Skull silhouette stays still. Silent, no dialogue, no people, no text.
```

---

## h2 · h2 · «Doc, ¿el pitido se puede frenar o me tengo que resignar?» · 3,16 s

Dos clips seguidos y distintos, cortados tras «frenar» (1,96 s). Sin cartel. Onda roja 1 de 2 (h2-b). · **2 CLIPS**

### h2-a.mp4 · las barras de LED rojas bajan de golpe y quedan en verde

**Archivo:** BROLL\h2-a.mp4 · **Cubre:** 0 a 1,96 s: «Doc, ¿el pitido se puede frenar…»
**Cómo:** REAL · **Largo útil:** 1,96 s (todas abajo y en verde a los ~1,8 s)
**Comunica:** se puede frenar / bajar · **Encuadre:** CERRADO · **Paleta:** LED rojo y verde sobre equipo negro

### h2-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de un ecualizador de LED de un equipo de audio negro, todas las columnas de LED encendidas al tope en rojo, cuarto con luz tenue de día. Sin letras ni números a la vista. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### h2-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. From the first frame the red LED bars drop all at once, falling fast down to the bottom of the display, where only the lowest LEDs stay lit, and they are green by 1.8 seconds. Faint amp hum. No dialogue, no people.
```

### h2-b.mp4 · la línea roja del osciloscopio que no corta

**Archivo:** BROLL\h2-b.mp4 · **Cubre:** 1,96 a 3,16 s: «…o me tengo que resignar?»
**Cómo:** REAL (pantalla) · **Largo útil:** 1,20 s (la línea ya cruza toda la pantalla desde el primer cuadro y sigue sin cortar)
**Comunica:** resignarse = para siempre · **Encuadre:** CERRADO · **Paleta:** pantalla negra, línea roja · ONDA ROJA 1 de 2

### h2-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Close-up de la pantalla de un osciloscopio sobre un banco de trabajo, grilla oscura sin números ni letras, una línea roja aguda y continua en picos finos que cruza toda la pantalla. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### h2-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slight push-in. The sharp red trace keeps scrolling across the oscilloscope screen from the first frame, one continuous unbroken line that never stops or flattens. No dialogue, no people.
```

---

## h3 · h3 · «¿El tinnitus crónico se puede revertir?» · 2,20 s

Un clip. Mismo texto que h1 pero comunica otra cosa: el daño crónico adentro del oído. Cartel arriba: el sujeto va en el centro y la mitad de abajo. · **1 CLIP**

### h3-a.mp4 · el viento rojo dobla y aplasta el campo de pelitos

**Archivo:** BROLL\h3-a.mp4 · **Cubre:** 0 a 2,20 s: «¿El tinnitus crónico se puede revertir?»
**Largo útil:** 2,20 s (el viento llega a ~0,4 s y todo el campo queda aplastado a los ~2 s)
**Comunica:** el daño crónico adentro · **Encuadre:** CERRADO (macro) · **Paleta:** rosa pálido sobre verde azulado, viento rojo

### h3-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: macro de un campo de pelitos sensoriales del oído, finos, rosa pálido y erguidos como pasto alto, sobre tejido verde azulado; estelas de viento rojo recién entrando por la derecha; franja de arriba vacía y desenfocada. Vertical 9:16. no text. no ui. no blur.
```

### h3-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, very slow push-in. In the first half second a strong red wind sweeps in from the right and bends the whole field of hairs over, flattening them to the left, and by 2 seconds they lie crushed and flat. No dialogue, no people, no text.
```

---

## h4 · h4 · «El suplemento más importante para el tinnitus después de los 45.» · 3,52 s

Dos clips seguidos y distintos, cortados tras «tinnitus» (2,26 s). Cartel arriba. h4-a lleva el frasco Mentra. · **2 CLIPS**

### h4-a.mp4 · decenas de frascos Mentra caen sobre una mesa (PRODUCTO REAL)

**Archivo:** BROLL\h4-a.mp4 · **Cubre:** 0 a 2,26 s: «El suplemento más importante para el tinnitus…»
**Cómo:** REAL (producto) · **Largo útil:** 2,26 s (los frascos empiezan a caer al arrancar y se acomodan a los ~2 s)
**Comunica:** el más elegido · **Encuadre:** ABIERTO (mesa con espacio arriba) · **PRODUCTO: subir la foto de referencia del frasco, sin «no text»**

### h4-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Foto realista de producto, no render: un frasco de gotero Mentra, tal cual la imagen de referencia del producto adjunta, de pie sobre una mesa de madera clara, luz suave de día, mucho espacio libre arriba. Vertical 9:16, cuadro completo. no ui. no blur.
```

### h4-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera. From the first frame dozens of identical real bottles fall from above the frame onto the wooden table, bouncing and settling into a loose pile by 2 seconds. Veo should keep every bottle label unchanged. Soft clinking. No dialogue, no people.
```

### h4-b.mp4 · hoja de ginkgo real a contraluz: el sol ilumina las nervaduras

**Archivo:** BROLL\h4-b.mp4 · **Cubre:** 2,26 a 3,52 s: «…después de los 45.»
**Cómo:** REAL · **Largo útil:** 1,26 s (nervaduras iluminadas a los ~1,1 s)
**Comunica:** vuelve la circulación · **Encuadre:** CERRADO (macro) · **Paleta:** verde natural y luz de sol

### h4-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
ugc, iphone shot. Macro de una hoja de ginkgo real, verde, sostenida a contraluz con el sol detrás pero tapado, la hoja apagada y oscura, nervaduras apenas visibles, jardín desenfocado atrás. Vertical 9:16, cuadro completo. no text. no ui. no blur.
```

### h4-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static macro camera. From the first frame the sun breaks through and light passes through the ginkgo leaf, and its veins glow bright like blood vessels, fully lit by 1.1 seconds. No dialogue, no people, no text.
```

---

## h6 · h6 · «Si el pitido en los oídos no te da tregua nunca…» · 2,84 s

Dos clips seguidos y distintos, cortados tras «oídos» (1,54 s). Cartel arriba. Onda roja 2 de 2 (h6-a). · **2 CLIPS**

### h6-a.mp4 · cámara térmica: el oído late en rojo-blanco hasta saturar

**Archivo:** BROLL\h6-a.mp4 · **Cubre:** 0 a 1,54 s: «Si el pitido en los oídos…»
**Cómo:** MAPA DE CALOR · **Largo útil:** 1,54 s (3 latidos cada vez más fuertes, saturado a los ~1,4 s)
**Comunica:** el pitido que quema / invade · **Encuadre:** ABIERTO (cabeza de perfil, en el centro y la mitad de abajo) · **Paleta:** azul y violeta, oído naranja a rojo-blanco · ONDA ROJA 2 de 2

### h6-a · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Imagen de cámara térmica (mapa de calor) de una cabeza humana de perfil, sólo silueta sin rasgos de cara reconocibles, en azul y violeta; el oído brilla naranja. La cabeza en el centro y la mitad de abajo. Sin escala ni números. Vertical 9:16. no text. no ui. no blur.
```

### h6-a · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static thermal camera. From the first frame the ear pulses like a heartbeat, three beats, each hotter than the last, going from orange to red to white-hot and saturating by 1.4 seconds, with heat spreading around the ear. Silent, no dialogue, no text.
```

### h6-b.mp4 · la cóclea con luces de alarma que no paran

**Archivo:** BROLL\h6-b.mp4 · **Cubre:** 1,54 a 2,84 s: «…no te da tregua nunca»
**Largo útil:** 1,30 s (3 o 4 destellos rojos en el primer segundo y medio, sin pausa)
**Comunica:** sin tregua · **Encuadre:** CERRADO · **Paleta:** marfil mate sobre verde petróleo, luces rojas de alarma (no es una onda)

### h6-b · PROMPT DE IMAGEN (Nanobanana Pro, 9:16)

```
Render 3d: una cóclea (caracol del oído interno) de marfil mate, grande y centrada, con cinco pequeñas luces redondas apagadas a lo largo de su espiral, fondo verde petróleo oscuro, franja de arriba libre. Vertical 9:16. no text. no ui. no blur.
```

### h6-b · PROMPT DE VIDEO (Veo 3.1, 8 s)

```
Static camera, slight push-in. From the first frame the lights along the spiral flash red like an alarm, blinking fast in rapid sequence, three or four flashes in the first second and a half, nonstop. No dialogue, no people, no text.
```

---

## OBSERVACIONES

### Puntos que la tabla o una regla no cerró (no son cambios)

- Corrección de Leandro 16-10: «render 3d» sólo para lo de ADENTRO del organismo (h3-a y h6-b). Un objeto conocido va real (h2-a, h2-b, h4-a, h4-b) o con otra representación (h1-a radiografía, h6-a cámara térmica).
- h1-a y h6-a son cabezas de perfil en silueta, sin cara reconocible ni escala de temperatura con números. Si el motor dibuja una cara o rótulos, descartar la imagen.
- h2-a, h2-b y h4-b son tomas reales: el motor puede inventar letras en el equipo de audio y en el osciloscopio; mirar la imagen generada y quedarse con la que sale sin texto. El osciloscopio real suele mostrar la línea en verde: pedirla roja.
- h4-a es un plano ABIERTO (mesa con espacio arriba), no el close-up llenando el cuadro de la regla de producto: la lluvia de frascos lo necesita. Foto realista, sin «no text», con la foto de referencia; mirar la etiqueta en el clip generado.
- Cartel arriba en h3, h4 y h6: los sujetos de h3-a, h4-a y h6-a/h6-b van en el centro y la mitad de abajo.
- Largos cortos: h2-b (1,20 s), h4-b (1,26 s) y h6-b (1,30 s) tienen la acción entera en poco tiempo. Si una toma generada hace la acción más lenta, descartarla.
- Ondas rojas: h2-b y h6-a (2 de 2); ningún otro clip tiene onda.

