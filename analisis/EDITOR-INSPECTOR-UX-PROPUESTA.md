---
name: EDITOR-INSPECTOR-UX-PROPUESTA
description: Análisis UX/UI del inspector (recuadro de propiedades) del editor de retoques R74 y propuesta de 10 cambios (V9b, 11-10). Sólo presentación; el motor no cambia.
---

# Inspector del editor de retoques — análisis UX/UI y propuesta (V9b, 11-10)

Medido sobre una copia de `R74/_editor/index.html` (la original no se tocó), Chrome headless, 1440×900 y 1280×720, ad2 (+ elementos sintéticos: zoom, texto preset, insert).
Capturas: `scratchpad/v9b/capturas/` (88 png; `<tamaño>_<estado>.png` = pantalla entera, `_p1/_p2/_p3` = el inspector scrolleado de a un pedazo). Ruta completa:
`C:/Users/user/AppData/Local/Temp/claude/c--Users-user-Downloads-EdicionClaude/449ac5f5-3dfb-430d-9964-189aa76a588e/scratchpad/v9b/capturas/`.
Estados: 00 sin selección · 01 subtítulo (bloque) · 02 palabra · 03 cartel · 04 b-roll · 05 tramo · 06c encuadre · 07 apertura · 08 zoom · 09 look karaoke · 10 look KBOLD + recuadro · 11 sombra al 40 % · 12 texto preset · 13 avisos · 17 insert.

## Hechos medidos

El inspector es la columna derecha, sobre la línea de tiempo. Tiene su propio scroll (`#ibody`). Ancho 880-1040 px; **alto visible 453 px (1440×900) / 338 px (1280×720)**.

| estado | alto del contenido | % visible a 1440×900 | % visible a 1280×720 |
|---|---|---|---|
| sin selección | 453 / 338 | 100 % | 100 % |
| subtítulo (bloque) | 845 | 54 % | 40 % |
| subtítulo + karaoke | 918 | 49 % | 37 % |
| subtítulo + KBOLD + recuadro de frase | 1031 | 44 % | 33 % |
| subtítulo + sombra < 100 | 1094 | 41 % | 31 % |
| cartel | 641 / 661 | 71 % | 51 % |
| texto preset | 641 | 71 % | 53 % |
| b-roll (insert) | 729-756 | 62 % | 45 % |
| tramo | 587 | 77 % | 58 % |
| apertura | 547-567 | 83 % | 60 % |
| palabra de subtítulo | 262 | 100 % | 100 % |
| zoom, encuadre | ~310 | 100 % | 100 % |

Consola: **1 error repetido** `TypeError: Cannot read properties of null (reading 'dataset') at previaVid.ontimeupdate` (index.html línea 1466). Pasa cuando se re-dibuja el panel mientras suena la vista previa de un sugerido: `renderPanel` hace `previaVid = null` y el handler viejo sigue leyendo la variable global. No rompe nada visible, pero llena la consola. Arreglo: dentro del handler usar `const v = ev.target` / `this` en vez de `previaVid` (ver cambio 10).

## Problemas y cambios, priorizados

### ALTO

**1. Lo más usado queda abajo del scroll en el subtítulo** (`1280x720_01_sub_bloque.png`, `_p2`, `_p3`)
La primera pantalla del subtítulo gasta los 338 px en: título, texto, tiempos/x/y, «Estilo y tamaño (TODA LA PIEZA)» y «Sombreado (TODA LA PIEZA)». Lo que Leandro toca con la frase elegida (posición y escala de esta frase, elegir una palabra) está recién en la 3.ª pantalla, y los controles «de toda la pieza» (que se cambian una vez) ocupan el lugar de lo que se cambia siempre.
Cambio: orden por frecuencia de uso.
1.º cabecera + texto + alcance («Esta frase / Todo el plano / Toda la pieza»); 2.º **Posición y escala**; 3.º **Palabras** (las fichas, hoy al final); 4.º «Estilo de toda la pieza» como bloque plegable (`<details>`, cerrado por defecto) que agrupa Estilo, Tamaño, Sombreado, Palabra activa, Recuadro. En el título del bloque va el resumen de lo que está activo: «Estilo de toda la pieza · montserrat2 · 134 · sombra 100 %».

