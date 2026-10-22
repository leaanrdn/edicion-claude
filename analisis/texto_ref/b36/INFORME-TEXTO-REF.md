# Texto de la referencia · b36.mp4

- duración 34.53 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 45 eventos de texto (44 con curva de entrada medible)
- datos reusados del caché: OCR propio (54 s, CPU); transcripción b36.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 1, 'fundido+baja+escala': 3, 'fundido_corto': 8, 'fundido+pop': 3, 'fundido+baja+pop': 5, 'fundido+escala': 3, 'fundido+sube+pop': 5, 'fundido': 6, 'suma_palabras': 1, 'sube+pop': 1, 'baja+escala': 1, 'escala': 2, 'entra_izq+pop': 1, 'pop': 2, 'fundido+suma_palabras': 1, 'fundido+entra_der+pop': 1, 'fundido+entra_izq+pop': 1}
- **easings**: {'out_cubic': 8, 'lineal': 6, 'in_cubic': 12, 'back_out': 7, 'in_out_cubic': 2, 'out_quad': 5, 'in_quad': 4}
- **duración de entrada (cuadros)**: mediana 19 · rango 4-27
- **entrada − inicio de la palabra (ms)**: mediana -74 · rango -513…647
- **relación con la cabeza**: {'bajo_el_cuello': 39, 'sin_cara': 6}
- **y del centro del texto (%)**: mediana 76.3
- **familia (1.ª opción sobre la tinta)**: {'RubikPixels-Regular': 1, 'Silkscreen-Bold': 1, 'PaletteMosaic-Regular': 1, 'PixelifySans[wght]': 1, 'KarlaTamilInclined-Bold': 1, 'Phetsarath-Regular': 1}
- **lectura insuficiente**: 10
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': False, 'karaoke': None, 'y_centro': 0.763, 'h_letra': 0.0359}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | meses | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | fundido+escala | 19 |
| 1 | hacia | 0.507 | fundido+baja+escala | 26 | out_cubic (0.114) | 0.17 | 0.308 | -119.0 | 12.0 | seco | fundido+sale_arriba+escala | 14 |
| 2 | misma pregunta | 1.24 | fundido_corto | 19 | lineal (0.369) | 0.83 | 1.014 | 1.0 | 0.0 | seco | fundido+sale_der+escala | 22 |
| 3 | todos los | 1.707 | fundido+pop | 20 | in_cubic (0.539) | 0.16 | 1.083 | 3.0 | 6.0 |  | pierde_palabras | 11 |
| 4 | realmente eotas | 2.64 | fundido_corto | 16 | back_out (0.293) | 1.04 | 0.984 | 1.0 | 1.0 | seco | fundido+sale_arriba+pop | 21 |
| 5 | capsulas | 3.173 | fundido+baja+pop | 20 | in_out_cubic (0.11) | 0.29 | 0.195 | -103.0 | -31.4 | seco | fundido+pop | 24 |
| 6 | ayudar | 3.773 | fundido+escala | 17 | in_cubic (3.645) | 0.62 | 0.968 | 1.2 | 0.0 | seco | fundido+pop | 16 |
| 7 | lapanza | 4.04 | fundido+baja+escala | 25 | out_quad (0.127) | 0.17 | 0.384 | -116.0 | 8.0 | seco | fundido+sale_arriba+escala | 22 |
| 8 | dela | 4.473 | fundido+sube+pop | 27 | in_out_cubic (0.332) | 0.15 | 0.714 | 42.0 | -8.0 | seco | corte | 0 |
| 9 | menopausia | 5.573 | fundido | 8 | in_quad (0.15) | 0.15 | 1.0 | -2.0 | 0.0 |  | sale_arriba+escala | 23 |
| 10 | hoy tengo | 6.04 | suma_palabras | 15 | back_out (0.255) | 1.0 | 0.984 | 1.0 | -1.9 | seco | fundido | 14 |
| 11 | un suplemento | 7.607 | fundido_corto | 19 | back_out (0.272) | 0.93 | 1.0 | 0.0 | 1.0 | seco | fundido+escala | 18 |
| 12 | generico | 8.64 | fundido_corto | 7 | back_out (0.153) | 0.78 | 1.042 | 7.1 | 0.0 | seco | fundido_corto | 21 |
| 13 | esta | 9.04 | fundido+sube+pop | 12 | lineal (0.122) | 0.62 | 0.619 | 84.9 | 34.0 |  | pop | 23 |
| 14 | formulado | 9.04 | sube+pop | 24 | lineal (0.272) | 0.94 | 0.828 | 63.0 | 38.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |
| 15 | especificamente | 10.007 | fundido+baja+escala | 21 | in_cubic (1.578) | 0.56 | 0.55 | -34.0 | 4.0 | seco | escala | 21 |
| 16 | desequilibrio | 10.973 | fundido | 17 | out_quad (0.152) | 0.5 | 0.969 | 0.0 | 0.0 | seco | corte | 1 |
| 17 | menopausia | 11.973 | baja+escala | 23 | lineal (0.171) | 0.66 | 0.506 | -45.8 | -15.0 | seco | sale_der+escala | 23 |
| 18 | sobre | 13.007 | fundido_corto | 21 | back_out (0.315) | 1.08 | 0.969 | 0.0 | 0.0 |  | fundido+pop | 22 |
| 19 | equilibrio | 13.473 | escala | 26 | out_cubic (0.24) | 0.75 | 0.756 | -13.2 | 1.0 | seco | fundido+sale_der+escala | 23 |
| 20 | estrogeno | 14.34 | entra_izq+pop | 16 | out_quad (0.227) | 1.12 | 0.48 | 2.2 | -18.0 | seco | fundido | 15 |
| 21 | ayuda | 14.507 | fundido+baja+pop | 26 | out_cubic (0.157) | 0.16 | 0.739 | -102.3 | 4.0 |  | fundido+sale_abajo+escala | 23 |
| 22 | reducir | 15.24 | fundido_corto | 15 | in_cubic (0.475) | 0.88 | 0.985 | 1.0 | 0.0 | seco | fundido+sale_abajo+escala | 15 |
| 23 | cortisolelevado | 15.74 | fundido+escala | 19 | in_cubic (0.249) | 0.51 | 0.851 | 9.0 | 0.0 | seco | fundido | 16 |
| 24 | elmetabolismo | 17.473 | fundido+pop | 27 | out_cubic (0.159) | 0.48 | 2.054 | -0.6 | 4.8 |  | fundido | 17 |
| 25 | hormonal | 18.64 | fundido+pop | 20 | in_cubic (0.35) | 0.52 | 0.982 | 1.2 | -2.9 | zoom | fundido+sale_izq+escala | 20 |
| 26 | fondo | 19.307 | pop | 17 | in_cubic (11.551) | 0.99 | 1.063 | -0.5 | 0.0 | seco | sale_abajo+escala | 18 |
| 27 | primeras semanas | 20.207 | fundido_corto | 18 | back_out (0.31) | 1.02 | 1.003 | -0.2 | 2.0 | seco | fundido | 19 |
| 28 | la hinchazon | 21.273 | fundido+baja+pop | 18 | out_quad (0.09) | 0.17 | 0.457 | -76.9 | -70.0 |  | fundido+escala | 16 |
| 29 | empieza | 21.807 | fundido+sube+pop | 15 | in_quad (0.414) | 0.16 | 1.16 | 17.0 | -2.0 | seco | pierde_palabras | 19 |
| 30 | la dureza | 22.507 | fundido+suma_palabras | 24 | back_out (0.218) | 0.17 | 0.984 | 1.0 | 3.0 | seco | fundido+sale_izq+pop | 22 |
| 31 | abdominalempieza | 23.307 | fundido | 15 | out_quad (0.118) | 0.33 | 0.969 | 0.0 | 0.0 | seco | fundido+sale_abajo+pierde_palabras | 3 |
| 32 | aaflojarse | 24.107 | fundido+sube+pop | 23 | in_cubic (0.604) | 0.4 | 1.185 | 18.0 | -5.0 |  | corte | 0 |
| 33 | lapanza | 25.073 | fundido+entra_der+pop | 24 | in_cubic (0.891) | 0.49 | 1.246 | -32.8 | 34.0 | desenfoque | fundido+escala | 14 |
| 34 | empieza a | 25.707 | fundido+escala | 19 | in_cubic (4.391) | 0.63 | 0.961 | -6.5 | 0.0 | seco | fundido+sale_izq+pop | 21 |
| 35 | ceder | 26.04 | escala | 24 | out_cubic (0.453) | 1.0 | 0.57 | -9.4 | -6.0 | seco | pop | 20 |
| 36 | golpede | 27.507 | fundido | 22 | lineal (0.222) | 0.5 | 1.0 | 0.0 | 2.0 | seco | fundido+sale_der+pop | 21 |
| 37 | forma gradual | 28.04 | fundido_corto | 18 | out_cubic (0.334) | 0.93 | 0.984 | 1.0 | 2.0 | seco | fundido+sale_der+escala | 16 |
| 38 | ysostenida | 29.207 | pop | 4 | in_quad (0.21) | 1.03 | 1.293 | 5.0 | 10.0 | seco | fundido+sale_der+pop | 23 |
| 39 | sdel | 30.24 | fundido | 17 | out_cubic (0.159) | 0.16 | 1.0 | 0.0 | 6.0 | seco | fundido_corto | 13 |
| 40 | despues | 30.04 | fundido+baja+pop | 24 | out_cubic (0.196) | 0.18 | 0.736 | -31.0 | 6.8 | seco | fundido_corto | 20 |
| 41 | natural | 30.973 | fundido | 25 | lineal (0.353) | 0.16 | 0.952 | -5.0 | 2.0 | seco | fundido+sale_abajo+pop | 17 |
| 42 | hormonas sinteticas | 31.807 | fundido+sube+pop | 14 | in_quad (0.339) | 0.25 | 0.941 | 16.5 | 14.3 | seco | fundido | 3 |
| 43 | garantia | 32.74 | fundido+entra_izq+pop | 19 | in_cubic (0.386) | 0.51 | 2.048 | -16.0 | -17.0 |  | sale_izq+escala | 19 |
| 44 | locO | 33.673 | fundido+baja+pop | 20 | in_cubic (0.764) | 0.16 | 0.168 | -30.0 | -8.0 |  | fin del video |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | meses | 0.0 | 0.967 | 0.97 | meses | -480 | 307 |  |
| 1 | hacia | 0.507 | 1.267 | 0.76 | hacía | -313 | 287 | 0.51 |
| 2 | misma pregunta | 1.24 | 1.933 | 0.69 | misma pregunta | 100 | 233 | 0.73 |
| 3 | todos los | 1.707 | 2.2 | 0.49 | todos los | 7 | 0 | 0.47 |
| 4 | realmente eotas | 2.64 | 3.433 | 0.79 | ¿Realmente estas | 100 | 213 | 0.93 |
| 5 | capsulas | 3.173 | 4.0 | 0.83 | cápsulas | -47 | 400 | 0.53 |
| 6 | ayudar | 3.773 | 4.267 | 0.49 | ayudar | -147 | 87 | 0.6 |
| 7 | lapanza | 4.04 | 5.0 | 0.96 | la panza | -340 | 200 | 0.27 |
| 8 | dela | 4.473 | 4.733 | 0.26 | de la | -327 | -287 | 0.43 |
| 9 | menopausia | 5.573 | 6.0 | 0.43 | menopausia? | 553 | 440 | 1.1 |
| 10 | hoy tengo | 6.04 | 6.967 | 0.93 | Hoy tengo | 160 | 467 | 0.47 |
| 11 | un suplemento | 7.607 | 8.367 | 0.76 | un suplemento | -353 | -213 | 1.57 |
| 12 | generico | 8.64 | 9.0 | 0.36 | genérico. | 60 | -60 | 1.03 |
| 13 | esta | 9.04 | 9.967 | 0.93 | Está | -220 | 607 | 0.4 |
| 14 | formulado | 9.04 | 9.75 | 0.71 | formulado | -320 | -130 | 0.0 |
| 15 | especificamente | 10.007 | 10.933 | 0.93 | específicamente | 127 | 253 | 0.97 |
| 16 | desequilibrio | 10.973 | 11.967 | 0.99 | desequilibrio | -87 | 387 | 0.97 |
| 17 | menopausia | 11.973 | 12.967 | 0.99 | menopausia | -267 | 167 | 1.0 |
| 18 | sobre | 13.007 | 13.967 | 0.96 | sobre | -393 | 347 | 1.03 |
| 19 | equilibrio | 13.473 | 14.467 | 0.99 | equilibrio | -367 | 287 | 0.47 |
| 20 | estrogeno | 14.34 | 14.767 | 0.43 | estrógeno. | -40 | -73 | 0.87 |
| 21 | ayuda | 14.507 | 15.467 | 0.96 | Ayuda | -513 | 307 | 0.17 |
| 22 | reducir | 15.24 | 15.7 | 0.46 | reducir | 0 | 100 | 0.73 |
| 23 | cortisolelevado | 15.74 | 16.933 | 1.19 | cortisol elevado | -60 | 133 | 0.5 |
| 24 | elmetabolismo | 17.473 | 18.9 | 1.43 | el metabolismo | -107 | 600 | 1.73 |
| 25 | hormonal | 18.64 | 19.433 | 0.79 | hormonal | 340 | 273 | 1.17 |
| 26 | fondo | 19.307 | 19.8 | 0.49 | fondo. | -133 | 40 | 0.67 |
| 27 | primeras semanas | 20.207 | 20.9 | 0.69 | primeras semanas | 7 | 60 | 0.9 |
| 28 | la hinchazon | 21.273 | 21.9 | 0.63 | la hinchazón | 433 | 300 | 1.07 |
| 29 | empieza | 21.807 | 22.367 | 0.56 | empieza | 207 | 447 | 0.53 |
| 30 | la dureza | 22.507 | 23.467 | 0.96 | la dureza | -293 | 187 | 0.7 |
| 31 | abdominalempieza | 23.307 | 24.167 | 0.86 | abdominal empieza | 27 | 67 | 0.8 |
| 32 | aaflojarse | 24.107 | 24.833 | 0.73 | a aflojarse, | 7 | -267 | 0.8 |
| 33 | lapanza | 25.073 | 26.0 | 0.93 | la panza | -147 | 300 | 0.97 |
| 34 | empieza a | 25.707 | 26.4 | 0.69 | empieza a | 7 | 260 | 0.63 |
| 35 | ceder | 26.04 | 26.933 | 0.89 | ceder | -100 | 553 | 0.33 |
| 36 | golpede | 27.507 | 28.433 | 0.93 | golpe, de | 7 | 413 | 1.47 |
| 37 | forma gradual | 28.04 | 28.9 | 0.86 | forma gradual | 20 | 340 | 0.53 |
| 38 | ysostenida | 29.207 | 29.5 | 0.29 | y sostenida. | 647 | 300 | 1.17 |
| 39 | sdel | 30.24 | 30.933 | 0.69 | del | -220 | 273 | 1.03 |
| 40 | despues | 30.04 | 30.933 | 0.89 | después | -140 | 473 | -0.2 |
| 41 | natural | 30.973 | 31.767 | 0.79 | Natural, | -267 | 187 | 0.93 |
| 42 | hormonas sinteticas | 31.807 | 32.8 | 0.99 | hormonas sintéticas. | -33 | 40 | 0.83 |
| 43 | garantia | 32.74 | 33.333 | 0.59 | Garantía | -220 | 133 | 0.93 |
| 44 | locO | 33.673 | 34.25 | 0.58 | — |  |  | 0.93 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 2-359 y 261-581
# transiciones detectadas con señal clara: 110
# n=110
# onset_ms (pico de cambio - inicio whisper de la palabra): media=11.8 mediana=0.0 min=-67 max=100
# height del pico (px), n=110: media=275.9 min=46 max=319 mediana=311.5
# width del pico (px), n=110: media=289.5 min=96 max=356 mediana=279.0
# duracion hasta asentar (ms desde el pico), n=108: media=98.8 min=67 max=267
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | meses | 76.5 | 21.7 | 57 | 1 | bajo_el_cuello | 607 | 459 | 384 | 351 | 1087 |
| 1 | hacia | 76.1 | 19.4 | 72 | 1 | bajo_el_cuello | 574 | 455 | 387 | 353 | 1069 |
| 2 | misma pregunta | 76.5 | 55.0 | 87 | 1 | bajo_el_cuello | 567 | 448 | 378 | 357 | 1062 |
| 3 | todos los | 76.2 | 29.7 | 72 | 1 | bajo_el_cuello | 586 | 452 | 380 | 352 | 1078 |
| 4 | realmente eotas | 76.2 | 46.1 | 60 | 1 | bajo_el_cuello | 579 | 451 | 384 | 346 | 1065 |
| 5 | capsulas | 76.3 | 26.7 | 75 | 1 | bajo_el_cuello | 575 | 443 | 397 | 332 | 1067 |
| 6 | ayudar | 76.3 | 20.8 | 75 | 1 | bajo_el_cuello | 585 | 438 | 394 | 314 | 1077 |
| 7 | lapanza | 76.4 | 25.0 | 72 | 1 | bajo_el_cuello | 682 | 373 | 318 | -14 | 1171 |
| 8 | dela | 76.2 | 14.4 | 63 | 1 | bajo_el_cuello | 605 | 372 | 368 | 144 | 1094 |
| 9 | menopausia | 76.5 | 36.1 | 75 | 1 | bajo_el_cuello | 601 | 345 | 336 | 192 | 1090 |
| 10 | hoy tengo | 76.6 | 29.2 | 84 | 1 | bajo_el_cuello | 518 | 385 | 262 | 210 | 1010 |
| 11 | un suplemento | 76.4 | 42.2 | 66 | 1 | bajo_el_cuello | 599 | 449 | 387 | 349 | 1085 |
| 12 | generico | 76.2 | 25.6 | 78 | 1 | bajo_el_cuello | 529 | 454 | 384 | 377 | 1024 |
| 13 | esta | 76.2 | 13.6 | 69 | 1 | bajo_el_cuello | 627 | 456 | 386 | 315 | 1119 |
| 14 | formulado | 76.2 | 31.4 | 54 | 1 | bajo_el_cuello | 636 | 456 | 386 | 315 | 1119 |
| 15 | especificamente | 76.3 | 47.5 | 69 | 1 | bajo_el_cuello | 308 | 185 | 421 | 299 | 797 |
| 16 | desequilibrio | 76.3 | 36.7 | 69 | 1 | bajo_el_cuello | 232 | 192 | 408 | 314 | 721 |
| 17 | menopausia | 76.4 | 36.1 | 72 | 1 | bajo_el_cuello | 128 | 221 | 367 | 309 | 617 |
| 18 | sobre | 76.2 | 16.9 | 60 | 1 | bajo_el_cuello | 590 | 451 | 382 | 353 | 1076 |
| 19 | equilibrio | 76.4 | 27.2 | 78 | 1 | bajo_el_cuello | 526 | 445 | 388 | 383 | 1018 |
| 20 | estrogeno | 76.4 | 29.2 | 72 | 1 | sin_cara |  |  |  |  |  |
| 21 | ayuda | 76.3 | 18.6 | 75 | 1 | sin_cara |  |  |  |  |  |
| 22 | reducir | 76.2 | 20.6 | 63 | 1 | sin_cara |  |  |  |  |  |
| 23 | cortisolelevado | 76.2 | 32.9 | 58 | 1 | sin_cara |  |  |  |  |  |
| 24 | elmetabolismo | 76.2 | 41.1 | 58 | 1 | sin_cara |  |  |  |  |  |
| 25 | hormonal | 76.2 | 27.8 | 54 | 1 | sin_cara |  |  |  |  |  |
| 26 | fondo | 76.1 | 17.2 | 72 | 1 | bajo_el_cuello | 554 | 448 | 385 | 347 | 1049 |
| 27 | primeras semanas | 76.3 | 53.9 | 75 | 1 | bajo_el_cuello | 607 | 454 | 386 | 318 | 1099 |
| 28 | la hinchazon | 76.2 | 36.1 | 57 | 1 | bajo_el_cuello | 600 | 454 | 380 | 346 | 1086 |
| 29 | empieza | 76.3 | 25.0 | 69 | 1 | bajo_el_cuello | 539 | 452 | 375 | 357 | 1028 |
| 30 | la dureza | 76.2 | 26.7 | 63 | 1 | bajo_el_cuello | 579 | 456 | 380 | 355 | 1068 |
| 31 | abdominalempieza | 76.2 | 43.1 | 66 | 1 | bajo_el_cuello | 602 | 449 | 379 | 339 | 1091 |
| 32 | aaflojarse | 76.4 | 29.4 | 66 | 1 | bajo_el_cuello | 555 | 425 | 365 | 357 | 1041 |
| 33 | lapanza | 76.5 | 25.0 | 75 | 1 | bajo_el_cuello | 585 | 371 | 359 | 154 | 1074 |
| 34 | empieza a | 76.5 | 29.2 | 69 | 1 | bajo_el_cuello | 679 | 279 | 438 | 25 | 1165 |
| 35 | ceder | 76.3 | 16.7 | 63 | 1 | bajo_el_cuello | 696 | 268 | 459 | -5 | 1182 |
| 36 | golpede | 76.4 | 25.3 | 90 | 1 | bajo_el_cuello | 599 | 460 | 377 | 336 | 1097 |
| 37 | forma gradual | 76.4 | 40.8 | 66 | 1 | bajo_el_cuello | 594 | 471 | 376 | 350 | 1080 |
| 38 | ysostenida | 76.2 | 32.8 | 72 | 1 | bajo_el_cuello | 634 | 463 | 382 | 317 | 1126 |
| 39 | sdel | 76.2 | 11.4 | 60 | 1 | bajo_el_cuello | 576 | 471 | 375 | 356 | 1062 |
| 40 | despues | 76.3 | 25.0 | 63 | 1 | bajo_el_cuello | 576 | 471 | 375 | 356 | 1062 |
| 41 | natural | 76.2 | 21.4 | 63 | 1 | bajo_el_cuello | 628 | 467 | 379 | 329 | 1117 |
| 42 | hormonas sinteticas | 76.3 | 43.7 | 59 | 1 | bajo_el_cuello | 562 | 461 | 377 | 360 | 1047 |
| 43 | garantia | 76.3 | 25.5 | 75 | 1 | bajo_el_cuello | 548 | 445 | 373 | 361 | 1039 |
| 44 | locO | 76.3 | 12.2 | 51 | 1 | bajo_el_cuello | 553 | 460 | 371 | 393 | 1033 |


