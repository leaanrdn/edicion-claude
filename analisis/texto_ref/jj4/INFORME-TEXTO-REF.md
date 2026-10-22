# Texto de la referencia · jj4.mp4

- duración 37.57 s · 30.0 fps nativos · curvas medidas a 30 cuadros/s · 44 eventos de texto (42 con curva de entrada medible)
- datos reusados del caché: OCR propio (114 s, CPU); transcripción jj4.json
- Generado sin Claude (OCR + píxeles + modelos locales). Los recortes son para mirar; las cifras salen de los píxeles.

## Resumen

- **tipos de entrada**: {'no medible': 2, 'fundido': 10, 'corte': 6, 'fundido_corto': 8, 'sube+escala': 2, 'fundido+entra_izq': 1, 'fundido+sube+escala': 4, 'fundido+baja+pop': 1, 'pop': 5, 'fundido+sube+pop': 1, 'fundido+pop': 1, 'baja+pop': 1, 'fundido+entra_izq+escala': 1, 'sube+pop': 1}
- **easings**: {'out_cubic': 4, 'n/a (corte)': 5, 'back_out': 13, 'lineal': 6, 'out_quad': 4, 'in_cubic': 4, 'in_quad': 5, 'n/a (≤3 cuadros)': 1}
- **duración de entrada (cuadros)**: mediana 13 · rango 0-27
- **entrada − inicio de la palabra (ms)**: mediana -73 · rango -1493…1040
- **relación con la cabeza**: {'sobre_el_cuello': 6, 'arriba_de_la_cabeza': 3, 'bajo_el_cuello': 5, 'sin_cara': 27, 'SOBRE_LA_CARA': 2, 'al_costado_de_la_cara': 1}
- **y del centro del texto (%)**: mediana 67.2
- **familia (1.ª opción sobre la tinta)**: {'SixCaps': 1, 'Antonio[wght]': 1, 'BebasNeue-Regular': 1, 'KarlaTamilInclined-Bold': 1, 'RubikPixels-Regular': 1, 'Inconsolata-ExtraCondensedBlack': 1}
- **lectura insuficiente**: 7
- **subtítulo (texto_en_video)**: {'hay': True, 'estilo': None, 'mayusculas': True, 'karaoke': None, 'y_centro': 0.775, 'h_letra': 0.0425}

## Eje 1 · Curvas y tipos de apertura / salida

tipo = lo que se ve · dur = cuadros desde que aparece hasta que se asienta (0 = corte seco) · easing = mejor ajuste del canal principal
· a0 = opacidad del primer cuadro visible · s0 = escala inicial · dy0/dx0 = desplazamiento inicial en px (a 1080 de ancho) · grueso = `eventos_video.apertura_elemento`