**2. El ancho se desperdicia: una sola columna de 900 px con controles de 150 px** (`1440x900_01_sub_bloque.png`)
Sliders, números y botones ocupan el tercio izquierdo; el resto es aire, y por eso todo se alarga hacia abajo.
Cambio: cuando `#panel` mide ≥ 700 px, los controles van en **2 columnas** (`display:grid; grid-template-columns: 1fr 1fr; gap: 8px 24px`); los textos largos, las fichas y los avisos ocupan las 2 (`grid-column: 1 / -1`). Pares que van lado a lado: Horizontal | Vertical · Tamaño | Escala · Intensidad | Palabra activa. Ahorro estimado: 25-35 % del alto (subtítulo ~845 → ~600).

**3. Párrafos de explicación permanentes (35 % del alto)** (`_01_sub_bloque_p2`, `_03_cartel_p1/_p2`, `_07_apertura_p2`, `_10_look_kbold_recuadro_p2`)
Cada sección arrastra 2-3 renglones «muted» que se leen una vez (cómo funciona el sombreado, qué es KBOLD, «Cartel: una caja de texto que se queda quieta (texto_pantalla.py)…», «También en el monitor: arrastrá…», «El sonido de apertura no se puede quitar…»). Por el scroll empujan los controles fuera de la vista.
Cambio: cada explicación pasa a un botón **ⓘ** al lado del título de la sección (se despliega al tocarlo; `title` también). Quedan visibles SÓLO los avisos accionables (`.fuera`: «reemplaza al subtítulo», «Hay un zoom en este rango», «Fuera del estándar…»). La ayuda general del monitor («clic = recuadro con 4 manijas…») queda sólo en el estado «sin selección», que es donde hay lugar.

**4. Cinco convenciones distintas para «dónde está»** (`_01`, `_03_cartel_p2`, `_12_preset_p2`, `_17_insert_p1`, `_06c_encuadre_toma`)
Subtítulo: «X (centro, de 1080) · Y (base, de 1920)» en px absolutos · cartel: «X (centro) · Y (tope)» · preset: «Corrido X · Corrido Y» (desplazamiento, 0) · insert: «X0 % Y0 % X1 % Y1 %» · encuadre: «X · Y» centro del lienzo. Mismo concepto, cuatro nombres y tres unidades.
Cambio: un solo bloque «Posición» con las mismas etiquetas en todos los tipos: **Horizontal** y **Vertical** (px del lienzo, el valor «estándar» marcado al lado en gris: «540 · estándar»), más un botón **Centrar** y **Volver a su lugar** en el mismo sitio. Para el insert queda «Caja» con Izquierda/Arriba/Derecha/Abajo en % (es una caja, no un punto), pero con el mismo estilo de campo.

### MEDIO

**5. Etiquetas técnicas o inconsistentes** (todas las capturas)
Cambios de texto (castellano rioplatense, sin jerga del motor):
- «Sombreado / nube (toda la pieza)» → «Sombra detrás de las letras» · «Intensidad %» → «Fuerza».
- «Palabra activa» → «Palabra que se está diciendo»; «Karaoke (color)» → «Cambia de color»; «KBOLD (recuadro)» → «Recuadro de color»; «Como la pieza» → «Igual que el resto».
- «Recuadro de toda la frase» → «Caja detrás de la frase»; «Sin/Con recuadro» → «Sin caja / Con caja».
- «Y (base, de 1920)» / «X (centro, de 1080)» → «Vertical» / «Horizontal» (el detalle en el ⓘ).
- «Corrido X/Y» → «Horizontal/Vertical» (cambio 4). «Luz ×» → «Intensidad del destello» · «Cuadros» → «Duración (cuadros)».
- «Split» / «Insert» → «Pantalla dividida» / «Recuadro» (como en el monitor: «Subtítulo · esta frase»).
- Quitar nombres de scripts y gates de lo que ve Leandro: «(texto_pantalla.py)», «qa_contraste_render», «silueta_fuerza» → ir a un ⓘ o a la nota para Claude.
- Títulos de sección en minúscula con la primera mayúscula (hoy VERSALES de 12 px grises, poco legibles); el nombre del elemento (h2) más grande y con su ícono de pista (T, AA, B-ROLL…) para reconocer de qué es el panel.