## Eje 3 · Tipografía (recortes ajustados)

### #2 · «misma pregunta» · t=1.9
![2](recortes/ev02_1.90.png)

- familia_tinta: `[('RubikPixels-Regular', 0.486), ('RubikGlitchPop-Regular', 0.434), ('Rubik80sFade-Regular', 0.028)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.642), ('Redacted-Regular', 0.273), ('ZillaSlabHighlight-Regular', 0.08)]`
- estilo_letra: `oscura`
- color_letra: `#4B3A40`
- trazo_rel_alto_letra: `0.099`
- contorno_oscuro_px: `0`
- contorno_color: `#826A74`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#EDA0FE', 'desvio': 49.1}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#EDACF4', 'contraste': 1.01, 'oscurece_anillo_1a6px': [4.7, 19.0, 3.3, 0.3, 0.0, 0.0], 'sombra_corrida_px': [6.9, -0.3], 'alto_tinta_px': 33, 'ancho_tinta_px': 201}`

### #7 · «lapanza» · t=4.9
![7](recortes/ev07_4.90.png)

- familia_tinta: `[('Silkscreen-Bold', 0.093), ('Silkscreen-Regular', 0.07), ('RubikPixels-Regular', 0.054)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.388), ('ZillaSlabHighlight-Bold', 0.293), ('Redacted-Regular', 0.286)]`
- estilo_letra: `oscura`
- color_letra: `#463833`
- trazo_rel_alto_letra: `0.141`
- contorno_oscuro_px: `0`
- contorno_color: `#A480A6`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#E69FFA', 'desvio': 62.1}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #15 · «especificamente» · t=10.9
![15](recortes/ev15_10.90.png)

