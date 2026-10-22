# KBOLD — referencia "Leva" (medido, 2026-09-27)

> Video: `Downloads/I had such a good time with Leva and a fun drive, we should do it again
> another time🤙🏻🏎️.mp4` — 720×1280, 30 fps, 54,83 s (copiado a `kbold_leva.mp4` en scratchpad
> por el emoji del nombre — Windows/ffmpeg no abre esa ruta directo).
> Método: sólo ffmpeg/opencv/numpy + Whisper (`medium`, `en`, word-timestamps) sobre scripts en
> `scripts/analisis/kbold_*.py`. NADA de hojas de contacto ni frames mirados por mí — 2 lecturas
> puntuales de Gemini (`leer_frames.py`) para el hecho no medible en píxeles (existe una caja de
> color, y de qué color), el resto es 100 % numérico.
> **Ya había un intento previo** (2026-09-25, `measure_box.py` ad hoc) documentado en `subs.py`
> líneas 144-176 y en `TOOLING.md` (entrada `kbold_anim`/`karaoke_caja`) — el script se perdió por
> vivir en el scratchpad (regla de la casa: ningún script ahí). Esta ficha reproduce esa medición
> con más transiciones (35 contra 3) y agrega el dato que faltaba: el COLOR de la caja.

## 1. Ficha medida

| campo | valor |
|---|---|
| resolución / fps | 720×1280, 30 fps (piso temporal: 33,3 ms/cuadro, no se resuelve más fino) |
| banda del subtítulo | y ≈ 66-72 % de la altura (≈ 850-930 px de 1280) para 1 renglón; hasta ≈ 800-930 px cuando el cartel usa 2 renglones |
| ancho del cartel | variable con el contenido: de ~180 px (una palabra corta) a los 720 px completos (oración larga en un renglón) |
| agrupamiento | los subtítulos NO son de una palabra por cartel: son por ORACIÓN/FRASE — 17 "cartelones" en todo el video, de 1 a 9 palabras cada uno (media 3,6). El bbox del texto blanco **no cambia** mientras el cartel no cambia, aunque la palabra activa sí. |
| estilo de texto | negrita, relleno blanco, contorno negro fino (medido por anillo negro pegado al blanco, `kbold_text_edge_scan.py`); aparenta TODO MAYÚSCULAS (coherente con las 2 lecturas de Gemini/gemma, no verificado letra por letra) |
| alto del glifo solo (sin acento) | ≈ 27-29 px (medido: `wy0..wy1` de la máscara blanca en un cartel de 1 renglón) |
| **acento de la palabra activa** | **caja/pastilla de color SÓLIDA, rosa/magenta** — confirmado por Gemini en 2 cuadros independientes y separados 20 s entre sí: `#FF85D1` (t=14,83 s) y `#FF80FF` (t=35,0 s). Mismo color en los dos → es UNA sola paleta, no cambia por cartel. |
| alto de la caja de acento | ≈ 41-51 px (mediana 49 px, n=35) → **padding ≈ 10-12 px por lado** verticalmente sobre el glifo (49-29)/2 |
| posición / alto | la caja **no cambia de posición ni de alto** entre palabras de un mismo cartel — sólo su ancho, alrededor de la palabra activa |

## 2. Por qué costó ubicar el color (déjalo asentado)

Los primeros intentos (banda por diferencia activo/silencio, flujo óptico, barrido de 18 hues con
S/V altos) NO aislaron la caja de forma confiable: el promedio sobre una ventana ancha se mezclaba
con el interior del auto con luz ambiente cálida/rosada, y el bbox por "todos los píxeles que
matchean" (sin `connectedComponents`) se inflaba hasta cubrir casi todo el ROI. Con eso medí en
distintos tramos del video tonos que iban de rosa (`hue≈160` en escala OpenCV 0-179) a rojo/naranja
(`hue≈4-9`), y sospeché DOS colores alternados por cartel. **Las 2 lecturas de Gemini
(`gemini-3.5-flash` cupo agotado a media tarea → usé `gemma-4-26b-a4b-it`, cupo aparte, ya sabido
por `IMPREVISTOS.md`) sacaron la duda**: en los DOS cuadros —uno de un tramo "rosa" y uno de un
tramo "rojo" según mi propia medición— la caja es la MISMA familia de rosa/magenta. Conclusión: el
color real es uno solo; mis lecturas de hue eran ruido de contaminación del bbox, no un segundo
color real. Fila nueva sugerida para `IMPREVISTOS.md` en la sección 5.

