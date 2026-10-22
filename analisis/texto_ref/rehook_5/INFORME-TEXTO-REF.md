# Texto de la referencia · rehook 5.mp4

- duración 43.83 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 60 eventos de texto (59 con curva de entrada medible)
- datos reusados del caché: OCR propio (117 s, CPU); transcripción rehook 5.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido+suma_palabras': 4, 'entra_der+escala': 1, 'fundido': 14, 'pop': 1, 'fundido+sube+pop': 7, 'fundido+sube': 3, 'fundido+baja+escala': 2, 'fundido+sube+escala': 7, 'fundido+escala': 3, 'fundido_corto': 5, 'fundido+pop': 4, 'fundido+entra_der+pop': 1, 'fundido+entra_izq': 2, 'fundido+entra_der': 1, 'fundido+baja+pop': 3, 'fundido+baja': 1}
- **easings**: {'lineal': 10, 'in_quad': 2, 'out_quad': 10, 'in_cubic': 12, 'in_out_cubic': 4, 'back_out': 10, 'out_cubic': 11}
- **duración de entrada (cuadros)**: mediana 19 · rango 4-27
- **entrada − inicio de la palabra (ms)**: mediana -367 · rango -1327…1360
- **relación con la cabeza**: {'sobre_el_cuello': 6, 'SOBRE_LA_CARA': 34, 'arriba_de_la_cabeza': 13, 'al_costado_de_la_cara': 5, 'bajo_el_cuello': 2}
- **y del centro del texto (%)**: mediana 59.6
- **familia (1.ª opción sobre la tinta)**: {'RubikIso-Regular': 1, 'BlakaInk-Regular': 1, 'DMSerifDisplay-Regular': 1, 'RuslanDisplay-Regular': 1, 'RubikStorm-Regular': 1, 'Codystar-Light': 1}
- **lectura insuficiente**: 4
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.597, 'h_letra': 0.051}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | OVER | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido | 13 |
| 1 | DEALING | 1.073 | fundido+suma_palabras | 23 | lineal (0.276) | 0.2 | 1.0 | 0.0 | 6.0 |  | sale_arriba+escala | 18 |
| 2 | CONSTANT | 1.573 | entra_der+escala | 24 | in_quad (0.344) | 0.66 | 0.923 | 4.0 | 41.0 |  | fundido+sale_izq+escala | 16 |
| 3 | RINGING | 2.373 | fundido | 15 | out_quad (0.19) | 0.51 | 1.0 | -4.0 | 2.0 |  | fundido+pierde_palabras | 15 |
| 4 | EARS | 2.64 | pop | 22 | in_cubic (0.428) | 0.69 | 1.302 | -2.7 | 5.8 |  | fundido | 16 |
| 5 | HearRelief | 3.24 | fundido+sube+pop | 5 | in_out_cubic (0.083) | 0.28 | 1.143 | 57.0 | -10.0 |  | fundido+sale_der+pop | 5 |
| 6 | Herbal Tinnitus Relief Pat | 3.24 | fundido+sube | 19 | back_out (0.164) | 0.2 | 0.909 | 54.0 | 4.0 |  | fundido | 7 |
| 7 | Free-8-12Hr Relief | 3.273 | fundido | 4 | out_quad (0.078) | 0.31 | 1.021 | -5.0 | 0.0 | seco | fundido+sale_der+pierde_palabras | 7 |
| 9 | SOMETHING | 5.007 | fundido | 23 | lineal (0.214) | 0.48 | 1.0 | 0.0 | -0.5 |  | fundido+pop | 21 |
| 10 | WORTH | 6.14 | fundido+suma_palabras | 13 | lineal (0.182) | 0.27 | 1.028 | -1.0 | 0.0 | seco | fundido+sale_abajo+pop | 10 |
| 11 | TRYING | 6.573 | fundido+baja+escala | 19 | in_cubic (0.246) | 0.28 | 0.294 | -89.0 | -4.0 |  | fundido+pop | 11 |
| 12 | QuietPatch | 7.04 | fundido+sube+escala | 25 | out_cubic (0.496) | 0.23 | 0.681 | 211.0 | 0.0 | seco | fundido+sale_abajo+pierde_palabras | 14 |
| 13 | HearRelief | 7.073 | fundido+sube+pop | 24 | in_cubic (0.261) | 0.2 | 1.089 | 16.0 | -1.0 | desenfoque | fundido+sale_abajo+pop | 14 |
| 14 | RELIEF | 7.04 | fundido+sube+escala | 20 | back_out (0.181) | 0.16 | 0.601 | 89.0 | 6.0 |  | fundido+pop | 21 |
| 15 | ENDS | 7.707 | fundido+escala | 19 | out_quad (0.269) | 0.61 | 0.986 | 5.8 | -6.0 | seco | fundido+sale_arriba+escala | 17 |
| 17 | HOURS | 8.573 | fundido | 23 | in_cubic (0.142) | 0.2 | 0.945 | 4.0 | -2.0 |  | fundido+sale_arriba+pop | 19 |
| 18 | TAKE | 9.173 | fundido | 18 | out_cubic (0.27) | 0.53 | 0.939 | -6.0 | 2.0 | desenfoque | fundido | 22 |
| 19 | OFFER | 9.54 | fundido+sube+pop | 25 | out_cubic (0.127) | 0.36 | 1.114 | 165.6 | 0.0 | seco | fundido+sale_arriba+pop | 22 |
| 20 | AVAILABLE | 9.973 | fundido+sube+escala | 23 | in_cubic (0.577) | 0.23 | 0.311 | 82.0 | 5.0 |  | fundido+sale_izq+escala | 22 |
| 21 | THIS | 10.507 | fundido+sube+escala | 24 | in_out_cubic (0.194) | 0.34 | 0.29 | 90.0 | 3.0 |  | fundido+sale_abajo+escala | 20 |
| 22 | HearRelief | 10.507 | fundido | 24 | lineal (0.11) | 0.18 | 1.019 | -6.0 | 0.0 |  | fundido+sale_arriba+escala | 22 |
| 23 | Herbal Tinnitus Reli | 10.94 | fundido_corto | 12 | out_cubic (0.214) | 0.8 | 1.006 | 0.0 | 2.0 | seco | fundido+sale_der | 8 |
| 24 | LAST | 11.507 | fundido+sube+pop | 25 | back_out (0.115) | 0.53 | 0.636 | 102.0 | 2.0 |  | fundido+sale_abajo+escala | 23 |
| 26 | CONSTANT | 15.573 | fundido+sube | 18 | back_out (0.219) | 0.48 | 0.928 | 22.0 | 4.3 | seco | fundido+pierde_palabras | 13 |
| 27 | BEEN | 16.54 | fundido+escala | 24 | out_cubic (0.156) | 0.6 | 0.211 | 2.0 | 2.0 | zoom | fundido+pierde_palabras | 20 |
| 28 | FOCUS | 18.607 | fundido+pop | 21 | in_cubic (0.216) | 0.27 | 1.0 | 0.0 | 1.0 |  | fundido+pop | 22 |
| 29 | FRUSTRATING | 20.573 | fundido+sube+pop | 24 | lineal (0.28) | 0.54 | 1.149 | 58.0 | 38.1 |  | fundido+pop | 10 |
| 30 | PATCHES | 21.473 | fundido+entra_der+pop | 19 | out_quad (0.237) | 0.19 | 1.056 | 10.1 | 42.0 |  | fundido+sale_der+pierde_palabras | 14 |
| 31 | DESIGNED | 22.54 | fundido+sube+escala | 23 | out_quad (0.379) | 0.54 | 0.365 | 34.0 | -32.0 | seco | fundido+pierde_palabras | 7 |
| 32 | RIGHT | 23.773 | fundido+suma_palabras | 9 | out_quad (0.251) | 0.6 | 1.0 | 0.0 | -6.9 | seco | fundido | 20 |
| 34 | ROUTINE | 25.607 | fundido | 12 | lineal (0.246) | 0.52 | 1.0 | 0.0 | -2.0 | seco | fundido+sale_izq+pierde_palabras | 10 |
| 35 | QuietPatch | 26.84 | fundido+sube | 14 | out_quad (0.246) | 0.29 | 1.025 | 25.5 | 0.0 |  | fundido+sale_arriba | 13 |
| 36 | HearRelief | 26.84 | fundido+entra_izq | 14 | out_cubic (0.191) | 0.28 | 1.028 | -1.0 | -54.0 |  | fundido+sale_abajo+pop | 16 |
| 37 | LOOKING | 27.04 | fundido+pop | 21 | in_cubic (0.353) | 0.3 | 1.039 | -8.4 | -4.0 |  | fundido+sale_arriba+escala | 21 |
| 38 | HearRelief | 28.573 | fundido | 19 | out_cubic (0.133) | 0.27 | 1.022 | 0.0 | 2.0 |  | fundido+sale_arriba+escala | 20 |
| 39 | QuietPatch | 28.54 | fundido | 19 | out_cubic (0.094) | 0.16 | 0.991 | 2.0 | -10.0 |  | fundido+sale_abajo+pop | 15 |
| 40 | Herbal Tinnitus Relief Pat | 28.573 | fundido+baja+escala | 19 | back_out (0.133) | 0.26 | 0.589 | -124.0 | -4.0 |  | fundido+sale_izq+escala | 19 |
| 41 | Natural·Drug-F | 28.573 | fundido | 21 | out_cubic (0.169) | 0.2 | 0.964 | 12.0 | -2.0 |  | fundido+sale_arriba+escala | 16 |
| 43 | lerb | 29.107 | fundido | 23 | in_cubic (0.125) | 0.15 | 0.966 | -6.0 | 0.0 |  | fundido | 23 |
| 44 | Natural·Drug-Free | 29.54 | fundido+entra_der | 10 | out_cubic (0.187) | 0.24 | 1.013 | -2.0 | 38.0 |  | fundido+sale_izq | 13 |
| 45 | Relief | 30.607 | fundido+baja+pop | 23 | out_cubic (0.163) | 0.24 | 0.622 | -62.9 | 10.0 |  | fundido | 5 |
| 46 | AVAILABLE | 31.007 | fundido+baja+pop | 26 | in_out_cubic (0.402) | 0.48 | 0.652 | -21.7 | 14.0 |  | fundido+pop | 6 |
| 47 | NEXT | 31.64 | fundido | 22 | lineal (0.314) | 0.62 | 0.959 | -9.0 | 0.0 |  | fundido_corto | 18 |
| 48 | HOURS | 32.14 | fundido+sube+escala | 19 | in_cubic (0.169) | 0.41 | 0.662 | 89.9 | -8.0 |  | fundido+sale_arriba+escala | 18 |
| 49 | TAKE | 32.673 | fundido+pop | 18 | lineal (0.211) | 0.48 | 1.004 | 1.9 | 9.0 | seco | fundido+sale_abajo+escala | 23 |
| 51 | ANOTHER | 34.54 | fundido_corto | 21 | lineal (0.352) | 0.7 | 0.98 | 4.0 | 0.0 | seco | pop | 24 |
| 52 | CONSTANT | 35.54 | fundido+suma_palabras | 25 | in_quad (0.143) | 0.22 | 0.99 | 5.8 | -12.0 | zoom | fundido+pierde_palabras | 9 |
| 53 | PEACE | 36.673 | fundido+pop | 18 | in_cubic (0.416) | 0.32 | 1.057 | -2.0 | 3.0 | seco | fundido_corto | 14 |
| 54 | QUIET | 37.14 | fundido+sube+escala | 19 | in_cubic (0.338) | 0.55 | 0.305 | 88.0 | 5.0 |  | fundido | 15 |
| 55 | HearRelief | 37.773 | fundido_corto | 17 | back_out (0.239) | 0.86 | 0.996 | 1.0 | 0.0 | seco | sale_abajo+escala | 17 |
| 56 | QuietPatch Herbal Tinnitus | 37.773 | fundido_corto | 17 | back_out (0.241) | 0.84 | 0.987 | 6.0 | 0.0 | seco | fundido+sale_arriba | 18 |
| 57 | FINAL | 37.973 | fundido+sube+pop | 20 | back_out (0.189) | 0.2 | 0.333 | 78.0 | -7.9 |  | fundido | 9 |
| 58 | COUNTDOWN | 38.64 | fundido+entra_izq | 22 | in_cubic (0.27) | 0.48 | 0.954 | -5.1 | -34.0 |  | sale_abajo+escala | 2 |
| 60 | HearRelief | 39.307 | fundido+escala | 15 | out_quad (0.111) | 0.18 | 1.023 | 3.0 | -2.0 |  | fundido+sale_arriba+escala | 5 |
| 61 | QuietPatch | 39.34 | fundido+baja | 14 | back_out (0.159) | 0.25 | 0.965 | -15.0 | -4.0 |  | fundido+sale_arriba+escala | 20 |
| 62 | Herbal TinnitusReliefPatch | 39.34 | fundido | 14 | out_quad (0.111) | 0.25 | 1.008 | 0.0 | -2.0 |  | fundido | 19 |
| 63 | Relief | 39.373 | fundido_corto | 12 | back_out (0.21) | 0.81 | 0.993 | 1.0 | 0.0 | zoom | fundido+sale_abajo+escala | 20 |
| 64 | Natural·Drug-Free· | 39.173 | fundido+baja+pop | 18 | out_quad (0.239) | 0.16 | 1.214 | -41.2 | -4.0 |  | fundido+sale_abajo+escala | 14 |
| 65 | HearRelief | 41.707 | fundido | 17 | lineal (0.135) | 0.21 | 1.0 | -6.0 | -2.0 |  | fundido | 19 |
| 66 | BEFORE | 41.473 | fundido+sube+pop | 27 | in_out_cubic (0.278) | 0.18 | 0.374 | 62.0 | 1.7 | zoom | fundido_corto | 19 |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | OVER | 0.0 | 0.633 | 0.63 | — |  |  |  |
| 1 | DEALING | 1.073 | 1.8 | 0.73 | el ringo | -747 | -840 | 1.07 |
| 2 | CONSTANT | 1.573 | 2.333 | 0.76 | constantes | -1067 | -307 | 0.5 |
| 3 | RINGING | 2.373 | 2.833 | 0.46 | ringo | 533 | 193 | 0.8 |
| 4 | EARS | 2.64 | 3.267 | 0.63 | estás | 1360 | 1747 | 0.27 |
| 5 | HearRelief | 3.24 | 4.9 | 1.66 | — |  |  | 0.6 |
| 6 | Herbal Tinnitus Relief Pat | 3.24 | 4.967 | 1.73 | — |  |  | 0.0 |
| 7 | Free-8-12Hr Relief | 3.273 | 4.967 | 1.69 | — |  |  | 0.03 |
| 9 | SOMETHING | 5.007 | 5.9 | 0.89 | — |  |  | 1.73 |
| 10 | WORTH | 6.14 | 6.533 | 0.39 | — |  |  | 1.13 |
| 11 | TRYING | 6.573 | 7.333 | 0.76 | termina | -1327 | -987 | 0.43 |
| 12 | QuietPatch | 7.04 | 9.2 | 2.16 | — |  |  | 0.47 |
| 13 | HearRelief | 7.073 | 9.2 | 2.13 | — |  |  | 0.03 |
| 14 | RELIEF | 7.04 | 7.933 | 0.89 | — |  |  | -0.03 |
| 15 | ENDS | 7.707 | 8.3 | 0.59 | en | -613 | -100 | 0.67 |
| 17 | HOURS | 8.573 | 9.5 | 0.93 | — |  |  | 0.87 |
| 18 | TAKE | 9.173 | 9.933 | 0.76 | — |  |  | 0.6 |
| 19 | OFFER | 9.54 | 10.467 | 0.93 | oferta | -420 | 187 | 0.37 |
| 20 | AVAILABLE | 9.973 | 10.933 | 0.96 | — |  |  | 0.43 |
| 21 | THIS | 10.507 | 11.467 | 0.96 | — |  |  | 0.53 |
| 22 | HearRelief | 10.507 | 15.967 | 5.46 | — |  |  | 0.0 |
| 23 | Herbal Tinnitus Reli | 10.94 | 15.5 | 4.56 | — |  |  | 0.43 |
| 24 | LAST | 11.507 | 12.467 | 0.96 | — |  |  | 0.57 |
| 26 | CONSTANT | 15.573 | 16.933 | 1.36 | constantes | -1207 | 153 | 4.07 |
| 27 | BEEN | 16.54 | 17.467 | 0.93 | — |  |  | 0.97 |
| 28 | FOCUS | 18.607 | 19.467 | 0.86 | — |  |  | 2.07 |
| 29 | FRUSTRATING | 20.573 | 21.433 | 0.86 | frustrante | 53 | 333 | 1.97 |
| 30 | PATCHES | 21.473 | 23.733 | 2.26 | — |  |  | 0.9 |
| 31 | DESIGNED | 22.54 | 23.267 | 0.73 | — |  |  | 1.07 |
| 32 | RIGHT | 23.773 | 24.4 | 0.63 | — |  |  | 1.23 |
| 34 | ROUTINE | 25.607 | 27.0 | 1.39 | rutina | -33 | 200 | 1.83 |
| 35 | QuietPatch | 26.84 | 28.667 | 1.83 | — |  |  | 1.23 |
| 36 | HearRelief | 26.84 | 32.733 | 5.89 | — |  |  | 0.0 |
| 37 | LOOKING | 27.04 | 27.933 | 0.89 | — |  |  | 0.2 |
| 38 | HearRelief | 28.573 | 30.933 | 2.36 | — |  |  | 1.53 |
| 39 | QuietPatch | 28.54 | 32.733 | 4.19 | — |  |  | -0.03 |
| 40 | Herbal Tinnitus Relief Pat | 28.573 | 32.867 | 4.29 | — |  |  | 0.03 |
| 41 | Natural·Drug-F | 28.573 | 32.867 | 4.29 | — |  |  | 0.0 |
| 43 | lerb | 29.107 | 30.0 | 0.89 | — |  |  | 0.53 |
| 44 | Natural·Drug-Free | 29.54 | 30.233 | 0.69 | — |  |  | 0.43 |
| 45 | Relief | 30.607 | 31.867 | 1.26 | — |  |  | 1.07 |
| 46 | AVAILABLE | 31.007 | 31.8 | 0.79 | — |  |  | 0.4 |
| 47 | NEXT | 31.64 | 32.333 | 0.69 | — |  |  | 0.63 |
| 48 | HOURS | 32.14 | 32.867 | 0.73 | horas, | 120 | 387 | 0.5 |
| 49 | TAKE | 32.673 | 33.467 | 0.79 | — |  |  | 0.53 |
| 51 | ANOTHER | 34.54 | 35.5 | 0.96 | noche | -400 | 260 | 1.87 |
| 52 | CONSTANT | 35.54 | 36.3 | 0.76 | constantes | 60 | 380 | 1.0 |
| 53 | PEACE | 36.673 | 37.233 | 0.56 | — |  |  | 1.13 |
| 54 | QUIET | 37.14 | 37.733 | 0.59 | quietidad. | -140 | -47 | 0.47 |
| 55 | HearRelief | 37.773 | 39.333 | 1.56 | — |  |  | 0.63 |
| 56 | QuietPatch Herbal Tinnitus | 37.773 | 39.367 | 1.59 | — |  |  | 0.0 |
| 57 | FINAL | 37.973 | 38.6 | 0.63 | final | -367 | -40 | 0.2 |
| 58 | COUNTDOWN | 38.64 | 39.333 | 0.69 | — |  |  | 0.67 |
| 60 | HearRelief | 39.307 | 41.8 | 2.49 | — |  |  | 0.67 |
| 61 | QuietPatch | 39.34 | 43.367 | 4.03 | — |  |  | 0.03 |
| 62 | Herbal TinnitusReliefPatch | 39.34 | 43.367 | 4.03 | — |  |  | 0.0 |
| 63 | Relief | 39.373 | 41.9 | 2.53 | — |  |  | 0.03 |
| 64 | Natural·Drug-Free· | 39.173 | 43.2 | 4.03 | — |  |  | -0.2 |
| 65 | HearRelief | 41.707 | 43.367 | 1.66 | — |  |  | 2.53 |
| 66 | BEFORE | 41.473 | 42.333 | 0.86 | — |  |  | -0.23 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 716-812
# transiciones detectadas con señal clara: 181
# n=181
# onset_ms (pico de cambio - inicio whisper de la palabra): media=12.2 mediana=0.0 min=-67 max=100
# height del pico (px), n=181: media=87.7 min=59 max=95 mediana=95
# width del pico (px), n=181: media=477.1 min=145 max=718 mediana=466
# duracion hasta asentar (ms desde el pico), n=165: media=89.5 min=67 max=267
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | OVER | 59.5 | 25.6 | 102 | 1 | sobre_el_cuello | 0 | 412 | 450 | 750 | 766 |
| 1 | DEALING | 59.6 | 39.3 | 96 | 1 | sobre_el_cuello | 0 | 419 | 421 | 748 | 746 |
| 2 | CONSTANT | 59.6 | 48.9 | 82 | 1 | sobre_el_cuello | 0 | 424 | 421 | 762 | 752 |
| 3 | RINGING | 59.6 | 37.4 | 96 | 1 | sobre_el_cuello | 0 | 434 | 416 | 718 | 765 |
| 4 | EARS | 59.6 | 25.9 | 102 | 1 | SOBRE_LA_CARA | -43 | 647 | 229 | 1153 | 406 |
| 5 | HearRelief | 51.2 | 18.1 | 158 | 1 | arriba_de_la_cabeza | 91 | 649 | 229 | 1153 | 407 |
| 6 | Herbal Tinnitus Relief | 59.2 | 35.7 | 302 | 1 | al_costado_de_la_cara | 185 | 649 | 229 | 1153 | 407 |
| 7 | Free-8-12Hr Relief | 81.6 | 24.8 | 192 | 1 | sobre_el_cuello | 0 | 649 | 229 | 1153 | 407 |
| 9 | SOMETHING | 59.6 | 53.1 | 94 | 1 | SOBRE_LA_CARA | -47 | 652 | 219 | 1145 | 392 |
| 10 | WORTH | 59.7 | 32.8 | 92 | 1 | SOBRE_LA_CARA | -23 | 667 | 223 | 1168 | 382 |
| 11 | TRYING | 59.7 | 33.9 | 94 | 1 | SOBRE_LA_CARA | -41 | 653 | 229 | 1153 | 388 |
| 12 | QuietPatch | 22.6 | 31.5 | 512 | 1 | arriba_de_la_cabeza | 463 | 658 | 225 | 1153 | 390 |
| 13 | HearRelief | 25.4 | 13.4 | 213 | 1 | arriba_de_la_cabeza | 559 | 658 | 225 | 1153 | 390 |
| 14 | RELIEF | 59.7 | 31.5 | 98 | 1 | SOBRE_LA_CARA | -43 | 658 | 225 | 1153 | 390 |
| 15 | ENDS | 59.8 | 24.3 | 96 | 1 | SOBRE_LA_CARA | -55 | 662 | 219 | 1141 | 408 |
| 17 | HOURS | 59.7 | 32.2 | 102 | 1 | SOBRE_LA_CARA | -50 | 657 | 223 | 1148 | 407 |
| 18 | TAKE | 59.6 | 25.7 | 108 | 1 | SOBRE_LA_CARA | -58 | 655 | 227 | 1140 | 415 |
| 19 | OFFER | 59.6 | 29.1 | 98 | 1 | SOBRE_LA_CARA | -29 | 651 | 228 | 1165 | 402 |
| 20 | AVAILABLE | 59.7 | 50.6 | 92 | 1 | SOBRE_LA_CARA | -18 | 649 | 226 | 1174 | 392 |
| 21 | THIS | 59.9 | 21.5 | 104 | 1 | SOBRE_LA_CARA | -51 | 640 | 231 | 1151 | 396 |
| 22 | HearRelief | 62.5 | 34.9 | 99 | 2 | SOBRE_LA_CARA | -149 | 640 | 231 | 1151 | 396 |
| 23 | Herbal Tinnitus Reli | 75.9 | 41.5 | 184 | 1 | al_costado_de_la_cara | 102 | 640 | 231 | 1151 | 396 |
| 24 | LAST | 59.9 | 25.2 | 106 | 1 | SOBRE_LA_CARA | -52 | 642 | 231 | 1152 | 401 |
| 26 | CONSTANT | 59.6 | 49.2 | 93 | 1 | bajo_el_cuello | 274 | 465 | 404 | 419 | 1096 |
| 27 | BEEN | 59.5 | 23.5 | 98 | 1 | bajo_el_cuello | 271 | 468 | 404 | 421 | 1097 |
| 28 | FOCUS | 59.6 | 30.2 | 88 | 1 | sobre_el_cuello | 0 | 278 | 385 | 618 | 693 |
| 29 | FRUSTRATING | 59.7 | 64.3 | 92 | 1 | SOBRE_LA_CARA | -34 | 646 | 231 | 1158 | 393 |
| 30 | PATCHES | 59.6 | 35.0 | 94 | 1 | SOBRE_LA_CARA | -50 | 640 | 221 | 1142 | 396 |
| 31 | DESIGNED | 59.6 | 44.1 | 88 | 1 | SOBRE_LA_CARA | -31 | 652 | 228 | 1157 | 403 |
| 32 | RIGHT | 59.6 | 27.8 | 94 | 1 | SOBRE_LA_CARA | -29 | 652 | 230 | 1163 | 396 |
| 34 | ROUTINE | 59.7 | 39.3 | 93 | 1 | SOBRE_LA_CARA | -24 | 653 | 230 | 1168 | 388 |
| 35 | QuietPatch | 25.0 | 33.8 | 492 | 1 | arriba_de_la_cabeza | 425 | 660 | 218 | 1151 | 386 |
| 36 | HearRelief | 22.8 | 29.5 | 129 | 1 | arriba_de_la_cabeza | 648 | 660 | 218 | 1151 | 386 |
| 37 | LOOKING | 59.6 | 39.6 | 106 | 1 | SOBRE_LA_CARA | -34 | 656 | 223 | 1164 | 390 |
| 38 | HearRelief | 32.6 | 14.6 | 74 | 1 | arriba_de_la_cabeza | 513 | 651 | 231 | 1175 | 380 |
| 39 | QuietPatch | 30.4 | 58.5 | 262 | 1 | arriba_de_la_cabeza | 461 | 651 | 231 | 1175 | 380 |
| 40 | Herbal Tinnitus Relief | 37.5 | 51.9 | 155 | 1 | arriba_de_la_cabeza | 378 | 651 | 231 | 1175 | 380 |
| 41 | Natural·Drug-F | 62.0 | 31.3 | 95 | 2 | SOBRE_LA_CARA | -111 | 651 | 231 | 1175 | 380 |
| 43 | lerb | 36.3 | 7.4 | 32 | 1 | arriba_de_la_cabeza | 438 | 646 | 227 | 1150 | 383 |
| 44 | Natural·Drug-Free | 70.4 | 40.4 | 60 | 1 | al_costado_de_la_cara | 36 | 646 | 227 | 1150 | 383 |
| 45 | Relief | 61.3 | 10.7 | 82 | 1 | SOBRE_LA_CARA | -70 | 644 | 231 | 1148 | 406 |
| 46 | AVAILABLE | 59.7 | 50.9 | 90 | 1 | SOBRE_LA_CARA | -35 | 653 | 233 | 1157 | 401 |
| 47 | NEXT | 59.7 | 24.6 | 96 | 1 | SOBRE_LA_CARA | -37 | 653 | 232 | 1157 | 406 |
| 48 | HOURS | 59.7 | 30.9 | 96 | 1 | SOBRE_LA_CARA | -71 | 398 | 260 | 531 | 576 |
| 49 | TAKE | 59.6 | 26.1 | 110 | 1 | SOBRE_LA_CARA | -47 | 390 | 285 | 526 | 617 |
| 51 | ANOTHER | 59.6 | 42.0 | 92 | 1 | SOBRE_LA_CARA | -17 | 289 | 426 | 495 | 636 |
| 52 | CONSTANT | 59.6 | 48.5 | 82 | 1 | SOBRE_LA_CARA | -48 | 650 | 237 | 1138 | 399 |
| 53 | PEACE | 59.5 | 30.6 | 94 | 1 | SOBRE_LA_CARA | -37 | 645 | 243 | 1153 | 393 |
| 54 | QUIET | 59.6 | 26.7 | 90 | 1 | SOBRE_LA_CARA | -49 | 638 | 235 | 1141 | 401 |
| 55 | HearRelief | 63.2 | 22.0 | 156 | 1 | al_costado_de_la_cara | 143 | 643 | 231 | 1142 | 410 |
| 56 | QuietPatch Herbal Tinn | 70.2 | 51.3 | 212 | 2 | al_costado_de_la_cara | 47 | 643 | 231 | 1142 | 410 |
| 57 | FINAL | 59.9 | 26.7 | 96 | 1 | SOBRE_LA_CARA | -21 | 641 | 236 | 1177 | 410 |
| 58 | COUNTDOWN | 59.8 | 56.7 | 88 | 1 | SOBRE_LA_CARA | -54 | 640 | 232 | 1138 | 398 |
| 60 | HearRelief | 36.0 | 19.4 | 104 | 1 | arriba_de_la_cabeza | 396 | 641 | 231 | 1140 | 403 |
| 61 | QuietPatch | 39.4 | 47.6 | 224 | 1 | arriba_de_la_cabeza | 272 | 641 | 231 | 1140 | 403 |
| 62 | Herbal TinnitusReliefP | 44.0 | 40.9 | 139 | 1 | arriba_de_la_cabeza | 226 | 641 | 231 | 1140 | 403 |
| 63 | Relief | 59.5 | 7.8 | 56 | 1 | SOBRE_LA_CARA | -30 | 641 | 231 | 1140 | 403 |
| 64 | Natural·Drug-Free· | 64.3 | 23.8 | 139 | 1 | SOBRE_LA_CARA | -139 | 641 | 231 | 1140 | 403 |
| 65 | HearRelief | 30.7 | 21.3 | 50 | 1 | arriba_de_la_cabeza | 534 | 645 | 236 | 1148 | 413 |
| 66 | BEFORE | 59.7 | 35.4 | 96 | 1 | SOBRE_LA_CARA | -46 | 645 | 236 | 1148 | 413 |


