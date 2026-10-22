# Texto de la referencia · jj2.mp4

- duración 25.47 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 27 eventos de texto (26 con curva de entrada medible)
- datos reusados del caché: OCR de 2e939bbe2f39d9ec\_analisis\_work_sin_gemini\jj2\ocr_denso.json; transcripción jj2.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido_corto': 8, 'pop': 1, 'fundido+escala': 3, 'fundido': 3, 'fundido+sube+pop': 1, 'fundido+baja+pop': 2, 'fundido+suma_palabras': 1, 'corte': 6, 'baja+escala': 1}
- **easings**: {'back_out': 7, 'in_cubic': 3, 'out_cubic': 4, 'n/a (≤3 cuadros)': 1, 'out_quad': 1, 'n/a (corte)': 6, 'lineal': 3, 'in_quad': 1}
- **duración de entrada (cuadros)**: mediana 10 · rango 0-20
- **entrada − inicio de la palabra (ms)**: mediana -147 · rango -1707…1773
- **relación con la cabeza**: {'sin_cara': 14, 'bajo_el_cuello': 8, 'sobre_el_cuello': 4, 'SOBRE_LA_CARA': 1}
- **y del centro del texto (%)**: mediana 72.7
- **familia (1.ª opción sobre la tinta)**: {'Thasadith-Bold': 1, 'RubikBurned-Regular': 1, 'Gantari[wght]': 2, 'RubikPixels-Regular': 1, 'Akshar[wght]': 1}
- **lectura insuficiente**: 3
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.729, 'h_letra': 0.032}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | dia O 6 anos con tinnitus | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | sale_arriba+escala | 14 |
| 1 | escuchandoestepinche zumbi | 2.507 | fundido_corto | 6 | back_out (0.172) | 1.0 | 0.959 | -6.0 | 0.0 | seco | escala | 21 |
| 2 | ni de noche | 4.573 | pop | 18 | in_cubic (0.71) | 0.77 | 0.6 | 0.0 | 3.0 | seco | pop | 1 |
| 3 | Tinicalm | 5.107 | fundido+escala | 20 | out_cubic (0.196) | 0.27 | 1.011 | 6.0 | -2.0 | seco | fundido_corto | 20 |
| 4 | by Floravance | 5.107 | fundido | 20 | out_cubic (0.13) | 0.27 | 1.025 | -4.1 | -10.0 | seco | fundido+sale_izq+pierde_palabras | 23 |
| 5 | 12Piezas | 5.173 | fundido+sube+pop | 20 | in_cubic (0.639) | 0.19 | 0.839 | 22.1 | 6.0 | seco | fundido+sale_der+pop | 22 |
| 6 | ya probé de todo y nada a  | 5.073 | fundido+baja+pop | 4 | n/a (≤3 cuadros) (None) | 0.17 | 3.138 | -17.0 | -11.0 | seco | corte | 0 |
| 7 | byftoa | 7.407 | fundido+suma_palabras | 12 | out_quad (0.117) | 0.17 | 1.039 | 7.0 | 2.0 |  | sale_arriba+escala | 15 |
| 8 | antesmanejabatodoel dia co | 8.873 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido | 5 |
| 9 | volviéndomeloco | 11.573 | fundido | 5 | lineal (0.201) | 0.49 | 1.0 | 0.0 | 0.0 | seco | fundido+sale_izq+pop | 5 |
| 10 | esta semana se calmoy mane | 12.64 | fundido+baja+pop | 19 | lineal (0.161) | 0.27 | 1.407 | -56.0 | -6.0 |  | fundido+sale_arriba+escala | 8 |
| 11 | tranquilo | 15.14 | fundido+escala | 18 | out_cubic (0.11) | 0.51 | 0.665 | 12.0 | 4.0 | seco | fundido | 15 |
| 12 | pensaba queya nohabia nada | 16.507 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fundido | 3 |
| 13 | Tinicalm | 18.273 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 2.0 | seco | fundido+escala | 21 |
| 14 | y miralo ahora | 18.173 | fundido | 3 | lineal (0.177) | 0.4 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 15 | se llaman parches tinicalm | 19.073 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | zoom | corte | 0 |
| 16 | Tinicalm | 20.74 | fundido_corto | 16 | back_out (0.235) | 0.83 | 1.011 | -2.0 | 4.0 | seco | fundido_corto | 15 |
| 17 | byFloravance | 20.74 | fundido_corto | 14 | back_out (0.218) | 0.9 | 1.0 | 0.0 | 0.0 | seco | fundido_corto | 17 |
| 18 | y los puedes conseguir en  | 20.74 | fundido_corto | 12 | back_out (0.226) | 1.0 | 1.015 | -2.0 | 0.0 | seco | fundido_corto | 12 |
| 19 | Recupera silencio | 22.973 | fundido_corto | 8 | back_out (0.198) | 1.0 | 1.008 | 5.0 | 0.0 | seco | fin del video |  |
| 20 | Tinicalm | 22.973 | fundido_corto | 4 | back_out (0.129) | 1.0 | 0.982 | -5.0 | -1.0 | seco | fin del video |  |
| 21 | byFloravance | 22.973 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | fin del video |  |
| 22 | Haz clic en el boton de MA | 22.973 | fundido_corto | 11 | out_cubic (0.215) | 0.76 | 1.0 | 0.0 | 0.5 | seco | fin del video |  |
| 23 | Perdida | 23.24 | fundido+escala | 3 | in_quad (0.163) | 0.5 | 0.886 | -13.2 | 0.0 | seco | fin del video |  |
| 24 | Efectivo | 22.973 | baja+escala | 11 | in_cubic (0.114) | 1.16 | 0.701 | -24.0 | 0.0 | desenfoque | fin del video |  |
| 25 | Garantia de30 dias Compra2 | 22.973 | corte | 0 | n/a (corte) (None) | 1.0 | 0.996 | 0.0 | 0.0 | seco | fin del video |  |
| 26 | Envio gratis Pidelo en Flo | 22.973 | fundido_corto | 11 | back_out (0.223) | 1.0 | 0.953 | 11.0 | 0.0 | seco | corte | 0 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | dia O 6 anos con tinnitus | 0.0 | 2.467 | 2.47 | Día 0, 6 años con Tinitus | 0 | 247 |  |
| 1 | escuchandoestepinche zumbi | 2.507 | 4.4 | 1.89 | escuchando este pinche zumbido | 287 | 160 | 2.51 |
| 2 | ni de noche | 4.573 | 5.133 | 0.56 | ni de noche. | 113 | 53 | 2.07 |
| 3 | Tinicalm | 5.107 | 7.933 | 2.83 | — |  |  | 0.53 |
| 4 | by Floravance | 5.107 | 6.467 | 1.36 | — |  |  | 0.0 |
| 5 | 12Piezas | 5.173 | 6.433 | 1.26 | — |  |  | 0.07 |
| 6 | ya probé de todo y nada a  | 5.073 | 7.867 | 2.79 | Ya probé de todo y nada, a ver | -247 | -33 | -0.1 |
| 7 | byftoa | 7.407 | 7.933 | 0.53 | — |  |  | 2.33 |
| 8 | antesmanejabatodoel dia co | 8.873 | 11.7 | 2.83 | — |  |  | 1.47 |
| 9 | volviéndomeloco | 11.573 | 12.767 | 1.19 | volviéndome loco. | -267 | 67 | 2.7 |
| 10 | esta semana se calmoy mane | 12.64 | 15.2 | 2.56 | Esta semana se calmó y manejar | -340 | 120 | 1.07 |
| 11 | tranquilo | 15.14 | 15.7 | 0.56 | tranquilo. | 60 | 80 | 2.5 |
| 12 | pensaba queya nohabia nada | 16.507 | 18.233 | 1.73 | pensaba que ya no había | -193 | 733 | 1.37 |
| 13 | Tinicalm | 18.273 | 20.467 | 2.19 | Tinicalm | -1707 | -213 | 1.77 |
| 14 | y miralo ahora | 18.173 | 19.033 | 0.86 | Y míralo ahora, | -207 | -7 | -0.1 |
| 15 | se llaman parches tinicalm | 19.073 | 20.7 | 1.63 | se llaman parches Tinicalm | -147 | 20 | 0.9 |
| 16 | Tinicalm | 20.74 | 22.933 | 2.19 | Tinicalm | 760 | 2253 | 1.67 |
| 17 | byFloravance | 20.74 | 22.933 | 2.19 | Floravances | -1000 | 693 | 0.0 |
| 18 | y los puedes conseguir en  | 20.74 | 22.933 | 2.19 | y los puedes conseguir en Flor | 60 | 33 | 0.0 |
| 19 | Recupera silencio | 22.973 | 25.25 | 2.28 | — |  |  | 2.23 |
| 20 | Tinicalm | 22.973 | 25.25 | 2.28 | — |  |  | 0.0 |
| 21 | byFloravance | 22.973 | 25.25 | 2.28 | Floravances | 1233 | 3010 | 0.0 |
| 22 | Haz clic en el boton de MA | 22.973 | 25.25 | 2.28 | en el botón de más información | -807 | 150 | 0.0 |
| 23 | Perdida | 23.24 | 25.25 | 2.01 | — |  |  | 0.27 |
| 24 | Efectivo | 22.973 | 25.25 | 2.28 | — |  |  | -0.27 |
| 25 | Garantia de30 dias Compra2 | 22.973 | 25.25 | 2.28 | — |  |  | 0.0 |
| 26 | Envio gratis Pidelo en Flo | 22.973 | 22.933 | -0.04 | conseguir en Floravances .com. | 1773 | 33 | 0.0 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-711 y 103-1073
# transiciones detectadas con señal clara: 89
# n=89
# onset_ms (pico de cambio - inicio whisper de la palabra): media=10.1 mediana=0.0 min=-67 max=100
# height del pico (px), n=89: media=801.0 min=39 max=969 mediana=873
# width del pico (px), n=89: media=632.1 min=41 max=710 mediana=710
# duracion hasta asentar (ms desde el pico), n=17: media=151.0 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | dia O 6 anos con tinni | 72.7 | 68.5 | 60 | 1 | sin_cara |  |  |  |  |  |
| 1 | escuchandoestepinche z | 73.0 | 68.6 | 63 | 2 | bajo_el_cuello | 451 | 386 | 425 | 309 | 1036 |
| 2 | ni de noche | 72.8 | 33.3 | 67 | 1 | bajo_el_cuello | 18 | 387 | 408 | 776 | 579 |
| 3 | Tinicalm | 34.2 | 45.4 | 217 | 1 | sin_cara |  |  |  |  |  |
| 4 | by Floravance | 38.7 | 25.4 | 73 | 1 | sin_cara |  |  |  |  |  |
| 5 | 12Piezas | 64.1 | 13.5 | 49 | 1 | sin_cara |  |  |  |  |  |
| 6 | ya probé de todo y nad | 72.9 | 75.5 | 68 | 2 | sin_cara |  |  |  |  |  |
| 7 | byftoa | 40.2 | 12.1 | 81 | 1 | sin_cara |  |  |  |  |  |
| 8 | antesmanejabatodoel di | 72.9 | 75.7 | 61 | 2 | sobre_el_cuello | 0 | 514 | 141 | 612 | 493 |
| 9 | volviéndomeloco | 72.8 | 49.5 | 56 | 1 | sobre_el_cuello | 0 | 630 | -10 | 848 | 431 |
| 10 | esta semana se calmoy  | 72.9 | 69.3 | 65 | 2 | bajo_el_cuello | 166 | 553 | 108 | 297 | 755 |
| 11 | tranquilo | 72.9 | 25.8 | 66 | 1 | bajo_el_cuello | 58 | 36 | 516 | 353 | 617 |
| 12 | pensaba queya nohabia  | 72.9 | 70.3 | 61 | 2 | sobre_el_cuello | 0 | 37 | 532 | 415 | 573 |
| 13 | Tinicalm | 64.0 | 16.7 | 63 | 1 | bajo_el_cuello | 129 | 406 | 298 | 302 | 857 |
| 14 | y miralo ahora | 72.9 | 41.1 | 71 | 1 | bajo_el_cuello | 296 | 406 | 298 | 302 | 857 |
| 15 | se llaman parches tini | 72.8 | 74.0 | 61 | 1 | bajo_el_cuello | 276 | 434 | 275 | 339 | 833 |
| 16 | Tinicalm | 53.8 | 25.7 | 93 | 1 | SOBRE_LA_CARA | -25 | 348 | 224 | 195 | 691 |
| 17 | byFloravance | 56.3 | 12.4 | 32 | 1 | sobre_el_cuello | 0 | 348 | 224 | 195 | 691 |
| 18 | y los puedes conseguir | 72.9 | 73.9 | 61 | 2 | bajo_el_cuello | 104 | 348 | 224 | 195 | 691 |
| 19 | Recupera silencio | 26.2 | 73.1 | 263 | 2 | sin_cara |  |  |  |  |  |
| 20 | Tinicalm | 43.3 | 26.2 | 103 | 1 | sin_cara |  |  |  |  |  |
| 21 | byFloravance | 45.8 | 12.9 | 38 | 1 | sin_cara |  |  |  |  |  |
| 22 | Haz clic en el boton d | 59.2 | 54.0 | 64 | 2 | sin_cara |  |  |  |  |  |
| 23 | Perdida | 67.3 | 6.0 | 24 | 1 | sin_cara |  |  |  |  |  |
| 24 | Efectivo | 67.4 | 6.0 | 22 | 1 | sin_cara |  |  |  |  |  |
| 25 | Garantia de30 dias Com | 80.7 | 49.2 | 67 | 5 | sin_cara |  |  |  |  |  |
| 26 | Envio gratis Pidelo en | 85.2 | 49.2 | 82 | 2 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «dia O 6 anos con tinnitus» · t=0.9
![0](recortes/ev00_0.90.png)