**6. Controles deshabilitados sin motivo al lado** (`_07_apertura_p1`, `_01_sub_bloque_p1`)
En apertura «agresiva», Zoom y Cuadros quedan grises y el motivo está 3 renglones más abajo; «Restablecer» gris no dice «no hay nada que restablecer». Con «Sin sombra» (estilo sin silueta) el slider queda deshabilitado y el motivo es un párrafo.
Cambio: el control deshabilitado lleva el motivo en la misma fila, en gris y de una línea («sólo en la apertura estándar»); si el control no aplica a este estilo se **oculta** en vez de mostrarlo gris. «Restablecer» gris pasa a un ícono ↺ sin texto con `title` («ya está como el original»).

**7. Acciones destructivas y de restablecer: cada panel las pone en otro lugar** (`_03_cartel_p1`, `_04_broll_p1`, `_08_zoom`, `_12_preset_p1`, `_01_sub_bloque_p3`)
«Quitar» está al lado de los segmentos (b-roll), al costado de un slider (zoom), debajo del textarea (cartel), junto al acento (preset); «Volver a su lugar» (rosa) junto a Y; «Restablecer» detrás de cada slider.
Cambio: **pie fijo del inspector** (sticky abajo, siempre visible aunque scrollee), misma fila en todos los tipos: `[↺ Restablecer este elemento]  ···  [🗑 Quitar]`. «Quitar» sólo en el pie y con estilo único (borde rojo); los ↺ chicos por control quedan. Si el elemento es «original» el pie dice «Original»; si está cambiado, «Cambiado ● ».

**8. Fichas de palabras e «Elegir una palabra» al final** (`_01_sub_bloque_p3`, `_03_cartel_p2`, `_12_preset_p2`)
Para estilizar una palabra Leandro tiene que scrollear hasta el final del subtítulo/cartel/preset, o saber que se puede hacer clic en el monitor (dicho en un párrafo de gris).
Cambio: las fichas pasan arriba, justo debajo del texto del elemento (chips de 28 px, wrap), con la leyenda «tocá una palabra para editarla sola». El panel de palabra (`_02_sub_palabra`) es el modelo a imitar: corto, sin scroll, con «← Subtítulo completo» arriba; pasarle el mismo patrón a cartel y preset.

### BAJO

**9. Tramo: tijeras en cada palabra y botones pegados al título** (`_05_tramo_p1`)
El texto del tramo lleva «✂» entre todas las palabras (ruido: 4 palabras = 3 tijeras visibles) y «+ B-roll / + Texto / + Zoom» queda pegado a «SUGERIDOS PARA ESTE TRAMO».
Cambio: la tijera aparece sólo al pasar el mouse por el hueco entre palabras (o en foco de teclado); separar la fila de «+ …» con 12 px y un título «Agregar sobre este tramo». Sugeridos: 2 columnas de miniaturas cuando el ancho lo permite (hoy una miniatura de 108 px con una línea al lado y el resto en blanco).

**10. Feedback de cambio, avisos y error de consola** (`_13_avisos`, `_01_sub_bloque.png` cabecera)
- La píldora de la cabecera dice «1 aviso» y la pestaña «Avisos 2»: son dos conteos distintos (la píldora cuenta sólo los rojos) sin explicarlo. Cambio: una sola cifra, «2 avisos (1 grave)» y que la pestaña y la píldora coincidan.
- «Avisos» es una pestaña aparte: al abrirla desaparecen las propiedades y no se pueden arreglar con el aviso a la vista. Cambio: debajo del pie fijo, un contador «⚠ 2 avisos» que abre la lista como panel flotante sin cerrar las propiedades; los avisos que afectan al elemento elegido ya aparecen arriba del inspector (`.fuera`) y se mantienen.
- Cuando se cambia algo el único indicador es «borrador» en la cabecera. Cambio: al aplicar un cambio, el título del bloque modificado muestra un punto ● ámbar (hasta que se «restablece»), y el pie dice «Cambiado»; un «✓ guardado» de 1,5 s al lado de «borrador».
- Corregir el `TypeError` de consola (ver «Hechos medidos»): `previaVid.ontimeupdate = function () { const v = this; const a = +v.dataset.t0; … }`.

## Boceto del inspector propuesto (1280×720, 880 × 338 visibles)