| # | texto | t entra | entrada | dur | easing (rmse) | a0 | s0 | dy0 | dx0 | grueso | salida | dur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MIRA LO QUE LE OCURRE A TU | 0.0 | texto presente desde el inicio del video (no hay 'antes') |  |  |  |  |  |  |  | corte | 0 |
| 1 | TUOiDO | 1.14 | fundido | 18 | out_cubic (0.114) | 0.24 | 0.995 | -1.0 | 0.0 |  | fundido_corto | 20 |
| 2 | ANATOMYINPOSTER | 1.907 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | corte | 0 |
| 3 | CUANDO COMIENZAS A USAR LO | 1.907 | fundido_corto | 12 | back_out (0.209) | 0.93 | 0.988 | 7.0 | 0.0 | seco | fundido_corto | 17 |
| 4 | Tinicalm | 1.907 | fundido_corto | 8 | back_out (0.178) | 0.92 | 1.012 | -3.5 | 0.0 | seco | corte | 0 |
| 5 | ANATOMY POSTER | 3.0 | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |  |  |  |  |  |  | fundido+sale_arriba+pop | 2 |
| 6 | TINICALM DE FLORAVANCE | 4.073 | sube+escala | 23 | out_cubic (0.186) | 0.74 | 0.52 | 38.0 | -23.9 | seco | fundido | 5 |
| 7 | AL COLOCARESTE PEQUENO Y D | 5.573 | fundido | 8 | lineal (0.174) | 0.39 | 1.034 | 11.0 | -2.0 | desenfoque | fundido+sale_abajo+escala | 16 |
| 8 | JUSTO DETRAS DE LA OREJA | 8.14 | fundido+entra_izq | 15 | lineal (0.132) | 0.65 | 1.029 | -6.8 | -17.0 | seco | sale_arriba+escala | 17 |
| 9 | SE ACTIVA UN SISTEMA DE LI | 9.473 | fundido+sube+escala | 27 | lineal (0.193) | 0.32 | 0.494 | 57.9 | -21.0 |  | fundido | 8 |
| 10 | SE ABSORBE DEFORMA DIRECTA | 12.207 | fundido | 8 | out_quad (0.239) | 0.63 | 1.0 | 0.0 | 0.0 | desenfoque | fundido_corto | 4 |
| 11 | LOS COMPONENTES ACTIVOS | 14.607 | fundido+sube+escala | 22 | back_out (0.174) | 0.33 | 0.555 | 93.0 | 2.0 |  | fundido | 11 |
| 12 | VIAJAN DEINMEDIATO HACIA L | 15.64 | fundido+sube+escala | 21 | in_cubic (0.357) | 0.36 | 0.538 | 72.0 | -0.6 |  | fundido+sale_arriba+pop | 5 |
| 13 | FORZANDO LA APERTURA DELOS | 17.64 | fundido | 5 | lineal (0.182) | 0.47 | 1.0 | 0.0 | 2.0 |  | fundido | 4 |
| 14 | SANGUINEOS QUE ALIMENTAN E | 19.54 | fundido | 4 | lineal (0.185) | 0.47 | 1.0 | 0.0 | 0.0 |  | sale_arriba+pop | 1 |
| 15 | Tinicalm | 21.707 | fundido_corto | 13 | back_out (0.22) | 0.96 | 0.987 | 3.0 | 0.0 | seco | fundido+escala | 22 |
| 16 | byfloravanice | 21.707 | fundido_corto | 17 | back_out (0.239) | 0.94 | 1.0 | 2.0 | 0.0 | seco | fundido+escala | 22 |
| 17 | AL ORDENAR DOS CAJAS DE PA | 21.707 | fundido+baja+pop | 19 | out_quad (0.103) | 0.5 | 1.207 | -45.0 | -2.0 | seco | fundido_corto | 15 |
| 18 | TE ENVIAMOS OTRAS DOS | 23.773 | fundido_corto | 17 | back_out (0.232) | 0.88 | 1.0 | 6.0 | 0.0 | seco | corte | 0 |
| 19 | TEENVIAMOSOTRASDOS COMPLET | 23.773 | pop | 9 | in_quad (0.241) | 0.94 | 1.145 | 5.1 | 0.0 | seco | fundido_corto | 9 |
| 20 | Tinicalm | 24.24 | fundido+sube+pop | 18 | out_quad (0.13) | 0.18 | 0.531 | 81.0 | -12.0 |  | fundido_corto | 5 |
| 21 | Gyurrua | 24.207 | fundido+sube+escala | 9 | in_quad (0.092) | 0.23 | 0.484 | 72.0 | -4.0 |  | fundido+sale_arriba+escala | 23 |
| 22 | eylitienwrnce | 24.507 | fundido+pop | 25 | in_quad (0.325) | 0.33 | 1.33 | 4.0 | -4.0 |  | fundido | 23 |
| 23 | byflorovonce | 25.007 | fundido | 15 | back_out (0.136) | 0.29 | 1.032 | -2.0 | 0.0 |  | fundido_corto | 3 |
| 24 | Tinicalm | 26.173 | sube+escala | 20 | in_cubic (0.19) | 0.88 | 0.823 | 25.0 | -6.0 | seco | sale_arriba | 19 |
| 25 | iES UNA PROMOCION DE 2 + 2 | 26.607 | baja+pop | 21 | out_quad (0.168) | 0.75 | 0.362 | -84.0 | 4.0 |  | sale_abajo | 17 |
| 26 | byCiorariorce | 27.14 | fundido | 20 | out_cubic (0.064) | 0.16 | 1.0 | -4.0 | -6.0 |  | fundido_corto | 17 |
| 27 | by Floravance | 28.807 | fundido_corto | 8 | back_out (0.179) | 0.85 | 1.0 | -2.0 | -2.0 | seco | sale_abajo+escala | 19 |
| 28 | 12Piezas | 28.807 | fundido | 14 | out_cubic (0.144) | 0.58 | 0.981 | -1.0 | 0.0 | seco | fundido+sale_abajo+pop | 21 |
| 29 | CON ENVIO TOTALMENTE | 28.807 | pop | 17 | back_out (0.536) | 0.83 | 1.076 | -10.0 | 0.0 | seco | fundido+pop | 22 |
| 30 | CON ENVIO TOTALMENTE GRATU | 28.807 | fundido_corto | 15 | back_out (0.227) | 0.93 | 0.979 | -13.0 | 0.0 | seco | corte | 0 |
| 31 | Tinicalm | 31.407 | corte | 2 | back_out (0.064) | 0.97 | 0.991 | -0.2 | 4.0 | seco | fundido | 21 |
| 32 | by Floravance | 31.407 | pop | 7 | in_quad (0.108) | 0.98 | 1.098 | 10.0 | 0.0 | seco | fundido+pierde_palabras | 20 |
| 33 | 12Piezas | 31.407 | pop | 13 | back_out (0.208) | 0.91 | 0.973 | -2.0 | -4.0 | seco | fundido+sale_abajo+pop | 16 |
| 34 | TU PEDIDO ESTA PROTEGIDO P | 31.407 | corte | 0 | n/a (corte) (None) | 1.0 | 1.0 | 0.0 | 0.0 | seco | sale_arriba | 18 |
| 35 | ESTA | 32.007 | fundido+entra_izq+escala | 3 | in_cubic (0.23) | 0.2 | 0.892 | 7.0 | -82.0 | seco | fundido | 22 |
| 36 | Recupera silencio | 34.807 | fundido | 4 | in_cubic (0.157) | 0.16 | 1.005 | 3.0 | 0.0 |  | fin del video |  |
| 37 | Tinicalm | 34.94 | corte | 0 | n/a (corte) (None) | 0.99 | 1.014 | 0.0 | 0.0 | seco | fin del video |  |
| 38 | byFloravance | 34.907 | pop | 1 | n/a (≤3 cuadros) (None) | 0.17 | 1.065 | -6.0 | -1.9 | seco | fin del video |  |
| 39 | Haz clic en el boton de MA | 34.607 | fundido | 23 | lineal (0.132) | 0.18 | 1.0 | 0.0 | 0.0 |  | fin del video |  |
| 40 | Perdida | 34.94 | fundido_corto | 13 | back_out (0.256) | 1.06 | 0.971 | -3.0 | -1.0 | desenfoque | fin del video |  |
| 41 | Efectivo | 34.94 | sube+pop | 13 | in_quad (0.482) | 0.97 | 1.238 | 15.0 | 0.0 | desenfoque | fin del video |  |
| 42 | Garantiade30dias Compra 2u | 34.94 | corte | 0 | n/a (corte) (None) | 0.99 | 1.0 | 0.0 | 0.0 | seco | fin del video |  |
| 43 | Envio gratis Pidelo en Flo | 34.94 | corte | 0 | n/a (corte) (None) | 0.99 | 1.003 | -1.0 | 0.0 | seco | sin diferencia entre antes y después (ya estaba el texto o no cambia) |  |