## Eje 3 · Tipografía (recortes ajustados)

### #1 · «DEALING» · t=1.9
![1](recortes/ev01_1.90.png)

- familia_tinta: `[('RubikIso-Regular', 0.183), ('Eater-Regular', 0.175), ('Chokokutai-Regular', 0.073)]`
- familia_tal_cual: `[('AlegreyaSC-Black', 0.375), ('BowlbyOneSC-Regular', 0.305), ('LuckiestGuy-Regular', 0.249)]`
- estilo_letra: `oscura`
- color_letra: `#FFFEFF`
- trazo_rel_alto_letra: `0.113`
- contorno_oscuro_px: `8`
- contorno_color: `#484D58`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#4D5A6D', 'desvio': 47.4}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#FEFDFD', 'contraste': 1.0, 'oscurece_anillo_1a6px': [2.7, 6.2, 5.7, 5.0, 3.7, 3.0], 'sombra_corrida_px': [-14.4, 2.7], 'alto_tinta_px': 73, 'ancho_tinta_px': 294}`

### #9 · «SOMETHING» · t=5.9
![9](recortes/ev09_5.90.png)

- familia_tinta: `[('BlakaInk-Regular', 0.6), ('Blaka-Regular', 0.305), ('Skranji-Bold', 0.013)]`
- familia_tal_cual: `[('BlakaInk-Regular', 0.32), ('LuckiestGuy-Regular', 0.253), ('Nosifer-Regular', 0.083)]`
- estilo_letra: `clara`
- color_letra: `#FFFEFF`
- trazo_rel_alto_letra: `0.114`
- contorno_oscuro_px: `8`
- contorno_color: `#402925`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#542E23', 'desvio': 30.9}`
- mayusculas: `True`
- medida_casa: `{'positivo': True, 'color': '#5A403B', 'contraste': 1.29, 'oscurece_anillo_1a6px': [-28.0, -18.0, -10.8, -8.0, -5.0, -5.7], 'sombra_corrida_px': [-193.0, -25.6], 'alto_tinta_px': 52, 'ancho_tinta_px': 318}`