- familia_tinta: `[('Thasadith-Bold', 0.721), ('MergeOne-Regular', 0.102), ('KumbhSans[YOPQ,wght]', 0.092)]`
- familia_tal_cual: `[('Gantari[wght]', 0.398), ('Sora[wght]', 0.332), ('WixMadeforText-Medium', 0.071)]`
- estilo_letra: `oscura`
- color_letra: `#020202`
- trazo_rel_alto_letra: `0.066`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFCFC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 1.1}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #4 · «by Floravance» · t=5.9
![4](recortes/ev04_5.90.png)

- familia_tinta: `[('RubikBurned-Regular', 0.374), ('AreYouSerious-Regular', 0.216), ('Miniver-Regular', 0.126)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.509), ('Redacted-Regular', 0.186), ('ZillaSlabHighlight-Bold', 0.055)]`
- estilo_letra: `oscura`
- color_letra: `#32404D`
- trazo_rel_alto_letra: `0.056`
- contorno_oscuro_px: `0`
- contorno_color: `#637B87`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#658E99', 'desvio': 38.6}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#8B959F', 'contraste': 1.19, 'oscurece_anillo_1a6px': [-19.3, 4.8, 11.0, 0.7, -1.3, -2.0], 'sombra_corrida_px': [-16.5, 1.8], 'alto_tinta_px': 42, 'ancho_tinta_px': 173}`