## Eje 1b · Tempos (texto contra la voz)

| # | texto | entra | sale | visible s | palabras alineadas | entra−palabra ms | sale−palabra ms | Δ desde el anterior s |
|---|---|---|---|---|---|---|---|---|
| 0 | MIRA LO QUE LE OCURRE A TU | 0.0 | 1.867 | 1.87 | Mira lo que le ocurre a tu oíd | 0 | 247 |  |
| 1 | TUOiDO | 1.14 | 1.867 | 0.73 | tu oído | 0 | 247 | 1.14 |
| 2 | ANATOMYINPOSTER | 1.907 | 3.9 | 1.99 | — |  |  | 0.77 |
| 3 | CUANDO COMIENZAS A USAR LO | 1.907 | 3.9 | 1.99 | cuando comienzas a usar los pa | 287 | -660 | 0.0 |
| 4 | Tinicalm | 1.907 | 1.867 | -0.04 | — |  |  | 0.0 |
| 5 | ANATOMY POSTER | 3.0 | 3.967 | 0.97 | — |  |  | 1.09 |
| 6 | TINICALM DE FLORAVANCE | 4.073 | 5.7 | 1.63 | Tinnical de Floravance. | 13 | 220 | 1.07 |
| 7 | AL COLOCARESTE PEQUENO Y D | 5.573 | 8.3 | 2.73 | Al colocar este pequeño y disc | -67 | 220 | 1.5 |
| 8 | JUSTO DETRAS DE LA OREJA | 8.14 | 9.433 | 1.29 | justo detrás de la oreja | -240 | -167 | 2.57 |
| 9 | SE ACTIVA UN SISTEMA DE LI | 9.473 | 12.433 | 2.96 | se activa un sistema de libera | -127 | 233 | 1.33 |
| 10 | SE ABSORBE DEFORMA DIRECTA | 12.207 | 14.4 | 2.19 | absorbe de forma directa a tra | -413 | 360 | 2.73 |
| 11 | LOS COMPONENTES ACTIVOS | 14.607 | 15.667 | 1.06 | Los componentes activos | -93 | -73 | 2.4 |
| 12 | VIAJAN DEINMEDIATO HACIA L | 15.64 | 17.767 | 2.13 | viajan de inmediato hacia la z | -100 | -13 | 1.03 |
| 13 | FORZANDO LA APERTURA DELOS | 17.64 | 19.633 | 1.99 | forzando la apertura de los mi | -260 | 33 | 2.0 |
| 14 | SANGUINEOS QUE ALIMENTAN E | 19.54 | 21.7 | 2.16 | sanguíneos que alimentan el oí | -60 | 0 | 1.9 |
| 15 | Tinicalm | 21.707 | 24.467 | 2.76 | Tinnical, | -1493 | 707 | 2.17 |
| 16 | byfloravanice | 21.707 | 24.467 | 2.76 | — |  |  | 0.0 |
| 17 | AL ORDENAR DOS CAJAS DE PA | 21.707 | 23.733 | 2.03 | Al ordenar dos cajas de parche | -73 | -27 | 0.0 |
| 18 | TE ENVIAMOS OTRAS DOS | 23.773 | 23.733 | -0.04 | te enviamos otras dos | -67 | -1167 | 2.07 |
| 19 | TEENVIAMOSOTRASDOS COMPLET | 23.773 | 26.133 | 2.36 | enviamos otras dos completamen | -247 | 593 | 0.0 |
| 20 | Tinicalm | 24.24 | 26.133 | 1.89 | Tinnical, | 1040 | 2373 | 0.47 |
| 21 | Gyurrua | 24.207 | 24.967 | 0.76 | — |  |  | -0.03 |
| 22 | eylitienwrnce | 24.507 | 25.467 | 0.96 | — |  |  | 0.3 |
| 23 | byflorovonce | 25.007 | 26.133 | 1.13 | — |  |  | 0.5 |
| 24 | Tinicalm | 26.173 | 31.367 | 5.19 | — |  |  | 1.17 |
| 25 | iES UNA PROMOCION DE 2 + 2 | 26.607 | 28.767 | 2.16 | Es una promoción de dos más do | 127 | -53 | 0.43 |
| 26 | byCiorariorce | 27.14 | 28.767 | 1.63 | — |  |  | 0.53 |
| 27 | by Floravance | 28.807 | 31.367 | 2.56 | — |  |  | 1.67 |
| 28 | 12Piezas | 28.807 | 29.467 | 0.66 | — |  |  | 0.0 |
| 29 | CON ENVIO TOTALMENTE | 28.807 | 29.467 | 0.66 | con envío totalmente | -153 | -193 | 0.0 |
| 30 | CON ENVIO TOTALMENTE GRATU | 28.807 | 31.367 | 2.56 | con envío totalmente gratuito  | -153 | 87 | 0.0 |
| 31 | Tinicalm | 31.407 | 34.9 | 3.49 | — |  |  | 2.6 |
| 32 | by Floravance | 31.407 | 34.9 | 3.49 | — |  |  | 0.0 |
| 33 | 12Piezas | 31.407 | 32.9 | 1.49 | — |  |  | 0.0 |
| 34 | TU PEDIDO ESTA PROTEGIDO P | 31.407 | 34.9 | 3.49 | pedido está protegido por una  | -133 | 100 | 0.0 |
| 35 | ESTA | 32.007 | 32.467 | 0.46 | está | 127 | 407 | 0.6 |
| 36 | Recupera silencio | 34.807 | 37.25 | 2.44 | — |  |  | 2.8 |
| 37 | Tinicalm | 34.94 | 37.25 | 2.31 | — |  |  | 0.13 |
| 38 | byFloravance | 34.907 | 37.25 | 2.34 | — |  |  | -0.03 |
| 39 | Haz clic en el boton de MA | 34.607 | 37.25 | 2.64 | días. Toca el botón de abajo p | 227 | -10 | -0.3 |
| 40 | Perdida | 34.94 | 37.25 | 2.31 | — |  |  | 0.33 |
| 41 | Efectivo | 34.94 | 37.25 | 2.31 | — |  |  | 0.0 |
| 42 | Garantiade30dias Compra 2u | 34.94 | 37.25 | 2.31 | — |  |  | 0.0 |
| 43 | Envio gratis Pidelo en Flo | 34.94 | 35.75 | 0.81 | — |  |  | 0.0 |