### #23 · «Herbal Tinnitus Reli» · t=11.4
![23](recortes/ev23_11.40.png)

- familia_tinta: `[('DMSerifDisplay-Regular', 0.272), ('Amita-Bold', 0.151), ('Redressed-Regular', 0.092)]`
- familia_tal_cual: `[('Thasadith-Bold', 0.203), ('K2D-Medium', 0.101), ('LakkiReddy-Regular', 0.087)]`
- estilo_letra: `oscura`
- color_letra: `#170F0F`
- trazo_rel_alto_letra: `0.035`
- contorno_oscuro_px: `0`
- contorno_color: `#B9B2AE`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#C2B9B1', 'desvio': 54.7}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#C1B8B3', 'contraste': 1.0, 'oscurece_anillo_1a6px': [-2.7, 3.0, 1.0, 1.0, 1.0, 1.0], 'sombra_corrida_px': [8.5, 1.7], 'alto_tinta_px': 135, 'ancho_tinta_px': 311}`

### #36 · «HearRelief» · t=27.4
![36](recortes/ev36_27.40.png)

- familia_tinta: `[('RuslanDisplay-Regular', 0.264), ('VollkornSC-Black', 0.076), ('TiltPrism[XROT,YROT]', 0.064)]`
- familia_tal_cual: `[('Redacted-Regular', 0.931), ('ZillaSlabHighlight-Regular', 0.029), ('ZillaSlabHighlight-Bold', 0.015)]`
- estilo_letra: `oscura`
- color_letra: `#554D47`
- trazo_rel_alto_letra: `0.138`
- contorno_oscuro_px: `0`
- contorno_color: `#797069`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#857A6D', 'desvio': 36.7}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#857A70', 'contraste': 1.02, 'oscurece_anillo_1a6px': [-7.3, 3.0, 2.3, 2.7, 2.0, 1.0], 'sombra_corrida_px': [-48.5, 12.9], 'alto_tinta_px': 98, 'ancho_tinta_px': 209}`

