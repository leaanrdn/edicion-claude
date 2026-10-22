# Texto de la referencia · G5.mp4

- duración 15.07 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 12 eventos de texto (9 con curva de entrada medible)
- datos reusados del caché: OCR de 7cc22d926de368a3\_analisis\_work_sin_gemini\G5\ocr_denso.json; transcripción G5.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 3, 'corte': 2, 'fundido': 3, 'fundido+suma_palabras': 1, 'fundido_corto': 1, 'pop': 2}
- **easings**: {'n/a (corte)': 2, 'lineal': 4, 'back_out': 1, 'in_cubic': 1, 'in_out_cubic': 1}
- **duración de entrada (cuadros)**: mediana 7 · rango 0-23
- **entrada − inicio de la palabra (ms)**: mediana -7 · rango -587…0
- **relación con la cabeza**: {'SOBRE_LA_CARA': 4, 'sobre_el_cuello': 4, 'sin_cara': 3, 'bajo_el_cuello': 1}
- **y del centro del texto (%)**: mediana 77.2
- **familia (1.ª opción sobre la tinta)**: {'Almarai-Light': 1, 'RethinkSans[wght]': 1, 'DidactGothic-Regular': 1, 'SchibstedGrotesk[wght]': 1, 'Sarabun-Light': 1, 'Roboto-Light': 1}
- **lectura insuficiente**: 2
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.303, 'h_letra': 0.0313}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Si escuchas pitidos y zumb | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 1 | necesitasesto.... | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+escala | 20 |
| 2 | Escuchasesto? | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 3 | estoqueocohoyomeoidotodoel | 1.24 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido | 10 |
| 4 | peroestomecambiolavida | 4.107 | fundido | 10 | lineal (0.254) | 0.4 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 5 | necesitasesto... | 5.607 | fundido+suma_palabras | 7 | lineal (0.081) | 0.24 | 0.994 | -1.0 | -10.0 |  | fundido_corto | 11 |
| 6 | sonlosparches | 5.473 | fundido | 8 | lineal (0.224) | 0.5 | 1.0 | 0.0 | 0.0 | zoom | corte | 0 |
| 7 | Tinicalm de floravance un  | 6.54 | fundido_corto | 17 | back_out (0.231) | 0.88 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 8 | y por fin puedo relajarme | 9.473 | fundido | 6 | lineal (0.222) | 0.42 | 1.0 | 0.0 | -0.1 | seco | corte | 0 |
| 9 | necesitasesto.... | 11.107 | pop | 5 | in_cubic (0.187) | 0.99 | 1.055 | 7.0 | 0.0 | seco | corte | 0 |
| 10 | Haz click en el boton de M | 11.107 | pop | 23 | in_out_cubic (0.095) | 0.97 | 1.061 | 11.0 | 2.0 | seco | fin del video |  |
| 11 | solo disponible en FLORAVA | 11.107 | corte | 0 | n/a (corte) (None) | 1.0 | 0.994 | -1.0 | 2.1 | seco | fin del video |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | Si escuchas pitidos y zumb | 0.0 | 11.067 | 11.07 | — |  |  |  |
| 1 | necesitasesto.... | 0.0 | 2.4 | 2.4 | ¿Escuchas esto? | 0 | 1500 | 0.0 |
| 2 | Escuchasesto? | 0.0 | 0.8 | 0.8 | ¿Escuchas esto? | 0 | -100 | 0.0 |
| 3 | estoqueocohoyomeoidotodoel | 1.24 | 4.4 | 3.16 | — |  |  | 1.24 |
| 4 | peroestomecambiolavida | 4.107 | 5.433 | 1.33 | — |  |  | 2.87 |
| 5 | necesitasesto... | 5.607 | 5.967 | 0.36 | — |  |  | 1.5 |
| 6 | sonlosparches | 5.473 | 6.5 | 1.03 | los parches | -587 | -80 | -0.13 |
| 7 | Tinicalm de floravance un  | 6.54 | 9.433 | 2.89 | Tinalm de Flora Vance. Un parc | -40 | 573 | 1.07 |
| 8 | y por fin puedo relajarme | 9.473 | 11.067 | 1.59 | y por fin puedo relajarme. | -7 | -133 | 2.93 |
| 9 | necesitasesto.... | 11.107 | 11.067 | -0.04 | — |  |  | 1.63 |
| 10 | Haz click en el boton de M | 11.107 | 14.75 | 3.64 | — |  |  | 0.0 |
| 11 | solo disponible en FLORAVA | 11.107 | 14.75 | 3.64 | — |  |  | 0.0 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 218-1150
# transiciones detectadas con señal clara: 33
# n=33
# onset_ms (pico de cambio - inicio whisper de la palabra): media=11.1 mediana=0.0 min=-67 max=100
# height del pico (px), n=33: media=815.2 min=110 max=931 mediana=852
# width del pico (px), n=33: media=626.3 min=438 max=718 mediana=599
# duracion hasta asentar (ms desde el pico), n=21: media=109.5 min=67 max=300
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Si escuchas pitidos y  | 27.9 | 88.0 | 72 | 2 | SOBRE_LA_CARA | -141 | 154 | 411 | 467 | 309 |
| 1 | necesitasesto.... | 30.3 | 46.9 | 54 | 1 | SOBRE_LA_CARA | -54 | 154 | 411 | 467 | 309 |
| 2 | Escuchasesto? | 78.2 | 37.8 | 57 | 1 | sobre_el_cuello | 0 | 154 | 411 | 467 | 309 |
| 3 | estoqueocohoyomeoidoto | 78.2 | 78.1 | 59 | 2 | sobre_el_cuello | 0 | 159 | 396 | 426 | 277 |
| 4 | peroestomecambiolavida | 78.1 | 63.4 | 60 | 1 | sobre_el_cuello | 0 | 193 | 395 | 505 | 324 |
| 5 | necesitasesto... | 30.3 | 47.0 | 54 | 1 | sin_cara |  |  |  |  |  |
| 6 | sonlosparches | 78.3 | 35.5 | 54 | 1 | sin_cara |  |  |  |  |  |
| 7 | Tinicalm de floravance | 78.1 | 74.3 | 64 | 2 | sin_cara |  |  |  |  |  |
| 8 | y por fin puedo relaja | 78.3 | 56.5 | 70 | 1 | sobre_el_cuello | 0 | 215 | 331 | 481 | 317 |
| 9 | necesitasesto.... | 30.3 | 46.5 | 54 | 1 | SOBRE_LA_CARA | -54 | 272 | 379 | 533 | 520 |
| 10 | Haz click en el boton  | 28.8 | 66.9 | 78 | 3 | SOBRE_LA_CARA | -179 | 254 | 402 | 491 | 549 |
| 11 | solo disponible en FLO | 76.4 | 56.5 | 73 | 2 | bajo_el_cuello | 23 | 254 | 402 | 491 | 549 |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «Si escuchas pitidos y zumbidos necesitasesto....» · t=0.65
![0](recortes/ev00_0.65.png)