### #9 · «volviéndomeloco» · t=12.4
![9](recortes/ev09_12.40.png)

- familia_tinta: `[('Gantari[wght]', 0.638), ('Sen[wght]', 0.22), ('KumbhSans[YOPQ,wght]', 0.062)]`
- familia_tal_cual: `[('RedditSans-Regular', 0.661), ('ABeeZee-Regular', 0.081), ('KumbhSans[YOPQ,wght]', 0.074)]`
- estilo_letra: `oscura`
- color_letra: `#020202`
- trazo_rel_alto_letra: `0.071`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFCFC`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 1.2}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #13 · «Tinicalm» · t=18.9
![13](recortes/ev13_18.90.png)

- familia_tinta: `[('RubikPixels-Regular', 0.061), ('Unlock-Regular', 0.059), ('Nosifer-Regular', 0.048)]`
- familia_tal_cual: `[('Redacted-Regular', 0.709), ('ZillaSlabHighlight-Regular', 0.207), ('ZillaSlabHighlight-Bold', 0.061)]`
- estilo_letra: `clara`
- color_letra: `#C3D3E7`
- trazo_rel_alto_letra: `0.062`
- contorno_oscuro_px: `7`
- contorno_color: `#92A7C0`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#4688AF', 'desvio': 23.4}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#8CAFCF', 'contraste': 1.31, 'oscurece_anillo_1a6px': [-11.7, 13.5, 8.7, 1.3, -0.3, 0.0], 'sombra_corrida_px': [2.5, -2.3], 'alto_tinta_px': 37, 'ancho_tinta_px': 107}`