## 3. Transiciones representativas (cuadro a cuadro)

Método: `kbold_diff_frame_by_frame.py` — resta gris(cuadro N) − gris(cuadro N−1) dentro de un ROI
fijo (x 40-680, y 850-935) y saca el bbox de lo que cambió. Es el mismo criterio que el
`measure_box.py` perdido ("pixel-diff del bbox de color por frame").

### 3.1 "know" → "why" (single-line, ejemplo limpio)

| cuadro | t (s) | área diff | x0 | x1 | ancho | alto | onset vs Whisper |
|---:|---:|---:|---:|---:|---:|---:|---|
| 326 | 10,867 | 447 | 339 | 456 | 117 | 43 | (residual de "know") |
| 328 | 10,933 | 206 | 338 | 457 | 119 | 42 | asentado |
| 331-333 | 11,033-11,100 | 204-382 | ~338 | ~457 | ~118 | 42 | (residual, "know" siguiendo) |
| **334** | **11,133** | **8410** | 192 | 455 | **263** | 41 | **+13 ms** (Whisper "why" arranca en 11,12 s) |
| 335 | 11,167 | 398 | 203 | 294 | 91 | 41 | +2 cuadros: cae a 4,7 % del pico |
| 336 | 11,200 | 276 | 202 | 294 | 92 | 41 | sigue cayendo |
| 337 | 11,233 | 59 | 201 | 295 | 94 | 39 | asentado (0,7 % del pico) |

Lectura: el pico de cambio (8410 px) llega en UN cuadro (33 ms) después del arranque de la palabra
según Whisper (+13 ms, dentro del piso de medición), y en 2-3 cuadros más (67-100 ms) el diff cae
por debajo del 5 % del pico → la caja ya terminó de crecer. Alto CONSTANTE (41-43 px) antes,
durante y después.

### 3.2 "too" → "big" → "stick." (la misma terna que midió la sesión previa)

| cuadro | t (s) | área diff | x0 | x1 | ancho | alto |
|---:|---:|---:|---:|---:|---:|---:|
| 440 | 14,667 | 0 | - | - | - | - |
| **441** | **14,700** | **8430** | 109 | 403 | **294** | 50 |
| 442 | 14,733 | 312 | 108 | 210 | 102 | 51 |
| 443 | 14,767 | 294 | 108 | 211 | 103 | 51 |
| 444 | 14,800 | 105 | 107 | 211 | 104 | 51 |
| — | | | | | | (asentado: "big" arranca 14,68 s → onset +20 ms) |
| **450** | **15,000** | **5874** | 109 | 391 | **282** | 50 |
| 451 | 15,033 | 443 | 210 | 287 | 77 | 50 |
| 452 | 15,067 | 210 | 209 | 288 | 79 | 51 |
| — | | | | | | ("stick." arranca 14,98 s → onset +20 ms) |

Alto constante en 50-51 px en todo el tramo (cartel de "I don't know why you use too big stick.",
mismo renglón). Coincide con la nota ya escrita en `subs.py`: *"nace ya cerca de su ancho final
dentro de un frame… sigue creciendo un 4-7 % más… hasta asentarse en 2-4 frames (67-130 ms)"*.

### 3.3 Caso de 2 renglones ("drunk" → "and", más ruidoso)