- familia_tinta: `[('Almarai-Light', 0.262), ('IBMPlexSansDevanagari-Light', 0.186), ('ZenKakuGothicNew-Regular', 0.143)]`
- familia_tal_cual: `[('K2D-Regular', 0.405), ('ZillaSlabHighlight-Regular', 0.318), ('K2D-Medium', 0.127)]`
- estilo_letra: `clara`
- color_letra: `#FEFDFC`
- trazo_rel_alto_letra: `0.052`
- contorno_oscuro_px: `8`
- contorno_color: `#050402`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#5C5533', 'desvio': 58.3}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#938882', 'contraste': None, 'oscurece_anillo_1a6px': [-21.0, 0.3, 0.7, 0.0, 0.0, 0.0], 'sombra_corrida_px': [-18.0, -3.1], 'alto_tinta_px': 71, 'ancho_tinta_px': 256}`

### #2 · «Escuchasesto?» · t=0.65
![2](recortes/ev02_0.65.png)

- familia_tinta: `[('RethinkSans[wght]', 0.557), ('SchibstedGrotesk[wght]', 0.103), ('Almarai-Light', 0.103)]`
- familia_tal_cual: `[('Almarai-Regular', 0.836), ('RethinkSans[wght]', 0.116), ('InterTight[wght]', 0.016)]`
- estilo_letra: `oscura`
- color_letra: `#010101`
- trazo_rel_alto_letra: `0.059`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFCFC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFEFF', 'desvio': 1.0}`
- mayusculas: `False`

### #4 · «peroestomecambiolavida» · t=4.9
![4](recortes/ev04_4.90.png)