Karaoke palabra a palabra (`kbold_transitions_stats`):

```
ROI x 0-719 y 1031-1280
# transiciones detectadas con señal clara: 80
# n=80
# onset_ms (pico de cambio - inicio whisper de la palabra): media=2.5 mediana=0.0 min=-67 max=100
# height del pico (px), n=80: media=206.7 min=19 max=248 mediana=247.0
# width del pico (px), n=80: media=525.2 min=39 max=718 mediana=562.0
# duracion hasta asentar (ms desde el pico), n=41: media=120.3 min=67 max=333
```

## Eje 2 · Uso del espacio

px a 1080 de ancho · relación = dónde queda el texto respecto de la cabeza (cara YuNet; pelo +0,10×alto; cuello 0,30×alto bajo el mentón) · holgura = distancia al borde de cabeza/cuello

| # | texto | y % centro | ancho % | alto letra px | renglones | relación | holgura px | aire izq | aire der | aire sup | aire bajo cuello |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | MIRA LO QUE LE OCURRE  | 49.6 | 75.7 | 93 | 2 | sobre_el_cuello | 0 | 231 | 316 | -23 | 978 |
| 1 | TUOiDO | 51.9 | 24.1 | 104 | 1 | arriba_de_la_cabeza | 67 | 593 | -24 | 1115 | -219 |
| 2 | ANATOMYINPOSTER | 10.6 | 20.4 | 58 | 1 | arriba_de_la_cabeza | 244 | 403 | 364 | 476 | 797 |
| 3 | CUANDO COMIENZAS A USA | 63.5 | 63.4 | 90 | 4 | sobre_el_cuello | 0 | 403 | 364 | 476 | 797 |
| 4 | Tinicalm | 71.2 | 17.4 | 62 | 1 | bajo_el_cuello | 213 | 403 | 364 | 476 | 797 |
| 5 | ANATOMY POSTER | 13.3 | 15.4 | 48 | 1 | arriba_de_la_cabeza | 208 | 399 | 372 | 488 | 793 |
| 6 | TINICALM DE FLORAVANCE | 77.6 | 75.6 | 82 | 1 | bajo_el_cuello | 172 | 405 | 270 | 801 | 644 |
| 7 | AL COLOCARESTE PEQUENO | 77.4 | 61.9 | 91 | 3 | sobre_el_cuello | 0 | 579 | 135 | 514 | 526 |
| 8 | JUSTO DETRAS DE LA ORE | 77.8 | 60.0 | 92 | 2 | sin_cara |  |  |  |  |  |
| 9 | SE ACTIVA UN SISTEMA D | 77.5 | 75.6 | 90 | 2 | sin_cara |  |  |  |  |  |
| 10 | SE ABSORBE DEFORMA DIR | 77.7 | 71.7 | 93 | 3 | sin_cara |  |  |  |  |  |
| 11 | LOS COMPONENTES ACTIVO | 77.5 | 55.6 | 93 | 2 | sin_cara |  |  |  |  |  |
| 12 | VIAJAN DEINMEDIATO HAC | 77.5 | 74.3 | 87 | 2 | sin_cara |  |  |  |  |  |
| 13 | FORZANDO LA APERTURA D | 77.5 | 70.4 | 88 | 2 | sin_cara |  |  |  |  |  |
| 14 | SANGUINEOS QUE ALIMENT | 77.7 | 58.0 | 95 | 3 | sin_cara |  |  |  |  |  |
| 15 | Tinicalm | 56.9 | 30.0 | 158 | 1 | sin_cara |  |  |  |  |  |
| 16 | byfloravanice | 59.6 | 16.5 | 86 | 1 | sin_cara |  |  |  |  |  |
| 17 | AL ORDENAR DOS CAJAS D | 77.5 | 77.7 | 90 | 2 | sin_cara |  |  |  |  |  |
| 18 | TE ENVIAMOS OTRAS DOS | 75.0 | 74.3 | 106 | 1 | bajo_el_cuello | 232 | 333 | 313 | 348 | 764 |
| 19 | TEENVIAMOSOTRASDOS COM | 77.5 | 73.2 | 58 | 3 | bajo_el_cuello | 246 | 333 | 313 | 348 | 764 |
| 20 | Tinicalm | 53.1 | 31.5 | 99 | 1 | SOBRE_LA_CARA | -20 | 348 | 314 | 362 | 759 |
| 21 | Gyurrua | 53.0 | 13.3 | 36 | 1 | sobre_el_cuello | 0 | 348 | 314 | 362 | 759 |
| 22 | eylitienwrnce | 54.5 | 15.7 | 42 | 1 | sobre_el_cuello | 0 | 344 | 309 | 363 | 765 |
| 23 | byflorovonce | 57.6 | 15.9 | 38 | 1 | sobre_el_cuello | 0 | 320 | 324 | 362 | 771 |
| 24 | Tinicalm | 47.0 | 29.4 | 106 | 1 | SOBRE_LA_CARA | -106 | 477 | 216 | 564 | 622 |
| 25 | iES UNA PROMOCION DE 2 | 77.5 | 59.4 | 97 | 2 | bajo_el_cuello | 80 | 505 | 212 | 575 | 608 |
| 26 | byCiorariorce | 46.4 | 15.0 | 34 | 1 | al_costado_de_la_cara | 56 | 516 | 194 | 570 | 604 |
| 27 | by Floravance | 51.8 | 18.0 | 88 | 1 | sin_cara |  |  |  |  |  |
| 28 | 12Piezas | 68.5 | 10.0 | 56 | 1 | sin_cara |  |  |  |  |  |
| 29 | CON ENVIO TOTALMENTE | 72.7 | 72.0 | 114 | 1 | sin_cara |  |  |  |  |  |
| 30 | CON ENVIO TOTALMENTE G | 77.4 | 70.7 | 94 | 3 | sin_cara |  |  |  |  |  |
| 31 | Tinicalm | 33.3 | 45.6 | 158 | 1 | sin_cara |  |  |  |  |  |
| 32 | by Floravance | 38.1 | 23.6 | 53 | 1 | sin_cara |  |  |  |  |  |
| 33 | 12Piezas | 63.5 | 13.9 | 46 | 1 | sin_cara |  |  |  |  |  |
| 34 | TU PEDIDO ESTA PROTEGI | 74.4 | 75.0 | 94 | 4 | sin_cara |  |  |  |  |  |
| 35 | ESTA | 67.0 | 15.7 | 92 | 1 | sin_cara |  |  |  |  |  |
| 36 | Recupera silencio | 26.1 | 73.1 | 263 | 2 | sin_cara |  |  |  |  |  |
| 37 | Tinicalm | 43.3 | 26.1 | 102 | 1 | sin_cara |  |  |  |  |  |
| 38 | byFloravance | 45.8 | 13.0 | 38 | 1 | sin_cara |  |  |  |  |  |
| 39 | Haz clic en el boton d | 59.2 | 53.5 | 61 | 2 | sin_cara |  |  |  |  |  |
| 40 | Perdida | 67.4 | 5.7 | 20 | 1 | sin_cara |  |  |  |  |  |
| 41 | Efectivo | 67.4 | 6.1 | 22 | 1 | sin_cara |  |  |  |  |  |
| 42 | Garantiade30dias Compr | 80.7 | 49.1 | 67 | 5 | sin_cara |  |  |  |  |  |
| 43 | Envio gratis Pidelo en | 85.1 | 49.1 | 82 | 2 | sin_cara |  |  |  |  |  |