### #18 · «y los puedes conseguir en floravances.com» · t=21.4
![18](recortes/ev18_21.40.png)

- familia_tinta: `[('Gantari[wght]', 0.349), ('BellotaText-Bold', 0.094), ('MergeOne-Regular', 0.076)]`
- familia_tal_cual: `[('Carme-Regular', 0.318), ('BellotaText-Bold', 0.228), ('Manjari-Regular', 0.078)]`
- estilo_letra: `oscura`
- color_letra: `#0D0D0D`
- trazo_rel_alto_letra: `0.223`
- contorno_oscuro_px: `0`
- contorno_color: `#FCFBFB`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#FFFFFF', 'desvio': 55.8}`
- mayusculas: `False`
- interlinea_rel: `1.03`
- tamano_renglones: `[0.0323, 0.0323]`

### #22 · «Haz clic en el boton de MAS INFORMACION» · t=23.4
![22](recortes/ev22_23.40.png)

- familia_tinta: `[('Akshar[wght]', 0.164), ('NovaMono', 0.126), ('PortLligatSans-Regular', 0.119)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.548), ('ZillaSlabHighlight-Bold', 0.391), ('Redacted-Regular', 0.06)]`
- estilo_letra: `clara`
- color_letra: `#FFF6DC`
- trazo_rel_alto_letra: `0.06`
- contorno_oscuro_px: `8`
- contorno_color: `#837A5A`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#695B29', 'desvio': 29.9}`
- mayusculas: `False`
- interlinea_rel: `1.17`
- tamano_renglones: `[0.025, 0.0198]`
- medida_casa: `{'positivo': True, 'color': '#EED59A', 'contraste': 3.26, 'oscurece_anillo_1a6px': [-7.3, 6.3, 4.3, 1.3, 1.3, 1.7], 'sombra_corrida_px': [-2.3, 1.5], 'alto_tinta_px': 96, 'ancho_tinta_px': 345}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | dia O 6 anos con tinnitus | 0.94 | 2.47 | 0.95 | True | — |  |
| 1 | escuchandoestepinche zumbi | 0.9 | 1.89 | 1.95 | False | — |  |
| 2 | ni de noche | 1.0 | 0.56 | 0.5 | True | — |  |
| 3 | Tinicalm |  | 2.83 | 0.5 | True | — |  |
| 4 | by Floravance |  | 1.36 | 0.6 | True | — |  |
| 5 | 12Piezas |  | 1.26 | 0.5 | True | — |  |
| 6 | ya probé de todo y nada a  | 1.0 | 2.79 | 1.95 | True | — |  |
| 7 | byftoa |  | 0.53 | 0.5 | True | — |  |
| 8 | antesmanejabatodoel dia co |  | 2.83 | 2.1 | True | — |  |
| 9 | volviéndomeloco | 0.97 | 1.19 | 0.75 | True | — |  |
| 10 | esta semana se calmoy mane | 0.99 | 2.56 | 1.95 | True | — |  |
| 11 | tranquilo | 1.0 | 0.56 | 0.5 | True | — |  |
| 12 | pensaba queya nohabia nada | 0.74 | 1.73 | 1.55 | True | — |  |
| 13 | Tinicalm | 1.0 | 2.19 | 0.5 | True | — |  |
| 14 | y miralo ahora | 1.0 | 0.86 | 0.6 | True | — |  |
| 15 | se llaman parches tinicalm | 1.0 | 1.63 | 1.15 | True | — |  |
| 16 | Tinicalm | 1.0 | 2.19 | 0.5 | True | — |  |
| 17 | byFloravance | 0.87 | 2.19 | 0.6 | True | — |  |
| 18 | y los puedes conseguir en  | 0.99 | 2.19 | 1.75 | True | — |  |
| 19 | Recupera silencio |  | 2.28 | 0.8 | True | — |  |
| 20 | Tinicalm |  | 2.28 | 0.5 | True | — |  |
| 21 | byFloravance | 0.87 | 2.28 | 0.6 | True | — |  |
| 22 | Haz clic en el boton de MA | 0.87 | 2.28 | 1.6 | True | clic, en, el, boton, de, MAS, INFORMACION | #D5B665 |
| 23 | Perdida |  | 2.01 | 0.5 | True | — |  |
| 24 | Efectivo |  | 2.28 | 0.5 | True | — |  |
| 25 | Garantia de30 dias Compra2 |  | 2.28 | 4.15 | False | — |  |
| 26 | Envio gratis Pidelo en Flo | 0.62 | -0.04 | 1.6 | False | — |  |


## Límites

- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