| cuadro | t (s) | área diff | x0 | x1 | ancho | alto |
|---:|---:|---:|---:|---:|---:|---:|
| 1054 | 35,133 | 1237 | 40 | 326 | 286 | 84 (clip. contra el techo del ROI → sigue arriba, 2º renglón) |
| **1055** | **35,167** | **10360** | 216 | 481 | 265 | 84 |
| 1056 | 35,200 | 4944 | 238 | 431 | 193 | 84 |
| 1057 | 35,233 | 456 | 294 | 422 | 128 | 52 |

Mismo patrón (pico grande → decae en 2-3 cuadros) pero el alto sale RECORTADO contra el borde
superior del ROI (y0=0): en un cartel de 2 renglones ("He's not drunk and he's not high.") la caja
mide más alto porque mi ROI no cubría el 2º renglón completo — no es que la caja en sí cambie de
alto; es un artefacto de mi recorte. Anotado para no confundirlo con un hallazgo real.

## 4. Estadística sobre 35 transiciones (todo el video)

Script: `kbold_transitions_stats.py`, sólo transiciones palabra→palabra SIN hueco (<0,30 s) para
no mezclar con el fin de una oración.

| medida | n | media | mediana | mín | máx |
|---|---:|---:|---:|---:|---:|
| onset (pico de cambio − inicio de palabra según Whisper), ms | 35 | +30,5 | +33,3 | −67 | +100 |
| alto del pico de la caja, px | 35 | 54,1 | 49 | 32 | 84 |
| ancho del pico de la caja, px | 35 | 258,3 | 263 | 79 | 503 |
| duración hasta asentar (pico → diff <20 % del pico), ms | 26 | 84,6 | — | 67 | 200 |

Notas de lectura:
- **Onset ≈ 0-33 ms**: la caja aparece EN el cuadro del arranque de la palabra o el siguiente — no
  hay adelanto ni atraso perceptible al fps de la fuente. Los valores negativos (−33 a −67 ms) son
  casos donde Whisper puso el arranque de palabra unos ms tarde que el corte real (ya documentado:
  *"Whisper +100 ms tarde"*, `ancla-se-ubica-por-la-senal`).
- **Alto CASI constante** (32-84, pero la mediana 49 y el grueso entre 41-51; los 69-84 son los
  tramos de 2 renglones, ver §3.3): confirma *"sin cambio de alto"* de la medición previa.
- **Ancho variable** porque mi bbox por diferencia a veces agarra el achique de la palabra que se
  apaga A LA VEZ que el crecimiento de la que se prende (ambas cambian en el mismo cuadro) — el
  número de ancho de esta tabla es el TERRITORIO combinado, no el ancho puro de una sola caja. Para
  el ancho puro de una caja aislada, mejor referencia: **294 px para "BIG"** (3 cuadros limpios,
  §3.2) y **263 px para "WHY"** (§3.1) — ambas de 3 letras, consistente con ancho ≈ letras×(ancho
  glifo+tracking) + 2×padding.
- **Asentado en 67-200 ms** (media 84,6 ms) — coincide con el rango ya escrito en `subs.py`
  (67-130 ms) y con el default actual `KBOLD_POP_MS=100`.

## 5. ~~El mecanismo NO es un rectángulo — es el contorno del glifo~~ ⛔ INCORRECTO

> ⛔ **28-09, Leandro: «es un recuadro, no un bordeado».** La caja de la referencia ES UN RECTÁNGULO
> DE ESQUINAS REDONDEADAS (misma mañana, con captura). Esta sección confundió «alto constante» con
> «contorno del glifo». `subs.py` ahora dibuja la caja con el estilo `KCaja` (fuente de bloques +
> `\bord` 30 = radio), con el espacio fuera de la caja. Lo de abajo queda sólo como historial.