## Eje 3 · Tipografía (recortes ajustados)

### #0 · «MIRA LO QUE LE OCURRE A TU OIDO» · t=0.9
![0](recortes/ev00_0.90.png)

- familia_tinta: `[('SixCaps', 0.882), ('Antonio[wght]', 0.102), ('BebasNeue-Regular', 0.009)]`
- familia_tal_cual: `[('BebasNeue-Regular', 0.955), ('SixCaps', 0.028), ('Girassol-Regular', 0.007)]`
- estilo_letra: `clara`
- color_letra: `#FFFDFD`
- trazo_rel_alto_letra: `0.064`
- contorno_oscuro_px: `8`
- contorno_color: `#090404`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#431806', 'desvio': 52.9}`
- mayusculas: `True`
- interlinea_rel: `0.99`
- tamano_renglones: `[0.0448, 0.05]`
- medida_casa: `{'positivo': True, 'color': '#97784E', 'contraste': 1.08, 'oscurece_anillo_1a6px': [-13.7, 6.3, 1.0, 0.0, 0.0, 0.0], 'sombra_corrida_px': [9.0, -2.8], 'alto_tinta_px': 127, 'ancho_tinta_px': 425}`

### #7 · «AL COLOCARESTE PEQUENO Y DISCRETO PARCHE EN LA PIEL» · t=6.4
![7](recortes/ev07_6.40.png)