- familia_tinta: `[('DidactGothic-Regular', 0.465), ('DMSans[opsz,wght]', 0.17), ('SchibstedGrotesk[wght]', 0.11)]`
- familia_tal_cual: `[('InstrumentSans[wdth,wght]', 0.687), ('DMSans[opsz,wght]', 0.13), ('InterTight[wght]', 0.064)]`
- estilo_letra: `oscura`
- color_letra: `#040404`
- trazo_rel_alto_letra: `0.057`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFCFC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 0.7}`
- mayusculas: `False`

### #6 · «sonlosparches» · t=6.4
![6](recortes/ev06_6.40.png)

- familia_tinta: `[('SchibstedGrotesk[wght]', 0.915), ('InstrumentSans[wdth,wght]', 0.029), ('DMSans[opsz,wght]', 0.015)]`
- familia_tal_cual: `[('AtkinsonHyperlegible-Regular', 0.335), ('Onest[wght]', 0.305), ('Almarai-Regular', 0.159)]`
- estilo_letra: `oscura`
- color_letra: `#030303`
- trazo_rel_alto_letra: `0.063`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFCFC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 0.9}`
- mayusculas: `False`

### #8 · «y por fin puedo relajarme» · t=10.4
![8](recortes/ev08_10.40.png)

- familia_tinta: `[('Sarabun-Light', 0.284), ('InstrumentSans[wdth,wght]', 0.278), ('Almarai-Light', 0.22)]`
- familia_tal_cual: `[('InstrumentSans[wdth,wght]', 0.867), ('Onest[wght]', 0.056), ('Numans-Regular', 0.046)]`
- estilo_letra: `oscura`
- color_letra: `#020202`
- trazo_rel_alto_letra: `0.049`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFCFC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 8.7}`
- mayusculas: `False`

### #10 · «Haz click en el boton de MASINFORMACIONy consiguelostuyos» · t=11.9
![10](recortes/ev10_11.90.png)

- familia_tinta: `[('Roboto-Light', 0.456), ('Almarai-Light', 0.106), ('Yantramanav-Light', 0.055)]`
- familia_tal_cual: `[('InterTight-Italic[wght]', 0.144), ('Thasadith-BoldItalic', 0.057), ('K2D-SemiBoldItalic', 0.049)]`
- estilo_letra: `clara`
- color_letra: `#FEFDFD`
- trazo_rel_alto_letra: `0.05`
- contorno_oscuro_px: `8`
- contorno_color: `#060406`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#586F61', 'desvio': 49.9}`
- mayusculas: `False`
- interlinea_rel: `1.19`
- tamano_renglones: `[0.0364, 0.0459, 0.0355]`
- medida_casa: `{'positivo': False, 'color': '#5C4D36', 'contraste': 1.93, 'oscurece_anillo_1a6px': [13.7, 0.8, -1.0, -0.7, 0.0, 0.0], 'sombra_corrida_px': [-180.5, -21.5], 'alto_tinta_px': 64, 'ancho_tinta_px': 276}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | Si escuchas pitidos y zumb |  | 11.07 | 1.95 | True | escuchas, pitidos, y, zumbidos, necesitasesto.... | #D8AF42 |
| 1 | necesitasesto.... | 0.62 | 2.4 | 0.65 | True | — |  |
| 2 | Escuchasesto? | 0.96 | 0.8 | 0.6 | True | — |  |
| 3 | estoqueocohoyomeoidotodoel |  | 3.16 | 2.1 | True | — |  |
| 4 | peroestomecambiolavida |  | 1.33 | 1.1 | True | — |  |
| 5 | necesitasesto... |  | 0.36 | 0.65 | False | — |  |
| 6 | sonlosparches | 0.83 | 1.03 | 0.65 | True | — |  |
| 7 | Tinicalm de floravance un  | 0.86 | 2.89 | 2.15 | True | — |  |
| 8 | y por fin puedo relajarme | 1.0 | 1.59 | 1.05 | True | — |  |
| 9 | necesitasesto.... |  | -0.04 | 0.65 | False | — |  |
| 10 | Haz click en el boton de M |  | 3.64 | 2.5 | True | de, MASINFORMACIONy, consiguelostuyos | #C27E4A |
| 11 | solo disponible en FLORAVA |  | 3.64 | 1.45 | True | — |  |


## Límites

- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