Evidencia propia de hoy que corrobora la nota de `subs.py` (líneas 158-165):
- El bbox de texto BLANCO de un cartel entero **no se mueve ni cambia** entre palabras del mismo
  cartel (medido: `wx0,wx1,wy0,wy1` fijos en 177-462 / 36-65 durante TODO "too big stick.").
- Lo único que cambia cuadro a cuadro es una región de color pegada a la palabra activa, del mismo
  alto en todo el cartel, que aparece/desaparece sincronizada con el arranque/fin de cada palabra.
- Eso es exactamente lo que hace un `\bord` animado sobre el glifo (crece igual para todos lados
  desde el centro del carácter) — no hace falta una forma vectorial aparte ni recalcular la
  posición de cada palabra.

## 6. Comparación con nuestro `kbold` (`~/.claude/skills/edicion-aroll/subs.py`)

| parámetro | referencia "Leva" (medido hoy) | nuestro `kbold` (código actual) | qué cambiar |
|---|---|---|---|
| mecanismo de la caja | contorno grueso del glifo (no vectorial) | `\bord` animado vía `\t`, capa aparte detrás del texto (líneas 505-523) | nada — **ya coincide** |
| color de la caja | rosa/magenta sólido, `#FF80FF`–`#FF85D1` (≈ RGB 255,128-133,209-255) | `KCAJA` sin default (`None`); en FOUNDER-ALEJO se usó rojo (lejo3) y naranja (lejo6) | para una réplica EXACTA de esta referencia: `"karaoke_caja": "&HFF80FF"` (ASS es BGR: B=FF,G=80,R=FF) |
| grosor final (padding) | ≈ 10-12 px por lado @ 1280 de alto (≈ 0,8-0,9 % de la altura) | `KCAJA_PAD=16` (unidades de estilo) | dentro del rango medido si el `PlayResY` del job ronda 1280-1800; si el job usa otro `PlayResY`, escalar `KCAJA_PAD ≈ 0,009 × PlayResY` |
| duración del pop | 67-200 ms (media 84,6 ms) hasta asentar | `KBOLD_POP_MS=100` | **ya coincide**, dentro del rango medido — no tocar |
| curva | "≈90 %+ ya en el primer cuadro, resto en 2-4 cuadros" (nota previa) — hoy: pico de diff enorme en 1 cuadro, cae a <5 % en 2-3 cuadros más | `KBOLD_POP_ACCEL=0.45` (ease-out) | **ya coincide** cualitativamente; no se puede ajustar el exponente más fino que esto a 30 fps |
| alto/posición durante el pop | sin cambio | el `\bord` no mueve el layout (libass ya lo resuelve así) | **ya coincide** |
| agrupamiento de palabras | cartel = ORACIÓN completa (hasta 9 palabras), no 1 palabra por cartel | depende del `chunker`/tamaño de cartel del job, no de `kbold_*` en sí | fuera del alcance de esta ficha — es un parámetro de armado del `.md`, no del estilo `kbold` |

**Conclusión práctica: no hace falta tocar el motor.** El único ajuste real para que un job
"kbold" reproduzca ESTA referencia puntual es declarar `"karaoke_caja": "&HFF80FF"` (o el estilo
`5` con ese color en vez del naranja usado en lejo6). El resto (`kbold_anim`, `kbold_pop_ms`,
`kbold_pop_accel`) ya está calibrado dentro de lo medido hoy con una muestra más grande (35
transiciones vs. las 3 de la medición previa).

## 7. Receta ASS (ya existe — se cita para que quede completa la ficha)

```
Dialogue: 1,<ws>,<we>,Sub,,0,0,,{<sz><PT>\shad0}<palabras invisibles salvo la activa>
  # palabra INACTIVA en esta capa: \1a&HFF&\3a&HFF&\bord0
  # palabra ACTIVA en esta capa:
  {\1a&H00&\3a&H00&\3cH&FF80FF&\blur0\bord0\t(0,100,0.45,\bord16)}PALABRA
Dialogue: 2,<ws>,<we>,Sub,,0,0,,{<sz><PT><TB>\shad0}<texto real, blanco con contorno negro fino>
```
- `\3c&HFF80FF&` = color del borde de la caja (rosa medido). `\bord0→16` animado con
  `\t(0,100,0.45,…)` = el pop medido (100 ms, ease-out). `\1a`/`\3a` en `00` = opaco durante el
  pop; en `FF` = invisible en las palabras que no están activas.