- familia_tinta: `[('Antonio[wght]', 0.414), ('SixCaps', 0.28), ('BebasNeue-Regular', 0.16)]`
- familia_tal_cual: `[('BebasNeue-Regular', 0.991), ('Koulen-Regular', 0.001), ('Staatliches-Regular', 0.001)]`
- estilo_letra: `clara`
- color_letra: `#FFFDFE`
- trazo_rel_alto_letra: `0.064`
- contorno_oscuro_px: `8`
- contorno_color: `#181212`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#A20515', 'desvio': 55.0}`
- mayusculas: `True`
- interlinea_rel: `1.22`
- tamano_renglones: `[0.0427, 0.0406, 0.0416]`
- medida_casa: `{'positivo': True, 'color': '#FA0004', 'contraste': 3.63, 'oscurece_anillo_1a6px': [-2.7, 0.0, 0.0, 0.3, 0.0, 0.0], 'sombra_corrida_px': [112.2, 12.9], 'alto_tinta_px': 195, 'ancho_tinta_px': 423}`

### #14 · «SANGUINEOS QUE ALIMENTAN EL OIDO INTERNO» · t=20.4
![14](recortes/ev14_20.40.png)

- familia_tinta: `[('BebasNeue-Regular', 0.586), ('SixCaps', 0.395), ('Antonio[wght]', 0.014)]`
- familia_tal_cual: `[('BebasNeue-Regular', 0.986), ('SixCaps', 0.008), ('Koulen-Regular', 0.002)]`
- estilo_letra: `clara`
- color_letra: `#FFFDFC`
- trazo_rel_alto_letra: `0.063`
- contorno_oscuro_px: `8`
- contorno_color: `#090505`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#AF5C3E', 'desvio': 39.7}`
- mayusculas: `True`
- interlinea_rel: `1.1`
- tamano_renglones: `[0.0542, 0.0479, 0.0458]`
- medida_casa: `{'positivo': True, 'color': '#CE8450', 'contraste': 2.77, 'oscurece_anillo_1a6px': [1.7, 1.7, 2.0, 1.0, 0.7, 0.3], 'sombra_corrida_px': [-171.8, 37.0], 'alto_tinta_px': 144, 'ancho_tinta_px': 397}`