- familia_tinta: `[('PaletteMosaic-Regular', 0.171), ('KarlaTamilUpright-Bold', 0.164), ('Codystar-Light', 0.074)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.491), ('ZillaSlabHighlight-Regular', 0.344), ('Redacted-Regular', 0.129)]`
- estilo_letra: `clara`
- color_letra: `#E3D5BF`
- trazo_rel_alto_letra: `0.151`
- contorno_oscuro_px: `1`
- contorno_color: `#C8ADA5`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#ED9FFA', 'desvio': 36.8}`
- mayusculas: `False`
- medida_casa: `{'positivo': False, 'color': '#A68875', 'contraste': 1.93, 'oscurece_anillo_1a6px': [1.0, 1.0, 0.7, 0.0, 0.0, 0.0], 'sombra_corrida_px': None, 'alto_tinta_px': 35, 'ancho_tinta_px': 183}`

### #23 · «cortisolelevado» · t=16.4
![23](recortes/ev23_16.40.png)

- familia_tinta: `[('PixelifySans[wght]', 0.263), ('NewRocker-Regular', 0.246), ('Tomorrow-SemiBold', 0.138)]`
- familia_tal_cual: `[('ChakraPetch-Bold', 0.293), ('PixelifySans[wght]', 0.159), ('ZillaSlabHighlight-Bold', 0.089)]`
- estilo_letra: `oscura`
- color_letra: `#2B0036`
- trazo_rel_alto_letra: `0.116`
- contorno_oscuro_px: `0`
- contorno_color: `#D499E0`
- caja_de_fondo: `True`
- fondo_borde_recorte: `{'color': '#ECA2FB', 'desvio': 3.5}`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #30 · «la dureza» · t=23.4
![30](recortes/ev30_23.40.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.45), ('ZillaSlabHighlight-Bold', 0.42), ('Redacted-Regular', 0.125)]`
- estilo_letra: `oscura`
- mayusculas: `False`

### #37 · «forma gradual» · t=28.9
![37](recortes/ev37_28.90.png)

- familia_tinta: `[('Phetsarath-Regular', 0.365), ('KayPhoDu-Bold', 0.089), ('RubikPixels-Regular', 0.059)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Regular', 0.535), ('ZillaSlabHighlight-Bold', 0.456), ('Redacted-Regular', 0.003)]`
- estilo_letra: `oscura`
- color_letra: `#24002A`
- trazo_rel_alto_letra: `0.126`
- contorno_oscuro_px: `0`
- contorno_color: `#D799E2`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#EDA0FE', 'desvio': 28.9}`
- mayusculas: `False`
- medida_casa: `{'positivo': False, 'color': '#A96AB2', 'contraste': 2.1, 'oscurece_anillo_1a6px': [30.3, 4.8, 1.3, 0.7, 0.0, 0.0], 'sombra_corrida_px': [-21.8, -0.1], 'alto_tinta_px': 14, 'ancho_tinta_px': 93}`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | meses | 1.0 | 0.97 | 0.5 | True | — |  |
| 1 | hacia | 1.0 | 0.76 | 0.5 | True | — |  |
| 2 | misma pregunta | 1.0 | 0.69 | 0.65 | True | — |  |
| 3 | todos los | 1.0 | 0.49 | 0.5 | False | — |  |
| 4 | realmente eotas | 0.93 | 0.79 | 0.7 | True | — |  |
| 5 | capsulas | 1.0 | 0.83 | 0.5 | True | — |  |
| 6 | ayudar | 1.0 | 0.49 | 0.5 | False | — |  |
| 7 | lapanza | 0.93 | 0.96 | 0.5 | True | — |  |
| 8 | dela | 0.89 | 0.26 | 0.5 | False | — |  |
| 9 | menopausia | 1.0 | 0.43 | 0.5 | False | — |  |
| 10 | hoy tengo | 1.0 | 0.93 | 0.5 | True | — |  |
| 11 | un suplemento | 1.0 | 0.76 | 0.6 | True | suplemento | #A25AB1 |
| 12 | generico | 1.0 | 0.36 | 0.5 | False | — |  |
| 13 | esta | 1.0 | 0.93 | 0.5 | True | — |  |
| 14 | formulado | 1.0 | 0.71 | 0.5 | True | — |  |
| 15 | especificamente | 1.0 | 0.93 | 0.75 | True | — |  |
| 16 | desequilibrio | 1.0 | 0.99 | 0.65 | True | — |  |
| 17 | menopausia | 1.0 | 0.99 | 0.5 | True | — |  |
| 18 | sobre | 1.0 | 0.96 | 0.5 | True | — |  |
| 19 | equilibrio | 1.0 | 0.99 | 0.5 | True | — |  |
| 20 | estrogeno | 1.0 | 0.43 | 0.5 | False | — |  |
| 21 | ayuda | 1.0 | 0.96 | 0.5 | True | — |  |
| 22 | reducir | 1.0 | 0.46 | 0.5 | False | — |  |
| 23 | cortisolelevado | 0.97 | 1.19 | 0.75 | True | — |  |
| 24 | elmetabolismo | 0.96 | 1.43 | 0.65 | True | — |  |
| 25 | hormonal | 1.0 | 0.79 | 0.5 | True | — |  |
| 26 | fondo | 1.0 | 0.49 | 0.5 | False | — |  |
| 27 | primeras semanas | 1.0 | 0.69 | 0.75 | False | — |  |
| 28 | la hinchazon | 1.0 | 0.63 | 0.55 | True | — |  |
| 29 | empieza | 1.0 | 0.56 | 0.5 | True | — |  |
| 30 | la dureza | 1.0 | 0.96 | 0.5 | True | — |  |
| 31 | abdominalempieza | 0.97 | 0.86 | 0.8 | True | — |  |
| 32 | aaflojarse | 0.95 | 0.73 | 0.5 | True | — |  |
| 33 | lapanza | 0.93 | 0.93 | 0.5 | True | — |  |
| 34 | empieza a | 1.0 | 0.69 | 0.5 | True | — |  |
| 35 | ceder | 1.0 | 0.89 | 0.5 | True | — |  |
| 36 | golpede | 0.93 | 0.93 | 0.5 | True | — |  |
| 37 | forma gradual | 1.0 | 0.86 | 0.6 | True | forma | #A45CB4 |
| 38 | ysostenida | 0.95 | 0.29 | 0.5 | False | — |  |
| 39 | sdel | 0.86 | 0.69 | 0.5 | True | — |  |
| 40 | despues | 1.0 | 0.89 | 0.5 | True | — |  |
| 41 | natural | 1.0 | 0.79 | 0.5 | True | — |  |
| 42 | hormonas sinteticas | 1.0 | 0.99 | 0.9 | True | — |  |
| 43 | garantia | 1.0 | 0.59 | 0.5 | True | — |  |
| 44 | locO |  | 0.58 | 0.5 | True | — |  |


## Límites

- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