- La capa de TEXTO real (layer 2) va arriba, sin tocar — es la que ya trae el contorno negro fino
  y el blanco de fondo.
- Si se quiere afinar el padding a los 10-12 px medidos (vs. los 16 actuales), bajar
  `KCAJA_PAD` a ~12 cuando el job declare `PlayResY` cercano a 1280; en un `PlayResY` mayor,
  escalar proporcional.

## 8. Imprevistos asentados

1. **Nombre de archivo con emoji** rompe ffmpeg/Whisper en Windows → confirma el patrón ya descrito
   en `transcribir.py`/`IMPREVISTOS.md` (rutas unicode); se copió a `kbold_leva.mp4` en scratchpad.
   No hace falta fila nueva, ya está cubierto.
2. **Buscar el color de un acento por umbral de saturación fijo, sobre un ROI ancho, sin
   `connectedComponents`, se contamina con la luz ambiente/escena** y puede hacer parecer que hay
   DOS colores cuando hay uno solo (acá: lecturas de hue≈160 y hue≈4-9 que Gemini confirmó que eran
   el MISMO rosa). Sugerido para `IMPREVISTOS.md`: *"Medir el color de un acento puntual (palabra
   resaltada) por umbral HSV fijo sobre un ROI ancho da colores distintos en distintos tramos del
   mismo video → antes de concluir 'dos colores', aislar el blob con `connectedComponentsWithStats`
   (no min/max de toda la máscara) y, si sigue dudoso, UNA lectura de Gemini/gemma sobre un cuadro
   de cada tramo sospechoso alcanza para desambiguar."*
3. **`measure_box.py` (2026-09-25) se perdió** por ser ad hoc en el scratchpad — la nota quedó en
   `subs.py`/`TOOLING.md` pero el script no. Ya es una regla conocida de la casa (ningún script al
   scratchpad); esta ficha + los scripts nuevos en `scripts/analisis/kbold_*.py` quedan para no
   tener que re-derivar todo de nuevo la próxima vez.
4. **Cupo de Gemini**: `gemini-3.5-flash` dio 429 (RESOURCE_EXHAUSTED, tope diario ya gastado por
   otras tareas de hoy) después de UNA sola llamada útil; se pasó a `--modelo gemma-4-26b-a4b-it`
   (cupo aparte, ya documentado en `IMPREVISTOS.md` línea 610) y con 2 llamadas ahí alcanzó para
   confirmar el color. No hace falta fila nueva, el patrón ya estaba escrito — sólo confirma que
   conviene probarlo ANTES de resignarse a medir todo a ciegas.

## 9. Scripts nuevos (en `scripts/analisis/`, no en scratchpad)

⭐ **La próxima referencia de karaoke: UN comando** —
`python scripts/analisis/medir_karaoke_ref.py "<video.mp4>" [--lang es]` (copia ASCII + Whisper + ROI
AUTOMÁTICA de la banda de subs + estadística). Probado sobre este mismo video: ROI auto y 865-932 (a mano
850-935), las mismas 35 transiciones, onset +30,5 ms, asienta en ~89 ms. Lo que usa por dentro:
`kbold_transcribe.py` + `kbold_transitions_stats.py`; `kbold_diff_frame_by_frame.py` queda para la curva
cuadro a cuadro de UNA transición. Los otros 15 scripts de prueba (banda por diferencia activo/silencio,
flujo óptico, barrido de hue, clusters) se BORRARON el 27-09: no aislaban la caja y confundían.