### #21 · «Gyurrua» · t=24.9
![21](recortes/ev21_24.90.png)

- familia_tinta: `[('KarlaTamilInclined-Bold', 0.005), ('BarlowCondensed-MediumItalic', 0.005), ('AdobeBlank-Regular', 0.003)]`
- familia_tal_cual: `[('Redacted-Regular', 0.836), ('ZillaSlabHighlight-Regular', 0.134), ('ZillaSlabHighlight-Bold', 0.021)]`
- estilo_letra: `oscura`
- mayusculas: `False`
- medida_casa: `no hay cuadro limpio cerca`

### #28 · «12Piezas» · t=29.4
![28](recortes/ev28_29.40.png)

- familia_tinta: `[('RubikPixels-Regular', 0.188), ('Redacted-Regular', 0.161), ('ZillaSlabHighlight-Bold', 0.147)]`
- familia_tal_cual: `[('Redacted-Regular', 0.719), ('ZillaSlabHighlight-Regular', 0.162), ('ZillaSlabHighlight-Bold', 0.046)]`
- estilo_letra: `oscura`
- color_letra: `#514B2B`
- trazo_rel_alto_letra: `0.31`
- contorno_oscuro_px: `0`
- contorno_color: `#888642`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#918C42', 'desvio': 39.7}`
- mayusculas: `False`
- medida_casa: `{'positivo': True, 'color': '#A6A169', 'contraste': None, 'oscurece_anillo_1a6px': [-19.3, 2.3, 0.7, 0.0, 0.2, 0.7], 'sombra_corrida_px': [22.4, 8.0], 'alto_tinta_px': 48, 'ancho_tinta_px': 63}`

### #36 · «Recupera silencio» · t=35.4
![36](recortes/ev36_35.40.png)

- familia_tinta: `[('Inconsolata-ExtraCondensedBlack', 0.34), ('Inconsolata-UltraCondensedBlack', 0.233), ('Anton-Regular', 0.147)]`
- familia_tal_cual: `[('ZillaSlabHighlight-Bold', 0.253), ('Inconsolata-ExtraCondensedBlack', 0.132), ('Anton-Regular', 0.113)]`
- estilo_letra: `oscura`
- color_letra: `#473A07`
- trazo_rel_alto_letra: `0.097`
- contorno_oscuro_px: `0`
- contorno_color: `#958543`
- caja_de_fondo: `False`
- fondo_borde_recorte: `{'color': '#41581D', 'desvio': 59.1}`
- mayusculas: `False`
- interlinea_rel: `0.45`
- tamano_renglones: `[0.1406, 0.1542, 0.0302]`

## Eje 4 · Audio y guión

lectura mín. = max(0,5 s; letras/20) · destacadas = palabras en color distinto dentro del texto (aprox. por proporción de caracteres)