### #45 · «Relief» · t=31.4
![45](recortes/ev45_31.40.png)

- familia_tinta: `[('RubikStorm-Regular', 0.187), ('Flavors-Regular', 0.036), ('KulimPark-Bold', 0.029)]`
- familia_tal_cual: `[('Redacted-Regular', 0.807), ('ZillaSlabHighlight-Regular', 0.111), ('ZillaSlabHighlight-Bold', 0.025)]`
- estilo_letra: `oscura`
- color_letra: `#362F30`
- trazo_rel_alto_letra: `0.216`
- contorno_oscuro_px: `0`
- contorno_color: `#76665D`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#7C685A', 'desvio': 27.8}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#7C6B5F', 'contraste': 1.02, 'oscurece_anillo_1a6px': [-13.3, 6.3, 5.7, 0.3, -0.7, -1.0], 'sombra_corrida_px': [6.2, 8.6], 'alto_tinta_px': 34, 'ancho_tinta_px': 63}`

### #60 · «HearRelief» · t=39.9
![60](recortes/ev60_39.90.png)

- familia_tinta: `[('Codystar-Light', 0.453), ('Codystar-Regular', 0.392), ('RalewayDots-Regular', 0.02)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.366), ('Redacted-Regular', 0.235), ('CinzelDecorative-Black', 0.098)]`
- estilo_letra: `clara`
- color_letra: `#E0D7CD`
- trazo_rel_alto_letra: `0.283`
- contorno_oscuro_px: `3`
- contorno_color: `#B3ABA5`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#CEC5BD', 'desvio': 70.0}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#B9B1AA', 'contraste': 1.55, 'oscurece_anillo_1a6px': [-7.0, 1.0, 0.0, 0.0, -0.7, -0.3], 'sombra_corrida_px': [2.0, 2.1], 'alto_tinta_px': 82, 'ancho_tinta_px': 144}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | OVER |  | 0.63 | 0.5 | True | — |  |
| 1 | DEALING | 0.67 | 0.73 | 0.5 | True | — |  |
| 2 | CONSTANT | 0.89 | 0.76 | 0.5 | True | — |  |
| 3 | RINGING | 0.67 | 0.46 | 0.5 | False | — |  |
| 4 | EARS | 0.67 | 0.63 | 0.5 | True | — |  |
| 5 | HearRelief |  | 1.66 | 0.5 | True | — |  |
| 6 | Herbal Tinnitus Relief Pat |  | 1.73 | 1.25 | True | — |  |
| 7 | Free-8-12Hr Relief |  | 1.69 | 0.6 | True | — |  |
| 9 | SOMETHING |  | 0.89 | 0.5 | True | — |  |
| 10 | WORTH |  | 0.39 | 0.5 | False | — |  |
| 11 | TRYING | 0.62 | 0.76 | 0.5 | True | — |  |
| 12 | QuietPatch |  | 2.16 | 0.5 | True | — |  |
| 13 | HearRelief |  | 2.13 | 0.5 | True | — |  |
| 14 | RELIEF |  | 0.89 | 0.5 | True | — |  |
| 15 | ENDS | 0.67 | 0.59 | 0.5 | True | — |  |
| 17 | HOURS |  | 0.93 | 0.5 | True | — |  |
| 18 | TAKE |  | 0.76 | 0.5 | True | — |  |
| 19 | OFFER | 0.73 | 0.93 | 0.5 | True | — |  |
| 20 | AVAILABLE |  | 0.96 | 0.5 | True | — |  |
| 21 | THIS |  | 0.96 | 0.5 | True | — |  |
| 22 | HearRelief |  | 5.46 | 0.5 | True | — |  |
| 23 | Herbal Tinnitus Reli |  | 4.56 | 0.9 | True | — |  |
| 24 | LAST |  | 0.96 | 0.5 | True | — |  |
| 26 | CONSTANT | 0.89 | 1.36 | 0.5 | True | — |  |
| 27 | BEEN |  | 0.93 | 0.5 | True | — |  |
| 28 | FOCUS |  | 0.86 | 0.5 | True | — |  |
| 29 | FRUSTRATING | 0.76 | 0.86 | 0.55 | True | — |  |
| 30 | PATCHES |  | 2.26 | 0.5 | True | — |  |
| 31 | DESIGNED |  | 0.73 | 0.5 | True | — |  |
| 32 | RIGHT |  | 0.63 | 0.5 | True | — |  |
| 34 | ROUTINE | 0.77 | 1.39 | 0.5 | True | — |  |
| 35 | QuietPatch |  | 1.83 | 0.5 | True | — |  |
| 36 | HearRelief |  | 5.89 | 0.5 | True | — |  |
| 37 | LOOKING |  | 0.89 | 0.5 | True | — |  |
| 38 | HearRelief |  | 2.36 | 0.5 | True | — |  |
| 39 | QuietPatch |  | 4.19 | 0.5 | True | — |  |
| 40 | Herbal Tinnitus Relief Pat |  | 4.29 | 1.25 | True | — |  |
| 41 | Natural·Drug-F |  | 4.29 | 0.6 | True | — |  |
| 43 | lerb |  | 0.89 | 0.5 | True | — |  |
| 44 | Natural·Drug-Free |  | 0.69 | 0.75 | False | — |  |
| 45 | Relief |  | 1.26 | 0.5 | True | — |  |
| 46 | AVAILABLE |  | 0.79 | 0.5 | True | — |  |
| 47 | NEXT |  | 0.69 | 0.5 | True | — |  |
| 48 | HOURS | 0.8 | 0.73 | 0.5 | True | — |  |
| 49 | TAKE |  | 0.79 | 0.5 | True | — |  |
| 51 | ANOTHER | 0.67 | 0.96 | 0.5 | True | — |  |
| 52 | CONSTANT | 0.89 | 0.76 | 0.5 | True | — |  |
| 53 | PEACE |  | 0.56 | 0.5 | True | — |  |
| 54 | QUIET | 0.71 | 0.59 | 0.5 | True | — |  |
| 55 | HearRelief |  | 1.56 | 0.5 | True | — |  |
| 56 | QuietPatch Herbal Tinnitus |  | 1.59 | 1.75 | False | — |  |
| 57 | FINAL | 1.0 | 0.63 | 0.5 | True | — |  |
| 58 | COUNTDOWN |  | 0.69 | 0.5 | True | — |  |
| 60 | HearRelief |  | 2.49 | 0.5 | True | — |  |
| 61 | QuietPatch |  | 4.03 | 0.5 | True | — |  |
| 62 | Herbal TinnitusReliefPatch |  | 4.03 | 1.25 | True | — |  |
| 63 | Relief |  | 2.53 | 0.5 | True | — |  |
| 64 | Natural·Drug-Free· |  | 4.03 | 0.75 | True | — |  |
| 65 | HearRelief |  | 1.66 | 0.5 | True | — |  |
| 66 | BEFORE |  | 0.86 | 0.5 | True | — |  |


## Límites

- se midió una muestra de 60 eventos de 68 (--max-eventos)
- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