### A. Subtítulo (frase elegida) — hoy 845 px, propuesto ~330 px ≈ sin scroll
```
┌──────────────────────────────────────────────────────────────────────────────┐
│ [AA] SUBTÍTULO · «No compres»                    0:00.0 – 0:00.7 ●cambiado   │
│ Aplicar a: [Esta frase] [Todo el plano] [Toda la pieza]                      │
│ ── Posición ──────────────────────────────────────── ⓘ  ──────── ↺ ──────── │
│ Horizontal [ 540 ] estándar 540      Vertical [ 1450 ] estándar 1450         │
│ Tamaño del bloque ──●────── [100 %]  [ Centrar ]                              │
│ ── Palabras · tocá una para editarla sola ───────────────────────────────── │
│ ( No ) ( compres )                                                           │
│ ▸ Estilo de toda la pieza · montserrat2 · 134 · sombra 100 %         [abrir] │
│ ▸ Palabra que se está diciendo · igual que el resto                  [abrir] │
│ ▸ Caja detrás de la frase · igual que el resto                       [abrir] │
├──────────────────────────────────────────────────────────────────────────────┤
│ ↺ Restablecer                         ⚠ 2 avisos                  🗑 Quitar  │  ← pie fijo
└──────────────────────────────────────────────────────────────────────────────┘
```
(Las 3 filas plegables se abren inline; abiertas muestran las 2 columnas: Estilo | Tamaño · Fuerza de la sombra | Palabra: [Igual][Ninguna][Cambia de color][Recuadro de color] + paleta · Caja: [Igual][Sin][Con] + paleta.)

### B. Cartel / texto en pantalla
```
┌──────────────────────────────────────────────────────────────────────────────┐
│ [T] TEXTO EN PANTALLA · cartel blanca                 0:00.0 – 0:03.0  ⓘ     │
│ Estilo [ cartel · blanca ▾ ]     Acento [blanco][amarillo][dorado] (sólo preset)
│ Texto  ┌─────────────────────────────────────────────────────────────────┐   │
│        │ Pitido en el oído: no compres esto si estás bien así            │   │
│        └─────────────────────────────────────────────────────────────────┘   │
│ ( Pitido ) ( en ) ( el ) ( oído ) ( no ) ( compres ) …   tocá una palabra    │
│ ── Posición ───────────────────────────────────────────────────────────────  │
│ Horizontal [ 540 ]  Vertical [ 204 ]       Tamaño de letra ──●── [53]  [Centrar]
│ Sombra: ─────●───── [100] (sólo en estilo preset; en cartel no se muestra)    │
├──────────────────────────────────────────────────────────────────────────────┤
│ ↺ Restablecer                         ⚠ 2 avisos                  🗑 Quitar  │
└──────────────────────────────────────────────────────────────────────────────┘
```

### C. B-roll
```
┌──────────────────────────────────────────────────────────────────────────────┐
│ [B] B-ROLL · original · Man_lowering_television_remote…       2,20 s (tope 2,2)
│ 0:12.9 – 0:15.1 · sobre «si estás cómodo durmiendo con la tele prendida…»    │
│ Se ve como: [Pantalla completa] [Pantalla dividida] [Recuadro]               │
│ (si Recuadro/Dividida) Caja: Izq [  ] Arriba [  ] Der [  ] Abajo [  ]  ↺      │
│ ── Cambiar el clip ── sugeridos para este tramo ──────────────────────────── │
│ [mini][mini][mini][mini][mini][mini]   ← una sola fila, la 1.ª con descripción│
├──────────────────────────────────────────────────────────────────────────────┤
│ ↺ Restablecer                         ⚠ 2 avisos                  🗑 Quitar  │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Resumen de impacto (estimado, a verificar con las mismas capturas tras aplicar)
- Subtítulo: de 845 px a ~330-600 px (2 columnas + plegables) → a 1280×720 la primera pantalla ya contiene posición, escala y palabras.
- Cartel y preset: de 641 a ~330-400 px. B-roll: de 729 a ~400 px (sugeridos en una fila).
- Cero cambios de motor ni de claves de `cambios`: sólo DOM/CSS y textos. Probar después con `esc_estados.mjs` (escenas en `scratchpad/v9b/`) a 1440×900 y 1280×720 y confirmar que la consola queda vacía.

## Orden de aplicación sugerido
1 y 2 juntos (estructura + columnas) → 3 y 5 (ayudas y textos) → 7 (pie fijo) → 4 (posición unificada) → 8, 6, 9, 10.