| # | texto | score alineación | visible s | lectura mín. s | lectura ok | destacadas | color |
|---|---|---|---|---|---|---|---|
| 0 | MIRA LO QUE LE OCURRE A TU | 1.0 | 1.87 | 1.2 | True | LO, QUE, LE, OCURRE, A, TU, OIDO | #E70004 |
| 1 | TUOiDO | 0.92 | 0.73 | 0.5 | True | — |  |
| 2 | ANATOMYINPOSTER |  | 1.99 | 0.75 | True | — |  |
| 3 | CUANDO COMIENZAS A USAR LO | 0.97 | 1.99 | 2.55 | False | — |  |
| 4 | Tinicalm |  | -0.04 | 0.5 | False | — |  |
| 5 | ANATOMY POSTER |  | 0.97 | 0.65 | True | — |  |
| 6 | TINICALM DE FLORAVANCE | 0.95 | 1.63 | 1.0 | True | — |  |
| 7 | AL COLOCARESTE PEQUENO Y D | 0.99 | 2.73 | 2.15 | True | — |  |
| 8 | JUSTO DETRAS DE LA OREJA | 1.0 | 1.29 | 1.0 | True | DETRAS, DE, LA | #E70005 |
| 9 | SE ACTIVA UN SISTEMA DE LI | 1.0 | 2.96 | 1.85 | True | UN, SISTEMA, DE, LIBERACION | #E70004 |
| 10 | SE ABSORBE DEFORMA DIRECTA | 0.8 | 2.19 | 1.9 | True | — |  |
| 11 | LOS COMPONENTES ACTIVOS | 1.0 | 1.06 | 1.05 | True | — |  |
| 12 | VIAJAN DEINMEDIATO HACIA L | 0.99 | 2.13 | 1.8 | True | — |  |
| 13 | FORZANDO LA APERTURA DELOS | 0.99 | 1.99 | 1.65 | True | — |  |
| 14 | SANGUINEOS QUE ALIMENTAN E | 1.0 | 2.16 | 1.75 | True | — |  |
| 15 | Tinicalm | 0.88 | 2.76 | 0.5 | True | — |  |
| 16 | byfloravanice |  | 2.76 | 0.65 | True | — |  |
| 17 | AL ORDENAR DOS CAJAS DE PA | 0.97 | 2.03 | 1.7 | True | ORDENAR, DOS, CAJAS, DE | #E70006 |
| 18 | TE ENVIAMOS OTRAS DOS | 1.0 | -0.04 | 0.9 | False | ENVIAMOS, OTRAS, DOS | #E50005 |
| 19 | TEENVIAMOSOTRASDOS COMPLET | 0.85 | 2.36 | 1.85 | True | — |  |
| 20 | Tinicalm | 0.88 | 1.89 | 0.5 | True | — |  |
| 21 | Gyurrua |  | 0.76 | 0.5 | True | — |  |
| 22 | eylitienwrnce |  | 0.96 | 0.65 | True | — |  |
| 23 | byflorovonce |  | 1.13 | 0.6 | True | — |  |
| 24 | Tinicalm |  | 5.19 | 0.5 | True | — |  |
| 25 | iES UNA PROMOCION DE 2 + 2 | 0.81 | 2.16 | 1.15 | True | — |  |
| 26 | byCiorariorce |  | 1.63 | 0.65 | True | — |  |
| 27 | by Floravance |  | 2.56 | 0.6 | True | — |  |
| 28 | 12Piezas |  | 0.66 | 0.5 | True | — |  |
| 29 | CON ENVIO TOTALMENTE | 1.0 | 0.66 | 0.9 | False | ENVIO, TOTALMENTE | #E40007 |
| 30 | CON ENVIO TOTALMENTE GRATU | 1.0 | 2.56 | 2.35 | True | — |  |
| 31 | Tinicalm |  | 3.49 | 0.5 | True | — |  |
| 32 | by Floravance |  | 3.49 | 0.6 | True | — |  |
| 33 | 12Piezas |  | 1.49 | 0.5 | True | — |  |
| 34 | TU PEDIDO ESTA PROTEGIDO P | 0.96 | 3.49 | 2.75 | True | PEDIDO, ESTA, PROTEGIDO, POR, UNA, GARANTIADE, SATISFACCIONDE, 30 | #C4B836 |
| 35 | ESTA | 1.0 | 0.46 | 0.5 | False | — |  |
| 36 | Recupera silencio |  | 2.44 | 0.8 | True | — |  |
| 37 | Tinicalm |  | 2.31 | 0.5 | True | — |  |
| 38 | byFloravance |  | 2.34 | 0.6 | True | — |  |
| 39 | Haz clic en el boton de MA | 0.71 | 2.64 | 1.6 | True | clic, en, el, boton, de, MAS, INFORMACION | #C9AF60 |
| 40 | Perdida |  | 2.31 | 0.5 | True | — |  |
| 41 | Efectivo |  | 2.31 | 0.5 | True | — |  |
| 42 | Garantiade30dias Compra 2u |  | 2.31 | 2.55 | False | — |  |
| 43 | Envio gratis Pidelo en Flo |  | 0.81 | 1.6 | False | — |  |


## Límites

- La opacidad y la geometría se miden sobre los píxeles de la letra (diferencia contra el cuadro previo); sobre fondos que se mueven mucho el ruido sube: mirar `rmse` y `asentado`.
- La resolución temporal de la entrada es 1 cuadro; el OCR sólo ubica el evento (2 fps) y se busca la entrada 1 muestra antes.
- La cabeza sale de la caja YuNet (CPU): en b-roll / planos sin persona 'sin_cara'; no distingue quién habla (ver texto_vs_cara_final).
- Destacadas: aproximadas por proporción de caracteres sobre la caja del texto (el OCR no da palabras sueltas).
- Los recortes tipográficos están a resolución nativa del video ampliada ×N (campo recorte_ampliacion); la familia es una sugerencia del modelo.
